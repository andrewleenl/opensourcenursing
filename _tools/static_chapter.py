"""The whole chapter as plain HTML, for readers and search engines that do not run JavaScript.

optimize_site.py calls put_in() last for every chapter of the three books. It writes each entry of the chapter's "pages" into
<main> as a <section> with the page's own id, so every address (#s6-4, #practice-2, #terms, #fig6-1) works without JavaScript.

With JavaScript, the chapter's own page code draws one page at a time, as before:
  - the early script in <head> puts the class "osn-js" on <html>, and static_chapter.css hides this copy, so it never flashes;
  - OFF, just before the chapter's data, moves this copy into a closed-off part of the page (a shadow root that is not
    displayed). Its ids and headings then cannot be mistaken for those of the page on screen, by the scripts or by a screen
    reader, but it is still in the document for a search engine that does run JavaScript.

The words come from the chapter's data; never edit them in the static copy. To change its look, edit static_chapter.css.
Places for case questions follow the same rules as case_page() in medsurg_pdf/build_medsurg_pdf.py.
"""
import html as htmlmod
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
BLOCK = re.compile(r'<div id="osn-static" class="osn-static">.*?<!--/osn-static--></div>', re.S)
OURS = re.compile(r'<(style|script) id="osn-static-(?:style|off)">.*?</\1>\r?\n', re.S)
EARLY = 'document.documentElement.classList.add("osn-js");      /* the plain copy of the chapter stays hidden: _tools/static_chapter.py */\n'
OFF = '''<script id="osn-static-off">
/* The plain copy of the chapter is for readers without JavaScript. Here it is set aside, out of reach of the page code below,
   which draws one page at a time (optimize_site.py, _tools/static_chapter.py). */
(function(){
  var s = document.getElementById("osn-static"); if(!s) return;
  var box = document.createElement("div");
  box.style.setProperty("display", "none", "important");
  s.parentNode.removeChild(s);
  if(box.attachShadow){ box.attachShadow({mode: "open"}).appendChild(s); document.body.appendChild(box); }
  /* if the shared scripts cannot be fetched, and the page code with them, the plain copy comes back */
  window.osnPlain = function(){ var m = document.querySelector("main"); if(m && !m.textContent.trim()){ document.documentElement.classList.remove("osn-js", "osn-wait"); m.appendChild(s); } };
})();
</script>
'''
AZ = "abcdefghijklmnop"
SLOT = re.compile(r'(?:<p>\s*)?(?:<!--\s*Q:([\w,\s]+)-->|\[\[Q:([\w,\s]+)\]\])(?:\s*</p>)?|<div\b[^>]*\bdata-(?:q|qs|qids)="([^"]*)"[^>]*>\s*</div>')
HEADING = re.compile(r"<h([1-6])\b([^>]*)>(.*?)</h\1>", re.S)
TOOL = '<p class="osn-s-note">The practice tool on this page needs JavaScript.</p>'


def esc(s):
    return htmlmod.escape(str(s), quote=False)


def words(s):
    """The words of a piece of HTML, for comparing two titles."""
    return re.sub(r"\s+", " ", htmlmod.unescape(re.sub(r"<[^>]+>", "", s))).strip().lower()


def title_html(t):
    """Some titles are plain text and some are HTML already."""
    return t if re.search(r"&#?\w+;|<", t) else esc(t)


def number(x):
    """A number as the book writes it: no trailing zero, and a space in 10 000 and up (tidyNum and wr in Survival Math)."""
    t = ("%.6f" % x).rstrip("0").rstrip(".")
    return re.sub(r"\B(?=(\d{3})+$)", "\u00a0", t) if re.fullmatch(r"\d{5,}", t) else t


# ---------------------------------------------------------------- questions
def letters(opts):
    return '<ol class="osn-s-opts" type="A">%s</ol>' % "".join("<li>%s</li>" % o for o in opts)


def answer(q):
    if q.get("answer"):
        return q["answer"]
    if q.get("type") == "num":
        return "%s %s" % (number(q["ans"]), q["unit"])
    return ", ".join(a.upper() for a in q["ans"])


