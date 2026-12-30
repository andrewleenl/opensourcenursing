"""Build the tagged (accessible) PDF of Clinical Nursing Skills: A Canadian Open Text.

Reads the 20 chapter files (Clinical_Nursing_Skills/CNS01_... .html, the JSON in <script id="data">) and writes
Clinical_Nursing_Skills/Clinical_Nursing_Skills.pdf. It uses the med-surg PDF builder (../medsurg_pdf), so the books match:
the same type, boxes, tables, figure wrapping, tags, bookmarks and appendix of answers.

Run from the site folder (PowerShell):
    python _tools\\skills_pdf\\build_skills_pdf.py          the whole book
    python _tools\\skills_pdf\\build_skills_pdf.py 13       one chapter, to look at (set OUT_PDF to save it somewhere else)
    python _tools\\skills_pdf\\build_skills_pdf.py chapters one PDF for each chapter, in Clinical_Nursing_Skills\\chapters\\ (add numbers for some of them)
    python _tools\\skills_pdf\\build_skills_pdf.py print    a copy for a printing company: pictures at up to 300 dpi, saved in
                                                         _tools\\skills_pdf\\print\\ (too large for the website)

The back of the book (skills A to Z, glossary, abbreviations, usual values, competencies, index) comes from
Clinical_Nursing_Skills/_source/backmatter.py, and the question formats from qtypes.py.

Needs, once:
    pip install weasyprint beautifulsoup4 pillow pikepdf
    winget install --id MSYS2.MSYS2 -e
    C:\\msys64\\usr\\bin\\bash.exe -lc "pacman -S --noconfirm --needed mingw-w64-x86_64-pango"
"""
from bs4 import NavigableString
import glob
import math
import json
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PANGO = r'C:\msys64\mingw64\bin'                       # where MSYS2 puts the text library that WeasyPrint needs on Windows
if os.name == 'nt' and os.path.isdir(PANGO):
    os.environ.setdefault('WEASYPRINT_DLL_DIRECTORIES', PANGO)


def load(name, path):
    """Both PDF folders have a cover_art.py, so load each file under its own name."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sys.path.insert(0, os.path.join(HERE, '..', 'medsurg_pdf'))
import build_medsurg_pdf as book  # noqa: E402
import figure_wrap  # noqa: E402
import page_layout
import slim_pdf  # noqa: E402
art = load('skills_cover_art', os.path.join(HERE, 'cover_art.py'))
sys.path.insert(0, HERE)                                # this book's check_pdf.py, not the med-surg one (the worker processes need this too)

PRINT = 'print' in sys.argv                             # a copy for a printing company
ROOT = book.ROOT
FOLDER = os.path.join(ROOT, 'Clinical_Nursing_Skills')
OUT = os.path.join(HERE, 'print', 'Clinical_Nursing_Skills_print.pdf') if PRINT else os.path.join(FOLDER, 'Clinical_Nursing_Skills.pdf')
sys.path.insert(0, os.path.join(FOLDER, '_source'))
import backmatter  # noqa: E402
import evidence  # noqa: E402
import qtypes  # noqa: E402
book.CACHE = os.path.join(ROOT, '_tools', 'medsurg_pdf', 'cache')          # git already ignores this folder
BOOK, SUB = 'Clinical Nursing Skills', 'A Canadian Open Text'
TITLE = BOOK + ': ' + SUB
AUTHOR, CREDS, EDITION = book.AUTHOR, book.CREDS, backmatter.common.edition()
BLURB = 'Twenty chapters and 167 skills for Canadian RPN and RN students, with step-by-step tables, the reason and evidence for each step, cases and practice questions.'
PARTS = [
    ('I', 'Foundations for Safe Care', range(1, 5)),
    ('II', 'Assessment and Comfort', range(5, 8)),
    ('III', 'Nutrition, Elimination and Specimens', range(8, 12)),
    ('IV', 'Medications and Intravenous Therapy', range(12, 15)),
    ('V', 'Wounds, Breathing and Surgery', range(15, 18)),
    ('VI', 'Safety, Emergencies and the Lifespan', range(18, 21)),
]
BOXES = [
    ('scope-in-practice', 'What RNs and RPNs may do in Ontario, and when a skill needs an order.'),
    ('clinical-safety', 'Situations where an error or a missed cue can harm a client or a nurse, and what to do about them.'),
    ('clinical-judgment', 'How to think through a finding and decide what to do next.'),
    ('lifespan-considerations', 'How the skill changes for children, in pregnancy and for older adults.'),
    ('patient-education', 'Plain-language teaching that you can adapt for clients and families.'),
    ('canadian-context', 'Canadian guidelines, laws, equity and cultural safety.'),
    ('going-deeper', 'Extra depth and the research behind a step, for everyone.'),
    ('rn-focus', 'What RN students need beyond the core: clients who are complex, less predictable or at higher risk, and decisions about assigning care.'),
]
book.BOX_TYPES['rn-focus'] = 'RN Focus'

# ---------------------------------------------------------------- pictures
figure_wrap.MOVES = {}
figure_wrap.WIDE = set(json.load(open(os.path.join(HERE, 'wide_figures.json'), encoding='utf-8')))
figure_wrap.PAGE = 486
LARGE = set(json.load(open(os.path.join(HERE, 'large_figures.json'), encoding='utf-8')))      # small labels: never narrower than half the text
LARGE_WIDE = 244
BIGGER = json.load(open(os.path.join(HERE, 'bigger_figures.json'), encoding='utf-8'))        # {file name: printed width in points}: the few that need a width of their own
SVG_HIGH = 345                                          # points: the tallest that a drawing may print, unless its lettering needs more
COLUMN_CSS = """
/* a figure beside the heading, paragraphs, callout or list around it (Chapter.columns) */
.col-row { display: flex; gap: 16pt; align-items: flex-start; margin: 4pt 0 13pt; clear: both; break-inside: avoid }
.col-row figure { flex: none; margin: 4pt 0 0; text-align: left } .coltext { flex: none } .coltext > :first-child { margin-top: 0 } .coltext > :last-child { margin-bottom: 0 }
.coltext .box { margin-left: 0; margin-right: 0 }
"""
SMALL_PRINT = 7.5                                       # points: the smallest lettering of a drawing in print


class Drawing:
    """Stands in for a Pillow picture when the figure is an SVG."""
    def __init__(self, path):
        t = open(path, encoding='utf-8').read()
        box = re.search(r'viewBox="\s*[-\d.]+[ ,]+[-\d.]+[ ,]+([\d.]+)[ ,]+([\d.]+)', t)
        if box:
            self.size = float(box.group(1)), float(box.group(2))
        else:
            self.size = tuple(float(re.search(r'<svg[^>]*\b%s="([\d.]+)' % k, t).group(1)) for k in ('width', 'height'))


class Pictures:
    """Pillow's Image, plus SVG sizes."""
    def __getattr__(self, name):
        return getattr(REAL, name)

    @staticmethod
    def open(path):
        return Drawing(path) if str(path).endswith('.svg') else REAL.open(path)


