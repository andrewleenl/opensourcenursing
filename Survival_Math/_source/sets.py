"""The extra practice: a second set for each chapter, the cases, a mixed review after each part,
and Form B of the Survival Test. extend() adds them to a chapter as question pages.

Every answer is worked out by the code and compared with the expected answer (the number after the
label), so a changed number stops the build. check_fresh.py checks that no question reuses the
numbers of a worked example or of another question.
"""
from lib import *


class More:
    """Question builders on one chapter's bank. Each one writes the full solution."""

    def __init__(self, bank, tag="Core"):
        self.b, self.tag, self._lead, self.review = bank, tag, "", ""

    # a case: the chart, order and label cards shown above the next question
    def lead(self, title, chart, cards, note=""):
        rows = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in chart)
        self._lead = (f'<h3>{title}</h3>{f"<p>{note}</p>" if note else ""}'
                      f'<div class="tbl"><table><caption>From the chart</caption><tbody>{rows}</tbody></table></div>'
                      + "".join(f'<div class="sm-pair">{card(*c[0])}{card(*c[1])}</div>' if len(c) == 2 else f'<div class="sm-one">{card(*c[0])}</div>' for c in cards))

    def _done(self):
        q = self.b.q[-1]
        q["tag"] = self.tag
        if self._lead:
            q["lead"], self._lead = self._lead, ""
        if self.review:
            r = re.sub(r"\d+", lambda m: ch_link(int(m.group(0)), m.group(0)), self.review)
            q["rat"] += f'<p class="note">Review Chapter{"s" if " " in self.review else ""} {r}.</p>' if q.get("type") == "num" else f' Review Chapter{"s" if " " in self.review else ""} {r}.'
        return q

    def num(self, stem, ans, unit, find, plug, check, value=None, rnd_note="", raw=None, fix="", verb=None, slips=None, fix_first=False):
        """value: the answer worked out by Python. It must equal ans. slips: wrong answers that slips.py cannot find by itself."""
        assert value is None or abs(value - ans) < 1e-9, (stem, ans, value)
        two = [f"<p><b>Find:</b> {find}</p>" if find else "", f"<p><b>Fix:</b> {fix}</p>" if fix else ""]   # fix_first: Find lists the number that Fix makes
        rat = "".join(two[::-1] if fix_first else two) + (f"<p><b>Plug:</b> {plug}</p>" if plug else "") + \
              (f"<p><b>Round:</b> {rnd_note}</p>" if rnd_note else "") + (f"<p><b>Check:</b> {check}</p>" if check else "")
        u = unit.replace("(s)", "" if ans <= 1 else "s")
        rat += f"<p><b>{verb or big(ans) + ' ' + u + '.'}</b></p>"
        self.b.num(stem, ans, unit, rat, raw=raw)
        if slips:
            self.b.q[-1]["slips"] = slips
        return self._done()

    def mc(self, stem, opts, ans, rat):
        self.b.mc(stem, opts, ans, rat)
        return self._done()

    # -- one-line builders
    def conv(self, stem, v, a, b, expect):
        import ch02
        ans, rat = ch02.conv_rat(v, a, b)
        assert abs(ans - expect) < 1e-9, (stem, ans)
        self.b.num(stem, ans, b, rat)
        self._done()

    def lb(self, lb, expect, who="A patient"):
        raw = lb / 2.2
        ans = lb_to_kg(lb)
        rn = "" if abs(raw - ans) < 1e-9 else f"a weight changed from pounds keeps one decimal place. The next digit is {next_digit(raw, 1)}, so {'round up' if next_digit(raw, 1) >= 5 else 'do not change the last digit you keep'}."
        self.num(f"{who} weighs <strong>{fmt(lb)} lb</strong>. What is the weight in kg?", expect, "kg", f"{fmt(lb)} lb.", f"{fmt(lb)} ÷ 2.2 = {shown4(raw)}",
                 "the kg number is a little less than half of the lb number.", ans, rn, raw)

    def tab(self, order, label, D, Du, H, Hu, expect, what="tablet", check=""):
        d2, fix = D, ""
        if Du != Hu:
            op, fac = CONV[(Du, Hu)]
            d2 = round(D * fac if op == "×" else D / fac, 9)
            fix = f"the units do not match. {fmt(D)} {Du} {op} {fac} = {fmt(d2)} {Hu}."
        v = d2 / H
        assert abs(v * 2 - round(v * 2)) < 1e-9
        self.num(f"Order: <strong>{order}</strong>. Label: <strong>{label}</strong>. How many {what}s will you give for one dose?", expect, f"{what}(s)",
                 f"D = {fmt(D)} {Du}, H = {fmt(H)} {Hu}, Q = 1 {what}.", f"{fmt(d2)} ÷ {fmt(H)} × 1 = {fmt(v)}",
                 check or ("D is bigger than H, so the answer is more than 1." if v > 1 else "D is smaller than H, so the answer is less than 1. The tablet is scored." if v < 1 else "D and H are the same, so the answer is 1."),
                 v, fix=fix, verb=f"Give {fmt(expect)} {what}{'' if expect <= 1 else 's'}.")

    def liq(self, order, label, D, Du, H, Hu, Q, expect, check, ask="How many mL will you give?", **k):
        liquid_q(self.b, order, label, D, Du, H, Hu, Q, expect, check, ask, **k)
        return self._done()

    def liq_from(self, stem, D, Du, H, Hu, Q, expect, check, say=None):
        """A liquid step inside a case: D is an earlier answer."""
        r = dhq(D, Du, H, Hu, Q)
        fix = ""
        if r["conv"]:
            op, fac, d2 = r["conv"]
            fix = f"the units do not match. {fmt(D)} {Du} {op} {fac} = {fmt(d2)} {Hu}."
        self.num(stem, expect, "mL", f"D = {big(D)} {Du}, H = {big(H)} {Hu}, Q = {fmt(Q)} mL.", f"{fmt(r['d2'])} ÷ {fmt(H)} × {fmt(Q)} = {r['shown']}",
                 check, r["ans"], round_line(r), r["raw"], fix, say or f"Give {fmt(expect)} mL.")

    def wt(self, stem, kg, per, unit, expect, n=1, lb=None, check="", ask="What is one dose in"):
        fix = ""
        if lb:
            assert lb_to_kg(lb) == kg
            fix = f"{fmt(lb)} lb ÷ 2.2 = {shown4(lb / 2.2)} kg" + ("." if abs(lb / 2.2 - kg) < 1e-9 else f", which rounds to {fmt(kg)} kg.")
        v = round(kg * per / n, 9)
        self.num(f"{stem} {ask} {unit}?", expect, unit, f"weight = {fmt(kg)} kg, dose per kg = {fmt(per)} {unit}" + (f" for the whole day, doses in a day = {n}." if n > 1 else "."),
                 f"{fmt(kg)} × {fmt(per)}{f' ÷ {n}' if n > 1 else ''} = {fmt(v)}", check or ("the order says /day, so the daily amount was divided." if n > 1 else "the weight is in kg, and the order is for each dose."), v, fix=fix, fix_first=True)

    def pump(self, what, ml, expect, h=None, minutes=None, fix="", stem=None):
        raw = ml / h if h else ml / minutes * 60
        ans, rl = pump_round(raw)
        t = f"{fmt(h)} hours" if h else f"{fmt(minutes)} minutes"
        self.num(stem or f"Order: <strong>{what}</strong>. What rate will you set on the pump, in mL/h?", expect, "mL/h", f"volume = {fmt(ml)} mL, time = {t}.",
                 f"{fmt(ml)} ÷ {fmt(h)} = {shown4(raw)}" if h else f"the time is in minutes, so finish with × 60: {fmt(ml)} ÷ {fmt(minutes)} × 60 = {shown4(raw)}",
                 f"backwards: {fmt(ans)} mL/h × {fmt(h)} hours = {fmt(ans * h)} mL{'' if not rl else ', very close to the order because the rate was rounded'}." if h else
                 ("the time is less than 1 hour, so the rate is bigger than the volume." if minutes < 60 else "the time is more than 1 hour, so the rate is smaller than the volume."),
                 ans, rl, raw, fix, f"Set the pump to {fmt(ans)} mL/h.", fix_first=True)

    def drip(self, what, ml, df, expect, minutes=None, fix="", rate=False, who=""):
        raw = ml * df / (60 if rate else minutes)
        ans, _ = pump_round(raw)
        nd = next_digit(raw, 0)
        rl = "" if abs(raw - ans) < 1e-9 else f"a drip rate is a whole number. The next digit is {nd}, so {'round up' if nd >= 5 else 'do not change the last digit you keep'}."
        self.num(f"{who}Order: <strong>{what}</strong>. Tubing: <strong>{df} drops/mL</strong>. What is the drip rate in drops/min?", expect, "drops/min",
                 (f"rate = {fmt(ml)} mL/h" if rate else f"volume = {fmt(ml)} mL") + f", drop factor = {df}" + ("." if rate else f", time = {fmt(minutes)} minutes."),
                 f"{fmt(ml)} × {df} ÷ {60 if rate else fmt(minutes)} = {shown4(raw)}", "the order gave the rate, so the shorter formula fits: mL/h × drop factor ÷ 60." if rate else "the time is in minutes, and the drop factor came from the package.", ans, rl, raw, fix, fix_first=True)

    def inf(self, order, bag, d, du, per, b, bu, ml, expect, first="", wtxt="", stem=None):
        import ch13
        r = ch13.solve(d, du, per, b, bu, ml)
        pw = "hour" if per == "h" else "minute"
        fix = f"the units do not match. {fmt(d)} {du} {r['conv'][0]} {r['conv'][1]} = {fmt(r['d2'])} {bu}." if r["conv"] else ""
        back = r["ans"] / ml * b / (60 if per == "min" else 1)
        self.num(stem or f"{wtxt}Order: <strong>{order}</strong>. Bag: <strong>{bag}</strong>. What rate will you set on the pump, in mL/h?", expect, "mL/h",
                 (first.rstrip(". ") + f" each {pw}, " if first.startswith("D = ") else f"{first}D = {big(d)} {du} each {pw}, ") + f"H = {big(b)} {bu}, Q = {fmt(ml)} mL.",
                 f"{fmt(r['d2'])} ÷ {fmt(b)} × {fmt(ml)}{' × 60' if per == 'min' else ''} = {shown4(r['raw'])}",
                 f"backwards: {fmt(r['ans'])} ÷ {fmt(ml)} × {fmt(b)}{' ÷ 60' if per == 'min' else ''} = {shown4(back)} {bu} each {pw}. " + ("That is close to the order, because the rate was rounded." if r["rl"] else "That matches the order."),
                 r["ans"], r["rl"], r["raw"], fix, f"Set the pump to {fmt(r['ans'])} mL/h.")


    def ins(self, drug, meal, when, bg, expect):
        import ch12
        u, row = ch12.correction(bg)
        self.num(f"Order: <strong>{drug} {meal} units subcut with {when}, plus correction insulin by the scale</strong> (Table 12.2). The blood glucose is <strong>{fmt(bg) if bg % 1 else str(int(bg)) + '.0'} mmol/L</strong>. How many units will you give in total?", expect, "units",
                 f"mealtime dose = {meal} units. {bg} mmol/L is in the row “{row}”, so the correction is {u} units.", f"{meal} + {u} = {meal + u}", "both are the same insulin at the same time, so they go in one injection.", meal + u, verb=f"Give {meal + u} units.")


INTRO2 = "<p>New numbers, the same math. Do this set on another day. Every question shows the full solution.</p>"
CASE_INTRO = ("<p>These cases are built like real work: a chart, an order and a label, with more numbers than you need. "
              "Find the ones that matter and ignore the rest. Each question uses the answer to the one before it. Every question shows the full solution.</p>")


# =================================================================== second sets
def set1(m):
    n = lambda what, v, dp, unit, ans: m.num(f"{what} Your calculator shows <strong>{v} {unit}</strong>. What do you round it to?", ans, unit, f"{v} {unit}. Keep {['no', 'one', 'two'][dp]} decimal place{'' if dp == 1 else 's'}.", "",
        f"the next digit is {f'{v:.4f}'.split('.')[1][dp]}, so {'round up' if int(f'{v:.4f}'.split('.')[1][dp]) >= 5 else 'do not change the last digit you keep'}.{' 7.96 rounds to 8.0. Write 8, with no zero at the end.' if v == 7.96 else ''}", rnd(v, dp), raw=v)
    n("You are drawing up a liquid dose.", 3.68, 1, "mL", 3.7)
    n("You are drawing up an injection.", 0.584, 2, "mL", 0.58)
    n("You are setting an IV pump.", 142.86, 0, "mL/h", 143)
    n("You are counting a gravity drip.", 27.49, 0, "drops/min", 27)
    n("You changed a weight from pounds.", 61.36, 1, "kg", 61.4)
    n("You are drawing up a liquid dose.", 7.96, 1, "mL", 8)
    m.mc("A newborn’s chart says <strong>3.15 kg</strong>. The order is by weight. Which weight do you type?", ["3 kg", "3.1 kg", "3.15 kg", "3.2 kg"], "c",
         "<strong>C is correct.</strong> A weight charted in kg is used exactly as it is. The one-decimal rule is only for a weight you changed from pounds. <strong>A, B and D are incorrect:</strong> each one rounds a baby’s weight, and the dose moves with it.")
    m.mc("Which order is written safely?", ["digoxin .25 mg PO daily", "morphine 2.0 mg subcut now", "levothyroxine 88 µg PO daily", "warfarin 4 mg PO daily"], "d",
         "<strong>D is correct.</strong> It has no zero at the end, a safe unit, and the word daily. <strong>A is incorrect:</strong> .25 needs a zero in front. <strong>B is incorrect:</strong> 2.0 can be read as 20. <strong>C is incorrect:</strong> write mcg, because µg can be read as mg.")
    m.mc("You type a calculation twice. The first answer is 4.2 and the second is 42. What do you do?", ["Use 4.2, because a smaller dose is safer.", "Clear the calculator and start again from the formula.", "Use the second answer, because you were more careful.", "Give a dose halfway between the two answers."], "b",
         "<strong>B is correct.</strong> The two answers do not match, so at least one has a typing mistake. You cannot tell which one. Start again from the formula. <strong>A, C and D are incorrect:</strong> each one is a guess.")
    m.mc("A formula says <strong>90 ÷ 40 × 3</strong>. Which keys do you press?", ["90 ÷ 40 × 3 =", "40 ÷ 90 × 3 =", "90 ÷ 40 = then round, then × 3 =", "90 × 40 ÷ 3 ="], "a",
         "<strong>A is correct.</strong> Type left to right, and press = once at the end: 6.75. <strong>B is incorrect:</strong> the first two numbers are swapped. <strong>C is incorrect:</strong> it rounds in the middle. <strong>D is incorrect:</strong> the signs are swapped.")


def set2(m):
    m.conv("The order is for 0.75 g. The label is in mg. Change <strong>0.75 g</strong> to mg.", 0.75, "g", "mg", 750)
    m.conv("The order is for 62.5 mcg. The label is in mg. Change <strong>62.5 mcg</strong> to mg.", 62.5, "mcg", "mg", 0.0625)
    m.conv("The order is for 0.15 mg. The label is in mcg. Change <strong>0.15 mg</strong> to mcg.", 0.15, "mg", "mcg", 150)
    m.conv("A patient has a fluid limit of 1.2 L. Change <strong>1.2 L</strong> to mL.", 1.2, "L", "mL", 1200)
    m.conv("The order is for 1250 mg. The label is in g. Change <strong>1250 mg</strong> to g.", 1250, "mg", "g", 1.25)
    m.conv("Change <strong>0.0004 g</strong> to mcg. Go one step at a time.", 0.0004, "g", "mcg", 400)
    m.conv("A baby weighs 4120 g. The order is by kg. Change <strong>4120 g</strong> to kg.", 4120, "g", "kg", 4.12)
    m.lb(132, 60)
    m.lb(207, 94.1)
    m.num("An infusion runs for <strong>3.75 hours</strong>. How many minutes is that?", 225, "minutes", "3.75 hours.", "3.75 × 60 = 225", "minutes are smaller, so the number gets bigger.", 3.75 * 60)
    m.mc("A patient weighs <strong>75 kg</strong>. A classmate writes <strong>165 kg</strong> in the chart. What went wrong?", ["They changed kg to g.", "They wrote pounds and called them kg.", "They divided by 2.2 by mistake.", "They rounded too early."], "b",
         "<strong>B is correct.</strong> 165 is 75 kg in pounds. A weight-based dose would be more than double. <strong>A is incorrect:</strong> 75 kg is 75\u00a0000 g. <strong>C is incorrect:</strong> 75 ÷ 2.2 is 34.1. <strong>D is incorrect:</strong> rounding makes a small change, not this one.")


def set3(m):
    o, l = "penicillin V 300 mg PO three times a day for 10 days", "cephalexin oral suspension 250 mg/5 mL · 150 mL bottle"
    m.num(f"Order: <strong>{o}</strong>. What is the dose ordered (D)?", 300, "mg", "D is the number and unit right after the drug name.", "", "three times a day is how often. 10 is how many days.", 300)
    m.num("Label: <strong>carvedilol 6.25 mg tablets · 60 tablets</strong>. What is the dose on hand (H)?", 6.25, "mg", "the strength is 6.25 mg in 1 tablet.", "", "60 is how many tablets are in the bottle.", 6.25)
    m.num(f"Label: <strong>{l}</strong>. What is the quantity (Q)?", 5, "mL", "the strength is 250 mg in 5 mL. H comes in 5 mL.", "", "150 mL is the size of the bottle. It is not part of the strength.", 5)
    m.num("Bag label: <strong>heparin 25\u00a0000 units in 250 mL</strong>. What is the quantity (Q)?", 250, "mL", "the strength is 25\u00a0000 units in 250 mL.", "", "Q is the volume that H comes in. It is the same rule as for a bottle.", 250)
    m.num("Label: <strong>labetalol 5 mg/mL · 20 mL vial</strong>. How many mg are in the whole vial?", 100, "mg", "5 mg in each mL, and 20 mL in the vial.", "5 × 20 = 100", "H is still 5 mg and Q is still 1 mL.", 5 * 20)
    m.num("A bag label reads <strong>D10W</strong>, which is 10% dextrose in water. How many grams of dextrose are in 100 mL?", 10, "g", "a percent means grams in 100 mL.", "", "D5W has 5 g in 100 mL, so D10W has twice as much.", 10)
    m.mc("It is <strong>March 12, 2027</strong>. The label says <strong>EXP 2027-03</strong>. What does that mean?", ["The medication expired on March 1, 2027.", "The medication expired at the end of February 2027.", "The medication is in date until the end of March 2027.", "The medication is in date until March 2028."], "c",
         "<strong>C is correct.</strong> An expiry date with only a year and a month means the last day of that month. <strong>A and B are incorrect:</strong> the date is the end of the month, not the start. <strong>D is incorrect:</strong> the first four digits are the year.")
    m.mc("An order reads <strong>ramipril PO daily</strong>. Which part is missing?", ["The dose", "The route", "The drug", "The frequency"], "a", "<strong>A is correct.</strong> There is no number and unit after the drug name, so there is no D. Ask the prescriber. <strong>B, C and D are incorrect:</strong> PO, ramipril and daily are all there.")
    m.mc("The order is for <strong>bupropion XL 150 mg PO daily</strong>. The label says <strong>bupropion SR 150 mg tablets</strong>. What do you do?", ["Give it. The drug and the dose both match.", "Give it, but crush it so it works faster.", "Give half now and half tonight.", "Do not give it. Ask pharmacy for the ordered form."], "d",
         "<strong>D is correct.</strong> XL and SR release the drug at different speeds. The form is part of the match. <strong>A is incorrect:</strong> a matching number is not enough. <strong>B is incorrect:</strong> crushing a long-acting tablet can release the whole dose at once. <strong>C is incorrect:</strong> a nurse cannot change the order.")
    m.mc("A vial says <strong>hydromorphone 10 mg/mL</strong>. The one you used yesterday was 2 mg/mL. What matters most?", ["It is the same drug, so give the same number of mL as yesterday.", "Read H from this vial. It is five times stronger than yesterday’s.", "Use a strength halfway between the two, to be safe.", "Look at the size of the vial, because that decides the dose."], "b",
         "<strong>B is correct.</strong> 10 ÷ 2 = 5. The same volume would be five times the dose. <strong>A is incorrect:</strong> that is how an overdose happens. <strong>C is incorrect:</strong> only the strength in your hand counts. <strong>D is incorrect:</strong> the size is not part of the strength.")
    m.num("Label: <strong>magnesium sulfate 50%</strong>. How many mg are in each mL?", 500, "mg", "50% is 50 g in 100 mL.", "50 × 10 = 500", "the long way: 50 g is 50 000 mg, and 50000 ÷ 100 = 500.", 50 * 10,
          slips=[[50, "that is the percent. Multiply it by 10 to get mg in each mL."], [5, "you divided by 10. Multiply."]])
    m.num("A patient got <strong>30 mL</strong> of <strong>D50W</strong> (dextrose 50% in water). How many grams of dextrose is that?", 15, "g", "50% is 50 g in 100 mL. The patient got 30 mL.", "50 ÷ 100 × 30 = 15", "30 mL is less than half of 100 mL, so it is less than half of 50 g.", 50 / 100 * 30)
    m.mc("The order is <strong>epinephrine 0.5 mg IM now</strong>. You find two kinds: <strong>1 mg/mL (1:1000)</strong> and <strong>0.1 mg/mL (1:10 000)</strong>. A classmate says they are the same drug, so either is fine. What is true?", ["1:10 000 is stronger, because the number is bigger.", "They are the same strength, written in two ways.", "1:1000 is ten times stronger, so the mL are not the same.", "1:1000 is already diluted, so it is safer."], "c",
         "<strong>C is correct.</strong> 1 ÷ 0.1 = 10. The 1 mg/mL is the strength for IM: 0.5 mg is 0.5 mL. The other one is made for IV use. You would need 5 mL of it, which is too much for one IM site. <strong>A is incorrect:</strong> a bigger second number means a weaker drug. <strong>B is incorrect:</strong> 1 mg/mL and 0.1 mg/mL are not the same. <strong>D is incorrect:</strong> a ratio is a strength. It does not mean that someone has diluted the drug.")


