"""Makes the book's contents page (Clinical_Nursing_Skills/index.html).

Run it from any folder after a chapter's title or file name changes, or after the PDF is rebuilt (the page shows its size):

    python Clinical_Nursing_Skills\\_source\\make_contents.py

The page reuses the header, styles and footer of the Survival Math contents page. Run optimize_site.py afterwards.
"""
import glob
import html
import importlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BOOK_DIR = os.path.dirname(HERE)
SITE = os.path.dirname(BOOK_DIR)
sys.path.insert(0, HERE)
import common  # noqa: E402

BOOK = "Clinical Nursing Skills: A Canadian Open Text"
PDF_CSS = '<style>.cns-pdfs{columns:2 20rem;column-gap:2.5rem;margin:0;padding:0;list-style:none}.cns-pdfs li{break-inside:avoid;margin:0;border-bottom:1px solid var(--line)}.cns-pdfs a{display:grid;grid-template-columns:2.1rem minmax(0,1fr) auto;gap:0 .5rem;align-items:baseline;min-height:44px;padding:.6rem 0;color:var(--osn-hdr-title,var(--ink));font-weight:600;line-height:1.35;text-decoration:none}.cns-pdfs a:hover span{text-decoration:underline;text-underline-offset:3px}.cns-pdfs b{color:var(--link)}.cns-pdfs small{color:var(--muted);font-size:.875rem;font-weight:400;white-space:nowrap}</style>'
FIND = """<style>.cs-find{margin:1.8rem 0 0}.cs-find label{display:block;margin:0 0 .4rem;font-weight:700;color:var(--osn-hdr-title,#1E3A5F)}.cs-find input{width:100%;max-width:33rem;min-height:44px;padding:.6rem .75rem;border:1.5px solid var(--line-strong,#66768A);border-radius:6px;background:var(--surface);color:var(--ink);font:inherit}.cs-find p{margin:.5rem 0 0;font-size:.9375rem;color:var(--muted)}.cs-find ul{list-style:none;margin:1rem 0 0;padding:0;border-top:2px solid var(--accent)}.cs-find ul:empty{display:none}.cs-find li{margin:0;border-bottom:1px solid var(--line)}.cs-find li a{display:grid;grid-template-columns:3.2rem minmax(0,1fr);align-items:baseline;min-height:44px;padding:.6rem 0;color:var(--accent);font-weight:600;text-decoration:none}.cs-find li a:hover span{text-decoration:underline}.cs-find li b{color:var(--link)}@media print{.cs-find{display:none}}</style>
<div class="cs-find" hidden><label for="csQ">Find a skill</label><input id="csQ" type="search" autocomplete="off" autocapitalize="none" spellcheck="false" placeholder="e.g. catheter, SBAR, insulin"><p id="csN" role="status"></p><ul id="csL"></ul></div>
<script id="cs-skills" type="application/json">%s</script>
<script>
/* Each skill is [chapter file, address, number, name, other names from the book's index] (make_contents.py). While there is a word in the box, the chapter list steps aside. */
addEventListener("DOMContentLoaded", function(){
  var S = JSON.parse(document.getElementById("cs-skills").textContent), box = document.querySelector(".cs-find"), q = document.getElementById("csQ"), said = document.getElementById("csN"), list = document.getElementById("csL"), all = document.getElementById("csAll");
  function low(s){ return s.toLowerCase().normalize("NFKD").replace(/[\\u0300-\\u036f]/g, "").replace(/[^a-z0-9.]+/g, " "); }
  function has(hay, w){ return w.every(function(x){ return (" " + hay).indexOf(" " + x) >= 0; }); }
  S.forEach(function(s){ s.name = low(s[2] + " " + s[3]); s.more = low(s[3] + " " + s[4]); });
  function look(){
    var w = low(q.value).split(" ").filter(Boolean).map(function(x){ return x.length > 4 ? x.replace(/(ing|es|e|s)$/, "") : x; }), first = [], then = [];
    list.textContent = ""; all.hidden = w.length > 0;
    if(!w.length){ said.textContent = S.length + " skills"; return; }
    S.forEach(function(s){ if(has(s.name, w)) first.push(s); else if(has(s.more, w)) then.push(s); });
    first = first.concat(then);
    first.forEach(function(s){
      var li = document.createElement("li"), a = document.createElement("a"), b = document.createElement("b"), t = document.createElement("span");
      a.href = s[0] + "#" + s[1]; b.textContent = s[2]; t.textContent = s[3]; a.append(b, t); li.append(a); list.append(li);
    });
    said.textContent = first.length ? first.length + (first.length === 1 ? " skill" : " skills") : "No skill has that name. Try a shorter word, or ";
    if(!first.length){ var a = document.createElement("a"); a.href = "../search?q=" + encodeURIComponent(q.value.trim()); a.textContent = "search the chapters"; said.append(a, "."); }
  }
  box.hidden = false; q.addEventListener("input", look); look();
  addEventListener("pageshow", look);
});
</script>"""


