import html
import json
import shutil
import subprocess
import tempfile
import threading
import unittest
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from scripts.deck_family import (COMPACT_HEADER, NEW_HEADER, entries, full_list,
                                 public_cards, public_list, registry)

ROOT = Path(__file__).resolve().parents[1]


def table(header, *rows):
    rule = "|" + " --- |" * (header.count("|") - 1)
    return "\n## Deck Family\n\n" + "\n".join([header, rule, *rows]) + "\n"


def repo(slug):
    return f"[{slug}](https://github.com/{slug})"


NEW = table(
    NEW_HEADER,
    f"| Open-Deck | {repo('a/open')} | DevOps | Hub | 🦌 | 公開 | 已上線 | [Pages](https://a.github.io/open/) |",
    f"| Data-Deck | {repo('a/data')} | Investment | Stock | 📈 | 授權 | 已上線 | [NAS](https://nas.example.ts.net/data-deck/) |",
    f"| Secret-Deck | {repo('a/secret')} | DevOps | Hub | 🔑 | 私人 | 已上線 | [NAS](https://nas.example.ts.net/secret-deck/) |",
    f"| Mail-Deck | {repo('a/mail')} | Life | Home | ✉️ | 私人 | 已上線 | [NAS](https://nas.example.ts.net/mail-deck/) |",
)
OLD = table(
    COMPACT_HEADER,
    f"| Open-Deck | {repo('a/open')} | DevOps | Hub | [Pages](https://a.github.io/open/) |",
    f"| Kol-Deck | {repo('a/kol')} | Investment | Stock | 未確認 |",
    f"| Photo-Deck | {repo('a/photo')} | Life | Home | [NAS · 404](https://nas.example.ts.net/photo-deck/) |",
)
FLAGS = {"a/open": False, "a/data": True, "a/secret": True, "a/mail": True, "a/kol": True}
PRIVATE_WORDS = ("Mail-Deck", "a/mail", "Secret-Deck", "a/secret", "nas.example")