def set4(m):
    t = m.tab
    t("bisoprolol 10 mg PO daily", "bisoprolol 5 mg tablets", 10, "mg", 5, "mg", 2)
    t("spironolactone 12.5 mg PO daily", "spironolactone 25 mg scored tablets · 100 tablets", 12.5, "mg", 25, "mg", 0.5)
    t("prednisone 15 mg PO daily for 5 days", "prednisone 5 mg tablets", 15, "mg", 5, "mg", 3)
    t("ciprofloxacin 0.75 g PO twice a day", "ciprofloxacin 250 mg tablets", 0.75, "g", 250, "mg", 3)
    t("levothyroxine 0.175 mg PO daily", "levothyroxine 175 mcg tablets", 0.175, "mg", 175, "mcg", 1)
    t("trazodone 150 mg PO at bedtime", "trazodone 100 mg scored tablets", 150, "mg", 100, "mg", 1.5)
    t("doxycycline 200 mg PO now", "doxycycline 100 mg capsules", 200, "mg", 100, "mg", 2, "capsule")
    t("clonidine 0.2 mg PO twice a day", "clonidine 100 mcg tablets", 0.2, "mg", 100, "mcg", 2)
    assert 80 / 10 == 8
    m.mc("Order: <strong>atorvastatin 80 mg PO daily</strong>. The only strength on the unit is <strong>atorvastatin 10 mg tablets</strong>. Your answer is 8 tablets. What do you do?", ["Give all 8 tablets, because the math is right.", "Give 3 tablets, the most this book allows.", "Recheck, then ask pharmacy for a stronger tablet.", "Hold the dose, and chart that it was refused."], "c",
         "<strong>C is correct.</strong> 80 ÷ 10 × 1 = 8. The math is right, but more than 3 tablets is a red flag. Recheck the order and the label. Then ask pharmacy: an 80 mg tablet is made. <strong>A is incorrect:</strong> it skips the red flag. <strong>B is incorrect:</strong> that is only 30 mg. <strong>D is incorrect:</strong> the patient did not refuse it.")
    m.mc("Order: <strong>nifedipine extended-release 30 mg PO daily</strong>. Label: <strong>nifedipine extended-release 60 mg tablets</strong>. Your answer is 0.5. What do you do?", ["Leave it whole. Ask pharmacy for a 30 mg tablet.", "Split it in half with a clean pill cutter.", "Crush it, and give half of the powder in food.", "Give one whole tablet every second day instead."], "a",
         "<strong>A is correct.</strong> An extended-release tablet must not be split or crushed unless the label or pharmacy says so. <strong>B and C are incorrect:</strong> either one can release the drug all at once. <strong>D is incorrect:</strong> it changes the order.")
    assert 800 / 400 * 5 * 7 == 70 and 10 / 5 * 5 + 5 / 5 * 4 == 14 and 36 - 2 - 2 == 32
    m.num("Order: <strong>acyclovir 800 mg PO five times a day for 7 days</strong>. Label: <strong>acyclovir 400 mg tablets</strong>. How many tablets does the patient need for the whole order?", 70, "tablets",
          "D = 800 mg, H = 400 mg, 5 doses a day, 7 days.", "one dose: 800 ÷ 400 × 1 = 2 tablets. All doses: 2 × 5 × 7 = 70", "2 tablets, 5 times a day, is 10 a day. 7 days of 10 is 70.", 70)
    m.num("Order: <strong>prednisone 10 mg PO daily for 5 days, then 5 mg PO daily for 4 days, then stop</strong>. Label: <strong>prednisone 5 mg tablets</strong>. How many tablets does the patient need for the whole order?", 14, "tablets",
          "two steps. 10 mg is 2 tablets a day. 5 mg is 1 tablet a day.", "2 × 5 = 10. 1 × 4 = 4. Add them: 10 + 4 = 14", "two steps in the order, two numbers in the sum.", 14)
    m.num("A patient takes <strong>1.5 tablets twice a day</strong>. There are <strong>40 tablets</strong> in the bottle. How many <strong>full days</strong> will the bottle last?", 13, "days",
          "tablets = 40, each day = 1.5 × 2 = 3 tablets.", f"40 ÷ 3 = {shown4(40 / 3)}", "count only full days, so drop the part day. 13 × 3 = 39 tablets. One is left.", int(40 / 3))
    m.mc("At 1900 the count sheet says <strong>36 oxycodone tablets</strong>. In the night you sign out 2 tablets, and later 2 more. At shift change you and the day nurse count <strong>31 tablets</strong>. What do you do?", ["Count again together. If it is still 31, tell the nurse in charge.", "Write 31 on the sheet, so that the sheet and the drawer match.", "Write 32 on the sheet, because the subtraction gives 32 tablets.", "Go home, and let the day nurse look for the tablet that is missing."], "a",
         "<strong>A is correct.</strong> 36 − 2 − 2 = 32, and you counted 31. One tablet is missing. Count again, then report it right away, as your agency’s policy says. <strong>B is incorrect:</strong> it hides the missing tablet. <strong>C is incorrect:</strong> the math is right, but it is not what is in the drawer. <strong>D is incorrect:</strong> the count is not finished until it matches or someone in charge knows.")
    assert 60 / 20 == 3 and int(200 / 12) == 16
    m.num("Order: <strong>ipratropium 60 mcg inhaled every 6 hours</strong>. Label: <strong>ipratropium 20 mcg in each puff · 200 puffs</strong>. How many puffs will you give for one dose?", 3, "puffs",
          "D = 60 mcg, H = 20 mcg, Q = 1 puff.", "60 ÷ 20 × 1 = 3", "D is bigger than H, so the answer is more than 1. The 200 is how many puffs are in the inhaler. It is not used.", 3, verb="Give 3 puffs.")
    m.num("A patient takes <strong>3 puffs four times a day</strong>. A new inhaler holds <strong>200 puffs</strong>. How many <strong>full days</strong> will it last?", 16, "days",
          "puffs = 200, each day = 3 × 4 = 12 puffs.", f"200 ÷ 12 = {shown4(200 / 12)}", "count only full days, so drop the part day. 16 × 12 = 192 puffs. Eight are left, and the next day needs 12.", int(200 / 12))
    m.mc("Order: <strong>fentanyl patch 25 mcg/h, change every 72 hours</strong>. The unit has only <strong>50 mcg/h</strong> patches. Your answer is 0.5 patch. What do you do?", ["Cut a patch in half, and throw the other half away.", "Ask pharmacy for a 25 mcg/h patch. Do not cut this one.", "Put the whole patch on, and take it off after 36 hours.", "Put the whole patch on, but cover half of it with tape."], "b",
         "<strong>B is correct.</strong> 25 ÷ 50 × 1 = 0.5. The math is right, but you cannot give half a patch. A 25 mcg/h patch is made. <strong>A is incorrect:</strong> a cut patch can let the drug out too fast. <strong>C and D are incorrect:</strong> the whole patch still gives up to 50 mcg every hour, twice the order.")
    assert 50 + 25 == 75
    m.mc("Order: <strong>levothyroxine 75 mcg PO daily</strong>. The drawer has <strong>25 mcg, 50 mcg and 100 mcg tablets</strong>. Which choice gives the right dose with the <strong>fewest</strong> tablets, and splits nothing?", ["One 50 mcg tablet and one 25 mcg tablet", "Three 25 mcg tablets", "Half of a 100 mcg tablet and one 25 mcg tablet", "One 100 mcg tablet, the closest to the order"], "a",
         "<strong>A is correct.</strong> 50 + 25 = 75 mcg, with 2 whole tablets. <strong>B is incorrect:</strong> 25 × 3 = 75 mcg is the right dose, but it takes 3 tablets. <strong>C is incorrect:</strong> the dose is right, but a tablet has to be split. <strong>D is incorrect:</strong> close is not the dose. 100 mcg is 25 mcg too much.")


def set5(m):
    q = m.liq
    q("cefuroxime 250 mg PO twice a day", "cefuroxime oral suspension 125 mg/5 mL · 100 mL bottle", 250, "mg", 125, "mg", 5, 10, "D is twice H, so the answer is twice 5 mL.")
    q("nystatin 500\u00a0000 units PO four times a day", "nystatin oral suspension 100\u00a0000 units/mL", 500000, "units", 100000, "units", 1, 5, "Type the large numbers with no space. Units match units.")
    q("fluoxetine 30 mg PO daily", "fluoxetine oral solution 20 mg/5 mL", 30, "mg", 20, "mg", 5, 7.5, "D is bigger than H, so the answer is more than 5 mL. In a 10 mL oral syringe marked every 0.2 mL, 7.5 is halfway between 7.4 and 7.6.")
    q("carbamazepine 180 mg PO twice a day", "carbamazepine oral suspension 100 mg/5 mL · 450 mL bottle", 180, "mg", 100, "mg", 5, 9, "D is bigger than H, so the answer is more than 5 mL. The 450 mL is not used.")
    q("acetaminophen 180 mg PO every 6 hours as needed for fever", "acetaminophen oral suspension 160 mg/5 mL", 180, "mg", 160, "mg", 5, 5.6, "D is a little bigger than H, so the answer is a little more than 5 mL.")
    q("ferrous sulfate, dosed as iron 40 mg PO daily", "iron 15 mg/mL drops · 50 mL bottle", 40, "mg", 15, "mg", 1, 2.7, "D is bigger than H, so the answer is more than 1 mL. A 3 mL oral syringe is marked every 0.1 mL.")
    q("digoxin 40 mcg PO twice a day", "digoxin oral solution 0.05 mg/mL", 40, "mcg", 0.05, "mg", 1, 0.8, "The units were changed first. D is smaller than H, so the answer is less than 1 mL.")
    q("lactulose 25 g PO daily", "lactulose oral solution 10 g/15 mL", 25, "g", 10, "g", 15, 37.5, "D is bigger than H, so the answer is more than 15 mL. More than 30 mL is a red flag, so recheck the order and the label. The math is right. Ask before you give it.", give_text="37.5 mL. Recheck, then ask before you give it.")
    m.mc("Your answer is <strong>4.7 mL</strong>. The 5 mL oral syringe in your hand has a line every 0.2 mL. What do you do?", ["Round it to 4.6 mL, the nearest line below.", "Fill it halfway between the 4.6 and 4.8 lines.", "Round it to 5 mL, a full syringe.", "Use a kitchen spoon, which holds about 5 mL."], "b",
         "<strong>B is correct.</strong> 4.7 is halfway between 4.6 and 4.8. Or get a syringe marked every 0.1 mL. <strong>A and C are incorrect:</strong> never round the dose again to fit the syringe. <strong>D is incorrect:</strong> kitchen spoons are not accurate.")
    m.mc("Your answer is <strong>0.63 mL</strong>. Which oral syringe do you choose?", ["10 mL, marked every 0.2 mL", "5 mL, marked every 0.2 mL", "3 mL, marked every 0.1 mL", "1 mL, marked every 0.01 mL"], "d",
         "<strong>D is correct.</strong> Only a 1 mL syringe has a line for hundredths. <strong>A, B and C are incorrect:</strong> 0.63 falls between lines that are too far apart to measure it.")
    assert 450 / 300 * 5 == 7.5 and 1.5 * 5 == 7.5
    m.mc("Do not use a calculator. Order: <strong>oxcarbazepine 450 mg PO twice a day</strong>. Label: <strong>oxcarbazepine oral suspension 300 mg/5 mL</strong>. Which answer can be right?", ["3.3 mL", "7.5 mL", "15 mL", "75 mL"], "b",
         "<strong>B is correct.</strong> 300 mg is 5 mL and 600 mg is 10 mL. 450 mg is in the middle, so the dose is between 5 and 10 mL. <strong>A is incorrect:</strong> the order is more than 300 mg, so it needs more than 5 mL. <strong>C is incorrect:</strong> 15 mL holds 900 mg. <strong>D is incorrect:</strong> it is ten times too big.")
    assert 125 / 250 * 5 == 2.5 and 250 / 125 * 5 == 10
    m.mc("Order: <strong>valproic acid 125 mg PO three times a day</strong>. Label: <strong>valproic acid syrup 250 mg/5 mL</strong>. You guess “half of 5, so 2.5 mL”. The calculator shows <strong>10</strong>. What happened?", ["You typed the bottle size in place of Q.", "You forgot to change the mg to mcg.", "You divided H by D, not D by H.", "Nothing. The guess was only rough."], "c",
         "<strong>C is correct.</strong> 250 ÷ 125 × 5 = 10. It is upside down. Typed the right way, 125 ÷ 250 × 5 = 2.5 mL. <strong>A is incorrect:</strong> there is no bottle size here. <strong>B is incorrect:</strong> both are in mg. <strong>D is incorrect:</strong> 10 mL is four times the guess. A difference that big is a warning.")
    assert 140 / 100 * 5 == 7 and rnd(100 / 140 * 5, 1) == 3.6
    m.mc("Four classmates work out one dose. Order: <strong>ibuprofen 140 mg PO now</strong>. Label: <strong>ibuprofen oral suspension 100 mg/5 mL</strong>. Without a calculator, whose answer do you trust?", ["0.7 mL", "3.6 mL", "70 mL", "7 mL"], "d",
         "<strong>D is correct.</strong> 100 mg is 5 mL and 200 mg is 10 mL. 140 mg is between them, so the dose is between 5 and 10 mL. <strong>A and C are incorrect:</strong> the decimal point is in the wrong place. <strong>B is incorrect:</strong> it is less than 5 mL. The formula was typed upside down.")
    assert 7.5 / 5 * 100 == 150 and 30 / 15 * 20 == 40
    m.num("A parent gave a child <strong>one and a half teaspoons</strong> of ibuprofen. The label says <strong>ibuprofen oral suspension 100 mg/5 mL</strong>. About how many mg did the child get?", 150, "mg",
          "1 teaspoon = 5 mL, so 1.5 teaspoons = 7.5 mL. H = 100 mg, Q = 5 mL.", "7.5 ÷ 5 × 100 = 150", "one teaspoon is 100 mg and two are 200 mg. One and a half is between them.", 150)
    m.num("A patient at home took <strong>2 tablespoons</strong> of potassium chloride. The label says <strong>potassium chloride oral liquid 20 mmol/15 mL</strong>. How many mmol did the patient take?", 40, "mmol",
          "1 tablespoon = 15 mL, so 2 tablespoons = 30 mL. H = 20 mmol, Q = 15 mL.", "30 ÷ 15 × 20 = 40", "one tablespoon is 15 mL, which is 20 mmol. Two is double that.", 40)
    m.mc("A child goes home on <strong>3.5 mL</strong> of an antibiotic, three times a day. What is the best way to teach the parent?", ["“Give a bit less than one teaspoon, three times a day, until it is gone.”", "“Fill this oral syringe to the 3.5 mL line. Now you show me how you do it.”", "“Use the medicine cup, and fill it to just under the 5 mL line each time.”", "“The mL are on the label. The pharmacist can answer any questions later.”"], "b",
         "<strong>B is correct.</strong> It uses mL, the right tool, and the parent shows you. <strong>A is incorrect:</strong> a teaspoon is a home measure, and “a bit less” is a guess. <strong>C is incorrect:</strong> 3.5 mL is not on a line of the cup. <strong>D is incorrect:</strong> you do not know if the parent can measure it.")


def set6(m):
    q = m.liq
    q("dimenhydrinate 25 mg IV every 6 hours as needed for nausea", "dimenhydrinate 50 mg/mL · 1 mL vial", 25, "mg", 50, "mg", 1, 0.5, "D is half of H, so the answer is half of 1 mL. Use a 1 mL syringe.", ask="How many mL will you draw up?", give_text="Draw up 0.5 mL. Dilute it before you give it IV, as your agency’s IV drug guide says.")
    q("ketorolac 20 mg IM every 6 hours", "ketorolac 30 mg/mL · 1 mL vial", 20, "mg", 30, "mg", 1, 0.67, "D is smaller than H, so the answer is less than 1 mL. Use a 1 mL syringe.")
    q("furosemide 60 mg IV now", "furosemide 10 mg/mL · 4 mL vial", 60, "mg", 10, "mg", 1, 6, "D is bigger than H, so the answer is more than 1 mL. Each vial holds 4 mL, so this needs two vials. That is a red flag.", give_text="Recheck the order first. If it is right, give 6 mL.")
    q("tobramycin 110 mg IV every 8 hours", "tobramycin 80 mg/2 mL vial", 110, "mg", 80, "mg", 2, 2.8, "D is bigger than H, so the answer is more than 2 mL. It needs a second vial, so recheck the order.", ask="How many mL will you draw up?", give_text="Draw up 2.8 mL. It is added to an IV bag and infused, as your agency’s IV drug guide says.")
    q("digoxin 200 mcg IV now", "digoxin 0.25 mg/mL · 2 mL ampoule", 200, "mcg", 0.25, "mg", 1, 0.8, "The units were changed first. D is smaller than H, so the answer is less than 1 mL. Your IV drug guide says how to dilute digoxin, and to push it slowly.")
    q("hydromorphone 0.8 mg subcut every 3 hours as needed for pain", "hydromorphone 2 mg/mL · 1 mL ampoule", 0.8, "mg", 2, "mg", 1, 0.4, "D is smaller than H, so the answer is less than 1 mL. It is under the 1 mL subcut limit.")
    q("diphenhydramine 50 mg IM now", "diphenhydramine 50 mg/mL · 1 mL vial", 50, "mg", 50, "mg", 1, 1, "D and H are the same, so the answer is 1 mL.")
    q("heparin 3500 units IV now", "heparin 1000 units/mL · 10 mL vial", 3500, "units", 1000, "units", 1, 3.5, "D is three and a half times H. Read the strength on the vial: 1000 units/mL, not 10\u00a0000.")
    m.mc("Order: <strong>vitamin B12 1000 mcg IM monthly</strong>. Label: <strong>vitamin B12 1 mg/mL</strong>. A classmate says the units can never match. What do you tell them?", ["1000 mcg is 1 mg, so the answer is 1 mL.", "1000 mcg is 1000 mg, so the answer is 1000 mL.", "Vitamins are measured in units, so ask pharmacy.", "1000 mcg is 0.1 mg, so the answer is 0.1 mL."], "a",
         "<strong>A is correct.</strong> 1000 ÷ 1000 = 1 mg. Then 1 ÷ 1 × 1 = 1 mL. <strong>B is incorrect:</strong> mcg to mg is a division. <strong>C is incorrect:</strong> both amounts are weights, so they can be changed. <strong>D is incorrect:</strong> one step on the ladder is 1000, not 10\u00a0000.")
    assert 125 / 50 == 2.5
    m.mc("Order: <strong>an IM injection of 125 mg</strong>. Label: <strong>50 mg/mL</strong>. The answer is 2.5 mL. The patient’s deltoid is small. What is the best plan?", ["Give all 2.5 mL into the deltoid, but push it slowly.", "Give 1 mL into the deltoid, and discard the rest.", "Add sterile water, so that it goes in more easily.", "Use a large muscle, such as the ventrogluteal."], "d",
         "<strong>D is correct.</strong> 125 ÷ 50 × 1 = 2.5 mL. That is under 3 mL for a large muscle, but too much for a small deltoid. <strong>A is incorrect:</strong> the deltoid often takes 1 mL or less. <strong>B is incorrect:</strong> that is only 50 mg. <strong>C is incorrect:</strong> it makes the volume bigger.")
    m.liq_from("Order: <strong>morphine 3 to 6 mg subcut every 4 hours as needed for pain</strong>. Label: <strong>morphine 15 mg/mL · 1 mL ampoule</strong>. What is the <strong>largest</strong> volume you could give for one dose, in mL?", 6, "mg", 15, "mg", 1, 0.4,
               "the high dose is 6 mg. D is smaller than H, so the answer is less than 1 mL. The low dose is half of that: 0.2 mL.", say="The largest volume is 0.4 mL. Assess the patient before you choose.")
    m.num("Order: <strong>morphine 4 to 8 mg subcut every 6 hours as needed for pain</strong>. What is the most morphine this order allows in 24 hours, in mg?", 32, "mg", "the high dose is 8 mg. Every 6 hours is 24 ÷ 6 = 4 doses.", "8 × 4 = 32", "use the high end of the range. The low end would be 4 × 4 = 16 mg.", 32, verb="Up to 32 mg in 24 hours.")
    m.mc("Order: <strong>hydromorphone 0.5 to 1 mg subcut every 3 hours as needed for pain</strong>. You gave 0.5 mg at 1400. At 1500 the patient is awake, breathing well and still in pain. Can you give another 0.5 mg now?", ["Yes. The two doses add up to 1 mg, so any nurse would read it that way.", "No. The patient must always wait until 1700, whatever the policy says.", "Check your agency’s policy. If it is not clear, call the prescriber now.", "Yes, but chart it at 1700 so that the times match the order."], "c",
         "<strong>C is correct.</strong> Nurses read this order in two ways, so policy decides. The patient is in pain, so call now if policy is not clear. <strong>A and B are incorrect:</strong> each one takes one reading as if it were a rule. <strong>D is incorrect:</strong> never chart a false time.")
    assert round(1 - 8 / 10, 9) == .2 and 50 * 2 - 60 == 40
    m.num("Order: <strong>morphine 8 mg subcut now</strong>. Label: <strong>morphine 10 mg/mL · 1 mL ampoule</strong>. How many mL will you <strong>waste</strong>?", 0.2, "mL",
          "D = 8 mg, H = 10 mg, Q = 1 mL. The ampoule = 1 mL.", "the dose: 8 ÷ 10 × 1 = 0.8. The waste: 1 − 0.8 = 0.2", "0.8 + 0.2 = 1 mL, the whole ampoule.", 0.2, verb="Waste 0.2 mL, with a witness.")
    m.num("Order: <strong>fentanyl 60 mcg IV now</strong>. Label: <strong>fentanyl 50 mcg/mL · 2 mL ampoule</strong>. The record asks for the waste in mcg. How many mcg will you <strong>waste</strong>?", 40, "mcg",
          "each mL holds 50 mcg, and the ampoule holds 2 mL. The dose is 60 mcg.", "the whole ampoule: 50 × 2 = 100. The waste: 100 − 60 = 40", "60 + 40 = 100 mcg, the whole ampoule.", 40, verb="Waste 40 mcg, with a witness.")
    m.mc("A nurse says, “I wasted 0.4 mL of hydromorphone an hour ago. It was busy. Can you sign as my witness?” You did not see it. What do you do?", ["Sign it. You trust this nurse, and the math is right.", "Say no, and tell the nurse in charge what happened.", "Sign it, and write that you were told about the waste.", "Say no, and tell the nurse to ask someone else to sign."], "b",
         "<strong>B is correct.</strong> A witness signs only for what they saw. The nurse in charge must know, because the drug cannot be accounted for. <strong>A and C are incorrect:</strong> your signature says that you watched. You did not. <strong>D is incorrect:</strong> it passes the problem to someone else, and nobody in charge knows.")
    assert round(50 / 60 * .6, 9) == .5 and round(65 / 80 * .8, 9) == .65 and round(.8 - .65, 9) == .15
    m.num("Order: <strong>enoxaparin 50 mg subcut every 12 hours</strong>. You have: <strong>enoxaparin 60 mg/0.6 mL prefilled syringe</strong>, with lines. How many mL will you <strong>give</strong>?", 0.5, "mL",
          "D = 50 mg, H = 60 mg, Q = 0.6 mL.", "50 ÷ 60 × 0.6 = 0.5", "the dose is less than the full syringe, so the answer is less than 0.6 mL. Push out the other 0.1 mL first.", 0.5)
    m.num("Order: <strong>enoxaparin 65 mg subcut every 12 hours</strong>. You have: <strong>enoxaparin 80 mg/0.8 mL prefilled syringe</strong>, with lines. How many mL will you <strong>push out</strong> before you give it?", 0.15, "mL",
          "D = 65 mg, H = 80 mg, Q = 0.8 mL.", "what to keep: 65 ÷ 80 × 0.8 = 0.65. What to push out: 0.8 − 0.65 = 0.15", "0.15 mL is 15 mg, and 80 − 15 = 65 mg.", 0.15, verb="Push out 0.15 mL. Give 0.65 mL.")
    m.mc("Order: <strong>enoxaparin 40 mg subcut daily</strong>. You have a <strong>40 mg/0.4 mL prefilled syringe</strong>. There is a small air bubble in it. The label says not to push the air out. What do you do?", ["Give the whole syringe, with the air bubble still in it.", "Push the bubble out first, until a drop shows at the needle.", "Move the drug to a 1 mL syringe, and leave the bubble behind.", "Send the syringe back to pharmacy, because it is not full."], "a",
         "<strong>A is correct.</strong> The dose is the whole syringe, so there is nothing to push out. The bubble is meant to be there. <strong>B is incorrect:</strong> some of the drug can go out with the air, and the dose is then too small. <strong>C is incorrect:</strong> some drug is lost each time you move it. <strong>D is incorrect:</strong> the bubble is normal in this syringe.")
    assert 20 / 10 * 1 == 2 and 10 - 2 == 8
    m.num("Order: <strong>famotidine 20 mg IV every 12 hours</strong>. Label: <strong>famotidine 10 mg/mL · 2 mL vial</strong>. The IV drug guide says: <strong>dilute to a total of 10 mL with normal saline</strong>. How many mL of <strong>normal saline</strong> do you add to the drug?", 8, "mL",
          "D = 20 mg, H = 10 mg, Q = 1 mL. The total in the syringe = 10 mL.", "the drug: 20 ÷ 10 × 1 = 2. The saline: 10 − 2 = 8", "2 + 8 = 10 mL, the total in the guide. The syringe still holds 20 mg. Only the volume is bigger.", 8, verb="Add 8 mL of normal saline. Label the syringe.",
          slips=[[10, "That makes 12 mL in all. The guide says a total of 10 mL, and the drug is 2 mL of it."], [2, "That is the volume of the drug. Now find how much saline brings it to 10 mL."]])


