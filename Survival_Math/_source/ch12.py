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
    rows = [["Less than 4.0", "Give no correction or mealtime insulin. Follow the hypoglycemia protocol."]]
    rows += [[label, f"{u} units" + (" and call the prescriber" if call else "")] for _, label, u, call in SCALE]
    return table(caption, ["Blood glucose (mmol/L)", "Correction insulin"], rows, row_head=True)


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
             "<p><b>Plug:</b> 8 + 6 + 10 + 22 = 46</p><p><b>Check:</b> A daily total counts every kind of insulin, long-acting included. It is for reporting. The doses are still given separately, at their own times.</p><p><b>46 units in the day.</b></p>")
    assert 100 * 10 == 1000
    bank.num("A vial of <strong>U-100 insulin</strong> holds <strong>10 mL</strong>. How many units are in the whole vial?", 1000, "units",
             "<p><b>Find:</b> U-100 means 100 units in each mL. The vial holds 10 mL.</p><p><b>Plug:</b> 100 × 10 = 1000</p><p><b>Check:</b> That is why a small slip with insulin is so serious. One vial holds many doses.</p><p><b>1000 units.</b></p>")
    bank.mc("Before breakfast, a patient’s blood glucose is <strong>3.6 mmol/L</strong>. The order is for mealtime insulin plus correction insulin by the scale. What do you do?",
            ["Give the mealtime insulin as ordered, since there is no correction dose.",
             "Give double the mealtime insulin to cover the breakfast.",
             "Give no mealtime or correction insulin now. Follow the hypoglycemia protocol.",
             "Wait for the next scheduled reading before doing anything."], "c",
            "<strong>C is correct.</strong> 3.6 mmol/L is below 4.0 mmol/L. That is hypoglycemia. Give no mealtime or correction insulin now. Treat the low blood glucose as your agency’s protocol says. Tell the prescriber. The prescriber decides about the mealtime dose. <strong>A is incorrect:</strong> mealtime insulin now lowers a low blood glucose further. Treat the low first. <strong>B is incorrect:</strong> more insulin lowers blood glucose further. <strong>D is incorrect:</strong> a low blood glucose is treated now.")
    assert fmt(6 / 100) == "0.06" and fmt(0.6 * 100) == "60"
    bank.mc("You need to give <strong>6 units</strong> of U-100 insulin from a vial. What do you use?",
            ["An insulin syringe, drawn up to the 6-unit line.",
             "A 1 mL syringe marked in mL (a tuberculin syringe), drawn up to the 0.6 mL line.",
             "A 3 mL syringe, drawn up to the 0.6 mL line.",
             "A 1 mL syringe marked in mL (a tuberculin syringe), drawn up to the 0.06 mL line."], "a",
            "<strong>A is correct.</strong> Insulin is drawn up in an insulin syringe, which is marked in units. There is nothing to convert. <strong>B and C are incorrect:</strong> 0.6 mL of U-100 insulin is 60 units, ten times the dose. <strong>D is incorrect:</strong> 0.06 mL is the right amount. But in a syringe marked in mL, the decimal point is easy to put in the wrong place. Then 6 units becomes 60. Never use one for insulin.")
    u, label = correction(21.4)
    assert (u, label) == (12, "More than 18.0") and SCALE[-1][3]
    bank.mc("Use the example scale above. Before supper, the blood glucose is <strong>21.4 mmol/L</strong>. The order is for correction insulin by the scale. What do you do?",
            ["Give no insulin now, and call the prescriber first.",
             "Give 12 units. The scale has already covered this reading.",
             "Give 14 units, adding 2 units for each 2 mmol/L above 18.0.",
             "Give 12 units and call the prescriber, as the scale says."], "d",
            "<strong>D is correct.</strong> 21.4 mmol/L is in the last row, “More than 18.0”. That row says 12 units and call the prescriber. Give the 12 units, then call so the prescriber can decide what else is needed. Have the dose checked as your agency’s policy says. <strong>A is incorrect:</strong> the scale orders 12 units for this reading. Holding it leaves a very high blood glucose untreated. <strong>B is incorrect:</strong> it skips the call that the row asks for. <strong>C is incorrect:</strong> the scale has no rows past 18.0. Never make up a row. The last row covers every reading over 18.0.")

    outcomes = f"""<h2>What You Will Be Able To Do</h2>
<p>When you finish this chapter and its practice questions, you will be able to:</p>
<ol class="steps">
<li>Explain why insulin is measured in <strong>units</strong> and drawn up in an insulin syringe.</li>
<li><strong>Find</strong> the right row on a correction scale.</li>
<li><strong>Plug</strong>: add a mealtime dose and a correction dose.</li>
<li>Draw up NPH and a clear insulin in one syringe, in the right order.</li>
<li>Work out a mealtime dose from the carbohydrate in the meal, and a correction dose from a correction factor.</li>
<li><strong>Check</strong> an insulin dose before it is given.</li>
</ol>
<p>The danger is high, so the checking matters more than ever.</p>"""

    s1 = f"""<h2>12.1 Insulin Is Measured in Units</h2>
<p>Insulin is not ordered in mg or mL. It is ordered in <strong>units</strong>.</p>
{oc("insulin lispro 6 units subcut with breakfast")}
<p>Most insulin is <strong>U-100</strong>. That means 100 units in every 1 mL. U-100 is the name printed on the label.</p>
<p>You do not change units into mL. An insulin syringe is marked in units (Table 12.1 and Figure 12.1). You draw up to the line for the dose. An insulin pen is dialled to the dose.</p>
{table("Table 12.1 Insulin syringes for U-100 insulin", ["Syringe", "Holds up to", "Marked every"], [
    ["0.3 mL insulin syringe", "30 units", "1 unit (some every ½ unit)"],
    ["0.5 mL insulin syringe", "50 units", "1 unit"],
    ["1 mL insulin syringe", "100 units", "2 units"],
], row_head=True)}
<div class="sm-wrap">
{fig("fig_ch12_insulin", "Figure 12.1", "An insulin syringe is marked in units, not mL. This one is filled to 6 units.",
     "Drawing of an upright 0.3 mL insulin syringe with an orange plunger, drawn to scale with the needle at the top. It has a line every 1 unit and a number every 5 units, up to 30. It is filled to the 6 line, marked 6 units in red. The order says 6 units. Draw up to the 6 line. No math. Never use a mL syringe for insulin.")}
<p>Choose the smallest syringe that holds the dose. The lines are easier to read.</p>
{box("clinical-safety", "Never use a syringe marked in mL for insulin", "<p>8 units of U-100 insulin is 0.08 mL. In a syringe marked in mL, the decimal point is easy to put in the wrong place. Then 0.08 mL becomes 0.8 mL. That is 80 units. Ten times the dose.</p><p>Use an insulin syringe or an insulin pen. Always.</p>")}
{box("clinical-safety", "Insulin pens", "<p>One pen, one patient. Never share a pen, even with a new needle.</p><p>Prime the pen before every dose. This means giving a small test shot into the air, often 2 units. Follow the pen’s instructions. This priming shot is not part of the dose.</p><p>After the dose, hold the needle in for as long as the pen’s instructions say, often 6 to 10 seconds.</p>")}
</div>
{box("clinical-safety", "Write the word units", f"<p>Never write U for units. A handwritten U looks like a zero, so 10U is read as 100 ({ISMP_CITE}).</p><p>In a dose, always write the word units.</p>")}
{box("canadian-context", "mmol/L, not mg/dL", "<p>In Canada, blood glucose is measured in mmol/L. In the United States it is measured in mg/dL, and the numbers are about 18 times bigger: 10 mmol/L is about 180 mg/dL. Some American websites, videos and scales use mg/dL. Never use one with a Canadian meter reading.</p>")}
{box("clinical-judgment", "Stronger insulins", "<p>Some insulins are stronger than U-100, such as U-200, U-300 and U-500. In Canada, they come in their own pens, which count the units for you. Never draw insulin out of a pen with a syringe. Never draw up a stronger insulin with a U-100 syringe.</p>")}"""

    s2 = f"""<h2>12.2 Reading a Correction Scale</h2>
<p>A correction scale is a table. It says how much extra insulin to give when the blood glucose is above target. You may also hear it called a sliding scale. A correction scale is added to the insulin doses the patient gets on a schedule. It is not meant to be used on its own.</p>
<p>In Canada, blood glucose is measured in <strong>mmol/L</strong>. Table 12.2 is an example correction scale.</p>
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
{box("clinical-safety", "Below 4.0 mmol/L", "<p>A blood glucose below 4.0 mmol/L is hypoglycemia in this book and in many agency protocols. Give no correction or mealtime insulin now. Follow your agency’s hypoglycemia protocol. Tell the prescriber. The prescriber decides about the mealtime dose.</p><p>Diabetes Canada uses below 3.9 mmol/L (Diabetes Canada Clinical Practice Guidelines Expert Working Group, 2023). Follow your agency’s number.</p><p>Do not hold a long-acting (basal, or background) insulin on your own. Ask the prescriber. A person with type 1 diabetes needs some insulin every day, even when not eating.</p>")}"""
    assert correction(11.4)[0] == 4 and correction(10.0)[0] == 2

    assert correction(13.2)[0] == 6 and 6 + 6 == 12
    s3 = f"""<h2>12.3 Adding Doses</h2>
<p>Many patients have two orders for the same mealtime insulin. One is a set dose with the meal. The other is a correction dose from the scale. When both are the same insulin, they are added and given as one injection.</p>
{ex("ex3", 3, "Mealtime dose plus correction dose", "The blood glucose before supper is 13.2 mmol/L.", [
    ("Find", "<p>Mealtime dose = 6 units</p><p>13.2 mmol/L is in the row 12.1 to 14.0. Correction = 6 units</p>"),
    ("Plug", keys(["6", "+", "6"], "12")),
    ("Check", "<p>Both doses are insulin lispro, so they go in one injection.</p><p>Read the scale row a second time.</p><p>Follow your agency’s double-check policy.</p>"),
    ("Give", give("Give 12 units.")),
], cards=oc("insulin lispro 6 units subcut with supper, plus correction insulin by the scale"))}
{box("clinical-safety", "Do not add different insulins by mistake", "<p>Only add two doses when they are the same insulin, given at the same time. A long-acting insulin, such as glargine, is never mixed with another insulin. NPH is different: see <a href='#s12-4'>12.4</a>.</p><p>A daily total is different. It adds every insulin dose given in 24 hours, of every kind, long-acting included. The prescriber uses it to adjust doses. It is never given as one injection.</p>")}"""

    assert 8 + 14 == 22 and 22 < 30
    smix = f"""<h2>12.4 Two Insulins in One Syringe</h2>
<p>NPH is a cloudy insulin that works for most of a day. Some patients get NPH and a clear insulin at the same time, such as before breakfast. The two can often go in one syringe, so the patient gets one injection.</p>
<div class="sm-wrap">
{fig("fig_ch12_mixing", "Figure 12.2", "Example 4: clear before cloudy. The second line is the total.",
     "Drawing of two upright 0.3 mL insulin syringes side by side, with the needles at the top, a line every 1 unit and a number every 5 units, up to 30. Syringe 1, clear first: regular insulin, 8 units, filled to the 8 line. Syringe 2, then cloudy: NPH, 14 units. The plunger is pulled on to the 22 line, because 8 plus 14 equals 22. The mixture is cloudy.")}
<p class="sm-say">Clear before cloudy. Pull the clear insulin first, then the NPH.</p>
<p>The order matters. If one insulin gets into the other’s vial, it changes every later dose from that vial ({MIX_CITE}).</p>
<ol class="steps">
<li>Roll the NPH vial gently until it is evenly cloudy. Do not shake it.</li>
<li>Put air into the NPH vial, as many units as the NPH dose. Do not let the needle touch the insulin. Take the needle out.</li>
<li>Put air into the clear vial, as many units as the clear dose. Draw up the <strong>clear</strong> dose. Remove any bubbles. Have it checked.</li>
<li>Put the needle in the NPH vial. Do not push the plunger. Pull back to the line for the <strong>total</strong>. Have it checked again.</li>
<li>Give it right away.</li>
</ol>
</div>
<p>If you pull past the total, throw the syringe away and start again. Never push the mixture back into a vial.</p>
{ex("ex4", 4, "NPH and regular insulin", "Two insulins, both due before breakfast.", [
    ("Find", "<p>Clear: regular = 8 units</p><p>Cloudy: NPH = 14 units</p>"),
    ("Plug", keys(["8", "+", "14"], "22")),
    ("Check", "<p>Regular insulin can be mixed with NPH.</p><p>A 0.3 mL insulin syringe holds 30 units, so 22 units fits.</p><p>Follow your agency’s double-check policy for each insulin.</p>"),
    ("Give", give("Draw up clear to 8, then cloudy to 22. Give 22 units.")),
], cards=oc("insulin NPH 14 units and insulin regular 8 units subcut before breakfast"))}
{box("clinical-safety", "What can be mixed with NPH?", f"<p>Only some clear insulins. Regular can. So can some brands of rapid-acting insulin, but not all ({INS_CITE}). Ask pharmacy if you are not sure.</p><p>Never mix a long-acting insulin, such as glargine or degludec, with any insulin. These are clear too, but “clear before cloudy” is not for them. Read the name. Do not go by how it looks.</p><p>Mix only from vials. Never use a syringe to take insulin out of a pen or a pen cartridge.</p>")}
{box("clinical-judgment", "Insulin that comes mixed", "<p>Some pens and vials hold two insulins already mixed, such as 30/70. The order is for the total number of units. There is nothing to add. Mix it gently first, because it is cloudy.</p>")}"""

    assert 60 / 12 == 5 and (13.5 - 6) / 2.5 == 3
    scarb = f"""<h2>12.5 Insulin for the Meal on the Tray</h2>
<p>Some patients do not have a set mealtime dose or a scale. Their order gives a carbohydrate ratio and a correction factor. Many people with type 1 diabetes work this way at home.</p>
<div class="sm-formula" role="group" aria-label="For the food"><span class="lbl">For the food</span><span class="f">Grams of carbohydrate ÷ Carbohydrate ratio = Units</span></div>
<div class="sm-formula" role="group" aria-label="For a high blood glucose"><span class="lbl">For a high blood glucose</span><span class="f">(Blood glucose − Target) ÷ Correction factor = Units</span></div>
<p>The <strong>carbohydrate ratio</strong> is how many grams of carbohydrate 1 unit of rapid-acting insulin covers ({ICR_CITE}). A ratio of 1 unit for 12 g is often written 1:12. The <strong>correction factor</strong> is how far 1 unit brings the blood glucose down, in mmol/L. It is also called the insulin sensitivity factor.</p>
<p>Both numbers belong to one patient. They come from the order. Never use another patient’s numbers.</p>
{ex("ex5", 5, "Carbohydrate ratio and correction factor", "The lunch tray has 60 g of carbohydrate. The blood glucose is 13.5 mmol/L.", [
    ("Find", "<p>Carbohydrate = 60 g</p><p>Ratio = 12 g for each unit</p><p>Blood glucose = 13.5 mmol/L</p><p>Target = 6 mmol/L</p><p>Correction factor = 2.5 mmol/L</p>"),
    ("Plug", "<p>For the food:</p>" + keys(["60", "÷", "12"], "5") + "<p>For the high blood glucose:</p>" + keys(["13.5", "−", "6", "=", "÷", "2.5"], "3") + "<p>Add them:</p>" + keys(["5", "+", "3"], "8")),
    ("Check", "<p>Press = after you subtract. If you do not, many calculators divide first.</p><p>Work backwards: 3 units × 2.5 = 7.5, and 13.5 − 7.5 = 6. That is the target.</p>"),
    ("Give", give("Give 8 units.")),
], cards=oc("insulin lispro subcut with meals: 1 unit for each 12 g of carbohydrate, plus correction to a target of 6 mmol/L with a correction factor of 2.5 mmol/L for each unit"))}
<p>In this book, these answers always come out to a whole number. On the unit they often do not. The order or your agency’s policy says how to round. Do not choose for yourself.</p>
{box("clinical-safety", "Before you correct", "<ul><li><strong>Below target?</strong> Do not add a correction. Some orders tell you to take units off the food dose. Follow the order. Below 4.0 mmol/L, stop and follow the hypoglycemia protocol.</li><li><strong>Was rapid-acting insulin given in the last few hours?</strong> It may still be working. Another correction on top of it can cause a low blood glucose. Check the order for how long to wait.</li><li><strong>Will the patient eat?</strong> The food dose is for food that is really eaten. If the patient may not eat it all, ask before you give it.</li></ul>")}"""

    s4 = f"""<h2>12.6 Survival Checks</h2>
<p>Insulin is a high-alert medication. A small error can cause serious harm. Ask these five questions every time.</p>
{checks([
    ("Is it the right insulin?", ["Insulin names look and sound alike, and they act very differently. Match the name on the order to the label, letter by letter."]),
    ("Is the blood glucose current?", ["Use a reading taken just before the dose, in mmol/L. Do not use an old one."]),
    ("Is it the right row?", ["Read the scale row twice. Be extra careful with a reading on the edge of a row."]),
    ("Is it in units, in an insulin syringe or pen?", ["Never a mL syringe. Never the letter U."]),
    ("Has it been double checked?", ["Many agencies require an independent double check of insulin. Follow your agency’s policy. A second person checks the order, the blood glucose, the insulin and the dose in the syringe."]),
])}
{box("clinical-safety", "Three insulin red flags", "<ul><li>A blood glucose below 4.0 mmol/L.</li><li>A dose that will not fit in one insulin syringe.</li><li>A dose much bigger than this patient’s usual dose.</li></ul><p>A red flag means: Stop. Recheck. Ask.</p>")}"""

    tool = """<h2>12.7 Scale It</h2>
<p>Type a blood glucose reading. The tool finds the row on this chapter’s example scale. Add a mealtime dose if you want the total. A second tool below works out insulin for a meal.</p>
<p class="note">This is a practice tool for learning. The first tool uses the example scale only. The second uses the numbers you type. Do not use it for patient care.</p>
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
</ul>
<h3>Insulin for the meal</h3>
<p>Use this one when the order gives a carbohydrate ratio and a correction factor (<a href="#s12-5">12.5</a>).</p>
<form class="plug" id="mealit" novalidate aria-label="Insulin for the meal practice tool">
<div class="row"><label for="mC">Carbohydrate in the meal<small>From the tray or the food label</small></label>
<input id="mC" type="text" inputmode="decimal" autocomplete="off"><span class="u">g</span></div>
<div class="row"><label for="mR">Carbohydrate ratio<small>From the order. 1:12 is 12</small></label>
<input id="mR" type="text" inputmode="decimal" autocomplete="off"><span class="u">g for each unit</span></div>
<div class="row"><label for="mG">Blood glucose<small>From the meter</small></label>
<input id="mG" type="text" inputmode="decimal" autocomplete="off"><span class="u">mmol/L</span></div>
<div class="row"><label for="mT">Target<small>From the order</small></label>
<input id="mT" type="text" inputmode="decimal" autocomplete="off"><span class="u">mmol/L</span></div>
<div class="row"><label for="mF">Correction factor<small>From the order</small></label>
<input id="mF" type="text" inputmode="decimal" autocomplete="off"><span class="u">mmol/L for each unit</span></div>
<div class="qactions"><button class="btn" type="submit">Work it out</button><button class="btn alt" type="button" id="mClear">Clear</button></div>
<div class="out" aria-live="polite"></div>
</form>
<h3>Numbers to try</h3>
<ul>
<li>45 g, ratio 15. Blood glucose 12, target 6, correction factor 3.</li>
<li>60 g, ratio 10. Blood glucose 5.2, target 6, correction factor 2. Is there a correction?</li>
<li>50 g, ratio 12. Blood glucose 9, target 6, correction factor 2. What does the tool say about rounding?</li>
<li>45 g, ratio 15. Blood glucose 3.4, target 6, correction factor 3.</li>
</ul>"""

    summary = f"""<h2>Survival Card</h2>
<p>The whole chapter on one screen. Take a screenshot.</p>
<div class="sm-card2">
<h3>Insulin basics</h3>
<ul><li>Insulin is ordered in units. Write the word. U-100 means 100 units in 1 mL.</li><li>Never use a mL syringe for insulin.</li></ul>
<h3>A correction scale</h3>
<ol><li>Find a current blood glucose in mmol/L.</li><li>Find its row.</li><li>Read the dose.</li><li>Check the row a second time.</li></ol>
<h3>Adding and mixing</h3>
<ul><li>Mealtime dose + correction dose = total, when both are the same insulin.</li><li>Mixing with NPH: clear before cloudy. Clear dose + NPH dose = the line you stop at.</li><li>Never mix a long-acting insulin.</li></ul>
<h3>Ratio and correction factor</h3>
<ul><li>Grams of carbohydrate ÷ ratio = units for the food.</li><li>(Blood glucose − target) ÷ correction factor = units for the high.</li></ul>
<h3>The five survival checks</h3>
<ol><li>Is it the right insulin?</li><li>Is the blood glucose current?</li><li>Is it the right row?</li><li>Is it in units, in an insulin syringe or pen?</li><li>Has it been double checked?</li></ol>
<h3>Red flags</h3>
<ul><li>A blood glucose below 4.0 mmol/L. Give no correction or mealtime insulin. Follow the hypoglycemia protocol.</li><li>A dose that will not fit in one insulin syringe.</li><li>A dose much bigger than this patient’s usual dose.</li></ul>
<p class="sm-say">A red flag means: Stop. Recheck. Ask.</p>
</div>
{next_row(N)}"""

    practice = f"""<p>Questions 1 to 8 and 13 use this example scale (Table 12.2). Read the row twice. Every question shows the answer and the reason.</p>
{scale_table("Table 12.2 (repeated) An example correction scale")}
<p>Questions 11 to 13 are about safety.</p>"""


    terms = [
        {"t": "1 mL syringe", "d": "A syringe marked in mL, with a line every 0.01 mL. Used for doses under 1 mL. Also called a tuberculin syringe. Never use it for insulin."},
        {"t": "unit", "d": "A measure of how strongly a drug acts, used for insulin and heparin. Always write the word units. It cannot be changed into mg."},
        {"t": "U-100 insulin", "d": "Insulin with 100 units in every 1 mL. Most insulin is U-100."},
        {"t": "insulin syringe", "d": "A syringe marked in units, made for U-100 insulin. Draw up to the line for the dose, with no math. Never use a syringe marked in mL for insulin."},
        {"t": "insulin pen", "d": "A device dialled to the dose in units. One pen for one patient only. Before each dose, give a small test shot into the air. Never draw insulin out of a pen with a syringe."},
        {"t": "blood glucose", "d": "The amount of sugar in the blood. In Canada it is measured in mmol/L."},
        {"t": "correction scale", "d": "A table in an order that gives an extra dose of insulin for each range of blood glucose. Also called a sliding scale."},
        {"t": "mealtime insulin", "d": "A set dose of fast-working insulin (rapid-acting or short-acting) given with a meal. A correction dose may be added to it."},
        {"t": "hypoglycemia", "d": "Low blood glucose. This book uses below 4.0 mmol/L. Diabetes Canada uses below 3.9. Use your agency’s number. Give no mealtime or correction insulin. Treat it now, by protocol."},
        {"t": "high-alert medication", "d": "A medication that can cause serious harm if it is given in error, such as insulin, heparin or an opioid. Follow your agency’s double-check policy."},
        {"t": "independent double check", "d": "A second qualified person works out or checks the dose on their own, without seeing your answer. The two are compared before the medication is given."},
        {"t": "red flag", "d": "A sign that an answer may be wrong. It means: Stop. Recheck. Ask."},
        {"t": "long-acting insulin", "d": "Insulin that works slowly over many hours, given once or twice a day. Do not hold it on your own: ask the prescriber. Never mix it with another insulin."},
        {"t": "NPH insulin", "d": "A cloudy insulin that works for most of a day. It can be mixed in one syringe with regular insulin and with some rapid-acting insulins. Draw up the clear insulin first."},
        {"t": "carbohydrate ratio", "d": "How many grams of carbohydrate 1 unit of rapid-acting insulin covers for one patient. A ratio of 1:12 means 1 unit for 12 g."},
        {"t": "correction factor", "d": "How far 1 unit of rapid-acting insulin brings one patient’s blood glucose down, in mmol/L. Also called the insulin sensitivity factor."},
        {"t": "protocol", "d": "A set of steps your agency has written for one situation, such as a low blood glucose. Follow it step by step."},
    ]
    pages = [
        ("s12-1", "12.1 Insulin Is Measured in Units", "text", s1),
        ("s12-2", "12.2 Reading a Correction Scale", "text", s2),
        ("s12-3", "12.3 Adding Doses", "text", s3),
        ("s12-4", "12.4 Two Insulins in One Syringe", "text", smix),
        ("s12-5", "12.5 Insulin for the Meal on the Tray", "text", scarb),
        ("s12-6", "12.6 Survival Checks", "text", s4),
        ("scale-it", "12.7 Scale It", "text", tool),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    scale = {"low": LOW, "rows": [{"max": mx, "label": label, "units": u, "call": call} for mx, label, u, call in SCALE]}
    doc = shell.chapter(N, "Chapter 12 of Survival Math: A Canadian Open Text. Insulin: units and insulin syringes, reading a correction scale in mmol/L, adding doses, mixing NPH, carbohydrate ratios, and the checks a high-alert medication needs.",
                        ["Insulin needs very little math. Most of the time you read a table and you add. But insulin is a high-alert medication, so every step is checked.",
                         "This chapter shows you how to read a correction scale, mix two insulins, dose for the food on the tray, and check a dose before it is given."],
                        pages, bank, terms, outcomes=outcomes, tool={"id": "scale-it", "label": "Scale It"}, search_hint="e.g. units, scale", extra_data={"scale": scale})
    return FILES[N], doc, bank