def question(q):
    kind = q.get("type")
    kind = None if kind in ("mc", "sata") else kind
    tags = ["Question %s" % q["n"], q.get("tag"), q.get("level"), "Select all that apply" if q.get("multi") else None]
    h = '<p class="osn-s-tags">%s</p>' % " · ".join(esc(t) for t in tags if t)
    if isinstance(q.get("data"), str):
        h += q["data"]
    h += '<div class="osn-s-stem">%s</div>' % q["stem"]
    if kind is None:
        h += letters(q["opts"])
    elif kind in ("calc", "num"):
        h += "<p>Give the answer in %s.</p>" % esc(q["unit"])
    elif kind == "order":
        h += "<p>Put the steps in order.</p>" + letters(q["opts"])
    elif kind == "matrix":
        h += "<p>Choose one for each row: %s.</p><ol>%s</ol>" % (
            "; ".join("<strong>%s</strong>" % c for c in q["cols"]), "".join("<li>%s</li>" % r for r in q["rows"]))
    elif kind == "cloze":
        h += "<p>%s</p>" % re.sub(r"\[\[(\d)\]\]", lambda m: "<strong>[%s]</strong>" % " / ".join(q["drops"][int(m[1]) - 1]), q["text"])
    elif kind == "bowtie":
        for g in q["groups"]:
            h += "<p><strong>%s</strong> (choose %d)</p>%s" % (g["label"], len(g.get("key") or g["ans"]), letters(g["opts"]))
    else:
        raise ValueError("static_chapter.py does not know the question type %r (%s)" % (kind, q["id"]))
    return ('<div class="osn-s-q">%s<details><summary>Answer and rationale</summary><p><strong>Answer:</strong> %s</p><div>%s</div></details></div>'
            % (h, answer(q), q["rat"]))


def after_section(body, attr, add):
    """Put add(value) at the end of every <section attr="value">, after its text."""
    out, at = "", 0
    for m in re.finditer(r'<section\b[^>]*\b%s="([^"]*)"[^>]*>' % attr, body):
        depth, end = 1, None
        for t in re.finditer(r"<(/?)section\b", body[m.end():]):
            depth += -1 if t[1] else 1
            if not depth:
                end = m.end() + t.start()
                break
        out += body[at:end] + add(m[1])
        at = end
    return out + body[at:]


def with_questions(p, Q):
    """A case or practice page: its text, with each question where the chapter puts it."""
    ids, placed = list(p.get("qids") or []), []
    if not ids:                                     # Clinical Skills names the questions of a case only in the text
        ids = [i for m in SLOT.finditer(p.get("case") or "") for i in re.findall(r"\w+", m[1] or m[2] or m[3])]

    def put(some):
        some = [i for i in some if i in Q and i not in placed]
        placed.extend(some)
        return "".join(question(Q[i]) for i in some)
    if not p.get("case"):
        h = (p.get("intro") or "") + (p.get("html") or "")
        for i in ids:
            h += (Q[i].get("lead") or "") + put([i])
        return h
    body = SLOT.sub(lambda m: put(re.findall(r"\w+", m[1] or m[2] or m[3])), (p.get("html") or "") + p["case"])
    parts = body.split("<!--stage-->")
    if len(parts) > 1:                              # Chapter 32 counts its stages from 0
        body = "".join(part + put(i for i in ids if (Q[i].get("stage") or 0) == n) for n, part in enumerate(parts))
    body = after_section(body, "data-qids", lambda v: put(re.findall(r"\w+", v)))
    if not placed and any(Q[i].get("stage") for i in ids):
        stage = iter(range(1, 99))
        body = after_section(body, "class", lambda v: put(i for i in ids if Q[i].get("stage") == n)
                             if "stage" in v.split() and (n := next(stage)) else "")
    for i in ids:
        if i not in placed:
            body += (Q[i].get("pre") or Q[i].get("reveal") or Q[i].get("preHtml") or "") + put([i])
    return body


# ---------------------------------------------------------------- pages
def survival_about(text, M):
    """Survival Math keeps "About This Book" in its page code, as pieces of text joined with +. Read them from there, so the
    words live in one place. Anything unexpected stops the build."""
    m = re.search(r"function renderAbout\(box\)\{\s*box\.innerHTML=(.*?);\s*\}", text, re.S)
    if not m:
        raise ValueError("static_chapter.py: no renderAbout in the page code")
    label = "%s: %s" % (M.get("label") or "Chapter %s" % M["chapter"], M["title"])
    out, rest = "", m[1].replace("\r", "").strip()
    literal = r"'((?:[^'\\]|\\.)*)'"
    while rest:
        t = re.match(literal, rest)
        if t:
            out += t[1].replace("\\'", "'")
        else:
            t = re.match(r"esc\((?:M\.(\w+)|(chLabel))\)", rest)
            if t:
                out += esc(label if t[2] else M[t[1]])
            else:
                t = re.match(r"\(M\.(\w+)(?:\|\|''|\?%s\+M\.\1:'')\)" % literal, rest)
                if not t:
                    raise ValueError("static_chapter.py cannot read renderAbout at: %s" % rest[:80])
                if M.get(t[1]):
                    out += (t[2] or "") + M[t[1]]
        rest = re.sub(r"^\s*\+?\s*", "", rest[t.end():])
    return out


