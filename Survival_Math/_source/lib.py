"""Shared pieces for building Survival Math chapters: number formatting, the page shell
(reusing the live site's own style blocks), worked-example and question builders."""
import slips
import json, re, html
from decimal import Decimal, ROUND_HALF_UP, ROUND_DOWN
from pathlib import Path
import sys
import figures
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "_tools"))
import shared_code

HERE = Path(__file__).parent
BOOK = "Survival Math: A Canadian Open Text"
AUTHOR = "Andrew Lee, BEd, BN, MN, RN, CCN(C)"
TOC_FILE = "index.html"   # the contents page: the folder's address opens it
SITE = "../"              # where the rest of OpenSourceNursing.ca is, seen from the book's folder
PDF_FILE = "Survival_Math.pdf"
SITE_URL = "https://opensourcenursing.ca/Survival_Math/"
# the lecture presentations: page name -> file, slides, size (written by _tools/deck_kit/math_finish.py)
DECKS = json.loads((HERE / "decks.json").read_text(encoding="utf-8")) if (HERE / "decks.json").exists() else {}
FILES = {
    1: "SM01_Start_Here_Find_Plug_Check.html",
    2: "SM02_Units_and_Conversions.html",
    3: "SM03_Reading_the_Order_and_the_Label.html",
    4: "SM04_The_One_Formula_Tablets_and_Capsules.html",
    5: "SM05_Oral_Liquids.html",
    6: "SM06_Injections.html",
    7: "SM07_Reconstitution.html",
    8: "SM08_Weight_Based_Doses.html",
    9: "SM09_Pediatric_Safe_Dose_Ranges.html",
    10: "SM10_IV_Pump_Rates_and_Infusion_Time.html",
    11: "SM11_Gravity_Drip_Rates.html",
    12: "SM12_Insulin.html",
    13: "SM13_Heparin_and_Other_Infusions.html",
    14: "SM14_Intake_and_Output.html",
    15: "SM15_The_Survival_Test.html",
}
SHEET_FILE = "Survival_Math_Formula_Sheet.html"
GLOSS_FILE = "Survival_Math_Glossary.html"
APPX_FILE = "SMA_Titrated_Infusions_by_Weight.html"
APPX_TITLE = "Titrated Infusions, IV Insulin and Children’s Fluids"
OTHER_FILE = "SMB_Other_Ways_to_Do_the_Math.html"
OTHER_TITLE = "Other Ways to Do the Math"
APPS = {"A": (APPX_FILE, APPX_TITLE), "B": (OTHER_FILE, OTHER_TITLE)}   # the appendices, in order
TITLES = {
    1: "Start Here: Find, Plug, Check",
    2: "Units and Conversions",
    3: "Reading the Order and the Label",
    4: "The One Formula: Tablets and Capsules",
    5: "Oral Liquids",
    6: "Injections",
    7: "Reconstitution",
    8: "Weight-Based Doses",
    9: "Pediatric Safe-Dose Ranges",
    10: "IV Pump Rates and Infusion Time",
    11: "Gravity Drip Rates",
    12: "Insulin",
    13: "Heparin and Other Infusions",
    14: "Intake and Output",
    15: "The Survival Test",
}
# ----------------------------------------------------------------- teaching figures (drawn by figures.py)
def fig(name, label, caption, alt):
    """A teaching figure, with a numbered caption and a full text description."""
    return (f'<figure class="sm-fig">{figures.draw(name, label + ". Described under Show figure text, below.")}'
            f'<figcaption><strong>{label}</strong> {caption} '
            f'<button type="button" class="sm-figzoom">Enlarge figure</button></figcaption>'
            f'<details class="sm-figtext"><summary>Show figure text</summary><p>{html.escape(alt)}</p></details></figure>')


ISMP_REF = ("<p>Institute for Safe Medication Practices Canada. (2025). <em>Do not use: List of dangerous abbreviations, "
            "symbols, and dose designations</em> (2025 update). https://ismpcanada.ca/do-not-use-list/</p>")
ISMP_CITE = '<a href="#about">Institute for Safe Medication Practices Canada, 2025</a>'

# One notice for the whole book, in place of a notes page in every chapter
NOTES = [
    "Every drug name, strength, dose, bag and label is an example for practising the math. Always read the label in your hand. "
    'You can look up any product sold in Canada in Health Canada’s <a href="https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html">Drug Product Database</a> (Health Canada, n.d.).',
    "The rounding rules are this book’s teaching rules, used so that every answer key is consistent. They are not a national standard. Your school’s, your agency’s and your equipment’s rules win.",
    "The red flags, such as the volume limits for subcut and IM injections, are common teaching limits. References and agencies differ, and limits are lower for children and small muscles.",
    "The pediatric safe-dose ranges and maximum doses are examples for the math. They are not a drug reference and must not be used to check a real order.",
    "The mixing instructions for powdered medications are simplified examples. They differ between manufacturers and routes. Never mix a medication from memory or from this book.",
    "The insulin correction scale is an example, not a protocol. Heparin and other infusion doses and bag strengths are examples, not protocols, and bag strengths differ between agencies.",
    "Safe ways to write a dose follow the ISMP Canada Do Not Use list (Institute for Safe Medication Practices Canada, 2025).",
    "This book uses 2.2 lb for 1 kg and 30 mL for 1 ounce, the rounded values common in nursing education. Container sizes and urine output limits are examples. Follow your agency’s policy.",
]
NOTES_HTML = "<ul>" + "".join(f"<li>{x}</li>" for x in NOTES) + "</ul>"
# ----------------------------------------------------------------- sources
# One list for the web pages and the PDF, in alphabetical order. Each entry was opened and read before it was cited.
def _cite(text):
    return f'<a href="#about">{text}</a>'


