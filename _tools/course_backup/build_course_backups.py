"""Build the student backups of the Canvas courses (/pnur2024/, /pnur2025/, /pnur2027/), for when Canvas is down.

    python _tools/course_backup/build_course_backups.py "C:/Users/andre/Downloads" [folder of PDFs] [2024 2025 2027]

Run it from the site folder. It reads the offline Canvas exports ("PNUR 2024.zip" and so on) and writes student pages only.
The PDFs are Word documents saved as PDF under the same name (see DOCS); leave the folder out to keep the PDFs already on the site.

This repository is PUBLIC, so tests, quizzes, answer keys and the Instructor Guide must never be copied into it, not even
unlinked. Only student pages and the files in DOCS are ever opened, and the build stops if instructor text gets through.
"""
import glob, html, os, re, shutil, sys, zipfile
from datetime import date
from urllib.parse import unquote
from bs4 import BeautifulSoup

SAVED = "December 22, 2026"
START = "Modules/00 Start Here/"
LAB1 = "Modules/01 Lab 1- Introduction and Preparation/"
LAB2 = "Modules/02 Lab 2- Medication Orders, Records and Calculatio/"
MANUAL = "Practical_Nursing_Program_Manual_2026-2027.pdf"
CHECKLISTS = "PNUR_2024_Skills_Checklists.pdf"
DOCS = {   # course: {file name on the site: file in the export}. A .docx is also offered as a PDF.
    "2024": {"PNUR_2024_Course_Outline.docx": START + "04 PNUR 2024 Course Outline.docx",
             MANUAL: START + "05 Practical Nursing Program Manual.pdf",
             CHECKLISTS: START + "06 Skills Checklists and Weekly Sign-off (PDF)- print and.pdf",
             "Lab_Absence_Form.docx": START + "07 Lab Absence Form.docx",
             "PN_Data_Collection_Tool.docx": LAB1 + "02 PN Data Collection Tool.docx",
             "Ryen_Wang_Admitting_History.docx": LAB1 + "03 Ryen Wang Admitting History.docx",
             "Medication_Research_Tool.docx": LAB2 + "02 Medication Research Tool.docx",
             "Practice_Medication_Calculation_Test.docx": LAB2 + "03 Practice Medication Calculation Test.docx",
             "Practice_Medication_Calculation_Test_Answers.docx": LAB2 + "04 Practice Medication Calculation Test - Answers.docx"},
    "2025": {"PNUR_2025_Course_Outline.docx": START + "03 PNUR 2025 Outline.docx",
             MANUAL: START + "04 Practical Nursing Program Manual.pdf"},
    "2027": {"PNUR_2027_Course_Outline.docx": START + "04 PNUR 2027 Outline.docx",
             MANUAL: START + "05 Practical Nursing Program Manual.pdf"},
}
MODULE_PAGE = re.compile(r"Modules/(0[1-9]|1[0-5]) [^/]+/01 [^/]*Overview-[^/]*\.html$")
BLOCKED = re.compile(r"instructor[ _]only|answer[ _]key|keep unpublished|unpublished in canvas|template change log|course copy checklist"
                     r"|run sheet|station cards?\b|assessor guide|Tests%20and%20Quizzes|Tests and Quizzes|enroll/|START%20HERE|Modules/|\.\./\.\./|Assignments\.html", re.I)
BOOK = "../Medical-Surgical_Nursing/"
BOOK_PDF = BOOK + "Medical-Surgical_Nursing_A_Canadian_Open_Text.pdf"
e = html.escape
z = None   # the export being read

def soup(name):
    assert "INSTRUCTOR" not in name.upper().replace("INSTRUCTOR INFORMATION", ""), name
    return BeautifulSoup(z.read(name).decode("utf-8"), "html.parser").body
def day(s): return date(*map(int, s.split("-")))
def nice(d): return f"{d:%B} {d.day}"
def inner(node): return re.sub(r"(\s|&nbsp;|\xa0)+", " ", node.decode_contents()).strip()
def find(pattern):
    hits = [n for n in z.namelist() if re.search(pattern, n) and "Instructor Guide" not in n]
    assert len(hits) == 1, (pattern, hits)
    return hits[0]

def module_id(text):
    """'Module 7: ...' -> module-7; the bridging modules and the tests have their own places on the page."""
    m = re.match(r"\s*Module (\d+)", text)
    if m: return "module-" + m[1]
    if "Kidney" in text: return "module-kidney"
    if "Reproductive" in text: return "module-reproductive"
    if re.match(r"\s*(Test|Final)", text): return "tests"

def chapter_href(n):
    return BOOK + os.path.basename(glob.glob(f"Medical-Surgical_Nursing/Ch{n:02d}_*.html")[0])
