#!/usr/bin/env python3
"""Keep OpenSourceNursing.ca fast, searchable and consistent.

Run it from your site folder (the one with index.html and the Medical-Surgical_Nursing folder),
after any chapter is rebuilt, added or renamed, and before you publish:

    python optimize_site.py

What it does:

  1. Fonts. The Atkinson Hyperlegible fonts stored inside a page are moved to
     assets/fonts/, so a browser downloads them once for the whole site.
  2. Pictures. Chapter figures stored inside a chapter are moved to
     assets/img/<chapter>/, so a figure downloads only when its page opens.
     Nothing is recompressed: each file is the exact bytes from the page.
  3. Google Fonts. A page that fetches the fonts from Google is switched to
     the site's own copies.
  4. Theme. Every page gets the small script that keeps one Light, Dark or
     Auto choice for the whole site, whichever Theme button the reader uses.
  5. Headings. Every chapter page gets the small script that gives screen
     readers exactly one main heading on each page of the chapter.
  6. Share images. Each chapter gets its own title-card image for links shared
     in Teams, email or social media (assets/og/). New or renamed chapters need
     Pillow for this: python -m pip install pillow
  7. Structured data. Chapters, the three books and the homepage get the
     book and chapter details that search engines read.
  8. Search. The search index for the Search page is rebuilt from the three books
     (assets/search/).
  9. Logo. Every chapter's header gets the maple-leaf logo and the lettered
     title in place of the old "ON" square (pictures in assets/img/logo/).
 10. Sitemap. The Games page and last-updated dates are added to sitemap.xml
     (the dates come from Git; without Git this step is skipped).

It is safe to run again and again: pages that are already done are left alone.

Other ways to run it:

    python optimize_site.py --dry-run         show what would change, change nothing
    python optimize_site.py --fonts-only      move fonts, leave pictures inside the pages
    python optimize_site.py --prune           also delete files in assets/ that no page uses
    python optimize_site.py --embed Medical-Surgical_Nursing/Ch03_Fluids_Electrolytes_Acid_Base.html
                                              write a one-file copy (fonts and pictures
                                              back inside) to single_file/, for uploading
                                              a chapter somewhere on its own

The EHR simulators (ehrsim.html, ehrsim-fr.html, loyalist.html) and the games
are never touched. This script, _tools/ and single_file/ are not published.

To undo everything, restore the pages from Git (GitHub Desktop: discard changes).
"""
import argparse
import base64
import datetime
import html as htmlmod
import io
import json
import subprocess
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
MED_DIR = "Medical-Surgical_Nursing"       # the med-surg chapters, slide decks and PDFs (in the site folder until December 2026)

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
ASSET_URL_RE = re.compile(r"(?:\.\./)*assets/(?:fonts|img|og|search)/[A-Za-z0-9._/-]+\.(?:woff2|woff|ttf|otf|png|jpg|gif|webp|json)")


def pages():
    """Every page this script looks after, as paths with forward slashes."""
    found = sorted(glob.glob("*.html")) + sorted(glob.glob(MED_DIR + "/*.html")) + sorted(glob.glob("Survival_Math/*.html")) + sorted(glob.glob("Clinical_Nursing_Skills/*.html")) + sorted(glob.glob("games/*.html")) + sorted(glob.glob("games/*/index.html"))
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
    """Ch03_Fluids... -> ch03, SM01_... -> sm01, CNS01_... -> cns01, anything else -> its own name."""
    name = page.rsplit("/", 1)[-1].rsplit(".", 1)[0]
    m = re.match(r"(Ch\d+|SM[0-9A-Z]+|CNS\d+)_", name)
    base = m.group(1) if m else name
    folder = page.rsplit("/", 1)[0] if "/" in page else ""
    if folder == MED_DIR:        # these chapters keep the short names they had in the site folder (ch03, not medical-surgical-nursing-ch03)
        folder = ""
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


# Every kind of file a page can link to in assets/, for the "no longer used" check. It includes .svg (the logo, the
# book covers on the homepage and some figures), which ASSET_URL_RE leaves out because --embed cannot put one back in a page.
USED_ASSET_RE = re.compile(r"(?:\.\./)*assets/(?:fonts|img|og|search)/[A-Za-z0-9._/-]+\.[A-Za-z0-9]+")


def referenced_assets():
    used = set()
    for page in pages():
        with open(page, encoding="utf-8") as fh:
            text = fh.read()
        for m in USED_ASSET_RE.finditer(text.replace("\\/", "/")):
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
        if path.startswith((ASSETS + "/og/", ASSETS + "/search/")):
            return url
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


# ======================================================================== site-wide extras
# Everything below runs after the fonts and pictures step. Each step rewrites only its own marked block,
# so it is safe to run again after any chapter is rebuilt.

SITE = "https://opensourcenursing.ca"
LICENCE_URL = "https://creativecommons.org/licenses/by-nc-sa/4.0/"
OG_DIR = ASSETS + "/og"
SEARCH_DIR = ASSETS + "/search"
TOOLS_FONTS = "_tools/fonts"
OG_VERSION = "og3"
MED_BOOK = "Medical-Surgical Nursing: A Canadian Open Text"
SM_BOOK = "Survival Math: A Canadian Open Text"
CNS_BOOK = "Clinical Nursing Skills: A Canadian Open Text"
BOOK_FOLDERS = ("Survival_Math/", "Clinical_Nursing_Skills/")
BOOKS = {"med": (MED_BOOK, "/#medsurg"), "sm": (SM_BOOK, "/Survival_Math/"), "cns": (CNS_BOOK, "/Clinical_Nursing_Skills/")}

THEME_EARLY = '<script id="osn-theme-early">\n/* Site-wide theme (optimize_site.py): apply the reader\'s saved Light or Dark choice before the page is drawn. */\ntry{var osnT=localStorage.getItem("osn-theme");if(osnT==="light"||osnT==="dark")document.documentElement.setAttribute("data-theme",osnT);}catch(e){}\n</script>\n'

