"""Make the files that instructors can change: each chapter as a Word document, and its questions as a quiz file for Canvas.

Run from the site folder (PowerShell), after optimize_site.py:
    python _tools\\make_editable.py            the chapters that changed since the last time
    python _tools\\make_editable.py all        every chapter
    python _tools\\make_editable.py Ch06       one chapter
It writes <book>/editable/<chapter>.docx and <chapter>_Canvas.zip, and
the list on instructor-files.html. The words come from the plain copy
of the chapter (#osn-static) and the questions from its data block, so nothing is typed twice. editable.json remembers which version of
each chapter was used; optimize_site.py says when a chapter has moved on.

The Canvas file is QTI 1.2 in the form that Canvas itself exports. The formats that Canvas does not have become the nearest one it has:
    put in order -> matching            choose one for each row, drop-down -> drop-downs
    bow-tie      -> three questions, one for each part
The text of a case is a "text only" item before its questions.
Needs: python-docx, beautifulsoup4, lxml, pillow, and playwright with its own Chrome for the drawings in Survival Math.
"""
import collections
import concurrent.futures
import copy
import datetime
import glob
import hashlib
import html
import io
import json
import os
import re
import sys
import zipfile
from urllib.parse import urljoin

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import static_chapter

SITE = "https://opensourcenursing.ca/"
VERSION = "1"                                           # change it when this script changes what it writes
RECORD = os.path.join(HERE, "editable.json")
PAGE = "instructor-files.html"
BOOKS = [("Medical-Surgical_Nursing", "Ch[0-9][0-9]_*.html"), ("Clinical_Nursing_Skills", "CNS[0-9][0-9]_*.html"), ("Survival_Math", "SM[0-9A-Z]*_*.html")]
SKIP = {"vh", "osn-s-hid", "osn-x-row", "osn-s-note", "sm-figtext", "pager"}
NAVY, RED, GREY = "1E3A5F", "B3261E", "4A5566"
LICENCE = "https://creativecommons.org/licenses/by-nc-sa/4.0/"


def read(path):
    with open(path, encoding="utf-8", newline="") as fh:
        return fh.read()


def data_of(text):
    m = re.search(r'<script id="data" type="application/json">(.*?)</script>', text, re.S)
    return json.loads(m[1]) if m else None


def static_of(text):
    return re.search(r'<div id="osn-static"[^>]*>(.*?)<!--/osn-static--></div>', text, re.S)[1]


def chapters():
    out = []
    for book, pattern in BOOKS:
        for f in sorted(glob.glob(os.path.join(ROOT, book, pattern))):
            t = read(f)
            if '<div id="osn-static"' in t:
                out.append((book, os.path.basename(f)[:-5]))
    return out


def mark(text):
    return hashlib.sha256((VERSION + static_of(text)).encode("utf-8")).hexdigest()[:12]


def stale():
    """The chapters whose words changed after their files were made (optimize_site.py shows this)."""
    made = json.loads(read(RECORD)) if os.path.exists(RECORD) else {}
    return [n for b, n in chapters() if made.get(n) != mark(read(os.path.join(ROOT, b, n + ".html")))]


def in_a_line(soup):
    """Fractions and calculator keys are drawn by the page's styles. In a line of text they need brackets and spaces:
    5 mL over 250 mg, times 400 mg becomes (5 mL / 250 mg) \u00d7 400 mg."""
    for f in soup.find_all(class_="frac"):
        top, under = [c for c in f.children if getattr(c, "name", None)]
        if under.get_text(strip=True) == "1":
            under.decompose()
        else:
            top.insert_before("("); top.insert_after(" / "); under.insert_after(")")
        for c in f.parent.find_all(class_="x"):             # the signs beside it
            c.insert_before(" "); c.insert_after(" ")
            del c["class"]
        del f["class"]
    for k in soup.find_all(class_="keys"):
        for e in k.find_all(["kbd", "span"]):
            e.insert_after(" ")
    return soup


def label(M):
    return "%s: %s" % (M.get("label") or "Chapter %s" % M["chapter"], html.unescape(re.sub(r"<[^>]+>", "", M["title"])))


