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
 10. Footer. The site's own pages share the homepage's footer style.
 11. Sitemap. The Games page and last-updated dates are added to sitemap.xml
     (the dates come from Git; without Git this step is skipped).
 12. Plain copy. Every chapter carries its whole text as ordinary HTML, for readers
     and search engines without JavaScript (_tools/static_chapter.py).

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
import collections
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

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "_tools"))
import chapter_record
import make_medsurg_contents
import shared_code
import static_chapter

ASSETS = "assets"
FONT_DIR = ASSETS + "/fonts"
IMG_DIR = ASSETS + "/img"
SINGLE_DIR = "single_file"
MED_DIR = "Medical-Surgical_Nursing"       # the med-surg chapters, slide decks and PDFs (in the site folder until December 2026)

# Pages that are never changed.
SKIP_FILES = {"ehrsim.html", "ehrsim-fr.html", "loyalist.html"}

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


TOUCH_CSS = """/* Links are at least 44px tall on touch screens, as the accessibility statement says (optimize_site.py).
   Padding on a link inside a line makes it easier to press and moves nothing. */
@media screen and (max-width:48em),screen and (pointer:coarse){
header :is(a.brand-block,.in>a,a.logo,a.brand,a.osn-brand,a.crest,a.osn-crest,a.osn-home){min-height:44px;padding-block:2px;margin-block:-2px}
header :is(.brand>a.site,.brand>a.brand-title,.osn-brand>a.t,.osn-brand>a.osn-title,p.osn-title>a){display:inline-block;padding-block:13px;margin-block:-13px}
main :is(h2,h3)>a:only-child{padding-block:11px}
footer.site-footer a:not([class]){padding-block:14px}
html body #side.side.side :is(li>a,.portal-nav-row a),html body #side.osn-side.osn-side.osn-side.osn-side :is(li>a,.portal-nav-row a){min-height:44px!important;box-sizing:border-box}
main .find>label,main :is(.ms-find,.cs-find,.sm-ff,.ch-filter,.ac-find,.ac-quiz,.pt-tools,.mx-tools)>label{display:flex;align-items:center;min-height:44px;margin-block:0}
main .ac-top a{padding-block:12px}
html body #labTable .lab-ch{display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px}
main>ul:has(>li:first-child>a[href^="#"]:only-child)>li>a{display:inline-flex;align-items:center;min-height:44px}
}"""


def pages():
    """Every page this script looks after, as paths with forward slashes."""
    found = sorted(glob.glob("*.html")) + sorted(glob.glob(MED_DIR + "/*.html")) + sorted(glob.glob("Survival_Math/*.html")) + sorted(glob.glob("Clinical_Nursing_Skills/*.html")) + sorted(glob.glob("games/*.html")) + sorted(glob.glob("games/*/index.html"))
    out = []
    for f in found:
        f = f.replace("\\", "/")
        name = f.rsplit("/", 1)[-1]
        if name in SKIP_FILES:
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
USED_ASSET_RE = re.compile(r"(?:\.\./)*assets/(?:code|fonts|img|og|practice|search)/[A-Za-z0-9._/-]+\.[A-Za-z0-9]+")


def referenced_assets():
    used = set()
    # The course backups are made by _tools/course_backup and not tidied here, but they use the same pictures
    for page in pages() + sorted(glob.glob("pnur*/*.html")):
        with open(page, encoding="utf-8") as fh:
            text = fh.read()
        for m in USED_ASSET_RE.finditer(text.replace("\\/", "/")):
            used.add(m.group(0).replace("../", ""))
    for f in [f for f in used if f.startswith(ASSETS + "/code/") and f.endswith(".css")]:      # the fonts a shared style file names
        with open(f, encoding="utf-8") as fh:
            used.update(ASSETS + "/" + u for u in re.findall(r"url\([\'\"]?\.\./((?:fonts|img)/[^)\'\"]+)", fh.read()))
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
        text = static_chapter.take_out(shared_code.expand(fh.read()))      # one copy of the pictures is enough in a one-file copy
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
BOOKS = {"med": (MED_BOOK, "/Medical-Surgical_Nursing/"), "sm": (SM_BOOK, "/Survival_Math/"), "cns": (CNS_BOOK, "/Clinical_Nursing_Skills/")}

THEME_EARLY = '<script id="osn-theme-early">\n/* Site-wide theme (optimize_site.py): apply the reader\'s saved Light or Dark choice before the page is drawn. */\ntry{var osnT=localStorage.getItem("osn-theme");if(osnT==="light"||osnT==="dark")document.documentElement.setAttribute("data-theme",osnT);}catch(e){}\n</script>\n'

THEME_LATE = '<script id="osn-theme-sync">\n/* Site-wide theme (optimize_site.py). One Light, Dark or Auto choice for the whole site, kept in localStorage "osn-theme".\n   Chapters keep their own Theme button and storage: this script presses that button until the chapter matches the\n   site choice, then remembers any change the reader makes. Pages without their own theme code use the footer button. */\n(function(){\n  var KEY = "osn-theme", root = document.documentElement, ORDER = ["auto", "light", "dark"];\n  function saved(){ try { var t = localStorage.getItem(KEY); return ORDER.indexOf(t) < 0 ? null : t; } catch(e){ return null; } }\n  function save(t){ try { localStorage.setItem(KEY, t); } catch(e){} }\n  function current(){ var a = root.getAttribute("data-theme"); return a === "light" || a === "dark" ? a : "auto"; }\n  function apply(t){ if(t === "auto") root.removeAttribute("data-theme"); else root.setAttribute("data-theme", t); }\n  /* any later change, from any theme button on the page, becomes the site-wide choice */\n  function watch(){ new MutationObserver(function(){ if(!paper) save(current()); }).observe(root, {attributes: true, attributeFilter: ["data-theme"]}); }\n  var want = saved(), chapter = !!document.getElementById("data"), paper = false, was;\n  /* paper is white: print in the light colours, then go back to the reader\'s own */\n  addEventListener("beforeprint", function(){ if(paper) return; was = current(); paper = true; apply("light"); });\n  addEventListener("afterprint", function(){ if(!paper) return; apply(was); setTimeout(function(){ paper = false; }, 0); });\n  var btn = document.getElementById("themeBtn") || document.getElementById("theme-btn") || document.getElementById("theme");\n  if(chapter && (!btn || btn.hasAttribute("data-osn-theme"))){\n    btn = null;\n    var all = document.querySelectorAll("button");\n    for(var k = 0; k < all.length && !btn; k++){ if(/^Theme\\b/.test(all[k].textContent.trim())) btn = all[k]; }\n  }\n  if(chapter && (btn || document.querySelector("[data-th]"))){\n    /* a chapter: wait until its own code has finished setting up, then use its controls,\n       so its button label and its own storage stay right */\n    var sync = function(){\n      if(want && current() !== want){\n        for(var i = 0; btn && i < 3 && current() !== want; i++) btn.click();\n        var direct = document.querySelector(\'[data-th="\' + want + \'"]\');\n        if(direct && current() !== want) direct.click();\n        if(current() !== want) apply(want);\n      }\n      watch();\n    };\n    if(document.readyState === "complete") setTimeout(sync, 0);\n    else window.addEventListener("load", function(){ setTimeout(sync, 0); });\n  } else {\n    if(want) apply(want);\n    if(btn){\n      var label = function(){ var t = current(); btn.textContent = "Theme: " + t.charAt(0).toUpperCase() + t.slice(1); };\n      label();\n      btn.addEventListener("click", function(){ var t = ORDER[(ORDER.indexOf(current()) + 1) % 3]; apply(t); save(t); label(); });\n    }\n    watch();\n  }\n})();\n</script>\n'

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
  var top = document.querySelector("header.osn-header");      /* inside a landmark, where every screen reader looks */
  if(top && !top.contains(h)) top.appendChild(h);
  Array.prototype.forEach.call(document.querySelectorAll("body>.topbar:not([role])"), function(e){ e.setAttribute("role", "region"); e.setAttribute("aria-label", "Chapter bar"); });
  function shown(e){ return !e.closest("[data-osn-hid]") && e.getClientRects().length > 0; }
  function sync(){
    /* a chapter title shown as a main heading outside the page area (for example in the chapter menu) is a label */
    Array.prototype.forEach.call(document.querySelectorAll("h1"), function(e){ if(e !== h && !main.contains(e) && !e.hasAttribute("role")) e.setAttribute("role", "none"); });
    var own = Array.prototype.some.call(main.querySelectorAll("h1"), shown);
    if(h.hidden !== own) h.hidden = own;
    levels(own);
    names();
    Array.prototype.forEach.call(document.querySelectorAll("nav h3,nav h4"), function(e){ e.setAttribute("aria-level", 2); });      /* labels in the chapter menu, which some chapters redraw */
  }
  /* Two boxes of one kind on a page: the second is announced as "Advanced 2". An empty corner cell of a table gets the hidden word "Item". */
  function names(){
    var seen = {};
    Array.prototype.forEach.call(main.querySelectorAll("aside[aria-label]"), function(e){
      var t = e.getAttribute("data-osn-label") || e.getAttribute("aria-label");
      seen[t] = (seen[t] || 0) + 1;
      if(seen[t] > 1){ e.setAttribute("data-osn-label", t); e.setAttribute("aria-label", t + " " + seen[t]); }
    });
    Array.prototype.forEach.call(main.querySelectorAll("th:empty"), function(e){
      var s = document.createElement("span"); s.textContent = "Item";
      s.style.cssText = "position:absolute!important;width:1px!important;height:1px!important;overflow:hidden!important;clip:rect(0,0,0,0)!important;white-space:nowrap!important";
      e.appendChild(s);
    });
  }
  /* Screen readers move through a page by heading level, so no level may be skipped: a box title (h4) straight under the
     page title (h1) is announced as level 2. The look does not change. */
  function levels(own){
    var open = [];
    Array.prototype.forEach.call(main.querySelectorAll("h1,h2,h3,h4,h5,h6"), function(e){
      if(!shown(e) || e.getAttribute("role") === "none") return;
      var n = +e.tagName.charAt(1);
      while(open.length && open[open.length - 1] >= n) open.pop();
      open.push(n);
      var at = n === 1 ? 1 : Math.max(2, open.length + (own ? 0 : 1));
      if(at === n) e.removeAttribute("aria-level"); else if(e.getAttribute("aria-level") !== String(at)) e.setAttribute("aria-level", at);
    });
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


RAISED = str.maketrans("0123456789", "\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079")


def raised_digits(text):
    """10<sup>9</sup>/L and m<sup>2</sup> get the real raised character. A <sup> is lost when text is copied, searched or
    shortened, and 62 \u00d7 10\u2079/L then reads 62 \u00d7 109/L."""
    return re.sub(r"(?<![\w.])(10|m|cm|mm|kg/m)<sup>(\d{1,2})<\\?/sup>", lambda m: m[1] + m[2].translate(RAISED), text)


def plain(html_text):
    t = re.sub(r"<(script|style)\b.*?</\1>", " ", html_text or "", flags=re.S | re.I)
    t = raised_digits(t)
    t = re.sub(r"</?%s\b[^>]*>" % INLINE_TAGS, "", t, flags=re.I)   # K<sup>+</sup> stays K+, not K +
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", htmlmod.unescape(t)).strip()


def flat(html_text):
    """The text of a page for the search index: no picture credits or numbers from drawings, and a mark where a heading, a list item or a table cell ends."""
    t = re.sub(r'<span class="credit">.*?</span>|<svg\b.*?</svg>', " ", html_text or "", flags=re.S)
    t = re.sub(r"</h[1-6]>", "\x01", t)
    t = re.sub(r"</(?:p|li|t[dhr]|d[td]|div|caption|figcaption|summary|button|label|section|article)>|<br\s*/?>", "\x02", t)
    t = re.sub(r"\s*([\x01\x02])[\s\x01\x02]*", lambda m: m[1], plain(t)).strip("\x01\x02 ")
    return re.sub(r"(^|.)([\x01\x02])", lambda m: m[1] + (" " if not m[1] or m[1] in ".?!:;,·" else ": " if m[2] == "\x01" else " · "), t)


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
            "isPartOf": {"@type": "Book", "name": book_name, "url": book_url, "bookEdition": "First Edition", **chapter_record.ids(kind),
                         "inLanguage": "en-CA", "license": LICENCE_URL},
        }
        if str(M.get("chapter", "")).isdigit():
            obj["position"] = int(M["chapter"])
        if M.get("latest"):
            obj["dateModified"] = M["latest"]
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
            {"@type": "Book", "name": MED_BOOK, "url": SITE + "/Medical-Surgical_Nursing/", "bookEdition": "First Edition", **chapter_record.ids("med"),
             "inLanguage": "en-CA", "isAccessibleForFree": True, "license": LICENCE_URL,
             "author": author_obj(None), "publisher": org,
             "description": "A free adult medical-surgical nursing textbook written for Canadian practice, with a PowerPoint lecture deck and review questions for every chapter."},
            {"@type": "Book", "name": SM_BOOK, "url": SITE + "/Survival_Math/", "bookEdition": "First Edition", **chapter_record.ids("sm"),
             "inLanguage": "en-CA", "isAccessibleForFree": True, "license": LICENCE_URL,
             "author": author_obj(None), "publisher": org,
             "description": "Medication math for nursing students, one calculator formula at a time, with a PowerPoint lecture deck for every chapter."},
            {"@type": "Book", "name": CNS_BOOK, "url": SITE + "/Clinical_Nursing_Skills/", "bookEdition": "First Edition", **chapter_record.ids("cns"),
             "inLanguage": "en-CA", "isAccessibleForFree": True, "license": LICENCE_URL,
             "author": author_obj(None), "publisher": org,
             "description": "167 clinical skills for Canadian RPN and RN students, with the reason and the evidence for every step."},
        ]}
    if page in ("Survival_Math/index.html", "Clinical_Nursing_Skills/index.html", "Medical-Surgical_Nursing/index.html"):
        name, where = BOOKS["sm" if page.startswith("Survival") else "cns" if page.startswith("Clinical") else "med"]
        return {"@context": "https://schema.org", "@type": ["Book", "LearningResource"], "name": name,
                "url": SITE + where, "bookEdition": "First Edition", **chapter_record.ids(chapter_record.kind(page)), "inLanguage": "en-CA",
                "isAccessibleForFree": True, "license": LICENCE_URL, "author": author_obj(None), "publisher": org,
                "description": meta_content(text, "name", "description"),
                "educationalLevel": "Practical nursing and registered nursing students"}
    return None


# ---------------------------------------------------------------- the description in search results
def search_words(page, text):
    """The short description in _tools/search_descriptions.json, in place of the one the page was made with. Search engines cut
    off a longer one. The same words go to the shared-link previews that repeated the old one, and to the structured data."""
    global SEARCH_WORDS
    if SEARCH_WORDS is None:
        with open("_tools/search_descriptions.json", encoding="utf-8") as fh:
            SEARCH_WORDS = {f + k: v for f, group in json.load(fh).items() if f != "about" for k, v in group.items()}
        long = [k for k, v in SEARCH_WORDS.items() if len(v) > 160]
        assert not long, "search_descriptions.json: over 160 characters: " + ", ".join(long)
    folder, name = os.path.split(page.replace("\\", "/"))
    stem = name[:-5]
    new = next((SEARCH_WORDS[k] for k in ((folder + "/" if folder else "") + n for n in (stem, stem.split("_")[0])) if k in SEARCH_WORDS), None)
    old = re.search(r'<meta name="description" content="([^"]*)"', text)
    if not new or not old:
        return text
    return re.sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")%s(")' % re.escape(old[1]),
                  lambda m: m[1] + htmlmod.escape(new, quote=True) + m[2], text)


