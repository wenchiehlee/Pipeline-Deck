import json
import unittest

from scripts.deck_family import HEADER, registry, public_cards
from scripts.document_readiness import mapping, report, FILES, CENTRAL
from scripts.encrypt_private_report import decrypt_payload
if __package__:
    from .test_document_readiness import Fixture
else:
    from test_document_readiness import Fixture

TABLE = """
## Deck Family
""" + HEADER + """
| --- | --- | --- | --- | --- |
| Example-Deck | [a/alias](https://github.com/a/alias) | DevOps | Central Hub | Portal |
| Test-Deck | [a/private](https://github.com/a/private) | Life | 家庭助手 | [授權](https://nas.example.ts.net/test-deck/) |
| Hidden-Deck | [b/alias](https://github.com/b/alias) | Investment | 股票分析 | — |
"""


class Family(unittest.TestCase):
    def test_unique(self):
        for bad in ("a/alias", "a/private"):
            with self.assertRaises(ValueError):
                registry(TABLE.replace("b/alias", bad))
        with self.assertRaises(ValueError):
            registry(TABLE.replace("Test-Deck", "Example-Deck"))

    def test_visibility(self):
        repos = {k: ("org", dict(full_name=k, private=True)) for k in registry(TABLE)}
        cards = public_cards(registry(TABLE), repos)
        self.assertEqual([r["name"] for r in cards], ["Test-Deck"])
        self.assertNotIn("private", json.dumps(cards))

    def test_mapping_and_encryption(self):
        f = Fixture()
        f.files[FILES[1]] += "\n" + TABLE
        for slug in registry(TABLE):
            f.repos[slug] = ("org", dict(full_name=slug, private=slug != "a/alias"))
        self.assertEqual(mapping(f.files[FILES[1]])["b/alias"], {"股票分析"})
        result = report(f, [], "test-only")
        self.assertEqual(result["mapped"]["total"], 4)
        self.assertEqual(result["cards"][0]["portal"], "https://a.github.io/alias/")
        for hidden in ["Hidden-Deck", "a/private", "b/alias", "nas.example.ts.net", CENTRAL]:
            self.assertNotIn(hidden, json.dumps(result))
        private = json.loads(decrypt_payload(result["encrypted"], "test-only"))
        self.assertIn("https://nas.example.ts.net/test-deck/#repo=a/private", json.dumps(private))
        self.assertEqual([r["repo"] for r in private if r.get("deck")], ["a/private"])

    def test_explicit_portals_do_not_grant_publication(self):
        from scripts.deck_family import PORTAL_HEADER
        table = TABLE.replace(HEADER, PORTAL_HEADER).replace(
            'Hub | Portal', 'Hub | [Pages](https://a.github.io/custom/) | Portal'
        ).replace('[授權]', '[NAS]').replace('test-deck/) |', 'test-deck/) | 授權 |').replace(
            '股票分析 | —', '股票分析 | [NAS](https://hidden.example.ts.net/internal/) | —')
        entries = registry(table)
        repos = {k: ("org", dict(full_name=k, private=k != 'a/alias')) for k in entries}
        cards = public_cards(entries, repos)
        self.assertEqual(cards[0]['portal'], 'https://a.github.io/custom/')
        self.assertEqual(len(cards), 2)
        self.assertNotIn('ts.net', json.dumps(cards))
        self.assertEqual(entries['a/private'][4], 'https://nas.example.ts.net/test-deck/')
        with self.assertRaises(ValueError):
            registry(table.replace('test-deck/)', 'test-deck/#repo=b/other)'))

    def test_single_portal_column(self):
        from scripts.deck_family import COMPACT_HEADER
        text = TABLE.replace(HEADER, COMPACT_HEADER).replace(
            'Hub | Portal', 'Hub | [Pages](https://a.github.io/custom/)'
        ).replace('[授權]', '[NAS · 授權]').replace(
            '股票分析 | —', '股票分析 | [NAS](https://hidden.example.ts.net/internal/)')
        entries = registry(text)
        repos = {k: ("org", dict(full_name=k, private=k != 'a/alias')) for k in entries}
        cards = public_cards(entries, repos)
        self.assertEqual([c['name'] for c in cards], ['Example-Deck', 'Test-Deck'])
        self.assertEqual(cards[0]['portal'], 'https://a.github.io/custom/')
        self.assertNotIn('ts.net', json.dumps(cards))
        self.assertEqual(entries['a/private'][4], 'https://nas.example.ts.net/test-deck/')

    def test_resolve_synology_portals_discovers_new_nas_decks(self):
        from scripts.scan_ecosystem_pipelines import resolve_synology_portals
        sample_index = """
## Deck Family

| Deck | Repository | Family | Domain | Portal |
| --- | --- | --- | --- | --- |
| Secret-Deck | [ZhongZheng782/Secret-Deck](https://github.com/ZhongZheng782/Secret-Deck) | DevOps | Central Hub | [NAS](https://newton.tail28f10.ts.net/secret-deck/) |
| Photo-Deck | [ZhongZheng782/Photo-Deck](https://github.com/ZhongZheng782/Photo-Deck) | Life | 跨領域服務 | [NAS · 404](https://newton.tail28f10.ts.net/photo-deck/) |
| Future-Deck | [ZhongZheng782/Future-Deck](https://github.com/ZhongZheng782/Future-Deck) | DevOps | Central Hub | [NAS](https://newton.tail28f10.ts.net/future-deck/) |
"""
        portals = resolve_synology_portals(sample_index)
        by_repo = {p["repo"]: p for p in portals}
        self.assertEqual(len(portals), 10)  # 9 baseline + Future-Deck
        self.assertEqual(by_repo["ZhongZheng782/Photo-Deck"]["status"], "errored")
        self.assertEqual(by_repo["ZhongZheng782/Future-Deck"]["status"], "built")
        self.assertEqual(by_repo["ZhongZheng782/Future-Deck"]["target"], "/web/future-deck/")