def slides_href(n):
    return BOOK + os.path.basename(glob.glob(f"Medical-Surgical_Nursing/Ch{n:02d}_*Lecture_Presentation.pptx")[0])

def site_link(h):
    """Links that mean the same in every course."""
    ch = re.search(r"opensourcenursing\.ca/Ch(\d\d)_", h)
    if ch: return chapter_href(int(ch[1]))
    if h.startswith(("mailto:", "#")): return h
    if "games/patho-pursuit" in h: return "../games/rosies-rounds/"
    if "opensourcenursing.ca" in h:
        for key, to in (("#medsurg", "../Medical-Surgical_Nursing/"), ("Survival_Math", "../Survival_Math/"), ("/loyalist", "../loyalist.html"), ("critical-cues", "../games/critical-cues/")):
            if key in h: return to
        assert h.rstrip("/").endswith("opensourcenursing.ca"), h
        return "../"
    if "/enroll/" in h: return None                      # a Canvas sign-up code: not for a public page
    if h.startswith("http"): return h
    return False                                         # a link inside the course

def theory_link(h, text):
    if "Instructor Information" in h: return "#instructor"
    if "Read First" in h: return "#read-first"
    if "Course Schedule" in h: return "#schedule"
    if "START HERE" in h or "Overview" in h:
        text2 = re.sub(r"^(Bridging )?Module (\d+ )?Overview: ", lambda m: f"{m[1] or ''}Module {m[2] or ''}".strip() + ": ", text)
        mid = module_id(text2)
        return "#" + mid if mid else {"Start Here": "#documents", "Modules": "#modules"}.get(text)

QUIZ = "index.html#due"
def lab_link(h, text):
    for key, to in (("Course Overview", "overview.html"), ("Lab Schedule", "index.html#schedule"), ("Remediation", "remediation.html"),
                    ("Course Outline", "PNUR_2024_Course_Outline.pdf"), ("Skills Checklists", CHECKLISTS), ("Lab Absence", "Lab_Absence_Form.pdf"),
                    ("Medication Administration Competency", "medication-competency.html"), ("Sterile Technique Competency", "sterile-competency.html"),
                    ("Simulation 1-", "simulation-1.html"), ("Simulation 2-", "simulation-2.html"),
                    ("#a325801", "index.html#midterm"), ("#a325787", "index.html#final"), ("Assignments.html", QUIZ)):
        if key in h: return to
    m = re.search(r"/01 Lab (\d+) Guide", h)
    if m: return f"lab-{m[1]}.html"
    if "START HERE" in h and "Competency Test" in text: return ("medication" if "Medication" in text else "sterile") + "-competency.html"

def clean(node, course_link):
    """Drop Canvas leftovers and point every link at its place on this site."""
    for img in node.find_all("img"): img.decompose()
    for a in node.find_all("a"):
        h, text = unquote(a.get("href", "")), a.get_text(" ", strip=True)
        new = site_link(h)
        if new is False:
            new = course_link(h, text)
            if new is None: print("   link removed:", text, "|", h[:90])
        if new is None: a.unwrap(); continue
        a.attrs = {"href": new}
        if new.startswith("http"): a["rel"] = "noopener"
    for t in node.find_all(True):
        for k in list(t.attrs):
            if k not in ("href", "rel", "id", "scope", "colspan", "rowspan", "role"): del t[k]
    for t in node.find_all("strong"):
        if t.get_text().startswith("\u2605"): t["class"] = "crit"
    for t in node.find_all("td"):
        if re.fullmatch(r"\d+ min", t.get_text(strip=True)): t.string = t.get_text(strip=True).replace(" ", "\xa0")
    for t in node.find_all(["u", "strong", "p"]):
        if not t.get_text(strip=True).strip("\xa0"): t.decompose()
        elif t.name == "u": t.unwrap()
    return node

def tables(node):
    """Give every table the site's look, and a scroll bar of its own when it is too wide for a phone."""
    for t in node.find_all("table"):
        cols = max(len(r.find_all(["td", "th"])) for r in t.find_all("tr"))
        t["class"] = "booktabs" + (" wide-t" if cols > 3 else "")
        head = t.find_previous(["h1", "h2", "h3"])
        if t.caption and head and t.caption.get_text(strip=True) == head.get_text(strip=True): t.caption["class"] = "visually-hidden"
        t.wrap(BeautifulSoup('<div class="table-wrap"></div>', "html.parser").div)
    return node

