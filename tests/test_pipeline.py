import datetime as dt
import json
import shutil
from pathlib import Path

import pytest

import build
import check_live
import content
import sources
from classify import scam_type
from scamtypes import BY_ID, TYPES

ROOT = Path(__file__).resolve().parent.parent
FX = ROOT / "tests" / "fixtures"
TODAY = dt.date(2026, 12, 9)


@pytest.mark.parametrize("title,expected", [
    ("แก๊งคอลเซ็นเตอร์อ้างเป็นตำรวจ หลอกครูเกษียณโอนเงิน", "callcenter"),
    ("จับนักศึกษารับจ้างเปิดบัญชีม้า", "mule"),
    ("SMS ปลอมแจ้งคืนค่าไฟ ลิงก์พาไปติดตั้งแอปดูดเงิน", "phishing"),
    ("เตือน AI ปลอมเสียงลูกหลาน หลอกขอเงินด่วน", "deepfake"),
    ("มิจฉาชีพมุกใหม่ อ้างแจกเงินช่วยเหลือ", "other"),
    ("ราคาทองวันนี้ปรับขึ้น", None),
    ("แก๊งค้ายารายใหญ่ถูกรวบ", None),
])
def test_headlines_are_sorted_into_the_right_scam_type(title, expected):
    assert scam_type(title) == expected


def test_thai_politics_is_dropped_even_when_it_mentions_fraud():
    assert scam_type("ป.ป.ช. ชี้มูลทุจริต มีการฉ้อโกงงบ") is None
    assert scam_type("พรรคฝ่ายค้านเตือนภัยมิจฉาชีพ") is None


def test_english_keywords_match_whole_words_only():
    # "ai" must not match inside "thai"
    assert scam_type("thai police warn of scam calls") == "other"


def test_every_type_has_complete_bilingual_text():
    for t in TYPES:
        for lang in ("th", "en"):
            assert t[lang]["label"] and len(t[lang]["flags"]) == 3 and len(t[lang]["do"]) == 3, t["id"]
    assert len(BY_ID) == len(TYPES) + 1


def test_google_news_rss_is_parsed_and_the_source_is_cut_from_the_title():
    items = sources.parse_news(FX.joinpath("news.xml").read_bytes())
    first = items[0]
    assert first["source"] and not first["title"].endswith(first["source"])
    assert first["link"].startswith("https://")
    assert len(first["published"]) == 10


def test_google_trends_rss_is_parsed():
    rows = sources.parse_trends(FX.joinpath("trends.xml").read_bytes())
    assert rows[0] == {"term": "แก๊งคอลเซ็นเตอร์", "traffic": "2000+",
                       "news_title": "รวบแก๊งคอลเซ็นเตอร์ หลอกเหยื่อทั่วประเทศ",
                       "news_url": "https://example.com/t1"}


def test_an_html_error_page_is_a_source_error():
    with pytest.raises(sources.SourceError):
        sources.parse_news(b"<html><body>Sorry</body></html>")


def _repo_copy(tmp_path):
    shutil.copytree(ROOT / "content", tmp_path / "content")
    (tmp_path / "data").mkdir()
    return tmp_path


def test_a_failing_source_writes_nothing(tmp_path, monkeypatch):
    root = _repo_copy(tmp_path)
    (root / "data" / "items.json").write_text("[]")

    def broken(*a):
        raise sources.SourceError("down")

    monkeypatch.setattr(sources, "fetch_news", broken)
    assert build.main(["--root", str(root)]) == 1
    assert (root / "data" / "items.json").read_text() == "[]"
    assert not (root / "site").exists()
    assert not (root / "drafts").exists()


