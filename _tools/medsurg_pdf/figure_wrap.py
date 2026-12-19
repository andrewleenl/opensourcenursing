"""Lets the text of the med-surg PDF flow around its figures, the way a printed textbook does.

A figure goes on the right with text beside it, unless its labels would be too small to read there (wide_figures.json lists
those pictures; very wide ones such as ECG strips are found by their shape). If too little text follows a figure, it moves up
beside the paragraphs that lead to it. If there is still too little, it stays in the middle of the page as before.

figure_places.json, written by tune_figures.py, moves some figures a paragraph or two so that pages are not left half empty.
"""
import json
import math
import os
import re

WIDE = set(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wide_figures.json'), encoding='utf-8')))
PLACES = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figure_places.json')
MOVES = json.load(open(PLACES, encoding='utf-8')) if os.path.exists(PLACES) else {}
PAGE, GAP = 486, 16                     # width of the text and the space beside a figure, in points
FLOWS = {'p', 'ul', 'ol', 'h4', 'h5', 'h6'}
NEVER = {'formula', 'sbar', 'content-note', 'sbar-title'}


def size(w, h):
    """Width and height of a picture that has text beside it."""
    shape = w / h
    if shape > 1.15:
        wide = 232
    else:
        wide = min(242, 285 * shape)
    return wide, wide / shape


def lines(text, width, type_size):
    return math.ceil(len(text) * type_size * .5 / width)


def tall(el, width):
    """About how tall an element is when it is this wide."""
    if el.name in ('ul', 'ol'):
        return sum(lines(li.get_text(' ', strip=True), width - 24, 10) * 14.6 + 4 for li in el.find_all('li')) + 6
    if el.name[0] == 'h':
        return lines(el.get_text(), width, 12) * 15 + 18
    return lines(el.get_text(' ', strip=True), width, 10) * 14.6 + 6.5


def flows(el, headings=False):
    if el is None or id(el) in used:
        return False
    return (el.name in FLOWS or (headings and el.name == 'h3')) and not set(el.get('class') or []) & NEVER


used = set()


def tags(it):
    return (e for e in it if getattr(e, 'name', None))


def number(fig):
    m = re.match(r'\s*Figure\s+(\d+\.\d+)', fig.find('figcaption').get_text(' ') if fig.find('figcaption') else '')
    return m.group(1) if m else ''


def shift(fig, steps, need):
    """Move a figure past some paragraphs: later if steps is above 0, earlier if below. Needs `need` points of text after it.

    It never passes a heading, a table, a box or another figure, so it stays with its topic and in order."""
    for _ in range(abs(steps)):
        e = next(tags(fig.next_siblings if steps > 0 else fig.previous_siblings), None)
        if e is None or e.name not in ('p', 'ul', 'ol') or set(e.get('class') or []) & NEVER or (steps < 0 and id(e) in used):
            break
        (e.insert_after if steps > 0 else e.insert_before)(fig.extract())
        total = 0
        for n in tags(fig.next_siblings):
            if n.name not in FLOWS and n.name != 'h3':
                break
            total += tall(n, PAGE - 240 - GAP)
        if total < need:
            (e.insert_before if steps > 0 else e.insert_after)(fig.extract())       # no good: put it back
            break


def place(fig, pixels, wanted):
    result, need = settle(fig, pixels, wanted)
    if number(fig) in MOVES:
        shift(fig, MOVES[number(fig)], need)
    return result


def settle(fig, pixels, wanted):
    """Float one figure if it can be done well. Returns what happened."""
    w, h = pixels
    if not wanted or w / h > 1.9:
        return 'wide', 0
    wide, high = size(w, h)
    frame = max(wide, 170)
    cap = fig.find('figcaption')
    credit = cap.find(class_='credit') if cap else None
    if cap:
        small = credit.get_text(' ', strip=True) if credit else ''
        high += lines(cap.get_text(' ', strip=True)[len(small):], frame, 9) * 12.4 + lines(small, frame, 7.4) * 10.3 + 7
    high += 14
    beside = PAGE - frame - GAP

    def run(it, headings):
        out, total = [], 0
        for e in tags(it):
            if not flows(e, headings) or total >= high:
                break
            out.append(e)
            total += tall(e, beside)
        while out and out[-1].name[0] == 'h':         # a heading needs its text with it
            total -= tall(out.pop(), beside)
        return out, total

    best = None
    for headings in (False, True):
        after, below = run(fig.next_siblings, headings)
        before, above = [], 0
        for e in tags(fig.previous_siblings):
            if below + above >= high * .95 or not flows(e) or e.name[0] == 'h':
                break
            before.append(e)
            above += tall(e, beside)
        if below >= high * .9:
            before, above = [], 0
        fit = (below + above) / high
        if best is None or fit > best[0] + .15:
            best = (fit, before, after)
        if fit >= .9:
            break
    fit, before, after = best
    if fit < .68:
        return 'short', 0
    if before:
        before[-1].insert_before(fig.extract())
    used.update(id(e) for e in before + after)
    keep.extend(before + after)                       # so that an id is never given to another element
    fig['class'] = ['fig', 'wrap']
    fig['style'] = 'width:%.0fpt' % frame
    img = fig.find('img')
    img['style'] = 'width:%.0fpt' % wide
    return 'moved' if before else 'wrapped', high * .68



def lower_headings(soup):
    """A heading whose table or box has to start below a figure goes below the figure with it."""
    for h in reversed(soup.find_all(re.compile(r'^h[3-6]$'))):
        after = next(tags(h.next_siblings), None)
        if after is None or after.name == 'p' and 'wrap' not in (after.get('class') or []):
            continue
        kind = set(after.get('class') or [])
        if (after.name[0] == 'h' and 'below' in kind) or (after.name not in FLOWS and after.name != 'h3' and 'wrap' not in kind):
            h['class'] = (h.get('class') or []) + ['below']


def keep_whole():
    """WeasyPrint splits a floated figure over two pages even when it is told not to. This makes it listen."""
    from weasyprint.layout import block
    layout = block.float_layout

    def whole(context, box, containing_block, absolute_boxes, fixed_boxes, bottom_space, skip_stack):
        if box.style['break_inside'] == 'avoid':
            bottom_space = -math.inf
        return layout(context, box, containing_block, absolute_boxes, fixed_boxes, bottom_space, skip_stack)
    block.float_layout = whole


keep = []
