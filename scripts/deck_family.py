"""Read the central Markdown table. Only export explicitly approved fields."""
import re

HEADER = "| Deck | Repository | Family | Domain | 公開導覽 |"
PAGES = "https://wenchiehlee.github.io/Pipeline-Deck/"


def registry(text):
    section = text.partition("\n## Deck Family\n")[2].split("\n## ", 1)[0]
    if not section:
        return {}
    lines = section.strip().splitlines()
    if HEADER not in lines:
        raise ValueError("Missing Deck Family header")
    rows = {}
    names = set()
    for line in lines[lines.index(HEADER)+2:]:
        if not line.startswith("|") or not line.endswith("|"):
            raise ValueError("Malformed Deck Family table")
        name, link, family, domain, mode = [v.strip() for v in line[1:-1].split("|")]
        match = re.fullmatch(r"\[([\w.-]+/[\w.-]+)\]\(https://github.com/\1\)", link)
        restricted = re.fullmatch(r"\[授權\]\((https://[a-z0-9.-]+\.ts\.net/[a-z0-9-]+/)\)", mode)
        if restricted:
            mode = restricted[1]
        if (not match or not re.fullmatch(r"[A-Za-z0-9]+-Deck", name)
                or (not restricted and mode not in ("Portal", "—")) or not domain
                or family not in ("DevOps", "Investment", "Life")):
            raise ValueError("Invalid Deck Family row")
        slug = match[1].lower()
        if slug in rows or name.lower() in names:
            raise ValueError("Duplicate Deck Family entry")
        names.add(name.lower())
        rows[slug] = (name, family, domain, mode)
    if not rows:
        raise ValueError("Empty Deck Family")
    return rows


def public_cards(rows, repos):
    cards = []
    for slug, (name, family, _, mode) in rows.items():
        if slug not in repos or mode == "—":
            continue
        repo = repos[slug][1]
        if repo.get("disabled") or repo.get("archived"):
            continue
        card = dict(name=name, family=family)
        if mode == "Portal" and repo.get("private") is False:
            owner, project = repo["full_name"].split("/")
            card.update(portal=f"https://{owner.lower()}.github.io/{project}/",
                        repo="https://github.com/" + repo["full_name"])
        elif mode.startswith("https://") and repo.get("private"):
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