REAL, shrink = book.Image, book.small_image
book.Image = Pictures()


ARROWS = os.path.join(ROOT, '_tools', 'medsurg_pdf', 'cache', 'skills_svg')      # git ignores this folder
SOURCE = {}                                             # shrunken picture -> figure file


def source_name(path):
    return SOURCE.get(os.path.basename(path), os.path.basename(path))


# fonts named in borrowed drawings that this computer does not have, and the nearest one that fits their letter spacing
FONTS = {'Scala Sans Offc': 'Times New Roman', 'Minion Pro': 'Times New Roman', 'ArialMT': 'Arial', 'Myriad Pro': 'Calibri',
         'OEEZA M +Myriad Pro': 'Calibri', 'YGCCK S +Myriad Pro': 'Calibri'}


def straight_arrows(path):
    """WeasyPrint turns the arrowhead at the end of a curve the wrong way.

    Give each such arrowhead a tiny straight line of its own, in the true direction of the end of the curve.
    The changed copy goes in the cache; the website's figure stays as it is."""
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    from fontTools.svgLib.path import parse_path
    t = open(path, encoding='utf-8').read()

    def fix(m):
        tag = m.group(0)
        d = re.search(r'\bd="([^"]+)"', tag)
        ends = re.findall(r'\bmarker-(start|end)="(url[^"]+)"', tag)
        if not d or not ends or not re.search('[CcQqSsTtAa]', d.group(1)):
            return tag
        pen = DecomposingRecordingPen({})
        parse_path(d.group(1), pen)
        points = [p for _, pts in pen.value for p in pts]
        plain = re.sub(r'\s+(marker-(start|end)|stroke-dasharray)="[^"]*"', '', tag)
        out = re.sub(r'\s+marker-(start|end)="[^"]*"', '', tag)
        for which, url in ends:
            tip, rest = (points[0], points[1:]) if which == 'start' else (points[-1], points[-2::-1])
            near = next(p for p in rest if math.dist(p, tip) > .01)
            far = math.dist(near, tip)
            back = [t0 + (n0 - t0) * .2 / far for t0, n0 in zip(tip, near)]
            line = 'M%.2f,%.2f L%.2f,%.2f' % (*back, *tip)
            out += plain.replace(d.group(0), 'd="%s" marker-end="%s"' % (line, url))
        return out

    new = re.sub(r'<path\b[^>]*/>', fix, t)
    for theirs, ours in FONTS.items():
        new = new.replace("font-family:'%s'" % theirs, "font-family:'%s'" % ours)
    if new == t:
        return path
    os.makedirs(ARROWS, exist_ok=True)
    out = os.path.join(ARROWS, os.path.basename(path))
    # layouts that run side by side (tune_figures.py) share this copy: never leave it half written while another one reads it
    if not (os.path.exists(out) and open(out, encoding='utf-8').read() == new):
        part = '%s.%d' % (out, os.getpid())
        with open(part, 'w', encoding='utf-8') as f:
            f.write(new)
        os.replace(part, out)
    return out


def sharp(src):
    """A picture for the print copy: up to 2025 px each way, which is 300 dpi at the largest size that a figure prints."""
    import hashlib
    path = os.path.join(ROOT, src)
    folder = os.path.join(book.CACHE, 'print')
    out = os.path.join(folder, hashlib.sha1(open(path, 'rb').read() + b'2025').hexdigest()[:16])
    for ext in ('.png', '.jpg'):
        if os.path.exists(out + ext):
            return out + ext
    os.makedirs(folder, exist_ok=True)
    im = REAL.open(path)
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA')
        back = REAL.new('RGB', im.size, 'white')
        back.paste(im, mask=im.split()[-1])
        im = back
    im = im.convert('RGB')
    k = min(1, 2025 / im.width, 2025 / im.height)
    if k < 1:
        im = im.resize((round(im.width * k), round(im.height * k)), REAL.LANCZOS)
    few = im.getcolors(4096)
    if few is not None and len(few) <= 256:
        im.quantize(len(few)).save(out + '.png')
        return out + '.png'
    im.save(out + '.jpg', quality=92, subsampling=0)
    return out + '.jpg'


def picture(src):
    src = re.sub(r'^(\.\./)+', '', src)
    if src.endswith('.svg'):
        other = os.path.join(HERE, 'redrawn', os.path.basename(src)[:-4] + '.png')     # the few that WeasyPrint cannot draw
        return other if os.path.exists(other) else straight_arrows(os.path.join(ROOT, src))
    small = sharp(src) if PRINT else shrink(src)
    SOURCE[os.path.basename(small)] = os.path.basename(src)
    return small


book.small_image = picture


def large(fig):
    """Is this one of the figures that must stay at least half as wide as the text?"""
    return source_name(small_path(fig.find('img')['src'])) in LARGE


def size(w, h, usual=figure_wrap.size):
    return (LARGE_WIDE, LARGE_WIDE * h / w) if size.large else usual(w, h)


size.large = False
figure_wrap.size = size


def place(fig, pixels, wanted):
    """As in the med-surg book, but a drawing goes beside the text only if its lettering stays at least SMALL_PRINT points."""
    path = small_path(fig.find('img')['src'])
    size.large = large(fig)
    if size.large and LARGE_WIDE * pixels[1] / pixels[0] > 330 and any(
            n is not None and n.name == 'figure' and large(n) for n in (fig.find_next_sibling(), fig.find_previous_sibling())):
        return 'row'                                    # two tall ones in a row: side by side (see Chapter.pair)
    if path.endswith('.svg'):
        wide, _ = figure_wrap.size(*pixels)
        wanted = smallest(path) * wide / pixels[0] >= SMALL_PRINT
    return PLACE(fig, pixels, wanted)


PLACE, figure_wrap.place = figure_wrap.place, place