THEME_LATE = '<script id="osn-theme-sync">\n/* Site-wide theme (optimize_site.py). One Light, Dark or Auto choice for the whole site, kept in localStorage "osn-theme".\n   Chapters keep their own Theme button and storage: this script presses that button until the chapter matches the\n   site choice, then remembers any change the reader makes. Pages without their own theme code use the footer button. */\n(function(){\n  var KEY = "osn-theme", root = document.documentElement, ORDER = ["auto", "light", "dark"];\n  function saved(){ try { var t = localStorage.getItem(KEY); return ORDER.indexOf(t) < 0 ? null : t; } catch(e){ return null; } }\n  function save(t){ try { localStorage.setItem(KEY, t); } catch(e){} }\n  function current(){ var a = root.getAttribute("data-theme"); return a === "light" || a === "dark" ? a : "auto"; }\n  function apply(t){ if(t === "auto") root.removeAttribute("data-theme"); else root.setAttribute("data-theme", t); }\n  /* any later change, from any theme button on the page, becomes the site-wide choice */\n  function watch(){ new MutationObserver(function(){ save(current()); }).observe(root, {attributes: true, attributeFilter: ["data-theme"]}); }\n  var want = saved(), chapter = !!document.getElementById("data");\n  var btn = document.getElementById("themeBtn") || document.getElementById("theme-btn") || document.getElementById("theme");\n  if(chapter && (!btn || btn.hasAttribute("data-osn-theme"))){\n    btn = null;\n    var all = document.querySelectorAll("button");\n    for(var k = 0; k < all.length && !btn; k++){ if(/^Theme\\b/.test(all[k].textContent.trim())) btn = all[k]; }\n  }\n  if(chapter && (btn || document.querySelector("[data-th]"))){\n    /* a chapter: wait until its own code has finished setting up, then use its controls,\n       so its button label and its own storage stay right */\n    var sync = function(){\n      if(want && current() !== want){\n        for(var i = 0; btn && i < 3 && current() !== want; i++) btn.click();\n        var direct = document.querySelector(\'[data-th="\' + want + \'"]\');\n        if(direct && current() !== want) direct.click();\n        if(current() !== want) apply(want);\n      }\n      watch();\n    };\n    if(document.readyState === "complete") setTimeout(sync, 0);\n    else window.addEventListener("load", function(){ setTimeout(sync, 0); });\n  } else {\n    if(want) apply(want);\n    if(btn){\n      var label = function(){ var t = current(); btn.textContent = "Theme: " + t.charAt(0).toUpperCase() + t.slice(1); };\n      label();\n      btn.addEventListener("click", function(){ var t = ORDER[(ORDER.indexOf(current()) + 1) % 3]; apply(t); save(t); label(); });\n    }\n    watch();\n  }\n})();\n</script>\n'

ONE_H1 = """<script id="osn-one-h1">
/* One main heading for screen readers on every page of a chapter (optimize_site.py). When the page on screen has
   no main heading of its own, a hidden one with the chapter title is used; when it has one, the hidden one is
   switched off, so a screen reader never hears two. */
(function(){
  var main = document.querySelector("main"); if(!main) return;
  var D; try { D = JSON.parse(document.getElementById("data").textContent); } catch(e){ return; }
  var M = D.meta || {}, h = null;
  for(var n = document.body.firstElementChild; n; n = n.nextElementSibling){ if(n.tagName === "H1" && n !== main){ h = n; break; } }
  if(!h){
    h = document.createElement("h1");
    h.textContent = (M.label || ("Chapter " + M.chapter)) + ": " + M.title;
    h.style.cssText = "position:absolute!important;width:1px!important;height:1px!important;padding:0!important;margin:-1px!important;overflow:hidden!important;clip:rect(0,0,0,0)!important;white-space:nowrap!important;border:0!important";
    main.parentNode.insertBefore(h, main);
  }
  function shown(e){ return !e.closest("[data-osn-hid]") && e.getClientRects().length > 0; }
  function sync(){
    /* a chapter title shown as a main heading outside the page area (for example in the chapter menu) is a label */
    Array.prototype.forEach.call(document.querySelectorAll("h1"), function(e){ if(e !== h && !main.contains(e) && !e.hasAttribute("role")) e.setAttribute("role", "none"); });
    var own = Array.prototype.some.call(main.querySelectorAll("h1"), shown);
    if(h.hidden !== own) h.hidden = own;
  }
  new MutationObserver(sync).observe(main, {childList: true, subtree: true});
  window.addEventListener("hashchange", function(){ setTimeout(sync, 0); });
  sync();
})();
</script>
"""


def chapter_data(text):
    m = re.search(r'<script id="data" type="application/json">(.*?)</script>', text, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(1))
    except ValueError:
        return None


def kind_of(page):
    name = page.rsplit("/", 1)[-1]
    if re.match(r"Ch\d\d_", name):
        return "med"
    if page.startswith("Survival_Math/SM"):
        return "sm"
    if page.startswith("Clinical_Nursing_Skills/CNS"):
        return "cns"
    return "other"


def set_block(text, tag_id, block, where):
    """Put a <script>/<style> block with this id in the page, replacing an older copy if there is one."""
    pat = re.compile(r'<(script|style) id="%s"[^>]*>.*?</\1>\r?\n?' % re.escape(tag_id), re.S)
    m = pat.search(text)
    if m:
        return text[:m.start()] + block + text[m.end():]
    if where == "head-start":
        i = text.index(">", text.index("<meta charset")) + 1
        return text[:i] + "\n" + block.rstrip("\n") + text[i:]
    i = text.index("</head>") if where == "head-end" else text.rindex("</body>")
    return text[:i] + block + text[i:]


INLINE_TAGS = r"(?:a|abbr|b|cite|code|dfn|em|i|kbd|mark|q|s|small|span|strong|sub|sup|u|var|wbr)"


def plain(html_text):
    t = re.sub(r"<(script|style)\b.*?</\1>", " ", html_text or "", flags=re.S | re.I)
    t = re.sub(r"</?%s\b[^>]*>" % INLINE_TAGS, "", t, flags=re.I)   # K<sup>+</sup> stays K+, not K +
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", htmlmod.unescape(t)).strip()


def meta_content(text, attr, name):
    m = re.search(r'<meta %s="%s" content="([^"]*)"' % (attr, re.escape(name)), text)
    return htmlmod.unescape(m.group(1)) if m else ""


def canonical(text, page):
    m = re.search(r'<link rel="canonical" href="([^"]+)"', text)
    if m:
        return m.group(1)
    p = page[:-len("index.html")] if page.endswith("index.html") else page[:-5]
    return SITE + "/" + p


def author_obj(author):
    name, _, suffix = (author or "Andrew Lee, BEd, BN, MN, RN, CCN(C)").partition(",")
    o = {"@type": "Person", "name": name.strip()}
    if suffix.strip():
        o["honorificSuffix"] = suffix.strip()
    return o


