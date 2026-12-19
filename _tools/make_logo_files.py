"""Draw the OpenSourceNursing.ca logo and write every file the site uses.

    python _tools/make_logo_files.py        (from the site folder; needs: pip install pillow pymupdf fonttools brotli)

The logo is a maple leaf with a heartbeat, rising from an open book. It is drawn here as smooth shapes (SVG). The name
is set in the site's own typeface, Atkinson Hyperlegible Next Bold, and turned into outlines.
It writes:
  assets/img/logo/osn-mark, osn-navymark, osn-title-light, osn-title-dark (.svg, with a code in the name that changes when the picture does)
  icon.svg, icon-192.png, icon-512.png    browser tab and app icons
  og-image.png                            the new logo on the homepage's share picture
  _tools/logo/mark-on-navy-smooth.png and title-on-navy-smooth.png, which optimize_site.py puts on the chapter share pictures
It prints the old and new file names and updates them in the site's pages. After a change, raise ICON_V here and OG_VERSION in
optimize_site.py, then run optimize_site.py.
"""
import glob, hashlib, io, os, re, sys
import pymupdf
from PIL import Image, ImageDraw
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ICON_V = 3
NAVY, RED, BLUE, PAGE, LINE = "#1E3A5F", "#C22F26", "#3C6AA0", "#F4F7FB", "#9DB3CC"
RED2, BLUE2 = "#D8392F", "#6F9BD0"        # brighter, for the navy background
LEAF = [(0, -104), (13, -78), (31, -87), (25, -45), (47, -67), (53, -53), (80, -58), (71, -31), (85, -22), (46, 9), (52, 25), (7, 19)]
PULSE = [(-62, -12), (-30, -12), (-21, 2), (-7, -58), (9, 18), (21, -12), (62, -12)]


def n(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def leaf(cx, cy, k, fill, stem):
    """The right half of the leaf, mirrored. A thin line in the same colour softens the corners."""
    right = LEAF + [(5, stem)]
    pts = right + [(-x, y) for x, y in reversed(right) if x]
    d = "M" + " ".join(f"{n(cx + x * k)} {n(cy + y * k)}" for x, y in pts) + "Z"
    return f'<path d="{d}" fill="{fill}" stroke="{fill}" stroke-width="{n(5 * k)}" stroke-linejoin="round"/>'


def pulse(cx, cy, k, w=8):
    d = "M" + " ".join(f"{n(cx + x * k)} {n(cy + y * k)}" for x, y in PULSE)
    return f'<path d="{d}" fill="none" stroke="#FFF" stroke-width="{n(w * k)}" stroke-linejoin="round" stroke-linecap="round"/>'


def book(cx, top, w, h, cover, lines=True):
    L, R, b = cx - w / 2, cx + w / 2, top + h
    o = (f'<path d="M{n(L)} {n(top + 8)}L{n(cx)} {n(top + 24)} {n(R)} {n(top + 8)}V{n(b)}Q{n(cx + w / 4)} {n(b - 6)} {n(cx)} {n(b + 12)}Q{n(cx - w / 4)} {n(b - 6)} {n(L)} {n(b)}Z" '
         f'fill="{cover}" stroke="{cover}" stroke-width="6" stroke-linejoin="round"/>')
    for s in (-1, 1):
        e = cx + s * (w / 2 - 10)
        o += (f'<path d="M{n(cx)} {n(top + 16)}C{n(cx + s * w * .12)} {n(top - 6)} {n(cx + s * w * .32)} {n(top - 8)} {n(e)} {n(top)}V{n(b - 13)}'
              f'C{n(cx + s * w * .32)} {n(b - 21)} {n(cx + s * w * .12)} {n(b - 18)} {n(cx)} {n(b)}Z" fill="{PAGE}"/>')
    o += f'<path d="M{n(cx)} {n(top + 18)}V{n(b - 2)}" stroke="{LINE}" stroke-width="3"/>'
    if lines:
        for s in (-1, 1):
            for i in (0, 1):
                y = top + h * .46 + i * 13
                o += (f'<path d="M{n(cx + s * w * .39)} {n(y - 2)}C{n(cx + s * w * .3)} {n(y - 6)} {n(cx + s * w * .2)} {n(y - 4)} {n(cx + s * w * .11)} {n(y + 3)}" '
                      f'fill="none" stroke="{LINE}" stroke-width="4.5" stroke-linecap="round"/>')
    return o


def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>\n'


def mark(red=RED, blue=BLUE):
    return svg(224, 210, book(112, 129, 212, 66, blue) + leaf(112, 107, .98, red, 52) + pulse(112, 107, .98))


def tile(r=0):
    """App icon: the mark on a navy square. Phones may crop it to a circle, so the mark stays well inside."""
    return svg(512, 512, f'<rect width="512" height="512" rx="{r}" fill="{NAVY}"/><g transform="translate(16 12) scale(2)">'
               + book(120, 146, 180, 52, BLUE2, False) + leaf(120, 124, .86, RED2, 48) + pulse(120, 124, .86) + "</g>")


def tab():
    """Browser tab: drawn for 16 pixels, so only the leaf and a heavier heartbeat."""
    return svg(32, 32, f'<rect width="32" height="32" rx="6" fill="{NAVY}"/>' + leaf(16, 19, .15, "#E0463C", 56)
               + f'<path d="M5.5 17H11.5L14.8 10.5 18 21 20.2 17H26.5" fill="none" stroke="#FFF" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')


def title(ink, red):
    f = TTFont("Survival_Math/_source/pdf/fonts/AtkinsonHyperlegibleNext-700-4.woff2")
    gs, cmap, x, o = f.getGlyphSet(), f.getBestCmap(), 2, ""
    for word, c in (("OpenSource", ink), ("Nursing", red), (".ca", ink)):
        pen = SVGPathPen(gs, ntos=n)
        for ch in word:
            g = gs[cmap[ord(ch)]]
            g.draw(TransformPen(pen, (.1, 0, 0, -.1, x, 76)))
            x += g.width * .1 - .6
        o += f'<path d="{pen.getCommands()}" fill="{c}"/>'
    return svg(round(x + 2), 102, o)


def png(s, width):
    d = pymupdf.open(stream=s.encode(), filetype="svg")
    z = width / d[0].rect.width
    p = d[0].get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=True)
    return Image.open(io.BytesIO(p.tobytes("png"))).convert("RGBA")


