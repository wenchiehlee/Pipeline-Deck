import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from scripts.generate_portal_html import generate_portal_html
from scripts.scan_ecosystem_pipelines import (
    _job_os_multiplier,
    _parse_billing_usage_items,
    _quota_status,
    fetch_org_actions_quota,
    generate_markdown,
)


class _FakeResp:
    def __init__(self, status_code, payload=None):
        self.status_code = status_code
        self._payload = payload if payload is not None else {}

    def json(self):
        return self._payload


class _FakeSession:
    def __init__(self, routes):
        self.routes = routes
        self.calls = []

    def get(self, url, **kwargs):
        self.calls.append(url)
        for prefix, resp in self.routes.items():
            if url.startswith(prefix):
                return resp
        return _FakeResp(404)


class TestActionsQuota(unittest.TestCase):
    def test_quota_status_thresholds(self):
        self.assertEqual(_quota_status(0.0), "ok")
        self.assertEqual(_quota_status(74.9), "ok")
        self.assertEqual(_quota_status(75.0), "warn")
        self.assertEqual(_quota_status(89.9), "warn")
        self.assertEqual(_quota_status(90.0), "crit")
        self.assertEqual(_quota_status(120.0), "crit")

    def test_parse_billing_usage_items_filters_actions_minutes(self):
        items = [
            {"product": "actions", "unitType": "Minutes", "quantity": 147.0, "repositoryName": "RepoA"},
            {"product": "actions", "unitType": "Minutes", "quantity": 6.0, "repositoryName": "RepoB"},
            {"product": "actions", "unitType": "GigabyteHours", "quantity": 8.4, "repositoryName": "RepoA"},
            {"product": "git_lfs", "unitType": "Minutes", "quantity": 50.0, "repositoryName": "RepoC"},
        ]
        res = _parse_billing_usage_items(items, 2000, "2027-01", "free", 3)
        self.assertEqual(res["used_minutes"], 153)
        self.assertEqual(res["included_minutes"], 2000)
        self.assertEqual(res["usage_pct"], 7.6)
        self.assertEqual(res["source"], "billing_api")
        self.assertEqual(res["status"], "ok")
        self.assertEqual(res["top_repos"][0], {"repo": "RepoA", "minutes": 147})

    def test_job_os_multiplier(self):
        self.assertEqual(_job_os_multiplier([{"labels": ["self-hosted", "linux", "x64"]}]), 0)
        self.assertEqual(_job_os_multiplier([{"labels": ["ubuntu-latest"]}]), 1)
        self.assertEqual(_job_os_multiplier([{"labels": ["windows-latest"]}]), 2)
        self.assertEqual(_job_os_multiplier([{"labels": ["macos-14"]}]), 10)

    def test_fetch_org_billing_api_with_fallback_session(self):
        now = datetime(2027, 1, 2, 6, 0, tzinfo=timezone.utc)
        primary = _FakeSession({})
        fallback = _FakeSession({
            "https://api.github.com/orgs/WJLEE1020/settings/billing/usage": _FakeResp(
                200,
                {"usageItems": [{"product": "actions", "unitType": "Minutes", "quantity": 8.0, "repositoryName": "GoogleSheet.Banks"}]},
            ),
            "https://api.github.com/orgs/WJLEE1020": _FakeResp(
                200, {"type": "Organization", "plan": {"name": "free"}}
            ),
        })
        repos = [{"full_name": "WJLEE1020/GoogleSheet.Banks", "name": "GoogleSheet.Banks", "is_private": True, "workflow_count": 3}]
        quota = fetch_org_actions_quota(primary, fallback, "WJLEE1020", repos, now=now)
        self.assertEqual(quota["source"], "billing_api")
        self.assertEqual(quota["used_minutes"], 8)
        self.assertEqual(quota["top_repos"], [{"repo": "GoogleSheet.Banks", "minutes": 8}])

    def test_fetch_personal_private_runs_estimate(self):
        now = datetime(2027, 1, 2, 6, 0, tzinfo=timezone.utc)
        sess = _FakeSession({
            "https://api.github.com/repos/acct/priv/actions/runs/101/jobs": _FakeResp(
                200, {"jobs": [{"labels": ["ubuntu-latest"]}]}
            ),
            "https://api.github.com/repos/acct/priv/actions/runs/102/jobs": _FakeResp(
                200, {"jobs": [{"labels": ["self-hosted", "linux"]}]}
            ),
            "https://api.github.com/repos/acct/priv/actions/runs": _FakeResp(
                200,
                {
                    "workflow_runs": [
                        {
                            "id": 101,
                            "path": ".github/workflows/cloud.yml",
                            "conclusion": "success",
                            "run_started_at": "2027-01-01T10:00:00Z",
                            "updated_at": "2027-01-01T10:01:20Z",
                        },
                        {
                            "id": 102,
                            "path": ".github/workflows/nas.yml",
                            "conclusion": "success",
                            "run_started_at": "2027-01-01T11:00:00Z",
                            "updated_at": "2027-01-01T11:05:00Z",
                        },
                        {
                            "id": 103,
                            "path": ".github/workflows/cloud.yml",
                            "conclusion": "skipped",
                            "run_started_at": "2027-01-01T12:00:00Z",
                            "updated_at": "2027-01-01T12:00:01Z",
                        },
                    ]
                },
            ),
        })
        repos = [{"full_name": "acct/priv", "name": "priv", "is_private": True, "workflow_count": 2}]
        quota = fetch_org_actions_quota(sess, None, "acct", repos, now=now)
        self.assertEqual(quota["source"], "private_runs_estimate")
        # 80s -> ceil(80/60) = 2 min for cloud.yml; nas.yml = 0; skipped = 0
        self.assertEqual(quota["used_minutes"], 2)
        self.assertEqual(quota["top_repos"], [{"repo": "priv", "minutes": 2}])

    def test_fetch_public_only_account(self):
        now = datetime(2027, 1, 2, 6, 0, tzinfo=timezone.utc)
        sess = _FakeSession({})
        repos = [{"full_name": "pub/demo", "name": "demo", "is_private": False, "workflow_count": 2}]
        quota = fetch_org_actions_quota(sess, None, "pub", repos, now=now)
        self.assertEqual(quota["source"], "public_only")
        self.assertEqual(quota["used_minutes"], 0)
        self.assertEqual(quota["status"], "ok")

    def test_render_markdown_and_html_with_quota(self):
        data = json.loads(Path("data/pipeline_summary.json").read_text(encoding="utf-8"))
        data["quota_telemetry"] = {
            "month": "2027-01",
            "total_used_minutes": 237,
            "accounts_over_warn": 1,
            "accounts_over_crit": 0,
        }
        data["orgs"]["ZhongZheng782"]["actions_quota"] = {
            "month": "2027-01",
            "used_minutes": 153,
            "included_minutes": 2000,
            "usage_pct": 7.7,
            "source": "billing_api",
            "source_label": "官方帳單",
            "plan": "free",
            "private_actions_repos": 20,
            "top_repos": [{"repo": "Llm-Cli-APIServer", "minutes": 147}],
            "status": "ok",
        }
        data["orgs"]["wenchiehlee-money"]["actions_quota"] = {
            "month": "2027-01",
            "used_minutes": 1600,
            "included_minutes": 2000,
            "usage_pct": 80.0,
            "source": "private_runs_estimate",
            "source_label": "私庫估算",
            "plan": "free",
            "private_actions_repos": 4,
            "top_repos": [{"repo": "biztrends.TW", "minutes": 1200}],
            "status": "warn",
        }

        md = generate_markdown(data)
        self.assertIn("本月 Actions 額度", md)
        self.assertIn("153 / 2,000 分 (7.7%)", md)
        self.assertIn("⚠️ ≈ 1,600 / 2,000 分 (80.0%)", md)
        self.assertIn("**237 分（2027-01）**", md)

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "index.html"
            generate_portal_html(data, out)
            rendered = out.read_text(encoding="utf-8")
            self.assertIn("本月 Actions 額度", rendered)
            self.assertIn("153 / 2,000 分", rendered)
            self.assertIn("quota-tag-official", rendered)
            self.assertIn("quota-warn", rendered)
            self.assertIn("237 分", rendered)


if __name__ == "__main__":
    unittest.main()
