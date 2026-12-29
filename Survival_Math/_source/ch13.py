"""Chapter 13: Heparin and Other Infusions."""
from lib import *

N = 13
F_H = sform("The one formula, for an infusion", ["Dose per hour ÷ Drug in the bag × mL in the bag = mL/h"], "D ÷ H × Q = mL/h")
F_M = sform("When the dose is for each minute", ["Dose per minute ÷ Drug in the bag × mL in the bag × 60 = mL/h"], "D ÷ H × Q × 60 = mL/h")
F_BACK = sform("Check it backwards", ["mL/h ÷ mL in the bag × Drug in the bag = Dose per hour"], "It should match the order, or be very close if you rounded. For a dose each minute, ÷ 60 at the end.")
HEP = "heparin 25 000 units in 500 mL"
HEP250 = "heparin 25 000 units in 250 mL"


def two(a, b, la="The order says", lb="The bag says"):
    return f'<div class="sm-pair">{card(la, a)}{card(lb, b)}</div>'


def solve(d, du, per, b, bu, ml):
    """The converted dose, the raw rate and the rounded rate."""
    conv, d2 = None, d
    if du != bu:
        op, fac = CONV[(du, bu)]
        d2 = round(d * fac if op == "×" else d / fac, 9)
        conv = (op, fac)
    raw = d2 / b * ml * (60 if per == "min" else 1)
    ans, rl = pump_round(raw)
    return {"conv": conv, "d2": d2, "raw": raw, "ans": ans, "rl": rl}


def back_keys(ans, ml, b, bu):
    return keys([fmt(ans), "÷", fmt(ml), "×", fmt(b)], f"{shown4(ans / ml * b)} {bu} each hour")


def inf_ex(num, title, why, order, bag, d, du, per, b, bu, ml, expect, check, extra_cards=""):
    r = solve(d, du, per, b, bu, ml)
    assert abs(r["ans"] - expect) < 1e-9, (title, r)
    pw = "hour" if per == "h" else "minute"
    find = f"<p>D = {fmt(d)} {du} each {pw}</p><p>H = {big(b)} {bu}</p><p>Q = {fmt(ml)} mL</p>"
    steps = []
    if r["conv"]:
        find += stop(f"Stop. D is in {du}. H is in {bu}. They must match.")
    steps.append(("Find", find))
    if r["conv"]:
        op, fac = r["conv"]
        steps.append(("Fix", f"<p>Change D to the bag’s unit. To go from {du} to {bu}, {'multiply' if op == '×' else 'divide'} by {fac}.</p>"
                      + keys([fmt(d), op, str(fac)], f"{fmt(r['d2'])} {bu}") + f"<p>Now D = {fmt(r['d2'])} {bu} each {pw}.</p>"))
    steps.append(("Plug", keys([fmt(r["d2"]), "÷", fmt(b), "×", fmt(ml)] + (["×", "60"] if per == "min" else []), shown4(r["raw"]))))
    if r["rl"]:
        steps.append(("Round", f"<p>{r['rl'].replace('4 or less, so do not change the last digit you keep', '4 or less: keep ' + fmt(r['ans']))}</p><p>{shown4(r['raw'])} rounds to {fmt(r['ans'])} mL/h.</p>"))
    steps += [("Check", check), ("Answer", give(f"Set the pump to {fmt(r['ans'])} mL/h."))]
    return ex(f"ex{num}", num, title, why, steps, cards=two(order, bag) + extra_cards)


# a real protocol from a Canadian hospital, simplified: aPTT row, extra dose, minutes stopped, change in units/h, next test
PROTOCOL = [("Less than 60", 5000, 0, 150, "6 hours"), ("60 to 69", 0, 0, 100, "6 hours"), ("70 to 130 (target)", 0, 0, 0, "Next day"),
            ("131 to 144", 0, 0, -50, "6 hours"), ("145 to 160", 0, 30, -100, "6 hours"), ("More than 160", 0, 60, -150, "6 hours")]


def protocol_table(caption):
    return table(caption, ["aPTT (seconds)", "Extra dose IV", "Stop the infusion", "Then change the dose", "Next aPTT"],
                 [[a, f"{b} units" if b else "None", f"{s} minutes" if s else "Do not stop", f"{'Increase' if c > 0 else 'Decrease'} by {abs(c)} units/h" if c else "No change", t] for a, b, s, c, t in PROTOCOL], row_head=True)