# ---- page frame: styles, header and footer come from the games page, so these pages look like the rest of the site
src = open("games/index.html", encoding="utf-8").read()
styles = "".join(s for s in re.findall(r"<style.*?</style>", src, re.S) if "osn-games-page" not in s[:40] and "games-alt" not in s[:40])
header = re.search(r'<header class="site-header">.*?</header>', src, re.S)[0]
footer = re.search(r'<footer class="site-footer">.*</script>', src, re.S)[0].replace('href="./">Games', 'href="../games/">Games')
early = re.search(r'<script id="osn-theme-early">.*?</script>', src, re.S)[0]
CSS = """<style id="course-backup">
.page a:not([class]){color:var(--primary)}.sched td{width:42%}.sched.four td{width:auto}
.jump{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:0 0 8px;padding:0!important}.jump li{margin:0}
.page h2,.page h3,.mod{scroll-margin-top:110px}
.mod{border-bottom:1px solid var(--line);padding:4px 0 20px}.mod h3{font-size:20px}
.reads{list-style:none;margin:10px 0 14px;padding:0!important}
.reads li{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:8px 0;margin:0;border-top:1px solid var(--line)}
.reads .btn{flex:none}
.page details{margin:0 0 10px}.page h4{font-size:16.5px;margin:16px 0 4px;color:var(--primary)}
.page td,.page th{vertical-align:top!important}.page table.booktabs{font-size:15px}.page tbody th{white-space:nowrap}
.page .table-wrap{margin:14px 0}
@media (max-width:640px){
 .sched caption{display:block}
 .sched thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
 .sched table,.sched tbody,.sched tr,.sched th,.sched td{display:block;width:auto}
 .sched tbody th{border-bottom:0;padding-bottom:0}.sched td{border-bottom:0}.sched tr{border-bottom:1px solid var(--line);padding-bottom:8px}
 .sched td[data-l]::before{content:attr(data-l);display:block;font-size:13px;font-weight:700;color:var(--muted)}
 .page tbody th{white-space:normal}.page h2,.page h3,.mod{scroll-margin-top:80px}
}
.crit{color:var(--accent-ink)}td:has(+ td .crit){background:var(--accent-soft);font-weight:700}
.wide-t{min-width:640px}.page table .visually-hidden{position:absolute}
@media print{.site-header,.site-footer,.jump,.back{display:none}}
</style>"""

def page(title, desc, body):
    return f"""<!DOCTYPE html>
<html lang="en-CA" data-style="clinical">
<head>
<meta charset="utf-8">
{early}
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#1E3A5F">
<link rel="icon" type="image/svg+xml" href="../icon.svg?v=3">
<link rel="apple-touch-icon" href="../icon-192.png?v=3">
<title>{title}</title>
<meta name="description" content="{desc}">
<!-- Made by _tools/course_backup/build_course_backups.py from the offline Canvas export: change the script, not this page. -->
{styles}
{CSS}
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
{header}
<main class="page" id="main" tabindex="-1">
{body}
</main>
{footer}
</body>
</html>
"""

def jump(*links):
    return '<ul class="jump">' + "".join(f'<li><a class="btn outline sm" href="{h}">{t}</a></li>' for h, t in links) + "</ul>"
def back(course): return f'<p class="back"><a class="btn outline sm" href="index.html">&larr; PNUR {course}</a></p>'
def doc_row(name, label):
    return f'<li><span class="r-name"><a href="{name}.pdf">{label}</a></span><a class="btn outline sm" href="{name}.docx" aria-label="{label}, Word version">Word</a></li>'
COLLEGE = '<p class="meta">The course outline and program manual are Loyalist College documents. The Creative Commons licence at the bottom of this page does not cover them.</p>'

def announcements(course_link, first, count, fixes=()):
    """[(date, title, html)], oldest first; titles that start with the words in `first` lead on their day."""
    posts, b = [], soup("Announcements.html")
    for h in b.find_all("h2"):
        when, body = None, ""
        for s in h.find_next_siblings():
            if s.name == "h2": break
            if s.get("class") == ["m"]: when = day(re.search(r"\d{4}-\d\d-\d\d", s.get_text())[0]); continue
            s = clean(s, course_link)
            if s.name == "h3": s.name = "h4"
            body += str(s)
        posts.append((when, h.get_text(), body.replace("(link in Start Here)", '(<a href="../games/rosies-rounds/">open the game</a>)')))
    for a, b in fixes:
        assert sum(a in p[2] for p in posts) == 1, a
        posts = [(d, t, x.replace(a, b)) for d, t, x in posts]
    assert len(posts) == count
    posts.sort(key=lambda p: (p[0], next((i for i, w in enumerate(first) if p[1].startswith(w)), len(first))))
    return posts, "".join(f'<details><summary>{e(t)}</summary><p class="meta">For {nice(d)}</p>{x}</details>' for d, t, x in posts)

