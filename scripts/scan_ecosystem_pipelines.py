#!/usr/bin/env python3
"""
Ecosystem GitHub Actions Telemetry, Pages & Security Scanner
Scans visible, non-archived repositories across the configured accounts:
(ZhongZheng782, wenchiehlee, wenchiehlee-money, wenchiehlee-investment, wenchiehlee-ux, wenchiehlee-alert, wenchiehlee-life, WJLEE1020)
Catalogues:
  1. Workflows & Schedules (Schedule health, consecutive failures, recent run history)
  2. GitHub Pages (Enabled status, live deployment URL, build status)
  3. Security Posture (Secret scanning, push protection, dependabot alerts, CodeQL code quality, malware alerts)
Outputs:
  - data/pipeline_summary.json (Full telemetry)
  - data/kpi.json (Card KPI for Deck Family)
  - docs/ecosystem_pipeline_summary.md (Markdown report)
  - README.md (In-place telemetry update)
  - index.html (Responsive Portal)
"""

import os
import sys
import json
import math
import base64
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

PLAN_INCLUDED_MINUTES = {
    "free": 2000,
    "pro": 3000,
    "team": 3000,
    "enterprise": 50000,
}

TARGET_ORGS = [
    "ZhongZheng782",
    "wenchiehlee",
    "wenchiehlee-money",
    "wenchiehlee-investment",
    "wenchiehlee-ux",
    "wenchiehlee-alert",
    "wenchiehlee-life",
    "WJLEE1020",
]

# wenchiehlee-money/-investment/-ux/-alert/-life are separate personal GitHub accounts
# (not org members of wenchiehlee), so the default token has no admin access to their
# repos and GitHub silently omits `security_and_analysis` for non-admin callers. Each
# account needs its own PAT, supplied via these env vars, to report accurate security
# posture. Falls back to the default GITHUB_TOKEN/GH_TOKEN when unset.
ORG_TOKEN_ENV_MAP = {
    "ZhongZheng782": "PAT_ZHONGZHENG782",
    "WJLEE1020": "PAT_WJLEE1020",
    "wenchiehlee": "PAT_WENCHIEHLEE",
    "wenchiehlee-money": "PAT_WENCHIEHLEE_MONEY",
    "wenchiehlee-investment": "PAT_WENCHIEHLEE_INVESTMENT",
    "wenchiehlee-ux": "PAT_WENCHIEHLEE_UX",
    "wenchiehlee-alert": "PAT_WENCHIEHLEE_ALERT",
    "wenchiehlee-life": "PAT_WENCHIEHLEE_LIFE",
}

# Consistent UX-Deck Design & Mascot Registry (aligned with UX-Deck 13 Mascots Matrix)
UX_DECK_REGISTRY = {
    "wenchiehlee-ux/UX-Deck": {"symbol": "🦌", "name": "幾何靈鹿", "role": "UX 設計系統中樞"},
    "wenchiehlee/skills": {"symbol": "🐇", "name": "敏捷白兔", "role": "共享技能登錄庫"},
    "wenchiehlee/Analytics-Deck": {"symbol": "📊", "name": "觀測航線", "role": "全端點流量遙測中樞"},
    "wenchiehlee/Pipeline-Deck": {"symbol": "⚙️", "name": "齒輪引擎", "role": "CI/CD 與自動化管道中樞"},
    "wenchiehlee-money/biztrends.TW": {"symbol": "📈", "name": "市場趨勢", "role": "產業週期與金融雷達"},
    "wenchiehlee/llm": {"symbol": "🧠", "name": "智慧大腦", "role": "LLM 多模型智能路由庫"},
    "wenchiehlee/dockers": {"symbol": "🐳", "name": "貨櫃藍鯨", "role": "Docker 映像目錄與部署"},
    "wenchiehlee/mkdocs-life": {"symbol": "🦌", "name": "幾何林鹿", "role": "溫潤人文生活誌"},
    "wenchiehlee-money/GoogleAlertManager": {"symbol": "🐦", "name": "破曉警報鳥", "role": "SaaS 情報過濾雷達"},
    "ZhongZheng782/YoutubeAudio.Fetch": {"symbol": "🐋", "name": "聲波座頭鯨", "role": "影音 Podcast 萃取"},
    "wenchiehlee/mkdocs-investment": {"symbol": "🐂🐻", "name": "幾何狂牛/守護熊", "role": "大盤資產配置與避險"},
    "wenchiehlee-money/My-TW-Coverage": {"symbol": "🦉", "name": "拍拍翅萌萌鴞", "role": "台股個股深度調研"},
    "wenchiehlee-money/InvestorConference": {"symbol": "🦅", "name": "領航雄鷹", "role": "法人說明會與 IR 庫"},
    "wenchiehlee-money/VIX": {"symbol": "🦢", "name": "幾何黑天鵝", "role": "全球波動率黑天鵝雷達"},
    "ZhongZheng782/Synology-Photo-Tagger": {"symbol": "🐿️", "name": "採集松鼠", "role": "AI 相片智慧標籤"},
    "wenchiehlee/wenchiehlee.github.io": {"symbol": "👤", "name": "個人旗艦", "role": "個人官方主站門戶"},
    "wenchiehlee-investment/wenchiehlee-investment.github.io": {"symbol": "💼", "name": "投資機構", "role": "投資組織官方入口"},
    "wenchiehlee-life/wenchiehlee-life.github.io": {"symbol": "🌱", "name": "人文生活", "role": "生活組織官方門戶"},
    "wenchiehlee/mkdocs": {"symbol": "📚", "name": "知識基底", "role": "工程技術文件中心"},
    "wenchiehlee/mkdocs-demo": {"symbol": "🧪", "name": "介面範本", "role": "互動展示模版"},
    "wenchiehlee/mkdocs-material": {"symbol": "📐", "name": "架構樣板", "role": "Material 主題範本"},
}

# NAS-hosted portals are maintained alongside GitHub Pages deployment telemetry.
# Deck Family NAS entries from ZhongZheng782/repo-map/MASTER_INDEX.md are merged
# dynamically on top of this baseline so newly added NAS Decks appear automatically.
SYNOLOGY_PORTALS = [
    {"repo": "ZhongZheng782/Mail-Deck", "deck": "Mail-Deck", "icon": "✉️", "role": "NAS Web Station", "target": "/web/mail-deck/", "url": "https://newton.tail28f10.ts.net/mail-deck/", "workflow": "portal-pages-deploy.yml", "status": "built", "visibility": "🔒 內網"},
    {"repo": "ZhongZheng782/Photo-Deck", "deck": "Photo-Deck", "icon": "📷", "role": "NAS Web Station", "target": "/web/photo-deck/", "url": "https://newton.tail28f10.ts.net/photo-deck/", "workflow": "portal-pages-deploy.yml", "status": "errored", "visibility": "🔒 內網"},
    {"repo": "ZhongZheng782/Secret-Deck", "deck": "Secret-Deck", "icon": "🔑", "role": "NAS Web Station", "target": "/web/secret-deck/", "url": "https://newton.tail28f10.ts.net/secret-deck/", "workflow": "secret-deck-portal-deploy.yml", "status": "built", "visibility": "🔒 內網"},
    {"repo": "ZhongZheng782/Llm-Cli-APIServer", "deck": "Agent-Deck", "icon": "🤖", "role": "NAS Container Manager", "target": ":5001/dashboard", "url": "http://llm-cli-api.tail28f10.ts.net:5001/dashboard", "workflow": "deploy-dashboard.yml", "status": "built", "visibility": "🔒 內網"},
    {"repo": "wenchiehlee-money/biztrends.TW", "deck": "Data-Deck", "icon": "📈", "role": "NAS Web Station", "target": "/web/data-deck/", "url": "https://newton.tail28f10.ts.net/data-deck/#repo=wenchiehlee-money/biztrends.TW", "workflow": "data-deck-nas.yml", "workflow_repo": "ZhongZheng782/repo-map", "status": "built", "visibility": "🔒 內網"},
    {"repo": "wenchiehlee-money/Company-Deck", "deck": "Company-Deck", "icon": "🏢", "role": "NAS Web Station", "target": "/web/company-deck/", "url": "https://newton.tail28f10.ts.net/company-deck/#repo=wenchiehlee-money/Company-Deck", "workflow": "data-deck-nas.yml", "workflow_repo": "ZhongZheng782/repo-map", "status": "built", "visibility": "🔒 內網"},
    {"repo": "wenchiehlee-money/Theme-Deck", "deck": "Theme-Deck", "icon": "🧩", "role": "NAS Web Station", "target": "/web/theme-deck/", "url": "https://newton.tail28f10.ts.net/theme-deck/#repo=wenchiehlee-money/Theme-Deck", "workflow": "data-deck-nas.yml", "workflow_repo": "ZhongZheng782/repo-map", "status": "built", "visibility": "🔒 內網"},
    {"repo": "wenchiehlee/KOL-Deck", "deck": "KOL-Deck", "icon": "🎤", "role": "NAS Web Station", "target": "/web/kol-deck/", "url": "https://newton.tail28f10.ts.net/kol-deck/#repo=wenchiehlee/KOL-Deck", "workflow": "data-deck-nas.yml", "workflow_repo": "ZhongZheng782/repo-map", "status": "built", "visibility": "🔒 內網"},
    {"repo": "ZhongZheng782/wenchiehlee.quickconnect.to", "deck": "Synology 門戶", "icon": "🗄️", "role": "NAS Web Station", "target": "/web/", "workflow": "portal-pages-deploy.yml", "status": "built", "visibility": "🔒 內網"},
]

def load_env_file():
    """Load key-value pairs from .env if present."""
    import sys as _sys
    from pathlib import Path as _Path
    _sys.path.extend(str(p / "Secret-Deck" / "scripts")
                     for p in [*_Path(__file__).resolve().parents, _Path("/app/projects")])
    try:
        from secret_loader import load_from_secret
    except ImportError:
        pass
    else:
        load_from_secret()
    base_dir = Path(__file__).resolve().parent.parent
    env_file = base_dir / ".env"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, val = line.split("=", 1)
                key = key.strip()
                val = val.strip().strip("'").strip('"')
                if key and key not in os.environ:
                    os.environ[key] = val

def get_github_token() -> str:
    """Retrieve token from env GITHUB_TOKEN / GH_TOKEN or local gh CLI."""
    load_env_file()
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        return token
    try:
        proc = subprocess.run(
            ["gh", "auth", "token"],
            capture_output=True,
            text=True,
            check=True
        )
        return proc.stdout.strip()
    except Exception:
        return ""

