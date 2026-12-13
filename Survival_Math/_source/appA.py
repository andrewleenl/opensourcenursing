"""Online Appendix A: Titrated Infusions by Weight (RN). Web only."""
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
    cq("dopamine", 400, 250, 1600)
    cq("dobutamine", 500, 250, 2000)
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
             "<p><b>Find:</b> rate = 18 mL/h, concentration = 1600 mcg/mL, weight = 80 kg.</p><p><b>Plug:</b> 18 × 1600 ÷ 60 ÷ 80 = 6</p><p><b>Check:</b> This is the formula run backwards. Compare the answer to the dose range in the order.</p><p><b>6 mcg/kg/min.</b></p>", tag="RN")
    rq("norepinephrine 0.1 mcg/kg/min IV", "norepinephrine 4 mg in 250 mL (16 mcg/mL)", 80, 0.1, 16, 30, OK + " Type the decimal point carefully: 0.1, not 1.")
    raw = 70 * 5 / 1600
    assert shown4(raw) == "0.21875" and shown4(70 * 5 * 60 / 1600) == "13.125" and fmt(rnd(70 * 5 * 60 / 1600, 0)) == "13"
    bank.mc(f"A patient weighs <strong>70 kg</strong>. Order: <strong>dopamine 5 mcg/kg/min IV</strong>. Bag: <strong>{DOPA}</strong>. A colleague’s calculator shows 0.21875, far too small to set on a pump. What went wrong?",
            ["The × 60 was left out of the formula.",
             "The weight was left in pounds.",
             "The concentration was worked out in mg/mL.",
             "The answer was rounded to a whole number."], "a",
            "<strong>A is correct.</strong> 70 × 5 ÷ 1600 = 0.21875. That is the mL for one minute. The pump needs mL for one hour: 70 × 5 × 60 ÷ 1600 = 13.125, which rounds to 13 mL/h. <strong>B is incorrect:</strong> the weight was given in kg. <strong>C is incorrect:</strong> with mg/mL the answer would be 1000 times bigger, not smaller. <strong>D is incorrect:</strong> 0.21875 has not been rounded at all.", tag="RN")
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
</ol>
<p>You need {ch_link(8)} for weight and {ch_link(13)} for infusions ordered by dose.</p>"""

    s1 = f"""<h2>A.1 What a Titrated Infusion Is{RN}</h2>
<p>Some infusions are adjusted up and down to reach a target, such as a blood pressure. That is <strong>titration</strong>. These infusions are used in critical care, and the patient is watched closely. Many are vasoactive medications: they change the blood pressure or how strongly the heart pumps.</p>
<p>The order gives a dose for each kilogram, for each minute.</p>
<div class="sm-one">{card("The order says", "dopamine IV, start at 5 mcg/kg/min. Titrate between 2 and 10 mcg/kg/min to the blood pressure target.")}</div>
<p class="sm-say">Read mcg/kg/min as “micrograms, for each kilogram, each minute”.</p>
<p>Some agencies order these drugs in mcg/min, with no weight. For those, use Chapter 13, Example 7, not this appendix.</p>
<p>Three things have to come together: the weight, the dose and the strength of the bag. So this appendix has two steps. It builds on {ch_link(8)} for weight and {ch_link(13)} for infusions ordered by dose.</p>
<p>Step 1 finds the concentration of the bag (A.2). Step 2 finds the pump rate (A.3).</p>
{box("scope-in-practice", "Scope in practice", "<p>Titrating these medications is specialized practice. Who may do it depends on your provincial or territorial regulator, your agency’s policy, your unit and your education. It is usually done by registered nurses with extra critical care education. They follow an order that sets the dose range and the target. Know your role, your agency’s policy and the limits of the order.</p>")}"""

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
<p>Each part of the formula does one job (Table A.2).</p>
{table("Table A.2 What each part of the formula does", ["Part", "What it does"], [
    ["kg × dose", "Gives the micrograms this patient needs each minute."],
    ["× 60", "Changes each minute into each hour."],
    ["÷ concentration", "Changes micrograms into mL."],
], row_head=True)}
<ol class="steps">
<li><strong>Find.</strong> Find the weight in kg, the dose on the order and the concentration of the bag.</li>
<li><strong>Plug.</strong> Type kg × dose × 60 ÷ concentration = on your calculator. Round to a whole number. Many critical care pumps take one decimal place, or are set by dose. Follow your agency’s policy.</li>
<li><strong>Check.</strong> Check it backwards (<a href="#sA-5">A.5</a> shows how). Then ask the survival questions in <a href="#sA-6">A.6</a>.</li>
</ol>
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

    s6 = f"""<h2>A.6 Survival Checks{RN}</h2>
