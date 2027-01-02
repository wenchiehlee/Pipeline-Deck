import unittest
from unittest.mock import MagicMock

import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from enforce_code_security import enforce_repo_security  # noqa: E402


def _mock_resp(status_code: int, payload=None):
    resp = MagicMock()
    resp.status_code = status_code
    resp.json.return_value = payload if payload is not None else {}
    return resp


class TestEnforceCodeSecurity(unittest.TestCase):
    def test_already_compliant_public_repo_makes_no_writes(self):
        session = MagicMock()

        def fake_get(url, **kwargs):
            if url.endswith("/vulnerability-alerts"):
                return _mock_resp(204)
            if url.endswith("/automated-security-fixes"):
                return _mock_resp(200, {"enabled": True})
            if url.endswith("/private-vulnerability-reporting"):
                return _mock_resp(200, {"enabled": True})
            if url.endswith("/code-scanning/default-setup"):
                return _mock_resp(200, {"state": "configured"})
            raise AssertionError(f"Unexpected GET {url}")

        session.get.side_effect = fake_get

        repo = {
            "org": "wenchiehlee",
            "name": "demo-pub",
            "full_name": "wenchiehlee/demo-pub",
            "private": False,
            "security_and_analysis": {
                "secret_scanning": {"status": "enabled"},
                "secret_scanning_push_protection": {"status": "enabled"},
            },
        }
        result = enforce_repo_security(session, repo, dry_run=False)
        self.assertEqual(result["errors"], [])
        self.assertEqual(
            result["actions"],
            {
                "dependabot_alerts": "already_enabled",
                "dependabot_security_updates": "already_enabled",
                "secret_scanning_and_push_protection": "already_enabled",
                "private_vulnerability_reporting": "already_enabled",
                "codeql_default_setup": "already_enabled",
            },
        )
        session.put.assert_not_called()
        session.patch.assert_not_called()

    def test_missing_public_repo_enables_all_free_features(self):
        session = MagicMock()

        def fake_get(url, **kwargs):
            if url.endswith("/vulnerability-alerts"):
                return _mock_resp(404)
            if url.endswith("/automated-security-fixes"):
                return _mock_resp(200, {"enabled": False})
            if url.endswith("/private-vulnerability-reporting"):
                return _mock_resp(200, {"enabled": False})
            if url.endswith("/code-scanning/default-setup"):
                return _mock_resp(200, {"state": "not-configured"})
            raise AssertionError(f"Unexpected GET {url}")

        session.get.side_effect = fake_get
        session.put.return_value = _mock_resp(204)
        session.patch.return_value = _mock_resp(202)

        repo = {
            "org": "wenchiehlee-money",
            "name": "new-pub",
            "full_name": "wenchiehlee-money/new-pub",
            "private": False,
            "security_and_analysis": {
                "secret_scanning": {"status": "disabled"},
                "secret_scanning_push_protection": {"status": "disabled"},
            },
        }
        result = enforce_repo_security(session, repo, dry_run=False)
        self.assertEqual(result["errors"], [])
        for feat, st in result["actions"].items():
            self.assertEqual(st, "enabled", msg=f"{feat} should be enabled")
        self.assertEqual(session.put.call_count, 3)
        self.assertEqual(session.patch.call_count, 2)

    def test_private_repo_only_touches_dependabot(self):
        session = MagicMock()

        def fake_get(url, **kwargs):
            if url.endswith("/vulnerability-alerts"):
                return _mock_resp(404)
            if url.endswith("/automated-security-fixes"):
                return _mock_resp(404)
            raise AssertionError(f"Private repo should not query {url}")

        session.get.side_effect = fake_get
        session.put.return_value = _mock_resp(204)

        repo = {
            "org": "ZhongZheng782",
            "name": "new-priv",
            "full_name": "ZhongZheng782/new-priv",
            "private": True,
            "security_and_analysis": None,
        }
        result = enforce_repo_security(session, repo, dry_run=False)
        self.assertEqual(result["errors"], [])
        self.assertEqual(
            result["actions"],
            {
                "dependabot_alerts": "enabled",
                "dependabot_security_updates": "enabled",
            },
        )
        session.patch.assert_not_called()

    def test_dry_run_never_writes_and_reports_would_enable(self):
        session = MagicMock()
        session.get.side_effect = [
            _mock_resp(404),
            _mock_resp(200, {"enabled": False}),
        ]
        repo = {
            "org": "wenchiehlee",
            "name": "dry-priv",
            "full_name": "wenchiehlee/dry-priv",
            "private": True,
            "security_and_analysis": None,
        }
        result = enforce_repo_security(session, repo, dry_run=True)
        self.assertEqual(
            result["actions"],
            {
                "dependabot_alerts": "would_enable",
                "dependabot_security_updates": "would_enable",
            },
        )
        session.put.assert_not_called()
        session.patch.assert_not_called()

    def test_readonly_token_and_advanced_codeql_degrade_gracefully(self):
        session = MagicMock()

        def fake_get(url, **kwargs):
            if url.endswith("/vulnerability-alerts"):
                return _mock_resp(403)
            if url.endswith("/automated-security-fixes"):
                return _mock_resp(200, {"enabled": True})
            if url.endswith("/private-vulnerability-reporting"):
                return _mock_resp(200, {"enabled": False})
            if url.endswith("/code-scanning/default-setup"):
                return _mock_resp(200, {"state": "not-configured"})
            raise AssertionError(f"Unexpected GET {url}")

        session.get.side_effect = fake_get
        session.put.return_value = _mock_resp(403, {"message": "Resource not accessible by personal access token"})
        session.patch.return_value = _mock_resp(409, {"message": "Advanced setup already exists"})

        repo = {
            "org": "wenchiehlee",
            "name": "adv-pub",
            "full_name": "wenchiehlee/adv-pub",
            "private": False,
            "security_and_analysis": {
                "secret_scanning": {"status": "enabled"},
                "secret_scanning_push_protection": {"status": "enabled"},
            },
        }
        result = enforce_repo_security(session, repo, dry_run=False)
        self.assertEqual(result["errors"], [])
        self.assertEqual(result["actions"]["dependabot_alerts"], "forbidden")
        self.assertEqual(result["actions"]["private_vulnerability_reporting"], "forbidden")
        self.assertEqual(result["actions"]["codeql_default_setup"], "skipped_advanced")


if __name__ == "__main__":
    unittest.main()