APAP = _cite("Health Canada, 2026a")
APAP_KIDS = _cite("Health Canada, 2026b")
POISON_CITE = _cite("Health Canada, 2023")
YIN_CITE = _cite("Yin et al., 2016")
FENT_CITE = _cite("Teva Canada Limited, 2022")
PCA_CITE = _cite("Southern Health-Santé Sud, 2023b")
LOV_CITE = _cite("sanofi-aventis Canada Inc., 2021")
CAP_CITE = _cite("Southern Health-Santé Sud, 2023a")
TUBE_CITE = _cite("Bolla et al., 2020")
AHS_CITE = _cite("Alberta Health Services, 2024")
CAHS_CITE = _cite("Child and Adolescent Health Service, 2026")
GRAV_CITE = _cite("Bowen, 2024")
DCG_CITE = _cite("Diabetes Canada Clinical Practice Guidelines Expert Working Group, 2023")
EPI_CITE = _cite("Institut pour la sécurité des médicaments aux patients du Canada, 2017")
RATIO_CITE = _cite("Institut pour la sécurité des médicaments aux patients du Canada, 2016")
BAX_CITE = _cite("Baxter Corporation, 2018")
BSA_CITE = _cite("BC Cancer, 2025")
CNO_CITE = _cite("College of Nurses of Ontario, n.d.")
DON_CITE = _cite("Donoghue &amp; Hattie, 2021")
CPS_CITE = _cite("Friedman &amp; Canadian Paediatric Society, 2018/2024")
DKA_CITE = _cite("Goguen &amp; Gilbert, 2018")
HEP_CITE = _cite("MacKinnon et al., 2008")
INS_CITE = _cite("NSH Pharmacy &amp; IWK Drug Information Service, 2024")
MIX_CITE = _cite("HealthLink BC, 2023")
ICR_CITE = _cite("Edmonton Zone Diabetes Resource Working Group, 2018")
RANGE_CITE = _cite("Institute for Safe Medication Practices Canada, 2016")
IM_CITE = _cite("Doyle &amp; McCutcheon, 2015")
KCL_CITE = _cite("Institute for Safe Medication Practices Canada, 2005")
RCH_CITE = _cite("Royal Children’s Hospital Melbourne, 2018")
VGH_CITE = _cite("Tsang et al., 2009")
KDIGO = _cite("Kidney Disease: Improving Global Outcomes, 2012")
NICE_CITE = _cite("National Institute for Health and Care Excellence, 2020")
RN_PLAN = _cite("National Council of State Boards of Nursing, 2026")
PN_PLAN = _cite("National Council of State Boards of Nursing, 2027")
REFS = [
    "Alberta Health Services. (2024). <em>Red blood cells</em> (Document TM40-01.01.006, Rev. 3.71). https://www.albertahealthservices.ca/assets/wf/lab/if-lab-clin-tm-rbc.pdf",
    "Baxter Corporation. (2018). <em>Potassium chloride in 0.9% sodium chloride injection, USP: Prescribing information</em>. https://pdf.hres.ca/dpd_pm/00049126.PDF",
    "BC Cancer. (2025). <em>Clinical pharmacy guide: Cancer drug order assessment</em>. Provincial Health Services Authority. https://www.bccancer.bc.ca/pharmacy-site/Documents/Clinical_Pharmacy_Guide/cpg2-checking-chemo-orders.pdf",
    "Bolla, B., Buxani, Y., Wong, R., Jones, L., &amp; Dube, M. (2020). Understanding IV antimicrobial drug losses: The importance of flushing infusion administration sets. <em>JAC-Antimicrobial Resistance, 2</em>(3), dlaa061. https://doi.org/10.1093/jacamr/dlaa061",
    "Bowen, C. (2024). <em>Clinical nursing skills</em>. OpenStax. https://openstax.org/books/clinical-nursing-skills/pages/13-3-intravenous-infusion",
    "Child and Adolescent Health Service. (2026). <em>Fluid and nutrition requirements, and enteral feeding</em> [Neonatology guideline]. Government of Western Australia. https://www.cahs.health.wa.gov.au/~/media/HSPs/CAHS/Documents/Health-Professionals/Neonatology-guidelines/Fluid-and-Nutrition-Requirements-and-Enteral-Feeding.pdf",
    "College of Nurses of Ontario. (n.d.). <em>Entry-level competencies used to measure substantial education equivalence</em>. Retrieved December 21, 2026, from https://cno.org/become-a-nurse/registration-requirements/nursing-education/entry-level-competencies-used-to-measure-substantial-education-equivalence",
    "Diabetes Canada Clinical Practice Guidelines Expert Working Group. (2023). Hypoglycemia in adults. <em>Canadian Journal of Diabetes, 47</em>(7), 548–559. https://doi.org/10.1016/j.jcjd.2023.08.003",
    'Donoghue, G. M., &amp; Hattie, J. A. C. (2021). A meta-analysis of ten learning techniques. <em>Frontiers in Education, 6</em>, Article 581216. <a href="https://doi.org/10.3389/feduc.2021.581216">https://doi.org/10.3389/feduc.2021.581216</a>',
    "Doyle, G. R., &amp; McCutcheon, J. A. (2015). <em>Clinical procedures for safer patient care</em>. BCcampus. https://opentextbc.ca/clinicalskills/",
    "Edmonton Zone Diabetes Resource Working Group. (2018). <em>Insulin to carbohydrate ratio (ICR)</em>. Alberta Health Services. https://www.albertahealthservices.ca/assets/mha/diabetes/mha-diabetes-insulin-to-carb-ratio.pdf",
    "Friedman, J. N., &amp; Canadian Paediatric Society, Acute Care Committee. (2024). <em>Risk of acute hyponatremia in hospitalized children and youth receiving maintenance intravenous fluids</em>. Canadian Paediatric Society. (Original work published 2018) https://cps.ca/documents/position/acute-hyponatremia-in-hospitalized-children-and-youth",
    "Goguen, J., &amp; Gilbert, J. (2018). Hyperglycemic emergencies in adults. <em>Canadian Journal of Diabetes, 42</em>(Suppl. 1), S109–S114. https://guidelines.diabetes.ca/cpg/chapter15",
    "Health Canada. (n.d.). <em>Drug Product Database</em>. Government of Canada. Retrieved December 13, 2026, from https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html",
    "Health Canada. (2023, March 20). <em>Canada launches new toll-free 1-844 POISON-X number for poison centres</em> [News release]. Government of Canada. https://www.canada.ca/en/health-canada/news/2023/03/canada-launches-new-toll-free-1-844-poison-x-number-for-poison-centres.html",
    "Health Canada. (2026a). <em>Acetaminophen</em>. Government of Canada. https://www.canada.ca/en/health-canada/services/drugs-medical-devices/acetaminophen.html",
    "Health Canada. (2026b). <em>Acetaminophen and children</em>. Government of Canada. https://www.canada.ca/en/health-canada/services/drugs-medical-devices/acetaminophen-and-children.html",
    "HealthLink BC. (2023). <em>How to prepare a mixed dose of insulin</em>. https://www.healthlinkbc.ca/healthwise/how-prepare-mixed-dose-insulin",
    "Institut pour la sécurité des médicaments aux patients du Canada. (2016). <em>Modification de la façon d’écrire la teneur des médicaments : élimination des ratios pour les produits injectables à usage unique</em> [Changing how drug strengths are written: No more ratios for single-use injectable products]. Bulletin de l’ISMP Canada, 16(2). https://www.ismp-canada.org/fr/dossiers/bulletins/2016/BISMPC2016-02_teneur.pdf",
    "Institut pour la sécurité des médicaments aux patients du Canada. (2017). <em>Utilisation d’épinéphrine pour traiter l’anaphylaxie : une analyse multi-incidents</em> [Epinephrine for anaphylaxis: A review of many incidents]. Bulletin de l’ISMP Canada, 17(6). https://www.ismp-canada.org/fr/dossiers/bulletins/2017/BISMPC2017-06-EpinephrineAnaphylaxie.pdf",
    "Institute for Safe Medication Practices Canada. (2005). <em>Potassium chloride safety recommendations: Summary</em>. https://www.ismp-canada.org/download/PotassiumChlorideSafetyRecommendations2005.pdf",
    "Institute for Safe Medication Practices Canada. (2016). <em>Frequently asked questions: Range dose orders</em>. https://www.ismp-canada.org/download/ocil/FAQ-prescriber-orders-range-doses.pdf",
    "Institute for Safe Medication Practices Canada. (2025). <em>Do not use: List of dangerous abbreviations, symbols, and dose designations</em> (2025 update). https://ismpcanada.ca/do-not-use-list/",
    "Kidney Disease: Improving Global Outcomes. (2012). KDIGO clinical practice guideline for acute kidney injury. <em>Kidney International Supplements, 2</em>(1), 1–138. https://kdigo.org/wp-content/uploads/2016/10/KDIGO-2012-AKI-Guideline-English.pdf",
    "MacKinnon, N. J., U, D., &amp; Koczmara, C. (2008). Medication incidents involving heparin in Canada: “Flushing” out the problem. <em>Canadian Journal of Hospital Pharmacy, 61</em>(5), 348–350. https://www.ismp-canada.org/download/cjhp/cjhp0810.pdf",
    "National Council of State Boards of Nursing. (2026). <em>2026 NCLEX-RN test plan</em>. https://www.ncsbn.org/public-files/2026_RN_Test%20Plan_English-F.pdf",
    "National Council of State Boards of Nursing. (2027). <em>2027 REx-PN test plan</em>. https://www.ncsbn.org/public-files/2027_RExPN-TestPlan.pdf",
    "National Institute for Health and Care Excellence. (2020). <em>Intravenous fluid therapy in children and young people in hospital</em> (NICE Guideline NG29). https://www.nice.org.uk/guidance/ng29",
    "NSH Pharmacy, &amp; IWK Drug Information Service. (2024). <em>Insulin products available in Canada</em>. https://www.endo-metab.ca/wp-content/uploads/2025/06/Insulin-Chart.pdf",
    "Royal Children’s Hospital Melbourne. (2018). <em>ViCTOR 24 hour fluid management chart: Paediatrics</em>. https://www.rch.org.au/uploadedFiles/Main/Content/educationhub/180270-ViCTOR-Fluid-Chart-Paeds-web-WM.pdf",
    "sanofi-aventis Canada Inc. (2021). <em>Lovenox: Enoxaparin sodium solution for injection</em> [Product monograph]. https://pdf.hres.ca/dpd_pm/00062844.PDF",
    "Southern Health-Santé Sud. (2023a). <em>Heparin infusion standard orders: Venous thromboembolism (DVT/PE)</em> (Form CLI.6010.SG.004.FORM.01). https://staffnet.southernhealth.ca/wp-content/uploads/Heparin-Infusion-Standard-Orders-VTE-PE.pdf",
    "Southern Health-Santé Sud. (2023b). <em>HYDROmorphone (PCA): Regional adult parenteral drug monograph</em>. https://staffnet.southernhealth.ca/download/1068/g-h/31044/hydromorphone-pca.pdf",
    "Teva Canada Limited. (2022). <em>Teva-Fentanyl: Fentanyl transdermal system</em> [Product monograph]. https://pdf.hres.ca/dpd_pm/00066268.PDF",
    "Tsang, D., Shalansky, K. F., &amp; Lum, E. (2009). Evaluation of 2 weight-based protocols for administration of heparin. <em>Canadian Journal of Hospital Pharmacy, 62</em>(6), 448–456. https://doi.org/10.4212/cjhp.v62i6.842",
    "Yin, H. S., Parker, R. M., Sanders, L. M., Dreyer, B. P., Mendelsohn, A. L., Bailey, S., Patel, D. A., Jimenez, J. J., Kim, K. A., Jacobson, K., Hedlund, L., Smith, M. C., Maness Harris, L., McFadden, T., &amp; Wolf, M. S. (2016). Liquid medication errors and dosing tools: A randomized controlled experiment. <em>Pediatrics</em>, <em>138</em>(4), Article e20160357. https://doi.org/10.1542/peds.2016-0357",
]
assert REFS == sorted(REFS, key=lambda r: re.sub("<[^>]+>|&amp;", "", r).replace("(n.d.)", "(0)").lower())
REFS_HTML = '<div class="refs">' + "".join(f"<p>{r}</p>" for r in REFS) + "</div>"


