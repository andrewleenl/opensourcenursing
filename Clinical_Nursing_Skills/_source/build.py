"""Build one chapter of Clinical Nursing Skills as a single web page.

    python build.py 13                      (writes ..\\CNS13_Injections.html)
    python build.py ..\\..\\Medical-Surgical_Nursing\\Ch22_Diabetes.html ..\\CNS13_Injections.html     (the older form still works)

The chapter comes from chNN_meta.py: TITLE, FILE, INTRO_LINE, DESC, HOWTO, SKILLS, INTRO_TITLE, CASE_TITLE and the
content (OUTCOMES, INTRO, SUMMARY, CASE, Q, PRACTICE_QIDS, TERMS, REFS, ABOUT). Figures come from figures_chNN.py
(title, alt text, caption) and figures_chNN.json (author, licence and size, written by resolve_figures.py).
The page shell is any chapter of Medical-Surgical Nursing: its page code, styles and site scripts are reused, and only
the chapter content, titles and paths change. The output sits one level below the site root.
"""
import html, importlib, json, os, re, sys
import chart_tables, common, qtypes
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "_tools"))
import shared_code, static_chapter

HERE = os.path.dirname(os.path.abspath(__file__))
SHELL = os.path.join(HERE, "..", "..", "Medical-Surgical_Nursing", "Ch22_Diabetes.html")
BOOK = "Clinical Nursing Skills: A Canadian Open Text"

EXTRA_CSS = """
.steps th[scope=row]{white-space:nowrap;vertical-align:top}
.steps td{vertical-align:top}
.steps td:last-child{font-size:.85rem;color:var(--muted)}
.steps tr.crit th[scope=row],.steps tr.crit td:nth-child(2){font-weight:700}
.steps .evt{display:block;margin-top:.2rem;font-size:.78rem;font-weight:700;line-height:1.25;color:var(--ink)}
.steps .star{color:var(--terracotta-text,#B3261E)}
@media(max-width:600px){.tbl table.steps,.tbl table.steps caption,.tbl table.steps tbody{display:block}
.tbl table.steps thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.tbl table.steps tr{display:grid;grid-template-columns:3.1rem 1fr;padding:.65rem 0;border-bottom:1px solid #8a94a6}
.tbl table.steps tbody th[scope=row]{grid-row:1/4;border:0!important;background:none!important;padding:.1rem 0!important}
.tbl table.steps td{grid-column:2;border:0!important;padding:.1rem 0!important}
.tbl table.steps td:nth-child(3)::before{content:"Why: ";font-weight:700}
.tbl table.steps td:last-child::before{content:"Evidence: "}}
@media(max-width:600px){.tbl table.lo{min-width:0;width:100%;table-layout:fixed;font-size:.85rem}
.tbl table.lo th,.tbl table.lo td{padding:.45rem .3rem!important;hyphens:auto;overflow-wrap:break-word}
.tbl table.lo th:nth-child(1){width:1.6rem}.tbl table.lo th:nth-child(3),.tbl table.lo th:nth-child(4){width:28.5%}.tbl table.lo th:nth-child(n+3),.tbl table.lo td:nth-child(n+3){font-size:.78rem!important;letter-spacing:0}}
.vh{position:absolute!important;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
.pager small{opacity:1}
.docnote{font-family:"Atkinson Hyperlegible Mono",ui-monospace,monospace;font-size:.9rem;background:var(--surface);border-left:4px solid var(--accent);padding:.7rem .9rem;margin:1rem 0}
dl.sbar{display:grid;grid-template-columns:2.2rem 1fr;gap:.4rem .6rem;margin:1rem 0;padding:.8rem;border:1px solid var(--line);border-radius:8px}
dl.sbar dt{font-weight:700;color:var(--accent)}
dl.sbar dd{margin:0}
.legend-star{font-size:.9rem;color:var(--muted)}
.fig img{max-height:560px;width:auto}
"""

