"""Page layout shared by the med-surg and clinical skills PDFs (added December 21, 2026).

  band()       the chapter number and title stand on a navy band at the top of the opening page
  questions()  questions that follow each other are set in pairs, side by side; a matrix, a bow-tie or a chart keeps the full width
  references() reference lists and figure credits are set in two columns
  figures()    a figure that has no text to stand beside it goes beside a box of about its own height,
               or has its caption beside it, so that no picture sits alone in the middle of the page
No wording is changed. The styles are in CSS below; each builder adds them after its own.
"""
import re

from bs4 import BeautifulSoup
from PIL import Image

import figure_wrap

PAGE, GAP = figure_wrap.PAGE, 16


def band(html):
    return re.sub(r'<div class="opener">((?:<p class="opnum">.*?</p>)?\s*<h1\b.*?</h1>)', r'<div class="opener"><div class="band">\1</div>', html, flags=re.S)


def classes(el):
    return set(el.get('class') or [])


def elements(it):
    return [e for e in it if getattr(e, 'name', None)]


def runs(parent, wanted):
    """Groups of children that follow each other and are all wanted."""
    run, out = [], []
    for e in elements(parent.children):
        if wanted(e):
            run.append(e)
        elif run:
            out.append(run)
            run = []
    return out + ([run] if run else [])


def wrap(soup, group, name):
    div = soup.new_tag('div')
    div['class'] = [name]
    group[0].insert_before(div)
    for e in group:
        div.append(e.extract())
    return div


def narrow(card):
    return 'qcard' in classes(card) and not card.find(['table', 'img']) and not card.find(class_='bow')


def questions(html):
    if 'class="qcard"' not in html:
        return html
    soup = BeautifulSoup(html, 'html.parser')
    for parent in {id(c.parent): c.parent for c in soup.find_all(class_='qcard')}.values():
        for run in runs(parent, narrow):
            # pairs, not CSS columns: WeasyPrint is many times slower at balancing columns of cards that must stay whole
            for i in range(0, len(run) - 1, 2):
                wrap(soup, run[i:i + 2], 'qs')
    return str(soup)


def references(html):
    soup = BeautifulSoup(html, 'html.parser')
    for parent in {id(p.parent): p.parent for p in soup.find_all('p')}.values():
        for run in runs(parent, lambda e: e.name == 'p'):
            if len(run) > 5:
                wrap(soup, run, 'cols2')
    for ul in soup.find_all('ul'):
        if len(ul.find_all('li')) > 5:
            ul['class'] = (ul.get('class') or []) + ['cols2']
    return str(soup)


def box_height(el, width):
    """About how tall a callout is when it is this wide."""
    inner, high = width - 30, 24
    for e in elements(el.children):
        if e.name in ('ul', 'ol'):
            high += sum(figure_wrap.lines(li.get_text(' ', strip=True), inner - 17, 9.6) * 14 + 2.5 for li in e.find_all('li')) + 7
        elif e.name in ('table', 'div', 'figure', 'dl'):
            return 9999
        else:
            high += figure_wrap.lines(e.get_text(' ', strip=True), inner, 9.6) * 14 + 6
    return high


def caption_height(fig, width):
    cap = fig.find('figcaption')
    if cap is None:
        return 0
    credit = cap.find(class_='credit')
    small = credit.get_text(' ', strip=True) if credit else ''
    return figure_wrap.lines(cap.get_text(' ', strip=True)[len(small):], width, 9) * 12.4 + figure_wrap.lines(small, width, 7.4) * 10.3 + 7


def figures(soup, shape, may_shrink, least=lambda fig: 0):
    """shape(fig) is the picture's width over its height; may_shrink(fig) says if it can be read at about half the page; least(fig) is its narrowest width."""
    done = {'box': 0, 'cap': 0}
    for fig in [f for f in elements(soup.children) if f.name == 'figure' and 'wrap' not in classes(f)]:
        if len(fig.find_all('img')) != 1 or not may_shrink(fig):
            continue
        s = shape(fig)
        if s > 1.9:
            continue
        # beside a callout of about the same height, after the figure or before it
        for box, first in ((fig.find_next_sibling(), True), (fig.find_previous_sibling(), False)):
            if box is None or box.name != 'aside' or 'box' not in classes(box):
                continue
            best = None
            for wide in range(int(max(least(fig), 160)), 246, 5):
                high = wide / s + caption_height(fig, wide)
                text = box_height(box, PAGE - wide - GAP)
                if high <= 400 and text <= 420:
                    gap = abs(high - text)
                    if best is None or gap < best[0]:
                        best = (gap, wide, max(high, text))
            if best and best[0] < .2 * best[2]:
                row = soup.new_tag('div')
                row['class'] = ['box-row']
                (fig if first else box).insert_before(row)
                fig.find('img')['style'] = 'width:%dpt;max-height:none' % best[1]
                fig['style'] = 'width:%dpt' % best[1]
                for e in (box, fig):
                    row.append(e.extract())
                box['style'] = 'width:%dpt' % (PAGE - best[1] - GAP)
                done['box'] += 1
                break
        else:
            wide = max(least(fig), min(290, 235 * s))
            fig['class'] = (fig.get('class') or []) + ['cap']
            fig.find('img')['style'] = 'width:%.0fpt;max-height:none' % wide
            done['cap'] += 1
    return done


