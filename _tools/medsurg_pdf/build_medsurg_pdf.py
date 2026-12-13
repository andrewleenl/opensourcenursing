"""Build the tagged (accessible) PDF of Medical-Surgical Nursing: A Canadian Open Text.

Reads the 36 chapter files (Ch01_... .html, the JSON in <script id="data">) and writes
Medical-Surgical_Nursing_A_Canadian_Open_Text.pdf at the top of the site folder.

The PDF is tagged (headings, paragraphs, lists, tables, figures with alt text, links),
has its language set to English (Canada), a document title, and bookmarks.

Run from the site folder (PowerShell):
    python _tools\\medsurg_pdf\\build_medsurg_pdf.py

Needs: pip install weasyprint beautifulsoup4 pillow
It takes about 15 to 25 minutes and several GB of memory. Pictures are shrunk into
_tools/medsurg_pdf/cache the first time (the cache is reused after that).
"""
import glob
import hashlib
import io
import json
import os
import re
import sys
import time

from bs4 import BeautifulSoup, NavigableString
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(ROOT, 'Medical-Surgical_Nursing_A_Canadian_Open_Text.pdf')
CACHE = os.path.join(HERE, 'cache')
FONTS = os.path.join(HERE, 'fonts')
SITE_FONTS = os.path.join(ROOT, 'assets', 'fonts')
LEADS = json.load(open(os.path.join(HERE, 'leads.json'), encoding='utf-8'))

BOOK = 'Medical-Surgical Nursing'
SUB = 'A Canadian Open Text'
AUTHOR = 'Andrew Lee'
CREDS = 'BEd, BN, MN, RN, CCN(C)'
EDITION = 'First Edition, December 2026'

BOX_TYPES = {
    'clinical-safety': 'Clinical Safety', 'clinical-judgment': 'Clinical Judgment',
    'medications': 'Medications', 'patient-education': 'Patient Education',
    'scope-in-practice': 'Scope in Practice', 'canadian-context': 'Canadian Context',
    'lifespan-considerations': 'Lifespan Considerations', 'going-deeper': 'Going Deeper',
    'rn-only': 'RN Only', 'practice-story': 'Practice Story',
}
BOX_LEGEND = [
    ('clinical-safety', 'Situations where an error or a missed cue can harm a client, and what to do about them.'),
    ('clinical-judgment', 'Worked examples of recognizing cues, analyzing them, prioritizing and acting.'),
    ('medications', 'How key drugs work, and what that means for monitoring and teaching.'),
    ('patient-education', 'Plain-language teaching you can adapt for clients and families.'),
    ('scope-in-practice', 'How RN and RPN roles differ as client complexity changes, under CNO standards.'),
    ('canadian-context', 'Equity, cultural safety, Indigenous health and Canadian guidelines.'),
    ('lifespan-considerations', 'How a condition or its care differs in older adults and other age groups.'),
    ('going-deeper', 'Extra depth required for RN students and optional for PN students.'),
    ('rn-only', 'Critical-care content beyond entry-level practical nursing, such as ventilator management and infusion titration. PN students are not expected to learn it.'),
    ('practice-story', 'A short account from practice that shows a principle at work.'),
]


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


# ---------------------------------------------------------------- fonts
def ranges(path):
    from fontTools.ttLib import TTFont
    cps = sorted(TTFont(path).getBestCmap())
    out, start, prev = [], cps[0], cps[0]
    for c in cps[1:]:
        if c != prev + 1:
            out.append((start, prev))
            start = c
        prev = c
    out.append((start, prev))
    return ', '.join('U+%X' % a if a == b else 'U+%X-%X' % (a, b) for a, b in out)


def font_css():
    css = []
    for f in sorted(glob.glob(os.path.join(SITE_FONTS, 'atkinson-hyperlegible-next-*.woff2'))):
        m = re.search(r'next-(\d+)(-italic)?-', os.path.basename(f))
        css.append('@font-face{font-family:"Atkinson Hyperlegible Next";src:url("file://%s");font-weight:%s;font-style:%s;unicode-range:%s}'
                   % (f, m.group(1), 'italic' if m.group(2) else 'normal', ranges(f)))
    for f in sorted(glob.glob(os.path.join(FONTS, 'noto-serif-*.woff2'))):
        m = re.search(r'-(\d+)-(normal|italic)\.woff2$', f)
        css.append('@font-face{font-family:"Noto Serif";src:url("file://%s");font-weight:%s;font-style:%s;unicode-range:%s}'
                   % (f, m.group(1), m.group(2), ranges(f)))
    return '\n'.join(css)


