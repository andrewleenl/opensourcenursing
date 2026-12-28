"""The styles and scripts of the chapters, kept once in assets/code/ instead of inside every chapter.

optimize_site.py works on chapters with all their code written out in <style> and <script> blocks. This file does the first
and the last step around that:

  expand(text)      puts a chapter's code back into it, block by block, readable
  pack(texts)       takes it out again: code that every chapter of a book shares goes to files in assets/code/, whose names
                    hold a fingerprint, so a browser keeps them for a year and a second chapter downloads none of it

What stays in a chapter:
  - three tiny scripts that must run before anything is drawn (KEEP)
  - the code that is that chapter's own. The 36 med-surg chapters were each built with a page script and styles of their own.
    The readable copy is in _tools/chapter_code/ (edit it there, then run optimize_site.py); the chapter holds a shortened copy
    made with esbuild, which comes with wrangler.
  - <script id="osn-page">: the few values the shared scripts need for this chapter (its next chapter, its PDF, its figures)

A build script that uses a finished chapter as its pattern calls expand() on it first."""
import collections
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE = "assets/code"
OWN = "_tools/chapter_code"
ESBUILD = "0.28.2"
KEEP = {"osn-theme-early", "osn-steady", "osn-static-off"}
PART = {"osn-ehr-style", "osn-local-fonts"}      # shared by some of the med-surg chapters: a file of its own, fetched early by the others
BLOCK = re.compile(r'<(style|script)(?: id="([^"]*)")?(?: data-src="([^"#]*)#(\w*)")?>(.*?)</\1>(?:\r?\n)?', re.S)
LINK = re.compile(r'<link rel="stylesheet" href="((?:\.\./)*)(assets/code/[^"]+\.css)">(?:\r?\n)?')
SRC = re.compile(r'<script src="((?:\.\./)*)(assets/code/[^"]+\.js)"(?: onerror="osnPlain\(\)")?></script>(?:\r?\n)?')
HINT = re.compile(r'<link rel="(?:preload|prefetch)" as="(?:style|script)" href="(?:\.\./)*assets/code/[^"]+">(?:\r?\n)?')
PAGE = re.compile(r'<script id="osn-page" type="application/json">\n(.*?)\n</script>(?:\r?\n)?', re.S)
# The values of one chapter inside a shared script. Each group is JSON, or a piece of text between single quotes.
VALUES = {
    "osn-site-tidy": [r"(?m)^  var CFG = (.*);$", r"(?m)^      ('<li>Read the Introduction first: [^'\\]*</li>') \+$"],
    "osn-next-chapter": [r"(?m)^  var NEXT = (.*);$"],
    "osn-other": [r"(?m)^  var BOOKS = (\[.*\]), SIMS = (\[.*\]);$"],
    "osn-pdf": [r"(?m)^  var PDF = (.*);$"],
    "osn-figref": [r"(?m)^  var REFS = (\{.*?\}), main = "],
    "osn-flow": [r"(?m)^  var WIDE = (\[.*?\]), LARGE = (\[.*?\]), MIN = (\{.*?\});$"],
}
_files, _mini = {}, {}


def fingerprint(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:8]


def read(path):
    """A file of this step, with the line ends it was written with (Git may have changed them on this computer)."""
    if path not in _files:
        with open(os.path.join(ROOT, path), encoding="utf-8") as fh:
            _files[path] = fh.read()
    return _files[path]


def write(path, text, dry):
    full = os.path.join(ROOT, path)
    if os.path.exists(full) and read(path) == text:
        return False
    _files[path] = text
    if not dry:
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    return True


# ---------------------------------------------------------------- the files in assets/code
MARK = re.compile(r"/\*#([\w-]*)\*/\n")


def join_css(blocks):
    # the file is two folders away from the pages: ../assets/fonts/x is ../fonts/x from there
    return "".join("/*#%s*/\n%s\n" % (n, c.replace("url(../assets/", "url(../").replace("url('../assets/", "url('../").replace('url("../assets/', 'url("../')) for n, c in blocks)


JS_TOP = '/* The scripts of the chapters, one after the other (_tools/shared_code.py). One that fails does not stop the next. */\nvar OSN_PAGE = JSON.parse(document.getElementById("osn-page").textContent);\n'
JS_ON, JS_OFF = 'if(OSN_PAGE.not.indexOf("%s") < 0) try{\n', "\n}catch(e){ setTimeout(function(){ throw e; }); }\n"


def join_js(blocks):
    return JS_TOP + "".join("/*#%s*/\n%s%s%s" % (n, JS_ON % n, c, JS_OFF) for n, c in blocks)


def split_file(path):
    text = read(path)
    parts = MARK.split(text)
    out = []
    for n, c in zip(parts[1::2], parts[2::2]):
        if path.endswith(".js"):
            on = JS_ON % n
            assert c.startswith(on) and c.endswith(JS_OFF), "%s: block %s" % (path, n)
            out.append((n, c[len(on):-len(JS_OFF)]))
        else:
            out.append((n, re.sub(r"url\((['\"]?)\.\./(?=fonts/|img/)", r"url(\1../assets/", c[:-1])))
    return out


