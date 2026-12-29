"""Chapter 5: Oral Liquids."""
from lib import *

N = 5


def build(shell):
    bank = Bank()
    SIZE_UP = "D is bigger than H, so the answer must be more than Q. It is."
    SIZE_DN = "D is smaller than H, so the answer must be less than Q. It is."
    liquid_q(bank, "amoxicillin 200 mg PO every 8 hours", "amoxicillin oral suspension 125 mg/5 mL", 200, "mg", 125, "mg", 5, 8,
             f"The units match. {SIZE_UP}")
    liquid_q(bank, "ibuprofen 150 mg PO every 6 hours as needed for pain or fever", "ibuprofen oral suspension 100 mg/5 mL", 150, "mg", 100, "mg", 5, 7.5,
             f"The units match. {SIZE_UP}")
    liquid_q(bank, "furosemide 25 mg PO daily", "furosemide oral solution 10 mg/mL", 25, "mg", 10, "mg", 1, 2.5,
             f"The units match. No number after the slash means Q is 1 mL. {SIZE_UP}")
    liquid_q(bank, "phenytoin 100 mg PO three times a day", "phenytoin oral suspension 125 mg/5 mL", 100, "mg", 125, "mg", 5, 4,
             f"The units match. {SIZE_DN}")
    liquid_q(bank, "potassium chloride 30 mmol PO daily", "potassium chloride oral solution 20 mmol/15 mL", 30, "mmol", 20, "mmol", 15, 22.5,
             f"The units match: mmol and mmol. Q is 15 mL this time, because the label says 20 mmol in 15 mL. {SIZE_UP} 22.5 mL is not on a line of the cup, so measure it in an oral syringe. Then dilute it as the label says.")
    liquid_q(bank, "acetaminophen 100 mg PO every 6 hours as needed for pain or fever", "acetaminophen oral liquid 160 mg/5 mL", 100, "mg", 160, "mg", 5, 3.1,
             f"The units match. {SIZE_DN}")
    liquid_q(bank, "acetaminophen 40 mg PO every 6 hours as needed for pain or fever", "acetaminophen infant drops 80 mg/mL", 40, "mg", 80, "mg", 1, 0.5,
             f"The units match. {SIZE_DN} Write 0.5, never .5. Do not write 0.50. Two decimal places is the most you keep, and a zero at the end is never written. Use a 1 mL oral syringe.")
    liquid_q(bank, "morphine 8 mg PO every 4 hours as needed for pain", "morphine oral solution 5 mg/mL", 8, "mg", 5, "mg", 1, 1.6,
             f"The units match. {SIZE_UP} Morphine is a high-alert medication. Follow your agency’s double-check policy.")
    liquid_q(bank, "cephalexin 0.5 g PO four times a day", "cephalexin oral suspension 250 mg/5 mL", 0.5, "g", 250, "mg", 5, 10,
             f"After the fix, the units match. {SIZE_UP}")
    liquid_q(bank, "acetaminophen 50 mg PO every 6 hours as needed for pain or fever", "acetaminophen infant drops 80 mg/mL", 50, "mg", 80, "mg", 1, 0.63,
             f"The units match. {SIZE_DN} Use a 1 mL oral syringe.")
    assert fmt(375 / 125 * 75) == "225" and rnd(125 / 375 * 5, 1) == 1.7 and fmt(375 / 125 * 5) == "15" and fmt(750 / 125 * 5) == "30"
    bank.mc("Order: <strong>cefprozil 375 mg PO every 12 hours</strong>. Label: <strong>cefprozil oral suspension 125 mg/5 mL · 75 mL bottle</strong>. A classmate’s answer is 225 mL. What went wrong?",
            ["They divided the dose on hand by the dose ordered.",
             "They used the total in the bottle as the quantity.",
             "They used the dose for the whole day, not one dose.",
             "They rounded the answer before the last step."], "b",
            "<strong>B is correct.</strong> 375 ÷ 125 × 75 = 225. The 75 mL is the size of the bottle. Q is the 5 mL in the strength: 375 ÷ 125 × 5 = 15 mL. An answer bigger than the whole bottle is a warning. <strong>A is incorrect:</strong> that would give about 1.7 mL. <strong>C is incorrect:</strong> 375 mg every 12 hours is 750 mg a day, which would give 750 ÷ 125 × 5 = 30 mL. <strong>D is incorrect:</strong> there is nothing to round.")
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
<li>Guess the size of an answer first, so that you catch a slip.</li>
<li>Work out what dose a family gave at home, and teach them to measure in mL.</li>
</ol>
<p>You need {ch_link(3)} for reading the strength and {ch_link(4)} for the formula.</p>"""

    s51 = f"""<h2>5.1 The Same Formula</h2>
