"""Chapter 10: IV Pump Rates and Infusion Time."""
from lib import *

N = 10
F_H = sform("The pump formula", ["Volume in mL ÷ Time in hours = Rate in mL/h"], "mL ÷ hours = mL/h")
F_M = sform("When the time is in minutes", ["Volume in mL ÷ Time in minutes × 60 = Rate in mL/h"], "mL ÷ minutes × 60 = mL/h")
F_T = sform("The time formula", ["Volume in mL ÷ Rate in mL/h = Time in hours"], "mL ÷ mL/h = hours")
F_P = sform("Changing part of an hour into minutes", ["Part of an hour × 60 = Minutes"], "the part after the decimal point × 60 = minutes")


def oc(text):
    return f'<div class="sm-one">{card("The order says", text)}</div>'


def two(a, b, la="The order says", lb="The bag holds"):
    return f'<div class="sm-pair">{card(la, a)}{card(lb, b)}</div>'


def rate(ml, t, unit):
    raw = ml / t if unit == "h" else ml / t * 60
    return raw, rnd(raw, 0)


def round_step(raw, ans):
    nd = next_digit(raw, 0)
    return (f"<p>A pump rate is a whole number. The next digit is {nd}. That is "
            f"{'5 or more, so round up' if nd >= 5 else '4 or less: keep ' + fmt(ans)}.</p><p>{shown4(raw)} rounds to {fmt(ans)} mL/h.</p>")


def rate_ex(num, title, why, order, ml, t, unit, expect, check, litres=None):
    raw, ans = rate(ml, t, unit)
    assert abs(ans - expect) < 1e-9, (title, raw, ans)
    steps = []
    if litres is not None:
        assert abs(litres * 1000 - ml) < 1e-9
        steps.append(("Fix", "<p>The volume is in litres. Change it to mL.</p>" + keys([fmt(litres), "×", "1000"], f"{fmt(ml)} mL")))
    steps.append(("Find", f"<p>Volume = {fmt(ml)} mL</p><p>Time = {fmt(t)} {'hours' if unit == 'h' else 'minutes'}</p>"))
    steps.append(("Plug", keys([fmt(ml), "÷", fmt(t)] + (["×", "60"] if unit == "min" else []), shown4(raw))))
    if abs(raw - ans) > 1e-9:
        steps.append(("Round", round_step(raw, ans)))
    steps += [("Check", check), ("Answer", give(f"Set the pump to {fmt(ans)} mL/h."))]
    return ex(f"ex{num}", num, title, why, steps, cards=oc(order))


def dur_txt(w, m):
    parts = []
    if w:
        parts.append(f"{w} hour{'s' if w != 1 else ''}")
    if m or not w:
        parts.append(f"{m} minute{'s' if m != 1 else ''}")
    return " and ".join(parts)


def time_ex(num, title, why, cards, ml, r, expect, check):
    hrs = ml / r
    w, m = hm(hrs)
    assert (w, m) == expect, (title, hrs, w, m)
    steps = [("Find", f"<p>Volume = {fmt(ml)} mL</p><p>Rate = {fmt(r)} mL/h</p>"),
             ("Plug", keys([fmt(ml), "÷", fmt(r)], shown4(hrs) + " h"))]
    if abs(hrs - w) > 1e-9:
        part = hrs - w
        steps.append(("Minutes", f"<p>Write down the whole hours: {w}.</p><p>Press − {w} = to subtract them. Then change what is left into minutes.</p>"
                      + keys(["−", str(w)], shown4(part), start=shown4(hrs)) + keys(["×", "60"], shown4(part * 60) + " min", start=shown4(part))
                      + (f"<p>Round the minutes to a whole number: {m}.</p>" if abs(part * 60 - m) > 1e-6 else "")))
    steps += [("Check", check), ("Answer", give(f"The bag will last {dur_txt(w, m)}."))]
    return ex(f"ex{num}", num, title, why, steps, cards=cards)