# ---------------------------------------------------------------- pictures
def small_image(src):
    """Shrink a figure to at most 960 x 540 px; photos become JPEG, flat art stays PNG."""
    path = os.path.join(ROOT, src)
    raw = open(path, 'rb').read()
    key = hashlib.sha1(raw).hexdigest()[:16]
    for ext in ('.jpg', '.png'):
        c = os.path.join(CACHE, key + ext)
        if os.path.exists(c):
            return c
    im = Image.open(io.BytesIO(raw))
    im.load()
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA')
        bg = Image.new('RGB', im.size, 'white')
        bg.paste(im, mask=im.split()[-1])
        im = bg
    else:
        im = im.convert('RGB')
    # figures print at most 6.75 in wide and 3.75 in tall: about 145 dpi at these sizes
    scale = min(1.0, 960 / im.width, 540 / im.height)
    if scale < 1:
        im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    colours = im.getcolors(4096)
    os.makedirs(CACHE, exist_ok=True)
    if colours is not None and len(colours) <= 256:
        c = os.path.join(CACHE, key + '.png')
        im.quantize(len(colours)).save(c)
    else:
        c = os.path.join(CACHE, key + '.jpg')
        im.save(c, quality=74, optimize=True, progressive=False)
    return c


# ---------------------------------------------------------------- chapter data
def load_chapters():
    chs = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'Ch[0-9][0-9]_*.html'))):
        t = open(f, encoding='utf-8').read()
        d = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', t, re.S).group(1))
        d['file'] = os.path.basename(f)
        chs.append(d)
    return chs


def qid_list(v):
    if isinstance(v, str):
        return re.findall(r"q\d+", v)
    return list(v or [])


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def norm(s):
    return re.sub(r'[^a-z]', '', s.lower())


