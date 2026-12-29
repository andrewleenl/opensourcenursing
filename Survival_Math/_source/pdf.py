#!/usr/bin/env python3
"""Build the Survival Math PDF from the same chapter source as the web pages.

Usage: python3 pdf.py <reference_chapter.html> <out.pdf>
Needs WeasyPrint (pip install weasyprint) and the fonts in pdf/fonts.
"""
import base64
import os, re, sys, html as H
from pathlib import Path
from weasyprint import HTML
sys.path.append(str(Path(__file__).resolve().parents[2] / "_tools"))
import chapter_record
import bookindex
import figures
from lib import BOOK, AUTHOR, FILES, TITLES, TOC_FILE, SHEET_FILE, GLOSS_FILE, APPS, NOTES, REFS_HTML, MAKING_HTML, fmt, glue
from capture import collect

HERE = Path(__file__).parent
REF, OUT = sys.argv[1], Path(sys.argv[2])
ALL = collect(REF)
CH = [c for c in ALL if c["n"] not in APPS]
assert [c["n"] for c in CH] == list(range(1, 16))
ONLY = {x for x in os.environ.get("ONLY", "").split()}   # for a quick look at the layout: ONLY="4 5"
APP = [c for c in ALL if c["n"] in APPS]
NAME = {**{n: f"Chapter {n}" for n in TITLES}, **{k: f"Appendix {k}" for k in APPS}}
TITLES = {**TITLES, **{k: t for k, (f, t) in APPS.items()}}
FILE2N = {**{f: n for n, f in FILES.items()}, **{f: k for k, (f, t) in APPS.items()}}

LAKE, MAPLE, INK, MUTED, LINE, TINT, SAND = "#1E3A5F", "#B3261E", "#1D2733", "#5B6775", "#C9D3DF", "#EEF2F7", "#F6F3EC"
OK, OKSOFT, BADSOFT = "#2E6B47", "#E7F2EB", "#FBECEB"

PARTS = [
    (1, "Before You Calculate", [1, 2, 3]),
    (2, "The One Formula", [4, 5, 6, 7]),
    (3, "Doses by Weight", [8, 9]),
    (4, "IV Fluids", [10, 11]),
    (5, "High-Alert Medications", [12, 13]),
    (6, "Everyday Numbers", [14, 15]),
]
PART_OF = {n: (num, name) for num, name, chs in PARTS for n in chs}

# ------------------------------------------------------------------ wording that only makes sense on screen
TRY_FIX = {
    1: [("<li>A practice tool, a one-page survival card, two sets of practice questions and, from Chapter 5, cases built from a chart, an order and a label.</li>",
         "<li>A one-page survival card, two sets of practice questions and, from Chapter 5, cases built from a chart, an order and a label. The full solutions are at the back of the book.</li>")],
}
GLOBAL_FIX = [
    ("a one-screen survival card", "a one-page survival card"),
    ("The whole chapter on one screen. Take a screenshot.", "The whole chapter on one page. Print it and keep it with your calculator."),
    ("The whole appendix on one screen. Take a screenshot.", "The whole appendix on one page. Print it and keep it with your calculator."),
    ("<strong>Type or choose your answer, then check it.</strong> Every question shows the solution and tells you which chapter to review.",
     "<strong>Write your answer, then check it.</strong> The answer key at the back of the book gives each solution and the chapter to review."),
    ("Look at your score in the menu. It shows how many you have right in each part. Your score is saved only in this browser, on this device. It is not sent to anyone. Clearing your browser data erases it.",
     "Mark your answers with the answer key at the back of the book. Count how many you have right in each part."),
    ("Open the solution for each one. It names the chapter to review.", "Read the solution for each one in the answer key. It names the chapter to review."),
]


TOOL_IDS = {c["n"]: {pg[0] for pg in c["pages"] if "<form" in pg[3]} for c in CH}


def unit_txt(ans, unit):
    v = fmt(ans)
    if re.fullmatch(r"\d{5,}", v):
        v = f"{int(v):,}".replace(",", "\u00a0")                         # 13 755, as everywhere else in the book
    if unit.endswith("(s)"):
        base = unit[:-3]
        return f"{v} {base if ans <= 1 + 1e-9 else base + 's'}"
    return f"{v}%" if unit == "%" else f"{v} {unit}"


def fix_links(s, n, pagerefs=True):
    """Point every link inside the single PDF document."""
    def rep(m):
        attrs, h = m.group(1), m.group(2)
        cls = ""
        if h.startswith("#"):
            t = h[1:]
            if t in ("references", "about"):
                new = "#book-references"
            elif t in TOOL_IDS.get(n, ()):
                return f"<span{attrs}"  # the practice tools are online only
            else:
                new = f"#c{n}-{t}"
                cls = "pref" if pagerefs else ""
        elif h.endswith("#about") and h.split("#")[0] in FILE2N:
            new = "#book-references"
        elif "#" in h and h.split("#")[0] in FILE2N:
            new, cls = f"#c{FILE2N[h.split('#')[0]]}-{h.split('#')[1]}", ("pref" if pagerefs else "")
        elif h in FILE2N:
            new, cls = f"#c{FILE2N[h]}", ("pref" if pagerefs else "")
        elif h == SHEET_FILE:
            new, cls = "#formula-sheet", ("pref" if pagerefs else "")
        elif h == TOC_FILE:
            new = "#contents"
        elif h == GLOSS_FILE:
            new, cls = "#glossary", ("pref" if pagerefs else "")
        else:
            return m.group(0)
        attrs = re.sub(r'\sclass="[^"]*"', "", attrs)
        return f'<a{attrs} {f"class={chr(34)}{cls}{chr(34)} " if cls else ""}href="{new}"'
    s = re.sub(r'<a([^>]*?)\s*href="([^"]+)"', rep, s)
    s = re.sub(r'\b(id|aria-labelledby)="([^"]+)"', lambda m: f'{m.group(1)}="c{n}-{m.group(2)}"', s)
    return s


def clean(s, n):
    s = re.sub(r'<p class="osn-x-row">.*?</p>', "", s, flags=re.S)
    s = re.sub(r'<div class="sm-pair">(<div class="sm-card">.*?</div>)(<div class="sm-card">.*?</div>)</div>',
               r'<table class="pair"><tr><td>\1</td><td>\2</td></tr></table>', s, flags=re.S)
    for a, b in GLOBAL_FIX + TRY_FIX.get(n, []):
        s = s.replace(a, b)
    return s


def q_html(q, n):
    rn = ' <span class="badge rn">RN</span>' if q.get("tag") == "RN" else ""
    h = f'<div class="q"><p class="q-stem"><span class="q-n">{q["n"]}</span>{fix_links(q["stem"], n)}{rn}</p>'
    if q.get("type") == "num":
        u = "%" if q["unit"] == "%" else H.escape(q["unit"])
        h += f'<p class="q-line">Answer: <span class="blank"></span> {u}</p>'
    else:
        h += '<ol class="q-opts">' + "".join(f"<li>{o}</li>" for o in q["opts"]) + "</ol>"
    return h + "</div>"