def supports_page(course, course_link, name):
    s = clean(soup(name), course_link); s.h1.decompose()
    return page(f"Student Supports &middot; PNUR {course}", f"Loyalist College student services, saved from the PNUR {course} course.", f"""{back(course)}
<h1>Student Supports</h1>
<p class="card">This page was saved from Canvas on {SAVED}. During an outage, some of the college links below may not open.</p>
{s.decode_contents()}""")

# ------------------------------------------------------------------------------------------ PNUR 2025 and PNUR 2027
THEORY = {
    "2025": dict(title="Pathophysiology &amp; Nursing", exam="Exam April 21", first_day=date(2027, 1, 11), modules=14, lectures="the recorded lectures for Weeks 1 and 6",
        recorded='<strong>Recorded lectures:</strong> There is no class on Monday, January 11 (Orientation Day) or Monday, February 15 (Family Day). The lectures for those sessions (Week 1, Session 1: course orientation and Module 1, Ch 1; Week 6, Session 1: Module 7, Ch 23) are recorded and posted on Canvas in Module 1 and Module 7. Watch each one before the next class. If Canvas is down, use the reading and slides for Chapter 1 in <a href="#module-1">Module 1</a> and Chapter 23 in <a href="#module-7">Module 7</a>.',
        cover={"Test 1": "Modules 1 to 4", "Test 2": "Modules 5 to 7", "Test 3": "Modules 8 and 9", "Test 4": "Modules 10 to 12", "Final Exam": "Everything, with a larger focus on Modules 13 and 14"},
        # Canvas leaves out Chapter 29 here, but the schedule and Module 14 both cover it that week
        fixes=[("Read Chapters 34 and 28 in", "Read Chapters 34, 28 and 29 in")],
        also='<li>Taking PNUR 2024 as well? <a href="../pnur2024/index.html">Open the PNUR 2024 backup</a></li>'),
    "2027": dict(title="Pathophysiology &amp; Advanced Nursing", exam="Exam April 21", first_day=date(2027, 1, 11), modules=15, lectures="the recorded lectures for Weeks 1 and 6",
        recorded='<strong>Recorded lectures:</strong> There is no class on Monday, January 11 (Orientation Day) or Monday, February 15 (Family Day). The lectures for those sessions (Week 1, Session 1: course orientation and Module 1, Ch 4; Week 6, Session 1: Module 6, Ch 9) are recorded and posted on Canvas in Module 1 and Module 6. Watch each one before the next class. If Canvas is down, use the reading and slides for Chapter 4 in <a href="#module-1">Module 1</a> and Chapter 9 in <a href="#module-6">Module 6</a>.',
        cover={"Test 1": "Modules 1 to 3 and the kidney bridging module", "Test 2": "Modules 4 to 6", "Test 3": "Modules 7 and 8", "Test 4": "Modules 9 to 11",
               "Final Exam": "Everything, with a larger focus on Modules 12 and 13 and the Chapter 29 bridging module"}, fixes=[], also=""),
}

