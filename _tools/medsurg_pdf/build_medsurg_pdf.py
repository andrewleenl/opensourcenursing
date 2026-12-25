"""Build the tagged (accessible) PDF of Medical-Surgical Nursing: A Canadian Open Text.

Reads the 36 chapter files (Ch01_... .html, the JSON in <script id="data">) and writes
Medical-Surgical_Nursing_A_Canadian_Open_Text.pdf in the Medical-Surgical_Nursing folder of the site.

The PDF is tagged (headings, paragraphs, lists, tables, figures with alt text, links),
has its language set to English (Canada), a document title, and bookmarks.

Run from the site folder (PowerShell):
    python _tools\\medsurg_pdf\\build_medsurg_pdf.py            the whole book for the website
    python _tools\\medsurg_pdf\\build_medsurg_pdf.py print      a copy for a print shop: pictures at up to 300 dpi, in _tools/medsurg_pdf/print/
    python _tools\\medsurg_pdf\\build_medsurg_pdf.py units      one PDF for each unit, in Medical-Surgical_Nursing/units/ (add I, II ... for only some)
    python _tools\\medsurg_pdf\\build_medsurg_pdf.py 4 9        only these chapters, for a quick look (set OUT_PDF)

The index uses the page numbers of the build before: build the whole book twice after an edit. The log says when another run is needed.

Needs: pip install weasyprint beautifulsoup4 pillow pikepdf
It takes about 3 minutes on a fast computer (up to 25 on a slow one) and several GB of memory. Pictures are shrunk into
_tools/medsurg_pdf/cache the first time (the cache is reused after that).
"""
import collections
import glob
import hashlib
import io
import json
import os
import pathlib
import re
import sys
import time

from bs4 import BeautifulSoup, NavigableString
from PIL import Image

sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import back_matter
import book_text
import chapter_record
import cover_art
import figure_wrap
import page_layout
import slim_pdf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
BOOK_DIR = os.path.join(ROOT, 'Medical-Surgical_Nursing')      # the chapters, the slide decks and the PDFs
OUT = os.path.join(BOOK_DIR, 'Medical-Surgical_Nursing_A_Canadian_Open_Text.pdf')
CACHE = os.path.join(HERE, 'cache')
FONTS = os.path.join(HERE, 'fonts')
SITE_FONTS = os.path.join(ROOT, 'assets', 'fonts')
LEADS = json.load(open(os.path.join(HERE, 'leads.json'), encoding='utf-8'))

PRINT = 'print' in sys.argv and os.path.basename(sys.argv[0]) == 'build_medsurg_pdf.py'
PRINT_OUT = os.path.join(HERE, 'print', 'Medical-Surgical_Nursing_print.pdf')
UNIT_DIR = os.path.join(BOOK_DIR, 'units')

BOOK = 'Medical-Surgical Nursing'
SUB = 'A Canadian Open Text'
AUTHOR = 'Andrew Lee'
CREDS = 'BEd, BN, MN, RN, CCN(C)'
EDITION = 'First Edition, October 2026'
UNITS = [   # the same units as the chapter list on the home page
    ('I', 'Foundations of Canadian Medical-Surgical Practice', range(1, 7)),
    ('II', 'Cross-Cutting Clinical Priorities in Adult Care', range(7, 12)),
    ('III', 'Respiratory Nursing Care', range(12, 16)),
    ('IV', 'Cardiovascular & Vascular Nursing Care', range(16, 20)),
    ('V', 'Hematologic, Immunologic & Endocrine Care', range(20, 24)),
    ('VI', 'Gastrointestinal, Hepatic, Biliary & Pancreatic Care', range(24, 27)),
    ('VII', 'Renal, Urologic & Reproductive Health Care', range(27, 30)),
    ('VIII', 'Neurologic & Cerebrovascular Nursing Care', range(30, 33)),
    ('IX', 'Musculoskeletal, Integumentary & Sensory Care', range(33, 37)),
]

BOX_TYPES = {
    'clinical-safety': 'Clinical Safety', 'clinical-judgment': 'Clinical Judgment',
    'medications': 'Medications', 'patient-education': 'Patient Education',
    'scope-in-practice': 'Scope in Practice', 'canadian-context': 'Canadian Context',
    'lifespan-considerations': 'Lifespan Considerations', 'going-deeper': 'Going Deeper',
    'rn-only': 'Advanced', 'practice-story': 'Practice Story',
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
    ('rn-only', 'Critical-care content, such as ventilator management and infusion titration. Optional for PN students. The label is about depth of study, not scope of practice.'),
    ('practice-story', 'A short account from practice that shows a principle at work.'),
]


WRAPS = collections.Counter()          # how many figures have text beside them
KEEP_WIDE = set()                      # shrunken copies of the pictures in wide_figures.json


def small_path(address):
    """The file behind an address made by uri()."""
    from urllib.parse import unquote, urlparse
    path = unquote(urlparse(address).path)
    return path[1:] if re.match(r'/[A-Za-z]:', path) else path


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def uri(path):
    """A file address that works on Windows as well as Linux and Mac."""
    return pathlib.Path(path).resolve().as_uri()


# ---------------------------------------------------------------- fonts
def ranges(path):
    from fontTools.ttLib import TTFont
    # no loose accents (U+0300 to U+036F): with them, "ā" is set as an a and a separate mark, and copies as "aā"
    cps = sorted(c for c in TTFont(path).getBestCmap() if not 0x300 <= c <= 0x36F)
    out, start, prev = [], cps[0], cps[0]
    for c in cps[1:]:
        if c != prev + 1:
            out.append((start, prev))
            start = c
        prev = c
    out.append((start, prev))
    return ', '.join('U+%X' % a if a == b else 'U+%X-%X' % (a, b) for a, b in out)


def has(path, letter):
    from fontTools.ttLib import TTFont
    return ord(letter) in TTFont(path).getBestCmap()


NOTO = {'latin': '', 'latin-ext': ' Ext', 'greek': ' Greek', 'math': ' Math'}