# ---------------------------------------------------------------- structured data (JSON-LD)
def jsonld_for(page, text):
    kind = kind_of(page)
    org = {"@type": "Organization", "name": "Open Source Nursing", "url": SITE + "/"}
    if kind in BOOKS:
        D = chapter_data(text)
        if not D:
            return None
        M = D.get("meta", {})
        label = M.get("label") or ("Chapter %s" % M.get("chapter", ""))
        book_name = M.get("book") or BOOKS[kind][0]
        book_url = SITE + BOOKS[kind][1]
        obj = {
            "@context": "https://schema.org",
            "@type": ["Chapter", "LearningResource"],
            "name": "%s: %s" % (label, M.get("title", "")),
            "url": canonical(text, page),
            "description": meta_content(text, "name", "description"),
            "inLanguage": "en-CA",
            "isAccessibleForFree": True,
            "license": LICENCE_URL,
            "learningResourceType": "Textbook chapter",
            "educationalLevel": "Practical nursing and registered nursing students",
            "author": author_obj(M.get("author")),
            "publisher": org,
            "isPartOf": {"@type": "Book", "name": book_name, "url": book_url, "bookEdition": "First Edition",
                         "inLanguage": "en-CA", "license": LICENCE_URL},
        }
        if str(M.get("chapter", "")).isdigit():
            obj["position"] = int(M["chapter"])
        img = meta_content(text, "property", "og:image")
        if img:
            obj["image"] = img
        return obj
    if page == "index.html":
        return {"@context": "https://schema.org", "@graph": [
            {"@type": "WebSite", "name": "OpenSourceNursing.ca", "url": SITE + "/", "inLanguage": "en-CA",
             "publisher": org,
             "potentialAction": {"@type": "SearchAction", "target": SITE + "/search?q={search_term_string}",
                                 "query-input": "required name=search_term_string"}},
            {"@type": "Book", "name": MED_BOOK, "url": SITE + "/#medsurg", "bookEdition": "First Edition",
             "inLanguage": "en-CA", "isAccessibleForFree": True, "license": LICENCE_URL,
             "author": author_obj(None), "publisher": org,
             "description": "A free adult medical-surgical nursing textbook written for Canadian practice, with a PowerPoint lecture deck and review questions for every chapter."},
            {"@type": "Book", "name": SM_BOOK, "url": SITE + "/Survival_Math/", "bookEdition": "First Edition",
             "inLanguage": "en-CA", "isAccessibleForFree": True, "license": LICENCE_URL,
             "author": author_obj(None), "publisher": org,
             "description": "Medication math for nursing students, one calculator formula at a time."},
            {"@type": "Book", "name": CNS_BOOK, "url": SITE + "/Clinical_Nursing_Skills/", "bookEdition": "First Edition",
             "inLanguage": "en-CA", "isAccessibleForFree": True, "license": LICENCE_URL,
             "author": author_obj(None), "publisher": org,
             "description": "167 clinical skills for Canadian RPN and RN students, with the reason and the evidence for every step."},
        ]}
    if page in ("Survival_Math/index.html", "Clinical_Nursing_Skills/index.html"):
        name, where = BOOKS["sm" if page.startswith("Survival") else "cns"]
        return {"@context": "https://schema.org", "@type": ["Book", "LearningResource"], "name": name,
                "url": SITE + where, "bookEdition": "First Edition", "inLanguage": "en-CA",
                "isAccessibleForFree": True, "license": LICENCE_URL, "author": author_obj(None), "publisher": org,
                "description": meta_content(text, "name", "description"),
                "educationalLevel": "Practical nursing and registered nursing students"}
    return None


# ---------------------------------------------------------------- share images for each chapter
def og_fonts():
    b = os.path.join(TOOLS_FONTS, "AtkinsonHyperlegibleNext-Bold-latin.ttf")
    r = os.path.join(TOOLS_FONTS, "AtkinsonHyperlegibleNext-Regular-latin.ttf")
    return (b, r) if os.path.exists(b) and os.path.exists(r) else None


def draw_og(kicker, label, title, footer, fonts):
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1200, 630
    bg, red, white, sub = "#1E3A5F", "#B3261E", "#FFFFFF", "#D3DCE8"
    bold, reg = fonts
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    d.rectangle((0, H - 14, W, H), fill=red)
    mark = Image.open("_tools/logo/mark-on-navy-smooth.png").convert("RGBA")
    mark = mark.resize((144, round(144 * mark.height / mark.width)), Image.LANCZOS)
    name = Image.open("_tools/logo/title-on-navy-smooth.png").convert("RGBA")
    name = name.resize((570, round(570 * name.height / name.width)), Image.LANCZOS)
    im.paste(mark, (66, 40), mark)
    im.paste(name, (232, 80), name)
    d.text((72, 196), kicker.upper(), font=ImageFont.truetype(bold, 24), fill="#F28B82")
    y = 240
    if label:
        d.text((72, y), label, font=ImageFont.truetype(bold, 40), fill=sub)
        y += 58
    size = 66
    while True:
        ft = ImageFont.truetype(bold, size)
        lines, cur = [], ""
        for word in title.split():
            t = (cur + " " + word).strip()
            if d.textlength(t, font=ft) <= W - 144:
                cur = t
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
        lh = int(size * 1.16)
        if (len(lines) <= 3 and y + lh * len(lines) <= H - 140) or size <= 30:
            break
        size -= 4
    for ln in lines:
        d.text((72, y), ln, font=ft, fill=white)
        y += lh
    d.rounded_rectangle((72, y + 14, 168, y + 22), radius=4, fill="#E5534A")
    d.text((72, H - 84), footer, font=ImageFont.truetype(reg, 26), fill=sub)
    buf = io.BytesIO()
    im.save(buf, "PNG")
    return buf.getvalue()


def share_image(page, text, dry, state):
    """Give a chapter its own share image (title card). Returns a note or None."""
    kind = kind_of(page)
    D = chapter_data(text) if kind in BOOKS else None
    if not D:
        return text, None
    M = D.get("meta", {})
    label = M.get("label") or ("Chapter %s" % M.get("chapter", ""))
    kicker = M.get("book") or BOOKS[kind][0]
    title = M.get("title", "")
    key = "|".join([OG_VERSION, kicker, label, title])
    name = "%s-%s.png" % (page_slug(page), hashlib.sha1(key.encode("utf-8")).hexdigest()[:8])
    path = OG_DIR + "/" + name
    if not os.path.exists(path):
        if state.get("no_pil"):
            return text, None
        fonts = og_fonts()
        try:
            data = draw_og(kicker, label, title, "Free open textbook chapter · CC BY-NC-SA 4.0", fonts) if fonts else None
        except ImportError:
            data = None
        if not data:
            state["no_pil"] = True
            return text, None
        if not dry:
            os.makedirs(OG_DIR, exist_ok=True)
            with open(path, "wb") as fh:
                fh.write(data)
    url = SITE + "/" + path
    alt = htmlmod.escape("%s: %s, from %s. OpenSourceNursing.ca" % (label, title, kicker), quote=True)
    new = text
    for attr, nm, val in [("property", "og:image", url), ("name", "twitter:image", url), ("property", "og:image:alt", alt)]:
        new = re.sub(r'(<meta %s="%s" content=")[^"]*(")' % (attr, re.escape(nm)), lambda m: m.group(1) + val + m.group(2), new, count=1)
    return new, ("share image" if new != text else None)


# ---------------------------------------------------------------- search index
def search_entries():
    out = []
    for page in sorted(glob.glob(MED_DIR + "/Ch[0-9][0-9]_*.html")) + sorted(glob.glob("Survival_Math/S*.html")) + sorted(glob.glob("Clinical_Nursing_Skills/CNS*.html")):
        page = page.replace("\\", "/")
        if any(p in page for p in SKIP_PARTS):
            continue
        with open(page, encoding="utf-8") as fh:
            text = fh.read()
        url = page[:-5]
        kind = kind_of(page)
        book = {"med": "m", "cns": "c"}.get(kind, "s")
        D = chapter_data(text)
        if not D:
            m = re.search(r"<main\b[^>]*>(.*?)</main>", text, re.S)
            title = re.search(r"<title>(.*?)</title>", text, re.S)
            if m and title:
                head = htmlmod.unescape(title.group(1)).split(" · ")[0].strip()
                out.append({"b": book, "f": url, "c": "Survival Math", "t": "Back of the book", "p": "", "h": head,
                            "x": plain(m.group(1))})
            continue
        M = D.get("meta", {})
        c = ("Ch. %s" % M.get("chapter")) if kind == "med" else ("Survival Math " + (M.get("label") or "Ch. %s" % M.get("chapter")).replace("Chapter", "Ch."))
        if kind == "cns":
            c = "Clinical Skills Ch. %s" % M.get("chapter")
        for p in D.get("pages", []):
            k = p.get("kind")
            if k == "text":
                x = plain(p.get("html"))
            elif k == "case":
                x = plain((p.get("case") or "") + " " + (p.get("html") or ""))
            elif k == "terms":
                x = " ".join("%s: %s" % (t.get("t", ""), t.get("d", "")) for t in D.get("terms", []))
            else:
                continue
            if len(x) < 20:
                continue
            out.append({"b": book, "f": url, "c": c, "t": M.get("title", ""), "p": p.get("id", ""),
                        "h": plain(p.get("title", "")), "x": x})
    return out