# How the book was made: one text for the web pages and the PDF. Add a reviewer here only when a real person has agreed to be named.
MAKING = [
    ("How this book was made", [
        "Andrew Lee, RN, CCN(C), is the author and is responsible for the content. The author has reviewed all of the clinical content in this book, including the questions and answers. "
        "The build works out every answer in the key again and stops if one does not match. <a href=\"https://opensourcenursing.ca/#ai\">Artificial intelligence (AI) tools</a> were used in the drafting and for the page code."]),
    ("Review", [
        "The clinical review is the author’s own. No outside pharmacist or faculty member has reviewed this edition yet. When one does, their name, their role and the date will be listed here. "
        'If you teach medication math or work in pharmacy and would like to review a chapter, please email <a href="mailto:andrew@opensourcenursing.ca">andrew@opensourcenursing.ca</a>.']),
    ("Acknowledgements", [
        "This book relies on work that others share openly: the safety work of the Institute for Safe Medication Practices Canada, Health Canada’s drug information, and Canadian clinical guidelines. "
        "Its typeface, Atkinson Hyperlegible, was made by the Braille Institute for readers with low vision.",
        "Thank you to Gabrielle Roland, HBSc, MBS (BScN Student), for comments on Chapters 1 and 2. <a href=\"https://opensourcenursing.ca/reviewers#gabrielle-roland\">See how these chapters were reviewed</a>"]),
    ("Version history", [
        "<strong>December 2026.</strong> First edition.",
        "<strong>December 21, 2026.</strong> First edition, revised. A second practice set in every chapter, chart-based cases, a mixed review after each part and a second form of the Survival Test. "
        "One rule for H and Q in every chapter. Oral syringe sizes, a daily maximum for a child, and a rule for weights charted in kg. "
        "Appendix A now covers IV insulin and maintenance fluids for children, and is in the PDF. More sources are cited.",
        "<strong>December 22, 2026.</strong> New sections on counting a supply, tapers, puffs and patches (Chapter 4), estimating a dose (Chapter 5), orders with a dose range, and the part of a vial you waste (Chapter 6), IV pushes, flushes and a unit of blood (Chapter 10), two insulins in one syringe, and insulin for a meal, with a practice tool (Chapter 12). Prefilled syringes (Chapter 6). Feeds by weight for babies (Chapter 8). A gravity drip that runs behind (Chapter 11). Percent and ratio strengths (Chapter 3). A heparin bolus with a maximum, reading a heparin protocol, and PCA pumps (Chapter 13). Teaching a family to measure a dose at home (Chapter 5). Wet diapers and bladder irrigation (Chapter 14). A page on how to choose a formula (Chapter 15). An index of topics and drugs. "
        "Appendix A now covers doses by body surface area. After the Survival Test, the website lists the chapters to review. The Second Check has twelve finished calculations, and the student finds the mistake (Chapter 15). New figures show why the diluent is not Q, why a dose for each minute needs × 60, a daily dose split into parts, a finish time past midnight, and the steps of a titrated infusion. Appendix B shows dimensional analysis, and ratio and proportion. The website has Endless Practice, which makes new questions, covers twenty kinds of math, asks for an estimate first, and prints worksheets with an answer key (Chapter 15). A one-week study plan, and what to do on test day (Chapter 15). When an answer is a common mistake, the website says what probably went wrong. A page for instructors has a 12-week plan. "
        "Several multiple-choice questions were rewritten so that the length of an answer does not give it away.",
        "<strong>December 28, 2026.</strong> How to work out a dose that needs more than one powder vial, with a new figure (Chapter 7). The table of unsafe ways to write a dose now follows the 2025 update of the ISMP Canada list (Chapter 1 and the formula sheet). Endless Practice has powder vials, waste, IV pushes, how long a supply will last and fluid restriction, so it covers twenty-five kinds of math (Chapter 15). The Round It tool also rounds a baby’s feed and minutes (Chapter 1), and the Plug It In tool for powders tells you how many vials to mix (Chapter 7). Q is now described as what H comes in, which fits tablets as well as liquids. New practice questions on choosing a tablet strength, when an as-needed dose is due, the volume to be infused, diluting an IV push, restarting heparin, insulin answers that are not a whole number, and PCA doses from the nurse (Chapters 4, 6, 8, 9, 10, 12 and 13). The drug labels and orders were checked against Canadian product information, and each correction is in the <a href=\"https://opensourcenursing.ca/errata\">errata log</a>."]),
]
MAKING_HTML = "".join(f"<h3>{h}</h3>" + "".join(f"<p>{p}</p>" for p in ps) for h, ps in MAKING)