# ---------------------------------------------------------------- code back into a chapter
def tag(kind, name, code):
    return "<%s%s>%s</%s>\n" % (kind, ' id="%s"' % name if name else "", code, kind)


def expand(text):
    if CODE not in text and "data-src=" not in text:
        return text
    text = text.replace("\r\n", "\n")          # Git can give a chapter Windows line ends after a merge or a branch switch
    text = HINT.sub("", text)
    page = PAGE.search(text)
    lines = dict(re.findall(r'^"([\w.-]+)":(.*?),?$', page[1], re.M)) if page else {}
    skip = json.loads(lines.get("not", "[]"))
    if page:
        text = text[:page.start()] + text[page.end():]

    def fill(n, c):
        for key in [k for k in lines if k.startswith(n + ".")]:
            c = c.replace('OSN_PAGE["%s"]' % key, lines[key] if not lines[key].startswith('"<') else "'%s'" % lines[key][1:-1].replace("<\\/", "</"))
        return c
    text = LINK.sub(lambda m: "".join(tag("style", n, c) for n, c in split_file(m[2]) if n not in skip), text)
    text = SRC.sub(lambda m: "".join(tag("script", n, fill(n, c)) for n, c in split_file(m[2]) if n not in skip), text)

    def own(m):
        if not m[3]:
            return m[0]
        code = read(OWN + "/" + m[3])
        if fingerprint(code) == m[4]:
            _mini[(m[1], code)] = m[5]
        return tag(m[1], m[2], code)
    return BLOCK.sub(own, text)


# ---------------------------------------------------------------- code out of the chapters
def esbuild():
    found = shutil.which("esbuild")
    for base in (os.path.join(ROOT, "node_modules"), os.path.join(os.environ.get("LOCALAPPDATA", ""), "npm-cache", "_npx", "*", "node_modules"), os.path.expanduser("~/.npm/_npx/*/node_modules")):
        for f in glob.glob(os.path.join(base, "@esbuild", "*", "esbuild.exe")) + glob.glob(os.path.join(base, "@esbuild", "*", "bin", "esbuild")):
            found = found or f
    return [found] if found else [shutil.which("npx") or "npx", "--yes", "esbuild@" + ESBUILD]


def shorten(kind, code):
    if (kind, code) not in _mini:
        done = subprocess.run(esbuild() + ["--minify", "--charset=utf8", "--log-level=error", "--loader=" + ("css" if kind == "style" else "js")],
                              input=code.encode("utf-8"), capture_output=True, timeout=120)
        out = done.stdout.decode("utf-8").strip()
        if done.returncode or not out or "</" + kind in out.lower():
            raise SystemExit("esbuild could not shorten a chapter's own code (%s): %s" % (kind, done.stderr.decode("utf-8", "replace")[:300]))
        _mini[(kind, code)] = out
    return _mini[(kind, code)]


def merged(lists):
    """The order most chapters have, with what only some have in its place. A chapter that was just built again can have its
    blocks in another order: it gets the order of the others."""
    out = []
    for some, _ in sorted(collections.Counter(map(tuple, lists)).items(), key=lambda x: (-x[1], -len(x[0]), x[0])):
        at = 0
        for n in some:
            if n in out:
                at = max(at, out.index(n) + 1)
            else:
                out.insert(at, n)
                at += 1
    return out


def take_values(n, code):
    """The shared part of a script, and this chapter's values in it."""
    values, i = [], 0
    for pattern in VALUES.get(n, []):
        m = re.search(pattern, code)
        if not m:
            continue
        for g in range(len(m.groups()), 0, -1):
            raw, key = m[g], "%s.%d" % (n, i)
            i += 1
            if raw.startswith("'"):
                assert '"' not in raw, "%s: a value with double quotes" % n
                raw = '"%s"' % raw[1:-1].replace("</", "<\\/")
            json.loads(raw)
            values.append((key, raw))
            code = code[:m.start(g)] + 'OSN_PAGE["%s"]' % key + code[m.end(g):]
    return code, values