class DeckList(unittest.TestCase):
    def test_public_list_links_live_private_decks(self):
        result = public_list(NEW, "v1", FLAGS)
        decks = {d["id"]: d for f in result["families"] for d in f["decks"]}
        self.assertEqual(set(decks), {"Open-Deck", "Data-Deck", "Secret-Deck", "Mail-Deck"})
        self.assertEqual(decks["Secret-Deck"]["portal"], "https://nas.example.ts.net/secret-deck/")
        self.assertEqual(decks["Mail-Deck"]["repo"], "https://github.com/a/mail")
        self.assertEqual(decks["Data-Deck"]["portal"], "https://nas.example.ts.net/data-deck/")
        self.assertEqual(decks["Data-Deck"]["repo"], "https://github.com/a/data")

    def test_unreadable_private_deck_has_no_links(self):
        text = json.dumps(public_list(NEW, "v1", {"a/open": False}))
        for word in ("a/mail", "a/secret", "nas.example"):
            self.assertNotIn(word, text)

    def test_links_need_a_confirmed_public_repo(self):
        for flags in ({}, {"a/open": True}):
            self.assertNotIn("a.github.io/open", json.dumps(public_list(NEW, "v1", flags)))

    def test_full_list_has_every_deck(self):
        text = json.dumps(full_list(NEW, "v1"))
        for word in ("Open-Deck", "Data-Deck", "Secret-Deck", "Mail-Deck"):
            self.assertIn(word, text)

    def test_current_table_still_works(self):
        states = {e["name"]: (e["status"], e["visibility"]) for e in entries(OLD)}
        self.assertEqual(states, {"Open-Deck": ("live", "public"),
                                  "Kol-Deck": ("not_deployed", "public"),
                                  "Photo-Deck": ("blocked", "private")})
        self.assertNotIn("nas.example", json.dumps(public_list(OLD, "v1", FLAGS)))

    def test_new_table_feeds_existing_footer(self):
        repos = {k: ("o", dict(full_name=k, private=v)) for k, v in FLAGS.items()}
        cards = public_cards(registry(NEW), repos)
        self.assertEqual([c["name"] for c in cards], ["Open-Deck", "Data-Deck"])

    def test_invalid_rows(self):
        for bad in (NEW.replace("✉️ | 私人", "✉️ | 公開"),
                    NEW.replace("已上線 | [Pages](https://a.github.io/open/)", "已上線 | 未確認"),
                    NEW.replace("https://a.github.io/open/", "javascript:alert(1)"),
                    NEW.replace("https://nas.example.ts.net/secret-deck/", "http://evil.example.com/dashboard")):
            with self.assertRaises(ValueError):
                entries(bad)

    def test_tailscale_http_port_portal_supported(self):
        row = f"| Agent-Deck | {repo('ZhongZheng782/Llm-Cli-APIServer')} | DevOps | Central Hub | [NAS](http://llm-cli-api.tail28f10.ts.net:5001/dashboard) |"
        parsed = entries(table(COMPACT_HEADER, row))
        self.assertEqual(len(parsed), 1)
        self.assertEqual(parsed[0]["name"], "Agent-Deck")
        self.assertEqual(parsed[0]["icon"], "🤖")
        self.assertEqual(parsed[0]["status"], "live")
        self.assertEqual(parsed[0]["url"], "http://llm-cli-api.tail28f10.ts.net:5001/dashboard")

    def test_full_list_refused_inside_public_site(self):
        with tempfile.TemporaryDirectory() as tmp:
            index = Path(tmp) / "i.md"
            index.write_text(NEW, encoding="utf-8")
            run = subprocess.run(
                ["python3", str(ROOT / "scripts/deck_list.py"), "--full", "--index", str(index),
                 "--version", "v1", "--output", str(ROOT / "data/decks-full.json")],
                capture_output=True)
            self.assertNotEqual(run.returncode, 0)
            self.assertFalse((ROOT / "data/decks-full.json").exists())


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@unittest.skipUnless(shutil.which("chromium"), "chromium not installed")
class DeckBarInBrowser(unittest.TestCase):
    def dom(self, current, listing, after=""):
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp)
            shutil.copy(ROOT / "deck-bar.js", page / "deck-bar.js")
            if listing is not None:
                (page / "list.json").write_text(json.dumps(listing), encoding="utf-8")
            (page / "index.html").write_text(
                '<!doctype html><meta charset="utf-8"><body><main>page content</main>'
                f'<script src="deck-bar.js" data-deck="{current}" data-list="list.json"></script>'
                '<script>setTimeout(function(){var r=document.body.lastElementChild.shadowRoot;'
                'if(!r){r=[].find.call(document.querySelectorAll("div"),function(d){return d.shadowRoot}).shadowRoot}'
                f'{after};var o=document.createElement("pre");o.id="out";o.textContent=r.innerHTML;'
                'document.body.appendChild(o)},500)</script>', encoding="utf-8")
            server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=tmp))
            threading.Thread(target=server.serve_forever, daemon=True).start()
            try:
                run = subprocess.run(
                    ["chromium", "--headless", "--no-sandbox", "--disable-gpu",
                     "--user-data-dir=" + str(page / "profile"), "--virtual-time-budget=3000",
                     "--dump-dom", "http://127.0.0.1:%d/index.html" % server.server_port],
                    capture_output=True, text=True, timeout=90)
            finally:
                server.shutdown()
                server.server_close()
            self.assertIn('id="out"', run.stdout, run.stderr[-500:])
            self.assertIn("page content", run.stdout)
            return html.unescape(run.stdout.split('id="out">', 1)[1].split("</pre>", 1)[0])

    def test_current_family_is_expanded_and_marked(self):
        out = self.dom("Open-Deck", public_list(NEW, "v1", FLAGS))
        self.assertIn('aria-current="page"', out)
        self.assertIn('data-version="v1"', out)
        self.assertIn("Life Family", out)
        self.assertIn('aria-pressed="true">DevOps Family', out)
        self.assertNotIn("Data-Deck", out)

    @staticmethod
    def press(label):
        return ('[].find.call(r.querySelectorAll("button"),function(b){'
                f'return b.textContent.indexOf("{label}")===0}}).click()')

    def test_opening_a_family_closes_the_current_one(self):
        out = self.dom("Open-Deck", public_list(NEW, "v1", FLAGS), self.press("Investment"))
        self.assertIn("Data-Deck", out)
        self.assertNotIn("Open-Deck", out)
        self.assertIn('aria-pressed="true">Investment Family', out)
        self.assertIn('aria-pressed="false">DevOps Family', out)

    def test_current_family_can_be_reopened(self):
        presses = self.press("Investment") + ";" + self.press("DevOps")
        out = self.dom("Open-Deck", public_list(NEW, "v1", FLAGS), presses)
        self.assertIn('aria-current="page"', out)
        self.assertNotIn("Data-Deck", out)

    def test_live_private_deck_has_portal_and_repo(self):
        out = self.dom("Open-Deck", public_list(NEW, "v1", FLAGS), self.press("Life"))
        self.assertIn('aria-label="Mail-Deck Portal"', out)
        self.assertIn('aria-label="Mail-Deck Repo"', out)

    def test_private_page_shows_its_family(self):
        out = self.dom("Mail-Deck", full_list(NEW, "v1"))
        self.assertIn("Current", out)
        self.assertIn('aria-pressed="true">Life Family', out)

    def test_missing_list_keeps_page(self):
        self.assertIn("暫時無法載入", self.dom("Open-Deck", None))

    def test_unsafe_link_is_dropped(self):
        listing = public_list(NEW, "v1", FLAGS)
        listing["families"][0]["decks"][0]["portal"] = "javascript:alert(1)"
        self.assertNotIn("javascript:", self.dom("Open-Deck", listing))


if __name__ == "__main__":
    unittest.main()
