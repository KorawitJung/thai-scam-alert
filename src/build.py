"""Daily build: fetch scam headlines, update the store, write the site's data.

    python src/build.py                 # live: fetch, update data/, write site/data/dashboard.json
    python src/build.py --fixtures      # offline preview from tests/fixtures; marked "fixture"

Live data only: if any source fails, the build stops with an error and writes
nothing. A fixture build is marked "source": "fixture" and the deploy job
refuses to publish it (src/check_live.py).
"""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import content  # noqa: E402
import sources  # noqa: E402
from classify import scam_type  # noqa: E402
from scamtypes import OTHER, TYPES  # noqa: E402

BANGKOK = dt.timezone(dt.timedelta(hours=7))
KEEP_DAYS = 120       # how long headlines stay in data/items.json
WINDOW_DAYS = 30      # days shown on the site's charts
FETCH_DAYS = 7        # how far back each daily Google News search looks
GENERAL_QUERY = '"มิจฉาชีพ" OR "เตือนภัย หลอก"'


def norm(title):
    return re.sub(r"\s+", "", title).lower()


def collect(fetch_news, fetch_trends, days=FETCH_DAYS):
    """Run every search. Returns (headlines, trending). Raises SourceError."""
    found = []
    for query in [t["query"] for t in TYPES] + [GENERAL_QUERY]:
        for item in fetch_news(query, days):
            kind = scam_type(item["title"])
            if kind and item["published"]:
                found.append({**item, "type": kind})
    trending = []
    for row in fetch_trends():
        kind = scam_type(f'{row["term"]} {row["news_title"]}')
        if kind:
            trending.append({**row, "type": kind})
    return found, trending


def merge(store, found, today):
    oldest = (today - dt.timedelta(days=KEEP_DAYS)).isoformat()
    newest = (today + dt.timedelta(days=1)).isoformat()
    seen, out = set(), []
    for item in list(store) + list(found):
        item = {**item, "title": sources.clean_title(item["title"])}
        key = norm(item["title"])
        if key and key not in seen:
            seen.add(key)
            out.append(item)
    out = [i for i in out if oldest <= i["published"] <= newest]
    out.sort(key=lambda i: (i["published"], i["title"]), reverse=True)
    return out


def merge_trends(history, trending, today):
    day = today.isoformat()
    have = {(r["date"], r["term"]) for r in history}
    out = list(history) + [{**r, "date": day} for r in trending if (day, r["term"]) not in have]
    oldest = (today - dt.timedelta(days=KEEP_DAYS)).isoformat()
    return sorted([r for r in out if r["date"] >= oldest], key=lambda r: r["date"], reverse=True)


def dashboard(items, trends, warnings, today, source):
    dates = [(today - dt.timedelta(days=d)).isoformat() for d in range(WINDOW_DAYS - 1, -1, -1)]
    last7_from = (today - dt.timedelta(days=6)).isoformat()
    prev7_from = (today - dt.timedelta(days=13)).isoformat()
    index = {d: n for n, d in enumerate(dates)}

    def block(t):
        mine = [i for i in items if i["type"] == t["id"]]
        daily = [0] * WINDOW_DAYS
        for i in mine:
            if i["published"] in index:
                daily[index[i["published"]]] += 1
        return {
            "id": t["id"], "th": t["th"], "en": t["en"],
            "last7": sum(1 for i in mine if i["published"] >= last7_from),
            "prev7": sum(1 for i in mine if prev7_from <= i["published"] < last7_from),
            "daily": daily,
            "headlines": [_public(i) for i in mine[:5]],
        }

    types = [block(t) for t in TYPES]
    types.sort(key=lambda b: (-b["last7"], -b["prev7"]))
    types.append(block(OTHER))
    return {
        "source": source,
        "updated_at": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat(),
        "today": today.isoformat(),
        "dates": dates,
        "totals": {
            "last7": sum(b["last7"] for b in types),
            "prev7": sum(b["prev7"] for b in types),
            "stored": len(items),
        },
        "types": types,
        "latest": [_public(i) for i in items[:60]],
        "trends": [r for r in trends if r["date"] >= dates[-14]][:30],
        "warnings": warnings,
    }


def _public(i):
    return {k: i[k] for k in ("title", "source", "link", "published", "type")}


def brief(board):
    """drafts/brief.md: what the daily drafting routine should write about."""
    top = [t for t in board["types"] if t["id"] != "other" and t["last7"]][:3]
    lines = [f"# Draft brief {board['today']}", "",
             "Written by src/build.py. The drafting routine reads this (see ROUTINE.md).", ""]
    if not top:
        lines.append("No scam headlines in the last 7 days. Write nothing today.")
    for t in top:
        lines += [f"## {t['id']}: {t['th']['label']} ({t['last7']} headlines this week, {t['prev7']} last week)", ""]
        lines += [f"- {h['published']} {h['title']} ({h['source']}) {h['link']}" for h in t["headlines"]]
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def read_json(path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--fixtures", action="store_true", help="offline preview from tests/fixtures")
    ap.add_argument("--root", default=str(ROOT), help="repository folder (tests use a temp copy)")
    ap.add_argument("--days", type=int, default=FETCH_DAYS)
    args = ap.parse_args(argv)
    root = Path(args.root)
    today = dt.datetime.now(BANGKOK).date()

    if args.fixtures:
        fx = ROOT / "tests" / "fixtures"
        news = sources.parse_news((fx / "news.xml").read_bytes())
        fetch_news = lambda q, d: news  # noqa: E731
        fetch_trends = lambda: sources.parse_trends((fx / "trends.xml").read_bytes())  # noqa: E731
    else:
        fetch_news, fetch_trends = sources.fetch_news, sources.fetch_trends

    try:
        found, trending = collect(fetch_news, fetch_trends, args.days)
        # a fixture preview also shows drafts (marked as drafts) so the layout can be checked
        warnings = content.load_warnings(root / "content" / "warnings", approved_only=not args.fixtures)
    except (sources.SourceError, content.ContentError) as exc:
        print(f"STOP, nothing written: {exc}", file=sys.stderr)
        return 1

    if args.fixtures:
        items, trends = merge([], found, today), merge_trends([], trending, today)
    else:
        items = merge(read_json(root / "data" / "items.json", []), found, today)
        trends = merge_trends(read_json(root / "data" / "trends.json", []), trending, today)
        write_json(root / "data" / "items.json", items)
        write_json(root / "data" / "trends.json", trends)

    board = dashboard(items, trends, warnings, today, "fixture" if args.fixtures else "live")
    write_json(root / "site" / "data" / "dashboard.json", board)
    if not args.fixtures:
        (root / "drafts").mkdir(exist_ok=True)
        (root / "drafts" / "brief.md").write_text(brief(board), encoding="utf-8")
    print(f"{len(found)} scam headlines fetched, {len(items)} stored, "
          f"{board['totals']['last7']} in the last 7 days, {len(trending)} trending searches, "
          f"{len(warnings)} warnings on the site ({board['source']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