def build(shell):
    bank = Bank()

    def iq(order, bag, d, du, per, b, bu, ml, expect, check):
        r = solve(d, du, per, b, bu, ml)
        assert abs(r["ans"] - expect) < 1e-9, (order, r)
        pw = "hour" if per == "h" else "minute"
        rat = f"<p><b>Find:</b> D = {fmt(d)} {du} each {pw}, H = {big(b)} {bu}, Q = {fmt(ml)} mL.</p>"
        if r["conv"]:
            op, fac = r["conv"]
            rat += f"<p><b>Fix:</b> the units do not match. {fmt(d)} {du} {op} {fac} = {fmt(r['d2'])} {bu}.</p>"
        rat += f"<p><b>Plug:</b> {fmt(r['d2'])} ÷ {fmt(b)} × {fmt(ml)}{' × 60' if per == 'min' else ''} = {shown4(r['raw'])}</p>"
        if r["rl"]:
            rat += f"<p><b>Round:</b> {r['rl']}</p>"
        rat += f"<p><b>Check:</b> {check}</p><p><b>Set the pump to {fmt(r['ans'])} mL/h.</b></p>"
        bank.num(f"Order: <strong>{order}</strong>. Bag: <strong>{bag}</strong>. What rate will you set on the pump, in mL/h?", r["ans"], "mL/h", rat, raw=r["raw"])

    BK = "Check it backwards: mL/h ÷ mL in the bag × drug in the bag gives the dose per hour."
    iq("heparin 1000 units/h IV", HEP, 1000, "units", "h", 25000, "units", 500, 20, BK + " 20 ÷ 500 × 25000 = 1000 units.")
    iq("heparin 1150 units/h IV", HEP, 1150, "units", "h", 25000, "units", 500, 23, BK + " 23 ÷ 500 × 25000 = 1150 units.")
    iq("heparin 1200 units/h IV", HEP250, 1200, "units", "h", 25000, "units", 250, 12,
       "This bag is stronger: the same units in half the volume. So the rate is half of what it would be with a 500 mL bag. " + BK + " 12 ÷ 250 × 25000 = 1200 units.")
    raw = 80 * 18 / 25000 * 500
    ans, _ = pump_round(raw)
    assert fmt(80 * 18) == "1440" and shown4(raw) == "28.8" and fmt(ans) == "29" and fmt(29 / 500 * 25000) == "1450"
    bank.num(f"A patient weighs <strong>80 kg</strong>. Order: <strong>heparin 18 units/kg/h IV</strong>. Bag: <strong>{HEP}</strong>. What rate will you set on the pump, in mL/h?", ans, "mL/h",
             f"<p><b>Work out D:</b> 80 × 18 = 1440 units each hour. This is D.</p><p><b>Find:</b> D = 1440 units each hour, H = 25 000 units, Q = 500 mL.</p><p><b>Plug:</b> 1440 ÷ 25000 × 500 = {shown4(raw)}</p><p><b>Round:</b> a pump rate is a whole number. The next digit is 8. That is 5 or more, so round up.</p><p><b>Check:</b> Backwards: 29 ÷ 500 × 25000 = 1450 units each hour. That is close to 1440. Rounding the rate moves it a little.</p><p><b>Set the pump to 29 mL/h.</b></p>")
    assert fmt(90 * 80) == "7200"
    bank.num("A patient weighs <strong>90 kg</strong>. Order: <strong>heparin 80 units/kg IV now</strong>. What is the dose in units?", 7200, "units",
             f"<p><b>Find:</b> weight = 90 kg, dose per kg = 80 units.</p><p><b>Plug:</b> 90 × 80 = 7200</p><p><b>Check:</b> This is the weight formula from {ch_link(8)}. The weight is in kg.</p><p><b>The dose is 7200 units.</b></p>")
    assert fmt(1100 + 150) == "1250" and fmt(1250 / 25000 * 500) == "25" and fmt(1100 / 25000 * 500) == "22"
    bank.num(f"A heparin infusion is running at <strong>1100 units/h</strong>. After a blood test, the protocol says to <strong>increase it by 150 units/h</strong>. Bag: <strong>{HEP}</strong>. What is the new pump rate in mL/h?", 25, "mL/h",
             "<p><b>Work out D:</b> 1100 + 150 = 1250 units each hour. This is D.</p><p><b>Find:</b> D = 1250 units each hour, H = 25 000 units, Q = 500 mL.</p><p><b>Plug:</b> 1250 ÷ 25000 × 500 = 25</p><p><b>Check:</b> The dose went up, so the rate must go up. At 1100 units each hour it was 22 mL/h (1100 ÷ 25000 × 500). It is now 25 mL/h. Backwards: 25 ÷ 500 × 25000 = 1250 units each hour. That matches.</p><p><b>Set the pump to 25 mL/h.</b></p>")
    iq("magnesium sulfate 1.25 g/h IV", "magnesium sulfate 20 g in 500 mL", 1.25, "g", "h", 20, "g", 500, 31, "The units match: g and g. Check it backwards: 31 ÷ 500 × 20 = 1.24 g each hour. That is very close to the 1.25 g ordered, because the rate was rounded.")
    iq("octreotide 50 mcg/h IV", "octreotide 500 mcg in 250 mL", 50, "mcg", "h", 500, "mcg", 250, 25, "The units match: mcg and mcg. Check it backwards: 25 ÷ 250 × 500 = 50 mcg each hour. That matches the order.")
    iq("amiodarone 0.5 mg/min IV", "amiodarone 450 mg in 250 mL", 0.5, "mg", "min", 450, "mg", 250, 17, "The dose is for each minute, so the formula ends with × 60. Check it backwards: 17 ÷ 250 × 450 ÷ 60 = 0.51 mg each minute. That is very close to the 0.5 mg ordered.")
    iq("nitroglycerin 20 mcg/min IV", "nitroglycerin 50 mg in 250 mL", 20, "mcg", "min", 50, "mg", 250, 6,
       "D was changed to mg to match the bag. The dose is for each minute, so the formula ends with × 60. Check it backwards: 6 ÷ 250 × 50 ÷ 60 = 0.02 mg each minute. That is 20 mcg, as ordered.")
    assert fmt(40 / 500 * 25000) == "2000"
    bank.mc(f"Order: <strong>heparin 1000 units/h IV</strong>. Bag: <strong>{HEP}</strong>. A pump is found running at <strong>40 mL/h</strong>. What dose is the patient getting?",
            ["500 units each hour, half of the ordered dose.",
             "1000 units each hour, exactly as ordered.",
             "2000 units each hour, double the ordered dose.",
             "4000 units each hour, four times the ordered dose."], "c",
            "<strong>C is correct.</strong> Check it backwards: 40 ÷ 500 × 25000 = 2000 units each hour. The order is 1000 units each hour, which is 20 mL/h. The pump is running at double the dose. Follow your agency’s policy: correct the rate, assess the patient, tell the prescriber and report the error. <strong>A, B and D are incorrect:</strong> 500 units each hour would run at 10 mL/h. 1000 units would run at 20 mL/h. 4000 units would run at 80 mL/h. The pump is at 40 mL/h.")
    raw = 2 / 1000 * 500
    assert fmt(raw) == "1" and fmt(raw * 60) == "60" and fmt(2 / 500 * 1000) == "4" and shown4(raw / 60) == "0.0166…"
    bank.mc("Order: <strong>procainamide 2 mg/min IV</strong>. Bag: <strong>procainamide 1000 mg in 500 mL</strong>. A classmate sets the pump to 1 mL/h. What went wrong?",
            ["They used the mL in the bag as H and the mg as Q.",
             "They changed D from mg into mcg first.",
             "They divided by 60 instead of multiplying by 60.",
             "They did not multiply by 60 for a dose each minute."], "d",
            "<strong>D is correct.</strong> 2 ÷ 1000 × 500 = 1. That is the mL for one minute. The pump needs mL for one hour: 2 ÷ 1000 × 500 × 60 = 60 mL/h. At 1 mL/h the patient would get far too little. <strong>A is incorrect:</strong> swapping them gives 2 ÷ 500 × 1000 = 4, not 1. <strong>B is incorrect:</strong> both are in mg. <strong>C is incorrect:</strong> that gives 2 ÷ 1000 × 500 ÷ 60 = 0.0166…, not 1.")
    assert fmt(150 / 100 * 10) == "15"
    bank.num("Order: <strong>potassium chloride 10 mmol IV over 1 hour</strong>. Bag: <strong>potassium chloride 10 mmol in 100 mL</strong>. The pump is found running at <strong>150 mL/h</strong>. How many mmol is the patient getting each hour?", 15, "mmol",
             "<p><b>Find:</b> rate = 150 mL/h, mL in the bag = 100 mL, drug in the bag = 10 mmol.</p><p><b>Plug:</b> check it backwards: 150 ÷ 100 × 10 = 15</p><p><b>Check:</b> the order is 10 mmol over 1 hour, which is 100 mL/h. 15 mmol each hour is more than the order. It is also over the common limit on a general unit: 10 mmol each hour. That is a red flag: Stop. Recheck. Ask. Follow your agency’s policy: correct the rate, assess the patient, tell the prescriber and report the error.</p><p><b>15 mmol each hour.</b></p>")

    s1 = f"""<h2>13.1 Infusions Ordered by Dose</h2>
<p>Some IV medications are ordered as an amount of drug for each hour, not as a volume. This is an infusion ordered by dose. Heparin is the one you will see most: for example, heparin 1200 units/h. The pump still wants mL/h.</p>
<p>There is no new formula. The one formula from {ch_link(4)} turns the dose into mL/h. The rule for H and Q does not change either. <strong>Q is the volume that H comes in, and both come from the same strength.</strong> On a bottle, the strength may be 250 mg/5 mL: H is 250 mg and Q is 5 mL. On a bag, the strength may be 25 000 units in 500 mL: H is 25 000 units and Q is 500 mL (Table 13.1).</p>
{F_H}
{table("Table 13.1 D, H and Q for an infusion", ["Letter", "For an infusion", "Where you find it"], [
    ["D", "The dose per hour.", "The order. It ends in /h."],
    ["H", "The amount of drug in the strength, such as 25 000 units.", "The strength on the bag label."],
    ["Q", "The mL that H comes in, such as 500 mL.", "The same strength."],
], row_head=True)}
<p>Some bags also print the strength for each mL, such as 50 units/mL. It is the same strength said another way: 25000 ÷ 500 = 50. You can use H = 50 units and Q = 1 mL. Take H and Q from the same pair.</p>
<p>D and H must be in the same unit. Units with units. mg with mg. If they are not, change D to the bag’s unit. The order itself does not change.</p>
{box("clinical-safety", "Heparin is a high-alert medication", "<p>Heparin is an anticoagulant: it slows blood clotting. Too little and a clot can grow. Too much and the patient can bleed. A heparin infusion always runs on a pump, and most agencies require an independent double check before it starts or changes.</p>")}
{box("scope-in-practice", "Who may change the rate?", "<p>Your regulator’s standards, your role, your agency and your unit decide who can start, change and monitor each infusion. Know what you are authorized to do. Even if you do not set the pump, you can use this math to check it.</p>")}
{box("math-tip", "Type big numbers with no space", "<p>This book writes large numbers with a space, such as 25 000 units. On your calculator, type 25000 with no space.</p>")}"""

    assert fmt(24 / 500 * 25000) == "1200"
    ex1 = inf_ex(1, "A heparin infusion", "D is the dose per hour. H and Q come from the bag.", "heparin 1200 units/h IV", HEP,
                 1200, "units", "h", 25000, "units", 500, 24,
                 "<p>Units with units.</p><p>Check it backwards:</p>" + back_keys(24, 500, 25000, "units") + "<p>That matches the order.</p>")
    s2 = f"""<h2>13.2 Find, Plug, Check</h2>
<ol class="steps">
<li><strong>Find.</strong> Find D on the order. Find H and Q on the bag label.</li>
<li><strong>Plug.</strong> Type D ÷ H × Q = on your calculator. Round to a whole number.</li>
<li><strong>Check.</strong> Check it backwards, from the pump rate to the dose. The box after Example 1 shows how. Then ask the survival questions in <a href="#s13-7">13.7</a>.</li>
</ol>
<p class="sm-next">Figure 13.1 shows Example 1 on the bag and the pump.</p>
{beside(ex1, fig("fig_ch13_heparin", "Figure 13.1", "Example 1: D is the dose per hour. H and Q both come from the strength on the bag.",
     "An IV bag labelled heparin 25 000 units in 500 mL hangs above a pump that shows 24 mL/h. The order is heparin 1200 units/h, so D = 1200 units each hour. The strength on the bag is 25 000 units in 500 mL, so H = 25 000 units and Q = 500 mL. D ÷ H × Q = mL/h: 1200 ÷ 25000 × 500 = 24 mL/h. Check it backwards: 24 ÷ 500 × 25000 = 1200."))}
{F_BACK}
<p>Do this every time. It takes ten seconds. Read the rate on the pump. Read H and Q on the bag in your hand, not in your notes. Then the check catches a wrong key, a wrong bag and a pump set wrong.</p>"""

    assert fmt(13 / 250 * 25000) == "1300" and fmt(10 / 100 * 80) == "8"
    ex2 = inf_ex(2, "A stronger bag", "The same units in half the volume.", "heparin 1300 units/h IV", HEP250,
                 1300, "units", "h", 25000, "units", 250, 13,
                 "<p>Check it backwards:</p>" + back_keys(13, 250, 25000, "units") + "<p>That matches the order.</p><p>If you had used 500 for Q, the rate would be double. Read the bag.</p>")
    ex3 = inf_ex(3, "Another drug, the same formula", "The order and the bag are both in mg.", "pantoprazole 8 mg/h IV", "pantoprazole 80 mg in 100 mL",
                 8, "mg", "h", 80, "mg", 100, 10,
                 "<p>The units match: mg and mg.</p><p>Check it backwards:</p>" + back_keys(10, 100, 80, "mg") + "<p>That matches the order.</p>")
    s3 = f"""<h2>13.3 Worked Examples</h2>
<p>Press the keys as you read.</p>
{ex2}{ex3}
{box("canadian-context", "Potassium in mmol", "<p>Canadian labels and lab reports give potassium in mmol. American references often use mEq. For potassium, 1 mmol is 1 mEq, so the number is the same. That is not true for every electrolyte. For calcium and magnesium, 1 mmol is 2 mEq. If the order and the label use different units, ask pharmacy.</p>")}
{box("clinical-safety", "IV potassium chloride", f"<p>IV potassium chloride is a high-alert medication. Use only premixed bags. Concentrated potassium chloride vials are kept out of patient care areas ({KCL_CITE}). Never give it by IV push or IM. It always runs on a pump.</p>"
     "<p>Stronger bags, such as 20 mmol in 100 mL, are usually for a central line only. That is an IV line that ends in a large vein near the heart. Check the strength of the bag as well as the rate.</p>"
     f"<p>Check it backwards to find the mmol each hour, and compare that with your agency’s limit. On a general unit (not critical care), the limit is often 10 mmol each hour. A Canadian product label says the same: in general, no more than 10 mmol each hour or 120 mmol a day, and no more than 20 mmol each hour without heart monitoring ({BAX_CITE}).</p>"
     "<p>Order: potassium chloride 10 mmol IV over 1 hour. Bag: potassium chloride 10 mmol in 100 mL. Rate: 100 ÷ 1 = 100 mL/h. Backwards: 100 ÷ 100 × 10 = 10 mmol each hour. That is within the limit.</p>"
     "<p>A pump set to 200 mL/h would give 20 mmol each hour (200 ÷ 100 × 10 = 20). That is a red flag: Stop. Recheck. Ask.</p>")}"""

    assert fmt(70 * 80) == "5600" and fmt(70 * 18) == "1260" and fmt(1260 / 25000 * 500) == "25.2"
    assert (135 * 80, 135 * 18) == (10800, 2430) and 2150 / 25000 * 500 == 43
    ex4 = ex("ex4", 4, "An infusion by weight", "Two formulas, one after the other.", [
        ("Work out D", f"<p>Weight = 70 kg</p><p>Dose per kg = 18 units, each hour</p>" + keys(["70", "×", "18"], "1260") + f"<p>The dose is 1260 units each hour. This is D. The weight formula is in {ch_link(8)}.</p>"),
        ("Find", "<p>D = 1260 units each hour</p><p>H = 25 000 units</p><p>Q = 500 mL</p>"),
        ("Plug", keys(["1260", "÷", "25000", "×", "500"], "25.2")),
        ("Round", "<p>" + pump_round(25.2)[1].replace("4 or less, so do not change the last digit you keep", "4 or less: keep 25") + "</p><p>25.2 rounds to 25 mL/h.</p>"),
        ("Check", "<p>Check it backwards:</p>" + keys(["25", "÷", "500", "×", "25000"], "1250 units each hour") + "<p>That is close to the 1260 units ordered. Rounding the rate moves it a little. To be sure the gap is only rounding, check the unrounded rate: 25.2 ÷ 500 × 25000 = 1260. That matches exactly.</p>"),
        ("Answer", give("Set the pump to 25 mL/h.")),
    ], cards=two("heparin 18 units/kg/h IV", HEP) + "<p>The patient weighs 70 kg.</p>")
    assert fmt(1200 + 150) == "1350" and fmt(1350 / 25000 * 500) == "27"
    ex5 = ex("ex5", 5, "Changing the rate", "A blood test result means the dose has to change.", [
        ("Work out D", "<p>Old dose = 1200 units each hour</p><p>Change = increase by 150 units each hour</p>" + keys(["1200", "+", "150"], "1350") + "<p>The new dose is 1350 units each hour. This is D.</p>"),
        ("Find", "<p>D = 1350 units each hour</p><p>H = 25 000 units</p><p>Q = 500 mL</p>"),
        ("Plug", keys(["1350", "÷", "25000", "×", "500"], "27")),
        ("Check", "<p>The dose went up, so the rate must go up. At 1200 units each hour it was 24 mL/h (1200 ÷ 25000 × 500). It is now 27 mL/h.</p><p>Check it backwards: 27 ÷ 500 × 25000 = 1350 units each hour. That matches the new dose.</p>"),
        ("Answer", give("Set the pump to 27 mL/h.")),
    ], cards=two("heparin protocol: increase the infusion by 150 units/h", HEP) + "<p>The infusion is running at 1200 units/h.</p>")
    s4 = f"""<h2>13.4 Heparin by Weight</h2>
<p>Heparin is often ordered by weight: a first dose in units/kg, then an infusion in units/kg/h. Use the weight formula first. Its answer is D.</p>
{box("clinical-safety", "Heparin comes in many strengths", f"<p>Heparin comes in 100 units/mL (used in some agencies to lock lines) and in 1000 and 10 000 units/mL. Never use a lock or flush vial for a dose. Never flush or lock a line with 1000 or 10 000 units/mL unless the order asks for that strength. One Canadian review found 13 reports about flushing lines. Some were mix-ups between strong and weak vials. Two of the 13 patients died ({HEP_CITE}).</p><p>A first dose of 80 units/kg for 60 kg is 4800 units. With 1000 units/mL, it is 4.8 mL (4800 ÷ 1000 × 1). With 10 000 units/mL, it is only 0.48 mL (4800 ÷ 10000 × 1). Find H on the vial in your hand. Have every heparin dose, and every pump setting, independently double checked.</p>")}
{ex4}
<h3>A bolus, and a maximum</h3>
<p>The first dose has other names: a <strong>bolus</strong>, or a <strong>loading dose</strong>. It is given once, so that the drug starts to work sooner. The infusion then keeps it working. They are two orders, with two calculations and two double checks.</p>
<p>Many protocols also set a <strong>maximum</strong>, so a heavy patient does not get too much. One Canadian order set says 80 units/kg to a maximum of 9600 units, then 18 units/kg/h to a maximum starting rate of 2150 units/h ({CAP_CITE}). For a patient who weighs 135 kg:</p>
{table("Table 13.2 By weight, then compared with the maximum", ["Order", "By weight", "Maximum", "Give"], [
    ["Bolus, 80 units/kg", "135 × 80 = 10 800 units", "9600 units", "<strong>9600 units</strong>"],
    ["Infusion, 18 units/kg/h", "135 × 18 = 2430 units/h", "2150 units/h", "<strong>2150 units/h</strong>"]], row_head=True)}
<p>Now D is 2150. With 25 000 units in 500 mL: 2150 ÷ 25000 × 500 = 43 mL/h. If your answer by weight is <strong>under</strong> the maximum, use your answer.</p>
<p>You can do this because the maximum is written <strong>in the order</strong>. If it is only in a drug guide, do not change the dose yourself. Stop and ask ({ch_link(9)}).</p>
<p><strong>Do not round up past a maximum.</strong> With 25 000 units in 250 mL, the answer is 21.5 mL/h. Rounded up, 22 mL/h is 2200 units/h, which is over 2150. Set 21 mL/h, or 21.5 mL/h if your pump and your policy use tenths.</p>
{box("clinical-safety", "Before the bolus, look back", f"<p>Has the patient had another blood thinner in the last 24 hours? Look at today’s MAR, at yesterday’s, and at the emergency department record. The same order set says no bolus if a full dose of enoxaparin was given in the last 12 hours, and no infusion if it was given in the last 6 hours. Two blood thinners together can cause serious bleeding. Ask before you give it.</p>")}
<h3>When the dose changes</h3>
<p>Heparin infusions are adjusted after blood tests. The order or protocol tells you how much to change the dose. Work out the new dose first. Then use the formula again.</p>
{ex5}"""

    assert 1100 - 100 == 1000 and 1100 / 25000 * 500 == 22 and 1000 / 25000 * 500 == 20 and 3 / 500 * 25000 == 150 and 3 / 250 * 25000 == 300
    ex6 = ex("ex6", 6, "From the blood test to the pump", "The new aPTT is 152 seconds.", [
        ("Find the row", "<p>152 is in the row 145 to 160.</p><p>Read across: no extra dose, stop for 30 minutes, then 100 units/h less.</p>"),
        ("Work out D", keys(["1100", "−", "100"], "1000") + "<p>The new dose is 1000 units each hour. This is D.</p>"),
        ("Plug", keys(["1000", "÷", "25000", "×", "500"], "20")),
        ("Check", "<p>The dose went down, so the rate must go down. At 1100 units each hour it was 22 mL/h.</p><p>Check it backwards: 20 ÷ 500 × 25000 = 1000 units each hour. That matches the new dose.</p><p>Read the row a second time. Get an independent double check.</p>"),
        ("Answer", give("Stop the infusion for 30 minutes. Start it again at 20 mL/h.") + "<p>Book the next aPTT for 6 hours after you start it again, unless your protocol says something else.</p>"),
    ], cards=two("heparin infusion by the protocol in Table 13.3", HEP) + "<p>The infusion is running at 1100 units/h.</p>")
    s4 += f"""
<h3>Reading a heparin protocol</h3>
<p>Many hospitals print the changes in a table, called a protocol or a nomogram. You read it like a correction scale ({ch_link(12)}). Find the row for the blood test result. Then read all the way across.</p>
<p>The blood test is often the <strong>aPTT</strong>. It shows how many seconds the blood takes to clot. Heparin makes it longer. Some hospitals use a different test, called anti-Xa. Table 13.3 is an example.</p>
{protocol_table("Table 13.3 An example heparin protocol")}
<p class="note">Simplified from a protocol used at a Canadian hospital ({VGH_CITE}). It is here for practising. Each hospital has its own numbers, because each lab’s test is different. Use only the protocol in your patient’s orders.</p>
<ol class="steps">
<li><strong>Extra dose?</strong> Give it from a vial, with its own double check.</li>
<li><strong>Stop?</strong> Write down the time you stop, and the time to start again.</li>
<li><strong>Change?</strong> Work out the new dose. Then D ÷ H × Q.</li>
<li><strong>Next blood test?</strong> Book it now.</li>
</ol>
<p>The table does not cover everything. Is the patient bleeding? Do not wait for the next blood test. Get help right away. Many protocols say to stop the infusion for serious bleeding, and then call the prescriber. Know what yours says before you start. Call too if the results stay far from the target. The protocol behind Table 13.3 says to call after three in a row below 60 or above 160.</p>
{ex6}
{box("clinical-safety", "A change in mL/h fits only one bag", "<p>Some protocols also print the change in mL/h, such as “increase by 3 mL/h”. That number was worked out for one strength of bag.</p><p>With 25 000 units in 500 mL, 3 mL/h is 150 units each hour (3 ÷ 500 × 25000). With 25 000 units in 250 mL, it is 300 units each hour. That is double. Use the change in units/h, and the bag in your hand.</p>")}"""

    ex7 = inf_ex(7, "A dose for each minute", "The order ends in /min. The pump needs mL for each hour.", "amiodarone 1 mg/min IV", "amiodarone 450 mg in 250 mL",
                 1, "mg", "min", 450, "mg", 250, 33,
                 "<p>The units match: mg and mg.</p><p>The formula ended with × 60, because there are 60 minutes in an hour.</p><p>Check it backwards: 33 ÷ 250 × 450 ÷ 60 = 0.99 mg each minute. That is very close to the 1 mg ordered, because the rate was rounded.</p>")
    ex8 = inf_ex(8, "A dose for each minute, in a different unit", "The order is in mcg. The bag is in mg.", "nitroglycerin 10 mcg/min IV", "nitroglycerin 50 mg in 250 mL",
                 10, "mcg", "min", 50, "mg", 250, 3,
                 "<p>The units match now: mg and mg.</p><p>The formula ended with × 60.</p><p>Count the decimal places as you type 0.01.</p><p>Check it backwards: 3 ÷ 250 × 50 ÷ 60 = 0.01 mg each minute. That is 10 mcg, as ordered.</p>")
    s5 = f"""<h2>13.5 When the Dose Is for Each Minute</h2>
<p>Some infusions are ordered for each minute, such as mg/min or mcg/min. Add × 60 to the end of the formula. This is because the pump runs in mL for each hour, and an hour has 60 minutes (Figure 13.2).</p>
{F_M}
<p>Type it left to right, in the order it is written.</p>
{beside(ex7, fig("fig_ch13_minute", "Figure 13.2", "Example 7: one hour is 60 minutes, so the hour holds 60 of the ordered doses.",
     "A block of 60 squares, one for each minute. The first square is 1 minute and 1 mg. All 60 squares are 60 minutes and 60 mg. Below: stop at 1 ÷ 450 × 250 = 0.5555… and it is mL each minute. × 60 makes it mL each hour: 1 ÷ 450 × 250 × 60 = 33.3333…, which rounds to 33 mL/h. The pump needs mL/h."))}{ex8}
{box("clinical-safety", "Read the end of the order", "<p>/h and /min look alike and are sixty times apart. Read the order to the end, and say it out loud: “each hour” or “each minute”.</p>")}"""

    assert 60 / 10 == 6 and round(6 * .2, 9) == 1.2 and round(19 * .2, 9) == 3.8 and round(3.8 / .4, 9) == 9.5 and round(1.2 * 8, 9) == 9.6 and round(.2 / .4, 9) == .5 and .5 / .2 == 2.5
    ex9 = ex("ex9", 9, "Does the hourly limit fit?", "Work out the most the patient could get. Then compare it with the limit.", [
        ("Doses", "<p>How many can the patient get in 60 minutes?</p>" + keys(["60", "÷", "10"], "6")),
        ("The most", keys(["6", "×", "0.2"], "1.2 mg")),
        ("Check", "<p>The order says no more than 1.2 mg in 1 hour. It is the same.</p>"),
        ("Answer", give("The most is 1.2 mg each hour."))],
        cards=pair("hydromorphone PCA<br>dose 0.2 mg, lockout 10 minutes, no more than 1.2 mg in 1 hour", "hydromorphone 0.4 mg/mL"))
    ex10 = ex("ex10", 10, "How much was used?", "From 0700 to 1500 the pump shows 31 tries and 19 doses given.", [
        ("Drug used", "<p>Use the doses <strong>given</strong>, not the tries.</p>" + keys(["19", "×", "0.2"], "3.8 mg")),
        ("Volume used", "<p>D ÷ H × Q, with 0.4 mg/mL:</p>" + keys(["3.8", "÷", "0.4", "×", "1"], "9.5 mL")),
        ("Check", "<p>The most in 8 hours is 8 × 1.2 = 9.6 mg. 3.8 is less. It must be.</p><p>Now look at the bag. It should hold 9.5 mL less than it did at 0700. If it does not, tell the nurse in charge.</p>"),
        ("Answer", give("3.8 mg, which is 9.5 mL."))])
    spca = f"""<h2>13.6 PCA Pumps</h2>
<p>PCA means <strong>patient-controlled analgesia</strong>. The patient presses a button and the pump gives a small dose of an opioid. You do not choose each dose. You check the numbers in the pump, and you add up what was used (Table 13.4).</p>
{table("Table 13.4 The numbers in a PCA order", ["The number", "What it means", "In this example"], [
    ["Dose", "What the patient gets for one press", "0.2 mg"],
    ["Lockout", "How long the pump waits after a dose. More presses in this time do nothing.", "10 minutes"],
    ["Limit", "The most the pump will give in 1 hour, or in 4 hours", "1.2 mg in 1 hour"],
    ["Strength", "The strength of the bag or syringe. It must match the pump screen.", "0.4 mg/mL"]], row_head=True)}
<p>These are the numbers for hydromorphone in one Manitoba health region ({PCA_CITE}). Your agency’s may be different.</p>
{sform("The most in 1 hour", ["60 ÷ Lockout in minutes × Dose = Most in 1 hour"])}
<p>Is 60 ÷ the lockout not a whole number? Round it <strong>up</strong> before you multiply. With an 8-minute lockout, 60 ÷ 8 = 7.5, but the patient can get 8 doses: one at the start, then one every 8 minutes.</p>
{beside(ex9, fig("fig_ch13_pca", "Figure 13.3", "One hour. The patient presses nine times and gets six doses.",
     "A line from 0 to 60 minutes. Dark circles at 0, 10, 20, 30, 40 and 50 minutes are the six doses given. Small crosses at 4, 26 and 45 minutes are presses during the lockout. They give nothing. Below: 6 × 0.2 = 1.2 mg."))}
<p>The limit can also be <strong>lower</strong> than your answer. That is what a limit is for: the pump stops when it gets there. A limit for 4 hours? Use 240 minutes in place of 60: 240 ÷ lockout × dose.</p>
<p>This math counts only the doses from the button. Some orders also have a continuous rate, or extra doses from the nurse. Add those. Is the limit still <strong>higher</strong> than your total, or is there no limit? Ask before you start the pump.</p>
{box("clinical-safety", "The pump believes the number you type", "<p>The pump does not know what is in the bag. For 0.2 mg from 0.4 mg/mL, it pushes 0.2 ÷ 0.4 × 1 = 0.5 mL.</p><p>Now hang a 1 mg/mL bag by mistake. The pump still pushes 0.5 mL. That is 0.5 mg, two and a half times the dose, every time the patient presses.</p><p>Read the strength on the bag, then read it on the screen. A second person does the same, alone. Do this for every new bag, and at every change of shift if your policy says so.</p>")}
{ex10}
{box("clinical-judgment", "Read the tries too", "<p>Many more tries than doses means something. The patient may still be in pain, or may not know how the button works. Ask, assess, and tell the prescriber if the pain is not controlled.</p><p><strong>Only the patient presses the button.</strong> Not the family, and not you. A patient who is too sleepy to press is too sleepy for another dose. That helps to keep PCA safe, but it is not enough. Check sedation and breathing as often as your policy says.</p><p><strong>Hard to wake, or breathing slowly?</strong> Stop the PCA and get help right away. Give no opioid and no sedative.</p><p><strong>Any patient with a PCA:</strong> before you give another opioid or a sedative, make sure the prescriber knows about the PCA.</p>")}"""

    s6 = f"""<h2>13.7 Survival Checks</h2>
<p>Ask these five questions every time.</p>
{checks([
    ("Is the dose for each hour or each minute?", ["Each hour: D ÷ H × Q. Each minute: D ÷ H × Q × 60. If the order is by weight, use the weight formula first."]),
    ("Do D and H match?", [f"Units with units. mg with mg. If not, change D to the bag’s unit. See {ch_link(2)}."]),
    ("Did H and Q come from the bag in your hand?", ["Both come from the strength on the label. Q is the mL that H comes in. The same drug can be mixed in more than one strength."]),
    ("Does it check backwards?", ["mL/h ÷ mL in the bag × drug in the bag must give you the ordered dose per hour. If the dose is for each minute, ÷ 60 at the end. If you rounded the rate, it will be very close, not exact."]),
    ("Has it been double checked?", ["For heparin and other high-alert medications, a second person checks the order, the bag, the calculation and the pump."]),
])}
{box("clinical-safety", "When a pump rate looks wrong", "<p>Does the pump rate not match the order? Check it backwards. This shows the dose the patient is getting. Then follow your agency’s policy: correct it, assess the patient, tell the prescriber and report it.</p>")}"""

    tool = f"""<h2>13.8 Infuse It</h2>
<p>Type the dose from the order, and the drug and mL from the bag. The tool shows the keys to press, the pump rate and the check backwards.</p>
<p class="note">This is a practice tool for learning. Do not use it for patient care.</p>
{infuse_form("dose", "13.7")}
<h3>Numbers to try</h3>
<ul>
<li>1200 units each hour. Bag: 25 000 units in 500 mL (type 25000, with no space).</li>
<li>1300 units each hour. Bag: 25 000 units in 250 mL (type 25000, with no space).</li>
<li>8 mg each hour. Bag: 80 mg in 100 mL.</li>
<li>10 mcg each minute. Bag: 50 mg in 250 mL. Watch what the tool does first.</li>
</ul>"""

    summary = f"""<h2>Survival Card</h2>
<p>The whole chapter on one screen. Take a screenshot.</p>
<div class="sm-card2">
<h3>The formulas</h3>
{F_H}
{F_M}
<h3>Work out D first</h3>
<ul><li>By weight: kg × dose per kg = D.</li><li>Heparin protocol: find the row, read all the way across. Old dose + or − the change = D.</li><li>A maximum in the order? Never go over it, even by rounding. Only in a drug guide? Ask.</li><li>PCA: 60 ÷ lockout (round up) × dose = the most in 1 hour.</li></ul>
{F_BACK}
<h3>The five survival checks</h3>
<ol><li>Is the dose for each hour or each minute?</li><li>Do D and H match?</li><li>Did H and Q come from the bag in your hand?</li><li>Does it check backwards?</li><li>Has it been double checked?</li></ol>
<h3>Red flags</h3>
<ul><li>A pump rate that does not check backwards to the ordered dose.</li><li>IV potassium chloride faster than your agency’s limit (often 10 mmol each hour).</li></ul>
<p class="sm-say">A red flag means: Stop. Recheck. Ask.</p>
</div>
{next_row(N)}"""

    practice = """<p>Use your calculator. Type large numbers with no space. Round pump rates to a whole number. Every question shows the full solution.</p>
<p>Questions 1 to 6 are about heparin. Questions 9 and 10 are ordered for each minute. Questions 11 to 13 are about catching an error.</p>"""

    terms = [
        {"t": "bolus (loading dose)", "d": "A larger first dose, given once so that a drug starts to work sooner. An infusion often follows. Check if the protocol has a maximum."},
        {"t": "patient-controlled analgesia (PCA)", "d": "A pump that gives a small dose of an opioid when the patient presses a button. Only the patient presses it."},
        {"t": "lockout", "d": "The time a PCA pump waits after a dose before it will give another one. 60 ÷ the lockout in minutes = the most doses in 1 hour. If it is not a whole number, round up."},
        {"t": "central line", "d": "An IV line whose tip sits in a large vein near the heart. Some strong drugs, such as stronger potassium bags, are usually given only through one."},
        {"t": "lock", "d": "A small amount of saline or weak heparin left inside an IV line that is not in use. It keeps the line open and free of clots. Never use lock-strength heparin for a dose."},
        {"t": "IV push", "d": "Giving a drug from a syringe into an IV line, slowly, over the minutes your IV drug guide says."},
        {"t": "one formula", "d": "D ÷ H × Q = the amount to give. This book uses it for tablets, liquids and injections. Chapter 13 also uses it for infusions ordered by dose."},
        {"t": "heparin", "d": "An anticoagulant given by subcut injection or IV infusion. It is ordered in units and is a high-alert medication. Vials come in very different strengths: read the strength every time."},
        {"t": "aPTT", "d": "Activated partial thromboplastin time. A blood test that shows how many seconds the blood takes to clot. Heparin makes it longer."},
        {"t": "heparin protocol", "d": "An order with a table that says how to change a heparin infusion after each blood test. Also called a nomogram."},
        {"t": "anticoagulant", "d": "A medication that slows blood clotting."},
        {"t": "infusion ordered by dose", "d": "An infusion whose order gives an amount of drug for each hour or each minute, not a volume."},
        {"t": "dose per hour", "d": "The amount of drug to be given in one hour, such as 1200 units/h. It is D in the one formula."},
        {"t": "dose per minute", "d": "The amount of drug to be given in one minute, such as 1 mg/min. Multiply by 60 at the end of the formula."},
        {"t": "drug in the bag", "d": "The amount of drug in the strength on an infusion bag, such as 25 000 units in 500 mL. It is H in the one formula."},
        {"t": "mL in the bag", "d": "The volume that the drug in the bag comes in, such as the 500 mL in 25 000 units in 500 mL. It is Q in the one formula."},
        {"t": "units/kg/h", "d": "Units for each kilogram of body weight, each hour. Used for a heparin infusion ordered by weight."},
        {"t": "independent double check", "d": "A second qualified person works out or checks the dose on their own, without seeing your answer. The two are compared before the medication is given."},
        {"t": "check it backwards", "d": "Working back from your answer to the numbers you started with, such as from a pump rate to the volume or the dose. It shows whether your answer matches the order."},
        {"t": "high-alert medication", "d": "A medication that can cause serious harm if it is given in error, such as insulin, heparin or an opioid. Follow your agency’s double-check policy."},
        {"t": "millimole (mmol)", "d": "A unit for the amount of a substance, such as potassium. Use it just as it is written. Never change it into mg."},
        {"t": "units/kg", "d": "Units of a drug, such as heparin, for each kilogram of body weight."},
        {"t": "premixed bag", "d": "An IV bag that comes already mixed, with the drug and its strength printed on the label."},
    ]
    pages = [
        ("s13-1", "13.1 Infusions Ordered by Dose", "text", s1),
        ("s13-2", "13.2 Find, Plug, Check", "text", s2),
        ("s13-3", "13.3 Worked Examples", "text", s3),
        ("s13-4", "13.4 Heparin by Weight", "text", s4),
        ("s13-5", "13.5 When the Dose Is for Each Minute", "text", s5),
        ("s13-6", "13.6 PCA Pumps", "text", spca),
        ("s13-7", "13.7 Survival Checks", "text", s6),
        ("infuse-it", "13.8 Infuse It", "text", tool),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    outcomes = """<h2>What You Will Be Able To Do</h2>
<p>When you finish this chapter and its practice questions, you will be able to:</p>
<ol class="steps">
<li><strong>Find</strong> D on the order, and H and Q on the bag label.</li>
<li>Work out mL/h for a dose per hour, a dose per minute and a dose by weight.</li>
<li>Check a heparin bolus against its maximum, read a heparin protocol, and work out a new rate when the dose changes.</li>
<li>Check the numbers in a PCA order, and add up how much was used.</li>
<li><strong>Check</strong> a pump rate backwards to the dose.</li>
</ol>"""

    doc = shell.chapter(N, "Chapter 13 of Survival Math: A Canadian Open Text. Heparin and other infusions ordered by dose: dose per hour ÷ drug in the bag × mL in the bag, doses by weight and per minute, and checking a pump rate backwards.",
                        ["Heparin and many other IV medications are ordered as a dose for each hour or each minute. The one formula turns that dose into mL/h.",
                         "This chapter also teaches you to check every rate backwards, from the pump to the dose."],
                        pages, bank, terms, outcomes=outcomes, tool={"id": "infuse-it", "label": "Infuse It"}, search_hint="e.g. heparin, per minute")
    return FILES[N], doc, bank