def load(ch):
    sys.path.insert(0, HERE)
    m = importlib.import_module(f"ch{ch}_meta")
    if not hasattr(m, "FIGS"):
        import figlib
        m.FIGS = figlib.load(ch)
    m.PAGES = ([("home", "Start here", "home", ""), ("outcomes", "Learning Outcomes", "text", m.OUTCOMES),
                ("introduction", m.INTRO_TITLE, "text", m.INTRO)] +
               [(f"s{ch}-{i}", t, "text", h) for i, (t, h) in enumerate(m.SKILLS, 1)] +
               [("summary", "Summary", "text", m.SUMMARY), ("terms", "Key Terms", "terms", ""),
                ("case-1", m.CASE_TITLE, "case", m.CASE),
                ("practice-2", "Practice Questions", "questions", ""),
                ("references", "References", "text", ""), ("about", "About This Book", "about", m.ABOUT)])
    m.PAGES = [(pid, title, kind, chart_tables.fill(ch, h)) for pid, title, kind, h in m.PAGES]
    return m

def fill(html_text, page_id, nums, m, ch):
    n = int(ch)
    html_text = html_text.replace("{ID}", page_id)
    def figure(x):
        f = m.FIGS[x.group(1)]
        src = "../assets/img/" + (f["file"] if "/" in f["file"] else f"cns{ch}/" + f["file"])
        return (f'<figure class="fig" id="fig-{x.group(1)}"><img src="{src}" alt="{html.escape(f["alt"], quote=True)}" width="{f["w"]}" height="{f["h"]}" loading="lazy" decoding="async">'
                f'<figcaption><strong>Figure {n}.{nums[x.group(1)]}</strong> {f["cap"]} <span class="credit">{f["credit"]}</span></figcaption></figure>')
    html_text = re.sub(r"\{\{fig:(\w+)\}\}", figure, html_text)
    return re.sub(r"\{\{ref:(\w+)\}\}", lambda x: f"Figure {n}.{nums[x.group(1)]}", html_text)

def to_js(data, refs):
    js = json.dumps(common.years(data, refs), ensure_ascii=False)
    return js.replace("</", "<\\/")

