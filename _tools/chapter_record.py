"""When each chapter last changed, who has reviewed it and how to cite it. optimize_site.py puts these in the chapter's data:

    meta.latest   the last day its words changed. The page shows it as "Last updated", and it is dateModified in the structured data.
    meta.review   {"text": the sentence on the chapter's first page, "by": [{"name", "part", "date"}, ...]}
    meta.cite     the citation of the chapter (APA 7), with its own address. meta.ids: a line with the book's ISBN and DOI, once there are any.
                  The year, edition, ISBN and DOI of each book are in books.json. The PDFs cite the whole book: cite_book().

The dates are kept in chapter_dates.json, each with a fingerprint of the chapter's words. A new link address, picture or script is
not a change of words. When the words are not the ones on record, optimize_site.py writes today's date; do not edit the file by hand.

The reviewers of Medical-Surgical Nursing and Survival Math come from reviewers.json; those of Clinical Nursing Skills from
Clinical_Nursing_Skills/_source/REVIEWER_SIGNOFF.md. Add a name only when that person has signed off.
People who sent comments without signing off are in chapter_reviews.json: their chapters get the link "See how this was reviewed".
"""
import datetime
import hashlib
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.append(HERE)
import outside_reviews

DATES = os.path.join(HERE, "chapter_dates.json")
REVIEWERS = os.path.join(HERE, "reviewers.json")
AUTHOR = "The author, Andrew Lee, RN, CCN(C), has reviewed all of the clinical content in this chapter."
MONTHS = "January February March April May June July August September October November December".split()
with open(os.path.join(HERE, "books.json"), encoding="utf-8") as _fh:
    BOOKS = json.load(_fh)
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
    """The review note, with the link to reviewers.html when somebody outside has read the chapter (chapter_reviews.json)."""
    note = _review(page)
    link = outside_reviews.link(os.path.basename(page).split("_")[0])
    if link:
        note["text"] += " " + link
    return note


def _review(page):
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
        label = "Draft for review. No outside clinician has signed off on this chapter yet. " if common.draft(n) else ""
        return {"text": label + common.reviewed(n), "by": by}
    with open(REVIEWERS, encoding="utf-8") as fh:
        by = json.load(fh)["chapters"].get(os.path.basename(page).split("_")[0], [])
    said = {"Whole chapter": "Signed off", "Critical steps only": "Critical steps signed off", "Questions and rationales": "Questions and rationales signed off"}
    text = AUTHOR + "".join(" %s by %s on %s." % (said[x["part"]], html.escape(x["name"]), long_date(x["date"])) for x in by)
    return {"text": text, "by": by}


# ---------------------------------------------------------------- citations
def sentence(title):
    """APA: capitals only for the first word, the first word after a colon, and names."""
    out = " ".join(w if re.match(r"(Canada|Canadian|Indigenous|HIV|IV)\b", w) else w.lower() for w in title.split(" "))
    return re.sub(r"(^|: )(\w)", lambda m: m[1] + m[2].upper(), out)


def _tail(b, address=None):
    """What follows the title of the book: edition, publisher, and the identifiers that exist."""
    out = " (%s). Open Source Nursing." % b["edition"]
    if b["isbn"]:
        out += " ISBN %s." % b["isbn"]
    links = (["https://doi.org/" + b["doi"]] if b["doi"] else []) + ([address] if address else [])
    return out + "".join(" " + u for u in links)


def cite_book(kind):
    b = BOOKS[kind]
    return "Lee, A. (%d). <em>%s</em>%s" % (b["year"], b["title"], _tail(b, None if b["doi"] else b["url"]))


def cite(kind, page, M):
    b = BOOKS[kind]
    address = "https://opensourcenursing.ca/" + page[:-5]
    label = M.get("label") or "Chapter %s" % M["chapter"]
    text = "Lee, A. (%d). %s: %s. In <em>%s</em>%s" % (b["year"], label, html.escape(sentence(M["title"]), quote=False), b["title"], _tail(b, address))
    return re.sub(r"https://\S+", lambda m: '<a href="%s" style="overflow-wrap:anywhere">%s</a>' % (m[0], m[0]), text)


def ids_line(kind):
    """The line under the citation, or nothing while the book has no ISBN or DOI."""
    b = BOOKS[kind]
    have = (["ISBN %s" % b["isbn"]] if b["isbn"] else []) + (['DOI <a href="https://doi.org/%s">%s</a>' % (b["doi"], b["doi"])] if b["doi"] else [])
    return '<p class="cite-ids">The book: %s</p>' % " · ".join(have) if have else ""


def ids(kind):
    """For the structured data of the book."""
    b, out = BOOKS[kind], {}
    if b["isbn"]:
        out["isbn"] = b["isbn"].replace("-", "")
    if b["doi"]:
        out.update(identifier="https://doi.org/" + b["doi"], sameAs="https://doi.org/" + b["doi"])
    return out


def kind(page):
    return {"M": "med", "C": "cns", "S": "sm"}[page[0]]


def put_in(text, page):
    """The chapter with meta.latest, meta.review and the citation filled in."""
    at = text.index(">", text.index('<script id="data"')) + 1
    at += re.match(r'\s*\{\s*"meta":\s*', text[at:]).end()
    M, end = json.JSONDecoder().raw_decode(text[at:])
    D = json.loads(re.match(r".*?(?=</script>)", text[text.index('<script id="data"'):].split(">", 1)[1], re.S)[0])
    tight = text[at:at + end].startswith('{"book":"')
    k = kind(page)
    M["latest"], M["review"], M["cite"], M["ids"] = latest(page, D), review(page), cite(k, page, M), ids_line(k)
    new = json.dumps(M, ensure_ascii=False, separators=(",", ":") if tight else None).replace("</", "<\\/")
    text = text[:at] + new + text[at + end:]
    if k != "cns":      # About This Book: med-surg gets it from book_text.about(), Survival Math from its page code
        return text
    block = json.dumps('<p class="cite">%s</p>%s' % (M["cite"], M["ids"]), ensure_ascii=False)[1:-1].replace("</", "<\\/")
    new, n = re.subn(r'<p class=\\"cite\\">.*?<\\?/p>(?:<p class=\\"cite-ids\\">.*?<\\?/p>)?', lambda m: block, text)
    assert n == 1, "%s: %d citations" % (page, n)
    return new