class Chapter:
    def __init__(self, d):
        self.d = d
        self.n = int(d['meta']['chapter'])
        self.title = d['meta']['title']
        self.p = 'c%d-' % self.n
        self.q = {q['id']: q for q in d['questions']}
        self.ids = set()
        for pg in d['pages']:
            self.ids.add(pg['id'])
            for m in re.finditer(r'\bid="([^"]+)"', pg.get('html', '') + pg.get('case', '')):
                self.ids.add(m.group(1))
        self.ids.update(self.q)
        self.placed = []

    # --- helpers
    def qnum(self, q):
        return '%d.%d' % (self.n, q['n'])

    def question(self, qid):
        q = self.q[qid]
        self.placed.append(qid)
        opts = ''.join('<li><span class="ol">%s.</span> %s</li>' % (chr(65 + i), o) for i, o in enumerate(q['opts']))
        return ('<div class="qcard" id="%sq-%s"><p class="qhead"><span class="qno">Question %s</span>'
                '<span class="qmeta">%s · %s</span></p><div class="stem">%s</div>'
                '<ol class="opts" type="A">%s</ol><p class="qans"><a href="#%sa-%s">Answer and rationale, page '
                '<span class="pg" data-t="#%sa-%s"></span></a></p></div>'
                % (self.p, qid, self.qnum(q), q['tag'], q['level'], self.fix_inline(q['stem']), opts,
                   self.p, qid, self.p, qid))

    def fix_inline(self, html):
        return html

    # --- the HTML clean-up shared by every page
    def clean(self, html, base=3):
        soup = BeautifulSoup(html, 'html.parser')
        for b in soup.find_all('button'):
            if b.find('img'):          # Ch36 wraps each figure picture in an "Enlarge" button: keep the picture
                b.unwrap()
            else:
                b.decompose()
        for b in soup.find_all(['script', 'style', 'input', 'label']):
            b.decompose()
        for fig in soup.find_all('figure'):
            m = re.search(r'--w:\s*(\d+%)', fig.get('style', ''))
            img = fig.find('img')
            if m and img is not None:
                img['style'] = 'width:%s' % m.group(1)
            if fig.has_attr('style'):
                del fig['style']
        for el in soup.find_all(class_=['zoom']):
            el.decompose()
        # boxes: coloured label + title
        for box in soup.find_all('aside'):
            cls = box.get('class') or []
            kind = next((c[4:] for c in cls if c.startswith('box-') and c[4:] in BOX_TYPES), None)
            if kind is None:
                txt = norm(box.get_text()[:60])
                kind = next((k for k, v in BOX_TYPES.items() if txt.startswith(norm(v))), None)
            box['class'] = ['box'] + (['bx-' + kind] if kind else [])
            if box.has_attr('aria-label'):
                del box['aria-label']
            first = next((c for c in box.children if getattr(c, 'name', None)), None)
            label = BOX_TYPES.get(kind, '')
            if first is not None and first.name in ('span', 'p', 'div') and norm(first.get_text()) == norm(label) and label:
                first.decompose()
                first = next((c for c in box.children if getattr(c, 'name', None)), None)
            if first is not None and (re.match(r'h\d$', first.name or '') or set(first.get('class') or []) & {'box-title', 'box-label', 'box-type'}):
                for t in first.find_all(class_=['tag', 'tagline']):
                    t.insert_before(' · ')
                    t.unwrap()
                inner = first.decode_contents().replace('&middot;', '·').strip()
                if label:
                    pat = re.escape(label).replace(r'\ ', r'\s+')
                    inner = re.sub(r'^\s*' + pat + r'(?:\s*:\s*|\s*[·—–-]\s*|\s*$)', '', inner, flags=re.I)
                    if kind == 'going-deeper':
                        inner = re.sub(r'^RN required, PN optional\s*(?:[·—:–-]\s*)?', '', inner)
                    if kind == 'rn-only':
                        inner = re.sub(r'^RN only\s*·\s*not required for PN students\s*(?:[·—:–-]\s*)?', '', inner, flags=re.I)
                        inner = re.sub(r'^not required for PN students\s*(?:[·—:–-]\s*)?', '', inner, flags=re.I)
                new = soup.new_tag('p')
                new['class'] = ['bx-title']
                if inner.strip():
                    new.append(BeautifulSoup(inner, 'html.parser'))
                    first.replace_with(new)
                else:
                    first.decompose()
            if label:
                lab = soup.new_tag('p')
                lab['class'] = ['bx-label']
                sub = {'going-deeper': ' · RN required, PN optional', 'rn-only': ' · not required for PN students'}.get(kind, '')
                lab.string = label + sub
                box.insert(0, lab)
        # headings: shift so the top level in the page becomes <h{base}>
        hs = soup.find_all(re.compile(r'^h[1-6]$'))
        if hs:
            top = min(int(h.name[1]) for h in hs)
            for h in hs:
                lvl = min(6, int(h.name[1]) - top + base)
                h.name = 'h%d' % lvl
                if re.match(r'\s*Stage\s+\d', h.get_text()):
                    h['class'] = (h.get('class') or []) + ['stagehd']
        # ids and links
        for el in soup.find_all(id=True):
            el['id'] = self.p + el['id']
        for a in soup.find_all('a'):
            href = a.get('href', '')
            if href.startswith('#'):
                tgt = href[1:]
                if tgt in self.ids:
                    a['href'] = '#' + self.p + tgt
                else:
                    a.unwrap()
                    continue
            elif not re.match(r'(https?:|mailto:)', href):
                a.unwrap()
                continue
            for k in list(a.attrs):
                if k not in ('href',):
                    del a[k]
        for img in soup.find_all('img'):
            img['src'] = 'file://' + small_image(img['src'])
            for k in ('loading', 'decoding', 'width', 'height'):
                if img.has_attr(k):
                    del img[k]
        for el in soup.find_all(True):
            for k in list(el.attrs):
                if k.startswith('data-') and k not in ('data-qids', 'data-q') or k in ('onclick', 'tabindex', 'aria-expanded', 'aria-controls', 'role'):
                    del el[k]
        return soup

    # --- page bodies
    def text_page(self, pg):
        return str(self.clean(pg['html']))

    def case_page(self, pg):
        body = pg['html'] if pg.get('html', '').strip() else pg.get('case', '')
        qids = qid_list(pg['qids'])
        soup = self.clean(body)
        slots = soup.find_all(class_=['qslot', 'q-slot'])
        if slots:
            for s in slots:
                ids = s.get('data-qids', '') or s.get('data-q', '')
                ids = [i.strip() for i in ids.split(',') if i.strip() in self.q]
                s.replace_with(BeautifulSoup(''.join(self.question(i) for i in ids), 'html.parser'))
        elif any(self.q[i].get('stage') for i in qids):
            stages = soup.find_all('section', class_='stage')
            for i in qids:
                st = self.q[i].get('stage')
                frag = BeautifulSoup(self.question(i), 'html.parser')
                if stages and st and st <= len(stages):
                    stages[st - 1].append(frag)
                else:
                    soup.append(frag)
        else:
            for i in qids:
                q = self.q[i]
                pre = q.get('pre') or q.get('reveal') or q.get('preHtml')
                if pre:
                    soup.append(self.clean(pre))
                soup.append(BeautifulSoup(self.question(i), 'html.parser'))
        for i in qids:  # anything a slot forgot
            if i not in self.placed:
                soup.append(BeautifulSoup(self.question(i), 'html.parser'))
        return str(soup)

    def questions_page(self, pg):
        h = ''
        if pg.get('intro'):
            h += str(self.clean(pg['intro']))
        if pg.get('html', '').strip():
            h += str(self.clean(pg['html']))
        return h + ''.join(self.question(i) for i in qid_list(pg['qids']))

    def terms_page(self):
        items = ''.join('<dt>%s</dt><dd>%s</dd>' % (t['t'], t['d']) for t in self.d['terms'])
        return '<dl class="terms">%s</dl>' % items

    def build(self):
        pages = [pg for pg in self.d['pages'] if pg['kind'] not in ('home', 'about')]
        toc = ''.join('<li><a href="#%s%s"><span class="t">%s</span><span class="pg" data-t="#%s%s"></span></a></li>'
                      % (self.p, pg['id'], esc(pg['title']), self.p, pg['id']) for pg in pages)
        lead = LEADS.get(str(self.n)) or ''
        run = 'Chapter %d · %s' % (self.n, self.title)
        size = len(pages) + len(re.sub(r'<[^>]+>', '', lead)) / 85 + (2 if len(self.title) > 38 else 0) + (2 if len(self.title) > 60 else 0)
        out = ['<section class="chapter%s" id="%sstart">' % (' tight' if size > 24 else '', self.p),
               '<div class="opener"><div class="band" aria-hidden="true"><span class="bandk">Chapter</span><span class="bandn">%d</span></div>' % self.n,
               '<h1 data-run="%s" data-bm="Chapter %d · %s">%s</h1>' % (esc(run), self.n, esc(self.title), esc(self.title)),
               '<p class="lead">%s</p>' % lead,
               '<nav class="inthis" aria-label="In this chapter"><p class="ithead">In this chapter</p><ol>%s</ol></nav></div>' % toc]
        for pg in pages:
            if os.environ.get('OPENERS_ONLY'):
                break
            k = pg['kind']
            if k == 'text':
                body = self.text_page(pg)
            elif k == 'case':
                body = self.case_page(pg)
            elif k == 'questions':
                body = self.questions_page(pg)
            elif k == 'terms':
                body = self.terms_page()
            else:
                continue
            cls = {'text': 'pg-text', 'case': 'pg-case', 'questions': 'pg-q', 'terms': 'pg-terms'}[k]
            if pg['id'] == 'references':
                cls += ' pg-refs'
            out.append('<section class="%s" id="%s%s"><h2>%s</h2>%s</section>' % (cls, self.p, pg['id'], esc(pg['title']) if '<' not in pg['title'] else pg['title'], body))
        out.append('</section>')
        missing = [i for i in self.q if i not in self.placed]
        if missing and not os.environ.get('OPENERS_ONLY'):
            log('  chapter %d: %d questions not placed on any page: %s' % (self.n, len(missing), missing[:8]))
        return '\n'.join(out)

    def answers(self):
        h = ['<section class="anschap"><h2>Chapter %d: %s</h2>' % (self.n, esc(self.title))]
        order = sorted(self.q.values(), key=lambda q: q['n'])
        for q in order:
            letters = ', '.join(x.upper() for x in q['ans'])
            rat = self.clean(q['rat'], base=4)
            h.append('<div class="ans" id="%sa-%s"><p class="ahead"><a href="#%sq-%s">%s</a> <span class="akey">Answer: %s</span></p>%s</div>'
                     % (self.p, q['id'], self.p, q['id'], self.qnum(q), letters, rat))
        h.append('</section>')
        return '\n'.join(h)


