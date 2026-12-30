"""Parts that every chapter shares: the outcomes table, the before-and-after routine and the About page."""

import html as _h, json, os, re, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "_tools"))
import outside_reviews

# The College of Nurses of Ontario documents that the book cites: the year each was published, and its title.
# In the chapters, write CNO, {y:scope} or CNO ({y:scope}): build.py puts in the year, with a letter when a chapter cites
# two documents from one year (in title order, as APA asks). When CNO replaces a standard, change its year here and its entry in REFLIB.
CNO = {
 "rn": ("2019", "Entry-to-practice competencies for registered nurses"),
 "rpn": ("2023", "Entry-to-practice competencies for registered practical nurses"),
 "scope": ("2026", "Scope of practice"),
 "conduct": ("2026", "Code of conduct"),
 "council": ("2026", "Council approves changes"),
 "consent": ("2025", "Consent"),
 "directives": ("2025", "Directives"),
 "documentation": ("2025", "Documentation"),
 "medication": ("2026", "Medication"),
 "virtual": ("2026", "Virtual care"),
 "social": ("2026", "Social media: Reflect before you post"),
 "deathcert": ("2025", "Decision tree for registered nurses"),
 "ucp": ("2025", "Working with unregulated care providers"),
 "maid": ("2025", "Guidance on nurses' roles in medical assistance in dying"),
}
# New versions that will replace the ones above. check_book.py reports a problem from the date given, until "done" is True.
CNO_CHANGES = [{"date": "2027-03-01", "docs": ["medication"], "done": True},      # scope and medication: the March 2027 standards were read and the book changed on December 23, 2026
               {"date": "2027-09-01", "docs": ["rn", "rpn"], "done": False}]      # CNO newsletter, October 2026: the revised entry-level competencies take effect in Ontario in September 2027. competencies.json then needs a new mapping

def years(x, refs):
    """Put the years into text, or into every piece of text in a list or dictionary."""
    cited = {k for r in refs for k in re.findall(r"\{y:(\w+)\}", r)}
    tag = {}
    for k in CNO:
        y = CNO[k][0]; same = sorted((d for d in cited if CNO[d][0] == y), key=lambda d: CNO[d][1])
        tag[k] = y + ("abcdef"[same.index(k)] if len(same) > 1 and k in same else "")
    def go(v):
        if isinstance(v, str): return re.sub(r"\{y:(\w+)\}", lambda m: tag[m.group(1)], v)
        if isinstance(v, dict): return {k: go(w) for k, w in v.items()}
        if isinstance(v, (list, tuple)): return [go(w) for w in v]
        return v
    return go(x)

COMPETENCIES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "competencies.json"), encoding="utf-8"))

def outcomes(ch):
    """The outcomes table of a chapter, from competencies.json."""
    def focus(r):
        s = r.get("rn_focus")
        return f' (RN Focus, Section{"s" if len(s) > 1 else ""} {", ".join(s[:-1]) + " and " + s[-1] if len(s) > 1 else s[0]})' if s else ""
    body = "\n".join(f"<tr><td>{i}</td><td>{r['outcome']}{focus(r)}</td><td>{r['rn']}</td><td>{r['rpn']}</td></tr>" for i, r in enumerate(COMPETENCIES["chapters"][str(ch)], 1))
    return f'''<p>When you finish this chapter, you will be able to do each outcome below. Each outcome is linked to the College of Nurses of Ontario (CNO) entry-to-practice competencies for registered nurses (RNs), which are numbered by role (CNO, {{y:rn}}), and for registered practical nurses (RPNs), which are numbered in one list (CNO, {{y:rpn}}).</p>
<div class="tbl"><table class="lo">
<caption>Table {ch}.1 Learning outcomes mapped to CNO entry-to-practice competencies</caption>
<thead><tr><th scope="col">#</th><th scope="col">Learning outcome</th><th scope="col">RN competencies (CNO, {{y:rn}})</th><th scope="col">RPN competencies (CNO, {{y:rpn}})</th></tr></thead>
<tbody>
{body}
</tbody></table></div>
<p class="small">The last outcome is for RN students, and the RN Focus boxes teach it. Competency wording is paraphrased. RN codes give the role and competency number from the {{y:rn}} document; RPN codes give the competency number from the {CNO["rpn"][0]} document.</p>
'''