# ----------------------------------------------------------------- a number is never parted from its unit
_UNIT = r"(?:mL|mg|mcg|kg|g|lb|L|cm|mmol|units?|drops?)(?:/(?:mL|L|kg|min|h|day))*"
_GLUE = re.compile(rf"(?<=\d) (?={_UNIT}(?![A-Za-z_]|/[A-Za-z])|000\b)")


def glue(s):
    """A no-break space between a number and its unit, and inside 25 000, so that no line ends "30" and the next begins "mg". Tags are left alone."""
    return "".join(t if t.startswith("<") else _GLUE.sub("\u00a0", t) for t in re.split(r"(<[^>]*>)", s))


def glue_data(x, key=""):
    """The same for everything a chapter page shows."""
    if isinstance(x, dict):
        return {k: glue_data(v, k) for k, v in x.items()}
    if isinstance(x, list):
        return [glue_data(v, key) for v in x]
    return glue(x) if isinstance(x, str) and key in ("html", "stem", "opts", "rat", "lead", "d", "intro", "outcomes", "notes") else x


# ----------------------------------------------------------------- fractions that cancel (Appendix B)
def frac(top, bottom, cancel=""):
    """One fraction. cancel: the unit that is crossed out ("mg"), or "top bottom" for two different ones."""
    c = cancel.split()

    def side(s, k):
        num, _, unit = s.partition(" ")
        return f"{num} <s>{unit}</s>" if len(c) > k and c[k] and c[k] == unit else s
    return f'<span class="frac"><span>{side(top, 0)}</span><span>{side(bottom, 1)}</span></span>'


def chain(parts, res):
    """Fractions multiplied in a row. parts: (top, bottom, the unit crossed out on top or -, the unit crossed out below or -).
    The numbers are multiplied here, so a wrong set-up stops the build."""
    v = 1.0
    for t, b, *_ in parts:
        v *= float(t.split(" ")[0].replace("\u00a0", "")) / float(b.split(" ")[0].replace("\u00a0", ""))
    shown = res.split(" ")[0]
    assert abs(v - float(shown.replace("\u00a0", ""))) < 1e-6, (parts, v, res)
    tops = [u for t, b, u, w in parts if u != "-"]
    lows = [w for t, b, u, w in parts if w != "-"]
    norm = lambda x: x.rstrip("s")
    assert sorted(map(norm, tops)) == sorted(map(norm, lows)), ("these units do not cancel", tops, lows)
    label = " times ".join(f"{t} over {b}" for t, b, *_ in parts) + " equals " + res
    return (f'<div class="chain" role="img" aria-label="{html.escape(label)}">' + '<span class="x">×</span>'.join(frac(t, b, f"{u} {w}") for t, b, u, w in parts)
            + f'<span class="is"><span class="x">=</span><strong>{res}</strong></span></div>')


# ----------------------------------------------------------------- numbers
def fmt(x):
    """Leading zero, no trailing zero, no floating-point crumbs."""
    r = round(float(x), 6)
    s = f"{r:.6f}".rstrip("0").rstrip(".")
    return s if s else "0"