def same_zip(parts):
    """A zip file that is the same every time its contents are."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name, body in parts:
            info = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_STORED if name.endswith((".jpg", ".png")) else zipfile.ZIP_DEFLATED
            z.writestr(info, body)
    return buf.getvalue()


# ================================================================ Word
def picture(src, folder, drawn):
    """The bytes of a picture for Word (no WebP or SVG, at most 900 pixels wide), with its width and height."""
    from PIL import Image
    path = os.path.normpath(os.path.join(ROOT, folder, src))
    if src in drawn:
        body = drawn[src]
        im = Image.open(io.BytesIO(body))
        return body, "png", im.width / 2, im.height / 2
    im = Image.open(path)
    im.load()
    w, h = im.size
    if w > 900:
        im = im.resize((900, round(h * 900 / w)), Image.LANCZOS)
    if im.mode not in ("RGB", "L"):
        flat = Image.new("RGB", im.size, "white")
        rgba = im.convert("RGBA")
        flat.paste(rgba, mask=rgba.getchannel("A"))
        im = flat
    kinds = []
    b = io.BytesIO(); im.save(b, "JPEG", quality=76, optimize=True); kinds.append((b.getvalue(), "jpg"))
    if path.lower().endswith(".png"):
        b = io.BytesIO(); im.save(b, "PNG", optimize=True); kinds.append((b.getvalue(), "png"))
    body, kind = min(kinds, key=lambda k: len(k[0]) * (1 if k[1] == "jpg" else 0.6))       # a drawing stays sharp as PNG
    return body, kind, im.width, im.height


class Word:
    BLOCK = {"p", "div", "section", "article", "aside", "ul", "ol", "dl", "table", "figure", "details", "blockquote", "h1", "h2", "h3", "h4", "h5", "h6", "nav", "header", "footer"}
    LINES = {"who", "what", "lbl", "f", "short", "evt", "credit"}      # spans that stand on a line of their own on the page

    def __init__(self, book, name, D, drawn):
        import docx
        from docx.shared import Pt, Inches, RGBColor
        self.docx, self.Pt, self.Inches, self.RGB = docx, Pt, Inches, RGBColor
        self.book, self.name, self.M, self.drawn = book, name, D["meta"], drawn
        self.url = SITE + book + "/" + name
        self.doc = docx.Document()
        self.cont, self.mode, self.fill, self.depth = self.doc, None, None, 0
        self.ids, self.marks = set(), 0
        self.styles()

    # ---------------------------------------------------------- set-up
    def styles(self):
        from docx.enum.style import WD_STYLE_TYPE
        from docx.oxml import OxmlElement, parse_xml
        from docx.oxml.ns import qn, nsdecls
        self.qn, self.El, self.parse, self.ns = qn, OxmlElement, parse_xml, nsdecls("w")
        d, P = self.doc, self.Pt
        s = d.sections[0]
        s.page_width, s.page_height = self.Inches(8.5), self.Inches(11)
        s.left_margin = s.right_margin = self.Inches(1)
        s.top_margin = s.bottom_margin = self.Inches(0.9)
        st = d.styles

        def look(style, size, bold=None, colour=None, before=0, after=6, keep=False, italic=None):
            f = style.font
            f.name, f.size = "Calibri", P(size)
            rpr = style.element.get_or_add_rPr()
            fonts = rpr.find(qn("w:rFonts"))
            for a in list(fonts.attrib):
                if "Theme" in a or "theme" in a:
                    del fonts.attrib[a]
            for a in ("ascii", "hAnsi", "cs", "eastAsia"):
                fonts.set(qn("w:" + a), "Calibri")
            f.bold, f.italic = bold, italic
            if colour:
                f.color.rgb = self.RGB.from_string(colour)
            p = style.paragraph_format
            p.space_before, p.space_after, p.keep_with_next = P(before), P(after), keep
        look(st["Normal"], 11)
        st["Normal"].paragraph_format.line_spacing = 1.08
        lang = OxmlElement("w:lang"); lang.set(qn("w:val"), "en-CA")
        st["Normal"].element.get_or_add_rPr().append(lang)
        look(st["Title"], 24, True, NAVY, 0, 6, True)
        b = st["Title"].element.pPr.find(qn("w:pBdr"))
        if b is not None:
            st["Title"].element.pPr.remove(b)
        for n, size, before, after in ((1, 18, 22, 6), (2, 14, 16, 4), (3, 12, 12, 3), (4, 11, 10, 2), (5, 11, 8, 2)):
            look(st["Heading %d" % n], size, True, NAVY, before, after, True)
        look(st["Caption"], 9.5, False, GREY, 0, 10)
        for name, kw in (("Answer", dict(size=10.5, colour="2B3A2E", after=4)), ("Box Title", dict(size=11, bold=True, colour=RED, before=8, after=2, keep=True)),
                         ("Question Label", dict(size=9.5, bold=True, colour=GREY, before=14, after=2, keep=True)), ("Table Title", dict(size=10.5, bold=True, colour=NAVY, before=10, after=4, keep=True)),
                         ("Formula", dict(size=12, bold=True, colour=NAVY, after=4)), ("Table Text", dict(size=10, after=2))):
            new = st.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
            new.base_style = st["Normal"]
            look(new, **kw)
            new.quick_style = True
        ppr = st["Answer"].element.get_or_add_pPr()
        ppr.append(parse_xml('<w:pBdr %s><w:left w:val="single" w:sz="18" w:space="8" w:color="5B8C6A"/></w:pBdr>' % self.ns))
        self.order(ppr)
        link = st.add_style("Hyperlink", WD_STYLE_TYPE.CHARACTER)
        link.font.color.rgb = self.RGB.from_string("1F4E9E"); link.font.underline = True
        # lists: one pattern for bullets, one for numbers, one for lettered options
        self.numbering = d.part.numbering_part.element
        for old in list(self.numbering):
            self.numbering.remove(old)
        for i, fmts in enumerate((("bullet",) * 4, ("decimal", "lowerLetter", "lowerRoman", "decimal"), ("upperLetter", "decimal", "lowerLetter", "decimal"))):
            lv = "".join('<w:lvl w:ilvl="%d"><w:start w:val="1"/><w:numFmt w:val="%s"/><w:lvlText w:val="%s"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="%d" w:hanging="360"/></w:pPr>%s</w:lvl>'
                         % (k, f, "\u2022" if f == "bullet" else "%%%d." % (k + 1), 360 * (k + 1), '<w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/></w:rPr>' if f == "bullet" else "")
                         for k, f in enumerate(fmts))
            self.numbering.append(parse_xml('<w:abstractNum %s w:abstractNumId="%d"><w:multiLevelType w:val="multilevel"/>%s</w:abstractNum>' % (self.ns, i, lv)))
        self.nums = 0
        self.bullets = self.new_list(0)
        M, cp = self.M, d.core_properties
        cp.title, cp.author, cp.subject, cp.language = label(M), "Andrew Lee", M["book"], "en-CA"
        cp.keywords, cp.comments = "open textbook; CC BY-NC-SA 4.0", "Editable copy of " + self.url
        cp.last_modified_by, cp.revision = "OpenSourceNursing.ca", 1
        cp.created = cp.modified = datetime.datetime(2026, 1, 1)
        foot = s.footer.paragraphs[0]
        r = foot.add_run("%s \u00b7 %s \u00b7 CC BY-NC-SA 4.0 \u00b7 Page " % (M["book"], M.get("label") or "Chapter %s" % M["chapter"]))
        r.font.size = P(9)
        r = foot.add_run(); r.font.size = P(9)
        for kind, text in (("begin", None), (None, "PAGE"), ("end", None)):
            e = OxmlElement("w:fldChar" if kind else "w:instrText")
            if kind:
                e.set(qn("w:fldCharType"), kind)
            else:
                e.text = text
            r._r.append(e)

    PPR = ("pStyle keepNext keepLines pageBreakBefore framePr widowControl numPr suppressLineNumbers pBdr shd tabs suppressAutoHyphens kinsoku wordWrap overflowPunct topLinePunct autoSpaceDE "
           "autoSpaceDN bidi adjustRightInd snapToGrid spacing ind contextualSpacing mirrorIndents suppressOverlap jc textDirection textAlignment textboxTightWrap outlineLvl divId cnfStyle rPr").split()

    def order(self, ppr):
        """Word is strict about the order of the settings of a paragraph."""
        kids = sorted(ppr, key=lambda e: self.PPR.index(e.tag.split("}")[1]) if e.tag.split("}")[1] in self.PPR else 99)
        for k in kids:
            ppr.remove(k); ppr.append(k)

    def new_list(self, pattern, start=None):
        self.nums += 1
        over = "" if start is None else '<w:lvlOverride w:ilvl="0"><w:startOverride w:val="%d"/></w:lvlOverride>' % start
        if start is not None:
            over += "".join('<w:lvlOverride w:ilvl="%d"><w:startOverride w:val="1"/></w:lvlOverride>' % k for k in (1, 2, 3))
        self.numbering.append(self.parse('<w:num %s w:numId="%d"><w:abstractNumId w:val="%d"/>%s</w:num>' % (self.ns, self.nums, pattern, over)))
        return self.nums

    # ---------------------------------------------------------- paragraphs and words
    def para(self, style="Normal"):
        in_cell = self.cont is not self.doc
        if self.mode == "answer" and style in ("Normal", "Heading 3", "Heading 4", "Heading 5"):
            style = "Answer"
        elif in_cell and style == "Normal":
            style = "Table Text"
        first = in_cell and len(self.cont.paragraphs) == 1 and not self.cont.tables and not self.cont.paragraphs[0]._p.findall(self.qn("w:r")) and not getattr(self.cont, "_used", False)
        p = self.cont.paragraphs[0] if first else self.cont.add_paragraph()
        if in_cell:
            self.cont._used = True
        p.style = self.doc.styles[style]
        if self.fill and not in_cell and self.mode != "answer":
            ppr = p._p.get_or_add_pPr()
            ppr.append(self.parse('<w:pBdr %s><w:left w:val="single" w:sz="24" w:space="8" w:color="%s"/></w:pBdr>' % (self.ns, NAVY)))
            ppr.append(self.parse('<w:shd %s w:val="clear" w:color="auto" w:fill="%s"/>' % (self.ns, self.fill)))
            self.order(ppr)
        self.fresh = True
        return p

    def listed(self, p, num, level):
        ppr = p._p.get_or_add_pPr()
        ppr.append(self.parse('<w:numPr %s><w:ilvl w:val="%d"/><w:numId w:val="%d"/></w:numPr>' % (self.ns, min(level, 3), num)))
        self.order(ppr)
        p.paragraph_format.space_after = self.Pt(3)

    def bookmark(self, p, node):
        for i in [node.get("id")] + node.get("data-also", "").split():
            if not i or i not in self.wanted or i in self.ids:
                continue
            self.ids.add(i); self.marks += 1
            a, b = self.El("w:bookmarkStart"), self.El("w:bookmarkEnd")
            a.set(self.qn("w:id"), str(self.marks)); a.set(self.qn("w:name"), self.anchor(i)); b.set(self.qn("w:id"), str(self.marks))
            at = 1 if p._p.pPr is not None else 0
            p._p.insert(at, a); p._p.insert(at + 1, b)

    @staticmethod
    def anchor(i):
        return ("b_" + re.sub(r"\W", "_", i))[:40]

    def run(self, p, text, fmt, link=None):
        text = re.sub(r"[ \t\r\n]+", " ", text)
        if self.fresh:
            text = text.lstrip(" ")
        if not text:
            return
        self.fresh = text.endswith(" ")
        r = p.add_run(text)
        if fmt.get("b"): r.bold = True
        if fmt.get("i"): r.italic = True
        if fmt.get("sub"): r.font.subscript = True
        if fmt.get("sup"): r.font.superscript = True
        if fmt.get("s"): r.font.strike = True
        if fmt.get("red"): r.font.color.rgb = self.RGB.from_string(RED)
        if link:
            r.style = self.doc.styles["Hyperlink"]
            h = self.El("w:hyperlink")
            if link.startswith("#"):
                h.set(self.qn("w:anchor"), self.anchor(link[1:]))
            else:
                h.set(self.qn("r:id"), p.part.relate_to(link, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True))
            p._p.append(h); h.append(r._r)

    def inline(self, p, node, fmt, link=None):
        from bs4 import NavigableString, Tag, Comment
        if isinstance(node, Comment):
            return
        if isinstance(node, NavigableString):
            return self.run(p, str(node), fmt, link)
        cls = set(node.get("class") or [])
        if cls & SKIP or node.name in ("button", "script", "style", "form"):
            return
        self.bookmark(p, node)
        if node.name == "br":
            p.add_run().add_break(); self.fresh = True
            return
        if node.name in ("img", "svg"):
            return self.image(p, node)
        f = dict(fmt)
        if node.name in ("strong", "b", "th", "dfn") or cls & {"who", "lbl", "what", "sm-give"}: f["b"] = "what" not in cls
        if node.name in ("em", "i"): f["i"] = True
        if node.name in ("sub", "sup", "s"): f[node.name] = True
        if "star" in cls: f["red"] = True
        if node.name == "a" and node.get("href"):
            h = node["href"]
            if h.startswith("#"):
                link = h if h[1:] in self.wanted else self.url + h
            elif h.startswith("mailto:"):
                link = h
            else:
                link = urljoin(self.url, h)
        kids = list(node.children)
        if (cls & self.LINES) and p.runs and not self.fresh_line(p):
            p.add_run().add_break(); self.fresh = True
        for c in kids:
            self.inline(p, c, f, link)

    @staticmethod
    def fresh_line(p):
        last = p.runs[-1]._r if p.runs else None
        return last is None or (len(last) and last[-1].tag.endswith("}br"))

    def image(self, p, node):
        if node.name == "svg":
            src = node.get("data-key"); alt = node.get("data-alt") or node.get("aria-label") or ""
        else:
            src, alt = node["src"], node.get("alt") or ""
        body, kind, w, h = picture(src, self.book, self.drawn)
        wide = 5.2 if self.cont is self.doc else 2.4
        inch = min(wide, w / 150 if w >= 600 else w / 110, 3.9 * w / h)
        shape = p.add_run().add_picture(io.BytesIO(body), width=self.Inches(inch))
        shape._inline.docPr.set("descr", alt); shape._inline.docPr.set("name", "Picture")
        self.fresh = True

    # ---------------------------------------------------------- blocks
    def blocks(self, node, style="Normal", lead=None):
        """The children of a node, with loose words gathered into paragraphs. lead(p) prepares the first paragraph (a list item)."""
        from bs4 import NavigableString, Tag, Comment
        p = None
        for c in list(node.children):
            if isinstance(c, Comment):
                continue
            if isinstance(c, Tag) and (c.name in self.BLOCK or (c.find(list(self.BLOCK)) and c.name not in ("svg", "table"))):
                if set(c.get("class") or []) & SKIP:
                    continue
                p = None
                if lead and c.name in ("p", "div"):
                    lead_now, lead = lead, None
                    self.block(c, style, lead_now)
                else:
                    self.block(c, style)
                continue
            if isinstance(c, NavigableString) and not c.strip() and p is None:
                continue
            if isinstance(c, Tag) and (set(c.get("class") or []) & SKIP or c.name in ("button", "form", "script", "style")):
                continue
            if p is None:
                p = self.para(style)
                if lead:
                    lead(p); lead = None
            self.inline(p, c, {})

    def block(self, n, style="Normal", lead=None):
        cls, name = set(n.get("class") or []), n.name
        if cls & SKIP or name in ("nav", "form"):
            return
        if "sm-card" in cls:
            who, what = n.find(class_="who"), n.find(class_="what")
            p = self.para(style)
            self.run(p, who.get_text() + ": ", {"b": True}); self.fresh = True
            for c in what.children:
                self.inline(p, c, {})
            return
        if cls & {"sm-formula"}:
            for c in n.find_all(recursive=False):
                p = self.para("Table Title" if "lbl" in (c.get("class") or []) else "Formula")
                for k in c.children:
                    self.inline(p, k, {})
            return
        if "keys" in cls:
            p = self.para(style)
            self.run(p, "Calculator keys: ", {"b": True}); self.fresh = True
            for c in n.children:
                self.inline(p, c, {})
            return
        if re.fullmatch(r"h[1-6]", name):
            level = int(name[1])
            box = cls & {"box-title"} or (self.fill and level > 2)
            p = self.para("Title" if level == 1 else "Box Title" if box else "Heading %d" % min(level - 1, 5))
            self.bookmark(p, n)
            for c in n.children:
                self.inline(p, c, {})
            return
        if name == "p":
            if "osn-s-tags" in cls:
                style = "Question Label"
            elif cls & {"box-title", "box-label"}:
                style = "Box Title"
            p = self.para(style)
            if lead:
                lead(p)
            self.bookmark(p, n)
            for c in n.children:
                self.inline(p, c, {})
            return
        if "box-type" in cls:
            p = self.para("Box Title")
            for c in n.children:
                self.inline(p, c, {})
            return
        if name in ("ul", "ol"):
            return self.list(n, style)
        if name == "dl":
            from bs4 import Tag
            for c in n.find_all(["dt", "dd"]):
                if c.name == "dt":
                    p = self.para(style)
                    p.paragraph_format.space_after = self.Pt(0); p.paragraph_format.keep_with_next = True
                    self.bookmark(p, c)
                    for k in c.children:
                        self.inline(p, k, {"b": True})
                else:
                    def indent(q):
                        q.paragraph_format.left_indent = self.Inches(0.25)
                    self.blocks(c, style, indent)
            return
        if name == "table":
            return self.table(n)
        if name == "figure":
            return self.figure(n)
        if name == "details":
            s = n.find("summary")
            old, self.mode = self.mode, "answer"
            oldfill, self.fill = self.fill, None
            for c in n.find_all(recursive=False):
                if c is not s:
                    self.block(c, style)
            self.mode, self.fill = old, oldfill
            return
        old = self.fill
        if (name == "aside" or "box" in cls) and self.cont is self.doc:
            self.fill = "F1F5FA"
        self.pass_id(n)
        if "sm-step" in cls:
            b = n.find("b", recursive=False)
            if b is not None:
                p = self.para(style); p.paragraph_format.keep_with_next = True
                self.run(p, b.get_text(), {"b": True}); b.decompose()
        self.blocks(n, style, lead)
        if self.fill and not old and self.cont is self.doc:
            self.fill = None
            self.doc.add_paragraph().paragraph_format.space_after = self.Pt(2)      # keeps two boxes in a row apart
        self.fill = old

    @staticmethod
    def pass_id(n):
        """A link to a section leads to its first paragraph."""
        if n.get("id"):
            target = n.find(["h1", "h2", "h3", "h4", "p", "li"])
            if target is not None:
                target["data-also"] = (target.get("data-also", "") + " " + n["id"]).strip()

    def list(self, n, style):
        if n.name == "ul":
            num = self.bullets
        else:
            num = self.new_list(2 if (n.get("type") or "") == "A" else 1, int(n.get("start") or 1))
        level, self.depth = self.depth, self.depth + 1
        for li in n.find_all("li", recursive=False):
            def lead(p, li=li):
                self.listed(p, num, level); self.bookmark(p, li)
            self.blocks(li, style, lead)
        self.depth = level

    def figure(self, n):
        cap = n.find("figcaption")
        for im in n.find_all(["img", "svg"]):
            p = self.para()
            p.paragraph_format.keep_with_next = cap is not None
            p.paragraph_format.space_before = self.Pt(8)
            self.bookmark(p, n)
            self.image(p, im)
        if cap is not None:
            p = self.para("Caption")
            for c in cap.children:
                self.inline(p, c, {})

    def table(self, n):
        cap = n.find("caption")
        if cap is not None and self.cont is self.doc:
            p = self.para("Table Title")
            self.bookmark(p, n)
            for c in cap.children:
                self.inline(p, c, {})
        rows = [r for r in n.find_all("tr") if r.find_parent("table") is n]
        grid, width = {}, 0
        for y, tr in enumerate(rows):
            x = 0
            for c in tr.find_all(["td", "th"], recursive=False):
                while (y, x) in grid:
                    x += 1
                a, b = int(c.get("colspan") or 1), min(int(c.get("rowspan") or 1) or 1, len(rows) - y)
                for i in range(b):
                    for j in range(a):
                        grid[y + i, x + j] = (c, y, x, b, a)
                x += a; width = max(width, x)
        if not rows or not width:
            return
        t = self.cont.add_table(len(rows), width) if self.cont is self.doc else self.cont.add_table(len(rows), width)
        t.style = self.doc.styles["Table Grid"]
        pr = t._tbl.tblPr
        w = pr.find(self.qn("w:tblW"))
        if w is None:
            w = self.El("w:tblW"); pr.append(w)
        w.set(self.qn("w:type"), "pct"); w.set(self.qn("w:w"), "5000")
        # share the width by how much each column has to say, so it also looks right where Word does not size it again
        need = [1] * width
        for (y, x), (c, y0, x0, b, a) in grid.items():
            if (y, x) == (y0, x0) and a == 1:
                s = c.get_text(" ", strip=True)
                need[x] = max(need[x], min(60, len(s)) ** 0.75 + 2, max([len(q) for q in s.split()] or [1]) * 1.0)
        full = 9360 if self.cont is self.doc else 4000
        for g, k in zip(t._tbl.tblGrid.findall(self.qn("w:gridCol")), need):
            g.set(self.qn("w:w"), str(round(full * k / sum(need))))
        outer, fill, depth = self.cont, self.fill, self.depth
        self.fill, self.depth = None, 0
        cells = [list(r.cells) for r in t.rows]
        for (y, x), (c, y0, x0, b, a) in sorted(grid.items()):
            if (y, x) != (y0, x0):
                continue
            cell = cells[y][x]
            if a > 1 or b > 1:
                cell = cell.merge(cells[y + b - 1][x + a - 1])
            tcw = cell._tc.get_or_add_tcPr().find(self.qn("w:tcW"))
            if tcw is not None:
                tcw.set(self.qn("w:w"), str(round(full * sum(need[x:x + a]) / sum(need)))); tcw.set(self.qn("w:type"), "dxa")
            self.cont = cell
            head = c.find_parent("thead") is not None
            self.blocks(c)
            if c.name == "th":
                for p in cell.paragraphs:
                    for r in p.runs:
                        r.bold = True
            if head:
                cell._tc.get_or_add_tcPr().append(self.parse('<w:shd %s w:val="clear" w:color="auto" w:fill="E3EAF3"/>' % self.ns))
            if cell.tables and not cell.paragraphs[-1].text and cell._tc[-1].tag.endswith("}tbl"):
                cell.add_paragraph()
        self.cont, self.fill, self.depth = outer, fill, depth
        for y, tr in enumerate(rows):
            trpr = t.rows[y]._tr.get_or_add_trPr()
            trpr.append(self.El("w:cantSplit"))
            if tr.find_parent("thead") is not None:
                trpr.append(self.El("w:tblHeader"))
        if self.cont is self.doc:
            self.doc.add_paragraph().paragraph_format.space_after = self.Pt(2)
        else:
            self.cont._used = True

    # ---------------------------------------------------------- the whole chapter
    def about_copy(self):
        M = self.M
        self.fill = "F1F5FA"
        p = self.para("Box Title"); self.run(p, "About this copy", {})
        p = self.para()
        self.run(p, "This is a copy of the chapter for instructors to change. You may adapt and share it for non-commercial use if you credit the original, say what you changed, and share it under the same licence, ", {})
        self.run(p, "CC BY-NC-SA 4.0", {}, LICENCE); self.run(p, ". Pictures keep the licence named under each one.", {})
        p = self.para()
        self.run(p, "The chapter online may have been corrected since this copy was made: ", {}); self.run(p, self.url, {}, self.url); self.run(p, ".", {})
        p = self.para()
        self.run(p, "The answer to each question follows it, in the style \u201cAnswer\u201d. To take all the answers out in Word, open the Styles pane, right-click Answer, choose Select All, and press Delete.", {})
        self.fill = None

    def make(self, soup):
        in_a_line(soup)
        self.wanted = {a["href"][1:] for a in soup.find_all("a", href=True) if a["href"].startswith("#")}
        have = {e["id"] for e in soup.find_all(id=True)}
        self.wanted &= have
        for i, s in enumerate(soup.find_all("svg")):            # its description is in the text under the figure
            t = s.find_parent("figure") or s.parent
            t = t.find(class_="sm-figtext") or (t.find_next_sibling(class_="sm-figtext") if t else None)
            s["data-key"] = "svg:%d" % i
            if t is not None:
                s["data-alt"] = t.find("p").get_text(" ", strip=True)
        for sec in soup.find_all("section", recursive=False):
            self.pass_id(sec)
            self.blocks(sec)
            if sec.get("id") == "home":
                self.about_copy()
        b = io.BytesIO(); self.doc.save(b)
        with zipfile.ZipFile(b) as z:
            return same_zip([(n, z.read(n)) for n in z.namelist() if not n.endswith("/") and n != "docProps/thumbnail.jpeg"])


# ================================================================ Canvas
def x(s):
    return html.escape(re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", str(s)), quote=True)


def s_br(e):
    from bs4 import BeautifulSoup
    return BeautifulSoup("", "lxml").new_tag("br")


class Quiz:
    def __init__(self, book, name, D):
        self.book, self.name, self.D, self.M = book, name, D, D["meta"]
        self.url = SITE + book + "/" + name
        self.base = "osn_" + re.sub(r"\W+", "_", name.split("_")[0].lower())
        self.items, self.points, self.used, self.texts = [], 0, set(), 0

    def clean(self, h):
        """HTML that Canvas keeps: whole addresses, no classes, nothing that only the site's page can do."""
        from bs4 import BeautifulSoup, Comment
        s = in_a_line(BeautifulSoup("<body>%s</body>" % h, "lxml").body)
        for e in s.find_all(string=lambda t: isinstance(t, Comment)):
            e.extract()
        for e in s.find_all(True):
            if e.decomposed:
                continue
            if set(e.get("class") or []) & (SKIP - {"sm-figtext"}) or e.name in ("button", "form", "script", "style", "svg", "nav"):
                e.decompose()
        for e in s.find_all(True):
            cls = set(e.get("class") or [])
            if "who" in cls:
                e.name = "strong"; e.append(": ")
            if cls & {"lbl", "f", "short", "credit"} and e.previous_sibling is not None:
                e.insert_before(s_br(e))
            keep = {k: v for k, v in e.attrs.items() if k in ("href", "src", "alt", "colspan", "rowspan", "scope", "start", "type")}
            for k in ("href", "src"):
                if k in keep:
                    keep[k] = self.url + keep[k] if keep[k].startswith("#") else urljoin(self.url, keep[k])
            if e.name == "img":
                keep["style"] = "max-width:100%;height:auto"
            if e.name == "table":
                keep["border"] = "1"
            e.attrs = keep
            if e.name in ("section", "aside", "article", "figure"):
                e.name = "div"
            elif e.name == "figcaption":
                e.name = "p"
            elif re.fullmatch(r"h[12]", e.name):
                e.name = "h3"
        return re.sub(r"<(p|div)>\s*</\1>", "", s.decode_contents()).strip()

    def item(self, qid, title, kind, ids, body, inner, score, feedback, points=1):
        meta = "".join("<qtimetadatafield><fieldlabel>%s</fieldlabel><fieldentry>%s</fieldentry></qtimetadatafield>" % kv for kv in
                       (("question_type", kind), ("points_possible", "%.1f" % points), ("original_answer_ids", ",".join(ids)), ("assessment_question_identifierref", qid + "_ref")))
        xml = '<item ident="%s" title="%s"><itemmetadata><qtimetadata>%s</qtimetadata></itemmetadata>\n<presentation><material><mattext texttype="text/html">%s</mattext></material>%s</presentation>\n' % (
            qid, x(title[:250]), meta, x(body), inner)
        if kind != "text_only_question":
            show = '<respcondition continue="Yes"><conditionvar><other/></conditionvar><displayfeedback feedbacktype="Response" linkrefid="general_fb"/></respcondition>'
            xml += ('<resprocessing><outcomes><decvar maxvalue="100" minvalue="0" varname="SCORE" vartype="Decimal"/></outcomes>%s%s</resprocessing>\n'
                    '<itemfeedback ident="general_fb"><flow_mat><material><mattext texttype="text/html">%s</mattext></material></flow_mat></itemfeedback>\n' % (show, score, x(feedback)))
            self.points += points
        self.items.append(xml + "</item>\n")

    @staticmethod
    def label_(i, t, kind="text/html"):
        return '<response_label ident="%s"><material><mattext texttype="%s">%s</mattext></material></response_label>' % (i, kind, x(t))

    @staticmethod
    def plain(h):
        """Text for a drop-down or a matching list, which cannot hold HTML."""
        h = re.sub(r"<sub>(.*?)</sub>", lambda m: m[1].translate(str.maketrans("0123456789", "\u2080\u2081\u2082\u2083\u2084\u2085\u2086\u2087\u2088\u2089")), h)
        return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()

    def choose(self, qid, title, stem, opts, right, multi, fb):
        ids = ["%s_%s" % (qid, chr(97 + i)) for i in range(len(opts))]
        good = {"%s_%s" % (qid, r) for r in right}
        assert good <= set(ids) and good and (multi or len(good) == 1), (self.name, qid)
        inner = '<response_lid ident="response1" rcardinality="%s"><render_choice>%s</render_choice></response_lid>' % (
            "Multiple" if multi else "Single", "".join(self.label_(i, "<p>%s</p>" % self.clean(o)) for i, o in zip(ids, opts)))
        if multi:
            cond = "<and>%s</and>" % "".join(('<varequal respident="response1">%s</varequal>' if i in good else '<not><varequal respident="response1">%s</varequal></not>') % i for i in ids)
        else:
            cond = '<varequal respident="response1">%s</varequal>' % good.pop()
        self.item(qid, title, "multiple_answers_question" if multi else "multiple_choice_question", ids, stem, inner,
                  '<respcondition continue="No"><conditionvar>%s</conditionvar><setvar action="Set" varname="SCORE">100</setvar></respcondition>' % cond, fb)

    def lists(self, qid, title, kind, stem, prompts, choices, right, fb):
        """Matching and drop-downs: several lists, each with one right choice."""
        inner, score, ids = "", "", []
        for k, (name, opts, r) in enumerate(zip(prompts, choices, right)):
            rid = "response_" + (name[0] if kind == "multiple_dropdowns_question" else "%s_%d" % (qid, k + 1))
            # in a matching question every list offers the same choices, under the same names
            oid = [("%s_m%d" % (qid, j + 1)) if kind == "matching_question" else "%s_%d_%d" % (qid, k + 1, j + 1) for j in range(len(opts))]
            ids += [i for i in oid if i not in ids]
            inner += '<response_lid ident="%s"><material><mattext texttype="text/plain">%s</mattext></material><render_choice>%s</render_choice></response_lid>' % (
                rid, x(name[0] if kind == "multiple_dropdowns_question" else name[1]), "".join(self.label_(i, self.plain(o), "text/plain") for i, o in zip(oid, opts)))
            score += '<respcondition><conditionvar><varequal respident="%s">%s</varequal></conditionvar><setvar varname="SCORE" action="Add">%.2f</setvar></respcondition>' % (rid, oid[r], 100 / len(prompts))
        self.item(qid, title, kind, ids, stem, inner, score, fb)

    def question(self, q):
        self.used.add(q["id"])
        kind, qid = q.get("type"), "%s_q%02d" % (self.base, len(self.used))
        title = " | ".join(str(t) for t in ("Q%s" % q["n"], q.get("tag"), q.get("level")) if t)
        stem = self.clean((q["data"] if isinstance(q.get("data"), str) else "") + "<div>%s</div>" % q["stem"])
        fb = self.clean(q["rat"])
        if kind in (None, "mc", "sata"):
            self.choose(qid, title, stem + ("<p>Select all that apply.</p>" if q.get("multi") and "select all" not in q["stem"].lower() else ""), q["opts"], q["ans"], bool(q.get("multi")), fb)
        elif kind in ("calc", "num"):
            v = float(str(q["ans"] if kind == "num" else q["key"][0] if isinstance(q["key"], list) else q["key"]).replace(",", "").replace("\u00a0", ""))
            tol = float(q.get("tol") or 0)
            num = lambda a: ("%.6f" % a).rstrip("0").rstrip(".")
            self.item(qid, title, "numerical_question", [qid + "_num"], stem + "<p>Type the number only, in %s.</p>" % x(q["unit"]),
                      '<response_str ident="response1" rcardinality="Single"><render_fib fibtype="Decimal"><response_label ident="answer1"/></render_fib></response_str>',
                      '<respcondition continue="No"><conditionvar><or><varequal respident="response1">%s</varequal><and><vargte respident="response1">%s</vargte><varlte respident="response1">%s</varlte></and></or></conditionvar>'
                      '<setvar action="Set" varname="SCORE">100</setvar></respcondition>' % (num(v), num(v - tol), num(v + tol)), fb)
        elif kind == "order":
            n = len(q["opts"])
            self.lists(qid, title, "matching_question", stem + "<p>Match each place in the order to its step.</p>", [("", "Step %d" % (k + 1)) for k in range(n)], [q["opts"]] * n,
                       ["abcdefghij".index(a) for a in q["key"]], fb)
        elif kind == "matrix":
            rows = ["row%d" % (k + 1) for k in range(len(q["rows"]))]
            self.lists(qid, title, "multiple_dropdowns_question", stem + "<p>Choose one for each row.</p>" + "".join("<p>%d. %s: [%s]</p>" % (k + 1, self.clean(r), i) for k, (r, i) in enumerate(zip(q["rows"], rows))),
                       [(i, "") for i in rows], [q["cols"]] * len(rows), [int(a) for a in q["key"]], fb)
        elif kind == "cloze":
            n = len(q["drops"])
            self.lists(qid, title, "multiple_dropdowns_question", stem + "<p>%s</p>" % re.sub(r"\[\[(\d)\]\]", r"[blank\1]", self.clean(q["text"])), [("blank%d" % (k + 1), "") for k in range(n)], q["drops"],
                       [int(a) for a in q["key"]], fb)
        elif kind == "bowtie":
            for k, g in enumerate(q["groups"]):
                right = [a for a in (g.get("ans") or g["key"])]
                right = [a if isinstance(a, str) and a.isalpha() else chr(97 + int(a)) for a in right]
                self.choose("%s_%d" % (qid, k + 1), "%s | Bow-tie, part %d of %d" % (title, k + 1, len(q["groups"])),
                            stem + "<p><strong>Part %d of %d: %s.</strong> Choose %d.</p>" % (k + 1, len(q["groups"]), x(self.plain(g["label"])), len(right)), g["opts"], right, len(right) > 1, fb)
        else:
            raise ValueError("make_editable.py does not know the question type %r (%s)" % (kind, q["id"]))

    def text(self, h):
        h = self.clean(h)
        if self.plain(h) or "<img" in h:
            self.texts += 1
            self.item("%s_t%02d" % (self.base, self.texts), "Text %d" % self.texts, "text_only_question", [], h, "", "", "", 0)

    def make(self):
        Q = {q["id"]: q for q in self.D["questions"]}
        real, static_chapter.question = static_chapter.question, lambda q: "\x01%s\x02" % q["id"]
        try:
            for p in self.D["pages"]:
                if p["kind"] not in ("case", "questions"):
                    continue
                if p["kind"] == "questions":
                    p = dict(p, intro="", html="")                   # how to use the web page
                bits = re.split(r"\x01(.*?)\x02", static_chapter.with_questions(p, Q))
                if p["kind"] == "case":
                    bits[0] = "<h3>%s</h3>%s" % (static_chapter.title_html(p["title"]), bits[0])
                for k, b in enumerate(bits):
                    self.question(Q[b]) if k % 2 else self.text(b)
        finally:
            static_chapter.question = real
        assert self.used == set(Q), "%s: questions on no page: %s" % (self.name, set(Q) - self.used)
        M, a = self.M, self.base
        title = "%s (%s)" % (label(M), M["book"])
        about = ("<p>%d practice questions from <a href=\"%s\">%s</a>, %s, by Andrew Lee, OpenSourceNursing.ca, licensed <a href=\"%s\">CC BY-NC-SA 4.0</a>. The answers are in the open chapter, so use these for practice, not for marks.</p>"
                 % (len(Q), self.url, x(label(M)), x(M["book"]), LICENCE))
        quiz = ('<?xml version="1.0" encoding="UTF-8"?>\n<questestinterop xmlns="http://www.imsglobal.org/xsd/ims_qtiasiv1p2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
                'xsi:schemaLocation="http://www.imsglobal.org/xsd/ims_qtiasiv1p2 http://www.imsglobal.org/xsd/ims_qtiasiv1p2p1.xsd">\n<assessment ident="%s" title="%s"><qtimetadata><qtimetadatafield>'
                '<fieldlabel>cc_maxattempts</fieldlabel><fieldentry>unlimited</fieldentry></qtimetadatafield></qtimetadata>\n<section ident="root_section">\n%s</section></assessment></questestinterop>\n' % (a, x(title), "".join(self.items)))
        meta = ('<?xml version="1.0" encoding="UTF-8"?>\n<quiz identifier="%s" xmlns="http://canvas.instructure.com/xsd/cccv1p0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
                'xsi:schemaLocation="http://canvas.instructure.com/xsd/cccv1p0 https://canvas.instructure.com/xsd/cccv1p0.xsd">\n<title>%s</title><description>%s</description><shuffle_answers>false</shuffle_answers>'
                '<scoring_policy>keep_highest</scoring_policy><hide_results></hide_results><quiz_type>practice_quiz</quiz_type><points_possible>%.1f</points_possible><show_correct_answers>true</show_correct_answers>'
                '<allowed_attempts>-1</allowed_attempts><one_question_at_a_time>false</one_question_at_a_time><cant_go_back>false</cant_go_back><available>false</available></quiz>\n' % (a, x(title), x(about), self.points))
        manifest = ('<?xml version="1.0" encoding="UTF-8"?>\n<manifest identifier="{a}_manifest" xmlns="http://www.imsglobal.org/xsd/imsccv1p1/imscp_v1p1" xmlns:lom="http://ltsc.ieee.org/xsd/imsccv1p1/LOM/resource" '
                    'xmlns:imsmd="http://www.imsglobal.org/xsd/imsmd_v1p2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.imsglobal.org/xsd/imsccv1p1/imscp_v1p1 http://www.imsglobal.org/xsd/imscp_v1p1.xsd '
                    'http://ltsc.ieee.org/xsd/imsccv1p1/LOM/resource http://www.imsglobal.org/profile/cc/ccv1p1/LOM/ccv1p1_lomresource_v1p0.xsd http://www.imsglobal.org/xsd/imsmd_v1p2 http://www.imsglobal.org/xsd/imsmd_v1p2p2.xsd">\n'
                    '<metadata><schema>IMS Content</schema><schemaversion>1.1.3</schemaversion><imsmd:lom><imsmd:general><imsmd:title><imsmd:string>{t}</imsmd:string></imsmd:title></imsmd:general>'
                    '<imsmd:rights><imsmd:copyrightAndOtherRestrictions><imsmd:value>yes</imsmd:value></imsmd:copyrightAndOtherRestrictions><imsmd:description><imsmd:string>CC Attribution Non-Commercial Share Alike - '
                    'http://creativecommons.org/licenses/by-nc-sa/4.0</imsmd:string></imsmd:description></imsmd:rights></imsmd:lom></metadata>\n<organizations/>\n<resources><resource identifier="{a}" type="imsqti_xmlv1p2">'
                    '<file href="{a}/{a}.xml"/><dependency identifierref="{a}_dependency"/></resource><resource identifier="{a}_dependency" type="associatedcontent/imscc_xmlv1p1/learning-application-resource" '
                    'href="{a}/assessment_meta.xml"><file href="{a}/assessment_meta.xml"/></resource></resources></manifest>\n').format(a=a, t=x(title))
        return same_zip([("imsmanifest.xml", manifest), ("%s/assessment_meta.xml" % a, meta), ("%s/%s.xml" % (a, a), quiz)])


