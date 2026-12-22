"""Chapter 7: title, file name, opening text and page order (read by build.py)."""
from ch07_a import OUTCOMES, INTRO
from ch07_b import PAIN
from ch07_c import HEAT, COLD
from ch07_c2 import COMFORT, OPIOID
from ch07_d import SUMMARY, CASE, Q, PRACTICE_QIDS, TERMS, REFS, ABOUT

TITLE = "Pain Assessment and Comfort Measures"
FILE = "CNS07_Pain_Comfort"
INTRO_LINE = ("Five skills for a client in pain: assessing pain with the right scale, applying heat and cold without harm, using comfort measures that need no drug, "
              "and watching for sedation when the plan includes an opioid or patient-controlled analgesia (PCA).")
DESC = ("pain assessment with the numeric scale, FLACC and PAINAD, bias in pain care, safe heat and cold, positioning, relaxation and distraction, "
        "and monitoring sedation and breathing with opioids and PCA.")
HOWTO = "pain is undertreated and opioids can stop breathing, so each skill balances comfort with safety"
INTRO_TITLE = "Introduction: Believe, Relieve and Watch"
CASE_TITLE = "Case: Abena Owusu, After Bowel Surgery"
SKILLS = [("7.1 Assessing Pain with Validated Scales", PAIN),
          ("7.2 Applying Heat", HEAT),
          ("7.3 Applying Cold", COLD),
          ("7.4 Non-Drug Comfort Measures", COMFORT),
          ("7.5 Monitoring Opioids and PCA", OPIOID)]