def tidy(h):
    """Leave out what only works with JavaScript, load pictures only when they are reached, and let a wide table scroll."""
    h = re.sub(r"<form\b.*?</form>", TOOL, h, flags=re.S)
    h = re.sub(r"<button\b[^>]*>(.*?)</button>", lambda m: m[1] if "<img" in m[1] else "", h, flags=re.S)
    h = re.sub(r'<div id="[^"]*"></div>', "", h)
    h = re.sub(r"<img\b(?![^>]*\bloading=)", '<img loading="lazy"', h)

    def table(m):
        cap = re.search(r"<caption\b[^>]*>(.*?)</caption>", m[0], re.S)
        name = htmlmod.escape(htmlmod.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", cap[1])).strip()) if cap else "Table")
        body = re.sub(r"<th\b([^>]*)></th>", r'<th\1><span class="osn-s-hid">Item</span></th>', m[0])
        return '<div class="osn-s-scroll" role="region" tabindex="0" aria-label="%s">%s</div>' % (name, body)
    return re.sub(r"<table\b.*?</table>", table, h, flags=re.S)


def headings(h, title):
    """The page title is an <h2>, and the headings under it follow with no level skipped."""
    found = list(HEADING.finditer(h))
    own = found[0] if found and words(found[0][3]) == words(title) else None
    open_, out, at = [], "" if own else "<h2>%s</h2>" % title_html(title), 0
    for m in found:
        n = int(m[1])
        if m is own:
            new = 2
        else:
            while open_ and open_[-1] >= n:
                open_.pop()
            open_.append(n)
            new = min(6, 2 + len(open_))
        out += h[at:m.start()] + "<h%d%s>%s</h%d>" % (new, m[2], m[3], new)
        at = m.end()
    return out + h[at:]


def start_page(D, text):
    M = D["meta"]
    cfg = re.search(r"var CFG = (\{.*?\});\r?\n", text)
    cfg = json.loads(cfg[1]) if cfg else {}
    intro = cfg.get("intro") or M.get("intro") or []
    h = '<section id="home"><p class="osn-s-tags">%s</p><h1>%s</h1><p>%s</p>' % (
        esc(M["book"]), esc("%s: %s" % (M.get("label") or "Chapter %s" % M["chapter"], M["title"])),
        " · ".join(esc(M[k]) for k in ("author", "org", "version", "licence") if M.get(k)))
    if M.get("latest"):
        h += "<p>Last updated: %s</p>" % esc(M["latest"])
    h += "".join("<p>%s</p>" % esc(t) for t in ([intro] if isinstance(intro, str) else intro))
    if M.get("review"):
        h += "<p><strong>Clinical review:</strong> %s</p>" % M["review"]["text"]
    if cfg.get("deck") or M.get("deck"):
        h += '<p><a href="%s" download>Lecture slides (PowerPoint)</a></p>' % htmlmod.escape(cfg.get("deck") or M["deck"])
    if M.get("outcomes"):
        h += tidy(M["outcomes"])
    h += "<h2>In this chapter</h2><ul>%s</ul></section>" % "".join(
        '<li><a href="#%s">%s</a></li>' % (p["id"], title_html(p["title"])) for p in D["pages"] if p["kind"] != "home")
    return h


def chapter(D, text):
    Q = {q["id"]: q for q in D["questions"]}
    out = start_page(D, text)
    for p in D["pages"]:
        kind = p["kind"]
        if kind == "home":
            continue
        if kind == "terms":
            h = "<dl>%s</dl>" % "".join("<dt>%s</dt><dd>%s</dd>" % (title_html(t["t"]), title_html(t["d"]))
                                        for t in sorted(D["terms"], key=lambda t: t["t"].lower()))
        elif kind in ("case", "questions"):
            h = with_questions(p, Q)
        elif kind == "about" and not p.get("html"):
            h = survival_about(text, D["meta"])
        elif kind in ("text", "about"):
            h = p["html"]
        else:
            raise ValueError("static_chapter.py does not know the page kind %r" % kind)
        out += '\n<section id="%s">%s</section>' % (p["id"], headings(tidy(h), p["title"]))
    return out


# ---------------------------------------------------------------- in and out of the page
def take_out(text):
    """The chapter without its static copy and what goes with it, as the other steps expect it."""
    return OURS.sub("", BLOCK.sub("", text))


def put_in(text, D):
    with open(os.path.join(HERE, "static_chapter.css"), encoding="utf-8") as fh:
        css = fh.read()
    text = take_out(text)
    at = text.index("</head>")                      # last, so it applies over the chapter's own styles
    text = text[:at] + '<style id="osn-static-style">\n' + css + "</style>\n" + text[at:]
    at = text.index('<script id="data"')
    text = text[:at] + OFF + text[at:]
    at = re.search(r"<main\b[^>]*>", text).end()
    return text[:at] + '<div id="osn-static" class="osn-static">' + chapter(D, text) + "<!--/osn-static--></div>" + text[at:]
