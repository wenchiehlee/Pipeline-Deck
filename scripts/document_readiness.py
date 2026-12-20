"""Document readiness for the portal's GitHub inventory. Never persist document text."""
import base64
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from functools import lru_cache
import json
import posixpath
import re
from urllib.parse import unquote, urlsplit, quote

if __package__:
    from .deck_family import registry, public_cards
else:
    from deck_family import registry, public_cards

CENTRAL = "zhongzheng782/repo-map"
FILES = ("README.md", "MASTER_INDEX.md")
STATES = ("Ready", "Partial", "Missing", "Unknown", "Exempt")
DOMAINS = ("Central Hub", "股票分析", "家庭助手", "旅行助手", "飲控助手", "底層邏輯", "跨領域服務")
GITHUB = re.compile(r"https://github\.com/([\w.-]+/[\w.-]+)")


def visible(text):
    fence = None
    for line in re.sub(r"<!--.*?-->", "", text, flags=re.S).splitlines():
        if fence:
            if re.fullmatch(r" {0,3}" + fence + r"\s*", line):
                fence = None
            continue
        marker = re.match(r" {0,3}([~]{3,}|[\x60]{3,})", line)
        if marker:
            fence = marker[1][0] + "{%d,}" % len(marker[1])
        elif not line.startswith(("    ", "\t")):
            yield line


def mapping(text, decks=None):
    if not text:
        return None
    result = {}
    domain = None
    for line in visible(text):
        if line.startswith("##"):
            title = line.lstrip("# ").strip()
            domain = title if title in DOMAINS else None
        if domain:
            for slug in GITHUB.findall(line):
                result.setdefault(slug.lower().removesuffix(".git"), set()).add(domain)
    for slug, (_, _, domain, _) in (registry(text) if decks is None else decks).items():
        if domain not in DOMAINS:
            raise ValueError("Unknown Deck domain")
        result.setdefault(slug, set()).add(domain)
    return result if CENTRAL in result else None


def links(text):
    text = re.sub(r"\x60[^\x60\n]*\x60", "", text)
    return re.findall(r'(?<!!)\[[^\]\n]*\]\(\s*<?([^\s)>]+)', text)


def entry(text):
    lines = "\n".join(visible(text))
    first = re.search(r"^ {0,3}#{2,6}[ \t]+(.+)$", lines, re.M)
    if not first or first[0].strip() != "## 入口":
        return False, []
    body = re.split(r"^ {0,3}#{1,6}\s", lines[first.end():], maxsplit=1, flags=re.M)[0]
    return True, links(body)


def combine(values):
    return False if False in values else None if None in values else True


def status(checks):
    if False in (checks[0], checks[3]):
        return "Missing"
    if None in (checks[0], checks[3]):
        return "Unknown"
    if False in checks:
        return "Partial"
    return "Unknown" if None in checks else "Ready"


