"""Chapter 14: title, file name, opening text and page order (read by build.py)."""
from ch14_a import OUTCOMES, INTRO
from ch14_b import PIV, VENI, PRIME, PUMP
from ch14_c import GRAV, CHANGE, FLUSH, PIGGY, IVPUSH
from ch14_c2 import REMOVE, CENTRAL, BLOOD
from ch14_d import SUMMARY, CASE, Q, PRACTICE_QIDS, TERMS, REFS, ABOUT

TITLE = "Intravenous Therapy and Vascular Access"
FILE = "CNS14_IV_Therapy"
INTRO_LINE = ("Twelve skills for getting into a vein and using it safely: starting an IV, blood samples, infusions, pumps, gravity rates, flushing, "
              "piggyback and push medications, site checks, central lines and blood transfusion.")
DESC = ("starting a peripheral IV, venipuncture and order of draw, priming tubing, infusion pumps, gravity drip rates, changing bags and tubing, flushing, "
        "secondary and IV push medications, site assessment and removal, PICC dressing changes, and blood transfusion.")
HOWTO = "an error in a vein works at once, so the checks before you connect matter most"
INTRO_TITLE = "Introduction: Straight Into the Blood"
CASE_TITLE = "Case: Noor Haidari, From a Drip to a Transfusion"
SKILLS = [("14.1 Starting a Peripheral IV", PIV),
          ("14.2 Venipuncture for Blood Samples", VENI),
          ("14.3 Priming Tubing and Starting a Primary Infusion", PRIME),
          ("14.4 Programming an Infusion Pump", PUMP),
          ("14.5 Calculating and Setting a Gravity Flow Rate", GRAV),
          ("14.6 Changing an IV Bag and Tubing", CHANGE),
          ("14.7 Flushing a Saline Lock", FLUSH),
          ("14.8 Secondary (Piggyback) IV Medications", PIGGY),
          ("14.9 IV Push Medications", IVPUSH),
          ("14.10 Assessing and Removing a Peripheral IV", REMOVE),
          ("14.11 Central Line and PICC Dressing Change and Flush", CENTRAL),
          ("14.12 Blood Transfusion: Checks and Monitoring", BLOOD)]
