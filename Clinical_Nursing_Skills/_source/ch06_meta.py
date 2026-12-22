"""Chapter 6: title, file name, opening text and page order (read by build.py)."""
from ch06_a import OUTCOMES, INTRO
from ch06_b import TECH, H2T, RESP, CARD
from ch06_c import ABDO, NEURO, NV
from ch06_c2 import PVA, DEL, SWAL
from ch06_d import SUMMARY, CASE, Q, PRACTICE_QIDS, TERMS, REFS, ABOUT

TITLE = "Physical Assessment Techniques"
FILE = "CNS06_Physical_Assessment"
INTRO_LINE = ("Ten assessment skills: the four basic techniques, the head-to-toe screen, the lungs, heart, abdomen, nervous system, limbs and circulation, "
              "and the two bedside screens that catch delirium and unsafe swallowing.")
DESC = ("head-to-toe assessment, lung and heart sounds, abdominal assessment, the Glasgow Coma Scale and pupils, neurovascular checks and compartment syndrome, pulses, "
        "capillary refill and edema, delirium screening, and swallowing screening after a stroke.")
HOWTO = "assessment starts every other skill, and several familiar habits are not supported by the evidence"
INTRO_TITLE = "Introduction: Seeing the Change First"
CASE_TITLE = "Case: Wanda Kowalczyk, Four Days With a Broken Leg"
SKILLS = [("6.1 Inspection, Palpation, Percussion and Auscultation", TECH),
          ("6.2 Head-to-Toe Screening Assessment", H2T),
          ("6.3 Respiratory Assessment and Lung Sounds", RESP),
          ("6.4 Cardiac Assessment and Heart Sounds", CARD),
          ("6.5 Abdominal Assessment and Bowel Sounds", ABDO),
          ("6.6 Neurological Checks: Coma Scale, Pupils and Limb Strength", NEURO),
          ("6.7 Neurovascular Assessment of a Limb", NV),
          ("6.8 Pulses, Capillary Refill and Edema", PVA),
          ("6.9 Delirium Screening", DEL),
          ("6.10 Bedside Swallowing Screen", SWAL)]
