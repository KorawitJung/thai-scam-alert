"""Decide whether a headline is about a scam, and which kind."""
import re

from scamtypes import POLITICS_WORDS, SCAM_WORDS, TYPES


def _pattern(word):
    word = word.lower()
    if word.isascii():
        return re.compile(r"(?<![a-z0-9])" + re.escape(word) + r"(?![a-z0-9])")
    return re.compile(re.escape(word))


_SCAM = [_pattern(w) for w in SCAM_WORDS]
_POLITICS = [_pattern(w) for w in POLITICS_WORDS]
_TYPES = [(t["id"], [_pattern(w) for w in t["keywords"]]) for t in TYPES]


def _hits(patterns, text):
    return sum(1 for p in patterns if p.search(text))


def is_politics(text):
    return _hits(_POLITICS, text.lower()) > 0


def scam_type(text):
    """Return the scam type id for a headline, "other" for a scam of no known
    type, or None when the headline is not about a scam or is Thai politics."""
    text = text.lower()
    if is_politics(text):
        return None
    best, best_hits = None, 0
    for type_id, patterns in _TYPES:
        hits = _hits(patterns, text)
        if hits > best_hits:
            best, best_hits = type_id, hits
    scammy = _hits(_SCAM, text) > 0
    if best and (scammy or best_hits >= 2 or best in ("mule", "callcenter")):
        return best
    if scammy:
        return "other"
    return None
