"""Chapter 1: Start Here: Find, Plug, Check."""
from lib import *

N = 1
# this book's rounding rules: kind -> (decimal places, unit, rule sentence)
RULES = {
    "liquid1": (1, "mL", "A liquid dose of 1 mL or more keeps one decimal place."),
    "liquid0": (2, "mL", "A liquid dose under 1 mL keeps two decimal places."),
    "pump": (0, "mL/h", "An IV pump rate is a whole number."),
    "drops": (0, "drops/min", "A gravity drip rate is a whole number."),
    "kg": (1, "kg", "A weight changed from pounds keeps one decimal place."),
}


def round_q(s, kind):
    """Returns (answer, unit, worked solution) for rounding the calculator reading s."""
    dp, unit, rule = RULES[kind]
    dec = s.split(".")[1]
    assert len(dec) > dp, (s, kind)
    assert (kind != "liquid0") == (float(s) >= 1 or kind in ("pump", "drops", "kg")), s
    nxt = int(dec[dp])
    ans = rnd(s, dp)
    up = nxt >= 5
    rat = (f"<p><b>Rule:</b> {rule}</p><p><b>Next digit:</b> {nxt}. That is "
           f"{'5 or more, so round up' if up else '4 or less, so do not change the last digit you keep'}.</p>"
           f"<p><b>{s} rounds to {fmt(ans)} {unit}.</b></p>")
    return ans, unit, rat