# ================================================================ all of it
def drawings(todo):
    """PNG pictures of the SVG drawings, taken in Playwright's Chrome: the ones inside a Survival Math page, and SVG files."""
    out = collections.defaultdict(dict)
    need = []
    for book, name in todo:
        s = static_of(read(os.path.join(ROOT, book, name + ".html")))
        files = sorted(set(re.findall(r'<img\b[^>]*\bsrc="([^"]+\.svg)"', s)))
        if "<svg" in s or files:
            need.append((book, name, files))
    if not need:
        return out
    from playwright.sync_api import sync_playwright
    from pathlib import Path
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True)
        c = b.new_context(java_script_enabled=False, device_scale_factor=2, viewport={"width": 1100, "height": 900}, color_scheme="light")
        p = c.new_page()
        for book, name, files in need:
            p.goto(Path(ROOT, book, name + ".html").as_uri())
            p.wait_for_timeout(300)
            p.evaluate("() => document.querySelectorAll('header,footer,nav,.skip,.skip-link,#side').forEach(e => e.remove())")      # nothing over a drawing
            for i, e in enumerate(p.query_selector_all("#osn-static svg")):
                out[name]["svg:%d" % i] = e.screenshot()
            for f in files:
                q = c.new_page()
                q.goto(Path(ROOT, book, name + ".html").as_uri())
                q.set_content('<body style="margin:0"><img style="display:block;width:800px" src="%s">' % Path(ROOT, book, f).resolve().as_uri())
                q.wait_for_load_state("load"); out[name][f] = q.query_selector("img").screenshot(); q.close()
        b.close()
    return out


