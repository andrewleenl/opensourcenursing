"""The index at the back of the book: page numbers in the PDF, links to sections on the website.

TOPICS: one line for each topic: what the reader looks for | words that are really in the section | the sections.
A colon makes a line under a main entry, as in "heparin: by weight". DRUGS are found by themselves, in the reading
sections (not in the practice questions). The build stops if the words of a topic are not in its section, so when you
rename or move a section, fix the line here.
"""
import html
import re
from lib import APPS, FILES

INDEX_FILE = "Survival_Math_Index.html"
NAMED = {"Which": (15, "which"), "Plan": (15, "test-day"), "After": (15, "after"), "Before": (15, "before")}
LABEL = {"Which": "Which Formula?", "Plan": "Your Next Math Test", "After": "After the Test", "Before": "Before You Start"}

TOPICS = """
24-hour clock | 24-hour clock | 10.5
adding a drug to a bag | added volume | 10.6
air bubble in a prefilled syringe | air bubble | 6.7
ampoule | ampoule | 6.1 6.6
anti-Xa | anti-Xa | 13.4
aPTT | aPTT | 13.4
bag, how long it will last | will last | 10.5
balance, fluid | balance | 14.3
bladder irrigation | irrigation | 14.4
blood glucose: below 4.0 mmol/L | Below 4.0 | 12.2
blood glucose: correction scale | correction scale | 12.2
blood glucose: units (mmol/L) | mmol/L, not mg/dL | 12.1
blood, a unit of | blood | 10.7
body surface area (BSA) | body surface area | A.8
bolus | bolus | 13.4
bottle size, not Q | bottle size | 5.1
calculator: habits | left to right | 1.3
calculator: large numbers | no space | 13.1
calculator: square root | square root | A.8
capsules | capsule | 4.1 4.4
carbohydrate ratio | carbohydrate ratio | 12.5
checking backwards | backwards | 13.2 A.5
chemotherapy | chemotherapy | A.8
children: diapers | diaper | 14.4
children: doses by weight | child | 8.2
children: feeds by weight | mL/kg/day | 8.5
baby, feeds by weight | mL/kg/day | 8.5
behind, a drip that runs | drops slow down | 11.5
children: maintenance fluids | maintenance | A.7
children: safe-dose ranges | safe-dose range | 9.1
concentration | concentration | A.2
conversions: grams, milligrams, micrograms | grams | 2.2
conversions: hours and minutes | minutes | 2.4 10.5
conversions: pounds and kilograms | pounds | 2.3
conversions: spoons | teaspoon | 5.5
correction factor | correction factor | 12.5
correction scale | correction scale | 12.2
count, controlled drugs | count must match | 4.5
D (dose ordered) | dose ordered | 3.2 4.1
D ÷ H × Q | D ÷ H × Q | 4.1 5.1 6.1 7.3 13.1
D5W and D50W | D50W | 3.5
daily dose, divided | day | 8.4
daily maximum | maximum for the whole day | 9.3
decimal places | decimal places | 1.4 6.2
diapers | diaper | 14.4
diluent | diluent | 7.2 7.4
dimensional analysis | dimensional analysis | B.2
DIN (Drug Identification Number) | Drug Identification Number | 3.3
discarding a drug with a witness | witness | 6.6
divided doses | divided | 8.4
dose for each minute | each minute | 13.5
dose range in an order | dose range | 6.5
double check, independent | independent | 6.8 13.4
drip chamber | drip chamber | 11.2
drop factor | drop factor | 11.2
drops per minute (gtt/min) | drops per minute | 11.1
drops, counting | count | 11.3 11.4
estimate first | estimate | 5.4
milk, by feeding tube | milk | 8.5
feeds: by weight, for a baby | mL/kg/day | 8.5
feeds: tube feeds as intake | tube feed | 14.2
exam plans | exam | 1.6
expiry date | expiry | 3.3 3.6
extended-release tablets | extended-release | 4.4
family teaching | family | 5.5
finish time of an infusion | finish time | 10.5
Find, Plug, Check | Find, Plug, Check | 1.2
fluid balance | balance | 14.3
flush: after a small bag | flush | 10.6
flush: feeding tube | flush | 14.2
flush: strong and weak heparin | flush | 13.4
formula: how to choose | formula | Which
formula: tablets, liquids, injections | formula | 4.1
gravity infusion: running behind | drops slow down | 11.5
gravity infusion: what it is | gravity | 11.1
H (dose on hand) | dose on hand | 3.4 4.1
heparin: bolus and maximum | bolus | 13.4
heparin: by weight | by weight | 13.4
heparin: infusions | heparin | 13.2 13.4
heparin: protocol | example heparin protocol | 13.4
heparin: strengths | strengths | 6.1 13.4
heparin: subcut dose | subcut | 6.4
high-alert medications | high-alert | 6.8 13.1
home, dosing at | at home | 5.5
hypoglycemia | below 4.0 | 12.2
IM volume limits | IM site | 6.8
inhaler | inhaler | 4.6
insulin: by IV infusion | insulin | A.6
insulin: correction scale | correction scale | 12.2
insulin: for a meal | carbohydrate | 12.5
insulin: mixing two in one syringe | NPH | 12.4
insulin: pens | insulin pen | 12.1
insulin: syringes | syringe | 12.1
intake and output | intake | 14.1 14.2
IV push | push | 6.4 10.6
kilograms | kilogram | 2.3 8.1
label, reading a | label | 3.3 3.4
leading zero | zero | 1.5 4.4
limit, PCA | limit | 13.6
loading dose | loading dose | 13.4
lockout | lockout | 13.6
maintenance fluids | maintenance | A.7
MAR (medication administration record) | administration record | 9.3
maximum dose: by weight | maximum | 9.3
maximum dose: heparin | maximum | 13.4
maximum dose: whole day | whole day | 9.3
medicine cup | medicine cup | 5.2 5.6
mL/kg/day | mL/kg/day | 8.5
mg/kg/day | mg/kg/day | 8.4 9.3
microdrip and macrodrip tubing | microdrip | 11.2
mmol | mmol | 2.1 13.3
NPH insulin | nph | 12.4
negative balance | less out than in | 14.4
oral syringe | oral syringe | 5.6
opioids | opioid | 6.6 13.6
order: parts of an order | order | 3.1
order: supply for all of it | whole order | 4.5
overdose at home | poison centre | 5.5
patches | patch | 4.6
PCA (patient-controlled analgesia) | PCA | 13.6
percent faster or slower | in percent | 11.5
percent strength | percent | 3.5
poison centre | poison centre | 5.5
pounds | pounds | 2.3 8.3
powder, volume of | powder | 7.2
prefilled syringe | prefilled | 6.7
proportion | proportion | B.3
protocol, heparin | example heparin protocol | 13.4
puffs | puff | 4.6
pump: drug library | drug library | 10.8
pump: rate in mL/h | mL/h | 10.1
pump: rate when time is in minutes | minutes | 10.4
pump: two rates | rate changes | 10.7
Q (quantity) | quantity | 3.4 4.1
range, safe dose | safe-dose range | 9.1
ratio strength | a ratio such as | 3.5
nomogram, heparin | nomogram | 13.4
normal saline (0.9% sodium chloride) | normal saline | 3.5
reconstitution | reconstitut | 7.1
red flags | red flag | 4.4 5.6 6.8
rounding: how to round | how to round | 1.4
rounding: pump rates | whole number | 10.3
rounding: syringes | syringe decides | 6.2
running out, when | run out | 4.5
safe writing | unsafe | 1.5
scored tablet | scored | 4.3 4.4
short forms | short form | 3.1
spoons | spoon | 5.5
steroid taper | steps down | 4.5
strength on a label | strength | 3.3 3.4
subcut volume limit | subcut injection | 6.8
suspension, shaking a | shake | 5.6
syringe, choosing a | syringe | 6.2
tablespoon | tablespoon | 5.5
tablets, half | half | 4.3
taper | steps down | 4.5
teaspoon | teaspoon | 5.5
test anxiety | mind goes blank | Plan
test, a one-week plan | one week | Plan
time tape | tape | 11.5
titrated infusion | titrat | A.1
trailing zero | zero | 1.5 4.4
total fluid intake (TFI) | total fluid intake | 8.5
transfusion | blood | 10.7
tube feeds | tube feed | 8.5 14.2
tubing, drug left in | tubing | 10.6
units: insulin and heparin | units | 2.1 12.1
units: do they match? | do not match | 4.3 5.3
urine output | urine | 14.4
vial: more than one for a dose | more than one | 7.4
vial: more than one strength | strength | 6.1
vial: waste | waste | 6.6
waste, controlled drugs | waste | 6.6
weight, dose by | weight | 8.1
pushing out extra drug from a syringe | push out | 6.7
× 60, when to use it | × 60 | 10.4 13.5
"""
DRUGS = """acetaminophen|amiodarone|amoxicillin|ampicillin|calcium gluconate|cefazolin|ceftriaxone|cephalexin|ciclesonide|dexamethasone|dextrose|digoxin|dobutamine|docetaxel|dopamine|enoxaparin|epinephrine|fentanyl|furosemide|gentamicin|hydrocortisone|hydromorphone|ibuprofen|ketorolac|lactulose|levothyroxine|lidocaine|metoprolol|morphine|nitroglycerin|nitroprusside|norepinephrine|pantoprazole|phenytoin|potassium chloride|vancomycin"""
DRUGS = DRUGS.split("|")