def get_org_token(org: str, default_token: str) -> str:
    """Return the per-account PAT for `org` when its env var is set, else the default token."""
    load_env_file()
    env_name = ORG_TOKEN_ENV_MAP.get(org)
    if env_name:
        org_token = os.environ.get(env_name)
        if org_token:
            return org_token
    return default_token

def create_session(token: str) -> requests.Session:
    from urllib3.util import Retry
    from requests.adapters import HTTPAdapter

    session = requests.Session()
    session.headers.update({
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "Pipeline-Deck-Scanner"
    })
    if token:
        session.headers["Authorization"] = f"Bearer {token}"
    
    retry_strategy = Retry(
        total=5,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        raise_on_status=False
    )
    adapter = HTTPAdapter(max_retries=retry_strategy, pool_connections=25, pool_maxsize=25)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    return session

def fetch_org_repos(session: requests.Session, org: str):
    """Fetch all active (non-archived) public + private repositories under an org or personal account."""
    repos = []
    seen = set()

    # Determine whether this session is authenticated directly as `org` (personal account PAT)
    is_authenticated_owner = False
    try:
        me_resp = session.get("https://api.github.com/user", timeout=15)
        if me_resp.status_code == 200:
            me_login = (me_resp.json() or {}).get("login", "")
            if me_login.lower() == org.lower():
                is_authenticated_owner = True
    except Exception:
        pass

    # Choose the right REST endpoint so private repos are included for BOTH orgs and personal accounts
    candidate_urls = (
        ["https://api.github.com/user/repos?affiliation=owner&per_page=100"]
        if is_authenticated_owner
        else [
            f"https://api.github.com/orgs/{org}/repos?type=all&per_page=100",
            f"https://api.github.com/users/{org}/repos?per_page=100",
        ]
    )

    for base_url in candidate_urls:
        page = 1
        got_success = False
        while True:
            resp = session.get(f"{base_url}&page={page}", timeout=30)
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
                if r.get("archived"):
                    continue
                repos.append({
                    "disabled": r.get("disabled", False),
                    "name": r["name"],
                    "full_name": full_name,
                    "html_url": r.get("html_url", f"https://github.com/{full_name}"),
                    "private": r.get("private", False)
                })
            if len(data) < 100:
                break
            page += 1
        if got_success:
            return repos

    if shutil.which("gh"):
        try:
            cmd = ["gh", "repo", "list", org, "--no-archived", "--limit", "200", "--json", "name,isPrivate,url,isArchived"]
            proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
            data = json.loads(proc.stdout)
            for item in data:
                if item.get("isArchived", False):
                    continue
                repos.append({
                    "name": item["name"],
                    "full_name": f"{org}/{item['name']}",
                    "html_url": item.get("url") or f"https://github.com/{org}/{item['name']}",
                    "private": item.get("isPrivate", False)
                })
            return repos
        except Exception as e:
            print(f"Notice: gh repo list failed for {org} ({e})", file=sys.stderr)

    return repos

def get_run_annotations(session: requests.Session, full_name: str, run_id) -> list:
    """Fetch job-level check-run annotations (e.g. Node.js 20 deprecation warnings)
    for a single workflow run, by walking its jobs' check_run_url."""
    if not run_id:
        return []
    annotations = []
    jobs_resp = session.get(f"https://api.github.com/repos/{full_name}/actions/runs/{run_id}/jobs")
    if jobs_resp.status_code != 200:
        return annotations
    for job in jobs_resp.json().get("jobs", []):
        check_run_url = job.get("check_run_url")
        if not check_run_url:
            continue
        ann_resp = session.get(f"{check_run_url}/annotations")
        if ann_resp.status_code != 200:
            continue
        for ann in ann_resp.json():
            annotations.append({
                "level": ann.get("annotation_level"),
                "title": ann.get("title") or "",
                "message": ann.get("message", ""),
                "job_name": job.get("name")
            })
    return annotations

def scan_single_repo(session: requests.Session, org: str, repo_basic: dict) -> dict:
    """Perform comprehensive inspection of a single repository:
    1. Base metadata (has_pages, security_and_analysis)
    2. GitHub Pages live status
    3. Security posture (Secret scanning, Push protection, Dependabot updates)
    4. Dependabot open alerts
    5. Code scanning (CodeQL) open alerts
    6. Secret scanning (Malware / Leaks) alerts
    7. Workflows list
    8. Schedule health & consecutive failures
    """
    full_name = repo_basic["full_name"]
    name = repo_basic["name"]
    repo_url = f"https://api.github.com/repos/{full_name}"

    # 1. Base repo info
    r_resp = session.get(repo_url)
    if r_resp.status_code == 200:
        r_data = r_resp.json()
        is_private = r_data.get("private", repo_basic.get("private", False))
        has_pages = r_data.get("has_pages", False)
        sec_analysis = r_data.get("security_and_analysis") or {}
        html_url = r_data.get("html_url", repo_basic["html_url"])
    else:
        is_private = repo_basic.get("private", False)
        has_pages = False
        sec_analysis = {}
        html_url = repo_basic["html_url"]

    # 2. Pages
    pages_info = {"enabled": False, "url": None, "status": None, "build_type": None}
    if has_pages:
        p_resp = session.get(f"{repo_url}/pages")
        if p_resp.status_code == 200:
            p_data = p_resp.json()
            pg_status = p_data.get("status")
            pg_btype = p_data.get("build_type")
            # For workflow-based Pages, /pages status might be null or stale; always verify official github-pages deployments state
            if pg_btype == "workflow":
                try:
                    d_resp = session.get(f"{repo_url}/deployments?environment=github-pages&per_page=1", timeout=8)
                    if d_resp.status_code == 200 and d_resp.json():
                        st_url = d_resp.json()[0].get("statuses_url")
                        if st_url:
                            st_resp = session.get(st_url, timeout=8)
                            if st_resp.status_code == 200 and st_resp.json():
                                d_state = st_resp.json()[0].get("state")
                                if d_state == "success":
                                    pg_status = "built"
                                elif d_state in ("failure", "error"):
                                    pg_status = "errored"
                                elif d_state in ("queued", "in_progress", "waiting"):
                                    pg_status = "building"
                except Exception:
                    pass
            pages_info = {
                "enabled": True,
                "url": p_data.get("html_url"),
                "status": pg_status,
                "build_type": pg_btype
            }
        else:
            pages_info["enabled"] = True

    # 3. Security features
    def parse_sec(key):
        val = sec_analysis.get(key, {})
        if isinstance(val, dict):
            return val.get("status", "disabled")
        return "disabled"

    dep_updates_status = parse_sec("dependabot_security_updates")
    # On free Private repos GitHub omits security_and_analysis; query the dedicated endpoint directly.
    if dep_updates_status != "enabled":
        try:
            asf_resp = session.get(f"{repo_url}/automated-security-fixes", timeout=15)
            if asf_resp.status_code == 200 and (asf_resp.json() or {}).get("enabled"):
                dep_updates_status = "enabled"
        except Exception:
            pass

    security_info = {
        "secret_scanning": parse_sec("secret_scanning"),
        "push_protection": parse_sec("secret_scanning_push_protection"),
        "dependabot_updates": dep_updates_status
    }

    # 4. Dependabot alerts
    dep_alerts_data = {"total": 0, "critical": 0, "high": 0, "medium": 0, "low": 0, "items": []}
    dep_resp = session.get(f"{repo_url}/dependabot/alerts?state=open&per_page=100")
    if dep_resp.status_code == 200:
        alerts = dep_resp.json()
        if isinstance(alerts, list):
            dep_alerts_data["total"] = len(alerts)
            for a in alerts:
                sev = a.get("security_advisory", {}).get("severity", "low").lower()
                if sev in dep_alerts_data:
                    dep_alerts_data[sev] += 1
                dep_alerts_data["items"].append({
                    "number": a.get("number"),
                    "package": a.get("dependency", {}).get("package", {}).get("name"),
                    "severity": sev,
                    "summary": a.get("security_advisory", {}).get("summary"),
                    "html_url": a.get("html_url")
                })

    # 5. Code scanning (CodeQL) alerts
    code_alerts_data = {"total": 0, "critical": 0, "high": 0, "medium": 0, "low": 0, "items": []}
    code_resp = session.get(f"{repo_url}/code-scanning/alerts?state=open&per_page=100")
    if code_resp.status_code == 200:
        c_alerts = code_resp.json()
        if isinstance(c_alerts, list):
            code_alerts_data["total"] = len(c_alerts)
            for ca in c_alerts:
                rule = ca.get("rule", {})
                sev = rule.get("security_severity_level") or rule.get("severity", "low")
                sev = sev.lower()
                if sev in code_alerts_data:
                    code_alerts_data[sev] += 1
                elif sev == "error":
                    code_alerts_data["high"] += 1
                elif sev == "warning":
                    code_alerts_data["medium"] += 1
                elif sev == "note":
                    code_alerts_data["low"] += 1
                code_alerts_data["items"].append({
                    "number": ca.get("number"),
                    "rule_id": rule.get("id"),
                    "description": rule.get("description"),
                    "severity": sev,
                    "tool": ca.get("tool", {}).get("name"),
                    "html_url": ca.get("html_url")
                })

    # 6. Secret scanning alerts (malware / leaks)
    secret_alerts_data = {"total": 0, "items": []}
    sec_resp = session.get(f"{repo_url}/secret-scanning/alerts?state=open&per_page=100")
    if sec_resp.status_code == 200:
        s_alerts = sec_resp.json()
        if isinstance(s_alerts, list):
            secret_alerts_data["total"] = len(s_alerts)
            for sa in s_alerts:
                secret_alerts_data["items"].append({
                    "number": sa.get("number"),
                    "secret_type": sa.get("secret_type_display_name", sa.get("secret_type")),
                    "html_url": sa.get("html_url")
                })

    # 7. Workflows list
    workflows = []
    wf_resp = session.get(f"{repo_url}/contents/.github/workflows")
    if wf_resp.status_code == 200:
        contents = wf_resp.json()
        if isinstance(contents, list):
            workflows = sorted([
                item["name"] for item in contents
                if item.get("name", "").endswith((".yml", ".yaml"))
            ])

    # 8. Schedule health (if workflows exist)
    schedules = []
    if workflows:
        # Check disabled workflows
        wf_list_resp = session.get(f"{repo_url}/actions/workflows")
        disabled_paths = set()
        if wf_list_resp.status_code == 200:
            for wf in wf_list_resp.json().get("workflows", []):
                if wf.get("state") in ("disabled_manually", "disabled_inactivity"):
                    disabled_paths.add(wf.get("path"))

        sched_resp = session.get(f"{repo_url}/actions/runs?event=schedule&per_page=30")
        if sched_resp.status_code == 200:
            sched_runs = sched_resp.json().get("workflow_runs", [])
            # Workflow runs retain their original path after a file is renamed.
            # Ignore those historical paths once the workflow file no longer
            # exists, otherwise an obsolete schedule can remain a permanent alert.
            current_workflow_paths = {f".github/workflows/{name}" for name in workflows}
            scheduled_paths = {
                r.get("path") for r in sched_runs
                if r.get("path") in current_workflow_paths
            }
            scheduled_paths -= disabled_paths

            if scheduled_paths:
                all_resp = session.get(f"{repo_url}/actions/runs?per_page=100")
                all_runs = all_resp.json().get("workflow_runs", []) if all_resp.status_code == 200 else sched_runs

                by_path = {}
                for r in all_runs:
                    p = r.get("path")
                    if p and p in scheduled_paths:
                        by_path.setdefault(p, []).append(r)
                for r in sched_runs:
                    p = r.get("path")
                    if p and p in scheduled_paths and p not in by_path:
                        by_path.setdefault(p, []).append(r)

                for p, wruns in by_path.items():
                    completed = [
                        run for run in wruns
                        if run.get("status") == "completed"
                        and run.get("conclusion") in ("success", "failure", "timed_out", "startup_failure")
                    ]
                    if not completed:
                        continue
                    completed.sort(key=lambda x: x.get("created_at", ""), reverse=True)
                    recent_4 = completed[:4]
                    consecutive_failures = 0
                    for run in completed:
                        if run.get("conclusion") in ("failure", "timed_out", "startup_failure"):
                            consecutive_failures += 1
                        elif run.get("conclusion") == "success":
                            break
                    run_icons = [
                        "✅" if x.get("conclusion") == "success" else "❌"
                        for x in recent_4
                    ]
                    file_name = p.split("/")[-1] if "/" in p else p
                    annotations = get_run_annotations(session, full_name, completed[0].get("id"))
                    schedules.append({
                        "repo": full_name,
                        "workflow_name": completed[0].get("name", file_name),
                        "file": file_name,
                        "path": p,
                        "consecutive_failures": consecutive_failures,
                        "recent_4_icons": "".join(run_icons),
                        "latest_conclusion": completed[0].get("conclusion"),
                        "latest_event": completed[0].get("event"),
                        "latest_run_at": completed[0].get("created_at"),
                        "latest_run_url": completed[0].get("html_url"),
                        "annotations": annotations
                    })

    return {
        "org": org,
        "name": name,
        "full_name": full_name,
        "html_url": html_url,
        "is_private": is_private,
        "workflow_count": len(workflows),
        "workflows": workflows,
        "schedules": schedules,
        "pages": pages_info,
        "security": security_info,
        "alerts": {
            "dependabot": dep_alerts_data,
            "code_scanning": code_alerts_data,
            "malware": secret_alerts_data
        }
    }

