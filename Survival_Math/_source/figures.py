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
def syringe(f, x0, x1, y, top, minor, major, mid, fill, labels, unit, rod=STEEL, body=44):
    """A syringe drawn to scale: 0 is at x0 and `top` is at x1. The front edge of the stopper is at `fill`."""
    def X(v):
        return x0 + (x1 - x0) * v / top
    h = body / 2
    end = x1 + 22

    def barrel(right):
        return f"M{n(x0 - 22)} {n(y - 6)} L{n(x0 - 8)} {n(y - h)} H{n(right)} V{n(y + h)} H{n(x0 - 8)} L{n(x0 - 22)} {n(y + 6)} Z"
    f.rect(x0 - 92, y - 1.5, 56, 3, RULE)                                                    # needle
    f.path(f"M{n(x0 - 38)} {n(y - 6)} H{n(x0 - 22)} V{n(y + 6)} H{n(x0 - 38)} Z", LAKE)       # hub
    f.path(barrel(end), WHITE)
    f.path(barrel(X(fill)), FLUID)
    f.rect(X(fill) + 13, y - 5, end + 40 - X(fill) - 13, 10, rod, RULE, 1)                   # plunger rod
    f.rect(X(fill), y - h, 13, body, INK)                                                    # stopper: its front edge is the dose
    for i in range(round(top / minor) + 1):
        big, half = i % major == 0, mid and i % mid == 0
        f.line(X(i * minor), y - h, X(i * minor), y - h + (20 if big else 14 if half else 9), LAKE, 1.6 if big else 1)
    f.path(barrel(end), "none", LAKE, 2)
    f.rect(end, y - h - 12, 7, body + 24, WHITE, LAKE, 2, 3)                                 # finger grips
    f.rect(end + 40, y - h + 2, 8, body - 4, rod, LAKE, 1.5, 3)                              # thumb rest
    for v in labels:
        f.text(X(v), y - h - 9, f"{v:g}", 16, INK, False, "middle")
    f.text(x0 - 12, y - h - 9, unit, 16, MUTED, False, "end")
    f.line(X(fill), y - h - 4, X(fill), y + h + 4, MAPLE, 2.5)
    return X(fill)