def plain(s):
    """The words of a page, without drawings, picture descriptions, tools and tags."""
    s = re.sub(r"<svg.*?</svg>|<details.*?</details>|<form.*?</form>", " ", s, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s)).replace("\u00a0", " "))


def key(t):
    t = re.sub(r"^[^a-z0-9]+", "", t.lower())
    return t or "\uffff"


def where(sec):
    """(chapter, page id) of a section such as 6.7, A.6 or Which."""
    if sec in NAMED:
        return NAMED[sec]
    n, s = sec.split(".")
    n = n if n in APPS else int(n)
    return n, f"s{n}-{s}"


def entries(chapters):
    """chapters: {n: {page id: (title, html)}}. Returns [(main, sub, words, [section, ...])], checked and sorted."""
    text = {(n, pid): (title, plain(body).lower()) for n, pages in chapters.items() for pid, (title, body) in pages.items()}
    out = []
    for line in TOPICS.strip().splitlines():
        name, words, secs = [x.strip() for x in line.split(" | ")]
        main, _, sub = name.partition(": ")
        for s in secs.split():
            assert where(s) in text, (line, s, "no such section")
            t, body = text[where(s)]
            assert words.lower() in body, (line, s, t, "these words are not in that section")
        out.append((main, sub, words, secs.split()))
    for d in DRUGS:
        secs = []
        for (n, pid), (title, body) in text.items():
            if re.fullmatch(r"s\w+-\d+", pid) and re.search(rf"\b{d}\b", body):
                secs.append(title.split(" ")[0])
        assert secs, (d, "this drug is not in any reading section")
        out.append((d, "", d, secs))
    seen = set()
    for m, s, _, _ in out:
        assert (m.lower(), s.lower()) not in seen, (m, s, "twice in the index")
        seen.add((m.lower(), s.lower()))
    return sorted(out, key=lambda e: (key(e[0]), e[0].lower(), key(e[1]) if e[1] else ""))


