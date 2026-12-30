"""Makes two things from the built chapters: the online reference page and the steps-only checklists.

    python make_reference.py              writes ..\\reference.html (skills A to Z, usual values, abbreviations, glossary, competencies)
    python make_reference.py checklists   writes ..\\Clinical_Nursing_Skills_Checklists.pdf (one checklist for every skill; needs WeasyPrint)

Run it after any chapter is rebuilt, then make_contents.py and optimize_site.py. Nothing here is typed by hand, so the
page and the checklists always match the book.
"""
import html, os, re, sys
import backmatter as bm
import evidence

HERE = os.path.dirname(os.path.abspath(__file__)); BOOK_DIR = os.path.dirname(HERE)
TITLE = "Reference: Clinical Nursing Skills"
DESC = "Find any of the 167 skills from A to Z, look up a term, an abbreviation or a usual value, and see which competencies each chapter meets."

def where(chs, n): return next(d for d in chs if d["n"] == n)

def sections(chs):
    """[(id, heading, html)] for the online page."""
    link = lambda d, pid, t: f'<a href="{d["file"]}#{pid}">{t}</a>'
    out, letter, h = [], "", []
    for num, name, d, pid in bm.skills(chs):
        a = bm.az(name)[0].upper(); a = "0 to 9" if a.isdigit() else a
        if a != letter: h.append(("</ul>" if letter else "") + f'<h3 class="rf-l">{a}</h3><ul class="rf-sk">'); letter = a
        h.append(f'<li>{link(d, pid, html.escape(name, quote=False))} <span class="rf-n">{num}</span></li>')
    out.append(("skills", "Skills A to Z", "".join(h) + "</ul>"))
    v = "".join(f'<div>{t}<p class="rf-src">From {link(where(chs, n), pid, "Chapter %d" % n)}, where the sources are listed.</p></div>'.replace('href="#', 'href="%s#' % where(chs, n)["file"]) for n, pid, t in bm.values(chs))
    at = {num: (d, pid) for num, _, d, pid in bm.skills(chs)}
    v += "".join(f"<div>{t}</div>" for t in bm.gathered(chs, lambda s: link(*at[s], s)))
    out.append(("values", "Usual values", "<p>The first tables are the same as in the chapters. The others gather values from several sections, and name each section. Ranges differ between agencies and laboratories, and a client’s own usual values matter more than any table.</p>" + v))
    out.append(("abbreviations", "Abbreviations", '<p>These abbreviations are used in this book. In orders and charting, use only the ones that your agency allows: see the ISMP Canada list of dangerous abbreviations in Chapter 1.</p><dl class="rf-ab">' +
                "".join(f"<div><dt>{a}</dt><dd>{w}</dd></div>" for a, w in bm.abbreviations(chs)) + "</dl>"))
    out.append(("evidence-types", "Types of evidence", f"<p>{evidence.LEAD}</p>" + '<dl class="rf-ab rf-ev">' + "".join(f"<div><dt>{a}</dt><dd>{w}</dd></div>" for a, w in evidence.legend()) + "</dl>"))
    g = []
    for t, m in bm.glossary(chs):
        g.append(f"<dt>{t}</dt>" + "".join("<dd>%s <span class=\"rf-n\">Chapter%s %s</span></dd>" % (x, "s" if len(c) > 1 else "", ", ".join(link(where(chs, k), "terms", str(k)) for k in c)) for x, c in m))
    out.append(("glossary", "Glossary", '<dl class="rf-gl">' + "".join(g) + "</dl>"))
    x = bm.crosswalk()
    def oc(L): return ", ".join(link(where(chs, c), "outcomes", f"{c}.{i}") for c, i in L)
    out.append(("competencies", "Competency crosswalk", '<p>Each number on the right is a learning outcome: 5.2 is outcome 2 of Chapter 5. Competency numbers come from the College of Nurses of Ontario documents that Chapter 1 cites: the 2019 list for RNs and the 2023 list for RPNs.</p>' + f'<p><strong>A revision is coming.</strong> {bm.REVISION}</p>'
                '<div class="tbl"><table><caption>RN competencies</caption><thead><tr><th scope="col">Competency</th><th scope="col">Learning outcomes</th></tr></thead><tbody>' + "".join(f'<tr><th scope="row">{r} {c}</th><td>{oc(L)}</td></tr>' for (r, c), L in x["rn"]) + "</tbody></table></div>"
                '<div class="tbl"><table><caption>RPN competencies</caption><thead><tr><th scope="col">Competency</th><th scope="col">Learning outcomes</th></tr></thead><tbody>' + "".join(f'<tr><th scope="row">{c}</th><td>{oc(L)}</td></tr>' for c, L in x["rpn"]) + "</tbody></table></div>" +
                f'<h3 id="not-addressed">Not addressed in this book</h3><p>{bm.NOT_HERE}</p>' +
                "".join(f'<div class="tbl"><table><caption>{w} competencies with no learning outcome</caption><thead><tr><th scope="col">Competency</th><th scope="col">In short</th></tr></thead><tbody>' +
                        "".join(f'<tr><th scope="row">{c}</th><td>{s}</td></tr>' for c, s in bm.not_addressed()[k]) + "</tbody></table></div>" for k, w in (("rn", "RN"), ("rpn", "RPN")))))
    return out

