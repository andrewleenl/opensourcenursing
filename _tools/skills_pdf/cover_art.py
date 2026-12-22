"""The cover and the part pages of the Clinical Nursing Skills PDF.

Same layout as the med-surg and Survival Math covers, so the three books look like a series. The picture is an open photograph, not a
drawing: a nurse scans a client's identification band ("20130306-OC-RBN-3904", Bob Nichols, U.S. Department of Agriculture, public domain,
https://commons.wikimedia.org/wiki/File:20130306-OC-RBN-3904_(8575102671).jpg). The credit is on the copyright page (CREDIT below).
"""
import base64
import io
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'Survival_Math', '_source'))
from figures import Fig, LAKE, WHITE  # noqa: E402

PALE = '#C9D6E6'
PHOTO = os.path.join(HERE, '..', '..', 'Clinical_Nursing_Skills', '_source', 'photos', 'cover_scan.jpg')
CREDIT = ('Cover and part pages: “<a href="https://commons.wikimedia.org/wiki/File:20130306-OC-RBN-3904_(8575102671).jpg">20130306-OC-RBN-3904</a>” '
          'by Bob Nichols, U.S. Department of Agriculture, via Wikimedia Commons, public domain. Cropped.')


def picture(f, x, y, w, h, top, px):
    """The photo fills w x h. top: how far down the photo the crop starts (0 to 1). px: width in pixels."""
    im = Image.open(PHOTO).convert('RGB')
    ch = im.width * h / w
    im = im.resize((px, round(px * h / w)), Image.LANCZOS, box=(0, im.height * top, im.width, im.height * top + ch))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=80, optimize=True, progressive=True)
    f.o.append('<image x="%g" y="%g" width="%g" height="%g" preserveAspectRatio="none" href="data:image/jpeg;base64,%s"/>'
               % (x, y, w, h, base64.b64encode(b.getvalue()).decode()))


def cover(book, sub, blurb, author, cred, edition, px=1650):
    f = Fig(612, 792)
    f.rect(0, 0, 612, 792, LAKE)
    f.text(60, 76, 'Open Source Nursing', 14, PALE, True)
    f.text(552, 76, 'opensourcenursing.ca', 14, PALE, False, 'end')
    f.line(60, 92, 552, 92, '#4A6585', 1)
    a, b = book.rsplit(' ', 1)
    f.text(57, 172, a, 61, WHITE, True)
    f.text(57, 238, b, 61, WHITE, True)
    f.text(60, 280, sub, 25, '#DCE5F0')
    f.rect(60, 306, 84, 5, '#D0342B')
    for i, line in enumerate(blurb):
        f.text(60, 345 + 23 * i, line, 16, '#DCE5F0')
    picture(f, 60, 418, 552, 236, .2, px)
    f.line(60, 676, 552, 676, '#4A6585', 1)
    f.text(60, 706, author, 21, WHITE, True)
    f.text(60, 727, cred, 13, PALE)
    f.text(552, 706, edition, 13, PALE, False, 'end')
    f.text(552, 727, 'CC BY-NC-SA 4.0', 13, PALE, False, 'end')
    label = "Cover of %s: %s. The photo shows a nurse beside a bed, scanning the identification band on a client's wrist." % (book, sub)
    # the PDF takes the picture's description from <title>
    return f.svg(label).replace('>', '><title>%s</title>' % label, 1)


def unit_band():
    f = Fig(612, 190)
    picture(f, 60, 0, 552, 190, .28, 1300)
    # used as a background, so screen readers skip it
    return 'data:image/svg+xml;base64,' + base64.b64encode(f.svg('').encode()).decode()


if __name__ == '__main__':
    open(sys.argv[1], 'w', encoding='utf-8').write(cover('Clinical Nursing Skills', 'A Canadian Open Text', ['Blurb'], 'Andrew Lee', 'RN', 'First Edition'))
