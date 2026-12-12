#!/usr/bin/env python3
"""Make the pages on OpenSourceNursing.ca smaller and faster to load.

Run it from your site folder (the one with index.html and the Ch01_... files):

    python optimize_site.py

What it does to each page (chapters, Survival Math, home, errata, accessibility):

  1. Fonts. The Atkinson Hyperlegible fonts were stored inside every page
     (about 135 KB each time). They are moved to assets/fonts/ once, and every
     page points at the same files, so a browser downloads them a single time.
  2. Pictures. Chapter figures were stored inside the chapter file (about
     2 MB a chapter). Each one is moved to assets/img/<chapter>/ and the
     chapter points at the file, so a figure is downloaded only when its page
     is opened. If a picture's tag has no width and height, they are added,
     so the text does not jump when the picture arrives.
  3. Google Fonts. A page that fetches the Atkinson fonts from Google is
     switched to the site's own copies in assets/fonts/, so the site makes no
     requests to another company and the fonts are the same on every page.

Nothing is redrawn or recompressed: every font and picture file is the exact
bytes that were inside the page. It is safe to run again and again. Run it
after any chapter is rebuilt or replaced; pages that are already done are
left alone.

Other ways to run it:

    python optimize_site.py --dry-run         show what would change, change nothing
    python optimize_site.py --fonts-only      move fonts, leave pictures inside the pages
    python optimize_site.py --prune           also delete files in assets/ that no page uses
    python optimize_site.py --embed Ch03_Fluids_Electrolytes_Acid_Base.html
                                              write a one-file copy (fonts and pictures
                                              back inside) to single_file/, for uploading
                                              a chapter somewhere on its own

The EHR simulators (ehrsim.html, ehrsim-fr.html, loyalist.html) and the games
are never touched: they are built to be single files.

To undo everything, restore the pages from Git (GitHub Desktop: discard changes).
"""
import argparse
import base64
import glob
import hashlib
import os
import re
import struct
import sys

ASSETS = "assets"
FONT_DIR = ASSETS + "/fonts"
IMG_DIR = ASSETS + "/img"
SINGLE_DIR = "single_file"

# Pages that are never changed.
SKIP_FILES = {"ehrsim.html", "ehrsim-fr.html", "loyalist.html"}
SKIP_PARTS = ("Survival_Math_Cover.",)

# Anything smaller than this stays inside the page: a separate download would cost more than it saves.
MIN_FONT_BYTES = 2000
MIN_IMG_BYTES = 8000

FONT_RE = re.compile(r"data:font/(woff2|woff|ttf|otf);base64,([A-Za-z0-9+/=]+)")
IMG_RE = re.compile(r"data:image/(png|jpeg|jpg|gif|webp);base64,([A-Za-z0-9+/=]+)")
IMG_EXT = {"png": "png", "jpeg": "jpg", "jpg": "jpg", "gif": "gif", "webp": "webp"}
MIME = {"woff2": "font/woff2", "woff": "font/woff", "ttf": "font/ttf", "otf": "font/otf",
        "png": "image/png", "jpg": "image/jpeg", "gif": "image/gif", "webp": "image/webp"}
# Lines that fetch fonts from Google, and the @font-face rules this script has already pointed at assets/fonts/
GOOGLE_LINK_RE = re.compile(r'[ \t]*<link\b[^>]*\bhref="https://fonts\.(?:googleapis|gstatic)\.com[^"]*"[^>]*>[ \t]*\r?\n?')
GOOGLE_FAMILY_RE = re.compile(r'family=([A-Za-z+]+)')
LOCAL_RULE_RE = re.compile(r'@font-face\{[^{}]*?url\((?:\.\./)*assets/fonts/([A-Za-z0-9._-]+)\)[^{}]*\}')
LOCAL_FONTS_ID = "osn-local-fonts"
# A link this script wrote earlier: optional ../ then assets/fonts|img/...
ASSET_URL_RE = re.compile(r"(?:\.\./)*assets/(?:fonts|img)/[A-Za-z0-9._/-]+\.(?:woff2|woff|ttf|otf|png|jpg|gif|webp)")


