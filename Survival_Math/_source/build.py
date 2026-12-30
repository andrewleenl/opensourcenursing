#!/usr/bin/env python3
"""Build Survival Math: the contents page and every finished chapter.

Usage: python3 build.py <reference_chapter.html> <out_dir>
The reference chapter is one live chapter from opensourcenursing.ca. Only its
<style> blocks (site colours, fonts, buttons) are reused, so the new pages match the site.
"""
import re, sys, html
from pathlib import Path
import figures
from lib import DECKS, PDF_FILE, Shell, BOOK, AUTHOR, FILES, TITLES, TOC_FILE, SHEET_FILE, GLOSS_FILE, APPX_FILE, APPX_TITLE, APPS, OTHER_FILE, OTHER_TITLE, FOOTER, fmt, glue, table
import ch01, ch02, ch03, ch04, ch05, ch06, ch07, ch08, ch09, ch10, ch11, ch12, ch13, ch14, ch15, appA, appB
import bookindex
import teach

shell = Shell(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

for mod in (ch01, ch02, ch03, ch04, ch05, ch06, ch07, ch08, ch09, ch10, ch11, ch12, ch13, ch14, ch15, appA, appB):
    name, doc, bank = mod.build(shell)
    (OUT / name).write_text(doc, encoding="utf-8")
    print(f"{name}  {len(doc):,} bytes  questions={len(bank.q)}  answers={bank.summary()}")

# ----------------------------------------------------------------- contents page
FRONT_FIND = (Path(__file__).parent / "front_find.html").read_text(encoding="utf-8").strip()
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
        (12, "Read a correction scale, then add.<br>Grams of carbohydrate ÷ ratio = units"),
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
    label = "Appendix " if n in APPS else "Chapter "
    d = DECKS.get(href[:-5])
    deck = (f'<a class="osn-x-btn" href="{d["file"]}" download aria-label="Slides for {label}{n}: {html.escape(title)} (PowerPoint, {d["slides"]} slides, {d["size"]})">Slides</a>') if d else ""
    return (f'<li class="sm-lv{" sm-dk" if d else ""}"><a class="sm-lva" href="{href}"><span class="no"><span class="sr-only">{label}</span>{n}</span>'
            f'<span class="ti">{html.escape(title)}{extra}</span><span class="{cls}">{fx}</span></a>{deck}</li>\n')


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
<p class="osn-x-row"><a class="osn-x-btn primary" href="{FILES[1]}">Start with Chapter 1 ›</a><a class="osn-x-btn" href="{SHEET_FILE}">Formula sheet</a><a class="osn-x-btn" href="{FILES[15]}">The Survival Test</a><a class="osn-x-btn" href="{FILES[15]}#endless">Endless Practice</a><a class="osn-x-btn" href="{PDF_FILE}" download>Download the book (PDF, 3 MB)</a></p>
</div></div>
<p class="osn-lead">You survive your training. Your patients survive because you check every calculation.</p>
<p class="how-link"><a class="xref" href="#how-to-use">How to use this book</a> is below the chapter list. Each chapter has lecture slides (PowerPoint) for instructors.</p>
</div>
{FRONT_FIND}
<h2 style="margin-top:2.2rem">The {NCH} chapters</h2>

{rows}
<h2 class="sm-part">Appendices</h2>
<ul class="sm-levels">
{level(APPX_FILE, "A", APPX_TITLE, "mcg/mL first, then kg × dose × 60 ÷ mcg/mL = mL/h", ' <span class="badge rn">RN</span>')}{level(OTHER_FILE, "B", OTHER_TITLE, "Dimensional analysis, and ratio and proportion<br>The same problems, three ways")}</ul>
<section id="how-to-use">
<h2 class="sm-part">How to use this book</h2>
<p>This book assumes you always have a calculator. Most chapters teach one formula. Every chapter has worked examples that show which keys to press. Chapters 1 to 14 also have survival checks, a practice tool, a one-screen survival card, two practice sets with full solutions, and a mixed review after each part. From Chapter 5, cases give you a chart, an order and a label. Do the chapters in order, one at a time. Plan about an hour for each, with its practice questions. You are done when you have taken the Survival Test (Chapter 15) and reviewed every question you missed. For more after that, Endless Practice makes new questions for as long as you like.</p>
<h3>Every chapter works the same way</h3>
<ul class="osn-how">
<li><strong>Find.</strong> Find the numbers on the order and the label.</li>
<li><strong>Plug.</strong> Type them into the right formula on your calculator.</li>
<li><strong>Check.</strong> Ask the survival questions before you give anything.</li>
</ul>
<p>Every chapter is for all students. Registered nursing students also have Appendix A, on titrated infusions, IV insulin, maintenance fluids for children and doses by body surface area. Does your school teach dimensional analysis, or ratio and proportion? <a class="xref" href="{OTHER_FILE}">Appendix B</a> shows how each one matches this book.</p>
</section>
<h2 class="sm-part">Back of the book</h2>
<p>The formula sheet puts every formula in the book in one place you can print. It also has the conversion table, the rounding rules, safe ways to write a dose and the red flags. The glossary has every key term. The index finds a topic or a drug.</p>
<p class="osn-x-row"><a class="osn-x-btn primary" href="{SHEET_FILE}">Open the formula sheet ›</a><a class="osn-x-btn" href="{GLOSS_FILE}">Glossary</a><a class="osn-x-btn" href="{bookindex.INDEX_FILE}">Index</a></p>
<h2 class="sm-part">For instructors</h2>
<p>Lecture slides for every chapter, a plan for a 12-week term, a three-hour refresher, what common wrong answers mean, and where every question is.</p>
<p class="osn-x-row"><a class="osn-x-btn" href="{teach.TEACH_FILE}">For instructors ›</a></p>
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
    [f"{L(4)} to {L(7)}", "Tablets, capsules, puffs, patches, oral liquids, injections and mixed powders", "D ÷ H × Q = amount to give<br>D = dose ordered, H = dose on hand, Q = what H comes in. H and Q come from the same strength.<br>Backwards: mL ÷ Q × H = dose given<br>Supply: one dose × doses in a day × days<br>Waste: vial amount − amount you give<br>Mixed powder: H and Q come from the final strength. The amount of diluent is not Q.<br>How many vials: dose ÷ amount in one vial. Round up to a whole vial."],
    [L(8), "A dose by weight", "kg × dose per kg = dose<br>For a daily dose: kg × dose per kg ÷ doses in a day = each dose<br>A baby’s feed: kg × mL per kg ÷ feeds in a day = each feed (total fluid: take away the IV first)<br>Every 12 h: 2. Every 8 h: 3. Every 6 h: 4. Every 4 h: 6. Every 3 h: 8.<br>Need mL? The answer is D. Then D ÷ H × Q."],
    [L(9), "A safe range for a child", "kg × low dose per kg = lowest safe dose<br>kg × high dose per kg = highest safe dose<br>Is the order in between?<br>Range per day? ordered dose × doses in a day = daily total. Compare that.<br>The maximum always wins."],
    [L(10), "An IV pump, and how long a bag will last", "mL ÷ hours = mL/h<br>mL ÷ minutes × 60 = mL/h<br>mL ÷ mL/h = hours<br>part of an hour × 60 = minutes<br>The rate changes: mL left ÷ minutes left × 60 = new mL/h<br>IV push: mL in the syringe ÷ minutes = mL each minute<br>mL each minute ÷ 4 = mL every 15 seconds<br>mL in the tubing ÷ total mL in the bag × 100 = % of the dose left behind<br>Finish time: add the hours, then the minutes. 60 minutes or more: subtract 60, add 1 hour. Past 2359: subtract 2400."],
    [L(11), "A gravity drip", "mL × drop factor ÷ minutes = drops/min<br>mL/h × drop factor ÷ 60 = drops/min<br>60-drop tubing: drops/min = mL/h"],
    [L(12), "Insulin", "Find the row on the scale.<br>U-100 means 100 units in 1 mL.<br>mealtime dose + correction dose = total, only for the same insulin at the same time<br>grams of carbohydrate ÷ carbohydrate ratio = units for the food<br>(blood glucose − target) ÷ correction factor = units for a high<br>Insulin stays in units. Use an insulin syringe, never a mL syringe."],
    [L(13), "Heparin and other infusions ordered by dose", "D ÷ H × Q = mL/h<br>D = dose per hour. H and Q come from the strength on the bag, such as 25 000 units in 500 mL.<br>By weight: kg × dose per kg first. That is D, up to the maximum.<br>Dose each minute: D ÷ H × Q × 60 = mL/h<br>Backwards: mL/h ÷ mL in the bag × drug in the bag = dose per hour<br>PCA: 60 ÷ lockout in minutes (round up) × dose = the most in 1 hour"],
    [L(14), "Intake and output", "intake − output = balance<br>mL/h × hours = mL<br>ounces × 30 = mL<br>diaper: wet g − dry g = mL<br>bladder irrigation: total drained − irrigation = urine<br>urine in mL ÷ hours = mL/h<br>fluid limit − intake so far = mL left"],
    [f'<a class="xref" href="{APPX_FILE}">A</a> <span class="badge rn">RN</span>', "A titrated infusion by weight, IV insulin, a child’s maintenance fluid, and a dose by body surface area", "mg in the bag × 1000 ÷ mL in the bag = mcg/mL<br>kg × dose × 60 ÷ mcg/mL = mL/h<br>Backwards: mL/h × mcg/mL ÷ 60 ÷ kg = mcg/kg/min<br>Body surface area in m²: square root of (cm × kg ÷ 3600)<br>m² × dose per m² = dose<br>No weight in the order: see Chapter 13<br>IV insulin: units/h ÷ units in the bag × mL in the bag = mL/h<br>Child’s fluid for 24 h: 100 mL/kg for the first 10 kg, 50 mL/kg for the next 10 kg, 20 mL/kg after that. Then ÷ 24 = mL/h"],
]
def fxcell(f):
    """A line that ends as a sentence (. or ?) gets class say, so print can set it in the plain font."""
    return "".join(f'<span class="ln say">{x}</span>' if x.rstrip().endswith((".", "?")) else f'<span class="ln">{x}</span>' for x in f.split("<br>"))