def rnd(x, dp):
    """Round half up (the rule taught in Chapter 1), free of binary floating-point surprises."""
    q = Decimal(1).scaleb(-dp)
    return float(Decimal(str(round(float(x), 9))).quantize(q, rounding=ROUND_HALF_UP))


# ----------------------------------------------------------------- small HTML builders
def keys(parts, res, start=None):
    k = "".join(f'<kbd{" class=\"op\"" if p in "÷×−+=√" else ""}>{p}</kbd>' for p in parts)
    label = "Calculator keys" + (f", carrying on from {start} on the screen" if start else "") + ": " + " ".join(parts) + " equals " + res
    if start:
        k = f'<span class="scr">Screen: {start}</span>' + k
    return (f'<div class="keys" role="img" aria-label="{html.escape(label)}">{k}'
            f'<span class="eq"><kbd class="op">=</kbd><span class="res">{res}</span></span></div>')


def card(who, what):
    return f'<div class="sm-card"><span class="who">{who}</span><span class="what">{what}</span></div>'


def pair(order, label):
    return f'<div class="sm-pair">{card("The order says", order)}{card("The label says", label)}</div>'


def step(name, body):
    # the label prints in capitals, and a unit must never do that: MG, ML
    assert not re.search(r"(?<![A-Za-z])(mg|mL|mcg|kg|units|mmol|g|h|min)(?![A-Za-z])", name), name
    # used by the PDF layout: short values such as D = 25 mg share a line, and the answer stands beside its label
    values = all(" = " in p and len(p) < 40 for p in re.findall(r"<p>(.*?)</p>", body) if "sm-stop" not in p)
    cls = " give" if name in ("Give", "Answer") else " find" if name == "Find" and values else ""
    return f'<div class="sm-step{cls}"><b>{name}</b><div>{body}</div></div>'


def ex(cid, num, title, why, steps, cards=""):
    """A worked example: title, one-line reason, optional order/label cards, then named steps."""
    h = (f'<section class="sm-ex" aria-labelledby="{cid}"><h3 id="{cid}">Example {num}: {title}</h3>'
         f'<p class="why">{why}</p>{cards}')
    return h + "".join(step(n, b) for n, b in steps) + "</section>"


def give(text):
    return f'<p><span class="sm-give">{text}</span></p>'


def stop(text):
    return f'<p><span class="sm-stop">{text}</span></p>'


def checks(items):
    """Numbered survival checks: [(question, [paragraphs])]."""
    return '<ol class="sm-checks">' + "".join(
        f"<li><strong>{q}</strong>" + "".join(f"<p>{p}</p>" for p in ps) + "</li>" for q, ps in items) + "</ol>"


def table(caption, heads, rows, row_head=False, stack=False):
    h = f'<div class="tbl" role="region" tabindex="0" aria-label="{html.escape(re.sub("<[^>]+>", "", caption))}"><table{' class="sm-stack"' if stack else ""}>\n<caption>{caption}</caption>\n<thead><tr>' + "".join(
        f'<th scope="col">{x}</th>' for x in heads) + "</tr></thead>\n<tbody>\n"
    for r in rows:
        cells = "".join((f'<th scope="row">{c}</th>' if (row_head and i == 0) else f'<td data-l="{html.escape(heads[i])}">{c}</td>' if (stack and i) else f"<td>{c}</td>") for i, c in enumerate(r))
        h += f"<tr>{cells}</tr>\n"
    return h + "</tbody></table></div>"


def box(kind, title, body):
    return f'<div class="box box-{kind}"><h3>{title}</h3>{body}</div>'


def beside(example, figure):
    """A worked example with its figure next to it. On a phone the figure comes below."""
    return f'<div class="sm-side">{example}{figure}</div>'


def ch_link(n, text=None):
    return f'<a href="{FILES[n]}">{text or "Chapter " + str(n)}</a>' if n in FILES else (text or f"Chapter {n}")


def next_row(n):
    """Button row to the next chapter (or back to the contents page)."""
    if n + 1 in FILES:
        return (f'<p class="osn-x-row"><a class="osn-x-btn primary" href="{FILES[n + 1]}">Next: Chapter {n + 1}: '
                f'{html.escape(TITLES[n + 1])} ›</a><a class="osn-x-btn" href="{TOC_FILE}">All chapters</a></p>')
    return (f'<p class="osn-x-row"><a class="osn-x-btn primary" href="{SHEET_FILE}">Formula sheet ›</a>'
            f'<a class="osn-x-btn" href="{GLOSS_FILE}">Glossary</a><a class="osn-x-btn" href="{TOC_FILE}">All chapters</a></p>')


# ----------------------------------------------------------------- questions
# Saved answers are kept per chapter. Bump a chapter's number when its questions change order or key.
STORE_V = {**{n: 4 for n in range(1, 16)}, 5: 6, 6: 6, 7: 5, 8: 5, 9: 5, 10: 6, 12: 6, 13: 6, 14: 5}   # raise a chapter's number when its questions change: saved answers are stored by question id


class Bank:
    def __init__(self):
        self.q = []

    def _n(self):
        return len(self.q) + 1

    def num(self, stem, ans, unit, rat, tag="Core", raw=None):
        """raw: the unrounded answer. A student who types it is told the math is right and only the rounding is left."""
        n = self._n()
        q = {"id": f"q{n}", "n": n, "tag": tag, "type": "num", "stem": stem, "ans": ans, "unit": unit, "rat": rat}
        if raw is not None and abs(float(raw) - float(ans)) > 1e-9:
            q["raw"] = round(float(raw), 9)
        found = slips.find(rat, float(ans))
        if found:
            q["slips"] = found
        self.q.append(q)

    def mc(self, stem, opts, ans, rat, tag="Core"):
        n = self._n()
        assert ans in "abcd"[:len(opts)]
        self.q.append({"id": f"q{n}", "n": n, "tag": tag, "multi": False, "stem": stem, "opts": opts, "ans": [ans], "rat": rat})

    def summary(self):
        return [fmt(q["ans"]) if q.get("type") == "num" else q["ans"][0] for q in self.q]


# ----------------------------------------------------------------- page shell
FOOTER = """<footer class="osn-footer" role="contentinfo">
  <p>OpenSourceNursing.ca — Authored &amp; Maintained by Andrew Lee, BEd, BN, MN, RN, CCN(C) • Open Source Nursing. All textbooks, lecture presentations, and clinical tools are licensed under <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener">Creative Commons CC BY-NC-SA 4.0</a>.</p>
  <p>Contact: <a href="mailto:andrew@opensourcenursing.ca">andrew@opensourcenursing.ca</a> • <a href="../errata">Errata &amp; Corrections</a> • <a href="../accessibility">Accessibility Statement</a></p>
</footer>"""


