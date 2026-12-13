#!/usr/bin/env python3
"""Build the Survival Math PDF from the same chapter source as the web pages.

Usage: python3 pdf.py <reference_chapter.html> <out.pdf>
Needs WeasyPrint (pip install weasyprint) and the fonts in pdf/fonts.
"""
import re, sys, html as H
from pathlib import Path
from weasyprint import HTML
from lib import HERO_ALT, badge_name, BOOK, AUTHOR, FILES, TITLES, TOC_FILE, SHEET_FILE, GLOSS_FILE, APPX_FILE, APPX_TITLE, NOTES, fmt
from capture import collect

HERE = Path(__file__).parent
REF, OUT = sys.argv[1], Path(sys.argv[2])
ALL = collect(REF)
CH = [c for c in ALL if c["n"] != "A"]
assert [c["n"] for c in CH] == list(range(1, 16))
FILE2N = {f: n for n, f in FILES.items()}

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
    1: [("<li>A practice tool, a one-page survival card and practice questions with full solutions.</li>",
         "<li>A one-page survival card and practice questions. The full solutions are at the back of the book.</li>")],
}
GLOBAL_FIX = [
    ("a one-screen survival card", "a one-page survival card"),
    ("The whole chapter on one screen. Take a screenshot.", "The whole chapter on one page. Print it and keep it with your calculator."),
    ("<strong>Type or choose your answer, then check it.</strong> Every question shows the solution and tells you which chapter to review.",
     "<strong>Write your answer, then check it.</strong> The answer key at the back of the book gives each solution and the chapter to review."),
    ("Look at your score in the menu. It shows how many you have right in each part. Your score is saved only in this browser, on this device. It is not sent to anyone. Clearing your browser data erases it.",
     "Mark your answers with the answer key at the back of the book. Count how many you have right in each part."),
    ("Open the solution for each one. It names the chapter to review.", "Read the solution for each one in the answer key. It names the chapter to review."),
]


TOOL_IDS = {c["n"]: {pg[0] for pg in c["pages"] if "<form" in pg[3]} for c in CH}


def unit_txt(ans, unit):
    v = fmt(ans)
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
        elif h in FILE2N:
            new, cls = f"#c{FILE2N[h]}", ("pref" if pagerefs else "")
        elif h == SHEET_FILE:
            new, cls = "#formula-sheet", ("pref" if pagerefs else "")
        elif h == TOC_FILE:
            new = "#contents"
        elif h == GLOSS_FILE:
            new, cls = "#glossary", ("pref" if pagerefs else "")
        elif h == APPX_FILE:
            return f"<span{attrs}"  # the RN appendix is online only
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
    return head + intro + '<div class="qs">' + "".join(q_html(QS[i], n) for i in qids) + "</div>"


# ------------------------------------------------------------------ pixel art (drawn in Aseprite: art/make_art.lua)
def art(n):
    """Path of a chapter's badge, as seen from the pdf folder."""
    return f"../art/{badge_name(n)}.png"


def part_page(num):
    """A full navy page before the first chapter of each part: its chapters as badges, over the camp scene."""
    _, name, chs = PARTS[num - 1]
    rows = "".join(f'<tr><td class="pt-b"><img src="{art(n)}" alt=""></td>'
                   f'<td class="pt-t"><span class="pt-n">Chapter {n}</span>{H.escape(TITLES[n])}</td></tr>' for n in chs)
    return (f'<section class="part"><p class="pt-kicker">Survival Math · Part {num} of {len(PARTS)}</p>'
            f'<p class="pt-title">{H.escape(name)}</p><div class="pt-rule"></div>'
            f'<table class="pt-list">{rows}</table>'
            f'<img class="pt-hero" src="../art/hero.png" alt=""></section>')


