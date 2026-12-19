"""Make the finished med-surg PDF smaller without changing how it looks or reads.

WeasyPrint writes a 0 between every pair of letters, positions to a millionth of a unit, and one empty "Span" tag for
every piece of text, and it stores flat drawings without a filter. This fixes those. Pictures, wording, links, bookmarks and all the meaningful tags stay the same.

The builder runs it by itself. On its own:  python slim_pdf.py in.pdf out.pdf
"""
import os
import re
import sys
import zlib

import pikepdf
from PIL import Image, ImageChops, ImageStat
from pikepdf import Array, Dictionary, Name

TOKEN = re.compile(rb'/[^\s<>\[\]()/]+|<[0-9A-Fa-f\s]*>|-?\d*\.\d+')
SHOW = re.compile(rb'\[([^\[\]()]*)\]\s*TJ')
PIECE = re.compile(rb'<([0-9A-Fa-f\s]*)>|(-?[\d.]+)')
# tags that may hold text directly, so a bare Span inside them adds nothing
HOLDS_TEXT = {'/P', '/H1', '/H2', '/H3', '/H4', '/H5', '/H6', '/TD', '/TH', '/LBody', '/Lbl', '/Caption', '/Link', '/Em', '/Strong', '/Span', '/NonStruct'}
INLINE = {'/MCR', '/Span', '/Em', '/Strong', '/Link'}
# one straight line, the way WeasyPrint draws a table rule: colour and width, then the two ends
RULE = re.compile(rb'/Artifact\nBMC\nq\nq\n((?:/[\w.]+ gs\n)?[\d. ]+ RG\n[\d.]+ w\n)([-\d.]+ [-\d.]+) m\n([-\d.]+ [-\d.]+) l\nS\nQ\nQ\nEMC\n')
RULES = re.compile(rb'(?:' + RULE.pattern.replace(rb'((?:', rb'(?:(?:').replace(rb'([-', rb'(?:[-') + rb'){2,}')
ESCAPE = {0x28: rb'\(', 0x29: rb'\)', 0x5c: rb'\\', 0x0d: rb'\r'}


def rules(m):
    """Lines of the same colour and width that follow each other are drawn in one go, and touching pieces are joined."""
    out, style, path, end = [], None, [], None
    def close():
        if path:
            out.append(b'/Artifact\nBMC\nq\n' + style + b'\n'.join(path) + b'\nS\nQ\nEMC\n')
    for look, a, b in RULE.findall(m.group(0)):
        if look != style:
            close()
            style, path, end = look, [], None
        (ax, ay), (bx, by) = a.split(), b.split()
        if a == end and path[-1].split()[-3:-1] != [bx, by] and (ay == by == path[-2].split()[1] or ax == bx == path[-2].split()[0]):
            path[-1] = b + b' l'
        else:
            path += [a + b' m', b + b' l']
        end = b
    close()
    return b''.join(out)


def binary(m):
    return b'(' + b''.join(ESCAPE.get(c, bytes([c])) for c in bytes.fromhex(m.group(1).decode())) + b')'


def number(m):
    s = m.group(0)
    if s[:1] in b'/<':
        return s
    v = float(s)
    r = b'%.3f' % v if abs(v) >= 10 else b'%.4f' % v
    r = r.rstrip(b'0').rstrip(b'.')
    return b'0' if r in (b'-0', b'') else r


def show(m):
    """[<0015>0<0060>0<003c>5<>5.1<005c>] becomes [<00150060003c>10.1<005c>]"""
    out, run, gap = [], b'', 0.0
    for text, num in PIECE.findall(m.group(1)):
        if num:
            gap += float(num)            # two in a row (letter spacing) add up
        elif text:
            if abs(gap) > .0005:
                out += [b'<' + run + b'>'] * bool(run) + [b'%.4f' % gap]
                run = b''
            run, gap = run + text, 0.0
    return b'[' + b''.join(out + [b'<' + run + b'>'] * bool(run)) + b']TJ'


def slim_text(pdf):
    for page in pdf.pages:
        c = page.Contents.read_bytes()
        if b'(' in c or b'\nBI\n' in c:          # real text strings or inline pictures: leave the page alone
            continue
        page.Contents = pdf.make_stream(re.sub(rb'<((?:[0-9A-Fa-f]{2})+)>', binary, RULES.sub(rules, TOKEN.sub(number, SHOW.sub(show, c)))))


