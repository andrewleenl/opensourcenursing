"""Draws the five pictures on the homepage cards as vector files (SVG) in assets/img/home.

The two textbooks show their real covers. The simulator and the games get a small drawing in the same style as the
Survival Math figures. Lettering is turned into outlines, because a picture file cannot use the page's own font.

Run from the site folder:  python _tools/make_home_pictures.py     (needs: pip install fonttools brotli pymupdf)
It prints the new file names. Put them in SHOTS in index.html. The name changes when the picture changes.
"""
import glob, hashlib, html, os, re, sys

sys.path.insert(0, "Survival_Math/_source")
import figures as F
from figures import Fig, LAKE, MAPLE, GREEN, WHITE, INK, MUTED, LINE, RULE, GLASS, FLUID, STEEL, MID, SOFT, n
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = "assets/img/home"
GROUND = "#DFE8F2"
FONTS = {b: TTFont(glob.glob(f"Survival_Math/_source/pdf/fonts/AtkinsonHyperlegibleNext-{w}.woff2")[0]) for b, w in ((False, "400-0"), (True, "700-4"))}


def outline(svg):
    """Every <text> becomes one <path>."""
    def one(m):
        a = dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(1)))
        s, size, bold = html.unescape(m.group(2)), float(a["font-size"]), a["font-weight"] == "700"
        f = FONTS[bold]
        gs, cmap, k = f.getGlyphSet(), f.getBestCmap(), size / f["head"].unitsPerEm
        wide = sum(gs[cmap[ord(c)]].width for c in s) * k
        x, y = float(a["x"]) - {"start": 0, "middle": wide / 2, "end": wide}[a["text-anchor"]], float(a["y"])
        pen = SVGPathPen(gs, ntos=lambda v: n(v))
        for c in s:
            g = gs[cmap[ord(c)]]
            g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
            x += g.width * k
        return f'<path d="{pen.getCommands()}" fill="{a["fill"]}"/>'
    svg = re.sub(r"<text ([^>]*)>(.*?)</text>", one, svg)
    assert "<text" not in svg
    return re.sub(r' (class|role|aria-label|font-family)="[^"]*"', "", svg, count=4)


def scene():
    f = Fig(640, 360)
    f.rect(0, 0, 640, 360, GROUND)
    return f


def simulator():
    """A medication record on a hospital screen."""
    f = scene()
    f.rect(70, 34, 500, 276, LAKE, r=12)
    f.rect(82, 46, 476, 252, WHITE, r=4)
    f.path("M276 310 H364 L374 338 H266 Z", RULE)
    f.rect(220, 336, 200, 8, MUTED, r=4)
    f.path("M82 92 V50 a4 4 0 0 1 4 -4 H554 a4 4 0 0 1 4 4 V92 Z", MID)
    f.circle(108, 69, 11, "#C9D6E6")
    f.text(130, 77, "Medication record", 22, WHITE, True)
    f.text(542, 77, "0800", 21, "#DCE5F0", True, "end")
    rows = [("metoprolol 25 mg PO", "Given", GREEN), ("furosemide 40 mg PO", "Given", GREEN), ("amoxicillin 500 mg PO", "Due", MAPLE), ("enoxaparin 40 mg subcut", "Later", MUTED)]
    for i, (drug, tag, c) in enumerate(rows):
        y = 92 + i * 51.5
        if i:
            f.line(98, y, 542, y, LINE, 1.4)
        f.text(100, y + 33, drug, 21, INK)
        w = 82
        f.rect(542 - w, y + 10, w, 32, c if tag != "Later" else WHITE, c, 1.5, 4)
        f.text(542 - w / 2, y + 33, tag, 19, WHITE if tag != "Later" else MUTED, True, "middle")
    return f