# ------------------------------------------------------------------ chapters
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
            inner = fix_links(clean(body, n), n)
        if pid == "summary":
            cls.append("sec-summary")
            inner = inner.replace('<div class="sm-card2">', f'<div class="sm-card2"><img class="sc-badge" src="{art(n)}" alt="">', 1)
        secs.append(f'<section class="{" ".join(cls)}" id="{sid}">{inner}</section>')
    num, pname = PART_OF[n]
    first = " ch-first" if n == 1 else ""
    lead = "".join(f'<p class="ch-lead">{H.escape(t)}</p>' for t in c["intro"])
    return (part_page(num) if n == PARTS[num - 1][2][0] else "") + (
            f'<section class="chapter{first}" id="c{n}">'
            f'<header class="ch-open"><div class="ch-head"><div class="ch-hl"><p class="ch-kicker">Part {num}: {H.escape(pname)} · Chapter {n}</p>'
            f'<h1 class="ch-title" data-run="Chapter {n} · {H.escape(title)}" data-bm="{n}. {H.escape(title)}">{H.escape(title)}</h1></div>'
            f'<div class="ch-hr"><img class="ch-badge" src="{art(n)}" alt=""></div></div>'
            f'{lead}{fix_links(c["outcomes"], n)}</header>' + "".join(secs) + "</section>")