# ---------------------------------------------------------------- front matter
def front(chs):
    rows = ''.join('<li><a href="#c%d-start"><span class="cn">%d</span><span class="t">%s</span><span class="pg" data-t="#c%d-start"></span></a></li>'
                   % (c.n, c.n, esc(c.title), c.n) for c in chs)
    rows += '<li><a href="#appendix-a"><span class="cn">A</span><span class="t">Answers and Rationales</span><span class="pg" data-t="#appendix-a"></span></a></li>'
    legend = ''.join('<div class="box bx-%s"><p class="bx-label">%s</p><p>%s</p></div>' % (k, BOX_TYPES[k], t) for k, t in BOX_LEGEND)
    return f'''
<section class="cover" data-bm="Cover">
 <p class="ck">Open Source Nursing</p>
 <h1 class="ct">{BOOK}</h1>
 <p class="cs">{SUB}</p>
 <p class="cb">Thirty-six chapters on safe, entry-level medical-surgical practice for Canadian RN and RPN students, with unfolding cases, practice questions and rationales</p>
 <div class="cfoot"><p class="ca">{AUTHOR}</p><p class="cc">{CREDS}</p><p class="ce">{EDITION}</p></div>
</section>
<section class="titlepage" data-bm="Title page">
 <p class="tt">{BOOK}</p><p class="ts">{SUB}</p><p class="te">{EDITION}</p>
 <p class="ta">{AUTHOR}, {CREDS}</p>
 <p class="tp">Open Source Nursing<br>opensourcenursing.ca</p>
</section>
<section class="copyright" data-bm="Copyright">
 <p><strong>Medical-Surgical Nursing: A Canadian Open Text</strong><br>{EDITION}<br>Author: {AUTHOR}, {CREDS}<br>Publisher: Open Source Nursing, opensourcenursing.ca</p>
 <h2>Licence</h2>
 <p>The text of this book is licensed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International licence (CC BY-NC-SA 4.0). You may share and adapt it for non-commercial purposes, provided that you give appropriate credit and distribute any adaptations under the same licence.</p>
 <p>The figures are third-party works that carry their own open licences (public domain, CC0, CC BY or CC BY-SA). Each licence and its source are given in the figure caption. Figures are not covered by the book's licence; reuse each one under the terms of its own licence.</p>
 <h2>Original authorship</h2>
 <p>The text, tables, cases and questions were written from scratch for this book. Facts, statistics and guideline recommendations are cited to their sources in each chapter's reference list; the wording and structure are original.</p>
 <h2>Accessibility</h2>
 <p>The online edition is designed to meet the Accessibility for Ontarians with Disabilities Act (AODA) and the Web Content Accessibility Guidelines (WCAG) 2.1 Level AA, with descriptive alternative text for every figure. This print edition is generated from the same source. It is a tagged PDF: headings, lists, tables, links and figure descriptions can be read by screen readers, and the bookmarks follow the chapters and sections.</p>
 <h2>How to cite this book</h2>
 <p>Lee, A. (2026). <em>Medical-surgical nursing: A Canadian open text.</em> Open Source Nursing. https://opensourcenursing.ca</p>
 <h2>Contact and errata</h2>
 <p>Corrections, suggestions and accessibility feedback are welcome: andrew@opensourcenursing.ca. Current errata are listed at opensourcenursing.ca.</p>
 <h2>Disclaimer</h2>
 <p>This book is an educational resource. Clinical practice must follow current guidelines, agency policies, prescriber orders and the scope of practice set by your regulatory body. Medication doses and hold parameters are examples only.</p>
</section>
<section class="contents" id="contents" data-bm="Contents">
 <h1 class="fh">Contents</h1>
 <ol class="toc">{rows}</ol>
</section>
<section class="howto" id="how-to-use" data-bm="How to Use This Book">
 <h1 class="fh">How to Use This Book</h1>
 <p>Each chapter opens with its learning outcomes and a review of normal structure and function, then works through the conditions you are most likely to meet in Canadian acute care. Sections are numbered by chapter (19.1, 19.2 and so on), and figures and tables are numbered in the same way. Every chapter closes with a summary, key terms, two unfolding cases, two sets of practice questions and a reference list. Answers and rationales for every question are in Appendix A.</p>
 <p><strong>Scope.</strong> This book covers adult medical-surgical nursing in Canadian acute care. Maternal-newborn, pediatric and mental health nursing are outside its scope and are taught in their own courses and texts. Where a chapter touches them, such as hypertension in pregnancy, substance use or delirium, it does so only as they affect the care of adults in acute care.</p>
 <p>Coloured boxes mark material with a particular purpose:</p>
 {legend}
 <p>Drug names are followed by their class in square brackets, for example furosemide [loop diuretic].</p>
 <p>Laboratory values are given in SI units with Canadian reference ranges.</p>
</section>
'''


