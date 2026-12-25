"""Make the finished med-surg PDF about a tenth smaller, so it stays well under Cloudflare's limit of 25 MiB for one file.

Run it after build_medsurg_pdf.py (which runs slim_pdf.py by itself). It takes about two minutes:

    python _tools/medsurg_pdf/squeeze_pdf.py

Photographs are saved at a slightly lower quality (never the drawings, words, links, bookmarks or tags), and everything
else is packed more tightly with no change at all. Run it once for each build, not again on its own result.
Needs:  pip install pikepdf pillow zopfli mozjpeg-lossless-optimization
"""
import io
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import mozjpeg_lossless_optimization as moz
import pikepdf
import zopfli.zlib
from PIL import Image
from pikepdf import Name

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BOOK = os.path.join(ROOT, 'Medical-Surgical_Nursing', 'Medical-Surgical_Nursing_A_Canadian_Open_Text.pdf')
QUALITY = 60
MARK = '/OSNSqueezed'


def pack(body):
    return zopfli.zlib.compress(body, numiterations=5)


def photo(raw):
    """The smallest of: the picture as it is, packed without loss, or saved again a little lower."""
    kept = moz.optimize(raw)
    im = Image.open(io.BytesIO(raw))
    if im.mode in ('RGB', 'L'):
        b = io.BytesIO()
        im.save(b, 'JPEG', quality=QUALITY, optimize=True)
        lower = moz.optimize(b.getvalue())
        if len(lower) < len(kept) * .93:         # a small gain is not worth saving a picture twice
            return lower
    return min(raw, kept, key=len)


def squeeze(src, out):
    with pikepdf.open(src, allow_overwriting_input=True) as pdf:
        if MARK in pdf.Root:
            sys.exit('This file has been squeezed already.')
        flat = []
        for o in pdf.objects:
            if not isinstance(o, pikepdf.Stream):
                continue
            kind = o.get('/Filter')
            if o.get('/Subtype') == Name.Image and kind == Name.DCTDecode:
                raw = o.read_raw_bytes()
                new = photo(raw)
                if len(new) < len(raw):
                    o.write(new, filter=Name.DCTDecode)
            elif kind == Name.FlateDecode and o.get('/DecodeParms') is None and o.get('/Type') not in (Name.ObjStm, Name.XRef):
                flat.append(o)
        with ProcessPoolExecutor() as pool:
            for o, new in zip(flat, pool.map(pack, [o.read_bytes() for o in flat], chunksize=16)):
                if len(new) < len(o.read_raw_bytes()):
                    o.write(new, filter=Name.FlateDecode)
        pdf.Root[MARK] = True
        pikepdf.settings.set_flate_compression_level(9)
        pdf.save(out, object_stream_mode=pikepdf.ObjectStreamMode.generate, compress_streams=True, recompress_flate=False)


if __name__ == '__main__':
    src = sys.argv[1] if len(sys.argv) > 1 else BOOK
    out = sys.argv[2] if len(sys.argv) > 2 else src
    before = os.path.getsize(src)
    squeeze(src, out)
    print('%.2f MiB to %.2f MiB (the limit is 25)' % (before / 1048576, os.path.getsize(out) / 1048576))