# ------------------------------------------------------------------ front matter
# The cover's "Required" checklist: two ticked items and one crossed out.
# The drawings are fixed-size SVGs (1 unit = 1pt) so they need no scaling.
CV_TICK = (f'<svg class="cv-box" width="30pt" height="30pt" viewBox="0 0 40 40" aria-hidden="true">'
           f'<rect x="3" y="3" width="34" height="34" rx="6" fill="#fff" stroke="{LAKE}" stroke-width="3"/>'
           f'<path d="M10 21 L17.5 28.5 L31 12" fill="none" stroke="{OK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
CV_CROSS = (f'<svg class="cv-box" width="30pt" height="30pt" viewBox="0 0 40 40" aria-hidden="true">'
            f'<rect x="3" y="3" width="34" height="34" rx="6" fill="#fff" stroke="{MUTED}" stroke-width="3"/>'
            f'<path d="M11 11 L29 29 M29 11 L11 29" fill="none" stroke="{MAPLE}" stroke-width="5" stroke-linecap="round"/></svg>')
# Sized to cross out "Being good at math" at 23pt. If that wording or size changes, change the 226 widths to match.
CV_STRIKE = (f'<svg class="cv-strike" width="226pt" height="30pt" viewBox="0 0 226 30" aria-hidden="true">'
             f'<path d="M2 18 C 45 11, 83 20, 128 14 S 197 12, 224 16" fill="none" stroke="{MAPLE}" stroke-width="4" stroke-linecap="round"/>'
             f'<path d="M6 13 C 60 19, 113 10, 162 17 S 207 19, 221 11" fill="none" stroke="{MAPLE}" stroke-width="2.5" stroke-linecap="round" opacity=".85"/></svg>')

cover = f"""<section class="cover">
<p class="cv-top">OpenSourceNursing.ca · Canadian Open Educational Resources for Nursing Education</p>
<div class="cv-mid">
<p class="cv-formula" aria-hidden="true">D ÷ H × Q</p>
<h1 class="cv-title">Survival Math</h1>
<p class="cv-sub">A Canadian Open Text</p>
<div class="cv-rule"></div>
</div>
<div class="cv-card-wrap"><div class="cv-card-sh"></div>
<div class="cv-card"><div class="cv-card-bar"></div>
<p class="cv-req">Required</p>
<ul class="cv-list">
<li>{CV_TICK}A calculator</li>
<li>{CV_TICK}The ability to plug in numbers</li>
<li class="cv-no">{CV_CROSS}<s>Being good at math</s>{CV_STRIKE}<span class="cv-stamp">Not required</span></li>
</ul>
</div></div>
<div class="cv-bot"><p class="cv-author">Andrew Lee</p><p class="cv-cred">BEd, BN, MN, RN, CCN(C)</p>
<p class="cv-ed">First edition · December 2026 · CC BY-NC-SA 4.0</p></div>
</section>"""

titlepage = f"""<section class="titlepage fm">
<img class="tp-hero" src="../art/hero.png" alt="{H.escape(HERO_ALT)}">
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
<p class="hang">Lee, A. (2026). <em>Survival math: A Canadian open text</em>. Open Source Nursing. https://opensourcenursing.ca/Survival_Math/</p>
<h2 class="cp-h">Disclaimer</h2>
<p>This book supports nursing education. The drugs, doses, strengths, bags, scales and limits in the examples are for practising the math. They are not prescribing advice, protocols or a drug reference. Nothing here replaces clinical judgment, agency policy, the product label in your hand, or the orders of the most responsible provider.</p>
<h2 class="cp-h">About the examples</h2>
<ul class="cp-notes">""" + "".join(f"<li>{x}</li>" for x in NOTES) + f"""</ul>
<h2 class="cp-h">The online version</h2>
<p>Every chapter is also published at opensourcenursing.ca, with practice tools that show the calculator keys for your own numbers and practice questions that check your answers as you go. Registered nursing students will also find an online appendix there, <em>{APPX_TITLE}</em>.</p>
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
toc += '<li class="t-part t-back"><span>Back of the Book</span></li>'
for bid, bt in [("formula-sheet", "Formula Sheet"), ("answers", "Answers to Practice Questions"), ("glossary", "Glossary"), ("book-references", "References")]:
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
for c in CH:
    n = c["n"]
    ans.append(f'<h2 class="ans-ch" id="ans-c{n}" data-bm="Chapter {n}: {H.escape(TITLES[n])}">Chapter {n}: {H.escape(TITLES[n])}</h2>')
    for q in c["bank"].q:
        if q.get("type") == "num":
            a = unit_txt(q["ans"], q["unit"])
        else:
            a = q["ans"][0].upper()
        ans.append(f'<div class="ans"><p class="ans-h"><span class="ans-n">{q["n"]}</span><span class="ans-a">{H.escape(a)}</span></p>'
                   f'<div class="ans-b">{fix_links(q["rat"], n)}</div></div>')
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
            '<p class="fm-lead">Every key term in the book. The numbers after each definition are the chapters that list it as a key term. A is the online appendix for RN students.</p><dl class="gloss">'
            + "".join(f"<dt>{H.escape(v['t'])}</dt><dd>{H.escape(v['d'])} <span class=\"gch\">({', '.join(str(x) for x in v['ch'])})</span></dd>"
                      for _, v in sorted(gl.items(), key=lambda kv: kv[0]))
            + "</dl></section>")

references = """<section class="backm refs-page" id="book-references"><h1 class="bm-title" data-run="References" data-bm="References">References</h1>
<div class="refs">
<p>Diabetes Canada Clinical Practice Guidelines Expert Working Group. (2023). Hypoglycemia in adults. <em>Canadian Journal of Diabetes, 47</em>(7), 548–559. https://doi.org/10.1016/j.jcjd.2023.08.003</p>
<p>Health Canada. (n.d.). <em>Drug Product Database</em>. Government of Canada. Retrieved December 13, 2026, from https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html</p>
<p>Institute for Safe Medication Practices Canada. (2025). <em>Do not use: List of dangerous abbreviations, symbols, and dose designations</em> (2025 update). https://ismpcanada.ca/do-not-use-list/</p>
</div>
<h2>A note on the examples</h2>
<p>Every drug name, strength, dose, bag, scale and limit in this book is an example for practising the math. The notes on the copyright page say where agencies differ. Always work from the order and the label in front of you, and follow your agency’s policies.</p>
</section>"""


# ------------------------------------------------------------------ styles
CSS = (HERE / "pdf" / "fonts.css").read_text(encoding="utf-8") + f"""
@page {{
  size: letter; margin: 0.9in 0.85in 0.85in 0.85in;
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
@page :nth(1 of chapter) {{ @top-left {{ content: none }} @top-right {{ content: none }} }}
@page :nth(1 of backm) {{ @top-left {{ content: none }} @top-right {{ content: none }} }}
@page front {{ @top-left {{ content: none }} @top-right {{ content: none }} @bottom-left {{ content: none }} @bottom-right {{ content: none }}
  @bottom-center {{ content: counter(page, lower-roman); font: 700 9pt "Atkinson Hyperlegible Next"; color: {LAKE}; vertical-align: top; padding-top: 14pt }} }}
@page cover {{ margin: 0; background: {LAKE}; @bottom-center {{ content: none }} }}
@page part {{ margin: 0; background: {LAKE}; @top-left {{ content: none }} @top-right {{ content: none }} @bottom-left {{ content: none }} @bottom-right {{ content: none }} }}
@page blank {{ @top-left {{ content: none }} @top-right {{ content: none }} @bottom-left {{ content: none }} @bottom-right {{ content: none }} }}
@page :nth(1 of chfirst) {{ counter-reset: page 1; @top-left {{ content: none }} @top-right {{ content: none }} }}

html {{ font-family: "Atkinson Hyperlegible Next", sans-serif; font-size: 10.6pt; line-height: 1.5; color: {INK}; }}
body {{ margin: 0 }}
p {{ margin: 0 0 7pt; orphans: 3; widows: 3 }}
a {{ color: {MAPLE}; text-decoration: none }}
strong, b {{ font-weight: 700 }}
h1, h2, h3, h4 {{ color: {LAKE}; line-height: 1.22; break-after: avoid; bookmark-level: none }}
h2 {{ font-size: 15pt; margin: 20pt 0 8pt; padding-top: 6pt; border-top: 1.2pt solid {LINE}; bookmark-level: 2 }}
.sec > h2:first-child {{ margin-top: 22pt }}
h3 {{ font-size: 11.6pt; margin: 13pt 0 5pt }}
ul, ol {{ margin: 0 0 8pt; padding-left: 18pt }}
li {{ margin: 0 0 3pt }}
em {{ font-style: italic }}
small {{ font-size: 85% }}
.note {{ color: {MUTED}; font-size: 9.4pt }}
a.pref::after {{ content: " (p.\\00a0" target-counter(attr(href url), page) ")"; color: {MUTED}; font-size: 88% }}

/* cover */
.cover {{ page: cover; height: 11in; padding: 0.85in 0.9in; box-sizing: border-box; color: #fff; position: relative; bookmark-level: none }}
.cv-top {{ font-size: 8.5pt; letter-spacing: .08em; text-transform: uppercase; color: #C9D6E6; margin: 0 }}
.cv-mid {{ position: absolute; left: 0.9in; right: 0.9in; top: 1.55in }}
.cv-formula {{ font-family: "Atkinson Hyperlegible Mono"; font-weight: 600; font-size: 22pt; color: #F2B8B2; letter-spacing: .06em; margin: 0 0 14pt }}
.cv-title {{ font-size: 60pt; font-weight: 700; color: #fff; margin: 0; line-height: 1.02; bookmark-level: none }}
.cv-sub {{ font-size: 22pt; color: #DCE5F0; margin: 6pt 0 0 }}
.cv-rule {{ width: 1.6in; height: 5pt; background: {MAPLE}; margin: 22pt 0 0 }}
.cv-card-wrap {{ position: absolute; left: 0.9in; right: 0.9in; top: 4.75in }}
.cv-card-sh {{ position: absolute; left: 0; right: 0; top: 10pt; bottom: -10pt; background: #172C48; border-radius: 10pt }}
.cv-card {{ position: relative; background: #FBFAF6; color: {INK}; border-radius: 10pt; padding: 22pt 28pt 26pt }}
.cv-card-bar {{ position: absolute; left: 0; right: 0; top: 0; height: 9pt; background: {MAPLE}; border-radius: 10pt 10pt 0 0 }}
.cv-req {{ font-size: 12pt; font-weight: 700; letter-spacing: .16em; text-transform: uppercase; color: {LAKE}; margin: 6pt 0 12pt; line-height: 1.22 }}
ul.cv-list {{ list-style: none; margin: 0; padding: 0 }}
.cv-list li {{ position: relative; margin: 0; padding: 13pt 0 13pt 46pt; border-top: 1.2pt solid #D9DEE5; font-size: 23pt; font-weight: 600; line-height: 30pt }}
.cv-box {{ position: absolute; left: 0; top: 13pt; width: 30pt; height: 30pt }}
.cv-no s {{ text-decoration: none; color: {MUTED} }}
.cv-strike {{ position: absolute; left: 38pt; top: 13pt; width: 226pt; height: 30pt }}
.cv-stamp {{ position: absolute; right: 0; top: 17pt; font-size: 11pt; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: {MAPLE}; border: 2.2pt solid {MAPLE}; border-radius: 5pt; padding: 5pt 9pt 4pt; line-height: 1; transform: rotate(-6deg) }}
.cv-bot {{ position: absolute; left: 0.9in; right: 0.9in; bottom: 0.85in; border-top: 1pt solid #4A6585; padding-top: 14pt }}
.cv-author {{ font-size: 16pt; font-weight: 700; margin: 0 }}
.cv-cred {{ font-size: 10pt; color: #C9D6E6; margin: 2pt 0 10pt }}
.cv-ed {{ font-size: 9pt; color: #C9D6E6; margin: 0; letter-spacing: .04em }}

/* front matter */
.fm {{ page: front; break-before: page }}
.titlepage {{ text-align: center; padding-top: 0.2in }}
.tp-hero {{ display: block; width: 100%; margin: 0 0 0.75in; border: 2.5pt solid #12233B; border-radius: 7pt; image-rendering: pixelated }}
.tp-title {{ font-size: 38pt; font-weight: 700; color: {LAKE}; margin: 0; line-height: 1.05 }}
.tp-sub {{ font-size: 17pt; color: {MUTED}; margin: 6pt 0 0 }}
.tp-rule {{ width: 1.2in; height: 4pt; background: {MAPLE}; margin: 22pt auto }}
.tp-author {{ font-size: 13pt; font-weight: 700; margin: 0 }}
.tp-org {{ color: {MUTED}; margin: 2pt 0 0 }}
.tp-pub {{ margin-top: 1.7in; font-weight: 600; color: {LAKE} }}
.tp-ed {{ color: {MUTED}; font-size: 9.5pt }}
.copyright {{ font-size: 8.6pt; line-height: 1.42; padding-top: 0 }}
.copyright p {{ margin-bottom: 5pt }}
.cp-notes {{ padding-left: 13pt; margin: 0 0 6pt }} .cp-notes li {{ margin: 0 0 3pt }}
.cp-h {{ font-size: 9.5pt; border: 0; padding: 0; margin: 12pt 0 3pt; bookmark-level: none; text-transform: uppercase; letter-spacing: .06em }}
.hang {{ padding-left: 2.2em; text-indent: -2.2em }}
.fm-title, .bm-title {{ font-size: 26pt; margin: 0 0 6pt; padding-bottom: 10pt; border-bottom: 4pt solid {MAPLE}; bookmark-level: 1 }}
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
.ch-head {{ display: table; width: 100%; margin: 0 0 14pt; padding-bottom: 10pt; border-bottom: 4pt solid {MAPLE} }}
.ch-hl {{ display: table-cell; vertical-align: bottom }}
.ch-hr {{ display: table-cell; width: 96pt; vertical-align: bottom; text-align: right }}
.ch-badge {{ width: 68pt; height: 68pt; padding: 5pt; background: #FBF6E6; border: 2.2pt solid #12233B; border-radius: 9pt; image-rendering: pixelated }}
.sc-badge {{ position: absolute; right: 14pt; top: -34pt; width: 44pt; height: 44pt; padding: 3pt; background: #FBF6E6; border: 1.8pt solid #12233B; border-radius: 6pt; image-rendering: pixelated }}

/* teaching figures */
figure.sm-fig {{ margin: 12pt auto 12pt; padding: 0; width: 5.3in; break-inside: avoid }}
.sm-fig img {{ display: block; width: 100%; border-radius: 5pt; image-rendering: pixelated }}
.sm-fig figcaption {{ margin-top: 5pt; font-size: 9.2pt; color: {MUTED}; line-height: 1.4 }}
.sm-fig figcaption strong {{ color: {LAKE} }}
.sm-figzoom, .sm-figtext {{ display: none }}

/* part pages */
.part {{ page: part; break-before: page; height: 11in; padding: 1in 0.9in 0; box-sizing: border-box; position: relative; color: #fff; overflow: hidden }}
.pt-kicker {{ font-size: 9.5pt; font-weight: 700; letter-spacing: .16em; text-transform: uppercase; color: #F2B8B2; margin: 0 0 10pt }}
.pt-title {{ font-size: 40pt; font-weight: 700; line-height: 1.05; color: #fff; margin: 0 }}
.pt-rule {{ width: 1.6in; height: 5pt; background: {MAPLE}; margin: 20pt 0 22pt }}
table.pt-list {{ width: auto; border-collapse: collapse; font-size: 15pt; line-height: 1.25 }}
table.pt-list td, table.pt-list tr:last-child td {{ border: 0; padding: 0 0 12pt; vertical-align: middle; color: #fff; font-weight: 700 }}
table.pt-list td.pt-b {{ width: 62pt }}
.pt-b img {{ display: block; width: 40pt; height: 40pt; padding: 3pt; background: #FBF6E6; border-radius: 7pt; image-rendering: pixelated }}
.pt-n {{ display: block; font-size: 8.5pt; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: #C9D6E6 }}
.pt-hero {{ position: absolute; left: 0; bottom: 0; width: 8.5in; height: 2.8333in; image-rendering: pixelated }}
.ch-kicker {{ font-size: 10pt; font-weight: 700; letter-spacing: .16em; text-transform: uppercase; color: {MAPLE}; margin: 0 0 4pt }}
.ch-title {{ font-size: 28pt; margin: 0; string-set: run attr(data-run); bookmark-level: 1; bookmark-label: attr(data-bm) }}
.ch-lead {{ font-size: 12.5pt; line-height: 1.45; color: {LAKE}; margin: 0 0 8pt }}
.sec-summary, .sec-questions {{ break-before: page }}
.sec-summary > h2:first-child, .sec-questions > h2:first-child {{ margin-top: 0 }}
.bm-title {{ string-set: run attr(data-run) }}
.backm {{ page: backm; break-before: page }}
.back-anchor {{ height: 0 }}

/* badges */
.badge {{ display: inline-block; font-size: 7.5pt; font-weight: 700; letter-spacing: .06em; padding: 0.5pt 5pt; border: 1pt solid #6A4C93; color: #6A4C93; border-radius: 8pt; vertical-align: 2pt; line-height: 1.3 }}
h1 .badge {{ font-size: 10pt; vertical-align: 8pt }}

/* tables */
.tbl {{ margin: 8pt 0 12pt; break-inside: avoid }}
table {{ width: 100%; border-collapse: collapse; font-size: 9.6pt; line-height: 1.38 }}
caption {{ caption-side: top; text-align: left; font-weight: 700; color: {LAKE}; font-size: 9.6pt; padding: 0 0 5pt }}
th, td {{ text-align: left; vertical-align: top; padding: 5pt 7pt; border-bottom: 0.6pt solid {LINE} }}
thead th {{ background: {TINT}; color: {LAKE}; font-weight: 700; border-bottom: 1.2pt solid {LAKE}; border-top: 1.2pt solid {LAKE} }}
tbody th {{ font-weight: 700; color: {LAKE}; background: #F7F9FB }}
tbody tr:last-child td, tbody tr:last-child th {{ border-bottom: 1.2pt solid {LAKE} }}
td.fx {{ font-family: "Atkinson Hyperlegible Mono"; font-size: 9pt }}

/* numbered steps and survival checks */
ol.steps, ol.sm-checks {{ list-style: none; padding: 0; counter-reset: st; margin: 8pt 0 12pt }}
ol.steps > li, ol.sm-checks > li {{ counter-increment: st; position: relative; padding: 0 0 0 26pt; margin: 0 0 7pt; break-inside: avoid }}
ol.steps > li::before, ol.sm-checks > li::before {{ content: counter(st); position: absolute; left: 0; top: 0; width: 17pt; height: 17pt; border-radius: 9pt; background: {LAKE}; color: #fff; font-weight: 700; font-size: 9pt; text-align: center; line-height: 17pt }}
ol.sm-checks > li::before {{ background: {MAPLE} }}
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
.box-patient-education {{ border-left-color: {OK}; background: #F1F7F3 }}
.box-patient-education::before {{ content: "Patient education"; color: {OK} }}
.box-online {{ border-left-color: #6A4C93; background: #F5F2F9 }}
.box-online::before {{ content: "Online practice tool"; color: #6A4C93 }}

/* formula boxes */
.sm-formula {{ margin: 12pt 0; padding: 12pt 14pt 30pt; background: {LAKE} url("../art/ridge.png") left bottom / auto 22pt repeat-x; image-rendering: pixelated; border-radius: 7pt; text-align: center; break-inside: avoid }}
.sm-formula .lbl {{ display: block; font-size: 7.8pt; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: #F2B8B2; margin-bottom: 4pt }}
.sm-formula .f {{ display: block; font-size: 13pt; font-weight: 700; color: #fff; line-height: 1.4 }}
.sm-formula .short {{ display: block; margin-top: 4pt; font-family: "Atkinson Hyperlegible Mono"; font-size: 10pt; color: #DCE5F0 }}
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

/* worked examples */
.sm-ex {{ margin: 14pt 0; padding: 9pt 12pt 6pt; border: 0.8pt solid {LINE}; border-top: 6pt solid {LAKE}; border-radius: 0 0 4pt 4pt; break-inside: avoid; background: #fff }}
.sm-ex > h3 {{ margin: 0 0 1pt; font-size: 11.4pt }}
.sm-ex .why {{ color: {MUTED}; font-size: 9.6pt; margin: 0 0 5pt }}
.sm-step {{ display: table; width: 100%; border-top: 0.6pt solid #E1E7EE; padding: 5pt 0 2pt }}
.sm-step > b {{ display: table-cell; width: 62pt; font-size: 7.8pt; letter-spacing: .1em; text-transform: uppercase; color: {MAPLE}; padding-top: 2pt }}
.sm-step > div {{ display: table-cell }}
.sm-step > div > p {{ margin: 0 0 3pt }}
.keys {{ margin: 2pt 0 5pt; line-height: 2 }}
.keys kbd {{ display: inline-block; min-width: 16pt; padding: 0.5pt 5pt; margin: 0 2.5pt 2pt 0; font-family: "Atkinson Hyperlegible Mono"; font-weight: 600; font-size: 9.4pt; line-height: 1.55; text-align: center; color: {INK}; background: #EEF1F4; border: 0.8pt solid #AEB9C6; border-bottom-width: 1.8pt; border-radius: 3pt }}
.keys kbd.op {{ background: {LAKE}; color: #fff; border-color: {LAKE} }}
.keys .res {{ font-family: "Atkinson Hyperlegible Mono"; font-weight: 600; font-size: 10.5pt; padding-left: 3pt }}
.sm-give, .sm-stop {{ display: inline-block; padding: 2.5pt 8pt; border-radius: 3pt; font-weight: 700 }}
.sm-give {{ background: {OKSOFT}; border: 1pt solid {OK}; color: #1F4D33 }}
.sm-stop {{ background: {BADSOFT}; border: 1pt solid {MAPLE}; color: #7D1A14 }}

/* survival card */
.sm-card2 {{ position: relative; margin: 26pt 0 10pt; padding: 4pt 16pt 10pt; border: 2pt dashed {LAKE}; border-radius: 8pt; background: #FBFCFD }}
.sm-card2 h3 {{ margin: 10pt 0 3pt; font-size: 10.6pt; text-transform: uppercase; letter-spacing: .06em; color: {MAPLE} }}
.sm-card2 ol, .sm-card2 ul {{ margin-bottom: 4pt }}
.sm-card2 .sm-formula {{ margin: 6pt 0 }}

/* key terms */
dl.terms {{ margin: 6pt 0 10pt; border-top: 1.2pt solid {LAKE} }}
dl.terms dt {{ font-weight: 700; color: {LAKE}; padding-top: 5pt; border-top: 0.6pt solid {LINE}; break-after: avoid }}
dl.terms dt:first-child {{ border-top: 0 }}
dl.terms dd {{ margin: 1pt 0 5pt; break-before: avoid }}

/* practice questions */
.qs {{ margin-top: 8pt }}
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
.ans-sub {{ font-size: 11pt }}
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
.gch {{ color: {MUTED}; font-size: 8.5pt; white-space: nowrap }}
.refs-page h2 {{ bookmark-level: none }}
.refs p {{ padding-left: 2.2em; text-indent: -2.2em; margin-bottom: 7pt }}
.sheet .sh-h {{ bookmark-level: none }}
.sheet .tbl {{ break-inside: auto }}
.sheet table {{ font-size: 9.2pt }}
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
""" + "".join(chapter_html(c) for c in CH) + formula_sheet + answers + glossary + references + "</body></html>"

(HERE / "pdf" / "book.html").write_text(doc, encoding="utf-8")
HTML(string=doc, base_url=str(HERE / "pdf") + "/").write_pdf(str(OUT), pdf_tags=True)
print(OUT, f"{OUT.stat().st_size:,} bytes")