<p>These medications act within minutes. Ask these five questions every time.</p>
{checks([
    ("Is the weight in kg, and is it the right weight?", ["Use the weight your agency’s policy says to dose from. If it is in pounds, divide by 2.2 first."]),
    ("Is the concentration right?", ["mg × 1000 ÷ mL = mcg/mL. Compare it to the concentration printed on the bag. The same drug can be mixed in more than one strength."]),
    ("Is the × 60 there?", ["Without it, the rate is sixty times too small."]),
    ("Does it check backwards?", ["mL/h × concentration ÷ 60 ÷ kg must give you the ordered dose. If you rounded the rate, it will be very close, not exact. To be sure the gap is only rounding, check the unrounded rate too. It should match exactly."]),
    ("Is the dose inside the ordered range, and double checked?", ["The order sets the limits. Follow your agency’s double-check policy. A second nurse does an independent double check of the order, the bag, the calculation and the pump."]),
])}
{box("clinical-safety", "When an answer fails a check", "<ol><li>Stop. Do not start or change the infusion on that number.</li><li>Start again from the order, the weight and the bag label.</li><li>Still fails? Ask a second nurse, pharmacy or the prescriber.</li></ol>")}"""

    tool = f"""<h2>A.7 Infuse It{RN}</h2>
<p>Type the weight, the dose, and the drug and mL from the bag. The tool works out the concentration, the pump rate and the check backwards.</p>
<p class="note">This is a practice tool for learning. Do not use it for patient care.</p>
{infuse_form("titr", "A.6")}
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
<h3>The five survival checks</h3>
<ol><li>Is the weight in kg, and is it the right weight?</li><li>Is the concentration right?</li><li>Is the × 60 there?</li><li>Does it check backwards?</li><li>Is the dose inside the ordered range, and double checked?</li></ol>
<h3>Red flags</h3>
<ul><li>A rate that does not check backwards to the ordered dose.</li><li>A dose outside the ordered range.</li></ul>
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
        {"t": "ordered range", "d": "The lowest and highest dose the order allows during titration."},
        {"t": "target", "d": "The result the infusion is adjusted to reach, such as a blood pressure, set by the order."},
        {"t": "vasoactive medication", "d": "A medication that changes blood pressure or how strongly the heart pumps. Some are ordered by weight (mcg/kg/min), others in mcg/min."},
        {"t": "check it backwards", "d": "Working back from your answer to the numbers you started with, such as from a pump rate to the volume or the dose. It shows whether your answer matches the order."},
        {"t": "independent double check", "d": "A second qualified person works out or checks the dose on their own, without seeing your answer. The two are compared before the medication is given."},
        {"t": "kilogram (kg)", "d": "The unit used for body weight. 1 kg is 1000 g, or about 2.2 lb."},
        {"t": "drug in the bag", "d": "The total amount of drug in an infusion bag. It is H in the one formula. Appendix A uses it to find the concentration."},
        {"t": "mL in the bag", "d": "The total volume of an infusion bag. It is Q in the one formula."},
    ]
    pages = [
        ("sA-1", "A.1 What a Titrated Infusion Is", "text", s1),
        ("sA-2", "A.2 Step 1: The Concentration", "text", s2),
        ("sA-3", "A.3 Step 2: The Rate", "text", s3),
        ("sA-4", "A.4 Worked Examples", "text", s4),
        ("sA-5", "A.5 What Dose Is Running?", "text", s5),
        ("sA-6", "A.6 Survival Checks", "text", s6),
        ("infuse-it", "A.7 Infuse It", "text", tool),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    doc = shell.chapter(N, "Online Appendix A of Survival Math: A Canadian Open Text. For registered nursing students: titrated infusions ordered in mcg/kg/min, the concentration of a bag in mcg/mL, and checking a pump rate backwards.",
                        ["This online appendix is for registered nursing students. It covers infusions ordered in mcg/kg/min, which are adjusted to reach a target.",
                         "There are two steps. First, find the concentration of the bag: how much drug is in each mL. Then put the weight, the dose and the concentration into a second formula."],
                        pages, bank, terms, outcomes=outcomes, tool={"id": "infuse-it", "label": "Infuse It"}, search_hint="e.g. concentration, titrate")
    return APPX_FILE, doc, bank