# ---------------------------------------------------------------- chapters
def load_chapters():
    chs = []
    for f in sorted(glob.glob(os.path.join(FOLDER, 'CNS[0-9][0-9]_*.html'))):
        t = open(f, encoding='utf-8').read()
        chs.append(json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', t, re.S).group(1)))
    return chs


PLACES = os.path.join(HERE, 'figure_places.json')          # made by tune_figures.py: {"5.9": {"step": 1, "scale": 0.8}}
CHANGES = json.load(open(PLACES, encoding='utf-8')) if os.path.exists(PLACES) else {}
HALF = 236                                              # points: the width of a figure that shares its row
PAIRED = []


def half(fig):
    """Can this figure be read at half the width of the page?"""
    img = fig.find('img')
    if img is None or len(fig.find_all('img')) > 1:
        return False
    path = small_path(img['src'])
    w, h = book.Image.open(path).size
    if path.endswith('.svg'):
        return w / h < 2.2 and smallest(path) * HALF / w >= SMALL_PRINT
    return w / h < 2.2 and source_name(path) not in figure_wrap.WIDE


def smallest(path):
    """The smallest lettering in a drawing, in its own units."""
    t = open(path, encoding='utf-8').read()
    sizes = [float(x) for x in re.findall(r'font-size[=:]\s*"?([\d.]+)', t)]
    return min(sizes) if sizes else (999 if '<text' not in t else 0)


def readable(path, w, h):
    """The width that a drawing needs for its smallest lettering, in points: never over the page, or 560 points high."""
    return min(figure_wrap.PAGE, SMALL_PRINT * w / max(smallest(path), .01), 560 * w / h)


class Chapter(book.Chapter):
    def qnum(self, q):
        return qtypes.label(self.n, q)

    def question(self, qid):
        q, p = self.q[qid], self.p
        self.placed.append(qid)
        data = '<div class="qdata">%s</div>' % q['data'] if q.get('data') else ''
        return ('<div class="qcard" id="%sq-%s"><p class="qhead"><span class="qno">%s</span><span class="qmeta">%s · %s · %s</span></p>%s<div class="stem">%s</div>%s'
                '<p class="qans"><a href="#%sa-%s">Answer and rationale, page <span class="pg" data-t="#%sa-%s"></span></a></p></div>'
                % (p, qid, self.qnum(q), q['tag'], qtypes.NAMES[qtypes.kind(q)], q['level'], data, q['stem'], qtypes.printed(q), p, qid, p, qid))

    def answers(self):
        h = ['<section class="anschap"><h2>Chapter %d: %s</h2>' % (self.n, book.esc(self.title))]
        for q in sorted(self.q.values(), key=lambda q: q['n']):
            h.append('<div class="ans" id="%sa-%s"><p class="ahead"><a href="#%sq-%s">%s</a> <span class="akey">Answer: %s</span></p>%s</div>'
                     % (self.p, q['id'], self.p, q['id'], self.qnum(q), qtypes.answer(q), self.clean(q['rat'], base=4)))
        return '\n'.join(h + ['</section>'])

    def build(self):
        """The review status, from REVIEWER_SIGNOFF.md, stands under the lead of the opening page."""
        note = '<p class="revstat"><strong>Clinical review:</strong> %s</p><nav class="inthis"' % backmatter.common.note(self.n)
        return super().build().replace('<nav class="inthis"', note, 1)

    def text_page(self, pg, html):
        if pg['id'] == 'references':                    # each figure has its credit under it: the list at the end is for the website
            html, _, credits = html.partition('<h2 id="figure-credits">')
            assert credits, 'chapter %d: no figure credits found' % self.n
        soup = self.clean(html)
        if pg['id'] not in ('references', 'outcomes', 'summary'):
            INDEX.mark(soup, self.p + pg['id'], pg['title'])
        return str(soup)

    def set_figures(self, soup):
        """The med-surg book does this first; here the pairs come before it (see clean)."""

    def shape(self, fig):
        w, h = book.Image.open(small_path(fig.find('img')['src'])).size
        return w / h

    def pair(self, soup):
        """Figures that follow each other, and that stay clear at half the width, go side by side."""
        run = []
        for el in [e for e in soup.children if getattr(e, 'name', None)] + [None]:
            if el is not None and el.name == 'figure' and 'wrap' not in (el.get('class') or []) and half(el):
                run.append(el)
                continue
            while len(run) > 1:
                two, run = run[:2], run[2:]
                row = soup.new_tag('div')
                row['class'] = ['fig-row']
                two[0].insert_before(row)
                shapes = [w / h for w, h in (book.Image.open(small_path(f.find('img')['src'])).size for f in two)]
                high = min(215, *(HALF / s for s in shapes)) if max(shapes) < 2.2 else 215
                if any(map(large, two)):
                    high = max(HALF / s for s in shapes)
                high = max(high, 150, min(300, 130 / min(shapes)))         # the same height where that does not make one tiny
                for f, s in zip(two, shapes):
                    f.find('img')['style'] = 'width:%.0fpt;max-height:none' % min(HALF, high * s)
                    row.append(f.extract())
                    PAIRED.append(1)
            run = []

    def columns(self, soup):
        """A figure that would have only its caption beside it: the heading, paragraphs, callout or list around it, if they are about as tall."""
        PAGE, GAP, lines, done = figure_wrap.PAGE, page_layout.GAP, figure_wrap.lines, 0
        kind = lambda e: set(e.get('class') or [])

        def fits(e):
            return e is not None and id(e) not in figure_wrap.used and (e.name in ('h2', 'h3', 'p', 'ul', 'ol') and not kind(e) & {'blank', 'source', 'note', 'formula', 'tbl-title', 'tcap', 'lead'}
                                      or e.name == 'aside' and 'box' in kind(e))

        def tall(e, w):
            if e.name == 'aside':
                return page_layout.box_height(e, w) + 25
            if e.name in ('h2', 'h3'):
                return 36
            if e.name == 'p':
                return lines(e.get_text(' ', strip=True), w, 10) * 14.8 + 7
            return sum(lines(li.get_text(' ', strip=True), w - 17, 10) * 14.8 + 3 for li in e.find_all('li')) + 7

        for fig in [f for f in page_layout.elements(soup.children) if f.name == 'figure' and 'cap' in kind(f)]:
            if CHANGES.get(figure_wrap.number(fig), {}).get('plain'):          # a column here would leave a gap at the foot of the page (tune_figures.py)
                continue
            before, after, e = [[]], [[]], fig.find_previous_sibling()
            while fits(e) and len(before) < 5:
                before.append([e] + before[-1])
                if e.name in ('h2', 'h3'):
                    break
                e = e.find_previous_sibling()
            e = fig.find_next_sibling()
            while fits(e) and len(after) < 4:
                after.append(after[-1] + [e])
                e = e.find_next_sibling()
            best = None
            for x in before:
                first = x[0] if x else fig
                over = first.find_previous_sibling()
                if over is not None and over.name in ('h2', 'h3'):                    # a heading never stays behind alone
                    continue
                for y in after:
                    col = x + y
                    if not col or col[-1].name in ('h2', 'h3') or col[-1].name == 'p' and col[-1].get_text(strip=True).endswith(':'):
                        continue
                    for wide in range(int(max(LARGE_WIDE if large(fig) else 0, 150)), 246, 5):
                        high = wide / self.shape(fig) + page_layout.caption_height(fig, wide)
                        text = sum(tall(e, PAGE - wide - GAP) for e in col)
                        cost = abs(high - text) / max(high, text) + .015 * len(col)
                        if max(high, text) <= 430 and cost < .26 and (best is None or cost < best[0]):
                            best = (cost, wide, col)
            if best is None:
                continue
            _, wide, col = best
            row, text = soup.new_tag('div'), soup.new_tag('div')
            row['class'], text['class'] = ['col-row'], ['coltext']
            (col[0] if col[0] in before[-1] else fig).insert_before(row)
            text['style'] = 'width:%dpt' % (PAGE - wide - GAP)
            for e in col:
                text.append(e.extract())
            fig['class'] = [c for c in fig['class'] if c != 'cap']
            fig['style'] = 'width:%dpt' % wide
            fig.find('img')['style'] = 'width:%dpt;max-height:none' % wide
            row.append(text)
            row.append(fig.extract())
            done += 1
        return done

    def arrange(self, soup):
        """Figures that would leave a gap at the foot of a page: a little smaller, or past the next paragraphs or boxes."""
        for block in [e for e in soup.children if getattr(e, 'name', None)]:
            kind = block.get('class') or []
            if not (block.name == 'figure' and 'wrap' not in kind or 'fig-row' in kind):
                continue
            change = CHANGES.get(figure_wrap.number(block.find('figure') or block) if block.name == 'div' else figure_wrap.number(block))
            if not change:
                continue
            for img in block.find_all('img'):
                path = small_path(img['src'])
                w, h = book.Image.open(path).size
                m = re.search(r'width:([\d.]+)pt', img.get('style', ''))
                wide = float(m.group(1)) if m else min(figure_wrap.PAGE, 270 * w / h)
                small = wide * max(change.get('scale', 1), 1 if source_name(path) in LARGE or source_name(path) in BIGGER else 0, .85 if source_name(path) in figure_wrap.WIDE else 0)
                small = max(small, min(wide, 120 if block.name == 'div' else 150))      # never tiny
                if path.endswith('.svg'):
                    small = max(small, min(wide, readable(path, w, h)))      # keep the lettering readable
                img['style'] = 'width:%.0fpt;max-height:none' % small
            step = change.get('step', 0)
            for _ in range(abs(step)):
                e = block.find_next_sibling() if step > 0 else block.find_previous_sibling()
                if e is None or e.name not in ('p', 'ul', 'ol', 'aside') and not set(e.get('class') or []) & {'docnote', 'sbar', 'box'}:
                    break                                                          # never past a heading, a table or another figure
                (e.insert_after if step > 0 else e.insert_before)(block.extract())

    def clean(self, html, base=3):
        # the words "(critical step)" are for screen readers online; each table's caption explains the star
        html = re.sub(r'<span class="vh">.*?</span>', '', html)
        html = re.sub(r'<span class="star"[^>]*>★</span>\s*', '<span class="star">★</span>&nbsp;', html)
        soup = super().clean(html, base)
        for x in soup.find_all(string=re.compile('RN required, PN optional')):     # the med-surg book's label: here Going Deeper is for anyone
            x.replace_with(re.sub(r'\s*·?\s*RN required, PN optional', '', x))
        for t in soup.find_all(class_='bx-title'):                                # online the title follows "Scope in Practice:"; here it stands alone
            first = next((x for x in t.find_all(string=True) if x.strip()), None)
            if first is not None and not first.lstrip().startswith('pH'):
                at = len(first) - len(first.lstrip())
                first.replace_with(first[:at] + first[at].upper() + first[at + 1:])
        for fig in soup.find_all('figure'):
            img = fig.find('img')
            if img is not None and source_name(img['src']) in BIGGER:
                if 'wrap' not in (fig.get('class') or []):
                    img['style'] = 'width:%.0fpt;max-height:none' % BIGGER[source_name(img['src'])]
            elif img is not None and (img['src'].endswith('.svg') or '/redrawn/' in img['src']):
                if 'wrap' not in (fig.get('class') or []):
                    w, h = book.Image.open(book.small_path(img['src'])).size
                    wide = min(figure_wrap.PAGE, max(SVG_HIGH * w / h, readable(book.small_path(img['src']), w, h) if img['src'].endswith('.svg') else 0))
                    img['style'] = 'width:%.0fpt;max-height:none' % wide
            elif img is not None and large(fig) and 'wrap' not in (fig.get('class') or []):
                img['style'] = 'width:%.0fpt;max-height:none' % LARGE_WIDE
        self.pair(soup)
        for kind, n in page_layout.figures(soup, self.shape, half, lambda fig: LARGE_WIDE if large(fig) else 0).items():
            book.WRAPS[kind] += n
        self.arrange(soup)
        book.WRAPS['column'] = book.WRAPS.get('column', 0) + self.columns(soup)
        book.WRAPS['flow'] += page_layout.beside(soup, self.shape)
        for t in soup.find_all('table'):
            for col in t.find_all('colgroup'):
                col.decompose()
            kind = t.get('class') or []
            if 'steps' in kind or 'lo' in kind:
                widths = (7, 41, 33, 19) if 'steps' in kind else (5, 51, 26, 18)
                cg = soup.new_tag('colgroup')
                for w in widths:
                    cg.append(soup.new_tag('col', style='width:%d%%' % w))
                cap = t.find('caption')
                cap.insert_after(cg) if cap else t.insert(0, cg)
        return soup


class Index:
    """The words for the index at the back, and where each one is discussed."""
    def __init__(self):
        self.terms, self.found = {}, {}                 # {entry: pattern}, {entry: [(how many times, anchor)]}
        self.main = set()                               # (entry, anchor) of the section that teaches a skill: its page is in bold

    def mark(self, soup, page, title):
        nodes = [t for t in soup.find_all(string=True) if t.strip() and t.find_parent(['table', 'p', 'li', 'h3', 'h4', 'dd'])
                 and not t.find_parent(class_=['credit', 'docnote', 'bx-label'])]
        whole, low = [str(t) for t in nodes], ' '.join(nodes).lower()
        put = {}
        for i, (entry, (pattern, literal)) in enumerate(self.terms.items()):
            if pattern is None or literal and literal not in low:
                continue
            hits = [(n, m.start()) for n, t in enumerate(whole) for m in pattern.finditer(t)]
            if not hits:
                continue
            weight = len(hits) + (20 if pattern.search(title) else 0)
            anchor = 'ix%d-%s' % (i, page)
            self.found.setdefault(entry, []).append((weight, anchor))
            put.setdefault(hits[0][0], []).append((hits[0][1], anchor))
        for n, marks in put.items():
            t, at, new = whole[n], 0, []
            for pos, anchor in sorted(marks):
                new += [t[at:pos], anchor]
                at = pos
            new.append(t[at:])
            last = nodes[n]
            for k, piece in enumerate(new):
                if k % 2:
                    el = soup.new_tag('span', id=piece)
                elif piece:
                    el = NavigableString(piece)
                else:
                    continue
                last.insert_after(el)
                last = el
            nodes[n].extract()

    def skill(self, entry, anchor):
        self.main.add((entry, anchor))
        self.found.setdefault(entry, []).insert(0, (1000, anchor))

    def entries(self):
        """Every entry with at most eight places: all of them if there are few, otherwise those that say the most about it."""
        out = []
        for entry in self.terms:
            places = self.found.get(entry, [])
            if len(places) > 4:
                top = max(w for w, _ in places)
                best = sorted(places, key=lambda x: -x[0])[:8]
                places = [x for x in places if x in best and x[0] >= min(3, top)]
            kept, pages = [], set()
            for _, a in sorted(places, key=lambda x: (entry, x[1]) not in self.main):
                page = SAME.get(a, a)                   # two places on one page are listed once
                if page not in pages:
                    pages.add(page)
                    kept.append(a)
            if kept:
                if all(a in SAME for a in kept):
                    kept.sort(key=SAME.get)
                out.append((entry, kept))
        return sorted(out, key=lambda x: backmatter.az(x[0]))


INDEX = Index()
PAGES = os.path.join(book.CACHE, 'skills_index_pages%s.json' % ('_print' if PRINT else ''))        # the page of each index anchor in the last build of the whole book
SAME = json.load(open(PAGES, encoding='utf-8')) if os.path.exists(PAGES) else {}


def back_matter(chs):
    """Appendices B to F and the index."""
    esc, data = book.esc, backmatter.chapters()
    num = lambda t: '<span class="pg" data-t="#%s"></span>' % t
    def appendix(letter, name, lead, body):
        t = 'Appendix %s · %s' % (letter, name)
        return ('<section class="appendix back" id="appendix-%s"><div class="backhead"><p class="opnum"><span>Appendix</span> %s</p><h1 data-run="%s" data-bm="%s">%s</h1><p class="lead">%s</p></div>%s</section>'
                % (letter.lower(), letter, esc(t), esc(t), esc(name), lead, body))
    out = []
    rows = ''.join('<li><a href="#c%d-%s"><span class="t">%s</span> <span class="sn">%s</span> %s</a></li>' % (d['n'], pid, esc(name), n, num('c%d-%s' % (d['n'], pid)))
                   for n, name, d, pid in backmatter.skills(data))
    out.append(appendix('B', 'Skills From A to Z', 'Every skill in the book, with its section number and page.', '<ol class="azlist">%s</ol>' % rows))
    terms = ''
    for t, meanings in backmatter.glossary(data):
        terms += '<dt>%s</dt>' % t + ''.join('<dd>%s <span class="sn">Chapter%s %s</span></dd>' % (d, 's' if len(c) > 1 else '', ', '.join(map(str, c))) for d, c in meanings)
    out.append(appendix('C', 'Glossary', 'The key terms of all 20 chapters, and the chapters that define them.', '<dl class="terms">%s</dl>' % terms))
    out.append(appendix('D', 'Abbreviations', 'The abbreviations that this book uses. In orders and charting, use only the ones that your agency allows: see the list of dangerous abbreviations in Chapter 1.',
                        '<dl class="abbr">%s</dl>' % ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % x for x in backmatter.abbreviations(data))))
    tables = ''
    for n, pid, t in backmatter.values(data):
        t = re.sub(r'</?a\b[^>]*>', '', re.sub(r'\sid="[^"]*"', '', t))
        tables += t + '<p class="small">From Chapter %d, page %s. The sources are in that chapter\'s reference list.</p>' % (n, num('c%d-%s' % (n, pid)))
    at = {n: 'c%d-%s' % (d['n'], pid) for n, _, d, pid in backmatter.skills(data)}
    tables += ''.join(re.sub(r'</?a\b(?! href="#)[^>]*>', '', t) for t in backmatter.gathered(data, lambda s: '%s, page&nbsp;%s' % (s, num(at[s]))))
    out.append(appendix('E', 'Usual Values', 'The values that you look up most. The first tables are repeated from the chapters. The others gather values from several sections, and give the section and page for each one. Ranges differ between agencies and laboratories, and a client\'s own usual values matter more than any table.', tables))
    x = backmatter.crosswalk()
    places = lambda L: ', '.join('<a href="#c%d-outcomes">%d.%d</a>' % (c, c, i) for c, i in L)
    table = lambda cap, rows: ('<div class="tbl"><table class="cross"><caption>%s</caption><colgroup><col style="width:24%%"><col style="width:76%%"></colgroup><thead><tr><th scope="col">Competency</th><th scope="col">Learning outcomes</th></tr></thead><tbody>%s</tbody></table></div>' % (cap, rows))
    out.append(appendix('F', 'Competency Crosswalk', 'Which learning outcomes meet each College of Nurses of Ontario entry-to-practice competency. Each number on the right is a learning outcome: 5.2 is outcome 2 of Chapter 5. The competency numbers come from the two documents cited in Chapter 1: the 2019 list for RNs and the 2023 list for RPNs.',
                        '<p><strong>A revision is coming.</strong> %s</p>' % backmatter.REVISION +
                        table('RN competencies', ''.join('<tr><th scope="row">%s %s</th><td>%s</td></tr>' % (role, c, places(L)) for (role, c), L in x['rn'])) +
                        table('RPN competencies', ''.join('<tr><th scope="row">%s</th><td>%s</td></tr>' % (c, places(L)) for c, L in x['rpn'])) +
                        '<h2 id="not-addressed">Not Addressed in This Book</h2><p>%s</p>' % backmatter.NOT_HERE +
                        ''.join(table('%s competencies with no learning outcome' % w, ''.join('<tr><th scope="row">%s</th><td>%s</td></tr>' % (c, esc(s)) for c, s in backmatter.not_addressed()[k])).replace('Learning outcomes</th>', 'In short</th>')
                                for k, w in (('rn', 'RN'), ('rpn', 'RPN')))))
    h, letter = '', ''
    lines = [(e, ', '.join('<a href="#%s"%s>%s</a>' % (i, ' class="mainpg"' if (e, i) in INDEX.main else '', num(i)) for i in L)) for e, L in INDEX.entries()]
    there = {e for e, _ in lines}
    lines += [(e, '<em>see</em> ' + '; '.join(map(esc, L))) for e, L in backmatter.index_see().items() if set(L) <= there]
    for entry, places_ in sorted(lines, key=lambda x: backmatter.az(x[0])):
        a = backmatter.az(entry)[0].upper()
        a = '0–9' if a.isdigit() else a
        if a != letter:
            h += '<p class="ixl">%s</p>' % a
            letter = a
        h += '<p class="ix">%s, %s</p>' % (esc(entry), places_)
    out.append('<section class="appendix back" id="index"><div class="backhead"><h1 data-run="Index" data-bm="Index">Index</h1><p class="lead">A page number in bold is where the book teaches that skill. The other numbers are the places that say the most about the topic.</p></div><div class="index">%s</div></section>' % h)
    return ''.join(out)