<p>You already know the formula. Nothing about it changes.</p>
{FORMULA}
<p>Only one thing is new. For tablets, Q was always 1. For liquids, <strong>Q is the number of mL in the strength</strong> (Table 5.1).</p>
{table("Table 5.1 Finding H and Q on an oral liquid", ["The label says", "H", "Q"], [
    ["amoxicillin 250 mg/5 mL", "250 mg", "5 mL"],
    ["acetaminophen 160 mg/5 mL", "160 mg", "5 mL"],
    ["lactulose 10 g/15 mL", "10 g", "15 mL"],
    ["furosemide 10 mg/mL", "10 mg", "1 mL"],
], row_head=True)}
<p class="sm-say">Read the slash as “in”. 250 mg/5 mL is 250 mg in 5 mL.</p>
{box("clinical-safety", "The bottle size is not Q", "<p>Q is the volume that H comes in. There are 250 mg in every 5 mL, not in the whole 150 mL bottle. The bottle size is not part of the strength, so it is not used in the formula.</p>")}
<p>The answer is now in mL. Round it once, at the end, as in {ch_link(1)}. 1 mL or more: keep one decimal place. Under 1 mL: keep two decimal places.</p>"""

    ex1 = liquid_example(1, "A simple order", "The order and the label are both in mg.",
                         "amoxicillin 500 mg PO every 8 hours", "amoxicillin oral suspension 250 mg/5 mL",
                         500, "mg", 250, "mg", 5, 10,
                         "<p>The units match: mg and mg.</p><p>D is bigger than H, so the answer must be more than 5 mL. It is.</p><p>10 mL is easy to measure in an oral syringe or a medicine cup.</p>",
                         "Give 10 mL.")
    s52 = f"""<h2>5.2 Find, Plug, Check</h2>
<p>The three steps are the same as always.</p>
<ol class="steps">
<li><strong>Find.</strong> Find D on the order. Find H and Q in the strength on the label.</li>
<li><strong>Plug.</strong> Type D ÷ H × Q = on your calculator. Round at the end.</li>
<li><strong>Check.</strong> Ask the five survival questions in <a href="#s5-6">5.6</a>. Do this before you give anything.</li>
</ol>
<p class="sm-next">Figure 5.1 shows Example 1 in a medicine cup.</p>
{beside(ex1, fig("fig_ch05_cup", "Figure 5.1", "Example 1 in a medicine cup: 10 mL.",
     "Drawing of a medicine cup with a line every 5 mL, from 5 mL to 30 mL. The liquid reaches the 10 mL line, and a red arrow points to it. Beside it: the order says amoxicillin 500 mg. The label says 250 mg/5 mL. Put the cup on a flat surface. Read the line at eye level. Below: 500 divided by 250 times 5 equals 10. Give 10 mL."))}"""

    ex2 = liquid_example(2, "When Q is not 5", "The strength on this label is 10 g in 15 mL.",
                         "lactulose 20 g PO daily", "lactulose oral solution 10 g/15 mL", 20, "g", 10, "g", 15, 30,
                         "<p>The units match: g and g.</p><p>D is bigger than H, so the answer must be more than 15 mL. It is.</p><p>30 mL fills a medicine cup. That is a normal amount for this medication.</p>",
                         "Give 30 mL.")
    ex3 = liquid_example(3, "An answer that needs rounding", "The calculator gives two decimal places. You can only measure one.",
                         "acetaminophen 200 mg PO every 6 hours as needed for pain or fever", "acetaminophen oral liquid 160 mg/5 mL", 200, "mg", 160, "mg", 5, 6.3,
                         "<p>The units match: mg and mg.</p><p>D is bigger than H, so the answer must be more than 5 mL. It is.</p>",
                         "Give 6.3 mL.")
    ex4 = liquid_example(4, "A dose under 1 mL", "Infant drops are strong. The doses are small.",
                         "acetaminophen 60 mg PO every 6 hours as needed for pain or fever", "acetaminophen infant drops 80 mg/mL", 60, "mg", 80, "mg", 1, 0.75,
                         "<p>The units match: mg and mg.</p><p>D is smaller than H, so the answer must be less than 1 mL. It is.</p><p>A dose under 1 mL keeps two decimal places. 0.75 already has two, so there is nothing to round.</p><p>Use a 1 mL oral syringe.</p>",
                         "Give 0.75 mL.")
    ex5 = liquid_example(5, "The units do not match (mcg and mg)", "The order is in mcg. The label is in mg.",
                         "digoxin 125 mcg PO daily", "digoxin oral solution 0.05 mg/mL", 125, "mcg", 0.05, "mg", 1, 2.5,
                         "<p>The units match now: mg and mg.</p><p>D is bigger than H, so the answer must be more than 1 mL. It is.</p><p>Count the decimal places as you type 0.125 and 0.05.</p>",
                         "Give 2.5 mL.")
    s53 = f"""<h2>5.3 Worked Examples</h2>
