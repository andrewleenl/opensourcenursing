"""Chapter 12: title, file name, opening text and page order (read by build.py)."""
from ch12_a import OUTCOMES, INTRO
from ch12_b import RIGHTS, HIGHALERT
from ch12_c import ORAL, SUBL
from ch12_c2 import TOPICAL, EYE, EAR, NOSE
from ch12_c3 import INHALED, RECTVAG
from ch12_d import SUMMARY, CASE, Q, PRACTICE_QIDS, TERMS, REFS, ABOUT

TITLE = "Medication Administration: Principles and Non-Parenteral Routes"
FILE = "CNS12_Medications"
INTRO_LINE = ("Ten skills for giving medications safely: the checks that apply to every route, high-alert medications and controlled substances, and the techniques "
              "for the mouth, skin, eye, ear, nose, lungs, rectum and vagina.")
DESC = ("medication rights, three checks and the eMAR, high-alert medications, independent double checks, controlled-substance counts, oral, sublingual and buccal "
        "medications, crushing, transdermal patches, eye drops, ear drops, nasal sprays, inhalers, nebulizers, and rectal and vaginal medications.")
HOWTO = "it explains orders, the updated “Do Not Use” list, and what to do when something goes wrong"
INTRO_TITLE = "Introduction: The Right to Give, and the Duty to Check"
CASE_TITLE = "Case: Ottilie Hallgren, Nine Medications"
SKILLS = [("12.1 Medication Rights, Three Checks and the eMAR", RIGHTS),
          ("12.2 High-Alert Medications, Double Checks and Controlled Substances", HIGHALERT),
          ("12.3 Oral Tablets, Capsules and Liquids", ORAL),
          ("12.4 Sublingual and Buccal Medications", SUBL),
          ("12.5 Topical and Transdermal Medications", TOPICAL),
          ("12.6 Eye Drops and Ointments", EYE),
          ("12.7 Ear Drops", EAR),
          ("12.8 Nasal Sprays", NOSE),
          ("12.9 Inhalers and Nebulizers", INHALED),
          ("12.10 Rectal and Vaginal Medications", RECTVAG)]
