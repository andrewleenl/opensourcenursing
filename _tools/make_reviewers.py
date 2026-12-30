"""Write reviewers.html, "How the Chapters Were Reviewed": the people outside the project who read a chapter, and what was done with it.

    python _tools/make_reviewers.py        then python optimize_site.py

The names, chapters and dates are in chapter_reviews.json; sign-offs come from chapter_record.py. The page frame is copied from accessibility.html.
Each chapter in the list links here ("See how this was reviewed"): reviewers#med-7, #clinical-17, #survival-1. Each person has a place too: #christine-jung.
"""
import glob
import html
import json
import os
import re

import chapter_record
from outside_reviews import PEOPLE, REVIEWS, of, spot

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
NAME, TITLE = "reviewers.html", "How the Chapters Were Reviewed"
DESC = "The people who have read chapters of the open nursing textbooks at OpenSourceNursing.ca and sent comments, the chapters each one read, and what changed."
FOLDERS = {"Ch": ("Medical-Surgical_Nursing", "Medical-Surgical Nursing"), "CN": ("Clinical_Nursing_Skills", "Clinical Nursing Skills"), "SM": ("Survival_Math", "Survival Math")}
CSS = """<style id="reviewers-style">
.rv{margin:0 0 18px;padding:16px 20px;border:1px solid var(--line);border-left:5px solid var(--accent);border-radius:8px;background:var(--surface)}
.rv h3{margin:0 0 6px}
.rv p,.rv ul{margin:6px 0}
.rv dl{display:grid;grid-template-columns:max-content minmax(0,1fr);gap:6px 18px;margin:10px 0 14px}
.rv dt{font-weight:700}
.rv dd{margin:0}
.rv .btn-row{margin-top:12px}
:is(.rv,.rv h3)[id]{scroll-margin-top:90px}
.rv:target{outline:3px solid var(--accent);outline-offset:2px}
@media (max-width:36em){.rv dl{grid-template-columns:minmax(0,1fr);gap:0}.rv dd{margin-bottom:8px}}
</style>
"""
INVITE = """<h2 id="review">Review a Chapter</h2>
<p>Nurses, educators and nursing students are welcome to review a chapter. Email Andrew with the chapter you would like to read, and he will send you the review form.</p>
<div class="btn-row"><a class="btn go" href="mailto:andrew@opensourcenursing.ca?subject=Reviewing%20a%20chapter&amp;body=Name%20and%20credentials%3A%0D%0AWhere%20I%20work%20or%20study%3A%0D%0AChapter%20I%20would%20like%20to%20review%3A%0D%0A">Offer to review a chapter</a></div>
"""
day = chapter_record.long_date
esc = lambda s: html.escape(s, quote=False)


def page_of(code):
    found = glob.glob(os.path.join(ROOT, FOLDERS[code[:2]][0], code + "_*.html"))
    assert len(found) == 1, (code, found)
    with open(found[0], encoding="utf-8") as fh:
        M = json.loads(re.search(r'<script id="data"[^>]*>(.*?)</script>', fh.read(), re.S)[1])["meta"]
    return FOLDERS[code[:2]][0] + "/" + os.path.basename(found[0]), "%s: %s" % (M.get("label") or "Chapter %s" % M["chapter"], M["title"])


def person(who):
    p, books = PEOPLE[who], {}
    for r in REVIEWS:
        if r["who"] == who:
            books.setdefault(FOLDERS[r["chapter"][:2]][1], []).append(r["chapter"])
    items = "".join('<li><em>%s</em>: %s</li>' % (b, "; ".join('<a href="#%s">%s</a>' % (spot(c), esc(page_of(c)[1])) for c in dict.fromkeys(cs))) for b, cs in books.items())
    more = '<div class="btn-row"><a class="btn outline sm" href="%s" rel="noopener">More about %s</a></div>' % (html.escape(p["link"]), esc(p["name"].split(",")[0])) if p["link"] else ""
    return '<section class="rv" id="%s"><h3>%s</h3>%s<p>Read and commented on:</p><ul>%s</ul>%s</section>' % (who, esc(p["name"]), "<p>%s</p>" % esc(p["bio"]) if p.get("bio") else "", items, more)


def chapter(code):
    file, title = page_of(code)
    note = chapter_record._review(file)
    signed = " ".join("%s, %s, on %s." % (esc(b["name"]), b["part"].lower(), day(b["date"])) for b in note["by"]) or "None yet"
    readers = "<br>".join('<a href="#%s">%s</a>, %s%s' % (r["who"], esc(PEOPLE[r["who"]]["name"]), day(r["date"]),
                          "" if not r["checked"] else ". Checked the changes the same day." if r["checked"] == r["date"] else ". Checked the changes on %s." % day(r["checked"])) for r in of(code))
    return ('<section class="rv" id="%s"><h3>%s</h3><dl><dt>Author’s review</dt><dd>Andrew Lee, RN, CCN(C), reviewed all of the clinical content.</dd>'
            '<dt>Outside reader</dt><dd>%s</dd><dt>Outside sign-off</dt><dd>%s</dd></dl>'
            '<div class="btn-row"><a class="btn sm" href="%s">Open the chapter</a><a class="btn outline sm" href="errata#%s">See the changes to this chapter</a></div></section>'
            % (spot(code), esc(title), readers, signed, file[:-5], spot(code)))


def main():
    with open(os.path.join(ROOT, "accessibility.html"), encoding="utf-8", newline="") as fh:
        s = fh.read()
    old, desc = re.search(r"<title>(.*?) ·", s)[1], re.search(r'<meta name="description" content="([^"]*)"', s)[1]
    s = s.replace(desc, DESC).replace("<title>" + old, "<title>" + TITLE).replace('content="%s ·' % old, 'content="%s ·' % TITLE)
    head, rest = s.split("</head>", 1)
    head = head.replace('opensourcenursing.ca/accessibility"', 'opensourcenursing.ca/reviewers"')
    order = list(FOLDERS)
    codes = sorted({r["chapter"] for r in REVIEWS}, key=lambda c: (order.index(c[:2]), c))
    body = """<p class="back"><a class="foot-link" href="./">&lsaquo; Home</a></p>
<p class="kicker">OpenSourceNursing.ca</p>
<h1>%s</h1>
<p class="lead">Andrew Lee, RN, CCN(C), wrote the three textbooks and has reviewed all of their clinical content. The people below read a chapter, sent comments and agreed to be named. Thank you to each of them. Their comments are their own and do not speak for their employers.</p>
<p>Each comment is checked against current sources, and Andrew decides what to change. Every change is dated in the <a href="errata">corrections log</a>. A comment is not a sign-off: when an outside reviewer signs off on a chapter, it is listed here with the date.</p>
<h2 id="people">The People</h2>
%s
""" % (TITLE, "\n".join(person(w) for w in PEOPLE if any(r["who"] == w for r in REVIEWS)))
    for k in order:
        mine = [c for c in codes if c[:2] == k]
        if mine:
            body += "<h2>%s</h2>\n%s\n" % (FOLDERS[k][1], "\n".join(chapter(c) for c in mine))
    body += INVITE
    rest = re.sub(r"(<main\b[^>]*>).*?(</main>)", lambda m: m[1] + "\n" + body + m[2], rest, flags=re.S)
    with open(os.path.join(ROOT, NAME), "w", encoding="utf-8", newline="") as fh:
        fh.write(head + CSS + "</head>" + rest)
    print("wrote", NAME)


if __name__ == "__main__":
    main()
