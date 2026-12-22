"""The 15 teaching figures, drawn as vector pictures (SVG): one for each chapter.

Each function returns one drawing. The web pages and the PDF use the same drawing, so a figure is sharp at any size
and its lettering is the book's own typeface. Every number comes from a worked example in its chapter, and the
asserts below redo the math. If you change the example, change the figure and its description too.

To look at them all on one page, from the _source folder:  python figures.py preview.html
"""
import html
import math

# ---------------------------------------------------------------- colours (the book's palette) and lettering
INK, LAKE, MUTED, LINE, RULE = "#1D2733", "#1E3A5F", "#55616F", "#C9D3DF", "#8A99AB"
MAPLE, GREEN, WHITE = "#B3261E", "#2E6B47", "#FFFFFF"
GLASS, FLUID, STEEL, TUBE = "#E6EFF8", "#A9C9E8", "#DDE3EA", "#7FAAD4"
MID, SOFT = "#41699A", "#557DAE"      # two lighter steps of the navy
MARK = "#FFE9A8"                      # the highlighter: "look here on the label"
FONT = "'Atkinson Hyperlegible Next','Segoe UI',Arial,sans-serif"
# How wide each letter is, in thousandths of the type size (regular and bold), so that a tag fits its words
ADV = {
    400: {' ': 280, '!': 286, '"': 301, '#': 651, '$': 592, '%': 919, '&': 731, "'": 160, '(': 299, ')': 299, '*': 485, '+': 606, ',': 210, '-': 362, '.': 210, '/': 387, '0': 648, '1': 407, '2': 548, '3': 576, '4': 614, '5': 588, '6': 598, '7': 510, '8': 615, '9': 595, ':': 210, ';': 210, '<': 553, '=': 628, '>': 553, '?': 480, '@': 778, 'A': 626, 'B': 613, 'C': 645, 'D': 669, 'E': 569, 'F': 552, 'G': 694, 'H': 694, 'I': 392, 'J': 512, 'K': 631, 'L': 541, 'M': 824, 'N': 693, 'O': 714, 'P': 592, 'Q': 724, 'R': 614, 'S': 592, 'T': 558, 'U': 690, 'V': 593, 'W': 856, 'X': 623, 'Y': 575, 'Z': 607, '[': 317, '\\': 387, ']': 344, '^': 552, '_': 372, '`': 243, 'a': 525, 'b': 566, 'c': 485, 'd': 564, 'e': 538, 'f': 314, 'g': 558, 'h': 550, 'i': 252, 'j': 245, 'k': 492, 'l': 262, 'm': 845, 'n': 550, 'o': 548, 'p': 566, 'q': 574, 'r': 349, 's': 471, 't': 326, 'u': 540, 'v': 461, 'w': 684, 'x': 481, 'y': 449, 'z': 460, '{': 344, '|': 237, '}': 344, '~': 555, '÷': 606, '×': 532, '−': 606},
    700: {' ': 312, '!': 303, '"': 390, '#': 765, '$': 610, '%': 969, '&': 725, "'": 210, '(': 335, ')': 335, '*': 485, '+': 595, ',': 271, '-': 373, '.': 272, '/': 440, '0': 659, '1': 440, '2': 579, '3': 600, '4': 624, '5': 607, '6': 626, '7': 537, '8': 624, '9': 571, ':': 272, ';': 272, '<': 569, '=': 612, '>': 569, '?': 547, '@': 781, 'A': 678, 'B': 643, 'C': 658, 'D': 688, 'E': 597, 'F': 566, 'G': 718, 'H': 701, 'I': 424, 'J': 561, 'K': 663, 'L': 552, 'M': 858, 'N': 717, 'O': 746, 'P': 629, 'Q': 756, 'R': 650, 'S': 610, 'T': 607, 'U': 686, 'V': 644, 'W': 886, 'X': 685, 'Y': 650, 'Z': 618, '[': 340, '\\': 440, ']': 344, '^': 582, '_': 400, '`': 288, 'a': 552, 'b': 596, 'c': 510, 'd': 596, 'e': 563, 'f': 365, 'g': 593, 'h': 571, 'i': 300, 'j': 259, 'k': 555, 'l': 318, 'm': 882, 'n': 571, 'o': 576, 'p': 596, 'q': 599, 'r': 376, 's': 508, 't': 376, 'u': 567, 'v': 530, 'w': 740, 'x': 539, 'y': 521, 'z': 505, '{': 381, '|': 254, '}': 381, '~': 537, '÷': 595, '×': 536, '−': 595},
}


def width(s, size, bold=False):
    adv = ADV[700 if bold else 400]
    return sum(adv.get(c, 600) for c in s) * size / 1000