<p>Same formula. Same three steps. Press the keys as you read.</p>
{ex2}{ex3}{ex4}{ex5}"""

    assert 200 / 125 * 5 == 8 and 75 / 125 * 5 == 3 and 750 / 125 * 5 == 30
    ex6 = ex("ex6", 6, "The guess catches a slip", "The calculator works out what you type, right or wrong.", [
        ("Guess", "<p>75 is less than 125, so the answer is less than 5 mL. It is a bit more than half, so it is a bit more than 2.5 mL.</p>"),
        ("Plug", keys(["750", "÷", "125", "×", "5"], "30") + stop("Stop. 30 mL is nowhere near the guess.") + "<p>Look at the keys. The first number is 750, not 75. Clear the calculator and start again.</p>" + keys(["75", "÷", "125", "×", "5"], "3")),
        ("Check", "<p>3 mL is less than 5 mL and a bit more than 2.5 mL. It matches the guess.</p>"),
        ("Give", give("Give 3 mL.")),
    ], cards=pair("phenytoin 75 mg PO twice a day", "phenytoin oral suspension 125 mg/5 mL"))
    s54 = f"""<h2>5.4 Estimate First</h2>
<p>To estimate is to make a rough guess. Do it before you touch the calculator. It takes a few seconds, and it catches a wrong key, a lost decimal point or a formula typed upside down.</p>
<div class="sm-wrap">
{fig("fig_ch05_estimate", "Figure 5.2", "The mg and the mL grow together. 200 mg is between 125 and 250, so the dose is between 5 and 10 mL.",
     "A ruler with mg along the top and mL along the bottom, for the label clarithromycin 125 mg in 5 mL. 0 mg is above 0 mL. 125 mg is above 5 mL. 250 mg is above 10 mL. A red marker shows the order, 200 mg. It is between 125 and 250, a little past the middle. Below: my guess is between 5 and 10 mL, about 8. The calculator says 8 mL.")}
