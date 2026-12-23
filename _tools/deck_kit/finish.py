r"""Put finished presentations on the site: accessibility pass, copy, and the slide count and size on the homepage.
From the site folder (PowerShell):   python _tools\deck_kit\finish.py <folder with the built decks> 1 2 3"""
import contextlib, glob, io, os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); site = os.path.abspath(os.path.join(here, '..', '..')); sys.path.insert(0, os.path.dirname(here))
from accessible_decks import fix_deck
from pptx import Presentation
src, nums = sys.argv[1], [int(x) for x in sys.argv[2:]]
page = os.path.join(site, 'index.html'); html = open(page, encoding='utf-8', newline='').read()
for n in nums:
    new = glob.glob(os.path.join(src, '**', f'Ch{n:02d}_*_Lecture_Presentation.pptx'), recursive=True); old = glob.glob(os.path.join(site, 'Medical-Surgical_Nursing', f'Ch{n:02d}_*_Lecture_Presentation.pptx'))
    assert len(new) == 1 and len(old) == 1 and os.path.basename(new[0]) == os.path.basename(old[0]), (new, old)
    with contextlib.redirect_stdout(io.StringIO()): done = fix_deck(new[0])      # it looks for the titles of the older decks; these have real titles already
    slides = len(Presentation(new[0]).slides); open(old[0], 'wb').write(open(new[0], 'rb').read())
    size = f'{os.path.getsize(old[0]) / 1048576:.1f} MB'; name = re.escape(os.path.basename(old[0]))
    html, k = re.subn(rf'("pptx": "{name}", "slides": )\d+(, "pptxSize": ")[^"]*', rf'\g<1>{slides}\g<2>{size}', html); assert k == 1, f'homepage entry for chapter {n}: {k}'
    print(f'chapter {n}: {slides} slides, {size}, {done}')
open(page, 'w', encoding='utf-8', newline='').write(html)
