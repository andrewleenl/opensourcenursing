"""Chapter 15: The Survival Test. Thirty mixed questions covering every chapter."""
from lib import *
import ch12

N = 15


def rev(n):
    return f'<p class="note">Missed it? Review {ch_link(n, f"Chapter {n}: {TITLES[n]}")}.</p>'


def build(shell):
    bank = Bank()

    def add(stem, ans, unit, sol, chap, tag="Core"):
        bank.num(stem, ans, unit, sol + rev(chap), tag=tag)

    # ------------------------------------------------ Part 1: Chapters 1 to 7
    assert rnd("2.75", 1) == 2.8 and rnd("0.418", 2) == 0.42
    add("You are drawing up a liquid dose. Your calculator shows <strong>2.75</strong> mL. What do you round it to?", 2.8, "mL",
        "<p>A liquid dose of 1 mL or more keeps one decimal place. The next digit is 5, so round up.</p><p><b>2.8 mL.</b></p>", 1)
    add("You are drawing up an injection. Your calculator shows <strong>0.418</strong> mL. What do you round it to?", 0.42, "mL",
        "<p>A liquid dose under 1 mL keeps two decimal places. The next digit is 8, so round up.</p><p><b>0.42 mL.</b></p>", 1)
    assert fmt(0.75 * 1000) == "750" and lb_to_kg(198) == 90
    add("Change <strong>0.75 g</strong> to mg.", 750, "mg",
        "<p>g to mg is a big unit to a small unit, so multiply: 0.75 × 1000 = 750.</p><p><b>750 mg.</b></p>", 2)
    add("A patient weighs <strong>198 lb</strong>. What is the weight in kg?", 90, "kg",
        "<p>Pounds to kilograms: 198 ÷ 2.2 = 90.</p><p><b>90 kg.</b></p>", 2)
    add("Label: <strong>clarithromycin oral suspension 250 mg/5 mL · 105 mL bottle</strong>. What is the quantity (Q)?", 5, "mL",
        "<p>Read the slash as “in”: 250 mg in 5 mL. Q is 5 mL. The 105 mL is the total in the bottle.</p><p><b>Q = 5 mL.</b></p>", 3)
    assert fmt(75 / 50 * 1) == "1.5" and fmt(0.15 * 1000 / 75) == "2"
    add("Order: <strong>metoprolol 75 mg PO twice a day</strong>. Label: <strong>metoprolol 50 mg scored tablets</strong>. How many tablets will you give?", 1.5, "tablet(s)",
        "<p>D = 75 mg, H = 50 mg, Q = 1 tablet.</p><p>75 ÷ 50 × 1 = 1.5. The tablet is scored, so a half is fine.</p><p><b>Give 1.5 tablets.</b></p>", 4)
    add("Order: <strong>levothyroxine 0.15 mg PO daily</strong>. Label: <strong>levothyroxine 75 mcg tablets</strong>. How many tablets will you give?", 2, "tablet(s)",
        "<p>The units do not match. 0.15 mg × 1000 = 150 mcg.</p><p>150 ÷ 75 × 1 = 2.</p><p><b>Give 2 tablets.</b></p>", 4)
    r = dhq(350, "mg", 250, "mg", 5)
    assert fmt(r["ans"]) == "7"
    add("Order: <strong>amoxicillin 350 mg PO every 8 hours</strong>. Label: <strong>amoxicillin oral suspension 250 mg/5 mL</strong>. How many mL will you give?", 7, "mL",
        "<p>D = 350 mg, H = 250 mg, Q = 5 mL.</p><p>350 ÷ 250 × 5 = 7.</p><p><b>Give 7 mL.</b></p>", 5)
    r = dhq(120, "mg", 160, "mg", 5)
    assert r["shown"] == "3.75" and fmt(r["ans"]) == "3.8"
    add("Order: <strong>acetaminophen 120 mg PO every 6 hours as needed</strong>. Label: <strong>acetaminophen oral liquid 160 mg/5 mL</strong>. How many mL will you give?", 3.8, "mL",
        f"<p>D = 120 mg, H = 160 mg, Q = 5 mL.</p><p>120 ÷ 160 × 5 = 3.75. {round_line(r)}</p><p><b>Give 3.8 mL.</b></p>", 5)
    r = dhq(1.5, "mg", 2, "mg", 1)
    assert fmt(r["ans"]) == "0.75"
    add("Order: <strong>hydromorphone 1.5 mg subcut every 3 hours as needed</strong>. Label: <strong>hydromorphone 2 mg/mL</strong>. How many mL will you give?", 0.75, "mL",
        "<p>D = 1.5 mg, H = 2 mg, Q = 1 mL.</p><p>1.5 ÷ 2 × 1 = 0.75. Under 1 mL, so two decimal places and a 1 mL syringe.</p><p><b>Give 0.75 mL.</b></p>", 6)
    r = dhq(30, "mg", 10, "mg", 1)
    assert fmt(r["ans"]) == "3"
    add("Order: <strong>furosemide 30 mg IV now</strong>. Label: <strong>furosemide 10 mg/mL · 4 mL vial</strong>. How many mL will you give?", 3, "mL",
        "<p>D = 30 mg, H = 10 mg, Q = 1 mL. The 4 mL is the total in the vial.</p><p>30 ÷ 10 × 1 = 3.</p><p><b>Give 3 mL.</b></p>", 6)
    r = dhq(600, "mg", 330, "mg", 1)
    assert fmt(r["ans"]) == "1.8"
    add("Order: <strong>cefazolin 600 mg IV every 8 hours</strong>. Label: <strong>cefazolin 1 g vial · add 2.5 mL sterile water for injection · final strength 330 mg/mL</strong>. How many mL will you give?", 1.8, "mL",
        f"<p>Use the final strength: D = 600 mg, H = 330 mg, Q = 1 mL. The 1 g and the 2.5 mL are not used.</p><p>600 ÷ 330 × 1 = {r['shown']} {round_line(r)}</p><p><b>Give 1.8 mL.</b></p>", 7)
    part1 = [q["id"] for q in bank.q]
    assert len(part1) == 12

    # ------------------------------------------------ Part 2: Chapters 8 to 11
    assert fmt(16 * 15) == "240" and fmt(24 * 50 / 2) == "600"
    add("A child weighs <strong>16 kg</strong>. Order: <strong>acetaminophen 15 mg/kg PO every 6 hours as needed</strong>. What is one dose in mg?", 240, "mg",
        "<p>16 × 15 = 240.</p><p><b>The dose is 240 mg.</b></p>", 8)
    add("A child weighs <strong>24 kg</strong>. Order: <strong>amoxicillin 50 mg/kg/day PO in 2 divided doses</strong>. What is one dose in mg?", 600, "mg",
        "<p>The order is for the whole day, so divide by the number of doses.</p><p>24 × 50 ÷ 2 = 600.</p><p><b>Each dose is 600 mg.</b></p>", 8)
    r = dhq(14 * 10, "mg", 100, "mg", 5)
    assert fmt(14 * 10) == "140" and fmt(r["ans"]) == "7"
    add("A child weighs <strong>14 kg</strong>. Order: <strong>ibuprofen 10 mg/kg PO every 8 hours as needed</strong>. Label: <strong>ibuprofen oral suspension 100 mg/5 mL</strong>. How many mL will you give?", 7, "mL",
        "<p>First formula: 14 × 10 = 140 mg. This is D.</p><p>Second formula: 140 ÷ 100 × 5 = 7.</p><p><b>Give 7 mL.</b></p>", 8)
    assert (22 * 10, 22 * 15) == (220, 330)
    add("A child weighs <strong>22 kg</strong>. Reference: <strong>10 to 15 mg/kg for each dose</strong>. What is the <strong>highest</strong> safe dose in mg?", 330, "mg",
        "<p>Use the high end of the range: 22 × 15 = 330.</p><p><b>330 mg.</b></p>", 9)
    bank.mc("A child weighs <strong>22 kg</strong>. Reference: <strong>10 to 15 mg/kg for each dose</strong>. Order: <strong>400 mg for each dose</strong>. What do you do?",
            ["Give it. 400 mg is inside the safe range for this child.",
             "Give 330 mg instead, as that is the highest safe dose.",
             "Give it, then report the dose at the end of the shift.",
             "Do not give it. Recheck, then contact the prescriber."], "d",
            "<strong>D is correct.</strong> Lowest: 22 × 10 = 220 mg. Highest: 22 × 15 = 330 mg. The order, 400 mg, is above the range. Do not give it. Recheck the weight and your math, then contact the prescriber. <strong>A is incorrect:</strong> 400 is more than 330. <strong>B is incorrect:</strong> a nurse cannot change the dose. <strong>C is incorrect:</strong> it gives an unsafe dose." + rev(9))
    assert fmt(1000 / 5) == "200"
    add("Order: <strong>1000 mL normal saline IV over 5 hours</strong>. What rate will you set on the pump, in mL/h?", 200, "mL/h",
        "<p>1000 ÷ 5 = 200.</p><p><b>Set the pump to 200 mL/h.</b></p>", 10)
    raw = 100 / 45 * 60
    assert shown4(raw) == "133.3333…" and rnd(raw, 0) == 133
    add("Order: <strong>an antibiotic in 100 mL IV over 45 minutes</strong>. What rate will you set on the pump, in mL/h?", 133, "mL/h",
        "<p>The time is in minutes, so finish with × 60: 100 ÷ 45 × 60 = 133.3333…</p><p>A pump rate is a whole number. The first digit after the decimal point is 3, so leave it.</p><p><b>Set the pump to 133 mL/h.</b></p>", 10)
    assert fmt(500 * 15 / 300) == "25"
    add("Order: <strong>500 mL normal saline IV over 5 hours</strong>. Tubing: <strong>15 drops/mL</strong>. What is the drip rate in drops/min?", 25, "drops/min",
        "<p>Change the time to minutes: 5 × 60 = 300.</p><p>500 × 15 ÷ 300 = 25.</p><p><b>25 drops/min.</b></p>", 11)
    raw = 1000 * 10 / 360
    assert shown4(raw) == "27.7778…" and rnd(raw, 0) == 28
    add("Order: <strong>1000 mL normal saline IV over 6 hours</strong>. Tubing: <strong>10 drops/mL</strong>. What is the drip rate in drops/min?", 28, "drops/min",
        "<p>Change the time to minutes: 6 × 60 = 360.</p><p>1000 × 10 ÷ 360 = 27.7778… A drip rate is a whole number. The next digit is 7, so round up.</p><p><b>28 drops/min.</b></p>", 11)
    assert hm(500 / 75) == (6, 40)
    add("A <strong>500 mL</strong> bag is running at <strong>75 mL/h</strong>. It will last 6 hours and how many minutes?", 40, "minutes",
        "<p>500 ÷ 75 = 6.6667… hours. Take off the 6 whole hours: 0.6667… × 60 = 40.</p><p><b>6 hours and 40 minutes.</b></p>", 10)
    part2 = [q["id"] for q in bank.q if q["id"] not in part1]
    assert len(part2) == 10

    # ------------------------------------------------ Part 3: Chapters 12 to 14
    u, label = ch12.correction(14.6)
    assert u == 8
    add("Use the example scale above. The blood glucose is <strong>14.6 mmol/L</strong>. How many units of correction insulin?", 8, "units",
        f"<p>14.6 mmol/L is in the row “{label}”.</p><p><b>8 units.</b></p>", 12)
    u2, label2 = ch12.correction(9.0)
    assert 7 + u2 == 9
    add("Order: <strong>insulin aspart 7 units subcut with lunch, plus correction insulin by the scale</strong>. The blood glucose is <strong>9.0 mmol/L</strong>. How many units will you give in total?", 9, "units",
        f"<p>9.0 mmol/L is in the row “{label2}”, so the correction is 2 units.</p><p>7 + 2 = 9.</p><p><b>Give 9 units.</b></p>", 12)
    assert fmt(1300 / 25000 * 500) == "26"
    add("Order: <strong>heparin 1300 units/h IV</strong>. Bag: <strong>heparin 25 000 units in 500 mL</strong>. What rate will you set on the pump, in mL/h?", 26, "mL/h",
        "<p>D = 1300 units each hour, H = 25 000 units, Q = 500 mL.</p><p>1300 ÷ 25000 × 500 = 26. Backwards: 26 ÷ 500 × 25000 = 1300.</p><p><b>Set the pump to 26 mL/h.</b></p>", 13)
    r = dhq(4000, "units", 10000, "units", 1)
    assert fmt(r["ans"]) == "0.4"
    add("Order: <strong>heparin 4000 units subcut now</strong>. Label: <strong>heparin 10 000 units/mL</strong>. How many mL will you give?", 0.4, "mL",
        "<p>D = 4000 units, H = 10 000 units, Q = 1 mL.</p><p>4000 ÷ 10000 × 1 = 0.4. Use a 1 mL syringe.</p><p><b>Give 0.4 mL.</b></p>", 6)
    assert fmt(8 / 40 * 100) == "20"
    add("Order: <strong>pantoprazole 8 mg/h IV</strong>. Bag: <strong>pantoprazole 40 mg in 100 mL</strong>. What rate will you set on the pump, in mL/h?", 20, "mL/h",
        "<p>D = 8 mg each hour, H = 40 mg, Q = 100 mL. Read the bag: this one holds 40 mg.</p><p>8 ÷ 40 × 100 = 20. Backwards: 20 ÷ 100 × 40 = 8.</p><p><b>Set the pump to 20 mL/h.</b></p>", 13)
    assert fmt(30 / 1000) == "0.03" and fmt(0.03 / 50 * 250 * 60) == "9"
    add("Order: <strong>nitroglycerin 30 mcg/min IV</strong>. Bag: <strong>nitroglycerin 50 mg in 250 mL</strong>. What rate will you set on the pump, in mL/h?", 9, "mL/h",
        "<p>Change the order to match the bag: 30 mcg ÷ 1000 = 0.03 mg.</p><p>The dose is for each minute, so finish with × 60: 0.03 ÷ 50 × 250 × 60 = 9.</p><p><b>Set the pump to 9 mL/h.</b></p>", 13)
    assert fmt(75 * 18) == "1350" and fmt(1350 / 25000 * 500) == "27"
    add("A patient weighs <strong>75 kg</strong>. Order: <strong>heparin 18 units/kg/h IV</strong>. Bag: <strong>heparin 25\u00a0000 units in 500 mL</strong>. What rate will you set on the pump, in mL/h?", 27, "mL/h",
        "<p>First formula: 75 × 18 = 1350 units each hour. This is D.</p><p>1350 ÷ 25000 × 500 = 27. Backwards: 27 ÷ 500 × 25000 = 1350.</p><p><b>Set the pump to 27 mL/h.</b></p>", 13)
    assert 1850 - 1375 == 475
    add("Over 24 hours a patient’s <strong>intake is 1850 mL</strong> and <strong>output is 1375 mL</strong>. What is the balance in mL?", 475, "mL",
        "<p>1850 − 1375 = 475. Intake is bigger, so the balance is positive.</p><p><b>+475 mL.</b></p>", 14)
    part3 = [q["id"] for q in bank.q if q["id"] not in part1 + part2]
    assert len(part3) == 8 and len(bank.q) == 30

    before = f"""<h2>Before You Start</h2>
<p>This is the last chapter. It has no new math. It has <strong>30 questions</strong> that cover every chapter in the book.</p>
<ol class="steps">
<li><strong>Use your calculator.</strong> Use the one you will use in your real tests.</li>
<li><strong>Find, Plug, Check.</strong> The same three steps, every time.</li>
<li><strong>Round once, at the end.</strong> The rounding rules are in {ch_link(1)}.</li>
<li><strong>Type your answer, then check it.</strong> Every question shows the solution and tells you which chapter to review.</li>
</ol>
{table("Table 15.1 The three parts of the test", ["Part", "Questions", "Chapters"], [
    ["Part 1", "1 to 12", "1 to 7: rounding, units, labels, tablets, liquids, injections, reconstitution"],
    ["Part 2", "13 to 22", "8 to 11: weight-based doses, safe-dose ranges, pump rates and infusion time, drip rates"],
    ["Part 3", "23 to 30", "12 to 14: insulin, heparin and other infusions, intake and output"],
])}
{fig("fig_ch15_map", "Figure 15.1", "The Survival Test has three parts. Each part covers a group of chapters.",
     "Cal the calculator stands at the bottom of a mountain. A trail climbs past three numbered markers to a flag at the top. Part 1: questions 1 to 12, chapters 1 to 7. Part 2: questions 13 to 22, chapters 8 to 11. Part 3: questions 23 to 30, chapters 12 to 14. Below: 30 questions. No new math. Find. Plug. Check.")}
{box("clinical-safety", "Why every question matters", "<p>On a test, one wrong answer costs a mark. On the unit, one wrong answer reaches a patient. Aim to get every question right, and treat every miss as a chapter to go back to.</p>")}
<p class="osn-x-row"><a class="osn-x-btn primary" href="#practice-1">Start Part 1 →</a><a class="osn-x-btn" href="{SHEET_FILE}">Formula sheet</a></p>"""

    p1 = """<p>Chapters 1 to 7. Twelve questions.</p>"""
    p2 = """<p>Chapters 8 to 11. Ten questions.</p>"""
    p3 = f"""<p>Chapters 12 to 14. Eight questions. Questions 23 and 24 use this example scale.</p>
{ch12.scale_table("The example correction scale for questions 23 and 24")}"""

    after = f"""<h2>After the Test</h2>
<p>Look at your score in the menu. It shows how many you have right in each part.</p>
<ol class="steps">
<li><strong>Every question right?</strong> Well done. Come back in a few weeks and do it again. Math skills fade without practice.</li>
<li><strong>Some wrong?</strong> Open the solution for each one. It names the chapter to review. Go back, do that chapter’s practice questions, then try the question again.</li>
<li><strong>The same kind of mistake more than once?</strong> That is useful to know. Common repeated mistakes are a missed unit, a missed × 60, or an answer nobody checked.</li>
</ol>
{box("scope-in-practice", "Your school’s tests", "<p>Your school sets the pass mark and the rules for its own medication math tests, including which calculator you may use and how to round. Follow those rules. They win over this book.</p>")}
<p class="sm-say">Find. Plug. Check. Every time, for every patient.</p>
{next_row(N)}"""

    references = f"""<h2>References</h2>
<div class="refs">{ISMP_REF}</div>
<h3>The questions are examples</h3>
<p>The orders, labels, doses, bags and the insulin scale in this test are examples for practising the math. They are not prescribing advice or protocols. Always work from the order and the label in front of you, and follow your agency’s policies.</p>"""

    pages = [
        ("before", "Before You Start", "text", before),
        ("practice-1", "Part 1: Questions 1 to 12", "questions", p1, part1),
        ("practice-2", "Part 2: Questions 13 to 22", "questions", p2, part2),
        ("practice-3", "Part 3: Questions 23 to 30", "questions", p3, part3),
        ("after", "After the Test", "text", after),
    ]
    doc = shell.chapter(N, "Chapter 15 of Survival Math: A Canadian Open Text. The Survival Test: thirty mixed medication math questions covering every chapter, with full solutions.",
                        ["This is the Survival Test: 30 questions that cover every chapter in the book.",
                         "There is no new math. Use your calculator, round once at the end, and check every answer."],
                        pages, bank, [], tool=None, search_hint="e.g. heparin, drops",
                        flat=True,
                        how=["Read <strong>Before You Start</strong> first.",
                             "Do the three parts in order, or go straight to the part you need.",
                             "Type each answer, then select <strong>Check answer</strong>. Every question shows the solution and the chapter to review.",
                             "Keep the formula sheet open in another tab if you need it."])
    return FILES[N], doc, bank