def set7(m):
    q = m.liq
    sw = "sterile water for injection"
    q("ceftriaxone 650 mg IV daily, for a child", f"ceftriaxone 1 g vial · add 9.6 mL {sw} · final strength 100 mg/mL", 650, "mg", 100, "mg", 1, 6.5, "The 1 g and the 9.6 mL are not used. D is bigger than H, so the answer is more than 1 mL.", ask="How many mL will you draw up?", give_text="Draw up 6.5 mL. It is added to an IV bag and infused, as your agency’s IV drug guide says.")
    q("ampicillin 400 mg IM every 6 hours", f"ampicillin 1 g vial · add 3.5 mL {sw} · final strength 250 mg/mL", 400, "mg", 250, "mg", 1, 1.6, "D is bigger than H, so the answer is more than 1 mL. It is under 3 mL for one IM site.")
    q("cefazolin 300 mg IM every 8 hours", f"cefazolin 1 g vial · add 2.5 mL {sw} · final strength 334 mg/mL", 300, "mg", 334, "mg", 1, 0.9, "D is smaller than H, so the answer is less than 1 mL. 0.898 rounds to 0.90. Write 0.9, with no zero at the end.")
    q("vancomycin 0.6 g IV every 12 hours", f"vancomycin 1 g vial · add 20 mL {sw} · final strength 50 mg/mL", 0.6, "g", 50, "mg", 1, 12, "D was changed to mg first. It is less than the 1 g in the vial, so one vial is enough.", "How many mL will you draw up to add to the IV bag?", give_text="Draw up 12 mL.")
    q("methylprednisolone 100 mg IV daily", "methylprednisolone 125 mg vial · mixes to 2 mL · final strength 62.5 mg/mL", 100, "mg", 62.5, "mg", 1, 1.6, "D is bigger than H, so the answer is more than 1 mL. It is less than the 2 mL in the vial.")
    q("clarithromycin 300 mg PO every 12 hours", "clarithromycin powder for oral suspension · when mixed: 125 mg/5 mL", 300, "mg", 125, "mg", 5, 12, "D is bigger than H, so the answer is more than 5 mL.")
    q("penicillin G 750\u00a0000 units IV every 6 hours", f"penicillin G 1\u00a0000\u00a0000 unit vial · add 1.6 mL {sw} · final strength 500\u00a0000 units/mL", 750000, "units", 500000, "units", 1, 1.5, "Units match units. Type the large numbers with no space.", ask="How many mL will you draw up?", give_text="Draw up 1.5 mL. It is added to an IV bag and infused, as your agency’s IV drug guide says.")
    q("pantoprazole 20 mg IV daily, for a patient with severe liver disease", "pantoprazole 40 mg vial · add 10 mL normal saline · final strength 4 mg/mL", 20, "mg", 4, "mg", 1, 5, "D is bigger than H, so the answer is more than 1 mL. It is less than the 10 mL in the vial.")
    m.mc("A vial says <strong>IM use: add 2.1 mL for 350 mg/mL. IV use: add 9.6 mL for 100 mg/mL.</strong> The order is IV. You mixed it with 2.1 mL. What do you do?", ["Give it IV, because the drug is the same either way.", "Discard it as policy says, and mix a new vial.", "Add more water, until it looks thin enough for IV.", "Give it IM, because that is how it is mixed."], "b",
         "<strong>B is correct.</strong> It is mixed for the wrong route and is much too strong for IV use. <strong>A is incorrect:</strong> 350 mg/mL is not the IV strength. <strong>C is incorrect:</strong> never guess the diluent. <strong>D is incorrect:</strong> the order is IV.")
    m.mc("A mixed vial in the fridge says <strong>final strength 100 mg/mL</strong> and has no date, time or initials. What do you do?", ["Use it. The strength is on the label.", "Use it if the liquid is clear.", "Discard it as policy says and mix a new one.", "Write today’s date on it and use it."], "c",
         "<strong>C is correct.</strong> Without a date and time, nobody can tell if it is still good. <strong>A and B are incorrect:</strong> a strength or a clear liquid does not tell you its age. <strong>D is incorrect:</strong> that record would be false.")
    assert 2000 / 1000 == 2 and 2000 / 100 == 20
    m.num(f"Order: <strong>ceftriaxone 2 g IV every 12 hours</strong>. Label: <strong>ceftriaxone 1 g vial · add 9.6 mL {sw} · final strength 100 mg/mL</strong>. How many mL will you draw up in all, for one dose?", 20, "mL",
          "D = 2 g, H = 100 mg, Q = 1 mL. One vial holds 1 g, so mix 2 vials.", "2000 ÷ 100 × 1 = 20", "each mixed vial holds about 1000 ÷ 100 = 10 mL, and 2 vials hold 20 mL. More than one vial is a red flag, so recheck the order. Here it is right.", 2000 / 100, fix="2 g × 1000 = 2000 mg.", verb="Mix 2 vials. Draw up 20 mL in all. Give it as your agency’s IV drug guide says.")
    assert 1500 / 50 == 30 and 1000 / 50 == 20
    m.mc(f"Order: <strong>vancomycin 1.5 g IV every 12 hours</strong>. You have <strong>vancomycin 1 g vials · add 20 mL {sw} · final strength 50 mg/mL</strong>. A classmate plans to mix <strong>one vial with 30 mL</strong> and give all of it. What is wrong?", ["The dose of 1.5 g has to be changed to mg before the vial is mixed.", "The vial needs 40 mL of water, because the dose is so big.", "One vial still holds only 1 g, however much water goes in.", "Nothing. At 50 mg/mL, 30 mL of the mixed drug is 1.5 g."], "c",
         "<strong>C is correct.</strong> Water does not add drug. The patient would get 1 g, not 1.5 g. Mix 2 vials with 20 mL each. Then draw up 1500 ÷ 50 × 1 = 30 mL from the two. It goes into an IV bag and runs slowly on a pump. Never push vancomycin. <strong>A is incorrect:</strong> the units do need to match, but that does not put more drug in the vial. <strong>B is incorrect:</strong> add exactly the 20 mL on the label. <strong>D is incorrect:</strong> with 30 mL in a 1 g vial, the strength is no longer 50 mg/mL.")


def set8(m):
    w = m.wt
    w("A child weighs <strong>13.5 kg</strong>. Order: <strong>acetaminophen 12 mg/kg PO every 6 hours as needed for fever</strong>.", 13.5, 12, "mg", 162)
    w("A newborn weighs <strong>2.85 kg</strong>. Order: <strong>ampicillin 75 mg/kg IV every 8 hours</strong>.", 2.85, 75, "mg", 213.75, check="the weight was used exactly as charted. With 2.9 kg the answer would be 217.5 mg, which is not what was ordered.")
    w("An adult weighs <strong>209 lb</strong>. Order: <strong>enoxaparin 1 mg/kg subcut every 12 hours</strong>.", 95, 1, "mg", 95, lb=209, check="the weight was changed to kg first.")
    w("A child weighs <strong>16 kg</strong>. Order: <strong>amoxicillin 90 mg/kg/day PO in 2 divided doses</strong>.", 16, 90, "mg", 720, 2)
    w("A child weighs <strong>24 kg</strong>. Order: <strong>cefazolin 75 mg/kg/day IV divided every 8 hours</strong>.", 24, 75, "mg", 600, 3)
    w("A child weighs <strong>31 lb</strong>. Order: <strong>ibuprofen 10 mg/kg PO every 8 hours as needed for pain</strong>.", 14.1, 10, "mg", 141, lb=31, check="the weight was changed to kg and rounded to one decimal place first.")
    w("An adult weighs <strong>62 kg</strong>. Order: <strong>heparin 60 units/kg IV now</strong>.", 62, 60, "units", 3720, ask="What is the dose in")
    r = dhq(11 * 15, "mg", 160, "mg", 5)
    m.num("A child weighs <strong>11 kg</strong>. Order: <strong>acetaminophen 15 mg/kg PO every 6 hours as needed for pain</strong>. Label: <strong>acetaminophen 160 mg/5 mL</strong>. How many mL will you give?", 5.2, "mL", "weight = 11 kg, dose per kg = 15 mg. D = 11 × 15 = 165 mg. H = 160 mg, Q = 5 mL.", f"165 ÷ 160 × 5 = {r['shown']}", "D is a little bigger than H, so the answer is a little more than 5 mL.", r["ans"], round_line(r), r["raw"], verb="Give 5.2 mL.")
    m.mc("A child weighs <strong>12.4 kg</strong>. Order: <strong>cephalexin 50 mg/kg/day PO in 4 divided doses</strong>. A classmate plans <strong>620 mg</strong> for each dose. What went wrong?", ["They used pounds as kilograms.", "They rounded the weight.", "They gave the wrong number of doses in a day.", "They planned to give the whole day’s amount each time."], "d",
         "<strong>D is correct.</strong> 12.4 × 50 = 620 mg is for the whole day. 620 ÷ 4 = 155 mg for each dose. <strong>A is incorrect:</strong> 12.4 is already kg. <strong>B is incorrect:</strong> the weight was used as charted. <strong>C is incorrect:</strong> they did not divide at all.")
    m.mc("An order is by weight. The only weight in the chart is <strong>18 kg, given by a parent 5 months ago</strong>. The child is 3 years old. What do you do?", ["Weigh the child now in kg, and use that weight.", "Use 18 kg. It is in the chart.", "Add 1 kg for 5 months of growth.", "Use the average weight for a 3-year-old."], "a",
         "<strong>A is correct.</strong> Use a measured, recent weight in kg. <strong>B is incorrect:</strong> it is old, and it was not measured. <strong>C and D are incorrect:</strong> both are guesses.")
    m.num("A baby weighs <strong>2.8 kg</strong>. Order: <strong>formula 160 mL/kg/day by feeding tube, divided every 3 hours</strong>. How many mL is each feed?", 56, "mL", "weight = 2.8 kg, mL per kg = 160 mL for the whole day. Every 3 hours is 24 ÷ 3 = 8 feeds.", "2.8 × 160 ÷ 8 = 56", "8 × 56 = 448 mL, and 2.8 × 160 = 448 mL.", rnd(2.8 * 160 / 8, 9),
          slips=[[rnd(2.8 * 160 / 3, 0), "you divided by 3. Every 3 hours is 8 feeds in a day."]])
    m.num("A baby weighs <strong>1600 g</strong>. Order: <strong>breast milk 135 mL/kg/day by feeding pump, over 24 hours</strong>. What rate will you set, in mL/h?", 9, "mL/h", "weight = 1.6 kg, mL per kg = 135 mL for the whole day, time = 24 hours.", "1.6 × 135 ÷ 24 = 9", "9 × 24 = 216 mL, and 1.6 × 135 = 216 mL.", rnd(1.6 * 135 / 24, 9), fix="1600 g ÷ 1000 = 1.6 kg.")
    m.num("A baby weighs <strong>3 kg</strong>. Order: <strong>total fluid intake 110 mL/kg/day. IV at 5 mL/h. Give the rest as breast milk every 4 hours</strong>. How many mL is each feed?", 35, "mL", "weight = 3 kg, mL per kg = 110 mL for the whole day. The IV gives 5 × 24 = 120 mL. Every 4 hours is 6 feeds.", "3 × 110 = 330. Then 330 − 120 = 210, and 210 ÷ 6 = 35", "6 × 35 = 210 mL of milk. 210 + 120 = 330 mL, which is the total.", (3 * 110 - 5 * 24) / 6,
          slips=[[55, "you forgot the IV. The total covers the IV and the milk."]])
    m.mc("A baby weighs <strong>3.2 kg</strong>. Order: <strong>formula 120 mL/kg/day, divided every 3 hours</strong>. A classmate plans <strong>128 mL</strong> for each feed. What went wrong?", ["They divided by 3, not by 8 feeds.", "They used grams in place of kilograms.", "They forgot to divide the day’s total.", "They rounded the weight up too early."], "a",
         "<strong>A is correct.</strong> 3.2 × 120 = 384 mL for the whole day. 384 ÷ 3 = 128. Every 3 hours is 24 ÷ 3 = 8 feeds, so each feed is 384 ÷ 8 = 48 mL. <strong>B is incorrect:</strong> 3.2 is kg. In grams it would be 3200. <strong>C is incorrect:</strong> with no dividing, the plan would be 384 mL. <strong>D is incorrect:</strong> the weight was used exactly as charted.")
    assert 18 * 5 == 90 <= 100 and round(.09 / .2, 9) == .45   # the label's maximum for one dose is 0.1 mg
    m.num("A 5-year-old weighs <strong>18 kg</strong>. Order: <strong>glycopyrrolate 5 mcg/kg IV now</strong>. Label: <strong>glycopyrrolate 0.2 mg/mL · 1 mL vial</strong>. How many mL will you give?", 0.45, "mL",
          "weight = 18 kg, dose per kg = 5 mcg. D = 18 × 5 = 90 mcg. H = 0.2 mg, Q = 1 mL.", "0.09 ÷ 0.2 × 1 = 0.45", "the units did not match, and the question did not say so. Look every time. The answer is less than 1 mL, so one vial is enough.", 0.45, fix="mcg and mg do not match. 90 mcg ÷ 1000 = 0.09 mg.", verb="Give 0.45 mL.")


