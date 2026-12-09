"""Fetch headlines from Google News search RSS and Google Trends daily RSS (Thailand).

Both feeds are free and need no key. Any failure raises SourceError so the build
stops and publishes nothing (see README, "Live data only").
"""
import email.utils
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

NEWS_URL = "https://news.google.com/rss/search?q={q}&hl=th&gl=TH&ceid=TH:th"
TRENDS_URL = "https://trends.google.com/trending/rss?geo=TH"
USER_AGENT = "Mozilla/5.0 (compatible; thai-scam-alert/1.0)"


class SourceError(RuntimeError):
    pass


def http_get(url, tries=3, timeout=30):
    last = None
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except Exception as exc:  # network errors, HTTP errors, timeouts
            last = exc
            time.sleep(2 * (attempt + 1))
    raise SourceError(f"could not fetch {url}: {last}")


def news_url(query, days):
    return NEWS_URL.format(q=urllib.parse.quote(f"{query} when:{days}d"))


def _local(tag):
    return tag.rsplit("}", 1)[-1]


def _child(node, name):
    for c in node.iter():
        if c is not node and _local(c.tag) == name:
            return (c.text or "").strip()
    return ""


# Photo-gallery pages repeat one story as "... รูปที่ 3", "... รูปที่ 7" or "(6 ภาพ)".
_GALLERY = re.compile(r"\s*(รูปที่\s*\d+|\(\d+\s*ภาพ\))\s*$|^อัลบั้มภาพ\s*")


def clean_title(title):
    return _GALLERY.sub("", title).strip()


def _date(text):
    try:
        return email.utils.parsedate_to_datetime(text).date().isoformat()
    except (TypeError, ValueError):
        return ""


def parse_news(xml_bytes):
    """Google News RSS -> [{title, source, link, published}]."""
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError as exc:
        raise SourceError(f"Google News sent something that is not RSS: {exc}")
    if root.find("channel") is None:
        raise SourceError("Google News RSS has no <channel>")
    out = []
    for item in root.iter("item"):
        title = _child(item, "title")
        source = _child(item, "source")
        # Google News titles end with " - <source>"
        if source and title.endswith(" - " + source):
            title = title[: -len(source) - 3].strip()
        out.append({
            "title": clean_title(title),
            "source": source,
            "link": _child(item, "link"),
            "published": _date(_child(item, "pubDate")),
        })
    return out


def parse_trends(xml_bytes):
    """Google Trends daily RSS -> [{term, traffic, news_title, news_url}]."""
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError as exc:
        raise SourceError(f"Google Trends sent something that is not RSS: {exc}")
    if root.find("channel") is None:
        raise SourceError("Google Trends RSS has no <channel>")
    out = []
    for item in root.iter("item"):
        out.append({
            "term": _child(item, "title"),
            "traffic": _child(item, "approx_traffic"),
            "news_title": _child(item, "news_item_title"),
            "news_url": _child(item, "news_item_url"),
        })
    return out


def fetch_news(query, days):
    return parse_news(http_get(news_url(query, days)))


def fetch_trends():
    return parse_trends(http_get(TRENDS_URL))