<ol class="steps">
<li><strong>Start with the label.</strong> 125 mg is in 5 mL.</li>
<li><strong>Double it, or take half.</strong> 250 mg is in 10 mL. About 60 mg is in 2.5 mL.</li>
<li><strong>Find the order between them.</strong> 200 mg is between 125 mg and 250 mg. So the dose is between 5 mL and 10 mL.</li>
<li><strong>Say your guess.</strong> “More than 5, less than 10.” That is enough. It does not need to be exact.</li>
<li><strong>Now plug.</strong> 200 ÷ 125 × 5 = 8. It is where you said it would be.</li>
</ol>
<p>Match the units first. A guess with mg and mcg mixed is no help.</p>
</div>
{table("Table 5.2 Guesses you can make in your head", ["If the order is", "The dose is", "For 125 mg/5 mL"], [
    ["the same as H", "Q", "125 mg is 5 mL"],
    ["twice H", "twice Q", "250 mg is 10 mL"],
    ["half of H", "half of Q", "62.5 mg is 2.5 mL"],
    ["one tenth of H", "one tenth of Q", "12.5 mg is 0.5 mL"],
    ["between two of these", "between those two", "200 mg is between 5 mL and 10 mL"],
], row_head=True)}
<p>This works for tablets and injections too. With 10 mg/mL, 10 mg is 1 mL, so 4 mg must be less than 1 mL.</p>
{box("clinical-safety", "A guess is only a check", "<p>Never measure or give a guess. Give the dose you calculated, after it matches your guess. If they do not match, start again. If they still do not match, ask.</p>")}
{ex6}"""

    assert 5 / 1 * 80 == 400 and 5 / 5 * 160 == 160 and 400 / 160 == 2.5
    ex7 = ex("ex7", 7, "What did the child get?", "A parent says, “I gave one teaspoon.” The bottle at home is infant drops.", [
        ("Change the spoon", "<p>1 teaspoon is 5 mL.</p>"),
        ("Find", "<p>The label says 80 mg/mL. H = 80 mg and Q = 1 mL.</p>"),
        ("Plug", keys(["5", "÷", "1", "×", "80"], "400 mg")),
        ("Check", "<p>1 mL is 80 mg, so 5 mL is five times as much. It is.</p><p>The dose for this child was 160 mg.</p>" + stop("Stop. 400 mg is two and a half times the dose.")),
        ("Answer", give("The child got about 400 mg.") + "<p>“About”, because a kitchen spoon may hold more or less than 5 mL.</p>"),
    ], cards=pair("acetaminophen 160 mg PO every 6 hours as needed for fever", "acetaminophen infant drops 80 mg/mL"))
    shome = f"""<h2>5.5 Dosing at Home</h2>
<p>At home, there is no nurse to measure the dose. In one study, 2110 parents each measured nine doses. More than 8 out of 10 made at least one error. There were many more errors with a cup than with an oral syringe ({YIN_CITE}).</p>
<p>So you have two jobs. Work out what was really given, and teach the family to measure in mL.</p>
<h3>When a family says “a teaspoon”</h3>
<p>Table 5.3 changes spoons to mL. Use it to understand what a person tells you. Never use it to teach a dose.</p>
{table("Table 5.3 Spoons in mL", ["The person says", "In mL"], [
    ["half a teaspoon", "2.5 mL"], ["1 teaspoon (tsp)", "5 mL"], ["1 tablespoon (tbsp)", "15 mL"]], row_head=True)}
<p>Then turn the formula around. You know the mL. You want the mg.</p>
{sform("What was given?", ["mL given ÷ Quantity × Dose on hand = Dose given"])}
{beside(ex7, fig("fig_ch05_spoon", "Figure 5.3", "Example 7: one teaspoon from two bottles.",
     "Two spoons, each with 5 mL. The first is filled from the 160 mg in 5 mL suspension and holds 160 mg. The second is filled from the 80 mg in 1 mL infant drops and holds 400 mg. A bar under each spoon shows the dose. The second bar is two and a half times as long."))}
{box("clinical-safety", "If too much was given", f"<p>Do not wait for the child to look sick. In hospital, tell the prescriber right away. At home, the family calls a poison centre right away: <strong>1-844-764-7669</strong>, or <strong>1-800-463-5060</strong> in Quebec ({POISON_CITE}). If the person will not wake up, has a seizure or has trouble breathing, call 911 first.</p>")}
<h3>Teach it in mL</h3>
<ol class="steps">
<li><strong>Say the dose in mL only.</strong> “Give 3 mL.” Do not say teaspoon.</li>
<li><strong>Give the right tool.</strong> An oral syringe marked in mL. Never a kitchen spoon.</li>
<li><strong>Show the line.</strong> Point to 3 mL on that syringe.</li>
<li><strong>Ask them to show you.</strong> “Please draw up the dose, so I know I explained it well.”</li>
<li><strong>Write it down.</strong> The name on the bottle, the mL, how often, and the most in one day.</li>
</ol>
<p>If they buy a new bottle, the strength may be different. Then the mL is different too. Tell them to check with the pharmacist first.</p>"""

    s55 = f"""<h2>5.6 Survival Checks</h2>