def portal_status_counts(pg: dict) -> dict[str, int]:
    """Return publication states across GitHub Pages and Synology portals."""
    synology = pg.get("synology_portals", [])
    return {
        "normal": pg.get("built_sites", 0) + sum(p.get("status", "built") == "built" for p in synology),
        "errored": pg.get("errored_sites", 0) + sum(p.get("status") == "errored" for p in synology),
        "other": pg.get("other_sites", 0) + sum(p.get("status", "built") not in ("built", "errored") for p in synology),
    }


def _quota_status(usage_pct: float) -> str:
    if usage_pct >= 90.0:
        return "crit"
    if usage_pct >= 75.0:
        return "warn"
    return "ok"


def _parse_billing_usage_items(
    usage_items: list,
    included_minutes: int,
    month_str: str,
    plan_name: str,
    private_actions_repos: int,
) -> dict:
    total_mins = 0.0
    by_repo = {}
    for item in usage_items or []:
        if str(item.get("product", "")).lower() != "actions":
            continue
        if str(item.get("unitType", "")).lower() != "minutes":
            continue
        qty = float(item.get("quantity") or 0.0)
        if qty <= 0:
            continue
        total_mins += qty
        rname = item.get("repositoryName") or ""
        if rname:
            by_repo[rname] = by_repo.get(rname, 0.0) + qty

    used_int = int(round(total_mins))
    usage_pct = round(used_int / included_minutes * 100, 1) if included_minutes > 0 else 0.0
    top_repos = [
        {"repo": name, "minutes": int(round(mins))}
        for name, mins in sorted(by_repo.items(), key=lambda kv: (-kv[1], kv[0]))[:3]
    ]
    return {
        "month": month_str,
        "used_minutes": used_int,
        "included_minutes": included_minutes,
        "usage_pct": usage_pct,
        "source": "billing_api",
        "source_label": "官方帳單",
        "plan": plan_name,
        "private_actions_repos": private_actions_repos,
        "top_repos": top_repos,
        "status": _quota_status(usage_pct),
    }


def _job_os_multiplier(jobs: list) -> int:
    """Infer GitHub Actions billing multiplier from job labels (0 for self-hosted)."""
    mults = []
    for job in jobs or []:
        labels = [str(l).lower() for l in (job.get("labels") or [])]
        runner_name = str(job.get("runner_name") or "").lower()
        if any("self-hosted" in l for l in labels) or "self-hosted" in runner_name:
            mults.append(0)
        elif any("macos" in l for l in labels):
            mults.append(10)
        elif any("windows" in l for l in labels):
            mults.append(2)
        else:
            mults.append(1)
    return max(mults) if mults else 1


def _estimate_billable_repo_minutes(session, full_name: str, month_start: str, max_pages: int = 10) -> int:
    """Estimate current-month billable GitHub-hosted minutes for a private repo."""
    runs = []
    for page in range(1, max_pages + 1):
        resp = session.get(
            f"https://api.github.com/repos/{full_name}/actions/runs"
            f"?created=%3E%3D{month_start}&status=completed&per_page=100&page={page}"
        )
        if resp.status_code != 200:
            break
        batch = resp.json().get("workflow_runs", [])
        runs.extend(batch)
        if len(batch) < 100:
            break

    wf_mult_cache = {}
    total_mins = 0
    for run in runs:
        if run.get("conclusion") == "skipped":
            continue
        wf_key = run.get("path") or str(run.get("workflow_id") or "")
        if wf_key not in wf_mult_cache:
            jobs_resp = session.get(
                f"https://api.github.com/repos/{full_name}/actions/runs/{run['id']}/jobs?per_page=30"
            )
            jobs = jobs_resp.json().get("jobs", []) if jobs_resp.status_code == 200 else []
            wf_mult_cache[wf_key] = _job_os_multiplier(jobs)
        mult = wf_mult_cache[wf_key]
        if mult == 0:
            continue
        start_s = run.get("run_started_at") or run.get("created_at")
        end_s = run.get("updated_at")
        if not start_s or not end_s:
            continue
        try:
            start_dt = datetime.fromisoformat(start_s.replace("Z", "+00:00"))
            end_dt = datetime.fromisoformat(end_s.replace("Z", "+00:00"))
        except ValueError:
            continue
        secs = (end_dt - start_dt).total_seconds()
        if secs <= 0:
            continue
        total_mins += max(1, math.ceil(secs / 60.0)) * mult
    return total_mins


def fetch_org_actions_quota(
    org_session,
    fallback_session,
    org: str,
    org_repos: list,
    now: datetime = None,
) -> dict:
    """Collect current-month Actions minutes for an org or personal account.

    1. Tries GitHub's official Enhanced Billing Usage API (/orgs/... or /users/...).
    2. Falls back to estimating GitHub-hosted runs on private repos when personal PATs
       lack the `user` billing scope (or reports 0 min immediately when public-only).
    """
    now = now or datetime.now(timezone.utc)
    month_str = now.strftime("%Y-%m")
    month_start = now.strftime("%Y-%m-01")
    billable_action_repos = [
        r for r in org_repos
        if r.get("is_private") and r.get("workflow_count", 0) > 0
    ]

    # Detect account type & plan name
    account_type = "User"
    plan_name = "free"
    sessions_to_try = [org_session]
    if fallback_session is not None and fallback_session is not org_session:
        sessions_to_try.append(fallback_session)

    for sess in sessions_to_try:
        try:
            resp = sess.get(f"https://api.github.com/orgs/{org}")
            if resp.status_code == 200:
                org_meta = resp.json()
                account_type = org_meta.get("type", "Organization")
                p = (org_meta.get("plan") or {}).get("name")
                if p:
                    plan_name = str(p).lower()
                break
        except Exception:
            pass

    included_minutes = PLAN_INCLUDED_MINUTES.get(plan_name, 2000)
    prefix = "orgs" if account_type == "Organization" else "users"
    usage_url = (
        f"https://api.github.com/{prefix}/{org}/settings/billing/usage"
        f"?year={now.year}&month={now.month}"
    )

    for sess in sessions_to_try:
        try:
            resp = sess.get(usage_url)
            if resp.status_code == 200:
                payload = resp.json()
                if "usageItems" in payload:
                    return _parse_billing_usage_items(
                        payload.get("usageItems", []),
                        included_minutes,
                        month_str,
                        plan_name,
                        len(billable_action_repos),
                    )
        except Exception:
            pass

    # Fallback: public-only accounts have 0 billable Actions minutes
    if not billable_action_repos:
        return {
            "month": month_str,
            "used_minutes": 0,
            "included_minutes": included_minutes,
            "usage_pct": 0.0,
            "source": "public_only",
            "source_label": "純公開庫",
            "plan": plan_name,
            "private_actions_repos": 0,
            "top_repos": [],
            "status": "ok",
        }

    # Fallback: estimate current-month GitHub-hosted minutes from private repo runs
    by_repo = {}
    for repo in billable_action_repos:
        full_name = repo["full_name"]
        try:
            mins = _estimate_billable_repo_minutes(org_session, full_name, month_start)
        except Exception:
            mins = 0
        if mins > 0:
            by_repo[repo.get("name") or full_name.split("/")[-1]] = mins

    used_int = sum(by_repo.values())
    usage_pct = round(used_int / included_minutes * 100, 1) if included_minutes > 0 else 0.0
    top_repos = [
        {"repo": name, "minutes": mins}
        for name, mins in sorted(by_repo.items(), key=lambda kv: (-kv[1], kv[0]))[:3]
    ]
    return {
        "month": month_str,
        "used_minutes": used_int,
        "included_minutes": included_minutes,
        "usage_pct": usage_pct,
        "source": "private_runs_estimate",
        "source_label": "私庫估算",
        "plan": plan_name,
        "private_actions_repos": len(billable_action_repos),
        "top_repos": top_repos,
        "status": _quota_status(usage_pct),
    }


