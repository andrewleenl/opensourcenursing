"""Chapter 15: title, file name, opening text and page order (read by build.py)."""
from ch15_a import OUTCOMES, INTRO
from ch15_b import FIELD, GLOVES, ASSESS
from ch15_c import DRY, IRRIG, MOIST
from ch15_c2 import DRAINS, SUTURES, NPWT
from ch15_d import SUMMARY, CASE, Q, PRACTICE_QIDS, TERMS, REFS, ABOUT

TITLE = "Surgical Asepsis, Wound Care and Drains"
FILE = "CNS15_Wound_Care"
INTRO_LINE = ("Nine skills that protect a wound and help it to heal: a sterile field, sterile gloves, wound assessment, simple and advanced dressings, "
              "irrigation and packing, drains, sutures and staples, and negative pressure therapy.")
DESC = ("sterile fields and sterile gloving, choosing clean or sterile technique, measuring wounds, recognizing infection on every skin colour, dressings, "
        "irrigation and packing, surgical drains, suture and staple removal, evisceration, and negative pressure wound therapy.")
HOWTO = "wounds are judged by change, so each skill tells you what to measure, what to count and what to compare with the last note"
INTRO_TITLE = "Introduction: Protect It, Measure It, Count It"
CASE_TITLE = "Case: Karim Benhaddou, From Surgery to Home"
SKILLS = [("15.1 Setting Up a Sterile Field", FIELD),
          ("15.2 Sterile Gloving", GLOVES),
          ("15.3 Wound Assessment and Measurement", ASSESS),
          ("15.4 Simple Dry Dressing Change", DRY),
          ("15.5 Wound Irrigation and Packing", IRRIG),
          ("15.6 Moisture-Retentive Dressings", MOIST),
          ("15.7 Emptying and Measuring Surgical Drains", DRAINS),
          ("15.8 Removing Sutures and Staples", SUTURES),
          ("15.9 Monitoring Negative Pressure Wound Therapy", NPWT)]