def write():
    D, new = "assets/img/logo/", {}
    for kind, s in (("mark", mark()), ("navymark", mark(RED2, BLUE2)), ("title-light", title("#1E3A5F", "#B3261E")), ("title-dark", title("#E6EBF1", "#F28B82"))):
        name = f"osn-{kind}-{hashlib.sha256(s.encode()).hexdigest()[:8]}.svg"
        for old in glob.glob(f"{D}osn-{kind}-????????.svg"):
            os.remove(old)
        open(D + name, "w", encoding="utf-8", newline="\n").write(s)
        new[kind] = (name, *re.search(r'width="(\d+)" height="(\d+)"', s).groups())
        print(D + name, len(s))
    open("icon.svg", "w", encoding="utf-8", newline="\n").write(tab())
    big = png(tile(), 1024)
    for size in (512, 192):
        big.resize((size, size), Image.LANCZOS).convert("RGB").save(f"icon-{size}.png", optimize=True)
    m, t = png(mark(RED2, BLUE2), 600), png(title("#FFFFFF", "#F28B82"), 1200)
    m.save("_tools/logo/mark-on-navy-smooth.png", optimize=True)
    t.save("_tools/logo/title-on-navy-smooth.png", optimize=True)
    og = Image.open("og-image.png").convert("RGB")
    ImageDraw.Draw(og).rectangle((40, 40, 1100, 215), fill=NAVY)
    m2, t2 = m.resize((148, round(148 * m.height / m.width)), Image.LANCZOS), t.resize((700, round(700 * t.height / t.width)), Image.LANCZOS)
    og.paste(m2, (76, 58), m2)
    og.paste(t2, (246, 92), t2)
    og.save("og-image.png", optimize=True)
    # the pages: new file names and sizes, and a new icon number so that browsers fetch the new icon
    pages = glob.glob("*.html") + glob.glob("Survival_Math/*.html") + glob.glob("games/*.html") + glob.glob("games/*/index.html") + ["manifest.json", "Survival_Math/_source/lib.py"]
    changed = 0
    for p in pages:
        b = open(p, "rb").read()
        c = re.sub(rb'osn-(mark|navymark|title-light|title-dark)-[0-9a-f]{8}\.(?:webp|svg)" width="\d+" height="\d+"',
                   lambda k: '{}" width="{}" height="{}"'.format(*new[k.group(1).decode()]).encode(), b)
        c = re.sub(rb"(icon\.svg|icon-192\.png|icon-512\.png|og-image\.png)\?v=\d+", lambda k: k.group(1) + b"?v=%d" % ICON_V, c)
        if c != b:
            open(p, "wb").write(c)
            changed += 1
    print(changed, "pages updated")


if __name__ == "__main__":
    write()
