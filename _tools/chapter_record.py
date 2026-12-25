"""When each chapter last changed, and who has reviewed it. optimize_site.py puts both in the chapter's data:

    meta.latest   the last day its words changed. The page shows it as "Last updated", and it is dateModified in the structured data.
    meta.review   {"text": the sentence on the chapter's first page, "by": [{"name", "part", "date"}, ...]}

The dates are kept in chapter_dates.json, each with a fingerprint of the chapter's words. A new link address, picture or script is
not a change of words. When the words are not the ones on record, optimize_site.py writes today's date; do not edit the file by hand.

The reviewers of Medical-Surgical Nursing and Survival Math come from reviewers.json; those of Clinical Nursing Skills from
Clinical_Nursing_Skills/_source/REVIEWER_SIGNOFF.md. Add a name only when that person has signed off.
"""
import datetime
import hashlib
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATES = os.path.join(HERE, "chapter_dates.json")
REVIEWERS = os.path.join(HERE, "reviewers.json")
AUTHOR = "The author, Andrew Lee, RN, CCN(C), has reviewed all of the clinical content in this chapter."
MONTHS = "January February March April May June July August September October November December".split()
_dates = None


def words(D):
    """The words a reader sees in the chapter, without "About This Book"."""
    out = []

    def walk(v):
        if isinstance(v, str):
            out.append(v)
        elif isinstance(v, list):
            for x in v:
                walk(x)
        elif isinstance(v, dict):
            for k in sorted(v):
                if k not in ("id", "qids", "skill"):
                    walk(v[k])
    for p in D["pages"]:
        if p.get("kind") != "about":
            out += [p.get("title") or "", p.get("html") or "", p.get("case") or ""]
    walk([D["questions"], D.get("terms"), D["meta"].get("intro"), D["meta"].get("outcomes")])
    text = html.unescape(re.sub(r"<[^>]+>", " ", " ".join(out)))
    text = re.sub(r"\bopensourcenursing\.ca\S*", " ", text)
    return re.sub(r"\W+", " ", text).strip().lower()


def latest(page, D):
    global _dates
    if _dates is None:
        with open(DATES, encoding="utf-8") as fh:
            _dates = json.load(fh)
    mark = hashlib.sha256(words(D).encode("utf-8")).hexdigest()[:16]
    if _dates.get(page, [""])[0] != mark:
        _dates[page] = [mark, datetime.date.today().isoformat()]
    return _dates[page][1]


def save():
    """Called once, after the last chapter."""
    text = json.dumps(_dates, ensure_ascii=False, indent=0, sort_keys=True) + "\n"
    with open(DATES, encoding="utf-8") as fh:
        if fh.read() == text:
            return
    with open(DATES, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def long_date(d):
    y, m, day = d.split("-")
    return "%s %d, %s" % (MONTHS[int(m) - 1], int(day), y)


def review(page):
    if page.startswith("Clinical_Nursing_Skills/"):
        source = os.path.join(HERE, "..", "Clinical_Nursing_Skills", "_source")
        if source not in sys.path:
            sys.path.append(source)
        import common
        n = int(re.search(r"/CNS(\d\d)_", page)[1])
        r, q, by = common.REVIEWERS["chapters"].get(n), common.REVIEWERS["questions"].get(n), []
        if r:
            by.append({"name": r["name"], "part": r["scope"], "date": r["date"]})
        if q:
            by.append({"name": q["name"], "part": "Questions and rationales", "date": q["date"]})
        return {"text": common.reviewed(n), "by": by}
    with open(REVIEWERS, encoding="utf-8") as fh:
        by = json.load(fh)["chapters"].get(os.path.basename(page).split("_")[0], [])
    said = {"Whole chapter": "Signed off", "Critical steps only": "Critical steps signed off", "Questions and rationales": "Questions and rationales signed off"}
    text = AUTHOR + "".join(" %s by %s on %s." % (said[x["part"]], html.escape(x["name"]), long_date(x["date"])) for x in by)
    return {"text": text, "by": by}


def put_in(text, page):
    """The chapter with meta.latest and meta.review filled in."""
    at = text.index(">", text.index('<script id="data"')) + 1
    at += re.match(r'\s*\{\s*"meta":\s*', text[at:]).end()
    M, end = json.JSONDecoder().raw_decode(text[at:])
    D = json.loads(re.match(r".*?(?=</script>)", text[text.index('<script id="data"'):].split(">", 1)[1], re.S)[0])
    tight = text[at:at + end].startswith('{"book":"')
    M["latest"], M["review"] = latest(page, D), review(page)
    new = json.dumps(M, ensure_ascii=False, separators=(",", ":") if tight else None).replace("</", "<\\/")
    return text[:at] + new + text[at + end:]