class Shell:
    def __init__(self, ref_path):
        ref = shared_code.expand(Path(ref_path).read_text(encoding="utf-8"))
        # The site's own four blocks, whichever state the chapter is in: optimize_site.py adds more blocks and moves the fonts to assets/
        blocks = [m.group(0) for m in re.finditer(r"<style[^>]*>.*?</style>", ref, re.S)]
        blocks = blocks[:1] + [b for b in blocks[1:] if re.match(r'<style id="osn-(ehr-style|site-look|site-tidy-style)"', b)]
        self.site_styles = re.sub(r"(?<![./\w])assets/fonts/", SITE + "assets/fonts/", "\n".join(blocks))
        assert self.site_styles.count("<style") == 4, "expected the four site style blocks"
        self.extra = ('<style id="survival-math-style">\n'
                      + (HERE / "extra.css").read_text(encoding="utf-8") + "</style>")
        self.engine = (HERE / "engine.js").read_text(encoding="utf-8")
        self.glossary = {}
        self.text = {}
        self.sets = {}

    def head(self, title, desc, more="", file=""):
        """file: the page's file name, for its address on the site (the contents page is the folder itself)."""
        url = SITE_URL + ("" if file in ("", TOC_FILE) else file[:-5])
        t, d = html.escape(title), html.escape(desc)
        return f"""<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#1E3A5F">
<link rel="manifest" href="{SITE}manifest.json">
<link rel="icon" type="image/svg+xml" href="{SITE}icon.svg?v=3">
<link rel="apple-touch-icon" href="{SITE}icon-192.png?v=3">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="author" content="{AUTHOR}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="OpenSourceNursing.ca">
<meta property="og:locale" content="en_CA">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:image" content="https://opensourcenursing.ca/og-image.png?v=3">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="OpenSourceNursing.ca: free Canadian nursing textbooks, lecture slides and clinical tools">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="https://opensourcenursing.ca/og-image.png?v=3">
{self.site_styles}
{self.extra}{more}
</head>"""

    @staticmethod
    def header(menu):
        return f"""<a class="skip" href="#main">Skip to content</a>
<header class="osn-header" role="banner">
  <a class="crest" href="{SITE}index.html#home" aria-label="OpenSourceNursing.ca home">ON</a>
  <div class="brand">
    <a class="site" href="{SITE}index.html#home">OpenSourceNursing.ca</a>
    <span class="tag osn-tagline">Open educational resources for Canadian nursing</span>
  </div>
  <div class="booktitle" id="hdrBook">{'' if menu else html.escape(BOOK)}</div>
  {'<button class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="side">Menu</button>' if menu else ''}
</header>"""

    def chapter(self, n, desc, intro, pages, bank, terms, tool=None, search_hint="e.g. round, mcg", extra_data=None, how=None, flat=False, outcomes=None, extra_refs=""):
        for p in pages:                                                # an id such as s6-7 must be the page headed 6.7
            m = re.fullmatch(r"s(\w+)-(\d+)", p[0])
            assert not m or p[1].startswith(f"{m[1].upper()}.{m[2]} "), (n, p[0], p[1])
        """pages: list of (id, title, kind, html). The home, terms, practice and about pages are added here."""
        import sets   # the second sets, cases, part reviews and Form B
        pages = sets.extend(n, pages, bank)
        appx = n in APPS
        title = APPS[n][1] if appx else TITLES[n]
        self.glossary[n] = terms
        self.text[n] = {p[0]: (p[1], p[3]) for p in pages if p[2] == "text"}   # for the index
        meta = {"book": BOOK, "chapter": str(n), "title": title, "author": AUTHOR, "org": "Open Source Nursing",
                "licence": "CC BY-NC-SA 4.0", "version": "First Edition, December 2026",
                "store": {"A": "survival-math-appA-v3", "B": "survival-math-appB-v1"}[n] if appx else f"survival-math-ch{n:02d}-v{STORE_V.get(n, 2)}",
                "label": f"Appendix {n}" if appx else f"Chapter {n}",
                "intro": intro, "outcomes": (outcomes or "").replace("<h2>", '<h2 class="osn-h2">'), "tool": tool, "how": how, "sheet": SHEET_FILE, "gloss": GLOSS_FILE, "flat": flat,
                "deck": DECKS.get((APPS[n][0] if appx else FILES[n])[:-5], {}).get("file"),
                "notes": NOTES_HTML, "making": MAKING_HTML, "refs": REFS_HTML.replace('<div class="refs">', '<div class="refs">' + extra_refs, 1),
                "next": (None if appx else ({"href": FILES[n + 1], "label": f"Next: Chapter {n + 1}: {TITLES[n + 1]}"} if n + 1 in FILES else None)),
                "toc": TOC_FILE}
        P = [{"id": "home", "title": "Start here", "kind": "home", "html": ""}]
        for pg in pages:
            pid, ptitle, kind, body = pg[:4]
            p = {"id": pid, "title": ptitle, "kind": kind, "html": body}
            if kind == "questions":
                p["qids"] = list(pg[4]) if len(pg) > 4 else [q["id"] for q in bank.q]
            P.append(p)
        self.sets[n] = {p["title"]: len(p["qids"]) for p in P if p["kind"] == "questions"}   # for the instructors’ page
        used = [i for p in P for i in p.get("qids", [])]
        assert sorted(used) == sorted(q["id"] for q in bank.q), "every question must sit on exactly one page"
        P.append({"id": "about", "title": "About This Book", "kind": "about", "html": ""})
        ids = [p["id"] for p in P]
        assert len(ids) == len(set(ids)), ids
        # every in-page link must point at a real page
        for p in P:
            for h in re.findall(r'href="#([^"]+)"', p["html"]):
                assert h in ids, (n, p["id"], h)
            for h, a, b in re.findall(r'href="#(s(\w+)-\d+)">([0-9AB]+\.\d+)<', p["html"]):    # and a link that names a section must go there
                assert b == h[1:].replace("-", "."), (n, p["id"], h, b)
        for q in bank.q:
            for h in re.findall(r'href="#([^"]+)"', q["rat"] + q["stem"] + q.get("lead", "")):
                assert h in ids, (n, q["id"], h)
        data = {"meta": meta, "pages": P, "questions": bank.q, "terms": []}
        if extra_data:
            data.update(extra_data)
        return self.head(f"{meta['label']}: {title} · {BOOK}", desc,
                         file=APPS[n][0] if appx else FILES[n]) + f"""
<body>
{self.header(True)}
<div class="wrap">
  <nav class="side" id="side" aria-label="Chapter navigation">
    <div class="portal-nav-row">
      <a href="{TOC_FILE}">‹ All Chapters</a>
      <a href="{SITE}index.html#home">Home</a>
    </div>
    <p class="bk" id="sideBook"></p>
    <p class="ch" id="sideCh"></p>
    <div class="meter">
      <div class="bar" aria-hidden="true"><div class="fill" id="meterFill"></div></div>
      <p id="meterText"></p>
    </div>
    <div class="search" role="search">
      <label for="q">Search this chapter</label>
      <input id="q" type="search" autocomplete="off" placeholder="{html.escape(search_hint)}">
      <p class="note" id="resCount" role="status"></p><ul class="results" id="results"></ul>
    </div>
    <div class="toc" id="toc"></div>
    <button class="theme-btn" id="themeBtn" type="button">Theme: Auto</button>
  </nav>
  <main id="main" tabindex="-1">
    <article class="page" id="page"></article>
    <nav class="pager" id="pager" aria-label="Previous and next page"></nav>
  </main>
</div>
{FOOTER}
<script id="data" type="application/json">{json.dumps(glue_data(data), ensure_ascii=False).replace("</", "<\\/")}</script>
<script>{self.engine}</script>
</body>
</html>
"""