SEARCH_WORDS = None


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
                            "x": flat(m.group(1))})
            continue
        M = D.get("meta", {})
        c = ("Ch. %s" % M.get("chapter")) if kind == "med" else ("Survival Math " + (M.get("label") or "Ch. %s" % M.get("chapter")).replace("Chapter", "Ch."))
        if kind == "cns":
            c = "Clinical Skills Ch. %s" % M.get("chapter")
        for p in D.get("pages", []):
            k = p.get("kind")
            if k == "text":
                x = flat(p.get("html"))
            elif k == "case":
                x = flat((p.get("case") or "") + " " + (p.get("html") or ""))
            elif k == "terms":
                x = " ".join("%s: %s" % (t.get("t", ""), t.get("d", "")) for t in D.get("terms", []))
            else:
                continue
            if len(x) < 20:
                continue
            out.append({"b": book, "f": url, "c": c, "t": M.get("title", ""), "p": p.get("id", ""),
                        "h": plain(p.get("title", "")), "x": x})
    # The Clinical Nursing Skills reference page, one entry for each part. Skills A to Z and the crosswalk repeat the chapters.
    ref = "Clinical_Nursing_Skills/reference.html"
    if os.path.exists(ref):
        with open(ref, encoding="utf-8") as fh:
            body = re.search(r"<main\b[^>]*>(.*?)</main>", fh.read(), re.S).group(1)
        for part in re.split(r"(?=<h2 id=)", body)[1:]:
            pid, head = re.match(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', part, re.S).groups()
            if pid not in ("skills", "competencies"):
                out.append({"b": "c", "f": ref[:-5], "c": "Clinical Skills", "t": "Reference", "p": pid, "h": plain(head),
                            "x": flat(part[part.index("</h2>") + 5:])})
    # Appendix A, the lab table on the homepage (index.html#labs)
    with open("index.html", encoding="utf-8") as fh:
        m = re.search(r"var SI_LABS = (\[.*?\]);\r?\n", fh.read())
    if m:
        out.append({"b": "m", "f": "./", "c": "Appendix A", "t": "Medical-Surgical Nursing", "p": "labs", "h": "Canadian Lab Values",
                    "x": "Normal ranges and critical values, adult reference intervals in SI units. " + " ".join(
                        "%s (%s): normal range %s, critical value %s." % tuple(r[:4]) for r in json.loads(m.group(1)))})
    return out


def build_search(dry):
    if not os.path.exists("search.html"):
        return None
    entries = search_entries()
    # One file for each book (m, s, c), so a search in one book downloads only that book, and an update to one book
    # does not make a returning reader download the others again.
    files = {}
    for b in "msc":
        part = json.dumps({"v": 2, "pages": [e for e in entries if e["b"] == b]}, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        files["search-%s-%s.json" % (b, hashlib.sha1(part).hexdigest()[:10])] = part
    size = sum(map(len, files.values())) // 1024
    path = " ".join(SEARCH_DIR + "/" + name for name in files)
    with open("search.html", encoding="utf-8", newline="") as fh:
        text = fh.read()
    new = re.sub(r'data-index="[^"]*"', 'data-index="%s"' % path, text, count=1)
    with open("index.html", encoding="utf-8", newline="") as fh:      # the homepage starts the download early
        home = fh.read()
    home_new = re.sub(r'data-index="[^"]*"', 'data-index="%s"' % path, home, count=1)
    if dry:
        return "search index: %d pages (%d KB)%s" % (len(entries), size, "" if new == text and home_new == home else ", would update")
    if home_new != home:
        with open("index.html", "w", encoding="utf-8", newline="") as fh:
            fh.write(home_new)
    os.makedirs(SEARCH_DIR, exist_ok=True)
    for name, part in files.items():
        if not os.path.exists(SEARCH_DIR + "/" + name):
            with open(SEARCH_DIR + "/" + name, "wb") as fh:
                fh.write(part)
    if new != text:
        with open("search.html", "w", encoding="utf-8", newline="") as fh:
            fh.write(new)
    # Each rebuild gets a new file name, so delete the older indexes: at about 7 MB a set they would all be published.
    for old in glob.glob(SEARCH_DIR + "/search-*.json"):
        if os.path.basename(old) not in files:
            os.remove(old)
    if new != text:
        return "search index rebuilt: %d pages (%d KB before compression)" % (len(entries), size)
    return None


# ---------------------------------------------------------------- Mixed Practice (mixed-practice.html)
PRACTICE_PAGE = "mixed-practice.html"
PRACTICE_PAGES = (PRACTICE_PAGE, "practice-test.html")      # both read the same bank; the test uses the med-surg questions, which have a client need
PRACTICE_DIR = ASSETS + "/practice"
PERSON = r"(?:Mr|Mrs|Ms|Mx|Miss|Dr)\.?\s+[A-Z\u00c9][\w'\u2019\u00e9\u00e8\u00f4-]+"


def stands_alone(q, page):
    """True for a choice or calculation question that makes sense away from its chapter: no case, no patient met earlier, no figure."""
    if page.get("case") or any(q.get(k) for k in ("pre", "stage", "data")) or q.get("type") not in (None, "mc", "sata", "calc") or (q.get("type") != "calc" and len(q.get("opts") or []) < 3):
        return False
    s = re.sub(r"\s+", " ", htmlmod.unescape(re.sub(r"<[^>]+>", " ", q["stem"]))).strip()
    for m in re.finditer(PERSON, s):
        if not re.search(re.escape(m.group(0)) + r"[^.?]{0,40}?,\s*(?:aged\s*)?\d{1,3}\b", s) and not re.search(r"\b\d{1,3}[- ]year[- ]old", s):
            return False
    if re.search(r"\b(the same (\w+ )?(client|patient|resident)|this (client|patient|resident)|these results|now has|the next (day|morning)|later that|"
                 r"question \d|above|earlier|previous question|figure \d|table \d)\b", s, re.I):
        return False
    return not re.match(r"(?:[^.,]{0,40}, )?the (client|patient|resident) with\b", s, re.I)


def test_plan():
    """The eight client needs of the REx-PN and the NCLEX-RN, the share of each exam as the med-surg book prints it
    ("18–24%"), and the client need of each med-surg question. One source: _tools/medsurg_pdf/book_text.py."""
    if os.path.abspath("_tools/medsurg_pdf") not in sys.path:
        sys.path.insert(0, os.path.abspath("_tools/medsurg_pdf"))
    import book_text
    return [list(row) for row in book_text.PLAN], book_text.NEEDS


def practice_bank():
    books, topics, chapters, questions = ["Medical-Surgical Nursing", "Clinical Nursing Skills"], [], [], []
    where, used = {}, set()
    plan, needs = test_plan()
    names = [row[0] for row in plan]
    for b, files in enumerate((sorted(glob.glob("Medical-Surgical_Nursing/Ch[0-9][0-9]_*.html")), sorted(glob.glob("Clinical_Nursing_Skills/CNS[0-9][0-9]_*.html")))):
        for f in files:
            f = f.replace("\\", "/")
            with open(f, encoding="utf-8") as fh:
                d = chapter_data(fh.read())
            n, c, address = int(d["meta"]["chapter"]), len(chapters), f[:-5]
            chapters.append({"b": b, "f": address, "t": "%s, Chapter %d: %s" % (books[b], n, d["meta"]["title"])})
            where[b, n] = c
            page_of = {q: p for p in d["pages"] for q in p.get("qids") or []}
            titles = {p["id"]: plain(p["title"]) for p in d["pages"] if re.match(r"\d+\.\d+ ", p["title"])}
            chapters[c]["s"] = titles

            def link(m):      # a link inside an explanation: "#s5-1" or "Ch06_...html" belongs to the chapter
                h = m.group(2)
                if re.match(r"[a-z]+:|/", h):
                    return m.group(0)
                h = address + h if h.startswith("#") else os.path.normpath(os.path.dirname(f) + "/" + h).replace("\\", "/")
                return m.group(1) + re.sub(r"\.html(?=$|[#?])", "", h) + m.group(3)
            for q in d["questions"]:
                p = page_of.get(q["id"])
                if not p or not stands_alone(q, p):
                    continue
                e = {"id": "%d-%d-%s" % (b, n, q["id"]), "c": c, "p": p["id"], "s": q["stem"], "o": q["opts"], "a": q["ans"], "r": q["rat"] if q["rat"].lstrip().startswith("<p") else "<p>%s</p>" % q["rat"]}
                e["r"], e["s"] = (re.sub(r'(<a\b[^>]*?href=")([^"]+)(")', link, e[k]) for k in ("r", "s"))
                if q.get("type") == "calc":      # a typed number: key, unit and the room allowed for rounding
                    e.update(o=[], a=[], k=float(q["key"][0] if isinstance(q["key"], list) else q["key"]), w=q["answer"], u=q["unit"], t=q.get("tol") or 0)
                elif q.get("multi"):
                    e["m"] = 1
                if q.get("tag") == "RN":
                    e["rn"] = 1
                if b == 0:      # the Practice Test sorts its results by client need
                    e["n"] = names.index(needs["Ch%02d" % n][q["id"]])
                # the sections that teach it: the skills it names, or the first two that its explanation links to
                e["v"] = [x["id"] for x in d["pages"] if x["title"].split(" ")[0] in (q.get("skill") or [])] or \
                    [x for x in dict.fromkeys(next((t for t in titles if x == t or x.startswith(t + "-")), x) for x in re.findall(r'<a\b[^>]*?href="#([\w-]+)"', q["rat"])) if x in titles][:2]
                used.update((c, x) for x in e["v"])
                questions.append(e)
    with open("index.html", encoding="utf-8") as fh:
        home = json.loads(re.search(r"var CH_DATA = (\[.*?\]);", fh.read(), re.S)[1])
    for name, title, _ in make_medsurg_contents.UNITS:
        topics.append({"b": 0, "n": "Unit %s: %s" % (name, title), "c": [where[0, x["n"]] for x in home if x["unit"] == name]})
    with open("Clinical_Nursing_Skills/index.html", encoding="utf-8") as fh:
        for part in re.split(r'<h2 class="sm-part">', fh.read())[1:]:
            title, rest = part.split("</h2>", 1)
            nums = sorted({int(x) for x in re.findall(r'href="CNS(\d\d)_', rest.split("<h2", 1)[0])})
            if nums:      # "How to use this book" and the other headings under the chapter list are not parts
                topics.append({"b": 1, "n": htmlmod.unescape(title), "c": [where[1, x] for x in nums]})
    for c, x in enumerate(chapters):
        x["s"] = {k: t for k, t in x["s"].items() if (c, k) in used}
    assert all(t["c"] for t in topics), "a topic with no chapters"
    assert sorted(c for t in topics for c in t["c"]) == list(range(len(chapters))), "a chapter is in no unit or part, or in two"
    return {"books": books, "topics": topics, "chapters": chapters, "questions": questions, "plan": plan}


def build_practice(dry):
    pages = [p for p in PRACTICE_PAGES if os.path.exists(p)]
    if not pages:
        return None
    bank = practice_bank()
    data = json.dumps(bank, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    name = "practice-%s.json" % hashlib.sha1(data).hexdigest()[:10]
    path = PRACTICE_DIR + "/" + name
    changed = []
    for page in pages:
        with open(page, encoding="utf-8", newline="") as fh:
            text = fh.read()
        new = re.sub(r'data-bank="[^"]*"', 'data-bank="%s"' % path, text, count=1)
        if new != text:
            changed.append((page, new))
    if not changed and os.path.exists(path):
        return None
    note = "mixed practice and practice test: %d questions (%d KB before compression)" % (len(bank["questions"]), len(data) // 1024)
    if dry:
        return note + ", would update"
    os.makedirs(PRACTICE_DIR, exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(data)
    for page, new in changed:
        with open(page, "w", encoding="utf-8", newline="") as fh:
            fh.write(new)
    for old in glob.glob(PRACTICE_DIR + "/practice-*.json"):
        if os.path.basename(old) != name:
            os.remove(old)
    return note


# ---------------------------------------------------------------- My Progress (my-progress.html)
def build_progress(dry):
    """The page reads each chapter's own storage on the reader's device, so it needs every chapter's storage name."""
    page = "my-progress.html"
    if not os.path.exists(page):
        return None
    rows = []
    for b, pattern in enumerate(("Medical-Surgical_Nursing/Ch[0-9][0-9]_*.html", "Clinical_Nursing_Skills/CNS[0-9][0-9]_*.html", "Survival_Math/SM[0-9][0-9]_*.html")):
        for f in sorted(glob.glob(pattern)):
            with open(f, encoding="utf-8") as fh:
                d = chapter_data(fh.read())
            rows.append([b, int(d["meta"]["chapter"]), plain(d["meta"]["title"]), f.replace("\\", "/")[:-5], d["meta"]["store"], len(d.get("questions") or [])])
    assert len({r[4] for r in rows}) == len(rows), "two chapters share one storage name"
    data = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    with open(page, encoding="utf-8", newline="") as fh:
        text = fh.read()
    new = re.sub(r'(<script id="progress-chapters" type="application/json">).*?(</script>)', lambda m: m.group(1) + data + m.group(2), text, count=1, flags=re.S)
    if new == text:
        return None
    if not dry:
        with open(page, "w", encoding="utf-8", newline="") as fh:
            fh.write(new)
    return "my progress: %d chapters%s" % (len(rows), ", would update" if dry else "")


# ---------------------------------------------------------------- Lab Values Drill (lab-drill.html)
# Tests the drill leaves out, because one number cannot be sorted into low, normal or high without knowing more about the client
LAB_SKIP = {"HbA1c": "a target beside the range", "INR": "depends on warfarin", "D-Dimer": "cutoff changes with age", "Troponin": "no number in the table",
            "BNP": "two tests in one row", "ALT / AST": "two tests in one row", "Lipase": "depends on the assay", "Ferritin": "low within the range in anemia"}


def lab_number(s):
    s = s.replace(",", "")
    return float(s), len(s.split(".")[1]) if "." in s else 0


def lab_tests():
    """The lab table on the homepage (SI_LABS in index.html) as numbers for the drill. Stops if a row cannot be read."""
    with open("index.html", encoding="utf-8") as fh:
        text = fh.read()
    start = text.index("var SI_LABS = ") + len("var SI_LABS = ")
    table = json.loads(text[start:text.index("];", start) + 1])
    files = {}
    for f in sorted(glob.glob("Medical-Surgical_Nursing/Ch[0-9][0-9]_*.html")):
        with open(f, encoding="utf-8") as fh:
            m = chapter_data(fh.read())["meta"]
        files[int(m["chapter"])] = [int(m["chapter"]), f.replace("\\", "/")[:-5], plain(m["title"])]
    num, out = r"(\d[\d,]*(?:\.\d+)?)", []
    for name, _, normal, critical, chapters in table:
        if any(name.startswith(k) for k in LAB_SKIP):
            continue
        groups, dec = [], 0
        for part in normal.split(" / "):      # "120–160 g/L (F) / 140–180 g/L (M)"
            who = {"(F)": "female", "(M)": "male"}.get((re.search(r"\((F|M)\)", part) or [""])[0], "")
            part = re.sub(r"\s*\([^)]*\)", "", part).strip()
            m = re.fullmatch(num + "\u2013" + num + r"(?: (.+))?", part)
            if m:
                (lo, d1), (hi, d2), unit = lab_number(m[1]), lab_number(m[2]), m[3] or ""
            else:
                m = re.fullmatch(r"([\u2265\u2264]) " + num + r"(?: (.+))?", part)
                assert m, "lab drill cannot read the normal range of %s: %s" % (name, normal)
                (v, d1), d2, unit = lab_number(m[2]), 0, m[3] or ""
                lo, hi = (v, None) if m[1] == "\u2265" else (None, v)
            groups.append({"who": who, "lo": lo, "hi": hi})
            dec = max(dec, d1, d2)
        crit = {}
        for sign, value in re.findall(r"([<>\u2265\u2264])\s*" + num, re.sub(r"\([^)]*\)", "", critical)):
            v, d = lab_number(value)
            dec = max(dec, d)
            crit["l" if sign in "<\u2264" else "h"] = [v, sign in "\u2265\u2264"]
        for g in groups:
            assert "l" not in crit or g["lo"] is None or crit["l"][0] < g["lo"], "lab drill: critical low of %s is inside the normal range" % name
            assert "h" not in crit or g["hi"] is None or crit["h"][0] > g["hi"], "lab drill: critical high of %s is inside the normal range" % name
        out.append({"t": name, "u": unit, "d": dec, "g": groups, "cl": crit.get("l"), "ch": crit.get("h"), "n": normal, "c": critical,
                    "r": [files[int(x)] for x in re.findall(r"\d+", chapters)]})
    return out


def build_labs(dry):
    page = "lab-drill.html"
    if not os.path.exists(page):
        return None
    tests = lab_tests()
    data = json.dumps(tests, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    with open(page, encoding="utf-8", newline="") as fh:
        text = fh.read()
    new = re.sub(r'(<script id="lab-tests" type="application/json">).*?(</script>)', lambda m: m.group(1) + data + m.group(2), text, count=1, flags=re.S)
    if new == text:
        return None
    if not dry:
        with open(page, "w", encoding="utf-8", newline="") as fh:
            fh.write(new)
    return "lab drill: %d of the lab tests%s" % (len(tests), ", would update" if dry else "")


# ---------------------------------------------------------------- the final address of every page
OWN_LINK = re.compile(r"""(?<=["'])(\.?/|(?:\.\./)+)?((?:[\w%-]+/)*)([\w%-]+)\.html([#?][^"'\\\s<>]*)?(?=\\?["'])""")


def clean_links(text, page):
    """Links to pages of this site use the address Cloudflare serves: without ".html" and without "index.html". The other form works
    too, but is redirected each time. It reads whole quoted values, in the page and in its data; a value that is not a file is left alone."""
    folder = os.path.dirname(page)

    def fix(m):
        up, dirs, name, rest = m[1] or "", m[2], m[3], m[4] or ""
        path = dirs + name + ".html" if up == "/" else os.path.normpath(os.path.join(folder, up + dirs + name + ".html"))
        if not os.path.isfile(path):
            return m[0]
        if name != "index":
            return up + dirs + name + rest
        if rest == "#home" and os.path.normpath(path) == "index.html":
            rest = ""
        return (up + dirs or "./") + rest
    text = OWN_LINK.sub(fix, text)
    return re.sub(r"\bopensourcenursing\.ca/((?:[\w-]+/)*)([\w-]+)\.html\b", lambda m: "opensourcenursing.ca/" + m[1] + ("" if m[2] == "index" else m[2]), text)


def link_pages(dry):
    """The course backups are made by a script of their own (_tools/course_backup), and only need this step from here."""
    n = 0
    for page in sorted(glob.glob("pnur*/*.html")):
        with open(page, encoding="utf-8", newline="") as fh:
            text = fh.read()
        new = clean_links(site_look(page, site_footer(page.replace("\\", "/"), text)), page.replace("\\", "/"))
        new = new.replace('<div class="table-wrap">', '<div class="table-wrap" tabindex="0">')      # a wide table that scrolls on a phone, for the keyboard
        if new != text:
            n += 1
            if not dry:
                with open(page, "w", encoding="utf-8", newline="") as fh:
                    fh.write(new)
    return "links: %d pages of the course backups" % n if n else None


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


def text_size(page, text):
    """Sizes that follow the text size a reader sets in the browser: 900px becomes 56.25em in a width rule, and 14px
    becomes .875rem in a font size. At the usual setting (16px) they are the same to the pixel. In a chapter only the
    shared blocks (id="osn-...") get new font sizes: its own styles already follow the reader. The simulators and the
    drawn games keep theirs, because their screens are laid out in pixels."""
    if page.startswith("games/") and page != "games/index.html":
        return text
    chapter = kind_of(page) in BOOKS and chapter_data(text)

    def short(px, unit):
        return ("%.6f" % (float(px) / 16)).rstrip("0").rstrip(".").replace("0.", ".", 1 if float(px) < 16 else 0) + unit

    def style(m):
        css = re.sub(r"\(((?:min|max)-width:\s*)([\d.]+)px\)", lambda w: "(" + w[1] + short(w[2], "em") + ")", m[2])
        if not chapter or re.search(r'\bid="osn-', m[1]):
            css = re.sub(r"(\bfont-size:\s*)([\d.]+)px", lambda w: w[1] + short(w[2], "rem"), css)
            css = re.sub(r"(\bfont:[^;}/]*?\s?)([\d.]+)px(?=[/ ])", lambda w: w[1] + short(w[2], "rem"), css)
        return m[1] + css + m[3]
    text = re.sub(r"(<style\b[^>]*>)(.*?)(</style>)", style, text, flags=re.S)
    return re.sub(r"window\.innerWidth ?<= ?900\b", 'matchMedia("(max-width:56.25em)").matches', text)


def update_sitemap(dry):
    if not os.path.exists("sitemap.xml"):
        return None
    with open("sitemap.xml", encoding="utf-8", newline="") as fh:
        text = fh.read()
    new = text
    # every public page is listed: one that names its own address (rel="canonical") and is not marked noindex
    for f in sorted(glob.glob("*.html") + glob.glob("*/*.html") + glob.glob("games/*/index.html")):
        with open(f, encoding="utf-8") as fh:
            head = fh.read().split("</head>", 1)[0]
        own = re.search(r'<link rel="canonical" href="(%s/[^"#?]*)"' % re.escape(SITE), head)
        if not own or re.search(r'<meta name="robots"[^>]*noindex', head) or "<loc>%s</loc>" % own[1] in new:
            continue
        if os.path.normpath(loc_file(own[1])) == os.path.normpath(f):
            line, folder = "  <url><loc>%s</loc></url>\n" % own[1], own[1].rsplit("/", 1)[0] + "/"
            at = max(new.rfind("<loc>" + folder), new.rfind("<loc>" + SITE + "/")) if folder == SITE + "/" else new.rfind("<loc>" + folder)
            at = new.index("\n", at) + 1 if at >= 0 else new.index("</urlset>")
            new = new[:at] + line + new[at:]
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
    if page.startswith("Survival_Math/") or page in ("Clinical_Nursing_Skills/index.html", "Clinical_Nursing_Skills/reference.html", "Medical-Surgical_Nursing/index.html"):
        parts.append(SM_CSS)
        parts.append("@media (max-width:19em){body :is(p,li,dt,dd,h1,h2,h3,td,th,a){overflow-wrap:anywhere}main dl,main dl>div{display:block!important}}")      # very large text
    if not parts:
        return None
    return '<style id="osn-a11y-fixes">\n/* Colour contrast fixes found by axe-core (optimize_site.py) */\n' + "\n".join(parts) + "\n</style>\n"

# ---------------------------------------------------------------- header logo in the chapters
LOGO_DIR = IMG_DIR + "/logo"
LOGO_CSS = """/* Header logo (optimize_site.py), drawn by _tools/make_logo_files.py. The title has a light and a dark version. */
html body .osn-header [class*="crest"]{display:block!important;flex:none;width:auto!important;height:auto!important;min-width:0!important;padding:0!important;background:none!important;border:0!important;border-radius:0!important;box-shadow:none!important}
.osn-logo-mark{display:block;height:54px;width:auto;max-width:none;margin:0;border:0;border-radius:0;background:none}
.osn-logo-title{display:block;width:304px;max-width:100%;height:auto;margin:0;border:0;border-radius:0;background:none}
html .osn-tagline.osn-tagline{display:block;margin:.15rem 0 0;padding:0;font-size:.8125rem;font-weight:400;font-style:normal;letter-spacing:0;line-height:1.35;text-transform:none}
.osn-logo-title.on-dark{display:none}
html[data-theme="dark"] .osn-logo-title.on-dark{display:block}
html[data-theme="dark"] .osn-logo-title.on-light{display:none}
@media (prefers-color-scheme:dark){html:not([data-theme="light"]) .osn-logo-title.on-dark{display:block}html:not([data-theme="light"]) .osn-logo-title.on-light{display:none}}
@media (max-width:700px){.osn-logo-mark{height:42px}.osn-logo-title{width:min(228px,50vw)}}
@media print{html .osn-logo-title.on-dark{display:none!important}html .osn-logo-title.on-light{display:block!important}html :is(.btn,button[type=submit],main ol>li)::before,html :is(.btn,button[type=submit]){-webkit-print-color-adjust:exact;print-color-adjust:exact}}
@media (max-width:37.5em){.osn-header.osn-header :is(.osn-tagline,.osn-sub,.brand-sub,.brand .sub,.brand>span:not([class])):not(:has(img)){display:none}}      /* one line on a phone in every chapter */
body:has(main.sm-wide){--osn-edge:max(clamp(1rem,4vw,3rem),calc(50% - 31rem + clamp(1rem,4vw,3rem)))}      /* the contents, glossary and sheet pages: header, text and footer start on one line */
body:has(main.sm-wide) :is(.osn-header.osn-header,footer.osn-footer){padding-left:var(--osn-edge)!important;padding-right:var(--osn-edge)!important}
@media screen{:root[data-theme="dark"] main.sm-wide :is(h1,h2,h3,.ti,.sm-part,.gloss dt){color:#C9D8EA!important}}      /* dark theme: the same heading blue as the chapters */
@media screen and (prefers-color-scheme:dark){:root:not([data-theme="light"]) main.sm-wide :is(h1,h2,h3,.ti,.sm-part,.gloss dt){color:#C9D8EA!important}}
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


def chevrons(text):
    """Buttons and links use one arrow, the chevron. In the chapters book_look.js does this, because their own code draws the buttons."""
    text = re.sub(r"(<(?:a|button)\b[^<>]*>)\s*(?:\u2190|&larr;)\s*", "\\1\u2039 ", text)
    return re.sub(r"\s*(?:\u2192|&rarr;)\s*(</(?:a|button)>)", " \u203a\\1", text)


FOOTER_CSS = """/* Footer, Home link and plain list links in the homepage's style (optimize_site.py) */
.footer-links{gap:8px}
.foot-link{display:inline-flex;align-items:center;min-height:36px;padding:4px 12px;border:1.5px solid var(--line-strong);border-radius:6px;font-weight:600;color:var(--primary);text-decoration:none}
.foot-link:hover{border-color:var(--primary);background:var(--primary-soft)}
@media (max-width:48em),(pointer:coarse){.foot-link{min-height:44px}}
.back{margin:0 0 8px}
main.page li>a:not([class]){color:var(--primary);font-weight:600;text-decoration-thickness:1px;text-underline-offset:3px}
"""


FOOT_COLUMNS = [      # the four lists of links in the footer: name, and the address from the site folder
    ("Simulator and games", [("EHR Simulator", "ehrsim"), ("Critical Cues", "games/critical-cues/"), ("Rosie&#39;s Rounds", "games/rosies-rounds/")]),
    ("Textbooks", [("Medical-Surgical Nursing", "Medical-Surgical_Nursing/"), ("Clinical Nursing Skills", "Clinical_Nursing_Skills/"), ("Survival Math", "Survival_Math/"), ("Search", "search")]),
    ("About", [("Author and CV", "about#author"), ("On the use of AI", "about#ai"), ("Reviewers", "reviewers"), ("Instructors", "instructor-files")]),
    ("This site", [("Errata and corrections", "errata"), ("Accessibility", "accessibility"), ("Privacy", "privacy")]),
]


def footer_html(page, tag, pre=None, theme=True):
    """The footer of every page: the licence, the four lists of links, and the Theme button on pages that are not chapters."""
    pre = rel_prefix(page) if pre is None else pre
    logo = os.path.basename(sorted(glob.glob(LOGO_DIR + "/osn-title-dark-*.svg"))[-1])
    out = [tag, '  <div class="ft">', '    <div class="ft-brand"><img class="ft-logo" src="%sassets/img/logo/%s" width="1056" height="102" alt="">' % (pre, logo),
           '      <p><span class="ft-name"><strong>OpenSourceNursing.ca</strong>: </span>Written and maintained by <strong>Andrew Lee, BEd, BN, MN, RN, CCN(C)</strong>.</p>',
           '      <p>All textbooks, lecture presentations, and clinical tools are licensed under <a class="ft-a" href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener">Creative Commons CC BY-NC-SA 4.0</a>.</p>',
           '      <p class="ft-mail">Contact: <a class="ft-a" href="mailto:andrew@opensourcenursing.ca">andrew@opensourcenursing.ca</a></p>']
    if theme:
        out.append('      <button type="button" class="ft-theme" id="themeBtn" data-osn-theme>Theme: Auto</button>')
    out[-1] += "</div>"
    for name, links in FOOT_COLUMNS:
        if name == "About" and page.startswith(MED_DIR):
            links = [("About this textbook", "medsurg-competency-map")] + links
        out.append('    <div class="ft-col"><p class="ft-h">%s</p><ul>%s</ul></div>' % (name, "".join('<li><a class="ft-a" href="%s%s">%s</a></li>' % (pre, to, label) for label, to in links)))
    return "\n".join(out + ["  </div>", "</footer>"])


def site_footer(page, text):
    """The footer of the site's own pages (search, errata, games...), and the Home button at the top of them."""
    foot = re.search(r'<footer class="site-footer">.*?</footer>', text, re.S)
    if not foot:
        return text
    text = text.replace(foot.group(0), footer_html(page, '<footer class="site-footer">'))
    text = text.replace('<p class="back"><a class="btn outline sm"', '<p class="back"><a class="foot-link"')
    return text if ".foot-link{" in text and 'id="osn-footer"' not in text else set_block(
        text, "osn-footer", '<style id="osn-footer">\n%s</style>\n' % FOOTER_CSS, "head-end")


PAGE_HEAD = re.compile(r'(<main class="page[^>]*>\s*)(?!<div class="osn-head">)((?:<p class="back">.*?</p>\s*)?(?:<p class="kicker">.*?</p>\s*)?<h1\b.*?</h1>(?:\s*<p class="lead"[^>]*>.*?</p>)?)', re.S)


BARE_HEAD = re.compile(r'<main id="main" tabindex="-1">(\s*)(<h1\b.*?</h1>(?:\s*<p>.*?</p>)?)', re.S)


def bare_page(page, text):
    """The pages that are not built like the others (page not found, no internet, the faculty section): the same title band and footer."""
    text = BARE_HEAD.sub(lambda m: '<main class="page bare" id="main" tabindex="-1">' + m[1] + '<div class="osn-head">' + m[1] + m[2].replace("<p>", '<p class="lead">') + m[1] + "</div>", text, count=1)
    if page != "offline.html":      # the links of the footer would not open there
        text = re.sub(r'\s*<footer class="site-footer">.*?</footer>', "", text, flags=re.S)
        at = text.index("</main>") + len("</main>")
        text = text[:at] + "\n" + footer_html(page, '<footer class="site-footer">', pre="/", theme=False) + text[at:]
    return text


def faculty_look(dry):
    """faculty/ is not one of pages(): it only takes the look of the site from here. Its words, files and sign-in form are left alone."""
    n = 0
    for page in ("faculty/index.html", "faculty/sign-in.html"):
        with open(page, encoding="utf-8", newline="") as fh:
            old = fh.read()
        new = site_look(page, bare_page(page, old))
        if new != old:
            n += 1
            if not dry:
                with open(page, "w", encoding="utf-8", newline="") as fh:
                    fh.write(new)
    return "faculty section: %d pages" % n if n else None


def site_look(page, text):
    """The look of the whole site (_tools/site_look.css), last in the head of the page, and the title of a page in a band of its own."""
    text = PAGE_HEAD.sub(lambda m: m[1] + '<div class="osn-head">\n' + m[2] + "\n</div>", text, count=1)
    with open("_tools/site_look.css", encoding="utf-8") as fh:
        css = fh.read()
    text = re.sub(r'<style id="osn-look">.*?</style>\r?\n?', "", text, flags=re.S)
    return set_block(text, "osn-look", '<style id="osn-look">\n%s</style>\n' % css, "head-end")


# ---------------------------------------------------------------- the example inside "Search this chapter"
SEARCH_HINT = {      # chapters whose example found nothing, or that had none; the others keep their own
    "CNS01": "SBAR, consent", "CNS02": "N95, fit test", "CNS03": "logroll, transfer belt", "CNS04": "Braden, mitred corner", "CNS05": "NEWS2, apical pulse",
    "CNS06": "crackles, capillary refill", "CNS07": "PCA, FLACC", "CNS08": "dysphagia, bolus feed", "CNS09": "bladder scanner, CAUTI", "CNS10": "stoma, enema",
    "CNS11": "midstream urine, MRSA", "CNS12": "eMAR, spacer", "CNS13": "deltoid, ampule", "CNS14": "phlebitis, PICC", "CNS15": "slough, sterile field",
    "CNS16": "chest tube, CPAP", "CNS17": "DVT, ileus", "CNS18": "seizure, restraint", "CNS19": "AED, naloxone", "CNS20": "lochia, Apgar",
    "Ch02": "equity, trauma", "Ch13": "empyema, CURB-65", "Ch14": "spacer, PaCO2", "Ch18": "afterload, tamponade", "Ch27": "dialysis, eGFR", "Ch29": "colposcopy, cystocele",
    "Ch36": "glaucoma, vertigo"}


def search_hint(page, text):
    """An example in the search box has to find something in that chapter. Stops the build if one does not."""
    m, name = re.search(r'<input[^>]*\bid="q"[^>]*>', text), re.split(r"[_.]", os.path.basename(page))[0]
    if not m or not re.match(r"(Ch|CNS|SM)\w+$", name):
        return text
    box = m.group(0)
    if name in SEARCH_HINT:
        hint = 'placeholder="e.g. %s"' % SEARCH_HINT[name]
        body = re.sub(r"<[^>]+>", "", text[text.index('id="data"'):]).lower()
        lost = [w for w in SEARCH_HINT[name].split(", ") if w.lower() not in body]
        assert not lost, "%s: the search box suggests %s, which is not in the chapter" % (name, lost)
        box = re.sub(r'placeholder="[^"]*"', hint, box) if "placeholder=" in box else box[:-1] + " " + hint + ">"
    return text.replace(m.group(0), box.replace('placeholder="e.g., ', 'placeholder="e.g. '))


def book_footer(page, text):
    """The footer of a chapter, contents or reference page: the same as on the site's own pages."""
    foot = re.search(r'<footer class="osn-footer"[^>]*>.*?</footer>', text, re.S)
    if not foot:
        return text
    assert "mailto:" in foot.group(0), "a footer this step does not know"
    text = text.replace(foot.group(0), footer_html(page, '<footer class="osn-footer" role="contentinfo">', theme='id="side"' not in text))
    text = re.sub(r'(<footer class="osn-footer".*?</footer>)\s*</main>(\s*</div>)?', r"</main>\2\n\1", text, flags=re.S)      # Chapter 36 had it inside the text
    return re.sub(r'<style id="osn-foot">.*?</style>\r?\n?', "", text, flags=re.S)


# ---------------------------------------------------------------- "Continue reading" on the homepage
PLACE = r'''<script id="osn-place">
/* Remembers the last page opened in each chapter, on this device only, for "Continue reading" on the homepage
   (optimize_site.py), and how much of it was read, for the chapter lists. Kept in localStorage "osn-places", newest first. */
(function(){
  var KEY = "osn-places", D = null;
  if(!/^http/.test(location.protocol)) return;
  function note(){
    var id = decodeURIComponent(location.hash.slice(1));
    if(!id || id === "home") return;   /* the opening page is not a place to come back to */
    try {
      D = D || JSON.parse(document.getElementById("data").textContent);
      var page = D.pages.filter(function(p){ return p.id === id; })[0];
      if(!page) return;
      var M = D.meta, side = document.getElementById("side");
      var n = /(\d+) of (\d+) pages/.exec(side ? side.textContent : "");
      var path = location.pathname.replace(/\.html$/, "");
      var box = document.createElement("div"); box.innerHTML = page.title || "";
      var all = JSON.parse(localStorage.getItem(KEY) || "[]").filter(function(x){ return x.u !== path; });
      all.unshift({ u: path, p: id, c: M.label || "Chapter " + M.chapter, t: M.title, h: box.textContent, n: n ? +n[1] : 0, of: n ? +n[2] : 0 });
      localStorage.setItem(KEY, JSON.stringify(all.slice(0, 100)));
    } catch(e){}
  }
  function soon(){ setTimeout(note, 60); }   /* after the chapter has drawn the page and counted it */
  window.addEventListener("hashchange", soon);
  window.addEventListener("pagehide", note);   /* the count may have gone up since */
  soon();
})();
</script>
'''


# ---------------------------------------------------------------- "Questions to go over again" under the cases and practice questions
AGAIN_CSS = r'''<style id="osn-again-css">
.osn-again{margin:2rem 0 1.5rem;padding:1rem 0 0;border-top:2px solid var(--line-strong,var(--line,#8A94A6))}
.osn-again h2{margin:0 0 .4rem!important;padding:0!important;border:0!important;font-size:1.2rem!important}
.osn-again ul{margin:.4rem 0 0;padding:0;list-style:none}
.osn-again li{margin:0;padding:.55rem 0;border-bottom:1px solid var(--line,#D5DAE3)}
.osn-again li:last-child{border-bottom:0}
@media print{.osn-again{display:none!important}}
</style>
'''
AGAIN = r'''<script id="osn-again">
/* Under the cases and practice questions: the questions this reader has missed in the chapter, each with a link to it
   (optimize_site.py). The chapters save an answer as {ok} or {correct}; Chapter 15 saves only the choice, Chapter 23 has "res". */
(function(){
  "use strict";
  var D, main = document.querySelector("main"), go = "";
  try { D = JSON.parse(document.getElementById("data").textContent); } catch(e){ return; }
  if(!main || !D.meta || !D.questions || !D.questions.length) return;
  var pageOf = {}; D.pages.forEach(function(p){ (p.qids || []).forEach(function(q){ pageOf[q] = p; }); });
  function right(st, q){
    if(st.res && q.id in st.res) return st.res[q.id];
    var a = (st.ans || st.q || {})[q.id];
    if(!a || a.done === false || a.checked === false) return null;
    if(typeof a.ok === "boolean") return a.ok;
    if(typeof a.correct === "boolean") return a.correct;
    return a.checked && a.sel && q.ans ? a.sel.slice().sort().join() === q.ans.slice().sort().join() : null;
  }
  function missed(){
    var st = {}; try { st = JSON.parse(localStorage.getItem(D.meta.store)) || {}; } catch(e){}
    return D.questions.filter(function(q){ return pageOf[q.id] && right(st, q) === false; });
  }
  function card(id){
    var re = new RegExp("(^|[^a-z0-9])" + id + "$", "i");
    return [].filter.call(main.querySelectorAll(".bk-q"), function(c){
      var i = c.querySelector("input:not([name^=qf-]),button.opt");
      return [c.id, c.getAttribute("data-q"), c.getAttribute("data-qid"), c.getAttribute("data-qf"), i && i.name].some(function(s){ return s && re.test(s); });
    })[0];
  }
  function text(h){ var e = document.createElement("div"); e.innerHTML = h; var s = e.textContent.replace(/\s+/g, " ").trim(); return s.length > 110 ? s.slice(0, 110).replace(/\s+\S*$/, "") + "…" : s; }
  function show(id, n){
    var c = card(id);
    if(!c){ if(n) setTimeout(function(){ show(id, n - 1); }, 60); return; }
    c.style.scrollMarginTop = "90px"; c.scrollIntoView({behavior: "instant"}); c.tabIndex = -1; c.focus({preventScroll: true});
  }
  function draw(){
    var here = location.hash.slice(1), p = D.pages.filter(function(p){ return p.id === here; })[0], old = main.querySelector(".osn-again");
    var list = p && (p.qids || []).length ? missed() : [], key = here + list.map(function(q){ return q.id; });
    if(old && old.getAttribute("data-key") === key) return;
    if(old) old.remove();
    if(!list.length) return;
    var pager = main.querySelector(".pager"), last = main.querySelectorAll(".bk-q"); last = last[last.length - 1];
    if(!pager && !last) return;
    var s = document.createElement("section"), h = document.createElement("h2"), t = document.createElement("p"), ul = document.createElement("ul");
    s.className = "osn-again"; s.setAttribute("data-key", key); s.setAttribute("aria-labelledby", "osn-again-h"); h.id = "osn-again-h";
    h.textContent = "Questions to go over again";
    t.textContent = "You missed " + (list.length === 1 ? "1 question" : list.length + " questions") + " in this chapter. Read the rationale, then try again.";
    list.forEach(function(q){
      var li = document.createElement("li"), a = document.createElement("a");
      a.href = "#" + pageOf[q.id].id; a.textContent = "Question " + q.n; a.setAttribute("data-again", q.id);
      li.appendChild(a); li.appendChild(document.createTextNode(": " + text(q.stem))); ul.appendChild(li);
    });
    s.append(h, t, ul);
    if(pager) pager.parentNode.insertBefore(s, pager); else last.parentNode.appendChild(s);
  }
  main.addEventListener("click", function(e){
    var a = e.target.closest && e.target.closest("a[data-again]");
    if(!a){ setTimeout(draw, 80); return; }
    go = a.getAttribute("data-again");
    if(a.hash === location.hash){ e.preventDefault(); show(go, 0); go = ""; }
  });
  function soon(){ setTimeout(function(){ draw(); if(go){ show(go, 20); go = ""; } }, 80); }
  window.addEventListener("hashchange", soon);
  if(document.readyState === "complete") soon(); else window.addEventListener("load", soon);
})();
</script>
'''


# ---------------------------------------------------------------- "Start this page over" on pages with questions
OVER_CSS = r'''<style id="osn-over-css">
.osn-over{clear:both;display:flex;flex-wrap:wrap;align-items:center;gap:.5rem 1rem;margin:1.2rem 0}
.osn-over span{font-weight:600}
.osn-over button{min-height:44px;padding:.5rem 1rem;border:1.5px solid var(--line-strong,#66768A);border-radius:6px;background:var(--surface,#fff);color:var(--ink,#1F2933);font:inherit;font-weight:700;cursor:pointer}
@media print{.osn-over{display:none!important}}
</style>
'''
OVER = r'''<script id="osn-over">
/* Clears every answer on the open page, by pressing each question's own "Try again" (optimize_site.py). When a page is
   opened with two or more answers, the button is above the questions; while you work, it is below them. A page with
   its own reset button is left alone. */
(function(){
  "use strict";
  var main = document.querySelector("main"), top = false, busy = false;
  if(!main || !document.getElementById("data")) return;
  function seen(e){ return e.getClientRects().length > 0; }
  function cards(){ return [].filter.call(main.querySelectorAll(".bk-q"), seen); }
  /* "Try again" of each answered question. Many chapters show that button from the start, so look for the feedback too. */
  function again(){
    return cards().map(function(q){
      var fb = [].some.call(q.querySelectorAll("[class*=feedback],.fb,[class*=rationale],.rat,.verdict,[role=status]"), function(e){ return seen(e) && e.textContent.trim().length > 40; });
      return fb && [].filter.call(q.querySelectorAll("button"), function(b){ return /^\s*try (this )?again\s*$/i.test(b.textContent) && seen(b); })[0];
    }).filter(Boolean);
  }
  function own(){ return [].some.call(main.querySelectorAll("button"), function(b){ return !b.closest(".osn-over,.bk-q") && /^\s*(reset|clear|start) .*(page|case|questions|over)/i.test(b.textContent); }); }
  function draw(opened){
    if(busy) return;
    var old = main.querySelector(".osn-over"), c = cards(), n = again().length;
    if(opened) top = n > 1;
    if(n < 2 || c.length < 2 || own()){ if(old) old.remove(); return; }
    var key = (top ? "top" : "end") + n + "/" + c.length;
    if(old && old.getAttribute("data-key") === key) return;
    if(old) old.remove();
    var d = document.createElement("div"), s = document.createElement("span"), b = document.createElement("button");
    d.className = "osn-over"; d.setAttribute("data-key", key);
    s.textContent = "You have answered " + n + " of the " + c.length + " questions on this page.";
    b.type = "button"; b.textContent = "Clear them and start over"; b.addEventListener("click", over);
    d.append(s, b);
    if(top) c[0].parentNode.insertBefore(d, c[0]); else c[c.length - 1].after(d);
  }
  function over(){ if(!busy){ busy = true; clear(0, 0); } }
  function clear(n, quiet){      /* some chapters redraw the page after each click, so look again before stopping */
    for(var b; n < 200 && (b = again()[0]); n++){ b.click(); quiet = 0; }
    if(quiet < 3 && n < 200){ setTimeout(function(){ clear(n, quiet + 1); }, 60); return; }
    busy = false; top = false; draw(false);
    var f = cards()[0]; if(!f) return;
    f.style.scrollMarginTop = "90px"; f.tabIndex = -1; f.style.outline = "none";
    f.focus({preventScroll: true}); f.scrollIntoView({behavior: "instant"});
  }
  main.addEventListener("click", function(){ setTimeout(function(){ draw(false); }, 90); });
  function soon(){ setTimeout(function(){ draw(true); }, 60); }
  window.addEventListener("hashchange", soon);
  soon();
})();
</script>
'''


# ---------------------------------------------------------------- "How to cite this chapter" on the About page
CITE_CSS = r'''<style id="osn-cite-css">
.osn-cite{display:flex;flex-wrap:wrap;align-items:center;gap:.4rem .9rem;margin:.5rem 0 1.4rem}
.osn-cite button{min-height:44px;padding:.5rem 1rem;border:1.5px solid var(--line-strong,#66768A);border-radius:6px;background:var(--surface,#fff);color:var(--ink,#1F2933);font:inherit;font-weight:700;cursor:pointer}
@media print{.osn-cite{display:none!important}}
</style>
'''
CITE = r'''<script id="osn-cite">
/* A Copy button under "How to cite this chapter" (optimize_site.py). The citation itself is meta.cite: _tools/chapter_record.py */
(function(){
  "use strict";
  var main = document.querySelector("main");
  if(!main) return;
  function draw(){
    if(!/^#about\b/.test(location.hash) || main.querySelector(".osn-cite")) return;
    var h = [].slice.call(main.querySelectorAll("h2,h3,h4")).filter(function(e){ return /\bcite\b/i.test(e.textContent); })[0], p = h && h.nextElementSibling;
    if(!p) return;
    if(!navigator.clipboard) return;
    var d = document.createElement("div"), b = document.createElement("button"), s = document.createElement("span");
    d.className = "osn-cite"; b.type = "button"; b.textContent = "Copy citation"; s.setAttribute("role", "status"); d.append(b, s); p.after(d);
    b.addEventListener("click", function(){
      var text = p.textContent.replace(/\s+/g, " ").trim(), html = p.innerHTML.replace(/ (style|class|target|rel)="[^"]*"/g, "");
      function ok(){ s.textContent = "Copied"; setTimeout(function(){ s.textContent = ""; }, 4000); }
      function plain(){ navigator.clipboard.writeText(text).then(ok, function(){ s.textContent = "Copying is blocked in this browser. Select the citation instead."; }); }
      try { navigator.clipboard.write([new ClipboardItem({"text/plain": new Blob([text], {type: "text/plain"}), "text/html": new Blob([html], {type: "text/html"})})]).then(ok, plain); }      /* keeps the italics in Word */
      catch(e){ plain(); }
    });
  }
  function soon(){ setTimeout(draw, 60); }
  window.addEventListener("hashchange", soon);
  main.addEventListener("click", function(e){ if(!e.target.closest(".osn-cite")) soon(); });
  soon();
})();
</script>
'''


# ---------------------------------------------------------------- "Chapter PDF" on the opening page of a Clinical Skills chapter
CHAPTER_PDF = r'''<script id="osn-pdf">
/* The chapter as a PDF, beside "Start reading" (optimize_site.py). Clinical Skills has a file for each chapter. The other
   books open the unit or book PDF at the page where the chapter starts. */
(function(){
  var PDF = %pdf;
  function draw(){
    var row = document.querySelector("main .osn-x-row"), first = row && row.querySelector("a");
    if(!first || row.querySelector(".osn-pdf")) return;
    var a = document.createElement("a"); a.className = "osn-x-btn osn-pdf"; a.textContent = PDF.name; a.href = PDF.file;
    if(/^chapters\//.test(PDF.file)) a.setAttribute("download", ""); else { a.target = "_blank"; a.rel = "noopener"; }
    first.after(a);
    /* two or more files go together under one "Downloads" button */
    var files = [].filter.call(row.querySelectorAll("a.osn-x-btn"), function(x){ return /\.(pdf|pptx)(#|$)/.test(x.getAttribute("href")); });
    if(files.length < 2) return;
    var box = document.createElement("details"), s = document.createElement("summary"), list = document.createElement("span");
    box.className = "osn-dl"; s.className = "osn-x-btn"; s.textContent = "Downloads"; list.className = "osn-dl-list";
    files.forEach(function(x){ list.append(x); }); box.append(s, list); row.append(box);
    /* near the right edge of the screen, the list opens to the left */
    var side = function(){ list.style.left = list.style.right = ""; if(box.getBoundingClientRect().left + list.offsetWidth > document.documentElement.clientWidth - 8){ list.style.left = "auto"; list.style.right = "0"; } };
    side(); box.addEventListener("toggle", side); window.addEventListener("resize", side);
    box.addEventListener("keydown", function(e){ if(e.key === "Escape" && box.open){ box.open = false; s.focus(); } });
    document.addEventListener("click", function(e){ if(!box.contains(e.target)) box.open = false; });
  }
  draw(); window.addEventListener("hashchange", function(){ setTimeout(draw, 0); setTimeout(draw, 80); });
})();
</script>
'''
REREAD = r'''<script id="osn-reread">
/* After a question is answered: a link to the skill it tests. Each question names its skill in the chapter data.
   Clinical Nursing Skills only: the explanations in Medical-Surgical Nursing link to their sections themselves (optimize_site.py) */
(function(){
  var D = JSON.parse(document.getElementById("data").textContent), Q = {}, P = {};
  D.questions.forEach(function(q){ Q[q.id] = q; });
  D.pages.forEach(function(p){ var m = /^\d+\.\d+/.exec(p.title); if(m) P[m[0]] = p; });
  function draw(){
    [].forEach.call(document.querySelectorAll('main .q[id^="card-"] .feedback'), function(f){
      var q = Q[f.closest(".q").id.slice(5)];
      if(!q || !f.querySelector(".verdict + div") || f.querySelector(".osn-reread")) return;      /* not answered yet, or done */
      var L = (q.skill || []).map(function(s){ return P[s]; }).filter(Boolean), p = document.createElement("p"); if(!L.length) return;
      p.className = "osn-reread"; p.append("Read again: ");
      L.forEach(function(x, i){ var a = document.createElement("a"); a.href = "#" + x.id; a.textContent = x.title; p.append(i ? ", " : "", a); });
      f.append(p);
    });
  }
  function soon(){ setTimeout(draw, 0); setTimeout(draw, 80); }
  document.addEventListener("click", soon); window.addEventListener("hashchange", soon); soon();
})();
</script>
'''
LOST = """<script id="osn-lost">
/* An address the chapter does not have (an old bookmark, a mistyped link) opens the chapter's start page (optimize_site.py). */
(function(){
  function look(){
    var h = location.hash, now = document.querySelector("nav [aria-current],aside [aria-current],#side [aria-current]");
    if(h.length < 2 || h === "#home" || document.querySelector("main .osn-open")) return;
    /* the chapter marks "Start here" as the current page when it does not know an address; Chapter 28 marks nothing */
    if(now ? now.getAttribute("href") !== "#home" : document.getElementById("data").textContent.indexOf('"' + h.slice(1) + '"') >= 0) return;
    try{ if(document.getElementById(decodeURIComponent(h.slice(1)))) return; }catch(e){}
    history.replaceState(null, "", location.pathname + location.search + "#home");
    window.dispatchEvent(new Event("hashchange"));
  }
  look();
  window.addEventListener("hashchange", function(){ setTimeout(look, 0); });
})();
</script>
"""

TERMREAD = r'''<script id="osn-term-read">
/* Under a flashcard: the page of the chapter that explains the term. It is the page where the term is in bold, or else
   the one that uses it most. No line for a term that the chapter's own pages do not use (optimize_site.py) */
(function(){
  var D = JSON.parse(document.getElementById("data").textContent), main = document.querySelector("main"), T = D.terms || [], P = null, found = {};
  if(!T.length || !main) return;
  /* On paper the Key terms page is the whole list, not one flashcard and its buttons */
  function paper(on){
    var old = main.querySelector(".osn-terms-paper"), h, dl;
    if(old) old.remove();
    document.documentElement.classList.remove("osn-terms-on");
    if(!on || location.hash !== "#terms") return;
    h = [].filter.call(main.querySelectorAll(".bk-title,h1"), function(e){ return e.getClientRects().length; })[0];
    if(!h) return;
    if(h.parentElement.matches("header")) h = h.parentElement;      /* chapter 27 */
    dl = document.createElement("dl"); dl.className = "osn-terms-paper";
    T.forEach(function(x){ var b = document.createElement("div"), t = document.createElement("dt"), d = document.createElement("dd"); t.innerHTML = x.t; d.innerHTML = x.d; b.append(t, d); dl.append(b); });
    h.after(dl); document.documentElement.classList.add("osn-terms-on");
  }
  addEventListener("beforeprint", function(){ paper(true); });
  addEventListener("afterprint", function(){ paper(false); });
  function low(s){ return s.toLowerCase().replace(/\u2019/g, "'").replace(/\s+/g, " ").trim(); }
  function text(h){ var t = document.createElement("template"); t.innerHTML = h; return t.content; }
  function where(i){
    if(i in found) return found[i];
    if(!P) P = D.pages.filter(function(p){ return /^(\w+\.\d+ |Introduction)/.test(p.title); }).map(function(p){ var c = text(p.html || p.body || p.content || "");
      return {p: p, t: low(c.textContent), b: [].map.call(c.querySelectorAll("strong,b,dfn"), function(e){ return low(e.textContent).replace(/[.:,]$/, ""); })}; });
    var t = low(text(T[i].t).textContent), all = [t, t.replace(/\s*\([^)]*\)/g, "").trim()].concat((t.match(/\([^)]{2,}\)/g) || []).map(function(x){ return x.slice(1, -1); })), best = null, most = 0;
    var bold = P.filter(function(x){ return x.b.some(function(b){ return all.indexOf(b) >= 0; }); })[0];
    if(!bold) P.forEach(function(x){ var n = 0; all.forEach(function(a){ var at = -1;
      while((at = x.t.indexOf(a, at + 1)) >= 0) if(!/[\w-]/.test(x.t.charAt(at - 1)) && !/^(?!e?s\b)[\w-]/.test(x.t.slice(at + a.length))) n++; }); if(n > most){ most = n; best = x; } });
    return found[i] = (bold || best || {p: null}).p;
  }
  function draw(){
    var card = [].filter.call(main.querySelectorAll(".bk-flash,#fc.card,.card:has(>#fc-card)"), function(e){ return e.getClientRects().length; })[0], old = main.querySelector(".osn-term-read"), hit = -1, at = 1e9, box, page, p, a;
    if(card){
      var s = low(card.textContent);
      T.forEach(function(x, i){ var d = low(text(x.d).textContent), t = low(text(x.t).textContent), k = d.length > 12 && s.indexOf(d) >= 0 ? -1 : s.indexOf(t);
        if(k < 0 && !(d.length > 12 && s.indexOf(d) >= 0)) return;
        if(k < at || (k === at && t.length > low(T[hit].t).length)){ at = k; hit = i; } });
    }
    page = hit >= 0 ? where(hit) : null;
    if(!page){ if(old) old.style.visibility = "hidden"; if(!card && old) old.remove(); return; }
    if(old && old.getAttribute("data-term") === String(hit)) return;
    p = old || document.createElement("p"); p.className = "osn-term-read"; p.style.visibility = ""; p.setAttribute("data-term", hit); p.textContent = "Read about it: ";
    a = document.createElement("a"); a.href = "#" + page.id; a.textContent = page.title; p.append(a);
    if(old) return;
    for(box = card; box.parentElement !== main && !box.parentElement.matches(".bk-wrap") && !box.parentElement.querySelector("dl,.bk-gloss,h1,h2,h3"); ) box = box.parentElement;
    /* below the Previous and Next buttons, so that a long title never moves them */
    for(var n = box.nextElementSibling, i = 0; n && i < 6 && !n.matches("dl,h2,h3,details") && !n.querySelector("dl,h2,h3"); n = n.nextElementSibling, i++)
      if(/^\W*(previous|next)/i.test(n.textContent) || (n.matches("button") && box.matches("button:not(.bk-flash)"))) box = n;
    box.after(p);
  }
  function list(){      /* chapter 28 shows every card at once: the link comes with the definition */
    [].forEach.call(main.querySelectorAll("#cards > .card > .d:not([hidden])"), function(d){
      if(d.querySelector("a")) return;
      var t = low(d.parentElement.querySelector(".t").textContent), i = T.map(function(x){ return low(text(x.t).textContent); }).indexOf(t), page = i >= 0 && where(i), s, a;
      if(!page) return;
      s = document.createElement("span"); s.style.cssText = "display:block;margin-top:.4rem"; a = document.createElement("a"); a.href = "#" + page.id; a.textContent = page.title;
      s.append("Read about it: ", a); d.append(s);
    });
  }
  function both(){ draw(); list(); }
  function soon(){ setTimeout(both, 0); setTimeout(both, 100); }
  ["click", "keyup"].forEach(function(e){ document.addEventListener(e, function(){ if(/term/.test(location.hash)) soon(); }); });
  window.addEventListener("hashchange", soon); soon();
})();
</script>
'''
FIGREF = r'''<script id="osn-figref">
/* "Table 5.4", "Figure 5.2", "Section 5.3" and "Chapter 12" in the text become links when they are on another page.
   The first mention on a page (or in one question) is enough. REFS is made by book_refs() in optimize_site.py from the
   captions and page titles: a number that the book does not have is never a link, so sections of laws stay plain text.
   On the References page only the number that opens a credit is ours; the others belong to the source. */
(function(){
  var REFS = %refs, main = document.querySelector("main"), want = null, KEY = "osn-figref";
  var RX = /\b(Figure|Table|[Ss]ection|Chapter)(s?)\s+((?:\d+|[AB])(?:\.\d+)?)((?:(?:,\s*(?:and\s+|or\s+)?|\s+(?:and|or|to)\s+|–)(?:\d+|[AB])(?:\.\d+)?(?![\w%.]*\w))*)/g;
  var SKIP = ".osn-other,a,button,label,summary,legend,nav,h1,h2,h3,h4,figcaption,caption,script,style,svg,textarea";
  function caption(k){ return [].filter.call(main.querySelectorAll("figcaption,caption"), function(c){ return c.textContent.replace(/\s+/g, " ").trim().split(" ").slice(0, 2).join(" ") === k; })[0]; }
  function link(kind, n, text, scope){
    var k = (kind === "Chapter" && n.indexOf(".") > 0 ? "Section" : kind.charAt(0).toUpperCase() + kind.slice(1)) + " " + n, u = REFS[k], fig = /^[FT]/.test(k);
    if(!u || u === "#" + location.hash.slice(1) || (fig && caption(k)) || scope.querySelector('a[data-ref="' + k + '"]')) return text;
    var a = document.createElement("a"); a.href = u; a.textContent = text; a.setAttribute("data-ref", k); return a;
  }
  function draw(){
    var w = document.createTreeWalker(main, 4), L = [], n, refs = /^#(references|about)$/.test(location.hash);
    while((n = w.nextNode())) if(/\b(Figure|Table|[Ss]ection|Chapter)s?\s+[\dAB]/.test(n.data) && !n.parentElement.closest(SKIP)) L.push(n);
    L.forEach(function(n){
      var x, at = 0, box = document.createElement("span"), scope = n.parentElement.closest(".bk-q") || main;
      if(refs && (n.data.search(/\S/) !== n.data.search(/\b(Figure|Table)\s/) || n.parentElement.closest("p,li,td,div").textContent.trim().indexOf(n.data.trim()) !== 0)) return;
      function add(t){ box.append(t); }
      RX.lastIndex = 0;
      while((x = RX.exec(n.data))){
        if(refs && at) break;
        add(n.data.slice(at, x.index)); at = x.index + x[0].length;
        /* one number: the whole "Table 5.4" is the link; "Sections 1.3 and 1.4": each number is */
        var seen = {querySelector: function(q){ return box.querySelector(q) || scope.querySelector(q); }};
        if(!x[2]){ add(link(x[1], x[3], x[0].slice(0, x[0].length - x[4].length), seen)); add(x[4]); continue; }
        add(x[1] + x[2] + " "); add(link(x[1], x[3], x[3], seen));
        x[4].split(/((?:\d+|[AB])(?:\.\d+)?)(?=,|\s|–|$)/).forEach(function(t, i){ if(t) add(i % 2 ? link(x[1], t, t, seen) : t); });
      }
      if(!box.querySelector("a")) return;
      add(n.data.slice(at)); n.replaceWith.apply(n, [].slice.call(box.childNodes));
    });
  }
  function go(k){
    var c = caption(k), b = c && (c.closest("figure,.tbl,table") || c); if(!b) return;
    if(!b.hasAttribute("tabindex")) b.tabIndex = -1;
    b.focus({preventScroll: true}); window.scrollTo({top: b.getBoundingClientRect().top + window.scrollY - 90, behavior: "instant"});
  }
  function show(k){ [0, 70, 200].forEach(function(ms){ setTimeout(go, ms, k); }); }
  function soon(){ setTimeout(draw, 0); setTimeout(draw, 90); }
  document.addEventListener("click", function(e){
    var a = e.target.closest && e.target.closest("a[data-ref]"), k = a && a.getAttribute("data-ref"); want = null; soon();
    if(!k || !/^[FT]/.test(k) || e.ctrlKey || e.metaKey || e.shiftKey) return;
    if(a.getAttribute("href").charAt(0) === "#") want = k; else try { sessionStorage.setItem(KEY, k); } catch(x){}      /* in another chapter */
  }, true);
  window.addEventListener("hashchange", function(){ var k = want; want = null; soon(); if(k) show(k); });
  try { want = sessionStorage.getItem(KEY); sessionStorage.removeItem(KEY); } catch(x){}
  if(want && !(history.state && history.state.osnY)) show(want);
  want = null; soon();
})();
</script>
'''


def head_words(page):
    """The words of a section's own headings that its title does not have: dialysis, shingles, chest tube."""
    title, words = plain(page["title"]).lower(), {}
    for h in re.findall(r"<h[2-4]\b[^>]*>(.*?)</h[2-4]>", page.get("html") or page.get("body") or page.get("content") or "", re.S):
        h = plain(h)
        if re.match(r"(Practice Story|Clinical Judgment|Scope in Practice|Canadian Context)|[\"\u201c]", h):
            continue
        h = re.sub(r"^(Patient Education|Clinical Safety|Lifespan Considerations|Going Deeper|Advanced)[^:\u2014\u00b7]*[:\u2014\u00b7]\s*", "", h)
        for w in re.findall(r"[^\W_]+(?:-[^\W_]+)*", h.lower()):
            if len(w) > 2 and not re.search(r"\b%s\b" % re.escape(w), title):
                words[w] = 1
    return list(words)


def home_sections(all_pages):
    """For "Find a chapter" on the book's contents page (and the synonyms alone for "Find a lab test" on the homepage): the numbered sections of each med-surg chapter, and the synonyms from search.html
    that lead to one of them (heart attack = myocardial infarction)."""
    chapters = []
    for page in sorted(p.replace("\\", "/") for p in all_pages):
        if re.match(r"Medical-Surgical_Nursing/Ch\d\d_", page):
            with open(page, encoding="utf-8") as fh:
                D = chapter_data(fh.read())
            chapters.append([[p["id"], plain(p["title"]), head_words(p)] for p in D["pages"] if re.match(r"\d+\.\d", plain(p.get("title", "")))])
    # a word that heads many sections (assessment, treatment) finds nothing in particular
    often = collections.Counter(w for c in chapters for s in c for w in s[2])
    for c in chapters:
        for s in c:
            s[2] = " ".join(w for w in s[2] if often[w] <= 12)
    with open("index.html", encoding="utf-8") as fh:
        home = json.loads(re.search(r"var CH_DATA = (\[.*?\]);", fh.read(), re.S)[1])
    hay = " ".join([c["title"] + " " + c["topics"] for c in home] + [t for c in chapters for _, t, _ in c]).lower()
    with open("search.html", encoding="utf-8") as fh:
        same = re.search(r"var SAME = \[(.*?)\]\.reduce", fh.read(), re.S)[1]
    same = [g for g in re.findall(r'"([^"]+)"', same) if any(re.search(r"\b%s\b" % re.escape(w), hay) for w in g.lower().split(", "))]
    # everyday words for a section that is named another way; only for finding a chapter
    same += ["epilepsy, seizures", "gallstones, gallbladder", "vertigo, vestibular", "post-op, postoperative", "tube feeding, enteral nutrition", "delegation, delegating"]
    def block(d):
        return '<script id="osn-sections" type="application/json">%s</script>\n' % json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return {"Medical-Surgical_Nursing/index.html": block({"s": chapters, "same": same}), "index.html": block({"same": same})}


def book_refs(all_pages):
    """{page: {"Table 5.4": "#s5-3", "Section 18.2": "CNS18_Fall_Prevention#s18-2", "Chapter 12": "CNS12_Medications"}}:
    every figure, table, section and chapter of the same book that the chapter mentions, with its address."""
    number, unit = r"(?:\d+|[AB])(?:\.\d+)?", r"(Figure|Table|[Ss]ection|Chapter)s?\s+"
    out = {}
    for folder, rx in (("Medical-Surgical_Nursing", r"Ch(\d\d)_"), ("Clinical_Nursing_Skills", r"CNS(\d\d)_"), ("Survival_Math", r"SM(\d\d|[AB])_")):
        where, texts = {}, {}
        for page in all_pages:
            page = page.replace("\\", "/")
            m = re.match(folder + "/" + rx, page)
            if not m:
                continue
            with open(page, encoding="utf-8") as fh:
                D = chapter_data(fh.read())
            name, own = page.split("/")[1][:-5], "Chapter " + m[1].lstrip("0")
            where.setdefault(own, (page, name, ""))
            for p in D["pages"]:
                t = re.match(r"(\w+\.\d+)(?=\s)", p.get("title", ""))
                if t:
                    where.setdefault("Section " + t[1], (page, name, p["id"]))
                for c in re.findall(r"<(?:figcaption|caption)\b[^>]*>(.*?)</(?:figcaption|caption)>", p.get("html") or p.get("body") or p.get("content") or "", re.S):
                    t = re.match(r"\s*(Figure|Table)\s+(\w+\.\d+)", plain(c))
                    if t:
                        where.setdefault("%s %s" % t.groups(), (page, name, p["id"]))
            texts[page] = (own, re.sub(r"<[^>]+>", "", json.dumps(D, ensure_ascii=False)))
        for page, (own, text) in texts.items():
            refs = {}
            for m in re.finditer(unit + "(%s(?:(?:,\\s*(?:and\\s+|or\\s+)?|\\s+(?:and|or|to)\\s+|–)%s)*)" % (number, number), text):
                for n in re.findall(number, m[2]):
                    k = ("Section" if m[1] == "Chapter" and "." in n else m[1].capitalize()) + " " + n
                    if k in where and k != own:
                        at = where[k]
                        refs[k] = ("" if at[0] == page else at[1]) + ("#" + at[2] if at[2] else "")
            out[page] = dict(sorted(refs.items()))
    return out


PDF_PAGES = os.path.join("_tools", "pdf_pages.json")


def chapter_pdfs(all_pages):
    """{page: {"name": button, "file": address}}. The page numbers come from the bookmarks in each PDF. They are kept in
    _tools/pdf_pages.json with the size of the PDF, and read again (needs pymupdf) when the PDF was rebuilt."""
    try:
        with open(PDF_PAGES, encoding="utf-8") as fh:
            kept = json.load(fh)
    except OSError:
        kept = {}
    now = {}
    for path in sorted(glob.glob("Medical-Surgical_Nursing/units/*.pdf")) + ["Survival_Math/Survival_Math.pdf"]:
        path = path.replace("\\", "/")
        size = os.path.getsize(path)
        if kept.get(path, {}).get("size") != size:
            import pymupdf
            starts = {}
            for _, title, number in pymupdf.open(path).get_toc():
                m = re.match(r"Chapter (\d+) \u00b7" if "/units/" in path else r"(\d+)\. |Appendix ([AB])\. ", title)
                if m:
                    n = m[1] or m[2]
                    starts.setdefault(("Ch%02d" if "/units/" in path else "SM%02d") % int(n) if n.isdigit() else "SM" + n, number)
            kept[path] = {"size": size, "starts": starts}
        now[path] = kept[path]
    out = {}
    for page in all_pages:
        page = page.replace("\\", "/")
        name = os.path.basename(page)
        if page.startswith("Clinical_Nursing_Skills/") and os.path.exists("Clinical_Nursing_Skills/chapters/" + name[:-5] + ".pdf"):
            out[page] = {"name": "Chapter PDF", "file": "chapters/" + name[:-5] + ".pdf"}
        for path, info in now.items():
            number = info["starts"].get(name.split("_")[0])
            if number and path.split("/")[0] == page.split("/")[0]:
                out[page] = {"name": "Unit PDF" if "/units/" in path else "Book PDF", "file": "%s#page=%d" % (path.split("/", 1)[1], number)}
    missing = [p for p in all_pages if re.search(r"/(Ch\d\d|SM\d\d|SM[AB])_", p.replace("\\", "/")) and p.replace("\\", "/") not in out]
    if missing:
        raise SystemExit("No PDF page was found for " + ", ".join(missing))
    return out, json.dumps(now, indent=1, sort_keys=True) + "\n"


# ---------------------------------------------------------------- The site's own pages on paper: a short last line, and no buttons or links that only work on a screen
# the narrowest phones (320 px, or a page made very large): a table gets closer columns and hyphens, so nothing is dragged sideways
NARROW_CSS = '''<style id="osn-narrow">
@media screen and (max-width:22.5em){main table :is(th,td){padding-left:.25rem!important;padding-right:.25rem!important;-webkit-hyphens:auto;hyphens:auto;overflow-wrap:break-word}main .tbl>table:not(.bk-stack,.bk-stack-s,.qtab,.sm-stack){font-size:.84rem!important}}
</style>
'''

SITE_PAPER = '''<style id="osn-site-paper">
@media print{
html body .site-footer{margin:12pt 0 0;padding:5pt 0 0;border:0;border-top:.75pt solid #999;background:none;color:#333;font-size:8.5pt;line-height:1.4;break-inside:avoid}
html body .site-footer-inner{display:block;max-width:none;margin:0;padding:0}
html body :is(.site-footer .footer-links,p.back,#searchMore,#themeBtn){display:none!important}
html body main{min-height:0!important;padding-bottom:0!important;margin-bottom:0!important}
html body main>:last-child{margin-bottom:0}
}
</style>
'''


# ---------------------------------------------------------------- Back to a list that was narrowed with its find box
KEEP_BOX = re.compile(r'id="(?:glFind|logQ|csQ|smQ|rfQ|findq|chSearchInput)"')
KEEP = r'''<script id="osn-keep">
/* Back to a page with a find box (optimize_site.py): the words that were typed, and the place in the list, are kept with the
   page's entry in the browser's history when a link is followed, and put back when the reader returns. */
(function(){
  var IDS = "#glFind,#logQ,#csQ,#smQ,#rfQ,#findq,#chSearchInput,#labFind";
  function links(){ return document.querySelectorAll("main a[href]"); }
  document.addEventListener("click", function(e){
    var a = e.target.closest && e.target.closest("main a[href]"), words = {}, any = false;
    if(!a || a.getAttribute("href").charAt(0) === "#") return;
    [].forEach.call(document.querySelectorAll(IDS), function(i){ if(i.value){ words[i.id] = i.value; any = true; } });
    if(any) try{ history.replaceState({words: words, n: [].indexOf.call(links(), a), top: Math.round(a.getBoundingClientRect().top), key: !e.detail}, ""); }catch(x){}
  });
  var nav = performance.getEntriesByType && performance.getEntriesByType("navigation")[0], was = history.state;
  if(!nav || nav.type !== "back_forward" || !was || !was.words) return;
  history.scrollRestoration = "manual";
  addEventListener("load", function(){
    Object.keys(was.words).forEach(function(id){ var i = document.getElementById(id); if(i){ i.value = was.words[id]; i.dispatchEvent(new Event("input", {bubbles: true})); } });
    var left = 8;
    (function settle(){
      var a = links()[was.n]; if(!a || !a.getClientRects().length){ if(left--) setTimeout(settle, 50); return; }
      scrollBy({top: a.getBoundingClientRect().top - was.top, behavior: "instant"});
      if(was.key) a.focus({preventScroll: true});
      if(left--) setTimeout(settle, 50);
    })();
  });
})();
</script>
'''


# ---------------------------------------------------------------- "On this page": the headings of a long section, in the empty margin of a wide screen
OUTLINE = r'''<script id="osn-outline">
/* "On this page" (optimize_site.py): only on a page with three headings or more that is longer than two screens, and only
   where the margin beside the text has room for it. The buttons leave the address alone, because it names the page. */
(function(){
  var main = document.querySelector("main"); if(!main) return;
  var st = document.createElement("style");
  st.textContent = ".osn-outline{position:fixed;z-index:5;overflow-y:auto;font-size:.875rem;line-height:1.35}.osn-outline[hidden]{display:none}" +
    ".osn-outline p{margin:0 0 .35rem;padding:0 0 0 .75rem;font-size:.8125rem;font-weight:700;color:var(--muted,#4A5566)}.osn-outline ul{list-style:none;margin:0;padding:0;border-left:1px solid var(--line,#D5DCE4)}.osn-outline li{margin:0;padding:0}" +
    ".osn-outline button{display:block;width:100%;min-height:0;margin:0 0 0 -1px;padding:.35rem .5rem .35rem .75rem;border:0;border-left:3px solid transparent;border-radius:0;background:none;color:var(--ink,#1B2430);font:inherit;text-align:left;cursor:pointer}" +
    ".osn-outline button:hover{text-decoration:underline;text-underline-offset:3px}.osn-outline button[aria-current]{border-left-color:#B3261E;font-weight:700}" +
    ".osn-outline button:focus-visible{outline:2px solid currentColor;outline-offset:-2px}@media print{.osn-outline{display:none!important}}";
  document.head.appendChild(st);
  var nav = document.createElement("nav"), H = [], key = "", wait, tick = 0;
  nav.className = "osn-outline"; nav.setAttribute("aria-label", "On this page"); nav.hidden = true;
  nav.innerHTML = '<p aria-hidden="true">On this page</p><ul></ul>'; main.insertAdjacentElement("afterend", nav);
  function top(){ var h = document.querySelector(".osn-header"); return h ? Math.max(0, h.getBoundingClientRect().bottom) : 0; }
  function draw(){
    H = [].filter.call(main.querySelectorAll(".bk-h2"), function(h){ return h.getClientRects().length && !h.closest(".bk-q,aside,figure,.osn-open"); });
    var first = main.querySelector(".bk-wrap") || main, right = H.length ? Math.max.apply(null, H.map(function(h){ return h.getBoundingClientRect().right; }).concat(first.getBoundingClientRect().right)) : 0, room = document.documentElement.clientWidth - right;
    if(H.length < 3 || room < 214 || main.getBoundingClientRect().height < innerHeight * 2){ nav.hidden = true; return; }
    var names = H.map(function(h){ return h.textContent.replace(/\s+/g, " ").trim(); });
    if(names.join("|") !== key){
      key = names.join("|");
      nav.lastChild.replaceChildren.apply(nav.lastChild, names.map(function(t, i){
        var li = document.createElement("li"), b = document.createElement("button"); b.type = "button"; b.textContent = t;
        b.addEventListener("click", function(){ var h = H[i]; if(!h) return; h.setAttribute("tabindex", "-1"); scrollTo({top: h.getBoundingClientRect().top + scrollY - top() - 20, behavior: "auto"}); h.focus({preventScroll: true}); });
        li.append(b); return li;
      }));
    }
    nav.hidden = false; nav.style.left = Math.round(right + 32) + "px"; nav.style.width = Math.min(240, Math.round(room - 48)) + "px";
    place();
  }
  function place(){
    tick = 0; if(nav.hidden) return;
    var t = top(), foot = document.querySelector("footer"), end = foot ? foot.getBoundingClientRect().top - 24 : innerHeight, now = -1;
    nav.style.maxHeight = Math.max(120, innerHeight - t - 56) + "px";
    nav.style.top = Math.min(t + 32, end - nav.offsetHeight) + "px";
    H.forEach(function(h, i){ if(h.getBoundingClientRect().top < t + 120) now = i; });
    if(innerHeight + scrollY >= document.documentElement.scrollHeight - 4) now = H.length - 1;
    [].forEach.call(nav.querySelectorAll("button"), function(b, i){ if(i === now) b.setAttribute("aria-current", "true"); else b.removeAttribute("aria-current"); });
  }
  function soon(){ clearTimeout(wait); wait = setTimeout(draw, 60); }
  new MutationObserver(soon).observe(main, {childList: true, subtree: true});
  addEventListener("resize", soon); addEventListener("load", soon);
  addEventListener("scroll", function(){ if(!tick) tick = requestAnimationFrame(place); }, {passive: true});
  soon();
})();
</script>
'''


# ---------------------------------------------------------------- "Report a mistake on this page" in a chapter's footer
REPORT = r'''<script id="osn-report">
/* Opens the reader's own email program with the book, chapter, page and address filled in (optimize_site.py).
   Words that are selected on the page are quoted. Nothing is sent until the reader sends it. */
(function(){
  var mail = document.querySelector('footer a[href^="mailto:andrew@"],[role=contentinfo] a[href^="mailto:andrew@"]'), data = document.getElementById("data"), D = null, picked = "";
  if(!mail || !data) return;
  var a = document.createElement("a");
  a.textContent = "Report a mistake on this page"; if(mail.className) a.className = mail.className; if(mail.getAttribute("style")) a.setAttribute("style", mail.getAttribute("style"));
  (mail.closest(".osn-foot-mail") || mail).before(a, " ");
  function fill(){
    D = D || JSON.parse(data.textContent);
    var id = decodeURIComponent(location.hash.slice(1)).split("~")[0], P = D.pages, page = P.filter(function(p){ return p.id === id; })[0] || P.filter(function(p){ return id.indexOf(p.id + "-") === 0; })[0] || P[0];
    var book = /Medical-Surgical/.test(location.pathname) ? "Med-Surg" : /Clinical_Nursing/.test(location.pathname) ? "Clinical Skills" : "Survival Math", n = String(D.meta.chapter || "").replace(/^(chapter|appendix)\s+/i, ""),
        where = book + (n ? (/^\d/.test(n) ? ", Ch. " : ", Appendix ") + n : "") + ", " + page.title;
    a.href = mail.getAttribute("href").split("?")[0] + "?subject=" + encodeURIComponent("Correction: " + where) + "&body=" + encodeURIComponent(
      "Page: " + where + "\r\nhttps://opensourcenursing.ca" + location.pathname.replace(/\.html$/, "") + "#" + page.id +
      "\r\n\r\nWhat it says now: " + (picked ? "\u201c" + picked + "\u201d" : "") + "\r\n\r\nWhat is wrong, and a source if you have one: \r\n");
  }
  document.addEventListener("selectionchange", function(){      /* choosing the link clears the selection, so remember it */
    var s = getSelection(), t = String(s).replace(/\s+/g, " ").trim();
    if(t && s.anchorNode && document.querySelector("main").contains(s.anchorNode)) picked = t.slice(0, 300);
  });
  window.addEventListener("hashchange", function(){ picked = ""; fill(); });
  a.addEventListener("pointerdown", fill); a.addEventListener("focus", fill); a.addEventListener("click", fill);
  fill();
  var log = document.querySelector('footer a[href="../errata"],[role=contentinfo] a[href="../errata"]');      /* the corrections page opens at this chapter's own */
  if(log) log.href = "../errata#" + (/Medical-Surgical/.test(location.pathname) ? "med" : /Clinical_Nursing/.test(location.pathname) ? "clinical" : "survival") + "-" + String(D.meta.chapter || "").replace(/^(chapter|appendix)\s+/i, "").toLowerCase();
})();
</script>
'''


# ---------------------------------------------------------------- wide tables in the chapters, the reference page and the competency map
REACH = r'''<script id="osn-reach">
/* A table that scrolls sideways on a phone can be reached and scrolled with the keyboard (optimize_site.py) */
(function(){
  function reach(){
    [].forEach.call(document.querySelectorAll("main .tbl"), function(t){
      var c = t.querySelector("caption"), on = t.scrollWidth > t.clientWidth + 1;
      if(!t.osnReach && t.hasAttribute("tabindex")) return;      /* the chapter sees to it itself */
      if(on){ t.osnReach = 1; t.tabIndex = 0; t.setAttribute("role", "group"); t.setAttribute("aria-label", (c ? c.textContent.trim() : "Table") + ", scrolls sideways"); }
      else if(t.osnReach){ t.osnReach = 0; t.removeAttribute("tabindex"); t.removeAttribute("role"); t.removeAttribute("aria-label"); }
    });
  }
  function soon(){ setTimeout(reach, 80); }
  reach(); window.addEventListener("resize", reach); window.addEventListener("load", reach);
  window.addEventListener("hashchange", soon); document.addEventListener("click", soon);
})();
</script>
'''


# ---------------------------------------------------------------- "5 of 15 pages read" on a book's list of chapters
READ_LIST = r'''<script id="osn-read-list">
/* Beside each chapter this reader has started: how many of its pages were read, on this device (optimize_site.py) */
(function(){
  var places = [], css = document.createElement("style");
  try { places = JSON.parse(localStorage.getItem("osn-places")) || []; } catch(e){}
  css.textContent = ".osn-read{display:block;margin-top:2px;font-size:.88rem;font-weight:600;color:#2A6B45}" +
    "html[data-theme=dark] .osn-read{color:#8FD3A8}@media (prefers-color-scheme:dark){html:not([data-theme=light]) .osn-read{color:#8FD3A8}}";
  document.head.appendChild(css);
  places.forEach(function(x){
    if(!x || !(x.n > 0) || !x.of) return;
    [].forEach.call(document.querySelectorAll("main .sm-lva"), function(a){
      if(a.pathname.replace(/\.html$/, "") !== x.u) return;
      var s = document.createElement("span"); s.className = "osn-read";
      s.textContent = x.n >= x.of ? "All " + (+x.of) + " pages read" : (+x.n) + " of " + (+x.of) + " pages read";
      (a.querySelector(".ti") || a).appendChild(s);
    });
  });
})();
</script>
'''


# ---------------------------------------------------------------- "Next chapter" on the last page of a chapter
# A chapter's text is written and arranged by scripts. Without this the footer shows first and the page jumps as it fills.
STEADY_CSS = '''<style id="osn-steady-css">
html{scroll-behavior:auto!important}      /* a new page opens at its top at once; six chapters used to glide there */
/* Until the page is arranged, only the header shows. If a script fails, the rest appears by itself after 2 seconds. */
@media screen{html.osn-wait body>:not(.skip,.skip-link,.osn-header){opacity:0;animation:osn-show 0s 2s forwards}}
@keyframes osn-show{to{opacity:1}}
</style>
'''
STEADY = '''<script id="osn-steady">
/* Show the page once it is arranged, in one step, so nothing jumps. Added by optimize_site.py. */
(function(){
  var h = document.documentElement, shown = false;
  h.classList.add("osn-wait");
  function show(){
    if(shown) return; shown = true;
    requestAnimationFrame(function(){ requestAnimationFrame(function(){ h.classList.remove("osn-wait"); }); });
    setTimeout(function(){ h.classList.remove("osn-wait"); }, 150);      /* a tab in the background draws no frames */
  }
  document.addEventListener("DOMContentLoaded", function(){
    setTimeout(show, 600);
    if(document.fonts && document.fonts.ready) document.fonts.ready.then(function(){ setTimeout(show, 0); }); else show();
  });
})();
</script>
'''


# Many chapters move the keyboard focus into the text as soon as they open, past "Skip to content", Home and the menu.
START = r'''<script id="osn-start">
/* Keyboard: a chapter opened from its start begins at the top, so the first Tab reaches "Skip to content". After a page
   turn the focus is in the text. "Skip to content" goes to the text of the open page; its address, #main, used to be
   taken for an unknown page, which opened the front page of the chapter. Added by optimize_site.py. */
(function(){
  var main = document.querySelector("main"), D; if(!main) return;
  try { D = JSON.parse(document.getElementById("data").textContent); } catch(e){ return; }
  if(!location.hash){
    document.body.tabIndex = -1; document.body.style.outline = "none";
    document.body.focus({preventScroll: true}); document.body.blur();
    document.body.removeAttribute("tabindex"); document.body.style.outline = "";
  }
  function toText(){
    if(!main.hasAttribute("tabindex")) main.tabIndex = -1;
    main.style.outline = "none"; main.focus({preventScroll: true});
  }
  document.addEventListener("click", function(e){
    var a = e.target.closest && e.target.closest("a.skip-link,a.skip,a[href='#main'],a[href='#content']");
    if(!a || main.contains(a)) return;
    e.preventDefault(); e.stopPropagation();
    toText(); main.scrollIntoView({block: "start", behavior: "instant"});
  }, true);
  window.addEventListener("hashchange", function(){
    var id = location.hash.slice(1);
    if(!D.pages.some(function(p){ return p.id === id; })) return;
    setTimeout(function(){
      var a = document.activeElement;
      if(a && a !== document.body && (main.contains(a) || !/^(A|BUTTON)$/.test(a.tagName))) return;
      toText();
    }, 60);
  });
})();
</script>
'''


# A chapter draws its pages itself and starts each one at the top, so Back used to lose the reader's place.
BACK = r'''<script id="osn-back">
/* Back and Forward return to the line you were reading. The place is kept in the browser's own history for this tab,
   and nowhere else. A page opened from a link still starts at the top. Added by optimize_site.py. */
(function(){
  if(!window.history || !history.replaceState) return;
  var timer = 0, want = null, busy = 0, count = 0;      /* count never goes back, so an old timer cannot act on a newer page */
  function keep(){
    clearTimeout(timer); timer = 0;
    if(busy) return;
    var s = history.state && typeof history.state === "object" ? history.state : {}, y = Math.round(window.scrollY);
    if(s.osnY === y) return;
    var t = {}; for(var k in s) t[k] = s[k];
    t.osnY = y;
    try { history.replaceState(t, ""); } catch(e){}
  }
  function stop(){ busy = 0; }
  function go(y){
    var n = busy = ++count, tries = [0, 60, 180, 400, 800];
    tries.forEach(function(ms, i){
      setTimeout(function(){
        if(busy !== n) return;
        window.scrollTo({top: y, behavior: "instant"});
        if(i === tries.length - 1){ busy = 0; keep(); }
      }, ms);
    });
  }
  function read(s){ return s && typeof s.osnY === "number" && s.osnY > 0 ? s.osnY : null; }
  window.addEventListener("scroll", function(){ clearTimeout(timer); timer = setTimeout(keep, 150); }, {passive: true});
  document.addEventListener("click", keep, true);
  window.addEventListener("pagehide", keep);
  ["wheel", "touchstart", "keydown", "mousedown"].forEach(function(t){ window.addEventListener(t, stop, {passive: true, capture: true}); });
  window.addEventListener("popstate", function(e){ busy = 0; want = read(e.state); });
  window.addEventListener("hashchange", function(){ if(want !== null) go(want); want = null; });
  var first = read(history.state); if(first !== null) go(first);
})();
</script>
'''


# ---------------------------------------------------------------- "In the other books" on the Summary page
OTHER_CSS = r'''<style id="osn-other-css">
.osn-other{margin:2rem 0 1.5rem;padding:1rem 0 0;border-top:2px solid var(--line-strong,var(--line,#8A94A6))}
.osn-other h2{margin:0 0 .4rem!important;padding:0!important;border:0!important;font-size:1.2rem!important}
.osn-other ul+h2{margin-top:1.6rem!important}
.osn-other ul{margin:.4rem 0 0;padding:0;list-style:none}
.osn-other li{margin:0;padding:.55rem 0;border-bottom:1px solid var(--line,#D5DAE3)}
.osn-other li:last-child{border-bottom:0}
@media print{.osn-other{display:none!important}}
</style>
'''
OTHER = r'''<script id="osn-other">
/* At the end of the Summary page: the same topic in the other two books (_tools/other_books.json), and simulations that
   practise it (_tools/sim_reading.json, which also gives the simulator its "Read more" list) (optimize_site.py) */
(function(){
  var BOOKS = %books, SIMS = %sims;
  function list(s, id, title, L){
    if(!L.length) return;
    var h = document.createElement("h2"), u = document.createElement("ul");
    h.id = id; h.textContent = title;
    L.forEach(function(x){ var i = document.createElement("li"), a = document.createElement("a"); a.href = x[0]; a.textContent = x[1]; i.append(a, " (" + x[2] + ")"); u.append(i); });
    s.append(h, u);
  }
  function draw(){
    var main = document.querySelector("main"), pager = main && main.querySelector(".pager"), s = document.createElement("section");
    var old = main.querySelector(".osn-other"), here = location.hash.slice(1) === "summary";
    if(old && !here) old.remove();      /* some chapters keep the end of the page when they change it */
    if(!pager || !here || old) return;
    s.className = "osn-other"; s.setAttribute("aria-label", "More on this topic");
    list(s, "osn-other-h", "In the other books", BOOKS); list(s, "osn-sims-h", "Practise in the EHR simulator", SIMS);
    pager.before(s);
  }
  function soon(){ setTimeout(draw, 0); setTimeout(draw, 80); }
  window.addEventListener("hashchange", soon); document.addEventListener("click", soon); soon();
})();
</script>
'''
OTHER_LIST = os.path.join("_tools", "other_books.json")


def simulations():
    """{chapter: [[address, opening title, "about n minutes"], ...]}, at most three, from _tools/sim_reading.json and ehrsim.html"""
    with open(os.path.join("_tools", "sim_reading.json"), encoding="utf-8") as fh:
        reading = json.load(fh)["ehrsim"]
    with open("ehrsim.html", encoding="utf-8") as fh:
        text = fh.read()
    out = {}
    for sim, targets in reading.items():
        m = re.search(r"\n  id: '%s', n: \d+,.*? minutes: (\d+),\s*card: \['((?:[^'\\]|\\.)*)'" % re.escape(sim), text)
        if not m:
            raise SystemExit("ehrsim.html: simulation %s was not found" % sim)
        for key in dict.fromkeys(t.split(" ", 1)[0] for t in targets):
            rows = out.setdefault(key, [])
            if len(rows) < 3:
                rows.append(["../ehrsim#" + sim, m[2].replace("\\'", "'"), "about %s minutes" % m[1]])
    return out


def other_books(all_pages):
    """{page: (book rows, simulation rows)}. A book row is [address, section title, "Book, Chapter n"], from
    _tools/other_books.json. Stops if a section is not found."""
    with open(OTHER_LIST, encoding="utf-8") as fh:
        want = {k: v for k, v in json.load(fh).items() if k[0] != "_"}
    files, info = {}, {}
    for page in all_pages:
        m = re.match(r"(?:Medical-Surgical_Nursing/(Ch\d\d)|Clinical_Nursing_Skills/(CNS\d\d)|Survival_Math/(SM\d\d|SM[AB]))_", page)
        if m:
            files[m[1] or m[2] or m[3]] = page

    def look(key):
        if key not in info:
            with open(files[key], encoding="utf-8") as fh:
                D = chapter_data(fh.read())
            number = str(D["meta"].get("label") or "Chapter %s" % D["meta"].get("chapter")).split(":")[0]
            book = {"Ch": "Medical-Surgical Nursing", "CN": "Clinical Nursing Skills", "SM": "Survival Math"}[key[:2]]
            pages = [(p["id"], re.sub(r"^[\dA-Z]{1,2}\.\d+\s*", "", plain(p.get("title", "")))) for p in D["pages"]]
            info[key] = (pages, "%s, %s" % (book, number))
        return info[key]
    out, sims = {}, simulations()
    for key, targets in want.items():
        rows = []
        for t in targets:
            k, start = t.split(" ", 1)
            pages, where = look(k)
            hit = [p for p in pages if p[1].startswith(start)]
            if len(hit) != 1:
                raise SystemExit("%s: %s has %d sections that start with %r" % (OTHER_LIST, k, len(hit), start))
            rows.append(["../%s#%s" % (files[k][:-5], hit[0][0]), hit[0][1], where])
        out[files[key]] = (rows, sims.get(key, []))
    return out


NEXT_JS = r'''<script id="osn-next-chapter">
/* The last page of a chapter gets a link to the next chapter, beside "Previous" (optimize_site.py) */
(function(){
  var NEXT = %s;
  function add(){
    var pager = document.querySelector("main .pager") || document.querySelector(".pager");
    if(!pager || pager.querySelectorAll("a").length !== 1 || location.hash.slice(1) !== NEXT.last) return;
    var a = document.createElement("a"), s = document.createElement("small");
    a.className = "next"; a.rel = "next"; a.href = NEXT.file;
    s.textContent = "Next chapter \u2192"; a.appendChild(s); a.appendChild(document.createTextNode(NEXT.title));
    pager.appendChild(a);
  }
  function soon(){ setTimeout(add, 0); }   /* after the chapter has drawn the page */
  window.addEventListener("hashchange", soon);
  if(document.readyState === "complete") soon(); else window.addEventListener("load", soon);
})();
</script>
'''


def next_chapters(all_pages):
    """{page: the next chapter in its book}. The appendixes of Survival Math follow its last chapter."""
    out = {}
    for pattern in (MED_DIR + r"/Ch\d\d_", r"Survival_Math/SM[0-9AB]", r"Clinical_Nursing_Skills/CNS\d\d_"):
        names = sorted(p for p in all_pages if re.match(pattern, p))   # SM15 sorts before SMA
        out.update(zip(names, names[1:]))
    return out


def next_chapter(page, text, following):
    nxt = following.get(page)
    if not nxt:      # the last chapter of a book: also takes out what came with another chapter's page code
        return re.sub(r'<script id="osn-next-chapter">.*?</script>\n?', "", text, flags=re.S)
    with open(nxt, encoding="utf-8") as fh:
        M = (chapter_data(fh.read()) or {}).get("meta", {})
    title = "%s: %s" % (M.get("label") or "Chapter %s" % M.get("chapter"), plain(M.get("title", "")))
    data = {"file": nxt.rsplit("/", 1)[-1], "title": title, "last": chapter_data(text)["pages"][-1]["id"]}
    block = NEXT_JS.replace("%s", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"), 1)
    return set_block(text, "osn-next-chapter", block, "body-end")


# ---------------------------------------------------------------- a search result opens at the words that were found
FOUND = r'''<script id="osn-found">
/* The Search page adds ?find=word|other word to a chapter's address (optimize_site.py). This goes to the first place
   the words appear on that page and highlights them all. It changes nothing in the text itself. */
(function(){
  var m = /[?&]find=([^&]+)/.exec(location.search), main = document.querySelector("main");
  if(!m || !main || !document.createTreeWalker) return;
  var words = [], moved = false, lit = window.CSS && CSS.highlights && window.Highlight;
  try { words = decodeURIComponent(m[1].replace(/\+/g, " ")).split("|").filter(function(w){ return w.length > 1; }).slice(0, 12); } catch(e){ return; }
  if(!words.length) return;
  function plain(s){   /* one character out for each one in, so places in the text stay the same */
    return s.replace(/[\s\S]/g, function(c){ var d = c.normalize ? c.normalize("NFKD").charAt(0).toLowerCase() : c.toLowerCase(); return d.length === 1 ? d : c; });
  }
  function isWord(c){ return !!c && /[a-z0-9]/.test(c); }
  /* The text of each paragraph, heading, list item or cell as one piece, because PaCO<sub>2</sub> is two */
  function pieces(){
    var out = [], w = document.createTreeWalker(main, NodeFilter.SHOW_TEXT), n, last = null;
    var at = document.getElementById(location.hash.slice(1));   /* a heading inside a long page */
    var head = at && /^H[1-6]$/.test(at.tagName) ? at : [].filter.call(main.querySelectorAll("h1,h2"), function(h){ return h.offsetParent; })[0];
    while((n = w.nextNode())){
      var el = n.parentElement;
      if(head && head.compareDocumentPosition(n) & 2) continue;   /* above the heading */
      if(!el || el.closest("script,style,h1,.osn-kicker,[aria-hidden=true]") || !el.offsetParent) continue;
      var box = el.closest("p,li,td,th,h2,h3,h4,h5,dt,dd,figcaption,summary,button,div,section") || main;
      if(!last || last.box !== box) out.push(last = {box: box, text: "", nodes: []});
      last.nodes.push([last.text.length, n]); last.text += n.data;
    }
    return out;
  }
  function spot(piece, at, isEnd){
    for(var i = piece.nodes.length - 1; i > 0; i--) if(piece.nodes[i][0] < at || (!isEnd && piece.nodes[i][0] === at)) break;
    return [piece.nodes[i][1], at - piece.nodes[i][0]];
  }
  function look(){
    var out = [];
    pieces().forEach(function(piece){
      var hay = plain(piece.text);
      words.forEach(function(t){
        for(var i = hay.indexOf(t); i >= 0 && out.length < 400; i = hay.indexOf(t, i + t.length)){
          var end = i + t.length;
          if(isWord(t.charAt(0)) && isWord(hay.charAt(i - 1))) continue;
          if(t.length <= 4 && isWord(t.charAt(t.length - 1)) && isWord(hay.charAt(end)) && !(hay.charAt(end) === "s" && !isWord(hay.charAt(end + 1)))) continue;
          if(t === "ms" && hay.charAt(end) === ".") continue;
          var r = document.createRange(), s = spot(piece, i, false), e = spot(piece, end, true);
          r.setStart(s[0], s[1]); r.setEnd(e[0], e[1]); out.push(r);
        }
      });
    });
    return out.sort(function(x, y){ return x.compareBoundaryPoints(Range.START_TO_START, y); });
  }
  function show(){
    var found = look();
    if(!found.length) return;
    if(lit){
      var st = document.createElement("style");
      st.textContent = "::highlight(osn-found){background-color:#FFE08A;color:#1F2933}";
      document.head.appendChild(st);
      CSS.highlights.set("osn-found", new Highlight(...found));
    }
    if(moved) return;
    var y = found[0].getBoundingClientRect().top + window.pageYOffset - window.innerHeight * 0.3;
    if(y > 60) window.scrollTo(0, y);
  }
  ["wheel", "touchmove", "keydown"].forEach(function(e){ window.addEventListener(e, function(){ moved = true; }, {passive: true, once: true}); });
  function start(){ setTimeout(show, 350); }   /* after the page has set its text beside its figures */
  if(document.readyState === "complete") start(); else window.addEventListener("load", start);
  window.addEventListener("hashchange", function(){   /* another page of the chapter: the search is over */
    if(lit) CSS.highlights.delete("osn-found");
    try { history.replaceState(history.state, "", location.pathname + location.hash); } catch(e){}
  });
})();
</script>
'''


# ---------------------------------------------------------------- one side menu, and the folded "How to use this chapter"
SIDE_CSS = r'''/* ==== One side menu for every chapter (optimize_site.py) ==== */
#side.osn-side{--sm-ink:#1F2933;--sm-title:#1E3A5F;--sm-mute:#536070;--sm-line:#66768A;--sm-track:#D5DCE4;--sm-cur:#E3EAF3;--sm-red:#B3261E;--sm-field:#FFFFFF;--sm-bg:#FFFFFF}
html[data-theme="dark"] #side.osn-side{--sm-ink:#E6EBF1;--sm-title:#E6EBF1;--sm-mute:#A9B5C4;--sm-line:#8A9BB0;--sm-track:#3A4757;--sm-cur:#2A394B;--sm-red:#F07B72;--sm-field:#0F1722;--sm-bg:#16202C;color-scheme:dark}
@media (prefers-color-scheme:dark){html:not([data-theme="light"]) #side.osn-side{--sm-ink:#E6EBF1;--sm-title:#E6EBF1;--sm-mute:#A9B5C4;--sm-line:#8A9BB0;--sm-track:#3A4757;--sm-cur:#2A394B;--sm-red:#F07B72;--sm-field:#0F1722;--sm-bg:#16202C;color-scheme:dark}}
html body #side.osn-side{background:var(--sm-bg)!important}
html body #side.osn-side .brand{margin:0!important;padding:0!important;border:0!important}
html body #side.osn-side .portal-nav-row{display:flex!important;flex-wrap:wrap!important;gap:8px!important;margin:0 0 14px!important;padding:0!important;border:0!important;background:none!important}
html body #side.osn-side .portal-nav-row a{flex:1 1 40%!important;display:inline-flex!important;align-items:center!important;justify-content:center!important;min-height:40px!important;margin:0!important;padding:6px 10px!important;border:1.5px solid var(--sm-line)!important;border-radius:6px!important;background:transparent!important;color:var(--sm-title)!important;font-size:14px!important;font-weight:700!important;line-height:1.2!important;letter-spacing:0!important;text-transform:none!important;text-decoration:none!important;white-space:nowrap}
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
html body #side.osn-side .osn-s-all{display:block;margin:8px 0 0;padding:6px 0;color:var(--sm-title)!important;font-size:14px;font-weight:600;line-height:1.4;text-decoration:underline;text-underline-offset:3px;overflow-wrap:anywhere}
html body #side.osn-side .osn-s-all[hidden]{display:none}
/* search results under the box (chapters 5, 9 and 26) */
.osn-hits p{margin:8px 0 0!important;font-size:13.5px!important;color:var(--sm-mute)}
.osn-hits p:empty{display:none}
.osn-hits ul{list-style:none;margin:6px 0 0;padding:0;max-height:18rem;overflow:auto}
.osn-hits li{margin:0 0 6px;padding:0}
.osn-hits a{display:block;padding:8px 10px;border:1px solid var(--sm-line);border-radius:6px;background:var(--sm-field);color:var(--sm-ink);font-size:13.5px;line-height:1.4;text-decoration:none;overflow-wrap:anywhere}
.osn-hits a:hover{background:var(--sm-cur)}
.osn-hits a strong{display:block;color:var(--sm-title);font-size:14px}
/* on a phone the menu fills the screen below the top bar and scrolls by itself. "align-self:start" made new browsers give it the height of all its lines, so the last ones were out of reach */
@media (max-width:56.25em){html body #side.osn-side{align-self:stretch}}
/* the results of every chapter: a ruled list with one preview each (SIDE_JS) */
html body #side.osn-side :is(#results,#searchResults,#sr) :is(ul,ol,li){list-style:none!important;margin:0!important;padding:0!important;border:0!important;background:none!important}
html body #side.osn-side :is(a,button).osn-r{display:block!important;width:100%!important;min-height:44px!important;margin:0!important;padding:9px 4px!important;border:0!important;border-top:1px solid var(--sm-track)!important;border-radius:0!important;background:none!important;box-shadow:none!important;color:var(--sm-ink)!important;font-size:13.5px!important;font-weight:400!important;line-height:1.45!important;text-align:left!important;text-decoration:none!important;white-space:normal!important;overflow-wrap:anywhere}
html body #side.osn-side .osn-r:hover{background:var(--sm-cur)!important}
html body #side.osn-side .osn-r::after,html body #side.osn-side .osn-r::before{content:none!important}
html body #side.osn-side .osn-r .osn-r-t{display:block!important;margin:0!important;color:var(--sm-title)!important;font-size:14px!important;font-weight:700!important}
html body #side.osn-side .osn-r .osn-r-s{display:block!important;margin:2px 0 0!important;color:var(--sm-ink)!important;font-size:13.5px!important}
html body #side.osn-side .osn-r mark{padding:0 1px;border-radius:2px;background:#FCE7A6;color:#1F2933}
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
  /* The same page stands under the same heading in every menu: Summary ends "Chapter", Key Terms begins "Study" */
  function sort(){
    var L = [].filter.call(toc.querySelectorAll("ul,ol"), function(u){ return !u.parentElement.closest("li"); }), c = L[0], s = L[1];
    function is(li, w){ var x = li && li.querySelector("a"); return !!x && x.getAttribute("href") === w; }
    if(!c || !s) return;
    if(is(s.firstElementChild, "#summary")) c.append(s.firstElementChild);
    if(is(c.lastElementChild, "#terms")) s.prepend(c.lastElementChild);
  }
  sort(); new MutationObserver(sort).observe(toc, {childList: true, subtree: true});
  /* The menu scrolls by itself: when another page opens, bring its line into view. Leave it alone at any other time, so it never moves under the reader's hand. */
  var last = "", soon = 0;
  function show(){
    var a = toc.querySelector("[aria-current]"), s = toc;
    if(!a || a.getAttribute("href") === last || !a.getClientRects().length) return;
    while(s && s !== document.body && !/auto|scroll/.test(getComputedStyle(s).overflowY)) s = s.parentElement;
    if(!s || s === document.body) return;
    var r = a.getBoundingClientRect(), b = s.getBoundingClientRect(), low = Math.min(b.bottom, innerHeight);
    if(b.right <= 0 || b.left >= innerWidth) return;   /* the menu of a phone, while it is closed */
    last = a.getAttribute("href");
    if(r.top < Math.max(b.top, 0) + 8 || r.bottom > low - 8) s.scrollTo({top: s.scrollTop + r.top - b.top - (low - b.top) / 2, behavior: "instant"});
  }
  function later(){ clearTimeout(soon); soon = setTimeout(show, 60); }
  new MutationObserver(later).observe(toc, {childList: true, subtree: true, attributes: true, attributeFilter: ["aria-current"]});
  new IntersectionObserver(later).observe(toc); addEventListener("load", later); later();
  /* On a phone the menu opens at the page being read. In a few chapters it opens above the text and the whole page scrolls. */
  document.addEventListener("click", function(e){
    if(!e.target.closest || !e.target.closest(".osn-header button,.menu-btn")) return;
    setTimeout(function(){
      last = ""; show();
      var on = document.activeElement, a = toc.querySelector("[aria-current]"), r = a && a.getClientRects().length && a.getBoundingClientRect();
      if(r && getComputedStyle(side).position === "static" && innerWidth < 900 && (r.top < 60 || r.bottom > innerHeight)) scrollBy({top: r.top - innerHeight / 2, behavior: "instant"});
      if(r && side.contains(on) && on !== a) a.focus({preventScroll: true});   /* chapters that move the keyboard into the menu: to the same line */
    }, 120);
  });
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
  /* A word that is not in this chapter may be in another: carry it over to the search of all three books */
  var more = document.createElement("a");
  more.className = "osn-s-all"; more.hidden = true;
  q.insertAdjacentElement("afterend", more);
  function offer(){
    var v = q.value.trim();
    more.hidden = v.length < 2;
    more.href = "../search?q=" + encodeURIComponent(v);
    more.textContent = "Search all three books for \u201c" + v + "\u201d";
  }
  q.addEventListener("input", offer);
  window.addEventListener("pageshow", offer);
  /* One preview for the results of every chapter: whole words from the page itself, with the search word marked.
     The chapter still finds the pages and opens them; only the words inside each result are written again. */
  var list = side.querySelector("#results,#searchResults,#sr"), data = document.getElementById("data"), D = null, texts = {};
  if(!list || !data) return;
  function plain(html){
    var d = new DOMParser().parseFromString(String(html || ""), "text/html");
    d.querySelectorAll("script,style,svg,.sr-only,.visually-hidden").forEach(function(e){ e.remove(); });
    d.querySelectorAll("p,li,h1,h2,h3,h4,td,th,tr,div,section,figcaption,caption,summary,dt,dd,br,button").forEach(function(e){ e.after("\u2028"); });
    d.querySelectorAll("span[class],b,strong").forEach(function(e){ if(e.nextSibling && /^[\p{L}\p{N}]/u.test(e.nextSibling.textContent) && /\p{L}{3}$/u.test(e.textContent)) e.after(" "); });
    return d.body.textContent.replace(/\s*\u2028[\s\u2028]*/g, "\u2028").replace(/[^\S\u2028]+/g, " ").replace(/ ([.,;:)])/g, "$1").replace(/^\u2028|\u2028$/g, "").trim();
  }
  function words(x){ return typeof x === "string" ? (x.length > 2 ? x + " " : "") : x && typeof x === "object" ? Object.values(x).map(words).join(" ") : ""; }
  function textOf(p){
    if(texts[p.id] === undefined){
      var t = plain(p.html);
      (p.qids || []).forEach(function(i){ var x = Array.isArray(D.questions) ? D.questions.filter(function(y){ return y.id === i; })[0] : D.questions[i]; if(x) t += " " + plain(x.stem) + " " + plain(words(x.opts)); });
      if(p.kind === "terms" || p.id === "terms") (D.terms || []).forEach(function(x){ t += " " + plain(x.t + ": " + x.d); });
      texts[p.id] = t.indexOf(p.osnT) === 0 ? t.slice(p.osnT.length).trim() : t;
    }
    return texts[p.id];
  }
  function place(t, w){      /* where the word starts, at the start of a word if it can be */
    var low = t.replace(/\u0130/g, "I").toLowerCase(), i = low.indexOf(w), first = i;
    while(i > 0 && /[\p{L}\p{N}]/u.test(t.charAt(i - 1))) i = low.indexOf(w, i + 1);
    return low.length !== t.length ? -1 : i < 0 ? first : i;
  }
  function again(){
    var v = q.value.trim().toLowerCase();
    if(v.length < 2) return;
    D = D || JSON.parse(data.textContent);
    D.pages.forEach(function(p){ if(p.osnT === undefined) p.osnT = plain(p.title); });
    list.querySelectorAll("a,button").forEach(function(a){
      if(a.osnFor === v && a.querySelector(".osn-r-t")) return;
      var id = (a.getAttribute("href") || "").replace(/^[^#]*#?/, "") || a.dataset.id || a.dataset.go, said = a.textContent.replace(/\s+/g, " ").trim(),
          p = D.pages.filter(function(x){ return x.id === id; })[0] || D.pages.filter(function(x){ return said.indexOf(x.osnT) === 0; }).sort(function(x, y){ return y.osnT.length - x.osnT.length; })[0];
      if(!p) return;
      var t = textOf(p), w = v, i = place(t, w);
      if(i < 0) v.split(/\s+/).filter(function(x){ return x.length > 2; }).some(function(x){ i = place(t, w = x); return i >= 0; });
      var name = document.createElement("b"); name.className = "osn-r-t"; name.textContent = p.osnT;
      a.textContent = ""; a.append(name); a.osnFor = v; a.classList.add("osn-r");
      if(i < 0){      /* say where it is without showing the answer */
        var why = (p.qids || []).some(function(n){ var x = D.questions.filter(function(y){ return y.id === n; })[0]; return x && place(plain(words(x.rat)), v) >= 0; });
        if(why){ var note = document.createElement("span"); note.className = "osn-r-s"; note.textContent = "In the explanation of an answer"; a.append(note); }
        return;
      }
      var s = i < 50 ? 0 : t.indexOf(" ", i - 50) + 1, e = Math.min(t.length, i + w.length + 80), line = t.lastIndexOf("\u2028", i - 1) + 1, stop = 0;
      if(s > i) s = i;
      if(line > s) s = line; stop = t.indexOf("\u2028", Math.max(i + w.length, s + 60));      /* a preview starts in the word's own paragraph or table cell */
      if(stop > 0 && stop < e) e = stop;
      while(e < t.length && !/\s/.test(t.charAt(e))) e++;
      var some = document.createElement("span"), m = document.createElement("mark"); some.className = "osn-r-s"; m.textContent = t.slice(i, i + w.length);
      some.append((s && s !== line ? "\u2026 " : "") + t.slice(s, i), m, t.slice(i + w.length, e).replace(/\u2028/g, " ") + (e < t.length && e !== stop ? " \u2026" : ""));
      a.append(some);
    });
  }
  new MutationObserver(again).observe(list, {childList: true, subtree: true});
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


# ---------------------------------------------------------------- the site menu
SITE_MENU = [      # name, address from the site folder, and the pages where it is marked as the current part of the site
    ("Simulator &amp; games", "./#tools", r"games/"),
    ("Textbooks", "./#textbooks", r"(Medical-Surgical_Nursing|Clinical_Nursing_Skills|Survival_Math)/|medsurg-competency-map"),
    ("Study tools", "./#study", r"lab-drill|mixed-practice|practice-test|medsurg-glossary|abbreviations|medications|my-progress"),
    ("Instructors", "instructor-files", r"instructor-files"),
    ("About", "about", r"about"),
    ("Search", "search", r"search"),
]
SEARCH_ICON = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></svg>'
SITE_MENU_CSS = '''<style id="osn-nav-style">
/* The site menu, inside the header (optimize_site.py). A chapter shows it on a wide screen only: its side menu has the same links. */
header:has(>.osn-nav,>*>.osn-nav){--nav-ink:var(--osn-hdr-title,var(--hdr-title,var(--primary,#1E3A5F)));--nav-red:#B3261E}
:root[data-theme="dark"] header:has(.osn-nav){--nav-red:#F07B72}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) header:has(.osn-nav){--nav-red:#F07B72}}
html .osn-nav.osn-nav{flex:0 0 auto;margin:0 0 0 auto;padding:0;border:0;background:none}
html .osn-nav ul{display:flex;gap:0 1.35rem;margin:0;padding:0;list-style:none}
html .osn-nav li{margin:0;padding:0;max-width:none}
html .osn-nav.osn-nav a{box-sizing:border-box;display:inline-flex;align-items:center;gap:.6rem;min-height:44px;padding:3px 0 0;border:0;border-bottom:3px solid transparent;color:var(--nav-ink);font-weight:600;font-size:.9375rem;line-height:1.2;text-decoration:none;white-space:nowrap}
html .osn-nav.osn-nav a:hover{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:4px}
html .osn-nav.osn-nav a[aria-current]{border-bottom-color:var(--nav-red)}
.osn-nav svg{flex:none}
.osn-nav button{display:none}
@media (min-width:60.0625em){.osn-nav .osn-nav-find{justify-content:center;min-width:44px}.osn-nav .osn-nav-find span{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
header.osn-header:has(>.osn-nav:not(.osn-nav-ch)) .booktitle{display:none!important}}
@media (max-width:60em){
header:has(.osn-nav.js) :is(.booktitle){display:none!important}
html .osn-nav.js button{display:flex;align-items:center;gap:.5rem;min-height:44px;margin:0;padding:.4rem .9rem;border:1.5px solid currentColor;border-radius:6px;background:none;color:var(--nav-ink);font:inherit;font-weight:700;font-size:.9375rem;cursor:pointer}
.osn-nav.js ul{display:none}
html .osn-nav.js button[aria-expanded=true]+ul{display:block;position:absolute;z-index:95;top:100%;left:0;right:0;padding:.5rem 16px .75rem;border-bottom:3px solid #B3261E;background:var(--surface,var(--osn-hdr-bg,#fff));box-shadow:0 12px 24px rgba(15,23,34,.22)}
html .osn-nav.js.osn-nav a{display:flex;border-bottom:0;border-left:3px solid transparent;padding:0 0 0 .75rem}
html .osn-nav.js.osn-nav a[aria-current]{border-left-color:var(--nav-red)}
html .osn-nav:not(.js,.osn-nav-ch) ul{flex-wrap:wrap}
}
html .osn-nav.osn-nav-ch{display:none}
@media screen and (min-width:75em){html .osn-nav.osn-nav-ch{display:block}
.osn-header:has(.osn-nav-ch) :is(.book,.osn-book,.booktitle,.book-title,.hdr-book,.bookref,.osn-h-book){display:none!important}
html body #side.osn-side .portal-nav-row a[data-osn-site]{display:none!important}}
@media print{.osn-nav{display:none!important}}
/* One low header, about 60px, on every page with the menu in it. A chapter keeps its own height: its side menu is measured from it. */
@media screen{
html .site-header .site-header-inner{flex-wrap:nowrap;padding-top:8px;padding-bottom:8px}
html .site-header .brand-block{min-width:0}
html .site-header .brand-mark,html .osn-header:has(>.osn-nav:not(.osn-nav-ch)) .osn-logo-mark{height:44px}
html .site-header .brand-title,html .osn-header:has(>.osn-nav:not(.osn-nav-ch)) .osn-logo-title{width:240px}
html .site-header .brand-titles .sub,html .osn-header:has(>.osn-nav:not(.osn-nav-ch)) .osn-tagline.osn-tagline{margin:1px 0 0 1px;font-size:.75rem;line-height:1.3;white-space:nowrap}
html .osn-header.osn-header:has(>.osn-nav:not(.osn-nav-ch)){padding-top:8px;padding-bottom:8px}
/* The links at the foot of a page are small buttons */
html .footer-links{gap:8px;margin:12px 0}
html .foot-link,html footer.osn-footer.osn-footer .osn-foot-links>a{display:inline-flex;align-items:center;min-height:36px;padding:4px 12px;border:1.5px solid var(--line-strong,#66768A);border-radius:6px;font-weight:600;text-decoration:none}
html .foot-link:hover,html footer.osn-footer.osn-footer .osn-foot-links>a:hover{border-color:currentColor;background:rgba(127,127,127,.14);text-decoration:none}
html footer.osn-footer.osn-footer .osn-foot-links{gap:8px}
}
@media screen and (max-width:48em),screen and (pointer:coarse){html .foot-link,html footer.osn-footer.osn-footer .osn-foot-links>a{min-height:44px}}
@media (max-width:40em){html .site-header .brand-titles .sub{display:none}}
/* Chapters: the files under "Downloads" */
main .osn-dl{position:relative;display:inline-block;margin:0}
html main .osn-dl>summary.osn-x-btn{width:auto;list-style:none;cursor:pointer}
html main .osn-dl>summary::-webkit-details-marker{display:none}
html main .osn-dl>summary.osn-x-btn::before{content:none}
html main .osn-dl>summary.osn-x-btn::after{content:"";display:inline-block;width:.45em;height:.45em;margin:0 0 .15em .6em;vertical-align:middle;border:solid currentColor;border-width:0 2px 2px 0;transform:rotate(45deg)}
main .osn-dl-list{position:absolute;z-index:6;top:calc(100% + 6px);left:0;display:grid;gap:8px;padding:10px;border:1px solid var(--line-strong,#66768A);border-radius:8px;background:var(--surface,var(--card,var(--osn-hdr-bg,#fff)));box-shadow:0 10px 24px rgba(15,23,34,.24);white-space:nowrap}
main .osn-dl-list>a.osn-x-btn{margin:0;justify-content:flex-start}
@media (max-width:48em){main .osn-dl[open]{display:block;margin-top:8px}main .osn-dl-list{position:static;width:fit-content;max-width:100%;margin-top:8px;white-space:normal;box-shadow:none}}
html p.back:has(>.foot-link){margin-bottom:16px}
</style>
'''
SITE_MENU_JS = '''<script>
/* On a small screen the menu opens and closes. Without JavaScript the links are simply listed. */
(function(n){
  var b = n.querySelector("button"); n.classList.add("js");
  function set(open){ b.setAttribute("aria-expanded", open); }
  b.addEventListener("click", function(){ set(b.getAttribute("aria-expanded") !== "true"); });
  n.addEventListener("keydown", function(e){ if(e.key === "Escape" && b.getAttribute("aria-expanded") === "true"){ set(false); b.focus(); } });
  n.querySelector("ul").addEventListener("click", function(e){ if(e.target.closest("a")) set(false); });
})(document.currentScript.parentNode);
</script>'''


BOOK_FILES = {"Medical-Surgical_Nursing/index.html": "med", "Clinical_Nursing_Skills/index.html": "cns", "Survival_Math/index.html": "sm"}


def book_files(page, text):
    """The contents page of each book leads to its Word and Canvas files (_tools/make_editable.py)."""
    if page not in BOOK_FILES or "instructor-files" in text:
        return text
    return re.sub(r'(<p class="osn-x-row">.*?)</p>', lambda m: m[1] + '<a class="osn-x-btn" href="../instructor-files#%s">Word and Canvas files</a></p>' % BOOK_FILES[page], text, count=1, flags=re.S)


SIDE_LINKS = [("Simulator &amp; games", "../#tools"), ("Study tools", "../#study"), ("Instructors", "../instructor-files"), ("About", "../about"), ("Search all books", "../search")]


def menu_items(page):
    """The lines of the site menu, with their addresses as seen from this page."""
    pre, items = rel_prefix(page), []
    for name, to, here in SITE_MENU:
        href = "#" + to.split("#")[1] if page == "index.html" and "#" in to else (pre + to.replace("./", "") if pre else to)
        now = "" if not here or not re.match(here, page) else ' aria-current="%s"' % ("page" if page in (to + ".html", to + "index.html") else "true")
        find = name == "Search"
        items.append('<li><a%s href="%s"%s>%s</a></li>' % (' class="osn-nav-find"' if find else "", href, now, SEARCH_ICON + "<span>Search</span>" if find else name))
    return items


def site_menu(page, text):
    """The menu of the site on the homepage and every page that is not a chapter. A chapter has a Menu button of its own in the
    header, so there the menu shows on a wide screen, and on a smaller one the same links are at the top of the side menu."""
    if 'id="side"' in text:
        def row(m):
            home = re.search(r'<a([^>]*?) href="\.\./(?:index\.html(?:#home)?)?">(?:Platform )?Home</a>', m[0])
            old = re.sub(r'\s*<a[^>]*data-osn-site[^>]*>[^<]*</a>', "", m[0])
            links = "".join('<a%s href="%s" data-osn-site>%s</a>' % (home[1], to, name) for name, to in SIDE_LINKS)
            return re.sub(r"\s*</(?:div|nav)>$", lambda e: links + e[0], old)
        text = re.sub(r'<(div|nav) class="portal-nav-row"[^>]*>.*?</\1>', row, text, count=1, flags=re.S)
        text = re.sub(r'<nav class="osn-nav osn-nav-ch".*?</nav>', "", text, flags=re.S)
        nav = '<nav class="osn-nav osn-nav-ch" aria-label="Site"><ul>%s</ul></nav>' % "".join(menu_items(page))
        at = text.index("</header>")
        if text[:at].endswith("</div>") and 'class="osn-header-inner"' in text[at - 1500:at]:      # chapter 36 has a box inside its header
            at -= len("</div>")
        text = text[:at] + nav + text[at:]
        return set_block(text, "osn-nav-style", SITE_MENU_CSS, "head-end")
    if not re.search(r'<header class="(?:site-header|osn-header)"', text):
        return text
    nav = ('<nav class="osn-nav" aria-label="Site"><div><button type="button" aria-expanded="false" aria-controls="siteMenu">Menu</button><ul id="siteMenu">%s</ul></div>%s</nav>'
           % ("".join(menu_items(page)), SITE_MENU_JS))
    text = re.sub(r'\r?\n<nav class="osn-nav".*?</nav>', "", text, flags=re.S)
    text = re.sub(r'<nav class="osn-nav".*?</nav>', "", text, flags=re.S)
    at = text.index("</header>")
    box = re.search(r"\s*</div>\s*$", text[:at]) if 'class="site-header-inner"' in text[:at] else None      # inside the box that holds the logo
    at = box.start() if box else at
    text = text[:at] + nav + text[at:]
    return set_block(text, "osn-nav-style", SITE_MENU_CSS, "head-end")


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
ABOUT_TITLE = re.compile(r'(?:<p class="[^"]*">Back matter</p>)?\s*<h([12])[^>]*>About This Book</h\1>')


def medsurg_about(text):
    """"About This Book" is one text for the 36 med-surg chapters: about() in _tools/medsurg_pdf/book_text.py.
    Each chapter keeps its own title line, if its page needs one, and its own level of headings."""
    if os.path.abspath("_tools/medsurg_pdf") not in sys.path:
        sys.path.insert(0, os.path.abspath("_tools/medsurg_pdf"))
    import book_text
    block = re.search(r'<script[^>]*\bid="data"[^>]*>(.*?)</script>', text, re.S)
    raw, read = block[1], json.JSONDecoder().raw_decode
    meta = json.loads(raw)["meta"]
    for m in re.finditer(r'\{(?="id"\s*:\s*"about")', raw):
        page, end = read(raw[m.start():])
        if page.get("kind") != "about":
            continue
        title = ABOUT_TITLE.match(page["html"].lstrip())
        title = title[0] if title else ""
        level = int(re.search(r"<h([1-6])", page["html"].lstrip()[len(title):])[1])
        html = title + book_text.about(meta, level)
        if html == page["html"]:
            return text
        page["html"] = html
        new = json.dumps(page, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        at = block.start(1) + m.start()
        return text[:at] + new + text[at + end:]
    sys.exit("No About page in this chapter: %s" % meta["title"])


def site_extras(all_pages, dry):
    notes, state, ready, chapters = [], {}, [], {}
    following = next_chapters(all_pages)
    others = other_books(all_pages)
    refs = book_refs(all_pages)
    sections = home_sections(all_pages)
    pdfs, pdf_pages = chapter_pdfs(all_pages)
    if not dry:
        with open(PDF_PAGES, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(pdf_pages)
    for page in all_pages:
        with open(page, encoding="utf-8", newline="") as fh:
            old = fh.read()
        text, done = static_chapter.take_out(shared_code.expand(old)), []      # the chapter with all of its code in it: every step below sees it so
        kind = kind_of(page)
        whole = kind in BOOKS and chapter_data(text)      # a chapter, whose text is also written into the page (static_chapter.py)
        text = set_block(text, "osn-theme-early", THEME_EARLY.replace("</script>", static_chapter.EARLY + "</script>") if whole else THEME_EARLY, "head-start")
        text = set_block(text, "osn-theme-sync", THEME_LATE, "body-end")
        if 'class="site-footer-inner"' in text and kind not in BOOKS:
            text = set_block(text, "osn-site-paper", SITE_PAPER, "head-end")
        if "<table" in text and not re.match(r"(games/|ehrsim|loyalist)", page.replace("\\", "/")):
            text = set_block(text, "osn-narrow", NARROW_CSS, "head-end")
        if KEEP_BOX.search(text) and 'id="data"' not in text:
            text = set_block(text, "osn-keep", KEEP, "body-end")
        if whole:
            text = chapter_record.put_in(text, page)      # when its words last changed, and who reviewed it
        if page.replace("\\", "/").startswith("Medical-Surgical_Nursing/Ch"):
            text = medsurg_about(text).replace('"../index.html#medsurg"', '"./"')      # the book's contents page
        if kind in BOOKS and chapter_data(text):
            text = re.sub(r'(<script[^>]*\bid="data"[^>]*>)(.*?)(</script>)', lambda m: m[1] + raised_digits(m[2]) + m[3], text, count=1, flags=re.S)
            text = set_block(text, "osn-one-h1", ONE_H1, "body-end")
            text = set_block(text, "osn-place", PLACE, "body-end")
            text = set_block(text, "osn-start", START, "body-end")
            text = set_block(text, "osn-steady-css", STEADY_CSS, "head-end")
            text = set_block(text, "osn-steady", STEADY, "head-end")
            text = set_block(text, "osn-back", BACK, "body-end")
            if not page.startswith("Survival_Math/"):
                text = set_block(text, "osn-again-css", AGAIN_CSS, "head-end")
                text = set_block(text, "osn-again", AGAIN, "body-end")
            text = set_block(text, "osn-over-css", OVER_CSS, "head-end")
            text = set_block(text, "osn-over", OVER, "body-end")
            text = set_block(text, "osn-cite-css", CITE_CSS, "head-end")
            text = set_block(text, "osn-cite", CITE, "body-end")
            text = set_block(text, "osn-report", REPORT, "body-end")
            text = set_block(text, "osn-outline", OUTLINE, "body-end")
            if page.replace("\\", "/") in pdfs:
                text = set_block(text, "osn-pdf", CHAPTER_PDF.replace("%pdf", json.dumps(pdfs[page.replace("\\", "/")]), 1), "body-end")
            text = set_block(text, "osn-reach", REACH, "body-end")
            text = set_block(text, "osn-lost", LOST, "body-end")
            text = set_block(text, "osn-figref", FIGREF.replace("%refs", json.dumps(refs[page.replace("\\", "/")], ensure_ascii=False, separators=(",", ":")), 1), "body-end")
            if '"terms"' in text:
                text = set_block(text, "osn-term-read", TERMREAD, "body-end")
            if page.startswith("Clinical_Nursing_Skills/"):
                text = set_block(text, "osn-reread", REREAD, "body-end")
            text = set_block(text, "osn-found", FOUND, "body-end")
            text = next_chapter(page, text, following)
            if others.get(page.replace("\\", "/")):
                rows = [json.dumps(r, ensure_ascii=False).replace("</", "<\\/") for r in others[page.replace("\\", "/")]]
                text = set_block(text, "osn-other-css", OTHER_CSS, "head-end")
                text = set_block(text, "osn-other", OTHER.replace("%books", rows[0], 1).replace("%sims", rows[1], 1), "body-end")
        if kind in BOOKS or page.startswith(BOOK_FOLDERS):
            text = set_block(text, "osn-names", NAMES, "body-end")
            auto = chapter_auto_dark(text)
            if auto:
                text = set_block(text, "osn-chapter-auto-dark", auto, "head-end")
                done.append("Auto theme follows a dark device")
        if page in ("Clinical_Nursing_Skills/index.html", "Survival_Math/index.html", "Medical-Surgical_Nursing/index.html"):
            text = set_block(text, "osn-read-list", READ_LIST, "body-end")
        if page in sections:
            text = set_block(text, "osn-sections", sections[page], "head-end")
        if page == "Clinical_Nursing_Skills/reference.html":
            text = set_block(text, "osn-found", FOUND, "body-end")
        if page in ("Clinical_Nursing_Skills/reference.html", "medsurg-competency-map.html"):
            text = set_block(text, "osn-reach", REACH, "body-end")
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
        new = site_footer(page, text)
        if new != text:
            text = new
            done.append("site footer")
        text = search_words(page, text)
        text, note = share_image(page, text, dry, state)
        if note:
            done.append(note)
        ld = jsonld_for(page, text)
        if ld:
            block = '<script id="osn-jsonld" type="application/ld+json">\n%s\n</script>\n' % json.dumps(ld, ensure_ascii=False, indent=1).replace("</", "<\\/")
            text = set_block(text, "osn-jsonld", block, "head-end")
        text = book_footer(page, text)
        text = search_hint(page, text)
        text = text_size(page, text)
        text = site_menu(page, text)
        text = book_files(page, text)
        if not whole:
            text = chevrons(text)
        text = set_block(text, "osn-touch", '<style id="osn-touch">\n%s\n</style>\n' % TOUCH_CSS, "head-end")
        if page in ("404.html", "offline.html"):
            text = bare_page(page, text)
        text = site_look(page, text)
        text = clean_links(text, page)
        if whole:                                          # last, so the copy has the finished text
            text = static_chapter.put_in(text, chapter_data(text))
            chapters.setdefault(kind, {})[page.replace("\\", "/")] = text
        ready.append((page, old, text, done))
    packed = {}
    for kind, texts in chapters.items():                   # the code that chapters share goes back to assets/code
        new, said = shared_code.pack(texts, kind, dry)
        packed.update(new)
        notes += said
    for page, old, text, done in ready:
        text = packed.get(page.replace("\\", "/"), text)
        if text != old:
            if not dry:
                with open(page, "w", encoding="utf-8", newline="") as fh:
                    fh.write(text)
            notes.append("%s: %s" % (page, ", ".join(done + ["site scripts and structured data"])))
            state["pages"] = state.get("pages", 0) + 1
    if not dry:
        chapter_record.save()
    if state.get("no_pil"):
        notes.append("share images: install Pillow (python -m pip install pillow) to draw images for new or renamed chapters")
    try:
        import make_editable
        old = make_editable.stale()
        if old:
            notes.append("the Word and Canvas files of %d chapters are out of date (%s): run python _tools\\make_editable.py" % (len(old), ", ".join(n.split("_")[0] for n in old[:8]) + (", ..." if len(old) > 8 else "")))
    except ImportError:
        pass
    for step in (build_search, build_practice, build_progress, build_labs, link_pages, faculty_look, update_sitemap):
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