C = "https://www.cno.org/Assets/CNO/Documents/Standard-and-Learning/Practice-Standards/"

def link(u):
    return f'<a href="{u}">{u}</a>'

# References that several chapters use, each checked against the source in December 2026.
REFLIB = {
 "rn": 'College of Nurses of Ontario. ({y:rn}). <em>Entry-to-practice competencies for registered nurses</em>. ' + link("https://cno.org/Assets/CNO/Documents/Become-a-Nurse/41037-entry-to-practice-competencies-2020.pdf"),
 "scope": 'College of Nurses of Ontario. ({y:scope}). <em>Scope of practice</em> [Practice standard, in effect March 1, 2027]. ' + link("https://cno.org/Assets/CNO/Documents/Standard-and-Learning/Practice-Standards/49041-scope-of-practice-march-2027.pdf"),
 "rpn": 'College of Nurses of Ontario. ({y:rpn}). <em>Entry-to-practice competencies for registered practical nurses</em>. ' + link("https://www.cno.org/Assets/CNO/Documents/Become-a-Nurse/41042_entrypracrpn-2020.pdf"),
 "conduct": 'College of Nurses of Ontario. ({y:conduct}). <em>Code of conduct</em> [Practice standard, updated March 2026]. ' + link("https://cno.org/Assets/CNO/Documents/Standard-and-Learning/Practice-Standards/49040_code-of-conduct.pdf"),
 "virtual": 'College of Nurses of Ontario. ({y:virtual}). <em>Virtual care</em> [Practice guideline, updated November 2026]. ' + link(C + "practice-guideline-virtual-care-en.pdf"),
 "consent": 'College of Nurses of Ontario. ({y:consent}). <em>Consent</em> [Practice guideline]. ' + link("https://cno.org/Assets/CNO/Documents/Standard-and-Learning/Practice-Standards/41020_consent.pdf"),
 "documentation": 'College of Nurses of Ontario. ({y:documentation}). <em>Documentation</em> [Practice standard, in effect February 1, 2026]. ' + link(C + "41001_documentation.pdf"),
 "medication": 'College of Nurses of Ontario. ({y:medication}). <em>Medication</em> [Practice standard, in effect March 1, 2027]. ' + link(C + "41007_medication-march-2027.pdf"),
 "reg275": 'General, O. Reg. 275/94. (1994). Under <em>Nursing Act, 1991</em>, S.O. 1991, c. 32. ' + link("https://www.ontario.ca/laws/regulation/940275"),
 "hcca": '<em>Health Care Consent Act, 1996</em>, S.O. 1996, c. 2, Sched. A. ' + link("https://www.ontario.ca/laws/statute/96h02"),
 "phipa": '<em>Personal Health Information Protection Act, 2004</em>, S.O. 2004, c. 3, Sched. A. ' + link("https://www.ontario.ca/laws/statute/04p03"),
 "hh": 'Provincial Infectious Diseases Advisory Committee. (2014). <em>Best practices for hand hygiene in all health care settings</em> (4th ed.). Public Health Ontario. ' + link("https://www.publichealthontario.ca/-/media/Documents/B/2014/bp-hand-hygiene.pdf"),
 "bccampus": 'Doyle, G. R., &amp; McCutcheon, J. A. (2015). <em>Clinical procedures for safer patient care</em>. BCcampus. ' + link("https://opentextbc.ca/clinicalskills/"),
 "dnu": 'Institute for Safe Medication Practices Canada. (2006). <em>Do not use: Dangerous abbreviations, symbols and dose designations</em>. ' + link("https://www.ismp-canada.org/download/ISMPCanadaListOfDangerousAbbreviations.pdf"),
 "needle": 'Needle Safety, O. Reg. 474/07. (2007). ' + link("https://www.ontario.ca/laws/regulation/070474"),
}

def ref(key):
    return REFLIB[key]

# The same wording in every chapter: O. Reg. 275/94, ss. 15 and 15.1 (read on e-Laws, December 2026)
INITIATE = ("In some settings outside hospitals, RNs and RPNs who have the competence may <strong>initiate</strong> certain controlled acts without an order. "
            "Since July 1, 2023, the list in the regulation is the same for RNs and RPNs (O. Reg. 275/94, ss. 15, 15.1). "
            "In a hospital, nurses always need an order or directive, because the <em>Public Hospitals Act</em> requires one, and an employer can limit what a nurse does (CNO, {y:scope}).")