def font_css():
    """The website keeps each face in several files (Latin, Latin Extended, Greek, mathematics). WeasyPrint embeds fonts by family name,
    weight and style, so files that share a family overwrite one another: glyph 117 is "w" in one and "s" with a caron in the other.
    Every file therefore gets a family name of its own, and the font list in CSS names them all."""
    css = []
    for f in sorted(glob.glob(os.path.join(SITE_FONTS, 'atkinson-hyperlegible-next-*.woff2'))):
        m = re.search(r'next-(\d+)(-italic)?-', os.path.basename(f))
        css.append('@font-face{font-family:"Atkinson Hyperlegible Next%s";src:url("%s");font-weight:%s;font-style:%s;unicode-range:%s}'
                   % ('' if has(f, 'w') else ' Ext', uri(f), m.group(1), 'italic' if m.group(2) else 'normal', ranges(f)))
    for f in sorted(glob.glob(os.path.join(FONTS, 'noto-serif-*.woff2'))):
        m = re.search(r'noto-serif-([a-z-]+)-(\d+)-(normal|italic)\.woff2$', f)
        css.append('@font-face{font-family:"Noto Serif%s";src:url("%s");font-weight:%s;font-style:%s;unicode-range:%s}'
                   % (NOTO[m.group(1)], uri(f), m.group(2), m.group(3), ranges(f)))
    # Atkinson has no micro sign; this one is drawn to match it
    css.append('@font-face{font-family:"Micro Sign";src:url("%s");unicode-range:U+00B5,U+03BC}' % uri(os.path.join(FONTS, 'micro-sign-400.woff2')))
    return '\n'.join(css)


# ---------------------------------------------------------------- pictures
ECG = re.compile(r'\bECG\b.{0,30}\b(strip|print|tracing|paper|grid)|\b(12|twelve)-lead ECG|\brhythm strip', re.I)
SHARP = set()                          # ECG strips: they keep all their pixels, because the small squares must be readable


def small_image(src):
    """Shrink a figure to at most 960 x 540 px; photos become JPEG, flat art stays PNG.
    ECG strips keep all their pixels, and the print copy keeps enough for 300 dpi."""
    path = os.path.join(ROOT, src)
    larger = os.path.join(HERE, 'sharp', os.path.splitext(os.path.basename(src))[0] + '.png')
    if PRINT and os.path.exists(larger):      # ECG strips redrawn at 300 dpi from the original SVG files
        path = larger
    raw = open(path, 'rb').read()
    sharp = os.path.basename(src) in SHARP
    most = (2050, 2300) if PRINT and path == larger else (2025, 1125) if PRINT or sharp else (960, 540)
    key = hashlib.sha1(raw).hexdigest()[:16] + ('-sharp' if sharp else '-print' if PRINT else '')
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
    scale = min(1.0, most[0] / im.width, most[1] / im.height)
    if scale < 1:
        im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    colours = im.getcolors(4096)
    os.makedirs(CACHE, exist_ok=True)
    if colours is not None and len(colours) <= 256:
        c = os.path.join(CACHE, key + '.png')
        im.quantize(len(colours)).save(c)
    else:
        c = os.path.join(CACHE, key + '.jpg')
        im.save(c, quality=92 if PRINT else 74, optimize=True, progressive=False, **({'subsampling': 0} if PRINT else {}))
    return c


# ---------------------------------------------------------------- chapter data
def load_chapters():
    chs = []
    for f in sorted(glob.glob(os.path.join(BOOK_DIR, 'Ch[0-9][0-9]_*.html'))):
        t = open(f, encoding='utf-8').read()
        t = t.replace('src=\\"../assets/', 'src=\\"assets/')      # picture paths are read from the site folder (ROOT)
        d = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', t, re.S).group(1))
        d['file'] = os.path.basename(f)
        chs.append(d)
    return chs


# a place for questions in a case: <!--Q:q1,q2-->, [[Q:q1]], or an empty <div> with data-q, data-qs or data-qids
SLOT = re.compile(r'(?:<p>\s*)?(?:<!--\s*Q:[\w,\s]+-->|\[\[Q:[\w,\s]+\]\])(?:\s*</p>)?|<div\b[^>]*\bdata-(?:q|qs|qids)="[^"]*"[^>]*>\s*</div>')