def slim_tags(pdf):
    """Replace <P><Span>text</Span></P> with <P>text</P> in the tag tree, and point each piece of text at its new tag."""
    moved, todo, gone = {}, [pdf.Root.StructTreeRoot], 0
    while todo:
        el = todo.pop()
        kids = el.get('/K')
        if kids is None:
            continue
        kids = list(kids) if isinstance(kids, Array) else [kids]
        if el.get('/S') == Name.Div and all(isinstance(k, int) or (isinstance(k, Dictionary) and str(k.get('/S', '/MCR')) in INLINE) for k in kids):
            el.S = Name.P                       # a block that holds only text is a paragraph
        new, changed, holds = [], False, str(el.get('/S', '')) in HOLDS_TEXT
        for k in kids:
            if not isinstance(k, Dictionary) or k.get('/S') is None:
                new.append(k)
                continue
            inner = k.get('/K')
            inner = list(inner) if isinstance(inner, Array) else [inner]
            if holds and k.S == Name.Span and set(k.keys()) <= {'/K', '/P', '/Pg', '/S', '/Type'} and all(isinstance(i, int) for i in inner):
                same = el.get('/Pg') is not None and k.Pg.objgen == el.Pg.objgen
                new += inner if same else [Dictionary(Type=Name.MCR, Pg=k.Pg, MCID=i) for i in inner]
                moved[k.objgen] = el
                changed, gone = True, gone + 1
            else:
                new.append(k)
                todo.append(k)
        if changed:
            el.K = Array(new) if len(new) > 1 else new[0]
    tree = [pdf.Root.StructTreeRoot.ParentTree]
    while tree:
        node = tree.pop()
        tree += list(node.get('/Kids', []))
        nums = node.get('/Nums', [])
        for i in range(1, len(nums), 2):
            if isinstance(nums[i], Array):
                for j, e in enumerate(nums[i]):
                    if isinstance(e, Dictionary) and e.objgen in moved:
                        nums[i][j] = moved[e.objgen]
            elif isinstance(nums[i], Dictionary) and nums[i].objgen in moved:
                nums[i] = moved[nums[i].objgen]
    return gone


def slim_drawings(pdf):
    """Store flat drawings with a palette of 256 colours, like the originals, where the difference cannot be seen."""
    for o in pdf.objects:
        if isinstance(o, pikepdf.Stream) and o.get('/Subtype') == Name.Image and o.get('/Filter') == Name.FlateDecode \
                and o.get('/ColorSpace') == Name.DeviceRGB and o.BitsPerComponent == 8:
            im = Image.frombytes('RGB', (int(o.Width), int(o.Height)), o.read_bytes())
            small = im.quantize(256, Image.Quantize.MEDIANCUT, kmeans=2, dither=Image.Dither.NONE)
            diff = ImageStat.Stat(ImageChops.difference(im, small.convert('RGB')))
            if max(diff.rms) > 3:               # out of 255
                continue
            colours = bytes(small.getpalette('RGB')).ljust(768, b'\0')
            data = zlib.compress(small.tobytes(), 9)
            if len(data) < len(o.read_raw_bytes()):
                o.write(data, filter=Name.FlateDecode)
                o.ColorSpace = Array([Name.Indexed, Name.DeviceRGB, 255, pikepdf.String(colours)])


def slim(src, out):
    pikepdf.settings.set_flate_compression_level(9)
    with pikepdf.open(src, allow_overwriting_input=True) as pdf:
        slim_text(pdf)
        gone = slim_tags(pdf)
        slim_drawings(pdf)
        pdf.remove_unreferenced_resources()
        pdf.save(out, object_stream_mode=pikepdf.ObjectStreamMode.generate, compress_streams=True)
    return gone


if __name__ == '__main__':
    before = os.path.getsize(sys.argv[1])
    n = slim(sys.argv[1], sys.argv[2])
    print('%.2f MB to %.2f MB, %d empty tags removed' % (before / 1e6, os.path.getsize(sys.argv[2]) / 1e6, n))
