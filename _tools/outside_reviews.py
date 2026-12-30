"""Who outside the project read a chapter and sent comments, from chapter_reviews.json. Used by chapter_record.py (the link on the
chapter's first page), book_text.py and Clinical_Nursing_Skills/_source/common.py (the thanks on "About This Book") and
make_reviewers.py (the page reviewers.html)."""
import html
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "chapter_reviews.json"), encoding="utf-8") as _fh:
    _D = json.load(_fh)
PEOPLE, REVIEWS = _D["people"], _D["reviews"]
LINK_TEXT = "See how this was reviewed"
for _r in REVIEWS:
    assert _r["who"] in PEOPLE and re.fullmatch(r"(Ch|CNS|SM)\d\d|SM[AB]", _r["chapter"]), _r


def of(code):
    return [r for r in REVIEWS if r["chapter"] == code]


def spot(code):
    """The chapter's place on reviewers.html, named like the places on the errata page: med-7, clinical-17, survival-1."""
    book, n = re.fullmatch(r"(Ch|CNS|SM)(\w+)", code).groups()
    return {"Ch": "med", "CNS": "clinical", "SM": "survival"}[book] + "-" + n.lstrip("0").lower()


def link(code, site="../"):
    """The link to how the chapter was reviewed, or nothing when nobody outside has read it yet."""
    return '<a href="%sreviewers#%s">%s</a>' % (site, spot(code), LINK_TEXT) if of(code) else ""


def names(code):
    who = list(dict.fromkeys(r["who"] for r in of(code)))
    out = [html.escape(PEOPLE[w]["name"], quote=False) for w in who]
    return out[0] if len(out) == 1 else "; ".join(out[:-1]) + "; and " + out[-1] if out else ""
