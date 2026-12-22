"""Chapter 11: title, file name, opening text and page order (read by build.py)."""
from ch11_a import OUTCOMES, INTRO
from ch11_b import GLUCOSE, DIPSTICK
from ch11_c import MIDSTREAM, CATHURINE, DAY24
from ch11_c2 import STOOL, SWABS, WOUND
from ch11_d import SUMMARY, CASE, Q, PRACTICE_QIDS, TERMS, REFS, ABOUT

TITLE = "Specimen Collection and Point-of-Care Testing"
FILE = "CNS11_Specimens_POCT"
INTRO_LINE = ("Eight skills that decide whether a test result can be trusted: blood glucose, urine test strips, three ways to collect urine, "
              "stool specimens, nose and throat swabs, and wound swabs.")
DESC = ("specimen identification and labelling at the bedside, capillary blood glucose, urine dipsticks, midstream, catheter and 24-hour urine, "
        "stool tests for C. difficile and colon cancer screening, nasopharyngeal, throat and MRSA swabs, and the Levine wound swab.")
HOWTO = "a wrong specimen gives a wrong answer that looks right, so each skill starts by asking whether the test is needed and ends with a label at the bedside"
INTRO_TITLE = "Introduction: The Right Client, Place and Time"
CASE_TITLE = "Case: Yusuf Rahmani, a Week of Specimens"
SKILLS = [("11.1 Capillary Blood Glucose Testing", GLUCOSE),
          ("11.2 Urine Dipstick Testing", DIPSTICK),
          ("11.3 Midstream Urine Specimen", MIDSTREAM),
          ("11.4 Urine Specimen From an Indwelling Catheter", CATHURINE),
          ("11.5 24-Hour Urine Collection", DAY24),
          ("11.6 Stool Specimen", STOOL),
          ("11.7 Nasopharyngeal and Throat Swabs", SWABS),
          ("11.8 Wound Swab for Culture", WOUND)]
