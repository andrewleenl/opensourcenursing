"""Chapter 5: Oral Liquids."""
from lib import *

N = 5


def build(shell):
    bank = Bank()
    SIZE_UP = "The order is bigger than H, so the answer must be more than Q. It is."
    SIZE_DN = "The order is smaller than H, so the answer must be less than Q. It is."
    liquid_q(bank, "amoxicillin 200 mg PO every 8 hours", "amoxicillin oral suspension 125 mg/5 mL", 200, "mg", 125, "mg", 5, 8,
             f"The units match. {SIZE_UP}")
    liquid_q(bank, "ibuprofen 150 mg PO every 6 hours as needed", "ibuprofen oral suspension 100 mg/5 mL", 150, "mg", 100, "mg", 5, 7.5,
             f"The units match. {SIZE_UP}")
    liquid_q(bank, "furosemide 20 mg PO daily", "furosemide oral solution 10 mg/mL", 20, "mg", 10, "mg", 1, 2,
             f"The units match. No number after the slash means Q is 1 mL. {SIZE_UP}")
    liquid_q(bank, "phenytoin 100 mg PO three times a day", "phenytoin oral suspension 125 mg/5 mL", 100, "mg", 125, "mg", 5, 4,
             f"The units match. {SIZE_DN}")
    liquid_q(bank, "lactulose 15 g PO twice a day", "lactulose oral solution 10 g/15 mL", 15, "g", 10, "g", 15, 22.5,
             f"The units match: g and g. Q is 15 mL this time, because the label says 10 g in 15 mL. {SIZE_UP}")
    liquid_q(bank, "acetaminophen 100 mg PO every 6 hours as needed", "acetaminophen oral liquid 160 mg/5 mL", 100, "mg", 160, "mg", 5, 3.1,
             f"The units match. {SIZE_DN}")
    liquid_q(bank, "acetaminophen 40 mg PO every 6 hours as needed", "acetaminophen infant drops 80 mg/mL", 40, "mg", 80, "mg", 1, 0.5,
             f"The units match. {SIZE_DN} Write 0.5, never .5. Use a 1 mL oral syringe.")
    liquid_q(bank, "morphine 7.5 mg PO every 4 hours as needed", "morphine oral solution 5 mg/mL", 7.5, "mg", 5, "mg", 1, 1.5,
             f"The units match. {SIZE_UP} Morphine is a high-alert medication. Follow your agency’s double-check policy.")
    liquid_q(bank, "cephalexin 0.5 g PO four times a day", "cephalexin oral suspension 250 mg/5 mL", 0.5, "g", 250, "mg", 5, 10,
             f"After the fix, the units match. {SIZE_UP}")
    liquid_q(bank, "acetaminophen 50 mg PO every 6 hours as needed", "acetaminophen infant drops 80 mg/mL", 50, "mg", 80, "mg", 1, 0.63,
             f"The units match. {SIZE_DN} Use a 1 mL oral syringe.")
    assert fmt(500 / 250 * 150) == "300" and fmt(250 / 500 * 5) == "2.5" and fmt(500 / 250 * 5) == "10"
    bank.mc("Order: <strong>amoxicillin 500 mg PO</strong>. Label: <strong>amoxicillin oral suspension 250 mg/5 mL · 150 mL bottle</strong>. A classmate’s answer is 300 mL. What went wrong?",
            ["They divided the dose on hand by the dose ordered.",
             "They used the total in the bottle as the quantity.",
             "They did not change the order from mg into mcg.",
             "They rounded the answer before the last step."], "b",
            "<strong>B is correct.</strong> 500 ÷ 250 × 150 = 300. The 150 mL is the total in the bottle. Q is the 5 mL in the strength: 500 ÷ 250 × 5 = 10 mL. An answer bigger than the whole bottle is a warning. <strong>A is incorrect:</strong> that would give 2.5 mL. <strong>C is incorrect:</strong> both are already in mg. <strong>D is incorrect:</strong> there is nothing to round.")
    bank.mc("You need to give <strong>3.5 mL</strong> of an oral liquid to a toddler. Which is the best tool?",
            ["An oral syringe marked in mL.",
             "A kitchen teaspoon, filled most of the way.",
             "A 30 mL medicine cup, filled near the bottom.",
             "An injection syringe with the needle taken off."], "a",
            "<strong>A is correct.</strong> An oral syringe measures a small volume exactly, and it cannot be attached to an IV line. <strong>B is incorrect:</strong> a kitchen spoon is not a measuring tool. <strong>C is incorrect:</strong> a medicine cup is not accurate for a few millilitres. <strong>D is incorrect:</strong> an oral dose drawn up in an injection syringe can be given by the wrong route.")

    outcomes = f"""<h2>What You Will Be Able To Do</h2>
<p>When you finish this chapter and its practice questions, you will be able to:</p>
<ol class="steps">
<li><strong>Find</strong> D on the order, and H and Q in the strength of an oral liquid.</li>
<li><strong>Plug</strong> them into the same formula you used for tablets.</li>
<li><strong>Round</strong> the answer once, at the end.</li>
<li><strong>Check</strong> the answer and choose the right tool to measure it.</li>
</ol>
<p>You need {ch_link(3)} for reading the strength and {ch_link(4)} for the formula.</p>"""

    s51 = f"""<h2>5.1 The Same Formula</h2>
<p>You already know the formula. Nothing about it changes.</p>
{FORMULA}
<p>Only one thing is new. For tablets, Q was always 1. For liquids, <strong>Q is the number of mL in the strength</strong>.</p>
{table("Table 5.1 Finding H and Q on an oral liquid", ["The label says", "H", "Q"], [
    ["amoxicillin 250 mg/5 mL", "250 mg", "5 mL"],
    ["acetaminophen 160 mg/5 mL", "160 mg", "5 mL"],
    ["lactulose 10 g/15 mL", "10 g", "15 mL"],
    ["furosemide 10 mg/mL", "10 mg", "1 mL"],
])}
<p class="sm-say">Read the slash as “in”. 250 mg/5 mL is 250 mg in 5 mL.</p>
{box("clinical-safety", "The bottle size is not Q", "<p>A label also shows how much is in the whole bottle, such as 150 mL. That number is never used in the formula.</p>")}
<p>The answer is now in mL. Round it once, at the end, the way {ch_link(1)} showed you: one decimal place for 1 mL or more, two decimal places for under 1 mL.</p>"""

    ex1 = liquid_example(1, "A simple order", "The order and the label are both in mg.",
                         "amoxicillin 500 mg PO every 8 hours", "amoxicillin oral suspension 250 mg/5 mL",
                         500, "mg", 250, "mg", 5, 10,
                         "<p>The units match: mg and mg.</p><p>The order is bigger than H, so the answer must be more than 5 mL. It is.</p><p>10 mL is easy to measure in an oral syringe or a medicine cup.</p>",
                         "Give 10 mL.")
    s52 = f"""<h2>5.2 Find, Plug, Check</h2>
<p>The three steps are the same as always.</p>
<ol class="steps">
<li><strong>Find.</strong> Find D on the order. Find H and Q in the strength on the label.</li>
<li><strong>Plug.</strong> Type D ÷ H × Q = on your calculator. Round at the end.</li>
<li><strong>Check.</strong> Ask the five survival questions in <a href="#s5-4">5.4</a>. Do this before you give anything.</li>
</ol>
{ex1}
{fig("fig_ch05_cup", "Figure 5.1", "Example 1 in a medicine cup: 10 mL.",
     "Pixel drawing of a medicine cup with a line every 5 mL, from 5 mL to 30 mL. The liquid reaches the 10 mL line, and a red arrow points to it. Beside it: the order says amoxicillin 500 mg. The label says 250 mg/5 mL. 500 divided by 250 times 5 equals 10. Give 10 mL. Put the cup on a flat surface. Read the line at eye level.")}"""

    ex2 = liquid_example(2, "When Q is not 5", "The strength on this label is 10 g in 15 mL.",
                         "lactulose 20 g PO daily", "lactulose oral solution 10 g/15 mL", 20, "g", 10, "g", 15, 30,
                         "<p>The units match: g and g.</p><p>The order is bigger than H, so the answer must be more than 15 mL. It is.</p><p>30 mL fills a medicine cup. That is a normal amount for this medication.</p>",
                         "Give 30 mL.")
    ex3 = liquid_example(3, "An answer that needs rounding", "The calculator gives two decimal places. You can only measure one.",
                         "acetaminophen 200 mg PO every 6 hours as needed", "acetaminophen oral liquid 160 mg/5 mL", 200, "mg", 160, "mg", 5, 6.3,
                         "<p>The units match: mg and mg.</p><p>The order is bigger than H, so the answer must be more than 5 mL. It is.</p>",
                         "Give 6.3 mL.")
    ex4 = liquid_example(4, "A dose under 1 mL", "Infant drops are strong. The doses are small.",
                         "acetaminophen 60 mg PO every 6 hours as needed", "acetaminophen infant drops 80 mg/mL", 60, "mg", 80, "mg", 1, 0.75,
                         "<p>The units match: mg and mg.</p><p>The order is smaller than H, so the answer must be less than 1 mL. It is.</p><p>A dose under 1 mL keeps two decimal places. 0.75 already has two, so there is nothing to round.</p><p>Use a 1 mL oral syringe.</p>",
                         "Give 0.75 mL.")
    ex5 = liquid_example(5, "The units do not match (mcg and mg)", "The order is in mcg. The label is in mg.",
                         "digoxin 125 mcg PO daily", "digoxin oral solution 0.05 mg/mL", 125, "mcg", 0.05, "mg", 1, 2.5,
                         "<p>The units match now: mg and mg.</p><p>The order is bigger than H, so the answer must be more than 1 mL. It is.</p><p>Count the decimal places as you type 0.125 and 0.05.</p>",
                         "Give 2.5 mL.")
    s53 = f"""<h2>5.3 Worked Examples</h2>
<p>Same formula. Same three steps. Press the keys as you read.</p>
{ex2}{ex3}{ex4}{ex5}"""

    s54 = f"""<h2>5.4 Survival Checks</h2>
<p>Ask these five questions every time, before you give anything.</p>
{checks([
    ("Do the units match?", [f"mg with mg. g with g. If they do not match, fix the order first. See {ch_link(2)}."]),
    ("Did H and Q come from the strength?", ["250 mg/5 mL means H is 250 mg and Q is 5 mL. The size of the bottle is not Q."]),
    ("Does the size make sense?", ["If the order is bigger than H, the answer must be more than Q. If the order is smaller than H, the answer must be less than Q.",
                                   "Most oral liquid doses are 30 mL or less. More than 30 mL is a red flag. Stop and recheck."]),
    ("Did you round once, at the end?", ["1 mL or more: one decimal place. Under 1 mL: two decimal places."]),
    ("Can you measure it?", ["Use an oral syringe or a medicine cup marked in mL. Use an oral syringe for small doses.", "Never use an injection syringe for an oral liquid."]),
])}
{box("clinical-safety", "Oral syringes only", "<p>An oral syringe cannot be attached to an IV line. That is on purpose. It stops an oral liquid from being given into a vein by mistake.</p>")}
{box("clinical-judgment", "Shake it first", "<p>Many oral liquids are suspensions. The drug settles to the bottom of the bottle. If the label says to shake it, shake it well before you measure, or the dose will be wrong even when your math is right.</p>")}"""

    s55 = f"""<h2>5.5 Plug It In</h2>
<p>Try the formula with your own numbers. The tool shows the keys to press, rounds the answer and runs the first survival checks.</p>
<p class="note">This is a practice tool for learning. Do not use it for patient care.</p>
{plugml("oral", "5.4")}
<h3>Numbers to try</h3>
<ul>
<li>Order 500 mg. Label 250 mg in 5 mL.</li>
<li>Order 200 mg. Label 160 mg in 5 mL. Watch the rounding.</li>
<li>Order 125 mcg. Label 0.05 mg in 1 mL. Watch what the tool tells you to do.</li>
<li>Order 500 mg. Label 250 mg, but type 150 for Q, the bottle size. What does the tool say?</li>
</ul>"""

    summary = f"""<h2>Survival Card</h2>
<p>The whole chapter on one screen. Take a screenshot.</p>
<div class="sm-card2">
<h3>The formula</h3>
{FORMULA}
<h3>What is new for liquids</h3>
<ul><li>Q is the mL in the strength. 250 mg/5 mL means H = 250 mg and Q = 5 mL.</li><li>No number after the slash means Q = 1 mL.</li><li>The bottle size is never Q.</li></ul>
<h3>Rounding</h3>
<ul><li>Round once, at the end.</li><li>1 mL or more: one decimal place.</li><li>Under 1 mL: two decimal places.</li></ul>
<h3>The five survival checks</h3>
<ol><li>Do the units match?</li><li>Did H and Q come from the strength?</li><li>Does the size make sense? More than 30 mL is a red flag.</li><li>Did you round once, at the end?</li><li>Can you measure it? Oral syringe or medicine cup, marked in mL.</li></ol>
</div>
{next_row(N)}"""

    practice = """<p>Use your calculator. Round once, at the end: one decimal place for 1 mL or more, two decimal places for under 1 mL. Every question shows the full solution.</p>
<p>Questions 11 and 12 are about catching a wrong answer and measuring a dose.</p>"""

    references = f"""<h2>References</h2>
<div class="refs">{ISMP_REF}</div>
<h3>Check the label</h3>
<p>The drug names and strengths in this chapter are examples for practice. Always read the label in your hand. {DPD_NOTE}</p>"""

    terms = [
        {"t": "oral liquid", "d": "A medication that is swallowed as a liquid. Solutions, suspensions and drops are all oral liquids."},
        {"t": "suspension", "d": "An oral liquid in which the drug floats as tiny particles. It must be shaken before it is measured."},
        {"t": "solution", "d": "A liquid in which the drug is fully dissolved."},
        {"t": "strength", "d": "How much drug is in a set volume of liquid, such as 250 mg in 5 mL. It gives you H and Q."},
        {"t": "dose on hand (H)", "d": "The amount of drug named in the strength, such as the 250 mg in 250 mg/5 mL."},
        {"t": "quantity (Q)", "d": "The volume that H comes in, such as the 5 mL in 250 mg/5 mL."},
        {"t": "oral syringe", "d": "A syringe made for oral liquids. It is marked in mL and cannot be attached to an IV line."},
        {"t": "medicine cup", "d": "A small cup marked in mL, usually up to 30 mL. It is not accurate for very small doses."},
        {"t": "infant drops", "d": "A strong oral liquid made for babies, given in very small volumes with a 1 mL oral syringe."},
        {"t": "high-alert medication", "d": "A medication that can cause serious harm if it is given in error. Agencies often require a second person to check the dose."},
    ]
    pages = [
        ("s5-1", "5.1 The Same Formula", "text", s51),
        ("s5-2", "5.2 Find, Plug, Check", "text", s52),
        ("s5-3", "5.3 Worked Examples", "text", s53),
        ("s5-4", "5.4 Survival Checks", "text", s54),
        ("plug-it-in", "5.5 Plug It In", "text", s55),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    doc = shell.chapter(N, "Chapter 5 of Survival Math: A Canadian Open Text. Oral liquid doses with the one formula: dose ordered ÷ dose on hand × quantity, where the quantity is in mL.",
                        ["Oral liquids use the same formula as tablets. The only change is Q. It is now the number of mL in the strength on the label.",
                         "The answer is in mL, so this is also where you start rounding."],
                        pages, bank, terms, tool={"id": "plug-it-in", "label": "Plug It In"}, search_hint="e.g. suspension, mL")
    return FILES[N], doc, bank
