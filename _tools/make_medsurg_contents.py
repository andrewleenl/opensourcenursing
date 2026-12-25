"""Makes the contents page of Medical-Surgical Nursing (Medical-Surgical_Nursing/index.html).

Run it from the site folder after a chapter's title, topics or slides change (CH_DATA in index.html), after a PDF is rebuilt
(the page shows the sizes), or after the Clinical Nursing Skills contents page changes (its frame is reused):

    python _tools/make_medsurg_contents.py

Run optimize_site.py afterwards. It writes the sections of each chapter, for "Find a chapter", into the page.
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLDER = os.path.join(ROOT, "Medical-Surgical_Nursing")
BOOK = "Medical-Surgical Nursing: A Canadian Open Text"
URL = "https://opensourcenursing.ca/Medical-Surgical_Nursing/"
CNS_BOOK, CNS_URL = "Clinical Nursing Skills: A Canadian Open Text", "https://opensourcenursing.ca/Clinical_Nursing_Skills/"
DESC = ("Medical-Surgical Nursing: A Canadian Open Text. A free adult medical-surgical nursing textbook in 36 chapters for Canadian "
        "RPN and RN students, with lecture slides, key terms and practice questions for every chapter.")
PDF = "Medical-Surgical_Nursing_A_Canadian_Open_Text.pdf"
# number, name, PDF (made by _tools/medsurg_pdf/build_medsurg_pdf.py units)
UNITS = [
    ("I", "Foundations of Canadian Medical-Surgical Practice", "Unit_1_Foundations_of_Canadian_Medical_Surgical_Practice.pdf"),
    ("II", "Cross-Cutting Clinical Priorities in Adult Care", "Unit_2_Cross_Cutting_Clinical_Priorities_in_Adult_Care.pdf"),
    ("III", "Respiratory Nursing Care", "Unit_3_Respiratory_Nursing_Care.pdf"),
    ("IV", "Cardiovascular & Vascular Nursing Care", "Unit_4_Cardiovascular_and_Vascular_Nursing_Care.pdf"),
    ("V", "Hematologic, Immunologic & Endocrine Care", "Unit_5_Hematologic_Immunologic_and_Endocrine_Care.pdf"),
    ("VI", "Gastrointestinal, Hepatic, Biliary & Pancreatic Care", "Unit_6_Gastrointestinal_Hepatic_Biliary_and_Pancreatic_Care.pdf"),
    ("VII", "Renal, Urologic & Reproductive Health Care", "Unit_7_Renal_Urologic_and_Reproductive_Health_Care.pdf"),
    ("VIII", "Neurologic & Cerebrovascular Nursing Care", "Unit_8_Neurologic_and_Cerebrovascular_Nursing_Care.pdf"),
    ("IX", "Musculoskeletal, Integumentary & Sensory Care", "Unit_9_Musculoskeletal_Integumentary_and_Sensory_Care.pdf"),
]
# after the last chapter: sign, address, title, what it is, other words that find it
BACK = [
    ("A", "../#labs", "Appendix A: Canadian Lab Values", "%d lab tests with adult normal ranges in SI units, critical values and related chapters",
     "canadian si reference laboratory lab values intervals critical thresholds mmol/l analytes"),
    ("Lab", "../lab-drill", "Lab Values Drill", "See a lab result and decide whether it is low, normal, high or critical", "practise practice labs normal ranges quiz"),
    ("A–Z", "../medsurg-glossary", "Glossary", "Every key term in the book, with the chapters that define it", "key terms definitions words dictionary vocabulary"),
    ("Ab", "../abbreviations", "Abbreviations", "What the short forms in all three textbooks mean, and where to read about them", "acronyms short forms medical"),
    ("Rx", "../medications", "Medications A to Z", "The medications named in the nursing textbooks, each with its class and the sections to read",
     "drugs medicines drug classes pharmacology brand names generic"),
    ("Q", "../mixed-practice?topic=b0", "Mixed Practice", "Practice questions from all the chapters, in random sets of 10, 25 or 50", "questions quiz test exam rex-pn nclex-rn review"),
    ("T", "../practice-test", "Practice Test", "A timed test in the proportions of the REx-PN or NCLEX-RN test plan, scored by client need", "timed exam mock rex-pn nclex-rn client needs"),
]
CSS = """<style>
.ms-find{margin:1.8rem 0 0}.ms-find label{display:block;margin:0 0 .4rem;font-weight:700;color:var(--osn-hdr-title,#1E3A5F)}
.ms-find input{width:100%;max-width:33rem;min-height:44px;padding:.6rem .75rem;border:1.5px solid var(--line-strong,#66768A);border-radius:6px;background:var(--surface);color:var(--ink);font:inherit}
.ms-find p{margin:.5rem 0 0;font-size:.9375rem;color:var(--muted)}
.ms-unit{display:flex;flex-wrap:wrap;align-items:end;justify-content:space-between;gap:.4rem 1.5rem;margin:2.6rem 0 0;border-bottom:2px solid var(--accent)}
main.sm-wide .ms-unit .sm-part{margin:0;border:0}
.ms-pdf{display:inline-flex;align-items:center;min-height:44px;font-weight:600}
.ms-ch{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:0 1rem;align-items:center}
.ms-ch>a.sm-lva{min-height:44px}.sm-lv.ms-ch>a.osn-x-btn{display:inline-flex;padding:.6rem 1rem}
.ms-secs{grid-column:1/-1;list-style:none;margin:0 0 .8rem 3.1rem;padding:0}.ms-secs a{display:flex!important;align-items:center;min-height:44px;padding:0!important;color:var(--link)!important;text-decoration:underline!important;text-underline-offset:3px}
.sm-levels.ms-back .sm-lv a{grid-template-columns:3.2rem minmax(0,1fr) minmax(0,1.15fr)}
@media (max-width:45em){.ms-ch{grid-template-columns:minmax(0,1fr)}.sm-lv.ms-ch>a.osn-x-btn{justify-self:start;margin:0 0 .9rem 3.1rem}.sm-levels.ms-back .sm-lv a{grid-template-columns:3.2rem minmax(0,1fr)}}
@media print{.ms-find,.ms-pdf{display:none!important}}
</style>"""
SCRIPT = r"""<script>
/* Find a chapter: each word typed must begin a word. "heart attack" also finds myocardial infarction, and fluids finds fluid. The sections
   and the synonyms are written by home_sections() in optimize_site.py. The list itself is ordinary HTML (_tools/make_medsurg_contents.py). */
addEventListener("DOMContentLoaded", function(){
  var BOOK = { s: [], same: [] }, box = document.querySelector(".ms-find"), input = document.getElementById("chSearchInput"), said = document.getElementById("chCount");
  try { BOOK = JSON.parse(document.getElementById("osn-sections").textContent); } catch(e){}
  function low(s){ return (s.normalize ? s.normalize("NFKD") : s).toLowerCase(); }
  var SAME = BOOK.same.map(function(g){ return g.toLowerCase().split(", "); }), SHORT = {};      /* mi, pe, tb: whole words only, so MI does not find microbiology */
  SAME.forEach(function(g){ g.forEach(function(w){ if(w.length < 4) SHORT[w] = 1; }); });
  function has(hay, q){
    return low(q).split(/[\s,;]+/).filter(Boolean).every(function(w){
      if(w.length > 4 && /[^su]s$/.test(w)) w = w.slice(0, -1);
      return new RegExp("(^|[^a-z0-9])" + w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + (SHORT[w] ? "(?![a-z0-9])" : "")).test(hay);
    });
  }
  function names(q){      /* what was typed, and other names for it */
    q = low(q).trim().replace(/\s+/g, " "); var out = [q];
    SAME.forEach(function(g){ if(g.some(function(w){ return w === q || (q.length > 4 && w.indexOf(q) === 0); })) out = out.concat(g); });
    return out;
  }
  var items = [].slice.call(document.querySelectorAll("#chList [data-find]")), parts = [].slice.call(document.querySelectorAll("#chList .ms-part")), chapters = items.filter(function(li){ return li.dataset.n; });
  function look(){
    var term = input.value.trim().toLowerCase(), asked = term ? names(term) : [], number = /^(?:ch|chapter)?\.?\s*(\d+)$/.exec(term), unit = /^unit\s+([ivx]+)$/.exec(term);
    function found(hay){ hay = low(hay); return asked.some(function(q){ return has(hay, q); }); }
    [].forEach.call(document.querySelectorAll(".ms-secs"), function(e){ e.remove(); });
    /* first the titles and topics; if no chapter has the word there, the headings inside the sections */
    function hits(deep){ return chapters.filter(function(li){
      li.secs = [];
      if(!term) return true;
      if(number) return +li.dataset.n === +number[1];
      if(unit) return li.dataset.unit === unit[1];
      li.secs = (BOOK.s[li.dataset.n - 1] || []).filter(function(s){ return found(deep ? s[1] + " " + s[2] : s[1]); });
      return li.secs.length > 0 || found(li.dataset.find);
    }); }
    var list = hits(false); if(!list.length) list = hits(true);
    var back = items.filter(function(li){ return !li.dataset.n && (!term || has(low(li.dataset.find), term)); });
    items.forEach(function(li){ li.hidden = list.indexOf(li) < 0 && back.indexOf(li) < 0; });
    parts.forEach(function(p){ p.hidden = !p.querySelector("[data-find]:not([hidden])"); });
    if(term) list.forEach(function(li){
      if(!li.secs.length) return;
      var ul = document.createElement("ul"); ul.className = "ms-secs";
      li.secs.slice(0, 4).forEach(function(s){ var a = document.createElement("a"), x = document.createElement("li"); a.href = li.querySelector("a").getAttribute("href") + "#" + s[0]; a.textContent = s[1]; x.append(a); ul.append(x); });
      li.append(ul);
    });
    said.textContent = !term ? chapters.length + " chapters, an appendix and a glossary" : list.length || back.length ? "Showing " + list.length + " of " + chapters.length + " chapters" + (back.length ? " and " + back.length + " more " + (back.length > 1 ? "pages" : "page") : "") : "No chapters match. Try a shorter word, or ";
    if(term && !list.length && !back.length){ var a = document.createElement("a"); a.href = "../search?q=" + encodeURIComponent(term); a.textContent = "search inside the chapters"; said.append(a, "."); }
  }
  box.hidden = false; input.addEventListener("input", look); look();
  addEventListener("pageshow", look);
});
</script>"""


def esc(s):
    return html.escape(s, quote=True)


def size(path):
    b = os.path.getsize(path) / 1e6
    return "%.0f MB" % b if b >= 10 else "%.1f MB" % b


def main():
    page = open(os.path.join(ROOT, "Clinical_Nursing_Skills", "index.html"), encoding="utf-8").read()
    home = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    chapters = json.loads(re.search(r"var CH_DATA = (\[.*?\]);", home, re.S)[1])
    labs = len(json.loads(re.search(r"var SI_LABS = (\[.*?\]);\n", home, re.S)[1]))
    cover = re.search(r"assets/img/home/medsurg-cover-\w+\.svg", home)[0]
    edition = re.search(r"medsurg: '1st edition, ([^']+)'", home)[1]
    for c in chapters:
        for f in (c["file"], c["pptx"]):
            assert os.path.exists(os.path.join(FOLDER, f)), f

    body = [
        '<div class="osn-open">', '<div class="sm-title">',
        '<div class="sm-cover" aria-hidden="true"><img src="../%s" width="612" height="792" alt="" class="sm-svg"></div>' % cover,
        "<div>",
        '<p class="osn-kicker">OpenSourceNursing.ca · First Edition, %s</p>' % edition,
        '<h1 class="osn-h1"><span style="white-space:nowrap">Medical-Surgical</span> Nursing: <span style="white-space:nowrap">A Canadian Open Text</span></h1>',
        '<p class="osn-by">Andrew Lee, BEd, BN, MN, RN, CCN(C) · Open Source Nursing · CC BY-NC-SA 4.0</p>',
        '<p class="osn-x-row"><a class="osn-x-btn primary" href="%s">Start with Chapter 1 →</a><a class="osn-x-btn" href="%s" download>Download the book (PDF, %s)</a>'
        '<a class="osn-x-btn" href="../medsurg-glossary">Glossary</a></p>' % (chapters[0]["file"][:-5], PDF, size(os.path.join(FOLDER, PDF))),
        "</div></div>",
        '<p class="osn-lead">Choose a chapter to read it online, or download its lecture slides. <a class="xref" href="../medsurg-competency-map">About this textbook</a> covers how it was made and reviewed, using it outside Ontario, the exams and the competency map.</p>',
        "</div>", CSS,
        '<div class="ms-find" role="search" hidden><label for="chSearchInput">Find a chapter</label><input type="search" id="chSearchInput" placeholder="e.g. sepsis, ECG, diabetes" autocomplete="off"><p id="chCount" role="status"></p></div>',
        SCRIPT, '<div id="chList">',
    ]
    for i, (n, name, pdf) in enumerate(UNITS):
        body.append('<section class="ms-part"><div class="ms-unit"><h2 class="sm-part">Unit %s: %s</h2><a class="ms-pdf" href="units/%s" download>Download Unit %s (PDF, %s)</a></div>'
                    % (n, esc(name), pdf, n, size(os.path.join(FOLDER, "units", pdf))))
        body.append('<ul class="sm-levels">')
        for c in [c for c in chapters if c["unit"] == n]:
            find = "ch %d chapter %d unit %s %s %s %s" % (c["n"], c["n"], n, name, c["title"], c["topics"])
            body.append('<li class="sm-lv ms-ch" data-n="%d" data-unit="%s" data-find="%s"><a class="sm-lva" href="%s"><span class="no"><span class="sr-only">Chapter </span>%d</span><span class="ti">%s</span><span class="fx plain">%s</span></a>'
                        '<a class="osn-x-btn" href="%s" download aria-label="Slides for Chapter %d: %s (PowerPoint, %d slides, %s)">Slides</a></li>'
                        % (c["n"], n.lower(), esc(find), c["file"][:-5], c["n"], esc(c["title"]), esc(c["topics"]), esc(c["pptx"]), c["n"], esc(c["title"]), c["slides"], c["pptxSize"]))
        body.append("</ul></section>")
    body.append('<section class="ms-part"><h2 class="sm-part">Back of the Book</h2><ul class="sm-levels ms-back">')
    for sign, href, title, line, more in BACK:
        line = line % labs if "%d" in line else line
        body.append('<li class="sm-lv" data-find="%s"><a href="%s"><span class="no" aria-hidden="true">%s</span><span class="ti">%s</span><span class="fx plain">%s</span></a></li>'
                    % (esc("%s %s %s" % (title, line, more)), href, sign, title, line))
    body.append("</ul></section></div>")

    a = re.search(r"<main\b[^>]*>", page).end()
    page = page[:a] + "\n" + "\n".join(body) + "\n" + page[page.index("</main>"):]
    old = re.search(r'<meta name="description" content="([^"]*)"', page)[1]
    page = page.replace(old, esc(DESC)).replace(CNS_URL, URL)
    head, rest = page.split("<body>", 1)
    head = head.replace(CNS_BOOK, BOOK)
    rest = rest.replace('id="hdrBook">%s<' % CNS_BOOK, 'id="hdrBook">%s<' % BOOK)
    page = head + "<body>" + rest
    left = re.findall(r".{0,60}Clinical Nursing Skills.{0,40}", re.sub(r"<(style|script)\b.*?</\1>", "", page, flags=re.S))
    assert not left, "Clinical Nursing Skills text left in the page: %s" % left
    out = os.path.join(FOLDER, "index.html")
    open(out, "w", encoding="utf-8", newline="\n").write(page)
    print("wrote", out)


if __name__ == "__main__":
    main()