CSS = """<style id="cns-reference">
.rf-nav{display:flex;flex-wrap:wrap;gap:.5rem;list-style:none;padding:0;margin:1rem 0 1.6rem}main .rf-nav.rf-nav.rf-nav a{display:inline-flex;align-items:center;min-height:44px;padding:.4rem .95rem;border:1.5px solid var(--line-strong,#66768A);border-radius:6px;background:var(--surface,#fff);color:var(--osn-hdr-title,#1E3A5F);text-decoration:none;font-weight:700}main .rf-nav.rf-nav.rf-nav a:hover{text-decoration:underline;text-underline-offset:3px}
.rf-find{margin:0 0 .5rem}.rf-find label{display:block;margin:0 0 .4rem;font-weight:700;color:var(--osn-hdr-title,#1E3A5F)}.rf-find input{width:100%;max-width:33rem;min-height:44px;padding:.6rem .75rem;border:1.5px solid var(--line-strong,#66768A);border-radius:6px;background:var(--surface,#fff);color:var(--ink,#1F2933);font:inherit;font-size:1rem}.rf-find p{margin:.4rem 0 0;font-size:.9rem;color:var(--muted,#55616f)}
main section[aria-labelledby] [hidden],main section[aria-labelledby][hidden]{display:none!important}
.rf-sk,.rf-gl,.rf-ab{padding:0;margin:0;list-style:none}.rf-sk{columns:2;column-gap:2.5rem}.rf-sk li{display:flex;justify-content:space-between;align-items:baseline;gap:1rem;break-inside:avoid;margin:0;border-bottom:1px solid var(--line,#d5dbe4)}.rf-l{margin:1.6rem 0 .2rem;color:var(--link,#B3261E)}
main .rf-sk.rf-sk.rf-sk a{flex:1 1 auto;padding:.6rem 0;color:var(--osn-hdr-title,#1E3A5F);font-weight:600;line-height:1.35;text-decoration:none}main .rf-sk.rf-sk.rf-sk a:hover{text-decoration:underline;text-underline-offset:3px}
.rf-n,.rf-src{font-size:.88rem;opacity:1;color:var(--muted,#55616f)}.rf-ab div{display:grid;grid-template-columns:8.5rem 1fr;padding:.45rem 0;border-bottom:1px solid var(--line,#d5dbe4)}.rf-ab dt,.rf-gl dt{font-weight:700}.rf-ab dd{margin:0}.rf-ev div{grid-template-columns:13rem 1fr}
.rf-gl dt{margin-top:.7rem;padding-top:.7rem;border-top:1px solid var(--line,#d5dbe4);color:var(--osn-hdr-title,#1E3A5F)}.rf-gl dd{margin:.1rem 0 0;max-width:75ch}.tbl{overflow-x:auto;margin:1rem 0}.tbl table{border-collapse:collapse;width:100%}.tbl caption{text-align:left;font-weight:700;padding:.4rem 0}.tbl th,.tbl td{border:1px solid var(--line,#c9d1dc);padding:.45rem .6rem;text-align:left;vertical-align:top}
@media(max-width:43.75em){.rf-sk{columns:1}.rf-ab div{grid-template-columns:6.5rem 1fr}.rf-ev div{grid-template-columns:1fr}}
@media print{.rf-find,.rf-nav{display:none}main .rf-sk.rf-sk.rf-sk a,.rf-ab div{padding:1.5pt 0}.rf-gl{columns:2;column-gap:16pt}.rf-gl dt{margin-top:3pt;padding-top:3pt;break-after:avoid}.rf-l{margin-top:7pt;break-after:avoid}}
</style>"""

