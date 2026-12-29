"""Chapter 9: Pediatric Safe-Dose Ranges."""
from lib import *

N = 9
RFORM = ('<div class="sm-formula" role="group" aria-label="The formula"><span class="lbl">The safe-range formula</span>'
         '<span class="f">Weight in kg × Low dose per kg = Lowest safe dose</span>'
         '<span class="f">Weight in kg × High dose per kg = Highest safe dose</span>'
         '<span class="short">Is the order in between?</span></div>')


def trio(order, weight, ref, who="child"):
    return ('<div class="sm-pair">' + card("The order says", order) + card("The reference says", ref) + "</div>"
            f"<p>The {who} weighs {weight}.</p>")


def build(shell):
    bank = Bank()

    def rq(stem, kg, per, unit, expect, which, check, lb=None):
        ans = kg * per
        assert abs(ans - expect) < 1e-9, (stem, ans)
        rat = ""
        if lb is not None:
            raw = lb / 2.2
            assert abs(lb_to_kg(lb) - kg) < 1e-9
            rat += f"<p><b>Fix:</b> {fmt(lb)} lb ÷ 2.2 = {shown4(raw)} kg.</p>"
        rat += (f"<p><b>Find:</b> weight = {fmt(kg)} kg, {which} dose per kg = {fmt(per)} {unit}.</p>"
                f"<p><b>Plug:</b> {fmt(kg)} × {fmt(per)} = {fmt(ans)}</p><p><b>Check:</b> {check}</p><p><b>{fmt(ans)} {unit}.</b></p>")
        bank.num(stem, ans, unit, rat)

    A = "acetaminophen: 10 to 15 mg/kg for each dose"
    rq(f"A child weighs <strong>24 kg</strong>. Reference: <strong>{A}</strong>. What is the <strong>lowest</strong> safe dose in mg?", 24, 10, "mg", 240, "low",
       "Use the low end of the range for the lowest safe dose.")
    rq(f"A child weighs <strong>24 kg</strong>. Reference: <strong>{A}</strong>. What is the <strong>highest</strong> safe dose in mg?", 24, 15, "mg", 360, "high",
       "Use the high end of the range for the highest safe dose. So the safe range for this child is 240 to 360 mg for each dose.")
    rq("An infant weighs <strong>8.5 kg</strong>. Reference: <strong>ibuprofen: 5 to 10 mg/kg for each dose</strong>. What is the <strong>highest</strong> safe dose in mg?", 8.5, 10, "mg", 85, "high",
       "Type the decimal point carefully: 8.5, not 85.")
    rq(f"A child weighs <strong>33 lb</strong>. Reference: <strong>{A}</strong>. What is the <strong>highest</strong> safe dose in mg?", 15, 15, "mg", 225, "high",
       "The weight had to be changed to kg first.", lb=33)
    AM = "cephalexin: 25 to 50 mg/kg/day, in divided doses"
    rq(f"A child weighs <strong>18 kg</strong>. Reference: <strong>{AM}</strong>. What is the <strong>lowest</strong> safe amount for the whole day, in mg?", 18, 25, "mg", 450, "low",
       "This range is for the whole day, so the answer is a daily total.")
    rq(f"A child weighs <strong>18 kg</strong>. Reference: <strong>{AM}</strong>. What is the <strong>highest</strong> safe amount for the whole day, in mg?", 18, 50, "mg", 900, "high",
       "This range is for the whole day. So the safe range for this child is 450 to 900 mg a day.")
    assert fmt(400 * 3) == "1200"
    bank.num("Order: <strong>amoxicillin 400 mg PO every 8 hours</strong>. How many mg is that for the whole day?", 1200, "mg",
             "<p><b>Find:</b> each dose = 400 mg. Every 8 hours is 3 doses in a day (24 ÷ 8 = 3).</p><p><b>Plug:</b> 400 × 3 = 1200</p><p><b>Check:</b> A daily total is bigger than one dose when the drug is given more than once a day.</p><p><b>1200 mg for the whole day.</b></p>")
    assert 300 * 2 + 1000 + 650 == 2250 and 4000 - 2250 == 1750
    bank.num("Reference for an adult: <strong>acetaminophen, no more than 4000 mg in 24 hours</strong>, from all products. In the last 24 hours the MAR shows <strong>1000 mg</strong>, then <strong>650 mg</strong>, then <strong>2 acetaminophen-codeine tablets with 300 mg of acetaminophen in each</strong>. How many more mg of acetaminophen may the patient have before the 24 hours are up?", 1750, "mg",
             "<p><b>Find:</b> maximum = 4000 mg. Doses so far: 1000 mg, 650 mg and 2 tablets of 300 mg.</p>"
             "<p><b>Plug:</b> type the × first: 300 × 2 + 1000 + 650 = 2250. Then 4000 − 2250 = 1750</p>"
             "<p><b>Check:</b> 2250 + 1750 = 4000. Every product was counted, including the combination tablets.</p><p><b>1750 mg more.</b></p>")
    rq("A child weighs <strong>25 kg</strong>. Reference: <strong>ceftriaxone: 50 to 75 mg/kg/day, once a day</strong>. Once a day means the whole day’s amount is one dose. What is the <strong>highest</strong> safe dose in mg?", 25, 75, "mg", 1875, "high",
       "It is given once a day, so the daily amount is the dose.")
    assert (19 * 10, 19 * 15) == (190, 285) and 120 < 190
    bank.mc(f"A child weighs <strong>19 kg</strong>. Reference: <strong>{A}</strong>. Order: <strong>acetaminophen 120 mg PO every 6 hours as needed for fever</strong>. What do you do?",
            ["Give it. A dose that is a little low cannot harm the child.",
             "Give 190 mg instead, because it is the lowest safe dose.",
             "Recheck. Then call the prescriber before you give it.",
             "Give it. If the fever does not come down, then tell the prescriber."], "c",
            "<strong>C is correct.</strong> Lowest: 19 × 10 = 190 mg. Highest: 19 × 15 = 285 mg. The order, 120 mg, is below the range. It may not work. Recheck the weight and your math, then check with the prescriber. <strong>A is incorrect:</strong> a dose that is too low may not bring the fever down. <strong>B is incorrect:</strong> never change a dose yourself. <strong>D is incorrect:</strong> check before you give it, not after. Waiting to see if it works delays the right dose.")
    assert (15 * 5, 15 * 10) == (75, 150)
    bank.mc("A child weighs <strong>15 kg</strong>. Reference: <strong>ibuprofen: 5 to 10 mg/kg for each dose</strong>. Order: <strong>ibuprofen 250 mg PO every 8 hours</strong>. What do you do?",
            ["Do not give it. Recheck, then contact the prescriber.",
             "Give it. The prescriber has already checked the dose.",
             "Give 150 mg instead, since that is the highest safe dose.",
             "Do not give it. Chart it as held and tell the next shift."], "a",
            "<strong>A is correct.</strong> Lowest: 15 × 5 = 75 mg. Highest: 15 × 10 = 150 mg. The order, 250 mg, is above the range. Do not give it. Recheck the weight and your math, then contact the prescriber. <strong>B is incorrect:</strong> it gives a dose above the safe range. A prescriber can make a mistake too. <strong>C is incorrect:</strong> a nurse cannot change the dose. Only the prescriber can. <strong>D is incorrect:</strong> holding the dose is right. But tell the prescriber now, so the child can get a safe dose. Passing it to the next shift delays care.")
    assert (18 * 25, 18 * 50, 200 * 4, 200 * 6, 24 // 6) == (450, 900, 800, 1200, 4)
    bank.mc(f"A child weighs <strong>18 kg</strong>. Reference: <strong>{AM}</strong>. Order: <strong>cephalexin 200 mg PO every 6 hours</strong>. Is the order safe?",
            ["No. 200 mg is below the lowest safe amount of 450 mg.",
             "Yes. 800 mg a day is between 450 mg and 900 mg a day.",
             "No. 800 mg a day is above the highest safe amount.",
             "No. 1200 mg a day is above the highest safe amount."], "b",
            "<strong>B is correct.</strong> The range is for the whole day: 450 to 900 mg. So the order must be turned into a daily total: 200 × 4 = 800 mg. That is in between. <strong>A is incorrect:</strong> it compares one dose to a daily range. <strong>C is incorrect:</strong> 800 is less than 900. <strong>D is incorrect:</strong> every 6 hours is 4 doses a day (24 ÷ 6 = 4), not 6. The daily total is 800 mg, not 1200 mg.")
    assert (84 * 10, 84 * 15) == (840, 1260)
    bank.mc("A teenager weighs <strong>84 kg</strong>. Reference: <strong>acetaminophen: 10 to 15 mg/kg for each dose, never more than 1000 mg for each dose</strong>. Order: <strong>acetaminophen 1260 mg PO every 6 hours</strong>. Is the order safe?",
            ["Yes. It is exactly the highest safe dose for 84 kg.",
             "Yes. The 1000 mg limit is for adults, not teenagers.",
             "No. It is above the highest safe dose of 15 mg/kg.",
             "No. It is over the maximum of 1000 mg for each dose."], "d",
            "<strong>D is correct.</strong> By weight the range is 840 to 1260 mg. But the reference also sets a maximum of 1000 mg for each dose, and 1260 mg is over it. The maximum always wins. Do not give it. Contact the prescriber. <strong>A is incorrect:</strong> it ignores the maximum. <strong>B is incorrect:</strong> the reference sets the 1000 mg limit for this teenager too. <strong>C is incorrect:</strong> 84 × 15 = 1260, so by weight it is at the top of the range, not above it.")

    outcomes = f"""<h2>What You Will Be Able To Do</h2>
<p>When you finish this chapter and its practice questions, you will be able to:</p>
<ol class="steps">
<li><strong>Find</strong> a child’s weight in kg and the safe range in a drug reference.</li>
<li><strong>Plug</strong> them into the formula to get the lowest and highest safe dose.</li>
<li><strong>Check</strong> whether the ordered dose is in between.</li>
<li>Know what to do when it is not.</li>
<li>Add every dose from the last 24 hours to check a maximum for the whole day.</li>
</ol>
<p>You need the weight formula from {ch_link(8)}.</p>"""

    s91 = f"""<h2>9.1 What a Safe-Dose Range Is</h2>
<p>Children come in every size. A dose that is right for a 30 kg child is far too much for a 6 kg baby. So children’s doses are based on weight.</p>
<p>A drug reference gives a <strong>safe-dose range</strong>: the least and the most that should be given for each kilogram.</p>
<div class="sm-one">{card("The reference says", "acetaminophen: 10 to 15 mg/kg for each dose")}</div>
<p>Before you give a medication to a child, you work out the safe range for that child. Then you check that the order is inside it.</p>
<p class="sm-say">The prescriber orders the dose. You check it before it reaches the child.</p>
{box("scope-in-practice", "Which reference?", "<p>Use the pediatric drug reference your agency provides, for the right drug, the right route and the child’s age. Never use a range from memory.</p><p>The ranges in this chapter are examples for practising the math.</p>")}"""

    assert (20 * 10, 20 * 15) == (200, 300)
    ex1 = ex("ex1", 1, "The order is inside the range", "Work out the lowest and the highest. Then compare.", [
        ("Find", "<p>Weight = 20 kg</p><p>Low dose per kg = 10 mg</p><p>High dose per kg = 15 mg</p><p>Ordered dose = 250 mg</p>"),
        ("Plug", "<p>Lowest safe dose:</p>" + keys(["20", "×", "10"], "200 mg") + "<p>Highest safe dose:</p>" + keys(["20", "×", "15"], "300 mg")),
        ("Check", "<p>The safe range for this child is 200 to 300 mg.</p><p>The order is 250 mg. That is in between.</p>"),
        ("Answer", give("The order is safe.")),
    ], cards=trio("acetaminophen 250 mg PO every 6 hours as needed for pain or fever", "20 kg", "acetaminophen: 10 to 15 mg/kg for each dose"))
    s92 = f"""<h2>9.2 Find, Plug, Check</h2>
{RFORM}
<ol class="steps">
<li><strong>Find.</strong> Find the weight in kg. Find the low and high dose per kg in the reference. Find the dose on the order.</li>
<li><strong>Plug.</strong> Type kg × low. Then type kg × high.</li>
<li><strong>Check.</strong> Is the order between the two answers? Then ask the survival questions in <a href="#s9-4">9.4</a>.</li>
</ol>
{ex1}
<p>A safe order still has to be turned into tablets or mL. That is the one formula from Chapters 4 and 5.</p>"""

    assert (12 * 5, 12 * 10) == (60, 120)
    ex2 = ex("ex2", 2, "The order is too high", "This is the reason you check.", [
        ("Find", "<p>Weight = 12 kg</p><p>Low dose per kg = 5 mg</p><p>High dose per kg = 10 mg</p><p>Ordered dose = 200 mg</p>"),
        ("Plug", "<p>Lowest safe dose:</p>" + keys(["12", "×", "5"], "60 mg") + "<p>Highest safe dose:</p>" + keys(["12", "×", "10"], "120 mg")),
        ("Check", "<p>The safe range for this child is 60 to 120 mg.</p><p>The order is 200 mg. That is above the range.</p>"),
        ("Answer", "<p>" + '<span class="sm-stop">Not safe. Do not give it. Contact the prescriber.</span></p>'),
    ], cards=trio("ibuprofen 200 mg PO every 8 hours", "12 kg", "ibuprofen: 5 to 10 mg/kg for each dose"))
    assert lb_to_kg(33) == 15 and (15 * 25, 15 * 50, 150 * 4) == (375, 750, 600)
    ex3 = ex("ex3", 3, "A range for the whole day", "The reference says /kg/day. Compare a daily total to a daily range.", [
        ("Fix", "<p>The weight is in lb. Change it to kg.</p>" + keys(["33", "÷", "2.2"], "15") + "<p>Weight = 15 kg</p>"),
        ("Find", "<p>Low dose per kg = 25 mg, for the whole day</p><p>High dose per kg = 50 mg, for the whole day</p><p>Ordered dose = 150 mg, every 6 hours. That is 4 doses in a day.</p>"),
        ("Plug", "<p>Lowest safe amount for the day:</p>" + keys(["15", "×", "25"], "375 mg") + "<p>Highest safe amount for the day:</p>" + keys(["15", "×", "50"], "750 mg") +
         "<p>The order for the whole day:</p>" + keys(["150", "×", "4"], "600 mg")),
        ("Check", "<p>The safe range is 375 to 750 mg a day.</p><p>The order adds up to 600 mg a day. That is in between.</p>"),
        ("Answer", give("The order is safe.")),
    ], cards=trio("cephalexin 150 mg PO every 6 hours", "33 lb", "cephalexin: 25 to 50 mg/kg/day, in divided doses"))
    assert (72 * 10, 72 * 15) == (720, 1080)
    ex4 = ex("ex4", 4, "A maximum dose", "Some references add a limit that applies to everyone, whatever they weigh.", [
        ("Find", "<p>Weight = 72 kg</p><p>Low dose per kg = 10 mg</p><p>High dose per kg = 15 mg</p><p>Maximum = 1000 mg for each dose</p><p>Ordered dose = 1080 mg</p>"),
        ("Plug", "<p>Lowest safe dose:</p>" + keys(["72", "×", "10"], "720 mg") + "<p>Highest safe dose:</p>" + keys(["72", "×", "15"], "1080 mg")),
        ("Check", "<p>By weight, the range is 720 to 1080 mg. The order is inside it.</p><p>But 1080 mg is more than the maximum of 1000 mg. The maximum always wins.</p>"),
        ("Answer", "<p>" + '<span class="sm-stop">Not safe. Do not give it. Contact the prescriber.</span></p>'),
    ], cards=trio("acetaminophen 1080 mg PO every 6 hours", "72 kg", "acetaminophen: 10 to 15 mg/kg for each dose<br>Never more than 1000 mg for each dose", who="teenager"))
    assert (16 * 15, 16 * 75, 240 * 6, 240 * 4, 1200 // 240) == (240, 1200, 1440, 960, 5)
    assert (300 * 2 + 1000 + 1000, 2600 + 1000, 4000 - 3600, 6 * 1000) == (2600, 3600, 400, 6000)
    ex5 = ex("ex5", 5, "An adult’s maximum for the whole day", "It is 2000 (8 at night). The patient has pain and asks for a dose.", [
        ("Find", "<p>Dose you plan to give = 1000 mg</p><p>Maximum for the day = 4000 mg</p><p>The tablets: 300 mg each, 2 tablets</p>"),
        ("Plug", "<p>Already given. Do the tablets first:</p>" + keys(["300", "×", "2", "+", "1000", "+", "1000"], "2600 mg") + "<p>With the dose you plan to give now:</p>" + keys(["2600", "+", "1000"], "3600 mg")),
        ("Check", "<p><strong>Total:</strong> 3600 mg is under 4000 mg.</p><p><strong>Time:</strong> the last dose was at 1600. That is 4 hours ago, as the order says.</p>"),
        ("Answer", give("Both checks pass. You may give it.") + "<p>What is left: 4000 − 3600 = 400 mg. That is all until 0600 tomorrow, when this morning’s 0600 dose is 24 hours old.</p><p>Every 4 hours could add up to 6 × 1000 = 6000 mg a day. Ask the prescriber to add a daily maximum to the order.</p>"),
    ], cards=f'<div class="sm-pair">{card("The order says", "acetaminophen 1000 mg PO every 4 hours as needed for pain")}{card("The MAR says", "0600: acetaminophen 1000 mg<br>1200: acetaminophen 1000 mg<br>1600: 2 acetaminophen-codeine tablets (300 mg of acetaminophen in each)")}</div><p>The reference says no more than 4000 mg in 24 hours.</p>')
    ex6 = ex("ex6", 6, "A child’s maximum for the whole day", "Each dose is safe. Are all the doses together safe?", [
        ("Find", "<p>Weight = 16 kg</p><p>Ordered dose = 240 mg</p><p>Maximum for the day, per kg = 75 mg</p><p>Doses given in the last 24 hours = 4</p><p>Last dose: 5 hours ago</p>"),
        ("Plug", "<p>Highest safe dose:</p>" + keys(["16", "×", "15"], "240 mg") + "<p>Highest safe amount for the day:</p>" + keys(["16", "×", "75"], "1200 mg") +
         "<p>Already given:</p>" + keys(["240", "×", "4"], "960 mg") + "<p>With the dose you plan to give now:</p>" + keys(["960", "+", "240"], "1200 mg")),
        ("Check", "<p>One dose of 240 mg is not above the range. The total is 1200 mg, which is the maximum and not over it. It is the fifth dose, and the reference allows five.</p><p><strong>Time:</strong> the last dose was 5 hours ago. The order says every 4 hours, so it is not too soon.</p><p>Every 4 hours is 6 times a day: 240 × 6 = 1440 mg. That is over the maximum. So this order can be safe for one dose and still not be safe for the whole day.</p>"),
        ("Answer", give("Give this dose. Then no more until the first dose is 24 hours old.") + "<p>Ask the prescriber to add the daily maximum to the order. Tell the family too, so nobody gives a sixth dose at home.</p>"),
    ], cards=trio("acetaminophen 240 mg PO every 4 hours as needed for fever", "16 kg", "acetaminophen: 10 to 15 mg/kg for each dose<br>No more than 5 doses, and no more than 75 mg/kg, in 24 hours"))
    s93 = f"""<h2>9.3 Worked Examples</h2>
<p>Press the keys as you read.</p>
<p class="sm-next">Figure 9.1 shows Examples 1 and 2 on a number line.</p>
{beside(ex2, fig("fig_ch09_range", "Figure 9.1", "Examples 1 and 2: work out the lowest and highest safe dose, then see where the order falls.",
     "Two number lines. First: a 20 kg child, reference 10 to 15 mg/kg each dose. 20 × 10 = 200 and 20 × 15 = 300, so the safe range is 200 to 300 mg, shaded green on a line from 0 to 400 mg. The order, 250 mg, is marked inside the range: safe. Second: a 12 kg child, reference 5 to 10 mg/kg each dose. 12 × 5 = 60 and 12 × 10 = 120, so the safe range is 60 to 120 mg on a line from 0 to 240 mg. The order, 200 mg, is marked above the range, in the red part: do not give it."))}
{ex3}{ex4}
<h3>A maximum for the whole day</h3>
<div class="sm-wrap">
{fig("fig_ch09_day", "Figure 9.2", "Example 5: the total climbs with every dose, from every product.",
     "A staircase of bars from 0600 to 2000. After the 0600 dose the total is 1000 mg. After 1200 it is 2000 mg. After the two tablets at 1600 it is 2600 mg. With the dose at 2000 it is 3600 mg. A red line across the top is the maximum for 24 hours, 4000 mg. 400 mg is left.")}
<p>Some drugs also have a maximum for the whole day, for adults too. Acetaminophen is the one you will meet most. It is also in some products that have two drugs in one, such as acetaminophen with codeine.</p>
<p>Before each as-needed dose, do two checks.</p>
<ol class="steps">
<li><strong>Total.</strong> Read the medication administration record (MAR). Add every dose from the last 24 hours, from every product. Then add the dose you plan to give. The total must not be over the maximum.</li>
<li><strong>Time.</strong> Look at the last dose of any product with that drug in it. The time since then must be at least as long as the order says.</li>
</ol>
<p>Figure 9.2 shows the total for the patient in Example 5.</p>
</div>
{ex5}
{box("canadian-context", "Acetaminophen limits in Canada", f"<p>Health Canada says adults, and children aged 12 and older, should not have more than 4000 mg in a day from all products ({APAP}). For children under 12, its dosing tables allow one dose every 4 to 6 hours, and no more than 5 doses in 24 hours ({APAP_KIDS}). A patient with liver disease, a low body weight or heavy alcohol use may need a lower limit. Ask the prescriber or pharmacy.</p>")}
{ex6}
{box("clinical-judgment", "Too low matters too", "<p>A dose below the range is not dangerous in the same way, but it may not work. An infection may not clear. Pain may not get better.</p><p>If the order is below the range, recheck the weight and your math. Then check with the prescriber before you give it.</p>")}"""

    s94 = f"""<h2>9.4 Survival Checks</h2>
<p>Ask these five questions every time you give a weight-based medication to a child.</p>
{checks([
    ("Is the weight in kg, and is it recent?", ["Children grow fast. Use the newest measured weight. If it is in pounds, divide by 2.2 first. If it is charted in kg, use it exactly as charted."]),
    ("Is the range per dose or per day?", ["Compare like with like. A range for each dose is compared to one dose. A range for the whole day is compared to the daily total: dose × doses in a day."]),
    ("Is the order between low and high?", ["A dose equal to the lowest or highest number is inside the range. Above the range: do not give it. Below the range: check before you give it."]),
    ("Is there a maximum?", ["The reference may give a maximum dose. The order must not be over it. This is true even when the weight formula gives a bigger dose.", "Some drugs have a maximum for the whole day. For these, add every dose from the last 24 hours, from every product. Then add the dose you plan to give. Also check the time since the last dose."]),
    ("Is it the right reference?", ["Right drug. Right route. Right age group. Ranges are different for newborns, and different by mouth and by injection."]),
])}
{box("clinical-safety", "When the order is outside the range", "<ol><li>Do not give the medication.</li><li>Check the weight. Do the math again.</li><li>Contact the prescriber and explain what you found.</li><li>Record what happened as your agency’s policy says.</li></ol><p>Questioning an order that looks unsafe is part of your job. It is never rude.</p>")}"""

    units = "".join(f"<option>{u}</option>" for u in ["mg", "mcg", "g", "units"])
    s95 = f"""<h2>9.5 Range It</h2>
<p>Type the weight, the range from the reference and the dose that was ordered. The tool works out the safe range and tells you where the order falls.</p>
<p class="note">This is a practice tool for learning. Do not use it for patient care.</p>
<form class="plug" id="rangeit" novalidate aria-label="Range It practice tool">
<div class="row"><label for="gW">Weight<small>From the chart</small></label>
<input id="gW" type="text" inputmode="decimal" autocomplete="off"><select id="gWu" aria-label="Unit of weight"><option>kg</option><option>lb</option></select></div>
<div class="row"><label for="gLo">Low dose per kg<small>From the reference</small></label>
<input id="gLo" type="text" inputmode="decimal" autocomplete="off"><select id="gU" aria-label="Unit of the doses">{units}</select></div>
<div class="row one"><label for="gHi">High dose per kg<small>From the reference, in the same unit</small></label>
<input id="gHi" type="text" inputmode="decimal" autocomplete="off"></div>
<div class="row one"><label for="gPer">The range is for</label>
<select id="gPer"><option value="dose">each dose</option><option value="day">the whole day</option></select></div>
<div class="row one"><label for="gO">Dose ordered, each time<small>From the order, in the same unit</small></label>
<input id="gO" type="text" inputmode="decimal" autocomplete="off"></div>
<div class="row one" id="gNrow"><label for="gN">Doses in a day<small>Every 8 hours is 3. Every 6 hours is 4.</small></label>
<input id="gN" type="text" inputmode="numeric" autocomplete="off"></div>
<div class="row one"><label for="gMax">Maximum, if the reference gives one<small>Leave empty if there is none</small></label>
<input id="gMax" type="text" inputmode="decimal" autocomplete="off"></div>
<div class="qactions"><button class="btn" type="submit">Range it</button><button class="btn alt" type="button" id="gClear">Clear</button></div>
<div class="out" aria-live="polite"></div>
</form>
<h3>Numbers to try</h3>
<ul>
<li>20 kg. Range 10 to 15 mg for each dose. Ordered 250 mg.</li>
<li>12 kg. Range 5 to 10 mg for each dose. Ordered 200 mg.</li>
<li>33 lb. Range 25 to 50 mg for the whole day. Ordered 150 mg, 4 doses in a day.</li>
<li>72 kg. Range 10 to 15 mg for each dose. Ordered 1080 mg. Maximum 1000.</li>
</ul>"""

    summary = f"""<h2>Survival Card</h2>
<p>The whole chapter on one screen. Take a screenshot.</p>
<div class="sm-card2">
<h3>The formula</h3>
{RFORM}
<h3>The five survival checks</h3>
<ol><li>Is the weight in kg, and is it recent?</li><li>Is the range per dose or per day? Compare like with like.</li><li>Is the order between low and high?</li><li>Is there a maximum? The maximum always wins.</li><li>Is it the right reference? Right drug, route and age.</li></ol>
<h3>Red flags</h3>
<ul><li>A child’s dose outside the safe range, or over the maximum.</li></ul>
<p class="sm-say">A red flag means: Stop. Recheck. Ask.</p>
</div>
{next_row(N)}"""

    practice = """<p>Use your calculator. Change pounds to kg first, and round to one decimal place. Use a weight charted in kg exactly as it is. Every question shows the full solution.</p>
<p>Questions 10 to 13 ask whether an order is safe, and what to do if it is not.</p>"""


    terms = [
        {"t": "safe-dose range", "d": "The lowest and highest dose for each kg of body weight, per dose or per day, as listed in a drug reference."},
        {"t": "lowest safe dose", "d": "The smallest safe dose for this patient: weight in kg × the low end of the range."},
        {"t": "highest safe dose", "d": "The most this patient may get: weight in kg × the high end of the safe-dose range. If the reference gives a maximum dose, the maximum wins. The dose must never be over it."},
        {"t": "maximum dose", "d": "The most drug the patient may get in one dose or in one day, no matter how much they weigh. If the reference gives one, the order must not be over it."},
        {"t": "drug reference", "d": "An approved source of dosing information, such as a pediatric dosing handbook or a product monograph."},
        {"t": "per dose", "d": "For each time the drug is given. A per-dose amount is given each time, or compared with one dose."},
        {"t": "per day", "d": "For the whole 24 hours. A per-day amount is split into the day’s doses, or compared with the daily total."},
        {"t": "daily total", "d": "All of a drug given in 24 hours, from every product. For one regular order, it is one dose × the number of doses in a day. For insulin, add every kind."},
        {"t": "pediatric", "d": "To do with the health care of infants, children and teenagers."},
        {"t": "kilogram (kg)", "d": "The unit used for body weight. 1 kg is 1000 g, or about 2.2 lb."},
        {"t": "dose per kg", "d": "The amount of drug ordered for each kilogram of body weight, such as 15 mg/kg."},
        {"t": "mg/kg", "d": "Milligrams for each kilogram of body weight."},
    ]
    pages = [
        ("s9-1", "9.1 What a Safe-Dose Range Is", "text", s91),
        ("s9-2", "9.2 Find, Plug, Check", "text", s92),
        ("s9-3", "9.3 Worked Examples", "text", s93),
        ("s9-4", "9.4 Survival Checks", "text", s94),
        ("range-it", "9.5 Range It", "text", s95),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    doc = shell.chapter(N, "Chapter 9 of Survival Math: A Canadian Open Text. Pediatric safe-dose ranges: weight in kg × the low and high dose per kg, and checking that an ordered dose falls in between.",
                        ["Children’s doses are based on weight. Before you give one, you check that the order is inside the safe range for that child.",
                         "The formula is the weight formula, used twice: once for the low end and once for the high end."],
                        pages, bank, terms, outcomes=outcomes, tool={"id": "range-it", "label": "Range It"}, search_hint="e.g. maximum, per day")
    return FILES[N], doc, bank
