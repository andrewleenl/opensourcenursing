"""Chapter 7: Reconstitution."""
from lib import *

N = 7
L_CEFTRI_IV = "ceftriaxone 1 g vial · add 9.6 mL sterile water for injection · final strength 100 mg/mL"
L_CEFTRI_IM = "ceftriaxone 1 g vial · mixed for IM use · final strength 250 mg/mL"
L_AMP = "ampicillin 1 g vial · add 3.5 mL sterile water for injection · final strength 250 mg/mL"
L_CEFAZ = "cefazolin 1 g vial · add 2.5 mL sterile water for injection · final strength 334 mg/mL"
L_VANCO = "vancomycin 500 mg vial · add 10 mL sterile water for injection · final strength 50 mg/mL"
L_VANCO1 = "vancomycin 1 g vial · add 20 mL sterile water for injection · final strength 50 mg/mL"
L_MP = "methylprednisolone 125 mg vial · mixes to 2 mL · final strength 62.5 mg/mL"


def one(who, what):
    return f'<div class="sm-one">{card(who, what)}</div>'


def build(shell):
    bank = Bank()
    DN = "D is smaller than H, so the answer must be less than Q. It is."
    UP = "D is bigger than H, so the answer must be more than Q. It is."
    FS = "H and Q come from the final strength."
    liquid_q(bank, "ceftriaxone 500 mg IV daily, for a child", L_CEFTRI_IV, 500, "mg", 100, "mg", 1, 5,
             f"{FS} The 9.6 mL is how much you add. It is not Q. {UP} The dose is half the vial. 1 g is 1000 mg, so the mixed vial holds about 1000 ÷ 100 = 10 mL, and 5 mL is half of that.", give_text="Draw up 5 mL. It is then added to an IV bag or given as your agency’s IV drug guide says.")
    liquid_q(bank, "ceftriaxone 0.9 g IM now", L_CEFTRI_IM, 0.9, "g", 250, "mg", 1, 3.6,
             f"After the fix, the units match. {UP} But 3.6 mL is more than 3 mL in one IM site. That is a red flag: Stop. Recheck. Ask. Here the math is right, so the dose may need two sites. Follow your agency’s policy.", give_text="The answer is 3.6 mL. Before you give it, ask pharmacy or check your agency’s policy about splitting it between two IM sites.", ask="How many mL is the dose?")
    liquid_q(bank, "ampicillin 350 mg IM every 6 hours", L_AMP, 350, "mg", 250, "mg", 1, 1.4,
             f"{FS} {UP}")
    liquid_q(bank, "ampicillin 750 mg IM every 6 hours", L_AMP, 750, "mg", 250, "mg", 1, 3,
             f"{FS} {UP} 3 mL is the most this book allows in one IM site.")
    liquid_q(bank, "cefazolin 750 mg IM every 8 hours", L_CEFAZ, 750, "mg", 334, "mg", 1, 2.2,
             f"{FS} The 2.5 mL is how much you add. It is not Q. {UP}")
    liquid_q(bank, "cefazolin 250 mg IM every 8 hours", L_CEFAZ, 250, "mg", 334, "mg", 1, 0.75,
             f"{FS} {DN} Under 1 mL, so use a 1 mL syringe.")
    liquid_q(bank, "vancomycin 400 mg IV every 6 hours, for a child", L_VANCO, 400, "mg", 50, "mg", 1, 8,
             f"{FS} {UP} The dose is less than the whole vial. The mixed vial holds 500 ÷ 50 = 10 mL, and 8 mL is less than that. This is the amount you draw up to add to the IV bag.", give_text="Draw up 8 mL.", ask="How many mL will you draw up to add to the IV bag?")
    liquid_q(bank, "methylprednisolone 80 mg IV daily", L_MP, 80, "mg", 62.5, "mg", 1, 1.3,
             f"{FS} {UP} The dose is less than the whole vial, and 1.3 mL is less than 2 mL.")
    liquid_q(bank, "amoxicillin 375 mg PO every 8 hours", "amoxicillin powder for oral suspension · when mixed: 250 mg/5 mL", 375, "mg", 250, "mg", 5, 7.5,
             f"The strength after mixing is 250 mg in 5 mL, so Q is 5 mL. {UP} Shake the bottle before you measure.")
    liquid_q(bank, "azithromycin 240 mg PO daily", "azithromycin powder for oral suspension · when mixed: 200 mg/5 mL", 240, "mg", 200, "mg", 5, 6,
             f"The strength after mixing is 200 mg in 5 mL, so Q is 5 mL. {UP} Shake the bottle before you measure.")
    r_right, r_wrong = dhq(700, "mg", 334, "mg", 1), 700 / 1000 * 2.5
    assert fmt(r_right["ans"]) == "2.1" and r_right["shown"] == "2.0958…" and fmt(r_wrong) == "1.75"
    bank.mc(f"Order: <strong>cefazolin 700 mg IM every 8 hours</strong>. Label: <strong>{L_CEFAZ}</strong>. A classmate uses H = 1000 mg and Q = 2.5 mL. What is wrong with that?",
            ["The powder adds volume, so 2.5 mL holds less than 1000 mg.",
             "D must be changed from mg into g before it is plugged in.",
             "The vial should have been mixed with 3 mL of water instead.",
             "H should be the dose ordered, and D the amount in the vial."], "a",
            "<strong>A is correct.</strong> When the powder dissolves it takes up space. The 2.5 mL of water becomes about 3 mL of mixed drug. That is why the label prints a final strength. Use it: 700 ÷ 334 × 1 = 2.0958…, which rounds to 2.1 mL. The classmate’s way gives 1.75 mL, which is too little. <strong>B is incorrect:</strong> the order and the final strength are both in mg. <strong>C is incorrect:</strong> add exactly the 2.5 mL of water the label says. About 3 mL is the volume after mixing. <strong>D is incorrect:</strong> D is the dose ordered.")
    bank.mc("You mix a multiple-dose vial and use part of it. The label and your agency allow the rest to be kept. What must you write on the vial?",
            ["The date and time only. The label already gives the strength.",
             "The patient’s room number and the dose that you gave.",
             "The amount of sterile water that is left in the vial.",
             "The date and time mixed, final strength, discard time and initials."], "d",
            "<strong>D is correct.</strong> The printed label describes the powder, not the mixed drug. The next nurse needs to know when it was mixed, how strong it is, when to throw it away and who mixed it. Then check the label for how long a mixed vial lasts and how to store it. <strong>A is incorrect:</strong> the printed label gives the strength of the powder, not of the mixed drug. It also does not say who mixed it. <strong>B and C are incorrect:</strong> neither tells the next nurse the strength or the age of what is in the vial.")
    assert 1500 / 1000 == 1.5
    bank.num("Order: <strong>ampicillin 1.5 g IV every 6 hours</strong>. You have <strong>ampicillin 1 g vials</strong>. How many vials do you need to mix for one dose?", 2, "vial(s)",
             "<p><b>Find:</b> dose = 1.5 g, amount in one vial = 1 g.</p><p><b>Plug:</b> 1.5 ÷ 1 = 1.5</p><p><b>Round:</b> you cannot open half a vial. Round up to 2.</p><p><b>Check:</b> 1 vial holds 1 g, which is too little. 2 vials hold 2 g, which is enough. You will not use all of the second one. More than one vial is a red flag, so recheck the order. Here it is right.</p><p><b>Mix 2 vials.</b></p>")
    bank.q[-1]["slips"] = [[1.5, "The math is right, but you cannot open half a vial. Round up to a whole vial."], [1, "One vial holds only 1 g. The dose is 1.5 g, so round up, not down."]]
    liquid_q(bank, "cefazolin 2 g IV before surgery", L_CEFAZ, 2, "g", 334, "mg", 1, 6,
             "One vial holds 1 g, so mix 2 vials, each with its own 2.5 mL. Each mixed vial holds about 3 mL, so 6 mL is all of both. 5.988 rounds to 6.0. Write 6, with no zero at the end. More than one vial is a red flag, so recheck the order. Here it is right.", ask="How many mL will you draw up in all?", give_text="Mix 2 vials. Draw up 6 mL in all. It is then diluted, as your agency’s IV drug guide says.")

    outcomes = f"""<h2>What You Will Be Able To Do</h2>
<p>When you finish this chapter and its practice questions, you will be able to:</p>
<ol class="steps">
<li>Read the mixing instructions on a label.</li>
<li><strong>Find</strong> H and Q in the final strength.</li>
<li><strong>Plug</strong> them into the one formula, and round at the end.</li>
<li>Work out how many vials a big dose needs.</li>
<li><strong>Check</strong> the answer and label what you mixed.</li>
</ol>
<p>The math is the same as {ch_link(5)} and {ch_link(6)}.</p>"""

    s71 = f"""<h2>7.1 What Reconstitution Means</h2>
<p>Some medications do not last long as a liquid. They come as a powder. You add a liquid to the powder just before you use it. That is reconstitution.</p>
<p>The liquid you add is called the <strong>diluent</strong>.</p>
<p>The label tells you three things:</p>
<ol class="steps">
<li><strong>Which diluent to use.</strong> For example, sterile water for injection.</li>
<li><strong>How much diluent to add.</strong> For example, 9.6 mL.</li>
<li><strong>The final strength.</strong> For example, 100 mg/mL. This is the strength of the drug after it is mixed.</li>
</ol>
<p class="sm-say">Mix first. Then Find, Plug, Check.</p>
<p>Once the powder is mixed, it is just a liquid with a strength. You already know what to do with that.</p>
{FORMULA}"""

    lab = ('ceftriaxone 1 g vial<br>For IV use: add 9.6 mL sterile water for injection<br>Final strength: 100 mg/mL'
           '<small>Use the mixed vial within the time on the label</small>')
    s72 = f"""<h2>7.2 Reading the Mixing Instructions</h2>
<p>A powder label has more numbers on it than any label so far (Table 7.1). Only one pair goes into the formula (Figure 7.1).</p>
{one("The label says", lab)}
{table("Table 7.1 What is on a powder label", ["On the label", "In this label", "What you use it for"], [
    ["Amount in the vial", "1 g", "The total amount of drug in the vial. It is not H."],
    ["Diluent", "sterile water for injection", "Use exactly this liquid."],
    ["Amount of diluent", "9.6 mL", "Add exactly this much. It is not Q."],
    ["Final strength", "100 mg/mL", "This gives you H and Q: H = 100 mg, Q = 1 mL."],
    ["Time limit", "on the label", "How long the mixed drug stays good, and how to store it."],
], row_head=True)}
<div class="sm-wrap">
{fig("fig_ch07_mix", "Figure 7.1", "Mix first. Only the final strength goes into the formula.",
     "Drawing in three steps. Step 1, powder: a vial labelled 1 g with powder at the bottom. That is the amount in the vial. It is not H. Step 2: a syringe adds 9.6 mL of sterile water to the vial. That is the diluent. It is not Q. Step 3, mixed: the vial is full of liquid and labelled 100 mg/mL. That is the final strength: H = 100 mg and Q = 1 mL.")}
{box("clinical-safety", "The powder takes up space", "<p>When powder dissolves, the liquid gets bigger. This is called displacement. Add 2.5 mL to a 1 g vial of cefazolin and you get about 3 mL (Figure 7.2, with Example 3).</p><p>So you cannot work out the strength from the vial amount and the diluent. Always use the final strength printed on the label.</p><p>Some powders take up almost no space, so the mixed volume is about the same as the diluent. You still use the final strength.</p>")}
{box("clinical-judgment", "One vial, more than one way to mix", "<p>Some labels give different instructions for different routes. Ceftriaxone is mixed to 100 mg/mL for IV use and to a stronger 250 mg/mL for IM use.</p><p>Mix it for the route that was ordered. Then use the final strength that goes with the way you mixed it.</p>")}
</div>"""

    ex1 = liquid_example(1, "An IV antibiotic", "The dose is part of a vial.",
                         "ceftriaxone 750 mg IV daily, for a child", "ceftriaxone 1 g vial<br>Add 9.6 mL sterile water for injection<br>Final strength: 100 mg/mL",
                         750, "mg", 100, "mg", 1, 7.5,
                         "<p>H and Q came from the final strength, not from the 9.6 mL.</p><p>The units match: mg and mg.</p><p>750 mg is three quarters of a 1 g vial. 1 g is 1000 mg, so the mixed vial holds about 1000 ÷ 100 = 10 mL. 7.5 mL is three quarters of that. That makes sense.</p>",
                         "Draw up 7.5 mL. It is then added to an IV bag or given as your agency’s IV drug guide says.", find_extra="<p>The 1 g and the 9.6 mL are not used in the formula.</p>")
    s73 = f"""<h2>7.3 Find, Plug, Check</h2>
<p>There is one new step at the start.</p>
<ol class="steps">
<li><strong>Mix.</strong> Add the diluent the label names, in the amount the label gives. Mix until the powder is fully dissolved.</li>
<li><strong>Find.</strong> Find D on the order. Find H and Q in the final strength.</li>
<li><strong>Plug.</strong> Type D ÷ H × Q = on your calculator. Round at the end.</li>
<li><strong>Check.</strong> Ask the five survival questions in <a href="#s7-5">7.5</a>. Do this before you give anything.</li>
</ol>
{ex1}"""

    ex2 = liquid_example(2, "An IM injection", "The final strength is 250 mg in each mL.",
                         "ampicillin 500 mg IM every 6 hours", "ampicillin 1 g vial<br>Add 3.5 mL sterile water for injection<br>Final strength: 250 mg/mL",
                         500, "mg", 250, "mg", 1, 2,
                         "<p>H and Q came from the final strength.</p><p>D is bigger than H, so the answer must be more than 1 mL. It is.</p><p>2 mL is within the 3 mL limit for one IM site (Chapter 6). Use a 3 mL syringe.</p>",
                         "Give 2 mL.")
    wrong = ("If you use the diluent", keys(["500", "÷", "1000", "×", "2.5"], "1.25") +
             "<p>This uses 1000 mg in 2.5 mL. But the mixed vial holds about 3 mL, not 2.5 mL. The answer, 1.25 mL, is too little drug.</p><p>Use the final strength.</p>")
    ex3 = liquid_example(3, "The diluent is not Q", "This is the mistake to watch for.",
                         "cefazolin 500 mg IM every 8 hours", "cefazolin 1 g vial<br>Add 2.5 mL sterile water for injection<br>Final strength: 334 mg/mL",
                         500, "mg", 334, "mg", 1, 1.5,
                         "<p>H and Q came from the final strength.</p><p>D is bigger than H, so the answer must be more than 1 mL. It is.</p><p>500 mg is half the vial. 1.5 mL is half of the 3 mL in the mixed vial. That makes sense.</p>",
                         "Give 1.5 mL.", after=wrong)
    ex4 = liquid_example(4, "The units do not match (g and mg)", "The order is in g. The final strength is in mg.",
                         "vancomycin 0.75 g IV every 12 hours", "vancomycin 1 g vial<br>Add 20 mL sterile water for injection<br>Final strength: 50 mg/mL",
                         0.75, "g", 50, "mg", 1, 15,
                         "<p>The units match now: mg and mg.</p><p>750 mg is three quarters of the vial. The mixed vial holds 1000 ÷ 50 = 20 mL. 15 mL is three quarters of that. That makes sense.</p>",
                         "Draw up 15 mL. It is then added to an IV bag as ordered.")
    ex5 = liquid_example(5, "An oral powder", "Some oral liquids are mixed from a powder too.",
                         "amoxicillin 400 mg PO every 8 hours", "amoxicillin powder for oral suspension<br>When mixed: 250 mg/5 mL",
                         400, "mg", 250, "mg", 5, 8,
                         "<p>The strength after mixing is 250 mg in 5 mL, so Q is 5 mL.</p><p>D is bigger than H, so the answer must be more than 5 mL. It is.</p><p>Shake the bottle before you measure. Use an oral syringe.</p>",
                         "Give 8 mL.")
    assert 1250 / 500 == 2.5 and 1250 / 50 == 25 and 500 / 50 == 10 and 25 - 2 * 10 == 5
    F_VIALS = sform("How many vials?", ["Dose ÷ Amount in one vial = Vials"], "Round up to a whole vial.")
    ex6 = ex("ex6", 6, "More than one vial", "The dose is bigger than the amount in one vial.", [
        ("Fix", "<p>The order is in g. The label is in mg.</p>" + keys(["1.25", "×", "1000"], "1250") + "<p>Now D = 1250 mg.</p>"),
        ("Vials", keys(["1250", "÷", "500"], "2.5") + "<p>Round up. You need 3 vials.</p><p>Add 10 mL of sterile water to each one.</p>"),
        ("Find", "<p>D = 1250 mg</p><p>H = 50 mg</p><p>Q = 1 mL</p>"),
        ("Plug", keys(["1250", "÷", "50", "×", "1"], "25")),
        ("Check", "<p>Each mixed vial holds 500 ÷ 50 = 10 mL. Two vials hold only 20 mL, so two are not enough. Three hold 30 mL.</p><p>25 mL is two full vials and half of the third.</p><p>More than one vial is a red flag. Recheck the order. Here it is right.</p>"),
        ("Answer", give("Mix 3 vials. Draw up 25 mL in all.") + "<p>It is then added to an IV bag as ordered.</p>"),
    ], cards=pair("vancomycin 1.25 g IV every 12 hours", "vancomycin 500 mg vial<br>Add 10 mL sterile water for injection<br>Final strength: 50 mg/mL"))
    s74 = f"""<h2>7.4 Worked Examples</h2>
<p>Mix first. Then the same formula and the same three steps.</p>
{ex2}{beside(ex3, fig("fig_ch07_space", "Figure 7.2", "Example 3: the powder takes up space, so the vial holds more than you added. The drug is mixed all through it.",
     "Two containers with the same mL scale. You add 2.5 mL: the first is filled to 2.5. You get about 3 mL: the second is filled to 3, and the top 0.5 mL is marked as more than you added. The drug is mixed all through the liquid. Below, with the diluent as Q: 500 ÷ 1000 × 2.5 = 1.25 mL, which is too little drug. With the final strength, 334 mg/mL: 500 ÷ 334 × 1 = 1.4970…, which rounds to 1.5 mL. Half the drug is half of the 3 mL."))}{ex4}{ex5}
<h3>When one vial is not enough</h3>
<p>Powder vials come in only a few sizes. A big dose can need more than one. Before you mix, find out how many.</p>
{F_VIALS}
<p>Both amounts must be in the same unit. If the answer is not a whole number, <strong>always round up</strong>. This is not the usual rounding rule: 2.1 vials means 3 vials.</p>
{box("clinical-safety", "Mix each vial by itself", "<p>Every vial gets the full amount of diluent on its label. Do not mix one vial with extra water to make up the volume. Water does not add drug.</p><p>In this book, a dose that needs more than one vial is a red flag. With powders it is often right, but recheck the order first. Then ask pharmacy if there is a bigger vial.</p>")}
{beside(ex6, fig("fig_ch07_vials", "Figure 7.3", "Example 6: 2.5 vials means you mix 3. Each vial gets its own 10 mL of diluent.",
     "Three vials side by side. Each one is labelled 500 mg and was mixed with 10 mL. The first and second are used up: draw up 10 mL from each. The third is half used: draw up 5 mL, and 5 mL is left over. Below: 10 + 10 + 5 = 25 mL. The formula gives the same answer: 1250 ÷ 50 × 1 = 25 mL."))}"""

    s75 = f"""<h2>7.5 Survival Checks</h2>
<p>Ask these five questions every time.</p>
{checks([
    ("Right diluent, right amount?", ["Use the liquid the label names, in the amount the label gives. A different amount makes a different strength."]),
    ("Did you use the final strength?", ["H and Q come from the final strength. The amount in the vial is not H. The amount of diluent is not Q."]),
    ("Do the units match?", [f"mg with mg. If the order is in g and the final strength is in mg, change D to mg first. See {ch_link(2)}."]),
    ("Does the size make sense?", ["Compare the dose to the whole vial. Half the vial should be about half of the mixed volume. To find the mixed volume, change the amount in the vial to the unit of H first (1 g = 1000 mg). Then divide by H, the amount in 1 mL: 1000 ÷ 100 = 10 mL.", "Is the dose bigger than the whole vial? Then one vial is not enough. Go back to <a href=\"#s7-4\">7.4</a>.",
                                   f"Check the route too, as in {ch_link(6)}: more than 3 mL in one IM site is a red flag."]),
    ("Is the vial labelled and in date?", ["Most powder vials, like the ones in this chapter, are single-dose. Use a single-dose vial once. Throw the rest away. Keep what is left only if the label says multiple-dose and your agency allows it.", "Will you keep what is left in a multiple-dose vial? Write the date and time you mixed it, the final strength, the date and time to throw it away, and your initials.",
                                           "Check the label for how long the mixed drug lasts and how to store it. If it is past that time, do not use it."]),
])}
{box("clinical-safety", "When the label is not clear", "<p>If you cannot find the mixing instructions or the final strength, do not guess and do not do your own math. Ask pharmacy, or check the product monograph or the reference your agency provides.</p>")}"""

    s76 = f"""<h2>7.6 Plug It In</h2>
<p>Type D from the order. Type H and Q from the <strong>final strength</strong>. The tool shows the keys to press, rounds the answer and runs the first checks.</p>
<p class="note">This is a practice tool for learning. Do not use it for patient care.</p>
{plugml("recon", "7.5", routes=[("iv", "IV"), ("im", "IM"), ("po", "By mouth")])}
<h3>Numbers to try</h3>
<ul>
<li>Order 750 mg. Final strength 100 mg in 1 mL. Route IV.</li>
<li>Order 500 mg. Final strength 334 mg in 1 mL. Route IM. Watch the rounding.</li>
<li>Order 1 g. Final strength 250 mg in 1 mL. Route IM. What two things does the tool tell you?</li>
<li>Order 400 mg. Final strength 250 mg in 5 mL. Route by mouth.</li>
<li>Order 1250 mg. Final strength 50 mg in 1 mL. One vial holds 500 mg. Route IV. How many vials?</li>
</ul>"""

    summary = f"""<h2>Survival Card</h2>
<p>The whole chapter on one screen. Take a screenshot.</p>
<div class="sm-card2">
<h3>Mix first</h3>
<ul><li>Use the diluent the label names.</li><li>Add the amount the label gives.</li><li>Mix until the powder is fully dissolved.</li></ul>
<h3>Then the formula</h3>
{FORMULA}
<ul><li>H and Q come from the <strong>final strength</strong>.</li><li>The amount in the vial is not H.</li><li>The amount of diluent is not Q.</li><li>How many vials? Dose ÷ amount in one vial. Round <strong>up</strong>. Mix each vial by itself.</li></ul>
<h3>The five survival checks</h3>
<ol><li>Right diluent, right amount?</li><li>Did you use the final strength?</li><li>Do the units match?</li><li>Does the size make sense? Compare the dose to the whole vial.</li><li>Is the vial labelled and in date? Single-dose: use it once and throw the rest away. Keeping a multiple-dose vial: date and time mixed, final strength, discard time, your initials.</li></ol>
<h3>Red flags</h3>
<ul><li>More than 3 mL in one IM site.</li><li>A dose that needs more than one vial. It may be right. Recheck first.</li></ul>
<p class="sm-say">A red flag means: Stop. Recheck. Ask.</p>
</div>
{next_row(N)}"""

    practice = """<p>Each label gives the mixing instructions and the final strength. Use the final strength. Round once, at the end: two decimal places for under 1 mL, one decimal place for 1 mL or more. Every question shows the full solution.</p>
<p>Questions 11 and 12 are about the diluent and about labelling. Questions 13 and 14 need more than one vial.</p>"""


    terms = [
        {"t": "discard time", "d": "The date and time after which a mixed medication must be thrown away. The label or pharmacy tells you how long it lasts."},
        {"t": "IV drug guide", "d": "Your agency’s guide that says how to give each IV drug: pushed, diluted or in a bag, and how fast."},
        {"t": "reconstitution", "d": "Adding a liquid to a powdered medication to make it ready to give."},
        {"t": "diluent", "d": "The liquid added to a powder, such as sterile water for injection. The label names which one to use."},
        {"t": "final strength", "d": "The strength of the drug after it is mixed, such as 100 mg/mL. It gives you H and Q."},
        {"t": "amount in the vial", "d": "The total amount of drug in a powder vial, such as 1 g. It is not used as H."},
        {"t": "sterile water for injection", "d": "A common diluent for powdered injections."},
        {"t": "displacement", "d": "The space the powder takes up when it dissolves. It makes the mixed volume bigger than the diluent you added."},
        {"t": "powder for oral suspension", "d": "An oral medication that comes as a powder and is mixed with water to make a liquid."},
        {"t": "single-dose vial", "d": "A vial meant for one dose. Anything left over is discarded as your agency’s policy says."},
        {"t": "multiple-dose vial", "d": "A vial that may be used for more than one dose. Once mixed, label it with the date and time, the final strength, the discard time and your initials."},
        {"t": "product monograph", "d": "The manufacturer’s official document for a drug. It includes the mixing instructions."},
        {"t": "red flag", "d": "A sign that an answer may be wrong. It means: Stop. Recheck. Ask."},
        {"t": "dose ordered (D)", "d": "The amount of drug the prescriber wants the patient to get in one dose. On a simple order, it is the number and unit right after the drug name. If its unit does not match the label, change D to the label’s unit."},
        {"t": "dose on hand (H)", "d": "The amount of drug named in the strength, such as the 250 mg in 250 mg/5 mL. In heparin 25 000 units in 500 mL, H is 25 000 units."},
        {"t": "quantity (Q)", "d": "The amount that H comes in, such as the 5 mL in 250 mg/5 mL, or 1 tablet. H and Q always come from the same strength."},
        {"t": "vial", "d": "A small glass or plastic bottle with a rubber stopper. It may hold one dose or several."},
    ]
    pages = [
        ("s7-1", "7.1 What Reconstitution Means", "text", s71),
        ("s7-2", "7.2 Reading the Mixing Instructions", "text", s72),
        ("s7-3", "7.3 Find, Plug, Check", "text", s73),
        ("s7-4", "7.4 Worked Examples", "text", s74),
        ("s7-5", "7.5 Survival Checks", "text", s75),
        ("plug-it-in", "7.6 Plug It In", "text", s76),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    doc = shell.chapter(N, "Chapter 7 of Survival Math: A Canadian Open Text. Reconstitution: mixing a powdered medication as the label says, then using the final strength in the one formula.",
                        ["Some medications come as a powder. You mix them first. Then you use the same formula as before.",
                         "The new skill is reading the label: which numbers go in the formula, and which ones do not."],
                        pages, bank, terms, outcomes=outcomes, tool={"id": "plug-it-in", "label": "Plug It In"}, search_hint="e.g. diluent, final strength")
    return FILES[N], doc, bank