def theory(course):
    c, link = THEORY[course], theory_link
    # modules
    modules = []
    for name in sorted(n for n in z.namelist() if MODULE_PAGE.match(n)):
        b = soup(name)
        title = re.sub(r" Overview", "", b.h1.get_text())
        chapters = [(int(re.search(r"/Ch(\d\d)_", a["href"])[1]), a.find_parent("li")) for a in b.find_all("a", href=re.compile(r"/Ch\d\d_"))]
        parts, cur = {"": []}, ""
        for x in b.find_all(recursive=False):
            if x.name == "h1": continue
            if x.name == "h2": cur = x.get_text(); parts[cur] = []; continue
            parts[cur].append(x)
        assert set(parts) == {"", "Reading", "Learning objectives", "Study checklist"}, (name, set(parts))
        note = "".join(f"<p>{inner(clean(p, link))}</p>" for p in parts[""])
        rows = ""
        for n, li in chapters:
            t = re.sub(r"\s*\(online\)", "", re.sub(r"\s+", " ", li.get_text())).strip()
            head, _, extra = t.partition(": the sections")
            rows += (f'<li><span class="r-name"><a href="{chapter_href(n)}">{e(head)}</a>' + (f"<br>Read the sections{e(extra)}." if extra else "") +
                     f'</span><a class="btn outline sm" href="{slides_href(n)}" aria-label="Slides for Chapter {n} (PowerPoint)">Slides</a></li>')
        obj = "".join(str(clean(x, link)) for x in parts["Learning objectives"] if not x.get_text().startswith("By the end"))
        obj = re.sub(r"<h[34]>(.*?)</h[34]>", r"<h4>\1</h4>", obj)
        modules.append(f'<section class="mod" id="{module_id(title)}"><h3>{e(title)}</h3>{note}<ul class="reads">{rows}</ul>'
                       f'<details><summary>Learning objectives<span class="visually-hidden">: {e(title)}</span></summary><p>By the end of this module, you will be able to:</p>{obj}</details></section>')
    assert len(modules) == c["modules"], len(modules)

    posts, news = announcements(link, ("Welcome", "Test Plan"), 15, c["fixes"])
    week_date = {int(m[1]): d for d, t, _ in posts if (m := re.match(r"Week (\d+):", t))}
    if c["first_day"]: week_date[1] = c["first_day"]

    # tests
    text, tests = soup("Assignments.html").get_text("\n"), ""
    found = re.findall(r"(Test \d|Final Exam)- Requires.*?\n\s*Points: (\d+) \| Due:.*?Opens: (\S+), (\d+:\d+):00 (.)\.m\. \| Closes: \S+, (\d+:\d+):00 (.)\.m\.", text, re.S)
    assert len(found) == 5, len(found)
    for n, _, d, o, _, cl, ca in found:
        d = day(d)
        tests += (f'<tr><th scope="row">{n}</th><td>{d:%A}, {nice(d)}<br><span class="meta">Canvas window {o} to {cl} {ca}.m.</span></td>'
                  f'<td>{c["cover"][n]}</td><td>20%</td></tr>')

    # schedule
    rows = ""
    for tr in soup(find(r"Course Schedule\.html$")).table.tbody.find_all("tr"):
        cells = tr.find_all(["th", "td"]); n = int(cells[0].get_text())
        d = week_date.get(n); when = f'<br><span class="meta">From {nice(d)}</span>' if d else f'<br><span class="meta">{c["exam"]}</span>'
        tds = [inner(clean(x, link)) for x in cells[1:]]
        if len(tds) == 1 or not tds[1]: tds = [f'<td colspan="2">{tds[0]}</td>']
        else: tds = [f'<td data-l="Session {i}">{t}</td>' for i, t in enumerate(tds, 1)]
        rows += f'<tr><th scope="row">Week {n}{when}</th>{"".join(tds)}</tr>'
    bridging = ""
    if course == "2027":
        bridging = '<h2 id="read-first">Read first: bridging from PNUR 2025</h2>\n' + "".join(str(clean(x, link)).replace("<h2", "<h3").replace("</h2", "</h3")
                    for x in soup(find(r"Read First")).find_all(recursive=False) if x.name != "h1") + "\n"

    # instructor (family details in the Canvas page are left off this public one)
    who = ""
    for x in soup(find(r"Instructor Information\.html$")).find_all(recursive=False):
        if x.name == "h1" or "married" in x.get_text(): continue
        x = clean(x, link); x.name = "h3" if x.name == "h2" else x.name; who += str(x)

    outline = f"PNUR_{course}_Course_Outline"
    index = f"""<p class="kicker">Practical Nursing &middot; Winter 2027</p>
<h1>PNUR {course}: {c["title"]}</h1>
<p class="lead">This is the backup copy of the course, for when Canvas is not available. The readings, slides, schedule and course documents are all here, with no login. It was saved from Canvas on {SAVED}.</p>
{jump(("#schedule", "Schedule"), ("#tests", "Tests"), ("#modules", "Modules"), ("#announcements", "Announcements"), ("#documents", "Documents"), ("#instructor", "Instructor"), ("student-supports.html", "Student supports"))}
<div class="card" id="canvas-down">
<p><strong>If Canvas is working, use Canvas.</strong> Dates may have changed there since this copy was saved.</p>
<p><strong>If Canvas is down:</strong></p>
<ul>
<li>Keep going with the schedule below. Read the chapter and slides for each class as usual.</li>
<li>Tests, grades and {c["lectures"]} are only on Canvas. If it is down on a test day, your instructor will tell you what happens next.</li>
<li>Email <a href="mailto:alee@loyalistcollege.com">alee@loyalistcollege.com</a>. If Loyalist email is down too, use <a href="mailto:andrew@opensourcenursing.ca">andrew@opensourcenursing.ca</a>.</li>
<li>To study without internet, download the <a href="{BOOK_PDF}">whole textbook (PDF)</a>.</li>
</ul>
</div>
{bridging}<h2 id="schedule">Course schedule</h2>
<p>We meet for two 2-hour sessions each week over 13 teaching weeks. Week 14 is final exam week, with no classes. Read the chapter listed for each session before class.</p>
<p>{c["recorded"]}</p>
<div class="table-wrap sched"><table class="booktabs"><caption>PNUR {course} course schedule</caption><thead><tr><th scope="col">Week</th><th scope="col">Session 1</th><th scope="col">Session 2</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2 id="tests">Tests and final exam</h2>
<p>Each test is one hour long, held in the second class of the week, and is the only activity in that class. All tests and the final exam are written on Canvas in a computer lab with LockDown Browser.</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="Test dates and what each test covers"><table class="booktabs"><caption>Test dates and what each test covers</caption><thead><tr><th scope="col">Test</th><th scope="col">Date</th><th scope="col">Covers</th><th scope="col">Worth</th></tr></thead><tbody>{tests}</tbody></table></div>
<p>The chapters for each test are listed in the <a href="#announcements">Test Plan announcement</a>.</p>
<h2 id="modules">Modules</h2>
<p>Every reading is a chapter of <em>Medical-Surgical Nursing: A Canadian Open Text</em> (Lee, 2026). For each module:</p>
<ul>
<li><strong>Before class:</strong> read the chapter, then skim the slides and note anything you want explained.</li>
<li><strong>After class:</strong> check that you can explain each learning objective in your own words. Bring questions to the next class or email your instructor.</li>
<li><strong>Practise:</strong> study the chapter's key terms in <a href="../games/rosies-rounds/">Rosie's Rounds</a> (free flash cards), and your clinical judgment in <a href="../games/critical-cues/">Critical Cues</a>.</li>
</ul>
{"".join(modules)}
<h2 id="announcements">Announcements</h2>
<p>These are the announcements planned for the whole term, in order. Open the one for the current week.</p>
{news}
<h2 id="documents">Course documents</h2>
<ul>
<li><a href="{outline}.pdf">Course outline (PDF)</a> or <a href="{outline}.docx">Word version</a></li>
<li><a href="{MANUAL}">Practical Nursing Program Manual 2026-2027 (PDF)</a></li>
<li><a href="student-supports.html">Student supports at Loyalist</a></li>
<li>Course text: <a href="../Medical-Surgical_Nursing/">all chapters online</a> or <a href="{BOOK_PDF}">the whole book (PDF)</a></li>
{c["also"]}</ul>
{COLLEGE}
<h2 id="instructor">Instructor</h2>
{who}"""
    return {"index.html": page(f"PNUR {course} course backup &middot; OpenSourceNursing.ca", f"Student backup copy of PNUR {course}, for when Canvas is not available.", index),
            "student-supports.html": supports_page(course, link, find(r"Student Supports\.html$"))}

