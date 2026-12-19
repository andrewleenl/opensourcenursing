"""The cover and the unit pages of the med-surg PDF, drawn as vector pictures (SVG).

They use the same drawing kit and layout as the Survival Math cover, so the two books look like a series.
The picture is a normal ECG strip drawn to scale: 25 mm/s, 10 mm/mV, 75 beats a minute, one large square = 5 mm = 0.20 s.
"""
import base64
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'Survival_Math', '_source'))
from figures import Fig, LAKE, WHITE  # noqa: E402

PALE, RED = '#C9D6E6', '#F0766C'
RR = 0.8                                        # seconds from beat to beat: 75 a minute
# centre (s from the R wave), height (mV), width (s) of each wave
WAVES = [(-0.165, 0.15, 0.024), (-0.026, -0.10, 0.007), (0, 1.15, 0.010), (0.027, -0.24, 0.008), (0.25, 0.30, 0.045)]


def mv(t):
    return sum(a * math.exp(-((t - c) / w) ** 2 / 2) for c, a, w in WAVES)


def strip(f, y, rows, x0, mm, base, red, labels=True):
    """Grid paper from x0 to past the right edge, `rows` mm tall, with the trace on it. Beat number `red` is drawn in red."""
    right, h = 612, rows * mm
    cols = int((right - x0) / mm) + 2
    f.rect(x0, y, right - x0 + 20, h, '#1A3355')
    for i in range(cols + 1):
        f.line(x0 + i * mm, y, x0 + i * mm, y + h, '#3A5A82' if i % 5 == 0 else '#274566', 1 if i % 5 == 0 else .45)
    for j in range(rows + 1):
        f.line(x0, y + j * mm, right + 10, y + j * mm, '#3A5A82' if j % 5 == 0 else '#274566', 1 if j % 5 == 0 else .45)
    X = lambda t: x0 + 25 * mm * t
    Y = lambda v: y + base * mm - 10 * mm * v
    first, total = 0.40, (right + 14 - x0) / (25 * mm)
    ts, t = [], 0.0
    while t < total:
        ts.append(t)
        near = min(abs((t - first) - k * RR) for k in range(8))
        t += .0025 if near < .06 else .010
    val = lambda t: sum(mv(t - first - k * RR) for k in range(8))
    pts = [(t, X(t), Y(val(t))) for t in ts]
    a, b = first + red * RR - .26, first + red * RR + .42
    path = lambda p: 'M' + ' '.join('%.1f %.1f' % (q[1], q[2]) for q in p)
    f.path(path([p for p in pts if p[0] <= a + .01]), 'none', WHITE, 2.2)
    f.path(path([p for p in pts if p[0] >= b - .01]), 'none', WHITE, 2.2)
    f.path(path([p for p in pts if a <= p[0] <= b]), 'none', RED, 3)
    if labels:
        r = first + red * RR
        f.text(X(r - .165), Y(.15) - 12, 'P', 17, WHITE, True, 'middle')
        f.text(X(r), Y(1.15) - 11, 'QRS', 17, WHITE, True, 'middle')
        f.text(X(r + .25), Y(.30) - 12, 'T', 17, WHITE, True, 'middle')
        f.text(x0 + 8, y + h - 9, '25 mm/s   10 mm/mV', 10.5, PALE)


def cover(book, sub, blurb, author, cred, edition):
    f = Fig(612, 792)
    f.rect(0, 0, 612, 792, LAKE)
    f.text(60, 76, 'Open Source Nursing', 14, PALE, True)
    f.text(552, 76, 'opensourcenursing.ca', 14, PALE, False, 'end')
    f.line(60, 92, 552, 92, '#4A6585', 1)
    a, b = book.rsplit(' ', 1)
    f.text(57, 172, a, 61, WHITE, True)
    f.text(57, 238, b, 61, WHITE, True)
    f.text(60, 280, sub, 25, '#DCE5F0')
    f.rect(60, 306, 84, 5, '#D0342B')
    for i, line in enumerate(blurb):
        f.text(60, 345 + 23 * i, line, 16, '#DCE5F0')
    strip(f, 428, 30, 60, 7, 22, 2)
    f.line(60, 676, 552, 676, '#4A6585', 1)
    f.text(60, 706, author, 21, WHITE, True)
    f.text(60, 727, cred, 13, PALE)
    f.text(552, 706, edition, 13, PALE, False, 'end')
    f.text(552, 727, 'CC BY-NC-SA 4.0', 13, PALE, False, 'end')
    label = 'Cover of %s: %s. The picture is a normal heart rhythm on ECG paper.' % (book, sub)
    # the PDF takes the picture's description from <title>
    return f.svg(label).replace('>', '><title>%s</title>' % label, 1)


def unit_band():
    f = Fig(612, 140)
    strip(f, 0, 20, 60, 7, 15, 2, labels=False)
    # used as a background, so screen readers skip it
    return 'data:image/svg+xml;base64,' + base64.b64encode(f.svg('').encode()).decode()