# What students also call it: brand names (the same as in search.html) and everyday words. Only the find boxes read these.
ALSO = {
    "acetaminophen": "tylenol paracetamol",
    "ibuprofen": "advil motrin",
    "furosemide": "lasix",
    "enoxaparin": "lovenox",
    "hydromorphone": "dilaudid",
    "levothyroxine": "synthroid",
    "pantoprazole": "pantoloc",
    "digoxin": "lanoxin",
    "epinephrine": "epipen adrenaline",
    "norepinephrine": "levophed noradrenaline",
    "metoprolol": "lopressor betaloc",
    "amiodarone": "cordarone",
    "ceftriaxone": "rocephin",
    "cefazolin": "ancef",
    "cephalexin": "keflex",
    "ketorolac": "toradol",
    "phenytoin": "dilantin",
    "hydrocortisone": "solu-cortef solucortef",
    "dexamethasone": "decadron",
    "drops per minute (gtt/min)": "drip rate gravity",
    "drop factor": "drip rate",
    "microdrip and macrodrip tubing": "micro drip macro drip minidrip",
    "gravity infusion": "drip rate",
    "children": "pediatric paediatric peds",
    "body surface area (BSA)": "bsa m2",
    "potassium chloride": "kcl",
    "normal saline (0.9% sodium chloride)": "ns nacl",
    "vancomycin": "vanco",
    "discarding a drug with a witness": "wasting narcotic",
    "waste, controlled drugs": "wasting narcotic",
    "opioids": "narcotic",
    "blood glucose": "sugar bg",
    "correction scale": "sliding scale",
    "dimensional analysis": "factor label",
    "kilograms": "kg",
    "pounds": "lb lbs",
    "reconstitution": "mixing powder",
}


def also(main, sub):
    words = ALSO.get(sub, "") or ("" if sub and main not in ("children", "gravity infusion", "blood glucose") else ALSO.get(main, ""))
    return f' data-also="{words}"' if words else ""


def render(ents, loc):
    """The list as HTML. loc(entry, section) gives one locator: a page number in the PDF, a section link on the website."""
    o, letter, main = [], None, None
    for e in ents:
        m, s = e[0], e[1]
        k = key(m)[0].upper()
        k = k if k.isalpha() else "Numbers"
        if k != letter:
            if letter:
                o.append("</ul></section>")
            o.append(f'<section class="ix-l"><h2 id="ix-{k.lower()}">{k}</h2><ul class="ix">')
            letter = k
        refs = ", ".join(loc(e, x) for x in e[3])
        if s and m != main:
            o.append(f'<li class="ix-m">{html.escape(m)}</li>')
        o.append(f'<li class="{"ix-s" if s else "ix-m"}" data-w="{html.escape(e[2])}"{also(m, s)}>{html.escape(s or m)} <span class="ix-r">{refs}</span></li>')
        main = m
    return "".join(o) + "</ul></section>"