# ------------------------------------------------------------------------------------------ PNUR 2024 (skills lab)
def lab(course):
    link, pages = lab_link, {}
    def sub(name, pattern, note=""):
        """One Canvas page becomes one page here."""
        b = clean(soup(find(pattern)), link); title = b.h1.get_text(strip=True); b.h1.decompose()
        for p in b.find_all("p"):
            if p.get_text().startswith("Go to lab:"): p.decompose()
        pages[name] = page(f"{e(title)} &middot; PNUR 2024", f"{e(title)}, from the student backup of PNUR 2024.", f"{back(course)}\n<h1>{e(title)}</h1>\n{note}{tables(b).decode_contents().replace("simlabteam@", "simlabteam@<wbr/>")}")
        return title
    sub("overview.html", r"01 Course Overview\.html$"); sub("remediation.html", r"03 Remediation and Retesting\.html$")
    guides = {n: sub(f"lab-{n}.html", rf"/01 Lab {n} Guide-") for n in (1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 13)}
    booking = '<p class="card">You book your test time in Canvas. If Canvas is down, email your instructor to book.</p>\n'
    med = sub("medication-competency.html", r"/02 Medication Administration Competency-", booking)
    ster = sub("sterile-competency.html", r"/02 Sterile Technique Competency-", booking)
    sims = [sub(f"simulation-{i}.html", rf"/0{i + 1} Lab 13 Simulation {i}-") for i in (1, 2)]

    # labs and what goes with each one
    def row(h, t): return f'<li><span class="r-name"><a href="{h}">{e(t)}</a></span></li>'
    extra = {1: doc_row("PN_Data_Collection_Tool", "PN Data Collection Tool") + doc_row("Ryen_Wang_Admitting_History", "Ryen Wang Admitting History"),
             2: doc_row("Medication_Research_Tool", "Medication Research Tool") + doc_row("Practice_Medication_Calculation_Test", "Practice Medication Calculation Test")
                + doc_row("Practice_Medication_Calculation_Test_Answers", "Practice Medication Calculation Test: Answers") + row("../Survival_Math/", "Survival Math: free medication math textbook"),
             5: '<li><span class="r-name"><a href="https://myhealth.alberta.ca/Health/Pages/conditions.aspx?hwid=hw39025" rel="noopener">Mixing and Drawing Up Insulin (MyHealth Alberta)</a></span></li>',
             6: row("medication-competency.html", med), 9: row("sterile-competency.html", ster), 13: row("simulation-1.html", sims[0]) + row("simulation-2.html", sims[1])}
    labs = ""
    for n in range(1, 14):
        if n == 7: t, first = "Medication Administration Competency Test", row("medication-competency.html", med)
        elif n == 11: t, first = "Sterile Technique Competency Test", row("sterile-competency.html", ster)
        else: t, first = guides[n].split(": ", 1)[1], row(f"lab-{n}.html", f"Lab {n} Guide")
        labs += f'<section class="mod" id="lab-{n}"><h3>Lab {n}: {e(t)}</h3><ul class="reads">{first}{extra.get(n, "")}</ul></section>'

    # schedule
    b = clean(soup(find(r"02 Lab Schedule\.html$")), link)
    intro = "".join(str(p) for p in b.find_all("p", recursive=False))
    heads = [h.get_text(strip=True) for h in b.table.thead.find_all("th")]; rows = ""
    assert heads == ["Lab", "Date", "Topic", "Hands-on focus", "Due / assessed"], heads
    for tr in b.table.tbody.find_all("tr"):
        x = [inner(k) for k in tr.find_all(["th", "td"])]
        first = f"Lab {x[0]}" if x[0].isdigit() else x[0]
        rows += (f'<tr><th scope="row">{first}<br><span class="meta">{x[1]}</span></th><td>{x[2]}</td><td data-l="Hands-on focus">{x[3]}</td>'
                 + (f'<td data-l="Due / assessed">{x[4]}</td>' if x[4] else "<td></td>") + "</tr>")

    # due dates and the two lab evaluations
    due, evals = (), {}
    b = clean(soup("Assignments.html"), link)
    for h in b.find_all("h2"):
        name = h.get_text(strip=True).replace("- Requires Respondus LockDown Browser", ""); sib = []
        for s in h.find_next_siblings():
            if s.name == "h2": break
            sib.append(s)
        m = re.search(r"Due: (\S+), 11:59:00 p\.m\. \| Opens: ([\d-]+|not)", sib[0].get_text())
        if m:
            d = day(m[1]); opens = f'<br><span class="meta">Opens {nice(day(m[2]))}</span>' if m[2].startswith("2027") else ""
            what = f"{e(name)}" + ("" if "Quiz" in name or "Calculation" in name else '<br><span class="meta">In lab</span>' if "Competency" in name else "")
            due += (d, f'<tr><th scope="row">{what}</th><td>{d:%A}, {nice(d)}{opens}</td></tr>'),
        if "Evaluation" in name: evals[name] = "".join(str(s) for s in sib[1:])
    due = "".join(r for _, r in sorted(due, key=lambda r: r[0]))
    assert len(evals) == 2 and due.count("<tr>") == 15, (len(evals), due.count("<tr>"))
    ev = ""
    for (name, text), i in zip(evals.items(), ("midterm", "final")):
        t = tables(BeautifulSoup(f"<div><h3>{e(name)}</h3>{text}</div>", "html.parser").div); t.h3.decompose()
        ev += f'<h3 id="{i}">{e(name)}</h3><details><summary>What is assessed, and your self-assessment<span class="visually-hidden">: {e(name)}</span></summary>{t.decode_contents()}</details>'

    _, news = announcements(link, ("Welcome",), 14)
    outline = "PNUR_2024_Course_Outline"
    pages["index.html"] = page("PNUR 2024 course backup &middot; OpenSourceNursing.ca", "Student backup copy of PNUR 2024, for when Canvas is not available.", f"""<p class="kicker">Practical Nursing &middot; Winter 2027</p>
<h1>PNUR 2024: Nursing Skills Lab</h1>
<p class="lead">This is the backup copy of the course, for when Canvas is not available. The lab guides, checklists, schedule and course documents are all here, with no login. It was saved from Canvas on {SAVED}.</p>
{jump(("overview.html", "Course overview"), ("#schedule", "Schedule"), ("#labs", "Labs"), ("#due", "Due dates"), ("#evaluations", "Evaluations"), ("#announcements", "Announcements"), ("#documents", "Documents"), ("student-supports.html", "Student supports"))}
<div class="card" id="canvas-down">
<p><strong>If Canvas is working, use Canvas.</strong> Dates may have changed there since this copy was saved.</p>
<p><strong>If Canvas is down:</strong></p>
<ul>
<li>Keep going with the lab schedule below. Prepare for each lab from its guide, and bring your <a href="{CHECKLISTS}">printed skills checklists</a>.</li>
<li>The <a href="../loyalist.html">EHR simulator</a> is on this website, not on Canvas, so it still works. If you cannot find the patient named in a lab guide, email your instructor.</li>
<li>Quizzes, calculation tests and grades are only on Canvas. To keep practising, use the <a href="#lab-2">practice calculation test</a>, <a href="../Survival_Math/">Survival Math</a> and the <a href="remediation.html">list of topics for each pre-lab quiz</a>. Your instructor will tell you what happens with anything that is due.</li>
<li>Email your instructor: Andrew Lee, <a href="mailto:alee@loyalistcollege.com">alee@loyalistcollege.com</a> (sections 4626 and 4628), or Rachel O'Sullivan, <a href="mailto:ROSullivan@loyalistcollege.com">ROSullivan@loyalistcollege.com</a> (sections 4627 and 4629). If Loyalist email is down too, use <a href="mailto:andrew@opensourcenursing.ca">andrew@opensourcenursing.ca</a>.</li>
</ul>
</div>
<h2 id="schedule">Lab schedule</h2>
{intro}
<div class="table-wrap sched four"><table class="booktabs"><caption>PNUR 2024 lab schedule</caption><thead><tr><th scope="col">Lab</th><th scope="col">Topic</th><th scope="col">Hands-on focus</th><th scope="col">Due / assessed</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2 id="labs">Labs</h2>
<p>Read the <a href="overview.html">course overview</a> first: it explains how each lab works, how you are evaluated and what to bring. Every guide lists what to do before, during and after the lab, with the readings.</p>
{labs}
<h2 id="due">Due dates</h2>
<p>Everything is due by 11:59 p.m. Pre-lab quizzes are practice and do not count toward your grade. The Medication Calculation Practice quiz is on Canvas too, with no due date. Pass marks are in the <a href="overview.html">course overview</a>. If you miss one, see <a href="remediation.html">Remediation and Retesting</a>.</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="What is due, in date order"><table class="booktabs"><caption>What is due, in date order</caption><thead><tr><th scope="col">What</th><th scope="col">Due</th></tr></thead><tbody>{due}</tbody></table></div>
<h2 id="evaluations">Lab evaluations</h2>
{ev}
<h2 id="announcements">Announcements</h2>
<p>These are the announcements planned for the whole term, in order. Open the one for the current week.</p>
{news}
<h2 id="documents">Course documents</h2>
<ul class="reads">
{doc_row(outline, "PNUR 2024 Course Outline")}
{row(CHECKLISTS, "Skills Checklists and Weekly Sign-off: print and bring to every lab")}
{doc_row("Lab_Absence_Form", "Lab Absence Form")}
{row(MANUAL, "Practical Nursing Program Manual 2026-2027")}
{row("remediation.html", "Remediation and Retesting")}
{row("student-supports.html", "Student supports at Loyalist")}
</ul>
<p>To practise, use <a href="../Survival_Math/">Survival Math</a> for medication math and <a href="../games/critical-cues/">Critical Cues</a> for clinical judgment. Taking PNUR 2025 as well? <a href="../pnur2025/index.html">Open the PNUR 2025 backup</a>.</p>
{COLLEGE}""")
    pages["index.html"] = pages["index.html"].replace('href="index.html#', 'href="#')
    pages["student-supports.html"] = supports_page(course, link, find(r"Student Supports\.html$"))
    return pages

