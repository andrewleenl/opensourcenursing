r"""Put finished presentations of Survival Math on the site: accessibility pass, copy, and the list that the book's build reads
(Survival_Math/_source/decks.json: slides and size of each presentation).
From the site folder (PowerShell):   python _tools\deck_kit\math_finish.py <folder with the built decks> [1 2 A]     no names: all of them
Then rebuild the book's pages (Survival_Math/README.txt), so that the pages show the new numbers."""
import contextlib, glob, io, json, os, sys
here = os.path.dirname(os.path.abspath(__file__)); book = os.path.abspath(os.path.join(here, '..', '..', 'Survival_Math')); sys.path.insert(0, os.path.dirname(here))
from accessible_decks import fix_deck
from pptx import Presentation
LIST = os.path.join(book, '_source', 'decks.json'); END = '_Lecture_Presentation.pptx'
src = sys.argv[1]; want = [a.zfill(2) if a.isdigit() else a.upper() for a in sys.argv[2:]] or [f'{n:02d}' for n in range(1, 16)] + ['A', 'B']
decks = json.load(open(LIST, encoding='utf-8')) if os.path.exists(LIST) else {}
for a in want:
    new = glob.glob(os.path.join(src, f'SM{a}_*{END}')); page = glob.glob(os.path.join(book, f'SM{a}_*.html'))
    assert len(new) == 1 and len(page) == 1 and os.path.basename(new[0])[:-len(END)] == os.path.basename(page[0])[:-5], (a, new, page)
    with contextlib.redirect_stdout(io.StringIO()): done = fix_deck(new[0])
    name = os.path.basename(new[0]); to = os.path.join(book, name); open(to, 'wb').write(open(new[0], 'rb').read())
    b = os.path.getsize(to); decks[name[:-len(END)]] = {'file': name, 'slides': len(Presentation(to).slides), 'size': f'{b / 1048576:.1f} MB' if b >= 1048576 else f'{round(b / 1024)} KB'}
    print(name, decks[name[:-len(END)]]['slides'], 'slides,', decks[name[:-len(END)]]['size'], done)
json.dump(dict(sorted(decks.items())), open(LIST, 'w', encoding='utf-8', newline='\n'), indent=1)
