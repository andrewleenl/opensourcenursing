"""Chapter 11: Gravity Drip Rates."""
from lib import *

N = 11
F_D = sform("The drip formula", ["Volume in mL × Drop factor ÷ Time in minutes = Drops per minute"], "mL × drop factor ÷ minutes = drops/min")
F_R = sform("If you already have the hourly rate", ["Rate in mL/h × Drop factor ÷ 60 = Drops per minute"], "mL/h × drop factor ÷ 60 = drops/min")


def cards2(order, tubing):
    return f'<div class="sm-pair">{card("The order says", order)}{card("The tubing package says", tubing)}</div>'


def round_txt(raw, ans):
    nd = next_digit(raw, 0)
    return (f"<p>A drip rate is a whole number. The next digit is {nd}. That is "
            f"{'5 or more, so round up' if nd >= 5 else '4 or less: keep ' + fmt(ans)}.</p><p>{shown4(raw)} rounds to {fmt(ans)} drops/min.</p>")


def drip_ex(num, title, why, order, ml, t, unit, df, expect, check):
    mins = t * 60 if unit == "h" else t
    raw = ml * df / mins
    ans = rnd(raw, 0)
    assert abs(ans - expect) < 1e-9, (title, raw, ans)
    steps = []
    if unit == "h":
        steps.append(("Fix", "<p>The time is in hours. Change it to minutes.</p>" + keys([fmt(t), "×", "60"], f"{fmt(mins)} min")))
    steps.append(("Find", f"<p>Volume = {fmt(ml)} mL</p><p>Drop factor = {df} drops/mL</p><p>Time = {fmt(mins)} minutes</p>"))
    steps.append(("Plug", keys([fmt(ml), "×", str(df), "÷", fmt(mins)], shown4(raw))))
    if abs(raw - ans) > 1e-9:
        steps.append(("Round", round_txt(raw, ans)))
    steps += [("Check", check), ("Answer", give(f"Set the drip to {fmt(ans)} drops/min."))]
    return ex(f"ex{num}", num, title, why, steps, cards=cards2(order, f"{df} drops/mL"))