def questions_page(c, pg):
    n = c["n"]
    pid, title, kind, body = pg[:4]
    qids = list(pg[4]) if len(pg) > 4 else [q["id"] for q in c["bank"].q]
    QS = {q["id"]: q for q in c["bank"].q}
    intro = fix_links(clean(body, n), n)
    intro = re.sub(r"Type the (rounded )?number, then select <strong>Check answer</strong>\.", "Write your answer on the line.", intro)
    intro = re.sub(r"Every question shows [^.]*\.", f'The answers, with full solutions, are in the <a class="pref" href="#ans-c{n}">answer key</a>.', intro)
    head = f"<h2>{H.escape(title)}</h2>" if not intro.lstrip().startswith("<h2") else ""
    if pid == "practice-check":                         # the same four choices every time: list them once, and set the checks two to a row
        intro = intro.replace("Only then, open the first", "Only then, look at the first")
        items = []
        for i in qids:
            q = QS[i]
            title_, cards = re.search(r"<h3>(.*?)</h3>", q["lead"]).group(1), re.findall(r'class="who">(.*?)</span><span class="what">(.*?)</span>', q["lead"])
            assert len(cards) == 2 and q["opts"] == QS[qids[0]]["opts"]
            items.append(f'<div class="q chk"><p class="q-stem"><span class="q-n">{q["n"]}</span><strong>{title_}</strong></p>'
                         + "".join(f'<p class="chk-c"><b>{a}:</b> {b}</p>' for a, b in cards)
                         + clean(re.search(r"<table>.*?</table>", q["lead"], re.S).group(0), n) + '<p class="q-line">Where is the mistake? <span class="blank"></span></p></div>')
        return head + intro + '<p><strong>Write A, B, C or D on each line.</strong></p><ol class="q-opts chk-o">' + "".join(f"<li>{o}</li>" for o in QS[qids[0]]["opts"]) + f'</ol><div class="qs qs2">{in_pairs(items)}</div>'
    # questions go in two columns; the chart and cards of a case keep the full width above theirs
    groups = []
    for i in qids:
        if QS[i].get("lead") or not groups:
            groups.append([QS[i].get("lead", ""), []])
        groups[-1][1].append(q_html(QS[i], n))
    body = "".join((f'<div class="q-lead{" q-long" if lead.count("<table") > 1 else ""}">{fix_links(clean(lead, n), n)}</div>' if lead else "") + f'<div class="qs qs2">{in_pairs(qq)}</div>' for lead, qq in groups)
    if pid in ("practice", "practice-1", "practice-b1"):
        head = head.replace("<h2>", '<h2 class="q-first">')
    if not groups[0][0]:
        # keep the heading with the first row of questions, in one block. (A chain of "do not break after this" rules
        # made WeasyPrint send all of the questions to the next page and leave this one empty.)
        qq = groups[0][1]
        rest = "".join(f'<div class="qs qs2 q-rest">{in_pairs(qq[i:i + 2])}</div>' for i in range(2, len(qq), 2))
        first = f'<div class="qs qs2">{in_pairs(qq)}</div>'
        assert body.startswith(first)
        return f'<div class="q-top">{head}{intro}<div class="qs qs2">{in_pairs(qq[:2])}</div></div>{rest}{body[len(first):]}'
    return head + intro + body


def whole_div(s, at):
    """Where the <div> that opens at this place ends."""
    depth = 0
    for m in re.compile(r"<(/?)div\b[^>]*>").finditer(s, at):
        depth += -1 if m.group(1) else 1
        if not depth:
            return m.end()
    raise ValueError("a <div> is not closed")