BACK = [('A', 'Answers and Rationales', 'appendix-a'), ('B', 'Skills From A to Z', 'appendix-b'), ('C', 'Glossary', 'appendix-c'), ('D', 'Abbreviations', 'appendix-d'),
        ('E', 'Usual Values', 'appendix-e'), ('F', 'Competency Crosswalk', 'appendix-f'), ('', 'Index', 'index')]


def small_path(uri):
    from urllib.parse import unquote, urlparse
    from urllib.request import url2pathname
    return url2pathname(unquote(urlparse(uri).path))


book.small_path = small_path


# ---------------------------------------------------------------- front matter
def cover_svg(**kw):
    return art.cover(BOOK, SUB, ['Twenty chapters and 167 skills for Canadian RPN and RN students,', 'with the reason and the evidence for each step,', 'unfolding cases, practice questions and rationales'],
                     AUTHOR, CREDS, EDITION, **kw)


def front(chs):
    esc = book.esc
    rows = ''
    one = chs[0] if len(chs) == 1 else None            # a PDF of one chapter lists its sections instead
    if one:
        rows = '<li class="tu"><p>Chapter %d: %s</p><ol>%s</ol></li>' % (one.n, esc(one.title), ''.join(
            '<li><a href="#c%d-%s"><span class="cn">%s</span><span class="t">%s</span><span class="pg" data-t="#c%d-%s"></span></a></li>' % (one.n, pid, n, esc(name), one.n, pid)
            for n, name, _, pid in sorted((s for s in backmatter.skills(backmatter.chapters()) if s[2]['n'] == one.n), key=lambda s: int(s[0].split('.')[1]))))
        rows += '<li class="tu"><p>Back of this file</p><ol><li><a href="#appendix-a"><span class="cn">A</span><span class="t">Answers and Rationales</span><span class="pg" data-t="#appendix-a"></span></a></li></ol></li>'
    for num, name, has in PARTS:
        inside = [c for c in chs if c.n in has and not one]
        if inside:
            rows += '<li class="tu"><p><a href="#unit-%s">Part %s: %s</a></p><ol>%s</ol></li>' % (num, num, esc(name), ''.join(
                '<li><a href="#c%d-start"><span class="cn">%d</span><span class="t">%s</span><span class="pg" data-t="#c%d-start"></span></a></li>'
                % (c.n, c.n, esc(c.title), c.n) for c in inside))
    rows += '' if one else '<li class="tu"><p>Appendices</p><ol>%s</ol></li>' % ''.join(
        '<li><a href="#%s"><span class="cn">%s</span><span class="t">%s</span><span class="pg" data-t="#%s"></span></a></li>' % (i, a, t, i) for a, t, i in BACK)
    cover = cover_svg()
    legend = ''.join('<div class="box bx-%s"><p class="bx-label">%s</p><p>%s</p></div>' % (k, book.BOX_TYPES[k], t) for k, t in BOXES)
    return f'''
<section class="cover" data-bm="Cover">{cover}</section>
<section class="titlepage" data-bm="Title page">
 <h1 class="tt">{BOOK}</h1><p class="ts">{SUB}</p>
 <p class="ta">{AUTHOR}, {CREDS}</p>
 {'<p class="ts">Chapter %d: %s</p>' % (one.n, esc(one.title)) if one else ''}
 <p class="tp"><strong>Open Source Nursing</strong><br>opensourcenursing.ca<br>{EDITION}</p>
</section>
<section class="copyright" data-bm="Copyright">
 <p><strong>{TITLE}</strong><br>{EDITION}<br>Author: {AUTHOR}, {CREDS}<br>Publisher: Open Source Nursing, opensourcenursing.ca</p>
 <h2>Licence</h2>
 <p>The text of this book is licensed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International licence (CC BY-NC-SA 4.0). You may share and adapt it for non-commercial purposes, provided that you give appropriate credit and distribute any adaptations under the same licence.</p>
 <p>The figures are third-party works that carry their own open licences (public domain, CC0, CC BY, CC BY-SA, CC BY-NC or CC BY-NC-SA). Each licence and its source are given in the figure caption. The figures are not covered by the book's licence; reuse each one under the terms of its own licence.</p>
 <p>{art.CREDIT}</p>
 <h2>How this book was made and reviewed</h2>
 {'<p><strong>This is a draft for review.</strong> Check each skill against current guidelines and your agency’s policy before you teach or use it.</p>' if backmatter.common.draft() else ''}
 <p>{backmatter.common.made()}</p>
 <h2>Accessibility</h2>
 <p>The online edition is designed to meet the Accessibility for Ontarians with Disabilities Act (AODA) and the Web Content Accessibility Guidelines (WCAG) 2.1 Level AA, with descriptive alternative text for every figure. This print edition is generated from the same source. It is a tagged PDF: headings, lists, tables, links and figure descriptions can be read by screen readers, and the bookmarks follow the chapters and sections.</p>
 <h2>How to cite this book</h2>
 <p>{book.chapter_record.cite_book("cns")}</p>
 <h2>Contact and errata</h2>
 <p>Corrections, suggestions and accessibility feedback are welcome: andrew@opensourcenursing.ca. Corrections and changes, with their dates, are listed at opensourcenursing.ca/errata.</p>
 <h2>Disclaimer</h2>
 <p>This book is an educational resource. Clinical practice must follow current guidelines, product monographs, agency policies, prescriber orders and the scope of practice set by your regulatory body. Reading about a skill does not make you competent to perform it: practise it in the lab and under supervision first. Medication doses and hold parameters are examples only.</p>
</section>
<section class="contents" id="contents" data-bm="Contents">
 <h1 class="fh">Contents</h1>
 <ol class="toc">{rows}</ol>
</section>
<section class="howto" id="how-to-use" data-bm="How to Use This Book">
 <h1 class="fh">How to Use This Book</h1>
 <p>Each chapter opens with its learning outcomes, mapped to the College of Nurses of Ontario (CNO) entry-to-practice competencies, and an introduction that all of its skills share. Then each skill has its own section: the purpose, your scope of practice, the equipment, a steps table, figures, lifespan notes, what to report and an example of documentation. Every chapter closes with a summary, key terms, an unfolding case, practice questions and a reference list.</p>
 {'<p><strong>This file is one chapter.</strong> The whole book, with its glossary, usual values, competency crosswalk and index, is at opensourcenursing.ca/Clinical_Nursing_Skills.</p>' if one else ''}
 <p><strong>Find something fast.</strong> The back of the whole book has the answers and rationales (Appendix A), every skill from A to Z (B), a glossary (C), abbreviations (D), usual values (E), the competency crosswalk (F) and an index. Printable checklists with the steps only are at opensourcenursing.ca.</p>
 <p><strong>The steps tables.</strong> Each step gives the action, the reason and the evidence behind it. A star <span class="star">★</span> marks a <strong>critical step</strong>: skip it or do it wrongly, and it could injure the client or you, with no later step to catch the mistake. The other steps matter too. The star shows where an error does harm by itself. Where the evidence has moved on from traditional teaching, the text says so.</p>
 <p><strong>Where the evidence comes from.</strong> {backmatter.common.HIERARCHY}</p>
 <p><strong>Types of evidence.</strong> {evidence.LEAD}</p>
 <dl class="evl">{''.join('<div><dt><strong>%s:</strong></dt> <dd>%s</dd></div>' % x for x in evidence.legend())}</dl>
 <p><strong>RPN and RN students.</strong> The skills, the steps and the critical steps are the same for both. RN students also need the RN Focus boxes and the questions marked RN, which deal with clients who are complex, less predictable or at higher risk, and with assigning care. RPN students are welcome to use them too.</p>
 <p><strong>New competencies in 2027.</strong> {backmatter.REVISION}</p>
 <p><strong>An Ontario book.</strong> The laws, the scope of practice and the competencies in this book are Ontario's. If you study or work somewhere else in Canada, the steps and the evidence still apply, but check your own regulator's rules wherever you see a Scope in Practice box.</p>
 <p><strong>What is not here.</strong> This book covers the core skills of a practical nursing or nursing program. It does not teach implanted port access, ear irrigation, putting on casts, splints and bandages, or a full mental status examination. It also has no section on admission and transfer as a process. Learn these from your program, your agency's policy and a qualified teacher. Some topics are taught inside another skill: the 12-lead electrocardiogram and heart monitors (Section 6.4), cast care (6.7), dementia and aphasia (6.9), flushing an eye (12.6), fluid under the skin (14.3), parenteral nutrition (14.11), suicide and abuse (18.6), and going home (1.6).</p>
 <p><strong>Your agency comes first.</strong> Policies, products and orders differ between agencies. When this book and your agency's policy differ, follow the policy, and ask why.</p>
 <p>Coloured boxes mark material with a particular purpose:</p>
 <div class="legend2">{legend}</div>
 <p>The names of clients and nurses in the cases and examples are invented. Values are given in SI units.</p>
</section>
'''