frows = "".join(f'<tr><td>{c}</td><td>{u}</td><td class="fx"><div class="fxs">{fxcell(f)}</div></td></tr>\n' for c, u, f in FORMULAS)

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

<div class="sm-two"><section>
<h2>The three steps</h2>
<ol class="steps">
<li><strong>Find</strong> the numbers on the order and the label. Write them down with their units.</li>
<li><strong>Plug</strong> them into the right formula on your calculator.</li>
<li><strong>Check</strong> that the answer makes sense and is safe, before you give anything.</li>
</ol>
<p>Two small steps are part of them. <strong>Fix</strong>: when you Find, read each unit. If a unit is not the one you need, change it before you Plug. <strong>Round</strong>: after you Plug, round once, at the end.</p>
</section><section>
<h2>Which formula?</h2>
{table("Start with the unit the answer needs", ["The answer needs", "Use", "Then look for"], [
    ["tablets, capsules or mL", "D ÷ H × Q", "“/kg”: do the weight first. The answer is D."],
    ["mL/h, and the order gives mL and time", "mL ÷ hours", "Minutes: mL ÷ minutes ×\u00a060"],
    ["mL/h, and the order gives a drug dose", "D ÷ H × Q", "A dose for each minute: ×\u00a060"],
    ["drops/min", "mL × drop factor ÷ minutes", "Hours: change them to minutes first"],
    ["hours", "mL ÷ mL/h", "Part of an hour × 60 = minutes"],
    ["mg, mcg or units, by weight", "kg × dose per kg", "“/day”: divide by the doses in a day"],
])}
</section></div>

