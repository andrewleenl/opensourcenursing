"""Chapter 6: Injections."""
from lib import *

N = 6


def build(shell):
    bank = Bank()
    DN = "D is smaller than H, so the answer must be less than Q. It is."
    UP = "D is bigger than H, so the answer must be more than Q. It is."
    HA = "Opioids are high-alert."
    liquid_q(bank, "morphine 7 mg IV every 4 hours as needed for pain", "morphine 10 mg/mL · 1 mL ampoule", 7, "mg", 10, "mg", 1, 0.7,
             f"The units match. {DN} Under 1 mL, so use a 1 mL syringe. {HA} Your IV drug guide says how to dilute it, and how fast to push it.")
    liquid_q(bank, "hydromorphone 0.5 mg subcut every 3 hours as needed for pain", "hydromorphone 2 mg/mL · 1 mL ampoule", 0.5, "mg", 2, "mg", 1, 0.25,
             f"The units match. {DN} Under 1 mL, so use a 1 mL syringe. {HA}")
    liquid_q(bank, "furosemide 20 mg IV now", "furosemide 10 mg/mL · 2 mL vial", 20, "mg", 10, "mg", 1, 2,
             f"The units match. {UP} The vial holds 2 mL, so this dose is one full vial. Use a 3 mL syringe.")
    liquid_q(bank, "ondansetron 8 mg IV now", "ondansetron 2 mg/mL · 4 mL vial", 8, "mg", 2, "mg", 1, 4,
             f"The units match. {UP} The vial holds 4 mL, so this dose is one full vial. Use a 5 mL syringe.", give_text="Draw up 4 mL. An 8 mg IV dose is usually diluted in a small bag and infused over 15 minutes. Check your agency’s IV drug guide.")
    liquid_q(bank, "haloperidol 2 mg IM now", "haloperidol 5 mg/mL · 1 mL ampoule", 2, "mg", 5, "mg", 1, 0.4,
             f"The units match. {DN} Under 1 mL, so use a 1 mL syringe.")
    liquid_q(bank, "gentamicin 60 mg IV every 8 hours", "gentamicin 40 mg/mL · 2 mL vial", 60, "mg", 40, "mg", 1, 1.5,
             f"The units match. {UP} Use a 3 mL syringe.", give_text="Draw up 1.5 mL. Gentamicin is added to an IV bag and infused, as your agency’s IV drug guide says.")
    liquid_q(bank, "gentamicin 70 mg IV every 8 hours", "gentamicin 80 mg/2 mL vial", 70, "mg", 80, "mg", 2, 1.8,
             f"The units match. Q is 2 mL this time. {DN} Use a 3 mL syringe.", give_text="Draw up 1.8 mL. Gentamicin is added to an IV bag and infused, as your agency’s IV drug guide says.")
    liquid_q(bank, "morphine 2 mg IV every 2 hours as needed for pain", "morphine 15 mg/mL · 1 mL ampoule", 2, "mg", 15, "mg", 1, 0.13,
             f"The units match. {DN} Under 1 mL, so use a 1 mL syringe. A strong opioid in a volume this small is easy to measure wrong. Ask pharmacy if a weaker strength is stocked. {HA} Your IV drug guide says how to dilute it, and how fast to push it.")
    liquid_q(bank, "heparin 7500 units subcut every 12 hours", "heparin 10\u00a0000 units/mL · 1 mL vial", 7500, "units", 10000, "units", 1, 0.75,
             f"Units with units. {DN} Under 1 mL, so use a 1 mL syringe. Heparin is a high-alert medication. Read the strength on the vial twice.")
    liquid_q(bank, "tranexamic acid 0.6 g IV now", "tranexamic acid 100 mg/mL · 10 mL vial", 0.6, "g", 100, "mg", 1, 6,
             f"After the fix, the units match. {UP} The vial holds 10 mL, which is 1000 mg, so one vial is enough.", give_text="Draw up 6 mL. Give it no faster than 50 mg each minute. Pushed undiluted, that is D = 50 mg: 50 ÷ 100 × 1 = 0.5 mL each minute, so this dose takes at least 12 minutes. It is often diluted in an IV bag instead. Follow your agency’s policy.")
    bank.mc("A medication is ordered <strong>subcut</strong>. Your answer is <strong>2.4 mL</strong>. What do you do?",
            ["Give it in one subcut site. The math has been done.",
             "Stop. Recheck the order, label and math. Ask.",
             "Hold it. Chart it as held and recheck at the next dose.",
             "Change the route to IM so that the volume fits."], "b",
            "<strong>B is correct.</strong> More than 1 mL for one subcut injection is a red flag in this book. It may be a calculation error, the wrong strength, or a dose that needs a different plan. Stop, recheck, then ask pharmacy or the prescriber. <strong>A is incorrect:</strong> it ignores the red flag. <strong>C is incorrect:</strong> holding is not enough. The patient still needs a safe dose, so the problem must be checked and reported now. <strong>D is incorrect:</strong> only the prescriber can change the route.")
    assert fmt(15 / 6 * 1) == "2.5" and fmt(6 / 15 * 1) == "0.4"
    bank.mc("Order: <strong>morphine 6 mg IV every 4 hours as needed for pain</strong>. Label: <strong>morphine 15 mg/mL · 1 mL ampoule</strong>. A classmate’s answer is 2.5 mL. What went wrong?",
            ["They read the strength as 1 mg/mL, not 15 mg/mL.",
             "They used the size of the ampoule as the quantity.",
             "They rounded the answer up to one decimal place.",
             "They divided the dose on hand by the dose ordered."], "d",
            "<strong>D is correct.</strong> 15 ÷ 6 × 1 = 2.5. The right way is D ÷ H × Q: 6 ÷ 15 × 1 = 0.4 mL. The size check finds the error. D (6 mg) is smaller than H (15 mg). So the answer must be less than 1 mL. <strong>A is incorrect:</strong> that would give 6 ÷ 1 × 1 = 6 mL. <strong>B is incorrect:</strong> Q is 1 mL either way. <strong>C is incorrect:</strong> rounding does not turn 0.4 into 2.5.")
    assert fmt(5 / 4 * 1) == "1.25" and rnd(5 / 4 * 1, 1) == 1.3
    bank.mc("Order: <strong>dexamethasone 5 mg IM now</strong>. Label: <strong>dexamethasone 4 mg/mL · 5 mL vial</strong>. Which syringe do you use, and how much do you draw up?",
            ["A 1 mL syringe, drawn up to 1.25 mL.",
             "A 3 mL syringe, drawn up to 1.25 mL.",
             "A 3 mL syringe, drawn up to 1.3 mL.",
             "A 5 mL syringe, drawn up to 1.3 mL."], "c",
            "<strong>C is correct.</strong> 5 ÷ 4 × 1 = 1.25. The dose is 1 mL or more, so keep one decimal place. The next digit is 5. That is 5 or more, so round up to 1.3 mL. A 3 mL syringe holds it and is marked every 0.1 mL. Draw up 1.3 mL. It is under the 3 mL limit for a large muscle, such as the ventrogluteal. The deltoid is a small muscle. It often takes 1 mL or less, so check your agency’s policy before you use it for this dose. <strong>A is incorrect:</strong> a 1 mL syringe cannot hold 1.25 mL. <strong>B is incorrect:</strong> a 3 mL syringe is marked every 0.1 mL, so 1.25 mL falls between two lines. Round to one decimal place. <strong>D is incorrect:</strong> the vial holds 5 mL, but the dose is only 1.3 mL. Choose the smallest syringe that holds the dose.")

    assert 4 / 2 * 1 == 2 and 2 / 2 / 4 == 0.25
    bank.num("Order: <strong>ondansetron 4 mg IV now</strong>. Label: <strong>ondansetron 2 mg/mL · 2 mL vial</strong>. Your IV drug guide says to push it over 2 minutes. How many mL do you push every 15 seconds?",
             0.25, "mL",
             "<strong>Find:</strong> D = 4 mg, H = 2 mg, Q = 1 mL. Time = 2 minutes.<br><strong>Plug:</strong> 4 ÷ 2 × 1 = 2 mL in the syringe. 2 mL ÷ 2 minutes = 1 mL each minute. A minute has four 15-second blocks: 1 ÷ 4 = 0.25 mL.<br><strong>Check:</strong> 2 minutes has eight 15-second blocks. 0.25 × 8 = 2 mL, the whole syringe.<br><strong>Push 0.25 mL every 15 seconds.</strong>")

    outcomes = f"""<h2>What You Will Be Able To Do</h2>
<p>When you finish this chapter and its practice questions, you will be able to:</p>
<ol class="steps">
<li><strong>Find</strong> D on the order, and H and Q on a vial or an ampoule.</li>
<li><strong>Plug</strong> them into the one formula.</li>
<li><strong>Round</strong> the answer to fit the syringe.</li>
<li><strong>Check</strong> that the volume is safe for the route.</li>
<li>Work out the smallest and largest volume when an order gives a dose range.</li>
<li>Work out how much of a vial to waste.</li>
<li>Work out how much of a prefilled syringe to keep, and how much to push out.</li>
<li>Work out how much to push every 15 seconds when an IV drug is given over a set number of minutes.</li>
</ol>
<p>This is the same math as {ch_link(5)}. What changes is the syringe and the stakes. An injection cannot be taken back.</p>"""

    s61 = f"""<h2>6.1 The Same Formula Again</h2>
<p>Injections use the formula you already know.</p>
<p>This chapter covers three kinds of injection. Subcutaneous (subcut) goes under the skin. Intramuscular (IM) goes into a muscle. Intravenous (IV) goes into a vein.</p>
{FORMULA}
<p>A vial is a small bottle with a rubber stopper. An ampoule is a small sealed glass container that you break open and use once. H and Q come from the strength on the vial or ampoule (Table 6.1).</p>
{table("Table 6.1 Finding H and Q on a vial or an ampoule", ["The label says", "H", "Q"], [
    ["morphine 10 mg/mL", "10 mg", "1 mL"],
    ["furosemide 10 mg/mL", "10 mg", "1 mL"],
    ["gentamicin 80 mg/2 mL", "80 mg", "2 mL"],
    ["heparin 1000 units/mL", "1000 units", "1 mL"],
], row_head=True)}
<p>The formula works with any unit, as long as D and H are in the same one. Units with units. mg with mg.</p>
{box("clinical-safety", "One drug, many strengths", "<p>Morphine for injection comes in more than one strength. So do many other drugs. Read the strength on the vial in your hand every time. Do not use the one you remember.</p>")}
<p>Insulin has its own chapter, because it is measured with its own syringe. See {ch_link(12)}. Heparin infusions are in {ch_link(13)}.</p>"""

    s62 = f"""<h2>6.2 Pick the Syringe</h2>
<p>Your answer has to be drawn up in a real syringe. The syringe decides how you round (Table 6.2).</p>
{table("Table 6.2 Syringes and rounding", ["Your answer is", "Use", "The syringe is marked every", "Round to"], [
    ["Under 1 mL", "1 mL syringe", "0.01 mL", "Two decimal places"],
    ["1 mL to 3 mL", "3 mL syringe", "0.1 mL", "One decimal place"],
    ["More than 3 mL", "5 mL or 10 mL syringe", "0.2 mL", "One decimal place (see below)"],
], row_head=True)}
<p class="sm-say">Under 1 mL: two decimal places. 1 mL or more: one decimal place. Never end with a zero: 0.5 mL, not 0.50 mL.</p>
<div class="sm-wrap">
{fig("fig_ch06_syringes", "Figure 6.1", "Examples 1 and 3: the syringe decides how you round. Read the dose at the front edge of the stopper.",
     "Drawing of two upright syringes, side by side, each drawn to scale with the needle at the top. The first is a 1 mL syringe with a line every 0.01 mL and a number every 0.1 mL. It is filled to 0.4 mL: 4 mg from 10 mg/mL, 4 divided by 10 times 1 equals 0.4. The second is a 3 mL syringe with a line every 0.1 mL and a number every 0.5 mL. It is filled to 1.9 mL: 75 mg from 80 mg/2 mL, 75 divided by 80 times 2 equals 1.875, which rounds to 1.9. On each syringe a red line marks the dose at the front edge of the stopper.")}
<p>Choose the smallest syringe that holds the dose. Exactly 1 mL fits a 1 mL syringe. A small dose in a big syringe is hard to measure.</p>
<p>A 5 mL or 10 mL syringe is often marked every 0.2 mL. An answer such as 7.5 mL falls between two lines. Stop the plunger (the part you push) halfway between the 7.4 and 7.6 lines. Or use a syringe marked every 0.1 mL. For more than 10 mL, use a syringe big enough to hold the whole dose.</p>
<p>Figure 6.1 shows two doses you will work out soon. Example 1 is 0.4 mL in a 1 mL syringe. Example 3 is 1.9 mL in a 3 mL syringe.</p>
{box("scope-in-practice", "Follow your school’s rules", "<p>Syringes are not all marked the same way. If your instructor or your agency rounds differently, use their rule.</p>")}
</div>"""

    ex1 = liquid_example(1, "A dose under 1 mL", "D is smaller than H.",
                         "morphine 4 mg IV every 4 hours as needed for pain", "morphine 10 mg/mL · 1 mL ampoule",
                         4, "mg", 10, "mg", 1, 0.4,
                         "<p>The units match: mg and mg.</p><p>D is smaller than H, so the answer must be less than 1 mL. It is.</p><p>Under 1 mL, so use a 1 mL syringe. Write 0.4, never .4.</p><p>Morphine is a high-alert medication. Follow your agency’s double-check policy. Your IV drug guide says how to dilute it, and how fast to push it.</p>",
                         "Give 0.4 mL. The ampoule still holds 0.6 mL. Discard it with a witness, as your agency’s policy on opioids says.")
    s63 = f"""<h2>6.3 Find, Plug, Check</h2>
<p>The three steps are the same as always.</p>
<ol class="steps">
<li><strong>Find.</strong> Find D on the order. Find H and Q in the strength on the vial or ampoule.</li>
<li><strong>Plug.</strong> Type D ÷ H × Q = on your calculator. Round at the end to fit the syringe.</li>
<li><strong>Check.</strong> Ask the five survival questions in <a href="#s6-8">6.8</a>. Do this before you draw up anything.</li>
</ol>
{ex1}"""

    ex2 = liquid_example(2, "A larger volume", "D is bigger than H.",
                         "furosemide 40 mg IV now", "furosemide 10 mg/mL · 4 mL vial", 40, "mg", 10, "mg", 1, 4,
                         "<p>The units match: mg and mg.</p><p>D is bigger than H, so the answer must be more than 1 mL. It is.</p><p>The vial holds 4 mL, so this dose is one full vial. Use a 5 mL syringe.</p>",
                         "Give 4 mL.")
    ex3 = liquid_example(3, "Rounding to one decimal place", "The strength on this vial is 80 mg in 2 mL.",
                         "gentamicin 75 mg IV every 8 hours", "gentamicin 80 mg/2 mL vial", 75, "mg", 80, "mg", 2, 1.9,
                         "<p>The units match: mg and mg.</p><p>D is a little smaller than H, so the answer must be a little less than 2 mL. It is.</p><p>Use a 3 mL syringe.</p>",
                         "Draw up 1.9 mL. Gentamicin is added to an IV bag and infused, as your agency’s IV drug guide says.")
    ex4 = liquid_example(4, "Rounding to two decimal places", "The calculator gives a long answer under 1 mL.",
                         "ketorolac 10 mg IM every 6 hours as needed for pain", "ketorolac 30 mg/mL · 1 mL vial", 10, "mg", 30, "mg", 1, 0.33,
                         "<p>The units match: mg and mg.</p><p>D is smaller than H, so the answer must be less than 1 mL. It is.</p><p>Use a 1 mL syringe.</p>",
                         "Give 0.33 mL.")
    ex5 = liquid_example(5, "The units do not match (g and mg)", "The order is in g. The label is in mg.",
                         "calcium gluconate 1 g IV now", "calcium gluconate 100 mg/mL · 10 mL vial", 1, "g", 100, "mg", 1, 10,
                         "<p>The units match now: mg and mg.</p><p>D is bigger than H, so the answer must be more than 1 mL. It is.</p><p>The vial holds 10 mL. At 100 mg in each mL, that is 1000 mg. So one full vial is right.</p>",
                         "Draw up 10 mL. Calcium gluconate is diluted before it is given, then run slowly. Check the rate in your agency’s IV drug guide.")
    ex6 = liquid_example(6, "A subcut dose of heparin", "Heparin is ordered in units. The formula works the same way.",
                         "heparin 5000 units subcut every 12 hours", "heparin 10\u00a0000 units/mL · 1 mL vial",
                         5000, "units", 10000, "units", 1, 0.5,
                         "<p>Units with units.</p><p>D is half of H, so the answer must be half of 1 mL. It is.</p><p>Use a 1 mL syringe.</p>",
                         "Give 0.5 mL.")
    s64 = f"""<h2>6.4 Worked Examples</h2>
<p>Same formula. Same three steps. Press the keys as you read.</p>
{ex2}{ex3}{ex4}{ex5}
{box("clinical-safety", "IV doses: the math gives the amount, not the speed", "<p>For an IV drug, your answer is the amount to draw up. Your agency’s IV drug guide tells you how to give it: pushed, diluted or in a bag. It also tells you how fast. Some drugs, such as calcium and potassium, can cause serious harm if they are given too fast.</p>")}
{box("clinical-judgment", "Pushing an IV dose over time", "<p>The guide may say to push a drug over a set number of minutes. If so, find how much to give each minute: divide the mL in the syringe by the minutes. If the guide says to dilute the drug first, use the total mL in the syringe after you dilute.</p><p>Look back at Example 2: furosemide 40 mg is 4 mL. Suppose the guide says to push it over 2 minutes: 4 ÷ 2 = 2 mL each minute. A minute has four 15-second blocks, so 2 ÷ 4 = 0.5 mL every 15 seconds. Check: 2 minutes has eight 15-second blocks, and 0.5 × 8 = 4 mL.</p><p>Watch a clock with a second hand as you push. If you get ahead of the clock, pause, then go on at the right speed.</p><p>" + ch_link(10) + " has more on pushes, and on what is left in the tubing.</p>")}
{ex6}
{box("clinical-safety", "Heparin: ten times the dose", "<p>Heparin vials come in 1000 units/mL and in 10 000 units/mL, and they look alike. The same volume from the stronger vial is ten times the dose.</p><p>Read the strength on the label every time, before you draw up. Heparin is a high-alert medication: follow your agency’s double-check policy.</p>")}"""

    lo, hi = dhq(2.5, "mg", 10, "mg", 1), dhq(5, "mg", 10, "mg", 1)
    assert (lo["ans"], hi["ans"]) == (0.25, 0.5) and 24 / 4 * 5 == 30
    ex7 = ex("ex7", 7, "A dose range", "Two doses in one order, so do the math twice.", [
        ("Find", "<p>Low D = 2.5 mg</p><p>High D = 5 mg</p><p>H = 10 mg</p><p>Q = 1 mL</p>"),
        ("Plug", "<p>The low dose:</p>" + keys(["2.5", "÷", "10", "×", "1"], "0.25") + "<p>The high dose:</p>" + keys(["5", "÷", "10", "×", "1"], "0.5")),
        ("Check", "<p>The units match: mg and mg.</p><p>5 mg is double 2.5 mg, and 0.5 mL is double 0.25 mL.</p><p>Look at the chart. When was the last dose, and how much was it? If it was less than 4 hours ago, follow your agency’s policy (see below).</p>"),
        ("Give", give("Give 0.25 mL to 0.5 mL. Assess the patient, then choose.")),
    ], cards=pair("morphine 2.5 to 5 mg subcut every 4 hours as needed for pain", "morphine 10 mg/mL · 1 mL ampoule"))
    s6r = f"""<h2>6.5 Orders with a Dose Range</h2>
<p>Some orders give two doses, such as “morphine 2.5 to 5 mg”. This is a range order. It is common for pain medication. The nurse chooses a dose inside the range.</p>
{ex7}
<p>The math gives you the smallest and the largest volume. It does not choose the dose. You do that at the bedside, after you look at the patient (Table 6.3).</p>
{table("Table 6.3 Look at these before you choose a dose in the range", ["Look at", "Ask"], [
    ["Pain", "How bad is it? Can the patient move, cough and sleep?"],
    ["Sedation and breathing", "Is the patient hard to wake? Are the respirations slow? If so, give no opioid. Get help."],
    ["The last dose", "When was it? How much was it? Did it work?"],
    ["The patient", "Are they older, frail or new to opioids? Do they have kidney or lung disease? Start at the low end."],
], row_head=True)}
<p>For a first dose, when you do not know how the patient will react, start at the low end. Then check the patient again when the drug should be working.</p>
<h3>How much can the order add up to?</h3>
<p>Every 4 hours is 24 ÷ 4 = 6 doses in a day. The highest dose is 5 mg, so this order allows up to 6 × 5 = 30 mg in 24 hours. If that looks like too much for the patient, ask before the first dose.</p>
{box("clinical-safety", "Can you give the rest early?", f"<p>You give 2.5 mg at 0800. At 0900 the patient still has pain. Can you give the other 2.5 mg now, or must you wait until 1200?</p><p>Nurses read this order in different ways. ISMP Canada says each agency needs a policy, so that everyone reads it the same way ({RANGE_CITE}). Know your policy. If it does not give you a clear answer, call the prescriber. Do not guess, and do not give more until you know. Call right away, because the patient is in pain. While you wait, use comfort measures, and any other pain medication that is ordered and due.</p>")}"""

    assert 1.2 / 2 * 1 == .6 and round(1 - .6, 9) == .4 and round(2 - 1.2, 9) == .8 and .4 * 2 == .8
    ex8 = ex("ex8", 8, "Give part, waste part", "The dose is less than the ampoule.", [
        ("Find", "<p>D = 1.2 mg</p><p>H = 2 mg</p><p>Q = 1 mL</p><p>The ampoule = 1 mL</p>"),
        ("Give", keys(["1.2", "÷", "2", "×", "1"], "0.6 mL")),
        ("Waste", "<p>mL in the ampoule − mL you give</p>" + keys(["1", "−", "0.6"], "0.4 mL")),
        ("The waste by weight", "<p>Some records ask for mg:</p>" + keys(["2", "−", "1.2"], "0.8 mg")),
        ("Check", "<p>The two parts must add up. 0.6 + 0.4 = 1 mL, and 1.2 + 0.8 = 2 mg.</p><p>0.4 mL × 2 mg in each mL = 0.8 mg. It matches.</p>"),
        ("Answer", give("Give 0.6 mL (1.2 mg). Waste 0.4 mL (0.8 mg)."))],
        cards=pair("hydromorphone 1.2 mg subcut now", "hydromorphone 2 mg/mL<small>1 mL ampoule</small>"))
    swaste = f"""<h2>6.6 What Is Left in the Vial</h2>
<p>An ampoule or a single-dose vial often holds more than you need. The part you do not give is called the <strong>waste</strong>. (A multiple-dose vial is different. The rest may be kept, if your agency allows it.) For opioids and some other drugs, you must show where every mg went. A second person, the <strong>witness</strong>, watches you discard the waste. Then you both sign.</p>
<div class="sm-formula" role="group" aria-label="The waste formula"><span class="lbl">The waste</span>
<span class="f">Amount in the vial − Amount you give = Waste</span></div>
{beside(ex8, fig("fig_ch06_waste", "Figure 6.2", "Example 8: the two parts must add up to the whole ampoule.",
     "A tall column stands for the 1 mL ampoule, which holds 2 mg. The lower part is what you give: 0.6 mL, 1.2 mg. The upper part is the waste: 0.4 mL, 0.8 mg. Below: 0.6 + 0.4 = 1 mL and 1.2 + 0.8 = 2 mg."))}
{box("clinical-safety", "Waste it with a witness", "<ul><li>Do it right away, as your agency’s policy says. Do not put the rest in your pocket for later.</li><li>The witness must see the drug being discarded, not only hear about it.</li><li>Never sign for waste that you did not see. If someone asks you to, say no and tell the nurse in charge.</li><li>Do not keep the rest for the next dose, or for another patient. A single-dose vial is for one patient, one time.</li></ul>")}
<p>A vial can hold a little more than its label says. Use the label for the math. If what is left does not look right, tell your witness before you discard it.</p>"""

    assert round(90 / 100, 9) == .9 and round(1 - .9, 9) == .1 and round(.025 * 100, 9) == 2.5
    ex9 = ex("ex9", 9, "Keep part, push out part", "The dose is less than the full syringe.", [
        ("Find", "<p>D = 90 mg, H = 100 mg, Q = 1 mL</p>"),
        ("Plug", "<p>What to keep:</p>" + keys(["90", "÷", "100", "×", "1"], "0.9 mL")),
        ("Push out", keys(["1", "−", "0.9"], "0.1 mL") + "<p>Hold the needle up, so that the air bubble goes out first. Stop when the stopper is at the 0.9 line.</p>"),
        ("Check", "<p>100 mg in 1 mL means 0.1 mL is 10 mg. 100 − 10 = 90 mg. It matches the order.</p>"),
        ("Answer", give("Push out 0.1 mL. Give the 0.9 mL that is left.")),
    ], cards=pair("enoxaparin 90 mg subcut every 12 hours", "enoxaparin 100 mg/1 mL<br>prefilled syringe"))
    spre = f"""<h2>6.7 Prefilled Syringes</h2>
<p>Some drugs come in a syringe that is already full. Enoxaparin, a blood thinner, is one that you will use often. The label gives the whole syringe: 80 mg/0.8 mL means 80 mg in the 0.8 mL that is in there.</p>
<p>Ask one question first: <strong>is my dose the whole syringe?</strong></p>
{table("Table 6.4 The whole syringe, or part of it?", ["Your dose", "What to do", "The air bubble"], [
    ["The whole syringe", "Give all of it. There is no math.", "Leave it in. If you push it out, you lose some of the drug."],
    ["Less than the syringe", "Use a syringe with lines on it. Push out the extra until only your dose is left.", "Push it out, with the extra drug."],
    ["More than the syringe", "Get a syringe with more mg in it. Do not guess, and do not round down. No syringe holds the dose? Ask pharmacy.", "Follow the label on the new one."]], row_head=True)}
<div class="sm-wrap">
{fig("fig_ch06_prefilled", "Figure 6.3", "Example 9: before, and after.",
     "Two prefilled syringes with lines from 0 to 1 mL. The first is full, 100 mg in 1 mL. The last 0.1 mL is highlighted: push this out. The second has the stopper at 0.9 mL, which is 90 mg. Below: 1 − 0.1 = 0.9 mL and 100 − 10 = 90 mg.")}
<p>The bubble rule comes from the Canadian label for one brand of enoxaparin ({LOV_CITE}). Other drugs and brands can be different. Read the one you have.</p>
<p>Not every prefilled syringe has lines. If yours has none, you cannot measure part of it. On that brand, the 60 mg, 80 mg and 100 mg syringes have a line every 0.025 mL, which is 2.5 mg. Is your dose between two lines? Ask pharmacy.</p>
</div>
{box("clinical-safety", "Same volume, different dose", f"<p>Enoxaparin comes in two strengths. A syringe of 80 mg/0.8 mL and a syringe of 120 mg/0.8 mL hold the same 0.8 mL. The second has 40 mg more drug in it. Match the <strong>mg</strong> to the order, never the mL.</p>")}
{ex9}"""

    s65 = f"""<h2>6.8 Survival Checks</h2>
<p>Ask these five questions every time, before you draw up anything.</p>
{checks([
    ("Do the units match?", [f"mg with mg. Units with units. If they do not match, change D to the label’s unit first. See {ch_link(2)}."]),
    ("Is this the strength in your hand?", ["Read the strength on the vial or ampoule, not the one you remember. Take H and Q from the same strength."]),
    ("Does the size make sense?", ["If D is bigger than H, the answer must be more than Q. If D is smaller than H, the answer must be less than Q. If they are the same, the answer is Q."]),
    ("Is it rounded for the syringe?", ["Under 1 mL: two decimal places, in a 1 mL syringe. 1 mL or more: one decimal place."]),
    ("Is the volume right for the route?", ["In this book, each of these is a red flag. More than 1 mL for one subcut injection. More than 3 mL in one IM site. A dose that needs more than one vial or ampoule.",
                                            f"These are common teaching limits for adults ({IM_CITE}). Limits are lower for children and for small muscles, such as the deltoid. Follow your agency’s policy. A red flag does not always mean the answer is wrong."]),
])}
{box("clinical-safety", "High-alert medications", "<p>Opioids, insulin and heparin can cause serious harm if the dose is wrong. Most agencies require an independent double check for some or all of them. Know your agency’s list and follow it every time.</p>")}
{box("clinical-safety", "When an answer fails a check", "<p>Stop. Do not draw it up. Then use the steps in " + ch_link(4) + ".</p>")}"""

    s66 = f"""<h2>6.9 Plug It In</h2>
<p>Try the formula with your own numbers. The tool shows the keys to press, rounds the answer, picks a syringe and checks the volume for the route.</p>
<p class="note">This is a practice tool for learning. Do not use it for patient care.</p>
{plugml("inj", "6.8", routes=[("iv", "IV"), ("im", "IM"), ("subcut", "Subcut")])}
<h3>Numbers to try</h3>
<ul>
<li>Order 4 mg. Label 10 mg in 1 mL. Route IV.</li>
<li>Order 75 mg. Label 80 mg in 2 mL. Route IV. Watch the rounding.</li>
<li>Order 10 mg. Label 30 mg in 1 mL. Route IM. Why two decimal places?</li>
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
<h3>Three special orders</h3>
<ul><li>A dose range: do the math for the low dose and the high dose. Look at the patient before you choose.</li><li>Waste: amount in the vial − amount you give. For opioids and some other drugs, you need a witness. You both sign.</li><li>A prefilled syringe: is your dose the whole syringe? Give all of it. Is it less? D ÷ H × Q is what you keep. Is it more? Get a different syringe.</li></ul>
<h3>Red flags</h3>
<ul><li>More than 1 mL for one subcut injection.</li><li>More than 3 mL in one IM site.</li><li>More than one vial or ampoule for one dose.</li></ul>
<p class="sm-say">A red flag means: Stop. Recheck. Ask.</p>
</div>
{next_row(N)}"""

    practice = """<p>Use your calculator. Round once, at the end: two decimal places for under 1 mL, one decimal place for 1 mL or more. Every question shows the full solution.</p>
<p>Questions 11 and 12 are about catching a wrong answer. Question 13 asks which syringe to use. Question 14 asks how fast to push an IV dose.</p>"""


    terms = [
        {"t": "prefilled syringe", "d": "A syringe that comes with the drug already in it. The label gives the drug in the whole syringe, such as 80 mg/0.8 mL."},
        {"t": "waste", "d": "The part of a vial or ampoule that is not given. For opioids and some other drugs, a witness watches it being discarded, and both people sign."},
        {"t": "ventrogluteal", "d": "A large muscle on the side of the hip. It is a common IM site and can take up to 3 mL."},
        {"t": "deltoid", "d": "A small muscle in the upper arm. For an IM injection it often takes 1 mL or less."},
        {"t": "opioid", "d": "A strong pain medication, such as morphine or hydromorphone. Opioids are high-alert medications."},
        {"t": "IV drug guide", "d": "Your agency’s guide that says how to give each IV drug: pushed, diluted or in a bag, and how fast."},
        {"t": "IV push", "d": "Giving a drug from a syringe into an IV line, slowly, over the minutes your IV drug guide says."},
        {"t": "range order", "d": "An order that gives a low dose and a high dose, such as morphine 2.5 to 5 mg. The nurse assesses the patient and chooses a dose inside the range, as agency policy says."},
        {"t": "vial", "d": "A small glass or plastic bottle with a rubber stopper. It may hold one dose or several."},
        {"t": "ampoule", "d": "A small sealed glass container that is used once. The neck is snapped off to open it. Any drug left over is thrown away, as your agency’s policy says. For an opioid, most agencies need a second nurse to watch you throw the rest away and sign for it."},
        {"t": "strength", "d": "How much drug is in each tablet, capsule or set volume of liquid. It is printed on the label, for example 250 mg/5 mL. It gives you H and Q."},
        {"t": "subcutaneous (subcut)", "d": "An injection into the fatty tissue just under the skin."},
        {"t": "intramuscular (IM)", "d": "An injection into a muscle."},
        {"t": "intravenous (IV)", "d": "An injection or infusion into a vein."},
        {"t": "1 mL syringe", "d": "A syringe marked in mL, with a line every 0.01 mL. Used for doses under 1 mL. Also called a tuberculin syringe. Never use it for insulin."},
        {"t": "3 mL syringe", "d": "A syringe marked every 0.1 mL. Used for doses from 1 mL to 3 mL."},
        {"t": "red flag", "d": "A sign that an answer may be wrong. It means: Stop. Recheck. Ask."},
        {"t": "high-alert medication", "d": "A medication that can cause serious harm if it is given in error, such as insulin, heparin or an opioid. Follow your agency’s double-check policy."},
        {"t": "independent double check", "d": "A second qualified person works out or checks the dose on their own, without seeing your answer. The two are compared before the medication is given."},
        {"t": "dose ordered (D)", "d": "The amount of drug the prescriber wants the patient to get in one dose. On a simple order, it is the number and unit right after the drug name. If its unit does not match the label, change D to the label’s unit."},
        {"t": "dose on hand (H)", "d": "The amount of drug named in the strength, such as the 250 mg in 250 mg/5 mL. In heparin 25 000 units in 500 mL, H is 25 000 units."},
        {"t": "quantity (Q)", "d": "The amount that H comes in, such as the 5 mL in 250 mg/5 mL, or 1 tablet. H and Q always come from the same strength."},
        {"t": "route", "d": "How a medication is given, such as by mouth (PO) or into a vein (IV)."},
    ]
    pages = [
        ("s6-1", "6.1 The Same Formula Again", "text", s61),
        ("s6-2", "6.2 Pick the Syringe", "text", s62),
        ("s6-3", "6.3 Find, Plug, Check", "text", s63),
        ("s6-4", "6.4 Worked Examples", "text", s64),
        ("s6-5", "6.5 Orders with a Dose Range", "text", s6r),
        ("s6-6", "6.6 What Is Left in the Vial", "text", swaste),
        ("s6-7", "6.7 Prefilled Syringes", "text", spre),
        ("s6-8", "6.8 Survival Checks", "text", s65),
        ("plug-it-in", "6.9 Plug It In", "text", s66),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    doc = shell.chapter(N, "Chapter 6 of Survival Math: A Canadian Open Text. Injection doses with the one formula, rounding to fit the syringe, and volume checks for subcutaneous and intramuscular routes.",
                        ["Injections use the same formula again. What is new is the syringe: it decides how you round.",
                         "You will also check that the volume is safe for the route."],
                        pages, bank, terms, outcomes=outcomes, tool={"id": "plug-it-in", "label": "Plug It In"}, search_hint="e.g. syringe, subcut")
    return FILES[N], doc, bank
