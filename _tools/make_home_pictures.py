"""Draws the covers of the three textbooks for the homepage as vector files (SVG) in assets/img/home.

Lettering is turned into outlines, because a picture file cannot use the page's own font.

Run from the site folder:  python _tools/make_home_pictures.py     (needs: pip install fonttools brotli pymupdf pillow)
It prints the new file names. Put them in SHOTS in index.html. The name changes when the picture changes.

Since December 24, 2026 the simulator and the games show screenshots, taken by _tools/make_home_screenshots.py.
Their three drawings, in the style of the Survival Math figures, are still here and are no longer on the site:
    python _tools/make_home_pictures.py drawings     draws them again
"""
import base64, glob, hashlib, html, io, os, re, sys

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
    """Rosie, the red blood cell from the game, waving and holding a hand of flash cards."""
    f = scene()
    add = f.o.append
    BODY, SHADE, LIGHT, EDGE, DARK = "#E2483F", "#C8372E", "#F58A80", "#8E1E17", "#3A1114"

    def limb(d):
        add(f'<path d="{d}" fill="none" stroke="{EDGE}" stroke-width="25" stroke-linecap="round"/>')
        add(f'<path d="{d}" fill="none" stroke="{SHADE}" stroke-width="19" stroke-linecap="round"/>')

    def ball(x, y, rx, ry):
        add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{BODY}" stroke="{EDGE}" stroke-width="3"/>')

    def heart():
        f.path("M0 34 C-52 2 -40 -34 -18 -34 C-6 -34 0 -24 0 -18 C0 -24 6 -34 18 -34 C40 -34 52 2 0 34 Z", "#C8372E", "#8E1E17", 2.4)
        f.path("M-25 -8 C-26 -18 -22 -23 -16 -24", "none", "#F0A29B", 5)

    def bone():
        add('<g transform="rotate(35)">')
        f.path("M-9 -20 C-26 -20 -24 -44 -8 -38 C-4 -50 18 -46 13 -30 C10 -25 9 -22 9 -18 V18 C9 22 10 25 13 30 C18 46 -4 50 -8 38 C-24 44 -26 20 -9 20 Z", "#F3E9D6", "#8A7A5C", 2.4)
        add("</g>")

    def germ():
        for a in range(0, 360, 45):
            add(f'<g transform="rotate({a})">')
            f.line(0, -20, 0, -36, "#3E7A34", 5)
            f.circle(0, -37, 5.5, "#E0A030", "#8A5A10", 1.6)
            add("</g>")
        f.circle(0, 0, 25, "#8CC152", "#3E7A34", 2.4)
        for s in (-1, 1):
            f.circle(s * 9, -1, 6, WHITE)
            f.circle(s * 8, 0, 3, "#22331C")
            f.path(f"M{s * 17} -13 L{s * 4} -7", "none", "#22331C", 3.4)
        f.path("M-8 13 Q0 8 8 13", "none", "#22331C", 3)

    add('<g transform="translate(-16 -16)">')
    # the cards, fanned from her right hand
    for angle, side, top, icon in ((-17, -20, LAKE, heart), (15, -19, "#2F6F7E", bone), (47, 0, MAPLE, germ)):
        add(f'<g transform="translate(424 284) rotate({angle})">')
        f.rect(-62, -216, 124, 184, WHITE, r=10)
        f.path("M-62 -188 V-206 a10 10 0 0 1 10 -10 H52 a10 10 0 0 1 10 10 V-188 Z", top)
        f.rect(-62, -216, 124, 184, "none", LAKE, 2.8, 10)
        add(f'<g transform="translate({side} -134) scale({1 if not side else .84})">')
        icon()
        add("</g>")
        f.line(side - 30, -78, side + 30, -78, "#B9C6D6", 5)
        f.line(side - 20, -64, side + 20, -64, "#B9C6D6", 5)
        add("</g>")

    add('<g transform="translate(-14 26) scale(.92)">')
    add('<ellipse cx="236" cy="334" rx="112" ry="9" fill="#C6D3E2"/>')
    limb("M200 280 V312")
    limb("M272 280 V312")
    ball(190, 320, 29, 15)
    ball(282, 320, 29, 15)
    limb("M134 150 C112 134 102 114 98 88")
    ball(96, 76, 21, 20)
    limb("M334 214 C360 244 396 262 438 258")
    # her body: a red blood cell is thinner in the middle, shown by the paler dish
    add(f'<ellipse cx="236" cy="182" rx="124" ry="108" fill="{BODY}" stroke="{EDGE}" stroke-width="3.4"/>')
    f.path("M356 160 C366 238 304 288 236 288 C184 288 140 262 122 222 C164 262 224 268 272 252 C322 235 350 202 356 160 Z", SHADE)
    add(f'<ellipse cx="236" cy="184" rx="88" ry="72" fill="#EE6A60"/>')
    f.path("M134 150 C144 116 172 94 206 86", "none", LIGHT, 11)
    f.circle(226, 83, 5.5, LIGHT)
    for x in (204, 268):
        add(f'<ellipse cx="{x}" cy="170" rx="14" ry="20" fill="{DARK}"/>')
        f.circle(x - 4, 162, 5.6, WHITE)
        f.circle(x + 5, 179, 2.8, WHITE)
    for x in (174, 298):
        add(f'<ellipse cx="{x}" cy="200" rx="13" ry="8" fill="#F9A79F"/>')
    f.path("M212 204 H260 C260 230 248 240 236 240 C224 240 212 230 212 204 Z", DARK, DARK, 4)
    f.path("M217 206 H255 V212 H217 Z", WHITE)
    f.path("M223 231 C228 222 244 222 249 231 C245 237 240 238 236 238 C232 238 227 237 223 231 Z", "#F58A80")
    ball(450, 254, 25, 22)
    for x in (440, 450, 460):
        f.path(f"M{x} 234 v13", "none", EDGE, 2.6)
    add("</g></g>")
    return f