def write(path, body):
    old = open(path, "rb").read() if os.path.exists(path) else None
    if old != body:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as fh:
            fh.write(body)


def one(job):
    book, name, drawn = job
    from bs4 import BeautifulSoup
    text = read(os.path.join(ROOT, book, name + ".html"))
    D = data_of(text)
    out = os.path.join(ROOT, book, "editable", name)
    write(out + ".docx", Word(book, name, D, drawn).make(BeautifulSoup("<body>%s</body>" % static_of(text), "lxml").body))
    if D["questions"]:
        write(out + "_Canvas.zip", Quiz(book, name, D).make())
    return name, mark(text)


def list_files(every):
    """The table of files on instructor-files.html."""
    path, h = os.path.join(ROOT, PAGE), ""
    kb = lambda p: "%.1f MB" % (os.path.getsize(p) / 1e6) if os.path.getsize(p) > 1e6 else "%d KB" % max(1, os.path.getsize(p) // 1000)
    for (book, _), short in zip(BOOKS, ("med", "cns", "sm")):
        rows = ""
        for b, name in every:
            word = "%s/editable/%s.docx" % (b, name)
            if b != book or not os.path.exists(os.path.join(ROOT, word)):
                continue
            M = data_of(read(os.path.join(ROOT, b, name + ".html")))["meta"]
            cells, near = "", html.escape(M.get("label") or "Chapter %s" % M["chapter"])
            for f, kind in ((word, "Word"), ("%s/editable/%s_Canvas.zip" % (b, name), "Canvas")):
                if os.path.exists(os.path.join(ROOT, f)):
                    cells += '<td><a href="%s" download aria-label="%s file, %s">%s</a><small>%s</small></td>' % (f, kind, near, kind, kb(os.path.join(ROOT, f)))
                else:
                    cells += "<td></td>"
            rows += '\n<tr><th scope="row"><a href="%s/%s">%s</a></th>%s</tr>' % (b, name, html.escape(label(M), quote=False), cells)
            title = html.escape(M["book"].split(":")[0], quote=False)
        h += '\n<h2 id="%s">%s</h2>\n<table class="files"><caption>%s: files to download</caption><thead><tr><th scope="col">Chapter</th><th scope="col">Word</th><th scope="col">Canvas</th></tr></thead><tbody>%s\n</tbody></table>' % (short, title, title, rows)
    text = read(path)
    new = re.sub(r"<!--files-->.*?<!--/files-->", lambda m: "<!--files-->" + h + "\n<!--/files-->", text, flags=re.S)
    if new != text:
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(new)


def main():
    every = chapters()
    args = sys.argv[1:]
    old = set(stale())
    todo = [c for c in every if (c[1] in old if not args else args == ["all"] or any(c[1].startswith(a) for a in args))]
    made = json.loads(read(RECORD)) if os.path.exists(RECORD) else {}
    if todo:
        drawn = drawings(todo)
        with concurrent.futures.ProcessPoolExecutor(min(6, os.cpu_count() or 2)) as pool:
            for name, m in pool.map(one, [(b, n, drawn[n]) for b, n in todo]):
                made[name] = m
        with open(RECORD, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(dict(sorted(made.items())), fh, indent=0)
    names = {n for _, n in every}
    for book, _ in BOOKS:                                   # files of a chapter that has a new name
        for f in glob.glob(os.path.join(ROOT, book, "editable", "*")):
            if re.sub(r"(_Canvas\.zip|\.docx)$", "", os.path.basename(f)) not in names:
                os.remove(f)
    size = sum(os.path.getsize(f) for book, _ in BOOKS for f in glob.glob(os.path.join(ROOT, book, "editable", "*")))
    list_files(every)
    print("%d chapters made, %d in all, %.0f MB" % (len(todo), len(every), size / 1e6))


if __name__ == "__main__":
    main()
