import base64
import json
import unittest

from scripts.deck_metrics import add_metrics


def content(text):
    return {"content": base64.b64encode(text.encode("utf-8")).decode("ascii")}


def listing(*names):
    return {"families": [{"decks": [{"id": name} for name in names]}]}


class DeckMetrics(unittest.TestCase):
    def test_counts_people_without_names(self):
        files = {"/contents/registry.json": content(json.dumps([{"name": "甲"}, {"name": "乙"}])),
                 "/contents/bridges/README.md": content("| BRIDGE-001 | 丙 |\n| CAND-003 | 丁 |\n")}
        result = listing("KOL-Deck", "Book-Deck")
        add_metrics(result, {"KOL-Deck": "o/r"}, lambda slug, path="": files[path])
        kol, book = result["families"][0]["decks"]
        self.assertEqual([m["value"] for m in kol["metrics"]], ["2", "1"])
        self.assertNotIn("甲", json.dumps(result, ensure_ascii=False))
        self.assertRegex(kol["as_of"], r"^\d{4}-\d\d-\d\d$")
        self.assertNotIn("metrics", book)
        self.assertNotIn("as_of", book)

    def test_unreadable_deck_keeps_previous_figures(self):
        previous = listing("KOL-Deck")
        previous["families"][0]["decks"][0].update(
            metrics=[{"label": "KOL 人數", "value": "2"}], as_of="2026-01-02")
        result = listing("KOL-Deck")
        add_metrics(result, {"KOL-Deck": "o/r"}, lambda slug, path="": None, previous)
        self.assertEqual(result["families"][0]["decks"][0]["metrics"][0]["value"], "2")
        self.assertEqual(result["families"][0]["decks"][0]["as_of"], "2026-01-02")

    def test_mail_figures_have_no_credit_card_data(self):
        result = listing("Mail-Deck")
        add_metrics(result, {}, lambda slug, path="": None)
        text = json.dumps(result, ensure_ascii=False)
        self.assertIn("已索引郵件", text)
        self.assertNotIn("信用卡", text)
        self.assertNotIn("帳單", text)


if __name__ == "__main__":
    unittest.main()