def resolve_synology_portals(master_index_text: str = None) -> list:
    """Merge Deck Family NAS portals from repo-map/MASTER_INDEX.md with SYNOLOGY_PORTALS metadata."""
    portals = [dict(p) for p in SYNOLOGY_PORTALS]
    if not master_index_text:
        return portals
    try:
        if __package__:
            from .deck_family import entries as deck_entries
        else:
            from deck_family import entries as deck_entries
        parsed = deck_entries(master_index_text)
    except Exception:
        return portals

    by_repo = {p["repo"].lower(): p for p in portals}
    status_map = {"live": "built", "blocked": "errored"}
    for entry in parsed:
        url = entry.get("url") or ""
        if ".ts.net" not in url:
            continue
        slug = entry["slug"]
        mapped_status = status_map.get(entry.get("status"), "other")
        existing = by_repo.get(slug.lower())
        if existing is not None:
            existing["url"] = url
            existing["status"] = mapped_status
            existing.setdefault("deck", entry["name"])
            existing.setdefault("icon", entry.get("icon", "🗄️"))
        else:
            path_part = url.split(".ts.net", 1)[1].split("#", 1)[0]
            target = f"/web{path_part}" if path_part.startswith("/") else path_part
            new_portal = {
                "repo": slug,
                "deck": entry["name"],
                "icon": entry.get("icon", "🗄️"),
                "role": "NAS Web Station",
                "target": target,
                "url": url,
                "workflow": "data-deck-nas.yml",
                "workflow_repo": "ZhongZheng782/repo-map",
                "status": mapped_status,
                "visibility": "🔒 內網",
            }
            portals.append(new_portal)
            by_repo[slug.lower()] = new_portal
    return portals


def _fetch_master_index_text(session) -> str:
    """Best-effort fetch of ZhongZheng782/repo-map MASTER_INDEX.md for live NAS portal discovery."""
    try:
        resp = session.get("https://api.github.com/repos/ZhongZheng782/repo-map/contents/MASTER_INDEX.md")
        if resp.status_code == 200:
            content = resp.json().get("content", "")
            if content:
                return base64.b64decode(content).decode("utf-8")
    except Exception:
        pass
    return ""


