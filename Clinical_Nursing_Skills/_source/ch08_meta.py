"""Chapter 8: title, file name, opening text and page order (read by build.py)."""
from ch08_a import OUTCOMES, INTRO
from ch08_b import MEALS, DYS, IO
from ch08_c import NG, VERIFY, FEED
from ch08_c2 import MEDS, GTUBE
from ch08_d import SUMMARY, CASE, Q, PRACTICE_QIDS, TERMS, REFS, ABOUT

TITLE = "Nutrition, Feeding and Enteral Tubes"
FILE = "CNS08_Nutrition_Enteral"
INTRO_LINE = ("Eight skills for feeding people safely: help with meals, dysphagia precautions, intake and output, and the insertion, checking, use, "
              "care and removal of feeding tubes.")
DESC = ("assisting with meals, dysphagia and thickened fluids, intake and output, inserting a nasogastric tube, checking tube placement with X-ray and pH, "
        "enteral feeding, giving medications by tube, gastrostomy care and removing a nasogastric tube.")
HOWTO = "several habits that were taught for years, such as listening for air in the stomach, are now known to be unsafe"
INTRO_TITLE = "Introduction: Food, Fluid and Safety"
CASE_TITLE = "Case: Hiroshi Tanabe, Three Days to a Safe Feed"
SKILLS = [("8.1 Assisting With Meals and Feeding", MEALS),
          ("8.2 Dysphagia Precautions and Thickened Fluids", DYS),
          ("8.3 Measuring Intake and Output", IO),
          ("8.4 Inserting a Nasogastric Tube", NG),
          ("8.5 Verifying Tube Placement", VERIFY),
          ("8.6 Enteral Feeding: Bolus, Gravity and Pump", FEED),
          ("8.7 Giving Medications Through an Enteral Tube", MEDS),
          ("8.8 Gastrostomy Care and Removing a Nasogastric Tube", GTUBE)]