def set9(m):
    def r(kg, drug, lo, hi, which, expect, day=False):
        per = hi if which == "highest" else lo
        m.num(f"A child weighs <strong>{fmt(kg)} kg</strong>. Reference: <strong>{drug}: {fmt(lo)} to {fmt(hi)} mg/kg{'/day, in divided doses' if day else ' for each dose'}</strong>. What is the <strong>{which}</strong> safe {'amount for the whole day' if day else 'dose'}, in mg?", expect, "mg",
              f"weight = {fmt(kg)} kg, {'high' if which == 'highest' else 'low'} dose per kg = {fmt(per)} mg.", f"{fmt(kg)} × {fmt(per)} = {fmt(round(kg * per, 6))}", f"the safe range is {fmt(round(kg * lo, 6))} to {fmt(round(kg * hi, 6))} mg{' a day' if day else ' for each dose'}.", round(kg * per, 6))
    r(14, "acetaminophen", 10, 15, "lowest", 140)
    r(14, "ibuprofen", 5, 10, "highest", 140)
    r(23, "amoxicillin", 40, 90, "highest", 2070, True)
    r(9.6, "cephalexin", 25, 50, "lowest", 240, True)
    m.num("Order: <strong>cefazolin 350 mg IV every 6 hours</strong>. How many mg is that for the whole day?", 1400, "mg", "each dose = 350 mg. Every 6 hours is 4 doses in a day.", "350 × 4 = 1400", "a daily total is bigger than one dose.", 350 * 4)
    assert 13 * 75 == 975 and 195 * 4 == 780 and 780 + 195 == 975
    m.num("A child weighs <strong>13 kg</strong>. Reference: <strong>acetaminophen: no more than 75 mg/kg in 24 hours</strong>. The MAR shows <strong>4 doses of 180 mg</strong> in the last 24 hours. How many more mg may the child have before the 24 hours are up?", 255, "mg", "weight = 13 kg, maximum = 75 mg/kg. Given: 4 doses of 180 mg.", "13 × 75 = 975 mg for the day. 180 × 4 = 720 mg given. 975 − 720 = 255", "one more dose of 180 mg would fit. It would be the fifth dose, the most in 24 hours. 255 mg is the room left in the day. It is not one dose.", 13 * 75 - 180 * 4)
    m.mc("A child weighs <strong>17 kg</strong>. Reference: <strong>acetaminophen: 10 to 15 mg/kg for each dose</strong>. Order: <strong>acetaminophen 240 mg PO every 6 hours as needed for fever</strong>. Is the order safe?", ["Yes. The range is 170 to 255 mg, and 240 mg is in between.", "No. 240 mg is above the highest safe dose.", "No. 240 mg is below the lowest safe dose.", "Yes. Any dose under 1000 mg is safe for a child."], "a",
         "<strong>A is correct.</strong> 17 × 10 = 170 mg and 17 × 15 = 255 mg. <strong>B and C are incorrect:</strong> 240 is between them. <strong>D is incorrect:</strong> 1000 mg is an adult dose. A child’s limit comes from the weight.")
    m.mc("A child weighs <strong>21 kg</strong>. Reference: <strong>amoxicillin: 40 to 90 mg/kg/day, in divided doses</strong>. Order: <strong>amoxicillin 250 mg PO every 8 hours</strong>. Is the order safe?", ["Yes. 750 mg a day is inside the range.", "Yes. 250 mg is more than 40 mg/kg.", "No. 750 mg a day is below the lowest safe amount of 840 mg.", "No. 750 mg a day is above the highest safe amount."], "c",
         "<strong>C is correct.</strong> 21 × 40 = 840 mg and 21 × 90 = 1890 mg a day. The order is 250 × 3 = 750 mg a day, which is too low. Recheck, then check with the prescriber. <strong>A and D are incorrect:</strong> 750 is under 840. <strong>B is incorrect:</strong> compare a daily total to a daily range.")
    m.mc("An adult has an order for <strong>acetaminophen 975 mg PO every 4 hours as needed</strong>. Reference: <strong>no more than 4000 mg in 24 hours</strong>. What is the problem with the order?", ["Nothing. One dose is far below 4000 mg.", "One dose of 975 mg is too big for an adult.", "It should be given more often, every 2 hours.", "Every dose together is 5850 mg a day."], "d",
         "<strong>D is correct.</strong> Every 4 hours is 6 times a day: 975 × 6 = 5850 mg. The order itself allows too much. Add up every dose, and ask the prescriber to add a daily maximum. <strong>A is incorrect:</strong> the limit is for the whole day. <strong>B is incorrect:</strong> 975 mg is a usual single adult dose. <strong>C is incorrect:</strong> that would double the total.")
    m.mc("A 15-year-old weighs <strong>95 kg</strong>. Reference: <strong>ibuprofen: 5 to 10 mg/kg for each dose, never more than 400 mg for each dose</strong>. Order: <strong>ibuprofen 600 mg PO every 8 hours</strong>. What do you do?", ["Give it, because the range by weight is 475 to 950 mg.", "Do not give it. Tell the prescriber it is over 400 mg.", "Give 400 mg instead, because the maximum always wins.", "Give 300 mg now and the other 300 mg in 4 hours."], "b",
         "<strong>B is correct.</strong> The maximum wins, even when the weight formula gives more. <strong>A is incorrect:</strong> it skips the maximum. <strong>C and D are incorrect:</strong> a nurse cannot change the order.")
    m.mc("An adult has an order for <strong>acetaminophen 650 mg PO every 6 hours as needed for pain</strong>. The last dose was at <strong>0815</strong>. It is <strong>1250</strong>, and the pain is back. The total for the day is not a problem. When is the earliest time for the next dose?", ["1250, because the patient has pain now", "1415, because 6 hours will have passed", "1615, because 8 hours will have passed", "1850, because it is 6 hours from now"], "b",
         "<strong>B is correct.</strong> 0815 + 6 hours = 1415. Until then, use comfort measures, and call the prescriber if the pain is bad. <strong>A is incorrect:</strong> it is too soon. As needed still means no sooner than every 6 hours. <strong>C is incorrect:</strong> the order says 6 hours, not 8. <strong>D is incorrect:</strong> count from the last dose, not from now.")
    m.mc("A child has an order for <strong>ibuprofen 120 mg PO every 8 hours as needed for fever</strong>. The last dose was at <strong>0630</strong>. It is <strong>1345</strong>, and the fever is back. The dose is inside the safe range. What do you do?", ["Give it now. The dose is safe, so the time does not matter.", "Give 60 mg now, and the other 60 mg at 1430.", "Wait until 1430. Assess the child, and keep them comfortable.", "Give it now, and chart it at 1430 to match the order."], "c",
         "<strong>C is correct.</strong> 0630 + 8 hours = 1430. A safe amount can still be given too soon. If the child looks sick, call the prescriber now. <strong>A is incorrect:</strong> check the total and the time, every time. <strong>B is incorrect:</strong> a nurse cannot change the dose. <strong>D is incorrect:</strong> never chart a false time.")


def set10(m):
    m.pump("500 mL normal saline IV over 4 hours", 500, 125, h=4)
    m.pump("1000 mL D5W IV over 14 hours", 1000, 71, h=14)
    m.pump("1.2 L Ringer’s lactate IV over 9 hours", 1200, 133, h=9, fix="1.2 L × 1000 = 1200 mL.")
    m.pump("an antibiotic in 50 mL IV over 20 minutes", 50, 150, minutes=20)
    m.pump("an antibiotic in 200 mL IV over 90 minutes", 200, 133, minutes=90)
    m.pump("an antibiotic in 150 mL IV over 40 minutes", 150, 225, minutes=40)
    m.num("A <strong>500 mL</strong> bag is running at <strong>40 mL/h</strong>. How many hours will it last?", 12.5, "hours", "volume = 500 mL, rate = 40 mL/h.", "500 ÷ 40 = 12.5", "12.5 hours is 12 hours and 30 minutes.", 500 / 40)
    assert hm(650 / 110) == (5, 55)
    m.num("A bag has <strong>650 mL</strong> left. It is running at <strong>110 mL/h</strong>. It will last 5 hours and how many minutes?", 55, "minutes", "volume = 650 mL, rate = 110 mL/h.", f"650 ÷ 110 = {shown4(650 / 110)} Then − 5 = × 60 = {shown4((650 / 110 - 5) * 60)}", "minutes are always less than 60.", 55, "minutes are a whole number. The next digit is 5, so round up." if next_digit((650 / 110 - 5) * 60, 0) == 5 else "")
    assert clock_add("1845", 6, 40) == ("0125", 1)
    m.mc("An infusion starts at <strong>1845</strong>. It will last <strong>6 hours and 40 minutes</strong>. When will it finish?", ["0025", "2525", "0125", "0085"], "c",
         "<strong>C is correct.</strong> 1845 + 6 hours = 2445. Add 40 minutes: 2485. 85 minutes is 1 hour and 25 minutes: 2525. Past 2359, so subtract 2400: 0125 the next day. <strong>A is incorrect:</strong> it loses the extra hour. <strong>B is incorrect:</strong> the clock stops at 2359. <strong>D is incorrect:</strong> there is no minute 85.")
    m.mc("Order: <strong>1000 mL over 8 hours</strong>. The pump is set to <strong>125 mL/h</strong>. After 4 hours, only <strong>300 mL</strong> has gone in. What do you do first?", ["Double the rate for the next 4 hours to catch up.", "Check the patient, the IV site and the pump.", "Wait until the bag is empty, then check the time.", "Chart that 500 mL was given, as it was ordered."], "b",
         "<strong>B is correct.</strong> 125 × 4 = 500 mL should be in. Find out why it is not. <strong>A is incorrect:</strong> never speed up an IV to catch up without an order. <strong>C is incorrect:</strong> the patient is not getting the order now. <strong>D is incorrect:</strong> chart what was really given.")
    assert 9 / 3 / 4 == .75
    m.num("You have <strong>9 mL</strong> of a diluted drug in a syringe. Your IV drug guide says to push it over <strong>3 minutes</strong>. How many mL do you push every 15 seconds?", 0.75, "mL", "9 mL in the syringe, 3 minutes.", "9 ÷ 3 = 3 mL each minute. 3 ÷ 4 = 0.75", "3 minutes has 12 blocks of 15 seconds. 0.75 × 12 = 9 mL.", .75)
    m.num("You draw up <strong>1.5 mL</strong> of a drug and dilute it to a total of <strong>10 mL</strong>. The guide says to push it over <strong>4 minutes</strong>. How many mL do you push each minute?", 2.5, "mL", "use all of the fluid in the syringe, 10 mL. The 1.5 mL is already part of it.", "10 ÷ 4 = 2.5", "2.5 × 4 = 10 mL.", 10 / 4)
    m.num("Order: <strong>an antibiotic in 50 mL IV over 20 minutes</strong>. You add <strong>10 mL</strong> of mixed drug to the bag. What rate empties the whole bag in 20 minutes, in mL/h?", 180, "mL/h", "total = 50 + 10 = 60 mL, time = 20 minutes.", "60 ÷ 20 × 60 = 180", "at 180 mL/h, a third of an hour gives 60 mL.", 60 / 20 * 60)
    m.num("A <strong>75 mL</strong> bag is empty. The tubing holds <strong>18 mL</strong>. What percent of the dose is still in the tubing?", 24, "%", "tubing = 18 mL, bag = 75 mL.", "18 ÷ 75 × 100 = 24", "18 is about a quarter of 75, and a quarter is 25%.", 18 / 75 * 100, verb="24% of the dose.")
    m.mc("A small bag of antibiotic is empty and the pump alarms. The tubing is still full. What do you do?", ["Take the tubing down. The bag is empty, so the dose is done.", "Push the rest in quickly with a 10 mL syringe of saline.", "Flush the line, at the rate and volume your policy gives.", "Leave it. The next dose will push the rest of this one in."], "c",
         "<strong>C is correct.</strong> The last of the dose is still in the tubing. Flush it in with a compatible fluid, at the right rate. <strong>A is incorrect:</strong> the patient would miss part of the dose. <strong>B is incorrect:</strong> a fast push gives the last of the drug too quickly. <strong>D is incorrect:</strong> this dose would be hours late, and the drug may not stay stable that long.")
    m.num("You flush the line with <strong>25 mL</strong> at <strong>150 mL/h</strong>. How many minutes will the flush take?", 10, "minutes", "volume = 25 mL, rate = 150 mL/h.", "25 ÷ 150 × 60 = 10", "150 mL takes 60 minutes. 25 mL is a sixth of that.", rnd(25 / 150 * 60, 9))
    v = 280 - 50 * 15 / 60
    assert v == 267.5 and pump_round(v / 105 * 60)[0] == 153
    m.num("Order: <strong>red blood cells, 1 unit IV over 2 hours in all. Run the first 15 minutes at 50 mL/h</strong>. The unit is <strong>280 mL</strong>. After the first 15 minutes, what rate will you set, in mL/h?", 153, "mL/h",
          "volume = 280 mL, time = 2 hours = 120 minutes.", f"in the first 15 minutes: 50 × 15 ÷ 60 = 12.5. Left: 280 − 12.5 = 267.5. Minutes left: 120 − 15 = 105. The new rate: 267.5 ÷ 105 × 60 = {shown4(v / 105 * 60)}",
          "280 mL over 2 hours would be 140 mL/h. The first part was slower, so the second part is a little faster.", pump_round(v / 105 * 60)[0], pump_round(v / 105 * 60)[1], raw=v / 105 * 60, verb="Set the pump to 153 mL/h.")
    assert 140 / 120 * 60 == 70
    m.mc("A unit of blood left the blood fridge at <strong>1345</strong>. It is now <strong>1650</strong>. There are <strong>140 mL</strong> left, and the pump is at <strong>120 mL/h</strong>. Will it finish in time?", ["Yes. It started late, so the 4 hours are not over until about 1815.", "Yes. 140 mL at 120 mL/h is less than 4 hours, so there is time.", "No. It will finish at 1800, and the time limit is 1745. Call now.", "No. It must stop now, since blood can hang for only 3 hours."], "c",
         "<strong>C is correct.</strong> 140 ÷ 120 × 60 = 70 minutes. 1650 + 1 hour 10 minutes = 1800. The limit is 4 hours after it left the fridge: 1345 + 4 hours = 1745. Call the prescriber now, while there is time to choose a safe plan. Do not turn up the rate yourself. <strong>A is incorrect:</strong> the clock starts when the blood leaves the fridge. <strong>B is incorrect:</strong> it forgets the 3 hours that have passed. <strong>D is incorrect:</strong> the limit is 4 hours, and there are 55 minutes left.")
    assert 300 / 2 == 150 and 1000 - 300 == 700
    m.mc("Order: <strong>normal saline 300 mL IV over 2 hours, then stop</strong>. You hang a <strong>1000 mL</strong> bag. The rate is 150 mL/h. What do you set as the <strong>volume to be infused</strong>?", ["1000 mL, the size of the bag", "700 mL, what will be left in the bag", "150 mL, the same number as the rate", "300 mL, the volume on the order"], "d",
         "<strong>D is correct.</strong> The pump stops when it has given the volume to be infused. The order says 300 mL. <strong>A is incorrect:</strong> the pump would not stop at 300 mL. It could give the whole bag. <strong>B is incorrect:</strong> 700 mL is what must stay in the bag. <strong>C is incorrect:</strong> 150 mL is only the first hour.")


def set11(m):
    d = m.drip
    d("1000 mL normal saline IV over 12 hours", 1000, 10, 14, 720, "12 hours × 60 = 720 minutes.")
    d("500 mL Ringer’s lactate IV over 3 hours", 500, 15, 42, 180, "3 hours × 60 = 180 minutes.")
    d("250 mL normal saline IV over 90 minutes", 250, 10, 28, 90)
    d("an antibiotic in 100 mL IV over 40 minutes", 100, 20, 50, 40)
    d("50 mL D5W IV over 1 hour", 50, 60, 50, 60, "1 hour × 60 = 60 minutes.")
    d("normal saline IV at 110 mL/h", 110, 15, 28, rate=True)
    d("normal saline IV at 65 mL/h", 65, 20, 22, rate=True)
    d("1.5 L normal saline IV over 16 hours", 1500, 20, 31, 960, "1.5 L × 1000 = 1500 mL. 16 hours × 60 = 960 minutes.")
    assert 7 * 4 == 28
    m.mc("Your answer is <strong>28 drops/min</strong>. You count for 15 seconds. How many drops should you see?", ["28", "14", "4", "7"], "d", "<strong>D is correct.</strong> 15 seconds is a quarter of a minute: 28 ÷ 4 = 7. <strong>A is incorrect:</strong> 28 is for a full minute. <strong>B is incorrect:</strong> 14 is for 30 seconds. <strong>C is incorrect:</strong> 4 drops in 15 seconds is only 16 in a minute.")
    m.mc("The order is <strong>75 mL/h</strong>. The tubing is <strong>60 drops/mL</strong>. What is the drip rate?", ["75 drops/min", "60 drops/min", "1.25 drops/min", "4500 drops/min"], "a", "<strong>A is correct.</strong> 75 × 60 ÷ 60 = 75. With 60-drop tubing, drops/min is the same number as mL/h. <strong>B is incorrect:</strong> 60 is the drop factor. <strong>C is incorrect:</strong> that is 75 ÷ 60, with the drop factor left out. <strong>D is incorrect:</strong> that is 75 × 60, with the ÷ 60 left out.")
    m.num("An IV of <strong>1000 mL over 10 hours</strong> started at <strong>0600</strong>. At <strong>1100</strong> there is <strong>580 mL</strong> left in the bag. How many mL is the IV behind?", 80, "mL", "rate = 1000 ÷ 10 = 100 mL/h. 0600 to 1100 is 5 hours.", "what should be in: 100 × 5 = 500 mL. What is in: 1000 − 580 = 420 mL. 500 − 420 = 80", "less went in than the order says, so it is behind.", 100 * 5 - (1000 - 580),
          slips=[[420, "that is what went in. Compare it with what should be in."], [500, "that is what should be in. Compare it with what is in."]])
    m.drip("give the 460 mL that is left in the bag over 5 hours", 460, 15, 23, 300, "5 hours × 60 = 300 minutes.", who="Another patient’s IV ran slowly, and the prescriber wrote a new order. ")
    m.mc("A gravity IV is <strong>150 mL behind</strong>. What do you do first?", ["Open the clamp until it catches up.", "Look at the tubing, the clamp and the site.", "Add 150 mL to the next bag.", "Move the IV to the other arm."], "b",
         "<strong>B is correct.</strong> Find out why it is slow, and fix the cause. Then set the ordered rate, and call the prescriber if it is far behind. <strong>A is incorrect:</strong> a lot of fluid in a short time can harm the patient, and a faster rate needs an order. <strong>C is incorrect:</strong> no one ordered that. <strong>D is incorrect:</strong> the site may be fine. Look before you change it.")
    m.mc("An IV of <strong>1000 mL over 8 hours</strong> runs by gravity. After <strong>2 hours</strong>, <strong>550 mL</strong> has gone in. What do you do first?", ["Stop counting, because it will finish early.", "Take out the IV and start a new one.", "Slow the drip to the rate that was ordered.", "Hang the next bag, so that it is ready."], "c",
         "<strong>C is correct.</strong> 125 × 2 = 250 mL should be in. 550 mL is 300 mL too much. Slow it first, then check the patient’s breathing, lungs and vital signs, and call the prescriber. <strong>A is incorrect:</strong> too much fluid can harm the patient. <strong>B is incorrect:</strong> the IV works. It is only too fast. <strong>D is incorrect:</strong> the next bag would add to the problem.")


def set12(m):
    import ch12
    for bg, e in ((8.1, 2), (14.6, 8), (17.3, 10), (5.8, 0)):
        u, row = ch12.correction(bg)
        m.num(f"Use the example scale above. The blood glucose is <strong>{bg} mmol/L</strong>. How many units of correction insulin?", e, "units", f"{bg} mmol/L is in the row “{row}”.", "", "read the row twice.", u)
    m.ins("insulin aspart", 9, "breakfast", 12.6, 15)
    m.ins("insulin lispro", 4, "lunch", 10.4, 8)
    m.ins("insulin glulisine", 11, "supper", 7.9, 11)
    m.num("A patient gets rapid-acting insulin <strong>7 units</strong> at breakfast, <strong>9 units</strong> at lunch and <strong>12 units</strong> at supper, and long-acting insulin <strong>26 units</strong> at bedtime. What is the total for the whole day, in units?", 54, "units", "four doses.", "7 + 9 + 12 + 26 = 54", "a daily total adds every kind of insulin. One injection does not.", 7 + 9 + 12 + 26)
    m.mc("An insulin syringe holds <strong>50 units</strong>. The order is for <strong>62 units</strong> of insulin. What do you do first?", ["Draw up 50 units, and leave out the last 12.", "Draw it up in a 3 mL syringe marked in mL.", "Stop. Recheck the order and the usual dose.", "Draw up 6.2 units. A decimal point is missing."], "c",
         "<strong>C is correct.</strong> A dose that will not fit in one insulin syringe is a red flag. It may still be right, and a 100-unit syringe or a pen may be needed. <strong>A and D are incorrect:</strong> both change the order. <strong>B is incorrect:</strong> never use a mL syringe for insulin.")
    m.mc("A blood glucose meter shows <strong>3.9 mmol/L</strong> before supper. The patient feels shaky. What do you do first?", ["Give the mealtime insulin, since supper is coming.", "Follow the hypoglycemia protocol now.", "Check it again in one hour.", "Give half of the mealtime insulin."], "b",
         "<strong>B is correct.</strong> 3.9 is below 4.0 mmol/L. Treat it now, and give no mealtime or correction insulin. <strong>A and D are incorrect:</strong> any insulin lowers it further. <strong>C is incorrect:</strong> a low blood glucose cannot wait.")
    m.num("Order: <strong>insulin NPH 17 units and insulin regular 9 units subcut before breakfast</strong>, mixed in one insulin syringe. After you draw up the regular insulin, to which line do you pull the plunger for the NPH?", 26, "units", "clear = regular, 9 units. Cloudy = NPH, 17 units.", "9 + 17 = 26", "the clear insulin is at the 9 line. Pull on to the total, not to 17. A 0.3 mL insulin syringe holds 30 units, so it fits.", 26, verb="Stop at the 26-unit line.")
    m.mc("You are mixing regular insulin and NPH in one syringe. Which step keeps the regular vial safe for the next dose?", ["Shake both vials well before you start.", "Draw up the regular insulin before the NPH.", "Draw up the NPH before the regular insulin.", "Push any extra mixture back into the vial."], "b",
         "<strong>B is correct.</strong> Clear before cloudy: no NPH can get into the clear vial. <strong>A is incorrect:</strong> never shake insulin. Roll the NPH gently. <strong>C is incorrect:</strong> NPH on the needle would go into the regular vial. <strong>D is incorrect:</strong> that spoils the vial. Throw the syringe away and start again.")
    m.mc("At 2200, a patient is due for <strong>insulin glargine 24 units</strong> and <strong>insulin lispro 3 units</strong>. A classmate plans to draw both into one syringe, to the 27-unit line. What do you say?", ["It is fine, because both insulins are clear.", "It is fine, if the lispro is drawn up first.", "Give the glargine only. The lispro is too small.", "Use two injections. Glargine is never mixed."], "d",
         "<strong>D is correct.</strong> A long-acting insulin is never mixed with another insulin. <strong>A is incorrect:</strong> both are clear, but that does not make it safe. <strong>B is incorrect:</strong> the order of drawing up helps only with NPH. <strong>C is incorrect:</strong> both doses are ordered.")
    assert 63 / 9 == 7 and (14.6 - 7) / 1.9 - 4 < 1e-9
    m.num("Order: <strong>insulin aspart, 1 unit for each 9 g of carbohydrate</strong>. The supper tray has <strong>63 g of carbohydrate</strong>. How many units are for the food?", 7, "units", "carbohydrate = 63 g, ratio = 9 g for each unit.", "63 ÷ 9 = 7", "backwards: 7 units × 9 g = 63 g.", 7)
    m.num("The target is <strong>7 mmol/L</strong> and the correction factor is <strong>1.9</strong>. The blood glucose before lunch is <strong>14.6 mmol/L</strong>. No rapid-acting insulin was given since breakfast, 5 hours ago. How many units of correction insulin?", 4, "units", "blood glucose = 14.6, target = 7, correction factor = 1.9.", "14.6 − 7 = 7.6. Then 7.6 ÷ 1.9 = 4", "backwards: 4 × 1.9 = 7.6, and 14.6 − 7.6 = 7, the target.", 4)
    assert 45 / 10 == 4.5 and 56 / 8 == 7
    m.mc("Order: <strong>insulin lispro, 1 unit for each 10 g of carbohydrate</strong>. The tray has <strong>45 g of carbohydrate</strong>. Your answer is <strong>4.5 units</strong>. The order does not say how to round. What do you do?", ["Give 5 units, because 5 or more rounds up.", "Give 4 units, because less insulin is safer.", "Draw up 4.5 units in a 1 mL syringe marked in mL.", "Read the policy. If it does not say, ask the prescriber."], "d",
         "<strong>D is correct.</strong> 45 ÷ 10 = 4.5. The math is right, but the order or your agency’s policy says how to round. <strong>A and B are incorrect:</strong> each one chooses a dose that nobody ordered. <strong>C is incorrect:</strong> never use a syringe marked in mL for insulin.")
    m.num("Order: <strong>insulin aspart subcut with meals: 1 unit for each 8 g of carbohydrate, plus correction if the blood glucose is above 6 mmol/L</strong>. The tray has <strong>56 g of carbohydrate</strong>. The blood glucose is <strong>5.1 mmol/L</strong>. How many units will you give in total?", 7, "units", "carbohydrate = 56 g, ratio = 8 g for each unit. The blood glucose is 5.1, and the target is 6.", "56 ÷ 8 = 7. No correction, because 5.1 is not above 6.", "5.1 is not below 4.0, so this is not hypoglycemia. Backwards: 7 × 8 = 56 g.", 7, verb="Give 7 units.")


