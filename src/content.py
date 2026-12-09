"""Read warning and short-video drafts from content/.

A file is front matter between --- lines, then the text:

    ---
    id: 2026-12-09-callcenter
    type: callcenter
    status: draft            # draft | approved
    date: 2026-12-09
    sources: https://a | https://b
    ---
    ## th
    ### Title
    One paragraph summary.
    - tip
    - tip
    ## en
    ...

Only status: approved files reach the website. The owner approves a draft with
the "Approve a draft" workflow or by editing the status line.
"""
from pathlib import Path

STATUSES = ("draft", "approved")


class ContentError(ValueError):
    pass


def parse(text, name="file"):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ContentError(f"{name}: must start with a --- front matter line")
    try:
        end = lines.index("---", 1)
    except ValueError:
        raise ContentError(f"{name}: front matter has no closing ---")
    meta = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, sep, value = line.partition(":")
        if not sep:
            raise ContentError(f"{name}: front matter line has no colon: {line!r}")
        meta[key.strip()] = value.split(" #", 1)[0].strip()
    for key in ("id", "type", "status", "date"):
        if not meta.get(key):
            raise ContentError(f"{name}: front matter needs {key}")
    if meta["status"] not in STATUSES:
        raise ContentError(f"{name}: status must be draft or approved, not {meta['status']!r}")
    meta["sources"] = [s.strip() for s in meta.get("sources", "").split("|") if s.strip()]
    return meta, "\n".join(lines[end + 1:]).strip()


def sections(body):
    """'## th' / '## en' blocks -> {lang: {title, summary, tips}}."""
    out, lang = {}, None
    for raw in body.splitlines():
        line = raw.strip()
        if line.startswith("## "):
            lang = line[3:].strip().lower()
            out[lang] = {"title": "", "summary": "", "tips": []}
        elif lang is None or not line:
            continue
        elif line.startswith("### "):
            out[lang]["title"] = line[4:].strip()
        elif line.startswith("- "):
            out[lang]["tips"].append(line[2:].strip())
        else:
            s = out[lang]["summary"]
            out[lang]["summary"] = (s + " " + line).strip()
    return out


def load_warnings(folder, approved_only=True):
    items = []
    for path in sorted(Path(folder).glob("*.md")):
        meta, body = parse(path.read_text(encoding="utf-8"), path.name)
        if approved_only and meta["status"] != "approved":
            continue
        text = sections(body)
        if "th" not in text or not text["th"]["title"]:
            raise ContentError(f"{path.name}: needs a '## th' section with a '### title'")
        items.append({**meta, "text": text})
    items.sort(key=lambda w: w["date"], reverse=True)
    return items
