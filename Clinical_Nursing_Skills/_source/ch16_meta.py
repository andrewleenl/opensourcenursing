"""Chapter 16: title, file name, opening text and page order (read by build.py)."""
from ch16_a import OUTCOMES, INTRO
from ch16_b import BREATHING, OXYGEN, PEAK
from ch16_c import YANKAUER, NPSUCTION
from ch16_c2 import TRACHCARE, TRACHSUCTION
from ch16_c3 import CHEST, SPUTUM
from ch16_d import SUMMARY, CASE, Q, PRACTICE_QIDS, TERMS, REFS, ABOUT

TITLE = "Respiratory Care and Oxygen Therapy"
FILE = "CNS16_Respiratory"
INTRO_LINE = ("Nine skills that help a client to breathe: deep breathing and coughing, oxygen to a target, peak flow, suction of the mouth, nose and tracheostomy, "
              "tracheostomy care, chest drainage and sputum.")
DESC = ("deep breathing, coughing and incentive spirometry, nasal prongs, Venturi and non-rebreather masks, oxygen titration and target SpO2, peak flow zones, Yankauer, "
        "nasopharyngeal and tracheostomy suctioning, tracheostomy care and emergencies, chest drainage systems, and sputum specimens for culture and tuberculosis.")
HOWTO = "oxygen is a medication with a target, and suction is a treatment with risks, so each skill starts with a reason and ends with another look at the client"
INTRO_TITLE = "Introduction: The Least That Works, Then Look Again"
CASE_TITLE = "Case: Evangelos Pappas, How Much Oxygen Is Enough?"
SKILLS = [("16.1 Deep Breathing, Coughing and Incentive Spirometry", BREATHING),
          ("16.2 Oxygen Devices and Titrating to a Target SpO₂", OXYGEN),
          ("16.3 Peak Flow Measurement", PEAK),
          ("16.4 Oropharyngeal (Yankauer) Suctioning", YANKAUER),
          ("16.5 Nasopharyngeal Suctioning", NPSUCTION),
          ("16.6 Tracheostomy Care", TRACHCARE),
          ("16.7 Tracheostomy Suctioning", TRACHSUCTION),
          ("16.8 Monitoring a Chest Drainage System", CHEST),
          ("16.9 Collecting a Sputum Specimen", SPUTUM)]
