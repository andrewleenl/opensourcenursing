"""Appendix B: dimensional analysis, and ratio and proportion, beside this book's one formula. For all students."""
from lib import *

N = "B"


def three(D, H, Q, expect):
    """The same numbers by the one formula, by the fraction and by cross multiplying."""
    a, b, c = D / H * Q, Q / H * D, D * Q / H
    assert abs(a - b) < 1e-9 and abs(a - c) < 1e-9 and abs(a - expect) < 1e-9, (a, b, c)
    return expect


def build(shell):
    bank = Bank()

    # ---------------------------------------------------------------- questions
    bank.mc("Order: <strong>phenytoin 175 mg PO</strong>. Label: <strong>phenytoin 125 mg/5 mL</strong>. You use dimensional analysis. Which fraction goes first?",
            ["5 mL over 125 mg", "125 mg over 5 mL", "175 mg over 5 mL", "125 mg over 175 mg"], "a",
            "<strong>A is correct.</strong> The answer must be in mL, so mL goes on top. The mg on the bottom will cancel the 175 mg. <strong>B is incorrect:</strong> it is upside down, so mL would end up on the bottom. <strong>C is incorrect:</strong> it mixes the order and the bottle. <strong>D is incorrect:</strong> there is no mL in it.")
    three(225, 125, 5, 9)
    bank.num("Order: <strong>phenytoin 225 mg PO</strong>. Label: <strong>phenytoin 125 mg/5 mL</strong>. How many mL will you give?", 9, "mL",
             "<p><b>Dimensional analysis:</b></p>" + chain([("5 mL", "125 mg", "-", "mg"), ("225 mg", "1", "mg", "-")], "9 mL")
             + "<p><b>The one formula:</b> 225 ÷ 125 × 5 = 9</p><p><b>Ratio and proportion:</b> 225 × 5 ÷ 125 = 9</p><p><b>Check:</b> D is bigger than H, so the answer is more than 5 mL.</p><p><b>Give 9 mL.</b></p>")
    three(176, 88, 1, 2)
    bank.num("Order: <strong>levothyroxine 0.176 mg PO daily</strong>. Label: <strong>levothyroxine 88 mcg tablets</strong>. How many tablets will you give?", 2, "tablet(s)",
             "<p><b>Dimensional analysis:</b> the middle fraction changes mg to mcg.</p>" + chain([("1 tablet", "88 mcg", "-", "mcg"), ("1000 mcg", "1 mg", "mcg", "mg"), ("0.176 mg", "1", "mg", "-")], "2 tablets")
             + "<p><b>The one formula:</b> fix the units first: 0.176 × 1000 = 176 mcg. Then 176 ÷ 88 × 1 = 2</p><p><b>Check:</b> 176 mcg is double 88 mcg, so the answer is double 1 tablet.</p><p><b>Give 2 tablets.</b></p>")
    assert rnd(750 / 225, 1) == 3.3
    bank.num("Order: <strong>cefazolin 750 mg IM</strong>. You have 500 mg vials. Each one is mixed to <strong>225 mg/mL</strong>. Use ratio and proportion. How many mL will you give?", 3.3, "mL",
             "<p><b>Set it up:</b> 225 mg : 1 mL = 750 mg : ? mL</p><p><b>Solve it:</b> 750 × 1 ÷ 225 = 3.3333…</p><p><b>Round:</b> one decimal place, 3.3 mL.</p><p><b>Check:</b> it is more than 3 mL. That is a red flag for one IM site, so ask how to give it. One 500 mg vial does not hold enough for 750 mg, so you need two vials.</p><p><b>3.3 mL.</b></p>", raw=750 / 225)
    bank.mc("Order: <strong>furosemide 30 mg IV</strong>. Label: <strong>furosemide 10 mg/mL</strong>. Which proportion is set up correctly?",
            ["10 mg : 1 mL = ? mL : 30 mg", "10 mg : 1 mL = 30 mg : ? mL", "1 mL : 10 mg = 30 mg : ? mL", "30 mg : 1 mL = 10 mg : ? mL"], "b",
            "<strong>B is correct.</strong> Both sides go mg first, then mL. 30 × 1 ÷ 10 = 3 mL. <strong>A and C are incorrect:</strong> the units are in a different order on each side. <strong>D is incorrect:</strong> it pairs the 30 mg with the 1 mL. The label pairs 10 mg with 1 mL.")
    raw = 18.4 * 10 / 160 * 5
    assert abs(raw - 5.75) < 1e-9 and rnd(raw, 1) == 5.8
    bank.num("A child weighs <strong>18.4 kg</strong>. Order: <strong>acetaminophen 10 mg/kg PO</strong>. Label: <strong>acetaminophen 160 mg/5 mL</strong>. How many mL will you give?", 5.8, "mL",
             "<p><b>Dimensional analysis:</b></p>" + chain([("5 mL", "160 mg", "-", "mg"), ("10 mg", "1 kg", "mg", "kg"), ("18.4 kg", "1", "kg", "-")], "5.75 mL")
             + "<p><b>This book’s way:</b> 18.4 × 10 = 184 mg. Then 184 ÷ 160 × 5 = 5.75</p><p><b>Round:</b> one decimal place. The next digit is 5, so round up: 5.8 mL.</p><p><b>Give 5.8 mL.</b></p>", raw=raw)
    three(1400, 25000, 250, 14)
    bank.num("Order: <strong>heparin 1400 units/h IV</strong>. Bag: <strong>heparin 25\u00a0000 units in 250 mL</strong>. What rate will you set on the pump, in mL/h?", 14, "mL/h",
             "<p><b>Dimensional analysis:</b> the h stays on the bottom, because the answer is mL/h.</p>" + chain([("250 mL", "25\u00a0000 units", "-", "units"), ("1400 units", "1 h", "units", "-")], "14 mL/h")
             + "<p><b>The one formula:</b> 1400 ÷ 25000 × 250 = 14</p><p><b>Check:</b> backwards: 14 ÷ 250 × 25000 = 1400 units each hour.</p><p><b>Set the pump to 14 mL/h.</b></p>")
    assert 600 * 10 / 300 == 20
    bank.num("Order: <strong>600 mL over 5 hours</strong>, by gravity. Tubing: <strong>10 drops/mL</strong>. What is the drip rate in drops/min?", 20, "drops/min",
             "<p><b>Dimensional analysis:</b> the last fraction changes hours to minutes.</p>" + chain([("10 drops", "1 mL", "-", "mL"), ("600 mL", "5 h", "mL", "h"), ("1 h", "60 min", "h", "-")], "20 drops/min")
             + "<p><b>This book’s way:</b> 5 × 60 = 300 minutes. Then 600 × 10 ÷ 300 = 20</p><p><b>20 drops/min.</b></p>")
    bank.mc("You set up a problem by dimensional analysis. You want mL. After you cancel, the units left over are <strong>mg × mg over mL</strong>. What does that tell you?",
            ["The answer is right, but it needs rounding.", "The order and the label have different drugs.", "The label’s fraction is upside down.", "The numbers were typed in the wrong order."], "c",
            "<strong>C is correct.</strong> The mg did not cancel, and mL is on the bottom. Turn the label’s fraction over: mL on top, mg on the bottom. <strong>A is incorrect:</strong> the wrong unit means the wrong answer. <strong>B is incorrect:</strong> units say nothing about the drug’s name. <strong>D is incorrect:</strong> the order you type the numbers does not change the units.")

    # ---------------------------------------------------------------- pages
    outcomes = """<h2>What You Will Be Able To Do</h2>
<p>When you finish this appendix, you will be able to:</p>
<ol class="steps">
<li>Set up a dose by <strong>dimensional analysis</strong>.</li>
<li>Set up a dose by <strong>ratio and proportion</strong>.</li>
<li>Match each one to this book’s formula, D ÷ H × Q.</li>
<li>Use a second method to <strong>check</strong> your first answer.</li>
</ol>"""

    three(400, 250, 5, 8)
    s1 = f"""<h2>B.1 Same Dose, Three Ways</h2>
<p>There are three common ways to work out a dose. They all use the same numbers. They all give the same answer (Table B.1).</p>
<div class="sm-pair">{card("The order says", "amoxicillin 400 mg PO every 12 hours")}{card("The label says", "amoxicillin suspension 250 mg/5 mL")}</div>
{table("Table B.1 One dose, worked three ways", ["Method", "How it is set up", "On the calculator"], [
    ["The one formula", "D ÷ H × Q", "400 ÷ 250 × 5 = 8"],
    ["Dimensional analysis", "5 mL over 250 mg, times 400 mg", "5 × 400 ÷ 250 = 8"],
    ["Ratio and proportion", "250 mg : 5 mL = 400 mg : ? mL", "400 × 5 ÷ 250 = 8"],
], row_head=True)}
<p>Look at the three calculator lines. The 400 and the 5 are always multiplied. The 250 always divides. That is why the answers match.</p>
<p class="sm-say">Use the method your school tests. Learn one well before you add another.</p>
{box("scope-in-practice", "The checks do not change", f"<p>A method only gets you a number. The survival checks decide if it is safe. Units, size, rounding, route: ask the same questions in {ch_link(4)}, {ch_link(5)} and {ch_link(6)}, whichever method you use.</p>")}"""

    exA = ex("ex1", 1, "One label, one order", "The answer must be in mL.", [
        ("Find", "<p>Label: 250 mg in 5 mL</p><p>Order: 400 mg</p><p>Unit wanted: mL</p>"),
        ("Plug", "<p>Put mL on top. Then mg cancels mg.</p>" + chain([("5 mL", "250 mg", "-", "mg"), ("400 mg", "1", "mg", "-")], "8 mL") + keys(["5", "×", "400", "÷", "250"], "8")),
        ("Check", "<p>The only unit left is mL.</p><p>400 mg is more than 250 mg, so the answer must be more than 5 mL. It is.</p>"),
        ("Give", give("Give 8 mL.")),
    ], cards=pair("amoxicillin 400 mg PO every 12 hours", "amoxicillin suspension 250 mg/5 mL"))
    three(75, 25, 1, 3)
    exB = ex("ex2", 2, "The units do not match", "The conversion is just one more fraction.", [
        ("Find", "<p>Label: 25 mcg in 1 tablet</p><p>Order: 0.075 mg</p><p>Conversion: 1 mg = 1000 mcg</p>"),
        ("Plug", "<p>Put mcg on top in the middle fraction, so that it cancels the mcg below.</p>" + chain([("1 tablet", "25 mcg", "-", "mcg"), ("1000 mcg", "1 mg", "mcg", "mg"), ("0.075 mg", "1", "mg", "-")], "3 tablets") + keys(["1000", "×", "0.075", "÷", "25"], "3")),
        ("Check", "<p>The only unit left is tablets.</p><p>This book’s way: 0.075 × 1000 = 75 mcg. Then 75 ÷ 25 × 1 = 3. They match.</p>"),
        ("Give", give("Give 3 tablets.")),
    ], cards=pair("levothyroxine 0.075 mg PO daily", "levothyroxine 25 mcg tablets"))
    assert abs(15.5 * 8 / 100 * 5 - 6.2) < 1e-9
    exC = ex("ex3", 3, "A dose by weight", "The weight goes in the same row.", [
        ("Find", "<p>Label: 100 mg in 5 mL</p><p>Order: 8 mg for each kg</p><p>Weight: 15.5 kg</p>"),
        ("Plug", chain([("5 mL", "100 mg", "-", "mg"), ("8 mg", "1 kg", "mg", "kg"), ("15.5 kg", "1", "kg", "-")], "6.2 mL") + keys(["5", "×", "8", "×", "15.5", "÷", "100"], "6.2")),
        ("Check", "<p>The mg cancels, and the kg cancels. Only mL is left.</p><p>This book’s way: 15.5 × 8 = 124 mg. Then 124 ÷ 100 × 5 = 6.2. They match.</p>"),
        ("Give", give("Give 6.2 mL.")),
    ], cards=pair("ibuprofen 8 mg/kg PO now", "ibuprofen suspension 100 mg/5 mL"))
    three(1300, 25000, 500, 26)
    exD = ex("ex4", 4, "An infusion", "The answer has two units: mL/h.", [
        ("Find", "<p>Bag: 25\u00a0000 units in 500 mL</p><p>Order: 1300 units each hour</p>"),
        ("Plug", "<p>Keep the h on the bottom. You want it there.</p>" + chain([("500 mL", "25\u00a0000 units", "-", "units"), ("1300 units", "1 h", "units", "-")], "26 mL/h") + keys(["500", "×", "1300", "÷", "25000"], "26")),
        ("Check", "<p>mL is on top and h is on the bottom: mL/h.</p><p>This book’s way: 1300 ÷ 25000 × 500 = 26. They match.</p>"),
        ("Give", give("Set the pump to 26 mL/h.")),
    ], cards=f'<div class="sm-pair">{card("The order says", "heparin 1300 units/h IV")}{card("The bag says", "heparin 25 000 units in 500 mL".replace("25 000", "25" + chr(160) + "000"))}</div>')
    s2 = f"""<h2>B.2 Dimensional Analysis</h2>
<p>This method uses fractions, and it follows the units. It is also called the factor-label method. A unit on top cancels the same unit on the bottom. When only the unit you want is left, the units are set up correctly. You still check the numbers.</p>
<ol class="steps">
<li><strong>Write the unit you want.</strong> For a liquid, that is mL.</li>
<li><strong>Start with the label.</strong> Write it as a fraction, with the unit you want on top.</li>
<li><strong>Multiply by the next fraction.</strong> Its top must cancel the bottom of the one before it.</li>
<li><strong>Keep going</strong> until only the unit you want is left. Add a conversion if you need one.</li>
<li><strong>Do the math.</strong> Multiply by every number on top. Divide by every number on the bottom.</li>
</ol>
{exA}{exB}{exC}{exD}
{box("clinical-safety", "Units can cancel and still be wrong", "<p>This method catches a fraction that is upside down. It does not catch a number copied wrong, or the wrong drug. Check the size of the answer every time.</p>")}"""

    exE = ex("ex5", 5, "The same bottle, by proportion", "Both sides go mg first, then mL.", [
        ("Find", "<p>Known: 250 mg : 5 mL</p><p>Wanted: 400 mg : ? mL</p>"),
        ("Plug", '<div class="chain" role="img" aria-label="250 mg over 5 mL equals 400 mg over question mark mL">' + frac("250 mg", "5 mL") + '<span class="x">=</span>' + frac("400 mg", "? mL") + "</div><p>Multiply across the corners where you know both numbers. Divide by the number that is left.</p>" + keys(["400", "×", "5", "÷", "250"], "8")),
        ("Check", "<p>Put the answer back in. 250 ÷ 5 = 50 mg in each mL. 400 ÷ 8 = 50 mg in each mL. Both sides match.</p>"),
        ("Give", give("Give 8 mL.")),
    ], cards=pair("amoxicillin 400 mg PO every 12 hours", "amoxicillin suspension 250 mg/5 mL"))
    s3 = f"""<h2>B.3 Ratio and Proportion</h2>
<p>A ratio compares two amounts. The label is a ratio: 250 mg to 5 mL. A proportion says that two ratios are equal. After you shake the bottle, every mL has the same strength, so the dose must fit the same ratio.</p>
<ol class="steps">
<li><strong>Write what you know</strong>, from the label: 250 mg : 5 mL.</li>
<li><strong>Write what you want</strong> in the same order: 400 mg : ? mL.</li>
<li><strong>Cross multiply and divide.</strong></li>
<li><strong>Put the answer back in</strong> and see that both sides match.</li>
</ol>
{exE}
<p>If the units do not match, change the order to the label’s unit before you set it up, as in {ch_link(2)}. For a dose by weight, find the dose first, as in {ch_link(8)}. A proportion takes only one step at a time.</p>
{box("clinical-safety", "Same order on both sides", "<p>If one side goes mg then mL, so must the other. If you mix them, the answer can look normal and still be wrong.</p>")}"""

    s4 = f"""<h2>B.4 Which One Should You Use?</h2>
{table("Table B.2 What each method does well", ["Method", "Good at", "Watch for"], [
    ["The one formula", "Fast. The same keys every time.", "The units must match before you start."],
    ["Dimensional analysis", "Shows a unit mistake. Does a conversion, a weight and a dose in one row.", "A long row has more numbers to type."],
    ["Ratio and proportion", "Easy to see. Easy to check by putting the answer back in.", "Both sides must be in the same order. Only one step at a time."],
], row_head=True)}
<p>On a test, use the method your school asks for. Show your work in that method.</p>
<p>At the bedside, a second method is a good check of your math. Work the dose one way. Then clear the calculator and work it another way. If the two answers are not the same, stop. At least one of them is wrong. A second method does not catch a label that you read wrong, and it does not replace a second nurse’s check.</p>
{table("Table B.3 The words other books use", ["This book says", "Another book may say"], [
    ["dose ordered (D)", "desired dose, or dose required"],
    ["dose on hand (H)", "have, or stock strength"],
    ["quantity (Q)", "volume, vehicle (V) or stock volume"],
    ["D ÷ H × Q", "desired over have, times quantity or vehicle"],
    ["drop factor", "administration set factor, or gtt/mL"],
], row_head=True)}
{next_row(N) if N in FILES else '<p class="osn-x-row"><a class="osn-x-btn primary" href="#practice">Practice questions →</a></p>'}"""

    practice = """<p>Use the method your school teaches. Type the number, then select <strong>Check answer</strong>. Every question shows the full solution.</p>"""
    terms = [
        {"t": "dimensional analysis", "d": "A way to work out a dose with fractions. Units on the top and the bottom cancel until only the unit you want is left. Also called the factor-label method."},
        {"t": "ratio and proportion", "d": "A way to work out a dose by making two ratios equal: the strength on the label, and the dose in the amount you want to find."},
    ]
    pages = [
        ("sB-1", "B.1 Same Dose, Three Ways", "text", s1),
        ("sB-2", "B.2 Dimensional Analysis", "text", s2),
        ("sB-3", "B.3 Ratio and Proportion", "text", s3),
        ("sB-4", "B.4 Which One Should You Use?", "text", s4),
        ("practice", "Practice Questions", "questions", practice),
    ]
    doc = shell.chapter(N, "Appendix B of Survival Math: A Canadian Open Text. Dimensional analysis, and ratio and proportion, worked beside the one formula D ÷ H × Q with the same numbers.",
                        ["This book uses one formula: D ÷ H × Q. Your school may teach dimensional analysis, or ratio and proportion.",
                         "This appendix works the same doses all three ways, so you can use this book with the method your school tests."],
                        pages, bank, terms, outcomes=outcomes, search_hint="e.g. cancel, ratio")
    return OTHER_FILE, doc, bank