def build(shell):
    bank = Bank()
    RQ = [
        ("2.43", "liquid1", "You are drawing up a liquid dose. Your calculator shows <strong>2.43</strong> mL."),
        ("0.347", "liquid0", "You are drawing up an injection. Your calculator shows <strong>0.347</strong> mL."),
        ("116.67", "pump", "You are setting an IV pump. Your calculator shows <strong>116.67</strong> mL/h."),
        ("18.75", "drops", "You are counting a gravity drip. Your calculator shows <strong>18.75</strong> drops/min."),
        ("20.83", "drops", "You are counting a gravity drip. Your calculator shows <strong>20.83</strong> drops/min."),
        ("57.27", "kg", "You changed a weight from pounds to kg. Your calculator shows <strong>57.27</strong> kg."),
        ("1.25", "liquid1", "You are drawing up a liquid dose. Your calculator shows <strong>1.25</strong> mL."),
        ("0.666", "liquid0", "You are drawing up an injection. Your calculator shows <strong>0.666</strong> mL."),
    ]
    expect = [2.4, 0.35, 117, 19, 21, 57.3, 1.3, 0.67]
    for (s, kind, stem), e in zip(RQ, expect):
        ans, unit, rat = round_q(s, kind)
        assert abs(ans - e) < 1e-9, (s, ans, e)
        bank.num(stem + " What do you round it to?", ans, unit, rat)
    bank.mc("Which dose is written safely?", [".25 mg", "0.25 mg", "0.250 mg", ".250 mg"], "b",
            f"<strong>B is correct.</strong> It has a zero in front of the decimal point and no zero at the end. <strong>A is incorrect:</strong> with no leading zero, the decimal point can be missed and the dose read as 25 mg. <strong>C is incorrect:</strong> a trailing zero can be misread as a bigger number. <strong>D is incorrect:</strong> it breaks both rules. It has no leading zero and it has a trailing zero.")
    assert fmt(75 / 80) == "0.9375"
    bank.mc("Your calculation has two steps. After the first step your calculator shows 0.9375. What should you do?",
            ["Round it to 0.9 now, then carry on and do the second step.",
             "Round it to 0.94 now, then carry on and do the second step.",
             "Leave it as 0.9375, do the second step, then round the answer.",
             "Clear the screen and type 1 for the second step, as it is close."], "c",
            "<strong>C is correct.</strong> Round once, at the end. Rounding in the middle changes the final answer. <strong>A and B are incorrect:</strong> both round too early. <strong>D is incorrect:</strong> 1 is not the number your calculator gave you.")
    bank.mc("An order reads <strong>insulin 10U subcut</strong>. Why is this unsafe?",
            ["The U can be read as a zero, so the dose is read as 100.",
             "Insulin doses should be written in mL, not in units.",
             "The dose needs a decimal point and a zero, as in 10.0.",
             "The route should be written as SC, not as subcut."], "a",
            f"<strong>A is correct.</strong> A handwritten U can look like a zero, which turns 10 into 100. Write the word “units” ({ISMP_CITE}). <strong>B is incorrect:</strong> insulin is ordered in units. <strong>C is incorrect:</strong> a trailing zero makes a dose less safe, not more. <strong>D is incorrect:</strong> subcut (under the skin) is already a safe way to write the route. The danger is the U.")
    bank.mc("You find the numbers and plug them in. The answer looks much too big. What do you do first?",
            ["Stop. Ask the prescriber to change the order to a smaller dose.",
             "Round it down to a normal amount and give that instead.",
             "Ask a classmate for their answer and use that one.",
             "Stop. Clear the calculator. Find and plug the numbers again."], "d",
            "<strong>D is correct.</strong> An answer that looks wrong is a warning. Stop and start again from the order and the label. If it still looks wrong, ask. <strong>A is incorrect:</strong> the order may be right and the mistake may be yours. Recheck your own math first. <strong>B is incorrect:</strong> changing an answer to make it look normal is guessing. <strong>C is incorrect:</strong> you have not found your own mistake, and your classmate may have made one too.")

    outcomes = f"""<h2>What You Will Be Able To Do</h2>
<p>When you finish this chapter and its practice questions, you will be able to:</p>
<ol class="steps">
<li>Use the same three steps for every calculation: <strong>Find, Plug, Check</strong>.</li>
<li>Use your calculator the same safe way every time.</li>
<li>Round an answer the right way for what you are measuring.</li>
<li>Write a dose so that nobody can misread it.</li>
</ol>
<p>Every other chapter depends on this one.</p>"""

    s11 = f"""<h2>1.1 What Survival Math Means</h2>
<p>This book has two goals.</p>
<ol class="steps">
<li><strong>You survive.</strong> Medication math is in your labs, on your tests and on your licensing exam. This book helps you pass. Section <a href="#s1-6">1.6</a> shows how it fits.</li>
<li><strong>Your patients survive.</strong> A wrong dose can hurt someone. This book teaches you to catch a wrong answer before it reaches a patient.</li>
</ol>
<h3>What this book assumes</h3>
<ul>
<li>You always have a calculator. You will never have to work out a dose without one. Sometimes you make a quick guess first, to check it.</li>
<li>You can press keys in the order they are written.</li>
<li>That is all.</li>
</ul>
<p class="sm-say">You do not need to be good at math. You need to be careful.</p>
<h3>How every chapter works</h3>
<ul>
<li>Usually one formula. A few chapters have none, and a few have more than one.</li>
<li>Worked examples that show which calculator keys to press.</li>
<li>Survival checks that catch a wrong answer.</li>
<li>A practice tool, a one-screen survival card, two sets of practice questions and, from Chapter 5, cases built from a chart, an order and a label.</li>
</ul>
<p>Boxes show what matters most. <strong>Clinical safety</strong>: where a mistake can reach a patient. <strong>Clinical judgment</strong>: when the math is right, but you still need to think. <strong>Math tip</strong>: a habit that keeps the math right. <strong>Scope in practice</strong>: where your school’s or agency’s rules decide. <strong>Canadian context</strong>: what is done differently in Canada.</p>
{box("scope-in-practice", "For PN and RN students", f"<p>Chapters 1 to 15 are for all students. Registered nursing students also have <a href='{APPX_FILE}'>Appendix A</a>: titrated infusions, IV insulin, maintenance fluids for children and doses by body surface area.</p><p>If your school teaches dimensional analysis, or ratio and proportion, <a href='{OTHER_FILE}'>Appendix B</a> works the same doses each way.</p>".replace(chr(39), chr(34)))}"""

    assert fmt(400 / 200 * 1) == "2"
    first = ex("ex1", 1, "A first look", "You will learn this formula in Chapter 4. For now, just watch the three steps.", [
        ("Find", "<p>The order wants 400 mg.</p><p>The label says 200 mg in 1 tablet.</p>"),
        ("Plug", keys(["400", "÷", "200", "×", "1"], "2")),
        ("Check", "<p>Both numbers are in mg.</p><p>400 is twice as much as 200, so 2 tablets makes sense.</p>"),
        ("Give", give("Give 2 tablets.")),
    ], cards=pair("ibuprofen 400 mg PO every 6 hours as needed for pain", "ibuprofen 200 mg tablets") + "<p>PO means by mouth. Chapter 3 explains the parts of an order.</p>")
    s12 = f"""<h2>1.2 Find, Plug, Check</h2>
<p>Every calculation in this book uses the same three steps. Learn them here. Use them forever.</p>
<ol class="steps">
<li><strong>Find.</strong> Find the numbers you need. They are on the order and on the label. Write them down with their units.</li>
<li><strong>Plug.</strong> Type the numbers into the right formula on your calculator.</li>
<li><strong>Check.</strong> Ask if the answer makes sense. Ask if it is safe. Do this before you give anything.</li>
</ol>
<p>Two small steps are part of them. <strong>Fix</strong>: when you Find, read each unit. If a unit is not the one you need, change it before you Plug ({ch_link(2)}). Fix always comes before Plug. You do not need to remember this yet. Each example shows you when. <strong>Round</strong>: after you Plug, round once, at the end (1.4).</p>
{first}
{box("clinical-safety", "Check is not optional", "<p>Find and Plug get you a number. Check is what keeps the patient safe. Never skip it, even when you are busy.</p>")}"""

    assert fmt(75 / 80 * 2) == "1.875"
    s13 = f"""<h2>1.3 Calculator Habits</h2>
<p>Your calculator does the math. Your job is to type the right numbers. These five habits stop typing mistakes.</p>
{checks([
    ("Clear first.", ["Press C or AC before every calculation. A calculator can keep numbers from the last calculation."]),
    ("Type left to right.", ["Every formula in this book is typed in the order it is written. No brackets. No memory keys."]),
    ("Press = once, at the end.", ["Type the whole formula, then press =.", "Changing a unit is its own small step. Press = after it, write the answer down, then start the formula."]),
    ("Read the screen.", ["After you type each number, look at it. Is the decimal point where it should be?"]),
    ("Do it twice.", ["Clear, then type it all again. Same answer both times? Go to the next step. Different answers? Find the mistake. Start again from the formula."]),
])}
<h3>What left to right looks like</h3>
<div class="sm-wrap">
{fig("fig_ch01_keys", "Figure 1.1", "Type left to right. The numbered tags show the order of the keys.",
     "Drawing of a calculator. Its screen shows 1.875. Small tags number the keys in the order they are pressed: 7, 5, divide, 8, 0, times, 2, then equals. Above it: the formula says 75 divided by 80 times 2. Below it: press the keys in the same order, 1 to 8. Press equals once, at the end. Then read the screen: 1.875.")}
<p>A formula in this book looks like this:</p>
<p class="formula">75 ÷ 80 × 2</p>
<p>You press the keys in the same order (Figure 1.1):</p>
{keys(["75", "÷", "80", "×", "2"], "1.875")}
{box("scope-in-practice", "Which calculator?", "<p>Use a basic calculator that your school or agency allows. Your phone may not be allowed in a test or on the unit. Practise with the calculator you will really use.</p>")}
</div>"""

    assert rnd(75 / 80 * 2, 1) == 1.9 and rnd(75 / 80, 1) == 0.9 and fmt(0.9 * 2) == "1.8"
    assert rnd("39.6", 0) == 40
    assert rnd("0.342", 2) == 0.34 and rnd("83.33", 0) == 83 and rnd("31.25", 0) == 31 and rnd("84.09", 1) == 84.1
    s14 = f"""<h2>1.4 Rounding</h2>
<p>Calculators give long answers. You cannot draw up 1.875 mL. Rounding turns the answer into an amount you can measure.</p>
<p>Some answers have more than four decimal places. This book shows the first four, exactly as the screen shows them. Then it adds three dots. For example, 2 ÷ 3 shows as 0.6666…</p>
<div class="sm-keep"><h3>How to round</h3>
<div class="sm-wrap">
{fig("fig_ch01_round", "Figure 1.2", "Rounding picks the closer mark. Halfway goes up.",
     "Two number lines. The first runs from 1.8 to 1.9. A dot at 1.875 is past the halfway mark, 1.85, so it goes to 1.9. The second runs from 0.34 to 0.35. A dot at 0.342 is before the halfway mark, 0.345, so it stays at 0.34. Below: 5 or more, go up. 4 or less, stay.")}
<ol class="steps">
<li>Decide how many decimal places to keep. A decimal place is a digit after the decimal point. Use Table 1.1, after Example 3.</li>
<li>Look at the next digit. It is the first digit you will drop.</li>
<li>If it is 5 or more, round up: add 1 to the last digit you keep. If it is 4 or less, do not change the last digit you keep. Then drop every digit after it.</li>
</ol>
<p>To round to a whole number, keep no decimal places. For 62.47, cut at the decimal point: 62 | .47. The next digit is 4, so it becomes 62.</p>
<p>Rounding finds the closest number that you can measure. Figure 1.2 shows Examples 2 and 3.</p>
</div></div>
{ex("ex2", 2, "Round up", "A liquid dose of 1 mL or more keeps one decimal place.", [
    ("Find", "<p>Your calculator shows 1.875 mL.</p><p>Keep one decimal place. Cut after it: 1.8 | 75</p><p>The next digit is 7.</p>"),
    ("Round", "<p>7 is 5 or more, so round up.</p>"),
    ("Check", "<p>1.9 has one decimal place, and it is close to 1.875.</p>"),
    ("Answer", give("1.875 mL rounds to 1.9 mL.")),
])}
{ex("ex3", 3, "Leave it", "A liquid dose under 1 mL keeps two decimal places.", [
    ("Find", "<p>Your calculator shows 0.342 mL.</p><p>Keep two decimal places. Cut after them: 0.34 | 2</p><p>The next digit is 2.</p>"),
    ("Round", "<p>2 is 4 or less, so do not change the 4.</p>"),
    ("Check", "<p>0.34 has two decimal places, and it is close to 0.342.</p>"),
    ("Answer", give("0.342 mL rounds to 0.34 mL.")),
])}
<h3>How many decimal places?</h3>
{table("Table 1.1 The rounding rules used in this book", ["What you are measuring", "Keep", "Example", "Why"], [
    ["Tablets and capsules", "Do not round", "Whole tablets, or halves of scored tablets (with a line pressed in for splitting)", "You cannot give 1.3 tablets."],
    ["Liquid or injection, 1 mL or more", "One decimal place", "1.875 mL becomes 1.9 mL", "A 3 mL syringe is marked in tenths."],
    ["Liquid or injection, under 1 mL", "Two decimal places", "0.342 mL becomes 0.34 mL", "A 1 mL syringe is marked in hundredths."],
    ["A baby’s feed by tube", "Whole number", "42.5 mL becomes 43 mL", "Units differ. Follow your unit’s rule."],
    ["Powder vials to mix", "Always round up", "2.1 vials becomes 3 vials", "Two would not hold the whole dose (" + ch_link(7) + ")."],
    ["IV pump rate", "Whole number", "83.33 mL/h becomes 83 mL/h", "Adult fluid rates are usually set in whole mL/h."],
    ["Gravity drip rate", "Whole number", "31.25 becomes 31 drops/min", "You cannot count part of a drop."],
    ["Weight changed from pounds", "One decimal place", "84.09 kg becomes 84.1 kg", "A tenth of a kilogram is close enough for an older child or an adult."],
    ["Weight charted in kg", "Do not round", "A 2.85 kg newborn stays 2.85 kg", "A tenth of a kilogram is a lot for a baby."],
    ["Minutes of infusion time", "Whole number", "39.6 becomes 40 minutes", "A clock does not show part of a minute."],
], row_head=True)}
<p>If the rounded answer is a whole number, write it without a decimal: 8 mL, not 8.0 mL. 70 kg, not 70.0 kg. Table 1.1 gives the most decimal places to keep, not a number you must fill. Never add a zero to fill a place: 0.5 mL, not 0.50 mL.</p>
{box("scope-in-practice", "Your school’s rules win", "<p>Schools, agencies and pumps do not all round the same way. If your instructor or your agency gives you a different rule, use theirs.</p>")}
<h3>Round once, at the end</h3>
<p>Never round in the middle of a calculation. One exception: a weight changed from pounds. Round it to one decimal place and write it down before you use it ({ch_link(2)} and {ch_link(8)}).</p>
{ex("ex4", 4, "Why early rounding is dangerous", "The formula is 75 ÷ 80 × 2. The answer is a liquid dose in mL.", [
    ("Right", keys(["75", "÷", "80", "×", "2"], "1.875") + "<p>Round at the end: <strong>1.9 mL</strong></p>"),
    ("Wrong", keys(["75", "÷", "80"], "0.9375") + "<p>Rounded too early, to 0.9, then:</p>" + keys(["0.9", "×", "2"], "1.8") + "<p>This gives 1.8 mL. The dose has changed.</p>"),
])}"""

    s15 = f"""<h2>1.5 Writing Numbers Safely</h2>
<p>A dose is only safe if everyone reads it the same way. The rules in Table 1.2 come from the ISMP Canada Do Not Use list ({ISMP_CITE}).</p>
{table("Table 1.2 Safe and unsafe ways to write a dose", ["Write this", "Never this", "What can go wrong"], [
    ["0.5 mg", ".5 mg", "The decimal point is missed. It is read as 5 mg. That is ten times too much."],
    ["5 mg", "5.0 mg", "The decimal point is missed. It is read as 50 mg. That is ten times too much."],
    ["mcg", "µg", "It is read as mg. That is one thousand times too much."],
    ["units", "U", "It is read as a zero."],
    ["international units", "IU", "It is read as IV or as 10."],
    ["mL", "cc", "It is read as 00 or as U (units)."],
    ["daily", "QD or OD", "QD is read as QID (four times a day). OD is read as “right eye”."],
    ["every other day", "QOD or EOD", "It is read as daily, or as four times a day."],
    ["for 7 days", "x 7d or 7/7", "The d is read as doses. 7/7 is read as weeks."],
    ["2 tablets", "ii tablets", "It is read as 11."],
    ["morphine", "MS or MSO4", "It is mistaken for a different drug. Write the full name of every drug."],
    ["more than, less than", "&gt; or &lt;", "One is mistaken for the other, or for a number."],
], row_head=True)}
<p class="note">This is not the whole list. See the full <a href="https://ismpcanada.ca/do-not-use-list/">ISMP Canada Do Not Use list</a>.</p>
<p class="sm-say">Always a zero in front. Never a zero at the end.</p>
{box("clinical-safety", "If you cannot read it, do not guess", "<p>If an order uses one of these short forms, or you cannot read a number, stop. Ask the prescriber what was meant. Then follow your agency’s policy for unclear orders.</p>")}"""

    tool = """<h2>1.7 Round It</h2>
<p>Type a number from your calculator. Pick what you are measuring. The tool shows the rule and the rounded answer.</p>
<p class="note">This is a practice tool for learning. Do not use it for patient care.</p>
<form class="plug" id="roundit" novalidate aria-label="Round It practice tool">
<div class="row one"><label for="rN">Number on your calculator</label>
<input id="rN" type="text" inputmode="decimal" autocomplete="off"></div>
<div class="row one"><label for="rK">What are you measuring?</label>
<select id="rK"><option value="liquid">Liquid or injection (mL)</option><option value="pump">IV pump rate (mL/h)</option><option value="drops">Gravity drip rate (drops/min)</option><option value="kg">Weight changed from pounds (kg)</option><option value="milk">A baby’s feed by tube (mL)</option><option value="min">Minutes of infusion time</option><option value="tabs">Tablets or capsules</option></select></div>
<div class="qactions"><button class="btn" type="submit">Round it</button><button class="btn alt" type="button" id="rClear">Clear</button></div>
<div class="out" aria-live="polite"></div>
</form>
<h3>Numbers to try</h3>
<ul>
<li>1.875 as a liquid dose.</li>
<li>0.342 as a liquid dose. Why does it keep two decimal places?</li>
<li>31.25 as a gravity drip rate.</li>
<li>84.09 as a weight changed from pounds.</li>
<li>1.3 as tablets. What does the tool say?</li>
</ul>"""

    s17 = f"""<h2>1.6 Your Exam and Your Competencies</h2>
<p>Medication math is on the licensing exams, and it is part of what your regulator expects on your first day of work.</p>
<ul>
<li>Practical nurses in Ontario and British Columbia write the <strong>REx-PN</strong>. Its test plan expects you to calculate medication doses and to work out and monitor IV flow rates ({PN_PLAN}).</li>
<li>Registered nurses write the <strong>NCLEX-RN</strong>. Its test plan expects you to calculate doses, to use judgment about the answer and to decide if an order is right for the patient ({RN_PLAN}).</li>
<li>Other provinces and territories may use a different practical nursing exam. Ask your regulator.</li>
</ul>
<p>In Ontario, the entry-level competencies say that a new nurse uses pharmacology and safe medication practice. This is competency 1.11 for registered nurses and competency 62 for registered practical nurses ({CNO_CITE}). Every chapter of this book practises it. Table 1.3 shows where the exam topics are.</p>
{table("Table 1.3 Where this book practises the exam topics", ["Chapters", "What you practise", "REx-PN", "NCLEX-RN"], [
    ["1 to 7", "Units, labels, tablets, liquids, injections", "Dose calculations", "Dose calculations"],
    ["3 and 9", "Reading an order, and deciding if a dose is safe", "Checking that an order is right and accurate", "Checking that a medication order is right for the client"],
    ["8", "Doses by weight", "Dose calculations", "Dose calculations"],
    ["10 and 11", "Pump rates, drip rates and infusion time", "IV flow rates", "Dose calculations"],
    ["12 and 13", "Insulin, heparin and other high-alert infusions", "Dose calculations and IV flow rates", "Dose calculations, with clinical judgment"],
    ["14", "Intake and output", "Intake and output", "Intake and output"],
    ["15", "Two mixed tests, and finished calculations to check", "All of these", "All of these"],
    ["Appendix A", "Titration, IV insulin, children’s fluids and body surface area", "Not expected", "Titrating a dose inside the ordered range"],
], row_head=True)}
<p class="note">The table is this book’s own summary of the public test plans, in plain words. The exam owners did not write or approve this book. Test plans change, so read the one for the year you write.</p>"""

    summary = f"""<h2>Survival Card</h2>
<p>The whole chapter on one screen. Take a screenshot.</p>
<div class="sm-card2">
<h3>The three steps</h3>
<ol><li><strong>Find</strong> the numbers on the order and the label.</li><li><strong>Plug</strong> them into the right formula on your calculator.</li><li><strong>Check</strong> before you give anything.</li></ol>
<h3>Five calculator habits</h3>
<ol><li>Clear first.</li><li>Type left to right.</li><li>Press = once, at the end.</li><li>Read the screen.</li><li>Do it twice.</li></ol>
<h3>Rounding</h3>
<ul><li>Round once, at the end. 5 or more rounds up.</li><li>Tablets and capsules: do not round.</li><li>Liquids: one decimal place. Under 1 mL: two.</li><li>Weight changed from pounds: one decimal place. Weight charted in kg: do not round.</li><li>Pump rate, drip rate and minutes: whole number.</li></ul>
<h3>Writing numbers</h3>
<ul><li>Zero in front: 0.5, never .5. No zero at the end: 5, never 5.0.</li><li>Write mcg, units, mL and daily in full.</li></ul>
<h3>Red flags</h3>
<ul><li>An order with a short form such as U or QD, or a number you cannot read.</li><li>An answer that looks wrong.</li></ul>
<p class="sm-say">A red flag means: Stop. Recheck. Ask.</p>
</div>
{next_row(N)}"""

    practice = """<p>Use the rounding rules in Table 1.1. Type the rounded number, then select <strong>Check answer</strong>. Every question shows the full solution.</p>
<p>Questions 9 to 12 are about safe habits.</p>"""


    terms = [
        {"t": "prescriber", "d": "The health care provider who writes the order, such as a physician or nurse practitioner. If an order is unclear, ask the prescriber."},
        {"t": "formula", "d": "A fixed way to set out a calculation. You put your numbers in and the answer comes out."},
        {"t": "order", "d": "The prescriber’s instruction for a medication. Its main parts are the drug, the dose, the route (how it is given) and the frequency (how often)."},
        {"t": "label", "d": "The printed information on a medication package. It names the drug and gives its strength."},
        {"t": "rounding", "d": "Shortening a long number to an amount you can measure. If the next digit is 5 or more, round up. If it is 4 or less, do not change the last digit you keep. Round once, at the end. The one exception is a weight changed from pounds."},
        {"t": "decimal place", "d": "A digit after the decimal point. The number 1.875 has three decimal places."},
        {"t": "tenths", "d": "The first decimal place. 1.9 is a number rounded to tenths."},
        {"t": "hundredths", "d": "The second decimal place. 0.34 is a number rounded to hundredths."},
        {"t": "leading zero", "d": "A zero written in front of the decimal point when there is no whole number, as in 0.5. Always use one."},
        {"t": "trailing zero", "d": "A zero written at the end of a number after the decimal point, as in 5.0. Never use one."},
        {"t": "microgram (mcg)", "d": "The unit used for very small drug doses. 1000 mcg is 1 mg. Always write mcg, never µg."},
        {"t": "Do Not Use list", "d": "ISMP Canada’s list of abbreviations, symbols and ways of writing doses that have led to medication errors."},
    ]
    pages = [
        ("s1-1", "1.1 What Survival Math Means", "text", s11),
        ("s1-2", "1.2 Find, Plug, Check", "text", s12),
        ("s1-3", "1.3 Calculator Habits", "text", s13),
        ("s1-4", "1.4 Rounding", "text", s14),
        ("s1-5", "1.5 Writing Numbers Safely", "text", s15),
        ("s1-6", "1.6 Your Exam and Your Competencies", "text", s17),
        ("round-it", "1.7 Round It", "text", tool),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    doc = shell.chapter(N, "Chapter 1 of Survival Math: A Canadian Open Text. The three steps used in every chapter (Find, Plug, Check), calculator habits, rounding rules and safe ways to write a dose.",
                        ["Every other chapter builds on this one. It gives you three steps, five calculator habits, the rounding rules and the safe way to write a dose.",
                         "There is no formula yet. Read it once, carefully."],
                        pages, bank, terms, outcomes=outcomes, tool={"id": "round-it", "label": "Round It"}, search_hint="e.g. round, zero")
    return FILES[N], doc, bank