def two_halves(m):
    """An example that stands alone: the first steps on the left, the rest on the right, so that it stays short and whole."""
    s, steps, at = m.group(0), [], 0
    while (a := s.find('<div class="sm-step', at)) >= 0:
        at = whole_div(s, a)
        steps.append((a, at))
        if s[at:at + 20].lstrip()[:20] and not s[at:].lstrip().startswith(('<div class="sm-step', "</section>")):
            return s                                    # something stands between two steps: leave it as it is
    if len(steps) < 3:
        return s
    high = [2 + sum(1 + len(re.sub("<[^>]+>", "", p)) // 46 for p in re.findall(r"<p\b.*?</p>", s[a:b], re.S)) + 1.4 * s[a:b].count('class="keys"') for a, b in steps]
    cut = min(range(1, len(steps)), key=lambda i: abs(sum(high[:i]) - sum(high[i:])))
    a, mid, b = steps[0][0], steps[cut][0], steps[-1][1]
    return f'{s[:a]}<div class="sm-halves"><div>{s[a:mid]}</div><div>{s[mid:b]}</div></div>{s[b:]}'


def set_examples(s):
    """Each worked example at full width with its steps in two columns, so a page can end between any two of them.
    (Two side by side made one block of half a page or more, which left the page before it half empty.)"""
    one = r'<section class="sm-ex"(?:(?!</section>).)*</section>'
    beside = {m.start(1) for m in re.finditer(rf'<div class="sm-side">\s*({one})', s, re.S)}      # it already has a figure next to it
    parts, at = [], 0
    for m in re.finditer(one, s, re.S):
        parts.append(s[at:m.start()])
        if m.start() in beside:
            parts.append(m.group(0))
        else:
            parts.append(two_halves(m))
        at = m.end()
    return "".join(parts) + s[at:]


def in_pairs(qq):
    """Questions two to a row. CSS columns would do, but WeasyPrint is many times slower at balancing them."""
    return "".join(f'<div class="q-row">{"".join(qq[i:i + 2])}</div>' for i in range(0, len(qq), 2))


# ------------------------------------------------------------------ part pages
def part_page(num):
    """A full navy page before the first chapter of each part: its name and its chapters."""
    _, name, chs = PARTS[num - 1]
    rows = "".join(f'<tr><td class="pt-n">{n}</td><td class="pt-t"><a href="#c{n}">{H.escape(TITLES[n])}</a></td></tr>' for n in chs)
    first = " pt-first" if num == 1 else ""
    return (f'<section class="part{first}"><p class="pt-kicker">Part {num}</p>'
            f'<p class="pt-title">{H.escape(name)}</p><div class="pt-rule"></div>'
            f'<table class="pt-list">{rows}</table>'
            f'<div class="pt-band">{figures.part_band()}</div></section>')


# ------------------------------------------------------------------ chapters
INDEX = bookindex.entries({c["n"]: {p[0]: (p[1], p[3]) for p in c["pages"] if p[2] == "text"} for c in ALL})
MARKS = {}                                                              # (chapter, page id) -> the index marks that belong in it
for _i, _e in enumerate(INDEX):
    for _k, _s in enumerate(_e[3]):
        MARKS.setdefault(bookindex.where(_s), []).append((f"ix{_i}-{_k}", _e[2]))


def index_marks(s, n, pid):
    """Put an empty anchor where each index topic is first named, so that the index gives the page and not only the section."""
    for mark, words in MARKS.get((n, pid), []):
        pos, deep, at = 0, 0, None
        for t in re.split(r"(<[^>]+>)", s):
            if t.startswith("<"):
                if re.match(r"<(svg|details|h2)\b", t):
                    deep += 1
                elif re.match(r"</(svg|details|h2)>", t):
                    deep -= 1
            elif not deep:
                k = H.unescape(t).lower().find(words.lower()) if "&" not in t else t.lower().find(words.lower())
                if k >= 0:
                    at = pos + k
                    break
            pos += len(t)
        if at is None:                                                   # only in the heading, or split by a tag: the start of the section
            at = s.index("</h2>") if "</h2>" in s else 0
        s = s[:at] + f'<a id="{mark}"></a>' + s[at:]
    return s


def index_html(pages):
    """The index. pages: {mark: page number}. On the first try there are none yet."""
    num = {id(e): i for i, e in enumerate(INDEX)}

    def loc(e, sec):
        m = f"ix{num[id(e)]}-{e[3].index(sec)}"
        return f'<a href="#{m}">{pages.get(m, 0)}</a>'
    s = bookindex.render(INDEX, loc)

    def tidy(m):                                                         # in order, and each page once
        a = {int(re.search(r">(\d+)<", x).group(1)): x for x in reversed(m.group(1).split(", "))}
        return f'<span class="ix-r">{", ".join(a[k] for k in sorted(a))}</span>'
    s = re.sub(r'<span class="ix-r">(.*?)</span>', tidy, s)
    return ('<section class="backm index-page" id="book-index"><h1 class="bm-title" data-run="Index" data-bm="Index">Index</h1>'
            '<p class="fm-lead">Each number is the page where a section starts to talk about the topic or the drug. Practice questions are not in this list. For what a word means, see the <a href="#glossary">Glossary</a>.</p>'
            f'<div class="ix-cols">{s}</div></section>')


def chapter_html(c):
    n = c["n"]
    title = TITLES[n]
    secs = []
    for pg in c["pages"]:
        pid, ptitle, kind, body = pg[:4]
        assert kind in ("text", "questions") and pid != "references", (n, pid, kind)
        if "<form" in body:
            continue  # the practice tools are online only
        sid = f"c{n}-{pid}"
        cls = ["sec", f"sec-{pid.split('-')[0]}"]
        if kind == "questions":
            inner = questions_page(c, pg)
            cls.append("sec-questions")
        else:
            inner = set_examples(fix_links(clean(body, n), n))
        if pid == "summary":
            cls.append("sec-summary")
        inner = index_marks(inner, n, pid)
        secs.append(f'<section class="{" ".join(cls)}" id="{sid}">{inner}</section>')
    if n in APPS:
        num, pname, kicker, big_n = None, None, {"A": "Appendix · For registered nursing students", "B": "Appendix · For all students"}[n], f'<span class="ch-w">Appendix </span>{n}'
    else:
        num, pname = PART_OF[n]
        kicker, big_n = f"Part {num} · {H.escape(pname)}", f'<span class="ch-w">Chapter </span>{n}'
    first = " ch-first" if n == 1 else ""
    lead = "".join(f'<p class="ch-lead">{H.escape(t)}</p>' for t in c["intro"])
    return (part_page(num) if num and n == PARTS[num - 1][2][0] else "") + (
            f'<section class="chapter{first}" id="c{n}">'
            f'<header class="ch-open"><div class="ch-band"><p class="ch-kicker">{kicker}</p>'
            f'<div class="ch-head"><p class="ch-num">{big_n}</p>'
            f'<h1 class="ch-title" data-run="{NAME[n]} · {H.escape(title)}" data-bm="{NAME[n] if n in APPS else n}. {H.escape(title)}">{H.escape(title)}</h1></div></div>'
            f'{lead}{fix_links(c["outcomes"], n)}</header>' + "".join(secs) + "</section>")


# ------------------------------------------------------------------ front matter
cover = f'''<section class="cover">{figures.cover("Andrew Lee", "BEd, BN, MN, RN, CCN(C)", "First edition, December 2026")}</section>'''

titlepage = f"""<section class="titlepage fm">
<p class="tp-title">Survival Math</p>
<p class="tp-sub">A Canadian Open Text</p>
<div class="tp-rule"></div>
<p class="tp-author">Andrew Lee, BEd, BN, MN, RN, CCN(C)</p>
<p class="tp-org">Professor of Nursing</p>
<p class="tp-pub">Open Source Nursing<br>opensourcenursing.ca</p>
<p class="tp-ed">First edition, December 2026</p>
</section>"""

copyright = f"""<section class="copyright fm">
<p><strong>Survival Math: A Canadian Open Text</strong><br>First edition, December 2026</p>
<p>Copyright © 2026 Andrew Lee.</p>
<p>This work is licensed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International licence (CC BY-NC-SA 4.0). You may share and adapt it for non-commercial purposes, as long as you give credit and share your adaptation under the same licence. To view a copy of the licence, visit <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">creativecommons.org/licenses/by-nc-sa/4.0</a>.</p>
<h2 class="cp-h">How to cite this book (APA 7)</h2>
<p class="hang">{chapter_record.cite_book("sm")}</p>
<h2 class="cp-h">Disclaimer</h2>
<p>This book supports nursing education. The drugs, doses, strengths, bags, scales and limits in the examples are for practising the math. They are not prescribing advice, protocols or a drug reference. Nothing here replaces clinical judgment, agency policy, the product label in your hand, or the orders of the most responsible provider.</p>
<h2 class="cp-h">About the examples</h2>
<ul class="cp-notes">""" + "".join(f"<li>{x}</li>" for x in NOTES) + f"""</ul>
<h2 class="cp-h">The online version</h2>
<p>Every chapter is also published at opensourcenursing.ca, with practice tools that show the calculator keys for your own numbers and practice questions that check your answers as you go.</p>
<h2 class="cp-h">Accessibility</h2>
<p>This PDF is set in Atkinson Hyperlegible Next and Atkinson Hyperlegible Mono (SIL Open Font License 1.1), typefaces designed for readers with low vision. It has bookmarks for every chapter and section, and every cross-reference is a link. If you find a barrier, please email <a href="mailto:andrew@opensourcenursing.ca">andrew@opensourcenursing.ca</a>.</p>
<h2 class="cp-h">Contact and errata</h2>
<p><a href="mailto:andrew@opensourcenursing.ca">andrew@opensourcenursing.ca</a></p>
</section>"""

toc = '<section class="toc-page fm" id="contents"><h1 class="fm-title" data-bm="Contents">Contents</h1><ul class="toc">'
for num, name, chs in PARTS:
    toc += f'<li class="t-part"><span>Part {num}: {H.escape(name)}</span></li>'
    for n in chs:
        toc += f'<li class="t-ch"><a href="#c{n}"><span class="tn">{n}</span>{H.escape(TITLES[n])}</a></li>'
toc += f'<li class="t-part"><span>Appendices</span></li>' + "".join(f'<li class="t-ch"><a href="#c{k}"><span class="tn">{k}</span>{H.escape(t)}{" (RN)" if k == "A" else ""}</a></li>' for k, (f, t) in APPS.items())
toc += '<li class="t-part t-back"><span>Back of the Book</span></li>'
for bid, bt in [("formula-sheet", "Formula Sheet"), ("answers", "Answers to Practice Questions"), ("glossary", "Glossary"), ("book-references", "References"), ("about-book", "About This Book"), ("book-index", "Index")]:
    toc += f'<li class="t-ch t-bm"><a href="#{bid}">{bt}</a></li>'
toc += "</ul></section>"

# ------------------------------------------------------------------ back matter
sheet_src = (HERE.parent / SHEET_FILE).read_text(encoding="utf-8")
sheet_main = sheet_src[sheet_src.index("<main"):sheet_src.index("</main>")]
sheet_main = sheet_main[sheet_main.index(">") + 1:]
sheet_main = re.sub(r'<div class="osn-open">.*?</div>\s*', "", sheet_main, count=1, flags=re.S)
sheet_main = fix_links(sheet_main, 0, pagerefs=False).replace('under References on the <a href="#book-references">About This Book</a> page of every chapter', 'in the <a href="#book-references">References</a> at the back of the book')
sheet_main = sheet_main.replace('<h2>', '<h2 class="sh-h">')
formula_sheet = (f'<section class="backm sheet" id="formula-sheet"><h1 class="bm-title" data-run="Formula Sheet" data-bm="Formula Sheet">Formula Sheet</h1>'
                 f'<p class="fm-lead">Every formula in the book. Every formula is typed left to right, in the order it is written.</p>{sheet_main}</section>')

ans = ['<section class="backm answers" id="answers"><h1 class="bm-title" data-run="Answers to Practice Questions" data-bm="Answers to Practice Questions">Answers to Practice Questions</h1>'
       '<p class="fm-lead">Full solutions for every practice question, chapter by chapter. Cover the solution, work the question, then check.</p>']
for c in CH + APP:
    n = c["n"]
    ans.append(f'<h2 class="ans-ch" id="ans-c{n}" data-bm="{NAME[n]}: {H.escape(TITLES[n])}">{NAME[n]}: {H.escape(TITLES[n])}</h2><div class="ans-cols">')
    starts = {pg[4][0]: pg[1] for pg in c["pages"] if pg[2] == "questions"}   # a small heading for each set
    for q in c["bank"].q:
        if q["id"] in starts:
            ans.append(f'<h3 class="ans-sub">{H.escape(starts[q["id"]])}</h3>')
        if q.get("type") == "num":
            a = unit_txt(q["ans"], q["unit"])
        else:
            a = q["ans"][0].upper()
        ans.append(f'<div class="ans"><p class="ans-h"><span class="ans-n">{q["n"]}</span><span class="ans-a">{H.escape(a)}</span></p>'
                   f'<div class="ans-b">{fix_links(q["rat"], n)}</div></div>')
    ans.append("</div>")
ans.append("</section>")
answers = "".join(ans)

gl = {}
for c in ALL:
    for t in c["terms"]:
        k = t["t"].lower()
        if k not in gl:
            gl[k] = {"t": t["t"], "d": t["d"], "ch": [c["n"]]}
        elif c["n"] not in gl[k]["ch"]:
            gl[k]["ch"].append(c["n"])
glossary = ('<section class="backm glossary" id="glossary"><h1 class="bm-title" data-run="Glossary" data-bm="Glossary">Glossary</h1>'
            '<p class="fm-lead">Every key term in the book. The numbers after each definition are the chapters that list it as a key term. A is the appendix for RN students. B is the appendix on other methods.</p><dl class="gloss">'
            + "".join(f"<dt>{H.escape(v['t'])}</dt><dd>{H.escape(v['d'])} <span class=\"gch\">({', '.join(str(x) for x in v['ch'])})</span></dd>"
                      for _, v in sorted(gl.items(), key=lambda kv: kv[0]))
            + "</dl></section>")

references = f"""<section class="backm refs-page" id="book-references"><h1 class="bm-title" data-run="References" data-bm="References">References</h1>
{REFS_HTML}
<h2>A note on the examples</h2>
<p>Every drug name, strength, dose, bag, scale and limit in this book is an example for practising the math. The notes on the copyright page say where agencies differ. Always work from the order and the label in front of you, and follow your agency’s policies.</p>
</section>"""
about_book = f"""<section class="backm refs-page" id="about-book"><h1 class="bm-title" data-run="About This Book" data-bm="About This Book">About This Book</h1>
{MAKING_HTML}
</section>"""


# ------------------------------------------------------------------ styles
CSS = (HERE / "pdf" / "fonts.css").read_text(encoding="utf-8") + f"""
@page {{
  size: letter; margin: 0.85in 0.85in 0.75in 0.85in;
  @top-left {{ content: none }} @top-right {{ content: none }}
  @bottom-left {{ content: none }} @bottom-right {{ content: none }}
}}
@page :left {{
  @top-left {{ content: "Survival Math: A Canadian Open Text"; font: 600 7.5pt "Atkinson Hyperlegible Next"; color: {MUTED}; letter-spacing: .08em; text-transform: uppercase; vertical-align: bottom; padding-bottom: 14pt }}
  @bottom-left {{ content: counter(page); font: 700 9pt "Atkinson Hyperlegible Next"; color: {LAKE}; vertical-align: top; padding-top: 14pt }}
}}
@page :right {{
  @top-right {{ content: string(run); font: 600 7.5pt "Atkinson Hyperlegible Next"; color: {MUTED}; letter-spacing: .08em; text-transform: uppercase; vertical-align: bottom; padding-bottom: 14pt }}
  @bottom-right {{ content: counter(page); font: 700 9pt "Atkinson Hyperlegible Next"; color: {LAKE}; vertical-align: top; padding-top: 14pt }}
}}
@page :nth(1 of chapter) {{ margin-top: 0; @top-left {{ content: none }} @top-right {{ content: none }} }}
@page :nth(1 of backm) {{ @top-left {{ content: none }} @top-right {{ content: none }} }}
@page front {{ @top-left {{ content: none }} @top-right {{ content: none }} @bottom-left {{ content: none }} @bottom-right {{ content: none }}
  @bottom-center {{ content: counter(page, lower-roman); font: 700 9pt "Atkinson Hyperlegible Next"; color: {LAKE}; vertical-align: top; padding-top: 14pt }} }}
@page cover {{ margin: 0; background: {LAKE}; @bottom-center {{ content: none }} }}
@page part {{ margin: 0; background: {LAKE}; @top-left {{ content: none }} @top-right {{ content: none }} @bottom-left {{ content: none }} @bottom-right {{ content: none }} }}
@page partfirst {{ margin: 0; background: {LAKE}; counter-reset: page 1; @top-left {{ content: none }} @top-right {{ content: none }} @bottom-left {{ content: none }} @bottom-right {{ content: none }} }}
@page blank {{ @top-left {{ content: none }} @top-right {{ content: none }} @bottom-left {{ content: none }} @bottom-right {{ content: none }} }}
@page :nth(1 of chfirst) {{ margin-top: 0; @top-left {{ content: none }} @top-right {{ content: none }} }}

.mu {{ font-family: "SM Micro" }}
html {{ font-family: "Atkinson Hyperlegible Next", sans-serif; font-size: 10.5pt; line-height: 1.46; color: {INK}; }}
body {{ margin: 0 }}
p {{ margin: 0 0 7pt; orphans: 3; widows: 3 }}
a {{ color: {MAPLE}; text-decoration: none }}
strong, b {{ font-weight: 700 }}
h1, h2, h3, h4 {{ color: {LAKE}; line-height: 1.22; break-after: avoid; bookmark-level: none }}
h2 {{ font-size: 16pt; margin: 22pt 0 9pt; padding-bottom: 5pt; border-bottom: 1.2pt solid {LAKE}; bookmark-level: 2 }}
.sec > h2:first-child {{ margin-top: 22pt }}
h2 + p {{ break-after: avoid }}
h3 {{ font-size: 11.6pt; margin: 13pt 0 5pt }}
ul, ol {{ margin: 0 0 8pt; padding-left: 18pt }}
li {{ margin: 0 0 3pt }}
em {{ font-style: italic }}
small {{ font-size: 85% }}
.note {{ color: {MUTED}; font-size: 9.4pt }}
a.pref::after {{ content: " (p.\\00a0" target-counter(attr(href url), page) ")"; color: {MUTED}; font-size: 88% }}

/* cover */
.cover {{ page: cover; height: 11in; bookmark-level: none }}
.cover .sm-svg {{ display: block; width: 8.5in; height: 11in }}

/* front matter */
.fm {{ page: front; break-before: page }}
.titlepage {{ padding-top: 1.5in }}
.tp-title {{ font-size: 46pt; font-weight: 700; color: {LAKE}; margin: 0; line-height: 1.05; letter-spacing: -.01em }}
.tp-sub {{ font-size: 18pt; color: {MUTED}; margin: 8pt 0 0 }}
.tp-rule {{ width: 0.9in; height: 3.5pt; background: {MAPLE}; margin: 24pt 0 26pt }}
.tp-author {{ font-size: 13.5pt; font-weight: 700; margin: 0 }}
.tp-org {{ color: {MUTED}; margin: 2pt 0 0 }}
.tp-pub {{ margin-top: 3.4in; font-weight: 600; color: {LAKE} }}
.tp-ed {{ color: {MUTED}; font-size: 9.5pt }}
.copyright {{ font-size: 8.6pt; line-height: 1.42; padding-top: 0 }}
.copyright p {{ margin-bottom: 5pt }}
.cp-notes {{ padding-left: 13pt; margin: 0 0 6pt }} .cp-notes li {{ margin: 0 0 3pt }}
.cp-h {{ font-size: 9.5pt; border: 0; padding: 0; margin: 12pt 0 3pt; bookmark-level: none; text-transform: uppercase; letter-spacing: .06em }}
.hang {{ padding-left: 2.2em; text-indent: -2.2em }}
.fm-title, .bm-title {{ font-size: 26pt; margin: 0 0 6pt; padding-bottom: 10pt; border-bottom: 1.6pt solid {LAKE}; bookmark-level: 1 }}
.fm-lead {{ font-size: 12.5pt; line-height: 1.45; color: {LAKE}; margin: 12pt 0 12pt }}

/* contents */
ul.toc {{ list-style: none; padding: 0; margin: 10pt 0 0; font-size: 10.2pt }}
.toc li {{ margin: 0 }}
.toc a {{ color: {INK}; display: block }}
.toc a::after {{ content: leader(". ") target-counter(attr(href url), page); color: {MUTED} }}
.t-front a::after {{ content: leader(". ") target-counter(attr(href url), page, lower-roman) }}
.t-part span {{ display: block; font-weight: 700; color: {LAKE}; font-size: 11pt; margin-top: 5pt; padding-top: 3pt; border-top: 0.8pt solid {LINE} }}
.t-part a {{ font-weight: 700; color: {LAKE}; font-size: 11pt; margin-top: 5pt; padding-top: 3pt; border-top: 0.8pt solid {LINE} }}
.t-front a {{ font-weight: 700; color: {LAKE}; font-size: 11.5pt }}
.t-ch a {{ padding: 1pt 0 }}
.t-ch .tn {{ display: inline-block; width: 24pt; font-weight: 700; color: {MAPLE} }}
.t-bm a {{ padding-left: 24pt }}

/* chapter openers */
.chapter {{ page: chapter; break-before: page }}
.ch-first {{ page: chfirst }}
.ch-open {{ margin: 0 0 4pt }} .ch-open h2 {{ bookmark-level: none }}
.ch-kicker {{ font-size: 8.6pt; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: #C9D3DF; margin: 0 0 16pt }}
/* the opener: number and title on a navy band that runs to the edges of the page, as in the other two books */
.ch-band {{ background: {LAKE}; margin: 0 -0.85in 20pt; padding: 0.8in 0.85in 22pt }}
.ch-head {{ margin: 0 }}
.ch-num {{ font-size: 50pt; font-weight: 700; line-height: 1; color: #F2B8B2; margin: 0 0 6pt; break-after: avoid }}
.ch-w {{ font-size: 14pt; letter-spacing: .02em; color: #fff }}

/* teaching figures */
figure.sm-fig {{ margin: 0; padding: 0; width: 222pt; break-inside: avoid }}
/* text flows around a figure (sm-wrap), or a worked example stands next to it (sm-side) */
.sm-wrap {{ margin: 0 0 8pt }}
.sm-wrap > .sm-fig {{ float: right; margin: 3pt 0 9pt 16pt }}
.sm-wrap > .box, .sm-wrap > .tbl, .sm-wrap > .sm-formula, .sm-wrap > .sm-ladder, .sm-wrap > .sm-one {{ display: flow-root; width: 251pt; box-sizing: border-box }}
.sm-wrap > .box:last-child {{ margin-bottom: 4pt }}
.sm-wrap > .tbl tbody th {{ white-space: nowrap }}
.sm-next {{ break-after: avoid }}
.sec, .sec > *, .chapter > * {{ clear: both }}
.sm-side {{ display: flex; gap: 16pt; align-items: flex-start; margin: 10pt 0 14pt; break-inside: avoid; font-size: 10pt; line-height: 1.42 }}
.sm-side > .sm-ex {{ flex: 1 1 0; min-width: 0; margin: 0; padding: 8pt 10pt 4pt }}
.sm-side > .sm-fig {{ flex: 0 0 222pt }}
.sm-halves {{ display: flex; gap: 18pt; align-items: flex-start; border-top: 0.6pt solid #E1E7EE; font-size: 10pt; line-height: 1.42 }}
.sm-halves > div {{ flex: 1 1 0; min-width: 0 }} .sm-halves > div > .sm-step:first-child {{ border-top: 0 }}
:is(.sm-side, .sm-halves) .sm-step {{ display: block; padding: 3pt 0 0 }}
.sm-side table.pair {{ margin: 4pt 0 6pt }}
:is(.sm-side, .sm-halves) .keys {{ margin: 0 0 3pt; line-height: 1.85 }}
:is(.sm-side, .sm-halves) .sm-step > b, :is(.sm-side, .sm-halves) .sm-step > div {{ display: block; width: auto }}
:is(.sm-side, .sm-halves) .sm-step > b {{ padding: 0 0 1pt }}
:is(.sm-side, .sm-halves) .sm-step.give > b {{ padding-bottom: 3pt }}
.sm-side .sm-card .what {{ font-size: 9pt }}
:is(.sm-side, .sm-halves) .keys kbd {{ padding: 0.5pt 4pt; min-width: 14pt; margin-right: 1.5pt }}
.keys .scr {{ display: inline-block; font-family: "Atkinson Hyperlegible Mono"; font-size: 9pt; padding: 1.5pt 5pt; margin-right: 4pt; border: 0.8pt dashed {MUTED}; border-radius: 3pt }}
.sm-fig .sm-svg {{ display: block; width: 100%; height: auto; border: 0.8pt solid {LINE}; border-radius: 4pt; box-sizing: border-box }}
.sm-fig figcaption {{ margin-top: 5pt; font-size: 9.2pt; color: {MUTED}; line-height: 1.4 }}
.sm-fig figcaption strong {{ color: {LAKE} }}
.sm-figzoom, .sm-figtext {{ display: none }}

/* part pages */
.part {{ page: part; break-before: page; height: 11in; padding: 1.5in 0.85in 0; box-sizing: border-box; position: relative; color: #fff; overflow: hidden }}
.pt-first {{ page: partfirst }}
.pt-kicker {{ font-size: 15pt; font-weight: 700; color: #F2B8B2; margin: 0 0 8pt }}
.pt-title {{ font-size: 42pt; font-weight: 700; line-height: 1.08; color: #fff; margin: 0; letter-spacing: -.01em }}
.pt-rule {{ width: 0.9in; height: 3.5pt; background: #D0342B; margin: 22pt 0 30pt }}
table.pt-list {{ width: 100%; border-collapse: collapse; font-size: 15pt; line-height: 1.3 }}
table.pt-list td, table.pt-list tr:last-child td {{ border: 0; border-bottom: 0.7pt solid #4A6585; padding: 10pt 0; vertical-align: baseline; color: #fff }}
table.pt-list tr td.pt-n, table.pt-list tr:last-child td.pt-n {{ width: 36pt; font-weight: 700; color: #F2B8B2 }}
.pt-t a {{ color: #fff }}
.pt-band {{ position: absolute; left: 0; bottom: 0.7in; width: 8.5in }}
.pt-band .sm-svg {{ display: block; width: 8.5in; height: auto }}
.ch-title {{ font-size: 28pt; color: #fff; margin: 0; string-set: run attr(data-run); bookmark-level: 1; bookmark-label: attr(data-bm) }}
.ch-lead {{ font-size: 12.5pt; line-height: 1.45; color: {LAKE}; margin: 0 0 8pt }}
.sec-summary {{ break-inside: avoid }}
.bm-title {{ string-set: run attr(data-run) }}
.backm {{ page: backm; break-before: page }}
.back-anchor {{ height: 0 }}

/* badges */
.badge {{ display: inline-block; font-size: 7.5pt; font-weight: 700; letter-spacing: .06em; padding: 0.5pt 5pt; border: 1pt solid #6A4C93; color: #6A4C93; border-radius: 8pt; vertical-align: 2pt; line-height: 1.3 }}
h1 .badge {{ font-size: 10pt; vertical-align: 8pt }}

/* tables */
.tbl {{ margin: 8pt 0 12pt }} .tbl tr {{ break-inside: avoid }} .tbl caption {{ break-after: avoid }} .tbl thead {{ display: table-header-group }}
table {{ width: 100%; border-collapse: collapse; font-size: 9.6pt; line-height: 1.38 }}
caption {{ caption-side: top; text-align: left; font-weight: 700; color: {LAKE}; font-size: 9.6pt; padding: 0 0 5pt }}
th, td {{ text-align: left; vertical-align: top; padding: 5pt 7pt; border-bottom: 0.6pt solid {LINE} }}
thead th {{ background: {TINT}; color: {LAKE}; font-weight: 700; border-bottom: 1.2pt solid {LAKE}; border-top: 1.2pt solid {LAKE} }}
tbody th {{ font-weight: 700; color: {LAKE}; background: #F7F9FB }}
tbody tr:last-child td, tbody tr:last-child th {{ border-bottom: 1.2pt solid {LAKE} }}
td.fx .ln {{ display: block; padding-left: 1em; text-indent: -1em }}
td.fx {{ font-family: "Atkinson Hyperlegible Mono"; font-size: 9pt }}

/* numbered steps and survival checks */
ol.steps, ol.sm-checks {{ list-style: none; padding: 0; counter-reset: st; margin: 8pt 0 12pt }}
ol.steps > li, ol.sm-checks > li {{ counter-increment: st; position: relative; padding: 0 0 0 26pt; margin: 0 0 7pt; break-inside: avoid }}
ol.steps > li::before, ol.sm-checks > li::before {{ content: counter(st); position: absolute; left: 0; top: 0; width: 17pt; height: 17pt; border-radius: 9pt; background: {LAKE}; color: #fff; font-weight: 700; font-size: 9pt; text-align: center; line-height: 17pt }}
ol.sm-checks > li > strong:first-child {{ display: block; color: {LAKE}; font-size: 11pt; margin-bottom: 1pt }}
ol.sm-checks > li p {{ margin: 2pt 0 0 }}

/* boxes */
.box {{ margin: 12pt 0; padding: 9pt 12pt 6pt 14pt; border-left: 4pt solid {LAKE}; background: #F7F9FB; break-inside: avoid; border-radius: 0 3pt 3pt 0 }}
.box::before {{ display: block; font-size: 7.5pt; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; margin: 0 0 2pt }}
.box > h3 {{ margin: 0 0 4pt; font-size: 11pt }}
.box p:last-child, .box ol:last-child, .box ul:last-child {{ margin-bottom: 4pt }}
.box-clinical-safety {{ border-left-color: {MAPLE}; background: #FCF3F2 }}
.box-clinical-safety::before {{ content: "Safety"; color: {MAPLE} }}
.box-clinical-judgment::before {{ content: "Clinical judgment"; color: {LAKE} }}
.box-scope-in-practice {{ border-left-color: #5E7C8F; background: #F3F6F8 }}
.box-scope-in-practice::before {{ content: "Scope in practice"; color: #4A6578 }}
.box-canadian-context {{ border-left-color: #8C6D1F; background: #FAF6EC }}
.box-canadian-context::before {{ content: "Canadian context"; color: #7A5E16 }}
.box-math-tip {{ border-left-color: #6A4C93; background: #F5F2F9 }}
.box-math-tip::before {{ content: "Math tip"; color: #6A4C93 }}
.box-patient-education {{ border-left-color: {OK}; background: #F1F7F3 }}
.box-patient-education::before {{ content: "Patient education"; color: {OK} }}
.box-online {{ border-left-color: #6A4C93; background: #F5F2F9 }}
.box-online::before {{ content: "Online practice tool"; color: #6A4C93 }}

/* formula boxes */
.sm-formula {{ margin: 13pt 0; padding: 11pt 14pt 12pt; background: {TINT}; border: solid {LAKE}; border-width: 1.4pt 0; text-align: center; break-inside: avoid }}
.sm-formula .lbl {{ display: block; font-size: 7.8pt; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: {MAPLE}; margin-bottom: 4pt }}
.sm-formula .f {{ display: block; font-size: 13pt; font-weight: 700; color: {LAKE}; line-height: 1.4 }}
.sm-formula .short {{ display: block; margin-top: 4pt; font-family: "Atkinson Hyperlegible Mono"; font-size: 10pt; color: {INK} }}
.sm-say {{ font-weight: 600; font-size: 11.4pt; color: {LAKE}; border-left: 3pt solid {MAPLE}; padding: 2pt 0 2pt 10pt; margin: 12pt 0 }}
p.formula {{ font-family: "Atkinson Hyperlegible Mono"; font-size: 12pt; font-weight: 600; text-align: center; color: {LAKE} }}
.sm-ladder {{ margin: 10pt 0; padding: 8pt; border: 1pt solid {LINE}; border-radius: 4pt; text-align: center; break-inside: avoid }}
.sm-ladder .units {{ display: block; font-family: "Atkinson Hyperlegible Mono"; font-weight: 600; font-size: 13pt; color: {LAKE} }}
.sm-ladder .how {{ display: block; color: {MUTED}; font-size: 9.4pt; margin-top: 2pt }}

/* order and label cards */
table.pair {{ width: 100%; border-collapse: collapse; margin: 6pt 0 8pt; break-inside: avoid; font-size: inherit }}
table.pair tr td, table.pair tr:last-child td {{ width: 50%; padding: 6pt 9pt; border: 0.8pt solid {LINE}; background: #fff; vertical-align: top }}
table.pair td .sm-card {{ border: 0; padding: 0; background: transparent }}
.sm-one {{ margin: 8pt 0; max-width: 4.2in }}
.sm-card {{ padding: 6pt 9pt; border: 0.8pt solid {LINE}; background: #fff; break-inside: avoid }}
.sm-one {{ break-inside: avoid }}
.sm-card .who {{ display: block; font-size: 7.2pt; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; color: {MUTED}; margin-bottom: 2pt }}
.sm-card .what {{ display: block; font-family: "Atkinson Hyperlegible Mono"; font-size: 9.6pt; font-weight: 600; line-height: 1.4 }}
.sm-card .what small {{ display: block; font-weight: 400; color: {MUTED} }}

/* worked examples */
.sm-ex {{ margin: 14pt 0; padding: 9pt 12pt 6pt; border: 0.8pt solid {LINE}; border-top: 2.4pt solid {LAKE}; border-radius: 0 0 3pt 3pt; break-inside: avoid; background: #fff }}
.sm-ex > h3, .sm-ex > .why, .sm-ex > table.pair, .sm-ex > .sm-one, .sm-ex > p {{ break-after: avoid }}
.sec-questions > p {{ break-after: avoid }}
.sm-step {{ break-inside: avoid }}
.sm-step:last-child {{ break-before: avoid }}
.sec-questions .tbl {{ break-inside: avoid }}
.tbl tbody tr:first-child {{ break-after: avoid }} .tbl tbody tr:last-child {{ break-before: avoid }}
.sm-ex > h3 {{ margin: 0 0 1pt; font-size: 11.4pt }}
.sm-ex .why {{ color: {MUTED}; font-size: 9.6pt; margin: 0 0 5pt }}
.sm-step {{ display: table; width: 100%; border-top: 0.6pt solid #E1E7EE; padding: 5pt 0 2pt }}
.sm-step > b {{ display: table-cell; width: 62pt; font-size: 7.8pt; letter-spacing: .1em; text-transform: uppercase; color: {MAPLE}; padding-top: 2pt }}
.sm-step > div {{ display: table-cell }}
.sm-step > div > p {{ margin: 0 0 3pt }}
.sm-step.find > div > p {{ display: inline-block; margin: 0 16pt 2pt 0 }}
.keys {{ margin: 2pt 0 5pt; line-height: 2; break-before: avoid }}
.sm-keep {{ break-inside: avoid }}  /* a heading that must stay with the figure and text under it */
.keys kbd {{ display: inline-block; min-width: 16pt; padding: 0.5pt 5pt; margin: 0 2.5pt 2pt 0; font-family: "Atkinson Hyperlegible Mono"; font-weight: 600; font-size: 9.4pt; line-height: 1.55; text-align: center; color: {INK}; background: #EEF1F4; border: 0.8pt solid #AEB9C6; border-bottom-width: 1.8pt; border-radius: 3pt }}
.keys kbd.op {{ background: {LAKE}; color: #fff; border-color: {LAKE} }}
.keys .res {{ font-family: "Atkinson Hyperlegible Mono"; font-weight: 600; font-size: 10.5pt; padding-left: 3pt }}
.sm-give, .sm-stop {{ display: inline-block; padding: 2.5pt 8pt; border-radius: 3pt; font-weight: 700 }}
.sm-give {{ background: {OKSOFT}; border: 1pt solid {OK}; color: #1F4D33 }}
.sm-stop {{ background: {BADSOFT}; border: 1pt solid {MAPLE}; color: #7D1A14 }}

/* fractions that cancel (Appendix B) */
.chain {{ margin: 3pt 0 7pt; line-height: 1 }}
.keys.one {{ display: inline }}
.rt {{ width: 8pt; height: 8pt; vertical-align: -1pt }}
.nb, .chain .is {{ white-space: nowrap }}
.chain .x {{ margin: 0 5pt; font-weight: 700; color: {LAKE} }}
.frac {{ display: inline-block; vertical-align: middle; text-align: center; font-family: "Atkinson Hyperlegible Mono"; font-size: 9.4pt; font-weight: 600 }}
.frac > span {{ display: block; padding: 2pt 4pt; line-height: 1.25 }}
.frac > span:first-child {{ border-bottom: 1pt solid {INK} }}
.frac s {{ color: {MUTED}; text-decoration: line-through; text-decoration-color: {MAPLE}; text-decoration-thickness: 1.3pt }}

/* survival card */
:is(#cA, #c10, #c12, #c13) .sm-card2 .sm-formula {{ margin: 6pt 0; padding: 6pt 14pt 7pt }}
:is(#cA, #c10, #c12, #c13) .sm-card2 .sm-formula .f {{ font-size: 11.5pt }}
.sm-card2 {{ margin: 12pt 0 10pt; padding: 5pt 18pt 10pt; border: 0.8pt solid #8A99AB; border-top: 2.4pt solid {MAPLE}; border-radius: 0 0 3pt 3pt; background: #fff }}
.sm-card2 h3 {{ margin: 10pt 0 3pt; font-size: 10.6pt; text-transform: uppercase; letter-spacing: .06em; color: {MAPLE} }}
.sm-card2 ol, .sm-card2 ul {{ margin-bottom: 4pt }}
.sm-card2 .sm-formula {{ margin: 6pt 0 }}

/* key terms */
dl.terms {{ margin: 6pt 0 10pt; border-top: 1.2pt solid {LAKE} }}
dl.terms dt {{ font-weight: 700; color: {LAKE}; padding-top: 5pt; border-top: 0.6pt solid {LINE}; break-after: avoid }}
dl.terms dt:first-child {{ border-top: 0 }}
dl.terms dd {{ margin: 1pt 0 5pt; break-before: avoid }}

/* practice questions */
.q-top {{ break-inside: avoid }} .q-top > p {{ break-after: auto }}
.qs {{ margin-top: 8pt }} .q-rest {{ margin-top: 0 }}
.qs2 {{ font-size: 9.8pt; line-height: 1.4 }}
.q-row {{ break-inside: avoid; overflow: hidden; border-bottom: 0.6pt solid #E1E7EE }}
.q-row > .q {{ float: left; box-sizing: border-box; width: 234pt; border: 0 }} .q-row > .q + .q {{ float: right }}
.qs2 .q-opts {{ padding-left: 40pt }}
.chk .q-stem {{ margin-bottom: 3pt }} .chk-c {{ margin: 0 0 2pt 26pt; font-size: 9.4pt }}
.chk table {{ margin: 5pt 0 4pt 26pt; width: 208pt; font-size: 9.2pt }} .chk caption {{ font-size: 8.6pt }} .chk th {{ width: 40pt }} .chk th, .chk td {{ padding: 2pt 5pt }}
.chk .blank {{ width: .6in }} .chk-o {{ margin-bottom: 8pt }}
.q-lead {{ break-inside: avoid; break-after: avoid; margin: 12pt 0 4pt; padding-top: 6pt; border-top: 2pt solid #6A4C93 }}
.q-lead h3 {{ margin-top: 2pt }}
.q-long {{ break-inside: auto }} .q-long > * {{ break-inside: avoid }} .q-long h3, .q-long h3 + * {{ break-after: avoid }}
.q-lead tbody th {{ width: 36% }}
.q-lead th, .q-lead td {{ padding: 3pt 7pt }}
.ans-cols {{ columns: 2; column-gap: 20pt }}
.q {{ break-inside: avoid; padding: 7pt 0 6pt; border-bottom: 0.6pt solid #E1E7EE }}
.q-stem {{ position: relative; padding-left: 26pt; margin: 0 0 4pt }}
.q-n {{ position: absolute; left: 0; top: 0; font-weight: 700; color: #fff; background: {LAKE}; width: 18pt; text-align: center; border-radius: 3pt; font-size: 9.4pt }}
.q-line {{ padding-left: 26pt; margin: 6pt 0 2pt; color: {MUTED}; font-size: 9.6pt }}
.blank {{ display: inline-block; width: 1.5in; border-bottom: 0.8pt solid {INK}; margin: 0 3pt; height: 11pt; vertical-align: -2pt }}
ol.q-opts {{ list-style: upper-alpha; padding-left: 44pt; margin: 2pt 0 2pt }}
ol.q-opts li {{ margin: 0 0 2pt; padding-left: 2pt }}
ol.q-opts li::marker {{ font-weight: 700; color: {LAKE} }}

/* back matter */
.ans-ch {{ bookmark-level: 2; bookmark-label: attr(data-bm); font-size: 13pt }}
.ans-sub {{ font-size: 10.5pt; margin: 9pt 0 2pt }}
.ans {{ break-inside: avoid; padding: 5pt 0 3pt; border-bottom: 0.5pt solid #E1E7EE; font-size: 9.6pt; line-height: 1.42 }}
.ans-h {{ margin: 0 0 2pt }}
.ans-n {{ display: inline-block; width: 18pt; text-align: center; background: {LAKE}; color: #fff; font-weight: 700; border-radius: 3pt; margin-right: 8pt; font-size: 9pt }}
.ans-a {{ font-weight: 700; color: {OK} }}
.ans-b {{ padding-left: 26pt }}
.ans-b p {{ margin: 0 0 2.5pt }}
.ans-b .note {{ font-size: 8.8pt }}
.answers h2 {{ break-before: auto }}
dl.gloss {{ columns: 2; column-gap: 24pt; margin-top: 10pt; font-size: 9.4pt; line-height: 1.4 }}
dl.gloss dt {{ font-weight: 700; color: {LAKE}; break-after: avoid; margin-top: 5pt }}
dl.gloss dd {{ margin: 0 0 3pt; break-before: avoid }}
.ix-cols {{ columns: 3; column-gap: 18pt; font-size: 9pt; line-height: 1.3; margin-top: 8pt }}
#about-book p {{ font-size: 9.2pt; line-height: 1.38; margin-bottom: 4pt }}
.ix-l h2 {{ bookmark-level: none; font-size: 11pt; margin: 6pt 0 1.5pt; padding: 0; border: 0; break-after: avoid; break-before: auto; color: {MAPLE} }}
.ix-l:first-child h2 {{ margin-top: 0 }}
ul.ix {{ list-style: none; margin: 0; padding: 0 }}
ul.ix li {{ margin: 0 0 1.5pt; padding-left: 12pt; text-indent: -12pt; break-inside: avoid }}
ul.ix li.ix-s {{ padding-left: 22pt }}
.ix-r {{ color: {MUTED} }}
.ix-r a {{ color: {LAKE}; text-decoration: none }}
.gch {{ color: {MUTED}; font-size: 8.5pt; white-space: nowrap }}
.refs-page h2 {{ bookmark-level: none }}
.refs p {{ padding-left: 2.2em; text-indent: -2.2em; margin-bottom: 7pt }}
.sheet .sh-h {{ bookmark-level: none }}
.sheet .tbl[aria-label^="Every formula"] {{ break-inside: auto }}
.sheet table {{ font-size: 9.2pt }}
.sheet .tbl[aria-label^="Every formula"] th:first-child {{ width: 11% !important }}
.sheet .tbl[aria-label^="Every formula"] th:nth-child(2) {{ width: 22% !important }}
.sheet td a {{ font-weight: 700 }}
"""

doc = f"""<!doctype html><html lang="en-CA"><head><meta charset="utf-8">
<title>{BOOK}</title>
<meta name="author" content="{AUTHOR}">
<meta name="description" content="Medication math for practical nursing and registered nursing students in Canada. One formula in most chapters, calculator keys, survival checks, practice questions and full solutions.">
<meta name="keywords" content="nursing, dosage calculation, medication math, practical nursing, open textbook, Canada">
<meta name="generator" content="Survival Math build">
<style>{CSS}</style></head><body>
{cover}{titlepage}{copyright}{toc}
""" + "".join(chapter_html(c) for c in CH + APP if not ONLY or str(c["n"]) in ONLY) + ("" if ONLY else formula_sheet + answers + glossary + references + about_book + "<!--INDEX-->") + "</body></html>"

_at = doc.index("<body>")
doc = doc[:_at] + glue(doc[_at:])

# Screen readers: WeasyPrint gives a description to an <img>, not to an inline drawing. So each drawing goes in as an
# <img>. A chapter figure gets its whole "Show figure text" description, the cover its label, and the part bands none.
def as_img(m):
    svg, after = m.group(1), doc[m.end():m.end() + 6000]
    if 'aria-hidden="true"' in svg[:400]:
        alt = ""
    elif svg_label(svg).startswith("Figure "):
        alt = re.search(r'<details class="sm-figtext"><summary>Show figure text</summary><p>(.*?)</p>', after, re.S).group(1)
    else:
        alt = svg_label(svg)
    data = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return f'<img class="sm-svg" alt="{alt}" src="data:image/svg+xml;base64,{data}">'


def svg_label(svg):
    return re.search(r'aria-label="([^"]*)"', svg).group(1)


doc, n_img = re.subn(r'(<svg class="sm-svg".*?</svg>)', as_img, doc, flags=re.S)
assert ONLY or n_img == 1 + 6 + len(figures.FIGS), f"expected the cover, 6 part bands and {len(figures.FIGS)} figures, found {n_img}"
# WeasyPrint may start a new line after a slash, which would split a strength: "250 mg/" and then "5 mL". Browsers do not.
# This comes after the drawings are in, because it must not touch their descriptions.
_RATE = re.compile(r"(?:\d[\d.\u00a0]*)?(?:mL|mg|mcg|g|units?|mmol|drops?|kg)(?:/(?:\d[\d.]*\u00a0)?(?:mL|L|kg|min|h|day)\b)+")
_at = doc.index("<body>")
doc = doc[:_at] + "".join(t if t.startswith("<") else _RATE.sub(lambda m: f'<span class="nb">{m.group(0)}</span>', t) for t in re.split(r"(<[^>]*>)", doc[_at:]))
# Atkinson has no square root sign either, so the key on the calculator is drawn.
doc = doc.replace("√</kbd>", '<svg class="rt" viewBox="0 0 12 12" width="12" height="12"><path d="M1 7 L3 6 L5 11 L8 1.5 H11.5" fill="none" stroke="#FFFFFF" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/></svg></kbd>')
assert "√" not in re.sub(r"<[^>]*>", "", doc), "√ has no letter in the book's font"
# Atkinson has no micro sign. Without this, the "never write" rows print an empty box.
doc = doc.replace("µ", '<span class="mu">µ</span>')
assert "base64" not in re.sub(r"<[^>]*>", "", doc[doc.index("<body>"):]) and doc.count("<img class=\"sm-svg\"") == n_img, "a figure is broken"
(HERE / "pdf" / "book.html").write_text(doc, encoding="utf-8")


def keep_figures_whole():
    """WeasyPrint splits a floated figure over two pages even when it is told not to. This makes it listen."""
    from weasyprint.layout import block
    layout = block.float_layout

    def whole(context, box, containing_block, absolute_boxes, fixed_boxes, bottom_space, skip_stack):
        if box.style["break_inside"] == "avoid":
            bottom_space = -float("inf")
        return layout(context, box, containing_block, absolute_boxes, fixed_boxes, bottom_space, skip_stack)
    block.float_layout = whole


keep_figures_whole()
# The index needs page numbers, and they are known only after the pages are made. It starts with the numbers of the last
# run. If a page has moved since then, the book is made a second time.
import json
seen = HERE / "pdf" / "index_pages.json"
nums = json.loads(seen.read_text()) if seen.exists() else {}
for attempt in (1, 2, 3):
    book = HTML(string=doc.replace("<!--INDEX-->", glue(index_html(nums))), base_url=str(HERE / "pdf") + "/").render(pdf_tags=True)
    if ONLY:
        break
    at = {a: i for i, p in reversed(list(enumerate(book.pages))) for a in p.anchors}      # a chapter is on many pages: keep the first
    now = {a: i - at["c1"] + 2 for a, i in at.items() if re.fullmatch(r"ix\d+-\d+", a)}      # Chapter 1 opens on page 2, after the part page
    assert len(now) == sum(len(e[3]) for e in INDEX), "an index mark is missing"
    if now == nums:
        break
    nums = now
else:
    raise SystemExit("the index does not settle")
seen.write_text(json.dumps(nums))
print(f"index: {len(INDEX)} lines, pages settled on try {attempt}")
book.write_pdf(str(OUT), pdf_tags=True)      # the tags are written here; render() alone leaves them out
import pymupdf
made = pymupdf.open(OUT)
assert made.xref_get_key(made.pdf_catalog(), "MarkInfo")[0] == "dict", "the PDF has no tags, so a screen reader cannot follow it"
print(OUT, f"{OUT.stat().st_size:,} bytes")