def qid_list(v):
    if isinstance(v, str):
        return re.findall(r"q\d+", v)
    return list(v or [])


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def split_title(pg, body):
    """Many pages repeat their title as the first heading of the text. Print it once, using the longer wording."""
    title = pg['title'] if '<' in pg['title'] else esc(pg['title'])
    body = re.sub(r'^\s*<p class="kicker">\s*Chapter \d+[^<]*</p>', '', body)     # the running header already says it
    m = re.match(r'\s*((?:<(?:div|section|article)\b[^>]*>\s*)*)<h([1-6])\b([^>]*)>(.*?)</h\2>', body, re.S)
    if not m:
        return title, body
    bare = lambda s: norm(re.sub(r'&amp;|&|\band\b', ' ', re.sub(r'<[^>]+>', '', s)))
    num = re.match(r'\d+\.\d+\b', pg['title'])
    if bare(m.group(4)) != bare(title) and not (num and re.sub(r'<[^>]+>', '', m.group(4)).strip().startswith(num.group(0) + ' ')):
        return title, body
    i = re.search(r'\bid="([^"]+)"', m.group(3))
    anchor = '<span id="%s"></span>' % i.group(1) if i else ''
    return m.group(4).strip(), m.group(1) + anchor + body[m.end():]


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

    def choices(self, q):
        """The answer space, for each question format."""
        k = book_text.kind(q)
        letters = lambda opts: ''.join('<li><span class="ol">%s.</span> %s</li>' % (chr(65 + i), o) for i, o in enumerate(opts))
        if k == 'calc':
            return '<p class="blank">Answer: <span class="rule">&#160;</span> %s</p>' % q['unit']
        if k == 'order':
            return '<ol class="opts" type="A">%s</ol><p class="blank">Order: <span class="rule">&#160;</span></p>' % letters(q['opts'])
        if k == 'matrix':
            head = ''.join('<th scope="col">%s</th>' % c for c in q['cols'])
            rows = ''.join('<tr><th scope="row">%d. %s</th>%s</tr>' % (i, r, '<td><span class="tick">&#160;</span></td>' * len(q['cols'])) for i, r in enumerate(q['rows'], 1))
            return '<table class="qmatrix"><thead><tr><th scope="col">Row</th>%s</tr></thead><tbody>%s</tbody></table>' % (head, rows)
        if k == 'bowtie':
            return '<div class="bow">%s</div>' % ''.join('<div><p class="bowh">%s (choose %s)</p><ol class="opts" type="A">%s</ol></div>'
                                                         % (g['label'], 'two' if len(g['key']) > 1 else 'one', letters(g['opts'])) for g in q['groups'])
        return '<ol class="opts" type="A">%s</ol>' % letters(q['opts'])

    def question(self, qid):
        q = self.q[qid]
        self.placed.append(qid)
        names = {k: a for a, k, _ in book_text.FORMATS}
        return ('<div class="qcard" id="%sq-%s"><p class="qhead"><span class="qno">Question %s</span>'
                '<span class="qmeta">%s · %s · %s</span></p><div class="stem">%s</div>'
                '%s<p class="qans"><a href="#%sa-%s">Answer and rationale, page '
                '<span class="pg" data-t="#%sa-%s"></span></a></p></div>'
                % (self.p, qid, self.qnum(q), q['tag'], q['level'], names[book_text.kind(q)], self.fix_inline(q['stem']), self.choices(q),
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
            if kind == 'going-deeper' and re.match(r'\s*Advanced\b', box.get_text()):
                kind = 'rn-only'       # the title says it is optional for PN students, so the label must too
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
                        inner = re.sub(r'^Advanced\s*·\s*optional for PN students\s*(?:[·—:–-]\s*)?', '', inner, flags=re.I)
                        inner = re.sub(r'^optional for PN students\s*(?:[·—:–-]\s*)?', '', inner, flags=re.I)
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
                sub = {'going-deeper': ' · RN required, PN optional', 'rn-only': ' · optional for PN students'}.get(kind, '')
                lab.string = label + sub
                box.insert(0, lab)
        for box in soup.find_all('aside'):
            if len(box.get_text()) > 1100:          # about a third of a page or more: may continue on the next page
                box['class'] = (box.get('class') or []) + ['long']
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
            if ECG.search(img.get('alt', '')[:160]):
                SHARP.add(os.path.basename(img['src']))
            name, small = os.path.basename(img['src']), small_image(img['src'])
            if name in figure_wrap.WIDE:
                KEEP_WIDE.add(os.path.basename(small))
            img['src'] = uri(small)
            fig = img.find_parent('figure')
            if fig is not None and fig.parent is soup and len(fig.find_all('img')) == 1:
                WRAPS[figure_wrap.place(fig, Image.open(small).size, name not in figure_wrap.WIDE)] += 1
            for k in ('loading', 'decoding', 'width', 'height'):
                if img.has_attr(k):
                    del img[k]
        self.set_figures(soup)
        figure_wrap.lower_headings(soup)
        for el in soup.find_all(True):
            for k in list(el.attrs):
                if k.startswith('data-') and k not in ('data-qids', 'data-q') or k in ('onclick', 'tabindex', 'aria-expanded', 'aria-controls', 'role'):
                    del el[k]
        return soup

    def set_figures(self, soup):
        """Figures that have no text beside them: beside a box, or with the caption beside the picture."""
        name = {}
        def shape(fig):
            w, h = Image.open(small_path(fig.find('img')['src'])).size
            return w / h
        WRAPS.update(page_layout.figures(soup, shape, lambda fig: os.path.basename(fig.find('img')['src']) not in KEEP_WIDE))
        WRAPS['flow'] += page_layout.beside(soup, shape)

    # --- page bodies
    index = None                       # main() sets this to a back_matter.Index for the whole book

    def text_page(self, pg, html):
        soup = self.clean(html)
        if self.index and re.match(r's\d|introduction', pg['id']):
            self.index.mark(soup, self.p + pg['id'], pg['title'])
        return str(soup)

    def mark_slots(self, body, qids):
        """The chapters mark the places of their case questions in several ways. Turn each one into <div class="qslot" data-qids="q1,q2"></div>."""
        slot = lambda ids: '<div class="qslot" data-qids="%s"></div>' % ','.join(ids)
        body = SLOT.sub(lambda m: slot(qid_list(m.group(0))), body)
        parts = body.split('<!--stage-->')
        if len(parts) > 1:                      # Ch 32: the questions name the part of the story they follow, counted from 0
            body = ''.join(part + slot([i for i in qids if (self.q[i].get('stage') or 0) == n]) for n, part in enumerate(parts))
        return body

    def case_page(self, pg, body):
        qids = qid_list(pg['qids'])
        soup = self.clean(self.mark_slots(body, qids))
        for s in soup.find_all('section', attrs={'data-qids': True}):      # Ch 15 and 27: the questions of a stage follow its text
            s.append(soup.new_tag('div', attrs={'class': 'qslot', 'data-qids': s['data-qids']}))
            del s['data-qids']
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

    def questions_page(self, pg, html):
        h = ''
        if pg.get('intro'):
            h += str(self.clean(pg['intro']))
        if html.strip():
            h += str(self.clean(html))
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
               '<div class="opener"><p class="opnum"><span>Chapter</span> %d</p>' % self.n,
               '<h1 data-run="%s" data-bm="Chapter %d · %s">%s</h1>' % (esc(run), self.n, esc(self.title), esc(self.title)),
               '<p class="lead">%s</p>' % lead,
               '<nav class="inthis" aria-label="In this chapter"><p class="ithead">In this chapter</p><ol>%s</ol></nav></div>' % toc]
        for pg in pages:
            if os.environ.get('OPENERS_ONLY'):
                break
            k = pg['kind']
            html = pg.get('html') or ''
            if k == 'case' and not SLOT.search(html):      # with slots, the html is the whole case (Ch 3); without, it is at most a line of introduction
                html += pg.get('case') or ''
            title, html = split_title(pg, html)
            if k == 'text':
                body = self.text_page(pg, html)
            elif k == 'case':
                body = self.case_page(pg, html)
            elif k == 'questions':
                body = self.questions_page(pg, html)
            elif k == 'terms':
                body = self.terms_page()
            else:
                continue
            cls = {'text': 'pg-text', 'case': 'pg-case', 'questions': 'pg-q', 'terms': 'pg-terms'}[k]
            if pg['id'] == 'references':
                cls += ' pg-refs'
            body = page_layout.references(body) if pg['id'] == 'references' else page_layout.questions(body)
            out.append('<section class="%s" id="%s%s"><h2>%s</h2>%s</section>' % (cls, self.p, pg['id'], title, body))
        out.append('</section>')
        missing = [i for i in self.q if i not in self.placed]
        if missing and not os.environ.get('OPENERS_ONLY'):
            log('  chapter %d: %d questions not placed on any page: %s' % (self.n, len(missing), missing[:8]))
        return '\n'.join(out)

    def answers(self):
        h = ['<section class="anschap"><h2>Chapter %d: %s</h2>' % (self.n, esc(self.title))]
        order = sorted(self.q.values(), key=lambda q: q['n'])
        for q in order:
            letters = q.get('answer') or ', '.join(x.upper() for x in q['ans'])
            rat = self.clean(q['rat'], base=4)
            h.append('<div class="ans" id="%sa-%s"><p class="ahead"><a href="#%sq-%s">%s</a> <span class="akey">Answer: %s</span></p>%s</div>'
                     % (self.p, q['id'], self.p, q['id'], self.qnum(q), letters, rat))
        h.append('</section>')
        return '\n'.join(h)


# ---------------------------------------------------------------- front matter
ABOUT = [('preface', 'Preface'), ('made', 'How This Book Was Made and Reviewed'), ('lens', 'Using This Book Outside Ontario'), ('how-to-use', 'How to Use This Book'), ('exams', 'The Entry-to-Practice Exams')]
BACK = [('A', 'Answers and Rationales', 'appendix-a'), ('B', 'Competency Map', 'appendix-b'), ('C', 'Glossary', 'appendix-c'), ('D', 'Abbreviations', 'appendix-d'), ('', 'Index', 'index')]


def back(chs, index):
    num = lambda t: '<span class="pg" data-t="#%s"></span>' % t
    def appendix(letter, name, lead, body):
        t = 'Appendix %s · %s' % (letter, name)
        return ('<section class="appendix" id="appendix-%s"><div class="opener"><p class="opnum"><span>Appendix</span> %s</p><h1 data-run="%s" data-bm="%s">%s</h1><p class="lead">%s</p></div><section class="backsec" data-sec="%s">%s</section></section>'
                % (letter.lower(), letter, t, t, name, lead, t, body))
    out = [appendix('B', 'Competency Map', 'The entry-to-practice competencies that each learning outcome serves.',
                    book_text.competencies([c.d for c in chs], lambda d, name: '<a href="#c%d-start">%s</a>' % (int(d['meta']['chapter']), name)))]
    terms = ''
    for t, meanings in back_matter.glossary(chs):
        terms += '<dt>%s</dt>' % t + ''.join('<dd>%s <span class="sn">(Chapter%s %s)</span></dd>' % (d, 's' if len(c) > 1 else '', ', '.join(str(x.n) for x in c)) for d, c in meanings)
    out.append(appendix('C', 'Glossary', 'The key terms of every chapter in one list, with the chapters that define them.', '<dl class="terms gloss">%s</dl>' % terms))
    out.append(appendix('D', 'Abbreviations', 'The short forms that this book uses. In orders and charting, use only the ones that your agency allows.',
                        '<dl class="abbr">%s</dl>' % ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (a, esc(b)) for a, b in back_matter.abbreviations())))
    if index:
        h, letter = '', ''
        for entry, places in index.entries():
            a = back_matter.az(entry)[0].upper()
            a = '0–9' if a.isdigit() else a
            if a != letter:
                h += '<p class="ixl">%s</p>' % a
                letter = a
            h += '<p class="ix">%s, %s</p>' % (esc(entry), ', '.join('<a href="#%s">%s</a>' % (i, num(i)) for i in places))
        out.append('<section class="appendix" id="index"><div class="opener"><h1 data-run="Index" data-bm="Index">Index</h1><p class="lead">Key terms and medications, with the pages that say the most about each one.</p></div><section class="backsec" data-sec="Index"><div class="index">%s</div></section></section>' % h)
    return ''.join(out)


