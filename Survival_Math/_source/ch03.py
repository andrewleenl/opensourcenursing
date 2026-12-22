"""Chapter 3: Reading the Order and the Label."""
from lib import *

N = 3
DPD = ('<a href="https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html" '
       'target="_blank" rel="noopener">Drug Product Database</a>')


def one(who, what):
    return f'<div class="sm-one">{card(who, what)}</div>'


def build(shell):
    bank = Bank()
    o1 = "ibuprofen 400 mg PO every 6 hours as needed for pain, for 3 days"
    l1 = "ibuprofen 200 mg tablets · 50 tablets"
    l2 = "amoxicillin oral suspension 125 mg/5 mL · 80 mL bottle"
    bank.num(f"Order: <strong>{o1}</strong>. What is the dose ordered (D)?", 400, "mg",
             "<p><b>D = 400 mg.</b> D is the number and unit right after the drug name.</p><p>The 6 is how often. The 3 is how long. Neither one is a dose.</p>")
    bank.num(f"Label: <strong>{l1}</strong>. What is the dose on hand (H)?", 200, "mg",
             "<p><b>H = 200 mg.</b> The strength is 200 mg in each tablet.</p><p>The 50 is how many tablets are in the bottle. It is not used in the formula.</p>")
    bank.num(f"Label: <strong>{l1}</strong>. What is the quantity (Q)?", 1, "tablet",
             "<p><b>Q = 1 tablet.</b> The strength is 200 mg in 1 tablet. For tablets and capsules, Q is always 1.</p><p>The 50 is the total in the bottle, not Q.</p>")
    bank.num(f"Label: <strong>{l2}</strong>. What is the dose on hand (H)?", 125, "mg",
             "<p><b>H = 125 mg.</b> Read the slash as “in”: 125 mg in 5 mL. H is the amount of drug.</p>")
    bank.num(f"Label: <strong>{l2}</strong>. What is the quantity (Q)?", 5, "mL",
             "<p><b>Q = 5 mL.</b> Read the slash as “in”: 125 mg in 5 mL. Q is what that drug comes in.</p><p>The 80 mL is the size of the bottle. It is not part of the strength.</p>")
    bank.num("Order: <strong>morphine 2.5 mg subcut every 4 hours as needed for pain</strong>. What is the dose ordered (D)?", 2.5, "mg",
             "<p><b>D = 2.5 mg.</b> D is the number and unit right after the drug name.</p><p>The 4 is how often. It is not a dose.</p>")
    bank.num("Label: <strong>ketorolac 30 mg/mL · 1 mL vial</strong>. What is the quantity (Q)?", 1, "mL",
             "<p><b>Q = 1 mL.</b> When there is no number after the slash, it means 1. So 30 mg/mL is 30 mg in 1 mL.</p>")
    assert fmt(10 * 4) == "40" and fmt(40 / 4) == "10"
    bank.num("Label: <strong>furosemide 10 mg/mL · 4 mL vial</strong>. How many mg are in the whole vial?", 40, "mg",
             "<p><b>40 mg.</b> There are 10 mg in each mL, and the vial holds 4 mL: 10 × 4 = 40.</p><p>For the formula, H is still 10 mg and Q is still 1 mL. You could also use H = 40 mg and Q = 4 mL. It is the same strength.</p>")
    assert 1000 / 10000 == 0.1
    bank.num("A label reads <strong>lidocaine with epinephrine 1:100\u00a0000</strong>. How many mg of epinephrine are in each mL?", 0.01, "mg",
             "<p><b>Find:</b> a ratio means grams in mL: 1 g in 100\u00a0000 mL. 1 g is 1000 mg.</p><p><b>Plug:</b> 1000 ÷ 100000 = 0.01</p>"
             "<p><b>Check:</b> 1:1000 is 1 mg/mL. 1:100\u00a0000 has a hundred times more liquid, so it is a hundred times weaker. Write 0.01, never .01.</p><p><b>0.01 mg in each mL.</b></p>")
    bank.mc("An order reads <strong>furosemide 40 mg daily</strong>. Which part of the order is missing?",
            ["The drug", "The dose", "The route", "The frequency"], "c",
            "<strong>C is correct.</strong> The order gives the drug (furosemide), the dose (40 mg) and the frequency (daily). It does not say how to give it. Furosemide can be given by mouth or by injection, so do not guess. Ask the prescriber. <strong>A, B and D are incorrect:</strong> the drug, the dose and the frequency are all in the order.")
    bank.mc("The order is for <strong>hydroxyzine 25 mg PO every 6 hours as needed for itching</strong>. The label in your hand says <strong>hydralazine 25 mg tablets</strong>. What do you do?",
            ["Stop. These are two different drugs. Get the drug that was ordered.",
             "Give it. The dose on the label is the same as the dose on the order.",
             "Hold it. Ask the prescriber to change the order to hydralazine.",
             "Give it, then let the prescriber know the spelling was different."], "a",
            "<strong>A is correct.</strong> Hydroxyzine and hydralazine are different drugs with look-alike names. A matching number does not make it the right drug. Match the name letter by letter before you calculate anything. <strong>B and D are incorrect:</strong> each one gives the patient a drug that was not ordered. <strong>C is incorrect:</strong> the order is not the problem. The wrong drug was picked. Never ask to change an order to fit the drug in your hand.")
    bank.mc("The drug and the strength on a label match the order. The expiry date on the label passed last month. What do you do?",
            ["Give it. One month past the date makes no real difference.",
             "Give it, and write the expiry date in the patient’s chart.",
             "Hold this dose and chart it as held. Give the next one on time.",
             "Do not give it. Return it and get one that is in date."], "d",
            "<strong>D is correct.</strong> Do not give a medication after its expiry date. Follow your agency’s policy for returning it and get a new supply. <strong>A and B are incorrect:</strong> both give an expired medication. <strong>C is incorrect:</strong> the patient still needs this dose. An expired supply is a reason to get a new one, not to miss a dose.")
    bank.mc("Label: <strong>azithromycin oral suspension 200 mg/5 mL · 15 mL bottle</strong>. Which one is Q?",
            ["200 mg", "5 mL", "15 mL", "1 bottle"], "b",
            "<strong>B is correct.</strong> The strength is 200 mg in 5 mL, so H = 200 mg and Q = 5 mL. <strong>A is incorrect:</strong> 200 mg is H. <strong>C and D are incorrect:</strong> 15 mL is the total in the bottle. It is not part of the strength, so it is not used in the formula.")

    outcomes = """<h2>What You Will Be Able To Do</h2>
<p>When you finish this chapter and its practice questions, you will be able to:</p>
<ol class="steps">
<li>Name the parts of a medication order and spot a missing part.</li>
<li>Find the dose ordered (D) on an order.</li>
<li>Find the dose on hand (H) and the quantity (Q) on a label.</li>
<li>Change a percent or a ratio strength to mg/mL.</li>
<li>Match the label to the order before you calculate.</li>
</ol>
<p>This chapter is the <strong>Find</strong> step. There is no formula yet. If you find the wrong numbers, the best calculator in the world gives you the wrong answer.</p>"""

    s31 = f"""<h2>3.1 The Parts of an Order</h2>
<p>An order is the prescriber’s instruction. It has four main parts (Table 3.1).</p>
{one("The order says", "furosemide 40 mg PO daily")}
{table("Table 3.1 The four main parts of an order", ["Part", "In this order", "What it tells you"], [
    ["Drug", "furosemide", "Which medication to give."],
    ["Dose", "40 mg", "How much to give each time. This is D."],
    ["Route", "PO", "How to give it. PO means by mouth."],
    ["Frequency", "daily", "How often to give it."],
], row_head=True)}
<p>An order also names the patient, the date and the prescriber. An as-needed order also gives the reason, such as “for pain”.</p>
{box("clinical-safety", "A part is missing? Stop.", "<p>Check the drug, dose, route and frequency. Is one missing or hard to read? Do not guess. Ask the prescriber.</p>")}
<h3>Short forms you will see</h3>
<p>Orders often use short forms (Table 3.2).</p>
{table("Table 3.2 Common short forms on orders", ["Short form", "Meaning"], [
    ["PO", "by mouth"], ["SL", "under the tongue"], ["subcut", "under the skin (subcutaneous)"], ["IM", "into a muscle"], ["IV", "into a vein"],
    ["BID", "twice a day"], ["TID", "three times a day"], ["QID", "four times a day"], ["q4h", "every 4 hours"],
    ["PRN", "as needed"], ["STAT", "right now"],
], row_head=True)}
{box("scope-in-practice", "Use your agency’s list", "<p>Short forms are not the same everywhere. Use only the ones on your agency’s approved list. This book writes most orders in full words.</p>")}"""

    s32 = f"""<h2>3.2 Finding D</h2>
<div class="sm-wrap">
{fig("fig_ch03_order", "Figure 3.1", "Three numbers in one order. Only one of them is D.",
     "An order, one part on each line: cephalexin, 500 mg, PO, four times a day, for 7 days. 500 mg is highlighted, with the words: this is D. Four times a day is how often. For 7 days is how long.")}
<p>D is the dose ordered. It is the number and the unit that come right after the drug name.</p>
<p>An order has other numbers in it. They are not doses. Figure 3.1 takes one order apart. Table 3.3 has two more.</p>
<p>A quick way to find D: put your finger on the drug name. Move it to the right. The first number with mg, mcg, g, units or mmol is D.</p>
</div>
{table("Table 3.3 Finding D in an order", ["The order says", "D", "Not D"], [
    ["cephalexin 500 mg PO four times a day for 7 days", "500 mg", "Four is how often. 7 is how many days."],
    ["morphine 2.5 mg IV every 4 hours as needed for pain", "2.5 mg", "4 is how often."],
    ["acetaminophen 650 mg PO every 6 hours as needed for pain", "650 mg", "6 is how often."],
])}
{box("math-tip", "D always has a unit", "<p>D is not 500. D is 500 mg. Write the unit every time. You will need it to check that the order and the label match.</p>")}
<p>Some orders give a dose for each kilogram of body weight, such as 15 mg/kg. You will meet those in Chapter 8.</p>"""

    label = ('amoxicillin oral suspension<br>250 mg/5 mL<br>150 mL'
             '<small>DIN 0XXXXXXX · Lot XXXX · EXP YYYY-MM</small>')
    s33 = f"""<h2>3.3 The Parts of a Label</h2>
<p>A label has a lot printed on it. You need to know what each part is for (Table 3.4).</p>
{one("The label says", label)}
{table("Table 3.4 What is on a medication label", ["On the label", "In this label", "What you use it for"], [
    ["Drug name", "amoxicillin", "Match it to the order, letter by letter."],
    ["Strength", "250 mg/5 mL", "This gives you H and Q (see 3.4)."],
    ["Form", "oral suspension", "Match it to the route on the order."],
    ["Total amount", "150 mL", "How much is in the bottle. It is not part of the strength, so it is not used in the formula."],
    ["DIN (Drug Identification Number)", "0XXXXXXX (each X is a digit)", "An eight-digit number that Health Canada gives to each drug product. It confirms the exact product, for example when you call pharmacy. You can look up a product by name or by DIN in Health Canada’s " + DPD + " (Health Canada, n.d.)."],
    ["Lot number", "XXXX", "Identifies the batch, in case of a recall."],
    ["Expiry date", "YYYY-MM (year, then month)", "Do not give the medication after this date. A date with only a year and a month means the last day of that month: 2027-03 is good until the end of March 2027."],
], row_head=True)}
<p>Many labels show two names: a generic name and a brand name. Match the generic name to the order.</p>"""

    s34 = f"""<h2>3.4 Finding H and Q</h2>
<p>The strength tells you two things. <strong>H</strong>, the dose on hand, is how much drug. <strong>Q</strong>, the quantity, is what that drug comes in. Table 3.5 shows H and Q for five labels.</p>
{table("Table 3.5 Finding H and Q in the strength", ["The label says", "H", "Q"], [
    ["metoprolol 50 mg tablets", "50 mg", "1 tablet"],
    ["cephalexin 250 mg capsules", "250 mg", "1 capsule"],
    ["amoxicillin 250 mg/5 mL", "250 mg", "5 mL"],
    ["morphine 10 mg/mL", "10 mg", "1 mL"],
    ["heparin 1000 units/mL", "1000 units", "1 mL"],
], row_head=True)}
<p class="sm-say">One rule: Q is the volume that H is dissolved in. H and Q always come from the same strength.</p>
<p>Read the slash as “in”. 250 mg/5 mL is 250 mg in 5 mL. Some labels print the word “in” for you. An infusion bag may say heparin 25 000 units in 500 mL. That is its strength, so H = 25 000 units and Q = 500 mL.</p>
<p>When there is no number after the slash, it means 1. So 10 mg/mL is 10 mg in 1 mL. For tablets and capsules, Q is always 1: 1 tablet or 1 capsule.</p>
<p>Figure 3.2 points to each part of the amoxicillin label.</p>
<div class="sm-wrap">
{fig("fig_ch03_label", "Figure 3.2", "Where H and Q are on a label. Both come from the strength. The bottle size is not part of it.",
     "Drawing of an amber medicine bottle. Its label reads: amoxicillin, oral suspension, 250 mg/5 mL, 150 mL, then a DIN, a lot number and an expiry date. Numbered lines point to four parts, explained below the bottle. One, drug name: match it to the order. Two, the strength, 250 mg/5 mL, is highlighted: H = 250 mg and Q = 5 mL. Three: 150 mL is the whole bottle. It is not Q. Four, expiry date: do not give it after this date. Read the slash as in.")}
<h3>Four traps</h3>
{checks([
    ("Q comes from the strength, not from the size of the container.", ["A bottle of amoxicillin 250 mg/5 mL holds 150 mL. The strength says 250 mg is in 5 mL. So Q is 5 mL, not 150 mL.", "A bottle of metoprolol 50 mg holds 100 tablets. Q is 1 tablet, not 100."]),
    ("One vial, two ways to say the strength.", ["Some vials show furosemide 10 mg/mL and also 40 mg/4 mL. They are the same strength, because 40 ÷ 4 = 10.", "You can use either pair. Take H and Q from the same pair."]),
    ("One drug, more than one strength.", ["Morphine for injection comes in 2 mg/mL and in 10 mg/mL. Read the strength on the one in your hand, not the one you remember."]),
    ("Some labels use a percent or a ratio.", ["Lidocaine 2% and epinephrine 1:1000 are strengths too, written another way. Change them to mg/mL first. <a href=\"#s3-5\">3.5</a> shows how."]),
])}
</div>"""

    assert 2 * 10 == 20 and 20 * 5 == 100 and fmt(50 / 100 * 50) == "25" and fmt(1000 / 10000) == "0.1"
    ex1 = ex("ex1", 1, "How much is in the syringe?", "The label gives a percent. You want grams.", [
        ("Find", "<p>50% means 50 g in 100 mL.</p><p>The syringe holds 50 mL.</p>"),
        ("Plug", keys(["50", "÷", "100", "×", "50"], "25 g")),
        ("Check", "<p>50 mL is half of 100 mL, so it holds half of 50 g.</p>"),
        ("Answer", give("There are 25 g of dextrose in the syringe.")),
    ], cards=card("The label says", "dextrose 50% in water (D50W)<br>50 mL syringe"))
    ex2 = ex("ex2", 2, "From a percent to mg/mL", "D ÷ H × Q needs mg in mL, not a percent.", [
        ("Find", "<p>2% means 2 g in 100 mL.</p>"),
        ("Plug", keys(["2", "×", "10"], "20 mg/mL")),
        ("Check", "<p>The long way: 2 g is 2000 mg. 2000 ÷ 100 mL = 20 mg in each mL. It is the same.</p>"),
        ("Answer", give("H = 20 mg and Q = 1 mL.")),
    ], cards=card("The label says", "lidocaine 2%<br>5 mL vial"))
    spr = f"""<h2>3.5 Percent and Ratio Strengths</h2>
<p>Most labels give the strength in mg/mL. Some still use a percent or a ratio. These are the hardest strengths to read, so take your time. The plan is always the same: <strong>change it to mg/mL first.</strong></p>
<h3>Percent: grams in 100 mL</h3>
<p>On a liquid, a percent means <strong>grams in 100 mL</strong>. D5W is 5% dextrose in water: 5 g in every 100 mL. Normal saline is 0.9% sodium chloride: 0.9 g in every 100 mL.</p>
{sform("Changing a percent", ["Percent × 10 = mg/mL"])}
{ex1}
{ex2}
<p>Dextrose 50% treats a very low blood glucose. For an adult who is unconscious and has an IV, the Canadian guideline is 10 to 25 g, which is 20 to 50 mL of D50W, over 1 to 3 minutes ({DCG_CITE}).</p>
<h3>Ratio: 1 gram in so many mL</h3>
<div class="sm-wrap">
{fig("fig_ch03_ratio", "Figure 3.3", "The same 1 mg, in 1 mL and in 10 mL.",
     "Two containers of epinephrine, drawn side by side. On the left, a small ampoule: 1 mg/mL, once written 1:1000. It holds 1 mL, which is 1 mg. On the right, a large syringe: 0.1 mg/mL, once written 1:10 000. It holds 10 mL, which is also 1 mg. Below: 1 mL from the ampoule is 1 mg. 1 mL from the syringe is 0.1 mg. Mix them up and the dose is ten times too big, or ten times too small.")}
<p>A ratio such as 1:1000 means <strong>1 g in 1000 mL</strong>. 1 g is 1000 mg, so that is 1 mg in each mL.</p>
{sform("Changing a ratio", ["1000 ÷ Second number = mg/mL"])}
<p>1:1000 is 1000 ÷ 1000 = <strong>1 mg/mL</strong>.</p>
<p>1:10 000 is 1000 ÷ 10000 = <strong>0.1 mg/mL</strong>. That is ten times weaker.</p>
<p>The bigger the second number, the weaker the drug. This book writes large numbers with a space, such as 10 000. On your calculator, type 10000 with no space.</p>
</div>
{box("clinical-safety", "A ratio is not a mixing instruction", f"<p>In the United States, a teenager died after a doctor read 1:1000 on a label and thought that it was already diluted. It was not. The dose was 4 mL, or 4 mg, of epinephrine ({RATIO_CITE}). Since then, labels have been changing to mg/mL. You may still see both.</p><p>Read the mg/mL. If you see only a ratio, change it to mg/mL and ask someone to check it.</p>")}
{box("clinical-safety", "Each strength has its own route", f"<p>1 mg/mL is for an <strong>IM</strong> injection in anaphylaxis, a severe allergic reaction. 0.1 mg/mL is made for <strong>IV</strong> use in an emergency. Never push 1 mg/mL into a vein undiluted. In one Canadian review of mistakes, the most common harm came from epinephrine given IV ({EPI_CITE}).</p>")}
{table("Table 3.6 Percents and ratios as mg/mL", ["The label says", "It means", "In mg/mL"], [
    ["sodium chloride 0.9%", "0.9 g in 100 mL", "9 mg/mL"],
    ["lidocaine 2%", "2 g in 100 mL", "20 mg/mL"],
    ["dextrose 5% (D5W)", "5 g in 100 mL", "50 mg/mL"],
    ["dextrose 50% (D50W)", "50 g in 100 mL", "500 mg/mL"],
    ["epinephrine 1:1000", "1 g in 1000 mL", "1 mg/mL"],
    ["epinephrine 1:10 000", "1 g in 10 000 mL", "0.1 mg/mL"],
], row_head=True)}"""

    s35 = f"""<h2>3.6 Match Before You Calculate</h2>
<p>Before you plug in anything, hold the order beside the label. Ask these five questions.</p>
{checks([
    ("Is it the same drug?", ["Read the name letter by letter. Look-alike names cause errors: hydroxyzine and hydralazine are different drugs.",
                              "Some labels print part of a look-alike name in capital letters, like hydrOXYzine and hydrALAZINE, to make the difference stand out."]),
    ("Is it the right form for the route?", ["An order for PO needs a tablet, capsule or oral liquid. A vial for injection does not match.", "Check for words like extended-release. They change how the drug is given."]),
    ("Is it the strength you think it is?", ["Many drugs come in more than one strength. Read the number and the unit on this label."]),
    ("Do the units match?", [f"mg with mg. mcg with mcg. If the order and the label are in different units, fix that first. See {ch_link(2)}."]),
    ("Is it in date?", ["Check the expiry date. Do not give a medication after it. A year and a month, such as 2027-03, means the end of that month.", "Some products expire sooner once they are opened or mixed. Check that date too."]),
])}
{box("clinical-safety", "Read the label three times", "<ol><li>When you take the medication from the drawer or shelf.</li><li>When you prepare it.</li><li>Before you give it.</li></ol><p>If anything does not match the order, stop and ask.</p>")}"""

    tool = """<h2>3.7 Find the Numbers</h2>
<p>Read the order and the label. Type D, H and Q. There are other numbers in there to tempt you.</p>
<p class="note">This is a practice tool for learning. The orders and labels are examples.</p>
<form class="plug" id="findit" novalidate aria-label="Find the Numbers practice tool">
<p class="fi-count" aria-live="polite"></p>
<div class="fi-cards"></div>
<div class="row"><label for="fD">Dose ordered (D)<small>From the order</small></label>
<input id="fD" type="text" inputmode="decimal" autocomplete="off"><span class="u" id="fDu"></span></div>
<div class="row"><label for="fH">Dose on hand (H)<small>From the label</small></label>
<input id="fH" type="text" inputmode="decimal" autocomplete="off"><span class="u" id="fHu"></span></div>
<div class="row"><label for="fQ">Quantity (Q)<small>From the label</small></label>
<input id="fQ" type="text" inputmode="decimal" autocomplete="off"><span class="u" id="fQu"></span></div>
<div class="qactions"><button class="btn" type="submit">Check</button><button class="btn alt" type="button" id="fNext">Next set →</button></div>
<div class="out" aria-live="polite"></div>
</form>"""

    T_TAB = "The other number on the label is how many are in the bottle. It is not used in the formula."
    T_VOL = "The other number on the label is how much is in the container. It is not used in the formula."
    find = [
        {"order": "cephalexin 500 mg PO four times a day for 7 days", "label": ["cephalexin 250 mg capsules", "100 capsules"],
         "D": 500, "Du": "mg", "H": 250, "Hu": "mg", "Q": 1, "Qu": "capsule",
         "whyD": "D comes right after the drug name. Four is how often and 7 is how many days.", "whyHQ": T_TAB},
        {"order": "amoxicillin 500 mg PO every 8 hours", "label": ["amoxicillin oral suspension", "250 mg/5 mL", "150 mL bottle"],
         "D": 500, "Du": "mg", "H": 250, "Hu": "mg", "Q": 5, "Qu": "mL",
         "whyD": "D comes right after the drug name. 8 is how often.", "whyHQ": "Read the slash as “in”: 250 mg in 5 mL. The 150 mL is the total in the bottle."},
        {"order": "morphine 5 mg IV every 4 hours as needed for pain", "label": ["morphine 10 mg/mL", "1 mL ampoule"],
         "D": 5, "Du": "mg", "H": 10, "Hu": "mg", "Q": 1, "Qu": "mL",
         "whyD": "D comes right after the drug name. 4 is how often.", "whyHQ": "No number after the slash means 1: 10 mg in 1 mL."},
        {"order": "furosemide 40 mg IV now", "label": ["furosemide 10 mg/mL", "4 mL vial"],
         "D": 40, "Du": "mg", "H": 10, "Hu": "mg", "Q": 1, "Qu": "mL",
         "whyD": "D comes right after the drug name.", "whyHQ": "The strength is 10 mg in 1 mL. The 4 mL is the total in the vial. H and Q must come from the same pair."},
        {"order": "acetaminophen 240 mg PO every 6 hours as needed for fever", "label": ["acetaminophen oral liquid", "160 mg/5 mL", "100 mL bottle"],
         "D": 240, "Du": "mg", "H": 160, "Hu": "mg", "Q": 5, "Qu": "mL",
         "whyD": "D comes right after the drug name. 6 is how often.", "whyHQ": "Read the slash as “in”: 160 mg in 5 mL. The 100 mL is the size of the bottle, not part of the strength."},
        {"order": "hydromorphone 1 mg subcut every 3 hours as needed for pain", "label": ["hydromorphone 2 mg/mL", "1 mL ampoule"],
         "D": 1, "Du": "mg", "H": 2, "Hu": "mg", "Q": 1, "Qu": "mL",
         "whyD": "D comes right after the drug name. 3 is how often.", "whyHQ": "No number after the slash means 1: 2 mg in 1 mL."},
        {"order": "levothyroxine 0.1 mg PO daily", "label": ["levothyroxine 50 mcg tablets", "90 tablets"],
         "D": 0.1, "Du": "mg", "H": 50, "Hu": "mcg", "Q": 1, "Qu": "tablet",
         "whyD": "D comes right after the drug name.", "whyHQ": T_TAB,
         "note": "Look at the units. D is in mg and H is in mcg. The numbers are right, but they do not match yet. You must fix the units before you plug in. See Chapter 2."},
        {"order": "ondansetron 4 mg IV every 8 hours as needed for nausea", "label": ["ondansetron 2 mg/mL", "2 mL vial"],
         "D": 4, "Du": "mg", "H": 2, "Hu": "mg", "Q": 1, "Qu": "mL",
         "whyD": "D comes right after the drug name. 8 is how often.", "whyHQ": "The strength is 2 mg in 1 mL. The 2 mL is the total in the vial. H and Q must come from the same pair."},
    ]
    assert T_VOL  # kept for future liquid items

    summary = f"""<h2>Survival Card</h2>
<p>The whole chapter on one screen. Take a screenshot.</p>
<div class="sm-card2">
<h3>The order</h3>
<ul><li>Four parts: drug, dose, route, frequency.</li><li><strong>D</strong> is the number and unit right after the drug name.</li><li>Other numbers, such as how often and how long, are not doses.</li></ul>
<h3>The label</h3>
<ul><li>The strength gives you <strong>H</strong> and <strong>Q</strong>.</li><li>Read the slash as “in”: 250 mg/5 mL is 250 mg in 5 mL.</li><li>No number after the slash means 1.</li><li>Tablets and capsules: Q is 1.</li><li>H and Q come from the same strength. The bottle size is not part of it.</li><li>Percent × 10 = mg/mL. 1000 ÷ the second number of a ratio = mg/mL.</li><li>Read the label three times: when you take it out, when you prepare it, and before you give it.</li></ul>
<h3>Match before you calculate</h3>
<ol><li>Is it the same drug? Letter by letter.</li><li>Is it the right form for the route?</li><li>Is it the strength you think it is?</li><li>Do the units match?</li><li>Is it in date?</li></ol>
<h3>Red flags</h3>
<ul><li>A part of the order is missing, or the label does not match it.</li></ul>
<p class="sm-say">A red flag means: Stop. Recheck. Ask.</p>
</div>
{next_row(N)}"""

    practice = """<p>No calculator needed for most of these. Type the number, then select <strong>Check answer</strong>. Every question shows the answer and the reason.</p>
<p>Questions 10 to 13 are about reading orders and labels safely.</p>"""


    terms = [
        {"t": "prescriber", "d": "The health care provider who writes the order, such as a physician or nurse practitioner. If an order is unclear, ask the prescriber."},
        {"t": "order", "d": "The prescriber’s instruction for a medication. Its main parts are the drug, the dose, the route (how it is given) and the frequency (how often)."},
        {"t": "route", "d": "How a medication is given, such as by mouth (PO) or into a vein (IV)."},
        {"t": "frequency", "d": "How often a medication is given, such as daily or every 6 hours."},
        {"t": "as needed (PRN)", "d": "Given only when the patient needs it, such as for pain. The order gives the reason and how often. Check the MAR before each dose."},
        {"t": "dose ordered (D)", "d": "The amount of drug the prescriber wants the patient to get in one dose. On a simple order, it is the number and unit right after the drug name. If its unit does not match the label, change D to the label’s unit."},
        {"t": "strength", "d": "How much drug is in each tablet, capsule or set volume of liquid. It is printed on the label, for example 250 mg/5 mL. It gives you H and Q."},
        {"t": "dose on hand (H)", "d": "The amount of drug named in the strength, such as the 250 mg in 250 mg/5 mL. In heparin 25 000 units in 500 mL, H is 25 000 units."},
        {"t": "quantity (Q)", "d": "The amount that H comes in, such as the 5 mL in 250 mg/5 mL, or 1 tablet. H and Q always come from the same strength."},
        {"t": "generic name", "d": "The official name of a drug, used on orders. A brand name is the name a company gives its own product."},
        {"t": "form", "d": "What the medication is made as, such as a tablet, a capsule, an oral liquid or a solution for injection."},
        {"t": "Drug Identification Number (DIN)", "d": "An eight-digit number that Health Canada gives to each drug product sold in Canada."},
        {"t": "expiry date", "d": "The date after which a medication must not be given. A date with only a year and a month means the last day of that month."},
        {"t": "percent strength", "d": "A strength written as a percent: grams of drug in 100 mL. 5% is 5 g in 100 mL."},
        {"t": "ratio strength", "d": "An older way to write a strength, such as 1:1000. It means 1 g in 1000 mL, which is 1 mg/mL."},
        {"t": "D5W", "d": "An IV fluid of 5% dextrose (sugar) in water: 5 g in every 100 mL."},
    ]
    pages = [
        ("s3-1", "3.1 The Parts of an Order", "text", s31),
        ("s3-2", "3.2 Finding D", "text", s32),
        ("s3-3", "3.3 The Parts of a Label", "text", s33),
        ("s3-4", "3.4 Finding H and Q", "text", s34),
        ("s3-5", "3.5 Percent and Ratio Strengths", "text", spr),
        ("s3-6", "3.6 Match Before You Calculate", "text", s35),
        ("find-it", "3.7 Find the Numbers", "text", tool),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    doc = shell.chapter(N, "Chapter 3 of Survival Math: A Canadian Open Text. How to read a medication order and a medication label, and where to find the dose ordered, the dose on hand and the quantity.",
                        ["Every calculation starts with two things: an order and a label. This chapter shows you how to read both.",
                         "You will learn where to find D, H and Q. The formula in Chapter 4 needs these three numbers."],
                        pages, bank, terms, outcomes=outcomes, tool={"id": "find-it", "label": "Find the Numbers"}, search_hint="e.g. strength, DIN",
                        extra_data={"find": find})
    return FILES[N], doc, bank