# ----------------------------------------------------------------- D ÷ H × Q for liquids (Chapters 5 to 7)
FORMULA = ('<div class="sm-formula" role="group" aria-label="The formula"><span class="lbl">The one formula</span>'
           '<span class="f">Dose ordered ÷ Dose on hand × Quantity = Amount to give</span>'
           '<span class="short">D ÷ H × Q = amount to give</span></div>')
CONV = {("g", "mg"): ("×", 1000), ("mg", "mcg"): ("×", 1000), ("mcg", "mg"): ("÷", 1000), ("mg", "g"): ("÷", 1000)}

def dhq(D, Du, H, Hu, Q):
    """Solve D ÷ H × Q in mL the book's way: change D to the label's unit, round once at the end
    (1 mL or more: one decimal place; under 1 mL: two)."""
    conv = None
    d2 = D
    if Du != Hu:
        op, fac = CONV[(Du, Hu)]
        d2 = D * fac if op == "×" else D / fac
        d2 = round(d2, 9)
        conv = (op, fac, d2)
    raw = d2 / H * Q
    dp = 2 if raw < 1 - 1e-12 else 1
    ans = rnd(raw, dp)
    s = f"{raw:.6f}"
    exact = abs(raw - ans) < 1e-9
    shown = shown4(raw)
    nxt = int(s.split(".")[1][dp])
    return {"conv": conv, "d2": d2, "raw": raw, "dp": dp, "ans": ans, "exact": exact, "shown": shown, "next": nxt}


def round_line(r):
    if r["exact"]:
        return ""
    rule = "The dose is 1 mL or more, so keep one decimal place." if r["dp"] == 1 else "The dose is under 1 mL, so keep two decimal places."
    how = "5 or more, so round up" if r["next"] >= 5 else "4 or less, so do not change the last digit you keep"
    return f"{rule} The next digit is {r['next']}. That is {how}."


def liquid_example(num, title, why, order, label, D, Du, H, Hu, Q, expect, check, give_text, after=None, find_extra=""):
    r = dhq(D, Du, H, Hu, Q)
    assert abs(r["ans"] - expect) < 1e-9, (title, r)
    find = f"<p>D = {big(D)} {Du}</p><p>H = {big(H)} {Hu}</p><p>Q = {fmt(Q)} mL</p>{find_extra}"
    steps = []
    if r["conv"]:
        find += stop(f"Stop. D is in {Du}. H is in {Hu}. They must match.")
    steps.append(("Find", find))
    if r["conv"]:
        op, fac, d2 = r["conv"]
        steps.append(("Fix", f"<p>Change D to the label’s unit. To go from {Du} to {Hu}, {'multiply' if op == '×' else 'divide'} by {fac}.</p>"
                      + keys([fmt(D), op, str(fac)], fmt(d2)) + f"<p>Now D = {fmt(d2)} {Hu}.</p>"))
    steps.append(("Plug", keys([fmt(r["d2"]), "÷", fmt(H), "×", fmt(Q)], r["shown"])))
    if not r["exact"]:
        steps.append(("Round", f"<p>{round_line(r).replace('4 or less, so do not change the last digit you keep', '4 or less: keep ' + fmt(r['ans']))}</p><p>{r['shown']} rounds to {fmt(r['ans'])} mL.</p>"))
    steps += [("Check", check), ("Give", give(give_text))]
    if after:
        steps.append(after)
    return ex(f"ex{num}", num, title, why, steps, cards=pair(order, label))


def liquid_q(bank, order, label, D, Du, H, Hu, Q, expect, check, ask="How many mL will you give?", give_text=None):
    r = dhq(D, Du, H, Hu, Q)
    assert abs(r["ans"] - expect) < 1e-9, (order, r)
    rat = f"<p><b>Find:</b> D = {big(D)} {Du}, H = {big(H)} {Hu}, Q = {fmt(Q)} mL.</p>"
    if r["conv"]:
        op, fac, d2 = r["conv"]
        rat += f"<p><b>Fix:</b> the units do not match. {fmt(D)} {Du} {op} {fac} = {fmt(d2)} {Hu}.</p>"
    rat += f"<p><b>Plug:</b> {fmt(r['d2'])} ÷ {fmt(H)} × {fmt(Q)} = {r['shown']}</p>"
    if not r["exact"]:
        rat += f"<p><b>Round:</b> {round_line(r)}</p>"
    rat += f"<p><b>Check:</b> {check}</p><p><b>{give_text or 'Give ' + fmt(r['ans']) + ' mL.'}</b></p>"
    bank.num(f"Order: <strong>{order}</strong>. Label: <strong>{label}</strong>. {ask}", r["ans"], "mL", rat, raw=r["raw"])
    return r


