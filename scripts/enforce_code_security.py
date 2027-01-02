#!/usr/bin/env python3
"""
Code Security Baseline Auto-Enforcer for Pipeline-Deck.

Ensures every active (non-archived, non-disabled) repository across all
configured personal accounts and organizations has the free GitHub Code
Security baseline enabled:
  - All repos (Public + Private):
      * Dependabot alerts (vulnerability-alerts)
      * Dependabot security updates (automated-security-fixes)
  - Public repos only (free, zero Actions quota cost):
      * Secret scanning & Push protection (security_and_analysis)
      * Private vulnerability reporting (private-vulnerability-reporting)
      * CodeQL default setup (code-scanning/default-setup -> configured)

This script is idempotent and non-destructive:
  - Already-compliant repositories incur read-only checks only.
  - Repositories already using CodeQL advanced setup (HTTP 409) are skipped.
  - Read-only/insufficient PATs (HTTP 403) are reported cleanly without
    crashing the daily telemetry pipeline.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import requests

# Allow running either as `python scripts/enforce_code_security.py` or imported from tests
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from scan_ecosystem_pipelines import (  # noqa: E402
    ORG_TOKEN_ENV_MAP,
    TARGET_ORGS,
    create_session,
    get_github_token,
    get_org_token,
)

API_BASE = "https://api.github.com"
API_HEADERS = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
    "User-Agent": "Pipeline-Deck-CodeSecurity-Enforcer",
}


def resolve_org_token(org: str, default_token: str) -> str:
    """Resolve the best token for `org`: env PAT -> local `gh auth token -u` -> default."""
    env_name = ORG_TOKEN_ENV_MAP.get(org)
    if env_name:
        env_tok = os.environ.get(env_name)
        if env_tok:
            return env_tok
    token = get_org_token(org, "")
    if token:
        return token
    # When running locally (outside CI), check if `gh` keyring has a dedicated token for this account
    if not os.environ.get("GITHUB_ACTIONS") and shutil.which("gh"):
        try:
            proc = subprocess.run(
                ["gh", "auth", "token", "-u", org],
                capture_output=True,
                text=True,
                timeout=10,
            )
            if proc.returncode == 0 and proc.stdout.strip():
                return proc.stdout.strip()
        except Exception:
            pass
    return default_token


def fetch_active_repos_with_security(session: requests.Session, org: str) -> List[Dict[str, Any]]:
    """Fetch active (non-archived, non-disabled) repos for `org`, preserving `security_and_analysis`."""
    repos: List[Dict[str, Any]] = []
    seen = set()

    is_authenticated_owner = False
    try:
        me_resp = session.get(f"{API_BASE}/user", headers=API_HEADERS, timeout=15)
        if me_resp.status_code == 200:
            me_login = (me_resp.json() or {}).get("login", "")
            if me_login.lower() == org.lower():
                is_authenticated_owner = True
    except Exception:
        pass

    candidate_urls = (
        [f"{API_BASE}/user/repos?affiliation=owner&per_page=100"]
        if is_authenticated_owner
        else [
            f"{API_BASE}/orgs/{org}/repos?type=all&per_page=100",
            f"{API_BASE}/users/{org}/repos?per_page=100",
        ]
    )

    for base_url in candidate_urls:
        page = 1
        got_success = False
        while True:
            resp = session.get(f"{base_url}&page={page}", headers=API_HEADERS, timeout=30)
            if resp.status_code != 200:
                break
            got_success = True
            data = resp.json()
            if not isinstance(data, list) or not data:
                break
            for r in data:
                owner_login = (r.get("owner") or {}).get("login", org)
                if owner_login.lower() != org.lower():
                    continue
                full_name = r.get("full_name", f"{org}/{r['name']}")
                if full_name in seen:
                    continue
                seen.add(full_name)
                if r.get("archived") or r.get("disabled"):
                    continue
                repos.append(
                    {
                        "org": org,
                        "name": r["name"],
                        "full_name": full_name,
                        "private": bool(r.get("private", False)),
                        "security_and_analysis": r.get("security_and_analysis"),
                    }
                )
            if len(data) < 100:
                break
            page += 1
        if got_success:
            return repos

    return repos


def _safe_json(resp: requests.Response) -> Dict[str, Any]:
    try:
        data = resp.json()
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _classify_write_status(status_code: int, message: str = "") -> str:
    low = message.lower()
    if status_code in (200, 202, 204):
        return "enabled"
    if status_code == 403:
        return "forbidden"
    if status_code == 409 or "advanced" in low:
        return "skipped_advanced"
    if any(k in low for k in ("no supported language", "not eligible", "no languages")):
        return "skipped_unsupported"
    return f"error_{status_code}"


def enforce_repo_security(
    session: requests.Session,
    repo: Dict[str, Any],
    dry_run: bool = False,
) -> Dict[str, Any]:
    """Check and enforce free Code Security baseline on a single repository."""
    slug = repo["full_name"]
    is_private = bool(repo.get("private", False))
    actions: Dict[str, str] = {}
    errors: List[str] = []

    # 1. Dependabot alerts (all repos)
    va_resp = session.get(f"{API_BASE}/repos/{slug}/vulnerability-alerts", headers=API_HEADERS, timeout=20)
    if va_resp.status_code == 204:
        actions["dependabot_alerts"] = "already_enabled"
    elif va_resp.status_code == 403:
        actions["dependabot_alerts"] = "forbidden"
    elif dry_run:
        actions["dependabot_alerts"] = "would_enable"
    else:
        put_va = session.put(f"{API_BASE}/repos/{slug}/vulnerability-alerts", headers=API_HEADERS, timeout=20)
        msg = _safe_json(put_va).get("message", "")
        st = _classify_write_status(put_va.status_code, msg)
        actions["dependabot_alerts"] = st
        if st.startswith("error_"):
            errors.append(f"dependabot_alerts: HTTP {put_va.status_code} {msg}")

    # 2. Dependabot security updates (all repos)
    asf_resp = session.get(f"{API_BASE}/repos/{slug}/automated-security-fixes", headers=API_HEADERS, timeout=20)
    if asf_resp.status_code == 200 and _safe_json(asf_resp).get("enabled") is True:
        actions["dependabot_security_updates"] = "already_enabled"
    elif asf_resp.status_code == 403:
        actions["dependabot_security_updates"] = "forbidden"
    elif dry_run:
        actions["dependabot_security_updates"] = "would_enable"
    else:
        put_asf = session.put(f"{API_BASE}/repos/{slug}/automated-security-fixes", headers=API_HEADERS, timeout=20)
        msg = _safe_json(put_asf).get("message", "")
        st = _classify_write_status(put_asf.status_code, msg)
        actions["dependabot_security_updates"] = st
        if st.startswith("error_"):
            errors.append(f"dependabot_security_updates: HTTP {put_asf.status_code} {msg}")

    if is_private:
        return {
            "repo": slug,
            "org": repo["org"],
            "private": True,
            "actions": actions,
            "errors": errors,
        }

    # 3. Secret scanning & Push protection (public repos only, free)
    sec_analysis = repo.get("security_and_analysis")
    if sec_analysis is None:
        r_resp = session.get(f"{API_BASE}/repos/{slug}", headers=API_HEADERS, timeout=20)
        if r_resp.status_code == 200:
            sec_analysis = _safe_json(r_resp).get("security_and_analysis")

    if isinstance(sec_analysis, dict):
        ss_on = (sec_analysis.get("secret_scanning") or {}).get("status") == "enabled"
        pp_on = (sec_analysis.get("secret_scanning_push_protection") or {}).get("status") == "enabled"
        if ss_on and pp_on:
            actions["secret_scanning_and_push_protection"] = "already_enabled"
        elif dry_run:
            actions["secret_scanning_and_push_protection"] = "would_enable"
        else:
            patch_body = {
                "security_and_analysis": {
                    "secret_scanning": {"status": "enabled"},
                    "secret_scanning_push_protection": {"status": "enabled"},
                }
            }
            p_resp = session.patch(
                f"{API_BASE}/repos/{slug}",
                headers=API_HEADERS,
                json=patch_body,
                timeout=20,
            )
            msg = _safe_json(p_resp).get("message", "")
            st = _classify_write_status(p_resp.status_code, msg)
            actions["secret_scanning_and_push_protection"] = st
            if st.startswith("error_"):
                errors.append(f"secret_scanning: HTTP {p_resp.status_code} {msg}")
    else:
        actions["secret_scanning_and_push_protection"] = "forbidden"

    # 4. Private Vulnerability Reporting (public repos only, free)
    pvr_resp = session.get(
        f"{API_BASE}/repos/{slug}/private-vulnerability-reporting",
        headers=API_HEADERS,
        timeout=20,
    )
    if pvr_resp.status_code == 200 and _safe_json(pvr_resp).get("enabled") is True:
        actions["private_vulnerability_reporting"] = "already_enabled"
    elif pvr_resp.status_code == 403:
        actions["private_vulnerability_reporting"] = "forbidden"
    elif dry_run:
        actions["private_vulnerability_reporting"] = "would_enable"
    else:
        put_pvr = session.put(
            f"{API_BASE}/repos/{slug}/private-vulnerability-reporting",
            headers=API_HEADERS,
            timeout=20,
        )
        msg = _safe_json(put_pvr).get("message", "")
        st = _classify_write_status(put_pvr.status_code, msg)
        actions["private_vulnerability_reporting"] = st
        if st.startswith("error_"):
            errors.append(f"pvr: HTTP {put_pvr.status_code} {msg}")

    # 5. CodeQL Default Setup (public repos only, free)
    cql_resp = session.get(
        f"{API_BASE}/repos/{slug}/code-scanning/default-setup",
        headers=API_HEADERS,
        timeout=20,
    )
    if cql_resp.status_code == 200 and _safe_json(cql_resp).get("state") == "configured":
        actions["codeql_default_setup"] = "already_enabled"
    elif cql_resp.status_code == 403:
        actions["codeql_default_setup"] = "forbidden"
    elif dry_run:
        actions["codeql_default_setup"] = "would_enable"
    else:
        patch_cql = session.patch(
            f"{API_BASE}/repos/{slug}/code-scanning/default-setup",
            headers=API_HEADERS,
            json={"state": "configured"},
            timeout=25,
        )
        msg = _safe_json(patch_cql).get("message", "")
        st = _classify_write_status(patch_cql.status_code, msg)
        actions["codeql_default_setup"] = st
        if st.startswith("error_"):
            errors.append(f"codeql: HTTP {patch_cql.status_code} {msg}")

    return {
        "repo": slug,
        "org": repo["org"],
        "private": False,
        "actions": actions,
        "errors": errors,
    }


def run_enforcement(
    orgs: Optional[List[str]] = None,
    dry_run: bool = False,
    max_workers: int = 6,
) -> Dict[str, Any]:
    """Run Code Security auto-enforcement across all target orgs/accounts."""
    target_orgs = orgs or list(TARGET_ORGS)
    default_token = get_github_token()

    sessions: Dict[str, requests.Session] = {}
    all_repos: List[Dict[str, Any]] = []

    for org in target_orgs:
        tok = resolve_org_token(org, default_token)
        if not tok:
            print(f"[WARN] No token available for {org}; skipping.", file=sys.stderr)
            continue
        sess = create_session(tok)
        sessions[org] = sess
        org_repos = fetch_active_repos_with_security(sess, org)
        all_repos.extend(org_repos)

    results: List[Dict[str, Any]] = []
    if all_repos:
        with ThreadPoolExecutor(max_workers=max(1, max_workers)) as ex:
            futs = [
                ex.submit(enforce_repo_security, sessions[r["org"]], r, dry_run)
                for r in all_repos
            ]
            for fut in as_completed(futs):
                results.append(fut.result())

    results.sort(key=lambda item: item["repo"].lower())

    summary_counts: Dict[str, Dict[str, int]] = defaultdict(lambda: defaultdict(int))
    newly_enabled: List[Tuple[str, str]] = []
    would_enable: List[Tuple[str, str]] = []
    forbidden: List[Tuple[str, str]] = []
    failures: List[Tuple[str, str]] = []

    for item in results:
        for feature, status in item["actions"].items():
            summary_counts[feature][status] += 1
            if status == "enabled":
                newly_enabled.append((item["repo"], feature))
            elif status == "would_enable":
                would_enable.append((item["repo"], feature))
            elif status == "forbidden":
                forbidden.append((item["repo"], feature))
            elif status.startswith("error_"):
                failures.append((item["repo"], f"{feature}={status}"))

    return {
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "dry_run": dry_run,
        "orgs_checked": target_orgs,
        "repos_checked": len(results),
        "public_repos_checked": sum(1 for r in results if not r["private"]),
        "private_repos_checked": sum(1 for r in results if r["private"]),
        "feature_counts": {k: dict(v) for k, v in summary_counts.items()},
        "newly_enabled": [{"repo": r, "feature": f} for r, f in newly_enabled],
        "would_enable": [{"repo": r, "feature": f} for r, f in would_enable],
        "forbidden": [{"repo": r, "feature": f} for r, f in forbidden],
        "failures": [{"repo": r, "detail": d} for r, d in failures],
    }


def print_report(report: Dict[str, Any]) -> None:
    mode = "DRY-RUN" if report["dry_run"] else "ENFORCE"
    print(
        f"=== Code Security Baseline ({mode}) ===\n"
        f"Checked {report['repos_checked']} repos "
        f"(public={report['public_repos_checked']}, private={report['private_repos_checked']})"
    )
    for feature, counts in sorted(report["feature_counts"].items()):
        parts = ", ".join(f"{k}={v}" for k, v in sorted(counts.items()))
        print(f"  - {feature:36s}: {parts}")
    if report["newly_enabled"]:
        print(f"\nNewly enabled ({len(report['newly_enabled'])}):")
        for item in report["newly_enabled"]:
            print(f"  + {item['repo']} -> {item['feature']}")
    if report["would_enable"]:
        print(f"\nWould enable ({len(report['would_enable'])}):")
        for item in report["would_enable"]:
            print(f"  ~ {item['repo']} -> {item['feature']}")
    if report["forbidden"]:
        print(f"\nRead-only / forbidden ({len(report['forbidden'])}):")
        for item in report["forbidden"][:20]:
            print(f"  ! {item['repo']} -> {item['feature']}")
        if len(report["forbidden"]) > 20:
            print(f"  ... and {len(report['forbidden']) - 20} more")
    if report["failures"]:
        print(f"\nUnexpected errors ({len(report['failures'])}):")
        for item in report["failures"]:
            print(f"  x {item['repo']} -> {item['detail']}")


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Auto-enforce free GitHub Code Security baseline.")
    parser.add_argument("--dry-run", action="store_true", help="Check status without modifying any repo.")
    parser.add_argument("--org", action="append", help="Restrict check to specific org/account (repeatable).")
    parser.add_argument("--workers", type=int, default=6, help="Max concurrent workers (default: 6).")
    parser.add_argument("--json-output", type=str, default="", help="Optional path to write JSON report.")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero if unexpected API errors occur.")
    args = parser.parse_args(argv)

    report = run_enforcement(orgs=args.org, dry_run=args.dry_run, max_workers=args.workers)
    print_report(report)

    if args.json_output:
        out_path = Path(args.json_output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    if args.strict and report["failures"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
