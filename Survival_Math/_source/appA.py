"""Appendix A (RN): titrated infusions, IV insulin and maintenance fluids for children. On the web and in the PDF."""
from lib import *

N = "A"
RN = ' <span class="badge rn">RN</span>'
F_C = sform("Step 1: the concentration", ["mg in the bag × 1000 ÷ mL in the bag = mcg in each mL"], "mg × 1000 ÷ mL = mcg/mL")
F_R = sform("Step 2: the rate", ["Weight in kg × Dose × 60 ÷ Concentration = mL/h"], "kg × mcg/kg/min × 60 ÷ mcg/mL = mL/h")
F_BACK = sform("Check it backwards", ["mL/h × Concentration ÷ 60 ÷ Weight in kg = Dose"], "mL/h × mcg/mL ÷ 60 ÷ kg = mcg/kg/min")


def conc(mg, ml):
    return mg * 1000 / ml


def rate(kg, dose, c):
    raw = kg * dose * 60 / c
    ans, rl = pump_round(raw)
    return raw, ans, rl


def maint(kg):
    """Maintenance fluid for 24 hours (mL): 100, 50 and 20 mL/kg (NICE NG29; the Holliday-Segar formula)."""
    return round(100 * min(kg, 10) + 50 * max(0, min(kg, 20) - 10) + 20 * max(0, kg - 20), 9)


F_BSA = sform("Body surface area (BSA)", ["square root of (Height in cm × Weight in kg ÷ 3600) = BSA\u00a0in\u00a0m²"])
F_M2 = sform("The dose", ["BSA in m² × Dose for each m² = Dose"], "m² × mg/m² = mg")


def bsa(cm, kg):
    """Body surface area by the Mosteller formula, to two decimal places (BC Cancer, 2025). Returns (inside the root, the root, rounded)."""
    inside = cm * kg / 3600
    return inside, inside ** .5, rnd(inside ** .5, 2)


def two(a, b):
    return f'<div class="sm-pair">{card("The order says", a)}{card("The bag says", b)}</div>'