# For the second and later sections of one chapter, so that the full paragraph is read once
INITIATE_SHORT = ("In a hospital, nurses always need an order or directive. In some other settings, RNs and RPNs who have the competence may <strong>initiate</strong> it (Section 1.4).")

import signoff
REVIEWERS = {"build": json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "changelog.json"), encoding="utf-8"))["entries"][0]["date"], "chapters": signoff.signed(), "questions": signoff.signed_questions()}      # who signed off: only from REVIEWER_SIGNOFF.md. build: the date of the newest change log entry
ERRATA = "https://opensourcenursing.ca/errata"
# Andrew confirmed on December 22, 2026 having reviewed all of the clinical content. An outside reviewer still comes only from REVIEWER_SIGNOFF.md.
AUTHOR_REVIEW = "The author, Andrew Lee, RN, CCN(C), has reviewed all of the clinical content in this %s."

def reviewed(ch):
    """Who has read the chapter, in one to three sentences, for its opening page, its About page and the PDF. The names come from REVIEWER_SIGNOFF.md, which only the author or the reviewer fills in."""
    r, q = REVIEWERS["chapters"].get(int(ch)), REVIEWERS["questions"].get(int(ch)); out = AUTHOR_REVIEW % "chapter"
    if r: out += (f" {'Critical steps signed' if r['scope'] == 'Critical steps only' else 'Signed'} off by {_h.escape(r['name'])} on {long_date(r['date'])}"
                  f"{', with changes listed' if 'changes' in r['outcome'] else ''} (build reviewed: {_h.escape(r['build'])}).")
    if q: out += f" Questions and rationales signed off by {_h.escape(q['name'])} on {long_date(q['date'])}."
    return out

HIGH_RISK = (12, 13, 14, 16, 19)   # medications, injections, IV therapy, respiratory care, emergency response

def draft(ch=None):
    """True while the book is a draft for review: until an outside reviewer has signed off on every HIGH_RISK chapter. With a number: that chapter, unless it is signed off itself.
    note() puts the label on the chapters' first pages, make_contents.py on the contents page, edition() on the PDFs. When the book is no longer a draft, take it off index.html (EDITION) and instructor-files.html by hand."""
    done = {int(n) for n, r in REVIEWERS["chapters"].items() if r["scope"] == "Whole chapter"}
    return not set(HIGH_RISK) <= done and (ch is None or int(ch) not in done)

def note(ch):
    """The clinical review note of a chapter's opening page, on the website (chapter_record.py) and in the PDF: the draft label, then reviewed()."""
    return ("Draft for review. No outside clinician has signed off on this chapter yet. " if draft(ch) else "") + reviewed(ch)

def edition():
    """For the PDFs: cover, title page, copyright page and the foot of the checklists."""
    return ("Draft for Review · " if draft() else "") + "First Edition, January 2027"

def long_date(d):
    y, m, day = d.split("-")
    return f"{'January February March April May June July August September October November December'.split()[int(m) - 1]} {int(day)}, {y}"

HIERARCHY = ("When sources disagree, this book uses them in this order: (1) Ontario law, College of Nurses of Ontario standards and Ontario guidelines; (2) Canadian guidelines, and Canadian product monographs; "
             "(3) international guidelines and standards; (4) primary studies and systematic reviews; (5) the published policy of another province, country or hospital. "
             "A textbook, or “standard nursing practice”, supports a step only when none of these covers it. "
             "A table says so when a critical step rests on a source from outside Canada because no Ontario or Canadian source was found.")

