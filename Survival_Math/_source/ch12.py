"""Chapter 12: Insulin."""
from lib import *

N = 12
LOW = 4.0
# the chapter's example correction scale: (upper limit of the row, row label, units, call the prescriber?)
SCALE = [
    (8.0, "4.0 to 8.0", 0, False),
    (10.0, "8.1 to 10.0", 2, False),
    (12.0, "10.1 to 12.0", 4, False),
    (14.0, "12.1 to 14.0", 6, False),
    (16.0, "14.1 to 16.0", 8, False),
    (18.0, "16.1 to 18.0", 10, False),
    (None, "More than 18.0", 12, True),
]


def correction(bg):
    assert bg >= LOW
    for mx, label, units, call in SCALE:
        if mx is None or bg <= mx + 1e-9:
            return units, label
    raise AssertionError


def scale_table(caption):
    rows = [["Less than 4.0", "No correction insulin. Follow the hypoglycemia protocol."]]
    rows += [[label, f"{u} units" + (" and call the prescriber" if call else "")] for _, label, u, call in SCALE]
    return table(caption, ["Blood glucose (mmol/L)", "Correction insulin"], rows)


def oc(text, who="The order says"):
    return f'<div class="sm-one">{card(who, text)}</div>'


def build(shell):
    bank = Bank()

    def cq(bg, expect):
        u, label = correction(bg)
        assert u == expect, (bg, u)
        bank.num(f"Use the example scale above. The blood glucose is <strong>{bg} mmol/L</strong>. How many units of correction insulin?", u, "units",
                 f"<p><b>Find:</b> {bg} mmol/L is in the row “{label}”.</p><p><b>Check:</b> Read the row twice. Check that {bg} is between the two numbers at the ends of the row.</p><p><b>{u} units.</b></p>")

    cq(9.2, 2)
    cq(13.5, 6)
    cq(7.4, 0)
    cq(12.0, 4)
    cq(16.1, 10)

    def tq(meal, bg, expect, drug, when):
        u, label = correction(bg)
        assert meal + u == expect
        bank.num(f"Order: <strong>{drug} {meal} units subcut with {when}, plus correction insulin by the scale</strong>. The blood glucose is <strong>{bg} mmol/L</strong>. How many units will you give in total?", meal + u, "units",
                 f"<p><b>Find:</b> mealtime dose = {meal} units. {bg} mmol/L is in the row “{label}”, so correction = {u} units.</p><p><b>Plug:</b> {meal} + {u} = {meal + u}</p><p><b>Check:</b> Both doses are the same insulin, so they go in one injection. Have the total checked as your agency’s policy says.</p><p><b>Give {meal + u} units.</b></p>")

    tq(8, 11.0, 12, "insulin lispro", "breakfast")
    tq(5, 15.2, 13, "insulin aspart", "supper")
    tq(10, 16.5, 20, "insulin lispro", "supper")
    assert 8 + 6 + 10 + 22 == 46
    bank.num("A patient gets rapid-acting insulin <strong>8 units at breakfast, 6 units at lunch and 10 units at supper</strong>, and long-acting insulin <strong>22 units at bedtime</strong>. What is the total for the whole day, in units?", 46, "units",
             "<p><b>Plug:</b> 8 + 6 + 10 + 22 = 46</p><p><b>Check:</b> A daily total is for reporting. The doses are still given separately, at their own times.</p><p><b>46 units in the day.</b></p>")
    assert 100 * 10 == 1000
    bank.num("A vial of <strong>U-100 insulin</strong> holds <strong>10 mL</strong>. How many units are in the whole vial?", 1000, "units",
             "<p><b>Find:</b> U-100 means 100 units in each mL. The vial holds 10 mL.</p><p><b>Plug:</b> 100 × 10 = 1000</p><p><b>Check:</b> That is why a small slip with insulin is so serious. One vial holds many doses.</p><p><b>1000 units.</b></p>")
    bank.mc("Before breakfast, a patient’s blood glucose is <strong>3.6 mmol/L</strong>. The order is for mealtime insulin plus correction insulin by the scale. What do you do?",
            ["Give the correction dose from the first row of the scale.",
             "Give double the mealtime insulin to cover the breakfast.",
             "Give no correction insulin. Follow the hypoglycemia protocol.",
             "Wait for the next scheduled reading before doing anything."], "c",
            "<strong>C is correct.</strong> 3.6 mmol/L is below 4.0 mmol/L. That is hypoglycemia. Do not give correction insulin. Treat the low blood glucose as your agency’s protocol says and tell the prescriber, who decides about the mealtime dose. <strong>A is incorrect:</strong> there is no correction dose for a low reading. <strong>B is incorrect:</strong> more insulin lowers blood glucose further. <strong>D is incorrect:</strong> a low blood glucose is treated now.")
    assert fmt(8 / 100) == "0.08" and fmt(0.8 * 100) == "80"
    bank.mc("You need to give <strong>8 units</strong> of U-100 insulin from a vial. What do you use?",
            ["A 1 mL syringe, drawn up to the 0.8 mL line.",
             "An insulin syringe, drawn up to the 8-unit line.",
             "A 3 mL syringe, drawn up to the 0.8 mL line.",
             "A 1 mL syringe, drawn up to the 0.08 mL line."], "b",
            "<strong>B is correct.</strong> Insulin is drawn up in an insulin syringe, which is marked in units. There is nothing to convert. <strong>A and C are incorrect:</strong> 0.8 mL of U-100 insulin is 80 units, ten times the dose. <strong>D is incorrect:</strong> 0.08 mL is the right amount, but a mL syringe invites exactly the decimal slip that turns 8 units into 80. Never use one for insulin.")

    outcomes = f"""<h2>What You Will Be Able To Do</h2>
<p>When you finish this chapter and its practice questions, you will be able to:</p>
<ol class="steps">
<li>Explain why insulin is measured in <strong>units</strong> and drawn up in an insulin syringe.</li>
<li><strong>Find</strong> the right row on a correction scale.</li>
<li><strong>Add</strong> a mealtime dose and a correction dose.</li>
<li><strong>Check</strong> an insulin dose before it is given.</li>
</ol>
<p>This chapter has no formula. The math is reading a table and adding. The danger is high, so the checking matters more than ever.</p>"""

    s1 = f"""<h2>12.1 Insulin Is Measured in Units</h2>
<p>Insulin is not ordered in mg or mL. It is ordered in <strong>units</strong>.</p>
{oc("insulin lispro 6 units subcut with breakfast")}
<p>Most insulin is <strong>U-100</strong>. That means 100 units in every 1 mL.</p>
<p>You do not change units into mL. An insulin syringe is marked in units. You draw up to the line for the dose. An insulin pen is dialled to the dose.</p>
{table("Table 12.1 Insulin syringes for U-100 insulin", ["Syringe", "Holds up to", "Marked every"], [
    ["0.3 mL insulin syringe", "30 units", "1 unit"],
    ["0.5 mL insulin syringe", "50 units", "1 unit"],
    ["1 mL insulin syringe", "100 units", "2 units"],
])}
<p>Choose the smallest syringe that holds the dose. The lines are easier to read.</p>
{fig("fig_ch12_insulin", "Figure 12.1", "An insulin syringe is marked in units, not mL. This one holds 6 units.",
     "Pixel drawing of a 0.3 mL insulin syringe with an orange plunger, drawn to scale. It has a line every 1 unit and a number every 5 units, up to 30. It is filled to the 6 line, marked 6 units in red. The order says 6 units. Draw up to the 6 line. No math. Never use a mL syringe for insulin.")}
{box("clinical-safety", "Never use a mL syringe for insulin", "<p>8 units of U-100 insulin is 0.08 mL. In a mL syringe, one slipped decimal point makes that 0.8 mL, which is 80 units. Ten times the dose.</p><p>Use an insulin syringe or an insulin pen. Always.</p>")}
{box("clinical-safety", "Write the word units", f"<p>Never write U for units. A handwritten U looks like a zero, so 10U is read as 100 ({ISMP_CITE}).</p>")}
{box("clinical-judgment", "Stronger insulins", "<p>Some insulins are stronger than U-100. They come in their own pens, which count the units for you. Never draw up a stronger insulin with a U-100 syringe.</p>")}"""

    s2 = f"""<h2>12.2 Reading a Correction Scale</h2>
<p>A correction scale is a table. It says how much extra insulin to give when the blood glucose is above target. You may also hear it called a sliding scale.</p>
<p>In Canada, blood glucose is measured in <strong>mmol/L</strong>.</p>
{scale_table("Table 12.2 An example correction scale")}
<p class="note">This scale is an example for practising. Every real scale comes from the order, and they are not all the same.</p>
<ol class="steps">
<li><strong>Find</strong> the blood glucose. Use a reading taken just before the dose.</li>
<li><strong>Find</strong> the row it belongs in.</li>
<li><strong>Read</strong> the dose in that row.</li>
<li><strong>Check</strong> the row a second time.</li>
</ol>
{ex("ex1", 1, "Finding the row", "The blood glucose before lunch is 11.4 mmol/L.", [
    ("Find", "<p>Blood glucose = 11.4 mmol/L</p><p>11.4 is between 10.1 and 12.0.</p>"),
    ("Check", "<p>Read the row again: 10.1 to 12.0. Yes, 11.4 belongs there.</p>"),
    ("Answer", give("Correction insulin: 4 units.")),
])}
{ex("ex2", 2, "A reading on the edge of a row", "The blood glucose is 10.0 mmol/L.", [
    ("Find", "<p>Blood glucose = 10.0 mmol/L</p><p>10.0 is the top of the row 8.1 to 10.0. It is not in the row 10.1 to 12.0.</p>"),
    ("Check", "<p>Edges are where mistakes happen. Read both rows before you decide.</p>"),
    ("Answer", give("Correction insulin: 2 units.")),
])}
{box("clinical-safety", "Below 4.0 mmol/L", "<p>A blood glucose below 4.0 mmol/L is hypoglycemia. Do not give correction insulin. Follow your agency’s hypoglycemia protocol and tell the prescriber.</p>")}"""
    assert correction(11.4)[0] == 4 and correction(10.0)[0] == 2

    assert correction(13.2)[0] == 6 and 6 + 6 == 12
    s3 = f"""<h2>12.3 Adding Doses</h2>
<p>Many patients have two orders for the same mealtime insulin: a set dose with the meal, and a correction dose from the scale. When both are the same insulin, they are added and given as one injection.</p>
{ex("ex3", 3, "Mealtime dose plus correction dose", "The blood glucose before supper is 13.2 mmol/L.", [
    ("Find", "<p>Mealtime dose = 6 units</p><p>13.2 mmol/L is in the row 12.1 to 14.0. Correction = 6 units</p>"),
    ("Plug", keys(["6", "+", "6"], "12")),
    ("Check", "<p>Both doses are insulin lispro, so they go in one injection.</p><p>Read the scale row a second time.</p><p>Have the dose checked as your agency’s policy says.</p>"),
    ("Give", give("Give 12 units.")),
], cards=oc("insulin lispro 6 units subcut with supper, plus correction insulin by the scale"))}
{box("clinical-safety", "Do not add different insulins by mistake", "<p>Only add doses when the order tells you to, or when they are the same insulin given at the same time. A long-acting insulin is never added to a correction dose.</p>")}"""

    s4 = f"""<h2>12.4 Survival Checks</h2>
<p>Insulin is a high-alert medication. A small error can cause serious harm. Ask these five questions every time.</p>
{checks([
    ("Is it the right insulin?", ["Insulin names look and sound alike, and they act very differently. Match the name on the order to the label, letter by letter."]),
    ("Is the blood glucose current?", ["Use a reading taken just before the dose, in mmol/L. Do not use an old one."]),
    ("Is it the right row?", ["Read the scale row twice. Be extra careful with a reading on the edge of a row."]),
    ("Is it in units, in an insulin syringe or pen?", ["Never a mL syringe. Never the letter U."]),
    ("Has it been double checked?", ["Most agencies require an independent double check of insulin. A second person checks the order, the blood glucose, the insulin and the dose in the syringe."]),
])}
{box("clinical-safety", "Red flags", "<ul><li>A blood glucose below 4.0 mmol/L.</li><li>A dose that will not fit in one insulin syringe.</li><li>A dose much bigger than this patient’s usual dose.</li></ul><p>Stop. Recheck. Ask.</p>")}"""

    tool = """<h2>12.5 Scale It</h2>
<p>Type a blood glucose reading. The tool finds the row on this chapter’s example scale. Add a mealtime dose if you want the total.</p>
<p class="note">This is a practice tool for learning. It uses the example scale only. Do not use it for patient care.</p>
<form class="plug" id="scaleit" novalidate aria-label="Scale It practice tool">
<div class="row"><label for="sG">Blood glucose<small>From the meter</small></label>
<input id="sG" type="text" inputmode="decimal" autocomplete="off"><span class="u">mmol/L</span></div>
<div class="row"><label for="sM">Mealtime dose of the same insulin<small>Leave empty if there is none</small></label>
<input id="sM" type="text" inputmode="decimal" autocomplete="off"><span class="u">units</span></div>
<div class="qactions"><button class="btn" type="submit">Scale it</button><button class="btn alt" type="button" id="sClear">Clear</button></div>
<div class="out" aria-live="polite"></div>
</form>
<h3>Numbers to try</h3>
<ul>
<li>11.4 mmol/L.</li>
<li>10.0 mmol/L. Which row?</li>
<li>13.2 mmol/L with a mealtime dose of 6 units.</li>
<li>3.6 mmol/L. What does the tool say?</li>
<li>19.5 mmol/L.</li>
</ul>"""

    summary = f"""<h2>Survival Card</h2>
<p>The whole chapter on one screen. Take a screenshot.</p>
<div class="sm-card2">
<h3>Insulin basics</h3>
<ul><li>Insulin is ordered in units. Write the word.</li><li>U-100 means 100 units in 1 mL.</li><li>Use an insulin syringe or pen. Never a mL syringe.</li></ul>
<h3>A correction scale</h3>
<ol><li>Find a current blood glucose in mmol/L.</li><li>Find its row.</li><li>Read the dose.</li><li>Read the row again.</li></ol>
<h3>Adding</h3>
<p>Mealtime dose + correction dose = total, when both are the same insulin.</p>
<h3>The five survival checks</h3>
<ol><li>Is it the right insulin?</li><li>Is the blood glucose current?</li><li>Is it the right row?</li><li>Is it in units, in an insulin syringe or pen?</li><li>Has it been double checked?</li></ol>
<h3>Below 4.0 mmol/L</h3>
<p>No correction insulin. Follow the hypoglycemia protocol.</p>
</div>
{next_row(N)}"""

    practice = f"""<p>Questions 1 to 8 use this example scale. Read the row twice. Every question shows the answer and the reason.</p>
{scale_table("The example correction scale for these questions")}
<p>Questions 11 and 12 are about safety.</p>"""

    references = f"""<h2>References</h2>
<div class="refs">{ISMP_REF}</div>
<h3>The scale is an example</h3>
<p>The correction scale in this chapter is an example for practising. It is not a treatment protocol. Real scales differ between prescribers, patients and agencies. Always use the scale in the order, and follow your agency’s policies for insulin, for independent double checks and for hypoglycemia.</p>"""

    terms = [
        {"t": "unit", "d": "The measure used for insulin doses. It is always written as the word units."},
        {"t": "U-100 insulin", "d": "Insulin with 100 units in every 1 mL. Most insulin is U-100."},
        {"t": "insulin syringe", "d": "A syringe marked in units for U-100 insulin. No conversion to mL is needed."},
        {"t": "insulin pen", "d": "A device that is dialled to the dose in units and gives it through a small needle."},
        {"t": "blood glucose", "d": "The amount of sugar in the blood. In Canada it is measured in mmol/L."},
        {"t": "correction scale", "d": "A table in an order that gives an extra dose of insulin for each range of blood glucose. Also called a sliding scale."},
        {"t": "mealtime insulin", "d": "A set dose of rapid-acting or short-acting insulin given with a meal."},
        {"t": "hypoglycemia", "d": "Low blood glucose: below 4.0 mmol/L. It is treated right away, by protocol."},
        {"t": "high-alert medication", "d": "A medication that can cause serious harm if it is given in error. Insulin is one."},
        {"t": "independent double check", "d": "A second qualified person separately checks the order, the blood glucose, the insulin and the dose before it is given."},
    ]
    pages = [
        ("s12-1", "12.1 Insulin Is Measured in Units", "text", s1),
        ("s12-2", "12.2 Reading a Correction Scale", "text", s2),
        ("s12-3", "12.3 Adding Doses", "text", s3),
        ("s12-4", "12.4 Survival Checks", "text", s4),
        ("scale-it", "12.5 Scale It", "text", tool),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    scale = {"low": LOW, "rows": [{"max": mx, "label": label, "units": u, "call": call} for mx, label, u, call in SCALE]}
    doc = shell.chapter(N, "Chapter 12 of Survival Math: A Canadian Open Text. Insulin: units and insulin syringes, reading a correction scale in mmol/L, adding doses, and the checks a high-alert medication needs.",
                        ["Insulin has almost no math. You read a table and you add. But insulin is a high-alert medication, so every step is checked.",
                         "This chapter shows you how to read a correction scale and what to check before a dose is given."],
                        pages, bank, terms, tool={"id": "scale-it", "label": "Scale It"}, search_hint="e.g. units, scale", extra_data={"scale": scale})
    return FILES[N], doc, bank