def front(chs, whole=True, part=''):
    rows = ''
    for num, name, has in UNITS:
        inside = [c for c in chs if c.n in has]
        if inside:
            rows += '<li class="tu"><p><a href="#unit-%s">Unit %s: %s</a></p><ol>%s</ol></li>' % (num, num, esc(name), ''.join(
                '<li><a href="#c%d-start"><span class="cn">%d</span><span class="t">%s</span><span class="pg" data-t="#c%d-start"></span></a></li>'
                % (c.n, c.n, esc(c.title), c.n) for c in inside))
    line = lambda to, no, name, cls: '<li><a href="#%s"><span class="cn">%s</span><span class="t">%s</span><span class="%s" data-t="#%s"></span></a></li>' % (to, no, name, cls, to)
    rows = '<li class="tu"><p>About this book</p><ol>%s</ol></li>' % ''.join(line(to, '', name, 'pg pgr') for to, name in ABOUT) + rows
    rows += '<li class="tu"><p>Back of the book</p><ol>%s</ol></li>' % ''.join(line(to, no, name, 'pg') for no, name, to in BACK if to != 'index' or whole)
    blurb = None if whole else ['%s: %s' % (part.strip(' ·'), next(n for _, n, h in UNITS if chs[0].n in h).replace('&', 'and')), 'Chapters %d to %d of the full book' % (chs[0].n, chs[-1].n)]
    cover = cover_art.cover(BOOK, SUB, blurb or ['Thirty-six chapters on safe, entry-level medical-surgical practice', 'for Canadian RN and RPN students, with unfolding cases,', 'practice questions and rationales'],
                            AUTHOR, CREDS, EDITION)
    legend = ''.join('<div class="box bx-%s"><p class="bx-label">%s</p><p>%s</p></div>' % (k, BOX_TYPES[k], t) for k, t in BOX_LEGEND)
    return f'''
<section class="cover" data-bm="Cover">{cover}</section>
<section class="titlepage" data-bm="Title page">
 <h1 class="tt">{BOOK}</h1><p class="ts">{SUB}{part}</p>
 <p class="ta">{AUTHOR}, {CREDS}</p>
 <p class="tp"><strong>Open Source Nursing</strong><br>opensourcenursing.ca<br>{EDITION}</p>
</section>
<section class="copyright" data-bm="Copyright">
 <p><strong>Medical-Surgical Nursing: A Canadian Open Text</strong><br>{EDITION}<br>Author: {AUTHOR}, {CREDS}<br>Publisher: Open Source Nursing, opensourcenursing.ca</p>
 <h2>Licence</h2>
 <p>The text of this book is licensed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International licence (CC BY-NC-SA 4.0). You may share and adapt it for non-commercial purposes, provided that you give appropriate credit and distribute any adaptations under the same licence.</p>
 <p>The figures are third-party works that carry their own open licences (public domain, CC0, CC BY or CC BY-SA). Each licence and its source are given in the figure caption. Figures are not covered by the book's licence; reuse each one under the terms of its own licence.</p>
 <h2>Original authorship</h2>
 <p>The text, tables, cases and questions were written for this book. The author has reviewed all of the clinical content. See "How This Book Was Made and Reviewed".</p>
 <h2>Accessibility</h2>
 <p>The online edition is designed to meet the Accessibility for Ontarians with Disabilities Act (AODA) and the Web Content Accessibility Guidelines (WCAG) 2.1 Level AA, with descriptive alternative text for every figure. This print edition is generated from the same source. It is a tagged PDF: headings, lists, tables, links and figure descriptions can be read by screen readers, and the bookmarks follow the chapters and sections.</p>
 <h2>How to cite this book</h2>
 <p>{chapter_record.cite_book("med")}</p>
 <h2>Contact and errata</h2>
 <p>Corrections, suggestions and accessibility feedback are welcome: andrew@opensourcenursing.ca. Corrections are listed at opensourcenursing.ca/errata.</p>
 <h2>Disclaimer</h2>
 <p>This book is an educational resource. Clinical practice must follow current guidelines, agency policies, prescriber orders and the scope of practice set by your regulatory body. Medication doses and hold parameters are examples only.</p>
</section>
<section class="contents" id="contents" data-bm="Contents">
 <h1 class="fh">Contents</h1>
 <ol class="toc">{rows}</ol>
</section>
<section class="howto" id="preface" data-bm="Preface">
 <h1 class="fh">Preface</h1>{book_text.PREFACE}
 <h1 class="fh next" id="made">How This Book Was Made and Reviewed</h1>{book_text.MADE}
 <h1 class="fh next" id="lens">Using This Book Outside Ontario</h1>{book_text.LENS}
</section>
<section class="howto" id="how-to-use" data-bm="How to Use This Book">
 <h1 class="fh">How to Use This Book</h1>
 <p>Each chapter opens with its learning outcomes and a review of normal structure and function, then works through the conditions you are most likely to meet in Canadian acute care. Sections are numbered by chapter (19.1, 19.2 and so on), and figures and tables are numbered in the same way. Every chapter closes with a summary, key terms, two unfolding cases, two sets of practice questions and a reference list. Answers and rationales for every question are in Appendix A. Appendices B to D hold the competency map, a glossary of all the key terms, and the abbreviations{", and an index follows" if whole else ""}.</p>
 <p><strong>Scope.</strong> This book covers adult medical-surgical nursing in Canadian acute care. Maternal-newborn, pediatric and mental health nursing are outside its scope and are taught in their own courses and texts. Where a chapter touches them, such as hypertension in pregnancy, substance use or delirium, it does so only as they affect the care of adults in acute care.</p>
 <p>Coloured boxes mark material with a particular purpose:</p>
 {legend}
</section>
<section class="howto" id="exams" data-bm="The Entry-to-Practice Exams">
 <h1 class="fh">The Entry-to-Practice Exams</h1>{book_text.exams([c.d for c in chs])}
 <h1 class="fh next">Drug Names and Units</h1>{book_text.TAGS_NOTE}{book_text.UNITS_NOTE}
</section>
'''