def beside(soup, shape):
    """Where a caption stands beside its picture, the next paragraphs and lists fill the space under the caption."""
    n = 0
    for fig in [f for f in elements(soup.children) if f.name == 'figure' and 'cap' in classes(f)]:
        wide = float(re.search(r'width:([\d.]+)pt', fig.find('img')['style']).group(1))
        room, left = PAGE - wide - GAP, wide / shape(fig)
        left -= caption_height(fig, room) + 14
        took, high, e = [], 0, fig.find_next_sibling()
        while e is not None and e.name in ('p', 'ul', 'ol') and not classes(e) & {'blank', 'source', 'note', 'formula'} and high < left - 14 and len(took) < 4:
            if e.name == 'p':
                high += figure_wrap.lines(e.get_text(' ', strip=True), room, 10) * 14.8 + 7
            else:
                high += sum(figure_wrap.lines(li.get_text(' ', strip=True), room - 17, 10) * 14.8 + 3 for li in e.find_all('li')) + 7
            took.append(e)
            e = e.find_next_sibling()
        if left < 40 or high < .6 * left or high > left + 200 or took[-1].get_text(strip=True).endswith(':') and took[-1].name == 'p':
            continue
        fig['class'] = [c for c in fig['class'] if c != 'cap'] + ['capflow']
        fig.find('figcaption')['style'] = 'width:%.0fpt' % room
        img = fig.find('img')
        img['style'] += ';float:right;margin:0 0 6pt %dpt' % GAP
        row = soup.new_tag('div')
        row['class'] = ['flow-row']
        fig.insert_before(row)
        for x in [fig] + took:
            row.append(x.extract())
        n += 1
    return n


CSS = r'''
/* chapter openers: number and title on a navy band that runs to the edges of the page */
@page opener { margin-top: 0 }
.band { background: #1e3a5f; margin: 0 -63pt 22pt; padding: 74pt 63pt 25pt }
.band .opnum { color: #f2b8b2; margin: 0 0 10pt } .band .opnum span { color: #fff }
.opener .band h1, .back .band h1 { color: #fff; border: 0; margin: 0; padding: 0; letter-spacing: -.005em; hyphens: none }

/* the close of a chapter runs on, so that a few last lines do not leave a page nearly empty */
.pg-terms, .pg-case, .pg-q, .pg-refs { break-before: auto }

/* questions: a rule above each one, in pairs where several follow each other */
.qcard { border: 0; border-top: 1.5pt solid #1e3a5f; border-radius: 0; padding: 5pt 0 0; margin: 11pt 0 13pt; font-size: 9.5pt; line-height: 1.42 }
.qhead { font-size: 7.7pt }
.qs { margin: 11pt 0 13pt; clear: both; break-inside: avoid; overflow: hidden }
.qs .qcard { float: left; clear: none; box-sizing: border-box; width: 232pt; margin: 0; font-size: 9.2pt }
.qs .qcard + .qcard { float: right }
.qs .opts li { margin-bottom: 2.2pt }
.qs .rule { width: 80pt }

/* references and credits in two columns */
.cols2 { columns: 2; column-gap: 22pt }
.pg-refs .cols2 p, .refs .cols2 p, .cols2 p { font-size: 8.2pt; line-height: 1.36; padding-left: 12pt; text-indent: -12pt; margin-bottom: 4pt; overflow-wrap: anywhere; orphans: 2; widows: 2 }
ul.cols2 { padding-left: 11pt }

/* a figure with its caption beside it, and a figure beside a box */
figure.cap { display: flex; gap: 16pt; align-items: flex-start; text-align: left; margin: 13pt 0 15pt }
figure.cap img { flex: none }
figure.capflow { margin: 0; text-align: left; break-inside: auto; break-after: avoid }
figure.capflow figcaption { display: flow-root; box-sizing: border-box; margin: 0 0 9pt; padding: 5pt 0 6pt; border-top: 1.2pt solid #1e3a5f; border-bottom: .6pt solid #c9d3df }
.flow-row { clear: both; margin: 13pt 0 8pt; break-inside: avoid; display: flow-root }
figure.cap figcaption { flex: 1; margin: 0; padding-top: 5pt; border-top: 1.2pt solid #1e3a5f }
.box-row { display: flex; gap: 16pt; align-items: flex-start; margin: 12pt 0 13pt; clear: both; break-inside: avoid }
.box-row .box { flex: none; margin: 0; box-sizing: border-box } .box-row figure { flex: none; margin: 0 }
'''