def pack(texts, book, dry):
    """{page: text with its code} -> {page: text without it}, and the files written. book is a short name: med, cns or sm."""
    pages, notes = {}, []
    for page, text in texts.items():
        blocks, values = [], []
        for m in BLOCK.finditer(text):
            assert not m[3], page
            n, code = m[2] or "", m[5].replace("\r\n", "\n")
            if m[1] == "script" and n not in KEEP:
                code, got = take_values(n, code)
                values += got
            blocks.append([m[1], n, code, m.start(), m.end()])
        pages[page] = (blocks, values)
    # what is shared: the same in at least nine chapters out of ten
    count = collections.Counter((k, n, c) for blocks, _ in pages.values() for k, n, c, _, _ in blocks)
    names = collections.Counter((k, n) for blocks, _ in pages.values() for k, n, _, _, _ in blocks)
    shared = {(k, n): c for (k, n, c), x in count.items() if x >= .9 * len(pages) and n not in KEEP}
    odd = sorted(p for p, (blocks, _) in pages.items() if any((k, n) in shared and shared[(k, n)] != c for k, n, c, _, _ in blocks))
    part = {}
    for n in PART:
        same = [(x, c) for (k, m, c), x in count.items() if m == n and k == "style" and (k, m) not in shared]
        if same and max(same)[0] >= 3:
            part[n] = max(same)[1]
    fit = [p for p in pages if p not in odd]
    css = merged([[n for k, n, _, _, _ in pages[p][0] if k == "style" and (k, n) in shared] for p in fit])
    js = merged([[n for k, n, _, _, _ in pages[p][0] if k == "script" and (k, n) in shared] for p in fit])
    # a chapter's own style between two shared ones keeps its place: the shared ones are cut into two files there
    cuts = set()
    for p in fit:
        last = -1
        for k, n, _, _, _ in pages[p][0]:
            if k == "style" and n not in KEEP:
                if (k, n) in shared:
                    last = css.index(n)
                elif last >= 0:
                    cuts.add(last + 1)
    edges = sorted({0, len(css)} | cuts)
    files, link = {}, {}
    for a, b in zip(edges, edges[1:]):
        body = join_css([(n, shared[("style", n)]) for n in css[a:b]])
        name = "%s/%s-%d-%s.css" % (CODE, book, len(files) + 1, fingerprint(body))
        files[name] = body
        link.update({n: name for n in css[a:b]})
    parts = {}
    for n, c in sorted(part.items()):
        body = join_css([(n, c)])
        parts[n] = "%s/%s-%s.css" % (CODE, n, fingerprint(body))
        files[parts[n]] = body
    script = join_js([(n, shared[("script", n)]) for n in js])
    script_name = "%s/%s-%s.js" % (CODE, book, fingerprint(script))
    files[script_name] = script
    changed = sum(write(f, body, dry) for f, body in files.items())

    out, own_files = {}, set()
    for page, text in texts.items():
        blocks, values = pages[page]
        if page in odd:
            notes.append("%s: some of its code differs from the other chapters of the book, so all of its code stays inside it" % page)
            out[page] = text
            continue
        up = "../" * page.replace("\\", "/").count("/")
        have = {(k, n) for k, n, _, _, _ in blocks}
        missing = [n for n in css if ("style", n) not in have] + [n for n in js if ("script", n) not in have]
        rows = ['"not":%s' % json.dumps(missing)] + ['"%s":%s' % v for v in values if ("script", v[0].rsplit(".", 1)[0]) in shared]
        page_data = '<script id="osn-page" type="application/json">\n{\n%s\n}\n</script>\n' % ",\n".join(rows)
        bundle = page_data + '<script src="%s%s" onerror="osnPlain()"></script>\n' % (up, script_name)
        hints = '<link rel="preload" as="script" href="%s%s">\n' % (up, script_name)
        hints += "".join('<link rel="prefetch" as="style" href="%s%s">\n' % (up, parts[n]) for n in sorted(part) if ("style", n, part[n]) not in {(k, m, c) for k, m, c, _, _ in blocks})
        done, new, at, own_n = set(), [], 0, 0
        for k, n, code, start, end in blocks:
            put = None
            if (k, n) in shared:
                f = link[n] if k == "style" else script_name
                put = "" if f in done else (bundle if k == "script" else '<link rel="stylesheet" href="%s%s">\n' % (up, f))
                done.add(f)
            elif k == "style" and part.get(n) == code:
                put = '<link rel="stylesheet" href="%s%s">\n' % (up, parts[n])
            elif n not in KEEP:
                own_n += 1
                file = "%s-%d%s.%s" % (os.path.basename(page).split("_")[0], own_n, "-" + n if n else "", "css" if k == "style" else "js")
                own_files.add(file)
                changed += write(OWN + "/" + file, code, dry)
                put = '<%s%s data-src="%s#%s">%s</%s>\n' % (k, ' id="%s"' % n if n else "", file, fingerprint(code), shorten(k, code), k)
            if n in KEEP and k == "script":
                put = tag(k, n, re.sub(r"\s*/\*.*?\*/", "", code, flags=re.S))      # without its comments; optimize_site.py writes them afresh each time
            if put is None:
                continue
            new += [text[at:start], put]
            at = end
        text = "".join(new) + text[at:]
        i = text.index(">", text.index('<meta name="viewport"')) + 1
        out[page] = text[:i] + "\n" + hints.rstrip("\n") + text[i:]
    prefix = {os.path.basename(p).split("_")[0] for p in pages}
    for f in sorted(os.listdir(os.path.join(ROOT, OWN))) if os.path.isdir(os.path.join(ROOT, OWN)) else []:
        if f.split("-")[0] in prefix and f not in own_files and not dry and not odd:
            os.remove(os.path.join(ROOT, OWN, f))      # a copy that this step made and no chapter uses any more
    for f in sorted(os.listdir(os.path.join(ROOT, CODE))) if not dry and not odd else []:
        if f.startswith(book + "-") and "%s/%s" % (CODE, f) not in files:
            os.remove(os.path.join(ROOT, CODE, f))         # the last edition of a file written above
    if changed:
        notes.append("shared code: %d files %s" % (changed, "would be written" if dry else "written"))
    return out, notes
