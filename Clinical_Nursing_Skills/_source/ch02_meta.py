"""Chapter 2: title, file name, opening text and page order (read by build.py)."""
from ch02_a import OUTCOMES, INTRO
from ch02_b import RUB, WASH, PCRA
from ch02_c import DON, DOFF, SEAL
from ch02_c2 import PRECAUTIONS, SHARPS
from ch02_d import SUMMARY, CASE, Q, PRACTICE_QIDS, TERMS, REFS, ABOUT

TITLE = "Infection Prevention and Control"
FILE = "CNS02_Infection_Prevention"
INTRO_LINE = ("Eight skills stop infection from spreading: cleaning your hands with hand rub or soap, assessing the risk before every contact, putting on and "
              "taking off protective equipment, checking the seal of an N95, setting up precautions, and staying safe around sharps. This chapter teaches each one to current Ontario guidance.")
DESC = ("hand hygiene, point-of-care risk assessment, putting on and taking off PPE, N95 seal checks, contact, droplet and airborne precautions, "
        "sharps safety and needlestick response.")
HOWTO = "it teaches the hand hygiene and protective equipment steps that every later chapter relies on"
INTRO_TITLE = "Introduction: Breaking the Chain of Infection"
CASE_TITLE = "Case: Mateo Villanueva, Two Days on a Medical Unit"
SKILLS = [("2.1 Hand Hygiene With Alcohol-Based Hand Rub", RUB),
          ("2.2 Hand Hygiene With Soap and Water", WASH),
          ("2.3 Point-of-Care Risk Assessment and Routine Practices", PCRA),
          ("2.4 Putting On Personal Protective Equipment", DON),
          ("2.5 Taking Off Personal Protective Equipment", DOFF),
          ("2.6 N95 Respirator Seal Check", SEAL),
          ("2.7 Setting Up Contact, Droplet and Airborne Precautions", PRECAUTIONS),
          ("2.8 Sharps Safety and Needlestick Response", SHARPS)]
