"""The page for instructors (online only): a weekly plan, where every question is, what a wrong answer means, and the licence.

Every number in the table of wrong answers is worked out here, so it always matches the worked example it comes from.
The question counts are read from the chapters after they are built.
"""
from lib import *

TEACH_FILE = "Survival_Math_For_Instructors.html"


def sec(n, s, text=None):
    """A link straight to a section, such as 5.4."""
    f = APPS[n][0] if n in APPS else FILES[n]
    return f'<a class="xref" href="{f}#s{n}-{s}">{text or f"{n}.{s}"}</a>'


def at(n, pid, text):
    return f'<a class="xref" href="{FILES[n]}#{pid}">{text}</a>'


# week, chapters, in class, after class
def weeks():
    r = lambda n, part: at(n, "practice-review", f"Part {part} Mixed Review")
    return [
        ["1", f"{ch_link(1, 1)} and {ch_link(2, 2)}", "Everyone uses their own calculator. Type 1000 ÷ 8 × 60 together. Does every screen say the same?", "Practice Set 1 in both chapters"],
        ["2", f"{ch_link(3, 3)} and {ch_link(4, 4)}", "Pass real, empty packages around. Students point to the strength. Then plug one order for each package.", f"Set 1 in both, and Set 2 in {ch_link(4)}. {r(3, 1)}"],
        ["3", ch_link(5, 5), f"Estimate first ({sec(5, 4)}). Show an order and a label. Students hold a hand up for “more than Q” or down for “less than Q”. Then role-play teaching a parent to measure ({sec(5, 5)}).", "Sets 1 and 2, and the case"],
        ["4", ch_link(6, 6), "Students draw up their answer in a real syringe, with water. A partner reads it.", "Sets 1 and 2, and the case"],
        ["5", ch_link(7, 7), "Cover the final strength on a label. Ask what is missing, and where to find it.", f"Set 1 and the case. {r(7, 2)}"],
        ["6", ch_link(8, 8), "Read orders aloud to the last word. “Each dose, or the whole day?”", "Sets 1 and 2, and the case"],
        ["7", ch_link(9, 9), "Give a dose that is too high. Students say what they would tell the prescriber.", f"Set 1 and the cases. {r(9, 3)}"],
        ["8", ch_link(10, 10), "Set a pump, or a picture of one. A partner checks it backwards.", "Sets 1 and 2, and the case"],
        ["9", ch_link(11, 11), "Count drops for 15 seconds from a real drip chamber, or tap the beat on the desk.", f"Set 1 and the case. {r(11, 4)}"],
        ["10", ch_link(12, 12), "Read a row of the scale, then read it again. Try readings on the edge of a row.", "Sets 1 and 2, and the case"],
        ["11", ch_link(13, 13), f"Read a heparin protocol ({sec(13, 4)}). Then use the wrong bag on purpose, and see who catches it.", f"Set 1 and the cases. {r(13, 5)}"],
        ["12", f"{ch_link(14, 14)} and {ch_link(15, 15)}", f"{at(15, 'practice-check', 'The Second Check')} in pairs. Each student checks alone first. Then they compare.", f"Chapter 14: Set 1, the case and {at(14, 'practice-review', 'Part 6 Mixed Review')}. Then {at(15, 'practice-1', 'Form A')} and {at(15, 'after', 'After the Test')}"],
    ]


