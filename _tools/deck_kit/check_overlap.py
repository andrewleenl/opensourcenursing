"""Finds shapes that lie partly over each other in a presentation (check_deck.ps1 does not see this).
python _tools\\deck_kit\\check_overlap.py deck.pptx [deck.pptx ...]"""
import sys, glob
from pptx import Presentation
bad = 0
for f in [g for a in sys.argv[1:] for g in glob.glob(a)]:
    for n, s in enumerate(Presentation(f).slides, 1):
        B = [(x.left / 914400, x.top / 914400, (x.left + x.width) / 914400, (x.top + x.height) / 914400, x.name) for x in s.shapes if x.width and x.height and not x.is_placeholder]
        for i, a in enumerate(B):
            for b in B[i + 1:]:
                w, h = min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
                if w < .06 or h < .06: continue
                inside = lambda p, q: p[0] >= q[0] - .05 and p[1] >= q[1] - .05 and p[2] <= q[2] + .15 and p[3] <= q[3] + .05
                if not inside(a, b) and not inside(b, a): bad += 1; print(f'{f[-60:]} slide {n}: "{a[4]}" and "{b[4]}" overlap by {w:.2f} x {h:.2f} in')
print(bad, 'overlaps'); sys.exit(bool(bad))
