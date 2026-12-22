"""Chapter 20: title, file name, opening text and page order (read by build.py)."""
from ch20_a import OUTCOMES, INTRO
from ch20_b import NEWBORN, MEASURE
from ch20_c import FUNDUS, FEEDING
from ch20_c2 import PEDVITALS, PEDMEDS
from ch20_c3 import CBI, BODY
from ch20_d import SUMMARY, CASE, Q, PRACTICE_QIDS, TERMS, REFS, ABOUT

TITLE = "Lifespan and Specialty Skills"
FILE = "CNS20_Lifespan"
INTRO_LINE = ("Eight skills for special times of life and special units: assessing a newborn, measuring a child, caring for a client after birth, helping with "
              "breastfeeding, children's vital signs and medicines, bladder irrigation, and care in the last days of life and after death.")
DESC = ("newborn assessment and vital signs, infant and child growth measurements, postpartum fundus and lochia, breastfeeding and latch, pediatric vital signs, "
        "weight-based pediatric doses and oral syringes, continuous bladder irrigation, and care in the last days of life and after death in Ontario.")
HOWTO = "the youngest and the sickest clients show trouble in small ways, so look at the person before the number"
INTRO_TITLE = "Introduction: From the First Hour to the Last"
CASE_TITLE = "Case: Sagal Duale, a New Baby and a Big Sister"
SKILLS = [("20.1 Newborn Assessment and Vital Signs", NEWBORN),
          ("20.2 Infant and Child Measurements: Weight, Length and Head Circumference", MEASURE),
          ("20.3 Postpartum Fundus and Lochia Assessment", FUNDUS),
          ("20.4 Supporting Breastfeeding and Latch", FEEDING),
          ("20.5 Pediatric Vital Signs", PEDVITALS),
          ("20.6 Pediatric Medication Administration", PEDMEDS),
          ("20.7 Continuous Bladder Irrigation", CBI),
          ("20.8 Care in the Last Days of Life and After Death", BODY)]
