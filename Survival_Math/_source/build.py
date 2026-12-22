#!/usr/bin/env python3
"""Build Survival Math: the contents page and every finished chapter.

Usage: python3 build.py <reference_chapter.html> <out_dir>
The reference chapter is one live chapter from opensourcenursing.ca. Only its
<style> blocks (site colours, fonts, buttons) are reused, so the new pages match the site.
"""
import sys, html
from pathlib import Path
import figures
from lib import PDF_FILE, Shell, BOOK, AUTHOR, FILES, TITLES, TOC_FILE, SHEET_FILE, GLOSS_FILE, APPX_FILE, APPX_TITLE, FOOTER, fmt, table
import ch01, ch02, ch03, ch04, ch05, ch06, ch07, ch08, ch09, ch10, ch11, ch12, ch13, ch14, ch15, appA

shell = Shell(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

for mod in (ch01, ch02, ch03, ch04, ch05, ch06, ch07, ch08, ch09, ch10, ch11, ch12, ch13, ch14, ch15, appA):
    name, doc, bank = mod.build(shell)
    (OUT / name).write_text(doc, encoding="utf-8")
    print(f"{name}  {len(doc):,} bytes  questions={len(bank.q)}  answers={bank.summary()}")

# ----------------------------------------------------------------- contents page
# sanity-check the example numbers behind the outline's formulas
assert fmt(1200 / 25000 * 500) == "24"
assert fmt(round(70 * 5 * 60 / (400000 / 250), 1)) == "13.1"

PARTS = [
    ("Part 1: Before You Calculate", "Start here. Three chapters with little or no formula. Come back to them any time.", [
        (1, "No formula. The three steps used in every chapter, calculator habits and rounding rules."),
        (2, "Big unit to small unit: × 1000<br>Small unit to big unit: ÷ 1000<br>lb ÷ 2.2 = kg"),
        (3, "No formula. Where to find D, H and Q."),
    ]),
    ("Part 2: The One Formula", "One formula, four chapters. Only Q changes.", [
        (4, "D ÷ H × Q<br>Q = 1 tablet or capsule"),
        (5, "D ÷ H × Q<br>Q = mL"),
        (6, "D ÷ H × Q<br>then round to the syringe"),
        (7, "Mix as the label says, then D ÷ H × Q with the final strength"),
    ]),
    ("Part 3: Doses by Weight", "", [
        (8, "kg × dose per kg = dose"),
        (9, "kg × low dose per kg and kg × high dose per kg<br>Is the order in between?"),
    ]),
    ("Part 4: IV Fluids", "", [
        (10, "mL ÷ hours = mL/h<br>mL ÷ mL/h = hours"),
        (11, "mL × drop factor ÷ minutes = drops/min"),
    ]),
    ("Part 5: High-Alert Medications", "The one formula comes back for infusions.", [
        (12, "No formula. Units, reading a correction scale and adding doses."),
        (13, "D ÷ H × Q<br>dose per hour ÷ drug in the bag × mL in the bag = mL/h<br>× 60 for a dose each minute"),
    ]),
    ("Part 6: Everyday Numbers", "", [
        (14, "Intake − output = balance"),
        (15, "Mixed practice test covering every chapter."),
    ]),
]
def level(href, n, title, fx, extra=""):
    """One chapter as a row: its number, its title and its formula."""
    cls = "fx" if not fx.startswith(("No formula", "Mixed", "Mix as")) else "fx plain"
    label = "Appendix " if n == "A" else "Chapter "
    return (f'<li class="sm-lv"><a class="sm-lva" href="{href}"><span class="no"><span class="sr-only">{label}</span>{n}</span>'
            f'<span class="ti">{html.escape(title)}{extra}</span><span class="{cls}">{fx}</span></a></li>\n')


rows = ""
for part, sub, chs in PARTS:
    rows += f'<h2 class="sm-part">{part}{f"<small>{sub}</small>" if sub else ""}</h2>\n<ul class="sm-levels">\n'
    for n, fx in chs:
        rows += level(FILES[n], n, TITLES[n], fx)
    rows += "</ul>\n"
NCH = sum(len(c) for _, _, c in PARTS)
assert NCH == len(FILES) == 15

contents = shell.head(f"{BOOK} · OpenSourceNursing.ca",
                      "Survival Math: A Canadian Open Text. Medication math for practical nursing and registered nursing students: one formula per chapter, calculator keys and safety checks.", file=TOC_FILE) + f"""
<body>
{shell.header(False)}
<main id="main" tabindex="-1" class="sm-wide sm-toc">
<div class="osn-open">
<div class="sm-title">
<div class="sm-cover" aria-hidden="true">{figures.cover("Andrew Lee", "BEd, BN, MN, RN, CCN(C)", "First edition, December 2026")}</div>
<div>
<p class="osn-kicker">OpenSourceNursing.ca · First Edition, December 2026</p>
<h1 class="osn-h1">Survival Math: A Canadian Open Text</h1>
<p class="osn-by">{AUTHOR} · Open Source Nursing · CC BY-NC-SA 4.0</p>
<p class="osn-x-row"><a class="osn-x-btn primary" href="{FILES[1]}">Start with Chapter 1 →</a><a class="osn-x-btn" href="{SHEET_FILE}">Formula sheet</a><a class="osn-x-btn" href="{FILES[15]}">The Survival Test</a><a class="osn-x-btn" href="{PDF_FILE}" download>Download the book (PDF, 2 MB)</a></p>
</div></div>
<p class="osn-lead">You survive your training. Your patients survive because you check every calculation.</p>
<p class="osn-lead">This book assumes you always have a calculator. Most chapters teach one formula. Every chapter has worked examples that show which keys to press. Chapters 1 to 14 also have survival checks, a practice tool, a one-screen survival card, two practice sets with full solutions, and a mixed review after each part. From Chapter 5, cases give you a chart, an order and a label. Do the chapters in order, one at a time. Plan about an hour for each, with its practice questions. You are done when you have taken the Survival Test (Chapter 15) and reviewed every question you missed.</p>
<h2 class="osn-h2">Every chapter works the same way</h2>
<ul class="osn-how">
<li><strong>Find.</strong> Find the numbers on the order and the label.</li>
<li><strong>Plug.</strong> Type them into the right formula on your calculator.</li>
<li><strong>Check.</strong> Ask the survival questions before you give anything.</li>
</ul>
<p>Every chapter is for all students. Registered nursing students also have Appendix A, on titrated infusions, IV insulin and maintenance fluids for children.</p>
</div>
<h2 style="margin-top:2.2rem">The {NCH} chapters</h2>

{rows}
<h2 class="sm-part">Appendix for RN students</h2>
<ul class="sm-levels">
{level(APPX_FILE, "A", APPX_TITLE, "mcg/mL first, then kg × dose × 60 ÷ mcg/mL = mL/h", ' <span class="badge rn">RN</span>')}</ul>
<h2 class="sm-part">Back of the book</h2>
<p>The formula sheet puts every formula in the book in one place you can print. It also has the conversion table, the rounding rules, safe ways to write a dose and the red flags. The glossary has every key term.</p>
<p class="osn-x-row"><a class="osn-x-btn primary" href="{SHEET_FILE}">Open the formula sheet →</a><a class="osn-x-btn" href="{GLOSS_FILE}">Glossary</a></p>
</main>
{FOOTER}
</body>
</html>
"""
(OUT / TOC_FILE).write_text(contents, encoding="utf-8")
print(TOC_FILE, f"{len(contents):,} bytes")


# ----------------------------------------------------------------- back of the book: the formula sheet
def L(n, text=None):
    return f'<a class="xref" href="{FILES[n]}">{text or n}</a>'

FORMULAS = [
    [L(2), "Changing units", "Big unit to small unit: × 1000<br>Small unit to big unit: ÷ 1000<br>lb ÷ 2.2 = kg<br>hours × 60 = minutes<br>minutes ÷ 60 = hours<br>percent = g in 100 mL<br>1:1000 = 1 mg/mL; 1:10 000 = 0.1 mg/mL (Chapter 3)"],
    [f"{L(4)} to {L(7)}", "Tablets, capsules, oral liquids, injections and mixed powders", "D ÷ H × Q = amount to give<br>D = dose ordered, H = dose on hand, Q = what H comes in. H and Q come from the same strength.<br>Mixed powder: H and Q come from the final strength. The amount in the vial is not H. The amount of diluent is not Q."],
    [L(8), "A dose by weight", "kg × dose per kg = dose<br>For a daily dose: kg × dose per kg ÷ doses in a day = each dose<br>Every 12 h: 2. Every 8 h: 3. Every 6 h: 4. Every 4 h: 6.<br>Need mL? The answer is D. Then D ÷ H × Q."],
    [L(9), "A safe range for a child", "kg × low dose per kg = lowest safe dose<br>kg × high dose per kg = highest safe dose<br>Is the order in between?<br>Range per day? ordered dose × doses in a day = daily total. Compare that.<br>The maximum always wins."],
    [L(10), "An IV pump, and how long a bag will last", "mL ÷ hours = mL/h<br>mL ÷ minutes × 60 = mL/h<br>mL ÷ mL/h = hours<br>part of an hour × 60 = minutes<br>Finish time: add the hours, then the minutes. 60 minutes or more: subtract 60, add 1 hour. Past 2359: subtract 2400."],
    [L(11), "A gravity drip", "mL × drop factor ÷ minutes = drops/min<br>mL/h × drop factor ÷ 60 = drops/min<br>60-drop tubing: drops/min = mL/h"],
    [L(12), "Insulin", "No formula. Find the row on the scale.<br>U-100 means 100 units in 1 mL.<br>mealtime dose + correction dose = total, only for the same insulin at the same time<br>Insulin stays in units. Use an insulin syringe, never a mL syringe."],
    [L(13), "Heparin and other infusions ordered by dose", "D ÷ H × Q = mL/h<br>D = dose per hour. H and Q come from the strength on the bag, such as 25 000 units in 500 mL.<br>By weight: kg × dose per kg first. The answer is D.<br>For a dose ordered for each minute: D ÷ H × Q × 60 = mL/h<br>Backwards: mL/h ÷ mL in the bag × drug in the bag = dose per hour (÷ 60 for a dose each minute)"],
    [L(14), "Intake and output", "intake − output = balance<br>mL/h × hours = mL<br>ounces × 30 = mL<br>urine in mL ÷ hours = mL/h<br>fluid limit − intake so far = mL left"],
    [f'<a class="xref" href="{APPX_FILE}">A</a> <span class="badge rn">RN</span>', "A titrated infusion by weight, IV insulin, and a child’s maintenance fluid", "mg in the bag × 1000 ÷ mL in the bag = mcg/mL<br>kg × dose × 60 ÷ mcg/mL = mL/h<br>Backwards: mL/h × mcg/mL ÷ 60 ÷ kg = mcg/kg/min<br>Ordered in mcg/min with no weight: D ÷ H × Q × 60, as in Chapter 13<br>IV insulin: units/h ÷ units in the bag × mL in the bag = mL/h<br>Child’s fluid for 24 h: 100 mL/kg for the first 10 kg, 50 mL/kg for the next 10 kg, 20 mL/kg after that. Then ÷ 24 = mL/h"],
]
def fxcell(f):
    """A line that ends as a sentence (. or ?) gets class say, so print can set it in the plain font."""
    return "<br>".join(f'<span class="say">{x}</span>' if x.rstrip().endswith((".", "?")) else x for x in f.split("<br>"))
frows = "".join(f'<tr><td>{c}</td><td>{u}</td><td class="fx">{fxcell(f)}</td></tr>\n' for c, u, f in FORMULAS)

sheet = shell.head(f"Formula Sheet · {BOOK}",
                   "The Survival Math formula sheet: every formula in the book in one place, with the conversion table, rounding rules, safe ways to write a dose and the red flags.", file=SHEET_FILE) + f"""
<body>
{shell.header(False)}
<main id="main" tabindex="-1" class="sm-wide sm-sheet">
<div class="osn-open">
<p class="osn-kicker">{html.escape(BOOK)} · Back of the book</p>
<h1 class="osn-h1">Formula Sheet</h1>
<p class="osn-by">{AUTHOR} · Open Source Nursing · First Edition, December 2026 · CC BY-NC-SA 4.0</p>
<p class="osn-x-row"><button class="osn-x-btn primary" type="button" onclick="window.print()">Print this page</button><a class="osn-x-btn" href="{GLOSS_FILE}">Glossary</a><a class="osn-x-btn" href="{TOC_FILE}">All chapters</a></p>
<p class="osn-lead">Every formula in the book in one place. Every formula is typed left to right, in the order it is written.</p>
</div>

<h2>The three steps</h2>
<ol class="steps">
<li><strong>Find</strong> the numbers on the order and the label. Write them down with their units.</li>
<li><strong>Plug</strong> them into the right formula on your calculator.</li>
<li><strong>Check</strong> that the answer makes sense and is safe, before you give anything.</li>
</ol>
<p>Two small steps are part of them. <strong>Fix</strong>: when you Find, read each unit. If a unit is not the one you need, change it before you Plug. <strong>Round</strong>: after you Plug, round once, at the end.</p>

<h2>The formulas</h2>
<div class="tbl" role="region" tabindex="0" aria-label="Every formula in Survival Math"><table>
<caption>Every formula in Survival Math</caption>
<thead><tr><th scope="col" style="width:7.5rem">Chapter</th><th scope="col" style="width:28%">Use it for</th><th scope="col">Formula</th></tr></thead>
<tbody>
{frows}</tbody></table></div>

<h2>Conversions</h2>
{table("Changing one unit into another", ["To change", "Do this", "Example"], [
    ["kg to g", "× 1000", "3.5 kg = 3500 g"], ["g to mg", "× 1000", "0.5 g = 500 mg"], ["mg to mcg", "× 1000", "0.1 mg = 100 mcg"],
    ["mcg to mg", "÷ 1000", "125 mcg = 0.125 mg"], ["mg to g", "÷ 1000", "250 mg = 0.25 g"], ["L to mL", "× 1000", "1.5 L = 1500 mL"], ["mL to L", "÷ 1000", "750 mL = 0.75 L"],
    ["lb to kg", "÷ 2.2", "154 lb = 70 kg"],
    ["hours to minutes", "× 60", "1.5 h = 90 min"], ["minutes to hours", "÷ 60", "45 min = 0.75 h"],
    ["ounces to mL", "× 30", "8 oz = 240 mL"],
])}
<p>Do not change insulin or heparin units, or mmol, into mg. Use them exactly as they are written.</p>

<h2>Rounding</h2>
<p>Round once, at the end. If the next digit is 5 or more, round up. If it is 4 or less, do not change the last digit you keep. One exception: a weight changed from pounds is rounded to one decimal place and written down first. If your school’s or agency’s rules are different, use theirs.</p>
{table("The rounding rules used in this book", ["What you are measuring", "Keep", "Example"], [
    ["Tablets and capsules", "Do not round", "Whole tablets, or halves of scored tablets"],
    ["Liquid or injection, 1 mL or more", "One decimal place", "1.875 mL becomes 1.9 mL"],
    ["Liquid or injection, under 1 mL", "Two decimal places", "0.342 mL becomes 0.34 mL"],
    ["IV pump rate", "Whole number", "83.33 mL/h becomes 83 mL/h. Your agency may use tenths."],
    ["Gravity drip rate", "Whole number", "31.25 becomes 31 drops/min"],
    ["Weight changed from pounds", "One decimal place", "84.09 kg becomes 84.1 kg"],
    ["Weight charted in kg", "Do not round", "A 2.85 kg newborn stays 2.85 kg"],
    ["Minutes of infusion time", "Whole number", "39.6 becomes 40 minutes"],
    ["A dose in mg, mcg or units", "Do not round", "84.1 × 15 = 1261.5 mg. Round only the final mL."],
])}

<h2>Writing a dose safely</h2>
{table("Safe and unsafe ways to write a dose", ["Write this", "Never this", "What can go wrong"], [
    ["0.5 mg", ".5 mg", "It is read as 5 mg."], ["5 mg", "5.0 mg", "It is read as 50 mg."], ["mcg", "µg", "It is read as mg."],
    ["units", "U or IU", "U is read as a zero or a 4. IU is read as IV or as 10."], ["mL", "cc", "It is read as U (units)."], ["daily", "QD or OD", "QD is read as QID. OD is read as “right eye”."],
])}
<p class="note">From the ISMP Canada Do Not Use list (Institute for Safe Medication Practices Canada, 2025). The full reference is under References on the <a class="xref" href="{FILES[1]}#about">About This Book</a> page of every chapter.</p>

<h2>Red flags used in this book</h2>
<ul>
<li>An order with a part missing, a short form such as U or QD, or a number you cannot read. A label that does not match the order.</li>
<li>An answer that looks wrong, such as 10 or 1000 times too big or too small.</li>
<li>More than 3 tablets or capsules for one dose.</li>
<li>An answer that is not a whole tablet or half of a scored tablet.</li>
<li>More than 30 mL of an oral liquid for one dose.</li>
<li>More than 1 mL for one subcut injection, or more than 3 mL in one IM site. Limits are lower for the deltoid and for children.</li>
<li>A dose that needs more than one vial or ampoule.</li>
<li>A child’s dose outside the safe range. A child’s dose bigger than the usual adult dose.</li><li>For any patient, a dose or a 24-hour total from every product over the maximum.</li>
<li>A blood glucose below 4.0 mmol/L. Give no mealtime or correction insulin. Follow the hypoglycemia protocol right away.</li>
<li>An insulin dose that will not fit in one insulin syringe, or is much bigger than the patient’s usual dose.</li>
<li>A pump rate or screen that does not match the order, or does not check backwards. A drug not chosen from the pump’s drug library. A titrated dose outside the ordered range.</li>
<li>A gravity drip much faster than one drop a second.</li>
<li>Potassium chloride by IV push or IM. IV potassium chloride that is not from a premixed bag, or not on a pump. IV potassium chloride faster than your agency’s limit (often 10 mmol each hour).</li>
<li>For an adult, urine output below 30 mL/h. A large positive or negative fluid balance.</li>
</ul>
<p class="sm-say">A red flag means: Stop. Recheck. Ask.</p>
<p class="note">These are teaching limits used so that the book is consistent. They are not a drug reference. Follow the order, the label and your agency’s policy.</p>
</main>
{FOOTER}
</body>
</html>
"""
(OUT / SHEET_FILE).write_text(sheet, encoding="utf-8")
print(SHEET_FILE, f"{len(sheet):,} bytes")


# ----------------------------------------------------------------- back of the book: the glossary
gl = {}
for n, terms in shell.glossary.items():
    for t in terms:
        k = t["t"].lower()
        if k not in gl:
            gl[k] = {"t": t["t"], "d": t["d"], "ch": [n]}
        elif n not in gl[k]["ch"]:
            gl[k]["ch"].append(n)
def chref(n):
    href = APPX_FILE if n == "A" else FILES[n]
    return f'<a class="xref" href="{href}" aria-label="{"Appendix A" if n == "A" else "Chapter " + str(n)}">{n}</a>'
gitems = "".join(f'<dt>{html.escape(v["t"])}</dt><dd>{html.escape(v["d"])} <span class="gch">({", ".join(chref(x) for x in v["ch"])})</span></dd>'
                 for _, v in sorted(gl.items()))
glossary = shell.head(f"Glossary · {BOOK}", "The Survival Math glossary: every key term in the book, with plain definitions and the chapters that list it as a key term.", file=GLOSS_FILE) + f"""
<body>
{shell.header(False)}
<main id="main" tabindex="-1" class="sm-wide sm-gloss">
<div class="osn-open">
<p class="osn-kicker">{html.escape(BOOK)} · Back of the book</p>
<h1 class="osn-h1">Glossary</h1>
<p class="osn-by">{AUTHOR} · Open Source Nursing · First Edition, December 2026 · CC BY-NC-SA 4.0</p>
<p class="osn-x-row"><a class="osn-x-btn primary" href="{SHEET_FILE}">Formula sheet</a><a class="osn-x-btn" href="{TOC_FILE}">All chapters</a></p>
<p class="osn-lead">Every key term in the book. The numbers after each definition are the chapters that list it as a key term. A is the appendix for RN students.</p>
</div>
<dl class="gloss">{gitems}</dl>
</main>
{FOOTER}
</body>
</html>
"""
(OUT / GLOSS_FILE).write_text(glossary, encoding="utf-8")
print(GLOSS_FILE, f"{len(glossary):,} bytes, {len(gl)} terms")