def part_page(num, name, chs):
    return book.unit_page(num, name, chs).replace('>Unit %s<' % num, '>Part %s<' % num).replace('"Unit %s ·' % num, '"Part %s ·' % num)


CSS = r'''
/* what only the skills book has */
.star { color: #b3261e }
table.steps, table.lo { table-layout: fixed }
table.steps tbody th { white-space: nowrap }
table.steps tr.crit td:nth-child(2) { font-weight: 700 }
table.steps td:last-child { font-size: 7.9pt; color: #55616f; overflow-wrap: break-word }
table.steps .evt { display: block; margin-top: 1.5pt; font-size: 7.4pt; font-weight: 700; line-height: 1.2; color: #1d2733 }
.docnote { font-family: "Atkinson Mono", "Consolas", monospace; font-size: 8.5pt; line-height: 1.45; background: #f4f6f9; border-left: 4pt solid #1e3a5f; padding: 7pt 10pt; margin: 8pt 0 12pt; overflow-wrap: anywhere; clear: both; break-inside: avoid-page }
dl.sbar { break-inside: avoid-page }
dl.sbar dt { width: 16pt; height: 14pt; margin: 0 0 -14pt }     /* not a float: WeasyPrint sometimes set the text a line too low */
dl.sbar dd { margin: 0 0 4pt 18pt }
.legend-star { font-size: 9pt; color: #55616f }
.inthis li { font-size: 9.4pt; line-height: 1.3 } .inthis a { padding: 2.3pt 0 } .tight .inthis li { font-size: 9pt; line-height: 1.25 } .tight .inthis a { padding: 1.3pt 0 }      /* the list stays on the opening page: check_pdf.py */
.revstat { font-size: 9pt; line-height: 1.35; margin: -8pt 0 12pt; color: #1d2733 } .tight .revstat { font-size: 8.6pt; margin: -10pt 0 9pt }
.evl { columns: 2; column-gap: 14pt; margin: 3pt 0 6pt } .evl div { break-inside: avoid; margin: 0 0 2.5pt } .evl dt, .evl dd { display: inline; margin: 0 }
ul.small { font-size: 7.6pt; line-height: 1.32; padding-left: 12pt }
ul.small li { margin-bottom: 1.5pt }
h3.stage { margin-top: 18pt }
figure img { max-height: 270pt }
.fig-row { gap: 14pt; break-inside: avoid; margin: 12pt 0 13pt }
.fig-row figure { width: 236pt; flex: none; margin: 0 }
.bx-rn-focus { background: #f2f5f2; border-color: #35605a } .bx-rn-focus .bx-label { color: #35605a }
/* the close of a chapter runs on, so that a few last key terms do not leave a page nearly empty */
.pg-terms, .pg-case, .pg-q { break-before: auto }
.toc li li { font-size: 9.6pt } .toc li a { padding: .8pt 0 }
.howto { font-size: 8.9pt; line-height: 1.33 } .howto p { margin-bottom: 4pt } .howto .box { font-size: 8.5pt; padding-top: 3pt; padding-bottom: 3pt; margin: 4pt 0 }
.legend2 { columns: 2; column-gap: 12pt; margin: 2pt 0 6pt } .legend2 .box { break-inside: avoid; margin: 0 0 5pt }
/* questions */
.qmatrix { margin: 4pt 0 6pt } .qmatrix td, .qmatrix thead th:not(:first-child) { text-align: center } .qmatrix tbody th { font-weight: 400; color: inherit }
.qwrite { margin: 5pt 0 } .qdata table { margin: 0 0 6pt }
/* the back of the book */
.back { break-before: page } .back h1 { font-size: 24pt; margin: 0 0 9pt; padding-bottom: 8pt; border-bottom: 1.6pt solid #1e3a5f; string-set: run attr(data-run), sec attr(data-run); bookmark-label: attr(data-bm); bookmark-level: 1 }
.back .opnum { font-size: 26pt; margin: 0 0 4pt } .back .lead { font-size: 10.5pt; margin: 0 0 12pt }
.sn { color: #55616f; font-size: 8.4pt; white-space: nowrap }
.azlist { list-style: none; padding: 0; margin: 0; columns: 2; column-gap: 24pt; font-size: 9.2pt; line-height: 1.32 }
.azlist li { break-inside: avoid; margin: 0 0 3.5pt; padding-left: 10pt; text-indent: -10pt } .azlist .pg { font-weight: 700; color: #1e3a5f }
.abbr { columns: 2; column-gap: 24pt; margin: 0; font-size: 9pt; line-height: 1.32 } .abbr div { break-inside: avoid; margin: 0 0 4pt; padding-left: 58pt }
.abbr dt { float: left; margin-left: -58pt; width: 55pt; font-weight: 700; color: #1e3a5f } .abbr dd { margin: 0 }
.gathered th:last-child, .gathered td:last-child { white-space: nowrap; width: 76pt }
.cross { table-layout: fixed }
.ix .mainpg { font-weight: 700 }
.index { columns: 3; column-gap: 18pt; font-size: 8.6pt; line-height: 1.32 }
.ix { margin: 0 0 2.4pt; padding-left: 9pt; text-indent: -9pt; orphans: 1; widows: 1 } .ixl { font-size: 11pt; font-weight: 700; color: #b3261e; margin: 8pt 0 3pt; break-after: avoid }
'''


