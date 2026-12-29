"""Chapter 4: The One Formula: Tablets and Capsules."""
from lib import *

N = 4
FACTOR = {("g", "mg"): 1000, ("mg", "mcg"): 1000}
FORMULA = ('<div class="sm-formula" role="group" aria-label="The formula"><span class="lbl">The one formula</span>'
           '<span class="f">Dose ordered ÷ Dose on hand × Quantity = Amount to give</span>'
           '<span class="short">D ÷ H × Q = amount to give</span></div>')


def solve(D, Du, H, Hu, Q=1):
    """Returns (converted D or None, answer). Converts the order to match the label."""
    conv = D * FACTOR[(Du, Hu)] if Du != Hu else None
    return conv, (conv if conv is not None else D) / H * Q


def plural(n, form):
    return form if n <= 1 + 1e-9 else form + "s"


def example(num, title, why, order, label, D, Du, H, Hu, form, expect, check, give_text, after=""):
    conv, ans = solve(D, Du, H, Hu)
    assert abs(ans - expect) < 1e-9, (title, ans, expect)
    find = f"<p>D = {fmt(D)} {Du}</p><p>H = {fmt(H)} {Hu}</p><p>Q = 1 {form}</p>"
    steps = []
    if conv is not None:
        find += stop(f"Stop. D is in {Du}. H is in {Hu}. They must match.")
    steps.append(("Find", find))
    if conv is not None:
        steps.append(("Fix", f"<p>Change D to the label’s unit. To go from {Du} to {Hu}, multiply by 1000.</p>"
                      + keys([fmt(D), "×", "1000"], fmt(conv)) + f"<p>Now D = {fmt(conv)} {Hu}.</p>"))
    d2 = conv if conv is not None else D
    steps += [("Plug", keys([fmt(d2), "÷", fmt(H), "×", "1"], fmt(ans))), ("Check", check), ("Give", give(give_text))]
    h = ex(f"ex{num}", num, title, why, steps, cards=pair(order, label))
    return h.replace("</section>", after + "</section>") if after else h