def unit_page(num, name, chs):
    return ('<section class="unit" id="unit-%s"><p class="uk">Unit %s</p><h1 data-bm="Unit %s · %s">%s</h1><ol>%s</ol></section>'
            % (num, num, num, esc(name), esc(name), ''.join('<li><a href="#c%d-start"><span class="un">%d</span><span class="ut">%s</span></a></li>' % (c.n, c.n, esc(c.title)) for c in chs)))


CSS = r'''
/* The same look as Survival Math (Survival_Math/_source/pdf.py). Callout colours are the ones used online (_tools/book_look.css). */
@page { size: letter; margin: 61pt 63pt 56pt 63pt }
@page body:left { @top-left { content: string(run); font: 600 7.5pt "Atkinson Hyperlegible Next", "Atkinson Hyperlegible Next Ext"; color: #55616f; letter-spacing: .06em; text-transform: uppercase; white-space: nowrap; vertical-align: bottom; padding-bottom: 14pt }
  @bottom-left { content: counter(page); font: 700 9pt "Atkinson Hyperlegible Next", "Atkinson Hyperlegible Next Ext"; color: #1e3a5f; vertical-align: top; padding-top: 14pt } }
@page body:right { @top-right { content: string(sec); font: 600 7.5pt "Atkinson Hyperlegible Next", "Atkinson Hyperlegible Next Ext"; color: #55616f; letter-spacing: .06em; text-transform: uppercase; white-space: nowrap; vertical-align: bottom; padding-bottom: 14pt }
  @bottom-right { content: counter(page); font: 700 9pt "Atkinson Hyperlegible Next", "Atkinson Hyperlegible Next Ext"; color: #1e3a5f; vertical-align: top; padding-top: 14pt } }
@page front { @bottom-center { content: counter(page, lower-roman); font: 700 9pt "Atkinson Hyperlegible Next", "Atkinson Hyperlegible Next Ext"; color: #1e3a5f; vertical-align: top; padding-top: 14pt } }
@page cover { margin: 0; background: #1e3a5f }
@page unit { margin: 0 }   /* main() adds the heart rhythm as the background */
@page titlep { margin: 61pt 63pt }
@page opener { @bottom-center { content: counter(page); font: 700 9pt "Atkinson Hyperlegible Next", "Atkinson Hyperlegible Next Ext"; color: #1e3a5f; vertical-align: top; padding-top: 14pt } }
html { font-family: "Atkinson Hyperlegible Next", "Atkinson Hyperlegible Next Ext", "Micro Sign", "Segoe UI", "Segoe UI Symbol", "DejaVu Sans", "Noto Serif", "Noto Serif Ext", "Noto Serif Greek", "Noto Serif Math", sans-serif; font-size: 10pt; line-height: 1.46; color: #1d2733 }
body { margin: 0 }
h1, h2, h3, h4, h5, h6 { color: #1e3a5f; font-weight: 700; line-height: 1.24; break-after: avoid }
a { color: inherit; text-decoration: none }
p { margin: 0 0 6.5pt; orphans: 3; widows: 3 }
ul, ol { margin: 0 0 7pt; padding-left: 17pt }
li { margin-bottom: 2.5pt }
sub, sup { font-size: 72%; line-height: 0 }

/* cover, title page, front matter */
.cover { page: cover; height: 11in; bookmark-label: "Cover"; bookmark-level: 1 }
.cover svg { display: block; width: 8.5in; height: 11in }
.titlepage { page: titlep; break-before: page; padding-top: 1.35in; position: relative; height: 560pt; bookmark-label: "Title page"; bookmark-level: 1 }
.titlepage .tt { font-size: 44pt; letter-spacing: -.01em; line-height: 1.06; margin: 0; bookmark-level: none }
.titlepage .ts { font-size: 18pt; color: #55616f; margin: 9pt 0 26pt }
.titlepage .ts::after { content: ""; display: block; width: .9in; height: 3.5pt; background: #b3261e; margin-top: 24pt }
.titlepage .ta { font-size: 13.5pt; font-weight: 700 }
.titlepage .tp { position: absolute; top: 585pt; color: #55616f; line-height: 1.5 }
.titlepage .tp strong { color: #1e3a5f }
.copyright, .contents, .howto { page: front; break-before: page }
.copyright { font-size: 8.8pt; bookmark-label: "Copyright"; bookmark-level: 1 }
.copyright h2 { font-size: 9.5pt; text-transform: uppercase; letter-spacing: .06em; margin: 13pt 0 3pt; bookmark-level: none }
.fh { font-size: 26pt; border-bottom: 1.6pt solid #1e3a5f; padding-bottom: 10pt; margin: 0 0 14pt }
.contents h1, .howto h1 { bookmark-level: 1 }
.toc, .toc ol { list-style: none; padding: 0; margin: 0 }
.toc li { margin: 0 }
.toc .tu { border-top: .8pt solid #c9d3df; padding: 4pt 0 6pt; break-inside: avoid }
.toc .tu:first-child { border-top: 0; padding-top: 0 }
.toc .tu p { font-size: 11pt; font-weight: 700; color: #1e3a5f; margin: 0 0 1pt }
.toc li li { font-size: 10.2pt }
.toc li a { display: flex; padding: 1.1pt 0 }
.toc .tu p a { display: inline; padding: 0 }
.toc .cn { color: #b3261e; font-weight: 700; width: 25pt; flex: none }
.toc .t, .inthis .t { flex: 1 }
.toc .t::after { content: leader(". "); color: #8a99ab }
.toc .pg, .inthis .pg { color: #1e3a5f; font-weight: 700 }
.pg::after { content: target-counter(attr(data-t), page) }
.howto { font-size: 9.4pt; line-height: 1.4 } .howto .fh { margin-bottom: 11pt; padding-bottom: 8pt }
.howto .box { font-size: 9pt; padding-top: 4.5pt; padding-bottom: 4.5pt; margin: 5.5pt 0 }
.howto .box p:last-child { margin: 0 }

/* unit pages */
.unit { page: unit; break-before: page; height: 11in; padding: 1.35in .875in 0; box-sizing: border-box; position: relative; color: #fff; overflow: hidden }
.uk { font-size: 15pt; font-weight: 700; color: #f2b8b2; margin: 0 0 8pt }
.unit h1 { font-size: 34pt; line-height: 1.1; color: #fff; margin: 0; letter-spacing: -.01em; hyphens: none; bookmark-level: 1; bookmark-label: attr(data-bm) }
.unit h1::after { content: ""; display: block; width: .9in; height: 3.5pt; background: #d0342b; margin: 22pt 0 20pt }
.unit ol { list-style: none; margin: 0; padding: 0 }
.unit li { margin: 0; border-bottom: .7pt solid #4a6585 }
.unit li a { display: flex; padding: 8.5pt 0; font-size: 14pt; line-height: 1.3; color: #fff }
.unit .un { flex: none; width: 36pt; font-weight: 700; color: #f2b8b2 }
.unit .ut { flex: 1 }

/* chapter openers */
.chapter { page: body }
.opener { page: opener; break-before: page }
.opnum { font-size: 50pt; font-weight: 700; line-height: 1; color: #b3261e; margin: 0 0 8pt; break-after: avoid }
.opnum span { font-size: 14pt; letter-spacing: .02em }
.opener h1 { font-size: 28pt; line-height: 1.16; margin: 0 0 16pt; padding-bottom: 13pt; border-bottom: 1.6pt solid #1e3a5f; string-set: run attr(data-run); bookmark-label: attr(data-bm); bookmark-level: 2 }
.lead { font-size: 12pt; line-height: 1.45; color: #1e3a5f; margin: 0 0 18pt }
.inthis { border-top: 0 }
.ithead { font-size: 11.6pt; font-weight: 700; color: #1e3a5f; margin: 0 0 4pt }
.inthis ol { list-style: none; padding: 0; margin: 0; border-top: .8pt solid #c9d3df }
.inthis li { font-size: 10pt; margin: 0; border-bottom: .6pt solid #dde4ec }
.inthis a { display: flex; padding: 3.2pt 0 }
.tight .inthis li { font-size: 9.4pt }
.tight .inthis a { padding: 2.2pt 0 }
.tight .lead { font-size: 11pt }

/* chapter pages */
.pg-terms, .pg-case, .pg-q, .pg-refs, .answersec { break-before: page }
.chapter > section { margin-top: 24pt }
.opener + section { margin-top: 0 }
.chapter > section > h2 { font-size: 17pt; border-bottom: 1.2pt solid #1e3a5f; padding-bottom: 6pt; margin: 0 0 11pt; string-set: sec content(text); bookmark-level: 3 }
h3 { font-size: 13pt; margin: 16pt 0 5pt; bookmark-level: none }
h4 { font-size: 11pt; margin: 12pt 0 4pt; bookmark-level: none }
h5, h6 { font-size: 10pt; margin: 9pt 0 3pt; bookmark-level: none }
.case-intro, .case-lede { color: #55616f }

/* smaller parts that only some chapters use */
.stagehead { font-size: 13pt; font-weight: 700; color: #1e3a5f; margin: 16pt 0 5pt; break-after: avoid }
.box .box-sub { font-size: 11pt; font-weight: 700; color: #1e3a5f; margin: 0 0 4pt; break-after: avoid }
.note, .small, .tnote, .tbl-note, .fig-note { font-size: 8.8pt; color: #55616f }
.formula { font-weight: 700; text-align: center; color: #1e3a5f; border: solid #c9d3df; border-width: .8pt 0; padding: 7pt 10pt; margin: 9pt 0 11pt; break-inside: avoid }
div.sbar, dl.sbar, p.sbar, ul.sbar { border-left: 2pt solid #8a99ab; padding: 2pt 0 2pt 11pt; margin: 8pt 0 10pt }
ul.sbar { list-style: none }
.sbar-title, .sbar dt { font-weight: 700; color: #1e3a5f; break-after: avoid }
.sbar dd { margin: 0 0 4pt }
.content-note { border-left: 4pt solid #a3231c; padding: 2pt 0 2pt 11pt }
.credits, .fig-credits { font-size: 8.4pt; line-height: 1.38 }

/* numbered steps and takeaways */
ol.steps, ol.takeaways { list-style: none; padding: 0; counter-reset: st; margin: 8pt 0 12pt }
ol.steps > li, ol.takeaways > li { counter-increment: st; position: relative; padding: 0 0 0 26pt; margin: 0 0 6pt; break-inside: avoid }
ol.steps > li::before, ol.takeaways > li::before { content: counter(st); position: absolute; left: 0; top: 0; width: 17pt; height: 17pt; border-radius: 9pt; background: #1e3a5f; color: #fff; font-weight: 700; font-size: 9pt; text-align: center; line-height: 17pt }

/* boxes */
.box { margin: 12pt 0; padding: 9pt 12pt 9pt 14pt; border-left: 4pt solid #1f6173; background: #f2f6f7; border-radius: 0 3pt 3pt 0; font-size: 9.6pt; break-inside: avoid-page }
.box.long { break-inside: auto; box-decoration-break: clone }
.box .bx-label { font-size: 7.5pt; font-weight: 700; letter-spacing: .09em; text-transform: uppercase; color: #1f6173; margin: 0 0 2pt; break-after: avoid }
.box .bx-title { font-size: 11pt; font-weight: 700; color: #1e3a5f; margin: 0 0 4pt; line-height: 1.25; break-after: avoid }
.box h3, .box h4, .box h5, .box h6 { font-size: 10pt; margin: 7pt 0 3pt }
.box > :last-child { margin-bottom: 0 }
.bx-clinical-safety { background: #faf5f1; border-color: #a34a06 } .bx-clinical-safety .bx-label { color: #a34a06 }
.bx-clinical-judgment { background: #f3f6f8; border-color: #2b547e } .bx-clinical-judgment .bx-label { color: #2b547e }
.bx-patient-education { background: #f2f7f4; border-color: #2a663b } .bx-patient-education .bx-label { color: #2a663b }
.bx-scope-in-practice { background: #f2f5f8; border-color: #1f3a5f } .bx-scope-in-practice .bx-label { color: #1f3a5f }
.bx-canadian-context { background: #fbf3f2; border-color: #a3231c } .bx-canadian-context .bx-label { color: #a3231c }
.bx-lifespan-considerations { background: #f9f5f2; border-color: #7d4f2a } .bx-lifespan-considerations .bx-label { color: #7d4f2a }
.bx-going-deeper, .bx-rn-only { background: #f6f5f9; border-color: #5a4b81 } .bx-going-deeper .bx-label, .bx-rn-only .bx-label { color: #5a4b81 }
.bx-practice-story { background: #f5f6f7; border-color: #4a5568 } .bx-practice-story .bx-label { color: #4a5568 }

/* tables */
.tbl { margin: 11pt 0 13pt }
table { width: 100%; border-collapse: collapse; font-size: 8.6pt; line-height: 1.34; border-bottom: 1.2pt solid #1e3a5f }
caption { break-after: avoid; caption-side: top; text-align: left; font-size: 9.4pt; font-weight: 700; color: #1e3a5f; padding-bottom: 5pt; line-height: 1.3 }
th, td { text-align: left; vertical-align: top; padding: 4pt 5.5pt; border-bottom: .6pt solid #c9d3df }
thead th { background: #e6ecf3; color: #1e3a5f; font-weight: 700; vertical-align: bottom; border-top: 1.2pt solid #1e3a5f; border-bottom: 1.2pt solid #1e3a5f }
tbody th { font-weight: 700; color: #1e3a5f }
thead { display: table-header-group }
tr { break-inside: avoid }

/* figures */
figure { margin: 12pt 0 13pt; break-inside: avoid; text-align: center }
figure img { max-width: 100%; max-height: 270pt; box-sizing: border-box; border: .6pt solid #c9d3df; border-radius: 3pt }
figcaption { text-align: left; font-size: 9pt; line-height: 1.38; margin-top: 5pt }
figcaption > strong:first-child, figcaption > b:first-child { color: #1e3a5f }
figcaption .credit, .credit { display: block; color: #55616f; font-size: 7.4pt; margin-top: 2pt }
figure.wrap { float: right; clear: both; margin: 3pt 0 9pt 16pt; }
.wrap img { max-height: none }
.wrap figcaption { margin-top: 4pt }
.below, .tbl, .box, .qcard, .fig-row, figure, .chapter > section, .chapter > section > h2, .formula, .sbar { clear: both }
.fig-row { display: flex; gap: 10pt } .fig-row figure { flex: 1 }

/* questions */
.qcard { border: .8pt solid #c9d3df; border-top: 2.4pt solid #1e3a5f; border-radius: 0 0 3pt 3pt; padding: 8pt 12pt 6pt; margin: 11pt 0 12pt; font-size: 9.8pt; break-inside: avoid }
.qhead { display: flex; justify-content: space-between; font-size: 8pt; margin: 0 0 5pt }
.qno { color: #1e3a5f; font-weight: 700 }
.qmeta { color: #55616f }
.stem { margin-bottom: 5pt } .stem > :last-child { margin-bottom: 0 }
.opts { list-style: none; padding: 0; margin: 0 0 4pt }
.opts li { padding-left: 17pt; text-indent: -17pt; margin-bottom: 3pt }
.ol { color: #1e3a5f; font-weight: 700; display: inline-block; width: 17pt; text-indent: 0 }
.qans { text-align: right; font-size: 7.6pt; color: #55616f; margin: 0 }

/* key terms, references */
.terms { columns: 2; column-gap: 24pt; margin: 0 }
.terms dt { font-size: 9.8pt; font-weight: 700; color: #1e3a5f; break-after: avoid; margin-top: 7pt }
.terms dd { margin: 1pt 0 0; font-size: 9.2pt; line-height: 1.38; break-before: avoid }
.pg-refs .refs p, .refs p { font-size: 8.6pt; line-height: 1.38; padding-left: 16pt; text-indent: -16pt; margin-bottom: 4.5pt; overflow-wrap: anywhere }

/* appendix */
.appendix { page: body }
.appendix .opener h1 { bookmark-level: 1 }
.answers { font-size: 8.6pt; line-height: 1.4 }
.anschap { columns: 2; column-gap: 22pt }
.anschap h2 { column-span: all; font-size: 14pt; border-bottom: 1.2pt solid #1e3a5f; padding-bottom: 4pt; margin: 18pt 0 10pt; string-set: sec "Appendix A · Answers and Rationales"; bookmark-level: 2 }
.anschap:first-child h2 { margin-top: 0 }
.ans { margin-bottom: 7pt }
.ans p { margin: 0 0 3.5pt }
.ahead { font-weight: 700; color: #1e3a5f; break-after: avoid; margin: 0 0 2pt !important }
.akey { color: #2e6b47; margin-left: 4pt }
.ans a { color: inherit }
.pg.pgr::after { content: target-counter(attr(data-t), page, lower-roman) }
.howto .next { break-before: auto; margin-top: 20pt; font-size: 19pt }
.howto .tbl { font-size: 9pt }
.howto a, .backsec p > a { color: #a1221b; text-decoration: underline }
.backsec { break-before: page; string-set: sec attr(data-sec) }
.backsec h3 { bookmark-level: none; font-size: 12pt }
.cmap { font-size: 8.2pt } .cmap td:first-child { font-weight: 700; color: #1e3a5f; width: 26pt } .cmap td:nth-child(3), .cmap td:nth-child(4) { width: 112pt }
.gloss { columns: 3; column-gap: 16pt } .gloss dt { font-size: 8.4pt; margin-top: 5pt } .gloss dd { font-size: 7.9pt; line-height: 1.34 }
.sn { color: #55616f; font-size: 90% }
.abbr { columns: 2; column-gap: 22pt; margin: 0 } .abbr div { display: flex; font-size: 8.8pt; margin-bottom: 3pt; break-inside: avoid } .abbr dt { flex: none; width: 58pt; font-weight: 700; color: #1e3a5f } .abbr dd { margin: 0; flex: 1 }
.index { columns: 3; column-gap: 16pt; font-size: 8pt; line-height: 1.36 } .ix { margin: 0 0 1.4pt; padding-left: 10pt; text-indent: -10pt; orphans: 1; widows: 1 } .ixl { font-size: 12pt; font-weight: 700; color: #b3261e; margin: 9pt 0 2pt; break-after: avoid }
.blank { margin: 6pt 0 8pt; font-weight: 700; color: #1e3a5f } .rule { display: inline-block; width: 110pt; border-bottom: .9pt solid #55616f }
.qmatrix { margin: 4pt 0 6pt } .qmatrix td, .qmatrix thead th:not(:first-child) { text-align: center } .qmatrix tbody th { font-weight: 400; color: inherit }
.tick { display: inline-block; width: 8pt; height: 8pt; border: .9pt solid #55616f; border-radius: 5pt }
.bow { display: flex; gap: 10pt; margin-bottom: 5pt } .bow > div { flex: 1; border-top: 1.2pt solid #1e3a5f; padding-top: 4pt; font-size: 9pt } .bowh { font-weight: 700; color: #1e3a5f; margin: 0 0 3pt }
'''