def n(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")


class Fig:
    """A small drawing kit: each method adds one shape."""

    def __init__(self, w, h):
        self.w, self.h, self.o = w, h, []

    def rect(self, x, y, w, h, fill="none", stroke=None, sw=1.5, r=0):
        s = f' stroke="{stroke}" stroke-width="{n(sw)}"' if stroke else ""
        rr = f' rx="{n(r)}"' if r else ""
        self.o.append(f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"{rr} fill="{fill}"{s}/>')

    def line(self, x1, y1, x2, y2, stroke=LAKE, sw=1.5, cap="butt"):
        self.o.append(f'<line x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" stroke="{stroke}" stroke-width="{n(sw)}" stroke-linecap="{cap}"/>')

    def path(self, d, fill="none", stroke=None, sw=1.5):
        s = f' stroke="{stroke}" stroke-width="{n(sw)}" stroke-linejoin="round" stroke-linecap="round"' if stroke else ""
        self.o.append(f'<path d="{d}" fill="{fill}"{s}/>')

    def circle(self, x, y, r, fill="none", stroke=None, sw=1.5):
        s = f' stroke="{stroke}" stroke-width="{n(sw)}"' if stroke else ""
        self.o.append(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{fill}"{s}/>')

    def text(self, x, y, s, size=17, fill=INK, bold=False, at="start"):
        self.o.append(f'<text x="{n(x)}" y="{n(y)}" font-size="{n(size)}" font-weight="{700 if bold else 400}" fill="{fill}" text-anchor="{at}">{html.escape(s)}</text>')

    def tag(self, x, y, s, fill=LAKE, size=17, at="start"):
        """Words on a solid tag, vertically centred on y. Returns the x of its right edge."""
        w = width(s, size, True) + size * 1.2
        h = size * 1.75
        x0 = x if at == "start" else (x - w / 2 if at == "middle" else x - w)
        self.rect(x0, y - h / 2, w, h, fill, r=4)
        self.text(x0 + w / 2, y + size * .35, s, size, WHITE, True, "middle")
        return x0 + w

    def num(self, x, y, k, r=13, fill=LAKE, ink=WHITE):
        self.circle(x, y, r, fill)
        self.text(x, y + r * .4, str(k), r * 1.15, ink, True, "middle")

    def arrow(self, x1, y1, x2, y2, stroke=LAKE, sw=2, head=9):
        a = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - head * .8 * math.cos(a), y2 - head * .8 * math.sin(a)
        self.line(x1, y1, bx, by, stroke, sw)
        p = [(x2, y2)] + [(x2 - head * math.cos(a + t), y2 - head * math.sin(a + t)) for t in (.45, -.45)]
        self.path("M" + " L".join(f"{n(px)} {n(py)}" for px, py in p) + " Z", stroke)

    def drop(self, x, y, r, fill=FLUID, stroke=LAKE, sw=1.2):
        """A drop whose round part is centred on (x, y)."""
        self.path(f"M{n(x)} {n(y - 2.1 * r)} C{n(x + .5 * r)} {n(y - 1.2 * r)} {n(x + r)} {n(y - .7 * r)} {n(x + r)} {n(y)} "
                  f"A{n(r)} {n(r)} 0 0 1 {n(x - r)} {n(y)} C{n(x - r)} {n(y - .7 * r)} {n(x - .5 * r)} {n(y - 1.2 * r)} {n(x)} {n(y - 2.1 * r)} Z", fill, stroke, sw)

    def svg(self, label):
        return (f'<svg class="sm-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img" '
                f'aria-label="{html.escape(label)}" font-family="{FONT}">{"".join(self.o)}</svg>')


# ---------------------------------------------------------------- equipment that appears in more than one figure
def syringe(f, x, y0, y1, top, minor, major, mid, fill, labels, unit, rod=STEEL, body=48):
    """An upright syringe drawn to scale: 0 is at y0 and `top` is at y1. The front edge of the stopper is at `fill`."""
    def Y(v):
        return y0 + (y1 - y0) * v / top
    h = body / 2
    end = y1 + 20

    def barrel(low):
        return f"M{n(x - 6)} {n(y0 - 22)} L{n(x - h)} {n(y0 - 8)} V{n(low)} H{n(x + h)} V{n(y0 - 8)} L{n(x + 6)} {n(y0 - 22)} Z"
    f.rect(x - 1.5, y0 - 84, 3, 50, RULE)                                                    # needle
    f.path(f"M{n(x - 6)} {n(y0 - 36)} V{n(y0 - 22)} H{n(x + 6)} V{n(y0 - 36)} Z", LAKE)       # hub
    f.path(barrel(end), WHITE)
    f.path(barrel(Y(fill)), FLUID)
    f.rect(x - 5, Y(fill) + 13, 10, end + 32 - Y(fill) - 13, rod, RULE, 1)                   # plunger rod
    f.rect(x - h, Y(fill), body, 13, INK)                                                    # stopper: its front edge is the dose
    for i in range(round(top / minor) + 1):
        big, half = i % major == 0, mid and i % mid == 0
        f.line(x - h, Y(i * minor), x - h + (20 if big else 14 if half else 9), Y(i * minor), LAKE, 1.6 if big else .9)
    f.path(barrel(end), "none", LAKE, 2)
    f.rect(x - h - 12, end, body + 24, 7, WHITE, LAKE, 2, 3)                                 # finger grips
    f.rect(x - h + 2, end + 32, body - 4, 8, rod, LAKE, 1.5, 3)                              # thumb rest
    for v in labels:
        f.text(x - h - 9, Y(v) + 6, f"{v:g}", 16, INK, False, "end")
    f.text(x - h - 9, y0 - 16, unit, 16, MUTED, False, "end")
    f.line(x - h - 4, Y(fill), x + h + 4, Y(fill), MAPLE, 2.5)
    return Y(fill)


def bag(f, x, y, w, h, level, pole_x, foot):
    """An IV bag on a pole that stands at height `foot`. Returns the place where its tubing starts."""
    f.rect(pole_x - 4, 14, 8, foot - 14, STEEL, RULE, 1)
    f.rect(pole_x - 18, foot - 4, 36, 8, RULE, r=3)
    f.path(f"M{n(pole_x)} 18 H{n(x + w / 2)} V{n(y - 2)}", "none", RULE, 4)
    f.rect(x, y, w, h, GLASS, None, r=14)
    lv = y + h * (1 - level)
    f.path(f"M{n(x)} {n(lv)} H{n(x + w)} V{n(y + h - 14)} a14 14 0 0 1 -14 14 H{n(x + 14)} a14 14 0 0 1 -14 -14 Z", FLUID)
    f.rect(x, y, w, h, "none", LAKE, 2, 14)
    f.circle(x + w / 2, y + 11, 4.5, WHITE, LAKE, 1.5)
    f.rect(x + w / 2 - 7, y + h, 14, 14, LAKE)
    return x + w / 2, y + h + 14


def vial(f, x, y, fluid=0, powder=0, label=None):
    """A vial 124 wide and 170 tall, with its top left corner at (x, y)."""
    f.rect(x + 26, y, 72, 17, MAPLE, r=3)
    f.rect(x + 34, y + 17, 56, 13, STEEL, RULE, 1)
    body = (f"M{x + 36} {y + 30} H{x + 88} V{y + 38} C{x + 112} {y + 42} {x + 124} {y + 50} {x + 124} {y + 64} V{y + 158} "
            f"a12 12 0 0 1 -12 12 H{x + 12} a12 12 0 0 1 -12 -12 V{y + 64} C{x} {y + 50} {x + 12} {y + 42} {x + 36} {y + 38} Z")
    f.path(body, WHITE)
    if fluid:
        t = y + 170 - fluid - powder
        f.path(f"M{x} {t} H{x + 124} V{y + 158} a12 12 0 0 1 -12 12 H{x + 12} a12 12 0 0 1 -12 -12 Z", FLUID)
    if powder:
        t = y + 170 - powder
        f.path(f"M{x} {t} H{x + 124} V{y + 158} a12 12 0 0 1 -12 12 H{x + 12} a12 12 0 0 1 -12 -12 Z", "#EFE7D2")
    f.path(body, "none", LAKE, 2)
    if label:
        f.rect(x + 1, y + 66, 122, 34 + 22 * (len(label) - 1), WHITE, LINE, 1)
        for i, t in enumerate(label):
            f.text(x + 62, y + 89 + i * 22, t, 19, INK, True, "middle")


# ---------------------------------------------------------------- the figures
# Every figure is narrow (W units wide), so that text or a worked example fits beside it on the page.
W = 420


def ch01():
    assert 75 / 80 * 2 == 1.875
    f = Fig(W, 520)
    f.text(16, 32, "The formula says", 17, MUTED)
    f.text(16, 72, "75 ÷ 80 × 2 =", 34, LAKE, True)
    f.rect(65, 94, 290, 350, LAKE, r=14)
    f.rect(84, 112, 252, 60, "#E9F1EA", r=5)
    f.text(322, 154, "1.875", 35, INK, True, "end")
    press = {"7": 1, "5": 2, "÷": 3, "8": 4, "0": 5, "×": 6, "2": 7, "=": 8}
    pad = "789÷456×123−0.=+"
    for i, k in enumerate(pad):
        x, y = 84 + (i % 4) * 66, 192 + (i // 4) * 60
        op, used = k in "÷×−+=", k in press
        f.rect(x, y, 54, 50, (SOFT if op else WHITE) if used else ("#32517A" if op else "#B9C6D6"), r=6)
        f.text(x + 24, y + 35, k, 24, WHITE if op else INK, used, "middle")
    for i, k in enumerate(pad):
        if k in press:
            f.num(84 + (i % 4) * 66 + 50, 192 + (i // 4) * 60 + 4, press[k], 12, MARK, INK)
    f.text(16, 478, "Press the keys in the same order, 1 to 8.", 17)
    f.text(16, 503, "Press = once, at the end. Then read the screen.", 17)
    return f


def ch02():
    f = Fig(W, 392)
    tops, fills = [106, 170, 234, 298], [LAKE, "#2F527F", MID, "#4F77A8"]
    names = [("kg", "kilograms"), ("g", "grams"), ("mg", "milligrams"), ("mcg", "micrograms")]
    for i, (u, nm) in enumerate(names):
        x = 16 + i * 97
        f.rect(x, tops[i], 97, 376 - tops[i], fills[i])
        f.text(x + 48.5, tops[i] + 35, u, 28, WHITE, True, "middle")
        f.text(x + 48.5, tops[i] + 58, nm, 16, WHITE, False, "middle")
        if i:
            f.path(f"M{x - 34} {tops[i - 1] - 7} C{x - 20} {tops[i - 1] - 26} {x + 16} {tops[i - 1] - 18} {x + 20} {tops[i] - 22}", "none", MAPLE, 2.2)
            f.arrow(x + 19.6, tops[i] - 24, x + 21, tops[i] - 5, MAPLE, 2.2, 10)
            f.text(x + 30, tops[i] - 38, "× 1000", 17, MAPLE, True)
    f.text(166, 30, "Down a step: multiply", 17, MUTED)
    f.text(404, 30, "× 1000", 17, MAPLE, True, "end")
    f.text(166, 56, "Up a step: divide", 17, MUTED)
    f.text(404, 56, "÷ 1000", 17, LAKE, True, "end")
    return f


def ch03():
    f = Fig(W, 588)
    f.path("M76 90 C50 100 40 114 40 134 V358 a20 20 0 0 0 20 20 H280 a20 20 0 0 0 20 -20 V134 C300 114 290 100 264 90 V70 H76 Z", "#D9A146", "#8F6420", 2)
    f.rect(64, 16, 212, 54, WHITE, LAKE, 2, 5)
    for i in range(13):
        f.line(80 + i * 15, 24, 80 + i * 15, 62, LINE, 2)
    f.rect(41, 130, 258, 214, WHITE)
    f.rect(41, 130, 258, 6, LAKE)
    f.text(58, 166, "AMOXICILLIN", 20, LAKE, True)
    f.text(58, 189, "oral suspension", 17, MUTED)
    f.rect(52, 200, 128, 30, MARK, r=3)
    f.text(58, 221, "250 mg/5 mL", 19, INK, True)
    f.text(58, 255, "150 mL", 18)
    f.line(58, 267, 282, 267, LINE, 1.2)
    f.text(58, 289, "DIN 0XXXXXXX", 16, MUTED)
    f.text(58, 310, "Lot XXXX", 16, MUTED)
    f.text(58, 331, "EXP YYYY-MM", 16, MUTED)
    for k, (x, y, c) in enumerate(((202, 159, RULE), (188, 215, MAPLE), (128, 249, RULE), (170, 326, RULE))):
        f.circle(x, y, 2.6, c)
        f.line(x, y, 346, y, c, 1.4)
        f.num(358, y, k + 1, 14, MAPLE if c == MAPLE else LAKE)
    y = 416
    f.num(30, y - 6, 1)
    f.text(52, y, "Drug name", 17, LAKE, True)
    f.text(52 + width("Drug name  ", 17, True), y, "Match it to the order.", 17)
    y += 38
    f.num(30, y - 6, 2, fill=MAPLE)
    f.text(52, y, "The strength", 17, LAKE, True)
    r = f.tag(52 + width("The strength  ", 17, True), y - 6, "H = 250 mg", size=16)
    f.tag(r + 7, y - 6, "Q = 5 mL", size=16)
    f.text(52, y + 28, "Read the slash as “in”.", 17, MUTED)
    f.text(52, y + 50, "250 mg/5 mL is 250 mg in 5 mL.", 17, MUTED)
    y += 84
    f.num(30, y - 6, 3)
    f.text(52, y, "The whole bottle", 17, LAKE, True)
    f.text(52 + width("The whole bottle  ", 17, True), y, "It is not Q.", 17, MAPLE, True)
    y += 34
    f.num(30, y - 6, 4)
    f.text(52, y, "Expiry date", 17, LAKE, True)
    f.text(52 + width("Expiry date  ", 17, True), y, "Do not give it after this date.", 17)
    return f


def ch04():
    assert 650 / 325 * 1 == 2
    f = Fig(W, 456)
    f.rect(16, 16, 234, 142, WHITE, RULE, 1.5, 6)
    f.path("M16 44 V22 a6 6 0 0 1 6 -6 H244 a6 6 0 0 1 6 6 V44 Z", LAKE)
    f.text(30, 36, "THE ORDER", 15, WHITE, True)
    f.text(30, 72, "acetaminophen", 18, INK, True)
    f.rect(24, 83, 106, 28, MARK, r=3)
    f.text(30, 103, "650 mg PO", 18, INK, True)
    f.text(30, 129, "every 6 hours", 17, MUTED)
    f.text(30, 149, "as needed for pain", 17, MUTED)
    f.rect(58, 180, 150, 26, LAKE, r=4)
    f.path("M74 206 H192 V214 C216 216 224 224 224 238 V332 a12 12 0 0 1 -12 12 H54 a12 12 0 0 1 -12 -12 V238 C42 224 50 216 74 214 Z", GLASS, LAKE, 2)
    f.rect(43, 236, 180, 92, WHITE)
    f.line(43, 236, 223, 236, LAKE, 1.5)
    f.line(43, 328, 223, 328, LAKE, 1.5)
    f.text(56, 260, "ACETAMINOPHEN", 17, LAKE, True)
    f.rect(50, 269, 138, 28, MARK, r=3)
    f.text(56, 289, "325 mg tablets", 18, INK, True)
    f.text(56, 317, "100 tablets", 16, MUTED)
    f.path("M130 97 H272", "none", MAPLE, 1.6)
    f.path("M188 283 H254 M254 262 V304 M254 262 H272 M254 304 H272", "none", MAPLE, 1.6)
    f.text(272, 68, "From the order", 17, MUTED)
    f.tag(272, 97, "D = 650 mg", size=17)
    f.text(272, 233, "From the label", 17, MUTED)
    f.tag(272, 262, "H = 325 mg", size=17)
    f.tag(272, 304, "Q = 1 tablet", size=17)
    f.line(16, 364, 404, 364, LINE, 1.2)
    f.text(16, 396, "D ÷ H × Q", 20, MUTED)
    f.text(130, 396, "650 ÷ 325 × 1 = 2", 20, LAKE, True)
    e = f.tag(16, 428, "Give 2 tablets", GREEN, 18)
    for x in (e + 30, e + 72):
        f.circle(x, 428, 16, WHITE, LAKE, 2)
        f.line(x - 10, 428, x + 10, 428, RULE, 1.5)
    return f


def ch05():
    assert 500 / 250 * 5 == 10
    f = Fig(W, 466)
    H, r0, r1, yb, xc = 280, 74, 100, 312, 126              # height, bottom and top radius, base line, centre

    def rad(h):
        return r0 + (r1 - r0) * h / H

    def vol(h):
        return sum(rad(h * (i + .5) / 200) ** 2 for i in range(200)) * h / 200

    def level(ml):
        """The height of a volume in a cup that widens toward the top. 30 mL sits at nine tenths of the height."""
        lo, hi, want = 0, H, vol(H * .9) * ml / 30
        for _ in range(50):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if vol(m) < want else (lo, m)
        return lo
    h10 = level(10)
    cup = f"M{xc - r0} {yb} L{xc - r1} {yb - H} H{xc + r1} L{xc + r0} {yb} Z"
    f.path(cup, WHITE)
    f.path(f"M{xc - r0} {yb} L{n(xc - rad(h10))} {n(yb - h10)} H{n(xc + rad(h10))} L{xc + r0} {yb} Z", "#F3CFA6")
    f.path(cup, "none", LAKE, 2.2)
    f.rect(xc - r1 - 9, yb - H - 9, 2 * r1 + 18, 10, WHITE, LAKE, 2, 4)
    for ml in (5, 10, 15, 20, 25, 30):
        h = level(ml)
        y, xr, hot = yb - h, xc + rad(h), ml == 10
        f.line(xr - 54, y, xr - 2, y, MAPLE if hot else LAKE, 2.6 if hot else 1.8)
        f.text(xr - 62, y + (-6 if hot else 6), f"{ml} mL", 18 if hot else 16, MAPLE if hot else INK, hot, "end")
    f.arrow(8, yb - h10, xc - rad(h10) - 5, yb - h10, MAPLE, 2.4, 12)
    x = 250
    f.text(x, 52, "The order says", 17, MUTED)
    f.text(x, 78, "amoxicillin", 18, INK, True)
    f.text(x, 101, "500 mg", 18, INK, True)
    f.line(x, 122, 404, 122, LINE, 1.2)
    f.text(x, 152, "The label says", 17, MUTED)
    f.text(x, 178, "250 mg/5 mL", 18, INK, True)
    f.line(x, 199, 404, 199, LINE, 1.2)
    f.text(x, 229, "Put the cup on", 17)
    f.text(x, 251, "a flat surface.", 17)
    f.text(x, 281, "Read the line at", 17)
    f.text(x, 303, "eye level.", 17)
    f.line(16, 338, 404, 338, LINE, 1.2)
    f.text(16, 370, "D ÷ H × Q", 18, MUTED)
    f.text(16, 402, "500 ÷ 250 × 5 = 10", 24, LAKE, True)
    f.tag(16, 436, "Give 10 mL", GREEN, 20)
    return f


def ch06():
    assert 4 / 10 * 1 == .4 and 75 / 80 * 2 == 1.875
    f = Fig(W, 650)
    f.line(210, 16, 210, 634, LINE, 1.2)
    f.text(16, 32, "1 mL syringe", 18, LAKE, True)
    f.text(16, 55, "a line every 0.01 mL", 17, MUTED)
    y = syringe(f, 80, 160, 500, 1, .01, 10, 5, .4, [i / 10 for i in range(1, 11)], "mL")
    f.arrow(130, y, 109, y, MAPLE, 2, 9)
    f.tag(127, y, "0.4 mL", MAPLE, 17)
    f.text(16, 600, "4 mg from 10 mg/mL", 17, MUTED)
    f.text(16, 624, "4 ÷ 10 × 1 = 0.4", 18, LAKE, True)
    f.text(226, 32, "3 mL syringe", 18, LAKE, True)
    f.text(226, 55, "a line every 0.1 mL", 17, MUTED)
    y = syringe(f, 290, 160, 500, 3, .1, 5, 0, 1.9, [.5, 1, 1.5, 2, 2.5, 3], "mL", body=54)
    f.arrow(341, y, 322, y, MAPLE, 2, 9)
    f.tag(338, y, "1.9 mL", MAPLE, 17)
    f.text(226, 589, "75 mg from 80 mg/2 mL", 16.5, MUTED)
    f.text(226, 612, "75 ÷ 80 × 2 = 1.875", 18, LAKE, True)
    f.text(226, 635, "1.875 rounds to 1.9", 17, MUTED)
    return f


def ch07():
    f = Fig(W, 620)

    def small(y, **kw):
        """A vial at seven eighths of its size, with its top at y."""
        f.o.append(f'<g transform="translate(20 {n(y)}) scale(.875)">')
        vial(f, 0, 0, **kw)
        f.o.append("</g>")
    x, cx = 160, 20 + 62 * .875
    small(16, powder=34, label=["1 g"])
    f.num(x + 13, 56, 1)
    f.text(x + 35, 62, "Powder", 18, LAKE, True)
    f.text(x, 96, "The amount in the vial", 17)
    f.text(x, 120, "It is not H.", 17, MAPLE, True)
    f.arrow(cx, 174, cx, 198, RULE, 2.4, 12)
    small(292, fluid=40, powder=24)
    f.rect(cx - 1.5, 272, 3, 66, RULE)                                                       # a syringe above the second vial
    f.rect(cx - 7, 262, 14, 12, LAKE)
    f.rect(cx - 15, 220, 30, 42, FLUID)
    f.rect(cx - 15, 212, 30, 9, INK)
    f.rect(cx - 15, 206, 30, 56, "none", LAKE, 2, 2)
    f.drop(cx, 362, 5)
    f.num(x + 13, 290, 2)
    f.text(x + 35, 296, "Add the diluent", 18, LAKE, True)
    f.text(x, 330, "9.6 mL of sterile water", 17)
    f.text(x, 354, "It is not Q.", 17, MAPLE, True)
    f.arrow(cx, 448, cx, 462, RULE, 2.4, 12)
    small(468, fluid=112, label=["100", "mg/mL"])
    f.num(x + 13, 484, 3)
    f.text(x + 35, 490, "Mixed", 18, LAKE, True)
    f.text(x, 524, "The final strength", 17)
    f.tag(x, 552, "H = 100 mg", size=17)
    f.tag(x, 588, "Q = 1 mL", size=17)
    return f


def ch08():
    assert 20 * 15 == 300 and round(154 / 2.2, 1) == 70
    f = Fig(W, 560)
    f.text(16, 32, "The chart", 17, MUTED)
    f.text(16, 57, "20 kg", 20, INK, True)
    f.circle(146, 48, 27, MID)                                                               # a person on a scale
    f.path("M100 176 V116 C100 94 116 84 146 84 C176 84 192 94 192 116 V176 Z", MID)
    f.rect(112, 170, 30, 46, LAKE, r=3)
    f.rect(150, 170, 30, 46, LAKE, r=3)
    f.rect(44, 216, 204, 46, STEEL, RULE, 1.5, 7)
    f.rect(96, 224, 100, 30, LAKE, r=4)
    f.text(146, 246, "20.0 kg", 19, WHITE, True, "middle")
    f.rect(60, 262, 24, 8, RULE, r=2)
    f.rect(208, 262, 24, 8, RULE, r=2)
    x = 272
    f.text(x, 32, "The order", 17, MUTED)
    f.text(x, 57, "15 mg/kg", 20, INK, True)
    f.text(x, 90, "15 mg for", 17, MUTED)
    f.text(x, 112, "each kilogram", 17, MUTED)
    f.text(x, 246, "Kilograms only.", 17, MAPLE, True)
    for i in range(20):
        bx, by = 16 + (i % 10) * 39.1, 292 + (i // 10) * 40
        f.rect(bx, by, 35, 35, LAKE, r=4)
        f.text(bx + 17.5, by + 23, "15", 17, WHITE, True, "middle")
    f.text(16, 396, "20 kg is 20 blocks of 15 mg.", 17, MUTED)
    f.text(16, 430, "kg × dose per kg", 18, MUTED)
    f.text(16, 464, "20 × 15 =", 28, LAKE, True)
    f.tag(154, 454, "300 mg", GREEN, 20)
    f.line(16, 488, 404, 488, LINE, 1.2)
    f.text(16, 516, "Weight in pounds? Fix it first.", 17)
    f.text(16, 541, "154 lb ÷ 2.2 = 70 kg", 18, LAKE, True)
    return f


def ch09():
    f = Fig(W, 532)

    def scale(y, kg, lo, hi, top, order, ok):
        L, H = kg * lo, kg * hi
        assert (L <= order <= H) == ok

        def X(v):
            return 24 + 352 * v / top
        f.text(16, y, f"{kg} kg child", 18, LAKE, True)
        f.text(16, y + 24, f"Reference: {lo} to {hi} mg/kg each dose", 17, MUTED)
        b = y + 74
        f.rect(X(0), b, X(L) - X(0), 34, STEEL)
        f.rect(X(L), b, X(H) - X(L), 34, "#BFDDC9")
        f.rect(X(H), b, X(top) - X(H), 34, "#F3D2CF")
        f.text(X(L) + 7, b + 23, "Safe", 16, "#1F4D33", True)
        f.rect(X(0), b, 352, 34, "none", LAKE, 1.5)
        f.text(X(L) + 10, b - 11, f"{kg} × {lo} = {L}", 17, GREEN, True, "end")
        f.text(X(H) - 10, b - 11, f"{kg} × {hi} = {H}", 17, GREEN, True)
        for i in range(5):
            v = top * i / 4
            f.line(X(v), b + 34, X(v), b + 42, LAKE, 1.5)
            f.text(X(v), b + 59, f"{v:g}" + (" mg" if i == 4 else ""), 16, GREEN if v in (L, H) else MUTED, v in (L, H), "middle")
        c = LAKE if ok else MAPLE
        f.line(X(order), b - 4, X(order), b + 78, c, 3)
        f.tag(X(order), b + 90, f"Order: {order} mg", c, 17, "middle")
        if ok:
            f.text(X(order), b + 128, "Inside the range", 17, GREEN, True, "middle")
        else:
            f.text(404, b + 128, "Above the range. Do not give it.", 17, MAPLE, True, "end")
    scale(34, 20, 10, 15, 400, 250, True)
    f.line(16, 262, 404, 262, LINE, 1.2)
    scale(300, 12, 5, 10, 240, 200, False)
    return f


def ch10():
    assert 1000 / 8 == 125
    f = Fig(W, 520)
    px, py = bag(f, 48, 40, 124, 160, .74, 24, 384)
    f.rect(59, 100, 102, 74, WHITE, LINE, 1, 3)
    for i, t in enumerate(("Normal", "saline", "1000 mL")):
        f.text(px, 122 + i * 21, t, 17, LAKE if i < 2 else INK, True, "middle")
    f.path(f"M{n(px)} {n(py)} V{n(py + 10)}", "none", TUBE, 5)
    f.rect(px - 12, py + 10, 24, 46, WHITE, LAKE, 1.8, 4)                                    # drip chamber
    f.rect(px - 11, py + 36, 22, 19, FLUID)
    f.drop(px, py + 26, 3.6)
    f.path(f"M{n(px)} {n(py + 59)} V322 a12 12 0 0 0 12 12 H188", "none", TUBE, 5)
    f.path("M378 334 H392", "none", TUBE, 5)
    f.arrow(388, 334, 412, 334, SOFT, 5, 17)
    f.text(404, 384, "To the patient", 17, MUTED, False, "end")
    f.rect(186, 54, 192, 306, STEEL, RULE, 1.5, 12)
    f.rect(198, 68, 168, 112, LAKE, r=5)
    f.text(208, 94, "RATE", 16, "#C9D6E6", True)
    f.text(356, 94, "mL/h", 16, "#C9D6E6", True, "end")
    f.text(356, 139, "125", 44, WHITE, True, "end")
    f.line(208, 150, 356, 150, "#4A6585", 1)
    f.text(208, 170, "VOLUME", 15, "#C9D6E6", True)
    f.text(356, 170, "1000 mL", 16, WHITE, True, "end")
    for i, k in enumerate("123456789.0"):
        x, y = 198 + (i % 3) * 35, 196 + (i // 3) * 37
        f.rect(x, y, 30, 31, WHITE, RULE, 1, 4)
        f.text(x + 15, y + 22, k, 17, INK, True, "middle")
    f.rect(308, 196, 58, 50, GREEN, r=5)
    f.text(337, 227, "RUN", 17, WHITE, True, "middle")
    f.rect(308, 253, 58, 50, MAPLE, r=5)
    f.text(337, 284, "STOP", 17, WHITE, True, "middle")
    f.line(16, 402, 404, 402, LINE, 1.2)
    f.text(16, 433, "The order", 17, MUTED)
    f.text(16 + width("The order  ", 17), 433, "1000 mL over 8 hours", 19, INK, True)
    f.text(16, 464, "mL ÷ hours = mL/h", 18, MUTED)
    f.text(16, 498, "1000 ÷ 8 = 125", 24, LAKE, True)
    f.tag(404, 490, "125 mL/h", GREEN, 20, "end")
    return f


def ch11():
    f = Fig(W, 452)

    def chamber(x, tiny):
        f.rect(x - 9, 18, 18, 34, STEEL, RULE, 1.2)
        f.rect(x - 36, 50, 72, 14, LAKE, r=3)
        f.rect(x - 32, 64, 64, 146, WHITE)
        f.rect(x - 32, 154, 64, 56, FLUID)
        f.rect(x - 32, 64, 64, 146, "none", LAKE, 2)
        f.rect(x - 36, 210, 72, 12, LAKE, r=3)
        if tiny:
            f.rect(x - 1.5, 64, 3, 24, RULE)
            for y in (98, 114, 130, 146):
                f.drop(x, y, 2.6, sw=.9)
        else:
            f.rect(x - 7, 64, 14, 10, RULE)
            f.drop(x, 98, 7.5)
            f.drop(x, 135, 7.5)
        f.path(f"M{x} 225 V374", "none", TUBE, 6)
        f.path(f"M{x - 22} 252 H{x + 18} L{x + 26} 312 H{x - 22} Z", WHITE, LAKE, 2)         # roller clamp
        f.circle(x + 2, 279, 13, MAPLE)
        f.circle(x + 2, 279, 4, WHITE)
    chamber(54, False)
    chamber(366, True)
    f.text(102, 72, "Macrodrip", 20, LAKE, True)
    f.text(102, 98, "10, 15 or 20", 17)
    f.text(102, 119, "drops/mL", 17)
    f.text(102, 143, "Big drops", 17, MUTED)
    f.text(318, 72, "Microdrip", 20, LAKE, True, "end")
    f.text(318, 98, "60 drops/mL", 17, INK, False, "end")
    f.text(318, 143, "Tiny drops", 17, MUTED, False, "end")
    f.text(68, 344, "Roller clamp", 17, MUTED)
    f.text(352, 344, "Roller clamp", 17, MUTED, False, "end")
    f.rect(202, 164, 16, 14, LAKE, r=2)                                                      # stopwatch
    f.circle(210, 220, 44, WHITE, LAKE, 4)
    for i in range(12):
        s, c = math.sin(i * math.pi / 6), math.cos(i * math.pi / 6)
        f.line(210 + 34 * s, 220 - 34 * c, 210 + 39 * s, 220 - 39 * c, LAKE, 1.6)
    f.line(210, 220, 210, 190, MAPLE, 2.6, "round")
    f.circle(210, 220, 3.5, MAPLE)
    f.text(210, 288, "Count the drops", 17, INK, False, "middle")
    f.text(210, 310, "for one minute.", 17, INK, False, "middle")
    f.line(16, 386, 404, 386, LINE, 1.2)
    f.text(210, 414, "mL × drop factor ÷ minutes = drops/min", 19, LAKE, True, "middle")
    f.text(210, 438, "The drop factor is on the tubing package.", 17, MUTED, False, "middle")
    return f


def ch12():
    f = Fig(W, 544)
    f.text(16, 32, "0.3 mL insulin syringe", 18, LAKE, True)
    f.text(404, 32, "a line every 1 unit", 17, MUTED, False, "end")
    y = syringe(f, 104, 136, 436, 30, 1, 5, 0, 6, [5, 10, 15, 20, 25, 30], "units", rod="#F0B27A", body=50)
    f.arrow(172, y, 134, y, MAPLE, 2, 9)
    f.tag(170, y, "6 units", MAPLE, 18)
    f.text(170, y + 46, "The order says 6 units.", 17, MUTED)
    f.text(170, y + 72, "Draw up to the 6 line.", 18, LAKE, True)
    f.text(170, y + 95, "No math.", 18, LAKE, True)
    f.text(16, 526, "Never use a mL syringe for insulin.", 17, MAPLE, True)
    return f


def ch13():
    assert 1200 / 25000 * 500 == 24 and 24 / 500 * 25000 == 1200
    f = Fig(W, 556)
    px, py = bag(f, 44, 40, 176, 220, .8, 22, 396)
    f.rect(54, 108, 156, 124, WHITE, LINE, 1, 3)
    f.text(px, 134, "HEPARIN", 19, LAKE, True, "middle")
    f.rect(px - 69, 144, 138, 28, MARK, r=3)
    f.text(px, 164, "25 000 units", 18, INK, True, "middle")
    f.text(px, 190, "in", 16, MUTED, False, "middle")
    f.rect(px - 43, 197, 86, 28, MARK, r=3)
    f.text(px, 217, "500 mL", 18, INK, True, "middle")
    f.path(f"M{n(px)} {n(py + 3)} V302", "none", TUBE, 5)
    f.rect(44, 304, 176, 84, STEEL, RULE, 1.5, 10)
    f.rect(56, 317, 110, 58, LAKE, r=5)
    f.text(65, 358, "24", 33, WHITE, True)
    f.text(109, 358, "mL/h", 17, "#C9D6E6", True)
    f.rect(176, 317, 33, 25, GREEN, r=4)
    f.rect(176, 350, 33, 25, MAPLE, r=4)
    f.path(f"M{n(px + 69)} 158 H246 M{n(px + 43)} 211 H246", "none", MAPLE, 1.6)
    x = 246
    f.text(x, 34, "The order", 17, MUTED)
    f.text(x, 58, "heparin", 18, INK, True)
    f.text(x, 80, "1200 units/h", 18, INK, True)
    f.tag(x, 106, "D = 1200 units", size=16)
    f.text(x, 136, "each hour", 17, MUTED)
    f.tag(x, 158, "H = 25 000 units", size=16)
    f.tag(x, 211, "Q = 500 mL", size=16)
    f.text(x, 246, "from the strength", 17, MUTED)
    f.line(16, 414, 404, 414, LINE, 1.2)
    f.text(16, 443, "D ÷ H × Q = mL/h", 18, MUTED)
    f.text(16, 474, "1200 ÷ 25000 × 500 = 24", 22, LAKE, True)
    f.tag(404, 467, "24 mL/h", GREEN, 18, "end")
    f.text(16, 511, "Check it backwards", 17, MUTED)
    f.text(16, 536, "24 ÷ 500 × 25000 = 1200", 18, LAKE, True)
    return f


def ch14():
    into = [("Breakfast drinks", 550, "#F3CFA6"), ("Other drinks", 400, "#E3AE74"), ("IV fluid", 800, FLUID), ("IV antibiotic", 100, SOFT)]
    out = [("Urine", 450, "#F6DE8D"), ("Urine", 500, "#EBC653"), ("Urine", 350, "#F6DE8D"), ("Emesis", 150, "#B9D6BE"), ("Drain", 80, "#E9B4AF")]
    I, O = sum(v for _, v, _ in into), sum(v for _, v, _ in out)
    assert (I, O, I - O) == (1850, 1530, 320)
    f = Fig(W, 508)

    def Y(v):
        return 356 - 300 * v / 2000

    def cylinder(x, title, parts, total):
        w = 56
        f.text(x - 10, 32, title, 19, LAKE, True)
        f.rect(x, Y(2000), w, 300, WHITE)
        at = 0
        for name, v, c in parts:
            f.rect(x, Y(at + v), w, Y(at) - Y(at + v), c)
            f.line(x, Y(at + v), x + w, Y(at + v), WHITE, 1.5)
            mid = Y(at + v / 2)
            mid -= 3 if name == "Drain" else 0
            f.line(x + w, mid, x + w + 10, mid, RULE, 1.4)
            f.text(x + w + 15, mid + 6, name, 17)
            if name == "Breakfast drinks":                                                   # too long for one line
                f.text(x + w + 15, mid + 28, str(v), 17, INK, True)
            else:
                f.text(x + w + 15 + width(name + " ", 17), mid + 6, str(v), 17, INK, True)
            at += v
        for v in range(0, 2001, 100):
            f.line(x, Y(v), x + (16 if v % 500 == 0 else 8), Y(v), LAKE, 1.6 if v % 500 == 0 else 1)
        f.path(f"M{x} {n(Y(2000) - 6)} V356 H{x + w} V{n(Y(2000) - 6)}", "none", LAKE, 2.2)
        f.rect(x - 10, 356, w + 20, 9, LAKE, r=3)
        f.text(x - 10, 400, "Total", 17, MUTED)
        f.tag(x + 38, 394, f"{total} mL", LAKE, 18)
    cylinder(26, "Intake", into, I)
    cylinder(250, "Output", out, O)
    f.line(16, 422, 404, 422, LINE, 1.2)
    f.text(16, 455, "Intake − output", 17, MUTED)
    f.text(16 + width("Intake − output   ", 17), 455, "1850 − 1530", 20, LAKE, True)
    f.tag(404, 449, "+320 mL", GREEN, 18, "end")
    f.text(16, 488, "More went in than came out.", 17)
    return f


def ch15():
    f = Fig(W, 424)
    parts = [("Part 1", 1, 12, "Chapters 1 to 7", LAKE), ("Part 2", 13, 22, "Chapters 8 to 11", MID), ("Part 3", 23, 30, "Chapters 12 to 14", "#2F6F7E")]
    w, y = 388 / 12, 34
    for t, a, b, ch, c in parts:
        f.text(16, y, t, 20, LAKE, True)
        f.text(84, y, f"Questions {a} to {b}", 17)
        f.text(404, y, ch, 17, MUTED, False, "end")
        for i in range(b - a + 1):
            f.rect(16 + i * w, y + 14, w - 3, 48, c, r=3)
            f.text(16 + i * w + (w - 3) / 2, y + 44, str(a + i), 16, WHITE, True, "middle")
        y += 106
    f.line(16, 326, 404, 326, LINE, 1.2)
    f.text(16, 358, "30 questions. No new math.", 18)
    for i, t in enumerate(("Find", "Plug", "Check")):
        bx = 16 + i * 112
        f.num(bx + 13, 392, i + 1)
        f.text(bx + 35, 398, t, 18, LAKE, True)
    return f


# ---------------------------------------------------------------- the cover and the part pages
def scale_band(f, y, h, x0, fill, right, step=15.5):
    """The barrel of a large syringe, running off the right edge of the page."""
    f.rect(x0, y, right - x0 + 20, h, "#27486F")
    f.rect(x0, y, fill - x0, h, MID)
    f.rect(fill, y, 26, h, "#12233B")
    f.rect(fill + 26, y + h / 2 - 11, right - fill, 22, "#35557D")
    i = 0
    while x0 + 24 + i * step < right + 5:
        x = x0 + 24 + i * step
        big, half = i % 10 == 0, i % 5 == 0
        f.line(x, y, x, y + (40 if big else 28 if half else 18), WHITE if big else "#A9BDD4", 1.8 if big else 1.1)
        if big and i:
            f.text(x, y - 12, f"{i / 10:g}", 17, "#C9D6E6", False, "middle")
        i += 1
    f.path(f"M{right + 20} {y} H{x0} V{y + h} H{right + 20}", "none", "#DCE5F0", 2.4)
    f.line(fill, y - 8, fill, y + h + 34, "#E0564C", 3.4)


def cover(author, cred, edition):
    f = Fig(612, 792)
    f.rect(0, 0, 612, 792, LAKE)
    f.text(60, 76, "Open Source Nursing", 14, "#C9D6E6", True)
    f.text(552, 76, "opensourcenursing.ca", 14, "#C9D6E6", False, "end")
    f.line(60, 92, 552, 92, "#4A6585", 1)
    f.text(57, 198, "Survival Math", 74, WHITE, True)
    f.text(60, 240, "A Canadian Open Text", 25, "#DCE5F0")
    f.rect(60, 268, 84, 5, "#D0342B")
    f.text(60, 312, "Medication math for practical nursing", 17, "#DCE5F0")
    f.text(60, 336, "and registered nursing students", 17, "#DCE5F0")
    scale_band(f, 438, 104, 60, 60 + 24 + 22 * 15.5, 612)
    f.tag(60 + 24 + 22 * 15.5, 590, "D ÷ H × Q", "#B3261E", 21, "middle")
    f.line(60, 676, 552, 676, "#4A6585", 1)
    f.text(60, 706, author, 21, WHITE, True)
    f.text(60, 727, cred, 13, "#C9D6E6")
    f.text(552, 706, edition, 13, "#C9D6E6", False, "end")
    f.text(552, 727, "CC BY-NC-SA 4.0", 13, "#C9D6E6", False, "end")
    return f.svg("Cover of Survival Math: A Canadian Open Text")


def part_band():
    f = Fig(612, 200)
    scale_band(f, 40, 104, 60, 60 + 24 + 22 * 15.5, 612)
    return f.svg("").replace('role="img" aria-label=""', 'aria-hidden="true"')


FIGS = {"fig_ch01_keys": ch01, "fig_ch02_stairs": ch02, "fig_ch03_label": ch03, "fig_ch04_dhq": ch04, "fig_ch05_cup": ch05,
        "fig_ch06_syringes": ch06, "fig_ch07_mix": ch07, "fig_ch08_weight": ch08, "fig_ch09_range": ch09, "fig_ch10_pump": ch10,
        "fig_ch11_drip": ch11, "fig_ch12_insulin": ch12, "fig_ch13_heparin": ch13, "fig_ch14_balance": ch14, "fig_ch15_map": ch15}


def draw(name, label):
    return FIGS[name]().svg(label)


if __name__ == "__main__":
    import sys
    css = open("pdf/fonts.css", encoding="utf-8").read().replace('url("fonts/', 'url("pdf/fonts/')
    open(sys.argv[1], "w", encoding="utf-8").write(
        f'<!doctype html><meta charset="utf-8"><title>Figures</title><style>{css}body{{margin:12px;display:grid;grid-template-columns:repeat(5,420px);gap:12px;background:#ccc}}svg{{background:#fff}}</style>'
        + "".join(draw(k, k) for k in FIGS))