def build_search(dry):
    if not os.path.exists("search.html"):
        return None
    entries = search_entries()
    data = json.dumps({"v": 1, "pages": entries}, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    name = "search-%s.json" % hashlib.sha1(data).hexdigest()[:10]
    path = SEARCH_DIR + "/" + name
    with open("search.html", encoding="utf-8", newline="") as fh:
        text = fh.read()
    new = re.sub(r'data-index="[^"]*"', 'data-index="%s"' % path, text, count=1)
    if dry:
        return "search index: %d pages (%d KB)%s" % (len(entries), len(data) // 1024, "" if new == text else ", would update")
    if not os.path.exists(path):
        os.makedirs(SEARCH_DIR, exist_ok=True)
        with open(path, "wb") as fh:
            fh.write(data)
    if new != text:
        with open("search.html", "w", encoding="utf-8", newline="") as fh:
            fh.write(new)
    # Each rebuild gets a new file name, so delete the older indexes: at about 6 MB each they would all be published.
    for old in glob.glob(SEARCH_DIR + "/search-*.json"):
        if os.path.basename(old) != name:
            os.remove(old)
    if new != text:
        return "search index rebuilt: %d pages (%d KB before compression)" % (len(entries), len(data) // 1024)
    return None


# ---------------------------------------------------------------- sitemap
def git_date(path):
    """The day the file was last committed, today if it has changes not yet committed, or None without Git."""
    try:
        dirty = subprocess.run(["git", "status", "--porcelain", "--", path], capture_output=True, text=True, timeout=20)
        if dirty.returncode != 0:
            return None
        if dirty.stdout.strip():
            return datetime.date.today().isoformat()
        log = subprocess.run(["git", "log", "-1", "--format=%cs", "--", path], capture_output=True, text=True, timeout=20)
        return log.stdout.strip() or datetime.date.today().isoformat()
    except (OSError, subprocess.SubprocessError):
        return None


def loc_file(loc):
    p = loc.replace(SITE, "").lstrip("/")
    if p == "" or p.endswith("/"):
        return p + "index.html"
    return p if p.endswith(".html") else p + ".html"


def update_sitemap(dry):
    if not os.path.exists("sitemap.xml"):
        return None
    with open("sitemap.xml", encoding="utf-8", newline="") as fh:
        text = fh.read()
    new = text
    if os.path.exists("games/index.html") and "<loc>%s/games/</loc>" % SITE not in new:
        new = new.replace("  <url><loc>%s/games/critical-cues/</loc>" % SITE,
                          "  <url><loc>%s/games/</loc></url>\n  <url><loc>%s/games/critical-cues/</loc>" % (SITE, SITE), 1)
    if os.path.exists("games/anatomy-cards.html") and "<loc>%s/games/anatomy-cards</loc>" % SITE not in new:
        new = new.replace("  <url><loc>%s/games/rosies-rounds/</loc>" % SITE,
                          "  <url><loc>%s/games/anatomy-cards</loc></url>\n  <url><loc>%s/games/rosies-rounds/</loc>" % (SITE, SITE), 1)
    if git_date("sitemap.xml") is None:
        note = "sitemap: Git not found, so last-updated dates were not added"
    else:
        def fix(m):
            loc = m.group(1)
            f = loc_file(loc)
            day = git_date(f) if os.path.exists(f) else None
            return "<url><loc>%s</loc>%s</url>" % (loc, "<lastmod>%s</lastmod>" % day if day else "")
        new = re.sub(r"<url><loc>([^<]+)</loc>(?:<lastmod>[^<]*</lastmod>)?</url>", fix, new)
        note = None
    if new != text:
        if not dry:
            with open("sitemap.xml", "w", encoding="utf-8", newline="") as fh:
                fh.write(new)
        return "sitemap updated"
    return note



# ---------------------------------------------------------------- accessibility fixes (from axe-core checks, December 2026)
NAMES = '<script id="osn-names">\n/* Spoken names that match the words on screen (WCAG 2.5.3 Label in Name), added by optimize_site.py.\n   Voice control users say what they see ("click Theme"), so a button or link whose hidden name\n   (aria-label) leaves out its visible words cannot be reached that way. Such controls are named by their own\n   words instead, including when a chapter changes a name later (a flipped flash card, a new theme, a score). */\n(function(){\n  "use strict";\n  function words(s){ return String(s || "").toLowerCase().replace(/[^0-9a-z\\u00c0-\\u024f]+/g, " ").trim(); }\n  function shows(c){ var cs = getComputedStyle(c); return cs.display !== "none" && cs.visibility !== "hidden"; }\n  /* the words on screen, joined the way checkers join them */\n  function seen(el){\n    var t = "";\n    (function walk(n){\n      for(var c = n.firstChild; c; c = c.nextSibling){\n        if(c.nodeType === 3) t += c.data;\n        else if(c.nodeType === 1 && shows(c)) walk(c);\n      }\n    })(el);\n    return t.replace(/\\s+/g, " ").trim();\n  }\n  function hasText(n){ return /[0-9A-Za-z\\u00c0-\\u024f]/.test(n.textContent || ""); }\n  /* put a space between pieces of text that sit side by side, so "Term" + "abscess" is read as two words */\n  function spaceOut(el){\n    for(var c = el.firstChild; c; c = c.nextSibling){\n      var nx = c.nextSibling;\n      if(c.nodeType === 1) spaceOut(c);\n      if(!nx || (c.nodeType !== 1 && nx.nodeType !== 1)) continue;\n      if(!(c.textContent || "").trim() || !(nx.textContent || "").trim()) continue;\n      if(/\\s$/.test(c.textContent) || /^\\s/.test(nx.textContent)) continue;\n      el.insertBefore(document.createTextNode(" "), nx);\n    }\n  }\n  function fix(el){\n    var label = el.getAttribute("aria-label");\n    if(label === null) return;\n    var v = seen(el);\n    if(!v || words(label).indexOf(words(v)) >= 0) return;\n    var header = el.closest("header, .osn-header");\n    /* a short logo such as "ON" that repeats a link beside it: hide the copy from assistive technology */\n    if(v.length <= 3 && header){\n      var links = header.querySelectorAll("a[href]");\n      for(var i = 0; i < links.length; i++){\n        if(links[i] !== el && links[i].getAttribute("href") === el.getAttribute("href") && seen(links[i]).length > 3){\n          el.removeAttribute("aria-label"); el.setAttribute("aria-hidden", "true"); el.setAttribute("tabindex", "-1");\n          return;\n        }\n      }\n      el.setAttribute("aria-label", v + ": " + label);\n      return;\n    }\n    /* everything else is named by its own words: hidden words that are shown on screen are read out too */\n    el.removeAttribute("aria-label");\n    var hidden = el.querySelectorAll(\'[aria-hidden="true"]\');\n    for(var j = 0; j < hidden.length; j++){ if(hasText(hidden[j]) && shows(hidden[j])) hidden[j].removeAttribute("aria-hidden"); }\n    spaceOut(el);\n  }\n  /* only controls whose name comes from their words: links, buttons and their look-alikes */\n  var CONTROLS = \'a[href][aria-label], button[aria-label], summary[aria-label], [role="button"][aria-label], [role="link"][aria-label], [role="tab"][aria-label], [role="menuitem"][aria-label], [role="option"][aria-label]\';\n  function scan(root){\n    if(root.nodeType !== 1) return;\n    var list = root.querySelectorAll(CONTROLS);\n    for(var i = 0; i < list.length; i++) fix(list[i]);\n  }\n  var queued = false;\n  function soon(){ if(queued) return; queued = true; setTimeout(function(){ queued = false; scan(document.body); }, 0); }\n  new MutationObserver(soon).observe(document.body, {subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ["aria-label"]});\n  if(document.readyState === "complete") scan(document.body); else window.addEventListener("load", function(){ scan(document.body); });\n  scan(document.body);\n})();\n</script>\n'

# Colour fixes for single chapters. Keyed by the start of the file name, so they still apply after a chapter is rebuilt
# (where they are harmless if the chapter no longer needs them).
A11Y_CSS = {
    # links and "Core" tags used a grey of 4.25:1 (light) and 4.26:1 (dark); these are 5.4:1 and 5.4:1
    "Ch28_": (':root{--line-strong:#56657A}html[data-theme="dark"]{--line-strong:#929DAC}'
              '@media (prefers-color-scheme:dark){html:not([data-theme="light"]){--line-strong:#929DAC}}'),
    # with Dark picked, the outline "Try again" buttons took the filled buttons' dark text (1.1:1); give them their own colour back
    "Ch08_": ':root[data-theme="dark"] .btn.ghost:not([aria-pressed="true"]){color:var(--ink)}',
    "Ch21_": ':root[data-theme="dark"] .btn.secondary:not([aria-pressed="true"]){color:var(--accent)}',
    # the Clinical Safety box label was 4.31:1 on its tinted box; this is 5.2:1 (light theme only)
    "Ch36_": (':root[data-theme="light"] .box-clinical-safety > .box-type{color:#A14A08}'
              '@media (prefers-color-scheme:light){:root:not([data-theme="dark"]) .box-clinical-safety > .box-type{color:#A14A08}}'
              '@media (prefers-color-scheme:no-preference){:root:not([data-theme="dark"]) .box-clinical-safety > .box-type{color:#A14A08}}'),
}
# The small red label above Survival Math titles needs its lighter red in dark mode on every Survival Math page.
# The "Show figure text" panel under each Survival Math figure (added by sm_figure_text below) is styled here too.
SM_CSS = ('.sm-figtext{margin:.55rem 0 0;max-width:44rem}'
          '.sm-figtext summary{display:inline-flex;align-items:center;min-height:44px;cursor:pointer;font-weight:700;font-size:.95rem;color:var(--accent)}'
          '.sm-figtext p{margin:.3rem 0 0;font-size:1rem;line-height:1.55;color:var(--ink)}'
          '@media print{.sm-figtext{display:none}}'
          ':root[data-theme="dark"] main .osn-open p.osn-kicker{color:#F28B82!important}'
          '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) main .osn-open p.osn-kicker{color:#F28B82!important}}')


def css_rules(css):
    """Top-level CSS rules as (prelude, body) pairs; comments and whitespace are skipped."""
    out, i, n = [], 0, len(css)
    while i < n:
        if css.startswith("/*", i):
            j = css.find("*/", i)
            i = n if j < 0 else j + 2
            continue
        if css[i].isspace():
            i += 1
            continue
        b = css.find("{", i)
        if b < 0:
            break
        depth, j = 0, b
        while j < n:
            if css[j] == "{":
                depth += 1
            elif css[j] == "}":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        out.append((css[i:b].strip(), css[b + 1:j]))
        i = j + 1
    return out


def chapter_auto_dark(text):
    """Some chapters only turn dark when the reader picks Dark. Make their Auto setting follow a dark device too,
    by repeating their own dark rules for 'device is dark and the reader has not picked Light'."""
    skip = ("osn-chapter-auto-dark", "osn-a11y-fixes", "osn-local-fonts", "osn-auto-dark")
    blocks = []
    for m in re.finditer(r"<style([^>]*)>(.*?)</style>", text, re.S):
        sid = re.search(r'id="([^"]+)"', m.group(1))
        css = m.group(2)
        if (sid and sid.group(1) in skip) or "prefers-color-scheme" in css or 'data-theme="dark"' not in css:
            continue
        blocks.append(css)
    rules = []
    for pre, body in css_rules("\n".join(blocks)):
        if pre.startswith("@") or 'data-theme="dark"' not in pre:
            continue
        sels = []
        for sel in pre.split(","):
            sel = sel.strip()
            if 'data-theme="dark"' not in sel:
                continue
            sel = sel.replace('html[data-theme="dark"]', 'html:not([data-theme="light"])')
            sel = sel.replace(':root[data-theme="dark"]', ':root:not([data-theme="light"])')
            sel = re.sub(r'(?<![\w\])])\[data-theme="dark"\]', ':root:not([data-theme="light"])', sel)
            sels.append(sel)
        if sels:
            rules.append(",".join(sels) + "{" + body.strip() + "}")
    if not rules:
        return None
    return ('<style id="osn-chapter-auto-dark">\n/* Auto follows a dark device (optimize_site.py): this chapter\'s own dark colours, repeated */\n'
            "@media (prefers-color-scheme:dark){\n" + "\n".join(rules) + "\n}\n</style>\n")


SM_FIG = re.compile(r'(<figure class=\\"sm-fig\\"><img [^>]*?alt=\\"(.*?)\\"[^>]*>(?:<figcaption>.*?<\\/figcaption>))(?!<details)', re.S)


def sm_figure_text(text):
    """Survival Math figures carry their labels as lettering in the picture, which is small on a phone.
    Put a "Show figure text" panel under each one that opens the figure's full text description."""
    def add(m):
        return (m.group(1) + '<details class=\\"sm-figtext\\"><summary>Show figure text<\\/summary><p>'
                + m.group(2) + '<\\/p><\\/details>')
    return SM_FIG.sub(add, text)


def a11y_css(page):
    name = page.rsplit("/", 1)[-1]
    parts = [css for key, css in A11Y_CSS.items() if name.startswith(key)]
    if page.startswith("Survival_Math/") or page in ("Clinical_Nursing_Skills/index.html", "Clinical_Nursing_Skills/reference.html"):
        parts.append(SM_CSS)
    if not parts:
        return None
    return '<style id="osn-a11y-fixes">\n/* Colour contrast fixes found by axe-core (optimize_site.py) */\n' + "\n".join(parts) + "\n</style>\n"

# ---------------------------------------------------------------- header logo in the chapters
LOGO_DIR = IMG_DIR + "/logo"
LOGO_CSS = """/* Header logo (optimize_site.py), drawn by _tools/make_logo_files.py. The title has a light and a dark version. */
html body .osn-header [class*="crest"]{display:block!important;flex:none;width:auto!important;height:auto!important;min-width:0!important;padding:0!important;background:none!important;border:0!important;border-radius:0!important;box-shadow:none!important}
.osn-logo-mark{display:block;height:54px;width:auto;max-width:none;margin:0;border:0;border-radius:0;background:none}
.osn-logo-title{display:block;width:304px;max-width:100%;height:auto;margin:0;border:0;border-radius:0;background:none}
.osn-logo-title.on-dark{display:none}
html[data-theme="dark"] .osn-logo-title.on-dark{display:block}
html[data-theme="dark"] .osn-logo-title.on-light{display:none}
@media (prefers-color-scheme:dark){html:not([data-theme="light"]) .osn-logo-title.on-dark{display:block}html:not([data-theme="light"]) .osn-logo-title.on-light{display:none}}
@media (max-width:700px){.osn-logo-mark{height:42px}.osn-logo-title{width:min(228px,50vw)}}
@media print{html .osn-logo-title.on-dark{display:none!important}html .osn-logo-title.on-light{display:block!important}}
"""
CREST_RE = re.compile(r'(<(a|span|div)\b[^>]*class="[^"]*crest[^"]*"[^>]*>)\s*ON\s*(</\2>)')


def header_logo(page, text):
    """Swap the old "ON" square and typed site name in a chapter's header for the logo pictures."""
    m = CREST_RE.search(text)
    if m:
        pre = rel_prefix(page)

        def img(kind, cls, alt):
            path = sorted(glob.glob("%s/osn-%s-*.svg" % (LOGO_DIR, kind)))[-1].replace("\\", "/")
            w, h = map(int, re.search(r'width="(\d+)" height="(\d+)"', open(path, encoding="utf-8").read()).groups())
            return '<img class="%s" src="%s%s" width="%d" height="%d" alt="%s">' % (cls, pre, path, w, h, alt)
        name = img("title-light", "osn-logo-title on-light", "OpenSourceNursing.ca") + img("title-dark", "osn-logo-title on-dark", "OpenSourceNursing.ca")
        head, tail = text[:m.start()], text[m.end():]
        tail = re.sub(r">OpenSourceNursing\.ca(</\w+>)(?:<br>)?", lambda t: ">" + name + t.group(1), tail, count=1)
        text = head + m.group(1) + img("mark", "osn-logo-mark", "") + m.group(3) + tail
    if 'class="osn-logo-mark"' in text:
        text = set_block(text, "osn-logo", '<style id="osn-logo">\n' + LOGO_CSS + "</style>\n", "head-end")
    return text


# ---------------------------------------------------------------- link style and the Home label
def plain_links(text):
    """Links inside text are underlined. Chapters are built with a box around each link, which breaks in two when a
    long link wraps; this swaps the box for an underline. Also names the link to the homepage "Home" everywhere."""
    text = re.sub(r"\{display:inline;padding:0 \.42em;border:1\.5px solid currentColor;[^}]*\}",
                  "{font-weight:600;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px;overflow-wrap:anywhere}", text)
    text = text.replace("body a.mail:hover{text-decoration:none;", "body a.mail:hover{text-decoration-thickness:2px;")
    text = text.replace("/* ==== Links as buttons ==== */", "/* ==== Links in text: underlined (optimize_site.py) ==== */")
    return text.replace(">Platform Home<", ">Home<")


# ---------------------------------------------------------------- one side menu, and the folded "How to use this chapter"
SIDE_CSS = r'''/* ==== One side menu for every chapter (optimize_site.py) ==== */
#side.osn-side{--sm-ink:#1F2933;--sm-title:#1E3A5F;--sm-mute:#536070;--sm-line:#66768A;--sm-track:#D5DCE4;--sm-cur:#E3EAF3;--sm-red:#B3261E;--sm-field:#FFFFFF;--sm-bg:#FFFFFF}
html[data-theme="dark"] #side.osn-side{--sm-ink:#E6EBF1;--sm-title:#E6EBF1;--sm-mute:#A9B5C4;--sm-line:#8A9BB0;--sm-track:#3A4757;--sm-cur:#2A394B;--sm-red:#F07B72;--sm-field:#0F1722;--sm-bg:#16202C;color-scheme:dark}
@media (prefers-color-scheme:dark){html:not([data-theme="light"]) #side.osn-side{--sm-ink:#E6EBF1;--sm-title:#E6EBF1;--sm-mute:#A9B5C4;--sm-line:#8A9BB0;--sm-track:#3A4757;--sm-cur:#2A394B;--sm-red:#F07B72;--sm-field:#0F1722;--sm-bg:#16202C;color-scheme:dark}}
html body #side.osn-side{background:var(--sm-bg)!important}
html body #side.osn-side .brand{margin:0!important;padding:0!important;border:0!important}
html body #side.osn-side .portal-nav-row{display:flex!important;gap:8px!important;margin:0 0 14px!important;padding:0!important;border:0!important;background:none!important}
html body #side.osn-side .portal-nav-row a{flex:1 1 0!important;display:inline-flex!important;align-items:center!important;justify-content:center!important;min-height:40px!important;margin:0!important;padding:6px 10px!important;border:1.5px solid var(--sm-line)!important;border-radius:6px!important;background:transparent!important;color:var(--sm-title)!important;font-size:14px!important;font-weight:700!important;line-height:1.2!important;letter-spacing:0!important;text-transform:none!important;text-decoration:none!important;white-space:nowrap}
html body #side.osn-side .portal-nav-row a:hover{background:var(--sm-cur)!important}
html body #side.osn-side .osn-s-book{display:none!important}
html body #side.osn-side .osn-s-chap{display:block!important;margin:0 0 10px!important;padding:0!important;border:0!important;background:none!important;color:var(--sm-title)!important;font-family:inherit!important;font-size:17px!important;font-weight:700!important;font-style:normal!important;line-height:1.3!important;letter-spacing:0!important;text-transform:none!important}
html body #side.osn-side .osn-s-old{position:absolute!important;width:1px!important;height:1px!important;min-height:0!important;margin:-1px!important;padding:0!important;border:0!important;overflow:hidden!important;clip-path:inset(50%)!important;white-space:nowrap!important}
.osn-s-prog{margin:0 0 14px;font-size:13.5px;line-height:1.4;color:var(--sm-mute)}
.osn-s-track{display:block;height:8px;margin:0 0 6px;border-radius:4px;background:var(--sm-track);overflow:hidden}
.osn-s-track i{display:block;height:100%;width:0;border-radius:4px;background:#2E8B57}
html body #side.osn-side label[for="q"]:not(.osn-s-old){position:static!important;display:block!important;width:auto!important;height:auto!important;clip:auto!important;clip-path:none!important;overflow:visible!important;margin:0 0 5px!important;padding:0!important;color:var(--sm-title)!important;font-size:14px!important;font-weight:700!important;font-style:normal!important;line-height:1.3!important;letter-spacing:0!important;text-transform:none!important}
html body #side.osn-side #q{display:block!important;width:100%!important;min-height:44px!important;margin:0!important;padding:8px 12px!important;border:1.5px solid var(--sm-line)!important;border-radius:6px!important;background:var(--sm-field)!important;color:var(--sm-ink)!important;font-size:15px;font-weight:400!important}
html body #side.osn-side #toc h2,html body #side.osn-side #toc h3,html body #side.osn-side #toc .toc-h{margin:18px 0 4px!important;padding:0 10px!important;border:0!important;background:none!important;color:var(--sm-mute)!important;font-family:inherit!important;font-size:13px!important;font-weight:700!important;line-height:1.3!important;letter-spacing:0!important;text-transform:none!important}
html body #side.osn-side #toc ul,html body #side.osn-side #toc ol{list-style:none!important;margin:0!important;padding:0!important}
html body #side.osn-side #toc li{margin:0!important;padding:0!important;border:0!important}
html body #side.osn-side #toc a{display:flex!important;align-items:baseline!important;justify-content:space-between!important;gap:8px!important;margin:0!important;padding:6px 10px!important;border:0!important;border-left:4px solid transparent!important;border-radius:0 6px 6px 0!important;background:transparent!important;box-shadow:none!important;color:var(--sm-ink)!important;font-size:15px!important;font-weight:400!important;line-height:1.35!important;text-decoration:none!important}
html body #side.osn-side #toc a:hover{background:var(--sm-cur)!important}
html body #side.osn-side #toc a[aria-current="page"]{border-left-color:var(--sm-red)!important;background:var(--sm-cur)!important;color:var(--sm-title)!important;font-weight:700!important}
html body #side.osn-side #toc a>span{color:inherit!important}
html body #side.osn-side #toc a>span:first-child:not([aria-hidden]){flex:1 1 auto}
html body #side.osn-side #toc a>[aria-hidden]:first-child{order:2}
html body #side.osn-side #toc a>[aria-hidden]:first-child+span{flex:1 1 auto}
html body #side.osn-side #toc a>span+span:not([aria-hidden]+span){flex:none;font-size:13px!important;font-weight:400!important}
html body #side.osn-side .theme:has([data-th]){display:none!important} /* chapter 2: the one Theme button below works these */
html body #side.osn-side [data-osn-theme],html body #side.osn-side .theme-row button,html body #side.osn-side .theme button,html body #side.osn-side .side-foot button,html body #side.osn-side>button{min-height:44px!important;border:1.5px solid var(--sm-line)!important;border-radius:6px!important;font-size:14px!important;font-weight:700!important}
html body #side.osn-side>button,html body #side.osn-side .theme-row>button:only-of-type,html body #side.osn-side .theme>button:only-of-type,html body #side.osn-side .side-foot>button:only-of-type{display:block!important;width:100%!important;background:transparent!important;color:var(--sm-title)!important}
/* search results under the box (chapters 5, 9 and 26) */
.osn-hits p{margin:8px 0 0!important;font-size:13.5px!important;color:var(--sm-mute)}
.osn-hits p:empty{display:none}
.osn-hits ul{list-style:none;margin:6px 0 0;padding:0;max-height:18rem;overflow:auto}
.osn-hits li{margin:0 0 6px;padding:0}
.osn-hits a{display:block;padding:8px 10px;border:1px solid var(--sm-line);border-radius:6px;background:var(--sm-field);color:var(--sm-ink);font-size:13.5px;line-height:1.4;text-decoration:none;overflow-wrap:anywhere}
.osn-hits a:hover{background:var(--sm-cur)}
.osn-hits a strong{display:block;color:var(--sm-title);font-size:14px}
@media (pointer:coarse){html body #side.osn-side .portal-nav-row a{min-height:44px!important}html body #side.osn-side #toc a{padding-top:10px!important;padding-bottom:10px!important}html body #side.osn-side #q{font-size:16px!important}}
/* How to use this chapter: folded until it is needed */
main .osn-open details.osn-howto{margin:1.4rem 0 0}
main .osn-open details.osn-howto>summary{color:var(--osn-hdr-title,#1E3A5F);font-size:.95rem}
main .osn-open details.osn-howto>ul.osn-how{margin-top:.9rem!important}
'''
SIDE_JS = r'''/* One side menu for every chapter (optimize_site.py). Each chapter was built with its own menu markup; this names the
   parts so one style fits them all, and draws one progress bar from the chapter's own "1 of 19 pages read" line.
   The chapter's own line is only hidden from view, so its code and its screen-reader announcements still work. */
(function(){
  var side = document.getElementById("side"), q = document.getElementById("q"), toc = document.getElementById("toc");
  if(!side || !q || !toc) return;
  var parts = [], kids = side.children, i, e;
  for(i = 0; i < kids.length; i++){
    e = kids[i];
    if(e === toc || e === q || e.contains(q) || e.tagName === "LABEL") break;
    if(!e.classList.contains("portal-nav-row")) parts.push(e);
  }
  /* one chapter keeps the book and chapter names together in a box */
  if(parts.length && parts[0].classList.contains("brand") && parts[0].children.length === 2)
    parts = [parts[0].children[0], parts[0].children[1]].concat(parts.slice(1));
  if(parts.length < 3) return;
  var olds = parts.slice(2);
  function read(){
    var t = olds.map(function(o){ return o.textContent; }).join(" ");
    return { p: /(\d+) of (\d+) pages/.exec(t), q: /(\d+) of (\d+) questions/.exec(t) };
  }
  var box = document.createElement("div");
  box.className = "osn-s-prog"; box.setAttribute("aria-hidden", "true");
  box.innerHTML = '<span class="osn-s-track"><i></i></span><span></span>';
  function draw(){
    var r = read(); if(!r.p) return false;
    box.querySelector("i").style.width = (100 * r.p[1] / r.p[2]) + "%";
    box.lastChild.textContent = r.p[0] + " read" + (r.q ? " \u00b7 " + r.q[1] + " of " + r.q[2] + " correct" : "");
    return true;
  }
  function start(){
    if(!draw()) return false;   /* no progress line yet, or wording this does not know: leave the menu as it was */
    parts[0].classList.add("osn-s-book"); parts[1].classList.add("osn-s-chap");
    olds.forEach(function(o){ o.classList.add("osn-s-old"); });
    q.parentNode === side ? side.insertBefore(box, olds[0]) : olds[0].parentNode.insertBefore(box, olds[0]);
    side.classList.add("osn-side");
    var mo = new MutationObserver(draw);
    olds.forEach(function(o){ mo.observe(o, {childList: true, characterData: true, subtree: true}); });
    return true;
  }
  if(!start()) window.addEventListener("load", function(){ setTimeout(start, 0); });
})();
'''


def side_menu(text):
    """Give every chapter the same side menu, and fold "How to use this chapter" on its opening page."""
    if 'id="side"' not in text:
        return text
    text = set_block(text, "osn-side-style", '<style id="osn-side-style">\n' + SIDE_CSS + "</style>\n", "head-end")
    text = set_block(text, "osn-side-menu", '<script id="osn-side-menu">\n' + SIDE_JS + "</script>\n", "body-end")
    head = '<h2 class="osn-h2">How to use this chapter</h2><ul class="osn-how">'
    if text.count(head) == 1:
        i = text.index(head)
        j = text.index("</ul>", i) + len("</ul>")
        text = (text[:i] + '<details class="osn-howto"><summary>How to use this chapter</summary><ul class="osn-how">'
                + text[i + len(head):j] + "</details>" + text[j:])
    return text


# ---------------------------------------------------------------- textbook look for the medical-surgical chapters
def figure_lists(text):
    """The pictures of this page that book_flow.js must keep wide, or large, because their lettering is small."""
    def names(*paths):
        found = []
        for p in paths:
            with open(p, encoding="utf-8") as fh:
                found += [n for n in json.load(fh) if n in text]
        return json.dumps(sorted(set(found)))
    return names("_tools/medsurg_pdf/wide_figures.json", "_tools/skills_pdf/wide_figures.json"), names("_tools/skills_pdf/large_figures.json")


def least_widths(text):
    """The narrowest width (px) at which the lettering of a picture on this page can be read, for book_flow.js."""
    with open("_tools/skills_pdf/web_min_width.json", encoding="utf-8") as fh:
        return json.dumps({n: w for n, w in json.load(fh).items() if n in text}, sort_keys=True)


def book_look(text, kind):
    """One textbook look for the chapters of all three books: _tools/book_look.css and book_look.js for the page,
    book_flow.css and book_flow.js for the text around the figures."""
    with open("_tools/book_look.css", encoding="utf-8") as fh:
        css = fh.read()
    with open("_tools/book_look.js", encoding="utf-8") as fh:
        js = fh.read()
    # both go last, so they apply over the chapter's own styles and after its own page code
    text = re.sub(r'<(style|script) id="osn-book"[^>]*>.*?</\1>\r?\n?', "", text, flags=re.S)
    text = re.sub(r'<style id="osn-book-style">.*?</style>\r?\n?', "", text, flags=re.S)
    text = set_block(text, "osn-book-style", '<style id="osn-book-style">\n' + css + "</style>\n", "head-end")
    text = set_block(text, "osn-book", '<script id="osn-book">\n' + js + "</script>\n", "body-end")
    # the text around the figures: after book_look.js, whose headings and boxes it measures
    with open("_tools/book_flow.css", encoding="utf-8") as fh:
        css = fh.read()
    with open("_tools/book_flow.js", encoding="utf-8") as fh:
        js = fh.read()
    if kind != "sm":                                       # Survival Math sets its own figures (sm-wrap in its extra.css)
        content = re.search(r'<script id="data" type="application/json">.*?</script>', text, re.S).group(0)
        wide, large = figure_lists(content)
        js = js.replace("/*WIDE*/[]", wide).replace("/*LARGE*/[]", large).replace("/*MIN*/{}", least_widths(content))
        text = re.sub(r'<(style|script) id="osn-flow(?:-style)?"[^>]*>.*?</\1>\r?\n?', "", text, flags=re.S)
        text = set_block(text, "osn-flow-style", '<style id="osn-flow-style">\n' + css + "</style>\n", "head-end")
        text = set_block(text, "osn-flow", '<script id="osn-flow">\n' + js + "</script>\n", "body-end")
    if kind != "med":                                      # the other two books have their own question code
        return text
    # typed answers, put in order, matrix and bow-tie questions: after book_look.js, which marks the question cards
    with open("_tools/question_formats.css", encoding="utf-8") as fh:
        css = fh.read()
    with open("_tools/question_formats.js", encoding="utf-8") as fh:
        js = fh.read()
    text = set_block(text, "osn-formats-style", '<style id="osn-formats-style">\n' + css + "</style>\n", "head-end")
    return set_block(text, "osn-formats", '<script id="osn-formats">\n' + js + "</script>\n", "body-end")


# ---------------------------------------------------------------- run all the extras
def site_extras(all_pages, dry):
    notes, state = [], {}
    for page in all_pages:
        with open(page, encoding="utf-8", newline="") as fh:
            old = fh.read()
        text, done = old, []
        kind = kind_of(page)
        text = set_block(text, "osn-theme-early", THEME_EARLY, "head-start")
        text = set_block(text, "osn-theme-sync", THEME_LATE, "body-end")
        if kind in BOOKS and chapter_data(text):
            text = set_block(text, "osn-one-h1", ONE_H1, "body-end")
        if kind in BOOKS or page.startswith(BOOK_FOLDERS):
            text = set_block(text, "osn-names", NAMES, "body-end")
            auto = chapter_auto_dark(text)
            if auto:
                text = set_block(text, "osn-chapter-auto-dark", auto, "head-end")
                done.append("Auto theme follows a dark device")
        if kind == "sm":
            new = sm_figure_text(text)
            if new != text:
                text = new
                done.append("figure text panels")
        fixes = a11y_css(page)
        if fixes:
            text = set_block(text, "osn-a11y-fixes", fixes, "head-end")
        if kind_of(page) in BOOKS or page.startswith(BOOK_FOLDERS):
            new = side_menu(text)
            if new != text:
                text = new
                done.append("side menu")
            new = header_logo(page, text)
            if new != text:
                text = new
                done.append("header logo")
        if kind_of(page) in BOOKS and chapter_data(text):
            new = book_look(text, kind_of(page))
            if new != text:
                text = new
                done.append("textbook look")
        new = plain_links(text)
        if new != text:
            text = new
            done.append("underlined links, Home label")
        text, note = share_image(page, text, dry, state)
        if note:
            done.append(note)
        ld = jsonld_for(page, text)
        if ld:
            block = '<script id="osn-jsonld" type="application/ld+json">\n%s\n</script>\n' % json.dumps(ld, ensure_ascii=False, indent=1).replace("</", "<\\/")
            text = set_block(text, "osn-jsonld", block, "head-end")
        if text != old:
            if not dry:
                with open(page, "w", encoding="utf-8", newline="") as fh:
                    fh.write(text)
            notes.append("%s: %s" % (page, ", ".join(done + ["site scripts and structured data"])))
            state["pages"] = state.get("pages", 0) + 1
    if state.get("no_pil"):
        notes.append("share images: install Pillow (python -m pip install pillow) to draw images for new or renamed chapters")
    for step in (build_search, update_sitemap):
        n = step(dry)
        if n:
            notes.append(n)
    return notes, state.get("pages", 0)


def main():
    ap = argparse.ArgumentParser(description="Move fonts and pictures out of the site's pages into shared files.")
    ap.add_argument("--dry-run", action="store_true", help="show what would change, change nothing")
    ap.add_argument("--fonts-only", action="store_true", help="move fonts, leave pictures inside the pages")
    ap.add_argument("--prune", action="store_true", help="delete files in assets/ that no page uses")
    ap.add_argument("--embed", nargs="+", metavar="PAGE", help="write one-file copies of these pages to single_file/")
    args = ap.parse_args()
    try:
        sys.stdout.reconfigure(errors="replace")   # Windows consoles that cannot show a character print ? instead of stopping
    except AttributeError:
        pass

    if not os.path.exists("index.html") or not glob.glob(MED_DIR + "/Ch[0-9][0-9]_*.html"):
        sys.exit("Run this from your site folder (the one with index.html and the %s folder)." % MED_DIR)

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

    extra_notes, extra_pages = site_extras(all_pages, args.dry_run)
    for note in extra_notes:
        print("  " + note)
    changed = max(changed, extra_pages)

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
