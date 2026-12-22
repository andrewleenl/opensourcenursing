"""Chapter 5: title, file name, opening text and page order (read by build.py)."""
from ch05_a import OUTCOMES, INTRO
from ch05_b import TEMP, RADIAL, APICAL, DEFICIT, RESP
from ch05_c import MANUAL, AUTO, ORTHO
from ch05_c2 import SPO2, HWB, EWS
from ch05_d import SUMMARY, CASE, Q, PRACTICE_QIDS, TERMS, REFS, ABOUT

TITLE = "Vital Signs and Body Measurements"
FILE = "CNS05_Vital_Signs"
INTRO_LINE = ("Eleven skills that show how a client is doing right now: temperature, pulse, respirations, blood pressure, oxygen saturation, height and weight, "
              "and the early warning score that turns the numbers into action. Good technique makes the numbers true. Good judgment makes them useful.")
DESC = ("temperature routes, radial and apical pulse, pulse deficit, respirations, manual and automated blood pressure, orthostatic vital signs, "
        "pulse oximetry, height, weight and BMI, and early warning scores.")
HOWTO = "it explains how to plan a set of vital signs and what has changed in Canadian guidance"
INTRO_TITLE = "Introduction: Numbers You Can Trust"
CASE_TITLE = "Case: Ines Carvalho, a Change Before Supper"
SKILLS = [("5.1 Temperature: Oral, Axillary, Tympanic, Temporal and Rectal", TEMP),
          ("5.2 Radial Pulse", RADIAL),
          ("5.3 Apical Pulse", APICAL),
          ("5.4 Apical–Radial Pulse Deficit", DEFICIT),
          ("5.5 Respirations", RESP),
          ("5.6 Manual Blood Pressure (Two-Step Method)", MANUAL),
          ("5.7 Automated Blood Pressure", AUTO),
          ("5.8 Orthostatic Vital Signs", ORTHO),
          ("5.9 Pulse Oximetry", SPO2),
          ("5.10 Height, Weight and Body Mass Index", HWB),
          ("5.11 Early Warning Scores and When to Escalate", EWS)]
