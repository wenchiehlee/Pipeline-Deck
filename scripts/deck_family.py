"""Read the central Markdown table. Only export explicitly approved fields."""
import re

HEADER = "| Deck | Repository | Family | Domain | 公開導覽 |"
PORTAL_HEADER = HEADER.replace("Domain |", "Domain | Portal |")
COMPACT_HEADER = "| Deck | Repository | Family | Domain | Portal |"
NEW_HEADER = "| Deck | Repository | Family | Domain | Icon | 公開範圍 | 狀態 | Portal |"
PAGES = "https://wenchiehlee.github.io/Pipeline-Deck/"
FAMILIES = ("DevOps", "Investment", "Life")
VISIBILITY = {"公開": "public", "授權": "restricted", "私人": "private"}
STATUS = {"已上線": "live", "未部署": "not_deployed", "受阻": "blocked"}
ICONS = {"UX-Deck": "🦌", "Skill-Deck": "🐇", "Analytics-Deck": "📊", "Pipeline-Deck": "⚙️",
         "Data-Deck": "📈", "Llm-Deck": "🧠", "Docker-Deck": "🐳",
         "Secret-Deck": "🔑", "Company-Deck": "🏢", "Theme-Deck": "🧩", "KOL-Deck": "🎤",
         "Map-Deck": "🗺️", "Mail-Deck": "✉️", "Photo-Deck": "📷", "Book-Deck": "📚",
         "Music-Deck": "🎵"}


def _section(text):
    return text.partition("\n## Deck Family\n")[2].split("\n## ", 1)[0]


def _url(cell, repo):
    """Return the address in a Portal cell, or None when there is no link."""
    if cell in ("未確認", "待驗證"):
        return None
    pages = re.fullmatch(r"\[Pages\]\((https://[A-Za-z0-9-]+\.github\.io/[\w.-]+/)\)", cell)
    if pages:
        return pages[1]
    nas = re.fullmatch(r"\[NAS(?: · (?:授權|404))?\]\((https://[a-z0-9.-]+\.ts\.net/[a-z0-9-]+/)"
                       r"(#repo=([\w.-]+/[\w.-]+))?\)", cell)
    if not nas or (nas[3] and nas[3] != repo):
        raise ValueError("Invalid Portal link")
    return nas[1] + (nas[2] or "")


def entries(text):
    """Every Deck in the compact or extended table, with visibility and status."""
    lines = _section(text).strip().splitlines()
    header = next((h for h in (NEW_HEADER, COMPACT_HEADER) if h in lines), None)
    if header is None:
        raise ValueError("Missing Deck Family header")
    result, names, repos = [], set(), set()
    for line in lines[lines.index(header)+2:]:
        if not line.startswith("|") or not line.endswith("|"):
            raise ValueError("Malformed Deck Family table")
        cells = [v.strip() for v in line[1:-1].split("|")]
        if len(cells) != header.count("|") - 1:
            raise ValueError("Malformed Deck Family table")
        name, link, family, domain = cells[:4]
        match = re.fullmatch(r"\[([\w.-]+/[\w.-]+)\]\(https://github.com/\1\)", link)
        if (not match or not re.fullmatch(r"[A-Za-z0-9]+-Deck", name)
                or family not in FAMILIES or not domain):
            raise ValueError("Invalid Deck Family row")
        portal = cells[-1]
        url = _url(portal, match[1])
        if header == NEW_HEADER:
            icon, visibility, status = cells[4], VISIBILITY.get(cells[5]), STATUS.get(cells[6])
            if (not icon or not visibility or not status or (status == "live" and not url)
                    or (family == "Life" and visibility != "private")):
                raise ValueError("Invalid Deck Family row")
        else:
            icon = ICONS.get(name, "🔗")
            status = ("blocked" if "· 404]" in portal else "live" if url else "not_deployed")
            visibility = ("private" if family == "Life"
                          else "restricted" if portal.startswith("[NAS · 授權]")
                          else "private" if portal.startswith("[NAS") else "public")
        slug = match[1].lower()
        if slug in repos or name.lower() in names:
            raise ValueError("Duplicate Deck Family entry")
        repos.add(slug)
        names.add(name.lower())
        result.append(dict(name=name, slug=match[1], family=family, domain=domain, icon=icon,
                           visibility=visibility, status=status, url=url))
    if not result:
        raise ValueError("Empty Deck Family")
    return result


