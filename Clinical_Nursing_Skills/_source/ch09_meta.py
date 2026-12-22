"""Chapter 9: title, file name, opening text and page order (read by build.py)."""
from ch09_a import OUTCOMES, INTRO
from ch09_b import PAN, TOILET, SCAN
from ch09_c import ICATH, FEMALE, MALE
from ch09_c2 import CARE, REMOVE, EXTERNAL
from ch09_d import SUMMARY, CASE, Q, PRACTICE_QIDS, TERMS, REFS, ABOUT

TITLE = "Urinary Elimination and Catheterization"
FILE = "CNS09_Urinary"
INTRO_LINE = ("Nine skills that help a client to pass urine safely and with dignity: bedpans, toileting, bladder scanning, intermittent and indwelling catheters, "
              "catheter care and removal, and external catheters. The first question is always whether a catheter is needed at all.")
DESC = ("bedpans and urinals, commodes and continence plans, bladder scanning, intermittent catheterization, female and male indwelling catheter insertion, "
        "catheter care and drainage bags, removal and voiding checks, and external catheters.")
HOWTO = "each skill here involves very private care, and several of the steps have changed"
INTRO_TITLE = "Introduction: Help First, Catheter Last"
CASE_TITLE = "Case: Ramesh Pillai, Does He Need This Catheter?"
SKILLS = [("9.1 Bedpan and Urinal", PAN),
          ("9.2 Toileting, Commode and Continence Promotion", TOILET),
          ("9.3 Bladder Scanning", SCAN),
          ("9.4 Intermittent (Straight) Catheterization", ICATH),
          ("9.5 Indwelling Catheter Insertion: Female", FEMALE),
          ("9.6 Indwelling Catheter Insertion: Male", MALE),
          ("9.7 Catheter Care and Drainage Bag Management", CARE),
          ("9.8 Removing an Indwelling Catheter and Monitoring Voiding", REMOVE),
          ("9.9 External Catheters (Male and Female)", EXTERNAL)]
