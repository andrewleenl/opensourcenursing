"""Chapter 17: title, file name, opening text and page order (read by build.py)."""
from ch17_a import OUTCOMES, INTRO
from ch17_b import PREOP, POSTOP
from ch17_c import STOCK, SCD
from ch17_c2 import MOBIL, INCISION
from ch17_d import SUMMARY, CASE, Q, PRACTICE_QIDS, TERMS, REFS, ABOUT

TITLE = "Perioperative Care"
FILE = "CNS17_Perioperative"
INTRO_LINE = ("Six skills for the time before and after surgery: the preoperative checklist, the first assessment and monitoring afterward, "
              "anti-embolism stockings, compression devices, getting up with a splinted incision, and looking at the incision.")
DESC = ("the preoperative checklist, consent, fasting and medicines before surgery, postoperative assessment and monitoring, anti-embolism stockings, "
        "sequential compression devices, early mobilization and splinting, and incision assessment.")
HOWTO = "problems after surgery show up as small changes, so compare every finding with the one before"
INTRO_TITLE = "Introduction: Before and After the Operation"
CASE_TITLE = "Case: Lourdes Tagaban, Nine Days Around an Operation"
SKILLS = [("17.1 Preoperative Checklist and Preparation", PREOP),
          ("17.2 Postoperative Assessment and Monitoring Schedule", POSTOP),
          ("17.3 Applying Anti-Embolism Stockings", STOCK),
          ("17.4 Applying Sequential Compression Devices", SCD),
          ("17.5 Early Mobilization and Splinting an Incision", MOBIL),
          ("17.6 Surgical Site and Incision Assessment", INCISION)]