CSS = r'''
@page { size: letter; margin: 58pt 57.6pt 54pt 68.4pt;
  @top-center { content: none } }
@page body:left { margin-left: 68.4pt; margin-right: 57.6pt;
  @top-center { content: counter(page) "\2002\2002" string(run); text-align: left; } }
@page body:right { margin-left: 57.6pt; margin-right: 68.4pt;
  @top-center { content: string(sec) "\2002\2002" counter(page); text-align: right; } }
@page body { @top-center { font: 400 8pt "Atkinson Hyperlegible Next", sans-serif; color: #5a6573; text-transform: uppercase;
  letter-spacing: .02em; vertical-align: bottom; padding-bottom: 7pt; margin-bottom: 7pt; border-bottom: .5pt solid #c9d2dd; width: 100% } }
@page front { margin: 61.2pt 64.8pt 54pt 64.8pt;
  @bottom-center { content: counter(page, lower-roman); font: 8.5pt "Atkinson Hyperlegible Next", sans-serif; color: #5a6573; vertical-align: top; padding-top: 16pt } }
@page cover { margin: 0; background: linear-gradient(to bottom, #1e3a5f 0, #1e3a5f 575pt, #fff 575pt, #fff 783pt, #b3261e 783pt) }
@page titlep { margin: 61.2pt 64.8pt }
@page opener { margin: 72pt 64.8pt 54pt 64.8pt;
  @bottom-center { content: counter(page); font: 8.5pt "Atkinson Hyperlegible Next", sans-serif; color: #5a6573; vertical-align: top; padding-top: 16pt } }
html { font-family: "Noto Serif", "DejaVu Serif", serif; font-size: 9.6pt; line-height: 1.45; color: #1d232b; hyphens: auto; }
body { margin: 0 }
.vh { position: absolute; width: 1px; height: 1px; overflow: hidden; color: transparent; font-size: 1pt }
h1, h2, h3, h4, h5, h6, .bx-label, .bx-title, caption, figcaption, table, .qhead, .qans, .ol, .terms dt, .toc, .inthis, .ahead, .cover, .titlepage { font-family: "Atkinson Hyperlegible Next", "Fira Sans", "DejaVu Sans", sans-serif; hyphens: manual }
h1, h2, h3, h4, h5, h6 { color: #1e3a5f; font-weight: 700; line-height: 1.2; break-after: avoid; }
a { color: inherit; text-decoration: none }
p { margin: 0 0 6.5pt }
ul, ol { margin: 0 0 7pt; padding-left: 13pt }
li { margin-bottom: 2.5pt }
sub, sup { font-size: 72%; line-height: 0 }

/* cover */
.cover { page: cover; color: #fff; padding: 70.6pt 64.8pt 0; height: 721pt; position: relative; bookmark-label: "Cover"; bookmark-level: 1 }
.cover .ck { font-size: 10pt; letter-spacing: .3em; text-transform: uppercase; font-weight: 700; margin: 0 0 128pt; border-top: 1.5pt solid #fff; padding-top: 9pt; width: 260pt }
.cover .ct { font-size: 34pt; font-weight: 700; margin: 0 0 6pt; line-height: 1.15; color: #fff; bookmark-level: none }
.cover .cs { font-size: 30pt; color: #cfe0f3; margin: 0 0 22pt; line-height: 1.15 }
.cover .cs::after { content: ""; display: block; width: 72pt; height: 4pt; background: #b3261e; margin-top: 22pt }
.cover .cb { font: 13pt/1.45 "Noto Serif", serif; color: #e3ecf6; width: 300pt }
.cover .cfoot { position: absolute; top: 620pt; left: 64.8pt; color: #1e3a5f }
.cover .ca { font-size: 18pt; font-weight: 700; margin: 0 0 4pt }
.cover .cc { font-size: 10pt; color: #5a6573; margin: 0 0 14pt }
.cover .ce { font-size: 10pt; letter-spacing: .12em; text-transform: uppercase; font-weight: 700 }
.titlepage { page: titlep; break-before: page; padding-top: 150pt; position: relative; height: 650pt; bookmark-label: "Title page"; bookmark-level: 1 }
.titlepage .tt { font-size: 28pt; font-weight: 700; color: #1e3a5f; margin: 0 0 6pt }
.titlepage .ts { font-size: 24pt; color: #2c4f7c; margin: 0 0 12pt }
.titlepage .te { font-size: 11pt; color: #5a6573; margin: 0 0 28pt }
.titlepage .te::after { content: ""; display: block; width: 72pt; height: 4pt; background: #b3261e; margin-top: 28pt }
.titlepage .ta { font-size: 13pt; font-weight: 700 }
.titlepage .tp { position: absolute; top: 560pt; font-size: 9pt; color: #5a6573 }
.copyright, .contents, .howto { page: front; break-before: page }
.copyright { font-size: 8.4pt; padding-top: 15pt; bookmark-label: "Copyright"; bookmark-level: 1 }
.copyright h2 { font-size: 9pt; margin: 14pt 0 4pt; bookmark-level: none }
.fh { font-size: 24pt; border-bottom: 2pt solid #1e3a5f; padding-bottom: 8pt; margin: 0 0 16pt }
.contents h1, .howto h1 { bookmark-level: 1 }
.toc { list-style: none; padding: 0; margin: 0 }
.toc li { margin: 0; border-bottom: .75pt solid #e1e6ec; font-size: 10.5pt }
.toc a { display: flex; padding: 6pt 0 5pt }
.toc .cn { color: #b3261e; font-weight: 700; width: 25pt; flex: none }
.toc .t { flex: 1 }
.toc .t::after { content: leader(". "); color: #1e3a5f }
.toc .pg, .inthis .pg { color: #1e3a5f; font-weight: 700 }
.pg::after { content: target-counter(attr(data-t), page) }
.howto .box p:last-child { margin: 0 }

/* chapter opener */
.chapter { page: body }
.opener { page: opener; break-before: page; }
.band { margin: -72pt -64.8pt 0; padding: 0 64.8pt; height: 172pt; background: #1e3a5f; border-bottom: 6pt solid #b3261e; color: #fff }
.bandk { display: block; font: 700 11pt "Atkinson Hyperlegible Next", sans-serif; letter-spacing: .3em; text-transform: uppercase; color: #cfe0f3; padding-top: 66pt }
.bandn { display: block; font: 700 72pt/1 "Atkinson Hyperlegible Next", sans-serif }
.opener h1 { font-size: 26pt; margin: 20pt 0 14pt; string-set: run attr(data-run); bookmark-label: attr(data-bm); bookmark-level: 1 }
.lead { font-size: 10.4pt; line-height: 1.42; color: #2b3440; border-left: 3pt solid #b3261e; padding-left: 12pt; margin: 0 0 14pt; hyphens: manual }
.inthis { background: #edf2f6; padding: 12pt 16pt 14pt }
.ithead { font: 700 8.5pt "Atkinson Hyperlegible Next", sans-serif; letter-spacing: .25em; text-transform: uppercase; color: #1e3a5f; margin: 0 0 6pt }
.inthis ol { list-style: none; padding: 0; margin: 0 }
.inthis li { font-size: 9.2pt; margin: 0; border-bottom: .75pt solid #d6dde6 }
.inthis a { display: flex; padding: 2.4pt 0 2pt }
.tight .inthis li { font-size: 8.6pt }
.tight .inthis a { padding: 1.5pt 0 1.2pt }
.tight .lead { font-size: 10pt }
.inthis .t { flex: 1 }

/* chapter pages */
.pg-terms, .pg-case, .pg-q, .pg-refs, .answersec { break-before: page }
.chapter > section > h2 { font-size: 16pt; border-bottom: 1.5pt solid #1e3a5f; padding-bottom: 6pt; margin: 0 0 12pt; string-set: sec content(text); bookmark-level: 2 }
h3 { font-size: 12pt; margin: 14pt 0 5pt; bookmark-level: none }
h4 { font-size: 10.5pt; margin: 11pt 0 4pt; bookmark-level: none }
h5, h6 { font-size: 9.8pt; margin: 9pt 0 3pt; bookmark-level: none }
h3.stagehd, h4.stagehd { border-left: 3pt solid #b3261e; padding-left: 8pt; margin-top: 16pt }
.case-intro, .case-lede { font-style: italic; color: #5a6573 }

/* boxes */
.box { background: #ebf0f6; border-left: 3pt solid #1e3a5f; padding: 8pt 12pt 8pt 13pt; margin: 10pt 0 12pt; font-size: 9pt; break-inside: avoid-page }
.box .bx-label { font: 700 7.6pt "Atkinson Hyperlegible Next", sans-serif; letter-spacing: .12em; text-transform: uppercase; color: #1e3a5f; margin: 0 0 3pt }
.box .bx-title { font-size: 10.4pt; font-weight: 700; margin: 0 0 5pt; line-height: 1.25 }
.box h3, .box h4, .box h5, .box h6 { font-size: 9.6pt; color: #1d232b; margin: 7pt 0 3pt }
.box > :last-child { margin-bottom: 0 }
.bx-clinical-safety { background: #fcefee; border-color: #b3261e } .bx-clinical-safety .bx-label { color: #b3261e }
.bx-clinical-judgment { background: #edf5ea; border-color: #2f6b2a } .bx-clinical-judgment .bx-label { color: #2f6b2a }
.bx-medications { background: #e7f4f7; border-color: #0b6880 } .bx-medications .bx-label { color: #0b6880 }
.bx-patient-education { background: #eaf5f1; border-color: #16705a } .bx-patient-education .bx-label { color: #16705a }
.bx-scope-in-practice { background: #ebf0f6; border-color: #1e3a5f }
.bx-canadian-context { background: #faeef1; border-color: #9e2a47 } .bx-canadian-context .bx-label { color: #9e2a47 }
.bx-lifespan-considerations { background: #fcf3e5; border-color: #9a5b00 } .bx-lifespan-considerations .bx-label { color: #9a5b00 }
.bx-going-deeper, .bx-rn-only { background: #f2eef9; border-color: #5b3e96 } .bx-going-deeper .bx-label, .bx-rn-only .bx-label { color: #5b3e96 }
.bx-practice-story { background: #f6f1eb; border-color: #6b4f3a } .bx-practice-story .bx-label { color: #6b4f3a }

/* tables */
.tbl { margin: 10pt 0 12pt }
table { width: 100%; border-collapse: collapse; font-size: 8pt; line-height: 1.3 }
caption { caption-side: top; text-align: left; font-size: 8.6pt; font-weight: 700; color: #1e3a5f; padding-bottom: 5pt; line-height: 1.3 }
th { background: #1e3a5f; color: #fff; text-align: left; font-weight: 700; padding: 4pt 5pt; vertical-align: bottom }
td { padding: 3.5pt 5pt; border-bottom: .5pt solid #c9d2dd; vertical-align: top }
tbody tr:nth-child(even) td { background: #f6f8fb }
thead { display: table-header-group }
tr { break-inside: avoid }
tbody th { background: none; color: #1d232b; border-bottom: .5pt solid #c9d2dd }

/* figures */
figure { margin: 10pt 0 12pt; break-inside: avoid; text-align: center }
figure img { max-width: 100%; max-height: 270pt; }
figcaption { text-align: left; font-size: 8pt; line-height: 1.35; margin-top: 5pt; color: #1d232b }
figcaption .credit, .credit { display: block; color: #5a6573; font-size: 7pt; margin-top: 2pt }
.fig-row { display: flex; gap: 10pt } .fig-row figure { flex: 1 }

/* questions */
.qcard { border: .75pt solid #c8d1dd; border-top: 3pt solid #1e3a5f; padding: 9pt 13pt 7pt; margin: 10pt 0 12pt; font-size: 9.3pt; break-inside: avoid }
.qhead { display: flex; justify-content: space-between; font-size: 7.8pt; margin: 0 0 6pt }
.qno { color: #1e3a5f; font-weight: 700; letter-spacing: .1em; text-transform: uppercase }
.qmeta { color: #5a6573 }
.stem p:last-child { margin-bottom: 6pt }
.opts { list-style: none; padding: 0; margin: 0 0 4pt }
.opts li { padding-left: 15pt; text-indent: -15pt; margin-bottom: 3pt }
.ol { color: #1e3a5f; font-weight: 700; display: inline-block; width: 15pt; text-indent: 0 }
.qans { text-align: right; font-size: 7.2pt; color: #5a6573; margin: 0 }

/* key terms, summary, references */
.terms { columns: 2; column-gap: 20pt; margin: 0 }
.terms dt { font-size: 9.4pt; font-weight: 700; color: #1e3a5f; break-after: avoid; margin-top: 7pt }
.terms dd { margin: 1pt 0 0; font-size: 8.8pt; line-height: 1.35; break-before: avoid }
ol.takeaways { padding-left: 18pt }
.pg-refs .refs p, .refs p { font-size: 8pt; line-height: 1.35; padding-left: 14pt; text-indent: -14pt; margin-bottom: 4pt; hyphens: manual; overflow-wrap: anywhere }

/* appendix */
.appendix { page: body }
.appendix .opener h1 { bookmark-level: 1 }
.answers { font-size: 8.2pt; line-height: 1.38 }
.anschap { columns: 2; column-gap: 20pt }
.anschap h2 { column-span: all; font-size: 14pt; border-bottom: 1.5pt solid #1e3a5f; padding-bottom: 4pt; margin: 18pt 0 10pt; string-set: sec "Appendix A · Answers and Rationales"; bookmark-level: 2 }
.anschap:first-child h2 { margin-top: 0 }
.ans { margin-bottom: 7pt }
.ans p { margin: 0 0 3.5pt }
.ahead { font-weight: 700; color: #1e3a5f; break-after: avoid; margin: 0 0 2pt !important }
.akey { color: #b3261e; margin-left: 4pt }
.ans a { color: inherit }
'''