def bag(f, x, y, w, h, level, pole_x):
    """An IV bag on a pole. Returns the place where its tubing starts."""
    f.rect(pole_x - 4, 18, 8, f.h - 40, STEEL, RULE, 1)
    f.rect(pole_x - 22, f.h - 26, 44, 8, RULE, r=3)
    f.path(f"M{n(pole_x)} 22 H{n(x + w / 2)} V{n(y - 2)}", "none", RULE, 4)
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
def ch01():
    assert 75 / 80 * 2 == 1.875
    f = Fig(720, 372)
    f.rect(24, 20, 250, 332, LAKE, r=14)
    f.rect(42, 38, 214, 58, "#E9F1EA", r=5)
    f.text(242, 79, "1.875", 34, INK, True, "end")
    press = {"7": 1, "5": 2, "÷": 3, "8": 4, "0": 5, "×": 6, "2": 7, "=": 8}
    pad = "789÷456×123−0.=+"
    for i, k in enumerate(pad):
        x, y = 42 + (i % 4) * 55.5, 114 + (i // 4) * 57
        op, used = k in "÷×−+=", k in press
        f.rect(x, y, 47, 47, (SOFT if op else WHITE) if used else ("#32517A" if op else "#B9C6D6"), r=6)
        f.text(x + 21, y + 33, k, 23, WHITE if op else INK, used, "middle")
    for i, k in enumerate(pad):
        if k in press:
            f.num(42 + (i % 4) * 55.5 + 43, 114 + (i // 4) * 57 + 4, press[k], 11, MARK, INK)
    x = 312
    f.text(x, 50, "The formula says", 17, MUTED)
    f.text(x, 90, "75 ÷ 80 × 2 =", 34, LAKE, True)
    f.text(x, 140, "Press the keys in the same order, 1 to 8.", 17)
    for i, (k, v) in enumerate(press.items()):
        kx, op = x + i * 47, k in "÷×="
        f.rect(kx, 158, 40, 40, LAKE if op else WHITE, LAKE if op else RULE, 1.5, 5)
        f.text(kx + 20, 186, k, 21, WHITE if op else INK, True, "middle")
        f.num(kx + 20, 217, v, 11, MARK, INK)
    f.text(x, 268, "Press = once, at the end. Then read the screen.", 17)
    f.rect(x, 288, 130, 50, "#E9F1EA", RULE, 1, 5)
    f.text(x + 65, 323, "1.875", 29, INK, True, "middle")
    return f


def ch02():
    f = Fig(720, 352)
    tops, fills = [78, 138, 198, 258], [LAKE, "#2F527F", MID, "#4F77A8"]
    names = [("kg", "kilograms"), ("g", "grams"), ("mg", "milligrams"), ("mcg", "micrograms")]
    for i, (u, nm) in enumerate(names):
        x = 24 + i * 168
        f.rect(x, tops[i], 168, 330 - tops[i], fills[i])
        f.text(x + 84, tops[i] + 37, u, 31, WHITE, True, "middle")
        f.text(x + 84, tops[i] + 60, nm, 16, WHITE, False, "middle")
        if i:
            f.path(f"M{x - 34} {tops[i - 1] - 8} C{x - 18} {tops[i - 1] - 30} {x + 22} {tops[i - 1] - 24} {x + 27} {tops[i] - 20}", "none", MAPLE, 2.2)
            f.arrow(x + 26.6, tops[i] - 22, x + 28, tops[i] - 5, MAPLE, 2.2, 10)
            f.text(x + 42, tops[i] - 20, "× 1000", 18, MAPLE, True)
    f.text(450, 38, "Down a step: multiply", 17, MUTED)
    f.text(696, 38, "× 1000", 18, MAPLE, True, "end")
    f.text(450, 64, "Up a step: divide", 17, MUTED)
    f.text(696, 64, "÷ 1000", 18, LAKE, True, "end")
    return f


def ch03():
    f = Fig(720, 408)
    f.path("M66 98 C40 108 30 122 30 142 V366 a20 20 0 0 0 20 20 H270 a20 20 0 0 0 20 -20 V142 C290 122 280 108 254 98 V78 H66 Z", "#D9A146", "#8F6420", 2)
    f.rect(54, 24, 212, 54, WHITE, LAKE, 2, 5)
    for i in range(13):
        f.line(70 + i * 15, 32, 70 + i * 15, 70, LINE, 2)
    f.rect(31, 138, 258, 214, WHITE)
    f.rect(31, 138, 258, 6, LAKE)
    f.text(48, 174, "AMOXICILLIN", 20, LAKE, True)
    f.text(48, 197, "oral suspension", 17, MUTED)
    f.rect(42, 208, 128, 30, MARK, r=3)
    f.text(48, 229, "250 mg/5 mL", 19, INK, True)
    f.text(48, 263, "150 mL", 18)
    f.line(48, 275, 272, 275, LINE, 1.2)
    f.text(48, 297, "DIN 0XXXXXXX", 16, MUTED)
    f.text(48, 318, "Lot XXXX", 16, MUTED)
    f.text(48, 339, "EXP YYYY-MM", 16, MUTED)
    for x, y, y2, c in ((192, 167, 130, RULE), (178, 223, 208, MAPLE), (118, 257, 285, RULE), (160, 334, 352, RULE)):
        f.circle(x, y, 2.6, c)
        f.path(f"M{x} {y} H310 L326 {y2} H346", "none", c, 1.4)
    f.text(356, 52, "Read the slash as “in”.", 17, MUTED)
    f.text(356, 75, "250 mg/5 mL is 250 mg in 5 mL.", 17, MUTED)
    f.text(356, 126, "Drug name", 18, LAKE, True)
    f.text(356, 149, "Match it to the order.", 17)
    f.text(356, 194, "The strength", 18, LAKE, True)
    r = f.tag(356, 219, "H = 250 mg")
    f.tag(r + 10, 219, "Q = 5 mL")
    f.text(356, 281, "The whole bottle", 18, LAKE, True)
    f.text(356, 304, "It is not Q.", 17, MAPLE, True)
    f.text(356, 348, "Expiry date", 18, LAKE, True)
    f.text(356, 371, "Do not give it after this date.", 17)
    return f


def ch04():
    assert 650 / 325 * 1 == 2
    f = Fig(720, 424)
    f.rect(24, 22, 310, 142, WHITE, RULE, 1.5, 6)
    f.path("M24 50 V28 a6 6 0 0 1 6 -6 H328 a6 6 0 0 1 6 6 V50 Z", LAKE)
    f.text(40, 42, "THE ORDER", 15, WHITE, True)
    f.text(40, 78, "acetaminophen", 18, INK, True)
    f.rect(34, 89, 106, 28, MARK, r=3)
    f.text(40, 109, "650 mg PO", 18, INK, True)
    f.text(40, 135, "every 6 hours", 17, MUTED)
    f.text(40, 155, "as needed for pain", 17, MUTED)
    f.rect(104, 188, 150, 26, LAKE, r=4)
    f.path("M120 214 H238 V222 C262 224 270 232 270 246 V340 a12 12 0 0 1 -12 12 H100 a12 12 0 0 1 -12 -12 V246 C88 232 96 224 120 222 Z", GLASS, LAKE, 2)
    f.rect(89, 244, 180, 92, WHITE)
    f.line(89, 244, 269, 244, LAKE, 1.5)
    f.line(89, 336, 269, 336, LAKE, 1.5)
    f.text(102, 268, "ACETAMINOPHEN", 17, LAKE, True)
    f.rect(96, 277, 138, 28, MARK, r=3)
    f.text(102, 297, "325 mg tablets", 18, INK, True)
    f.text(102, 325, "100 tablets", 16, MUTED)
    f.path("M140 103 H412", "none", MAPLE, 1.6)
    f.path("M234 291 H388 M388 270 V312 M388 270 H412 M388 312 H412", "none", MAPLE, 1.6)
    f.text(412, 74, "From the order", 17, MUTED)
    f.tag(412, 103, "D = 650 mg", size=18)
    f.text(412, 241, "From the label", 17, MUTED)
    f.tag(412, 270, "H = 325 mg", size=18)
    f.tag(412, 312, "Q = 1 tablet", size=18)
    f.line(24, 372, 696, 372, LINE, 1.2)
    f.text(24, 404, "D ÷ H × Q", 20, MUTED)
    f.text(150, 404, "650 ÷ 325 × 1 = 2", 20, LAKE, True)
    e = f.tag(412, 398, "Give 2 tablets", GREEN, 18)
    for x in (e + 34, e + 78):
        f.circle(x, 398, 17, WHITE, LAKE, 2)
        f.line(x - 11, 398, x + 11, 398, RULE, 1.5)
    return f


def ch05():
    assert 500 / 250 * 5 == 10
    f = Fig(720, 372)
    H, r0, r1, yb, xc = 290, 96, 132, 340, 196               # height, bottom and top radius, base line, centre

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
        f.line(xr - 62, y, xr - 2, y, MAPLE if hot else LAKE, 2.6 if hot else 1.8)
        f.text(xr - 72, y + (-6 if hot else 6), f"{ml} mL", 18 if hot else 16, MAPLE if hot else INK, hot, "end")
    f.arrow(24, yb - h10, xc - rad(h10) - 5, yb - h10, MAPLE, 2.4, 12)
    x = 390
    f.text(x, 50, "The order says", 17, MUTED)
    f.text(x, 75, "amoxicillin 500 mg", 19, INK, True)
    f.text(x, 112, "The label says", 17, MUTED)
    f.text(x, 137, "250 mg/5 mL", 19, INK, True)
    f.line(x, 160, 696, 160, LINE, 1.2)
    f.text(x, 193, "D ÷ H × Q", 18, MUTED)
    f.text(x, 222, "500 ÷ 250 × 5 = 10", 22, LAKE, True)
    f.tag(x, 258, "Give 10 mL", GREEN, 20)
    f.text(x, 314, "Put the cup on a flat surface.", 17)
    f.text(x, 338, "Read the line at eye level.", 17)
    return f


def ch06():
    assert 4 / 10 * 1 == .4 and 75 / 80 * 2 == 1.875
    f = Fig(720, 404)
    f.text(24, 32, "1 mL syringe", 18, LAKE, True)
    f.text(140, 32, "a line every 0.01 mL", 17, MUTED)
    x = syringe(f, 120, 610, 92, 1, .01, 10, 5, .4, [i / 10 for i in range(1, 11)], "mL")
    f.arrow(x, 146, x, 122, MAPLE, 2, 9)
    f.tag(x, 162, "0.4 mL", MAPLE, 18, "middle")
    f.text(x + 62, 155, "4 mg from 10 mg/mL", 17, MUTED)
    f.text(x + 62, 178, "4 ÷ 10 × 1 = 0.4", 18, LAKE, True)
    f.line(24, 204, 696, 204, LINE, 1.2)
    f.text(24, 234, "3 mL syringe", 18, LAKE, True)
    f.text(140, 234, "a line every 0.1 mL", 17, MUTED)
    x = syringe(f, 120, 570, 296, 3, .1, 5, 0, 1.9, [.5, 1, 1.5, 2, 2.5, 3], "mL", body=50)
    f.arrow(x, 354, x, 330, MAPLE, 2, 9)
    f.tag(x, 370, "1.9 mL", MAPLE, 18, "middle")
    f.text(24, 363, "75 mg from 80 mg/2 mL", 17, MUTED)
    f.text(24, 386, "75 ÷ 80 × 2 = 1.875", 18, LAKE, True)
    f.text(x + 52, 376, "1.875 rounds to 1.9", 17, MUTED)
    return f


def ch07():
    f = Fig(720, 424)
    for i, (x, t) in enumerate(((24, "Powder"), (272, "Add the diluent"), (512, "Mixed"))):
        f.num(x + 13, 32, i + 1)
        f.text(x + 35, 38, t, 18, LAKE, True)
    vial(f, 34, 138, powder=34, label=["1 g"])
    vial(f, 290, 138, fluid=40, powder=24)
    vial(f, 526, 138, fluid=112, label=["100", "mg/mL"])
    f.arrow(186, 232, 262, 232, RULE, 2.4, 12)
    f.arrow(440, 232, 504, 232, RULE, 2.4, 12)
    f.rect(350.5, 118, 3, 72, RULE)                                                          # a syringe above the middle vial
    f.rect(345, 108, 14, 12, LAKE)
    f.rect(337, 66, 30, 42, FLUID)
    f.rect(337, 58, 30, 9, INK)
    f.rect(337, 52, 30, 56, "none", LAKE, 2, 2)
    f.drop(352, 218, 5)
    f.text(34, 342, "The amount in the vial", 17)
    f.text(34, 366, "It is not H.", 17, MAPLE, True)
    f.text(272, 342, "9.6 mL of sterile water", 17)
    f.text(272, 366, "It is not Q.", 17, MAPLE, True)
    f.text(512, 342, "The final strength", 17)
    f.tag(512, 368, "H = 100 mg", size=17)
    f.tag(512, 403, "Q = 1 mL", size=17)
    return f


def ch08():
    assert 20 * 15 == 300 and round(154 / 2.2, 1) == 70
    f = Fig(720, 380)
    f.text(24, 38, "The chart", 17, MUTED)
    f.text(24, 63, "20 kg", 20, INK, True)
    f.circle(146, 122, 27, MID)                                                              # a person on a scale
    f.path("M100 250 V190 C100 168 116 158 146 158 C176 158 192 168 192 190 V250 Z", MID)
    f.rect(112, 244, 30, 46, LAKE, r=3)
    f.rect(150, 244, 30, 46, LAKE, r=3)
    f.rect(44, 290, 204, 46, STEEL, RULE, 1.5, 7)
    f.rect(96, 298, 100, 30, LAKE, r=4)
    f.text(146, 320, "20.0 kg", 19, WHITE, True, "middle")
    f.rect(60, 336, 24, 8, RULE, r=2)
    f.rect(208, 336, 24, 8, RULE, r=2)
    f.text(24, 368, "Kilograms only.", 17, MAPLE, True)
    x = 296
    f.text(x, 38, "The order", 17, MUTED)
    f.text(x, 63, "15 mg/kg", 20, INK, True)
    f.text(x + 100, 63, "15 mg for each kilogram", 17, MUTED)
    for i in range(20):
        bx, by = x + (i % 10) * 40, 84 + (i // 10) * 40
        f.rect(bx, by, 35, 35, LAKE, r=4)
        f.text(bx + 17.5, by + 23, "15", 17, WHITE, True, "middle")
    f.text(x, 188, "20 kg is 20 blocks of 15 mg.", 17, MUTED)
    f.text(x, 228, "kg × dose per kg", 18, MUTED)
    f.text(x, 262, "20 × 15 =", 28, LAKE, True)
    f.tag(x + 138, 252, "300 mg", GREEN, 20)
    f.line(x, 288, 696, 288, LINE, 1.2)
    f.text(x, 318, "Weight in pounds? Fix it first.", 17)
    f.text(x, 343, "154 lb ÷ 2.2 = 70 kg", 18, LAKE, True)
    return f


def ch09():
    f = Fig(720, 400)

    def scale(y, kg, lo, hi, top, order, ok):
        L, H = kg * lo, kg * hi
        assert (L <= order <= H) == ok

        def X(v):
            return 40 + 620 * v / top
        f.text(24, y, f"{kg} kg child", 18, LAKE, True)
        f.text(140, y, f"Reference: {lo} to {hi} mg/kg each dose", 17, MUTED)
        b = y + 46
        f.rect(X(0), b, X(L) - X(0), 30, STEEL)
        f.rect(X(L), b, X(H) - X(L), 30, "#BFDDC9")
        f.rect(X(H), b, X(top) - X(H), 30, "#F3D2CF")
        f.text(X(L) + 14, b + 21, "Safe", 16, "#1F4D33", True)
        f.rect(X(0), b, 620, 30, "none", LAKE, 1.5)
        for v, t in ((L, f"{kg} × {lo} = {L}"), (H, f"{kg} × {hi} = {H}")):
            f.text(X(v), b - 10, t, 17, GREEN, True, "middle")
        for i in range(5):
            v = top * i / 4
            f.line(X(v), b + 30, X(v), b + 38, LAKE, 1.5)
            f.text(X(v), b + 55, f"{v:g}" + (" mg" if i == 4 else ""), 16, GREEN if v in (L, H) else MUTED, v in (L, H), "middle")
        c = LAKE if ok else MAPLE
        f.line(X(order), b - 4, X(order), b + 72, c, 3)
        e = f.tag(X(order), b + 85, f"Order: {order} mg", c, 17, "middle")
        if ok:
            f.text(e + 14, b + 91, "Inside the range", 17, GREEN, True)
        else:
            f.text(X(order) - 78, b + 91, "Above the range. Do not give it.", 17, MAPLE, True, "end")
    scale(34, 20, 10, 15, 400, 250, True)
    f.line(24, 200, 696, 200, LINE, 1.2)
    scale(236, 12, 5, 10, 240, 200, False)
    return f


def ch10():
    assert 1000 / 8 == 125
    f = Fig(720, 400)
    px, py = bag(f, 66, 44, 138, 168, .74, 34)
    f.rect(80, 108, 110, 74, WHITE, LINE, 1, 3)
    for i, t in enumerate(("Normal", "saline", "1000 mL")):
        f.text(135, 130 + i * 21, t, 17, LAKE if i < 2 else INK, True, "middle")
    f.path(f"M{n(px)} {n(py)} V{n(py + 10)}", "none", TUBE, 5)
    f.rect(px - 12, py + 10, 24, 46, WHITE, LAKE, 1.8, 4)                                    # drip chamber
    f.rect(px - 11, py + 36, 22, 19, FLUID)
    f.drop(px, py + 26, 3.6)
    f.path(f"M{n(px)} {n(py + 59)} V334 a12 12 0 0 0 12 12 H252", "none", TUBE, 5)
    f.path("M472 346 H678", "none", TUBE, 5)
    f.arrow(672, 346, 696, 346, SOFT, 5, 17)
    f.text(690, 378, "To the patient", 17, MUTED, False, "end")
    f.rect(252, 70, 220, 306, STEEL, RULE, 1.5, 12)
    f.rect(268, 86, 188, 112, LAKE, r=5)
    f.text(280, 112, "RATE", 16, "#C9D6E6", True)
    f.text(444, 112, "mL/h", 16, "#C9D6E6", True, "end")
    f.text(444, 157, "125", 44, WHITE, True, "end")
    f.line(280, 168, 444, 168, "#4A6585", 1)
    f.text(280, 188, "VOLUME", 15, "#C9D6E6", True)
    f.text(444, 188, "1000 mL", 16, WHITE, True, "end")
    for i, k in enumerate("123456789.0"):
        x, y = 268 + (i % 3) * 38, 212 + (i // 3) * 37
        f.rect(x, y, 32, 31, WHITE, RULE, 1, 4)
        f.text(x + 16, y + 22, k, 17, INK, True, "middle")
    f.rect(390, 212, 66, 50, GREEN, r=5)
    f.text(423, 243, "RUN", 17, WHITE, True, "middle")
    f.rect(390, 269, 66, 50, MAPLE, r=5)
    f.text(423, 300, "STOP", 17, WHITE, True, "middle")
    x = 502
    f.text(x, 98, "The order", 17, MUTED)
    f.text(x, 123, "1000 mL", 20, INK, True)
    f.text(x, 147, "over 8 hours", 20, INK, True)
    f.line(x, 168, 696, 168, LINE, 1.2)
    f.text(x, 199, "mL ÷ hours = mL/h", 18, MUTED)
    f.text(x, 232, "1000 ÷ 8 = 125", 22, LAKE, True)
    f.tag(x, 270, "125 mL/h", GREEN, 20)
    return f


def ch11():
    f = Fig(720, 420)

    def chamber(x, tiny):
        f.rect(x - 9, 34, 18, 34, STEEL, RULE, 1.2)
        f.rect(x - 36, 66, 72, 14, LAKE, r=3)
        f.rect(x - 32, 80, 64, 146, WHITE)
        f.rect(x - 32, 170, 64, 56, FLUID)
        f.rect(x - 32, 80, 64, 146, "none", LAKE, 2)
        f.rect(x - 36, 226, 72, 12, LAKE, r=3)
        if tiny:
            f.rect(x - 1.5, 80, 3, 24, RULE)
            for y in (114, 130, 146, 162):
                f.drop(x, y, 2.6, sw=.9)
        else:
            f.rect(x - 7, 80, 14, 10, RULE)
            f.drop(x, 114, 7.5)
            f.drop(x, 151, 7.5)
        f.path(f"M{x} 241 V398", "none", TUBE, 6)
        f.path(f"M{x - 22} 276 H{x + 18} L{x + 26} 336 H{x - 22} Z", WHITE, LAKE, 2)         # roller clamp
        f.circle(x + 2, 303, 13, MAPLE)
        f.circle(x + 2, 303, 4, WHITE)
    chamber(84, False)
    chamber(636, True)
    f.text(140, 86, "Macrodrip", 20, LAKE, True)
    f.text(140, 113, "10, 15 or 20 drops/mL", 17)
    f.text(140, 137, "Big drops", 17, MUTED)
    f.text(580, 86, "Microdrip", 20, LAKE, True, "end")
    f.text(580, 113, "60 drops/mL", 17, INK, False, "end")
    f.text(580, 137, "Tiny drops", 17, MUTED, False, "end")
    f.text(124, 311, "Roller clamp", 17, MUTED)
    f.text(602, 311, "Roller clamp", 17, MUTED, False, "end")
    f.rect(352, 166, 16, 14, LAKE, r=2)                                                      # stopwatch
    f.circle(360, 222, 44, WHITE, LAKE, 4)
    for i in range(12):
        s, c = math.sin(i * math.pi / 6), math.cos(i * math.pi / 6)
        f.line(360 + 34 * s, 222 - 34 * c, 360 + 39 * s, 222 - 39 * c, LAKE, 1.6)
    f.line(360, 222, 360, 192, MAPLE, 2.6, "round")
    f.circle(360, 222, 3.5, MAPLE)
    f.text(360, 292, "Count the drops", 17, INK, False, "middle")
    f.text(360, 314, "for one minute.", 17, INK, False, "middle")
    f.text(360, 366, "mL × drop factor ÷ minutes = drops/min", 19, LAKE, True, "middle")
    f.text(360, 392, "The drop factor is on the tubing package.", 17, MUTED, False, "middle")
    return f


def ch12():
    f = Fig(720, 244)
    f.text(24, 32, "0.3 mL insulin syringe", 18, LAKE, True)
    f.text(226, 32, "a line every 1 unit", 17, MUTED)
    x = syringe(f, 130, 590, 98, 30, 1, 5, 0, 6, [5, 10, 15, 20, 25, 30], "units", rod="#F0B27A", body=46)
    f.arrow(x, 154, x, 130, MAPLE, 2, 9)
    f.tag(x, 170, "6 units", MAPLE, 18, "middle")
    f.text(x + 64, 164, "The order says 6 units.", 17, MUTED)
    f.text(x + 64, 188, "Draw up to the 6 line. No math.", 18, LAKE, True)
    f.text(24, 226, "Never use a mL syringe for insulin.", 17, MAPLE, True)
    return f


def ch13():
    assert 1200 / 25000 * 500 == 24 and 24 / 500 * 25000 == 1200
    f = Fig(720, 420)
    px, py = bag(f, 62, 44, 214, 220, .8, 34)
    f.rect(84, 112, 170, 124, WHITE, LINE, 1, 3)
    f.text(169, 138, "HEPARIN", 19, LAKE, True, "middle")
    f.rect(100, 148, 138, 28, MARK, r=3)
    f.text(169, 168, "25 000 units", 18, INK, True, "middle")
    f.text(169, 194, "in", 16, MUTED, False, "middle")
    f.rect(126, 201, 86, 28, MARK, r=3)
    f.text(169, 221, "500 mL", 18, INK, True, "middle")
    f.path(f"M{n(px)} {n(py + 3)} V306", "none", TUBE, 5)
    f.rect(74, 308, 190, 88, STEEL, RULE, 1.5, 10)
    f.rect(88, 322, 118, 60, LAKE, r=5)
    f.text(98, 364, "24", 34, WHITE, True)
    f.text(144, 364, "mL/h", 17, "#C9D6E6", True)
    f.rect(218, 322, 34, 26, GREEN, r=4)
    f.rect(218, 356, 34, 26, MAPLE, r=4)
    f.path("M238 162 H318 M212 215 H318", "none", MAPLE, 1.6)
    x = 318
    f.text(x, 44, "The order", 17, MUTED)
    f.text(x, 69, "heparin 1200 units/h", 19, INK, True)
    e = f.tag(x, 102, "D = 1200 units", size=18)
    f.text(e + 12, 108, "each hour", 17, MUTED)
    f.tag(x, 162, "H = 25 000 units", size=18)
    e = f.tag(x, 215, "Q = 500 mL", size=18)
    f.text(e + 12, 221, "the whole bag", 17, MUTED)
    f.line(x, 246, 696, 246, LINE, 1.2)
    f.text(x, 276, "D ÷ H × Q = mL/h", 18, MUTED)
    f.text(x, 306, "1200 ÷ 25000 × 500 = 24", 22, LAKE, True)
    f.tag(x, 344, "24 mL/h", GREEN, 20)
    f.text(x + 132, 337, "Check it backwards", 17, MUTED)
    f.text(x + 132, 361, "24 ÷ 500 × 25000 = 1200", 18, LAKE, True)
    return f


def ch14():
    into = [("Breakfast drinks", 550, "#F3CFA6"), ("Other drinks", 400, "#E3AE74"), ("IV fluid", 800, FLUID), ("IV antibiotic", 100, SOFT)]
    out = [("Urine", 450, "#F6DE8D"), ("Urine", 500, "#EBC653"), ("Urine", 350, "#F6DE8D"), ("Emesis", 150, "#B9D6BE"), ("Drain", 80, "#E9B4AF")]
    I, O = sum(v for _, v, _ in into), sum(v for _, v, _ in out)
    assert (I, O, I - O) == (1850, 1530, 320)
    f = Fig(720, 440)

    def Y(v):
        return 372 - 310 * v / 2000

    def cylinder(x, title, parts, total):
        f.text(x, 34, title, 19, LAKE, True)
        f.rect(x, Y(2000), 96, 310, WHITE)
        at = 0
        for name, v, c in parts:
            f.rect(x, Y(at + v), 96, Y(at) - Y(at + v), c)
            f.line(x, Y(at + v), x + 96, Y(at + v), WHITE, 1.5)
            mid = Y(at + v / 2)
            mid -= 3 if name == "Drain" else 0
            f.line(x + 96, mid, x + 112, mid, RULE, 1.4)
            f.text(x + 118, mid + 6, name, 17)
            f.text(x + 118 + width(name + " ", 17), mid + 6, str(v), 17, INK, True)
            at += v
        for v in range(0, 2001, 100):
            f.line(x, Y(v), x + (20 if v % 500 == 0 else 10), Y(v), LAKE, 1.6 if v % 500 == 0 else 1)
        f.path(f"M{x} {n(Y(2000) - 6)} V372 H{x + 96} V{n(Y(2000) - 6)}", "none", LAKE, 2.2)
        f.rect(x - 14, 372, 124, 9, LAKE, r=3)
        f.text(x - 14, 416, "Total", 17, MUTED)
        f.tag(x + 34, 410, f"{total} mL", LAKE, 18)
    cylinder(38, "Intake", into, I)
    cylinder(332, "Output", out, O)
    x = 574
    f.line(x - 16, 62, x - 16, 372, LINE, 1.2)
    f.text(x, 152, "Intake − output", 17, MUTED)
    f.text(x, 182, "1850 − 1530", 20, LAKE, True)
    f.tag(x, 220, "+320 mL", GREEN, 20)
    f.text(x, 268, "More went in", 17)
    f.text(x, 290, "than came out.", 17)
    return f


def ch15():
    f = Fig(720, 262)
    parts = [("Part 1", 1, 12, "Chapters 1 to 7", LAKE), ("Part 2", 13, 22, "Chapters 8 to 11", MID), ("Part 3", 23, 30, "Chapters 12 to 14", "#2F6F7E")]
    x, w = 24, 672 / 30
    for t, a, b, ch, c in parts:
        k = b - a + 1
        f.text(x, 36, t, 20, LAKE, True)
        f.text(x, 60, f"Questions {a} to {b}", 17)
        for i in range(k):
            f.rect(x + i * w, 76, w - 3, 54, c, r=3)
            f.text(x + i * w + (w - 3) / 2, 108, str(a + i), 13, WHITE, True, "middle")
        f.text(x, 156, ch, 17, MUTED)
        x += k * w
    f.line(24, 180, 696, 180, LINE, 1.2)
    f.text(24, 226, "30 questions. No new math.", 18)
    for i, t in enumerate(("Find", "Plug", "Check")):
        bx = 372 + i * 112
        f.num(bx + 13, 220, i + 1)
        f.text(bx + 35, 226, t, 18, LAKE, True)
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
        f'<!doctype html><meta charset="utf-8"><title>Figures</title><style>{css}body{{margin:12px;display:grid;grid-template-columns:repeat(2,720px);gap:12px;background:#ccc}}svg{{background:#fff}}</style>'
        + "".join(draw(k, k) for k in FIGS))