def scan_ecosystem():
    token = get_github_token()
    session = create_session(token)
    # Per-account sessions so admin-only fields (security_and_analysis) are visible
    # when a repo's owner account differs from the default token's identity.
    org_sessions = {
        org: create_session(get_org_token(org, token))
        for org in TARGET_ORGS
    }

    synology_portals = resolve_synology_portals(_fetch_master_index_text(org_sessions.get("ZhongZheng782", session)))

    summary_data = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_repos": 0,
        "total_repos_with_actions": 0,
        "total_workflows": 0,
        "scheduled_telemetry": {
            "total_monitored_schedules": 0,
            "critical_consecutive_4_count": 0,
            "warning_consecutive_1_to_3_count": 0,
            "healthy_count": 0,
            "critical_alerts": [],
            "warning_alerts": [],
            "healthy_workflows": []
        },
        "pages_telemetry": {
            "total_sites": 0,
            "synology_portals": synology_portals,
            "total_portals": len(synology_portals),
            "built_sites": 0,
            "errored_sites": 0,
            "other_sites": 0,
            "sites": []
        },
        "security_telemetry": {
            "public_repo_count": 0,
            "private_repo_count": 0,
            "secret_scanning_enabled_count": 0,
            "push_protection_enabled_count": 0,
            "dependabot_updates_enabled_count": 0,
            "public_secret_scanning_enabled_count": 0,
            "public_push_protection_enabled_count": 0,
            "public_dependabot_updates_enabled_count": 0,
            "total_open_dependabot_alerts": 0,
            "dependabot_breakdown": {"critical": 0, "high": 0, "medium": 0, "low": 0},
            "total_open_codeql_alerts": 0,
            "codeql_breakdown": {"critical": 0, "high": 0, "medium": 0, "low": 0},
            "total_malware_alerts": 0,
            "repos_with_alerts": [],
            "repos_without_secret_scanning": [],
            "public_repos_without_dependabot_updates": [],
            "private_self_hosted_scan": {}
        },
        "runner_telemetry": {
            "total_annotation_count": 0,
            "affected_schedule_count": 0,
            "affected_repo_count": 0,
            "runner_env_annotation_count": 0,
            "runner_env_schedule_count": 0,
            "runner_env_repo_count": 0,
            "workflow_runtime_annotation_count": 0,
            "workflow_runtime_schedule_count": 0,
            "workflow_runtime_repo_count": 0,
            "message_groups": [],
            "runner_env_message_groups": [],
            "workflow_runtime_message_groups": [],
            "affected_schedules": []
        },
        "orgs": {}
    }

    # Step 1: Collect non-archived repos across all organizations
    all_repo_targets = []
    print(f"[*] Fetching active repository manifests across {len(TARGET_ORGS)} accounts...")
    for org in TARGET_ORGS:
        repos = fetch_org_repos(org_sessions.get(org, session), org)
        for r in repos:
            all_repo_targets.append((org, r))
        summary_data["orgs"][org] = {
            "total_repos": len(repos),
            "repos_with_actions": 0,
            "total_workflows": 0,
            "repos": []
        }
        summary_data["total_repos"] += len(repos)

    print(f"[*] Total active repositories to scan concurrently: {len(all_repo_targets)}")

    # Step 2: Parallel execution across all repos using ThreadPoolExecutor
    all_repo_results = []
    all_schedules = []

    with ThreadPoolExecutor(max_workers=5) as executor:
        future_map = {
            executor.submit(scan_single_repo, org_sessions.get(org, session), org, repo): (org, repo["full_name"])
            for org, repo in all_repo_targets
        }
        for future in as_completed(future_map):
            org, full_name = future_map[future]
            try:
                res = future.result()
                if res:
                    all_repo_results.append(res)
            except Exception as e:
                print(f"Warning: Failed scanning {full_name}: {e}", file=sys.stderr)

    # Step 3: Aggregate into summary structures
    for r in all_repo_results:
        org = r["org"]
        wf_count = r["workflow_count"]
        summary_data["total_workflows"] += wf_count
        summary_data["orgs"][org]["total_workflows"] += wf_count
        if wf_count > 0:
            summary_data["total_repos_with_actions"] += 1
            summary_data["orgs"][org]["repos_with_actions"] += 1

        all_schedules.extend(r.get("schedules", []))

        # Pages telemetry aggregation
        pg = r.get("pages", {})
        if pg.get("enabled"):
            st = pg.get("status")
            if st == "built":
                summary_data["pages_telemetry"]["built_sites"] += 1
            elif st == "errored":
                summary_data["pages_telemetry"]["errored_sites"] += 1
            else:
                summary_data["pages_telemetry"]["other_sites"] += 1

            summary_data["pages_telemetry"]["sites"].append({
                "org": org,
                "name": r["name"],
                "repo": r["full_name"],
                "url": pg.get("url"),
                "status": st,
                "build_type": pg.get("build_type"),
                "is_private": r.get("is_private", False)
            })

        # Security posture aggregation
        sec = r.get("security", {})
        is_priv = bool(r.get("is_private", False))
        if is_priv:
            summary_data["security_telemetry"]["private_repo_count"] += 1
        else:
            summary_data["security_telemetry"]["public_repo_count"] += 1

        if sec.get("secret_scanning") == "enabled":
            summary_data["security_telemetry"]["secret_scanning_enabled_count"] += 1
            if not is_priv:
                summary_data["security_telemetry"]["public_secret_scanning_enabled_count"] += 1
        else:
            summary_data["security_telemetry"]["repos_without_secret_scanning"].append({
                "repo": r["full_name"],
                "org": org,
                "is_private": is_priv,
                "html_url": r.get("html_url") or f"https://github.com/{r['full_name']}",
                "secret_scanning": sec.get("secret_scanning", "disabled"),
                "push_protection": sec.get("push_protection", "disabled"),
                "dependabot_updates": sec.get("dependabot_updates", "disabled"),
            })

        if sec.get("push_protection") == "enabled":
            summary_data["security_telemetry"]["push_protection_enabled_count"] += 1
            if not is_priv:
                summary_data["security_telemetry"]["public_push_protection_enabled_count"] += 1

        if sec.get("dependabot_updates") == "enabled":
            summary_data["security_telemetry"]["dependabot_updates_enabled_count"] += 1
            if not is_priv:
                summary_data["security_telemetry"]["public_dependabot_updates_enabled_count"] += 1
        elif not is_priv:
            summary_data["security_telemetry"]["public_repos_without_dependabot_updates"].append({
                "repo": r["full_name"],
                "org": org,
                "html_url": r.get("html_url") or f"https://github.com/{r['full_name']}",
            })

        # Alerts aggregation
        alerts = r.get("alerts", {})
        dep = alerts.get("dependabot", {})
        code = alerts.get("code_scanning", {})
        mal = alerts.get("malware", {})

        dep_tot = dep.get("total", 0)
        code_tot = code.get("total", 0)
        mal_tot = mal.get("total", 0)

        if dep_tot > 0:
            summary_data["security_telemetry"]["total_open_dependabot_alerts"] += dep_tot
            for k in ["critical", "high", "medium", "low"]:
                summary_data["security_telemetry"]["dependabot_breakdown"][k] += dep.get(k, 0)

        if code_tot > 0:
            summary_data["security_telemetry"]["total_open_codeql_alerts"] += code_tot
            for k in ["critical", "high", "medium", "low"]:
                summary_data["security_telemetry"]["codeql_breakdown"][k] += code.get(k, 0)

        if mal_tot > 0:
            summary_data["security_telemetry"]["total_malware_alerts"] += mal_tot

        if dep_tot > 0 or code_tot > 0 or mal_tot > 0:
            summary_data["security_telemetry"]["repos_with_alerts"].append({
                "repo": r["full_name"],
                "org": org,
                "is_private": r.get("is_private", False),
                "dependabot_total": dep_tot,
                "dependabot_breakdown": {k: dep.get(k, 0) for k in ["critical", "high", "medium", "low"]},
                "dependabot_items": dep.get("items", []),
                "codeql_total": code_tot,
                "codeql_breakdown": {k: code.get(k, 0) for k in ["critical", "high", "medium", "low"]},
                "codeql_items": code.get("items", []),
                "malware_total": mal_tot,
                "malware_items": mal.get("items", [])
            })

        # Insert repo into org list
        summary_data["orgs"][org]["repos"].append(r)

    # Sort repos within each org by workflow count descending
    for org in TARGET_ORGS:
        summary_data["orgs"][org]["repos"].sort(key=lambda x: (-x["workflow_count"], x["name"].lower()))

    # Sort Pages sites by status then repo name
    summary_data["pages_telemetry"]["sites"].sort(key=lambda x: (0 if x["status"] == "errored" else (1 if x["status"] == "built" else 2), x["repo"].lower()))
    summary_data["pages_telemetry"]["total_sites"] = len(summary_data["pages_telemetry"]["sites"])
    summary_data["pages_telemetry"]["total_portals"] = summary_data["pages_telemetry"]["total_sites"] + len(synology_portals)
    summary_data["pages_telemetry"]["status_counts"] = portal_status_counts(summary_data["pages_telemetry"])

    # Sort repos with alerts by total alerts descending
    summary_data["security_telemetry"]["repos_with_alerts"].sort(
        key=lambda x: (-(x["dependabot_total"] + x["codeql_total"] + x["malware_total"]), x["repo"].lower())
    )
    summary_data["security_telemetry"]["repos_without_secret_scanning"].sort(
        key=lambda x: (1 if x["is_private"] else 0, x["repo"].lower())
    )
    summary_data["security_telemetry"]["public_repos_without_dependabot_updates"].sort(
        key=lambda x: x["repo"].lower()
    )

    # Fetch sanitized private-repo Gitleaks + Trivy summary from wenchiehlee/SecureRepoGuard
    try:
        srg_resp = session.get(
            "https://api.github.com/repos/wenchiehlee/SecureRepoGuard/contents/data/private_security_summary.json",
            timeout=20,
        )
        if srg_resp.status_code == 200:
            raw_b64 = (srg_resp.json() or {}).get("content", "")
            if raw_b64:
                srg_data = json.loads(base64.b64decode(raw_b64).decode("utf-8"))
                summary_data["security_telemetry"]["private_self_hosted_scan"] = srg_data
                srg_repos = srg_data.get("repos") or {}
                for item in summary_data["security_telemetry"]["repos_without_secret_scanning"]:
                    if item["repo"] in srg_repos:
                        item["self_hosted_scan"] = srg_repos[item["repo"]]
                for odata in summary_data["orgs"].values():
                    for repo_obj in odata.get("repos", []):
                        if repo_obj["full_name"] in srg_repos:
                            repo_obj["self_hosted_scan"] = srg_repos[repo_obj["full_name"]]
                print(
                    f"[*] Loaded SecureRepoGuard private scan summary: "
                    f"{srg_data.get('scanned_count', 0)}/{srg_data.get('total_private_repos', 0)} private repos"
                )
    except Exception as exc:
        print(f"Warning: Could not load SecureRepoGuard private scan summary: {exc}", file=sys.stderr)

    # Fetch and AES-256-GCM encrypt SecureRepoGuard's detailed private report
    # using PRIVATE_REPORT_TOKEN (stored in local .env / GitHub Actions secrets)
    try:
        try:
            from encrypt_private_report import fetch_and_encrypt_private_report
        except ImportError:
            from scripts.encrypt_private_report import fetch_and_encrypt_private_report
        fetch_and_encrypt_private_report(session=session)
    except Exception as exc:
        print(f"Warning: Could not refresh encrypted private security report: {exc}", file=sys.stderr)

    # Process schedule health data
    all_schedules.sort(key=lambda x: (-x["consecutive_failures"], x["repo"], x["file"]))
    for item in all_schedules:
        cf = item["consecutive_failures"]
        if cf >= 4:
            summary_data["scheduled_telemetry"]["critical_alerts"].append(item)
        elif cf >= 1:
            summary_data["scheduled_telemetry"]["warning_alerts"].append(item)
        else:
            summary_data["scheduled_telemetry"]["healthy_workflows"].append(item)

    summary_data["scheduled_telemetry"]["total_monitored_schedules"] = len(all_schedules)
    summary_data["scheduled_telemetry"]["critical_consecutive_4_count"] = len(summary_data["scheduled_telemetry"]["critical_alerts"])
    summary_data["scheduled_telemetry"]["warning_consecutive_1_to_3_count"] = len(summary_data["scheduled_telemetry"]["warning_alerts"])
    summary_data["scheduled_telemetry"]["healthy_count"] = len(summary_data["scheduled_telemetry"]["healthy_workflows"])

    # Runner / Job annotations telemetry collected from the latest run of each
    # monitored scheduled workflow, separated into:
    #   - runner_env: GitHub Actions runner/action environment notices (Node.js deprecation,
    #     runner image migration, setup-python/setup-uv/cache action config warnings)
    #   - workflow_runtime: application/script runtime failures & business warnings
    RUNNER_ENV_KEYWORDS = (
        "node.js ",
        "deprecation-of-node-",
        "forced to run on node.js",
        "ubuntu-latest label will migrate",
        "runner-images/issues",
        "the `python-version` input is not set",
        "no file matched to [",
        "set-output command is deprecated",
        "save-state command is deprecated",
        "actions_allow_use_unsecure_node_version",
    )

    def classify_annotation(msg: str) -> str:
        low = (msg or "").lower()
        return "runner_env" if any(k in low for k in RUNNER_ENV_KEYWORDS) else "workflow_runtime"

    message_groups = {}
    affected_repos = set()
    env_repos = set()
    env_schedules = set()
    runtime_repos = set()
    runtime_schedules = set()

    for item in all_schedules:
        anns = item.get("annotations") or []
        if not anns:
            continue
        sched_key = (item["repo"], item["file"])
        affected_repos.add(item["repo"])
        enriched_anns = []
        for ann in anns:
            msg = ann.get("message", "")
            cat = classify_annotation(msg)
            enriched = dict(ann, category=cat)
            enriched_anns.append(enriched)

            summary_data["runner_telemetry"]["total_annotation_count"] += 1
            if cat == "runner_env":
                summary_data["runner_telemetry"]["runner_env_annotation_count"] += 1
                env_repos.add(item["repo"])
                env_schedules.add(sched_key)
            else:
                summary_data["runner_telemetry"]["workflow_runtime_annotation_count"] += 1
                runtime_repos.add(item["repo"])
                runtime_schedules.add(sched_key)

            group = message_groups.setdefault(
                msg,
                {"level": ann.get("level"), "category": cat, "message": msg, "count": 0, "repos": set()},
            )
            group["count"] += 1
            group["repos"].add(item["repo"])

        summary_data["runner_telemetry"]["affected_schedules"].append({
            "repo": item["repo"],
            "workflow_name": item["workflow_name"],
            "file": item["file"],
            "latest_run_url": item.get("latest_run_url"),
            "annotations": enriched_anns
        })

    all_groups_sorted = sorted(
        [
            {
                "level": g["level"],
                "category": g["category"],
                "message": g["message"],
                "count": g["count"],
                "repos": sorted(g["repos"]),
            }
            for g in message_groups.values()
        ],
        key=lambda g: (-g["count"], g["message"]),
    )

    rt = summary_data["runner_telemetry"]
    rt["affected_schedule_count"] = len(rt["affected_schedules"])
    rt["affected_repo_count"] = len(affected_repos)
    rt["runner_env_schedule_count"] = len(env_schedules)
    rt["runner_env_repo_count"] = len(env_repos)
    rt["workflow_runtime_schedule_count"] = len(runtime_schedules)
    rt["workflow_runtime_repo_count"] = len(runtime_repos)
    rt["message_groups"] = all_groups_sorted
    rt["runner_env_message_groups"] = [g for g in all_groups_sorted if g["category"] == "runner_env"]
    summary_data["runner_telemetry"]["workflow_runtime_message_groups"] = [g for g in all_groups_sorted if g["category"] != "runner_env"]

    # Step 4: Collect current-month GitHub Actions quota per org/account
    now_utc = datetime.now(timezone.utc)
    month_str = now_utc.strftime("%Y-%m")
    total_used_minutes = 0
    accounts_over_warn = 0
    accounts_over_crit = 0
    print(f"[*] Fetching {month_str} GitHub Actions quota across {len(TARGET_ORGS)} accounts...")
    for org in TARGET_ORGS:
        org_repos = summary_data["orgs"][org]["repos"]
        quota = fetch_org_actions_quota(
            org_sessions.get(org, session),
            session,
            org,
            org_repos,
            now=now_utc,
        )
        summary_data["orgs"][org]["actions_quota"] = quota
        total_used_minutes += quota["used_minutes"]
        if quota["status"] == "crit":
            accounts_over_crit += 1
        elif quota["status"] == "warn":
            accounts_over_warn += 1
        print(
            f"    - {org}: {quota['used_minutes']:,}/{quota['included_minutes']:,} min "
            f"({quota['usage_pct']}%, {quota['source_label']})"
        )
    summary_data["quota_telemetry"] = {
        "month": month_str,
        "total_used_minutes": total_used_minutes,
        "accounts_over_warn": accounts_over_warn,
        "accounts_over_crit": accounts_over_crit,
    }

    if __package__:
        from .document_readiness import Inventory, report
    else:
        from document_readiness import Inventory, report
    root = Path(__file__).resolve().parents[1]
    previous = root / "data" / "pipeline_summary.json"
    history = []
    if previous.exists():
        history = json.loads(previous.read_text()).get("documents", {}).get("history", [])
    exemptions = json.loads((root / "scripts/document_exemptions.json").read_text())
    inventory = Inventory(org_sessions, all_repo_targets)
    summary_data["documents"] = report(
        inventory, history, os.getenv("PRIVATE_REPORT_TOKEN", "").strip(), exemptions)
    return summary_data

