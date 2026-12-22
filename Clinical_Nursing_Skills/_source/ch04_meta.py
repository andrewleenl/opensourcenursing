"""Chapter 4: title, file name, opening text and page order (read by build.py)."""
from ch04_a import OUTCOMES, INTRO
from ch04_b import BATH, PERI, ORAL
from ch04_c import UNCON, DENT, HAIR, FOOT
from ch04_c2 import EYES, BED, SKIN
from ch04_d import SUMMARY, CASE, Q, PRACTICE_QIDS, TERMS, REFS, ABOUT

TITLE = "Hygiene, Skin Integrity and Bedmaking"
FILE = "CNS04_Hygiene"
INTRO_LINE = ("Ten skills that keep a client clean, comfortable and safe: bathing, perineal care, mouth and denture care, hair, shaving, feet, eyes, ears, "
              "bedmaking, and the skin checks that prevent pressure injuries. Each one is also a chance to assess.")
DESC = ("bed baths, perineal care, mouth care for conscious and unconscious clients, dentures, hair care and shaving, foot and nail care, eyes, ears and hearing aids, "
        "bedmaking, the Braden Scale, and pressure injury prevention in every skin tone.")
HOWTO = "each skill here is done every day, and the evidence behind several of them has changed"
INTRO_TITLE = "Introduction: Everyday Care That Prevents Harm"
CASE_TITLE = "Case: Winston Clarke, Two Days After a Stroke"
SKILLS = [("4.1 Giving a Complete Bed Bath", BATH),
          ("4.2 Perineal Care", PERI),
          ("4.3 Oral Care for a Conscious Client", ORAL),
          ("4.4 Oral Care for an Unconscious Client", UNCON),
          ("4.5 Denture Care", DENT),
          ("4.6 Hair Care and Shaving", HAIR),
          ("4.7 Foot and Nail Care", FOOT),
          ("4.8 Eye, Ear and Hearing Aid Care", EYES),
          ("4.9 Making an Unoccupied and an Occupied Bed", BED),
          ("4.10 Skin Assessment and Pressure Injury Prevention", SKIN)]