<p>Ask these five questions every time, before you give anything.</p>
{checks([
    ("Do the units match?", [f"mg with mg. g with g. If they do not match, change D to the label’s unit first. See {ch_link(2)}."]),
    ("Did H and Q come from the strength?", ["250 mg/5 mL means H is 250 mg and Q is 5 mL. The size of the bottle is not Q."]),
    ("Does the size make sense?", ["If D is bigger than H, the answer must be more than Q. If D is smaller than H, the answer must be less than Q. If they are the same, the answer is Q.",
                                   "Most oral liquid doses are 30 mL or less. More than 30 mL is a red flag."]),
    ("Did you round once, at the end?", ["1 mL or more: one decimal place. Under 1 mL: two decimal places."]),
    ("Can you measure it?", ["Use an oral syringe or a medicine cup marked in mL. Use an oral syringe for any dose that is not on a line of the cup. Table 5.4 shows which size.", "Never use an injection syringe for an oral liquid."]),
])}
<h3>Which oral syringe?</h3>
<p>Your answer has to be measured. This book’s rounding rules fit the syringes in Table 5.4. Choose the smallest one that holds the whole dose. Exactly 1 mL fits a 1 mL syringe.</p>
{table("Table 5.4 Common oral syringes and what they can measure", ["Your answer is", "Use", "Often marked every", "Example"], [
    ["Under 1 mL", "1 mL oral syringe", "0.01 mL", "0.75 mL is on a line."],
    ["1 mL to 3 mL", "3 mL oral syringe", "0.1 mL", "2.5 mL is on a line."],
    ["More than 3 mL, up to 5 mL", "5 mL oral syringe", "0.2 mL", "4.7 mL is halfway between the 4.6 and 4.8 lines."],
    ["More than 5 mL, up to 10 mL", "10 mL oral syringe", "0.2 mL", "6.3 mL is halfway between the 6.2 and 6.4 lines."],
    ["More than 10 mL", "A bigger oral syringe, or a medicine cup if the dose is on a line", "1 mL or more", "30 mL is on a line of the cup."],
], row_head=True)}
<p>Brands are marked differently. Some 5 mL oral syringes have a line every 0.1 mL, and some 10 mL ones have a line only every 0.5 mL. Look at the lines before you draw up. If you cannot measure the dose with the syringe in your hand, get a different one. Never round the dose again to fit the syringe.</p>
{box("clinical-safety", "Oral syringes only", "<p>An oral syringe cannot be attached to an IV line. That is on purpose. It stops an oral liquid from being given into a vein by mistake.</p>")}
{box("clinical-judgment", "Shake it first", "<p>Many oral liquids are suspensions. The drug sinks to the bottom of the bottle. Does the label say to shake it? Shake it well before you measure. If you do not, the dose will be wrong, even when your math is right.</p>")}
{box("canadian-context", "Two strengths of the same drug", f"<p>In Canada, liquid acetaminophen for children is sold as a 160 mg/5 mL suspension and as 80 mg/mL infant drops ({APAP_KIDS}). 160 mg/5 mL is 32 mg in each mL, so the drops are two and a half times stronger. The same volume from the wrong bottle is the wrong dose. Read the strength, and teach families to use the syringe that came with their bottle.</p>")}"""

    s56 = f"""<h2>5.7 Plug It In</h2>