# the problem, the right answer, a wrong answer, what the student did, where to send them
def slips():
    w = lambda v, u: f"{v}&nbsp;{u}"
    ok = [(rnd(200 / 125 * 5, 1), 8), (rnd(200 / 125, 1), 1.6), (rnd(125 / 200 * 5, 1), 3.1), (rnd(.125 / .05, 1), 2.5), (rnd(125 / .05, 1), 2500), (rnd(500 / 334, 1), 1.5), (rnd(500 / 1000 * 2.5, 2), 1.25), (-(-1250 // 500), 3),
          (70 * 1, 70), (154 * 1, 154), (20 * 45 / 2, 450), (20 * 45, 900), (rnd(100 / 30 * 60, 0), 200), (rnd(100 / 30, 0), 3), (rnd(1000 * 15 / 480, 0), 31), (1000 * 15 / 8, 1875),
          (rnd((1000 / 150 - 6) * 60, 0), 40), (rnd(1300 / 25000 * 250, 0), 13), (rnd(1300 / 25000 * 500, 0), 26), (rnd(1 / 450 * 250 * 60, 0), 33), (rnd(1 / 450 * 250, 0), 1),
          (rnd(277.5 / 165 * 60, 0), 101), (rnd(290 / 3, 0), 97), (rnd(2.4 * 150 / 8, 9), 45), (rnd(2.4 * 150 / 3, 9), 120), (rnd(19 * .2, 1), 3.8), (rnd(31 * .2, 1), 6.2)]
    for a, b in ok:
        assert abs(a - b) < 1e-9, (a, b)
    return [
        ["200 mg from 125 mg/5 mL", w(8, "mL"), w(1.6, "mL"), "Forgot × Q.", sec(5, 2)],
        ["200 mg from 125 mg/5 mL", w(8, "mL"), w(3.1, "mL"), "Typed H ÷ D. An estimate catches this.", sec(5, 4)],
        ["125 mcg from 0.05 mg/mL", w(2.5, "mL"), w(2500, "mL"), "Did not match the units.", sec(2, 2)],
        ["500 mg from a 1 g vial: add 2.5 mL for 334 mg/mL", w(1.5, "mL"), w(1.25, "mL"), "Used the diluent as Q.", sec(7, 4)],
        ["1250 mg from 500 mg vials: how many vials", w(3, "vials"), w(2, "vials"), "Rounded down. A part vial always means one more.", sec(7, 4)],
        ["1 mg/kg for 154 lb", w(70, "mg"), w(154, "mg"), "Used pounds as kilograms.", sec(8, 1)],
        ["45 mg/kg/day in 2 doses, 20 kg", w(450, "mg"), w(900, "mg"), "Gave the whole day in one dose.", sec(8, 4)],
        ["150 mL/kg/day every 3 hours, 2.4 kg", w(45, "mL"), w(120, "mL"), "Divided by 3, not by 8 feeds.", sec(8, 5)],
        ["100 mL over 30 minutes", w(200, "mL/h"), w(3, "mL/h"), "Forgot × 60.", sec(10, 4)],
        ["1000 mL at 150 mL/h", "6 h 40 min", "6 h 67 min", "Read 6.67 hours as hours and minutes.", sec(10, 5)],
        ["1000 mL over 8 h, 15 drops/mL", w(31, "drops/min"), w(1875, "drops/min"), "Left the time in hours.", sec(11, 3)],
        ["1300 units/h, 25 000 units in 250 mL", w(13, "mL/h"), w(26, "mL/h"), "Used 500 mL from memory, not from the bag.", sec(13, 3)],
        ["1 mg/min, 450 mg in 250 mL", w(33, "mL/h"), w(1, "mL/h"), "Missed “/min” in the order.", sec(13, 5)],
        ["290 mL of blood in 3 hours, the first 15 minutes at 50 mL/h: the second rate", w(101, "mL/h"), w(97, "mL/h"), "Forgot the slow start.", sec(10, 7)],
        ["PCA, 0.2 mg for each dose: 31 tries, 19 doses given", w(3.8, "mg"), w(6.2, "mg"), "Counted the tries, not the doses given.", sec(13, 6)],
    ]


def page(shell):
    cols = ["Practice Set 1", "Practice Set 2", "Cases: Chart, Order, Label"]
    rows, tot = [], [0, 0, 0, 0, 0]
    for n in list(range(1, 15)) + ["A"]:
        c = shell.sets[n]
        rev = [v for k, v in c.items() if "Mixed Review" in k]
        v = [c.get(k, 0) for k in cols] + [sum(rev)]
        assert sum(v) == sum(c.values()), (n, c)
        v.append(sum(v))
        tot = [a + b for a, b in zip(tot, v)]
        name = f'<a class="xref" href="{APPX_FILE}">Appendix A</a>' if n == "A" else ch_link(n)
        rows.append([f"{name}: {APPX_TITLE if n == 'A' else TITLES[n]}"] + [str(x) if x else "–" for x in v])
    rows.append(["All"] + [str(x) for x in tot])
    t15 = sum(shell.sets[15].values())
    tb = sum(shell.sets["B"].values())
    assert t15 == 72
    wk = weeks()
    assert len(wk) == 12
    body = f"""
<body>
{shell.header(False)}
<main id="main" tabindex="-1" class="sm-wide sm-teach">
<div class="osn-open">
<p class="osn-kicker">{BOOK} · Back of the book</p>
<h1 class="osn-h1">For Instructors</h1>
<p class="osn-by">{AUTHOR} · Open Source Nursing · First Edition, December 2026 · CC BY-NC-SA 4.0</p>
<p class="osn-x-row"><button class="osn-x-btn primary" type="button" onclick="window.print()">Print this page</button><a class="osn-x-btn" href="{TOC_FILE}">All chapters</a><a class="osn-x-btn" href="{SHEET_FILE}">Formula sheet</a></p>
<p class="osn-lead">A plan for a 12-week term, a count of the questions in each chapter, and a table that turns a wrong answer into the next thing to teach.</p>
</div>

<h2>How the book teaches</h2>
<p>Every chapter uses the same three steps: Find, Plug, Check. Students always have a calculator, so the time goes to reading the order, choosing the formula and checking the answer. The same formula, D ÷ H × Q, comes back in six chapters.</p>
<p>Does your program teach dimensional analysis, or ratio and proportion? Keep your method. {f'<a class="xref" href="{OTHER_FILE}">Appendix B</a>'} works the same problems all three ways, and the answers match. The checks at the end of each chapter work with any method.</p>
<p>Is your rounding rule different? Tell students in week 1. The book’s rules are on the <a class="xref" href="{SHEET_FILE}">formula sheet</a>, and the book tells students that the school’s rule comes first.</p>

<h2>A plan for 12 weeks</h2>
<p>About one hour of class each week. Change it to fit your course.</p>
{table("One chapter or two each week", ["Week", "Chapter", "In class", "After class"], wk)}
<p>For registered nursing students, add <a class="xref" href="{APPX_FILE}">Appendix A</a> after week 11.</p>
<h3>Lecture slides</h3>
<p>Every chapter and appendix has a PowerPoint presentation, {min(d["slides"] for d in DECKS.values())} to {max(d["slides"] for d in DECKS.values())} slides long. Get it on the <a class="xref" href="{TOC_FILE}">contents page</a>, beside the chapter.</p>
<ul>
<li>Every slide has speaker notes.</li>
<li>Most examples come on two slides: first the order and the label, then the work. Give the class a minute with their own calculators in between.</li>
<li>The questions are from the chapter, with the same question number. The questions that are not on the slides are left for homework.</li>
<li>You can change the slides. Leave out what your class does not need.</li>
</ul>
<h3>Sections to choose from</h3>
<p>You may not have time for every section. These are the ones that depend most on where your students are going next.</p>
{table("Pick by placement", ["Students are going to", "Do not skip"], [
    ["Long-term care", f"{sec(4, 6, '4.6 Puffs and Patches')}, {sec(6, 6, '6.6 What Is Left in the Vial')}, {sec(12, 4, '12.4')} and {sec(12, 5, '12.5')} on insulin, {ch_link(14)}"],
    ["Home and community care", f"{sec(4, 5, '4.5 How Many for the Whole Order?')}, {sec(5, 5, '5.5 Dosing at Home')}, {ch_link(11)}, with {sec(11, 5, '11.5 When the Drip Runs Behind')}"],
    ["A medical or surgical unit", f"{sec(6, 5, '6.5 Orders with a Dose Range')}, {sec(6, 7, '6.7 Prefilled Syringes')}, {sec(10, 6, '10.6')} and {sec(10, 7, '10.7')} on infusions, {sec(13, 4, '13.4')} on heparin, {sec(13, 6, '13.6 PCA Pumps')}"],
    ["A children’s or newborn unit", f"{ch_link(8)}, with {sec(8, 5, '8.5 Feeds by Weight')}, {ch_link(9)}, {sec(5, 4, '5.4 Estimate First')}, {sec(14, 4, '14.4')} on diapers"]], row_head=True)}
<h3>Only three hours?</h3>
<p>This works as a refresher before a clinical placement.</p>
<ol class="steps">
<li><strong>Hour 1.</strong> {at(15, "which", "Which Formula?")}, then {at(15, "practice-1", "Form A")} of the Survival Test.</li>
<li><strong>Between.</strong> The page {at(15, "after", "After the Test")} lists the chapters each student should review. They read those chapters only.</li>
<li><strong>Hour 2.</strong> Work through the mistakes most of the class made. Use the table of wrong answers below.</li>
<li><strong>Hour 3.</strong> {at(15, "practice-b1", "Form B")}, then {at(15, "practice-check", "The Second Check")} in pairs.</li>
</ol>

<h2>What a wrong answer tells you</h2>
<p>The same few slips make most wrong answers. Each one leaves its own number behind. Find the number, and you know what to teach. On the website, the page looks for these numbers itself. When it finds one, it tells the student what probably went wrong.</p>
{table("Common wrong answers", ["The problem", "Right", "The student has", "What happened", "Send them to"], slips(), stack=True)}

<h2>Where the questions are</h2>
{table("Questions in each chapter", ["Chapter", "Set 1", "Set 2", "Cases", "Part review", "All"], rows, row_head=True)}
<p>{ch_link(15)} has {t15} more: Form A and Form B, 30 each, and The Second Check, 12. Appendix B has {tb}. {at(15, "endless", "Endless Practice")} makes new questions, and <a class="xref" href="{FILES[15]}#endless">prints worksheets with an answer key</a>, for as long as a student wants them.</p>
<p>Some students know the math and still freeze in a test. Send them to {at(15, "test-day", "Your Next Math Test")}. It has a one-week plan, and what to do when the mind goes blank.</p>
<p>{at(15, "after", "After the Test")} has a table that shows which chapter each test question comes from.</p>

<h2>Marks and tests</h2>
<ul>
<li><strong>Do not use these questions for marks as they are.</strong> Every full solution is online. Change the drug and the numbers first, then work out the new answer yourself.</li>
<li><strong>You cannot see your students’ results.</strong> They stay in the student’s own browser. Nothing is sent to this website or to you. If you want to see them, ask for a screenshot.</li>
<li><strong>Your school sets the pass mark.</strong> It also sets the rules for calculators, rounding and extra time.</li>
<li><strong>Ask for the steps, not only the answer.</strong> A student who writes D, H and Q shows you where the mistake began.</li>
</ul>

<h2>Using and changing the book</h2>
<p>The licence is CC BY-NC-SA 4.0. You may copy the book, print it and change it. You do not need to ask. Give credit and link to the licence. Do not use it to make money. If you share a changed version, use the same licence.</p>
<ul>
<li>To link to one section from your course site, open the section and copy the address. It ends with the section, such as #s5-4.</li>
<li>To hand out paper, or for students with no internet, use the <a class="xref" href="{PDF_FILE}">PDF</a>. The practice tools and Endless Practice are online only.</li>
<li>A credit line you can copy: “From <em>{BOOK}</em> by Andrew Lee, OpenSourceNursing.ca, CC BY-NC-SA 4.0.” If you changed something, add “Changed from the original.”</li>
</ul>
<p>Did you find a mistake? Please report it on the <a class="xref" href="{SITE}errata.html">Errata and Corrections</a> page.</p>
<p class="note">The orders and labels in this book are examples for practising math. They are not a drug reference.</p>
</main>
{FOOTER}
</body>
</html>
"""
    return shell.head(f"For Instructors · {BOOK}", "For instructors who use Survival Math: lecture slides, a 12-week plan, a three-hour refresher, what common wrong answers mean, a count of every practice question, and the open licence.", file=TEACH_FILE) + glue(body)
