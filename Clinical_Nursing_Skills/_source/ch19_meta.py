"""Chapter 19: title, file name, opening text and page order (read by build.py)."""
from ch19_a import OUTCOMES, INTRO
from ch19_b import RRT, CPR
from ch19_b2 import AED, CHOKE
from ch19_c import ANA, OPI
from ch19_c2 import HYPO
from ch19_d import SUMMARY, CASE, Q, PRACTICE_QIDS, TERMS, REFS, ABOUT

TITLE = "Emergency Response"
FILE = "CNS19_Emergency_Response"
INTRO_LINE = ("Seven skills for the minutes that matter: calling the rapid response team, CPR, the AED, choking, anaphylaxis, opioid toxicity and low blood sugar.")
DESC = ("recognizing deterioration and calling the rapid response team, sepsis, adult CPR under the 2025 guidelines, using an AED, choking with back blows and abdominal thrusts, "
        "anaphylaxis and epinephrine auto-injectors, opioid toxicity and naloxone, and treating hypoglycemia, with Ontario emergency law and code status.")
HOWTO = "every minute counts in an emergency, so each skill starts with one question about the client and puts the first action before the explanation"
INTRO_TITLE = "Introduction: The First Five Minutes Are Yours"
CASE_TITLE = "Case: Rosalind Achterberg, One Hard Week"
SKILLS = [("19.1 Recognizing Deterioration and Calling the Rapid Response Team", RRT),
          ("19.2 Adult CPR: Basic Life Support", CPR),
          ("19.3 Using an Automated External Defibrillator (AED)", AED),
          ("19.4 Choking: The Conscious and the Unconscious Adult", CHOKE),
          ("19.5 Anaphylaxis and the Epinephrine Auto-Injector", ANA),
          ("19.6 Opioid Toxicity and Naloxone", OPI),
          ("19.7 Treating Hypoglycemia", HYPO)]
