"""Finds better places and sizes for figures that leave a gap at the foot of a page, and writes figure_places.json.

Run it after adding or moving figures, then build the PDF. Give chapter numbers to tune only those:
    python _tools\\skills_pdf\\tune_figures.py 4 9
It works on six chapters at a time and takes several minutes for the whole book.
"""
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor

HEAD = '<!DOCTYPE html><html lang="en-CA"><head><meta charset="utf-8"></head><body>%s</body></html>'
TRIES = [{'scale': .85}, {'scale': .7}, {'scale': .58}, {'step': 1}, {'step': 2}, {'step': -1}, {'step': -2}, {'scale': .7, 'step': 1}, {'scale': .7, 'step': -1}]


def layout(b, data, css, fonts):
    """A score for the blank space at the foot of the pages, and the figure to blame for each large one."""
    import pymupdf
    from weasyprint import HTML
    b.figure_wrap.used.clear()
    b.figure_wrap.keep.clear()
    html = b.Chapter(data).build()
    end = html.find('\n<section class="', html.rfind('<figure'))               # nothing after the last figure can change
    html = HEAD % (html[:end] + '</section>' if end > 0 else html)
    pdf = pymupdf.open(stream=HTML(string=html, base_url=b.ROOT).write_pdf(stylesheets=[css], font_config=fonts, dpi=30))
    out, total = [], 0
    for i in range(1, len(pdf) - 1):
        low = [t[3] for t in pdf[i].get_text('blocks') if 50 < t[3] < 740] + [m['bbox'][3] for m in pdf[i].get_image_info()]
        low += [d['rect'].y1 for d in pdf[i].get_drawings() if 50 < d['rect'].y1 < 740]
        gap = 736 - max(low or [61])
        blocks = sorted((t for t in pdf[i + 1].get_text('blocks') if t[1] > 50), key=lambda t: t[1])
        if gap < 45 or blocks and re.match(r'Key Terms|Case|Practice Questions|References', blocks[0][4]):
            continue
        total += gap
        caps = [m for m in (re.match(r'\s*Figure\s+(\d+\.\d+) ', t[4]) for t in blocks) if m]
        if gap > 110 and caps:
            out.append((gap, i, caps[0].group(1)))
    return total + 25 * len(pdf), out


def tune(n):
    import build_skills_pdf as b
    from weasyprint import CSS
    from weasyprint.text.fonts import FontConfiguration
    data = next(d for d in b.load_chapters() if int(d['meta']['chapter']) == n)
    fonts = FontConfiguration()
    css = CSS(string='\n'.join([b.book.font_css(), b.mono_css(), b.book.CSS, b.CSS]), base_url=b.ROOT, font_config=fonts)
    b.figure_wrap.keep_whole()
    moves = b.CHANGES
    for k in [k for k in moves if k.startswith('%d.' % n)]:
        del moves[k]
    best, gaps = layout(b, data, css, fonts)
    start, seen = best, set()
    while True:
        todo = [g for g in gaps if g[2] not in seen]
        if not todo:
            break
        was, _, fig = todo[0]
        seen.add(fig)
        found = None
        for change in TRIES:
            moves[fig] = change
            score, new = layout(b, data, css, fonts)
            if score < best - 40:
                best, gaps, found = score, new, change
                if fig not in [g[2] for g in new] and 'step' not in change:
                    break                                                     # a little smaller was enough: leave it where it is
        if found is None:
            del moves[fig]
        else:
            moves[fig] = found
    print('chapter %d: blank space score %d before, %d after' % (n, start, best), flush=True)
    return n, {k: v for k, v in moves.items() if k.startswith('%d.' % n)}


def main():
    import build_skills_pdf as b
    only = [int(a) for a in sys.argv[1:] if a.isdigit()] or list(range(1, 21))
    with ProcessPoolExecutor(6) as pool:
        for n, mine in pool.map(tune, only):
            for k in [k for k in b.CHANGES if k.startswith('%d.' % n)]:
                del b.CHANGES[k]
            b.CHANGES.update(mine)
            order = sorted(b.CHANGES, key=lambda k: [int(x) for x in k.split('.')])
            open(b.PLACES, 'w', encoding='utf-8', newline='\n').write(
                '{\n' + ',\n'.join(' "%s": %s' % (k, json.dumps(b.CHANGES[k])) for k in order) + '\n}\n')


if __name__ == '__main__':
    main()