# what students call a skill, when the book uses the full name; only the finder reads these
EVERYDAY = [("blood pressure", "bp"), ("personal protective equipment", "ppe"), ("nasogastric", "ng"), ("intramuscular", "im"), ("subcutaneous", "subq sq sc"),
            ("indwelling catheter", "foley"), ("urine", "sample"), ("bed making", "bedmaking"), ("mechanical lift", "hoyer"), ("cardiac arrest", "code blue"),
            ("naloxone", "narcan"), ("blood glucose", "glucometer sugar")]


def skill_list(chapters):
    """Every skill with its address, and the other names that the book's index has for it."""
    names = json.load(open(os.path.join(HERE, "index_skills.json"), encoding="utf-8"))["skills"]
    out = []
    for n, c in chapters.items():
        page = open(os.path.join(BOOK_DIR, c[1]), encoding="utf-8").read()
        data = json.loads(re.search(r'<script[^>]*id="data"[^>]*>(.*?)</script>', page, re.S).group(1))
        for p in data["pages"]:
            t = re.match(r"(\d+\.\d+)\s+(.*)", html.unescape(re.sub(r"<[^>]+>", "", p["title"])))
            if t and t.group(1) in names:
                other = ", ".join(names[t.group(1)])
                hay = (t.group(2) + " " + other).lower()
                out.append([c[1][:-5], p["id"], t.group(1), t.group(2), " ".join([other] + [w for k, w in EVERYDAY if k in hay])])
    assert len(out) == 167, "the finder has %d skills" % len(out)
    return json.dumps(out, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


DESC = ("Clinical Nursing Skills: A Canadian Open Text. 167 skills for Canadian RPN and RN students, in 20 chapters, "
        "with step-by-step tables and the reason and evidence for every step.")
URL = "https://opensourcenursing.ca/Clinical_Nursing_Skills/"
PDF = "Clinical_Nursing_Skills.pdf"
CHECKLISTS = "Clinical_Nursing_Skills_Checklists.pdf"
PARTS = [
    ("Foundations for Safe Care", range(1, 5)),
    ("Assessment and Comfort", range(5, 8)),
    ("Nutrition, Elimination and Specimens", range(8, 12)),
    ("Medications and Intravenous Therapy", range(12, 15)),
    ("Wounds, Breathing and Surgery", range(15, 18)),
    ("Safety, Emergencies and the Lifespan", range(18, 21)),
]
ROMAN = ["I", "II", "III", "IV", "V", "VI"]


def meta(n):
    """Title, file name and one line about a chapter. Chapter 13 keeps its details in build.py's older form."""
    m = importlib.import_module("ch%02d_meta" % n)
    line = m.DESC.strip().replace("SpO2", "SpO₂")
    return m.TITLE, m.FILE + ".html", line[0].upper() + line[1:], len(m.SKILLS)


def main():
    page = open(os.path.join(SITE, "Survival_Math", "index.html"), encoding="utf-8").read()
    chapters = {n: meta(n) for n in range(1, 21)}
    skills = sum(c[3] for c in chapters.values())
    assert skills == 167, "The page says 167 skills, and the chapters have %d" % skills
    for c in chapters.values():
        assert os.path.exists(os.path.join(BOOK_DIR, c[1])), c[1]
    cover = os.path.basename(sorted(glob.glob(os.path.join(SITE, "assets", "img", "home", "clinical-skills-cover-*.svg")))[-1])
    pdf = os.path.join(BOOK_DIR, PDF)
    button = ""
    if os.path.exists(pdf):
        button = '<a class="osn-x-btn" href="%s" download>Download the book (PDF, %.0f MB)</a>' % (PDF, os.path.getsize(pdf) / 1e6)
    extra = '<a class="osn-x-btn" href="reference.html">Skills A to Z and glossary</a>'
    if os.path.exists(os.path.join(BOOK_DIR, CHECKLISTS)):
        extra += '<a class="osn-x-btn" href="%s" download>Skill checklists (PDF)</a>' % CHECKLISTS

    body = [
        '<div class="osn-open">', '<div class="sm-title">',
        '<div class="sm-cover" aria-hidden="true"><img src="../assets/img/home/%s" width="612" height="792" alt="" class="sm-svg"></div>' % cover,
        "<div>",
        '<p class="osn-kicker">OpenSourceNursing.ca · %sFirst Edition, January 2027</p>' % ("Draft for review · " if common.draft() else ""),
        '<h1 class="osn-h1">%s</h1>' % BOOK.replace("A Canadian Open Text", '<span style="white-space:nowrap">A Canadian Open Text</span>'),
        '<p class="osn-by">Andrew Lee, BEd, BN, MN, RN, CCN(C) · Open Source Nursing · CC BY-NC-SA 4.0</p>',
        '<p class="osn-x-row"><a class="osn-x-btn primary" href="%s">Start with Chapter 1 →</a>%s%s</p>' % (chapters[1][1], button, extra),
        "</div></div>",
        '<p class="osn-lead">%d clinical skills for Canadian practical nursing and registered nursing students, with the reason and the evidence for every step.</p>' % skills,
        '<p><strong>Draft for review.</strong> The author has reviewed all of the clinical content. Outside clinicians have not signed off on the high-risk chapters yet: medications, injections, IV therapy, respiratory care and emergency response. '
        'Check each skill against current guidelines and your agency’s policy before you teach or use it. <a class="xref" href="../reviewers">See who has reviewed the chapters</a></p>' if common.draft() else "",
        '<p class="how-link"><a class="xref" href="#how-to-use">How to use this book</a> is below the chapter list.</p>',
        "</div>",
        FIND.replace("%s", skill_list(chapters)),
        '<div id="csAll">',
        '<h2 style="margin-top:2.2rem">The 20 chapters</h2>',
    ]
    for i, (name, has) in enumerate(PARTS):
        body.append('<h2 class="sm-part">Part %s: %s</h2>' % (ROMAN[i], name))
        body.append('<ul class="sm-levels">')
        for n in has:
            title, file, line, _ = chapters[n]
            body.append('<li class="sm-lv"><a class="sm-lva" href="%s"><span class="no"><span class="sr-only">Chapter </span>%d</span><span class="ti">%s</span>'
                        '<span class="fx plain">%s</span></a></li>' % (file, n, html.escape(title), html.escape(line)))
        body.append("</ul>")
    body.append("</div>")
    body += [
        '<section id="how-to-use">', '<h2 class="sm-part">How to use this book</h2>',
        '<p>The skills are mapped to the College of Nurses of Ontario entry-to-practice competencies for RPNs and RNs. '
        "Each chapter ends with a summary, key terms, an unfolding case and practice questions with full rationales. <a href=\"../mixed-practice?topic=b1\">Mixed Practice</a> makes random sets from all 20 chapters, and <a href=\"../medications\">Medications A to Z</a> lists the medications in the two nursing textbooks, each with its class.</p>",
        '<h3>Every skill works the same way</h3>',
        '<ul class="osn-how">',
        "<li><strong>Scope and equipment.</strong> What the skill is for, who may do it in Ontario, and what to bring.</li>",
        "<li><strong>Steps.</strong> Each step has its reason and its source. A star (★) marks a critical step: skip it or do it wrongly, and it could injure the client or you, with no later step to catch the mistake.</li>",
        "<li><strong>After.</strong> Lifespan notes, what to report, and an example of what to chart.</li>",
        "</ul>",
        "<p><strong>RPN and RN students</strong> learn the same skills and the same critical steps. RN students also need the RN Focus boxes and the questions marked RN: clients who are complex, less predictable or at higher risk, and assigning care.</p>",
        "<p><strong>This is an Ontario book.</strong> Its laws, scope of practice and competencies are Ontario’s. Elsewhere in Canada the steps and the evidence still apply, but check your own regulator’s rules wherever you see a Scope in Practice box.</p>",
        "<p><strong>What is not here:</strong> implanted port access, ear irrigation, putting on casts, splints and bandages, a full mental status examination, and admission and transfer as a process. <strong>Taught inside another skill:</strong> the 12-lead electrocardiogram and heart monitors (Section 6.4), cast care (6.7), dementia and aphasia (6.9), flushing an eye (12.6), fluid under the skin (14.3), parenteral nutrition (14.11), suicide and abuse (18.6), and going home (1.6).</p>",
        "<p>Policies and products differ between agencies. When this book and your agency’s policy differ, follow the policy, and ask why.</p>",
        '</section>',
    ]
    pdfs = {n: "chapters/" + c[1][:-5] + ".pdf" for n, c in chapters.items()}
    pdfs = {n: p for n, p in pdfs.items() if os.path.exists(os.path.join(BOOK_DIR, p))}
    if pdfs:
        assert len(pdfs) == 20, "some chapter PDFs are missing: run build_skills_pdf.py chapters"
        body.append('<h2 class="sm-part" id="chapter-pdfs">One chapter at a time (PDF)</h2><p>Each file has the whole chapter, with its answers and references.</p>' + PDF_CSS + '<ul class="cns-pdfs">' + "".join(
            '<li><a class="cp" href="%s" download><b><span class="sr-only">Chapter </span>%d</b><span>%s</span><small>%.1f MB</small></a></li>' % (p, n, html.escape(chapters[n][0]), os.path.getsize(os.path.join(BOOK_DIR, p)) / 1e6) for n, p in pdfs.items()) + "</ul>")
    body.append('<h2 class="sm-part" id="link-to-a-skill">Link to one skill</h2><p>Every skill has its own address, which stays the same when a chapter is updated. Open the skill and copy the address from your browser, or copy its link from '
                '<a href="reference.html#skills">Skills A to Z</a>. For example, Section 5.6 is <a href="%s#s05-6">%s%s#s05-6</a>.</p>' % (chapters[5][1], URL.replace("https://", ""), chapters[5][1]))
    body.append('<h2 class="sm-part" id="how-made">How this book was made and reviewed</h2><p>%s</p><p>%s</p>' % (common.made().replace("opensourcenursing.ca/errata.html", '<a href="../errata.html">opensourcenursing.ca/errata.html</a>'), common.HIERARCHY))
    main_open = re.search(r"<main\b[^>]*>", page).group(0)
    a, b = page.index(main_open) + len(main_open), page.index("</main>")
    page = page[:a] + "\n" + "\n".join(body) + "\n" + page[b:]

    # the words in the head and the header
    old = re.search(r'<meta name="description" content="([^"]*)"', page).group(1)
    page = page.replace(old, html.escape(DESC, quote=True))
    page = page.replace("https://opensourcenursing.ca/Survival_Math/", URL)
    head, rest = page.split("<body>", 1)
    title = re.search(r"<title>.*?</title>", head).group(0)
    head = head.replace(title, "<title>%s · OpenSourceNursing.ca</title>" % BOOK)
    head = re.sub(r'content="Survival Math: A Canadian Open Text · OpenSourceNursing.ca"', 'content="%s · OpenSourceNursing.ca"' % BOOK, head)

    def ld(m):
        d = json.loads(m.group(2))
        d["name"], d["url"], d["description"] = BOOK, URL, DESC
        return m.group(1) + json.dumps(d, ensure_ascii=False, indent=1) + "\n" + m.group(3)
    head = re.sub(r'(<script id="osn-jsonld" type="application/ld\+json">\n)(.*?)(</script>)', ld, head, flags=re.S)
    rest = rest.replace('id="hdrBook">Survival Math: A Canadian Open Text<', 'id="hdrBook">%s<' % BOOK)
    page = head + "<body>" + rest
    visible = re.sub(r"<(style|script)\b.*?</\1>", "", page, flags=re.S)
    left = re.findall(r".{0,60}Survival.{0,40}", visible)
    assert not left, "Survival Math text left in the page: %s" % left
    out = os.path.join(BOOK_DIR, "index.html")
    open(out, "w", encoding="utf-8", newline="\n").write(page)
    print("wrote", out)


if __name__ == "__main__":
    main()
