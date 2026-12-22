"""Chapter 18: title, file name, opening text and page order (read by build.py)."""
from ch18_a import OUTCOMES, INTRO
from ch18_b import FALLS, POSTFALL
from ch18_c import ALT, RESTRAIN
from ch18_c2 import SEIZURE, DEESC
from ch18_d import SUMMARY, CASE, Q, PRACTICE_QIDS, TERMS, REFS, ABOUT

TITLE = "Client Safety: Falls, Restraints, Seizures and De-escalation"
FILE = "CNS18_Client_Safety"
INTRO_LINE = ("Six skills that keep people from harm: preventing falls, checking a client after a fall, finding alternatives to restraints, "
              "using a physical restraint lawfully and safely, caring for a client during a seizure, and calming a tense moment.")
DESC = ("fall risk and fall prevention, assessment after a fall, least restraint and Ontario restraint law, applying and monitoring a physical restraint, "
        "seizure precautions and first aid, and de-escalation and personal safety.")
HOWTO = "most safety problems start as a need that nobody met, so look for the need first"
INTRO_TITLE = "Introduction: Find the Need First"
CASE_TITLE = "Case: Fiorella Bianchi, Low Risk on Paper"
SKILLS = [("18.1 Falls Risk Screening and Prevention", FALLS),
          ("18.2 Assessing a Client After a Fall", POSTFALL),
          ("18.3 Least-Restraint Alternatives", ALT),
          ("18.4 Applying and Monitoring a Physical Restraint", RESTRAIN),
          ("18.5 Seizure Precautions and Care During a Seizure", SEIZURE),
          ("18.6 De-escalation and Personal Safety", DEESC)]