def medsurg_cover():
    import pymupdf
    d = pymupdf.open("Medical-Surgical_Nursing/Medical-Surgical_Nursing_A_Canadian_Open_Text.pdf")
    s = d[0].get_svg_image(text_as_path=True)
    return re.sub(r"(\d+\.\d{3})\d+", r"\1", re.sub(r">\s+<", "><", s))


def slim(svg, wide=640, quality=74):
    """The cover is shown about 210 pixels wide, so its photo is kept 640 pixels wide (WebP) and the lettering to one decimal."""
    from PIL import Image

    def photo(m):
        im = Image.open(io.BytesIO(base64.b64decode(m.group(1)))).convert("RGB")
        if im.width > wide:
            im = im.resize((wide, round(im.height * wide / im.width)), Image.LANCZOS)
        out = io.BytesIO()
        im.save(out, "WEBP", quality=quality, method=6)
        return "data:image/webp;base64," + base64.b64encode(out.getvalue()).decode()
    svg = re.sub(r"data:image/(?:jpeg|png);base64,([A-Za-z0-9+/=]+)", photo, svg)
    return re.sub(r' d="([^"]*)"', lambda m: ' d="%s"' % re.sub(r"\d+\.\d{2,}", lambda v: "%g" % round(float(v.group()), 1), m.group(1)), svg)


def skills_cover():
    sys.path.insert(0, "_tools/skills_pdf")
    import build_skills_pdf as b
    return slim(outline(b.cover_svg(px=900)))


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
    save("clinical-skills-cover", skills_cover())
    save("survival-math-cover", outline(F.cover("Andrew Lee", "BEd, BN, MN, RN, CCN(C)", "First edition, December 2026")))
    if "drawings" in sys.argv[1:]:
        for name, draw in (("ehr-simulator", simulator), ("critical-cues", critical_cues), ("rosies-rounds", rosies_rounds)):
            save(name, outline(draw().svg("")))