def document(chs, whole=True, part='', index=None):
    parts = [None]
    for num, name, has in UNITS:
        inside = [c for c in chs if c.n in has]
        if inside:
            parts.append(unit_page(num, name, inside))
        parts += [c.build() for c in inside]
    parts[0] = front(chs, whole, part)
    ans = ''.join(c.answers() for c in chs)
    parts.append('<section class="appendix" id="appendix-a"><div class="opener"><p class="opnum"><span>Appendix</span> A</p>'
                 '<h1 data-run="Appendix A · Answers and Rationales" data-bm="Appendix A · Answers and Rationales">Answers and Rationales</h1>'
                 '<p class="lead">Answers and rationales for every case and practice question, grouped by chapter. Each answer links back to its question, and each question links here. Try the question first, then check your reasoning against the rationale.</p></div>'
                 '<section class="answersec"><div class="answers">%s</div></section></section>' % ans)
    parts.append(back(chs, index))
    return ('<!DOCTYPE html><html lang="en-CA"><head><meta charset="utf-8"><title>Medical-Surgical Nursing: A Canadian Open Text%s</title>'
           '<meta name="author" content="Andrew Lee"><meta name="description" content="Safe, entry-level medical-surgical practice for Canadian RN and RPN students.">'
           '<meta name="keywords" content="medical-surgical nursing, Canada, RPN, RN, open textbook">'
           '<style>%s\n%s\n@page unit { background: #1e3a5f url(%s) no-repeat 0 608.8pt / 612pt 140pt }</style></head><body>%s</body></html>' % (part, font_css(), CSS + page_layout.CSS, cover_art.unit_band(), page_layout.band('\n'.join(parts))))