HEP5, HEP2 = "heparin 25\u00a0000 units in 500 mL", "heparin 25\u00a0000 units in 250 mL"


def set13(m):
    i = m.inf
    i("heparin 850 units/h IV", HEP5, 850, "units", "h", 25000, "units", 500, 17)
    i("heparin 1700 units/h IV", HEP2, 1700, "units", "h", 25000, "units", 250, 17)
    i("heparin 18 units/kg/h IV", HEP5, 62 * 18, "units", "h", 25000, "units", 500, 22, "D = 62 × 18 = 1116 units. ", "A patient weighs <strong>62 kg</strong>. ")
    i("diltiazem 10 mg/h IV", "diltiazem 125 mg in 125 mL", 10, "mg", "h", 125, "mg", 125, 10)
    i("furosemide 5 mg/h IV", "furosemide 100 mg in 250 mL", 5, "mg", "h", 100, "mg", 250, 13)
    i("morphine 2000 mcg/h IV", "morphine 100 mg in 100 mL", 2000, "mcg", "h", 100, "mg", 100, 2)
    i("lidocaine 3 mg/min IV", "lidocaine 2 g in 500 mL".replace("2 g", "2000 mg"), 3, "mg", "min", 2000, "mg", 500, 45)
    i("nitroglycerin 40 mcg/min IV", "nitroglycerin 25 mg in 250 mL", 40, "mcg", "min", 25, "mg", 250, 24)
    v = 1300 - 200
    i("", "", v, "units", "h", 25000, "units", 250, 11, "D = 1300 − 200 = 1100 units. ", stem=f"A heparin infusion is running at <strong>1300 units/h</strong>. The protocol says to <strong>decrease it by 200 units/h</strong>. Bag: <strong>{HEP2}</strong>. What is the new pump rate in mL/h?")
    assert 60 / 500 * 40 == 4.8
    m.num("Bag: <strong>potassium chloride 40 mmol in 1000 mL</strong>. The pump is running at <strong>175 mL/h</strong>. How many mmol is the patient getting each hour?", 7, "mmol", "rate = 175 mL/h, Q = 1000 mL, H = 40 mmol.", "175 ÷ 1000 × 40 = 7", "that is under the usual limit of 10 mmol each hour.", 175 / 1000 * 40)
    assert 26 / 250 * 25000 == 2600
    m.mc(f"Order: <strong>heparin 1300 units/h IV</strong>. A nurse works out 26 mL/h, using a 500 mL bag. The bag that is hanging says <strong>{HEP2}</strong>. What dose would 26 mL/h give?", ["1300 units each hour, as ordered", "650 units each hour, half the dose", "2600 units each hour, double the dose", "26 units each hour"], "c",
         "<strong>C is correct.</strong> Backwards, with the bag that is hanging: 26 ÷ 250 × 25000 = 2600 units each hour. The rate should be 13 mL/h. <strong>A is incorrect:</strong> that is only true for a 500 mL bag. <strong>B is incorrect:</strong> the bag is stronger, so the dose goes up. <strong>D is incorrect:</strong> mL are not units.")
    assert 60 / 6 * 1 == 10 and 23 * 20 == 460
    m.num("Order: <strong>morphine PCA, dose 1 mg, lockout 6 minutes, no more than 30 mg in 4 hours</strong>. From the dose and the lockout, what is the most morphine the patient could get in 1 hour, in mg?", 10, "mg",
          "lockout = 6 minutes, dose = 1 mg.", "60 ÷ 6 × 1 = 10", "10 doses of 1 mg is 10 mg. In 4 hours that would be 40 mg. The limit is lower, so the pump stops at 30 mg. That is what a limit is for.", 10)
    m.num("A patient has a <strong>fentanyl PCA, 20 mcg for each dose</strong>. In your shift the pump shows <strong>42 tries and 23 doses given</strong>. How many mcg did the patient get?", 460, "mcg",
          "doses given = 23, dose = 20 mcg. The tries are not used.", "23 × 20 = 460", "42 tries means the patient pressed many times in the lockout. Ask about the pain.", 460)
    m.mc("A patient with a PCA pump is asleep. A family member says, “I press the button every ten minutes, so the pain does not come back.” What do you do <strong>first</strong>?", ["Thank them. The lockout makes sure the dose cannot be too high.", "Check how sleepy the patient is, and count the respirations.", "Shorten the lockout, so the patient can get more when awake.", "Write it in the chart, and tell the next nurse at shift change."], "b",
         "<strong>B is correct.</strong> The patient has had opioid doses while asleep. Assess sedation and breathing now, and get help if either is not normal. Then teach the family: only the patient presses. <strong>A is incorrect:</strong> the lockout limits the doses, but a sleeping patient does not need them. <strong>C is incorrect:</strong> you cannot change the order, and it makes the danger worse. <strong>D is incorrect:</strong> it leaves the patient at risk now.")
    assert 140 * 80 == 11200 and 115 * 18 == 2070 and pump_round(2070 / 25000 * 250)[0] == 21
    m.num("A patient weighs <strong>140 kg</strong>. Order: <strong>heparin 80 units/kg IV now, to a maximum of 9600 units</strong>. How many units will you give?", 9600, "units",
          "weight = 140 kg, dose per kg = 80 units, maximum = 9600 units.", "140 × 80 = 11 200. That is over the maximum, so give the maximum.", "the order gives two numbers, 11 200 and 9600. Give the smaller one.", 9600, slips=[[11200, "That is the dose by weight. Now compare it with the maximum on the order."]])
    m.num(f"A patient weighs <strong>115 kg</strong>. Order: <strong>heparin 18 units/kg/h IV, to a maximum starting rate of 2150 units/h</strong>. Bag: <strong>{HEP2}</strong>. What rate will you set on the pump, in mL/h?", 21, "mL/h",
          "weight = 115 kg, H = 25 000 units, Q = 250 mL. The maximum is 2150 units/h.", f"115 × 18 = 2070. That is under the maximum, so D = 2070 units each hour. Then 2070 ÷ 25000 × 250 = {shown4(2070 / 25000 * 250)}", "backwards: 21 ÷ 250 × 25000 = 2100 units each hour. That is close to 2070, and it is under the maximum.", 21, pump_round(2070 / 25000 * 250)[1], raw=2070 / 25000 * 250, verb="Set the pump to 21 mL/h.")
    m.mc("It is <strong>1400</strong>. Order: <strong>heparin bolus IV now, then a heparin infusion</strong>. The MAR shows a full treatment dose of enoxaparin at <strong>1000</strong> today. What do you do?", ["Give the bolus. Heparin and enoxaparin are two different drugs.", "Give half of the bolus, then start the infusion at the ordered rate.", "Skip the bolus and start the infusion. The infusion is much slower.", "Give neither one yet. Call the prescriber about the enoxaparin dose."], "d",
         "<strong>D is correct.</strong> The enoxaparin was given 4 hours ago and is still working. Two blood thinners together can cause serious bleeding. <strong>A is incorrect:</strong> they are different drugs, but both thin the blood. <strong>B is incorrect:</strong> you cannot change the dose on your own. <strong>C is incorrect:</strong> an infusion adds heparin too, and you cannot leave out part of an order without asking.")
    assert round(17 * .2 + 2 * .4, 9) == 4.2
    m.num("A patient has a <strong>hydromorphone PCA, 0.2 mg for each dose</strong>. In your shift the pump shows <strong>25 tries and 17 doses given</strong>. You also gave <strong>2 extra doses of 0.4 mg</strong>, as ordered. How much hydromorphone did the patient get in all, in mg?", 4.2, "mg", "from the button: 17 doses of 0.2 mg. From the nurse: 2 doses of 0.4 mg.", "17 × 0.2 = 3.4. 2 × 0.4 = 0.8. Add them: 3.4 + 0.8 = 4.2", "count doses given, not tries. Count every opioid the patient got, from the pump and from you.", 4.2,
          slips=[[3.4, "That is only the doses from the button. Add the doses that the nurse gave."], [5.8, "You counted the tries. The patient gets nothing for a press during the lockout. Use the doses given."], [3.8, "You added one extra dose. The nurse gave two."]])


def set14(m):
    m.num("At lunch a patient has <strong>soup 175 mL, tea 200 mL and gelatin 90 mL</strong>. What is the total intake in mL?", 465, "mL", "gelatin melts, so it counts.", "175 + 200 + 90 = 465", "every item was counted.", 465)
    m.num("A patient drinks <strong>two thirds of a 300 mL</strong> cup of juice. How many mL do you record?", 200, "mL", "two thirds of 300 mL.", "300 ÷ 3 × 2 = 200", "it is less than the full cup.", 200)
    m.num("A patient drinks <strong>14 ounces</strong> of water. How many mL is that?", 420, "mL", "1 ounce = 30 mL.", "14 × 30 = 420", "mL is the smaller unit, so the number gets bigger.", 420)
    m.num("An IV runs at <strong>85 mL/h</strong> for 8 hours, then at <strong>50 mL/h</strong> for 4 hours. How many mL of IV intake is that?", 880, "mL", "two rates.", "85 × 8 = 680. 50 × 4 = 200. 680 + 200 = 880", "work out each rate, then add.", 880)
    m.num("In one shift a patient has <strong>urine 275 mL, 310 mL and 190 mL, a wound drain 45 mL, and emesis 120 mL</strong>. What is the total output in mL?", 940, "mL", "five amounts.", "275 + 310 + 190 + 45 + 120 = 940", "drains and emesis count as output.", 940)
    m.num("A patient has a fluid restriction of <strong>1.2 L</strong> a day. So far the intake is <strong>865 mL</strong>. How many mL are left?", 335, "mL", "limit = 1.2 L, intake = 865 mL.", "1200 − 865 = 335", "865 + 335 = 1200.", 335, fix="1.2 L × 1000 = 1200 mL.")
    m.num("A patient passes <strong>312 mL</strong> of urine in <strong>6 hours</strong>. What is the urine output in mL/h?", 52, "mL/h", "urine = 312 mL, time = 6 hours.", "312 ÷ 6 = 52", "it is above 30 mL/h.", 52)
    m.num("A dry diaper weighs <strong>24 g</strong>. The wet diaper weighs <strong>87 g</strong>. How many mL of urine do you record?", 63, "mL", "wet = 87 g, dry = 24 g.", "87 − 24 = 63", "1 g is counted as 1 mL. If you record 87, you count the diaper as urine.", 87 - 24)
    m.num("A child weighs <strong>12.5 kg</strong>. The urine in <strong>6 hours</strong> is <strong>105 mL</strong>. What is the urine output in mL for each kg each hour? Round to one decimal place.", 1.4, "mL/kg/h", "urine = 105 mL, time = 6 hours, weight = 12.5 kg.", "105 ÷ 6 ÷ 12.5 = 1.4", "it is above 1. Compare it with your agency’s number.", 1.4)
    m.num("In <strong>12 hours</strong>, <strong>4500 mL</strong> of bladder irrigation runs in. The drainage bag is emptied of <strong>2150 mL, 1900 mL and 1230 mL</strong>. How many mL of urine is that?", 780, "mL", "drained = 2150 + 1900 + 1230 = 5280 mL, irrigation = 4500 mL.", "5280 − 4500 = 780", "the total drained is bigger than the irrigation. It must be.", 2150 + 1900 + 1230 - 4500)
    m.num("A patient eats <strong>a 180 mL cup of ice chips</strong> and drinks <strong>95 mL</strong> of water. How many mL do you record?", 185, "mL", "ice chips count as half: 180 ÷ 2 = 90 mL.", "90 + 95 = 185", "ice takes up more room than the water it melts into.", 180 / 2 + 95)
    m.num("A tube feed runs at <strong>70 mL/h for 16 hours</strong>, with a <strong>50 mL</strong> water flush every 4 hours for the whole day. What is the intake from the feed and flushes in 24 hours, in mL?", 1420, "mL", "feed = 70 mL/h for 16 hours. Every 4 hours is 6 flushes in 24 hours.", "70 × 16 = 1120. 50 × 6 = 300. 1120 + 300 = 1420", "the flushes run all day, not only during the feed.", 1420)
    m.num("Over 24 hours a patient’s <strong>intake is 2150 mL</strong> and <strong>output is 1680 mL</strong>. What is the balance in mL?", 470, "mL", "", "2150 − 1680 = 470", "intake is bigger, so the balance is positive.", 470, verb="+470 mL.")
    m.mc("An adult’s urine output was <strong>45, 38, 27 and 22 mL</strong> in the last four hours. What do you do?", ["Assess the patient and report it now.", "Wait for the 24-hour total.", "Chart it as normal, because the average is above 30.", "Give 500 mL of water by mouth."], "a",
         "<strong>A is correct.</strong> The last two hours are below 30 mL/h, and the trend is down. <strong>B is incorrect:</strong> the trend matters now. <strong>C is incorrect:</strong> an average (33 mL/h) hides the drop. <strong>D is incorrect:</strong> find the cause first. The patient may be on a restriction or have a blocked catheter.")