def generate_markdown(data) -> str:
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    sch = data["scheduled_telemetry"]
    pg = data.get("pages_telemetry", {})
    sec = data.get("security_telemetry", {})
    status_counts = pg.get("status_counts") or portal_status_counts(pg)
    normal_portals = status_counts["normal"]
    errored_portals = status_counts["errored"]
    other_portals = status_counts["other"]
    ns_quartet = f"{data['total_workflows']} / {data['total_repos_with_actions']} / {sch['critical_consecutive_4_count']} / {sch['warning_consecutive_1_to_3_count']}"
    
    lines = [
        f"<!-- PIPELINE_SUMMARY_START -->",
        f"## 🌐 全域工作流程、發布門戶與資安遙測統計 (Ecosystem Telemetry)",
        f"",
        f"> **全域統計**：涵蓋 **{len(TARGET_ORGS)} 大核心組織**，共有 **{data['total_repos']} 個活躍儲存庫**（排除已封存庫），其中 **{data['total_repos_with_actions']} 個儲存庫** 具備自動化工作流，累計運行 **{data['total_workflows']} 個工作流程 YAML 檔案**、**{pg.get('total_portals', pg.get('total_sites', 0))} 個發布門戶（GitHub Pages {pg.get('total_sites', 0)} + Synology {len(pg.get('synology_portals', []))}）**，以及 **{sec.get('secret_scanning_enabled_count', 0)} 個啟用全方位資安防護庫**。（自動掃描更新於：`{now_utc}`）",
        f">",
        f"> 🎯 **北極星核心維運指標 (North Star Quartet)**：**`{ns_quartet}`**（**{data['total_workflows']}** 個工作流程 YAML · **{data['total_repos_with_actions']}** 個活躍 Actions 庫 · **{sch['critical_consecutive_4_count']}** 個嚴重警報 · **{sch['warning_consecutive_1_to_3_count']}** 個異常警告）",
        f"",
        f"### 📊 組織工作流程、Pages 與資安分佈總覽",
        f"",
        f"| 組織 / 帳號 (`Owner`) | 活躍儲存庫數 | 具備 Actions 的 Repo | 工作流程 YAML 數 | Pages 發布站點 | 資安防護啟用庫 | 待處置警報總數 | 本月 Actions 額度 |",
        f"|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|",
    ]

    qt = data.get("quota_telemetry", {})
    for org in TARGET_ORGS:
        o = data["orgs"][org]
        # Count pages & security for org
        org_pages = sum(1 for r in o["repos"] if r.get("pages", {}).get("enabled"))
        org_sec = sum(1 for r in o["repos"] if r.get("security", {}).get("secret_scanning") == "enabled")
        org_alerts = sum(r.get("alerts", {}).get("dependabot", {}).get("total", 0) + r.get("alerts", {}).get("code_scanning", {}).get("total", 0) for r in o["repos"])
        alert_str = f"**{org_alerts}**" if org_alerts > 0 else "0"
        aq = o.get("actions_quota")
        if aq:
            q_used = aq.get("used_minutes", 0)
            q_inc = aq.get("included_minutes", 2000)
            q_pct = aq.get("usage_pct", 0.0)
            q_src = aq.get("source", "")
            q_st = aq.get("status", "ok")
            icon = "🚨 " if q_st == "crit" else ("⚠️ " if q_st == "warn" else "")
            if q_src == "public_only":
                quota_str = f"0 / {q_inc:,} 分（純公開）"
            elif q_src == "private_runs_estimate":
                quota_str = f"{icon}≈ {q_used:,} / {q_inc:,} 分 ({q_pct}%)"
            else:
                quota_str = f"{icon}{q_used:,} / {q_inc:,} 分 ({q_pct}%)"
        else:
            quota_str = "-"
        lines.append(f"| [`{org}`](https://github.com/{org}) | {o['total_repos']} | {o['repos_with_actions']} | **{o['total_workflows']}** | {org_pages} | {org_sec} | {alert_str} | {quota_str} |")

    tot_alerts = sec.get("total_open_dependabot_alerts", 0) + sec.get("total_open_codeql_alerts", 0)
    tot_quota_mins = qt.get("total_used_minutes")
    tot_quota_month = qt.get("month", "")
    tot_quota_str = f"**{tot_quota_mins:,} 分（{tot_quota_month}）**" if tot_quota_mins is not None else "-"
    lines.append(f"| **全域總計** | **{data['total_repos']}** | **{data['total_repos_with_actions']}** | **{data['total_workflows']} 個 YAML** | **{pg.get('total_portals', pg.get('total_sites', 0))} 門戶（Pages {pg.get('total_sites', 0)} + Synology {len(pg.get('synology_portals', []))}）** | **{sec.get('secret_scanning_enabled_count', 0)} 庫** | **{tot_alerts} 處** | {tot_quota_str} |")
    lines.append("")
    lines.append("---")
    lines.append("")

    # --- SECTION: SCHEDULED CONSECUTIVE FAILURES ---
    lines.append(f"### 🚨 常態排程健康度與連續失敗監測 (Scheduled Consecutive Failures)")
    lines.append("")
    lines.append(f"- **常態排程監測總數**：`{sch['total_monitored_schedules']}` 個工作流程")
    lines.append(f"- **🚨 嚴重警報（連續失敗 ≥ 4 次）**：`{sch['critical_consecutive_4_count']}` 個")
    lines.append(f"- **⚠️ 異常警告（連續失敗 1~3 次）**：`{sch['warning_consecutive_1_to_3_count']}` 個")
    lines.append(f"- **🟢 正常運行（最新一次執行成功）**：`{sch['healthy_count']}` 個")
    lines.append("- **恢復判定**：排程 workflow 的排程、push 或手動執行中，較新的成功會清除先前連續失敗。")
    lines.append("")

    if sch["critical_consecutive_4_count"] > 0:
        lines.append("#### 🔴 嚴重警報：常態排程連續失敗 ≥ 4 次清單")
        lines.append("")
        lines.append("| # | 儲存庫 | 工作流程名稱 | YAML 檔案 | 連續失敗次數 | 最近 4 次結果（含 push/手動） | 最新失敗時間 | 執行日誌 |")
        lines.append("|---|---|---|---|:---:|:---:|---|:---:|")
        for idx, item in enumerate(sch["critical_alerts"], 1):
            repo_link = f"[{item['repo']}](https://github.com/{item['repo']})"
            run_link = f"[Run ↗]({item['latest_run_url']})" if item.get("latest_run_url") else "-"
            lines.append(f"| {idx} | {repo_link} | {item['workflow_name']} | `{item['file']}` | **{item['consecutive_failures']} 次** | `{item['recent_4_icons']}` | `{item['latest_run_at'][:19]}` | {run_link} |")
        lines.append("")

    if sch["warning_consecutive_1_to_3_count"] > 0:
        lines.append("#### 🟡 異常警告：常態排程最新一次失敗（連續失敗 1~3 次）")
        lines.append("")
        lines.append("| # | 儲存庫 | 工作流程名稱 | YAML 檔案 | 連續失敗次數 | 最近 4 次結果（含 push/手動） | 最新失敗時間 | 執行日誌 |")
        lines.append("|---|---|---|---|:---:|:---:|---|:---:|")
        for idx, item in enumerate(sch["warning_alerts"], 1):
            repo_link = f"[{item['repo']}](https://github.com/{item['repo']})"
            run_link = f"[Run ↗]({item['latest_run_url']})" if item.get("latest_run_url") else "-"
            lines.append(f"| {idx} | {repo_link} | {item['workflow_name']} | `{item['file']}` | **{item['consecutive_failures']} 次** | `{item['recent_4_icons']}` | `{item['latest_run_at'][:19]}` | {run_link} |")
        lines.append("")

    if sch["critical_consecutive_4_count"] == 0 and sch["warning_consecutive_1_to_3_count"] == 0:
        lines.append("> ✅ **目前全域常態排程工作流程運作狀態良好，無任何連續失敗管道。**")
        lines.append("")

    # --- SECTION: RUNNER / ACTIONS ANNOTATIONS (Split: Runner Env vs Workflow Runtime) ---
    rt = data.get("runner_telemetry", {})
    env_groups = rt.get("runner_env_message_groups")
    runtime_groups = rt.get("workflow_runtime_message_groups")
    if env_groups is None or runtime_groups is None:
        env_groups = rt.get("message_groups", [])
        runtime_groups = []

    lines.append("#### ⚙️ Runner 環境告警（Node.js 棄用 / Runner 映像 / Action 設定）")
    lines.append("")
    lines.append(
        f"- **Runner 環境告警**：`{rt.get('runner_env_annotation_count', len(env_groups))}` 筆，"
        f"影響 `{rt.get('runner_env_repo_count', 0)}` 個儲存庫 / `{rt.get('runner_env_schedule_count', 0)}` 個排程工作流程"
    )
    lines.append("")
    if env_groups:
        lines.append("| # | 告警等級 | 訊息內容 | 出現次數 | 受影響儲存庫數 |")
        lines.append("|---|:---:|---|:---:|:---:|")
        for idx, g in enumerate(env_groups, 1):
            level_icon = {"warning": "⚠️", "failure": "🔴", "notice": "ℹ️"}.get(g.get("level"), "ℹ️")
            lines.append(f"| {idx} | {level_icon} {g.get('level')} | {g.get('message')} | {g.get('count')} | {len(g.get('repos', []))} |")
        lines.append("")
    else:
        lines.append("> ✅ **常態排程最新一次執行中未偵測到任何 Runner 環境告警。**")
        lines.append("")

    lines.append("#### 📋 腳本執行告警與失敗（工作流程執行期 Job Annotations）")
    lines.append("")
    lines.append(
        f"- **腳本執行告警／失敗**：`{rt.get('workflow_runtime_annotation_count', 0)}` 筆，"
        f"影響 `{rt.get('workflow_runtime_repo_count', 0)}` 個儲存庫 / `{rt.get('workflow_runtime_schedule_count', 0)}` 個排程工作流程"
    )
    lines.append("")
    if runtime_groups:
        lines.append("| # | 告警等級 | 訊息內容 | 出現次數 | 受影響儲存庫數 |")
        lines.append("|---|:---:|---|:---:|:---:|")
        for idx, g in enumerate(runtime_groups, 1):
            level_icon = {"warning": "⚠️", "failure": "🔴", "notice": "ℹ️"}.get(g.get("level"), "ℹ️")
            lines.append(f"| {idx} | {level_icon} {g.get('level')} | {g.get('message')} | {g.get('count')} | {len(g.get('repos', []))} |")
        lines.append("")
    else:
        lines.append("> ✅ **常態排程最新一次執行中未偵測到任何腳本執行期告警或失敗。**")
        lines.append("")

    lines.append("---")
    lines.append("")

    # --- SECTION: GITHUB PAGES DEPLOYMENTS ---
    lines.append(f"### 🌐 線上發布門戶觀測 (Deployment Portals)")
    lines.append("")
    lines.append(f"- **門戶站點總數**：`{pg.get('total_portals', pg.get('total_sites', 0))}`（GitHub Pages `{pg.get('total_sites', 0)}` + Synology `{len(pg.get('synology_portals', []))}`）")
    lines.append(f"- **GitHub Pages 站點數**：`{pg.get('total_sites', 0)}` 個")
    lines.append(f"- **🟢 正常發布門戶**：`{normal_portals}` 個（全部 Pages + Synology）")
    lines.append(f"- **🔴 建置異常 (`errored`)**：`{errored_portals}` 個")
    lines.append(f"- **⚪ 進行中/待部署 (`other`)**：`{other_portals}` 個")
    lines.append("")
    lines.append(f"#### 🌐 線上發布站點清單（{pg.get('total_portals', pg.get('total_sites', 0))}）")
    lines.append("")
    lines.append("| # | 發布平台 | 組織 / 儲存庫 | UX 意象與定位 (UX-Deck) | 線上網址 / 部署目標 | 發布狀態 | 部署流程 | 可見性 |")
    lines.append("|---:|---|---|---|---|:---:|:---:|:---:|")

    status_icon_map = {"built": "🟢 正常 (built)", "errored": "🔴 異常 (errored)"}
    for idx, s in enumerate(pg.get("sites", []), 1):
        st_icon = status_icon_map.get(s["status"], f"⚪ {s['status']}")
        url_link = f"[{s['url']}]({s['url']})" if s.get("url") else "*(未生成網址)*"
        repo_link = f"[{s['repo']}](https://github.com/{s['repo']})"
        vis = "🔒 私有" if s.get("is_private") else "🌍 公開"
        ux_meta = UX_DECK_REGISTRY.get(s["repo"], {"symbol": "🌐", "name": "線上站點", "role": "GitHub Pages 門戶"})
        ux_display = f"{ux_meta['symbol']} {ux_meta['name']} (`{ux_meta['role']}`)"
        lines.append(f"| {idx} | GitHub Pages | {repo_link} | {ux_display} | {url_link} | {st_icon} | `{s.get('build_type', 'legacy')}` | {vis} |")

    lines.append("")
    for idx, portal in enumerate(pg.get("synology_portals", []), len(pg.get("sites", [])) + 1):
        repo_link = f"[{portal['repo']}](https://github.com/{portal['repo']})"
        portal_target = f"[{portal['url']}]({portal['url']}) · `{portal['target']}`" if portal.get("url") else f"`{portal['target']}`"
        visibility = portal.get("visibility", "🔒 內網")
        portal_status = {"built": "🟢 正常發布", "errored": "🔴 建置異常"}.get(portal.get("status", "built"), "⚪ 待部署/初始")
        deck_label = f"{portal.get('icon', '🗄️')} {portal.get('deck', 'Synology 門戶')} (`{portal.get('role', 'NAS Web Station')}`)"
        lines.append(f"| {idx} | Synology Web Station | {repo_link} | {deck_label} | {portal_target} | {portal_status} | `{portal['workflow']}` | {visibility} |")
    lines.append("")

    lines.append("")
    lines.append("---")
    lines.append("")

    # --- SECTION: SECURITY POSTURE, DEPENDABOT & CODE QUALITY ---
    dep_bd = sec.get("dependabot_breakdown", {})
    code_bd = sec.get("codeql_breakdown", {})
    pub_cnt = sec.get("public_repo_count", 0)
    priv_cnt = sec.get("private_repo_count", 0)
    pub_ss = sec.get("public_secret_scanning_enabled_count", sec.get("secret_scanning_enabled_count", 0))
    pub_dep_upd = sec.get("public_dependabot_updates_enabled_count", sec.get("dependabot_updates_enabled_count", 0))
    lines.append(f"### 🛡️ 全域資安防護、Dependabot 與代碼品質觀測 (Security Posture & Code Quality)")
    lines.append("")
    lines.append(f"- **秘密掃描防護 (Secret Scanning)**：`{pub_ss} / {pub_cnt}` Public 庫啟用（總計 `{sec.get('secret_scanning_enabled_count', 0)}` 庫；另 `{priv_cnt}` 個 Private 庫需 GHAS 付費授權）")
    lines.append(f"- **阻擋推送防護 (Push Protection)**：`{sec.get('push_protection_enabled_count', 0)}` 個儲存庫啟用")
    lines.append(f"- **Dependabot 自動安全修正**：`{sec.get('dependabot_updates_enabled_count', 0)}` 個儲存庫啟用（Public `{pub_dep_upd} / {pub_cnt}` · Private `{sec.get('dependabot_updates_enabled_count', 0) - pub_dep_upd} / {priv_cnt}`）")
    srg = sec.get("private_self_hosted_scan") or {}
    if srg.get("scanned_count"):
        lines.append(
            f"- **Private 庫自建掃描 (SecureRepoGuard · {' + '.join(srg.get('scanners', ['gitleaks', 'trivy']))})**："
            f"`{srg.get('scanned_count', 0)} / {srg.get('total_private_repos', priv_cnt)}` Private 庫已覆蓋"
            f"（秘密外洩 `{srg.get('total_secret_findings', 0)}` 處 · Trivy 高/危漏洞 `{srg.get('total_trivy_vuln_critical', 0)}` Crit / `{srg.get('total_trivy_vuln_high', 0)}` High · 設定風險 `{srg.get('total_trivy_misconfig_high_crit', 0)}` 處）"
        )
    lines.append(f"- **Dependabot 待修復警報**：`{sec.get('total_open_dependabot_alerts', 0)}` 處（🔴 {dep_bd.get('critical', 0)} 嚴重 · 🟠 {dep_bd.get('high', 0)} 高度 · 🟡 {dep_bd.get('medium', 0)} 中度 · 🔵 {dep_bd.get('low', 0)} 低度）")
    lines.append(f"- **CodeQL 代碼品質與安全漏洞**：`{sec.get('total_open_codeql_alerts', 0)}` 處（🔴 {code_bd.get('critical', 0)} 嚴重 · 🟠 {code_bd.get('high', 0)} 高度 · 🟡 {code_bd.get('medium', 0)} 中度 · 🔵 {code_bd.get('low', 0)} 低度）")
    lines.append(f"- **惡意代碼與外洩警報 (Malware / Leaks)**：`{sec.get('total_malware_alerts', 0)}` 處")
    lines.append("")

    repos_with_alerts = sec.get("repos_with_alerts", [])
    if repos_with_alerts:
        lines.append("#### ⚠️ 待處置資安警報與代碼品質儲存庫清單")
        lines.append("")
        lines.append("| # | 組織 / 儲存庫 | Dependabot 警報 | CodeQL 漏洞 | 惡意代碼 | 嚴重等級分佈 (Crit/High/Med/Low) | 安全儀表板直達 |")
        lines.append("|---|---|:---:|:---:|:---:|---|:---:|")
        for idx, ra in enumerate(repos_with_alerts, 1):
            repo_link = f"[{ra['repo']}](https://github.com/{ra['repo']})"
            dep_cnt = f"**{ra['dependabot_total']}**" if ra['dependabot_total'] > 0 else "0"
            code_cnt = f"**{ra['codeql_total']}**" if ra['codeql_total'] > 0 else "0"
            mal_cnt = f"**{ra['malware_total']}**" if ra['malware_total'] > 0 else "0"
            
            # Combine breakdown
            crit_tot = ra["dependabot_breakdown"].get("critical", 0) + ra["codeql_breakdown"].get("critical", 0)
            high_tot = ra["dependabot_breakdown"].get("high", 0) + ra["codeql_breakdown"].get("high", 0)
            med_tot = ra["dependabot_breakdown"].get("medium", 0) + ra["codeql_breakdown"].get("medium", 0)
            low_tot = ra["dependabot_breakdown"].get("low", 0) + ra["codeql_breakdown"].get("low", 0)
            breakdown_str = f"🔴 {crit_tot} · 🟠 {high_tot} · 🟡 {med_tot} · 🔵 {low_tot}"
            
            sec_url = f"[Security ↗](https://github.com/{ra['repo']}/security)"
            lines.append(f"| {idx} | {repo_link} | {dep_cnt} | {code_cnt} | {mal_cnt} | `{breakdown_str}` | {sec_url} |")
        lines.append("")
    else:
        lines.append("> ✅ **目前全域所有活躍儲存庫無任何待處置安全漏洞或品質警報。**")
        lines.append("")

    # Private Repo Security Review (SecureRepoGuard: Gitleaks + Trivy)
    srg_repos_md = srg.get("repos") or {}
    if srg_repos_md:
        priv_findings_md = []
        for rname, rinfo in srg_repos_md.items():
            sc = rinfo.get("secret_findings_total", 0)
            tv = rinfo.get("trivy_vuln") or {}
            tm = rinfo.get("trivy_misconfig") or {}
            vc, vh = tv.get("critical", 0), tv.get("high", 0)
            mc = tm.get("critical", 0) + tm.get("high", 0)
            if sc > 0 or vc > 0 or vh > 0 or mc > 0:
                priv_findings_md.append((rname, sc, vc, vh, mc, rinfo))
        priv_findings_md.sort(key=lambda x: (-x[1], -x[2], -x[3], -x[4], x[0].lower()))
        lines.append(f"#### 🔒 Private 庫資安審查（SecureRepoGuard · Gitleaks + Trivy · {srg.get('scanned_count', 0)}/{srg.get('total_private_repos', 0)} 庫已掃描）")
        lines.append("")
        if priv_findings_md:
            lines.append("| # | Private 儲存庫 | Gitleaks / 秘密 | Trivy 漏洞 (C/H/M/L) | Trivy 設定 (C/H) | 詳細報告 |")
            lines.append("|---|---|:---:|:---:|:---:|:---:|")
            for idx, (rname, sc, vc, vh, mc, rinfo) in enumerate(priv_findings_md, 1):
                tv = rinfo.get("trivy_vuln") or {}
                tm = rinfo.get("trivy_misconfig") or {}
                sec_col = f"🔑 **{sc}**" if sc > 0 else "0"
                vuln_col = f"`{tv.get('critical',0)}/{tv.get('high',0)}/{tv.get('medium',0)}/{tv.get('low',0)}`"
                misc_col = f"`{tm.get('critical',0)}/{tm.get('high',0)}`"
                repo_q = quote(rname, safe="/")
                lines.append(
                    f"| {idx} | [{rname}](https://github.com/{rname}) | {sec_col} | {vuln_col} | {misc_col} | "
                    f"[🔐 私庫報告 ↗](https://wenchiehlee.github.io/Pipeline-Deck/private-report.html?repo={repo_q}) |"
                )
            lines.append("")
        else:
            lines.append("> ✅ **所有已掃描 Private 庫均無疑似秘密外洩或高/危漏洞。**")
            lines.append("")

    lines.append("---")
    lines.append("")

    # --- SECTION: ORGANIZATIONAL BREAKDOWN ---
    for org in TARGET_ORGS:
        o = data["orgs"][org]
        lines.append(f"### 📁 `{org}` ({o['repos_with_actions']} 個 Repo · 共 {o['total_workflows']} 個 YAML)")
        lines.append("")
        lines.append("| # | 儲存庫名稱 | YAML 數 | Pages 狀態 | 資安防護 | 待處置警報 | 工作流程 YAML 清單 |")
        lines.append("|---|---|:---:|:---:|:---:|:---:|---|")
        
        active_repos = [r for r in o["repos"] if r["workflow_count"] > 0]
        for idx, r in enumerate(active_repos, 1):
            wf_links = ", ".join([f"`{wf}`" for wf in r["workflows"]])
            repo_link = f"[{r['name']}]({r['html_url']})"
            
            pg_status = "-"
            if r.get("pages", {}).get("enabled"):
                st = r.get("pages", {}).get("status", "enabled")
                pg_url = r.get("pages", {}).get("url")
                pg_status = f"[🟢 {st}]({pg_url})" if (pg_url and st == "built") else (f"[🔴 {st}]({pg_url})" if pg_url else f"⚪ {st}")
                
            sec_status = "🛡️ 啟用" if r.get("security", {}).get("secret_scanning") == "enabled" else "⚪ 預設"
            
            dep_cnt = r.get("alerts", {}).get("dependabot", {}).get("total", 0)
            code_cnt = r.get("alerts", {}).get("code_scanning", {}).get("total", 0)
            tot_a = dep_cnt + code_cnt
            alert_badge = f"⚠️ **{tot_a}**" if tot_a > 0 else "0"
            
            lines.append(f"| {idx} | {repo_link} | **{r['workflow_count']}** | {pg_status} | {sec_status} | {alert_badge} | {wf_links} |")
        
        inactive_count = o["total_repos"] - len(active_repos)
        if inactive_count > 0:
            lines.append(f"| - | *其餘 {inactive_count} 個 Repo* | 0 | - | - | - | *(無 Actions)* |")
        elif o["total_repos"] == 0:
            lines.append(f"| - | *(目前尚無儲存庫)* | 0 | - | - | - | - |")
        lines.append("")

    lines.append("<!-- PIPELINE_SUMMARY_END -->")
    return "\n".join(lines)

