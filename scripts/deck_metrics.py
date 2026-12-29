"""Two summary figures per Deck for the public Deck Bar.

Only counts and dates leave this module; file names and contents never do.
"""
import base64
import csv
import io
import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

MANUAL = Path(__file__).resolve().parents[1] / "data" / "deck_metrics_manual.json"


class Repo:
    def __init__(self, get, slug):
        self.get, self.slug = get, slug
        self.as_of = None  # set when the figures describe an earlier moment than today

    def read(self, path=""):
        result = self.get(self.slug, path)
        if result is None:
            raise LookupError("not readable")
        return result

    def text(self, path):
        return base64.b64decode(self.read("/contents/" + path)["content"]).decode("utf-8-sig")

    def json(self, path):
        return json.loads(self.text(path))

    def count(self, pattern):
        tree = self.read("/git/trees/HEAD?recursive=1")
        if tree.get("truncated"):
            raise ValueError("file list is incomplete")
        return sum(1 for t in tree["tree"] if t["type"] == "blob" and re.fullmatch(pattern, t["path"]))

    def folders(self, parent):
        tree = self.read("/git/trees/HEAD?recursive=1")
        if tree.get("truncated"):
            raise ValueError("file list is incomplete")
        return len({t["path"].split("/")[1] for t in tree["tree"]
                    if t["path"].startswith(parent + "/") and t["path"].count("/") > 1})

    def pushed(self):
        return self.read()["pushed_at"][:10]


def metric(label, value):
    if value in (0, "", None):
        raise ValueError("no value for " + label)
    return {"label": label, "value": "{:,}".format(value) if isinstance(value, int) else str(value)}


def ux(r):
    # The same two totals the UX-Deck home page states.
    totals = re.search(r"共 (\d+) 個發布目標）與 (\d+) 組專案吉祥物", r.text("index.html"))
    return [metric("發布目標", totals and int(totals[1])),
            metric("專案吉祥物", totals and int(totals[2]))]


def skill(r):
    index = r.text("skills-index.yaml")
    date = re.search(r"generated_at:\s*['\"]?(\d{4}-\d\d-\d\d)", index)
    return [metric("技能", len(re.findall(r"(?m)^\s*- name:", index))),
            metric("索引日期", date and date[1])]


def analytics(r):
    return [metric("端點", len(r.json("data/endpoints.json")["endpoints"])),
            metric("最後更新", r.pushed())]


def pipeline(r):
    card = r.json("data/kpi.json")["card"]
    return [metric(card[key]["label"], card[key]["value"]) for key in ("stat1", "stat2")]


def llm(r):
    total = re.search(r"badge/Past_365_Calendar_Days-(\d+)-", r.text("README.md"))
    return [metric("近 365 天呼叫", total and int(total[1])),
            metric("供應商", r.count(r"llm/providers/(?!__init__)[^/]+\.py"))]


def docker(r):
    return [metric("映像", len(re.findall(r"(?m)^\| \*\*`", r.text("README.md")))),
            metric("最後更新", r.pushed())]


def data(r):
    rows = list(csv.reader(io.StringIO(r.text("StockID_TWSE_TPEX_focus.csv"))))
    return [metric("觀察名單", len([row for row in rows[1:] if any(row)])),
            metric("資料來源", r.folders("data"))]


def kol(r):
    # Registered bridge persons only; candidates are not counted.
    bridges = set(re.findall(r"(?m)^\| *(BRIDGE-\d+) *\|", r.text("bridges/README.md")))
    return [metric("KOL 人數", len(r.json("registry.json"))), metric("橋接人物", len(bridges))]


def photo(r):
    summary = r.json("reports/mobilebackup-pixel-current.summary.json")
    r.as_of = summary["scan_time_utc"][:10]
    return [metric("已掃描檔案", summary["manifest_file_count"]), metric("最後更新", r.pushed())]


SOURCES = {"UX-Deck": ux, "Skill-Deck": skill, "Analytics-Deck": analytics,
           "Pipeline-Deck": pipeline, "Llm-Deck": llm, "Docker-Deck": docker,
           "Data-Deck": data, "KOL-Deck": kol, "Photo-Deck": photo}


def add_metrics(result, slugs, get, previous=None):
    """Attach figures and the date they were taken.

    A Deck that cannot be read keeps its previous figures together with their old date.
    """
    today = datetime.now(timezone(timedelta(hours=8))).date().isoformat()
    old = {d["id"]: d for f in (previous or {}).get("families", []) for d in f["decks"]}
    manual = json.loads(MANUAL.read_text(encoding="utf-8")) if MANUAL.exists() else {}
    for family in result["families"]:
        for deck in family["decks"]:
            name = deck["id"]
            snapshot = manual.get(name, {})
            figures, as_of = snapshot.get("metrics"), snapshot.get("as_of")
            if name in SOURCES:
                try:
                    repo = Repo(get, slugs[name])
                    figures = SOURCES[name](repo)
                    as_of = repo.as_of or today
                except Exception as error:  # one unreadable Deck must not stop the list
                    # The message can carry private paths, so only the type is logged.
                    print("No new figures for %s (%s)" % (name, type(error).__name__))
                    figures, as_of = old.get(name, {}).get("metrics"), old.get(name, {}).get("as_of")
            if figures:
                deck["metrics"] = figures
                if as_of:
                    deck["as_of"] = as_of