def pages():
    """Every page this script looks after, as paths with forward slashes."""
    found = sorted(glob.glob("*.html")) + sorted(glob.glob("Survival_Math/*.html"))
    out = []
    for f in found:
        f = f.replace("\\", "/")
        name = f.rsplit("/", 1)[-1]
        if name in SKIP_FILES or any(p in name for p in SKIP_PARTS):
            continue
        out.append(f)
    return out


def rel_prefix(page):
    """'' for a page in the site folder, '../' for a page one folder down."""
    return "../" * page.count("/")


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def page_slug(page):
    """Ch03_Fluids... -> ch03, SM01_... -> sm01, anything else -> its own name."""
    name = page.rsplit("/", 1)[-1].rsplit(".", 1)[0]
    m = re.match(r"(Ch\d+|SM[0-9A-Z]+)_", name)
    base = m.group(1) if m else name
    folder = page.rsplit("/", 1)[0] if "/" in page else ""
    return (slug(folder) + "-" if folder else "") + slug(base)


def font_name(text, start, end, ext, data):
    """A readable file name from the @font-face rule around the font, plus a short fingerprint."""
    digest = hashlib.sha1(data).hexdigest()[:8]
    a = text.rfind("@font-face", max(0, start - 800), start)
    b = text.find("}", end, end + 800)
    if a < 0 or b < 0 or "}" in text[a:start]:
        return "font-%s.%s" % (digest, ext)
    rule = text[a:start] + text[end:b]
    fam = re.search(r"font-family:\s*\\?[\"']?([^;\"'\\}]+)", rule)
    wt = re.search(r"font-weight:\s*([0-9]+)", rule)
    st = re.search(r"font-style:\s*([a-z]+)", rule)
    parts = [slug(fam.group(1)) if fam else "font"]
    if wt:
        parts.append(wt.group(1))
    if st and st.group(1) != "normal":
        parts.append(st.group(1))
    # The fingerprint keeps the name the same on every page that holds the same font file.
    parts.append(digest)
    return "-".join(parts) + "." + ext


def image_size(data):
    """(width, height) of a PNG, JPEG or GIF, or None if it cannot be read."""
    try:
        if data[:8] == b"\x89PNG\r\n\x1a\n":
            return struct.unpack(">II", data[16:24])
        if data[:6] in (b"GIF87a", b"GIF89a"):
            return struct.unpack("<HH", data[6:10])
        if data[:2] == b"\xff\xd8":
            i = 2
            while i + 9 < len(data):
                if data[i] != 0xFF:
                    i += 1
                    continue
                marker = data[i + 1]
                if marker == 0xFF:
                    i += 1
                    continue
                if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                    i += 2
                    continue
                length = struct.unpack(">H", data[i + 2:i + 4])[0]
                if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                    h, w = struct.unpack(">HH", data[i + 5:i + 9])
                    return (w, h)
                i += 2 + length
    except (struct.error, IndexError):
        pass
    return None