def update_readme(md_content: str, readme_path: Path):
    if not readme_path.exists():
        return
    text = readme_path.read_text(encoding="utf-8")
    start_tag = "<!-- PIPELINE_SUMMARY_START -->"
    end_tag = "<!-- PIPELINE_SUMMARY_END -->"
    
    if start_tag in text and end_tag in text:
        parts = text.split(start_tag)
        before = parts[0]
        after = parts[1].split(end_tag)[1]
        new_text = f"{before}{md_content}{after}"
    else:
        new_text = f"{text.strip()}\n\n---\n\n{md_content}\n"
        
    readme_path.write_text(new_text, encoding="utf-8")
    print(f"[+] Updated {readme_path}")

def update_github_step_summary(md_content: str):
    """Write summary to GitHub Actions Step Summary if running in Actions environment."""
    summary_file = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_file:
        try:
            with open(summary_file, "a", encoding="utf-8") as f:
                f.write(md_content)
            print(f"[+] Appended telemetry report to GITHUB_STEP_SUMMARY")
        except Exception as e:
            print(f"Warning: Failed to write to GITHUB_STEP_SUMMARY: {e}", file=sys.stderr)

def update_index_html(summary_data: dict, index_html_path: Path):
    try:
        from generate_portal_html import generate_portal_html
    except ImportError:
        try:
            from scripts.generate_portal_html import generate_portal_html
        except ImportError:
            generate_portal_html = None

    if generate_portal_html:
        generate_portal_html(summary_data, index_html_path)
        return

    if not index_html_path.exists():
        return
    text = index_html_path.read_text(encoding="utf-8")
    
    # Update embedded window.PIPELINE_TELEMETRY JSON
    json_start = "/* TELEMETRY_DATA_START */"
    json_end = "/* TELEMETRY_DATA_END */"
    if json_start in text and json_end in text:
        parts = text.split(json_start)
        before = parts[0]
        after = parts[1].split(json_end)[1]
        raw_json = json.dumps(summary_data, ensure_ascii=False)
        text = f"{before}{json_start}\n    window.PIPELINE_TELEMETRY = {raw_json};\n    {json_end}{after}"
    
    index_html_path.write_text(text, encoding="utf-8")
    print(f"[+] Updated {index_html_path}")