def keep_strips():
    """The dpi limit below does not apply to the ECG strips."""
    from weasyprint.images import RasterImage
    first = RasterImage.__init__
    def init(self, *a, **k):
        first(self, *a, **k)
        if self.width > 960 and not PRINT:      # small_image keeps every other picture at 960 or less
            self._dpi = None
    RasterImage.__init__ = init


def write(doc, out, index=None):
    from weasyprint import HTML
    t0 = time.time()
    log('html ready (%d KB); laying out pages' % (len(doc) // 1024))
    if os.environ.get('SAVE_HTML'):
        open(os.environ['SAVE_HTML'], 'w', encoding='utf-8').write(doc)
    figure_wrap.keep_whole()
    keep_strips()
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    # on the website, pictures are resampled to 110 dpi at the size they print: Cloudflare will not publish a file over 25 MiB
    look = dict(pdf_tags=True, custom_metadata=True, optimize_images=True, **(dict(dpi=300, jpeg_quality=90) if PRINT else dict(dpi=110, jpeg_quality=68)))
    laid = HTML(string=doc, base_url=ROOT).render(**look)
    log('%d pages laid out' % len(laid.pages))
    laid.write_pdf(out, **look)
    if index:
        twice, moved = index.save(laid)
        if twice or moved:
            log('NOTE: run this again: the index now knows where the pages are. Listed twice: %d' % twice)
    if not os.environ.get('NO_SLIM'):
        slim_pdf.slim(out, out)      # about an eighth smaller, with the same look, words and tags
    size = os.path.getsize(out)
    log('wrote %s (%.1f MB) in %.0f s' % (out, size / 1e6, time.time() - t0))
    if size > 25 * 1024 * 1024 and not PRINT:
        log('WARNING: over 25 MiB, so Cloudflare will not publish it')


def main():
    only = [int(x) for x in sys.argv[1:] if x.isdigit()]
    chs = [Chapter(d) for d in load_chapters()]
    if 'units' in sys.argv:
        wanted = [x for x in sys.argv[1:] if re.fullmatch('[IVX]+', x)]
        for num, name, has in UNITS:
            if not wanted or num in wanted:
                inside = [c for c in chs if c.n in has]
                nice = re.sub(r'[^A-Za-z]+', '_', name.replace('&', 'and')).strip('_')
                figure_wrap.used.clear()
                write(document(inside, False, ' · Unit %s' % num), os.path.join(UNIT_DIR, 'Unit_%d_%s.pdf' % (UNITS.index((num, name, has)) + 1, nice)))
        return
    if only:
        chs = [c for c in chs if c.n in only]
    index = None
    if not only or os.environ.get('INDEX'):
        os.makedirs(CACHE, exist_ok=True)
        index = Chapter.index = back_matter.Index(chs, os.path.join(CACHE, 'index_pages%s.json' % ('_print' if PRINT else '')))
    doc = document(chs, True, '', index)
    log('chapters built; figures:', dict(WRAPS))
    write(doc, os.environ.get('OUT_PDF', PRINT_OUT if PRINT else OUT), index)


if __name__ == '__main__':
    main()