def build(shell):
    bank = Bank()

    def dq(order, ml, t, unit, df, expect, check, litres=None):
        mins = t * 60 if unit == "h" else t
        raw = ml * df / mins
        ans = rnd(raw, 0)
        assert abs(ans - expect) < 1e-9, (order, raw, ans)
        rat = f"<p><b>Fix:</b> {fmt(litres)} L × 1000 = {fmt(ml)} mL.</p>" if litres else ""
        rat += (f"<p><b>Fix:</b> {fmt(t)} {'hour' if t == 1 else 'hours'} × 60 = {fmt(mins)} minutes.</p>" if unit == "h" else "")
        rat += f"<p><b>Find:</b> volume = {fmt(ml)} mL, drop factor = {df}, time = {fmt(mins)} minutes.</p><p><b>Plug:</b> {fmt(ml)} × {df} ÷ {fmt(mins)} = {shown4(raw)}</p>"
        if abs(raw - ans) > 1e-9:
            nd = next_digit(raw, 0)
            rat += f"<p><b>Round:</b> a drip rate is a whole number. The next digit is {nd}. That is {'5 or more, so round up' if nd >= 5 else '4 or less, so do not change the last digit you keep'}.</p>"
        rat += f"<p><b>Check:</b> {check}</p><p><b>{fmt(ans)} drops/min.</b></p>"
        bank.num(f"Order: <strong>{order}</strong>. Tubing: <strong>{df} drops/mL</strong>. What is the drip rate in drops/min?", ans, "drops/min", rat, raw=raw)

    def rq(rate, df, expect, check):
        raw = rate * df / 60
        ans = rnd(raw, 0)
        assert abs(ans - expect) < 1e-9, (rate, df, raw)
        rat = f"<p><b>Find:</b> rate = {fmt(rate)} mL/h, drop factor = {df}.</p><p><b>Plug:</b> {fmt(rate)} × {df} ÷ 60 = {shown4(raw)}</p>"
        if abs(raw - ans) > 1e-9:
            nd = next_digit(raw, 0)
            rat += f"<p><b>Round:</b> the next digit is {nd}. That is {'5 or more, so round up' if nd >= 5 else '4 or less, so do not change the last digit you keep'}.</p>"
        rat += f"<p><b>Check:</b> {check}</p><p><b>{fmt(ans)} drops/min.</b></p>"
        bank.num(f"Order: <strong>normal saline IV at {fmt(rate)} mL/h</strong>. Tubing: <strong>{df} drops/mL</strong>. What is the drip rate in drops/min?", ans, "drops/min", rat, raw=raw)

    T = "The time was changed to minutes before it went into the formula."
    dq("1000 mL normal saline IV over 8 hours", 1000, 8, "h", 20, 42, T)
    dq("1000 mL normal saline IV over 10 hours", 1000, 10, "h", 15, 25, T)
    dq("500 mL normal saline IV over 6 hours", 500, 6, "h", 10, 14, T)
    dq("250 mL normal saline IV over 2 hours", 250, 2, "h", 15, 31, T)
    dq("100 mL D5W IV over 2 hours", 100, 2, "h", 60, 50, "With 60-drop tubing, drops a minute is the same number as mL an hour: 50 mL/h and 50 drops/min. Microdrip tubing is made for slow rates like this one.")
    dq("an antibiotic in 50 mL IV over 30 minutes", 50, 30, "min", 20, 33, "The time is already in minutes, so there is nothing to fix.")
    dq("an antibiotic in 100 mL IV over 25 minutes", 100, 25, "min", 10, 40, "The time is already in minutes, so there is nothing to fix.")
    rq(90, 20, 30, "The order gave the rate, so the shorter formula fits: mL/h × drop factor ÷ 60.")
    rq(80, 15, 20, "The order gave the rate, so the shorter formula fits: mL/h × drop factor ÷ 60.")
    dq("1 L Ringer’s lactate IV over 12 hours", 1000, 12, "h", 15, 21, "The litres were changed to mL and the hours to minutes before they went into the formula.", litres=1)
    assert fmt(500 * 15 / 10) == "750" and rnd(500 * 15 / 600, 0) == 13
    bank.mc("Order: <strong>500 mL normal saline IV over 10 hours</strong>. Tubing: <strong>15 drops/mL</strong>. A classmate’s answer is 750 drops/min. What went wrong?",
            ["They used a drop factor of 60 when the tubing says 15.",
             "They divided the volume by the drop factor.",
             "They rounded the answer up to a whole number.",
             "They left the time in hours when it must be in minutes."], "d",
            "<strong>D is correct.</strong> 500 × 15 ÷ 10 = 750. The time must be in minutes: 10 × 60 = 600. Then 500 × 15 ÷ 600 = 12.5, which rounds to 13 drops/min. Nobody can count 750 drops in a minute, so the answer itself is a warning. <strong>A is incorrect:</strong> the classmate used 15. <strong>B is incorrect:</strong> that would give a much smaller number. <strong>C is incorrect:</strong> rounding cannot turn 13 into 750.")
    assert rnd(1000 * 10 / 480, 0) == 21 and rnd(1000 * 20 / 480, 0) == 42
    bank.mc("You work out <strong>21 drops/min</strong> using a drop factor of 10. Then you read the tubing package. It says <strong>20 drops/mL</strong>. What do you do?",
            ["Keep 21 drops/min. The rate comes from the order, not the tubing.",
             "Do the calculation again with a drop factor of 20.",
             "Halve the rate to about 10 drops/min, as the drops are bigger.",
             "Keep 21 drops/min, but check the bag more often."], "b",
            "<strong>B is correct.</strong> The drop factor must come from the package in your hand. With 20 drops/mL, each drop is smaller. So you need more drops for the same volume: 42 drops/min, not 21. At 21 drops/min the bag would take twice as long. <strong>A is incorrect:</strong> the drop factor is part of the formula, and macrodrip tubing comes in 10, 15 and 20 drops/mL. <strong>C is incorrect:</strong> it goes the wrong way. <strong>D is incorrect:</strong> at 21 drops/min the bag runs at half the ordered rate. Checking more often does not fix the rate.")

    outcomes = f"""<h2>What You Will Be Able To Do</h2>
<p>When you finish this chapter and its practice questions, you will be able to:</p>
<ol class="steps">
<li><strong>Find</strong> the drop factor on the tubing package.</li>
<li><strong>Plug</strong> the volume, the drop factor and the time into the drip formula.</li>
<li>Work out a drip rate from a rate in mL/h.</li>
<li>Tell whether a bag is on time, and work out a new rate for what is left.</li>
<li><strong>Check</strong> the rate and count it at the drip chamber.</li>
</ol>
<p>You need hours to minutes from {ch_link(2)} and pump rates from {ch_link(10)}.</p>"""

    s1 = f"""<h2>11.1 When There Is No Pump</h2>
<p>Not every IV runs through a pump. Sometimes the bag hangs on a pole and the fluid runs down by gravity. This is a gravity infusion.</p>
<p>You set the speed with the roller clamp on the tubing. You measure the speed by counting the drops that fall in the drip chamber.</p>
<p>So the answer in this chapter is not mL per hour. It is <strong>drops per minute</strong>.</p>
<p class="sm-say">A pump counts for you. With gravity, you count.</p>
<p>You may see drops written as <strong>gtt</strong> on orders and packages. Drops per minute is gtt/min. This book writes it in full.</p><p>Drops/min is for counting by gravity. mL/h is for a pump. Never set a pump to a drops/min number.</p>"""

    s2 = f"""<h2>11.2 The Drop Factor</h2>
<p>Different tubing makes drops of different sizes. The <strong>drop factor</strong> tells you how many drops make 1 mL (Table 11.1). It is printed on the tubing package.</p>
<div class="sm-wrap">
{fig("fig_ch11_drip", "Figure 11.1", "Two drip chambers. Count the drops for one minute, and set the speed with the roller clamp.",
     "Drawing of two drip chambers, each with a roller clamp on the tubing below it. The macrodrip chamber, 10, 15 or 20 drops/mL, makes big drops. The microdrip chamber, 60 drops/mL, has a thin needle that makes tiny drops. Between them is a stopwatch: count the drops for one minute. The drop factor is on the tubing package. mL times drop factor divided by minutes equals drops per minute.")}
{table("Table 11.1 Common drop factors", ["Tubing", "Drop factor", "Used for"], [
    ["Macrodrip", "10, 15 or 20 drops/mL", "Most adult infusions. Big drops."],
    ["Microdrip", "60 drops/mL", "Slow rates and small volumes. Tiny drops."],
], row_head=True)}
{box("clinical-safety", "Read the package", "<p>You cannot tell the drop factor by looking at the tubing. Read it on the package every time. The wrong drop factor makes the whole calculation wrong.</p>")}
<p>Figure 11.1 shows a macrodrip and a microdrip chamber.</p>
</div>"""

    assert rnd(1000 * 15 / 480, 0) == 31
    ex1 = drip_ex(1, "A bag over 8 hours", "The time is in hours, so it has to be changed first.", "1000 mL normal saline IV over 8 hours", 1000, 8, "h", 15, 31,
                  "<p>The time is in minutes.</p><p>The drop factor came from the package.</p><p>31 drops a minute is about one drop every 2 seconds. That can be counted.</p>")
    s3 = f"""<h2>11.3 Find, Plug, Check</h2>
{F_D}
<ol class="steps">
<li><strong>Find.</strong> Find the volume in mL, the drop factor on the package and the time in minutes.</li>
<li><strong>Plug.</strong> Type mL × drop factor ÷ minutes = on your calculator. Round to a whole number.</li>
<li><strong>Check.</strong> Ask the five survival questions in <a href="#s11-6">11.6</a>.</li>
</ol>
<p>The time must be in minutes. If the order gives hours, change them first, as a separate step. In Example 1 below, 1000 mL runs over 8 hours with 15 drops/mL tubing. First, 8 × 60 = 480 minutes. Then type 1000 × 15 ÷ 480.</p><p>Do not type 1000 × 15 ÷ 8 × 60. The calculator divides by 8, then multiplies by 60. That gives 112 500, not 31. So change the hours to minutes first. Write the minutes down. Then type the drip formula.</p>
{beside(ex1, fig("fig_ch11_count", "Figure 11.2", "Example 1 at the drip chamber: about 8 drops in 15 seconds.",
     "Three lines, each 15 seconds long, with a dot for each drop. Too slow: 5 drops in 15 seconds is 20 drops a minute. Right: 8 drops in 15 seconds is 32 drops a minute, which is close to 31. Too fast: 12 drops in 15 seconds is 48 drops a minute. Below: 31 divided by 4 is 7.75, so look for about 8."))}
<p>To check quickly, count for 15 seconds and multiply by 4 (Figure 11.2). When it is close, count for a full minute.</p>"""

    ex2 = drip_ex(2, "A different drop factor", "Same formula. The package says 20 drops/mL.", "500 mL normal saline IV over 4 hours", 500, 4, "h", 20, 42,
                  "<p>The time is in minutes.</p><p>42 drops a minute is a little less than one drop a second. That can be counted.</p>")
    ex3 = drip_ex(3, "Microdrip tubing", "The package says 60 drops/mL.", "250 mL D5W IV over 5 hours", 250, 5, "h", 60, 50,
                  "<p>250 mL over 5 hours is 50 mL/h. The drip rate is 50 drops/min.</p><p>With 60-drop tubing, drops a minute is always the same number as mL an hour.</p>")
    ex4 = drip_ex(4, "The time is already in minutes", "A small bag that runs for less than an hour.", "an antibiotic in 100 mL IV over 30 minutes", 100, 30, "min", 15, 50,
                  "<p>The time was already in minutes, so there was nothing to fix.</p><p>50 drops a minute can be counted.</p>")
    raw5 = 125 * 10 / 60
    assert shown4(raw5) == "20.8333…" and rnd(raw5, 0) == 21
    ex5 = ex("ex5", 5, "Starting from mL/h", "The order gives the rate. Use the shorter formula.", [
        ("Find", "<p>Rate = 125 mL/h</p><p>Drop factor = 10 drops/mL</p>"),
        ("Plug", keys(["125", "×", "10", "÷", "60"], "20.8333…")),
        ("Round", round_txt(raw5, 21)),
        ("Check", "<p>The ÷ 60 changes “per hour” into “per minute”.</p><p>21 drops a minute can be counted.</p>"),
        ("Answer", give("Set the drip to 21 drops/min.")),
    ], cards=cards2("normal saline IV at 125 mL/h", "10 drops/mL"))
    s4 = f"""<h2>11.4 Worked Examples</h2>
<p>Press the keys as you read.</p>
{ex2}{ex3}{ex4}
<h3>If you already have the hourly rate</h3>
<p>Some orders give the rate, not a volume and a time. There is a shorter formula for that.</p>
{F_R}
{ex5}
{box("clinical-judgment", "Counting the drops", "<ol><li>Hold a watch beside the drip chamber.</li><li>Count the drops for one full minute.</li><li>Turn the roller clamp a little, then count again.</li><li>Repeat until the count matches your answer.</li></ol>")}"""

    assert 1000 / 8 == 125 and 125 * 4 == 500 and 1000 - 600 == 400 and 500 - 400 == 100
    ex6 = ex("ex6", 6, "Is the bag on time?", "It is 1200. The IV started at 0800, and it is ordered at 125 mL/h.", [
        ("What should be in", "<p>4 hours have gone by.</p>" + keys(["125", "×", "4"], "500 mL")),
        ("What is in", "<p>The bag held 1000 mL. 600 mL is left.</p>" + keys(["1000", "−", "600"], "400 mL")),
        ("Compare", keys(["500", "−", "400"], "100 mL")),
        ("Check", "<p>Less went in than the order says, so the drip is too slow.</p>"),
        ("Answer", give("The IV is 100 mL behind.")),
    ], cards=cards2("normal saline 1000 mL IV over 8 hours, by gravity", "15 drops/mL"))
    assert 600 * 15 / 240 == 37.5 and rnd(37.5, 0) == 38 and 600 / 4 == 150 and (150 - 125) / 125 * 100 == 20
    ex7 = ex("ex7", 7, "A new order for what is left", "You call the prescriber. The new order: give the 600 mL that is left by 1600.", [
        ("Find", "<p>Volume left = 600 mL</p><p>Drop factor = 15 drops/mL</p><p>1200 to 1600 is 4 hours: 4 × 60 = 240 minutes</p>"),
        ("Plug", keys(["600", "×", "15", "÷", "240"], "37.5")),
        ("Round", round_txt(37.5, 38)),
        ("Check", "<p>The old drip was 31 drops/min. There is more to give in each hour now, so the new one must be faster. It is.</p>"),
        ("Answer", give("Set the drip to 38 drops/min.")),
    ], cards=cards2("normal saline: give the 600 mL that is left over 4 hours", "15 drops/mL"))
    s5b = f"""<h2>11.5 When the Drip Runs Behind</h2>
<p>A pump keeps its rate. A gravity drip does not. The patient bends an arm, or walks to the bathroom, and the drops slow down. One open textbook says to check a gravity drip every one to two hours, and any time that the tubing is bumped or the patient comes back from another department ({GRAV_CITE}).</p>
<div class="sm-wrap">
{fig("fig_ch11_tape", "Figure 11.3", "Example 6: a strip of tape on the bag shows where the fluid should be.",
     "An IV bag of 1000 mL with a strip of tape down the side. The tape has a time at each level: 0800 at 1000 mL, 1000 at 750 mL, 1200 at 500 mL, 1400 at 250 mL and 1600 at 0. It is 1200. The fluid should be at the 500 mL mark. It is at 600 mL. The part between the two is highlighted: 100 mL behind.")}
<p>At each check, compare two numbers: what <strong>should</strong> be in, and what <strong>is</strong> in.</p>
{sform("What should be in", ["Rate in mL/h × Hours so far = mL"])}
{sform("What is in", ["mL at the start − mL left in the bag = mL"])}
<p>Some nurses put a strip of tape on the bag and write the times on it (Figure 11.3). Then you can see at once if it is late. Write on the tape, not on the bag.</p>
</div>
{ex6}
{box("clinical-safety", "Do not open the clamp to catch up", "<p>A lot of fluid in a short time can harm the patient, above all an older adult, a child, or a person with heart or kidney disease.</p><ol><li><strong>Find out why.</strong> Is the tubing bent, or under the patient? Is the clamp partly closed? Is the bag too low?</li><li><strong>Look at the IV site.</strong> Is it swollen, cool, red or sore? Stop the IV. It needs a new site.</li><li><strong>Is the site fine?</strong> Fix the cause. Set the drip back to the rate that was ordered.</li><li><strong>Call the prescriber</strong> if the IV is far behind. Say how many mL, and for how long. A faster rate needs an order, unless your agency’s policy allows a small change.</li></ol>")}
<h3>If you get a new order</h3>
<p>Start again with what is left: the mL left in the bag, and the minutes left.</p>
{ex7}
<p>How much faster is that? 600 mL over 4 hours is 150 mL/h. The old rate was 125 mL/h. Some policies and some tests ask for the change in percent (%):</p>
{keys(["150", "−", "125"], "25")}
{keys(["÷", "125", "×", "100"], "20", start="25")}
<p>The new rate is 20% faster.</p>
{box("nursing-alert", "Too fast is worse", "<p>Is <strong>more</strong> in than there should be? Slow the drip to the ordered rate first. Then look at the patient. Are they short of breath? Is there a new cough, or swelling? Check the vital signs, listen to the lungs, and call the prescriber.</p><p>If the patient is <strong>short of breath</strong>, get help right away. Help them sit up, slow the drip as far as your policy allows, and stay with them.</p>")}"""

    s5 = f"""<h2>11.6 Survival Checks</h2>
<p>Ask these five questions every time.</p>
{checks([
    ("Is it the drop factor on this package?", ["10, 15, 20 or 60. Read it. Do not assume."]),
    ("Is the time in minutes?", ["Hours × 60 = minutes. If you leave the time in hours, the answer is 60 times too big."]),
    ("Can it be counted?", ["More than one drop a second is hard to count. If your answer is much faster than that, recheck the drop factor and the time.",
                           "If the math is right, check two more things: that it is the right tubing, and whether a pump is needed."]),
    ("Is it a whole number?", ["You cannot count part of a drop. Round to a whole number."]),
    ("Have you counted it again?", ["A gravity drip changes when the patient moves, or when the bag gets lower. Count it again as often as your agency’s policy says."]),
])}
{box("clinical-safety", "Gravity is not for everything", "<p>Many medications must run on a pump so the rate cannot drift. Follow your agency’s policy on which infusions may run by gravity.</p>")}"""

    tool = """<h2>11.7 Drip It</h2>
<p>Type the volume and the time. Pick the drop factor from the package. The tool shows the keys to press and the drip rate.</p>
<p class="note">This is a practice tool for learning. Do not use it for patient care.</p>
<form class="plug" id="dripit" novalidate aria-label="Drip It practice tool">
<div class="row"><label for="dV">Volume<small>From the order</small></label>
<input id="dV" type="text" inputmode="decimal" autocomplete="off"><span class="u">mL</span></div>
<div class="row"><label for="dT">Time<small>From the order</small></label>
<input id="dT" type="text" inputmode="decimal" autocomplete="off"><select id="dTu" aria-label="Unit of time"><option value="h">hours</option><option value="min">minutes</option></select></div>
<div class="row one"><label for="dF">Drop factor<small>From the tubing package</small></label>
<select id="dF"><option value="10">10 drops/mL</option><option value="15" selected>15 drops/mL</option><option value="20">20 drops/mL</option><option value="60">60 drops/mL (microdrip)</option></select></div>
<div class="qactions"><button class="btn" type="submit">Drip it</button><button class="btn alt" type="button" id="dClear">Clear</button></div>
<div class="out" aria-live="polite"></div>
</form>
<h3>Numbers to try</h3>
<ul>
<li>1000 mL over 8 hours, 15 drops/mL.</li>
<li>500 mL over 4 hours, 20 drops/mL. Watch the rounding.</li>
<li>250 mL over 5 hours, 60 drops/mL. What do you notice?</li>
<li>To start from mL/h: type the rate as the volume, and 1 hour as the time.</li>
</ul>"""

    summary = f"""<h2>Survival Card</h2>
<p>The whole chapter on one screen. Take a screenshot.</p>
<div class="sm-card2">
<h3>The formulas</h3>
{F_D}
{F_R}
<h3>Remember</h3>
<ul><li>The drop factor is on the tubing package: 10, 15, 20 or 60 drops/mL.</li><li>With 60-drop tubing, drops a minute is the same number as mL an hour.</li><li>On time? mL/h × hours so far = what should be in. Behind? Find out why. Do not open the clamp to catch up.</li></ul>
<h3>The five survival checks</h3>
<ol><li>Is it the drop factor on this package?</li><li>Is the time in minutes?</li><li>Can it be counted?</li><li>Is it a whole number?</li><li>Have you counted it again?</li></ol>
<h3>Red flags</h3>
<ul><li>A gravity drip much faster than one drop a second.</li></ul>
<p class="sm-say">A red flag means: Stop. Recheck. Ask.</p>
</div>
{next_row(N)}"""

    practice = """<p>Use your calculator. Change litres to mL and hours to minutes first. Round drip rates to a whole number. Every question shows the full solution.</p>
<p>Questions 11 and 12 are about catching a wrong answer.</p>"""


    terms = [
        {"t": "gravity infusion", "d": "An IV that runs from a hanging bag without a pump. The rate is set with the roller clamp."},
        {"t": "drip chamber", "d": "The clear chamber below the IV bag where you can see and count the drops."},
        {"t": "roller clamp", "d": "The wheel on IV tubing that is turned to make the drip faster or slower."},
        {"t": "drop factor", "d": "The number of drops that make 1 mL for a given tubing. It is printed on the tubing package."},
        {"t": "macrodrip tubing", "d": "Tubing with big drops: 10, 15 or 20 drops/mL. Used for most adult infusions."},
        {"t": "microdrip tubing", "d": "Tubing with tiny drops: 60 drops/mL. Used for slow rates and small volumes."},
        {"t": "time tape", "d": "A strip of tape on an IV bag, marked with the times. It shows where the fluid should be at each hour."},
        {"t": "drops per minute", "d": "The rate of a gravity infusion. Also written gtt/min."},
        {"t": "gtt", "d": "A short form for drops."},
        {"t": "normal saline", "d": "A common IV fluid: 0.9% sodium chloride in water."},
    ]
    pages = [
        ("s11-1", "11.1 When There Is No Pump", "text", s1),
        ("s11-2", "11.2 The Drop Factor", "text", s2),
        ("s11-3", "11.3 Find, Plug, Check", "text", s3),
        ("s11-4", "11.4 Worked Examples", "text", s4),
        ("s11-5", "11.5 When the Drip Runs Behind", "text", s5b),
        ("s11-6", "11.6 Survival Checks", "text", s5),
        ("drip-it", "11.7 Drip It", "text", tool),
        ("summary", "Survival Card", "text", summary),
        ("practice", "Practice Questions", "questions", practice),
    ]
    doc = shell.chapter(N, "Chapter 11 of Survival Math: A Canadian Open Text. Gravity drip rates: volume in mL × drop factor ÷ time in minutes = drops per minute.",
                        ["When an IV runs by gravity, there is no pump to set. You count drops.",
                         "This chapter gives you the formula for drops per minute, and a shorter one for when you already have mL/h. It also shows you what to do when a drip runs behind."],
                        pages, bank, terms, outcomes=outcomes, tool={"id": "drip-it", "label": "Drip It"}, search_hint="e.g. drop factor, microdrip")
    return FILES[N], doc, bank