# =================================================================== cases
def case5(m):
    m.lead("Case 1: An older adult who cannot swallow tablets", [("Patient", "81 years old, room 214, bed 2"), ("Weight", "58.4 kg"), ("Allergies", "sulfa"), ("Blood pressure", "128/74 mmHg"), ("Last dose of phenytoin", "0800, 125 mg")],
           [(("The order says", "phenytoin 150 mg PO every 12 hours"), ("The label says", "phenytoin oral suspension 125 mg/5 mL<small>237 mL bottle · Shake well · EXP 2028-04</small>"))])
    m.liq_from("How many mL is one dose?", 150, "mg", 125, "mg", 5, 6, "D is a little bigger than H, so the answer is a little more than 5 mL. The weight, room and bottle size are not used. The last dose, 125 mg, is not D. Use the current order. If a dose has changed, check that the change was intended.")
    m.num("How many mL will the patient need for the whole day?", 12, "mL", "one dose = 6 mL. Every 12 hours is 2 doses in a day.", "6 × 2 = 12", "the daily volume is bigger than one dose.", 12)
    m.num("How many <strong>full days</strong> will one new bottle last?", 19, "days", "bottle = 237 mL, each day = 12 mL.", f"237 ÷ 12 = {shown4(237 / 12)}", "count only full days, so drop the part of a day. This is the one time you use the bottle size.", 237 // 12)
    m.mc("Which tool do you use for one dose?", ["A 5 mL oral syringe, filled once", "A 3 mL injection syringe, filled twice", "A kitchen teaspoon and a little more", "A 10 mL oral syringe, filled to the 6 mL line"], "d", "<strong>D is correct.</strong> It is the smallest oral syringe that holds 6 mL. <strong>A is incorrect:</strong> it is too small. <strong>B is incorrect:</strong> never use an injection syringe for an oral liquid. <strong>C is incorrect:</strong> a kitchen spoon is not accurate.")


def case6(m):
    m.lead("Case 1: Pain after surgery", [("Patient", "67 years old, day 1 after hip surgery"), ("Weight", "71.5 kg"), ("Pain", "7 out of 10"), ("Respirations", "16 a minute"), ("Last hydromorphone", "0930, 0.5 mg"), ("Time now", "1310")],
           [(("The order says", "hydromorphone 0.5 to 1 mg subcut every 3 hours as needed for pain"), ("The label says", "hydromorphone 2 mg/mL<small>1 mL ampoule · Lot 4471</small>"))])
    m.num("How long is it since the last dose, in minutes?", 220, "minutes", "0930 to 1310 is 3 hours and 40 minutes.", "3 × 60 = 180. 180 + 40 = 220", "3 hours is 180 minutes, so enough time has passed.", 220)
    m.liq_from("You decide on 1 mg. How many mL will you give?", 1, "mg", 2, "mg", 1, 0.5, "D is half of H, so the answer is half of 1 mL. It is under the subcut limit.")
    m.num("The ampoule holds 1 mL. How many mg of hydromorphone are left over, to be discarded with a witness?", 1, "mg", "the ampoule holds 2 mg. The dose is 1 mg.", "2 − 1 = 1", "0.5 mL is left, and 0.5 × 2 = 1 mg. Follow your agency’s policy for wasting an opioid.", 1)


def case7(m):
    m.lead("Case 1: An antibiotic to mix", [("Patient", "54 years old, pneumonia"), ("Weight", "88 kg"), ("Creatinine", "82 µmol/L"), ("Temperature", "38.7 °C"), ("Maintenance IV", "normal saline at 75 mL/h")],
           [(("The order says", "ceftriaxone 1500 mg IV daily"), ("The label says", "ceftriaxone 2 g vial<small>For IV use add 19.2 mL sterile water · final strength 100 mg/mL · then dilute further</small>")),
            (("The IV drug guide says", "Add the dose to a 50 mL bag. Give over 30 minutes."),)])
    m.liq_from("How many mL of the mixed drug will you draw up?", 1500, "mg", 100, "mg", 1, 15, "the vial holds 2000 mg, so one vial is enough. The 19.2 mL is the diluent, not Q.", say="Draw up 15 mL. Then dilute it further, as the label says.")
    m.num("You add it to the 50 mL bag. What is the total volume in the bag, in mL?", 65, "mL", "bag = 50 mL, drug = 15 mL.", "50 + 15 = 65", "the drug takes up space too.", 65)
    m.pump("", 65, 130, minutes=30, stem="Look ahead to Chapter 10. For a time in minutes, the pump rate is <strong>mL ÷ minutes × 60</strong>. What rate will you set for the total volume, in mL/h?")


def case8(m):
    m.lead("Case 1: A blood thinner by weight", [("Patient", "72 years old, clot in the left leg"), ("Weight on admission", "181 lb, stated by the patient"), ("Weight today", "78.6 kg, measured on a bed scale"), ("Height", "168 cm"), ("Platelets", "214 × 10⁹/L")],
           [(("The order says", "tinzaparin 175 units/kg subcut daily"), ("The label says", "tinzaparin 20\u00a0000 units/mL<small>2 mL vial</small>"))])
    m.wt("Use the right weight.", 78.6, 175, "units", 13755, ask="What is the dose in", check="use the measured weight from today, in kg, exactly as charted. A stated weight is a guess.")
    m.liq_from("How many mL will you give?", 13755, "units", 20000, "units", 1, 0.69, "D is smaller than H, so the answer is less than 1 mL. It is under the subcut limit.")
    m.mc("A classmate typed 181 as the weight. What would have happened?", ["The dose would be a little too small.", "The dose would be more than double.", "The dose would be the same.", "The dose would be ten times too big."], "b", "<strong>B is correct.</strong> 181 × 175 = 31\u00a0675 units, more than twice 13\u00a0755. Pounds used as kilograms always gives more than double. <strong>A and C are incorrect:</strong> 181 is much bigger than 78.6. <strong>D is incorrect:</strong> the error is about 2.2 to 2.3 times.")


def case9(m):
    m.lead("Case 1: From weight to safe range to mL", [("Patient", "3 years old, ear infection"), ("Weight today", "14.5 kg"), ("Weight 6 months ago", "12.9 kg"), ("Temperature", "38.9 °C"), ("Allergies", "none known")],
           [(("The order says", "amoxicillin 600 mg PO every 12 hours for 5 days"), ("The label says", "amoxicillin oral suspension 250 mg/5 mL<small>100 mL bottle, when mixed</small>")),
            (("The reference says", "amoxicillin: 75 to 90 mg/kg/day, in 2 divided doses"),)])
    m.num("What is the <strong>lowest</strong> safe amount for the whole day, in mg?", 1087.5, "mg", "weight = 14.5 kg, low dose per kg = 75 mg.", "14.5 × 75 = 1087.5", "use the newest weight. A dose in mg is not rounded.", 14.5 * 75)
    m.num("What is the <strong>highest</strong> safe amount for the whole day, in mg?", 1305, "mg", "weight = 14.5 kg, high dose per kg = 90 mg.", "14.5 × 90 = 1305", "the safe range is 1087.5 to 1305 mg a day.", 14.5 * 90)
    m.mc("Is the order safe?", ["No. 600 mg is below the lowest safe amount.", "No. 1200 mg a day is above the highest safe amount.", "Yes. 600 mg is less than 1305 mg.", "Yes. 1200 mg a day is inside the range."], "d", "<strong>D is correct.</strong> 600 × 2 = 1200 mg a day, between 1087.5 and 1305 mg. <strong>A and C are incorrect:</strong> both compare one dose to a daily range. <strong>B is incorrect:</strong> 1200 is less than 1305.")
    m.liq_from("The order is safe. How many mL is one dose?", 600, "mg", 250, "mg", 5, 12, "D is a little more than twice H, so the answer is a little more than 10 mL.")
    m.num("How many bottles does the family need for all 5 days?", 2, "bottles", "one dose = 12 mL, 2 doses a day, 5 days, 100 mL in a bottle.", "12 × 2 × 5 = 120 mL. 120 ÷ 100 = 1.2", "one bottle is not enough, so 2 are needed.", 2)
    m.lead("Case 2: A fever and an order that may be too high", [("Patient", "11 months old"), ("Weight today", "9.2 kg"), ("Temperature", "39.4 °C"), ("Heart rate", "148 a minute"), ("Last acetaminophen", "0740, 120 mg")],
           [(("The order says", "ibuprofen 100 mg PO every 8 hours as needed for fever"), ("The label says", "ibuprofen infant drops 40 mg/mL<small>30 mL bottle</small>")),
            (("The reference says", "ibuprofen: 5 to 10 mg/kg for each dose, for 6 months and older"),)])
    m.num("What is the <strong>highest</strong> safe dose, in mg?", 92, "mg", "weight = 9.2 kg, high dose per kg = 10 mg.", "9.2 × 10 = 92", "the lowest is 9.2 × 5 = 46 mg.", 92)
    m.mc("What do you do with the order?", ["Do not give it yet. Contact the prescriber.", "Give it. 100 mg is close enough to 92 mg.", "Give 92 mg instead, the top of the range.", "Give it with the next acetaminophen dose."], "a", "<strong>A is correct.</strong> Above the range is above the range, even by a little. Recheck the weight and the math, then call. <strong>B is incorrect:</strong> the nurse does not decide what is close enough. <strong>C is incorrect:</strong> only the prescriber can change the dose. <strong>D is incorrect:</strong> the ibuprofen is still over the range.")
    m.liq_from("The prescriber changes the order to <strong>ibuprofen 80 mg</strong>. It is inside the range. How many mL will you give?", 80, "mg", 40, "mg", 1, 2, "D is twice H, so the answer is 2 mL. The 30 mL bottle size is not used.")


def case10(m):
    m.lead("Case 1: A bag that is running late", [("Patient", "46 years old, day 2 after surgery"), ("Weight", "64 kg"), ("IV order", "1000 mL Ringer’s lactate over 10 hours"), ("Bag hung at", "0700"), ("Time now", "1200"), ("Left in the bag", "620 mL")],
           [(("The new order says", "Give the rest of the bag at 90 mL/h."),)])
    m.num("How many mL <strong>should</strong> have gone in by 1200?", 500, "mL", "1000 mL over 10 hours is 100 mL/h. 0700 to 1200 is 5 hours.", "100 × 5 = 500", "that is half the bag in half the time.", 500)
    m.num("How many mL <strong>did</strong> go in?", 380, "mL", "the bag held 1000 mL. 620 mL is left.", "1000 − 620 = 380", "it is less than 500 mL, so the bag is behind.", 380)
    assert hm(620 / 90) == (6, 53)
    m.num("At the new rate, the rest will last 6 hours and how many minutes?", 53, "minutes", "volume = 620 mL, rate = 90 mL/h.", f"620 ÷ 90 = {shown4(620 / 90)} Then − 6 = × 60 = {shown4((620 / 90 - 6) * 60)}", "minutes are less than 60.", 53, "the next digit is 3, so do not change the last digit you keep.")
    assert clock_add("1200", 6, 53) == ("1853", 0)
    m.mc("The new rate starts at 1200. When will the bag finish?", ["1753", "1853", "1889", "1929"], "b", "<strong>B is correct.</strong> 1200 + 6 hours = 1800. Add 53 minutes: 1853. <strong>A is incorrect:</strong> it adds 5 hours. <strong>C is incorrect:</strong> 6.89 hours is not 6 hours and 89 minutes. <strong>D is incorrect:</strong> it makes the same mistake as C, then changes 89 minutes to 1 hour and 29 minutes.")


def case11(m):
    m.lead("Case 1: No pump in the ambulance bay", [("Patient", "33 years old, dehydrated"), ("Weight", "59 kg"), ("Heart rate", "104 a minute"), ("IV", "one line, right forearm, 20 gauge"), ("Time now", "1430")],
           [(("The order says", "normal saline 750 mL IV over 5 hours"), ("The tubing package says", "15 drops/mL<small>length 210 cm · priming volume 18 mL</small>"))])
    m.num("What is the rate in mL/h?", 150, "mL/h", "volume = 750 mL, time = 5 hours.", "750 ÷ 5 = 150", "backwards: 150 × 5 = 750.", 150)
    raw = 750 * 15 / 300
    m.num("What is the drip rate in drops/min?", 38, "drops/min", "volume = 750 mL, drop factor = 15, time = 300 minutes.", f"750 × 15 ÷ 300 = {fmt(raw)}", "150 × 15 ÷ 60 gives the same answer.", rnd(raw, 0), "a drip rate is a whole number. The next digit is 5, so round up.", raw, "5 hours × 60 = 300 minutes.")
    m.mc("You count <strong>13 drops in 15 seconds</strong>. What does that tell you?", ["It is about right, so leave the clamp as it is.", "It is too slow. Open the clamp, and count again.", "It is too fast. Slow it, and count again.", "Nothing yet. Only the bag can show you the rate."], "c", "<strong>C is correct.</strong> 13 × 4 = 52 drops a minute, more than 38. <strong>A is incorrect:</strong> 52 is far from 38. <strong>B is incorrect:</strong> it is already too fast. <strong>D is incorrect:</strong> counting drops is how you set a gravity drip.")


def case12(m):
    import ch12
    m.lead("Case 1: Insulin before supper", [("Patient", "61 years old, type 2 diabetes"), ("Weight", "97 kg"), ("A1C", "9.1%"), ("Blood glucose at 1130", "7.2 mmol/L"), ("Blood glucose at 1650", "14.3 mmol/L"), ("Supper tray", "arrives at 1715")],
           [(("The order says", "insulin lispro 12 units subcut with supper, plus correction insulin by the scale<br>insulin glargine 30 units subcut at bedtime"), ("The label says", "insulin lispro U-100, 10 mL vial<small>EXP 2027-11 · opened 9 days ago · good for 28 days once opened</small>"))], "Use the example scale above.")
    assert ch12.correction(14.3)[0] == 8
    m.num("How many units of <strong>correction</strong> insulin?", 8, "units", "the newest reading is 14.3 mmol/L. It is in the row “14.1 to 16.0”.", "", "the 1130 reading and the A1C are not used.", 8)
    m.num("How many units of insulin lispro will you give in total with supper?", 20, "units", "mealtime dose = 12 units, correction = 8 units.", "12 + 8 = 20", "the glargine is a different insulin at a different time. Do not add it.", 20)
    m.num("How many units of insulin will the patient get this evening, counting supper and bedtime?", 50, "units", "lispro = 20 units, glargine = 30 units.", "20 + 30 = 50", "a total for the chart adds every kind. They are still two separate injections.", 50)
    m.mc("Can you use this vial?", ["Yes. It is in date, and it was opened less than 28 days ago.", "No. It expired when it was opened.", "No. The label says 2027-11, which is the 11th of 2027.", "Yes, for as long as there is insulin left in it."], "a", "<strong>A is correct.</strong> 2027-11 means the end of November 2027, and 9 days is less than 28. <strong>B is incorrect:</strong> opening starts a shorter clock. <strong>C is incorrect:</strong> 11 is the month. <strong>D is incorrect:</strong> both dates count.")


def case13(m):
    m.lead("Case 1: Starting heparin", [("Patient", "58 years old, pulmonary embolism"), ("Weight today", "74 kg, measured"), ("Height", "179 cm"), ("Hemoglobin", "138 g/L"), ("aPTT", "31 seconds")],
           [(("The order says", "heparin 80 units/kg IV now, then heparin 18 units/kg/h IV"), ("The vial says", "heparin 1000 units/mL<small>10 mL vial</small>")), (("The bag says", HEP2),)])
    m.wt("Work out the first dose.", 74, 80, "units", 5920, ask="What is it in", check="the weight is in kg. Height and blood results are not used.")
    m.liq_from("How many mL will you draw up from the vial for the first dose?", 5920, "units", 1000, "units", 1, 5.9, "the vial holds 10 mL, so one vial is enough. Read the strength: 1000 units/mL.")
    m.wt("Work out the infusion.", 74, 18, "units", 1332, ask="How much is it each hour, in", check="the order ends in /h, so this is D for the infusion.")
    m.inf("", "", 1332, "units", "h", 25000, "units", 250, 13, stem="What rate will you set on the pump, in mL/h?")
    m.inf("", "", 1332 - 150, "units", "h", 25000, "units", 250, 12, "D = 1332 − 150 = 1182 units. ", stem="After a blood test, the protocol says to <strong>decrease the infusion by 150 units/h</strong>. What is the new rate, in mL/h?")
    import ch13
    m.lead("Case 2: Two blood tests in one shift", [("Patient", "49 years old, clot in the right leg"), ("Weight", "81 kg"), ("Heparin infusion", "running at 1350 units/h"), ("aPTT at 1000", "52 seconds"), ("Platelets", "212 × 10⁹/L")],
           [(("The vial says", "heparin 1000 units/mL<small>10 mL vial</small>"), ("The bag says", HEP2))])
    m._lead += ch13.protocol_table("Table 13.3 (repeated) An example heparin protocol")
    P = {r[0]: r for r in ch13.PROTOCOL}
    low, high = P["Less than 60"], P["145 to 160"]
    assert low[1] == 5000 and low[3] == 150 and high[2] == 30 and high[3] == -100
    m.num("Look at the aPTT that was taken at 10 in the morning. What is the extra dose, in mL from the vial?", 5, "mL", "52 is in the row “Less than 60”. D = 5000 units, H = 1000 units, Q = 1 mL.", "5000 ÷ 1000 × 1 = 5", "the vial holds 10 mL, so one vial is enough.", low[1] / 1000)
    m.num("What is the new dose of the infusion, in units each hour?", 1500, "units", "the same row says to increase by 150 units/h.", "1350 + 150 = 1500", "the blood clots too fast, so the dose goes up.", 1350 + low[3])
    m.num("What rate will you set on the pump, in mL/h?", 15, "mL/h", "D = 1500 units, H = 25 000 units, Q = 250 mL.", "1500 ÷ 25000 × 250 = 15", "backwards: 15 ÷ 250 × 25000 = 1500 units each hour.", 1500 / 25000 * 250)
    m.num("At 1600 the aPTT is <strong>149 seconds</strong>. You stop the infusion for 30 minutes, as the protocol says. At what rate do you start it again, in mL/h?", 14, "mL/h", "149 is in the row 145 to 160: decrease by 100 units/h. The dose was 1500 units/h.", "1500 − 100 = 1400. 1400 ÷ 25000 × 250 = 14", "start from the dose that was running, 1500, not from 1350.", (1500 + high[3]) / 25000 * 250)
    m.mc("For the aPTT of 149 seconds, you stop the infusion at <strong>1645</strong>. This protocol counts the 6 hours from the time you <strong>start it again</strong>. When do you start it again, and when is the next aPTT due?", ["Start at 1715. The next aPTT is due at 2315.", "Start at 1715. The next aPTT is due at 2245.", "Start at 1745. The next aPTT is due at 2345.", "Start at 1645. The next aPTT is due at 2245."], "a",
         "<strong>A is correct.</strong> 1645 + 30 minutes = 1715. The next aPTT is 6 hours after you start it again: 1715 + 6 hours = 2315. Write both times down. <strong>B is incorrect:</strong> it counts the 6 hours from the time you stopped. <strong>C is incorrect:</strong> the row says 30 minutes, not 60. <strong>D is incorrect:</strong> it leaves out the 30 minutes.")
    assert 3 / 250 * 25000 == 300
    m.mc("A note on the unit says: <strong>“aPTT less than 60: go up by 3 mL/h.”</strong> It was written for bags of 25 000 units in 500 mL. What would 3 mL/h more of this patient’s bag give?", ["150 units more each hour, as the protocol says", "75 units more each hour, half of the change", "300 units more each hour, double the change", "3 units more each hour, almost no change"], "c",
         "<strong>C is correct.</strong> 3 ÷ 250 × 25000 = 300 units each hour. The protocol says 150. <strong>A is incorrect:</strong> that is true only for the 500 mL bag. <strong>B is incorrect:</strong> this bag is stronger, so each mL gives more, not less. <strong>D is incorrect:</strong> 3 is the number of mL, not units.")


def case14(m):
    m.lead("Case 1: A 12-hour shift", [("Patient", "66 years old, heart failure, 60 kg"), ("Fluid restriction", "1500 mL in 24 hours, by mouth and IV together"), ("Weight yesterday / today", "60.0 kg / 61.2 kg"), ("Breakfast", "tea 180 mL, toast, half of a 250 mL milk"), ("Lunch", "soup 160 mL, sandwich, water 120 mL"), ("IV", "20 mL/h for 12 hours"), ("Urine, 12 hours", "110 mL, 95 mL and 95 mL")], [])
    m.num("What is the intake <strong>by mouth</strong>, in mL?", 585, "mL", "tea, milk, soup and water. Toast and the sandwich do not count.", "250 ÷ 2 = 125. 180 + 125 + 160 + 120 = 585", "only what the patient really drank.", 180 + 125 + 160 + 120)
    m.num("What is the <strong>total</strong> intake, in mL?", 825, "mL", "by mouth = 585 mL, IV = 20 mL/h for 12 hours.", "20 × 12 = 240. 585 + 240 = 825", "IV fluid counts as intake.", 825)
    m.num("How many mL are left in the fluid restriction for the next 12 hours?", 675, "mL", "limit = 1500 mL, intake = 825 mL.", "1500 − 825 = 675", "825 + 675 = 1500.", 675)
    m.num("What is the urine output in mL/h?", 25, "mL/h", "urine = 110 + 95 + 95 = 300 mL, time = 12 hours.", "300 ÷ 12 = 25", "for this patient, 0.5 mL/kg each hour is 30 mL/h. 25 is below it.", 25)
    m.mc("What do these numbers tell you?", ["The patient is dry and needs more to drink.", "Fluid is building up. Assess and report.", "Nothing yet. One shift is too short to tell.", "Fluid is coming off, as planned in heart failure."], "b", "<strong>B is correct.</strong> 825 − 300 = +525 mL, urine output 25 mL/h, and a weight gain all point to fluid building up. Assess and report. <strong>A is incorrect:</strong> the balance is positive. <strong>C is incorrect:</strong> waiting is not safe in heart failure. <strong>D is incorrect:</strong> intake is bigger than output.")


# =================================================================== mixed review after each part
def part1(m):
    m.review = "1"
    m.num("You are drawing up an injection. Your calculator shows <strong>0.925 mL</strong>. What do you round it to?", 0.93, "mL", "under 1 mL keeps two decimal places.", "", "the next digit is 5, so round up.", rnd(0.925, 2), raw=0.925)
    m.review = "2"
    m.conv("The order is for 0.3 g. The label is in mg. Change <strong>0.3 g</strong> to mg.", 0.3, "g", "mg", 300)
    m.conv("The order is for 37.5 mcg. The label is in mg. Change <strong>37.5 mcg</strong> to mg.", 37.5, "mcg", "mg", 0.0375)
    m.lb(163, 74.1)
    m.review = "3"
    m.num("Label: <strong>diphenhydramine oral liquid 12.5 mg/5 mL · 50 mL bottle</strong>. What is the quantity (Q)?", 5, "mL", "the strength is 12.5 mg in 5 mL.", "", "the 50 mL bottle size is not part of the strength.", 5)
    m.num("Label: <strong>bupivacaine 0.25%</strong>. How many mg are in each mL?", 2.5, "mg", "0.25% is 0.25 g in 100 mL.", "0.25 × 10 = 2.5", "the long way: 0.25 g is 250 mg, and 250 ÷ 100 = 2.5. It is the same. Write 2.5, not 2.50.", 0.25 * 1000 / 100)
    m.review = "1 and 3"
    m.mc("An order reads <strong>MS 5.0 mg subcut q4h PRN pain</strong>. How many problems must be fixed before you give it?", ["None: every part is there", "One: the zero after the decimal point", "Two: the MS and the zero after the point", "Two: the MS and the missing route"], "c", "<strong>C is correct.</strong> MS can mean morphine sulfate or magnesium sulfate, and 5.0 can be read as 50. Ask the prescriber. <strong>A, B and D are incorrect:</strong> both problems need fixing, and the route (subcut) is there.")
    m.review = "2 and 3"
    m.mc("Order: <strong>levothyroxine 0.05 mg PO daily</strong>. Which label matches the dose?", ["levothyroxine 5 mcg tablets", "levothyroxine 50 mcg tablets", "levothyroxine 500 mcg tablets", "liothyronine 50 mcg tablets"], "b", "<strong>B is correct.</strong> 0.05 × 1000 = 50 mcg. <strong>A and C are incorrect:</strong> each is ten times out. <strong>D is incorrect:</strong> liothyronine is a different drug with a look-alike name.")


def part2(m):
    m.review = "4"
    m.tab("metformin 0.85 g PO twice a day", "metformin 850 mg tablets", 0.85, "g", 850, "mg", 1)
    m.tab("captopril 37.5 mg PO three times a day", "captopril 25 mg scored tablets", 37.5, "mg", 25, "mg", 1.5)
    m.review = "5"
    m.liq("sulfamethoxazole-trimethoprim, dosed as trimethoprim 60 mg PO twice a day", "trimethoprim 40 mg/5 mL in the combined suspension · 100 mL bottle", 60, "mg", 40, "mg", 5, 7.5, "D is one and a half times H, so the answer is one and a half times 5 mL.")
    m.review = "6"
    m.liq("morphine 3 mg subcut every 4 hours as needed for pain", "morphine 10 mg/mL · 1 mL ampoule", 3, "mg", 10, "mg", 1, 0.3, "D is smaller than H, so the answer is less than 1 mL.")
    m.liq("naloxone 100 mcg IV now", "naloxone 0.4 mg/mL · 1 mL vial", 100, "mcg", 0.4, "mg", 1, 0.25, "D was changed to mg first. It is smaller than H, so the answer is less than 1 mL.")
    m.review = "7"
    m.liq("cefazolin 850 mg IM now", "cefazolin 1 g vial · add 2.5 mL sterile water for injection · final strength 334 mg/mL", 850, "mg", 334, "mg", 1, 2.5, "the 1 g and the diluent are not used. It is under 3 mL for one IM site.")
    m.review = "5 and 6"
    m.mc("Which tool matches the dose?", ["0.35 mL subcut: a 3 mL syringe", "2.4 mL IM: a 1 mL syringe", "0.35 mL by mouth: a 1 mL syringe for injection", "2.4 mL by mouth: a 3 mL oral syringe"], "d", "<strong>D is correct.</strong> It is an oral syringe, and it is the smallest that holds the dose. <strong>A is incorrect:</strong> under 1 mL needs a 1 mL syringe. <strong>B is incorrect:</strong> it does not fit. <strong>C is incorrect:</strong> never use an injection syringe for an oral dose.")
    m.review = "4 and 5"
    m.lead("Mixed case: Two forms of one drug", [("Patient", "39 years old, seizures"), ("Weight", "82 kg"), ("Swallowing", "safe for tablets on Monday, liquids only from Tuesday"), ("Room", "310")],
           [(("The order says", "levetiracetam 750 mg PO twice a day"), ("Tablet label", "levetiracetam 250 mg tablets<small>120 tablets</small>")), (("Liquid label", "levetiracetam oral solution 100 mg/mL<small>300 mL bottle</small>"),)])
    m.num("On Monday, how many tablets will you give for one dose?", 3, "tablet(s)", "D = 750 mg, H = 250 mg, Q = 1 tablet.", "750 ÷ 250 × 1 = 3", "3 tablets is the most without a red flag.", 3, verb="Give 3 tablets.")
    m.liq_from("On Tuesday, how many mL will you give for one dose?", 750, "mg", 100, "mg", 1, 7.5, "D is bigger than H, so the answer is more than 1 mL. The 300 mL bottle size is not used.")


def part3(m):
    m.review = "8"
    m.wt("A child weighs <strong>19.4 kg</strong>. Order: <strong>ondansetron 0.15 mg/kg IV now</strong>.", 19.4, 0.15, "mg", 2.91, ask="What is the dose in", check="a dose in mg is not rounded. Type the decimal points carefully.")
    m.wt("A child weighs <strong>26 kg</strong>. Order: <strong>clindamycin 30 mg/kg/day PO divided every 8 hours</strong>.", 26, 30, "mg", 260, 3)
    m.review = "9"
    m.num("A child weighs <strong>28 kg</strong>. Reference: <strong>acetaminophen: 10 to 15 mg/kg for each dose</strong>. What is the <strong>highest</strong> safe dose, in mg?", 420, "mg", "weight = 28 kg, high dose per kg = 15 mg.", "28 × 15 = 420", "the lowest is 280 mg.", 420)
    m.mc("A child weighs <strong>27 kg</strong>. Reference: <strong>ibuprofen: 5 to 10 mg/kg for each dose</strong>. Order: <strong>ibuprofen 300 mg PO every 8 hours</strong>. What do you do?", ["Give it. It is inside the range.", "Give it with food, since it is only a little high.", "Give 270 mg.", "Do not give it. Recheck, then contact the prescriber."], "d", "<strong>D is correct.</strong> 27 × 10 = 270 mg is the highest safe dose. 300 mg is above it. <strong>A and B are incorrect:</strong> above the range is not safe. <strong>C is incorrect:</strong> a nurse cannot change the dose.")
    m.review = "8 and 9"
    m.lead("Mixed case: A newborn", [("Patient", "2 days old, possible infection"), ("Weight at birth", "3.41 kg"), ("Weight today", "3.27 kg"), ("Length", "51 cm"), ("Agency policy", "use birth weight until the baby is back above it")],
           [(("The order says", "ampicillin 170 mg IV every 8 hours"), ("The label says", "ampicillin 500 mg vial<small>add 1.8 mL sterile water · final strength 250 mg/mL</small>")), (("The reference says", "ampicillin, first week of life: 50 mg/kg for each dose, every 8 hours. An order within 10% is accepted by this agency."),)])
    m.num("What dose does the reference give, in mg?", 170.5, "mg", "the policy says to use the birth weight: 3.41 kg. Dose per kg = 50 mg.", "3.41 × 50 = 170.5", "the weight is used exactly as charted, not rounded to 3.4.", 170.5)
    m.mc("The order is 170 mg. Is it safe?", ["Yes. The gap is 0.5 mg, well within 10%.", "No. It must be exactly 170.5 mg.", "No. The weight today gives 163.5 mg.", "Yes, but only if it is given once a day."], "a", "<strong>A is correct.</strong> 10% of 170.5 is about 17 mg. The gap is 0.5 mg. <strong>B is incorrect:</strong> the agency accepts a small gap. <strong>C is incorrect:</strong> the policy says to use the birth weight. <strong>D is incorrect:</strong> the reference says every 8 hours.")
    m.liq_from("How many mL will you draw up?", 170, "mg", 250, "mg", 1, 0.68, "D is smaller than H, so the answer is less than 1 mL. The 500 mg and the 1.8 mL are not used.", say="Draw up 0.68 mL. " + "Dilute it and give it as your agency’s IV drug guide says.")


def part4(m):
    m.review = "10"
    m.pump("1000 mL D5W IV over 9 hours", 1000, 111, h=9)
    m.pump("an antibiotic in 250 mL IV over 75 minutes", 250, 200, minutes=75)
    assert hm(800 / 140) == (5, 43)
    m.num("A bag has <strong>800 mL</strong> left. It is running at <strong>140 mL/h</strong>. It will last 5 hours and how many minutes?", 43, "minutes", "volume = 800 mL, rate = 140 mL/h.", f"800 ÷ 140 = {shown4(800 / 140)} Then − 5 = × 60 = {shown4((800 / 140 - 5) * 60)}", "minutes are less than 60.", 43, "the next digit is 8, so round up.")
    m.review = "11"
    m.drip("500 mL normal saline IV over 8 hours", 500, 20, 21, 480, "8 hours × 60 = 480 minutes.")
    m.drip("normal saline IV at 130 mL/h", 130, 10, 22, rate=True)
    m.mc("Two answers for one order are <strong>25 drops/min</strong> and <strong>1500 drops/min</strong>. How do you know which is wrong without a calculator?", ["1500 is right, because the bigger number is safer.", "1500 is wrong. It is 25 drops every second.", "25 is wrong. It is too small for any drip.", "You cannot tell without working it out again."], "b", "<strong>B is correct.</strong> 1500 ÷ 60 is 25 drops every second. The time was left in hours. <strong>A, C and D are incorrect:</strong> 25 drops a minute, a little less than one every two seconds, is a normal drip.")
    m.review = "10 and 11"
    m.lead("Mixed case: The pump stops working", [("Patient", "70 years old, 68 kg"), ("Bag hung at", "0900, full"), ("Pump stopped at", "1300"), ("Allergies", "penicillin")],
           [(("The order says", "normal saline 1000 mL IV over 8 hours"), ("The tubing package says", "10 drops/mL"))])
    m.num("How many mL went in before the pump stopped?", 500, "mL", "1000 ÷ 8 = 125 mL/h. 0900 to 1300 is 4 hours.", "125 × 4 = 500", "half the time, half the bag.", 500)
    raw = 125 * 10 / 60
    m.num("You run the rest by gravity at the same rate. What is the drip rate in drops/min?", 21, "drops/min", "rate = 125 mL/h, drop factor = 10.", f"125 × 10 ÷ 60 = {shown4(raw)}", "the rate did not change. Only the way of giving it did.", rnd(raw, 0), "the next digit is 8, so round up.", raw)


def part5(m):
    m.review = "12"
    m.ins("insulin aspart", 6, "lunch", 15.8, 14)
    m.mc("Which insulin doses may be added into <strong>one</strong> injection?", ["Aspart with supper and glargine at bedtime", "Lispro at breakfast and lispro at lunch", "Aspart for the meal and aspart for the correction, now", "Any two insulins, if the total is under 100 units"], "c", "<strong>C is correct.</strong> Same insulin, same time. <strong>A is incorrect:</strong> they are different insulins. <strong>B is incorrect:</strong> they are given at different times. <strong>D is incorrect:</strong> long-acting insulin is never added to another insulin.")
    m.review = "13"
    m.inf("heparin 1450 units/h IV", HEP5, 1450, "units", "h", 25000, "units", 500, 29)
    m.inf("magnesium sulfate 1 g/h IV", "magnesium sulfate 40 g in 1000 mL", 1, "g", "h", 40, "g", 1000, 25)
    m.inf("norepinephrine 6 mcg/min IV", "norepinephrine 4 mg in 250 mL", 6, "mcg", "min", 4, "mg", 250, 23)
    m.num("Bag: <strong>potassium chloride 20 mmol in 100 mL</strong>. Agency limit: <strong>10 mmol each hour</strong>. What is the fastest rate allowed, in mL/h?", 50, "mL/h", "D = 10 mmol each hour, H = 20 mmol, Q = 100 mL.", "10 ÷ 20 × 100 = 50", "backwards: 50 ÷ 100 × 20 = 10 mmol each hour. This strong bag usually needs a central line.", 50)
    m.lead("Mixed case: Two high-alert drugs", [("Patient", "63 years old, chest pain, diabetes"), ("Weight", "90 kg"), ("Blood glucose at 0800", "11.7 mmol/L"), ("Troponin", "raised"), ("Heparin running", "22 mL/h")],
           [(("The orders say", "heparin 1100 units/h IV<br>insulin lispro 5 units subcut with breakfast, plus correction by the scale (Table 12.2)"), ("The bag says", HEP5))])
    m.num("What dose of heparin is running, in units each hour?", 1100, "units", "rate = 22 mL/h, Q = 500 mL, H = 25\u00a0000 units.", "22 ÷ 500 × 25000 = 1100", "it matches the order.", 1100)
    import ch12
    assert ch12.correction(11.7)[0] == 4
    m.review = "12"
    m.num("How many units of insulin lispro will you give in total with breakfast?", 9, "units", "mealtime dose = 5 units. 11.7 is in the row “10.1 to 12.0”, so the correction is 4 units.", "5 + 4 = 9", "heparin units and insulin units are never added together.", 9)


def part6(m):
    m.review = "14"
    m.num("In one shift a patient has <strong>water 640 mL, IV fluid 480 mL and two IV antibiotics of 50 mL</strong>. What is the total intake in mL?", 1220, "mL", "two antibiotics are 50 × 2 = 100 mL.", "50 × 2 + 640 + 480 = 1220", "every bag counts.", 1220)
    m.review = "10 and 14"
    m.num("An IV ran at <strong>60 mL/h from 0730 to 1500</strong>. How many mL went in?", 450, "mL", "0730 to 1500 is 7 hours and 30 minutes, which is 7.5 hours.", "60 × 7.5 = 450", "30 minutes is 0.5 of an hour, not 0.3.", 450)
    m.review = "8 and 14"
    m.num("A child weighs <strong>18.5 kg</strong>. The order says to report urine output below <strong>1 mL/kg each hour</strong>. The child passed <strong>60 mL in 4 hours</strong>. What is the lowest acceptable output for this child, in mL/h?", 18.5, "mL/h", "weight = 18.5 kg, limit = 1 mL for each kg.", "18.5 × 1 = 18.5", "the child’s output is 60 ÷ 4 = 15 mL/h. That is below it, so report it.", 18.5)
    m.review = "14"
    m.mc("Which one can hide that a patient is <strong>losing fluid</strong>?", ["Rounding a pump rate to a whole number", "Weighing the patient every morning", "Counting IV antibiotics as intake", "Forgetting to record a large emesis"], "d", "<strong>D is correct.</strong> Missing output hides a loss from a patient who is losing fluid. <strong>A is incorrect:</strong> the change is tiny. <strong>B is incorrect:</strong> a daily weight helps you check the balance. <strong>C is incorrect:</strong> they are intake.")
    m.review = "4 and 14"
    m.lead("Mixed case: A water pill", [("Patient", "77 years old, swollen legs"), ("Weight Monday / Tuesday", "83.5 kg / 81.9 kg"), ("Potassium", "3.6 mmol/L"), ("Intake, 24 hours", "1350 mL"), ("Output, 24 hours", "2800 mL")],
           [(("The order says", "furosemide 80 mg PO daily"), ("The label says", "furosemide 40 mg tablets<small>30 tablets</small>"))])
    m.num("How many tablets will you give?", 2, "tablet(s)", "D = 80 mg, H = 40 mg, Q = 1 tablet.", "80 ÷ 40 × 1 = 2", "D is twice H.", 2, verb="Give 2 tablets.")
    m.num("How many mL <strong>more</strong> came out than went in?", 1450, "mL", "intake = 1350 mL, output = 2800 mL.", "1350 − 2800 = −1450", "the balance is −1450 mL. The weight fell by 1.6 kg, which fits: 1 L of fluid weighs about 1 kg.", 1450, verb="1450 mL more came out. The balance is −1450 mL.")


# =================================================================== Survival Test, Form B
def formb(m):
    ids = [[], [], []]

    def done(part):
        start = 30 + sum(len(x) for x in ids)
        ids[part] = [q["id"] for q in m.b.q[start:]]
    # Part 1: Chapters 1 to 7
    m.review = "1"
    m.mc("Which order is safe to use as it is written?", ["insulin glargine 24U subcut at bedtime", "clonazepam 0.5 mg PO at bedtime", "digoxin 125 µg PO daily", "furosemide 40.0 mg PO OD"], "b", "<strong>B is correct.</strong> It has a zero in front, a safe unit and a plain frequency. <strong>A is incorrect:</strong> write units, not U. <strong>C is incorrect:</strong> write mcg. <strong>D is incorrect:</strong> it has a zero at the end, and OD can be read as right eye.")
    m.num("You are drawing up a liquid dose. Your calculator shows <strong>4.349 mL</strong>. What do you round it to?", 4.3, "mL", "1 mL or more keeps one decimal place.", "", "the next digit is 4, so do not change the last digit you keep. Do not round twice.", 4.3, raw=4.349)
    m.review = "2"
    m.lb(119, 54.1)
    m.conv("The order is for 0.0125 mg. The label is in mcg. Change <strong>0.0125 mg</strong> to mcg.", 0.0125, "mg", "mcg", 12.5)
    m.review = "3"
    m.num("Bag label: <strong>dobutamine 250 mg in 250 mL</strong>. A second line reads <strong>1 mg/mL</strong>. If you use H = 250 mg, what is Q?", 250, "mL", "H and Q come from the same strength: 250 mg in 250 mL.", "", "if you use H = 1 mg, then Q = 1 mL. Never mix the two pairs.", 250)
    m.review = "4"
    m.tab("lithium carbonate 0.6 g PO at bedtime", "lithium carbonate 300 mg capsules", 0.6, "g", 300, "mg", 2, "capsule")
    m.tab("hydrocortisone 15 mg PO every morning", "hydrocortisone 10 mg scored tablets", 15, "mg", 10, "mg", 1.5)
    m.review = "5"
    m.liq("ferrous sulfate, dosed as iron 45 mg PO daily", "iron 15 mg/mL drops · 50 mL bottle", 45, "mg", 15, "mg", 1, 3, "D is three times H, so the answer is 3 mL.")
    m.liq("cefixime 170 mg PO daily", "cefixime oral suspension 100 mg/5 mL", 170, "mg", 100, "mg", 5, 8.5, "D is bigger than H, so the answer is more than 5 mL.")
    m.review = "6"
    m.liq("glycopyrrolate 300 mcg subcut every 4 hours as needed", "glycopyrrolate 0.2 mg/mL · 2 mL vial", 300, "mcg", 0.2, "mg", 1, 1.5, "D was changed to mg first. The math is right, but 1.5 mL is over 1 mL for one subcut site. That is a red flag: recheck, then ask.", give_text="1.5 mL. Recheck, then ask before you give it.")
    m.mc("Order: <strong>morphine 2 mg IV now</strong>. The vial in your hand says <strong>hydromorphone 2 mg/mL</strong>. Your answer is 1 mL. What do you do?", ["Give 1 mL. The dose and the strength match.", "Give 0.5 mL first, and see if it is enough.", "Do not give it. It is not the drug ordered.", "Give 1 mL, but push it slowly over 5 minutes."], "c", "<strong>C is correct.</strong> Hydromorphone is several times stronger than morphine. The names look alike, and mix-ups have caused deaths. Get the right drug and report the near miss. <strong>A, B and D are incorrect:</strong> each one gives a drug that was not ordered." + " This is why the drug name comes before the math.")
    m.review = "7"
    m.liq("ampicillin 900 mg IV every 6 hours", "ampicillin 2 g vial · add 6.8 mL sterile water for injection · final strength 250 mg/mL", 900, "mg", 250, "mg", 1, 3.6, "the 2 g and the 6.8 mL are not used. One vial is enough.")
    done(0)
    # Part 2: Chapters 8 to 11
    m.review = "8"
    m.wt("A newborn weighs <strong>3.05 kg</strong>. Order: <strong>gentamicin 4 mg/kg IV daily</strong>.", 3.05, 4, "mg", 12.2, check="the weight was used exactly as charted.", ask="What is the dose in")
    m.wt("A child weighs <strong>66 lb</strong>. Order: <strong>cephalexin 40 mg/kg/day PO in 4 divided doses</strong>.", 30, 40, "mg", 300, 4, lb=66)
    r = dhq(17.6 * 10, "mg", 100, "mg", 5)
    m.num("A child weighs <strong>17.6 kg</strong>. Order: <strong>ibuprofen 10 mg/kg PO every 8 hours as needed for fever</strong>. Label: <strong>ibuprofen 100 mg/5 mL</strong>. How many mL will you give?", 8.8, "mL", "D = 17.6 × 10 = 176 mg, H = 100 mg, Q = 5 mL.", "176 ÷ 100 × 5 = 8.8", "D is bigger than H, so the answer is more than 5 mL.", r["ans"], verb="Give 8.8 mL.")
    m.review = "9"
    m.num("A child weighs <strong>12.8 kg</strong>. Reference: <strong>cefazolin: 25 to 100 mg/kg/day, in 3 divided doses</strong>. What is the <strong>highest</strong> safe amount for the whole day, in mg?", 1280, "mg", "weight = 12.8 kg, high dose per kg = 100 mg.", "12.8 × 100 = 1280", "this is for the whole day, not for one dose.", 1280)
    m.mc("For the same child (<strong>12.8 kg, 25 to 100 mg/kg/day</strong>), the order is <strong>cefazolin 450 mg IV every 8 hours</strong>. What do you do?", ["Do not give it. Contact the prescriber.", "Give it. 450 mg is less than 1280 mg.", "Give it. 1350 mg is close to 1280 mg.", "Give 427 mg, a third of the maximum."], "a", "<strong>A is correct.</strong> 450 × 3 = 1350 mg a day, above the range. <strong>B is incorrect:</strong> it compares one dose to a daily range. <strong>C is incorrect:</strong> close is not inside. <strong>D is incorrect:</strong> a nurse cannot change the dose.")
    m.review = "10"
    m.pump("750 mL Ringer’s lactate IV over 7 hours", 750, 107, h=7)
    m.pump("an antibiotic in 125 mL IV over 50 minutes", 125, 150, minutes=50)
    assert clock_add("1950", 5, 30) == ("0120", 1) and 440 / 80 == 5.5
    m.mc("A bag has <strong>440 mL</strong> left at <strong>1950</strong>. It runs at <strong>80 mL/h</strong>. When will it finish?", ["0050", "0100", "2520", "0120"], "d", "<strong>D is correct.</strong> 440 ÷ 80 = 5.5 hours, which is 5 hours and 30 minutes. 1950 + 5 hours = 2450. Add 30 minutes: 2480. 80 minutes is 1 hour and 20 minutes: 2520. Subtract 2400: 0120. <strong>A is incorrect:</strong> it adds only 5 hours. <strong>B is incorrect:</strong> it adds 5 hours and 10 minutes. <strong>C is incorrect:</strong> the clock stops at 2359.")
    m.review = "11"
    m.drip("500 mL D5W IV over 7 hours", 500, 15, 18, 420, "7 hours × 60 = 420 minutes.")
    m.drip("normal saline IV at 95 mL/h", 95, 20, 32, rate=True)
    done(1)
    # Part 3: Chapters 12 to 14
    m.review = "12"
    m.ins("insulin lispro", 13, "supper", 13.9, 19)
    m.mc("Before breakfast the blood glucose is <strong>4.0 mmol/L</strong>, and the patient feels well. Order: <strong>insulin aspart 6 units subcut with breakfast, plus correction insulin by the scale</strong> (Table 12.2). What does the scale say?", ["Follow the hypoglycemia protocol, because 4.0 is low.", "Give 2 units of correction insulin.", "Give 0 units of correction insulin.", "Give 12 units and call the prescriber."], "c", "<strong>C is correct.</strong> 4.0 is in the row “4.0 to 8.0”: 0 units. It is at the very edge, so make sure breakfast is there before you give the mealtime dose, and follow your agency’s policy. <strong>A is incorrect:</strong> low starts below 4.0 on this scale. <strong>B and D are incorrect:</strong> those rows are for higher readings.")
    m.review = "8 and 13"
    m.inf("heparin 12 units/kg/h IV", HEP2, 80 * 12, "units", "h", 25000, "units", 250, 10, "D = 80 × 12 = 960 units. ", "A patient weighs <strong>80 kg</strong>. ")
    m.review = "13"
    m.inf("nitroglycerin 50 mcg/min IV", "nitroglycerin 100 mg in 250 mL", 50, "mcg", "min", 100, "mg", 250, 8)
    m.inf("amiodarone 0.5 mg/min IV", "amiodarone 900 mg in 500 mL", 0.5, "mg", "min", 900, "mg", 500, 17)
    assert fmt(34 / 500 * 25000) == "1700"
    m.num(f"Bag: <strong>{HEP5}</strong>. The pump is running at <strong>34 mL/h</strong>. The order is <strong>heparin 1400 units/h</strong>. What dose is the patient getting, in units each hour?", 1700, "units", "rate = 34 mL/h, Q = 500 mL, H = 25\u00a0000 units.", "34 ÷ 500 × 25000 = 1700", "that is 300 units more than ordered, a red flag. The rate should be 28 mL/h. Correct it, assess the patient, tell the prescriber and report it.", 1700)
    m.review = "14"
    m.num("Over 12 hours a patient drinks <strong>725 mL</strong> and gets IV fluid at <strong>45 mL/h</strong>. Urine output is <strong>890 mL</strong>. What is the balance in mL?", 375, "mL", "intake = 725 mL by mouth and 45 mL/h for 12 hours.", "45 × 12 = 540. 725 + 540 = 1265. 1265 − 890 = 375", "intake is bigger, so the balance is positive.", 375, verb="+375 mL.")
    m.num("An adult passes <strong>168 mL</strong> of urine in <strong>7 hours</strong>. What is the urine output in mL/h?", 24, "mL/h", "urine = 168 mL, time = 7 hours.", "168 ÷ 7 = 24", "it is below 30 mL/h. Report it.", 24)
    done(2)
    assert [len(x) for x in ids] == [12, 10, 8]
    return ids


# =================================================================== Appendix A
def setA(m):
    import appA
    m.tag = "RN"

    def rate(drug, dose, mg, ml, kg, expect, lb=None):
        c = appA.conc(mg, ml)
        raw, ans, rl = appA.rate(kg, dose, c)
        m.num(f"A patient weighs <strong>{fmt(lb) + ' lb' if lb else fmt(kg) + ' kg'}</strong>. Order: <strong>{drug} {fmt(dose)} mcg/kg/min IV</strong>. Bag: <strong>{drug} {fmt(mg)} mg in {fmt(ml)} mL</strong>. What rate will you set on the pump, in mL/h?", expect, "mL/h",
              f"concentration = {fmt(mg)} × 1000 ÷ {fmt(ml)} = {big(c)} mcg/mL. Weight = {fmt(kg)} kg. Dose = {fmt(dose)} mcg/kg/min.", f"{fmt(kg)} × {fmt(dose)} × 60 ÷ {fmt(c)} = {shown4(raw)}",
              f"backwards: {fmt(ans)} × {fmt(c)} ÷ 60 ÷ {fmt(kg)} = {shown4(ans * c / 60 / kg)} mcg/kg/min.", ans, rl, raw, f"{fmt(lb)} lb ÷ 2.2 = {fmt(kg)} kg." if lb else "", f"Set the pump to {fmt(ans)} mL/h.", fix_first=True)
    rate("dopamine", 4, 800, 500, 68, 10)
    rate("dobutamine", 7.5, 250, 250, 60, 27)
    rate("norepinephrine", 0.05, 8, 250, 96, 9)
    rate("nitroprusside", 0.8, 50, 250, 75, 18, lb=165)
    assert 22 * 1000 / 60 / 55 > 6.6 and 33 * 1000 / 60 / 55 == 10
    m.num("A patient weighs <strong>55 kg</strong>. A dobutamine infusion is running at <strong>33 mL/h</strong>. Bag: <strong>dobutamine 250 mg in 250 mL</strong>. What dose is running, in mcg/kg/min?", 10, "mcg/kg/min", "concentration = 250 × 1000 ÷ 250 = 1000 mcg/mL.", "33 × 1000 ÷ 60 ÷ 55 = 10", "backwards: 55 × 10 × 60 ÷ 1000 = 33 mL/h. That matches the pump.", 55 * 10 * 60 / 1000 / 33 * 10)
    # insulin by infusion
    bag = "insulin regular 100 units in 100 mL"
    m.num(f"Order: <strong>insulin regular 4.5 units/h IV</strong>. Bag: <strong>{bag}</strong>. The pump takes tenths. What rate will you set, in mL/h?", 4.5, "mL/h", "D = 4.5 units each hour, H = 100 units, Q = 100 mL.", "4.5 ÷ 100 × 100 = 4.5", "1 unit is in each mL, so the two numbers match.", 4.5)
    m.num(f"A patient weighs <strong>62 kg</strong>. Order: <strong>insulin regular 0.1 units/kg/h IV</strong>. Bag: <strong>{bag}</strong>. The pump takes tenths. What rate will you set, in mL/h?", 6.2, "mL/h", "D = 62 × 0.1 = 6.2 units each hour, H = 100 units, Q = 100 mL.", "6.2 ÷ 100 × 100 = 6.2", "type the decimal point carefully: 0.1, not 1.", 6.2)
    m.mc("A patient with diabetic ketoacidosis has a potassium of <strong>3.1 mmol/L</strong>. The order is to start insulin by IV infusion. What do you do?", ["Start it. Insulin is the treatment for this.", "Do not start it yet. Tell the prescriber.", "Start it at half the rate, and watch the potassium.", "Give the insulin subcut instead of IV."], "b",
         "<strong>B is correct.</strong> Insulin moves potassium into the cells, so a low potassium falls further. Diabetes Canada says to wait until it is at least 3.3 mmol/L. <strong>A and C are incorrect:</strong> any insulin can lower the potassium to a dangerous level. <strong>D is incorrect:</strong> it is the same drug, and it was not ordered that way.")
    # maintenance fluid
    def mf(kg, expect, plug, per_day):
        v = appA.maint(kg)
        assert abs(v - per_day) < 1e-9
        raw = v / 24
        ans, rl = pump_round(raw)
        m.num(f"A child weighs <strong>{fmt(kg)} kg</strong>. Use the daily formula. What is the maintenance rate, in mL/h?", expect, "mL/h", f"weight = {fmt(kg)} kg.", f"{plug} = {fmt(v)} mL a day. {fmt(v)} ÷ 24 = {shown4(raw)}", "work out the day first, then the hour.", ans, rl, raw)
    mf(8.5, 35, "8.5 × 100", 850)
    mf(16, 54, "10 × 100 = 1000. 6 × 50 = 300. 1000 + 300", 1300)
    mf(34, 74, "1000 + 500 = 1500 for the first 20 kg. 14 × 20 = 280. 1500 + 280", 1780)
    m.lead("Case: A child on IV fluids and an antibiotic", [("Patient", "6 years old, not eating or drinking"), ("Weight", "22 kg"), ("Sodium", "138 mmol/L"), ("Order", "maintenance fluid IV: D5W 0.9% sodium chloride, at the maintenance rate, total fluid"), ("Antibiotic", "50 mL over 30 minutes, every 6 hours")], [])
    v = appA.maint(22)
    assert v == 1540
    m.num("Use the daily formula. How much fluid may the child have in 24 hours, in mL?", 1540, "mL", "weight = 22 kg: 10 kg, then 10 kg, then 2 kg.", "1000 + 500 = 1500. 2 × 20 = 40. 1500 + 40 = 1540", "it is under the usual adult amount of about 2 to 2.5 L.", v)
    m.num("The antibiotic counts as part of the total. How many mL are left for the maintenance fluid in 24 hours?", 1340, "mL", "50 mL every 6 hours is 4 doses in a day.", "50 × 4 = 200. 1540 − 200 = 1340", "“total fluid” means every IV drug counts too.", 1340)
    # doses by body surface area
    i, r, b = appA.bsa(162, 58)
    m.num("A patient is <strong>162 cm</strong> tall and weighs <strong>58 kg</strong>. What is the body surface area in m²? Round to two decimal places.", 1.62, "m²", "height = 162 cm, weight = 58 kg.", f"162 × 58 ÷ 3600 = {shown4(i)} Then press the square root key: {shown4(r)}", "it is close to an average adult, 1.6 to 1.9 m².", b, "keep two decimal places. The next digit is 5, so round up.", raw=r)
    m.num("A patient’s body surface area is <strong>1.85 m²</strong>. The protocol dose is <strong>80 mg/m²</strong>. What is the dose in mg?", 148, "mg", "BSA = 1.85 m², dose for each m² = 80 mg.", "1.85 × 80 = 148", "the BSA is a little less than 2, so the dose is a little less than 160 mg.", rnd(1.85 * 80, 6))
    i, r, b = appA.bsa(96, 14.5)
    assert b == .62 and rnd(b * 10, 6) == 6.2
    m.num("A child is <strong>96 cm</strong> tall and weighs <strong>14.5 kg</strong>. Order: <strong>dexamethasone 10 mg/m² IV now</strong>. Label: <strong>dexamethasone 4 mg/mL</strong>. Round the body surface area to two decimal places. How many mL will you give?", 1.6, "mL", "height = 96 cm, weight = 14.5 kg.", f"96 × 14.5 ÷ 3600 = {shown4(i)} Square root: {shown4(r)}, which rounds to 0.62 m². 0.62 × 10 = 6.2 mg. Then 6.2 ÷ 4 × 1 = 1.55", "6.2 mg is more than 4 mg, so the answer is more than 1 mL.", rnd(6.2 / 4, 1), "one decimal place. The next digit is 5, so round up.", raw=1.55)
    i, r, b = appA.bsa(165, 71.5)
    assert shown4(i) == "3.2770…" and b == 1.81
    m.mc("An adult is 165 cm tall and weighs 71.5 kg. A classmate works out a body surface area of <strong>3.28 m²</strong>. What went wrong?", ["They used the height in cm, not in metres.", "They used the weight in kg, not in pounds.", "They did not press the square root key.", "Nothing. Many adults are more than 3 m²."], "c",
         "<strong>C is correct.</strong> 165 × 71.5 ÷ 3600 = 3.2770… The square root of that is 1.81 m². <strong>A and B are incorrect:</strong> the formula needs cm and kg. <strong>D is incorrect:</strong> an average adult is 1.6 to 1.9 m².")
    assert rnd(1.7 * 175, 6) == 297.5 and rnd((330 - 297.5) / 297.5 * 100, 0) == 11
    m.mc("A patient’s body surface area is <strong>1.7 m²</strong>. The order is <strong>paclitaxel 175 mg/m² = 330 mg</strong>. Your agency allows a gap of up to 5%. What do you do?", ["Give it. 330 mg is a normal dose for this drug.", "Give 297.5 mg, the dose that you worked out.", "Give it, and tell the prescriber at the next visit.", "Do not give it. Call the prescriber about the dose."], "d",
         "<strong>D is correct.</strong> 1.7 × 175 = 297.5 mg. 330 − 297.5 = 32.5, and 32.5 ÷ 297.5 × 100 is about 11%. That is more than 5%. <strong>A and C are incorrect:</strong> the dose does not match the patient. <strong>B is incorrect:</strong> you may not change an order.")


SETS = {1: set1, 2: set2, 3: set3, 4: set4, 5: set5, 6: set6, 7: set7, 8: set8, 9: set9, 10: set10, 11: set11, 12: set12, 13: set13, 14: set14}
CASES = {5: case5, 6: case6, 7: case7, 8: case8, 9: case9, 10: case10, 11: case11, 12: case12, 13: case13, 14: case14}
REVIEWS = {3: (1, "1 to 3", part1), 7: (2, "4 to 7", part2), 9: (3, "8 and 9", part3), 11: (4, "10 and 11", part4), 13: (5, "12 and 13", part5), 14: (6, "14, with some older chapters mixed in", part6)}


CHECK_INTRO = """<p>At work, some doses need a second nurse. This is an <strong>independent double check</strong>. The second nurse works out the dose alone first, and only then looks at the first nurse’s answer.</p>
<p>In these twelve questions, you are the second nurse. Read the order and the label. Work it out yourself. Only then, open the first nurse’s work, and find the first step that is wrong. Some of the work is correct.</p>"""


def second(m):
    """The second check: twelve finished calculations, three each with the mistake in Find, Plug, Round or nowhere."""
    OPTS = ["Find: they used a wrong number or a wrong unit.", "Plug: they used the wrong formula or the wrong keys.", "Round: they rounded the answer in the wrong way.", "Nothing is wrong: you get the same answer too."]
    count = []

    def one(title, cards, work, where, right, why):
        """cards: (heading, text) twice. work: (step, what the first nurse wrote). right: the answer in words."""
        rows = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in work).replace(" = ", "\u00a0=\u00a0")
        m._lead = (f'<h3>{title}</h3><div class="sm-pair">{card(*cards[0])}{card(*cards[1])}</div>'
                   f'<details class="sm-work"><summary>Show the first nurse’s work</summary><div class="tbl"><table><caption>The first nurse’s work</caption><tbody>{rows}</tbody></table></div></details>')
        word = {"a": "The mistake is in Find.", "b": "The mistake is in Plug.", "c": "The mistake is in Round.", "d": "The work is correct."}[where]
        m.mc("Where is the first nurse’s first mistake?", OPTS, where, f"<strong>{where.upper()} is correct.</strong> {word} {why} <strong>The right answer is {right}.</strong>")
        m.b.q[-1]["fresh"] = cards[0][1] + " " + cards[1][1]
        count.append(where)

    O, L = "The order says", "The label says"
    m.review = "5"
    assert 400 / 250 * 5 == 8
    one("An antibiotic liquid", [(O, "cephalexin 400 mg PO every 6 hours"), (L, "cephalexin oral suspension 250 mg/5 mL")],
        [("Find", "D = 400 mg, H = 250 mg, Q = 5 mL"), ("Plug", "400 ÷ 250 × 5 = 8"), ("Round", "Nothing to round"), ("Give", "8 mL")], "d", "8 mL",
        "The units match. 400 mg is between 250 mg and 500 mg, so the answer is between 5 mL and 10 mL.")
    m.review = "6"
    assert 35 / 10 * 4 == 14 and 35 / 10 == 3.5
    one("A diuretic by IV", [(O, "furosemide 35 mg IV now"), (L, "furosemide 10 mg/mL · 4 mL vial")],
        [("Find", "D = 35 mg, H = 10 mg, Q = 4 mL"), ("Plug", "35 ÷ 10 × 4 = 14"), ("Round", "Nothing to round"), ("Give", "14 mL")], "a", "3.5 mL",
        "4 mL is all the liquid in the vial. The 10 mg is in 1 mL, so Q = 1 mL. 35 ÷ 10 × 1 = 3.5. A clue: 14 mL is more than three full vials.")
    assert 15 / 30 == .5 and 30 / 15 == 2
    one("An injection for pain", [(O, "ketorolac 15 mg IM now"), (L, "ketorolac 30 mg/mL")],
        [("Find", "D = 15 mg, H = 30 mg, Q = 1 mL"), ("Plug", "30 ÷ 15 × 1 = 2"), ("Round", "Nothing to round"), ("Give", "2 mL")], "b", "0.5 mL",
        "They typed H ÷ D. It is D ÷ H × Q: 15 ÷ 30 × 1 = 0.5. A clue: the dose is less than 30 mg, so it must be less than 1 mL.")
    assert rnd(1.3 / 2, 2) == .65
    one("A small dose of an opioid", [(O, "morphine 1.3 mg IV now"), (L, "morphine 2 mg/mL")],
        [("Find", "D = 1.3 mg, H = 2 mg, Q = 1 mL"), ("Plug", "1.3 ÷ 2 × 1 = 0.65"), ("Round", "0.65 becomes 0.7"), ("Give", "0.7 mL")], "c", "0.65 mL",
        "A dose under 1 mL keeps two decimal places. 0.65 already has two. Use a 1 mL syringe.")
    m.review = "7"
    assert 1.2 * 1000 / 100 == 12 and rnd(1.2 / 100, 3) == .012
    one("An antibiotic after mixing", [(O, "ceftriaxone 1.2 g IV daily"), ("The label says, after mixing", "ceftriaxone 100 mg/mL")],
        [("Find", "D = 1.2, H = 100, Q = 1 mL"), ("Plug", "1.2 ÷ 100 × 1 = 0.012"), ("Round", "0.012 becomes 0.01"), ("Give", "0.01 mL")], "a", "12 mL",
        "They left out the units, so they did not see that D is in g and H is in mg. Fix that first: 1.2 × 1000 = 1200 mg. Then 1200 ÷ 100 × 1 = 12. A clue: nobody can measure 0.01 mL.")
    m.review = "8"
    assert lb_to_kg(37.4) == 17 and 17 * 8 == 136 and rnd(37.4 * 8, 1) == 299.2
    one("A child’s dose by weight", [(O, "ibuprofen 8 mg/kg PO now"), ("The chart says", "Weight 37.4 lb")],
        [("Find", "Weight = 37.4 kg, dose = 8 mg for each kg"), ("Plug", "37.4 × 8 = 299.2"), ("Round", "299.2 becomes 299"), ("Give", "299 mg")], "a", "136 mg",
        "The weight is in pounds, not in kg. 37.4 ÷ 2.2 = 17 kg. Then 17 × 8 = 136. The first answer is more than double the dose.")
    assert 13.5 * 80 == 1080 and 1080 / 2 == 540
    one("A daily dose, divided", [(O, "amoxicillin 80 mg/kg/day PO in 2 divided doses"), ("The chart says", "Weight 13.5 kg")],
        [("Find", "Weight = 13.5 kg, dose = 80 mg for each kg for the whole day, 2 doses in a day"), ("Plug", "13.5 × 80 = 1080"), ("Round", "Nothing to round"), ("Give", "1080 mg for each dose")], "b", "540 mg for each dose",
        "1080 mg is for the whole day. They found the 2 doses but did not divide: 13.5 × 80 ÷ 2 = 540.")
    m.review = "10"
    assert 225 / 90 * 60 == 150 and 150 * 1.5 == 225
    one("An infusion of 90 minutes", [(O, "an antibiotic in 225 mL IV over 90 minutes"), ("The pump needs", "a rate in mL/h")],
        [("Find", "Volume = 225 mL, time = 90 minutes"), ("Plug", "225 ÷ 90 × 60 = 150"), ("Round", "Nothing to round"), ("Set", "150 mL/h")], "d", "150 mL/h",
        "The time is in minutes, so × 60 is right. Backwards: 90 minutes is 1.5 hours, and 150 × 1.5 = 225 mL.")
    assert pump_round(80 / 45 * 60)[0] == 107 and rnd(80 / 45, 1) == 1.8
    one("A short infusion", [(O, "an antibiotic in 80 mL IV over 45 minutes"), ("The pump needs", "a rate in mL/h")],
        [("Find", "Volume = 80 mL, time = 45 minutes"), ("Plug", "80 ÷ 45 = 1.7777…"), ("Round", "1.7777… becomes 2"), ("Set", "2 mL/h")], "b", "107 mL/h",
        "They forgot × 60. 80 ÷ 45 × 60 = 106.6666… A clue: at 2 mL/h, the bag would take 40 hours.")
    assert pump_round(1000 / 7)[0] == 143
    one("A litre over 7 hours", [(O, "1000 mL Ringer’s lactate IV over 7 hours"), ("The pump needs", "a rate in mL/h, as a whole number")],
        [("Find", "Volume = 1000 mL, time = 7 hours"), ("Plug", "1000 ÷ 7 = 142.8571…"), ("Round", "142.8571… becomes 142"), ("Set", "142 mL/h")], "c", "143 mL/h",
        "The next digit is 8. That is 5 or more, so round up. This mistake is small, but the check is the same: say what you found, and fix it.")
    m.review = "11"
    assert pump_round(600 * 15 / 480)[0] == 19 and 600 * 15 / 480 == 18.75
    one("A gravity drip", [(O, "600 mL normal saline IV over 8 hours"), ("The tubing says", "15 drops/mL")],
        [("Find", "Volume = 600 mL, drop factor = 15, time = 8 × 60 = 480 minutes"), ("Plug", "600 × 15 ÷ 480 = 18.75"), ("Round", "18.75 becomes 18"), ("Set", "18 drops/min")], "c", "19 drops/min",
        "A drip rate is a whole number. The next digit is 7. That is 5 or more, so round up.")
    m.review = "13"
    assert rnd(1350 / 25000 * 500, 6) == 27
    one("A heparin infusion", [(O, "heparin 1350 units/h IV"), (L, "heparin 25 000 units in 500 mL")],
        [("Find", "D = 1350 units each hour, H = 25 000 units, Q = 500 mL"), ("Plug", "1350 ÷ 25000 × 500 = 27"), ("Round", "Nothing to round"), ("Set", "27 mL/h")], "d", "27 mL/h",
        "The dose is for each hour, so there is no × 60. Backwards: 27 ÷ 500 × 25000 = 1350 units each hour. A correct answer still needs the full check, every time.")
    assert sorted(count) == list("aaabbbcccddd")
    m.review = ""