# The Find box above the skills. The page still works without the script: the box stays hidden
FIND_BOX = '''<div class="rf-find" role="search" hidden><label for="rfQ">Find a skill, an abbreviation or a term</label><input type="search" id="rfQ" placeholder="e.g. catheter, SBAR, sterile" autocomplete="off"><p id="rfN" role="status"></p></div>'''
FIND_JS = r'''<script id="rf-find">
/* one box searches the skills, the abbreviations and the glossary; the other parts of the page step aside while there is a word in it */
(function(){
  var box = document.querySelector(".rf-find"), q = document.getElementById("rfQ"), said = document.getElementById("rfN"), all = {};
  function low(s){ return s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[\u2018\u2019]/g, "'").replace(/[\u2010-\u2013]/g, "-"); }
  function many(n, one){ return n + " " + one + (n === 1 ? "" : "s"); }
  function row(els){ return {els: els, words: low(els.map(function(e){ return e.textContent; }).join(" "))}; }
  function rows(id, sel){ return [].map.call(document.getElementById(id).closest("section").querySelectorAll(sel), function(e){
    var g = [e]; if(e.tagName === "DT") for(var d = e.nextElementSibling; d && d.tagName === "DD"; d = d.nextElementSibling) g.push(d); return row(g); }); }
  all.skill = rows("skills", "li"); all.abbreviation = rows("abbreviations", ".rf-ab > div"); all.term = rows("glossary", "dt");
  var parts = [].slice.call(document.querySelectorAll("main > section[aria-labelledby]"));
  function look(){
    var w = low(q.value).split(/\s+/).filter(Boolean).map(function(x){ return x.length > 4 ? x.replace(/(ing|es|e|s)$/, "") : x; }), found = [], total = 0;
    ["skill", "abbreviation", "term"].forEach(function(k){
      var n = 0;
      all[k].forEach(function(r){ var ok = w.every(function(x){ return r.words.indexOf(x) >= 0; }); if(ok) n++; r.els.forEach(function(e){ e.hidden = !ok; }); });
      all[k][0].els[0].closest("section").hidden = !n; total += n; if(n) found.push(many(n, k));
    });
    [].forEach.call(document.querySelectorAll(".rf-sk"), function(u){ u.hidden = u.previousElementSibling.hidden = !u.querySelector("li:not([hidden])"); });
    parts.forEach(function(s){ if(!/^(skills|abbreviations|glossary)$/.test(s.getAttribute("aria-labelledby"))) s.hidden = w.length > 0; });
    said.textContent = total ? found.join(", ") : "Nothing matches. Try a shorter word.";
  }
  function clear(){ if(q.value){ q.value = ""; look(); } }
  box.hidden = false; look(); q.addEventListener("input", look);
  document.querySelector(".rf-nav").addEventListener("click", clear);
  window.addEventListener("hashchange", function(){ var t = document.getElementById(location.hash.slice(1)); if(t && q.value){ clear(); t.scrollIntoView(); } });
})();
</script>'''

