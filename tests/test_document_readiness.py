import json
import tempfile
import unittest
from pathlib import Path

from scripts.document_readiness import CENTRAL, FILES, Inventory, entry, report
from scripts.encrypt_private_report import decrypt_payload
from scripts.generate_portal_html import generate_portal_html


class Fixture(Inventory):
    def __init__(self):
        self.files = {FILES[0]: "# Test\n## 入口\n- [Map](MASTER_INDEX.md)",
                      FILES[1]: "### Central Hub\n[Map](https://github.com/ZhongZheng782/repo-map)"}
        super().__init__({}, [("org", dict(full_name=CENTRAL, private=True))])

    def tree(self, slug, ref="HEAD"):
        return {path: {"type": "blob", "sha": "abc"} for path in self.files}

    def document(self, slug, path):
        return self.files.get(path, "")

    def freshness(self, slug):
        return 3


class Readiness(unittest.TestCase):
    def test_mapped_scope(self):
        f = Fixture()
        f.repos["example/demo"] = ("org", dict(full_name="example/demo", private=False))
        result = report(f, [], "")
        self.assertEqual(result["total"], 2)
        self.assertEqual(result["mapped"]["total"], 1)
        self.assertEqual(result["mapped"]["private_count"], 1)
        self.assertEqual(result["mapped"]["counts"], {"Ready": 1})
        self.assertEqual(result["history"][-1]["mapped"]["Ready"], 1)
        self.assertNotIn(CENTRAL, json.dumps(result))
        f.files.clear()
        self.assertNotIn("mapped", report(f, [], ""))

    def test_entry(self):
        self.assertFalse(entry("# Name\n## Stats\n## 入口")[0])
        self.assertFalse(entry("~~~md\n## 入口\n~~~")[0])
        self.assertFalse(entry("<!-- ## 入口 -->\n### Test\n## 入口")[0])
        self.assertFalse(entry(chr(96)*3+"md\n## 入口\n"+chr(96)*3)[0])
        self.assertTrue(entry("# Name\n\n## 入口\n- [Map](./MASTER_INDEX.md)")[0])

    def test_pipeline_scope(self):
        targets = [("org", dict(full_name="org/"+name, archived=flag, private=private))
                   for name, flag, private in [("public-old", True, False),
                                               ("private-old", True, True),
                                               ("approved", False, False)]]
        inventory = Inventory({}, targets)
        yesterday = dict(date="2025-01-02", total=1, scope="non-archived", Exempt=1)
        old = dict(date="2025-01-01", total=3, Exempt=3)
        result = report(inventory, [old, yesterday], "", ["org/approved"])
        self.assertEqual(result["total"], 1)
        self.assertEqual(result["counts"], {"Exempt": 1})
        self.assertEqual(result["private_count"], 0)
        self.assertEqual([r["repo"] for r in result["rows"]], ["org/approved"])
        self.assertEqual(result["history"][:-1], [yesterday])
        self.assertEqual(result["history"][-1]["total"], 1)

    def test_states(self):
        f = Fixture()
        self.assertEqual(f.scan()[0]["status"], "Ready")
        self.assertEqual(f.scan([CENTRAL])[0]["status"], "Exempt")
        f.files[FILES[0]] += "\n[broken](gone.md)"
        self.assertIs(f.scan()[0]["checks"][2], False)
        f.files[FILES[0]] = "# Generated\n## Stats"
        self.assertEqual(f.scan()[0]["status"], "Partial")
        del f.files[FILES[0]]
        self.assertEqual(f.scan()[0]["status"], "Missing")
        f.tree = lambda *args: 1/0
        self.assertEqual(f.scan()[0]["status"], "Unknown")

    def test_permissions_and_age(self):
        f = Fixture()
        f.files[FILES[1]] += "\n[restricted](https://github.com/other/example)"
        self.assertEqual(f.scan()[0]["status"], "Unknown")
        f.files[FILES[1]] = f.files[FILES[1]].split("\n[restricted]")[0]
        f.freshness = lambda slug: 91
        self.assertEqual(f.scan()[0]["status"], "Partial")

    def test_history_and_privacy(self):
        f = Fixture()
        one = report(f, [], "")
        self.assertNotIn(CENTRAL, json.dumps(one))
        two = report(f, one["history"], "test-credential")
        self.assertEqual(len(two["history"]), 1)
        self.assertNotIn(CENTRAL, json.dumps(two))
        self.assertIn(CENTRAL, decrypt_payload(two["encrypted"], "test-credential"))

    def test_hidden_rows_and_inventory_gap_are_distinct(self):
        f = Fixture()
        f.files[FILES[1]] += "\n[Other](https://github.com/other/restricted)"
        result = report(f, [], "test-credential")
        self.assertEqual(result["total"], 1)
        self.assertEqual(result["private_count"], 1)
        self.assertEqual(result["rows"], [])
        self.assertEqual(result["outside_inventory"], 1)
        self.assertNotIn("other/restricted", json.dumps(result))

    def test_organization_and_private_central_index(self):
        from scripts.scan_ecosystem_pipelines import TARGET_ORGS, ORG_TOKEN_ENV_MAP
        self.assertEqual(TARGET_ORGS.count("WJLEE1020"), 1)
        self.assertEqual(ORG_TOKEN_ENV_MAP["WJLEE1020"], "PAT_WJLEE1020")
        f = Fixture()
        f.repos["wjlee1020/demo"] = ("WJLEE1020", dict(full_name="WJLEE1020/demo", private=True))
        result = report(f, [], "test-only")
        self.assertEqual(result["total"], 2)
        self.assertFalse(result["rows"])
        rows = json.loads(decrypt_payload(result["encrypted"], "test-only"))
        self.assertEqual({r["repo"].lower() for r in rows}, {CENTRAL, "wjlee1020/demo"})

    def test_render(self):
        data = json.loads(Path("data/pipeline_summary.json").read_text())
        data["documents"] = report(Fixture(), [], "")
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "index.html"
            generate_portal_html(data, path)
            html = path.read_text()
            self.assertIn('id="documents"', html)
            self.assertNotIn("%%DOCUMENT_DATA%%", html)
            self.assertIn('href="#documents"', html)
            self.assertIn('id="schedule-health"', html)