def made():
    """How the book was made and reviewed: one wording for the PDF, the chapters and the contents page."""
    done = sorted(n for n, r in REVIEWERS["chapters"].items() if r["scope"] == "Whole chapter")
    state = ("No outside clinician has signed off on a chapter yet." if not done else
             f"At the time of this build, a named reviewer has signed off on {'Chapter' if len(done) == 1 else 'Chapters'} {', '.join(map(str, done[:-1])) + ' and ' * (len(done) > 1) + str(done[-1])}, and not on the others." if len(done) < 20 else
             "A named reviewer has signed off on every chapter.")
    return (f"Andrew Lee, RN, CCN(C), is the author and is responsible for the content. The author has reviewed all of the clinical content in this book, including the steps, tables, cases, questions and answers. "
            f"Facts, statistics and guideline recommendations are cited to their sources in each chapter's reference list. "
            f"Scripts check the links, the calculations and the answer keys. The clinical review is the author's own. {state} "
            f"The page “About This Book” in each online chapter names its reviewers. Corrections are dated in the change log at opensourcenursing.ca/errata. "
            f"The text was written for this book. <a href=\"https://opensourcenursing.ca/#ai\">Artificial intelligence (AI) tools</a> were used in the drafting and to compare the steps with their sources.")

def count_originals(ch):
    """How many of the chapter's figures were drawn for the book."""
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"figures_ch{ch:02d}.json")
    if os.path.exists(p): return sum(i["author"] == "Andrew Lee" and i["commons_title"] is None for i in json.load(open(p, encoding="utf-8")))
    import figures
    return sum(v[3] == "OWN" for v in figures.FIGS.values())

# People who commented on a chapter and agreed to be named are in _tools/chapter_reviews.json. This is thanks, not a sign-off: a sign-off comes only from REVIEWER_SIGNOFF.md.

def about(ch, title, originals=0):
    code = f"CNS{ch:02d}"
    originals = count_originals(ch)                          # counted, so that the sentence stays true when figures change
    num = {1: "one original diagram is", 2: "two original diagrams are", 3: "three original diagrams are", 4: "four original diagrams are",
           5: "five original diagrams are", 6: "six original diagrams are"}.get(originals, f"{originals} original diagrams are")
    own = f" The {num} part of the chapter and share{'s' if originals == 1 else ''} its licence." if originals else ""
    thanks = f"<h3>Acknowledgement</h3>\n<p>Thank you to {outside_reviews.names(code)}, for comments on this chapter. {outside_reviews.link(code, 'https://opensourcenursing.ca/')}</p>\n" if outside_reviews.of(code) else ""
    return f'''<h2 id="about-book">About this book</h2>
<p><em>Clinical Nursing Skills: A Canadian Open Text</em> is an open textbook of the psychomotor skills that practical nursing and registered nursing students need to meet the College of Nurses of Ontario entry-to-practice competencies. Each skill has numbered steps, with a reason and the evidence for each one, and is illustrated with openly licensed figures.</p>
<h3>Author</h3>
<p>Andrew Lee, BEd, BN, MN, RN, CCN(C)</p>
<h3>Licence</h3>
<p>This chapter is licensed under a <a href="{"https://creativecommons.org/licenses/by-nc-sa/4.0/"}">Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)</a> licence. You may share and adapt it for non-commercial purposes, with attribution, as long as you distribute your adaptations under the same licence.</p>
<p>The figures are third-party works and are not covered by the chapter licence. Each carries its own open licence (public domain, CC0, CC BY, CC BY-SA, CC BY-NC or CC BY-NC-SA), stated in its caption and in the Figure Credits on the References page. Reuse each figure under the terms of its own licence.{own}</p>
<h3>Version</h3>
<p>Chapter {ch}, First Edition, January 2027. Recommendations reflect the Canadian sources available at the time of writing. Always check current guidelines, product monographs and your agency's policies before applying this content in practice.</p>
<h3>How this book was made and reviewed</h3>
<p><strong>This chapter:</strong> {reviewed(ch)}</p>
<p>{made()}</p>
{thanks}<h3>Accessibility</h3>
<p>This chapter is designed to meet the Accessibility for Ontarians with Disabilities Act (AODA) and WCAG 2.1 Level AA. It uses semantic headings, landmarks, descriptive alternative text for every figure, keyboard-operable controls, visible focus indicators, and colour contrast that meets AA requirements in both light and dark themes. If you find an accessibility barrier, please report it.</p>
<h3>How to cite this chapter</h3>
<p class="cite">Filled in by optimize_site.py (_tools/chapter_record.py).</p>
<h3>Contact and errata</h3>
<p>Please send corrections and suggestions to <a class="mail" href="mailto:andrew@opensourcenursing.ca">andrew@opensourcenursing.ca</a>. Corrections and changes are listed, with their dates, on the <a href="{ERRATA}">errata page</a>.</p>
'''