def main():
    base_dir = Path(__file__).resolve().parent.parent
    data_dir = base_dir / "data"
    docs_dir = base_dir / "docs"
    data_dir.mkdir(parents=True, exist_ok=True)
    docs_dir.mkdir(parents=True, exist_ok=True)

    summary_data = scan_ecosystem()

    # 1. Save Full Telemetry JSON
    json_path = data_dir / "pipeline_summary.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(summary_data, f, ensure_ascii=False, indent=2)
    print(f"[+] Saved telemetry JSON to {json_path}")

    # 1.1 Save Lightweight Card KPI JSON (for Deck Family Sync)
    sch = summary_data["scheduled_telemetry"]
    pg = summary_data.get("pages_telemetry", {})
    sec = summary_data.get("security_telemetry", {})
    ns_val = f"{summary_data['total_workflows']} / {summary_data['total_repos_with_actions']} / {sch.get('critical_consecutive_4_count', 0)} / {sch.get('warning_consecutive_1_to_3_count', 0)}"
    kpi_data = {
        "deck": "Pipeline-Deck",
        "symbol": "⚙️",
        "north_star": ns_val,
        "metrics": {
            "workflows": summary_data["total_workflows"],
            "repos_with_actions": summary_data["total_repos_with_actions"],
            "total_repos": summary_data["total_repos"],
            "critical_alerts": sch.get("critical_consecutive_4_count", 0),
            "warning_alerts": sch.get("warning_consecutive_1_to_3_count", 0),
            "monitored_schedules": sch.get("total_monitored_schedules", 0),
            "pages_sites": pg.get("total_sites", 0),
            "portal_sites": pg.get("total_portals", pg.get("total_sites", 0)),
            "synology_sites": len(pg.get("synology_portals", [])),
            "pages_built": pg.get("built_sites", 0),
            "pages_errored": pg.get("errored_sites", 0),
            "portals_normal": pg.get("status_counts", portal_status_counts(pg))["normal"],
            "portals_errored": pg.get("status_counts", portal_status_counts(pg))["errored"],
            "portals_pending": pg.get("status_counts", portal_status_counts(pg))["other"],
            "secret_scanning_repos": sec.get("secret_scanning_enabled_count", 0),
            "push_protection_repos": sec.get("push_protection_enabled_count", 0),
            "dependabot_alerts_total": sec.get("total_open_dependabot_alerts", 0),
            "codeql_alerts_total": sec.get("total_open_codeql_alerts", 0),
            "malware_alerts_total": sec.get("total_malware_alerts", 0)
        },
        "card": {
            "title": "Pipeline-Deck",
            "tag": "CI/CD & Sec",
            "theme": "theme-pipeline",
            "stat1": { "label": "工作流程 & 門戶", "value": f"{summary_data['total_workflows']} WFs · {pg.get('total_portals', pg.get('total_sites', 0))} 門戶" },
            "stat2": { "label": "資安防護 & 警報", "value": f"{sec.get('secret_scanning_enabled_count', 0)} 庫防護 · {sec.get('total_open_dependabot_alerts', 0) + sec.get('total_open_codeql_alerts', 0)} 處待處置" },
            "bottom_line": f"⚡ CI/CD: {ns_val}",
            "portal_url": "https://wenchiehlee.github.io/Pipeline-Deck/",
            "repo_url": "https://github.com/wenchiehlee/Pipeline-Deck"
        },
        "updated_at": summary_data.get("generated_at", datetime.now(timezone.utc).isoformat())
    }
    kpi_path = data_dir / "kpi.json"
    with open(kpi_path, "w", encoding="utf-8") as f:
        json.dump(kpi_data, f, ensure_ascii=False, indent=2)
    print(f"[+] Saved lightweight KPI JSON to {kpi_path}")

    # 2. Save Markdown Report
    md_content = generate_markdown(summary_data)
    md_path = docs_dir / "ecosystem_pipeline_summary.md"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"[+] Saved markdown summary to {md_path}")

    # 3. Update README.md
    readme_path = base_dir / "README.md"
    update_readme(md_content, readme_path)
    if __package__:
        from .deck_family import update_family
    else:
        from deck_family import update_family
    cards = summary_data["documents"].get("cards")
    if cards is not None:
        update_family(readme_path, cards)
    else:
        print("::warning::Deck registry unavailable. Keeping previous README links.")

    # 4. GitHub Actions Step Summary
    update_github_step_summary(md_content)

    # 5. Update index.html
    index_html_path = base_dir / "index.html"
    update_index_html(summary_data, index_html_path)

    print("\n[✓] Ecosystem telemetry scan completed successfully:")
    print(f"    - Total Repositories: {summary_data['total_repos']}")
    print(f"    - Repos with Actions: {summary_data['total_repos_with_actions']}")
    print(f"    - Total Workflows: {summary_data['total_workflows']}")
    print(f"    - Monitored Schedules: {sch['total_monitored_schedules']} (🚨 {sch['critical_consecutive_4_count']} Crit | ⚠️ {sch['warning_consecutive_1_to_3_count']} Warn)")
    print(f"    - 🌐 Deployment Portals: {pg.get('total_portals', pg.get('total_sites', 0))} (GitHub Pages {pg.get('total_sites', 0)} + Synology {len(pg.get('synology_portals', []))})")
    print(f"    - 🛡️ Secret Scanning Repos: {sec.get('secret_scanning_enabled_count', 0)}")
    print(f"    - 🛡️ Push Protection Repos: {sec.get('push_protection_enabled_count', 0)}")
    print(f"    - 📦 Dependabot Open Alerts: {sec.get('total_open_dependabot_alerts', 0)}")
    print(f"    - 🔍 CodeQL Open Alerts: {sec.get('total_open_codeql_alerts', 0)}")
    print(f"    - ☣️ Malware Alerts: {sec.get('total_malware_alerts', 0)}")

if __name__ == "__main__":
    main()