def critical_cues():
    """A bedside monitor with the cue that matters most ringed in red."""
    f = scene()
    f.rect(84, 34, 472, 268, STEEL, RULE, 1.6, 16)
    f.rect(102, 52, 436, 232, "#14273F", r=6)
    f.rect(280, 302, 80, 22, RULE)
    f.rect(216, 322, 208, 10, MUTED, r=5)
    def beat(x, y):
        return f"L{x + 22} {y} q6 -10 12 0 L{x + 42} {y} l5 7 l8 -44 l8 52 l6 -15 H{x + 78} q9 -16 18 0 "
    d = "M120 104 "
    for x in (120, 218):
        d += beat(x, 104)
    f.path(d + "H336", "none", "#7FD0A0", 3)
    d = "M120 186 "
    for x in range(120, 336, 54):
        d += f"c10 0 12 -34 22 -34 c12 0 10 20 18 22 c6 2 8 12 14 12 "
    f.path(d, "none", "#8CC4F0", 3)
    d = "M120 252 "
    for x in range(120, 336, 72):
        d += "q18 -38 36 0 t36 0 "
    f.path(d, "none", "#F2D58A", 3)
    for y, name, val, c in ((108, "HR", "118", "#7FD0A0"), (184, "SpO2", "86%", "#8CC4F0"), (258, "RR", "30", "#F2D58A")):
        f.text(366, y - 2, name, 19, "#C9D6E6", True)
        f.text(518, y + 8, val, 42, c, True, "end")
    f.rect(354, 140, 174, 64, "none", "#FF7A70", 4, 32)
    return f


def rosies_rounds():
    """A fan of flash cards. The front card is a red blood cell."""
    f = scene()
    def card(angle, dx, fill, inner=""):
        f.o.append(f'<g transform="translate({320 + dx} 400) rotate({angle})">')
        f.rect(-88, -346, 176, 238, fill, LAKE, 2.2, 12)
        if inner:
            inner()
        f.o.append("</g>")
    def edge(c):
        def g():
            f.rect(-74, -332, 148, 210, "none", c, 2, 6)
        return g
    card(-26, -26, LAKE, edge("#5F82AD"))
    card(26, 26, "#2F6F7E", edge("#8DB7C1"))
    card(-13, -14, MID, edge("#A9C3E0"))
    card(13, 14, MAPLE, edge("#E79A94"))
    def front():
        f.circle(0, -252, 52, "#C8372E", "#8E1E17", 2.4)
        f.circle(0, -252, 27, "#E0665D")
        f.path("M-38 -270 C-30 -290 -14 -296 2 -296", "none", "#F0A29B", 5)
        f.text(0, -164, "Red blood cell", 21, LAKE, True, "middle")
        f.text(0, -138, "Carries oxygen", 18, MUTED, False, "middle")
    card(0, 0, WHITE, front)
    return f


def medsurg_cover():
    import pymupdf
    d = pymupdf.open("Medical-Surgical_Nursing_A_Canadian_Open_Text.pdf")
    s = d[0].get_svg_image(text_as_path=True)
    return re.sub(r"(\d+\.\d{3})\d+", r"\1", re.sub(r">\s+<", "><", s))


def save(name, svg):
    svg = svg if "xmlns" in svg else svg.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
    h = hashlib.sha256(svg.encode()).hexdigest()[:8]
    for old in glob.glob(f"{OUT}/{name}-????????.svg"):
        os.remove(old)
    p = f"{OUT}/{name}-{h}.svg"
    open(p, "w", encoding="utf-8", newline="\n").write(svg)
    print(p, len(svg))


if __name__ == "__main__":
    save("medsurg-cover", medsurg_cover())
    save("survival-math-cover", outline(F.cover("Andrew Lee", "BEd, BN, MN, RN, CCN(C)", "First edition, December 2026")))
    for name, draw in (("ehr-simulator", simulator), ("critical-cues", critical_cues), ("rosies-rounds", rosies_rounds)):
        save(name, outline(draw().svg("")))