# ------------------------------------------------------------------------------------------ build
downloads, rest = sys.argv[1], sys.argv[2:]
pdfs = rest.pop(0) if rest and os.path.isdir(rest[0]) and rest[0] not in DOCS else None
for course in rest or DOCS:
    z, out = zipfile.ZipFile(f"{downloads}/PNUR {course}.zip"), f"pnur{course}"
    pages = lab(course) if course == "2024" else theory(course)
    for name, text in pages.items():
        main = text[text.index("<main"):text.index("</main>")]
        bad = BLOCKED.search(main)
        if bad: sys.exit(f"STOPPED: {course} {name} contains '{bad[0]}': ...{main[max(0, bad.start()-80):bad.end()+80]}...")
    os.makedirs(out, exist_ok=True)
    for name, text in pages.items(): open(f"{out}/{name}", "w", encoding="utf-8", newline="\n").write(text)
    want = set(pages)
    for name, member in DOCS[course].items():
        open(f"{out}/{name}", "wb").write(z.read(member)); want.add(name)
        if name.endswith(".docx"):
            pdf = name[:-5] + ".pdf"; want.add(pdf)
            if pdfs: shutil.copyfile(f"{pdfs}/{pdf}", f"{out}/{pdf}")
    have = set(os.listdir(out))
    print("Built", out, len(pages), "pages;", "missing:", sorted(want - have), "not from this build:", sorted(have - want))