# A Print button beside each heading: the whole page is 69 sheets, and the usual values are about 6
PRINT_ONE = """<style id="rf-print-css">
.rf-h{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:.3rem 1rem}.rf-h h2{flex:1 1 auto;scroll-margin-top:110px}
.rf-p{min-height:44px;padding:.45rem 1rem;border:1.5px solid var(--line-strong,#66768A);border-radius:6px;background:var(--surface,#fff);color:var(--ink,#1F2933);font:inherit;font-weight:700;cursor:pointer}
@media print{.rf-p{display:none}.rf-one main>:not(.rf-pick){display:none!important}}
</style>
<script id="rf-print">
[].forEach.call(document.querySelectorAll("main>section>h2"), function(h){
  var d = document.createElement("div"), b = document.createElement("button"), s = h.parentNode, root = document.documentElement;
  d.className = "rf-h"; h.before(d); b.type = "button"; b.className = "rf-p"; b.textContent = "Print"; b.setAttribute("aria-label", "Print " + h.textContent + " only"); d.append(h, b);
  b.addEventListener("click", function(){
    root.classList.add("rf-one"); s.classList.add("rf-pick");
    window.addEventListener("afterprint", function(){ root.classList.remove("rf-one"); s.classList.remove("rf-pick"); }, {once: true});
    window.print();
  });
});
</script>"""

