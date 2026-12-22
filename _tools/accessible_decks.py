"""Make the lecture slide decks easier to use with a screen reader, without changing how they look.

For every Ch##_..._Lecture_Presentation.pptx in the site's Medical-Surgical_Nursing folder:
  * the big heading on each slide becomes the slide's real title (a title placeholder), so
    PowerPoint's Accessibility Checker, screen readers and the outline view can find it;
  * the title is read first, as long as moving it to the front does not put it behind a coloured shape;
  * shapes with no words, used only for decoration (card backgrounds, strips, number badges,
    callout boxes), are marked as decorative, so screen readers skip them;
  * the language is set to English (Canada).
Pictures already have alt text and keep it. Running it again changes nothing.

Run from the site folder (PowerShell):
    python _tools\\accessible_decks.py
Needs: pip install python-pptx
"""
import glob
import os
import sys

from lxml import etree
from pptx import Presentation

P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
ADEC = 'http://schemas.microsoft.com/office/drawing/2017/decorative'
DEC_URI = '{C183D7F6-B498-43B3-948B-1728B52AA6E4}'
LANG = 'en-CA'


def q(ns, tag):
    return '{%s}%s' % (ns, tag)


def has_text(sp):
    return any((t.text or '').strip() for t in sp.iter(q(A, 't')))


def box(sp):
    off = sp.find('.//' + q(A, 'xfrm') + '/' + q(A, 'off'))
    ext = sp.find('.//' + q(A, 'xfrm') + '/' + q(A, 'ext'))
    if off is None or ext is None:
        return None
    x, y = int(off.get('x')), int(off.get('y'))
    return x, y, x + int(ext.get('cx')), y + int(ext.get('cy'))


def filled(sp):
    if sp.tag == q(P, 'pic') or sp.tag == q(P, 'graphicFrame'):
        return True
    sppr = sp.find(q(P, 'spPr'))
    if sppr is None:
        return False
    if sppr.find(q(A, 'noFill')) is not None:
        return False
    return any(sppr.find(q(A, t)) is not None for t in ('solidFill', 'gradFill', 'blipFill', 'pattFill')) or \
        sp.find(q(P, 'style')) is not None and sppr.find(q(A, 'noFill')) is None


def overlap(a, b):
    return a and b and a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def make_title(sp, kind, algn):
    nv = sp.find(q(P, 'nvSpPr'))
    nvpr = nv.find(q(P, 'nvPr'))
    if nvpr.find(q(P, 'ph')) is not None:
        return False
    csp = nv.find(q(P, 'cNvSpPr'))
    if csp.get('txBox'):
        del csp.attrib['txBox']
    if csp.find(q(A, 'spLocks')) is None:
        lk = etree.SubElement(csp, q(A, 'spLocks'))
        lk.set('noGrp', '1')
    ph = etree.Element(q(P, 'ph'))
    ph.set('type', kind)
    nvpr.insert(0, ph)
    # a title placeholder would take the master's centred title style; keep each paragraph as it looked
    for p in sp.iter(q(A, 'p')):
        ppr = p.find(q(A, 'pPr'))
        if ppr is None:
            ppr = etree.Element(q(A, 'pPr'))
            p.insert(0, ppr)
        if ppr.get('algn') is None:
            ppr.set('algn', algn)
    return True


def mark_decorative(sp):
    cnv = sp.find('.//' + q(P, 'cNvPr'))
    ext_lst = cnv.find(q(A, 'extLst'))
    if ext_lst is None:
        ext_lst = etree.SubElement(cnv, q(A, 'extLst'))
    for ext in ext_lst.findall(q(A, 'ext')):
        if ext.get('uri') == DEC_URI:
            return False
    ext = etree.SubElement(ext_lst, q(A, 'ext'))
    ext.set('uri', DEC_URI)
    d = etree.SubElement(ext, q(ADEC, 'decorative'), nsmap={'adec': ADEC})
    d.set('val', '1')
    return True


def other_algn(prs):
    os_ = prs.slide_masters[0]._element.find('.//' + q(P, 'otherStyle'))
    lvl = os_.find(q(A, 'lvl1pPr')) if os_ is not None else None
    return (lvl.get('algn') if lvl is not None else None) or 'l'


def fix_deck(path, out=None):
    prs = Presentation(path)
    algn = other_algn(prs)
    n = {'titles': 0, 'moved': 0, 'decorative': 0, 'lang': 0}
    for slide in prs.slides:
        tree = slide.shapes._spTree
        shapes = [c for c in tree if c.tag in (q(P, 'sp'), q(P, 'pic'), q(P, 'grpSp'), q(P, 'graphicFrame'), q(P, 'cxnSp'))]
        title_layout = slide.slide_layout.name == 'Title'
        want = 'Text 1' if title_layout else 'title'
        t = next((s for s in shapes if s.tag == q(P, 'sp') and s.find('.//' + q(P, 'cNvPr')).get('name') == want and has_text(s)), None)
        if t is None:
            print('  %s slide %d: no title shape found' % (os.path.basename(path), slide.slide_id))
        else:
            if make_title(t, 'ctrTitle' if title_layout else 'title', algn):
                n['titles'] += 1
            first = shapes[0]
            if first is not t:
                tb = box(t)
                before = shapes[:shapes.index(t)]
                if not any(filled(s) and overlap(tb, box(s)) for s in before):
                    tree.remove(t)
                    tree.insert(tree.index(first), t)
                    n['moved'] += 1
        for s in shapes:
            if s.tag != q(P, 'sp') or has_text(s):
                continue
            # an empty shape carries no words: it is a coloured background, strip, band or badge behind text
            if mark_decorative(s):
                n['decorative'] += 1
        for el in slide._element.iter(q(A, 'rPr'), q(A, 'endParaRPr'), q(A, 'defRPr')):
            if el.get('lang') != LANG:
                el.set('lang', LANG)
                n['lang'] += 1
    if prs.core_properties.language != LANG:
        prs.core_properties.language = LANG
        n['lang'] += 1
    changed = any(n.values())
    if changed:
        prs.save(out or path)
    return n


def main():
    root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    out_dir = sys.argv[1] if len(sys.argv) > 1 else None
    decks = sorted(glob.glob(os.path.join(root, 'Medical-Surgical_Nursing', 'Ch[0-9][0-9]_*_Lecture_Presentation.pptx')))
    for d in decks:
        out = os.path.join(out_dir, os.path.basename(d)) if out_dir else None
        n = fix_deck(d, out)
        print('%s: %d titles, %d moved to read first, %d decorative shapes, %d language marks'
              % (os.path.basename(d), n['titles'], n['moved'], n['decorative'], n['lang']))


if __name__ == '__main__':
    main()