def plugml(kind, checks_ref, routes=None):
    """The liquid version of the Plug It In tool. kind: oral, inj or recon."""
    units = "".join(f"<option>{u}</option>" for u in ["mg", "mcg", "g", "units", "mmol"])
    route = ""
    if routes:
        route = ('<div class="row one"><label for="mR">Route</label><select id="mR">' +
                 "".join(f'<option value="{v}">{t}</option>' for v, t in routes) + "</select></div>")
    vial = ('<div class="row"><label for="mV">Amount in one vial<small>In the unit of H. You can leave this empty</small></label>'
            '<input id="mV" type="text" inputmode="decimal" autocomplete="off"></div>\n') if kind == "recon" else ""
    return f"""<form class="plug" id="plugml" data-kind="{kind}" data-checks="{checks_ref}" novalidate aria-label="Plug It In practice tool">
<div class="row"><label for="mD">Dose ordered (D)<small>From the order</small></label>
<input id="mD" type="text" inputmode="decimal" autocomplete="off"><select id="mDu" aria-label="Unit of the dose ordered">{units}</select></div>
<div class="row"><label for="mH">Dose on hand (H)<small>From the strength on the label</small></label>
<input id="mH" type="text" inputmode="decimal" autocomplete="off"><select id="mHu" aria-label="Unit of the dose on hand">{units}</select></div>
<div class="row"><label for="mQ">Quantity (Q)<small>The mL that H comes in</small></label>
<input id="mQ" type="text" inputmode="decimal" autocomplete="off"><span class="u">mL</span></div>
{vial}{route}
<div class="qactions"><button class="btn" type="submit">Plug it in</button><button class="btn alt" type="button" id="mClear">Clear</button></div>
<div class="out" aria-live="polite"></div>
</form>"""


# ----------------------------------------------------------------- weight (Chapters 8 and 9)
def lb_to_kg(lb):
    """Pounds to kilograms the book's way: divide by 2.2, record to one decimal place."""
    return rnd(lb / 2.2, 1)


def shown4(x):
    """A calculator reading: the exact value if it ends within six decimal places; otherwise the first
    four decimal places as the screen shows them (cut, not rounded) and an ellipsis."""
    d = Decimal(str(round(float(x), 9)))
    if d == d.quantize(Decimal("0.000001")):
        return fmt(x)
    return str(d.quantize(Decimal("0.0001"), rounding=ROUND_DOWN)) + "…"


# ----------------------------------------------------------------- IV (Chapters 10 to 12)
def sform(label, lines, short=None):
    """A formula box with one or more lines."""
    assert not re.search(r"(?<![A-Za-z])(mg|mL|mcg|kg|mmol|g|h|min)(?![A-Za-z])", label), (label, "the label prints in capitals, so no units in it")
    return ('<div class="sm-formula" role="group" aria-label="' + html.escape(label) + '"><span class="lbl">' + label + "</span>"
            + "".join(f'<span class="f">{x}</span>' for x in lines) + (f'<span class="short">{short}</span>' if short else "") + "</div>")


def next_digit(x, dp):
    return int(f"{x:.6f}".split(".")[1][dp])


def clock_add(start, hours, minutes):
    """Add a duration to a 24-hour clock time written HHMM. Returns (HHMM, days later)."""
    h, m = int(start[:2]), int(start[2:])
    total = h * 60 + m + hours * 60 + minutes
    days, rest = divmod(total, 1440)
    return f"{rest // 60:02d}{rest % 60:02d}", days


def hm(hours):
    """Decimal hours to (whole hours, minutes rounded to a whole number)."""
    whole = int(hours + 1e-9)
    mins = int(rnd((hours - whole) * 60, 0))
    if mins == 60:
        whole, mins = whole + 1, 0
    return whole, mins


# ----------------------------------------------------------------- infusions (Chapters 14 to 16)
def big(n):
    """A large whole number written the Canadian way, with a space: 25 000."""
    t = fmt(n)
    if "." in t or len(t) < 5:
        return t
    return f"{int(t):,}".replace(",", " ")


def pump_round(raw):
    """(answer, HTML sentence or '') for rounding a pump rate to a whole number: pumps are set in whole mL/h."""
    ans = rnd(raw, 0)
    if abs(raw - ans) < 1e-9:
        return ans, ""
    nd = next_digit(raw, 0)
    return ans, (f"A pump rate is a whole number. The next digit is {nd}. That is "
                 f"{'5 or more, so round up' if nd >= 5 else '4 or less, so do not change the last digit you keep'}.")


def infuse_form(mode, ref):
    """The Infuse It tool. mode: hep (units per hour), dose (any dose per hour or minute), titr (mcg/kg/min)."""
    u_all = ["mg", "mcg", "g", "units", "mmol"]
    def opts(lst, sel):
        return "".join(f"<option{' selected' if u == sel else ''}>{u}</option>" for u in lst)
    if mode == "titr":
        top = f"""<div class="row"><label for="nW">Weight<small>From the chart</small></label>
<input id="nW" type="text" inputmode="decimal" autocomplete="off"><select id="nWu" aria-label="Unit of weight"><option>kg</option><option>lb</option></select></div>
<div class="row"><label for="nD">Dose ordered<small>From the order</small></label>
<input id="nD" type="text" inputmode="decimal" autocomplete="off"><span class="u">mcg/kg/min</span></div>
<div class="row"><label for="nB">Drug in the bag<small>From the bag label</small></label>
<input id="nB" type="text" inputmode="decimal" autocomplete="off"><select id="nBu" aria-label="Unit of the drug in the bag">{opts(["mg", "mcg", "g"], "mg")}</select></div>"""
    else:
        d = "units" if mode == "hep" else "mg"
        top = f"""<div class="row"><label for="nD">Dose ordered<small>From the order</small></label>
<input id="nD" type="text" inputmode="decimal" autocomplete="off"><select id="nDu" aria-label="Unit of the dose">{opts(u_all, d)}</select></div>
<div class="row one"><label for="nPer">The dose is for each</label>
<select id="nPer"><option value="h">hour</option><option value="min">minute</option></select></div>
<div class="row"><label for="nB">Drug in the bag<small>From the bag label</small></label>
<input id="nB" type="text" inputmode="decimal" autocomplete="off"><select id="nBu" aria-label="Unit of the drug in the bag">{opts(u_all, d)}</select></div>"""
    return f"""<form class="plug" id="infuseit" data-mode="{mode}" data-checks="{ref}" novalidate aria-label="Infuse It practice tool">
{top}
<div class="row"><label for="nV">Volume of the bag<small>From the bag label</small></label>
<input id="nV" type="text" inputmode="decimal" autocomplete="off"><span class="u">mL</span></div>
<div class="qactions"><button class="btn" type="submit">Infuse it</button><button class="btn alt" type="button" id="nClear">Clear</button></div>
<div class="out" aria-live="polite"></div>
</form>"""
