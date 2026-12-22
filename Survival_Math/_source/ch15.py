"""Chapter 15: The Survival Test. Thirty mixed questions covering every chapter."""
from lib import *
import ch12
import drill

N = 15


def rev(n):
    return f'<p class="note">Missed it? Review {ch_link(n, f"Chapter {n}: {TITLES[n]}")}.</p>'


def rev_mc(n):
    """Review link for a multiple-choice rationale, which the engine already puts inside a <p>."""
    return f'<br><span class="note">Missed it? Review {ch_link(n, f"Chapter {n}: {TITLES[n]}")}.</span>'


def build(shell):
    bank = Bank()

    def add(stem, ans, unit, sol, chap, tag="Core"):
        bank.num(stem, ans, unit, sol + rev(chap), tag=tag)

    # ------------------------------------------------ Part 1: Chapters 1 to 7
    assert 0.5 * 10 == 5 and 5.0 * 10 == 50 and 5000 * 10 == 50000
    bank.mc("A paper order sheet has three orders: <strong>lorazepam .5 mg PO now</strong>, <strong>warfarin 5.0 mg PO daily</strong> and <strong>heparin 5000 U subcut every 12 hours</strong>. What do you do?",
            ["Give all three. Each dose is a usual dose for that drug.",
             "Give the lorazepam and warfarin. Clarify the heparin only.",
             "Clarify all three with the prescriber before you give any.",
             "Rewrite all three the safe way yourself, then give them all."], "c",
            "<strong>C is correct.</strong> Each order can be misread as 10 times the dose. “.5 mg” has no zero in front, so the point can be missed: 5 mg. “5.0 mg” has a zero at the end, so the point can be missed: 50 mg. A U can look like a zero, so “5000 U” can be read as 50 000. Do not guess. Ask the prescriber to rewrite them the safe way: 0.5 mg, 5 mg, 5000 units. <strong>A is incorrect:</strong> a dose that looks usual to you can still be misread by the next person. <strong>B is incorrect:</strong> the lorazepam and warfarin orders have the same 10-times risk. <strong>D is incorrect:</strong> a nurse cannot change an order. Only the prescriber can." + rev_mc(1))
    assert rnd("0.418", 2) == 0.42
    add("You are drawing up an injection. Your calculator shows <strong>0.418</strong> mL. What do you round it to?", 0.42, "mL",
        "<p><b>Rule:</b> a liquid dose under 1 mL keeps two decimal places.</p><p><b>Next digit:</b> 8. That is 5 or more, so round up.</p><p><b>0.42 mL.</b></p>", 1)
    r = dhq(125, "mcg", 0.25, "mg", 1)
    assert fmt(125 / 1000) == "0.125" and fmt(r["ans"]) == "0.5" and fmt(125 / 0.25 * 1) == "500"
    add("Order: <strong>digoxin 125 mcg IV now</strong>. Label: <strong>digoxin 0.25 mg/mL · 2 mL ampoule</strong>. A classmate’s answer is <strong>500 mL</strong>. How many mL will you give?", 0.5, "mL",
        "<p><b>Find:</b> D = 125 mcg, H = 0.25 mg, Q = 1 mL. The 2 mL is the total in the ampoule.</p><p><b>Fix:</b> the units do not match. 125 mcg ÷ 1000 = 0.125 mg.</p><p><b>Plug:</b> 0.125 ÷ 0.25 × 1 = 0.5</p><p><b>Check:</b> under 1 mL, so use a 1 mL syringe. The classmate skipped the fix: 125 ÷ 0.25 × 1 = 500. That is 1000 times the right dose, from an ampoule that holds 2 mL. An answer like that means: Stop. Recheck. Ask. Follow your agency’s double-check policy.</p><p><b>Draw up 0.5 mL.</b> Give it as your agency’s IV drug guide says.</p>", 2)
    assert lb_to_kg(198) == 90
    add("A patient weighs <strong>198 lb</strong>. What is the weight in kg?", 90, "kg",
        "<p><b>Find:</b> 198 lb to kg. Pounds to kilograms: divide by 2.2.</p><p><b>Plug:</b> 198 ÷ 2.2 = 90</p><p><b>Check:</b> the kg number is smaller than the lb number, a little less than half. There is nothing to round.</p><p><b>90 kg.</b></p>", 2)
    add("Label: <strong>clarithromycin oral suspension 250 mg/5 mL · 105 mL bottle</strong>. What is the quantity (Q)?", 5, "mL",
        "<p>Read the slash as “in”: 250 mg in 5 mL. Q is 5 mL. The 105 mL is the total in the bottle.</p><p><b>Q = 5 mL.</b></p>", 3)
    assert fmt(75 / 50 * 1) == "1.5" and fmt(0.15 * 1000 / 75) == "2"
    add("Order: <strong>metoprolol 75 mg PO twice a day</strong>. Label: <strong>metoprolol 50 mg scored tablets</strong>. How many tablets will you give for one dose?", 1.5, "tablet(s)",
        "<p><b>Find:</b> D = 75 mg, H = 50 mg, Q = 1 tablet.</p><p><b>Plug:</b> 75 ÷ 50 × 1 = 1.5</p><p><b>Check:</b> D is bigger than H, the dose in one tablet, so more than 1 makes sense. The tablet is scored, so a half is fine.</p><p><b>Give 1.5 tablets.</b></p>", 4)
    add("Order: <strong>levothyroxine 0.15 mg PO daily</strong>. Label: <strong>levothyroxine 75 mcg tablets</strong>. How many tablets will you give?", 2, "tablet(s)",
        "<p><b>Find:</b> D = 0.15 mg, H = 75 mcg, Q = 1 tablet.</p><p><b>Fix:</b> the units do not match. 0.15 mg × 1000 = 150 mcg.</p><p><b>Plug:</b> 150 ÷ 75 × 1 = 2</p><p><b>Check:</b> after the fix, the units match. Without the fix, the calculator shows 0.002, which nobody can give.</p><p><b>Give 2 tablets.</b></p>", 4)
    r = dhq(350, "mg", 250, "mg", 5)
    assert fmt(r["ans"]) == "7"
    add("Order: <strong>amoxicillin 350 mg PO every 8 hours</strong>. Label: <strong>amoxicillin oral suspension 250 mg/5 mL</strong>. How many mL will you give?", 7, "mL",
        "<p><b>Find:</b> D = 350 mg, H = 250 mg, Q = 5 mL.</p><p><b>Plug:</b> 350 ÷ 250 × 5 = 7</p><p><b>Check:</b> D is bigger than H, so the answer is more than 5 mL. It is.</p><p><b>Give 7 mL.</b></p>", 5)
    r = dhq(120, "mg", 160, "mg", 5)
    assert r["shown"] == "3.75" and fmt(r["ans"]) == "3.8"
    add("Order: <strong>acetaminophen 120 mg PO every 6 hours as needed for pain or fever</strong>. Label: <strong>acetaminophen oral liquid 160 mg/5 mL</strong>. How many mL will you give?", 3.8, "mL",
        f"<p><b>Find:</b> D = 120 mg, H = 160 mg, Q = 5 mL.</p><p><b>Plug:</b> 120 ÷ 160 × 5 = 3.75</p><p><b>Round:</b> {round_line(r)}</p><p><b>Check:</b> D is smaller than H, so the answer is less than 5 mL. It is.</p><p><b>Give 3.8 mL.</b></p>", 5)
    r = dhq(1.5, "mg", 2, "mg", 1)
    assert fmt(r["ans"]) == "0.75"
    add("Order: <strong>hydromorphone 1.5 mg subcut every 3 hours as needed for pain</strong>. Label: <strong>hydromorphone 2 mg/mL</strong>. How many mL will you give?", 0.75, "mL",
        "<p><b>Find:</b> D = 1.5 mg, H = 2 mg, Q = 1 mL.</p><p><b>Plug:</b> 1.5 ÷ 2 × 1 = 0.75</p><p><b>Check:</b> D is smaller than H, so the answer is less than 1 mL. Under 1 mL: two decimal places, in a 1 mL syringe.</p><p><b>Give 0.75 mL.</b></p>", 6)
    assert fmt(0.5 / 0.1 * 1) == "5" and fmt(0.5 / 1 * 1) == "0.5" and fmt(3 * 0.1) == "0.3"
    bank.mc("Order: <strong>epinephrine 0.5 mg IM now</strong> for anaphylaxis. The syringe in your hand came already filled. Its label says <strong>epinephrine 0.1 mg/mL (1:10 000)</strong>. Your answer is 5 mL. What do you do?",
            ["Stop. Get the 1 mg/mL (1:1000) strength and give 0.5 mL.",
             "Give the 5 mL, split between two IM sites of 2.5 mL each.",
             "Give 3 mL, the most for one IM site, and tell the prescriber.",
             "Give the 5 mL in one large muscle, as this is an emergency."], "a",
            "<strong>A is correct.</strong> 0.5 ÷ 0.1 × 1 = 5 mL. More than 3 mL in one IM site is a red flag. Here it points to the wrong strength. 0.1 mg/mL (1:10 000) is ten times weaker and is made for IV use. The IM strength is 1 mg/mL (1:1000): 0.5 ÷ 1 × 1 = 0.5 mL, in a 1 mL syringe. Chapter 3 shows both epinephrine strengths. Follow your agency’s anaphylaxis protocol. <strong>B is incorrect:</strong> splitting is for a right answer from the right product. This is the wrong product. <strong>C is incorrect:</strong> 3 mL of 0.1 mg/mL is only 0.3 mg, which is not the dose ordered. <strong>D is incorrect:</strong> it ignores the red flag. An emergency is when a check matters most." + rev_mc(6))
    r = dhq(600, "mg", 334, "mg", 1)
    assert fmt(r["ans"]) == "1.8"
    add("Order: <strong>cefazolin 600 mg IM every 8 hours</strong>. Label: <strong>cefazolin 1 g vial · add 2.5 mL sterile water for injection · final strength 334 mg/mL</strong>. How many mL will you give?", 1.8, "mL",
        f"<p><b>Find:</b> use the final strength: D = 600 mg, H = 334 mg, Q = 1 mL. The 1 g and the 2.5 mL are not used.</p><p><b>Plug:</b> 600 ÷ 334 × 1 = {r['shown']}</p><p><b>Round:</b> {round_line(r)}</p><p><b>Check:</b> D is bigger than H, so the answer is more than 1 mL. It is.</p><p><b>Give 1.8 mL.</b></p>", 7)
    part1 = [q["id"] for q in bank.q]
    assert len(part1) == 12

    # ------------------------------------------------ Part 2: Chapters 8 to 11
    assert fmt(16 * 15) == "240"
    add("A child weighs <strong>16 kg</strong>. Order: <strong>acetaminophen 15 mg/kg PO every 6 hours as needed for pain or fever</strong>. What is one dose in mg?", 240, "mg",
        "<p><b>Find:</b> weight = 16 kg, dose per kg = 15 mg.</p><p><b>Plug:</b> 16 × 15 = 240</p><p><b>Check:</b> the weight is in kg. The order is for each dose, so there is nothing to divide.</p><p><b>The dose is 240 mg.</b></p>", 8)
    assert lb_to_kg(55) == 25 and fmt(25 * 40 / 2) == "500" and 55 * 40 == 2200
    add("A child weighs <strong>55 lb</strong>. Order: <strong>amoxicillin 40 mg/kg/day PO in 2 divided doses</strong>. A classmate’s answer is <strong>2200 mg</strong> for each dose. What is one dose in mg?", 500, "mg",
        "<p><b>Fix:</b> the weight is in pounds. 55 ÷ 2.2 = 25 kg.</p><p><b>Find:</b> weight = 25 kg, dose per kg = 40 mg for the whole day, doses in a day = 2.</p><p><b>Plug:</b> 25 × 40 ÷ 2 = 500</p><p><b>Check:</b> the classmate did 55 × 40 = 2200. That is two mistakes: pounds used as kg, and the whole day’s amount given as one dose. 2200 mg is more than 4 times the right dose. Two doses of 500 mg add up to 1000 mg for the day.</p><p><b>Each dose is 500 mg.</b></p>", 8)
    r = dhq(14 * 10, "mg", 100, "mg", 5)
    assert fmt(14 * 10) == "140" and fmt(r["ans"]) == "7"
    add("A child weighs <strong>14 kg</strong>. Order: <strong>ibuprofen 10 mg/kg PO every 8 hours as needed for pain or fever</strong>. Label: <strong>ibuprofen oral suspension 100 mg/5 mL</strong>. How many mL will you give?", 7, "mL",
        "<p><b>Work out D:</b> 14 × 10 = 140 mg. This is D.</p><p><b>Find:</b> D = 140 mg, H = 100 mg, Q = 5 mL.</p><p><b>Plug:</b> 140 ÷ 100 × 5 = 7</p><p><b>Check:</b> D is bigger than H, so the answer is more than 5 mL. It is.</p><p><b>Give 7 mL.</b></p>", 8)
    assert (22 * 10, 22 * 15) == (220, 330)
    add("A child weighs <strong>22 kg</strong>. Reference: <strong>acetaminophen: 10 to 15 mg/kg for each dose</strong>. What is the <strong>highest</strong> safe dose in mg?", 330, "mg",
        "<p><b>Find:</b> weight = 22 kg, high end of the range = 15 mg/kg.</p><p><b>Plug:</b> 22 × 15 = 330</p><p><b>Check:</b> the lowest is 22 × 10 = 220 mg, so the safe range is 220 to 330 mg for each dose. The highest is the answer.</p><p><b>330 mg.</b></p>", 9)
    bank.mc("A child weighs <strong>22 kg</strong>. Reference: <strong>acetaminophen: 10 to 15 mg/kg for each dose</strong>. Order: <strong>acetaminophen 400 mg PO every 6 hours as needed for fever</strong>. What do you do?",
            ["Give it. 400 mg is inside the safe range for this child.",
             "Give 330 mg instead, as that is the highest safe dose.",
             "Hold it. Chart it as refused and recheck the fever later.",
             "Do not give it. Recheck, then contact the prescriber."], "d",
            "<strong>D is correct.</strong> Lowest: 22 × 10 = 220 mg. Highest: 22 × 15 = 330 mg. The order, 400 mg, is above the range. Do not give it. Recheck the weight and your math, then contact the prescriber. <strong>A is incorrect:</strong> 400 is more than 330. <strong>B is incorrect:</strong> a nurse cannot change the dose. <strong>C is incorrect:</strong> the dose was held, not refused, so that charting is false. The child still has a fever, and only the prescriber can order a safe dose." + rev_mc(9))
    assert fmt(1000 / 5) == "200"
    add("Order: <strong>1000 mL normal saline IV over 5 hours</strong>. What rate will you set on the pump, in mL/h?", 200, "mL/h",
        "<p><b>Find:</b> volume = 1000 mL, time = 5 hours.</p><p><b>Plug:</b> 1000 ÷ 5 = 200</p><p><b>Check:</b> Check it backwards: 200 mL every hour for 5 hours is 1000 mL.</p><p><b>Set the pump to 200 mL/h.</b></p>", 10)
    raw = 100 / 45 * 60
    assert shown4(raw) == "133.3333…" and rnd(raw, 0) == 133
    add("Order: <strong>an antibiotic in 100 mL IV over 45 minutes</strong>. What rate will you set on the pump, in mL/h?", 133, "mL/h",
        "<p><b>Find:</b> volume = 100 mL, time = 45 minutes.</p><p><b>Plug:</b> the time is in minutes, so finish with × 60: 100 ÷ 45 × 60 = 133.3333…</p><p><b>Round:</b> a pump rate is a whole number. The next digit is 3. That is 4 or less, so do not change the last digit you keep.</p><p><b>Check:</b> the time is less than 1 hour, so the rate is bigger than the volume. It is.</p><p><b>Set the pump to 133 mL/h.</b></p>", 10)
    assert fmt(500 * 15 / 300) == "25"
    add("Order: <strong>500 mL normal saline IV over 5 hours</strong>. Tubing: <strong>15 drops/mL</strong>. What is the drip rate in drops/min?", 25, "drops/min",
        "<p><b>Fix:</b> 5 hours × 60 = 300 minutes.</p><p><b>Find:</b> volume = 500 mL, drop factor = 15, time = 300 minutes.</p><p><b>Plug:</b> 500 × 15 ÷ 300 = 25</p><p><b>Check:</b> the time was changed to minutes first. 25 drops a minute can be counted.</p><p><b>25 drops/min.</b></p>", 11)
    raw = 1000 * 10 / 360
    assert shown4(raw) == "27.7777…" and rnd(raw, 0) == 28
    add("Order: <strong>1000 mL normal saline IV over 6 hours</strong>. Tubing: <strong>10 drops/mL</strong>. What is the drip rate in drops/min?", 28, "drops/min",
        "<p><b>Fix:</b> 6 hours × 60 = 360 minutes.</p><p><b>Find:</b> volume = 1000 mL, drop factor = 10, time = 360 minutes.</p><p><b>Plug:</b> 1000 × 10 ÷ 360 = 27.7777…</p><p><b>Round:</b> a drip rate is a whole number. The next digit is 7. That is 5 or more, so round up.</p><p><b>Check:</b> the time was changed to minutes first. 28 drops a minute can be counted.</p><p><b>28 drops/min.</b></p>", 11)
    assert hm(1000 / 120) == (8, 20) and 2030 + 800 + 20 - 2400 == 450
    bank.mc("A <strong>1000 mL</strong> bag starts at <strong>2030</strong>. It runs at <strong>120 mL/h</strong>. When will it finish?",
            ["0430", "0450", "0503", "2850"], "b",
            "<strong>B is correct.</strong> 1000 ÷ 120 = 8.3333… hours. Do not clear the screen. Press − 8 = then × 60 = to get the minutes: 20. Some calculators show 19.9999… here. That is 20. The bag lasts 8 hours and 20 minutes. 2030 + 8 hours = 2830. Add 20 minutes: 2850. That is past 2359, so subtract 2400: 0450 the next day. <strong>A is incorrect:</strong> it leaves out the 20 minutes. <strong>C is incorrect:</strong> it reads 8.33 hours as 8 hours and 33 minutes. The digits after the point are part of an hour, not minutes. <strong>D is incorrect:</strong> there is no such time as 2850. The clock stops at 2359, so subtract 2400." + rev_mc(10))
    part2 = [q["id"] for q in bank.q if q["id"] not in part1]
    assert len(part2) == 10

    # ------------------------------------------------ Part 3: Chapters 12 to 14
    assert 3.8 < ch12.LOW and ch12.correction(9.0)[0] == 2
    bank.mc("Before lunch the blood glucose is <strong>3.8 mmol/L</strong>. Order: <strong>insulin aspart 7 units subcut with lunch, plus correction insulin by the scale</strong> (Table 12.2). What do you do?",
            ["Give 7 units, since the scale gives no correction dose.",
             "Give no insulin now. Follow the hypoglycemia protocol.",
             "Give 7 units plus 2 units of correction insulin, 9 in all.",
             "Give nothing. Wait for the next scheduled reading, then decide."], "b",
            "<strong>B is correct.</strong> 3.8 mmol/L is below 4.0 mmol/L. That is hypoglycemia. Treat it as your agency’s protocol says. Tell the prescriber. The prescriber decides about the mealtime dose. <strong>A is incorrect:</strong> any insulin now lowers a low blood glucose further. <strong>C is incorrect:</strong> 2 units is for the 8.1 to 10.0 row, and 3.8 is far below it. <strong>D is incorrect:</strong> a low blood glucose is treated now." + rev_mc(12))
    u2, label2 = ch12.correction(9.0)
    assert 7 + u2 == 9
    add("Order: <strong>insulin aspart 7 units subcut with lunch, plus correction insulin by the scale</strong> (Table 12.2). The blood glucose is <strong>9.0 mmol/L</strong>. How many units will you give in total?", 9, "units",
        f"<p>9.0 mmol/L is in the row “{label2}”, so the correction is 2 units.</p><p>7 + 2 = 9.</p><p><b>Give 9 units.</b></p>", 12)
    assert fmt(2 / 1000 * 250) == "0.5" and fmt(2 / 1000 * 250 * 60) == "30" and fmt(30 / 250 * 1000 / 60) == "2"
    add("Order: <strong>lidocaine 2 mg/min IV</strong>. Bag: <strong>lidocaine 1000 mg in 250 mL</strong>. A classmate sets the pump to <strong>0.5 mL/h</strong>. What rate should it be, in mL/h?", 30, "mL/h",
        "<p><b>Find:</b> D = 2 mg each minute, H = 1000 mg, Q = 250 mL.</p><p><b>Plug:</b> the dose is for each minute, so finish with × 60: 2 ÷ 1000 × 250 × 60 = 30</p><p><b>Check:</b> the units match: mg and mg. Backwards: 30 ÷ 250 × 1000 ÷ 60 = 2 mg each minute, as ordered. The classmate stopped before × 60. That is mL for one minute, not one hour. At 0.5 mL/h the patient gets 2 mg each hour, 60 times too little.</p><p><b>Set the pump to 30 mL/h.</b></p>", 13)
    assert 80 * 12 == 960 and 960 + 900 == 1860
    add("An IV runs at <strong>80 mL/h for 12 hours</strong>. In the same 12 hours, the patient also drinks <strong>900 mL</strong>. What is the total intake in mL?", 1860, "mL",
        "<p><b>Find:</b> IV rate = 80 mL/h for 12 hours. Drinks = 900 mL.</p><p><b>Plug:</b> 80 × 12 = 960 mL of IV fluid. 960 + 900 = 1860</p><p><b>Check:</b> every amount is in mL, and nothing was left out.</p><p><b>1860 mL of intake.</b></p>", 14)
    assert fmt(8 / 40 * 100) == "20"
    add("Order: <strong>pantoprazole 8 mg/h IV</strong>. Bag: <strong>pantoprazole 40 mg in 100 mL</strong>. What rate will you set on the pump, in mL/h?", 20, "mL/h",
        "<p><b>Find:</b> D = 8 mg each hour, H = 40 mg, Q = 100 mL. Read the bag: this one holds 40 mg.</p><p><b>Plug:</b> 8 ÷ 40 × 100 = 20</p><p><b>Check:</b> Check it backwards: 20 ÷ 100 × 40 = 8 mg each hour. That matches the order.</p><p><b>Set the pump to 20 mL/h.</b></p>", 13)
    assert fmt(30 / 1000) == "0.03" and fmt(0.03 / 50 * 250 * 60) == "9"
    add("Order: <strong>nitroglycerin 30 mcg/min IV</strong>. Bag: <strong>nitroglycerin 50 mg in 250 mL</strong>. What rate will you set on the pump, in mL/h?", 9, "mL/h",
        "<p><b>Find:</b> D = 30 mcg each minute, H = 50 mg, Q = 250 mL.</p><p><b>Fix:</b> change D to the bag’s unit: 30 mcg ÷ 1000 = 0.03 mg.</p><p><b>Plug:</b> the dose is for each minute, so finish with × 60: 0.03 ÷ 50 × 250 × 60 = 9</p><p><b>Check:</b> Check it backwards: 9 ÷ 250 × 50 ÷ 60 = 0.03 mg each minute. That is 30 mcg, as ordered.</p><p><b>Set the pump to 9 mL/h.</b></p>", 13)
    assert fmt(75 * 18) == "1350" and fmt(1350 / 25000 * 500) == "27"
    add("A patient weighs <strong>75 kg</strong>. Order: <strong>heparin 18 units/kg/h IV</strong>. Bag: <strong>heparin 25\u00a0000 units in 500 mL</strong>. What rate will you set on the pump, in mL/h?", 27, "mL/h",
        "<p><b>Work out D:</b> 75 × 18 = 1350 units each hour. This is D.</p><p><b>Find:</b> D = 1350 units each hour, H = 25 000 units, Q = 500 mL.</p><p><b>Plug:</b> 1350 ÷ 25000 × 500 = 27</p><p><b>Check:</b> Check it backwards: 27 ÷ 500 × 25000 = 1350 units each hour. That matches the order.</p><p><b>Set the pump to 27 mL/h.</b></p>", 13)
    assert 1850 - 1375 == 475
    add("Over 24 hours a patient’s <strong>intake is 1850 mL</strong> and <strong>output is 1375 mL</strong>. What is the balance in mL?", 475, "mL",
        "<p><b>Plug:</b> intake − output: 1850 − 1375 = 475</p><p><b>Check:</b> intake is bigger, so the balance is positive.</p><p><b>+475 mL.</b></p>", 14)
    part3 = [q["id"] for q in bank.q if q["id"] not in part1 + part2]
    assert len(part3) == 8 and len(bank.q) == 30

    before = f"""<h2>Before You Start</h2>
<p>This is the last chapter. It tests what you learned in Chapters 1 to 14.</p>
<ol class="steps">
<li><strong>Use your calculator.</strong> Use the one you will use in your real tests.</li>
<li><strong>Find, Plug, Check.</strong> The same three steps, every time. Guess the answer before you plug ({ch_link(5)}).</li>
<li><strong>Round once, at the end.</strong> The rounding rules are in {ch_link(1)}.</li>
<li><strong>Look for the red flag.</strong> Some questions show a wrong answer or ask what you would do. A red flag means: Stop. Recheck. Ask.</li>
<li><strong>Type or choose your answer, then check it.</strong> Every question shows the solution and tells you which chapter to review.</li>
</ol>
<p>The test has two forms. Form A is questions 1 to 30 (Table 15.1 and Figure 15.1). Form B is questions 31 to 60. It has the same three parts and all new numbers. Do Form A when you finish the book. Save Form B for a week later, or for two days before your real test.</p>
<p>Is your real test coming soon? <a class="xref" href="#test-day">Your Next Math Test</a> has a plan for the week and for the day.</p>
<p>Not sure how to choose a formula? Read <a class="xref" href="#which">Which Formula?</a> first.</p>
<div class="sm-wrap">
{fig("fig_ch15_map", "Figure 15.1", "Form A of the Survival Test. Form B has the same three parts, with questions 31 to 60.",
     "Thirty numbered boxes, one for each question, in three rows of different colours. Part 1: questions 1 to 12, chapters 1 to 7. Part 2: questions 13 to 22, chapters 8 to 11. Part 3: questions 23 to 30, chapters 12 to 14. Below: 30 questions. No new math. Find. Plug. Check.")}
{table("Table 15.1 The three parts of the test", ["Part", "Form A", "Form B", "Chapters"], [
    ["Part 1", "1 to 12", "31 to 42", "1 to 7: rounding, safe writing, units, labels, tablets, liquids, injections, reconstitution"],
    ["Part 2", "13 to 22", "43 to 52", "8 to 11: weight-based doses, safe-dose ranges, pump rates and infusion time, drip rates"],
    ["Part 3", "23 to 30", "53 to 60", "12 to 14: insulin, heparin and other infusions, intake and output"],
], row_head=True)}
{box("clinical-safety", "Why every question matters", "<p>A wrong answer here is useful. It shows you what to review before you meet a real patient. If you miss a question, study the chapter its solution names, then try again.</p>")}
</div>
<p class="osn-x-row"><a class="osn-x-btn primary" href="#practice-1">Start Form A →</a><a class="osn-x-btn" href="{SHEET_FILE}">Formula sheet</a></p>"""

    # the answers under Table 15.3, worked out here
    a = [dhq(0.25, "g", 250, "mg", 1)["ans"], 800 / 10, dhq(0.8, "mg", 2, "mg", 1)["ans"], rnd(500 * 20 / 300, 0), 950 / 25000 * 500, 300 / 75,
         dhq(21.5 * 10, "mg", 100, "mg", 5)["ans"], 26 * 45 / 2]
    assert [round(x, 6) for x in a] == [1, 80, .4, 33, 19, 4, 10.8, 585], a
    which = f"""<h2>Which Formula?</h2>
<p>In each chapter, you knew which formula to use. On a test, and at work, nobody tells you. Here is how to choose.</p>
<div class="sm-wrap">
{fig("fig_ch15_which", "Figure 15.2", "The unit of the answer tells you the formula.",
     "What unit does the answer need? Tablets or capsules: D divided by H times Q. mL: D divided by H times Q. mL per hour, when the order gives only mL and time: mL divided by hours. If the time is in minutes: mL divided by minutes, times 60. mL per hour, when the order gives a drug dose for each hour: D divided by H times Q. Drops per minute: mL times drop factor divided by minutes. Hours: mL divided by mL per hour. mg, mcg or units: kg times the dose for each kg. Then three checks. 1: Do you see per kg? Do the weight first. 2: Do you see per minute, for a pump? Times 60. 3: Do the units match? Fix them first.")}
<ol class="steps">
<li><strong>Read the last line first.</strong> What does it ask for? Write down the unit of the answer.</li>
<li><strong>Find that unit</strong> in Figure 15.2. The formula is beside it.</li>
<li><strong>Look for “/kg”.</strong> If you see it, find the dose by weight first. That answer is your D.</li>
<li><strong>Look for “/min”.</strong> If a drug is ordered for each minute and the pump runs in mL/h, multiply by 60.</li>
<li><strong>Match the units.</strong> Then plug.</li>
</ol>
<h3>Three things that fool people</h3>
<ul>
<li><strong>mL/h can come from more than one formula.</strong> Look at the order. If it gives only mL and time, use mL ÷ hours. Is the time in minutes? Use mL ÷ minutes × 60. If it gives a drug dose, such as units/h, use D ÷ H × Q.</li>
<li><strong>Some numbers do not go in the formula.</strong> Age, bottle size, room number and expiry date are in the question because they are on real charts and labels. Plug in only the numbers your formula asks for. You still check the age and the expiry date for safety.</li>
<li><strong>“For each dose” or “for each day”.</strong> If the order is for a whole day, divide by the doses in a day.</li>
</ul>
</div>
<h3>Try it: choose, then plug</h3>
<p>Cover the two columns on the right in Table 15.2. Read each line and choose. Then work out the answers.</p>
{table("Table 15.2 Eight questions, and how to choose", ["", "The question", "The answer needs", "So use"], [
    ["1", "cefuroxime 0.25 g PO. Label: 250 mg tablets. How many tablets?", "tablets", "Fix the units. Then D ÷ H × Q."],
    ["2", "800 mL of normal saline over 10 hours, on a pump. What rate?", "mL/h, from mL and time", "mL ÷ hours"],
    ["3", "hydromorphone 0.8 mg subcut. Label: 2 mg/mL. How many mL?", "mL", "D ÷ H × Q"],
    ["4", "500 mL of Ringer’s lactate over 5 hours, by gravity, 20 drops/mL. What drip rate?", "drops/min", "mL × drop factor ÷ minutes"],
    ["5", "heparin 950 units/h. Bag: 25\u00a0000 units in 500 mL. What rate?", "mL/h, from a drug dose", "D ÷ H × Q"],
    ["6", "300 mL left in the bag. The pump runs at 75 mL/h. How long will it last?", "hours", "mL ÷ mL/h"],
    ["7", "A child weighs 21.5 kg. ibuprofen 10 mg/kg PO. Label: 100 mg/5 mL. How many mL?", "mL, and there is a “/kg”", "Weight first: kg × dose for each kg. Then D ÷ H × Q."],
    ["8", "A child weighs 26 kg. amoxicillin 45 mg/kg/day in 2 divided doses. How many mg in each dose?", "mg for each dose", "kg × dose for each kg ÷ doses in a day"],
])}
<p><strong>Answers:</strong> (1) {fmt(a[0])} tablet; (2) {fmt(a[1])} mL/h; (3) {fmt(a[2])} mL; (4) {fmt(a[3])} drops/min; (5) {fmt(a[4])} mL/h; (6) {fmt(a[5])} hours; (7) {fmt(a[6])} mL; (8) {fmt(a[7])} mg.</p>
<p class="osn-x-row"><a class="osn-x-btn primary" href="#practice-1">Start Form A →</a><a class="osn-x-btn" href="{SHEET_FILE}">Formula sheet</a></p>"""

    p1 = """<p>Chapters 1 to 7. Twelve questions.</p>"""
    p2 = """<p>Chapters 8 to 11. Ten questions.</p>"""
    p3 = f"""<p>Chapters 12 to 14. Eight questions. Questions 23 and 24 use this example scale (Table 12.2).</p>
{ch12.scale_table("Table 12.2 (repeated) An example correction scale")}"""

    after = f"""<h2>After the Test</h2>
<div id="testReport"></div>
<p>On the website, this page lists the chapters to review, from the questions you missed. The menu shows how many you have right in each part. Your score is saved only in this browser, on this device. It is not sent to anyone. Clearing your browser data erases it.</p>
<ol class="steps">
<li><strong>Every question right?</strong> Well done. Come back in a few weeks and do the other form. <a href="#practice-b1">Form B</a> has all new numbers. Math skills fade without practice.</li>
<li><strong>Some wrong?</strong> Find each one in Table 15.4 to see its chapter. Start with the chapter you missed the most. Go back, do that chapter’s practice questions, then try the question again.</li>
<li><strong>The same kind of mistake more than once?</strong> That is useful to know. Common repeated mistakes are a missed unit, a missed × 60, an answer nobody checked, or the wrong formula. For that one, read <a class="xref" href="#which">Which Formula?</a> again.</li>
<li><strong>Ready to check someone else’s math?</strong> Do <a href="#practice-check">The Second Check</a>. Twelve calculations are finished. You find the mistake, if there is one.</li>
<li><strong>Want more?</strong> <a href="#endless">Endless Practice</a>, on the website, makes new questions for as long as you like. It keeps track of the kinds of math you miss.</li>
</ol>
<!--which chapter-->
{box("scope-in-practice", "Your school’s tests", "<p>Your school sets the pass mark and the rules for its own medication math tests. These rules include which calculator you may use and how to round. If they are different from this book, use theirs.</p>")}
<p class="sm-say">Find. Plug. Check. Every time, for every patient.</p>
{next_row(N)}"""


    plan = f"""<h2>Your Next Math Test</h2>
<p>Most nursing schools have a medication math test, and some ask for a very high mark. Here is a plan for the week before. It uses two things that help most: spread the practice over several days, and test yourself instead of reading again ({DON_CITE}).</p>
{table("Table 15.3 One week, about half an hour on most days", ["Days left", "What to do"], [
    ["7", "Do <a href='#practice-1'>Form A</a>, even if you did it before. No notes. This day and the Form B day take longer. Then use <a href='#after'>After the Test</a> to list the chapters to review."],
    ["6", "The chapter you missed most. Read its Survival Card. Then do Practice Set 1 again."],
    ["5", "The next chapter on your list. Do the same."],
    ["4", "<a href='#which'>Which Formula?</a> Cover the columns on the right and choose. Then ten mixed questions from <a href='#endless'>Endless Practice</a>, on the website."],
    ["3", "Every question you missed on Form A. Do it again on paper, with no solution in front of you."],
    ["2", "<a href='#practice-b1'>Form B</a>, like the real test: your school’s time limit, your school’s calculator, no phone."],
    ["1", "Only the questions you missed on Form B. Read your school’s rounding rules. Pack your calculator. Then stop, and sleep."],
], row_head=True)}
<p>Only two days left? Do Form A today. Tomorrow, do only the questions you missed.</p>
<h3>In the test</h3>
<ol class="steps">
<li><strong>Read the last line first.</strong> Write down the unit of the answer.</li>
<li><strong>Write before you type.</strong> Write D, H and Q with their units. Fix the units on paper.</li>
<li><strong>Guess, then plug.</strong> If the answer is far from your guess, look at the order and the label again.</li>
<li><strong>Stuck? Mark it and move on.</strong> Come back at the end. An easier question can remind you how.</li>
<li><strong>Keep the last five minutes to check.</strong> Look at each answer: the unit, the rounding, the zero before the point. Change an answer only if you find the mistake.</li>
</ol>
{box("math-tip", "If your mind goes blank", "<p>This happens to many good students. It does not mean you cannot do the math.</p><ol><li>Put the pencil down. Breathe out slowly, two times.</li><li>Write the formula for this question.</li><li>Find one number, and write it under its place. For D ÷ H × Q, start with the strength on the label, such as 250 mg. That is H.</li><li>Find the next number.</li></ol><p>You do not have to see the whole answer. You only have to do the next step.</p>")}
{box("scope-in-practice", "Ask for help early", "<p>Do math tests make you feel ill, or stop you from sleeping? Tell your instructor before the test, not after. Most schools have a learning centre and an accessibility office. You may be able to get a tutor, more time or a quiet room.</p><p>The same goes for a failed test. Ask to see it. Find out which step went wrong. It is often one habit, and one habit can be fixed.</p>")}"""

    pages = [
        ("before", "Before You Start", "text", before),
        ("which", "Which Formula?", "text", which),
        ("test-day", "Your Next Math Test", "text", plan),
        ("practice-1", "Form A, Part 1: Questions 1 to 12", "questions", p1, part1),
        ("practice-2", "Form A, Part 2: Questions 13 to 22", "questions", p2, part2),
        ("practice-3", "Form A, Part 3: Questions 23 to 30", "questions", p3, part3),
        ("after", "After the Test", "text", after),
        ("endless", "Endless Practice", "text", drill.PAGE),
    ]
    doc = shell.chapter(N, "Chapter 15 of Survival Math: A Canadian Open Text. The Survival Test: two forms of thirty mixed medication math questions covering every chapter, with full solutions.",
                        ["This is the Survival Test: 30 questions that cover every chapter in the book. A second form, with 30 more, is ready for when you want to try again.",
                         "There is no new math. Use your calculator, round once at the end, and check every answer."],
                        pages, bank, [], tool={"id": "endless", "label": "Endless Practice"}, extra_data={"drill": drill.DATA, "chapters": {c: {"f": FILES[c], "t": TITLES[c]} for c in range(1, 15)}}, search_hint="e.g. heparin, drops",
                        flat=True,
                        how=["Read <strong>Before You Start</strong> first.",
                             "After you finish the book, do the three parts of Form A in order. Or go directly to the part for the chapters you have done.",
                             "Type or choose each answer, then select <strong>Check answer</strong>. Every question shows the solution and the chapter to review.",
                             "Use <strong>Endless Practice</strong> any time, for one kind of math or a mix.",
                             "Keep the formula sheet open in another tab if you need it."])
    return FILES[N], doc, bank
