"""Write the Deck Bar list from the central index.

Public (default): data/decks.json, filtered by each repository's visibility.
Full: every Deck, for the copy served inside the private network only.
"""
import argparse
import base64
import json
import os
from pathlib import Path

import requests

if __package__:
    from .deck_family import entries, full_list, public_list
    from .deck_metrics import add_metrics
else:
    from deck_family import entries, full_list, public_list
    from deck_metrics import add_metrics

CENTRAL = "ZhongZheng782/repo-map"
API = "https://api.github.com/repos/"
ROOT = Path(__file__).resolve().parents[1]


def get(slug, path=""):
    """GitHub API read with the owner's token. None means not found or no access."""
    owner = slug.split("/")[0]
    token = (os.environ.get("PAT_" + owner.upper().replace("-", "_"))
             or os.environ.get("GITHUB_TOKEN"))
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    response = requests.get(API + slug + path, headers=headers, timeout=30)
    if response.status_code == 404:
        return None
    # Any other failure stops the run, so the previous list stays published.
    response.raise_for_status()
    return response.json()


def central_index():
    head = get(CENTRAL, "/commits/main")
    if not head:
        raise RuntimeError("Central index is not readable with this token")
    content = get(CENTRAL, "/contents/MASTER_INDEX.md?ref=" + head["sha"])
    return base64.b64decode(content["content"]).decode("utf-8"), head["sha"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="include private Decks")
    parser.add_argument("--index", type=Path, help="read a local MASTER_INDEX.md")
    parser.add_argument("--version", help="list version when --index is used")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.index:
        if not args.version:
            parser.error("--index needs --version")
        text, version = args.index.read_text(encoding="utf-8"), args.version
    else:
        text, version = central_index()
    if args.full:
        if not args.output:
            parser.error("--full needs --output, outside any published directory")
        if args.output.resolve().is_relative_to(ROOT):
            parser.error("the full list must not be written inside the public site")
        result = full_list(text, version)
    else:
        flags = {}
        for entry in entries(text):
            repo = get(entry["slug"])
            if repo and not repo.get("archived") and not repo.get("disabled"):
                flags[entry["slug"].lower()] = repo.get("private") is not False
        result = public_list(text, version, flags)
        if not any("repo" in d for f in result["families"] for d in f["decks"]):
            raise RuntimeError("No repository is readable; keeping the previous list")
        published = ROOT / "data" / "decks.json"
        previous = json.loads(published.read_text(encoding="utf-8")) if published.exists() else None
        add_metrics(result, {e["name"]: e["slug"] for e in entries(text)}, get, previous)
    output = args.output or ROOT / "data" / "decks.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_name(output.name + ".tmp")
    temporary.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(output)
    print("Wrote %s list: %d Decks" % (result["scope"], sum(len(f["decks"]) for f in result["families"])))


if __name__ == "__main__":
    main()
