"""Chapter 6: Injections."""
from lib import *

N = 6


def build(shell):
    bank = Bank()
    DN = "The order is smaller than H, so the answer must be less than Q. It is."
    UP = "The order is bigger than H, so the answer must be more than Q. It is."
    HA = "Follow your agency’s double-check policy for opioids."
    liquid_q(bank, "morphine 5 mg IV every 4 hours as needed", "morphine 10 mg/mL · 1 mL ampoule", 5, "mg", 10, "mg", 1, 0.5,
             f"The units match. {DN} Under 1 mL, so use a 1 mL syringe. {HA}")
    liquid_q(bank, "hydromorphone 0.5 mg subcut every 3 hours as needed", "hydromorphone 2 mg/mL · 1 mL ampoule", 0.5, "mg", 2, "mg", 1, 0.25,
             f"The units match. {DN} Under 1 mL, so use a 1 mL syringe. {HA}")
    liquid_q(bank, "furosemide 20 mg IV now", "furosemide 10 mg/mL · 2 mL vial", 20, "mg", 10, "mg", 1, 2,
             f"The units match. {UP} The vial holds 2 mL, so this dose is one full vial. Use a 3 mL syringe.")
    liquid_q(bank, "ondansetron 8 mg IV now", "ondansetron 2 mg/mL · 4 mL vial", 8, "mg", 2, "mg", 1, 4,
             f"The units match. {UP} The vial holds 4 mL, so this dose is one full vial. Use a 5 mL syringe.")
    liquid_q(bank, "haloperidol 2 mg IM now", "haloperidol 5 mg/mL · 1 mL ampoule", 2, "mg", 5, "mg", 1, 0.4,
             f"The units match. {DN} Under 1 mL, so use a 1 mL syringe.")
    liquid_q(bank, "gentamicin 60 mg IV every 8 hours", "gentamicin 40 mg/mL · 2 mL vial", 60, "mg", 40, "mg", 1, 1.5,
             f"The units match. {UP} Use a 3 mL syringe.")
    liquid_q(bank, "gentamicin 70 mg IV every 8 hours", "gentamicin 80 mg/2 mL vial", 70, "mg", 80, "mg", 2, 1.8,
             f"The units match. Q is 2 mL this time. {DN} Use a 3 mL syringe.")
    liquid_q(bank, "morphine 2 mg IV every 2 hours as needed", "morphine 15 mg/mL · 1 mL ampoule", 2, "mg", 15, "mg", 1, 0.13,
             f"The units match. {DN} Under 1 mL, so use a 1 mL syringe. {HA}")
    liquid_q(bank, "heparin 7500 units subcut every 12 hours", "heparin 10\u00a0000 units/mL · 1 mL vial", 7500, "units", 10000, "units", 1, 0.75,
             f"Units with units. {DN} Under 1 mL, so use a 1 mL syringe. Heparin is a high-alert medication. Read the strength on the vial twice.")
    liquid_q(bank, "tranexamic acid 1 g IV now", "tranexamic acid 100 mg/mL · 10 mL vial", 1, "g", 100, "mg", 1, 10,
             f"After the fix, the units match. {UP} The vial holds 10 mL, which is 1000 mg, so this dose is one full vial.")
    bank.mc("Order: <strong>an injection to be given subcut</strong>. Your answer is <strong>2.4 mL</strong>. What do you do?",
            ["Give it in one subcut site. The math has been done.",
             "Stop. Recheck the order, the label and your math, then ask.",
             "Give 1 mL now and leave the rest for the next dose.",
             "Change the route to IM so that the volume fits."], "b",
            "<strong>B is correct.</strong> More than 1 mL for one subcut injection is a red flag in this book. It may be a calculation error, the wrong strength, or a dose that needs a different plan. Stop, recheck, then ask pharmacy or the prescriber. <strong>A is incorrect:</strong> it ignores the red flag. <strong>C is incorrect:</strong> that gives part of a dose that was not ordered. <strong>D is incorrect:</strong> only the prescriber can change the route.")
    assert fmt(10 / 4 * 1) == "2.5" and fmt(4 / 10 * 1) == "0.4"
    bank.mc("Order: <strong>morphine 4 mg IV</strong>. Label: <strong>morphine 10 mg/mL</strong>. A classmate’s answer is 2.5 mL. What went wrong?",
            ["They forgot to change the order from mg into mcg.",
             "They used the size of the ampoule as the quantity.",
             "They rounded the answer up to one decimal place.",
             "They divided the dose on hand by the dose ordered."], "d",
            "<strong>D is correct.</strong> 10 ÷ 4 × 1 = 2.5. The right way is D ÷ H × Q: 4 ÷ 10 × 1 = 0.4 mL. The size check catches it: the order is smaller than H, so the answer must be less than 1 mL. <strong>A is incorrect:</strong> both are in mg. <strong>B is incorrect:</strong> Q is 1 mL either way. <strong>C is incorrect:</strong> rounding does not turn 0.4 into 2.5.")

    outcomes = f"""<h2>What You Will Be Able To Do</h2>
<p>When you finish this chapter and its practice questions, you will be able to:</p>
<ol class="steps">
<li><strong>Find</strong> D on the order, and H and Q on a vial or an ampoule.</li>
<li><strong>Plug</strong> them into the one formula.</li>
<li><strong>Round</strong> the answer to fit the syringe.</li>
<li><strong>Check</strong> that the volume is safe for the route.</li>
</ol>
<p>This is the same math as {ch_link(5)}. What changes is the syringe and the stakes. An injection cannot be taken back.</p>"""

    s61 = f"""<h2>6.1 The Same Formula Again</h2>
<p>Injections use the formula you already know.</p>
{FORMULA}
<p>H and Q come from the strength on the vial or ampoule.</p>
{table("Table 6.1 Finding H and Q on a vial or an ampoule", ["The label says", "H", "Q"], [
    ["morphine 10 mg/mL", "10 mg", "1 mL"],
    ["furosemide 10 mg/mL", "10 mg", "1 mL"],
    ["gentamicin 80 mg/2 mL", "80 mg", "2 mL"],
    ["heparin 1000 units/mL", "1000 units", "1 mL"],
])}
<p>The formula works with any unit, as long as D and H are in the same one. Units with units. mg with mg.</p>
{box("clinical-safety", "One drug, many strengths", "<p>Morphine for injection comes in more than one strength. So do many other drugs. Read the strength on the vial in your hand every time. Do not use the one you remember.</p>")}
<p>Insulin has its own chapter, because it is measured with its own syringe. See {ch_link(12)}. Heparin infusions are in {ch_link(13)}.</p>"""

    s62 = f"""<h2>6.2 Pick the Syringe</h2>
<p>Your answer has to be drawn up in a real syringe. The syringe decides how you round.</p>
{table("Table 6.2 Syringes and rounding", ["Your answer is", "Use", "The syringe is marked every", "Round to"], [
    ["Under 1 mL", "1 mL syringe", "0.01 mL", "Two decimal places"],
    ["1 mL to 3 mL", "3 mL syringe", "0.1 mL", "One decimal place"],
    ["More than 3 mL", "5 mL or 10 mL syringe", "0.2 mL", "One decimal place"],
])}
<p>Choose the smallest syringe that holds the dose. A small dose in a big syringe is hard to measure.</p>
<p class="sm-say">Under 1 mL: two decimal places. 1 mL or more: one decimal place.</p>
{fig("fig_ch06_syringes", "Figure 6.1", "The syringe decides how you round. Read the dose at the front edge of the stopper.",
     "Pixel drawing of two syringes drawn to scale. The first is a 1 mL syringe with a line every 0.01 mL and a number every 0.1 mL. It is filled to 0.4 mL: 4 mg from 10 mg/mL, 4 divided by 10 times 1 equals 0.4. The second is a 3 mL syringe with a line every 0.1 mL and a number every 0.5 mL. It is filled to 1.9 mL: 75 mg from 80 mg/2 mL, 75 divided by 80 times 2 equals 1.875, which rounds to 1.9. On each syringe a red line marks the dose at the front edge of the stopper.")}
{box("scope-in-practice", "Your school’s rules win", "<p>Syringes are not all marked the same way. If your instructor or your agency rounds differently, use their rule.</p>")}"""

    ex1 = liquid_example(1, "A dose under 1 mL", "The order is smaller than the strength on the ampoule.",
                         "morphine 4 mg IV every 4 hours as needed for pain", "morphine 10 mg/mL · 1 mL ampoule",
                         4, "mg", 10, "mg", 1, 0.4,
                         "<p>The units match: mg and mg.</p><p>The order is smaller than H, so the answer must be less than 1 mL. It is.</p><p>Under 1 mL, so use a 1 mL syringe. Write 0.4, never .4.</p><p>Morphine is a high-alert medication. Follow your agency’s double-check policy.</p>",
                         "Give 0.4 mL.")
    s63 = f"""<h2>6.3 Find, Plug, Check</h2>
<p>The three steps are the same as always.</p>
<ol class="steps">
<li><strong>Find.</strong> Find D on the order. Find H and Q in the strength on the vial or ampoule.</li>
<li><strong>Plug.</strong> Type D ÷ H × Q = on your calculator. Round at the end to fit the syringe.</li>
<li><strong>Check.</strong> Ask the five survival questions in <a href="#s6-5">6.5</a>. Do this before you draw up anything.</li>
</ol>
{ex1}"""

    ex2 = liquid_example(2, "A larger volume", "The order is bigger than the strength.",
                         "furosemide 40 mg IV now", "furosemide 10 mg/mL · 4 mL vial", 40, "mg", 10, "mg", 1, 4,
                         "<p>The units match: mg and mg.</p><p>The order is bigger than H, so the answer must be more than 1 mL. It is.</p><p>The vial holds 4 mL, so this dose is one full vial. Use a 5 mL syringe.</p>",
                         "Give 4 mL.")
    ex3 = liquid_example(3, "Rounding to one decimal place", "The strength on this vial is 80 mg in 2 mL.",
                         "gentamicin 75 mg IV every 8 hours", "gentamicin 80 mg/2 mL vial", 75, "mg", 80, "mg", 2, 1.9,
                         "<p>The units match: mg and mg.</p><p>The order is a little smaller than H, so the answer must be a little less than 2 mL. It is.</p><p>Use a 3 mL syringe.</p>",
                         "Give 1.9 mL.")
    ex4 = liquid_example(4, "Rounding to two decimal places", "The calculator gives a long answer under 1 mL.",
                         "ketorolac 10 mg IV every 6 hours as needed", "ketorolac 30 mg/mL · 1 mL vial", 10, "mg", 30, "mg", 1, 0.33,
                         "<p>The units match: mg and mg.</p><p>The order is smaller than H, so the answer must be less than 1 mL. It is.</p><p>Use a 1 mL syringe.</p>",
                         "Give 0.33 mL.")
    ex5 = liquid_example(5, "The units do not match (g and mg)", "The order is in g. The label is in mg.",
                         "calcium gluconate 1 g IV now", "calcium gluconate 100 mg/mL · 10 mL vial", 1, "g", 100, "mg", 1, 10,
                         "<p>The units match now: mg and mg.</p><p>The order is bigger than H, so the answer must be more than 1 mL. It is.</p><p>The vial holds 10 mL. At 100 mg in each mL, that is 1000 mg. So one full vial is right.</p>",
                         "Give 10 mL.")
    ex6 = liquid_example(6, "A subcut dose of heparin", "Heparin is ordered in units. The formula works the same way.",
                         "heparin 5000 units subcut every 12 hours", "heparin 10\u00a0000 units/mL · 1 mL vial",
                         5000, "units", 10000, "units", 1, 0.5,
                         "<p>Units with units.</p><p>The order is half of H, so the answer must be half of 1 mL. It is.</p><p>Use a 1 mL syringe. Read the strength on the vial again before you draw up.</p>",
                         "Give 0.5 mL.")
    s64 = f"""<h2>6.4 Worked Examples</h2>
<p>Same formula. Same three steps. Press the keys as you read.</p>
{ex2}{ex3}{ex4}{ex5}{ex6}
{box("clinical-safety", "Heparin: ten times the dose", "<p>Heparin vials come in 1000 units/mL and in 10 000 units/mL, and they look alike. The same volume from the stronger vial is ten times the dose.</p><p>Read the strength on the label every time. Heparin is a high-alert medication: follow your agency’s double-check policy.</p>")}"""

    s65 = f"""<h2>6.5 Survival Checks</h2>
<p>Ask these five questions every time, before you draw up anything.</p>
{checks([
    ("Do the units match?", [f"mg with mg. Units with units. If they do not match, fix the order first. See {ch_link(2)}."]),
    ("Is this the strength in your hand?", ["Read the strength on the vial or ampoule, not the one you remember. Take H and Q from the same strength."]),
    ("Does the size make sense?", ["If the order is bigger than H, the answer must be more than Q. If the order is smaller than H, the answer must be less than Q."]),
    ("Is it rounded for the syringe?", ["Under 1 mL: two decimal places, in a 1 mL syringe. 1 mL or more: one decimal place."]),
    ("Is the volume right for the route?", ["In this book these are red flags: more than 1 mL for one subcut injection, more than 3 mL in one IM site, or a dose that needs more than one vial or ampoule.",
                                            "A red flag means stop and recheck. It does not always mean the answer is wrong. Limits are lower for children and for small muscles. Follow your agency’s policy."]),
])}
{box("clinical-safety", "High-alert medications", "<p>Opioids, insulin and heparin can cause serious harm if the dose is wrong. Most agencies require an independent double check for some or all of them. Know your agency’s list and follow it every time.</p>")}
{box("clinical-safety", "When an answer fails a check", "<ol><li>Stop. Do not draw it up.</li><li>Start again from the order and the label.</li><li>Still fails? Ask pharmacy, the prescriber or your instructor.</li></ol>")}"""

    s66 = f"""<h2>6.6 Plug It In</h2>
<p>Try the formula with your own numbers. The tool shows the keys to press, rounds the answer, picks a syringe and checks the volume for the route.</p>
<p class="note">This is a practice tool for learning. Do not use it for patient care.</p>
{plugml("inj", "6.5", routes=[("iv", "IV"), ("im", "IM"), ("subcut", "Subcut")])}
<h3>Numbers to try</h3>
<ul>
<li>Order 4 mg. Label 10 mg in 1 mL. Route IV.</li>
<li>Order 75 mg. Label 80 mg in 2 mL. Route IV. Watch the rounding.</li>
<li>Order 10 mg. Label 30 mg in 1 mL. Route IV. Why two decimal places?</li>
<li>Order 12 mg. Label 5 mg in 1 mL. Route subcut. What does the tool say?</li>
</ul>"""

    summary = f"""<h2>Survival Card</h2>
<p>The whole chapter on one screen. Take a screenshot.</p>
<div class="sm-card2">
<h3>The formula</h3>
{FORMULA}
<h3>Pick the syringe, then round</h3>
<ul><li>Under 1 mL: 1 mL syringe, two decimal places.</li><li>1 mL to 3 mL: 3 mL syringe, one decimal place.</li><li>More than 3 mL: 5 mL or 10 mL syringe, one decimal place.</li></ul>
<h3>The five survival checks</h3>
<ol><li>Do the units match?</li><li>Is this the strength in your hand?</li><li>Does the size make sense?</li><li>Is it rounded for the syringe?</li><li>Is the volume right for the route?</li></ol>
<h3>Red flags</h3>
<ul><li>More than 1 mL for one subcut injection.</li><li>More than 3 mL in one IM site.</li><li>More than one vial or ampoule for one dose.</li></ul>
<p>Stop. Recheck. Ask.</p>
</div>
{next_row(N)}"""

    practice = """<p>Use your calculator. Round once, at the end: two decimal places for under 1 mL, one decimal place for 1 mL or more. Every question shows the full solution.</p>
<p>Questions 11 and 12 are about catching a wrong answer.</p>"""

    references = f"""<h2>References</h2>
<div class="refs">{ISMP_REF}</div>
<h3>A note on the red flags</h3>
<p>The volume limits in this chapter (1 mL subcut, 3 mL in one IM site) are common teaching limits used so that every answer key is consistent. References and agencies differ, and limits are lower for children and small muscles. Follow your agency’s policy.</p>
<h3>Check the label</h3>
<p>The drug names and strengths in this chapter are examples for practice. Always read the label in your hand. {DPD_NOTE}</p>"""

    terms = [
        {"t": "vial", "d": "A small glass or plastic bottle with a rubber stopper. It may hold one dose or several."},
        {"t": "ampoule", "d": "A sealed glass container that holds one dose. The neck is snapped off to open it."},
        {"t": "strength", "d": "How much drug is in a set volume, such as 10 mg in 1 mL. It gives you H and Q."},
        {"t": "subcutaneous (subcut)", "d": "An injection into the fatty tissue just under the skin."},
        {"t": "intramuscular (IM)", "d": "An injection into a muscle."},
        {"t": "intravenous (IV)", "d": "An injection or infusion into a vein."},
        {"t": "1 mL syringe", "d": "A syringe marked every 0.01 mL. Used for doses under 1 mL."},
        {"t": "3 mL syringe", "d": "A syringe marked every 0.1 mL. Used for doses from 1 mL to 3 mL."},
        {"t": "red flag", "d": "A sign that an answer may be wrong. It means stop and recheck before you go on."},
        {"t": "high-alert medication", "d": "A medication that can cause serious harm if it is given in error, such as an opioid, insulin or heparin."},
        {"t": "independent double check", "d": "A second qualified person works out the dose separately, and the two answers are compared before the dose is given."},
    ]
    pages = [
        ("s6-1", "6.1 The Same Formula Again", "text", s61),
        ("s6-2", "6.2 Pick the Syringe", "text", s62),
        ("s6-3", "6.3 Find, Plug, Check", "text", s63),
        ("s6-4", "6.4 Worked Examples", "text", s64),
        ("s6-5", "6.5 Survival Checks", "text", s65),
        ("plug-it-in", "6.6 Plug It In", "text", s66),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    doc = shell.chapter(N, "Chapter 6 of Survival Math: A Canadian Open Text. Injection doses with the one formula, rounding to fit the syringe, and volume checks for subcutaneous and intramuscular routes.",
                        ["Injections use the same formula again. What is new is the syringe: it decides how you round.",
                         "You will also check that the volume is safe for the route."],
                        pages, bank, terms, tool={"id": "plug-it-in", "label": "Plug It In"}, search_hint="e.g. syringe, subcut")
    return FILES[N], doc, bank