class Run:
    def __init__(self, dry, fonts_only):
        self.dry = dry
        self.fonts_only = fonts_only
        self.written = {}          # asset path -> bytes written this run
        self.fonts = 0
        self.images = 0

    def store(self, path, data):
        if path in self.written:
            return
        self.written[path] = len(data)
        if os.path.exists(path):
            with open(path, "rb") as fh:
                if fh.read() == data:
                    return
        if self.dry:
            return
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as fh:
            fh.write(data)

    def process(self, page):
        with open(page, encoding="utf-8", newline="") as fh:
            old = fh.read()
        prefix = rel_prefix(page)
        notes = []

        # ---- fonts ----
        count = [0]

        def font_sub(m):
            try:
                data = base64.b64decode(m.group(2), validate=True)
            except ValueError:
                return m.group(0)
            if len(data) < MIN_FONT_BYTES:
                return m.group(0)
            name = font_name(old, m.start(), m.end(), m.group(1), data)
            self.store(FONT_DIR + "/" + name, data)
            count[0] += 1
            return prefix + FONT_DIR + "/" + name

        text = FONT_RE.sub(font_sub, old)
        if count[0]:
            self.fonts += count[0]
            notes.append("%d fonts" % count[0])

        # ---- pictures ----
        if not self.fonts_only:
            folder = IMG_DIR + "/" + page_slug(page)
            count = [0]

            def img_sub(m):
                try:
                    data = base64.b64decode(m.group(2), validate=True)
                except ValueError:
                    return m.group(0)
                if len(data) < MIN_IMG_BYTES:
                    return m.group(0)
                name = hashlib.sha1(data).hexdigest()[:12] + "." + IMG_EXT[m.group(1)]
                self.store(folder + "/" + name, data)
                count[0] += 1
                return prefix + folder + "/" + name

            text = IMG_RE.sub(img_sub, text)
            if count[0]:
                self.images += count[0]
                notes.append("%d pictures" % count[0])

            # width and height on <img> tags that point at a moved picture (also inside the
            # chapter's data block, where quotes are written \" )
            sized = [0]

            def size_sub(m):
                q, url = m.group(1), m.group(2)
                path = url[len(prefix):] if prefix and url.startswith(prefix) else url
                data = None
                if os.path.exists(path):
                    with open(path, "rb") as fh:
                        data = fh.read()
                wh = image_size(data) if data else None
                if not wh:
                    return m.group(0)
                sized[0] += 1
                return '<img src=%s%s%s width=%s%d%s height=%s%d%s decoding=%sasync%s' % (
                    q, url, q, q, wh[0], q, q, wh[1], q, q, q)

            text = re.sub(
                r'<img src=(\\?")((?:\.\./)*' + re.escape(IMG_DIR) + r'/[A-Za-z0-9._/-]+)\1(?![^>]{0,2000}?\bwidth=)',
                size_sub, text)
            if sized[0]:
                notes.append("%d picture sizes" % sized[0])

        if text == old:
            return None
        if not self.dry:
            with open(page, "w", encoding="utf-8", newline="") as fh:
                fh.write(text)
        return "%s: %s  (%d KB -> %d KB)" % (page, ", ".join(notes), len(old) // 1024, len(text) // 1024)


def local_font_rules():
    """Every @font-face rule on the site that points at assets/fonts/, once each, written for the site folder."""
    rules = {}
    for page in pages():
        with open(page, encoding="utf-8") as fh:
            text = fh.read()
        for m in LOCAL_RULE_RE.finditer(text):
            rule = m.group(0).replace("../", "")
            fam = re.search(r'font-family:\s*"?([^;"}]+)', rule)
            wt = re.search(r"font-weight:\s*([0-9]+)", rule)
            st = re.search(r"font-style:\s*([a-z]+)", rule)
            ur = re.search(r"unicode-range:\s*(U\+[0-9A-Fa-f]+)", rule)
            key = (fam.group(1).strip() if fam else "", wt.group(1) if wt else "400",
                   st.group(1) if st else "normal", ur.group(1).upper() if ur else "")
            rules.setdefault(key, rule)
    # where a font has rules split by character range, drop the older rule that covers everything
    ranged = {k[:3] for k in rules if k[3]}
    return [rules[k] for k in sorted(rules) if k[3] or k[:3] not in ranged]


def switch_google_fonts(page, rules, dry):
    """Replace a page's Google Fonts lines with the site's own font files. Returns a note, or None."""
    with open(page, encoding="utf-8", newline="") as fh:
        text = fh.read()
    links = GOOGLE_LINK_RE.findall(text)
    if not links or LOCAL_FONTS_ID in text:
        return None
    families = GOOGLE_FAMILY_RE.findall(" ".join(links))
    if not families or any(not f.startswith("Atkinson+Hyperlegible") for f in families):
        return "%s: loads other fonts from Google (%s); left as it is" % (page, ", ".join(families) or "unknown")
    if not rules:
        return "%s: loads fonts from Google, but no local fonts were found to switch to" % page
    prefix = rel_prefix(page)
    nl = "\r\n" if "\r\n" in text[:4000] else "\n"
    block = ('<style id="%s">%s/* Atkinson Hyperlegible Next and Mono, Copyright Braille Institute of America, SIL Open Font License 1.1.'
             ' Served from this site (was Google Fonts). */%s' % (LOCAL_FONTS_ID, nl, nl)
             + nl.join(r.replace("assets/fonts/", prefix + "assets/fonts/") for r in rules) + nl + "</style>" + nl)
    first = GOOGLE_LINK_RE.search(text)
    text = text[:first.start()] + block + GOOGLE_LINK_RE.sub("", text[first.start():])
    if not dry:
        with open(page, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
    return "%s: Google Fonts switched to the site's own font files" % page


def referenced_assets():
    used = set()
    for page in pages():
        with open(page, encoding="utf-8") as fh:
            text = fh.read()
        for m in ASSET_URL_RE.finditer(text):
            used.add(m.group(0).replace("../", ""))
    return used


def on_disk_assets():
    out = []
    for root, _dirs, files in os.walk(ASSETS):
        for f in files:
            out.append(os.path.join(root, f).replace("\\", "/"))
    return sorted(out)


def embed(page):
    """Write a one-file copy of a page, with its fonts and pictures back inside."""
    page = page.replace("\\", "/")
    with open(page, encoding="utf-8", newline="") as fh:
        text = fh.read()
    prefix = rel_prefix(page)
    n = [0]

    def sub(m):
        url = m.group(0)
        path = url[len(prefix):] if prefix and url.startswith(prefix) else url
        if not os.path.exists(path):
            return url
        with open(path, "rb") as fh:
            data = fh.read()
        n[0] += 1
        ext = path.rsplit(".", 1)[-1]
        return "data:%s;base64,%s" % (MIME[ext], base64.b64encode(data).decode("ascii"))

    text = ASSET_URL_RE.sub(sub, text)
    os.makedirs(SINGLE_DIR, exist_ok=True)
    out = SINGLE_DIR + "/" + page.rsplit("/", 1)[-1]
    with open(out, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    print("  %s: %d files put back inside  (%d KB)" % (out, n[0], len(text) // 1024))


def main():
    ap = argparse.ArgumentParser(description="Move fonts and pictures out of the site's pages into shared files.")
    ap.add_argument("--dry-run", action="store_true", help="show what would change, change nothing")
    ap.add_argument("--fonts-only", action="store_true", help="move fonts, leave pictures inside the pages")
    ap.add_argument("--prune", action="store_true", help="delete files in assets/ that no page uses")
    ap.add_argument("--embed", nargs="+", metavar="PAGE", help="write one-file copies of these pages to single_file/")
    args = ap.parse_args()

    if not os.path.exists("index.html") or not glob.glob("Ch[0-9][0-9]_*.html"):
        sys.exit("Run this from your site folder (the one with index.html and the Ch01_... files).")

    if args.embed:
        for p in args.embed:
            if not os.path.exists(p):
                print("  %s: not found" % p)
                continue
            embed(p)
        print("\nThese copies are for sharing or uploading only. The site does not publish the %s/ folder." % SINGLE_DIR)
        return

    run = Run(args.dry_run, args.fonts_only)
    all_pages = pages()
    changed = 0
    for page in all_pages:
        note = run.process(page)
        if note:
            changed += 1
            print("  " + note)

    rules = local_font_rules()
    for page in all_pages:
        note = switch_google_fonts(page, rules, args.dry_run)
        if note:
            changed += 1
            print("  " + note)

    print("\n%s %d of %d pages %s. %d fonts and %d pictures moved into %d files (%.1f MB)." % (
        "Dry run:" if args.dry_run else "Done.", changed, len(all_pages),
        "would change" if args.dry_run else "changed", run.fonts, run.images,
        len(run.written), sum(run.written.values()) / 1048576.0))

    if os.path.isdir(ASSETS) and not args.dry_run:
        used = referenced_assets()
        orphans = [f for f in on_disk_assets() if f not in used]
        missing = sorted(u for u in used if not os.path.exists(u))
        if missing:
            print("\nWARNING: %d files are linked from a page but missing from assets/:" % len(missing))
            for u in missing[:20]:
                print("  " + u)
        if orphans and args.prune:
            for f in orphans:
                os.remove(f)
            print("\nDeleted %d files in assets/ that no page uses." % len(orphans))
        elif orphans:
            print("\n%d files in assets/ are no longer used by any page (run with --prune to delete them)." % len(orphans))
    if changed and not args.dry_run:
        print("\nNext: check a chapter in your browser, then publish as usual (npx wrangler deploy).")


if __name__ == "__main__":
    main()
