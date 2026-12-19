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
    def test_entry(self):
        self.assertFalse(entry("# Name\n## Stats\n## 入口")[0])
        self.assertFalse(entry("~~~md\n## 入口\n~~~")[0])
        self.assertFalse(entry("<!-- ## 入口 -->\n### Test\n## 入口")[0])
        self.assertFalse(entry(chr(96)*3+"md\n## 入口\n"+chr(96)*3)[0])
        self.assertTrue(entry("# Name\n\n## 入口\n- [Map](./MASTER_INDEX.md)")[0])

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