def test_a_live_build_updates_the_store_and_dedupes(tmp_path, monkeypatch):
    root = _repo_copy(tmp_path)
    day = dt.datetime.now(build.BANGKOK).date().isoformat()
    item = {"title": "แก๊งคอลเซ็นเตอร์หลอกโอนเงิน", "source": "S", "link": "https://x", "published": day}
    monkeypatch.setattr(sources, "fetch_news", lambda q, d: [item, dict(item, link="https://y")])
    monkeypatch.setattr(sources, "fetch_trends", lambda: [])
    for _ in range(2):
        assert build.main(["--root", str(root)]) == 0
    stored = json.loads((root / "data" / "items.json").read_text())
    assert len(stored) == 1 and stored[0]["type"] == "callcenter"
    board = json.loads((root / "site" / "data" / "dashboard.json").read_text())
    assert board["source"] == "live" and board["types"][0]["id"] == "callcenter"
    assert board["types"][0]["last7"] == 1 and board["types"][0]["daily"][-1] == 1
    assert "callcenter" in (root / "drafts" / "brief.md").read_text()


def test_old_headlines_leave_the_store():
    old = {"title": "a", "published": "2026-01-01", "type": "other"}
    new = {"title": "b", "published": "2026-12-08", "type": "other"}
    assert build.merge([old], [new], TODAY) == [new]


def test_last7_and_prev7_split_on_the_right_day():
    items = [{"title": str(n), "source": "", "link": "", "type": "loan",
              "published": (TODAY - dt.timedelta(days=n)).isoformat()} for n in range(14)]
    board = build.dashboard(items, [], [], TODAY, "live")
    loan = next(t for t in board["types"] if t["id"] == "loan")
    assert (loan["last7"], loan["prev7"]) == (7, 7)
    assert len(board["dates"]) == build.WINDOW_DAYS and board["dates"][-1] == TODAY.isoformat()


def test_the_deploy_check_refuses_fixture_data_and_passes_live_data(tmp_path):
    path = tmp_path / "d.json"
    path.write_text(json.dumps({"source": "fixture", "types": [1]}))
    assert check_live.check(path)
    path.write_text(json.dumps({"source": "live", "types": [1]}))
    assert check_live.check(path) is None


WARNING = """---
id: w1
type: callcenter
status: {status}
date: 2026-12-09
sources: https://a | https://b
---
## th
### หัวข้อ
สรุป
บรรทัดสอง
- ข้อหนึ่ง
## en
### Title
Summary
- Tip
"""


def test_only_approved_warnings_reach_the_site(tmp_path):
    (tmp_path / "a.md").write_text(WARNING.format(status="approved"), encoding="utf-8")
    (tmp_path / "b.md").write_text(WARNING.format(status="draft").replace("id: w1", "id: w2"), encoding="utf-8")
    shown = content.load_warnings(tmp_path)
    assert [w["id"] for w in shown] == ["w1"]
    assert shown[0]["sources"] == ["https://a", "https://b"]
    assert shown[0]["text"]["th"] == {"title": "หัวข้อ", "summary": "สรุป บรรทัดสอง", "tips": ["ข้อหนึ่ง"]}


def test_a_typo_in_status_stops_the_build(tmp_path):
    (tmp_path / "a.md").write_text(WARNING.format(status="aproved"), encoding="utf-8")
    with pytest.raises(content.ContentError):
        content.load_warnings(tmp_path)


def test_every_file_in_content_parses():
    for folder in ("warnings", "videos"):
        for path in (ROOT / "content" / folder).glob("*.md"):
            meta, _ = content.parse(path.read_text(encoding="utf-8"), path.name)
            assert meta["type"] in BY_ID, path.name
    content.load_warnings(ROOT / "content" / "warnings", approved_only=False)


def test_photo_gallery_copies_of_one_story_count_once():
    a = {"title": "นนท์ เอาคืนมิจฉาชีพ ! รูปที่ 9", "published": "2026-12-08", "type": "other"}
    b = {"title": "นนท์ เอาคืนมิจฉาชีพ ! รูปที่ 12", "published": "2026-12-08", "type": "other"}
    c = {"title": "อัลบั้มภาพ กัน เคลื่อนไหว บัญชีม้า (6 ภาพ)", "published": "2026-12-08", "type": "mule"}
    out = build.merge([a], [b, c], TODAY)
    assert [i["title"] for i in out] == ["นนท์ เอาคืนมิจฉาชีพ !", "กัน เคลื่อนไหว บัญชีม้า"]