def extend(n, pages, bank):
    """Add the extra question pages to a chapter's pages. Returns the new list of pages."""
    pages = [tuple(p) for p in pages]
    scale = ""
    if n in (12, 13):
        import ch12
        scale = ch12.scale_table("Table 12.2 (repeated) An example correction scale")
    if n == "B":
        return [p + ([q["id"] for q in bank.q],) if p[0] == "practice" else p for p in pages]
    old = [q["id"] for q in bank.q]

    def new(fn, tag="Core"):
        a = len(bank.q)
        fn(More(bank, tag))
        return [q["id"] for q in bank.q[a:]]

    if n == 15:
        a, b, c = formb(More(bank))
        import ch12
        scale = ch12.scale_table("Table 12.2 (repeated) An example correction scale")
        at = next(i for i, p in enumerate(pages) if p[0] == "after")
        extra = [("practice-b1", "Form B, Part 1: Questions 31 to 42", "questions", "<p>Chapters 1 to 7. Twelve questions, all with new numbers.</p>", a),
                 ("practice-b2", "Form B, Part 2: Questions 43 to 52", "questions", "<p>Chapters 8 to 11. Ten questions.</p>", b),
                 ("practice-b3", "Form B, Part 3: Questions 53 to 60", "questions", "<p>Chapters 12 to 14. Eight questions. Questions 53 and 54 use this example scale (Table 12.2).</p>" + scale, c)]
        # which chapter each question comes from: read from the "Review" line of its solution
        by = {}
        for q in bank.q:
            ch = int(re.findall(r'href="SM(\d\d)_', q["rat"][q["rat"].rindex("Review "):])[-1])
            q["rev"] = ch
            by.setdefault(ch, ([], []))[q["n"] > 30].append(str(q["n"]))
        assert sorted(by) == list(range(1, 15)), "Form A and Form B must cover every chapter"
        tb = table("Table 15.4 Which chapter each question comes from", ["Chapter", "Form A", "Form B"],
                   [[f"{ch_link(c)}: {TITLES[c]}", ", ".join(a1), ", ".join(b1)] for c, (a1, b1) in sorted(by.items())], row_head=True)
        aft = list(pages[at])
        assert aft[3].count("<!--which chapter-->") == 1
        aft[3] = aft[3].replace("<!--which chapter-->", tb)
        pages[at] = tuple(aft)
        done = len(bank.q)
        second(More(bank))
        assert done == 60 and len(bank.q) == 72
        chk = ("practice-check", "The Second Check: Questions 61 to 72", "questions", CHECK_INTRO, [q["id"] for q in bank.q[60:]])
        return pages[:at] + extra + pages[at:at + 1] + [chk] + pages[at + 1:]
    i = next(i for i, p in enumerate(pages) if p[0] == "practice")
    pid, title, kind, body = pages[i][:4]
    pages[i] = (pid, "Practice Set 1", kind, body, old)
    if n == "A":
        pages.append(("practice-2", "Practice Set 2", "questions", "<p>New numbers for the whole appendix. Every question shows the full solution.</p>", new(setA, "RN")))
        return pages
    pages.append(("practice-2", "Practice Set 2", "questions", INTRO2 + (scale if n == 12 else ""), new(SETS[n])))
    if n in CASES:
        pages.append(("practice-cases", "Cases: Chart, Order, Label", "questions", CASE_INTRO + (scale if n == 12 else ""), new(CASES[n])))
    if n in REVIEWS:
        num, chs, fn = REVIEWS[n]
        pages.append(("practice-review", f"Part {num} Mixed Review", "questions",
                      f"<p>You have finished Part {num}. This review mixes Chapter{'' if chs.startswith('14') else 's'} {chs}. Nothing tells you which formula to use. That is the point. If you are stuck, <a class='xref' href='{FILES[15]}#which'>Which Formula?</a> shows how to choose. Every question shows the full solution and the chapter to review.</p>".replace("='", '="').replace("' href", '" href').replace("'>", '">') + (scale if n == 13 else ""), new(fn)))
    return pages
