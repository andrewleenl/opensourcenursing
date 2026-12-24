"""Text about the book that the PDF and the website share: preface, how it was made, where it applies, the exams, the competency map.

Change a sentence here, then run make_medsurg_about.py (the web page) and build_medsurg_pdf.py (the PDF).
"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
MAP = json.load(open(os.path.join(HERE, 'competency_map.json'), encoding='utf-8'))
NEEDS = json.load(open(os.path.join(HERE, 'client_needs.json'), encoding='utf-8'))
A = lambda url, t: '<a href="%s">%s</a>' % (url, t)
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

PREFACE = '''<p>This is an open textbook of adult medical-surgical nursing for students in Canadian practical nursing (PN) and registered nursing (RN) programs. It is free to read, print and adapt for non-commercial use.</p>
<p>Both groups of students use the same book because they care for the same clients. Most of each chapter is for everyone. Two kinds of box mark extra depth: <strong>Going Deeper</strong> boxes are required for RN students and optional for PN students, and <strong>Advanced</strong> boxes cover critical care and are optional for PN students. These labels describe how deeply a topic is studied. They do not describe scope of practice, which depends on the nurse's own competence, the client's needs and the setting.</p>
<p>The chapters stand on their own, so a course can assign them in any order. Each one gives the learning outcomes first, then the conditions, a summary, key terms, two unfolding cases and practice questions with a rationale for every answer.</p>'''

MADE = '''<p>Andrew Lee, RN, CCN(C), is the author and is responsible for the content. The author has reviewed all of the clinical content in this book, including the tables, cases, questions and answers. Facts, statistics and guideline recommendations are cited to their sources in each chapter's reference list.</p>
<p>The clinical review is the author's own. No outside clinician has reviewed the book yet. Outside reviewers will be named here, with the chapters that they reviewed and the dates. Always check a dose, threshold or protocol against a current source and your agency's policy before you use it in practice.</p>
<p>The figures were made by other people and are used under open licences. The credit under each figure names its maker, source and licence. The text was written for this book, and <a href="https://opensourcenursing.ca/#ai">artificial intelligence (AI) tools</a> were used in the drafting.</p>'''

LENS = '''<p>The book is written from Ontario, and it uses Ontario's rules and words. Where a chapter names the College of Nurses of Ontario (CNO), a controlled act, an Ontario law or an Ontario program, the same topic is handled by a different regulator, law or program elsewhere in Canada. The clinical content follows national guidelines where they exist.</p>
<ul>
<li><strong>Titles.</strong> In Ontario, a practical nurse is a registered practical nurse (RPN). In every other province and territory, the title is licensed practical nurse (LPN). In British Columbia, Alberta, Saskatchewan, Manitoba and Yukon, "RPN" means registered <em>psychiatric</em> nurse, which is a different profession.</li>
<li><strong>Scope.</strong> Each province and territory sets its own scope of practice, reserved or restricted activities, and rules for delegation. Outside Ontario, read the Scope in Practice boxes for the reasoning, and take the rules from your own regulator.</li>
<li><strong>Laws and programs.</strong> Consent, privacy, substitute decision-making, mental health and drug coverage laws are provincial or territorial. The chapters mostly name the Ontario ones.</li>
</ul>'''

EXAMS_1 = '''<p>This book prepares you for practice. It is not an exam-preparation course, but its questions use formats and topics that you will meet on the entry-to-practice exams.</p>
<ul>
<li><strong>REx-PN</strong> is the practical nursing exam in Ontario and British Columbia. A new test plan takes effect on January 1, 2027.</li>
<li><strong>CPNRE</strong> is the practical nursing exam in the other provinces and territories, except Quebec.</li>
<li><strong>NCLEX-RN</strong> is the registered nursing exam in every province and territory except Quebec, which has its own. The current test plan runs from April 1, 2026 to March 31, 2029.</li>
</ul>
<p>The REx-PN and the NCLEX-RN sort their questions into the same eight client needs. The table sets the share of each exam beside the share of this book's %s questions. The book leans toward physiological topics, because that is what a medical-surgical course covers. Use your other courses, such as mental health, community health and professional practice, for the rest.</p>'''
EXAMS_2 = '''<p>Test plans change. Check the current one before you study: %s and %s.</p>''' % (
    A('https://www.rexpn.com', 'rexpn.com'), A('https://www.nclex.com', 'nclex.com'))
PLAN = [('Management of Care', '18–24%', '15–21%'), ('Safety and Infection Prevention and Control', '10–16%', '10–16%'), ('Health Promotion and Maintenance', '6–12%', '6–12%'), ('Psychosocial Integrity', '8–14%', '6–12%'),
        ('Basic Care and Comfort', '6–12%', '6–12%'), ('Pharmacological and Parenteral Therapies', '14–20%', '13–19%'), ('Reduction of Risk Potential', '8–14%', '9–15%'), ('Physiological Adaptation', '6–12%', '11–17%')]
FORMATS = [('Multiple choice', 'mc', 'One best answer.'), ('Select all that apply', 'sata', 'Every correct option, and no others.'), ('Calculation', 'calc', 'Type a number.'), ('Put in order', 'order', 'Give each step its place.'),
           ('Matrix', 'matrix', 'One answer in every row.'), ('Bow-tie', 'bowtie', 'Two actions, one condition and two things to monitor.')]

MAP_LEAD = '''<p>The tables show which entry-to-practice competencies each learning outcome serves. The numbers come from two CNO documents: the one for %s, revised in 2019, and the one for %s, revised in June 2023. RN competencies are grouped by role, and RPN competencies by category.</p>
<p><strong>What is changing.</strong> The regulators have finished new national competencies for both groups, released in November 2026. In Ontario they take effect in September 2027, and practical nurses will then also have roles in place of categories. These tables will be redone against the new documents: %s and %s. Until then, use the numbers below.</p>''' % (
    A('https://www.cno.org/Assets/CNO/Documents/Become-a-Nurse/41037-entry-to-practice-competencies-2020.pdf', 'registered nurses'), A('https://www.cno.org/Assets/CNO/Documents/Become-a-Nurse/41042_entrypracrpn-2020.pdf', 'practical nurses'),
    A('https://ccrnr.ca/s/CCRNR-FINAL-English-website.pdf', 'registered nurses'), A('https://ccpnr.ca/wp-content/uploads/2026/11/CCPNR-FINAL-English-website17-Nov.pdf', 'practical nurses'))
UNITS_NOTE = '<p>Laboratory values are in SI units with Canadian reference ranges. Micrograms are written <strong>mcg</strong> in doses and <strong>µg</strong> in laboratory results. Insulin and heparin doses are in <strong>units</strong>, spelled out.</p>'
TAGS_NOTE = '<p>The first time a medication is named on a page, its drug class follows in square brackets, for example furosemide [loop diuretic].</p>'


def kind(q):
    return q.get('type') or ('sata' if q.get('multi') else 'mc')


def exams(chs):
    """chs: the chapters' JSON data. The counts are taken from the questions themselves."""
    qs = [q for d in chs for q in d['questions']]
    n = len(qs)
    of = [v for d in chs for v in NEEDS['Ch%02d' % int(d['meta']['chapter'])].values()]
    rows = ''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td><td>%d (%.0f%%)</td></tr>' % (c, r, x, of.count(c), 100 * of.count(c) / len(of)) for c, r, x in PLAN)
    kinds = [kind(q) for q in qs]
    fr = ''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td></tr>' % (a, t, format(kinds.count(k), ',')) for a, k, t in FORMATS)
    return (EXAMS_1 % format(n, ',') +
            '<div class="tbl"><table class="plan"><caption>Client needs on the exams and in this book</caption><thead><tr><th scope="col">Client need</th><th scope="col">REx-PN 2027</th><th scope="col">NCLEX-RN 2026</th><th scope="col">This book</th></tr></thead><tbody>%s</tbody></table></div>' % rows +
            '<div class="tbl"><table class="plan"><caption>Question formats in this book</caption><thead><tr><th scope="col">Format</th><th scope="col">What you do</th><th scope="col">Questions</th></tr></thead><tbody>%s</tbody></table></div>' % fr + EXAMS_2)


def competencies(chs, link, level=3):
    out = [MAP_LEAD]
    for d in chs:
        n = int(d['meta']['chapter'])
        rows = ''.join('<tr><td>%d.%d</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (n, i, x['outcome'], x['rn'], x['rpn']) for i, x in enumerate(MAP[str(n)], 1))
        out.append('<h%d>%s</h%d><div class="tbl"><table class="cmap"><thead><tr><th scope="col">No.</th><th scope="col">Learning outcome</th><th scope="col">RN roles</th><th scope="col">RPN categories</th></tr></thead><tbody>%s</tbody></table></div>'
                   % (level, link(d, 'Chapter %d: %s' % (n, esc(d['meta']['title']))), level, rows))
    return ''.join(out)