def build(shell):
    bank = Bank()

    def cq(drug, mg, ml, expect):
        c = conc(mg, ml)
        assert abs(c - expect) < 1e-9
        bank.num(f"Bag: <strong>{drug} {fmt(mg)} mg in {fmt(ml)} mL</strong>. What is the concentration in mcg/mL?", c, "mcg/mL",
                 f"<p><b>Find:</b> drug in the bag = {fmt(mg)} mg, volume = {fmt(ml)} mL.</p><p><b>Plug:</b> {fmt(mg)} × 1000 ÷ {fmt(ml)} = {fmt(c)}</p><p><b>Check:</b> The × 1000 changes mg into mcg, to match the order.</p><p><b>{fmt(c)} mcg in each mL.</b></p>", tag="RN")

    def rq(order, bag, kg, dose, c, expect, check, lb=None):
        raw, ans, rl = rate(kg, dose, c)
        assert abs(ans - expect) < 1e-9, (order, raw, ans)
        rat = ""
        if lb is not None:
            assert abs(lb_to_kg(lb) - kg) < 1e-9
            rat += f"<p><b>Fix:</b> {fmt(lb)} lb ÷ 2.2 = {shown4(lb / 2.2)} kg.</p>"
        rat += (f"<p><b>Find:</b> weight = {fmt(kg)} kg, dose = {fmt(dose)} mcg/kg/min, concentration = {big(c)} mcg/mL.</p>"
                f"<p><b>Plug:</b> {fmt(kg)} × {fmt(dose)} × 60 ÷ {fmt(c)} = {shown4(raw)}</p>" + (f"<p><b>Round:</b> {rl}</p>" if rl else "")
                + f"<p><b>Check:</b> {check} Backwards: {fmt(ans)} × {fmt(c)} ÷ 60 ÷ {fmt(kg)} = {shown4(ans * c / 60 / kg)} mcg/kg/min.{' Rounding the rate moves it a little.' if rl else ''}</p><p><b>Set the pump to {fmt(ans)} mL/h.</b></p>")
        wt = f"{fmt(lb)} lb" if lb is not None else f"{fmt(kg)} kg"
        bank.num(f"A patient weighs <strong>{wt}</strong>. Order: <strong>{order}</strong>. Bag: <strong>{bag}</strong>. What rate will you set on the pump, in mL/h?", ans, "mL/h", rat, tag="RN", raw=raw)

    DOPA, DOBU = "dopamine 400 mg in 250 mL (1600 mcg/mL)", "dobutamine 500 mg in 250 mL (2000 mcg/mL)"
    cq("dopamine", 800, 250, 3200)
    cq("dobutamine", 1000, 250, 4000)
    OK = "The weight is in kg and the formula has its × 60."
    rq("dopamine 5 mcg/kg/min IV", DOPA, 80, 5, 1600, 15, OK)
    rq("dopamine 10 mcg/kg/min IV", DOPA, 65, 10, 1600, 24, OK)
    rq("dobutamine 2.5 mcg/kg/min IV", DOBU, 90, 2.5, 2000, 7, OK)
    assert conc(50, 500) == 100 and conc(1000, 100) == 10000 and conc(4, 250) == 16
    rq("nitroprusside 1 mcg/kg/min IV", "nitroprusside 50 mg in 500 mL (100 mcg/mL)", 72, 1, 100, 43, OK)
    rq("propofol 30 mcg/kg/min IV", "propofol 1000 mg in 100 mL (10 000 mcg/mL)", 70, 30, 10000, 13, OK + " Type 10000 with no space.")
    rq("dopamine 3 mcg/kg/min IV", DOPA, 90, 3, 1600, 10, "The weight had to be changed to kg first.", lb=198)
    back = 18 * 1600 / 60 / 80
    assert fmt(back) == "6"
    bank.num(f"A patient weighs <strong>80 kg</strong>. A dopamine infusion is running at <strong>18 mL/h</strong>. Bag: <strong>{DOPA}</strong>. What dose is the patient getting, in mcg/kg/min?", 6, "mcg/kg/min",
             "<p><b>Find:</b> rate = 18 mL/h, concentration = 1600 mcg/mL, weight = 80 kg.</p><p><b>Plug:</b> 18 × 1600 ÷ 60 ÷ 80 = 6</p><p><b>Check:</b> Go back the other way: 80 × 6 × 60 ÷ 1600 = 18 mL/h. That matches the pump.</p><p><b>6 mcg/kg/min.</b></p>", tag="RN")
    rq("norepinephrine 0.1 mcg/kg/min IV", "norepinephrine 4 mg in 250 mL (16 mcg/mL)", 80, 0.1, 16, 30, OK + " Type the decimal point carefully: 0.1, not 1.")
    assert shown4(95 * 6 / 1600) == "0.35625" and shown4(95 * 6 * 60 / 1600) == "21.375" and fmt(rnd(95 * 6 * 60 / 1600, 0)) == "21"
    bank.mc(f"A patient weighs <strong>95 kg</strong>. Order: <strong>dopamine 6 mcg/kg/min IV</strong>. Bag: <strong>{DOPA}</strong>. A colleague’s calculator shows 0.35625, far too small to set on a pump. What went wrong?",
            ["The × 60 was left out of the formula.",
             "The weight was left in pounds.",
             "The concentration was worked out in mg/mL.",
             "The answer was rounded to a whole number."], "a",
            "<strong>A is correct.</strong> 95 × 6 ÷ 1600 = 0.35625. That is the mL for one minute. The pump needs mL for one hour: 95 × 6 × 60 ÷ 1600 = 21.375, which rounds to 21 mL/h. <strong>B is incorrect:</strong> the weight was given in kg. <strong>C is incorrect:</strong> with mg/mL the answer would be 1000 times bigger, not smaller. <strong>D is incorrect:</strong> 0.35625 has not been rounded at all.", tag="RN")
    b2 = 24 * 1600 / 60 / 80
    assert fmt(b2) == "8" and fmt(30 * 1600 / 60 / 80) == "10" and fmt(36 * 1600 / 60 / 80) == "12"
    bank.mc(f"A patient weighs <strong>80 kg</strong>. Order: <strong>dopamine IV, titrate between 2 and 10 mcg/kg/min to the blood pressure target</strong>. Bag: <strong>{DOPA}</strong>. The pump is running at <strong>36 mL/h</strong>. What does that mean?",
            ["The dose is 8 mcg/kg/min, inside the ordered range.",
             "The dose is 10 mcg/kg/min, at the top of the ordered range.",
             "The dose is 12 mcg/kg/min, above the ordered range.",
             "The dose cannot be worked out from the pump rate."], "c",
            "<strong>C is correct.</strong> Check it backwards: 36 × 1600 ÷ 60 ÷ 80 = 12 mcg/kg/min. The order allows 2 to 10. The infusion is above the ordered range. Assess the patient now and bring the dose back inside the range, as the order and your agency’s policy say. Tell the prescriber now and report it. <strong>A and B are incorrect:</strong> those doses would be 24 mL/h and 30 mL/h. <strong>D is incorrect:</strong> the pump rate, the concentration and the weight are all you need.", tag="RN")

    outcomes = f"""<h2>What You Will Be Able To Do{RN}</h2>
<p>When you finish this appendix and its practice questions, you will be able to:</p>
<ol class="steps">
<li>Work out the <strong>concentration</strong> of a bag in mcg/mL.</li>
<li><strong>Plug</strong> the weight, the dose and the concentration into the formula to get mL/h.</li>
<li><strong>Check backwards</strong> from a pump rate to the dose in mcg/kg/min.</li>
<li>Tell whether a running dose is inside the <strong>ordered range</strong>.</li>
<li>Find the pump rate for <strong>insulin</strong> ordered in units each hour.</li>
<li>Check a child’s <strong>maintenance fluid</strong> rate from the weight.</li>
<li>Find a dose ordered by <strong>body surface area</strong>, in mg/m².</li>
</ol>
<p>You need {ch_link(8)} for weight and {ch_link(13)} for infusions ordered by dose.</p>"""

    s1 = f"""<h2>A.1 What a Titrated Infusion Is{RN}</h2>
<p>Some infusions are adjusted up and down to reach a target, such as a blood pressure. That is <strong>titration</strong>. These infusions are used in critical care, and the patient is watched closely. Many are vasoactive medications: they change the blood pressure or how strongly the heart pumps.</p>
<p>The order gives a dose for each kilogram, for each minute.</p>
<div class="sm-one">{card("The order says", "dopamine IV, start at 5 mcg/kg/min. Titrate between 2 and 10 mcg/kg/min to the blood pressure target.")}</div>
<p class="sm-say">Read mcg/kg/min as “micrograms, for each kilogram, each minute”.</p>
<p>Some agencies order these drugs in mcg/min, with no weight. For those, use Chapter 13, Example 8, not this appendix.</p>
<p>Three things have to come together: the weight, the dose and the strength of the bag. So titration has two steps. It builds on {ch_link(8)} for weight and {ch_link(13)} for infusions ordered by dose.</p>
<p>Step 1 finds the concentration of the bag (A.2). Step 2 finds the pump rate (A.3).</p>
{box("scope-in-practice", "Who may titrate?", "<p>Titrating these medications is specialized practice. Who may do it depends on your provincial or territorial regulator, your agency’s policy, your unit and your education. It is usually done by registered nurses with extra critical care education. They follow an order that sets the dose range and the target. Know your role, your agency’s policy and the limits of the order.</p>")}"""

    assert conc(400, 250) == 1600
    s2 = f"""<h2>A.2 Step 1: The Concentration{RN}</h2>
<p>The order is in micrograms. The bag label is usually in milligrams. For a dose in mcg/kg/min, change the bag to mcg, not the order.</p><p>This is the only time in this book you change the bag’s unit. Chapter 13 changes the order to the bag’s unit instead. Both ways give the same rate. Changing the bag’s unit takes fewer steps. So first, find how many micrograms are in each mL of the bag.</p>
{F_C}
{ex("ex1", 1, "The concentration of a bag", "The × 1000 changes mg into mcg.", [
    ("Find", "<p>Drug in the bag = 400 mg</p><p>Volume of the bag = 250 mL</p>"),
    ("Plug", keys(["400", "×", "1000", "÷", "250"], "1600")),
    ("Check", "<p>400 mg is 400 000 mcg. Spread through 250 mL, that is 1600 mcg in each mL.</p><p>Many bags print the concentration on the label. If yours does, check that it matches.</p>"),
    ("Answer", give("The concentration is 1600 mcg/mL.")),
], cards=f'<div class="sm-one">{card("The bag says", "dopamine 400 mg in 250 mL")}</div>')}
<p>The same plug works for any bag (Table A.1).</p>
{table("Table A.1 Example bags and their concentrations", ["The bag says", "Plug", "Concentration"], [
    ["dopamine 400 mg in 250 mL", "400 × 1000 ÷ 250", "1600 mcg/mL"],
    ["dobutamine 500 mg in 250 mL", "500 × 1000 ÷ 250", "2000 mcg/mL"],
    ["nitroprusside 50 mg in 500 mL", "50 × 1000 ÷ 500", "100 mcg/mL"],
    ["norepinephrine 4 mg in 250 mL", "4 × 1000 ÷ 250", "16 mcg/mL"],
], row_head=True)}
<p class="note">Bag strengths differ between agencies. Always use the label on the bag in your hand.</p>"""

    raw1, a1, rl1 = rate(70, 5, 1600)
    assert shown4(raw1) == "13.125" and fmt(a1) == "13"
    ex2 = ex("ex2", 2, "From the order to the pump", "Weight, dose and concentration go into one line.", [
        ("Find", "<p>Weight = 70 kg</p><p>Dose = 5 mcg/kg/min</p><p>Concentration = 1600 mcg/mL</p>"),
        ("Plug", keys(["70", "×", "5", "×", "60", "÷", "1600"], "13.125")),
        ("Round", f"<p>{rl1.replace('4 or less, so do not change the last digit you keep', '4 or less: keep 13')}</p><p>13.125 rounds to 13 mL/h.</p>"),
        ("Check", "<p>The weight is in kg. The × 60 is there.</p><p>Check it backwards:</p>" + keys(["13", "×", "1600", "÷", "60", "÷", "70"], shown4(13 * 1600 / 60 / 70)) + "<p>That is 5 mcg/kg/min, apart from the rounding.</p>"),
        ("Answer", give("Set the pump to 13 mL/h.")),
    ], cards=two("dopamine 5 mcg/kg/min IV", "dopamine 400 mg in 250 mL (1600 mcg/mL)") + "<p>The patient weighs 70 kg.</p>")
    s3 = f"""<h2>A.3 Step 2: The Rate{RN}</h2>
{F_R}
<div class="sm-wrap">
{fig("fig_appa_steps", "Figure A.1", "Examples 1 and 2: the bag first, then the pump.",
     "Drawing in two steps. Step 1, how strong is the bag? A bag holds 400 mg in 250 mL. 400 times 1000 divided by 250 equals 1600, so 1 mL holds 1600 mcg. Step 2, how fast must it run? The patient weighs 70 kg and the dose is 5 mcg for each kg each minute. That is 350 mcg each minute. Times 60 is 21 000 mcg each hour. Divided by 1600 is 13.125 mL each hour. Rounded, the pump is set to 13 mL/h.")}
<p>Think about what the patient needs, one step at a time (Figure A.1). How many micrograms each minute? How many each hour? How many mL of this bag is that?</p>
<p>Each part of the formula does one job (Table A.2).</p>
{table("Table A.2 What each part of the formula does", ["Part", "What it does"], [
    ["kg × dose", "Gives the micrograms this patient needs each minute."],
    ["× 60", "Changes each minute into each hour."],
    ["÷ concentration", "Changes micrograms into mL."],
], row_head=True)}
<ol class="steps">
<li><strong>Find.</strong> Find the weight in kg, the dose on the order and the concentration of the bag.</li>
<li><strong>Plug.</strong> Type kg × dose × 60 ÷ concentration = on your calculator. Round to a whole number. Many critical care pumps take one decimal place, or are set by dose. Follow your agency’s policy.</li>
<li><strong>Check.</strong> Check it backwards (<a href="#sA-5">A.5</a> shows how). Then ask the survival questions in <a href="#sA-9">A.9</a>.</li>
</ol>
</div>
{ex2}"""

    raw3, a3, rl3 = rate(80, 5, 2000)
    assert fmt(a3) == "12" and lb_to_kg(176) == 80
    ex3 = ex("ex3", 3, "The weight is in pounds", "Change pounds to kilograms before anything else.", [
        ("Fix", "<p>The weight is in lb. The formula needs kg.</p>" + keys(["176", "÷", "2.2"], "80") + "<p>Weight = 80 kg</p>"),
        ("Find", "<p>Weight = 80 kg</p><p>Dose = 5 mcg/kg/min</p><p>Concentration = 2000 mcg/mL</p>"),
        ("Plug", keys(["80", "×", "5", "×", "60", "÷", "2000"], "12")),
        ("Check", "<p>The weight is in kg now.</p><p>Backwards: 12 × 2000 ÷ 60 ÷ 80 = 5 mcg/kg/min. That matches.</p>"),
        ("Answer", give("Set the pump to 12 mL/h.")),
    ], cards=two("dobutamine 5 mcg/kg/min IV", "dobutamine 500 mg in 250 mL (2000 mcg/mL)") + "<p>The patient weighs 176 lb.</p>")
    raw4, a4, rl4 = rate(60, 0.5, 100)
    assert fmt(a4) == "18"
    ex4 = ex("ex4", 4, "A small dose", "The dose has a decimal point. Type it carefully.", [
        ("Find", "<p>Weight = 60 kg</p><p>Dose = 0.5 mcg/kg/min</p><p>Concentration = 100 mcg/mL</p>"),
        ("Plug", keys(["60", "×", "0.5", "×", "60", "÷", "100"], "18")),
        ("Check", "<p>Look at the screen after you type 0.5. A missed decimal point would make the dose ten times too big.</p><p>Backwards: 18 × 100 ÷ 60 ÷ 60 = 0.5 mcg/kg/min. That matches.</p>"),
        ("Answer", give("Set the pump to 18 mL/h.")),
    ], cards=two("nitroprusside 0.5 mcg/kg/min IV", "nitroprusside 50 mg in 500 mL (100 mcg/mL)") + "<p>The patient weighs 60 kg.</p>")
    assert fmt(12 * 2000 / 60 / 80) == "5" and fmt(18 * 100 / 60 / 60) == "0.5"
    s4 = f"""<h2>A.4 Worked Examples{RN}</h2>
<p>Press the keys as you read.</p>
{ex3}{ex4}"""

    assert fmt(21 * 1600 / 60 / 70) == "8"
    s5 = f"""<h2>A.5 What Dose Is Running?{RN}</h2>
<p>You need to know the dose the patient is getting right now. Check it when you start caring for a patient. Check it when you change a rate. Run the formula backwards.</p>
{F_BACK}
{ex("ex5", 5, "From the pump to the dose", "The pump shows a rate. The order gives a range.", [
    ("Find", "<p>Rate = 21 mL/h</p><p>Concentration = 1600 mcg/mL</p><p>Weight = 70 kg</p>"),
    ("Plug", keys(["21", "×", "1600", "÷", "60", "÷", "70"], "8")),
    ("Check", "<p>The order allows 2 to 10 mcg/kg/min. 8 is inside the range.</p>"),
    ("Answer", give("The patient is getting 8 mcg/kg/min.")),
], cards=two("dopamine IV, titrate between 2 and 10 mcg/kg/min", "dopamine 400 mg in 250 mL (1600 mcg/mL)") + "<p>The patient weighs 70 kg. The pump is running at 21 mL/h.</p>")}
{box("clinical-safety", "The range in the order is a limit", "<p>A titration order sets a lowest and a highest dose. Do not titrate past these limits. If you cannot reach the target inside the range, tell the prescriber. If the running dose is outside the range, bring it back inside, as the order says. Tell the prescriber.</p>")}"""

    assert fmt(82 * 0.1) == "8.2" and fmt(8.2 / 100 * 100) == "8.2"
    ex6 = ex("ex6", 6, "Insulin by the hour", "The order is by weight, for each hour. There is no × 60.", [
        ("Find", "<p>Weight = 82 kg</p><p>Dose = 0.1 units/kg/h</p><p>H = 100 units</p><p>Q = 100 mL</p>"),
        ("Plug", "<p>Work out D, the units for each hour:</p>" + keys(["82", "×", "0.1"], "8.2") + "<p>Then D ÷ H × Q:</p>" + keys(["8.2", "÷", "100", "×", "100"], "8.2")),
        ("Check", "<p>There is 1 unit in each mL, so units each hour and mL/h are the same number. That is only true for this bag strength.</p><p>Look at the screen after you type 0.1. A missed decimal point would give ten times the insulin.</p>"),
        ("Answer", give("Set the pump to 8.2 mL/h.")),
    ], cards=two("insulin regular 0.1 units/kg/h IV", "insulin regular 100 units in 100 mL") + "<p>The patient weighs 82 kg.</p>")
    s6 = f"""<h2>A.6 Insulin by IV Infusion{RN}</h2>
<p>Insulin is given by IV infusion in an emergency such as diabetic ketoacidosis (DKA), and in critical care. Only regular insulin is used in most agencies. The formula is the one from {ch_link(13)}: D ÷ H × Q = mL/h.</p>
<p>In DKA, Diabetes Canada recommends 0.1 units for each kilogram, each hour ({DKA_CITE}).</p>
<p>These rates are small, so many agencies set insulin pumps to one decimal place. In this section, keep one decimal place.</p>
{ex6}
{box("clinical-safety", "Before you start IV insulin", f"<ol><li><strong>Look at the potassium.</strong> Insulin moves potassium into the cells. Diabetes Canada says to wait if it is below 3.3 mmol/L, until it has been replaced ({DKA_CITE}).</li><li><strong>Check the glucose.</strong> Most protocols check it every hour, and change the rate or the IV fluid as it falls.</li><li><strong>Get an independent double check</strong> of the order, the bag, the math and the pump. IV insulin is a high-alert medication.</li></ol>")}
{box("clinical-judgment", "The glucose is normal. Is it time to stop?", "<p>Not always. In DKA the insulin is treating the acid, not only the glucose. The prescriber may add dextrose to the IV fluid and keep the insulin running. Do not stop or slow it without an order or a protocol.</p>")}"""

    assert maint(26) == 1620 and 26 - 20 == 6 and rnd(1620 / 24, 0) == 68 and 4 * 10 + 2 * 10 + 1 * 6 == 66
    ex7 = ex("ex7", 7, "Fluid for one day, then for one hour", "Split the weight into three pieces: 10, 10 and the rest.", [
        ("Find", "<p>Weight = 26 kg</p><p>First 10 kg, next 10 kg, and 6 kg left over</p>"),
        ("Plug", "<p>First 10 kg:</p>" + keys(["10", "×", "100"], "1000 mL") + "<p>Next 10 kg:</p>" + keys(["10", "×", "50"], "500 mL") + "<p>The other 6 kg:</p>" + keys(["6", "×", "20"], "120 mL") +
         "<p>Add them for the day, then divide by 24:</p>" + keys(["1000", "+", "500", "+", "120"], "1620 mL") + keys(["1620", "÷", "24"], "67.5")),
        ("Round", "<p>A pump rate is a whole number here. The next digit is 5, so round up.</p><p>67.5 rounds to 68 mL/h.</p>"),
        ("Check", "<p>The short way: 40 + 20 + 6 = 66 mL/h. The two ways are close but not the same, because 4, 2 and 1 are rounded numbers. Use the one in the order or your agency’s policy.</p>"),
        ("Answer", give("The maintenance rate is 68 mL/h.")),
    ], cards="<p>A child weighs 26 kg and cannot eat or drink. You want to check the ordered rate.</p>")
    s7 = f"""<h2>A.7 Maintenance Fluids for a Child{RN}</h2>
<p>A child who cannot drink needs IV fluid to replace what the body uses in a day. This is <strong>maintenance fluid</strong>. The amount comes from the weight (Table A.3). The prescriber orders the fluid and the rate. You check that the rate makes sense for the child.</p>
{table("Table A.3 Maintenance fluid by weight", ["Weight", "For 24 hours", "The short way, for each hour"], [
    ["Each kg up to 10 kg", "100 mL for each kg", "4 mL for each kg"],
    ["Each kg from 10 to 20 kg", "50 mL for each kg", "2 mL for each kg"],
    ["Each kg above 20 kg", "20 mL for each kg", "1 mL for each kg"],
], row_head=True)}
<p>The 24-hour amounts are used around the world ({NICE_CITE}). The short way is often called the 4-2-1 rule.</p>
{ex7}
{box("canadian-context", "Which fluid?", f"<p>The Canadian Paediatric Society recommends an isotonic fluid, such as D5W in 0.9% sodium chloride, for most children from one month to 18 years old. A fluid with less sodium can make the blood sodium fall to a dangerous level ({CPS_CITE}).</p>")}
{box("clinical-safety", "When this formula is wrong for the child", "<ul><li><strong>Newborns.</strong> Do not use it in the first month of life. They need a different plan.</li><li><strong>Bigger children.</strong> An adult-sized teenager rarely needs more than 2 to 2.5 L a day. Question a rate above about 100 mL/h.</li><li><strong>Heart, kidney or brain illness, or dehydration.</strong> The prescriber may order less, or more.</li></ul><p>Count every IV medication and flush as part of the day’s fluid.</p>")}"""

    i8, r8, b8 = bsa(110, 19)
    assert b8 == .76 and rnd(b8 * 50, 6) == 38 and rnd(38 / 50, 6) == .76
    ex8 = ex("ex8", 8, "A child’s dose by body surface area", "Find the BSA first. Then it works like a dose by weight.", [
        ("BSA", "<p>Height = 110 cm. Weight = 19 kg.</p>" + keys(["110", "×", "19", "÷", "3600"], shown4(i8)) + "<p>Do not clear the screen. Press the square root key.</p>" + keys(["√"], shown4(r8)) + f"<p>Round to two decimal places: {b8} m².</p>"),
        ("Dose", keys([fmt(b8), "×", "50"], "38 mg")),
        ("Volume", "<p>D ÷ H × Q</p>" + keys(["38", "÷", "50", "×", "1"], "0.76")),
        ("Check", "<p>0.76 m² is less than half of an average adult. That makes sense for a small child.</p><p>The dose is smaller than H, so the answer is less than 1 mL.</p>"),
        ("Give", give("Give 0.76 mL.")),
    ], cards=pair("hydrocortisone 50 mg/m² IV now", "hydrocortisone, after mixing: 50 mg/mL"))
    i9, r9, b9 = bsa(170, 68)
    assert b9 == 1.79 and rnd(b9 * 75, 6) == 134.25 and rnd((135 - 134.25) / 134.25 * 100, 1) == .6
    ex9 = ex("ex9", 9, "Checking a chemotherapy dose", "The prescriber has already worked out the dose. You check it.", [
        ("BSA", "<p>Height = 170 cm. Weight = 68 kg.</p>" + keys(["170", "×", "68", "÷", "3600"], shown4(i9)) + keys(["√"], shown4(r9)) + f"<p>Round to two decimal places: {b9} m².</p>"),
        ("Dose", keys([fmt(b9), "×", "75"], "134.25 mg")),
        ("Compare", "<p>The order says 135 mg. Your answer is 134.25 mg. The gap is 0.75 mg.</p>" + keys(["0.75", "÷", "134.25", "×", "100"], shown4(.75 / 134.25 * 100)) + "<p>That is less than 1%.</p>"),
        ("Answer", give("The ordered dose matches the BSA.")),
    ], cards=f'<div class="sm-pair">{card("The order says", "docetaxel 75 mg/m² IV = 135 mg")}{card("The chart says", "Height 170 cm. Weight today 68 kg.")}</div>')
    s8 = f"""<h2>A.8 Doses by Body Surface Area{RN}</h2>
<p>Some doses are not ordered for each kilogram. They are ordered for each square metre of <strong>body surface area</strong>, or BSA. That is the size of the skin, in square metres (m²). It uses the height and the weight.</p>
<p>You will see mg/m² for many chemotherapy drugs, and for some children’s doses.</p>
{F_BSA}
{F_M2}
<p>This is the Mosteller formula. BC Cancer uses it as its standard, with the actual body weight, and rounds the BSA to two decimal places ({BSA_CITE}). Do the same here, before you work out the dose. It is one more exception to “round once, at the end”. In that guide, an average adult is about 1.6 to 1.9 m².</p>
<p>The square root key looks like a check mark with a long roof: <span class="keys one"><kbd class="op">√</kbd></span> On a phone, turn the phone sideways to find it. Some calculators want this key first, and then Ans. Try yours with 9. The answer must be 3.</p>
{ex8}
{box("clinical-safety", "Did you forget the square root?", "<p>Few adults are above 2.5 m². If your BSA is 3.2, press the square root key. A small adult can come out near 2 without it, and that looks normal. So look at your keys every time. If a child’s BSA is close to an adult’s, check that the weight is in kg, not in pounds.</p>")}
{box("scope-in-practice", "Chemotherapy needs special education", f"<p>Only nurses with extra education and their agency’s approval give chemotherapy. Two staff members check the height and the weight. Each one checks alone, without seeing the other’s numbers first. Agencies set how far an ordered dose may be from the calculated dose. BC Cancer allows up to 5% for most drugs ({BSA_CITE}). If the gap is bigger, do not give it. Call the prescriber.</p>")}
{ex9}"""

    s9 = f"""<h2>A.9 Survival Checks{RN}</h2>
<p>These infusions act quickly, and small mistakes matter. Ask these five questions every time.</p>
{checks([
    ("Is the weight in kg, and is it the right weight?", ["Use the weight your agency’s policy says to dose from. If it is in pounds, divide by 2.2 first."]),
    ("Is the concentration right?", ["mg × 1000 ÷ mL = mcg/mL. Compare it to the concentration printed on the bag. The same drug can be mixed in more than one strength."]),
    ("Is the dose for each minute, or for each hour?", ["A dose for each minute (mcg/kg/min) needs × 60. Without it, the rate is sixty times too small. A dose for each hour (units/kg/h) does not."]),
    ("Does it check backwards?", ["mL/h × concentration ÷ 60 ÷ kg must give you the ordered dose. If you rounded the rate, it will be very close, not exact. To be sure the gap is only rounding, check the unrounded rate too. It should match exactly."]),
    ("Is the dose inside the ordered range, and double checked?", ["The order sets the limits. Follow your agency’s double-check policy. A second nurse does an independent double check of the order, the bag, the calculation and the pump."]),
])}
<p><strong>An answer fails a check?</strong> Stop. Do not start or change the infusion on that number. Start again from the order, the weight and the bag label. Still fails? Ask a second nurse, pharmacy or the prescriber.</p>"""

    tool = f"""<h2>A.10 Infuse It{RN}</h2>
<p>Type the weight, the dose, and the drug and mL from the bag. The tool works out the concentration, the pump rate and the check backwards.</p>
<p class="note">This is a practice tool for learning. Do not use it for patient care.</p>
{infuse_form("titr", "A.9")}
<h3>Numbers to try</h3>
<ul>
<li>70 kg. 5 mcg/kg/min. Bag: 400 mg in 250 mL.</li>
<li>176 lb. 5 mcg/kg/min. Bag: 500 mg in 250 mL.</li>
<li>60 kg. 0.5 mcg/kg/min. Bag: 50 mg in 500 mL.</li>
<li>80 kg. 0.1 mcg/kg/min. Bag: 4 mg in 250 mL.</li>
</ul>"""

    summary = f"""<h2>Survival Card{RN}</h2>
<p>The whole appendix on one screen. Take a screenshot.</p>
<div class="sm-card2">
{F_C}{F_R}{F_BACK}
<h3>Other formulas</h3>
<ul><li>IV insulin: kg × units/kg/h = D. Then D ÷ H × Q = mL/h.</li><li>A child’s maintenance fluid: 100 mL/kg for the first 10 kg, 50 mL/kg for the next 10 kg, 20 mL/kg after that. Then ÷ 24.</li><li>Body surface area: square root of (cm × kg ÷ 3600) = m². Then m² × dose for each m² = dose.</li></ul>
<h3>The five survival checks</h3>
<ol><li>Is the weight in kg, and is it the right weight?</li><li>Is the concentration right?</li><li>Is the dose for each minute (× 60) or for each hour?</li><li>Does it check backwards?</li><li>Is the dose inside the ordered range, and double checked?</li></ol>
<h3>Red flags</h3>
<ul><li>A rate that does not check backwards to the ordered dose.</li><li>A dose outside the ordered range.</li><li>IV insulin with a potassium below 3.3 mmol/L.</li><li>This fluid formula used for a newborn.</li></ul>
<p class="sm-say">A red flag means: Stop. Recheck. Ask.</p>
</div>
<p class="osn-x-row"><a class="osn-x-btn primary" href="{FILES[13]}">Back to Chapter 13: {TITLES[13]}</a><a class="osn-x-btn" href="{TOC_FILE}">All chapters</a></p>"""

    practice = """<p>These questions are for registered nursing students. Use your calculator. Round pump rates to a whole number. Every question shows the full solution.</p>
<p>Question 9 runs the formula backwards. Questions 11 and 12 are about catching an error.</p>"""


    terms = [
        {"t": "one formula", "d": "D ÷ H × Q = the amount to give. This book uses it for tablets, liquids and injections. Chapter 13 also uses it for infusions ordered by dose."},
        {"t": "titration", "d": "Changing the dose of an infusion up or down to reach a target, such as a blood pressure. The dose stays inside the range in the order."},
        {"t": "mcg/kg/min", "d": "Micrograms for each kilogram of body weight, each minute."},
        {"t": "concentration", "d": "The strength of an IV bag: how much drug is in each mL. In Appendix A it is in mcg/mL."},
        {"t": "maintenance fluid", "d": "The IV fluid a person needs in a day to replace normal losses when they cannot drink. For a child it is worked out from the weight."},
        {"t": "body surface area (BSA)", "d": "The size of a person’s skin in square metres (m²), worked out from the height and the weight. Many chemotherapy doses use it."},
        {"t": "mg/m²", "d": "Milligrams for each square metre of body surface area."},
        {"t": "ordered range", "d": "The lowest and highest dose the order allows during titration."},
        {"t": "target", "d": "The result the infusion is adjusted to reach, such as a blood pressure, set by the order."},
        {"t": "vasoactive medication", "d": "A medication that changes blood pressure or how strongly the heart pumps. Some are ordered by weight (mcg/kg/min), others in mcg/min."},
        {"t": "check it backwards", "d": "Working back from your answer to the numbers you started with, such as from a pump rate to the volume or the dose. It shows whether your answer matches the order."},
        {"t": "independent double check", "d": "A second qualified person works out or checks the dose on their own, without seeing your answer. The two are compared before the medication is given."},
        {"t": "kilogram (kg)", "d": "The unit used for body weight. 1 kg is 1000 g, or about 2.2 lb."},
        {"t": "drug in the bag", "d": "The amount of drug in the strength on an infusion bag, such as 25 000 units in 500 mL. It is H in the one formula."},
        {"t": "mL in the bag", "d": "The volume that the drug in the bag comes in, such as the 500 mL in 25 000 units in 500 mL. It is Q in the one formula."},
    ]
    pages = [
        ("sA-1", "A.1 What a Titrated Infusion Is", "text", s1),
        ("sA-2", "A.2 Step 1: The Concentration", "text", s2),
        ("sA-3", "A.3 Step 2: The Rate", "text", s3),
        ("sA-4", "A.4 Worked Examples", "text", s4),
        ("sA-5", "A.5 What Dose Is Running?", "text", s5),
        ("sA-6", "A.6 Insulin by IV Infusion", "text", s6),
        ("sA-7", "A.7 Maintenance Fluids for a Child", "text", s7),
        ("sA-8", "A.8 Doses by Body Surface Area", "text", s8),
        ("sA-9", "A.9 Survival Checks", "text", s9),
        ("infuse-it", "A.10 Infuse It", "text", tool),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    doc = shell.chapter(N, "Appendix A of Survival Math: A Canadian Open Text. For registered nursing students: titrated infusions ordered in mcg/kg/min, insulin by IV infusion in units each hour, maintenance fluids for children, and doses by body surface area.",
                        ["This appendix is for registered nursing students. It covers infusions ordered in mcg/kg/min, insulin by IV infusion, maintenance fluids for children, and doses by body surface area.",
                         "A titrated infusion takes two steps. First, find the concentration of the bag: how much drug is in each mL. Then put the weight, the dose and the concentration into a second formula."],
                        pages, bank, terms, outcomes=outcomes, tool={"id": "infuse-it", "label": "Infuse It"}, search_hint="e.g. concentration, titrate")
    return APPX_FILE, doc, bank