def mono_css():
    """The site's typewriter face, used for the documentation examples."""
    css = []
    for f in sorted(glob.glob(os.path.join(book.SITE_FONTS, '*mono*.woff2'))):
        m = re.search(r'-(\d{3})(-italic)?-', os.path.basename(f))
        css.append('@font-face{font-family:"Atkinson Mono";src:url("%s");font-weight:%s;font-style:%s;unicode-range:%s}'
                   % (book.uri(f), m.group(1) if m else '400', 'italic' if m and m.group(2) else 'normal', book.ranges(f)))
    return '\n'.join(css)


def document(only=()):
    chs = [Chapter(d) for d in load_chapters()]
    if only:
        chs = [c for c in chs if c.n in only]
    for c in chs:
        book.LEADS[str(c.n)] = book.esc(c.d['meta']['intro'])
    for entry, pattern in (backmatter.index_terms(backmatter.chapters()) if not only or os.environ.get('BACK') else {}).items():
        flags = 0 if re.search('[A-Z]{2}', entry) else re.I
        INDEX.terms[entry] = (None, '') if pattern is None else (re.compile(pattern, flags), entry.lower() if pattern.lower().startswith(r"\b" + re.escape(entry.lower())) else '')
    parts = [front(chs)]
    for num, name, has in PARTS:
        inside = [c for c in chs if c.n in has]
        if inside and len(chs) > 1:
            parts.append(part_page(num, name, inside))
        parts += [c.build() for c in inside]
    book.log('chapters built; figures:', dict(book.WRAPS), len(PAIRED), 'of them side by side')
    parts.append('<section class="appendix" id="appendix-a"><div class="opener"><p class="opnum"><span>Appendix</span> A</p>'
                 '<h1 data-run="Appendix A · Answers and Rationales" data-bm="Appendix A · Answers and Rationales">Answers and Rationales</h1>'
                 '<p class="lead">Answers and rationales for every case and practice question, grouped by chapter. Each answer links back to its question, and each question links here. Try the question first, then check your reasoning against the rationale.</p></div>'
                 '<section class="answersec"><div class="answers">%s</div></section></section>' % ''.join(c.answers() for c in chs))
    if INDEX.terms:
        for entry, n, pid in backmatter.index_skills(backmatter.chapters()):
            if not only or n in only:
                INDEX.skill(entry, 'c%d-%s' % (n, pid))
        parts.append(back_matter(chs))
    head = ('<title>%s</title><meta name="author" content="%s"><meta name="description" content="%s">'
            '<meta name="keywords" content="clinical nursing skills, psychomotor skills, Canada, Ontario, RPN, RN, open textbook">' % (TITLE, AUTHOR, BLURB))
    return ('<!DOCTYPE html><html lang="en-CA"><head><meta charset="utf-8">%s<style>%s\n%s\n%s\n%s\n@page unit { background: #1e3a5f url(%s) no-repeat 0 558.8pt / 612pt 190pt }</style></head><body>%s</body></html>'
            % (head, book.font_css(), mono_css(), book.CSS, page_layout.CSS + COLUMN_CSS + CSS, art.unit_band(), page_layout.band('\n'.join(parts))))