<p>Try the formula with your own numbers. The tool shows the keys to press, rounds the answer and runs the first survival checks.</p>
<p class="note">This is a practice tool for learning. Do not use it for patient care.</p>
{plugml("oral", "5.6")}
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
<ul><li>1 mL or more: one decimal place. Under 1 mL: two.</li></ul>
<h3>Estimate first</h3>
<ul><li>Double the label, or take half. Is the order between them? Say your guess, then plug.</li></ul>
<h3>What was given at home?</h3>
<ul><li>mL given ÷ Q × H = dose given. 1 teaspoon is 5 mL. 1 tablespoon is 15 mL.</li></ul>
<h3>The five survival checks</h3>
<ol><li>Do the units match?</li><li>Did H and Q come from the strength?</li><li>Does the size make sense?</li><li>Did you round once, at the end?</li><li>Can you measure it? Use the smallest oral syringe that holds the dose, or a medicine cup, marked in mL.</li></ol>
<h3>Red flags</h3>
<ul><li>More than 30 mL of an oral liquid for one dose.</li></ul>
<p class="sm-say">A red flag means: Stop. Recheck. Ask.</p>
</div>
{next_row(N)}"""

    practice = """<p>Use your calculator. Round once, at the end: one decimal place for 1 mL or more, two decimal places for under 1 mL. Every question shows the full solution.</p>
<p>Questions 11 and 12 are about catching a wrong answer and measuring a dose.</p>"""


    terms = [
        {"t": "teaspoon and tablespoon", "d": "Home measures. 1 teaspoon is 5 mL and 1 tablespoon is 15 mL. Use them to understand what a person tells you. Always teach the dose in mL."},
        {"t": "oral liquid", "d": "A medication that is swallowed as a liquid. Solutions, suspensions and drops are all oral liquids."},
        {"t": "estimate", "d": "A rough guess at the answer, made before you calculate. If the answer is not close to the guess, start again."},
        {"t": "suspension", "d": "An oral liquid in which the drug floats as tiny particles. It must be shaken before it is measured."},
        {"t": "solution", "d": "A liquid in which the drug is fully dissolved."},
        {"t": "strength", "d": "How much drug is in each tablet, capsule or set volume of liquid. It is printed on the label, for example 250 mg/5 mL. It gives you H and Q."},
        {"t": "dose on hand (H)", "d": "The amount of drug named in the strength, such as the 250 mg in 250 mg/5 mL. In heparin 25 000 units in 500 mL, H is 25 000 units."},
        {"t": "quantity (Q)", "d": "The amount that H comes in, such as the 5 mL in 250 mg/5 mL, or 1 tablet. H and Q always come from the same strength."},
        {"t": "oral syringe", "d": "A syringe made for oral liquids. It is marked in mL and cannot be attached to an IV line."},
        {"t": "medicine cup", "d": "A small cup marked in mL, usually up to 30 mL. If the dose is not on a line of the cup, use an oral syringe."},
        {"t": "infant drops", "d": "A strong oral liquid made for babies, given in very small volumes with a 1 mL oral syringe."},
        {"t": "high-alert medication", "d": "A medication that can cause serious harm if it is given in error, such as insulin, heparin or an opioid. Follow your agency’s double-check policy."},
        {"t": "red flag", "d": "A sign that an answer may be wrong. It means: Stop. Recheck. Ask."},
        {"t": "dose ordered (D)", "d": "The amount of drug the prescriber wants the patient to get in one dose. On a simple order, it is the number and unit right after the drug name. If its unit does not match the label, change D to the label’s unit."},
    ]
    pages = [
        ("s5-1", "5.1 The Same Formula", "text", s51),
        ("s5-2", "5.2 Find, Plug, Check", "text", s52),
        ("s5-3", "5.3 Worked Examples", "text", s53),
        ("s5-4", "5.4 Estimate First", "text", s54),
        ("s5-5", "5.5 Dosing at Home", "text", shome),
        ("s5-6", "5.6 Survival Checks", "text", s55),
        ("plug-it-in", "5.7 Plug It In", "text", s56),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    doc = shell.chapter(N, "Chapter 5 of Survival Math: A Canadian Open Text. Oral liquid doses with the one formula: dose ordered ÷ dose on hand × quantity, where the quantity is in mL.",
                        ["Oral liquids use the same formula as tablets. The only change is Q. It is now the number of mL in the strength on the label.",
                         "The answer is in mL, so this is also where you start rounding. You will also learn to estimate: to guess the answer before you calculate it."],
                        pages, bank, terms, outcomes=outcomes, tool={"id": "plug-it-in", "label": "Plug It In"}, search_hint="e.g. suspension, mL")
    return FILES[N], doc, bank