def main(ch, shell_path=SHELL, out_path=None):
    m = load(ch)
    n_ch, TITLE, FILE, INTRO_LINE, PAGES, Q, TERMS = str(int(ch)), m.TITLE, m.FILE, m.INTRO_LINE, m.PAGES, m.Q, m.TERMS
    out_path = out_path or os.path.join(HERE, "..", FILE + ".html")
    # number figures in order of first {{fig:}} placement
    nums, n = {}, 0
    for pid, title, kind, h in PAGES:
        for slug in re.findall(r"\{\{fig:(\w+)\}\}", h):
            if slug not in nums:
                n += 1; nums[slug] = n
    assert set(m.FIGS) <= set(nums), f"figures never placed: {set(m.FIGS) - set(nums)}"
    assert set(nums) <= set(m.FIGS), f"figures not in the list: {set(nums) - set(m.FIGS)}"
    refs_used = set(re.findall(r"\{\{ref:(\w+)\}\}", "".join(p[3] for p in PAGES) + "".join(str(q) for q in Q)))
    assert refs_used <= set(nums), refs_used - set(nums)

    star = '<p class="legend-star">In the steps tables, <span aria-hidden="true">★</span> marks a <strong>critical step</strong>: skip it or do it wrongly, and it could injure the client or you, with no later step to catch the mistake. Critical steps are the ones checked in lab and clinical evaluations. Under the sources, in bold, is the <a href="reference.html#evidence-types">type of evidence</a>.</p>'
    credits = "".join(f'<li>Figure {n_ch}.{nums[s]}. {m.FIGS[s]["credit"]}</li>' for s in sorted(nums, key=nums.get))
    RAW = list(m.REFS); m.REFS = [common.years(r, RAW) for r in RAW]
    refs_html = ('<div class="refs">' + "".join(f"<p>{r}</p>" for r in sorted(m.REFS, key=lambda r: re.sub(r"<[^>]+>|&amp;", "", r).lower())) + "</div>" +
                 '<h2 id="figure-credits">Figure credits</h2><ul class="small">' + credits + "</ul>")

    pages = []
    for pid, title, kind, h in PAGES:
        p = {"id": pid, "title": title, "kind": kind, "html": ""}
        if kind in ("text", "about"):
            body = refs_html if pid == "references" else h
            if pid == "introduction":
                body = body + star
            p["html"] = fill(body, pid, nums, m, ch)
        if kind == "case":
            p["case"] = fill(h, pid, nums, m, ch)
            p["qids"] = [x for grp in re.findall(r'data-qids="([^"]+)"', h) for x in grp.split(",")]
        if kind == "questions":
            p["qids"] = m.PRACTICE_QIDS; p["case"] = ""
        pages.append(p)
    placed = [x for p in pages for x in p.get("qids", [])]
    assert sorted(placed) == sorted(q["id"] for q in Q), "questions not placed exactly once"
    # questions are numbered in the order in which the reader meets them, so a number can never be used twice
    questions = [qtypes.prepare(dict(q, n=placed.index(q["id"]) + 1, rat=fill(q["rat"], "q", nums, m, ch))) for q in sorted(Q, key=lambda q: placed.index(q["id"]))]
    data = {"meta": {"book": BOOK, "chapter": n_ch, "title": TITLE, "author": "Andrew Lee, BEd, BN, MN, RN, CCN(C)",
                     "org": "Open Source Nursing", "licence": "CC BY-NC-SA 4.0", "version": "First Edition, January 2027",
                     "latest": "", "store": f"cns-ch{ch}-v1"},
            "pages": pages, "questions": questions, "terms": [{"t": t, "d": d} for t, d in TERMS]}
    js = to_js(data, RAW)

    s = static_chapter.take_out(shared_code.expand(open(shell_path, encoding="utf-8").read()))       # without the shell chapter's plain copy
    # The med-surg chapters sit in their own folder since December 2026, so their links start with "../".
    # Put the shell's links back as they are written from the site root: the steps below expect that form.
    s = re.sub(r'\bhref=(\\?")\.\./(?=[#"\\])', r"href=\1../index.html", s)      # the homepage, whose address is only "../"
    s = re.sub(r'\b(href|src)=(\\?")\.\./', r"\1=\2", s).replace("url(../assets/", "url(assets/").replace("register('../sw.js')", "register('sw.js')")
    s = s.replace("https://opensourcenursing.ca/Medical-Surgical_Nursing/", "https://opensourcenursing.ca/")
    # parts that belong to the med-surg book only: its question formats (this book has its own, in qtypes.py) and the link to its About page
    s = re.sub(r'<style id="osn-formats-style">.*?</style>\n?', "", s, flags=re.S)
    s = re.sub(r'<style id="osn-chevron">.*?</style>\n?', "", s, flags=re.S)      # already in this chapter's osn-ehr-style
    s = re.sub(r'<script id="osn-formats">.*?</script>\n?', "", s, flags=re.S)
    s = re.sub(r'<a href="medsurg-competency-map">.*?</a>\s*(?:•|&bull;|·|&middot;)?\s*', "", s)
    s = re.sub(r'(<script id="data" type="application/json">).*?(</script>)', lambda m: m.group(1) + js + m.group(2), s, flags=re.S)

    old_book = "Medical-Surgical Nursing: A Canadian Open Text"
    old_ch = re.search(r'<p class="ch">(.*?)</p>', s).group(1)
    new_ch = f"Chapter {n_ch}: {TITLE}"
    desc = f"Chapter {n_ch} of {BOOK}: {m.DESC}"
    # head metadata
    s = re.sub(r'<title>.*?</title>', f"<title>{new_ch} · {BOOK}</title>", s, flags=re.S)
    s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc, quote=True), s)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc, quote=True), s)
    s = re.sub(r'(<meta name="twitter:description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc, quote=True), s)
    for prop in ('property="og:title"', 'name="twitter:title"'):
        s = re.sub(r'(<meta ' + prop + r' content=")[^"]*', lambda m: m.group(1) + html.escape(f"{new_ch} · {BOOK}", quote=True), s)
    s = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1) + html.escape(f"{new_ch}, from {BOOK}. OpenSourceNursing.ca", quote=True), s)
    url = f"https://opensourcenursing.ca/Clinical_Nursing_Skills/{FILE}"
    s = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url, s)
    s = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, s)
    # og image: no chapter image yet; use the site's default
    s = re.sub(r'https://opensourcenursing.ca/assets/og/ch22-[0-9a-f]+\.png', "https://opensourcenursing.ca/og-image.png", s)
    # JSON-LD
    def ld(m):
        try:
            d = json.loads(m.group(2))
        except Exception:
            return m.group(0)
        d["name"] = new_ch; d["url"] = url; d["description"] = desc
        if isinstance(d.get("isPartOf"), dict):
            d["isPartOf"]["name"] = BOOK
        return m.group(1) + json.dumps(d, ensure_ascii=False, indent=1) + m.group(3)
    s = re.sub(r'(<script id="osn-jsonld" type="application/ld\+json">)(.*?)(</script>)', ld, s, flags=re.S)
    # visible titles
    s = s.replace(f'<p class="ch">{old_ch}</p>', f'<p class="ch">{new_ch}</p>')
    s = s.replace(old_book, BOOK)
    # engine: chapter title and home text were written for Chapter 22
    s = s.replace('"Chapter 22: Diabetes Mellitus"', '"Chapter "+M.chapter+": "+M.title')
    s = s.replace('" | Chapter 22: Diabetes Mellitus"', '" | Chapter "+M.chapter+": "+M.title')
    s = re.sub(r"h\+='<p>Diabetes mellitus affects.*?</p>';", "h+='<p>'+(M.intro||'')+'</p>';", s, flags=re.S)
    data["meta"]["intro"] = INTRO_LINE
    js = to_js(data, RAW)
    s = re.sub(r'(<script id="data" type="application/json">).*?(</script>)', lambda m: m.group(1) + js + m.group(2), s, flags=re.S)
    # site tidy: opening page for this chapter
    def cfg(m):
        c = json.loads(m.group(1))
        c["deck"] = ""; c["intro"] = [INTRO_LINE]; c["note"] = ""      # the review note is meta.review, which optimize_site.py fills in (_tools/chapter_record.py)
        return "var CFG = " + json.dumps(c, ensure_ascii=False) + ";"
    s = re.sub(r"var CFG = (\{.*?\});", cfg, s, count=1)
    s = s.replace("<li>Work through the sections in order: each one builds on the normal physiology in the Introduction.</li>",
                  f"<li>Read the Introduction first: {m.HOWTO}. Each skill then gives its purpose, scope, equipment, steps with ★ critical steps, figures and a documentation example.</li>")
    s = s.replace("<li><strong>Going Deeper</strong> boxes are required for RN students and optional for PN students.</li>", "")
    s = s.replace("Test yourself with the two unfolding cases and ", "Test yourself with the unfolding case and ")
    s = qtypes.patch(s)
    # extra styles
    s = s.replace("</head>", f'<style id="cns-skills-style">{EXTRA_CSS}{qtypes.CSS}</style>\n</head>', 1)
    # paths: the chapter sits one folder below the site root
    def fix(m):
        attr, q, v = m.group(1), m.group(2), m.group(3)
        if re.match(r'(#|https?:|mailto:|data:|\.\.?/|/|javascript:)', v) or v == "":
            return m.group(0)
        return f'{attr}={q}../{v}{q}'
    head, sep, rest = s.partition('<script id="data" type="application/json">')
    head = re.sub(r'\b(href|src)=(["\'])([^"\']*)\2', fix, head)
    head = head.replace('url(assets/', 'url(../assets/')
    s = head + sep + rest
    assert "Diabetes" not in re.sub(r'<script id="data".*?</script>', "", s, flags=re.S), "Chapter 22 text left in the shell"
    open(out_path, "w", encoding="utf-8", newline="\n").write(s)
    print("wrote", out_path, len(s), "bytes;", n, "figures;", len(Q), "questions;", len(TERMS), "terms")

if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1].isdigit():
        main(f"{int(sys.argv[1]):02d}")
    elif len(sys.argv) == 3:
        main(re.search(r"CNS(\d\d)_", os.path.basename(sys.argv[2])).group(1), sys.argv[1], sys.argv[2])
    else:
        sys.exit(__doc__)