CHAPTER_PDFS = os.path.join(os.path.dirname(OUT), 'chapters')


def one_by_one(which):
    """chapters: a PDF of each chapter, beside the whole book, with the same name as its web page."""
    import subprocess
    os.makedirs(CHAPTER_PDFS, exist_ok=True)
    for d in load_chapters():
        n = int(d['meta']['chapter'])
        if which and n not in which:
            continue
        name = next(f for f in os.listdir(os.path.dirname(OUT)) if f.startswith('CNS%02d_' % n) and f.endswith('.html'))
        env = dict(os.environ, OUT_PDF=os.path.join(CHAPTER_PDFS, name[:-5] + '.pdf'))
        env.pop('BACK', None)
        subprocess.run([sys.executable, os.path.abspath(__file__), str(n)], env=env, check=True)


def main():
    t0 = time.time()
    if 'chapters' in sys.argv:
        return one_by_one([int(x) for x in sys.argv[1:] if x.isdigit()])
    doc = document([int(x) for x in sys.argv[1:] if x.isdigit()])
    if os.environ.get('SAVE_HTML'):
        open(os.environ['SAVE_HTML'], 'w', encoding='utf-8').write(doc)
    book.log('html ready (%d KB); laying out pages' % (len(doc) // 1024))
    from weasyprint import HTML
    figure_wrap.keep_whole()
    out = os.environ.get('OUT_PDF', OUT)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    # on the website, pictures are resampled to 110 dpi at the size they print: Cloudflare will not publish a file over 25 MiB
    look = dict(dpi=300, jpeg_quality=90) if PRINT else dict(dpi=110, jpeg_quality=68)
    laid = HTML(string=doc, base_url=ROOT).render(pdf_tags=True, custom_metadata=True, optimize_images=True, **look)
    where = {}
    for n, page in enumerate(laid.pages, 1):
        for a in page.anchors:
            if re.match(r'ix|c\d+-s\d+-\d+$', a):
                where.setdefault(a, n)                  # a long section is on many pages: the index gives its first one
    book.log('%d pages laid out' % len(laid.pages))
    laid.write_pdf(out, pdf_tags=True, custom_metadata=True, optimize_images=True, **look)
    if where and len(sys.argv) == 1 + PRINT:
        split = lambda m: {a for e, (p, _) in INDEX.terms.items() for a in [x for _, x in INDEX.found.get(e, [])]
                           if a in m and any(m.get(b) == m[a] for _, b in INDEX.found[e] if b != a)}
        twice = [e for e, L in INDEX.entries() if len({where.get(a) for a in L}) < len(L)]          # what this PDF really prints
        if twice or split(where) != split(SAME):
            book.log('NOTE: the index lists some pages twice or leaves one out. Run this again: it now knows where the pages are. Listed twice: %d' % len(twice))
        json.dump(where, open(PAGES, 'w', encoding='utf-8'))
    book.log('written (%.1f MB)' % (os.path.getsize(out) / 1e6))
    if not os.environ.get('NO_SLIM'):                  # leave this step out for a quick look at the layout
        slim_pdf.slim(out, out)
    size = os.path.getsize(out)
    book.log('wrote %s (%.1f MB) in %.0f s' % (out, size / 1e6, time.time() - t0))
    if len(sys.argv) == 1 + PRINT:                     # the whole book: every page pointer must land where it says
        import check_pdf
        bad, counted = check_pdf.check(*check_pdf.read(out))
        for x in bad:
            book.log('PROBLEM: ' + x)
        book.log('page pointers checked: %s; %d problems' % (', '.join('%d %s' % (v, k) for k, v in counted.items()), len(bad)))
    if size > 25 * 1024 * 1024 and not PRINT:
        book.log('WARNING: over 25 MiB, so Cloudflare will not publish it')


if __name__ == '__main__':
    main()