def page():
    chs = bm.chapters(); S = sections(chs)
    s = open(os.path.join(BOOK_DIR, "index.html"), encoding="utf-8").read()      # the contents page is the shell
    body = ('<div class="osn-open"><p class="osn-kicker"><a href="index.html">Clinical Nursing Skills: A Canadian Open Text</a></p><h1 class="osn-h1">Reference</h1>'
            f'<p class="osn-lead">{DESC}</p></div><ul class="rf-nav">' + "".join(f'<li><a href="#{i}">{h}</a></li>' for i, h, _ in S) + "</ul>" + FIND_BOX +
            "".join(f'<section aria-labelledby="{i}"><h2 id="{i}">{h}</h2>{b}</section>' for i, h, b in S))
    m = re.search(r"<main\b[^>]*>", s); a, b = m.end(), s.index("</main>")
    s = s[:a] + "\n" + body + "\n" + s[b:]
    old = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
    s = s.replace(old, html.escape(DESC, quote=True)).replace("https://opensourcenursing.ca/Clinical_Nursing_Skills/\"", "https://opensourcenursing.ca/Clinical_Nursing_Skills/reference\"")
    s = re.sub(r"<title>.*?</title>", f"<title>{TITLE} · OpenSourceNursing.ca</title>", s)
    s = re.sub(r'(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*', lambda k: k.group(1) + f"{TITLE} · OpenSourceNursing.ca", s)
    s = re.sub(r'<script id="osn-jsonld".*?</script>\s*', "", s, flags=re.S)
    s = re.sub(r'<script id="osn-read-list">.*?</script>\s*', "", s, flags=re.S)      # for the contents page only
    style, script = PRINT_ONE.split("\n<script", 1)
    s = s.replace("</head>", CSS + "\n" + style + "\n</head>", 1).replace("</main>", "</main>\n<script" + script + "\n" + FIND_JS, 1)
    open(os.path.join(BOOK_DIR, "reference.html"), "w", encoding="utf-8", newline="\n").write(s); print("wrote reference.html", len(s) // 1024, "KB")

PRINT = """@page{size:Letter;margin:15mm 16mm 16mm;@bottom-left{content:"Clinical Nursing Skills: A Canadian Open Text · EDITION · CC BY-NC-SA 4.0";font:7.5pt "Atkinson Hyperlegible Next"}@bottom-right{content:counter(page);font:8pt "Atkinson Hyperlegible Next"}}
body{font:9.4pt/1.36 "Atkinson Hyperlegible Next","Atkinson Hyperlegible Next Ext";color:#16202c}h1{font-size:22pt;color:#1e3a5f;margin:0 0 8pt}h2{font-size:14pt;color:#1e3a5f;margin:0 0 5pt;bookmark-level:2}.ch{font-size:15pt;color:#b3261e;bookmark-level:1;break-before:page;margin:0 0 10pt}.sk{break-before:page}.ch+.sk{break-before:auto}
.who{display:flex;gap:14pt;margin:0 0 7pt}.who span{flex:1;border-bottom:.8pt solid #55616f;padding-bottom:11pt;font-size:8.2pt}table{width:100%;border-collapse:collapse}th,td{border:.6pt solid #b9c3cf;padding:3.4pt 5pt;text-align:left;vertical-align:top}thead th{background:#e6ebf2;font-size:8.2pt}
tr{break-inside:avoid}.n{width:24pt}.c{width:42pt;text-align:center}.star{color:#b3261e}.crit td:nth-child(2){font-weight:700}.eq,.note{font-size:8.4pt;margin:0 0 6pt}.note{margin-top:6pt}caption{text-align:left;font-weight:700;padding:5pt 0 3pt}ol{columns:2;font-size:9pt}li{break-inside:avoid}a{color:inherit;text-decoration:none}.pg::after{content:target-counter(attr(data-t),page)}"""

def checklists():
    sys.path.insert(0, os.path.join(BOOK_DIR, "..", "_tools", "skills_pdf"))
    import build_skills_pdf as b                       # for the fonts and WeasyPrint's library folder
    chs = bm.chapters(); out = []; toc = []
    for d in chs:
        out.append(f'<p class="ch" id="c{d["n"]}">Chapter {d["n"]}: {html.escape(d["meta"]["title"])}</p>'); toc.append(f'<p><strong>Chapter {d["n"]}: {html.escape(d["meta"]["title"])}</strong></p>')
        for p in d["pages"]:
            if not re.match(r"\d+\.\d+ ", p["title"]): continue
            h = p["html"]; tables = re.findall(r'<table class="steps".*?</table>', h, re.S); t2 = ""
            eq = re.search(r'-equipment">Equipment</h2>\s*<ul>(.*?)</ul>', h, re.S)
            items = "; ".join(bm.plain(x) for x in re.findall(r"<li>(.*?)</li>", eq.group(1), re.S)) if eq else ""
            for t in tables:
                cap = re.sub(r"^Table \d+\.\d+ ", "", bm.plain(re.search(r"<caption>(.*?)</caption>", t, re.S).group(1))); rows = ""
                for crit, n, act in re.findall(r'<tr( class="crit")?[^>]*><th scope="row"[^>]*>.*?(\d+)(?:<span class="vh">[^<]*</span>)?</th><td[^>]*>(.*?)</td>', t, re.S):
                    act = re.sub(r"</?a\b[^>]*>", "", act)
                    rows += f'<tr{" class=crit" if crit else ""}><td class="n">{"<span class=star>★</span> " if crit else ""}{n}</td><td>{act}</td><td class="c">☐</td><td class="c">☐</td></tr>'
                t2 += f'<table><caption>{cap}</caption><thead><tr><th class="n">Step</th><th>Action</th><th class="c">Done</th><th class="c">Not yet</th></tr></thead><tbody>{rows}</tbody></table>'
            i = p["id"]; toc.append(f'<p><a href="#{i}">{html.escape(p["title"])} <span class="pg" data-t="#{i}"></span></a></p>')
            out.append(f'<section class="sk" id="{i}"><h2>{p["title"]}</h2><div class="who"><span>Name</span><span>Date</span><span>Observed by</span></div><p class="eq"><strong>Equipment:</strong> {items}</p>{t2}'
                       '<p class="note">★ Critical step: skip it or do it wrongly, and it could injure the client or you. Comments:</p></section>')
    front = ('<h1>Clinical Nursing Skills: Checklists</h1><p>Steps only, taken from <em>Clinical Nursing Skills: A Canadian Open Text</em> by Andrew Lee. The reasons, the evidence, your scope of practice and what to report are in the book, at opensourcenursing.ca. '
             'Follow your agency’s policy when it differs.' + (' <strong>This is a draft for review:</strong> check each skill against current guidelines before you teach or use it.' if bm.common.draft() else '') + '</p><div style="columns:2;font-size:8.4pt;line-height:1.25">' + "".join(toc) + "</div>")
    doc = (f'<!DOCTYPE html><html lang="en-CA"><head><meta charset="utf-8"><title>Clinical Nursing Skills: Checklists</title><meta name="author" content="Andrew Lee"><style>{b.book.font_css()}{PRINT.replace("EDITION", bm.common.edition())}</style></head><body>{front}{"".join(out)}</body></html>')
    from weasyprint import HTML
    f = os.path.join(BOOK_DIR, "Clinical_Nursing_Skills_Checklists.pdf")
    HTML(string=doc, base_url=HERE).write_pdf(f, pdf_tags=True); print("wrote", os.path.basename(f), os.path.getsize(f) // 1024, "KB")

if __name__ == "__main__": checklists() if "checklists" in sys.argv else page()