<h2>The formulas</h2>
<div class="tbl" role="region" tabindex="0" aria-label="Every formula in Survival Math"><table>
<caption>Every formula in Survival Math</caption>
<thead><tr><th scope="col" style="width:7.5rem">Chapter</th><th scope="col" style="width:28%">Use it for</th><th scope="col">Formula</th></tr></thead>
<tbody>
{frows}</tbody></table></div>

<div class="sm-two"><section>
<h2>Conversions</h2>
{table("Changing one unit into another", ["To change", "Do this", "Example"], [
    ["kg to g", "× 1000", "3.5 kg = 3500 g"], ["g to mg", "× 1000", "0.5 g = 500 mg"], ["mg to mcg", "× 1000", "0.1 mg = 100 mcg"],
    ["mcg to mg", "÷ 1000", "125 mcg = 0.125 mg"], ["mg to g", "÷ 1000", "250 mg = 0.25 g"], ["L to mL", "× 1000", "1.5 L = 1500 mL"], ["mL to L", "÷ 1000", "750 mL = 0.75 L"],
    ["lb to kg", "÷ 2.2", "154 lb = 70 kg"],
    ["hours to minutes", "× 60", "1.5 h = 90 min"], ["minutes to hours", "÷ 60", "45 min = 0.75 h"],
    ["ounces to mL", "× 30", "8 oz = 240 mL"],
])}
<p>Do not change insulin or heparin units, or mmol, into mg. Use them exactly as they are written.</p>

