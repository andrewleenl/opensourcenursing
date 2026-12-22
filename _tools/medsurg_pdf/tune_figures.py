"""Finds better places for figures that leave a gap at the foot of a page, and writes them to figure_places.json.

Run it after adding or moving figures, then build the PDF. Give chapter numbers to tune only those:
    python _tools\\medsurg_pdf\\tune_figures.py 4 9
It lays a chapter out again for every place it tries: less than a minute for each chapter. Needs pymupdf as well.
With --part NAME it writes to figure_places.NAME.json instead, so that several can run at once; --join puts those together.
"""
import glob
import json
import os
import re
import sys

import build_medsurg_pdf as book
import figure_wrap
import page_layout

HEAD = '<!DOCTYPE html><html lang="en-CA"><head><meta charset="utf-8"></head><body>%s</body></html>'


def layout(data):
    """Blank space at the foot of each page that the next page's text could have filled, and the figure to blame."""
    import pymupdf
    from weasyprint import HTML
    figure_wrap.used.clear()
    figure_wrap.keep.clear()
    html = book.Chapter(data).build()
    end = html.find('\n<section class="', html.rfind('<figure'))           # nothing after the last figure can change
    html = HEAD % (html[:end] + '</section>' if end > 0 else html)
    pdf = pymupdf.open(stream=HTML(string=html, base_url=book.ROOT).write_pdf(
        stylesheets=[layout.css], font_config=layout.fonts, dpi=30))
    out, total = [], 0
    for i in range(1, len(pdf) - 1):
        low = [b[3] for b in pdf[i].get_text('blocks') if 50 < b[3] < 740] + [m['bbox'][3] for m in pdf[i].get_image_info()]
        gap = 736 - max(low or [61])
        blocks = [b for b in pdf[i + 1].get_text('blocks') if b[1] > 50]
        if gap < 45:
            continue
        total += gap
        top = [m for m in pdf[i + 1].get_image_info() if m['bbox'][1] < 90]
        if top:
            # its caption is under the picture or beside it
            cap = [b[4] for b in blocks if -8 <= b[1] - top[0]['bbox'][1] and b[1] - top[0]['bbox'][3] < 18 and re.match(r'\s*Figure\s+\d+\.\d+', b[4])]
            m = re.match(r'\s*Figure\s+(\d+\.\d+)', cap[0]) if cap else None
            if m:
                out.append((gap, i, m.group(1)))
    return total + 25 * len(pdf), out


def tune(data):
    n, moves = int(data['meta']['chapter']), figure_wrap.MOVES
    for k in [k for k in moves if k.startswith('%d.' % n)]:
        del moves[k]
    best, gaps = layout(data)
    start, seen = best, set()
    while True:
        todo = [g for g in gaps if g[2] not in seen]
        if not todo:
            break
        fig = todo[0][2]
        seen.add(fig)
        found = None
        for step in (1, 2, 3, -1, -2, -3):
            moves[fig] = step
            score, new = layout(data)
            if score < best - 25:
                best, gaps, found = score, new, step
        if found is None:
            del moves[fig]
        else:
            moves[fig] = found
    print('chapter %d: blank space score %d before, %d after; %s' % (n, start, best, {k: v for k, v in moves.items() if k.startswith('%d.' % n)}), flush=True)


def save(path, moves):
    order = sorted(moves, key=lambda k: [int(x) for x in k.split('.')])
    open(path, 'w', encoding='utf-8', newline='\n').write(json.dumps({k: moves[k] for k in order}, indent=1) + '\n')


def main():
    args = sys.argv[1:]
    if '--join' in args:
        moves = dict(figure_wrap.MOVES)
        for p in glob.glob(figure_wrap.PLACES.replace('.json', '.*.json')):
            part = json.load(open(p, encoding='utf-8'))
            for c in part['chapters']:
                for k in [k for k in moves if k.startswith('%d.' % c)]:
                    del moves[k]
            moves.update(part['moves'])
            os.remove(p)
        save(figure_wrap.PLACES, moves)
        return
    part = args[args.index('--part') + 1] if '--part' in args else None
    only = [int(a) for a in args if a.isdigit()]
    from weasyprint import CSS
    from weasyprint.text.fonts import FontConfiguration
    layout.fonts = FontConfiguration()
    layout.css = CSS(string=book.font_css() + '\n' + book.CSS + page_layout.CSS, base_url=book.ROOT, font_config=layout.fonts)
    figure_wrap.keep_whole()
    done = []
    for data in book.load_chapters():
        n = int(data['meta']['chapter'])
        if only and n not in only:
            continue
        tune(data)
        done.append(n)
        if part:
            mine = {k: v for k, v in figure_wrap.MOVES.items() if int(k.split('.')[0]) in done}
            json.dump({'chapters': done, 'moves': mine}, open(figure_wrap.PLACES.replace('.json', '.%s.json' % part), 'w'))
        else:
            save(figure_wrap.PLACES, figure_wrap.MOVES)


if __name__ == '__main__':
    main()