class Inventory:
    def __init__(self, sessions, targets):
        self.sessions = sessions
        self.repos = {r["full_name"].lower(): (org, r) for org, r in targets
                      if not r.get("archived")}

    def get(self, slug, endpoint, **params):
        org, repo = self.repos[slug]
        response = self.sessions[org].get(
            "https://api.github.com/repos/" + repo["full_name"] + "/" + endpoint,
            params=params, timeout=12, allow_redirects=False)
        if response.status_code != 200:
            raise ValueError("unverified")
        return response.json()

    @lru_cache(maxsize=None)
    def tree(self, slug, ref="HEAD"):
        data = self.get(slug, "git/trees/" + quote(ref, safe=""))
        if data.get("truncated"):
            raise ValueError("incomplete tree")
        return {item["path"]: item for item in data["tree"]}

    @lru_cache(maxsize=None)
    def document(self, slug, path):
        item = self.tree(slug).get(path)
        if not item:
            return ""
        try:
            if item.get("size", 0) > 2_000_000 or item.get("mode") == "120000":
                return None
            data = self.get(slug, "git/blobs/" + item["sha"])
            return base64.b64decode(data["content"]).decode("utf-8-sig")
        except Exception:
            return None

    def check_link(self, slug, link):
        try:
            url = urlsplit(link)
            ref = "HEAD"
            path = unquote(url.path)
            if url.netloc or url.scheme:
                if url.hostname != "github.com":
                    return None
                parts = path.strip("/").split("/")
                if len(parts) < 2:
                    return None
                slug = "/".join(parts[:2]).lower().removesuffix(".git")
                if slug not in self.repos:
                    return None
                if len(parts) == 2:
                    return True
                if len(parts) < 5 or parts[2] not in ("tree", "blob"):
                    return None
                ref, path = parts[3], "/".join(parts[4:])
            if url.fragment or path.startswith("/"):
                return None
            path = posixpath.normpath(path)
            if path == ".":
                return True
            for part in path.split("/"):
                item = self.tree(slug, ref).get(part)
                if not item:
                    return False
                ref = item["sha"]
            return True
        except Exception:
            return None

    def freshness(self, slug):
        # Compare the older document against the latest repository activity.
        try:
            def last(path):
                params = {"path": path} if path else {}
                stamp = self.get(slug, "commits", per_page=1, **params)[0]["commit"]["committer"]["date"]
                return datetime.fromisoformat(stamp.replace("Z", "+00:00"))
            head = last(None)
            return max(0, (head - min(last(path) for path in FILES)).days)
        except Exception:
            return None

    def inspect(self, slug):
        _, repo = self.repos[slug]
        domains = sorted(self.domains.get(slug, [])) if self.domains else []
        row = dict(repo=repo["full_name"], domains=domains, lifecycle="Unclassified",
                   checks=[None]*8, status="Unknown", lag=None)
        if slug in self.exempt:
            row.update(status="Exempt", lifecycle="Exempt")
            return row
        if repo.get("disabled"):
            row["lifecycle"] = "Disabled"
            return row
        row["lifecycle"] = "Non-archived"
        checks = row["checks"]
        checks[5] = bool(domains) if self.domains else None
        try:
            tree = self.tree(slug)
            for i, path in zip((0, 3), FILES):
                checks[i] = path in tree and tree[path]["type"] == "blob"
            readme, index = (self.document(slug, path) for path in FILES)
            if readme is not None:
                first, urls = entry(readme)
                checks[1] = first
                checks[4] = bool(urls) and urls[0] in (FILES[1], "./"+FILES[1])
                checks[2] = bool(urls) and combine([self.check_link(slug, u) for u in urls[:30]]
                                                    + ([None] if len(urls) > 30 else []))
            if index is not None and checks[3]:
                cross = [u for u in links("\n".join(visible(index))) if GITHUB.match(u)]
                checks[6] = bool(index.strip()) and combine([self.check_link(slug, u) for u in cross[:100]]
                                                           + ([None] if len(cross) > 100 else []))
            if checks[0] and checks[3]:
                row["lag"] = self.freshness(slug)
                if row["lag"] is not None:
                    checks[7] = row["lag"] <= 90
            row["status"] = status(checks)
        except Exception:
            row["status"] = "Unknown"
        return row

    def scan(self, exempt=()):
        self.exempt = {s.lower() for s in exempt}
        self.decks = {}
        try:
            text = self.document(CENTRAL, FILES[1]) or ""
            decks = registry(text)
            self.domains = mapping(text, decks)
            if self.domains:
                self.decks = decks
        except Exception:
            self.domains = None
        with ThreadPoolExecutor(max_workers=4) as pool:
            return list(pool.map(self.inspect, sorted(self.repos)))


def report(inventory, previous, token, exempt=()):
    rows = inventory.scan(exempt)
    counts = Counter(row["status"] for row in rows)
    public, private = [], []
    for row in rows:
        repo = inventory.repos[row["repo"].lower()][1]
        (private if repo.get("private", True) else public).append(row)
    today = datetime.now(timezone.utc).date().isoformat()
    # Older totals combined archived and manually exempt repositories.
    history = [r for r in previous
               if r.get("scope") == "non-archived" and r["date"] < today][-29:]
    history.append(dict(date=today, scope="non-archived", total=len(rows), **counts))
    result = dict(total=len(rows), counts=dict(counts), history=history, rows=public,
                  private_count=len(private), mapping_available=inventory.domains is not None,
                  metrics=[sum(r["checks"][i] is True for r in rows) for i in range(8)])
    if inventory.domains is not None:
        mapped = [r for r in rows if r["domains"]]
        states = Counter(r["status"] for r in mapped)
        result["mapped"] = dict(total=len(mapped), counts=dict(states),
                                private_count=sum(bool(r["domains"]) for r in private),
                                metrics=[sum(r["checks"][i] is True for r in mapped) for i in range(8)])
        history[-1]["mapped"] = dict(total=len(mapped), **states)
        # Expose only the count. The central index can reference private projects.
        result["outside_inventory"] = len(inventory.domains.keys() - inventory.repos.keys())
    if inventory.decks:
        result["cards"] = public_cards(inventory.decks, inventory.repos)
        for row in private:
            deck = inventory.decks.get(row["repo"].lower())
            if deck and deck[3].startswith("https://"):
                row["deck"] = deck[0]
                row["deck_url"] = deck[3] + "#repo=" + quote(row["repo"], safe="/")
    if private and token:
        if __package__:
            from .encrypt_private_report import encrypt_markdown
        else:
            from encrypt_private_report import encrypt_markdown
        result["encrypted"] = encrypt_markdown(json.dumps(private), token)
    return result