def build(shell):
    bank = Bank()

    def rq(order, ml, t, unit, expect, check, litres=None):
        raw, ans = rate(ml, t, unit)
        assert abs(ans - expect) < 1e-9, (order, raw, ans)
        rat = f"<p><b>Fix:</b> {fmt(litres)} L × 1000 = {fmt(ml)} mL.</p>" if litres is not None else ""
        rat += f"<p><b>Find:</b> volume = {fmt(ml)} mL, time = {fmt(t)} {'hours' if unit == 'h' else 'minutes'}.</p>"
        rat += f"<p><b>Plug:</b> {fmt(ml)} ÷ {fmt(t)}{' × 60' if unit == 'min' else ''} = {shown4(raw)}</p>"
        if abs(raw - ans) > 1e-9:
            nd = next_digit(raw, 0)
            rat += f"<p><b>Round:</b> a pump rate is a whole number. The next digit is {nd}. That is {'5 or more, so round up' if nd >= 5 else '4 or less, so do not change the last digit you keep'}.</p>"
        rat += f"<p><b>Check:</b> {check}</p><p><b>Set the pump to {fmt(ans)} mL/h.</b></p>"
        bank.num(f"Order: <strong>{order}</strong>. What rate will you set on the pump, in mL/h?", ans, "mL/h", rat, raw=raw)

    def mq(stem, ml, r, expect, check):
        hrs = ml / r
        w, m = hm(hrs)
        assert m == expect, (stem, hrs, w, m)
        part = hrs - w
        rat = f"<p><b>Find:</b> volume = {fmt(ml)} mL, rate = {fmt(r)} mL/h.</p><p><b>Plug:</b> {fmt(ml)} ÷ {fmt(r)} = {shown4(hrs)} hours</p>"
        rat += (f"<p><b>Minutes:</b> do not clear the screen. Press − {w} = to subtract the {w} whole hour{'s' if w != 1 else ''}. Then press × 60 = to change the rest to minutes: {shown4(part * 60)}" if w
                else f"<p><b>Minutes:</b> with {shown4(hrs)} still on the calculator, press × 60 = {shown4(part * 60)}")
        rat += (f", which rounds to {m}" if abs(part * 60 - m) > 1e-6 else "") + ".</p>"
        rat += f"<p><b>Check:</b> {check}</p><p><b>{dur_txt(w, m).capitalize()}.</b></p>"
        bank.num(stem, m, "minutes", rat)

    LESS = "The time is more than 1 hour, so the rate must be smaller than the volume. It is."
    MORE = "The time is less than 1 hour, so the rate must be bigger than the volume. It is."
    rq("1000 mL normal saline IV over 10 hours", 1000, 10, "h", 100, LESS)
    rq("1000 mL Ringer’s lactate IV over 11 hours", 1000, 11, "h", 91, LESS)
    rq("1.5 L normal saline IV over 10 hours", 1500, 10, "h", 150, LESS, litres=1.5)
    rq("750 mL normal saline IV over 8 hours", 750, 8, "h", 94, LESS)
    rq("an antibiotic in 100 mL IV over 20 minutes", 100, 20, "min", 300, MORE)
    rq("an antibiotic in 250 mL IV over 45 minutes", 250, 45, "min", 333, MORE)
    assert 2 * 60 + 30 == 150 and 250 / 150 * 60 == 100 and rnd(250 / 2.3, 0) == 109
    bank.num("Order: <strong>250 mL normal saline IV over 2 hours 30 minutes</strong>. What rate will you set on the pump, in mL/h?", 100, "mL/h",
             "<p><b>Fix:</b> change the time to minutes: 2 × 60 + 30 = 150 minutes.</p><p><b>Find:</b> volume = 250 mL, time = 150 minutes.</p>"
             "<p><b>Plug:</b> the time is in minutes, so finish with × 60: 250 ÷ 150 × 60 = 100</p>"
             "<p><b>Check:</b> Check it backwards: 100 mL every hour for 2.5 hours is 250 mL. 2 hours 30 minutes is 2.5 hours, not 2.3. Using 2.3 would give 109, which is wrong.</p><p><b>Set the pump to 100 mL/h.</b></p>")
    assert fmt(1000 / 200) == "5"
    bank.num("A <strong>1000 mL</strong> bag is running at <strong>200 mL/h</strong>. How many hours will it last?", 5, "hours",
             "<p><b>Find:</b> volume = 1000 mL, rate = 200 mL/h.</p><p><b>Plug:</b> 1000 ÷ 200 = 5</p><p><b>Check:</b> Check it backwards: 200 × 5 = 1000.</p><p><b>5 hours.</b></p>")
    mq("A <strong>1000 mL</strong> bag is running at <strong>160 mL/h</strong>. It will last 6 hours and how many minutes?", 1000, 160, 15,
       "The part of an hour must come out as less than 60 minutes. It does.")
    mq("A bag has <strong>300 mL</strong> left in it. It is running at <strong>125 mL/h</strong>. It will last 2 hours and how many minutes?", 300, 125, 24,
       "You used what is left in the bag, not what it started with.")
    assert fmt(75 / 30) == "2.5" and rnd(2.5, 0) == 3 and fmt(75 / 30 * 60) == "150" and shown4(75 / 30 / 60) == "0.0416…"
    bank.mc("Order: <strong>an antibiotic in 75 mL IV over 30 minutes</strong>. A classmate sets the pump to 3 mL/h. What went wrong?",
            ["They did not multiply by 60 for a time in minutes.",
             "They multiplied the volume by the time in minutes.",
             "They changed the volume from mL into litres first.",
             "They divided by 60 instead of multiplying by 60."], "a",
            "<strong>A is correct.</strong> 75 ÷ 30 = 2.5, which rounds to 3. That treats 30 minutes as if it were 30 hours. With minutes, finish the formula: 75 ÷ 30 × 60 = 150 mL/h. At 3 mL/h the dose would take 25 hours. <strong>B is incorrect:</strong> that would give 2250. <strong>C is incorrect:</strong> the volume was left in mL. <strong>D is incorrect:</strong> that gives 75 ÷ 30 ÷ 60 = 0.0416…, not 3.")
    assert clock_add("2215", 4, 50) == ("0305", 1)
    bank.mc("An infusion starts at <strong>2215</strong>. It will last <strong>4 hours and 50 minutes</strong>. When will it finish?",
            ["0205", "0265", "0305", "2705"], "c",
            "<strong>C is correct.</strong> Add the hours: 22 + 4 = 26, so 2615. Add the minutes: 15 + 50 = 65 minutes. 60 minutes or more: subtract 60 and add 1 hour. That gives 2705. It is past 2359, so subtract 2400: 0305 the next day. <strong>A is incorrect:</strong> the extra hour from the minutes was not added. <strong>B is incorrect:</strong> 65 minutes was not changed to 1 hour and 5 minutes. There is no such time as 0265. Minutes stop at 59. <strong>D is incorrect:</strong> 2400 was not subtracted.")
    bank.mc("Your calculator shows <strong>6.5</strong> hours. A classmate writes “6 hours and 50 minutes”. What is wrong?",
            ["The classmate should have rounded 6.5 up to 7 hours.",
             "0.5 of an hour is 30 minutes, not 50 minutes.",
             "The answer should be in minutes only: 65 minutes.",
             "Nothing is wrong. 6.5 hours is 6 hours and 50 minutes."], "b",
            "<strong>B is correct.</strong> 0.5 means half an hour. Change it into minutes: 0.5 × 60 = 30. So 6.5 hours is 6 hours and 30 minutes. <strong>A is incorrect:</strong> rounding to 7 hours is 30 minutes out. <strong>C is incorrect:</strong> 6.5 hours is 390 minutes. <strong>D is incorrect:</strong> an hour has 60 minutes, not 100.")

    s1 = f"""<h2>10.1 The Pump Formula</h2>
<p>An IV pump pushes fluid into a vein at a steady speed. You tell the pump how fast to go. That speed is the <strong>rate</strong>, in millilitres per hour (mL/h).</p>
<p>Many IV orders give a volume and a time (Table 10.1). You work out the rate.</p>
{oc("1000 mL normal saline IV over 8 hours")}
{F_H}
{table("Table 10.1 The two numbers in the pump formula", ["Number", "What it means", "In this order"], [
    ["Volume in mL", "How much fluid to give.", "1000 mL"],
    ["Time in hours", "How long it should take.", "8 hours"],
], row_head=True)}
<p>Some orders already give the rate, such as “normal saline IV at 100 mL/h”. Then there is nothing to calculate. Set the pump to 100 mL/h.</p>
{box("scope-in-practice", "Who may set the pump?", "<p>Who can start, change and monitor an IV infusion? Your regulator’s standards, your role, your agency and the medication decide. Know what you are authorized to do before you touch the pump.</p>")}"""

    ex1 = rate_ex(1, "A bag over 8 hours", "The volume is in mL and the time is in hours.", "1000 mL normal saline IV over 8 hours", 1000, 8, "h", 125,
                  "<p>The time is more than 1 hour, so the rate must be smaller than the volume. It is.</p><p>Check it backwards: 125 mL every hour for 8 hours is 1000 mL.</p>")
    s2 = f"""<h2>10.2 Find, Plug, Check</h2>
<ol class="steps">
<li><strong>Find.</strong> Find the volume in mL and the time in hours.</li>
<li><strong>Plug.</strong> Type mL ÷ hours = on your calculator. Round to a whole number.</li>
<li><strong>Check.</strong> Ask the five survival questions in <a href="#s10-8">10.8</a>.</li>
</ol>
<p class="sm-next">Figure 10.1 shows Example 1 on the pump.</p>
{beside(ex1, fig("fig_ch10_pump", "Figure 10.1", "Example 1 on the pump: 1000 mL over 8 hours is 125 mL/h.",
     "Drawing of a 1000 mL bag of normal saline on a pole. Its tubing runs through a drip chamber into an IV pump and on to the patient. The pump screen shows a rate of 125 mL/h and a volume to be infused of 1000 mL. Below: the order is 1000 mL over 8 hours. mL divided by hours equals mL/h. 1000 divided by 8 equals 125."))}"""

    ex2 = rate_ex(2, "An answer that needs rounding", "The calculator gives a long answer.", "1000 mL normal saline IV over 12 hours", 1000, 12, "h", 83,
                  "<p>The time is more than 1 hour, so the rate must be smaller than the volume. It is.</p>")
    ex3 = rate_ex(3, "The volume is in litres", "Change litres to mL first.", "1 L Ringer’s lactate IV over 6 hours", 1000, 6, "h", 167,
                  "<p>The time is more than 1 hour, so the rate must be smaller than the volume. It is.</p>", litres=1)
    s3 = f"""<h2>10.3 Worked Examples</h2>
<p>Press the keys as you read.</p>
{ex2}{ex3}
{box("scope-in-practice", "Whole numbers or tenths?", f"<p>This book rounds pump rates to a whole number to keep the math simple: 90 mL/h, not 89.7 mL/h. Many pumps can be set in tenths of a mL/h. Some agencies round that way, often for children and high-alert medications. If yours does, use that rule. See {ch_link(1)}.</p><p>Rounding moves the rate a little. 83 mL/h for 12 hours gives 996 mL, not 1000 mL. That small difference is expected.</p>")}"""

    ex4 = rate_ex(4, "A small bag over 30 minutes", "The pump still needs mL per hour.", "an antibiotic in 100 mL IV over 30 minutes", 100, 30, "min", 200,
                  "<p>The time is less than 1 hour, so the rate must be bigger than the volume. It is.</p><p>Check it backwards: at 200 mL/h, half an hour gives 100 mL.</p>")
    s4 = f"""<h2>10.4 When the Time Is in Minutes</h2>
<p>Many IV medications come in a small bag and run for less than an hour. The order gives the time in minutes. The pump still wants mL per hour.</p>
{F_M}
<p>Type it left to right, in the order it is written.</p>
<p>Some orders give hours and minutes, such as 2 hours 30 minutes. That is not 2.3 hours. Change it all into minutes: 2 × 60 + 30 = 150 minutes. Then use this formula.</p>
{ex4}
{box("clinical-safety", "Do not forget the × 60", "<p>If you stop at mL ÷ minutes, you get a tiny number. For 100 mL over 30 minutes that is 3.3333…, which rounds to 3. A pump set to 3 mL/h would take more than 30 hours to give a 30-minute dose.</p>")}"""

    ex5 = time_ex(5, "A whole number of hours", "The answer comes out even.", two("normal saline IV at 125 mL/h", "1000 mL"), 1000, 125, (8, 0),
                  "<p>Check it backwards: 125 mL every hour for 8 hours is 1000 mL.</p>")
    ex6 = time_ex(6, "Hours and minutes", "The calculator shows a long decimal.", two("normal saline IV at 150 mL/h", "1000 mL"), 1000, 150, (6, 40),
                  "<p>The minutes came out as less than 60. Good. Some calculators show 39.9999… for the minutes. That is 40.</p><p>6.6666… hours is not 6 hours and 66 minutes. The part after the decimal point is part of an hour.</p>")
    s5 = f"""<h2>10.5 How Long a Bag Will Last</h2>
<p>This is the pump formula turned around. You know the rate. You want the infusion time: when will this bag be empty, and when should the next one be ready?</p>
{F_T}
<p>Use the volume that is <strong>left</strong> in the bag, not the volume it started with.</p>
{ex5}
<h3>Hours and minutes</h3>
<p>The answer is in hours. If it has a decimal point, such as 6.5 hours, the part after the point is <strong>part of an hour</strong>. It is not minutes. Time written this way is called decimal hours (Table 10.2).</p>
{F_P}
{table("Table 10.2 Parts of an hour you will see often", ["Your calculator shows", "It means", "Because"], [
    ["0.25", "15 minutes", "0.25 × 60 = 15"], ["0.5", "30 minutes", "0.5 × 60 = 30"], ["0.75", "45 minutes", "0.75 × 60 = 45"],
])}
<ol class="steps">
<li>Write down the whole hours.</li>
<li>Subtract the whole hours: press −, type the whole hours, then press =.</li>
<li>Change what is left into minutes: press × 60, then =. Round to a whole number.</li>
</ol>
{ex6}
{box("clinical-safety", "6.5 hours is not 6 hours 50 minutes", "<p>An hour has 60 minutes, not 100. Half an hour is 30 minutes. Always change the decimal part with × 60.</p>")}
<h3>The finish time</h3>
<p>Hospitals use the 24-hour clock. Every time has four digits and no a.m. or p.m. The first two digits are the hour, from 00 to 23. The last two are the minutes. Before noon, read it like a usual clock: 0930 is 9:30 in the morning. From 1300 on, take away 1200: 1530 is 3:30 in the afternoon. Noon is 1200. Midnight is 0000.</p>
<div class="sm-wrap">
<p>To find the finish time, work on paper. A calculator turns 0930 + 6 into 936.</p>
{fig("fig_ch10_midnight", "Figure 10.2", "Past midnight, the clock starts again at 0000.",
     "Drawing of a time line. The bag starts at 2200 and lasts 4 hours. Four jumps of 1 hour go from 2200 to 2300, 0000, 0100 and 0200. The line changes colour at 0000: before it is today, after it is the next day. On paper, 2200 plus 4 hours is 2600. That is past 2359, so 2600 minus 2400 is 0200 the next day.")}
<ol class="steps"><li>Add the hours to the first two digits of the start time.</li><li>Add the minutes to the last two digits.</li><li>Are the minutes 60 or more? Subtract 60 and add 1 hour.</li><li>Is the time past 2359? Subtract 2400. The bag finishes the next day.</li></ol><p>For example, 2200 plus 4 hours: 22 + 4 = 26, so 2600. Then 2600 − 2400 = 0200 the next day (Figure 10.2).</p>
</div>
{ex("ex7", 7, "When the minutes go past 60", "Start at 0930. The bag will last 6 hours and 40 minutes.", [
    ("Hours", "<p>The hours are 09. 09 plus 6 is 15. So 0930 plus 6 hours is 1530.</p>"),
    ("Minutes", "<p>30 minutes plus 40 minutes is 70 minutes.</p><p>70 is more than 60. Take 60 off and add 1 hour. The minutes become 10. The hours go from 15 to 16.</p>"),
    ("Check", "<p>There is no such time as 1570. Minutes stop at 59.</p>"),
    ("Answer", give("It will finish at 1610.")),
])}"""

    assert 5 / 5 == 1 and 1 / 4 == .25 and .25 * 4 * 5 == 5 and 3 / 10 == .3
    exP = ex("ex9", 9, "A push over 5 minutes", "The IV drug guide says how fast. You work out how much each minute.", [
        ("Find", "<p>The label says 10 mg/mL. So the dose is 3 ÷ 10 × 1 = 0.3 mL of morphine.</p><p>Add 4.7 mL of normal saline. Now the syringe holds 5 mL.</p><p>Time = 5 minutes</p>"),
        ("Plug", "<p>mL in the syringe ÷ minutes</p>" + keys(["5", "÷", "5"], "1 mL") + "<p>A minute has four 15-second blocks. Divide by 4.</p>" + keys(["1", "÷", "4"], "0.25 mL")),
        ("Check", "<p>5 minutes has 20 blocks of 15 seconds. 0.25 × 20 = 5 mL. That is the whole syringe.</p><p>Use all 5 mL, not the 0.3 mL of morphine.</p>"),
        ("Answer", give("Push 0.25 mL every 15 seconds.")),
    ], cards=f'<div class="sm-pair">{card("The order says", "morphine 3 mg IV now")}{card("The drug guide says", "Dilute to 5 mL with normal saline. Give over 5 minutes.")}</div>')
    assert 100 + 10 == 110 and 110 / 40 * 60 == 165 and 100 / 40 * 60 == 150 and 110 / 150 * 60 == 44
    exV = ex("ex8", 8, "The drug adds volume to the bag", "The pump must empty the whole bag in the time ordered.", [
        ("Find", "<p>Bag = 100 mL. Drug = 10 mL.</p><p>Total: 100 + 10 = 110 mL</p><p>Time = 40 minutes</p>"),
        ("Plug", keys(["110", "÷", "40", "×", "60"], "165")),
        ("Check", "<p>Check it backwards: 165 ÷ 60 × 40 = 110 mL. That is the whole bag.</p><p>If you forget the 10 mL, you get 150 mL/h. The bag would then take 44 minutes.</p>"),
        ("Answer", give("Set the pump to 165 mL/h.")),
    ], cards=f'<div class="sm-pair">{card("The order says", "an antibiotic in 100 mL IV over 40 minutes")}{card("You add to the bag", "10 mL of mixed drug")}</div>')
    assert 20 / 100 * 60 == 12
    s6 = f"""<h2>10.6 Added Volume, Pushes and Flushes</h2>
<p>Small volumes need care too. The math is short.</p>
<h3>Added volume</h3>
<p>When you add a drug to a bag, the bag holds more. Use the total.</p>
{exV}
<p>Some agencies tell you to ignore a small added volume. Follow your agency’s policy.</p>
<h3>An IV push</h3>
<p>Some drugs go from a syringe straight into the IV line. Your IV drug guide gives the time. Pushed too fast, the same dose can do harm.</p>
{sform("IV push", ["mL in the syringe ÷ minutes = mL each minute", "mL each minute ÷ 4 = mL every 15 seconds"])}
{exP}
<p>Dilute a drug only when the order, the label or your guide says to.</p>
<div class="sm-wrap">
<h3>What is left in the tubing</h3>
<p>The bag is empty and the pump alarms. Is the dose finished? Not yet. The last of the drug is still in the tubing (Figure 10.3).</p>
{sform("The part of the dose left behind", ["mL in the tubing ÷ Total mL in the bag × 100 = %"])}
<p>For a 50 mL bag and tubing that holds 15 mL, that is 15 ÷ 50 × 100 = 30. If you take the tubing down now, the patient misses 30% of the dose. Did you add drug volume to the bag? Count it in the total.</p>
{fig("fig_ch10_tubing", "Figure 10.3", "The bag is empty, but the tubing is still full of the drug.",
     "Drawing of an empty 50 mL bag. The long tubing from the bag to the patient is still full. A tag says: still in the tubing, 15 mL. Below, a bar shows where the 50 mL is: 35 mL is in the patient and 15 mL is in the tubing. 15 divided by 50 times 100 equals 30. That is 30% of the dose.")}
<p>One hospital worked this out for 39 IV antimicrobial drugs. Without a flush, the loss was from 2% to 33% of the dose ({TUBE_CITE}). The smaller the bag, the bigger the part left behind.</p>
<p>So flush the line with a compatible fluid, as your agency’s policy says. Compatible means that it is safe to mix with the drug. The flush must be at least as much as the tubing holds. The tubing package gives that number, as the priming volume. A small bag often runs as a secondary: its tubing joins the tubing of a main IV. Then the main IV clears only the part of the tubing that they share.</p>
<p>The flush pushes the last of the drug into the patient. So it runs at the same rate as the drug, unless your policy says something else. A 20 mL flush at 100 mL/h takes 20 ÷ 100 × 60 = 12 minutes. Count the flush as intake ({ch_link(14)}).</p>
</div>"""

    assert 50 * 15 / 60 == 12.5 and 290 - 12.5 == 277.5 and 3 * 60 - 15 == 165 and pump_round(277.5 / 165 * 60)[0] == 101
    exB = ex("ex10", 10, "A unit of blood", "It starts slowly. Then the rate goes up.", [
        ("First part", "<p>50 mL/h for 15 minutes:</p>" + keys(["50", "×", "15", "÷", "60"], "12.5 mL")),
        ("What is left", "<p>Volume:</p>" + keys(["290", "−", "12.5"], "277.5 mL") + "<p>Time: 3 hours is 180 minutes.</p>" + keys(["180", "−", "15"], "165 minutes")),
        ("Plug", keys(["277.5", "÷", "165", "×", "60"], shown4(277.5 / 165 * 60))),
        ("Round", "<p>A pump rate is a whole number. The next digit is 9. That is 5 or more, so round up.</p>"),
        ("Check", "<p>The whole unit over 3 hours would be 290 ÷ 3, about 97 mL/h. The first part was slower, so the second part must be a little faster. It is.</p>"),
        ("Answer", give("50 mL/h for 15 minutes. Then 101 mL/h."))],
        cards=pair("red blood cells, 1 unit IV over 3 hours in all<br>50 mL/h for the first 15 minutes", "red blood cells<br>290 mL"))
    srate = f"""<h2>10.7 When the Rate Changes</h2>
<p>Some infusions start slowly. Then the rate goes up. Blood is the one you will see most. If a patient is going to react badly, it often starts early, when only a little has gone in.</p>
<p>One Canadian guide says to start at 50 mL/h for the first 15 minutes, if possible, for a patient over 25 kg. After that, use the rate that was ordered ({AHS_CITE}).</p>
{box("clinical-safety", "Before you turn it up", f"<ul><li>Before you start, check the patient and the unit at the bedside, as your agency’s policy says. The wrong blood can kill.</li><li>The whole unit must finish within <strong>4 hours of leaving the blood fridge</strong>. Do not count from when you started ({AHS_CITE}). Write down the time it left.</li><li>Stay with the patient at the start. Check the vital signs before you start, and again at 15 minutes, before you turn the rate up.</li><li>Fever, chills, a rash, back pain or trouble breathing? Stop the blood and get help right away.</li></ul><p>Some patients cannot take this much fluid this fast. The prescriber orders the rate. Your agency’s policy says who may give blood.</p>")}
<p>Do the math in two parts. How much went in? Then: how much is left, and how much time is left?</p>
{beside(exB, fig("fig_ch10_blood", "Figure 10.4", "Example 10: two rates, one unit of blood, 3 hours.",
     "A bar that stands for 3 hours. The first small part is 15 minutes at 50 mL/h: 12.5 mL. The rest is 165 minutes at 101 mL/h: 277.5 mL. Below: 12.5 + 277.5 = 290 mL, and 15 + 165 = 180 minutes."))}
<p>Other infusions change too. The order may say one rate for the first hour and another for the rest. Do each part on its own, then check that the parts add up to the whole bag.</p>"""

    s7 = f"""<h2>10.8 Survival Checks</h2>
<p>Ask these five questions every time.</p>
{checks([
    ("Is the volume in mL?", ["If the order says litres, multiply by 1000 first. For the time left, use what is really left in the bag."]),
    ("Is the time in the right unit?", ["Hours go straight into the pump formula. Minutes need the × 60 at the end."]),
    ("Does it check backwards?", ["Rate × hours should give you the volume.", "For a time, the part of an hour × 60 gives the minutes, and the minutes must be less than 60."]),
    ("Is it rounded for the pump?", ["A whole number in this book. Use your pump’s rule if it is different."]),
    ("Does the pump screen match the order?", ["Before you press start, read the rate and the volume to be infused on the screen. Compare both to the order and to your answer. The volume to be infused is what the order says to give. It is not always the whole bag. The pump may show tenths, such as 43.2 mL/h. Rounded to a whole number, it should match.", "Most pumps have a drug library. Choose the drug from the library. Do not bypass it.", f"<strong>High-alert drugs</strong>, such as heparin, insulin and opioids, need an independent double check of the pump before they start. Follow your agency’s policy every time. See {ch_link(13)}."]),
])}"""

    tool1 = """<h2>10.9 Rate It</h2>
<p>Type the volume and the time. The tool shows the keys to press and the rate to set.</p>
<p class="note">This is a practice tool for learning. Do not use it for patient care.</p>
<form class="plug" id="rateit" novalidate aria-label="Rate It practice tool">
<div class="row"><label for="iV">Volume<small>From the order</small></label>
<input id="iV" type="text" inputmode="decimal" autocomplete="off"><select id="iVu" aria-label="Unit of volume"><option>mL</option><option>L</option></select></div>
<div class="row"><label for="iT">Time<small>From the order</small></label>
<input id="iT" type="text" inputmode="decimal" autocomplete="off"><select id="iTu" aria-label="Unit of time"><option value="h">hours</option><option value="min">minutes</option></select></div>
<div class="qactions"><button class="btn" type="submit">Rate it</button><button class="btn alt" type="button" id="iClear">Clear</button></div>
<div class="out" aria-live="polite"></div>
</form>
<h3>Numbers to try</h3>
<ul>
<li>1000 mL over 8 hours.</li>
<li>1000 mL over 12 hours. Watch the rounding.</li>
<li>1 L over 6 hours.</li>
<li>100 mL over 30 minutes.</li>
</ul>"""

    tool2 = """<h2>10.10 Time It</h2>
<p>Type the volume and the rate. Add a start time if you want the finish time. The tool shows the keys to press.</p>
<p class="note">This is a practice tool for learning. Do not use it for patient care.</p>
<form class="plug" id="timeit" novalidate aria-label="Time It practice tool">
<div class="row"><label for="tV">Volume<small>What is left to run</small></label>
<input id="tV" type="text" inputmode="decimal" autocomplete="off"><span class="u">mL</span></div>
<div class="row"><label for="tR">Rate<small>From the order and the pump</small></label>
<input id="tR" type="text" inputmode="decimal" autocomplete="off"><span class="u">mL/h</span></div>
<div class="row one"><label for="tS">Start time, if you want the finish time<small>24-hour clock, four digits, such as 0800. Leave empty if not needed.</small></label>
<input id="tS" type="text" inputmode="numeric" autocomplete="off"></div>
<div class="qactions"><button class="btn" type="submit">Time it</button><button class="btn alt" type="button" id="tClear">Clear</button></div>
<div class="out" aria-live="polite"></div>
</form>
<h3>Numbers to try</h3>
<ul>
<li>1000 mL at 125 mL/h.</li>
<li>1000 mL at 150 mL/h, started at 0930.</li>
<li>400 mL at 125 mL/h.</li>
</ul>"""

    summary = f"""<h2>Survival Card</h2>
<p>The whole chapter on one screen. Take a screenshot.</p>
<div class="sm-card2">
<h3>The formulas</h3>
{F_H}
{F_M}
{F_T}
<ul><li>Part of an hour × 60 = minutes. 0.5 is 30 minutes.</li><li>Finish time: 60 minutes or more, subtract 60 and add 1 hour. Past 2359, subtract 2400.</li><li>IV push: mL in the syringe ÷ minutes = mL each minute. ÷ 4 = every 15 seconds.</li><li>The rate changes: mL left ÷ minutes left × 60 = the new mL/h.</li><li>Drug added to a bag: use the total mL. Bag empty? Flush the tubing, as your policy says.</li></ul>
<h3>The five survival checks</h3>
<ol><li>Is the volume in mL?</li><li>Is the time in the right unit? Minutes need × 60.</li><li>Does it check backwards?</li><li>Is it rounded for the pump?</li><li>Does the pump screen match the order?</li></ol>
<h3>Red flags</h3>
<ul><li>A pump rate that does not check backwards to the order.</li></ul>
<p class="sm-say">A red flag means: Stop. Recheck. Ask.</p>
</div>
{next_row(N)}"""

    practice = """<p>Use your calculator. Round pump rates and minutes to a whole number. Every question shows the full solution.</p>
<p>Questions 8 to 10 are about how long a bag will last. Question 12 is about the finish time. Questions 11 and 13 are about catching a wrong answer.</p>"""

    terms = [
        {"t": "red blood cells", "d": "A part of donated blood, given IV. It starts slowly, then the rate goes up. The whole unit must finish within 4 hours of leaving the blood fridge."},
        {"t": "drug library", "d": "A list of drugs and safe limits stored in an IV pump. Choose the drug from the library. Never go around it."},
        {"t": "infusion", "d": "Fluid or medication given slowly into a vein over a period of time."},
        {"t": "IV pump", "d": "A machine that delivers an infusion at a set rate in mL/h."},
        {"t": "rate", "d": "How fast an infusion runs. On a pump it is in millilitres per hour (mL/h)."},
        {"t": "mL/h", "d": "Millilitres per hour. The unit used to set an IV pump."},
        {"t": "volume to be infused", "d": "The amount of fluid the pump is told to deliver before it stops and alarms."},
        {"t": "normal saline", "d": "A common IV fluid: 0.9% sodium chloride in water."},
        {"t": "Ringer’s lactate", "d": "A common IV fluid that contains sodium, potassium, calcium, chloride and lactate."},
        {"t": "infusion time", "d": "How long an infusion will take to finish at its current rate."},
        {"t": "decimal hours", "d": "Time written with a decimal point, such as 6.5 hours. The part after the point is part of an hour, not minutes."},
        {"t": "IV push", "d": "Giving a drug from a syringe into an IV line, slowly, over the minutes your IV drug guide says."},
        {"t": "priming volume", "d": "How many mL of fluid it takes to fill the IV tubing. It is also what stays in the tubing when the bag is empty."},
        {"t": "24-hour clock", "d": "The way hospitals write time, from 0000 to 2359. 2000 is 8 at night."},
        {"t": "independent double check", "d": "A second qualified person works out or checks the dose on their own, without seeing your answer. The two are compared before the medication is given."},
        {"t": "check it backwards", "d": "Working back from your answer to the numbers you started with, such as from a pump rate to the volume or the dose. It shows whether your answer matches the order."},
    ]
    pages = [
        ("s10-1", "10.1 The Pump Formula", "text", s1),
        ("s10-2", "10.2 Find, Plug, Check", "text", s2),
        ("s10-3", "10.3 Worked Examples", "text", s3),
        ("s10-4", "10.4 When the Time Is in Minutes", "text", s4),
        ("s10-5", "10.5 How Long a Bag Will Last", "text", s5),
        ("s10-6", "10.6 Added Volume, Pushes and Flushes", "text", s6),
        ("s10-7", "10.7 When the Rate Changes", "text", srate),
        ("s10-8", "10.8 Survival Checks", "text", s7),
        ("rate-it", "10.9 Rate It", "text", tool1),
        ("time-it", "10.10 Time It", "text", tool2),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    outcomes = """<h2>What You Will Be Able To Do</h2>
<p>When you finish this chapter and its practice questions, you will be able to:</p>
<ol class="steps">
<li>Work out a pump rate in mL/h from a volume and a time in hours or minutes.</li>
<li>Work out how long a bag will last, in hours and minutes.</li>
<li>Work out when it will finish on the 24-hour clock.</li>
<li>Work out how fast to give an IV push, and how much drug is left in the tubing of a small bag.</li>
<li>Work out the second rate when an infusion starts slowly, such as a unit of blood.</li>
<li><strong>Check</strong> a rate backwards and against the pump screen.</li>
</ol>"""

    doc = shell.chapter(N, "Chapter 10 of Survival Math: A Canadian Open Text. IV pump rates: volume ÷ time = mL/h, short infusions timed in minutes, and how long a bag will last.",
                        ["An IV pump needs one number from you: the rate in mL/h. This chapter gives you the formula for it, including small bags that run for less than an hour.",
                         "It also turns the formula around, to find how long a bag will last and when it will finish. Then it covers IV pushes, flushes and a unit of blood."],
                        pages, bank, terms, outcomes=outcomes, tool={"id": "rate-it", "label": "Rate It"}, search_hint="e.g. minutes, finish")
    return FILES[N], doc, bank