def build(shell):
    bank = Bank()
    QDATA = [
        ("furosemide 40 mg PO daily", "furosemide 20 mg tablets", 40, "mg", 20, "mg", "tablet", 2,
         "The units match. D is bigger than H, the dose in one tablet, so more than 1 makes sense."),
        ("acetaminophen 975 mg PO every 6 hours as needed for pain", "acetaminophen 325 mg tablets", 975, "mg", 325, "mg", "tablet", 3,
         "The units match. 3 tablets is the top of the normal range, so read the order and the label once more."),
        ("cephalexin 500 mg PO four times a day", "cephalexin 250 mg capsules", 500, "mg", 250, "mg", "capsule", 2,
         "The units match. Whole capsules. Nothing to split."),
        ("hydrochlorothiazide 12.5 mg PO daily", "hydrochlorothiazide 25 mg scored tablets", 12.5, "mg", 25, "mg", "tablet", 0.5,
         "The units match. D is smaller than H, the dose in one tablet, so less than 1 makes sense. The tablet is scored, so you can split it. Write 0.5, never .5."),
        ("warfarin 7.5 mg PO daily", "warfarin 5 mg scored tablets", 7.5, "mg", 5, "mg", "tablet", 1.5,
         "The units match. The tablet is scored, so one whole tablet plus one half is fine. Follow your agency’s double-check policy for anticoagulants (drugs that slow blood clotting)."),
        ("potassium chloride 20 mmol PO daily", "potassium chloride 20 mmol extended-release tablets", 20, "mmol", 20, "mmol", "tablet", 1,
         "The units match (mmol and mmol). The formula works with any unit, as long as D and H match. This tablet is extended-release, so do not split or crush it."),
        ("cefuroxime 0.5 g PO twice a day", "cefuroxime 250 mg tablets", 0.5, "g", 250, "mg", "tablet", 2,
         "After the fix, the units match. D is bigger than H, the dose in one tablet, so more than 1 makes sense."),
        ("levothyroxine 0.075 mg PO daily", "levothyroxine 25 mcg tablets", 0.075, "mg", 25, "mcg", "tablet", 3,
         "After the fix, the units match. Without the fix, the calculator shows 0.003, which nobody can give. If an answer cannot be right, check your units."),
        ("prednisone 20 mg PO daily", "prednisone 5 mg tablets", 20, "mg", 5, "mg", "tablet", 4,
         "The units match. But 4 tablets is more than 3 tablets. That is a red flag: Stop. Recheck. Ask. Here the math is correct, so ask pharmacy if they have a larger strength. If they do not, give 4 tablets."),
        ("digoxin 0.125 mg PO daily", "digoxin 0.0625 mg tablets", 0.125, "mg", 0.0625, "mg", "tablet", 2,
         "The units match. Count the decimal places as you type. One slipped digit changes the answer ten times."),
    ]
    assert fmt(0.075 / 25) == "0.003"
    for order, label, D, Du, H, Hu, form, expect, check in QDATA:
        conv, ans = solve(D, Du, H, Hu)
        assert abs(ans - expect) < 1e-9, (order, ans, expect)
        rat = f"<p><b>Find:</b> D = {fmt(D)} {Du}, H = {fmt(H)} {Hu}, Q = 1 {form}.</p>"
        if conv is not None:
            rat += f"<p><b>Fix:</b> the units do not match. {fmt(D)} {Du} × 1000 = {fmt(conv)} {Hu}.</p>"
        rat += f"<p><b>Plug:</b> {fmt(conv if conv is not None else D)} ÷ {fmt(H)} × 1 = {fmt(ans)}</p>"
        rat += f"<p><b>Check:</b> {check}</p><p><b>Give {fmt(ans)} {plural(ans, form)}.</b></p>"
        bank.num(f"Order: <strong>{order}</strong>. Label: <strong>{label}</strong>. How many {form}s will you give for one dose?",
                 ans, form + "(s)", rat)
    assert abs(150 / 100 - 1.5) < 1e-9 and fmt(1.5 / 500) == "0.003"
    bank.mc("Order: <strong>gabapentin 150 mg PO at bedtime</strong>. Label: <strong>gabapentin 100 mg capsules</strong>. Your calculator shows 1.5. What should you do?",
            ["Open a second capsule and give about half of its powder along with one whole capsule.",
             "Give 2 capsules, because an answer of 1.5 is rounded up to the next whole capsule.",
             "Do not give it. Chart the dose as held, because a capsule cannot be split.",
             "Do not give it yet. Recheck your math, then contact pharmacy or the prescriber."], "d",
            "<strong>D is correct.</strong> The math is right: 150 ÷ 100 × 1 = 1.5. But a capsule cannot be split, so this answer fails the survival check “Can you really give it?”. Stop, recheck, then ask for a strength or form you can give. <strong>A is incorrect:</strong> nobody can measure half the powder of a capsule. <strong>B is incorrect:</strong> it gives 200 mg, a dose that was not ordered. <strong>C is incorrect:</strong> charting the dose as held does not get the patient the medication. Tell pharmacy or the prescriber now. They can find a strength or form you can give.")
    bank.mc("Order: <strong>sulfasalazine 1.5 g PO with supper</strong>. Label: <strong>sulfasalazine 500 mg tablets</strong>. A classmate’s calculator shows 0.003. What most likely went wrong?",
            ["The classmate divided the dose on hand by the dose ordered instead of the other way.",
             "The classmate did not change D from g to mg before plugging in the numbers.",
             "The classmate left the quantity out of the formula, so the answer came out too small.",
             "The classmate rounded the answer too early, before the last step of the formula."], "b",
            "<strong>B is correct.</strong> 1.5 ÷ 500 × 1 = 0.003. The order is in g and the label is in mg. Fix the units first: 1.5 g × 1000 = 1500 mg. Then 1500 ÷ 500 × 1 = 3 tablets. <strong>A is incorrect:</strong> 500 ÷ 1.5 gives more than 300, not 0.003. <strong>C is incorrect:</strong> Q is 1, and leaving out × 1 does not change the answer. <strong>D is incorrect:</strong> there is nothing to round here.")

    outcomes = f"""<h2>What You Will Be Able To Do</h2>
<p>When you finish this chapter and its practice questions, you will be able to:</p>
<ol class="steps">
<li><strong>Find</strong> the three numbers you need: the dose ordered, the dose on hand and the quantity.</li>
<li><strong>Plug</strong> them into one formula on your calculator.</li>
<li><strong>Check</strong> that the answer is safe and makes sense before you give anything.</li>
<li>Work out how many tablets a whole order needs, and how long a supply will last.</li>
<li>Use the same formula for puffs and patches.</li>
</ol>
{box("clinical-safety", "Why this matters", "<p>The math in this chapter is easy. The danger is a missed unit, a slipped decimal point, or an answer nobody checked. This chapter gives you a routine that catches all three.</p>")}
<p>This chapter is for all students. Two of the examples use the unit conversions from {ch_link(2)}.</p>"""

    s41 = f"""<h2>4.1 The Formula</h2>
<p>There is one formula. Learn it once. You will use it for every tablet and capsule you give.</p>
{FORMULA}
<p class="sm-say">Say it out loud: “What I want, divided by what I have, times what it comes in.”</p>
<h3>The three numbers</h3>
<p>Table 4.1 shows what D, H and Q mean.</p>
{table("Table 4.1 The three numbers in the formula", ["Letter", "Name", "What it means", "Where you find it"], [
    ["D", "Dose ordered", "How much drug the prescriber wants the patient to get.", "The order, or the medication administration record (MAR)."],
    ["H", "Dose on hand", "How much drug is in one tablet or one capsule. It is the number in the strength on the label.", "The label."],
    ["Q", "Quantity", "What H comes in.", "The label. For tablets and capsules, Q is always 1."]], row_head=True)}
<p>{ch_link(3)} shows you where to find each number on a real order and a real label. Does your school teach dimensional analysis, or ratio and proportion? See <a href="{OTHER_FILE}">Appendix B</a>. The numbers and the answers are the same.</p>
{box("math-tip", "Keep the × 1", "<p>For tablets and capsules, Q is always 1. One tablet. One capsule. Multiplying by 1 changes nothing, so some people skip it.</p><p>Do not skip it. In " + ch_link(5) + " the Q becomes millilitres, and the same formula still works.</p>")}"""

    ex1 = example(1, "A simple order", "The order and the label are both in mg.",
                  "acetaminophen 650 mg PO every 6 hours as needed for pain", "acetaminophen 325 mg tablets",
                  650, "mg", 325, "mg", "tablet", 2,
                  "<p>The units match: mg and mg.</p><p>D is bigger than H, the dose in one tablet, so more than 1 tablet makes sense.</p><p>2 tablets is a normal amount.</p>",
                  "Give 2 tablets.")
    s42 = f"""<h2>4.2 Find, Plug, Check</h2>
<p>Every calculation in this book uses the same three steps.</p>
<ol class="steps">
<li><strong>Find.</strong> Find D on the order. Find H and Q on the label.</li>
<li><strong>Plug.</strong> Type D ÷ H × Q = on your calculator.</li>
<li><strong>Check.</strong> Ask the five survival questions in <a href="#s4-4">4.4</a>. Do this before you give anything.</li>
</ol>
<p class="sm-next">Here are the three steps in action (Figure 4.1). Press the keys on your own calculator as you read.</p>
{beside(ex1, fig("fig_ch04_dhq", "Figure 4.1", "Example 1: D comes from the order. H and Q come from the label.",
     "An order card above a bottle label, with tags to the right. The order reads acetaminophen 650 mg PO every 6 hours as needed for pain; 650 mg is marked D. The bottle label reads acetaminophen 325 mg tablets, 100 tablets; 325 mg is marked H and 1 tablet is marked Q. Below: D ÷ H × Q, 650 ÷ 325 × 1 = 2. Give 2 tablets. Two tablets are drawn."))}"""

    assert fmt(0.1 / 50) == "0.002"
    skip = step("If you skip the fix", keys(["0.1", "÷", "50", "×", "1"], fmt(0.1 / 50)) +
                "<p>Nobody can give 0.002 of a tablet. A silly answer is a warning. Go back and check your units.</p>")
    ex2 = example(2, "Half a tablet", "D is smaller than H, the dose in one tablet.",
                  "metoprolol 25 mg PO twice a day", "metoprolol 50 mg scored tablets", 25, "mg", 50, "mg", "tablet", 0.5,
                  "<p>The units match: mg and mg.</p><p>D is smaller than H, the dose in one tablet, so less than 1 tablet makes sense.</p><p>The tablet is scored, so it can be split in half.</p><p>Write 0.5, never .5.</p>",
                  "Give 0.5 tablet (half a tablet).")
    ex3 = example(3, "The units do not match (mg and mcg)", "The order is in mg. The label is in mcg.",
                  "levothyroxine 0.1 mg PO daily", "levothyroxine 50 mcg tablets", 0.1, "mg", 50, "mcg", "tablet", 2,
                  "<p>The units match now: mcg and mcg.</p><p>D is bigger than H, the dose in one tablet, so more than 1 tablet makes sense.</p><p>2 tablets is a normal amount.</p>",
                  "Give 2 tablets.", after=skip)
    ex4 = example(4, "The units do not match (g and mg)", "The order is in g. The label is in mg.",
                  "amoxicillin 1 g PO twice a day", "amoxicillin 500 mg capsules", 1, "g", 500, "mg", "capsule", 2,
                  "<p>The units match now: mg and mg.</p><p>D is bigger than H, the dose in one capsule, so more than 1 capsule makes sense.</p><p>Whole capsules. Nothing to split.</p>",
                  "Give 2 capsules.")
    s43 = f"""<h2>4.3 Worked Examples</h2>
<p>Same formula. Same three steps. Press the keys as you read.</p>
{ex2}
<h3>Fixing the units</h3>
<p>D and H must be in the same unit before you plug in (Table 4.2). One rule keeps it simple: <strong>always change D, the dose ordered, to the label’s unit.</strong> This changes how D is written in your math, not the amount. The order itself stays as written.</p>
{table("Table 4.2 The four conversions you need for tablets and capsules", ["To change", "Do this", "Example"], [
    ["g to mg", "× 1000", f"1 g = {fmt(1 * 1000)} mg"], ["mg to mcg", "× 1000", f"0.1 mg = {fmt(0.1 * 1000)} mcg"],
    ["mg to g", "÷ 1000", f"500 mg = {fmt(500 / 1000)} g"], ["mcg to mg", "÷ 1000", f"50 mcg = {fmt(50 / 1000)} mg"]], row_head=True)}
<p>Big unit to small unit: multiply. Small unit to big unit: divide. {ch_link(2)} has the full list.</p>
{ex3}{ex4}"""

    s44 = f"""<h2>4.4 Survival Checks</h2>
<p>Your calculator does the math correctly. But it only knows what you typed. Ask these five questions every time, before you give anything.</p>
{checks([
    ("Do the units match?", ["mg with mg. mcg with mcg. If they do not match, change D to the label’s unit first. Then plug in again."]),
    ("Does the size make sense?", ["If D is bigger than H, the order is more than the dose in one tablet. So the answer must be more than 1. If D is smaller than H, the answer must be less than 1. If they are the same, the answer is 1.", f"You can guess the answer before you calculate it. {ch_link(5)} shows how."]),
    ("Is it a normal amount?", ["Most doses are between half a tablet and 3 tablets. More than 3 is a red flag. A red flag means: Stop. Recheck. Ask.",
                                "Sometimes more than 3 is right. Prednisone 20 mg from 5 mg tablets is 4 tablets. Recheck anyway, and ask pharmacy if they have another strength."]),
    ("Can you really give it?", ["You can give whole tablets. You can give half a tablet only if the tablet is scored. You cannot split a capsule. Do not split or crush an extended-release or enteric-coated tablet unless pharmacy says you can.",
                                 "If your answer is 1.5 capsules, or 0.75 of a tablet, do not round it. Do not give it yet. Recheck your math. If it is right, ask pharmacy or the prescriber for a strength or form you can give."]),
    ("Is it written safely?", [f"Write 0.5, never .5: always use a leading zero. Write 2, never 2.0: never use a trailing zero. A missed decimal point can make a dose ten times too big, or more ({ISMP_CITE})."])])}
{box("clinical-safety", "When an answer fails a check", "<ol><li>Stop. Do not give the medication.</li><li>Start again from the order and the label.</li><li>Still fails? Ask pharmacy, the prescriber or your instructor.</li></ol><p>Asking is safe practice. Guessing is not.</p>")}
{box("scope-in-practice", "Who checks your math?", "<p>Your school and your agency have rules. They say who must check a student’s calculation. They also say which medications need an independent double check: a second person works out the dose alone, and then you compare. Follow the rules every time.</p><p>Your provincial or territorial regulator (the group that licenses nurses, often called a college) sets the limits of your practice. Your agency can narrow them, but cannot widen them.</p>")}"""

    assert 600 / 300 == 2 and 2 * 2 * 10 == 40
    assert (6 / 2, 4 / 2, 2 / 2) == (3, 2, 1) and (3 * 4, 2 * 3, 1 * 2) == (12, 6, 2) and 12 + 6 + 2 == 20
    assert fmt(25 / 3)[:4] == "8.33" and 8 * 3 == 24
    ex5 = ex("ex5", 5, "Enough for the whole order", "The order has an end date.", [
        ("One dose", keys(["600", "÷", "300", "×", "1"], "2") + "<p>One dose is 2 tablets.</p>"),
        ("All doses", "<p>2 tablets, 2 times a day, for 10 days:</p>" + keys(["2", "×", "2", "×", "10"], "40")),
        ("Check", "<p>2 tablets, 2 times a day, is 4 tablets a day. 10 days of 4 is 40. It matches.</p><p>The 40 is the supply. It is not the dose. The patient still takes 2 tablets each time.</p>"),
        ("Answer", give("The patient needs 40 tablets."))],
        cards=pair("penicillin V 600 mg PO twice a day for 10 days", "penicillin V 300 mg tablets"))
    ex6 = ex("ex6", 6, "A dose that steps down", "The dose changes every few days.", [
        ("Each step", "<p>6 mg is 6 ÷ 2 × 1 = 3 tablets. 3 × 4 days = 12</p><p>4 mg is 4 ÷ 2 × 1 = 2 tablets. 2 × 3 days = 6</p><p>2 mg is 2 ÷ 2 × 1 = 1 tablet. 1 × 2 days = 2</p>"),
        ("Add them", keys(["12", "+", "6", "+", "2"], "20")),
        ("Check", "<p>There are three steps in the order and three numbers in the sum.</p><p>4 + 3 + 2 is 9 days. Figure 4.2 has 9 days.</p>"),
        ("Answer", give("The patient needs 20 tablets."))],
        cards=pair("dexamethasone 6 mg PO daily for 4 days, then 4 mg daily for 3 days, then 2 mg daily for 2 days, then stop", "dexamethasone 2 mg tablets"))
    ex7 = ex("ex7", 7, "When will they run out?", "A patient has 25 tablets left. They take 1 tablet three times a day.", [
        ("Plug", "<p>tablets left ÷ tablets each day</p>" + keys(["25", "÷", "3"], "8.3333…")),
        ("Round", "<p>Count only full days. Drop the part day. Do not round up, even for 8.9.</p>"),
        ("Check", "<p>8 days × 3 = 24 tablets. That leaves 1 tablet, which is not enough for day 9.</p>"),
        ("Answer", give("Enough for 8 full days."))])
    s_supply = f"""<h2>4.5 How Many for the Whole Order?</h2>
<p>Sometimes the question is not “how many for one dose?”. A family asks if they have enough tablets. A patient is going home for a week. First find one dose, as always. Then multiply.</p>
<div class="sm-formula" role="group" aria-label="The supply formula"><span class="lbl">For the whole order</span>
<span class="f">Tablets in one dose × Doses in a day × Days = Tablets needed</span></div>
{ex5}
<h3>When the dose changes</h3>
<p>Some orders step down a little at a time. This is called a <strong>taper</strong>. Work out each step on its own. Then add the steps.</p>
{beside(ex6, fig("fig_ch04_taper", "Figure 4.2", "Example 6: each column is one day. Count the tablets.",
     "Nine columns, one for each day. Days 1 to 4 have 3 tablets each, for 6 mg: 12 tablets. Days 5 to 7 have 2 tablets each, for 4 mg: 6 tablets. Days 8 and 9 have 1 tablet each, for 2 mg: 2 tablets. In all, 20 tablets."))}
{box("clinical-safety", "Do not skip a step", "<p>The steps are there for a reason. Some drugs can make a patient very sick if they stop all at once. Steroids taken for weeks are one example.</p><p>Teach the patient to follow the days in order. Write the days on a calendar with them. Is the order unclear? Ask the prescriber or pharmacy.</p>")}
<h3>How long will it last?</h3>
{ex7}
{box("scope-in-practice", "When the count must match", "<p>Many agencies count opioids and some other drugs at every shift change. The math is a subtraction: tablets at the start − tablets signed out = tablets left. If pharmacy brought more, add those first.</p><p>If the count does not match, do not change the number to make it fit. Count again with a second nurse. Still wrong? Tell the nurse in charge right away and follow your agency’s policy.</p>")}"""

    assert 400 / 200 == 2 and 120 / (2 * 2) == 30 and 50 + 25 == 75 and 72 / 24 == 3 and 30 / 3 == 10 and 10 * 2 == 20
    ex8 = ex("ex8", 8, "Puffs from an inhaler", "The strength is the dose in 1 puff.", [
        ("Find", "<p>D = 400 mcg</p><p>H = 200 mcg</p><p>Q = 1 puff</p>"),
        ("Plug", keys(["400", "÷", "200", "×", "1"], "2")),
        ("How long", "<p>2 puffs, 2 times a day, is 4 puffs a day.</p>" + keys(["120", "÷", "4"], "30")),
        ("Check", "<p>The units match: mcg and mcg.</p><p>D is bigger than H, so more than 1 puff makes sense.</p>"),
        ("Give", give("Give 2 puffs. The inhaler lasts 30 days."))],
        cards=pair("ciclesonide 400 mcg inhaled twice a day", "ciclesonide 200 mcg in each puff<small>120 puffs</small>"))
    ex9 = ex("ex9", 9, "Patches that add up", "The dose needs two patches at the same time.", [
        ("Find", "<p>D = 75 mcg/h</p><p>The unit has 50 mcg/h and 25 mcg/h patches.</p>"),
        ("Add", "<p>Use the fewest patches that add up to D:</p>" + keys(["50", "+", "25"], "75")),
        ("For 30 days", "<p>72 hours ÷ 24 = 3 days for each change.</p><p>30 ÷ 3 = 10 changes. Each change is 2 patches.</p>" + keys(["10", "×", "2"], "20")),
        ("Check", "<p>One of each: 50 + 25 = 75 mcg/h, as ordered.</p><p>Half of the 20 patches are 50 mcg/h and half are 25 mcg/h.</p>"),
        ("Give", give("Put on one 50 mcg/h patch and one 25 mcg/h patch."))],
        cards=pair("fentanyl patch 75 mcg/h, change every 72 hours", "fentanyl 50 mcg/h patches<br>fentanyl 25 mcg/h patches"))
    s_puff = f"""<h2>4.6 Puffs and Patches</h2>
<p>The formula does not care what the drug comes in. If the label gives the dose in <strong>one</strong> of something, Q is 1 (Table 4.3).</p>
{table("Table 4.3 When Q is 1 of something else", ["The drug comes as", "A strength on a label", "Q"], [
    ["Inhaler", "200 mcg in each puff. The label may say “actuation” or “dose”.", "1 puff"],
    ["Patch", "25 mcg/h. This patch lets out 25 mcg every hour.", "1 patch"],
    ["Suppository", "650 mg", "1 suppository"]], row_head=True)}
{ex8}
<p>Many inhalers have a counter. Read it before you do the math. It tells you how many puffs are really left.</p>
<h3>Patches</h3>
<p>Some patches are named by how much drug they let out each hour. The order and the label then both say mcg/h, so the units match.</p>
{box("clinical-safety", "Patch safety", f"<ul><li><strong>Take the old patch off first.</strong> Look for it on the whole body. Two sets of patches is a double dose.</li><li><strong>Do not cut a patch</strong> unless pharmacy says you can. Cutting some patches lets the drug out all at once.</li><li><strong>A used patch still holds drug.</strong> Follow your agency’s policy to discard it. For an opioid patch, that often needs a witness.</li><li><strong>Fentanyl patches are not for a first opioid.</strong> They are only for patients who already take enough opioid every day: at least 60 mg of morphine by mouth each day, or the same amount of another opioid ({FENT_CITE}). Not sure? Do not put it on. Ask.</li><li><strong>Keep heat off a fentanyl patch.</strong> No heating pad and no hot tub. Heat lets the drug in faster.</li></ul>")}
{beside(ex9, fig("fig_ch04_patch", "Figure 4.3", "Example 9: change the patches every 3 days. 30 days is 10 changes.",
     "A calendar of 30 squares in rows of six. Days 1, 4, 7, 10, 13, 16, 19, 22, 25 and 28 are dark: these are the 10 days when the patches are changed. Below: 30 ÷ 3 = 10 changes, and 10 × 2 = 20 patches."))}
<p>The answer is not a whole number? You cannot give half a puff, and you do not cut a patch to make half. Stop, recheck, and ask pharmacy for another strength.</p>"""

    units = "".join(f"<option>{u}</option>" for u in ["mg", "mcg", "g", "mmol", "units"])
    s45 = f"""<h2>4.7 Plug It In</h2>
<p>Try the formula with your own numbers. The tool shows the keys to press and runs the first survival checks.</p>
<p class="note">This is a practice tool for learning. Do not use it for patient care.</p>
<form class="plug" id="plug" novalidate aria-label="Plug It In practice tool">
<div class="row"><label for="pD">Dose ordered (D)<small>From the order</small></label>
<input id="pD" type="text" inputmode="decimal" autocomplete="off"><select id="pDu" aria-label="Unit of the dose ordered">{units}</select></div>
<div class="row"><label for="pH">Dose on hand (H)<small>From the label</small></label>
<input id="pH" type="text" inputmode="decimal" autocomplete="off"><select id="pHu" aria-label="Unit of the dose on hand">{units}</select></div>
<div class="row"><label for="pQ">Quantity (Q)<small>For tablets and capsules, always 1</small></label>
<input id="pQ" type="text" inputmode="decimal" autocomplete="off" value="1"><select id="pF" aria-label="Tablet or capsule"><option>tablet</option><option>capsule</option></select></div>
<div class="qactions"><button class="btn" type="submit">Plug it in</button><button class="btn alt" type="button" id="pClear">Clear</button></div>
<div class="out" aria-live="polite"></div>
</form>
<h3>Numbers to try</h3>
<ul>
<li>Order 650 mg. Label 325 mg tablets.</li>
<li>Order 0.1 mg. Label 50 mcg tablets. Watch what the tool tells you to do.</li>
<li>Order 150 mg. Label 100 mg capsules. Can you give this?</li>
<li>Order 20 mg. Label 5 mg tablets. Is this a red flag?</li>
</ul>"""

    summary = f"""<h2>Survival Card</h2>
<p>The whole chapter on one screen. Take a screenshot.</p>
<div class="sm-card2">
<h3>The formula</h3>
{FORMULA}
<h3>The five survival checks</h3>
<ol><li>Do the units match? If not, change D to the label’s unit.</li><li>Does the size make sense? D bigger than H, more than 1. D smaller than H, less than 1. The same, 1.</li><li>Is it a normal amount?</li><li>Can you really give it?</li><li>Is it written safely? 0.5, never .5. And 2, never 2.0.</li></ol>
<h3>For the whole order</h3>
<p>Tablets in one dose × doses in a day × days. If the dose changes, do each step and add.</p>
<h3>Red flags</h3>
<ul><li>More than 3 tablets or capsules for one dose.</li><li>An answer that is not a whole tablet or half of a scored tablet.</li></ul>
<p class="sm-say">A red flag means: Stop. Recheck. Ask.</p>
</div>
{next_row(N)}"""

    practice = """<p>Use your calculator. Type the number, then select <strong>Check answer</strong>. Every question shows the full solution.</p>
<p>Questions 11 and 12 ask what to do when an answer looks wrong.</p>"""


    terms = [
        {"t": "one formula", "d": "D ÷ H × Q = the amount to give. This book uses it for tablets, liquids and injections. Chapter 13 also uses it for infusions ordered by dose."},
        {"t": "dose ordered (D)", "d": "The amount of drug the prescriber wants the patient to get in one dose. On a simple order, it is the number and unit right after the drug name. If its unit does not match the label, change D to the label’s unit."},
        {"t": "dose on hand (H)", "d": "The amount of drug named in the strength, such as the 250 mg in 250 mg/5 mL. In heparin 25 000 units in 500 mL, H is 25 000 units."},
        {"t": "quantity (Q)", "d": "The amount that H comes in, such as the 5 mL in 250 mg/5 mL, or 1 tablet or 1 puff. H and Q always come from the same strength."},
        {"t": "strength", "d": "How much drug is in each tablet, capsule or set volume of liquid. It is printed on the label, for example 250 mg/5 mL. It gives you H and Q."},
        {"t": "scored tablet", "d": "A tablet with a line pressed into it so it can be split into two equal halves."},
        {"t": "capsule", "d": "A shell filled with powder, beads or liquid. It cannot be split into part doses."},
        {"t": "extended-release tablet", "d": "A tablet made to release its drug slowly over many hours. Do not split or crush it unless pharmacy says you can. That can release the whole dose at once."},
        {"t": "enteric-coated tablet", "d": "A tablet with a coating that stops it from dissolving in the stomach. Do not split or crush it unless pharmacy says you can."},
        {"t": "leading zero", "d": "A zero written in front of the decimal point when there is no whole number, as in 0.5. Always use one."},
        {"t": "trailing zero", "d": "A zero written at the end of a number after the decimal point, as in 5.0. Never use one."},
        {"t": "medication administration record (MAR)", "d": "The record that lists each ordered medication, its dose and the times it is due."},
        {"t": "red flag", "d": "A sign that an answer may be wrong. It means: Stop. Recheck. Ask."},
        {"t": "taper", "d": "An order that lowers the dose in steps over days or weeks, instead of stopping it all at once. To count the tablets, work out each step, then add."},
        {"t": "patch", "d": "A drug on a sticky square that goes through the skin over hours or days. The label may give the dose for each hour, such as 25 mcg/h. Take the old one off first."},
        {"t": "conversion", "d": "Changing a number from one unit to another without changing the amount."},
    ]
    pages = [
        ("s4-1", "4.1 The Formula", "text", s41),
        ("s4-2", "4.2 Find, Plug, Check", "text", s42),
        ("s4-3", "4.3 Worked Examples", "text", s43),
        ("s4-4", "4.4 Survival Checks", "text", s44),
        ("s4-5", "4.5 How Many for the Whole Order?", "text", s_supply),
        ("s4-6", "4.6 Puffs and Patches", "text", s_puff),
        ("plug-it-in", "4.7 Plug It In", "text", s45),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    doc = shell.chapter(N, "Chapter 4 of Survival Math: A Canadian Open Text. One formula for every tablet and capsule: dose ordered ÷ dose on hand × quantity, with calculator keys, safety checks and practice questions.",
                        ["This chapter teaches one formula. You will use it for every tablet and capsule you give, and again for liquids and injections in the next chapters.",
                         "You have a calculator. Your job is to find three numbers, plug them in, and check that the answer makes sense."],
                        pages, bank, terms, outcomes=outcomes, tool={"id": "plug-it-in", "label": "Plug It In"}, search_hint="e.g. scored, mcg")
    return FILES[N], doc, bank