def registry(text):
    section = text.partition("\n## Deck Family\n")[2].split("\n## ", 1)[0]
    if not section:
        return {}
    lines = section.strip().splitlines()
    if NEW_HEADER in lines:
        rows = {}
        for e in entries(text):
            mode = "—"
            if e["status"] == "live" and e["visibility"] != "private":
                mode = "Portal" if e["visibility"] == "public" else "授權"
            rows[e["slug"].lower()] = (e["name"], e["family"], e["domain"], mode,
                                       e["url"] if mode != "—" else None)
        return rows
    header = next((h for h in (COMPACT_HEADER, PORTAL_HEADER, HEADER) if h in lines), None)
    if header not in lines:
        raise ValueError("Missing Deck Family header")
    rows = {}
    names = set()
    for line in lines[lines.index(header)+2:]:
        if not line.startswith("|") or not line.endswith("|"):
            raise ValueError("Malformed Deck Family table")
        cells = [v.strip() for v in line[1:-1].split("|")]
        if header == COMPACT_HEADER:
            name, link, family, domain, portal = cells
            mode = "—"
            if portal.startswith("[Pages]("):
                mode = "Portal"
            elif portal.startswith("[NAS · 授權]("):
                mode = "授權"
                portal = portal.replace("[NAS · 授權]", "[NAS]", 1)
        elif header == PORTAL_HEADER:
            name, link, family, domain, portal, mode = cells
        else:
            # Legacy snapshots predate the separate Portal column.
            name, link, family, domain, mode = cells
            portal = mode.replace("[授權]", "[NAS]")
            if mode.startswith("[授權]"):
                mode = "授權"
        match = re.fullmatch(r"\[([\w.-]+/[\w.-]+)\]\(https://github.com/\1\)", link)
        url = None
        if mode == "Portal" and header != HEADER:
            pages = re.fullmatch(r"\[Pages\]\((https://[A-Za-z0-9-]+\.github\.io/[\w.-]+/)\)", portal)
            if not pages:
                raise ValueError("Expected a GitHub Pages URL")
            url = pages[1]
        if mode == "授權":
            nas = re.fullmatch(r"\[NAS\]\((https://[a-z0-9.-]+\.ts\.net/[a-z0-9-]+/)(#repo=[\w.-]+/[\w.-]+)?\)", portal)
            if not nas or (nas[2] and (not match or nas[2] != "#repo=" + match[1])):
                raise ValueError("Invalid restricted portal")
            url = nas[1] + (nas[2] or "")
            if header == HEADER:
                url += "#repo=" + match[1]
        if (not match or not re.fullmatch(r"[A-Za-z0-9]+-Deck", name)
                or mode not in ("Portal", "授權", "—") or not domain
                or family not in ("DevOps", "Investment", "Life")):
            raise ValueError("Invalid Deck Family row")
        slug = match[1].lower()
        if slug in rows or name.lower() in names:
            raise ValueError("Duplicate Deck Family entry")
        names.add(name.lower())
        rows[slug] = (name, family, domain, mode, url)
    if not rows:
        raise ValueError("Empty Deck Family")
    return rows


def public_cards(rows, repos):
    cards = []
    for slug, (name, family, _, mode, url) in rows.items():
        if slug not in repos or mode == "—":
            continue
        repo = repos[slug][1]
        if repo.get("disabled") or repo.get("archived"):
            continue
        card = dict(name=name, family=family)
        if mode == "Portal" and repo.get("private") is False:
            owner, project = repo["full_name"].split("/")
            card.update(portal=url or f"https://{owner.lower()}.github.io/{project}/",
                        repo="https://github.com/" + repo["full_name"])
        elif mode == "授權" and repo.get("private"):
            card.update(portal=PAGES + "#" + name.lower(), restricted=True)
        else:
            continue
        cards.append(card)
    return cards


def update_family(path, cards):
    text = path.read_text(encoding="utf-8")
    start, end = "<!-- DECK_START -->", "<!-- DECK_END -->"
    before, rest = text.split(start)
    _, after = rest.split(end)
    lines = []
    for card in cards:
        label = "授權入口" if card.get("restricted") else "Portal"
        link = f"[{label}]({card['portal']})"
        if "repo" in card:
            link += f" · [Repo]({card['repo']})"
        lines.append(f"| {card['name']} | {card['family']} | {link} |")
    table = ["| Deck | Family | Links |", "| --- | --- | --- |", *lines]
    path.write_text(before + start + "\n\n" + "\n".join(table) + "\n\n" + end + after,
                    encoding="utf-8")


def _families(decks):
    families = []
    for family in FAMILIES:
        members = [deck for name, deck in decks if name == family]
        if members:
            families.append(dict(id=family, label=family + " Family", decks=members))
    return families


def full_list(text, version):
    """Every Deck. Only for the list served inside the private network."""
    decks = []
    for e in entries(text):
        deck = dict(id=e["name"], icon=e["icon"], status=e["status"],
                    repo="https://github.com/" + e["slug"])
        if e["status"] == "live":
            deck["portal"] = e["url"]
        decks.append((e["family"], deck))
    return dict(schema=1, version=version, scope="full", families=_families(decks))


def public_list(text, version, private_flags):
    """Every Deck by name, with links for the ones that are running.

    A live private Deck publishes its private-network and repository addresses (owner's
    choice); both still require sign-in or network access to open.

    private_flags maps a lowercase slug to GitHub's private flag; unknown counts as private.
    """
    decks = []
    for e in entries(text):
        private = private_flags.get(e["slug"].lower())
        deck = dict(id=e["name"], icon=e["icon"], status=e["status"])
        if e["visibility"] == "public" and private is False:
            deck["repo"] = "https://github.com/" + e["slug"]
            if e["status"] == "live":
                deck["portal"] = e["url"]
        elif e["visibility"] == "restricted" and private is True and e["status"] == "live":
            deck.update(portal=PAGES + "#" + e["name"].lower(), restricted=True)
        elif e["visibility"] == "private" and private is True and e["status"] == "live":
            deck.update(portal=e["url"], repo="https://github.com/" + e["slug"])
        decks.append((e["family"], deck))
    return dict(schema=1, version=version, scope="public", families=_families(decks))