<h2>Writing a dose safely</h2>
{table("Safe and unsafe ways to write a dose", ["Write this", "Never this", "What can go wrong"], [
    ["0.5 mg", ".5 mg", "It is read as 5 mg."], ["5 mg", "5.0 mg", "It is read as 50 mg."], ["mcg", "µg", "It is read as mg."],
    ["units", "U", "It is read as a zero."], ["international units", "IU", "It is read as IV or as 10."], ["mL", "cc", "It is read as 00 or as U (units)."], ["daily", "QD or OD", "QD is read as QID. OD is read as “right eye”."],
    ["every other day", "QOD or EOD", "It is read as daily, or as four times a day."], ["for 7 days", "x 7d or 7/7", "The d is read as doses. 7/7 is read as weeks."],
    ["2 tablets", "ii tablets", "It is read as 11."], ["morphine", "MS or MSO4", "It is mistaken for a different drug."], ["more than, less than", "&gt; or &lt;", "One is mistaken for the other, or for a number."],
])}
<p class="note">From the ISMP Canada Do Not Use list (Institute for Safe Medication Practices Canada, 2025). The full reference is under References on the <a class="xref" href="{FILES[1]}#about">About This Book</a> page of every chapter.</p>
</section><section>
<h2>Rounding</h2>
<p>Round once, at the end. If the next digit is 5 or more, round up. If it is 4 or less, do not change the last digit you keep. One exception: a weight changed from pounds is rounded to one decimal place and written down first. If your school’s or agency’s rules are different, use theirs.</p>
{table("The rounding rules used in this book", ["What you are measuring", "Keep", "Example"], [
    ["Tablets and capsules", "Do not round", "Whole tablets, or halves of scored tablets"],
    ["Liquid or injection, 1 mL or more", "One decimal place", "1.875 mL becomes 1.9 mL"],
    ["Liquid or injection, under 1 mL", "Two decimal places", "0.342 mL becomes 0.34 mL"],
    ["Powder vials to mix", "Always round up", "2.1 vials becomes 3 vials"],
    ["IV pump rate", "Whole number", "83.33 mL/h becomes 83 mL/h. Your agency may use tenths."],
    ["Gravity drip rate", "Whole number", "31.25 becomes 31 drops/min"],
    ["Weight changed from pounds", "One decimal place", "84.09 kg becomes 84.1 kg"],
    ["Weight charted in kg", "Do not round", "A 2.85 kg newborn stays 2.85 kg"],
    ["Minutes of infusion time", "Whole number", "39.6 becomes 40 minutes"],
    ["A dose in mg, mcg or units", "Do not round", "84.1 × 15 = 1261.5 mg. Round only the final mL."],
])}
</section></div>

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
<li>For an adult, urine output below 30 mL/h, or below 0.5 mL for each kg each hour. A large positive or negative fluid balance. Bladder irrigation: less out than in.</li>
</ul>
<p class="sm-say">A red flag means: Stop. Recheck. Ask.</p>
<p class="note">These limits are for learning. They are not a drug reference. Follow the order, the label and your agency’s policy.</p>
</main>
{FOOTER}
</body>
</html>
"""
sheet = sheet[:sheet.index("<main")] + glue(sheet[sheet.index("<main"):])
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
    href = APPS[n][0] if n in APPS else FILES[n]
    return f'<a class="xref" href="{href}" aria-label="{"Appendix " + n if n in APPS else "Chapter " + str(n)}">{n}</a>'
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
<p class="osn-lead">Every key term in the book. The numbers after each definition are the chapters that list it as a key term. A is the appendix for RN students. B is the appendix on other methods.</p>
</div>
<div class="sm-find" data-find="term"></div>
<dl class="gloss">{gitems}</dl>
</main>
{FOOTER}
<script>{(Path(__file__).parent / "find.js").read_text(encoding="utf-8")}</script>
</body>
</html>
"""
glossary = glossary[:glossary.index("<main")] + glue(glossary[glossary.index("<main"):])
(OUT / GLOSS_FILE).write_text(glossary, encoding="utf-8")
print(GLOSS_FILE, f"{len(glossary):,} bytes, {len(gl)} terms")