def main():
    t0 = time.time()
    only = [int(x) for x in sys.argv[1:] if x.isdigit()]
    chs = [Chapter(d) for d in load_chapters()]
    if only:
        chs = [c for c in chs if c.n in only]
    log('chapters', len(chs))
    parts = [front(chs)]
    for c in chs:
        parts.append(c.build())
    log('chapters built')
    ans = ''.join(c.answers() for c in chs)
    parts.append('<section class="appendix" id="appendix-a"><div class="opener"><div class="band" aria-hidden="true"><span class="bandk">Appendix</span><span class="bandn">A</span></div>'
                 '<h1 data-run="Appendix A · Answers and Rationales" data-bm="Appendix A · Answers and Rationales">Answers and Rationales</h1>'
                 '<p class="lead">Answers and rationales for every case and practice question, grouped by chapter. Each answer links back to its question, and each question links here. Try the question first, then check your reasoning against the rationale.</p></div>'
                 '<section class="answersec"><div class="answers">%s</div></section></section>' % ans)
    doc = ('<!DOCTYPE html><html lang="en-CA"><head><meta charset="utf-8"><title>Medical-Surgical Nursing: A Canadian Open Text</title>'
           '<meta name="author" content="Andrew Lee"><meta name="description" content="Thirty-six chapters on safe, entry-level medical-surgical practice for Canadian RN and RPN students.">'
           '<meta name="keywords" content="medical-surgical nursing, Canada, RPN, RN, open textbook">'
           '<style>%s\n%s</style></head><body>%s</body></html>' % (font_css(), CSS, '\n'.join(parts)))
    if os.environ.get('SAVE_HTML'):
        open(os.environ['SAVE_HTML'], 'w', encoding='utf-8').write(doc)
    log('html ready (%d KB); laying out pages' % (len(doc) // 1024))
    from weasyprint import HTML
    out = os.environ.get('OUT_PDF', OUT)
    # pictures are resampled to 90 dpi at the size they print: Cloudflare will not publish a file over 25 MiB
    HTML(string=doc, base_url=ROOT).write_pdf(out, pdf_tags=True, custom_metadata=True, dpi=90, jpeg_quality=68, optimize_images=True)
    log('wrote %s (%.1f MB) in %.0f s' % (out, os.path.getsize(out) / 1e6, time.time() - t0))


if __name__ == '__main__':
    main()