# ----------------------------------------------------------------- the index
IX = bookindex.entries(shell.text)


def ixloc(e, sec):
    n, pid = bookindex.where(sec)
    f = APPS[n][0] if n in APPS else FILES[n]
    return f'<a class="xref" href="{f}#{pid}">{bookindex.LABEL.get(sec, sec)}</a>'


ixbody = bookindex.render(IX, ixloc)
letters = re.findall(r'<h2 id="(ix-[a-z]+)">([^<]+)</h2>', ixbody)
doc = shell.head(f"Index · {BOOK}", "The Survival Math index: find a topic or a drug, and go straight to the section that teaches it.", file=bookindex.INDEX_FILE) + f"""
<body>
{shell.header(False)}
<main id="main" tabindex="-1" class="sm-wide sm-index">
<div class="osn-open">
<p class="osn-kicker">{html.escape(BOOK)} · Back of the book</p>
<h1 class="osn-h1">Index</h1>
<p class="osn-by">{AUTHOR} · Open Source Nursing · First Edition, December 2026 · CC BY-NC-SA 4.0</p>
<p class="osn-x-row"><a class="osn-x-btn primary" href="{TOC_FILE}">All chapters</a><a class="osn-x-btn" href="{GLOSS_FILE}">Glossary</a><a class="osn-x-btn" href="{SHEET_FILE}">Formula sheet</a></p>
<p class="osn-lead">Find a topic or a drug. The number is the section, so 6.7 is in Chapter 6. Practice questions are not in this list. The <a class="xref" href="{PDF_FILE}">PDF</a> has the same index with page numbers.</p>
</div>
<div class="sm-find" data-find="topic"></div>
<nav class="ix-nav" aria-label="Letters">{"".join(f'<a href="#{i}">{t}</a>' for i, t in letters)}</nav>
<div class="ix-cols">{ixbody}</div>
</main>
{FOOTER}
<script>{(Path(__file__).parent / "find.js").read_text(encoding="utf-8")}</script>
</body>
</html>
"""
doc = doc[:doc.index("<main")] + glue(doc[doc.index("<main"):])
(OUT / bookindex.INDEX_FILE).write_text(doc, encoding="utf-8")
print(bookindex.INDEX_FILE, f"{len(doc):,} bytes, {len(IX)} lines")


# ----------------------------------------------------------------- for instructors (online only)
doc = teach.page(shell)
(OUT / teach.TEACH_FILE).write_text(doc, encoding="utf-8")
print(teach.TEACH_FILE, f"{len(doc):,} bytes")
