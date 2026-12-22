"""Chapter 13: title, file name, opening text and page order (read by build.py)."""
import figures as FG
from ch13_a import OUTCOMES, INTRO
from ch13_b import VIAL, AMPULE, RECON, MIX
from ch13_c import PEN, TST, SC, IM
from ch13_d import SUMMARY, CASE, Q, PRACTICE_QIDS, TERMS, REFS, ABOUT

TITLE = "Injections: Intradermal, Subcutaneous and Intramuscular"
FILE = "CNS13_Injections"
INTRO_LINE = ("Injections put a medication past the skin, so they act quickly and cannot be taken back. This chapter teaches eight injection skills, "
              "from drawing up a medication to giving it into the dermis, the fat or a muscle, with critical steps based on the best current Canadian evidence.")
DESC = ("drawing up from vials and ampules, reconstitution, mixing insulins, insulin pens, "
        "the tuberculin skin test, subcutaneous anticoagulants and intramuscular sites, landmarks and the Z-track technique.")
HOWTO = "it covers what every injection has in common"
SKILLS = [("13.1 Drawing Up From a Vial", VIAL),
          ("13.2 Drawing Up From an Ampule", AMPULE),
          ("13.3 Reconstituting a Powdered Medication", RECON),
          ("13.4 Mixing Two Insulins in One Syringe", MIX),
          ("13.5 Giving Insulin With a Pen", PEN),
          ("13.6 Intradermal Injection: The Tuberculin Skin Test", TST),
          ("13.7 Subcutaneous Injection, Including Anticoagulants", SC),
          ("13.8 Intramuscular Injection: Sites, Landmarks and Z-Track", IM)]
INTRO_TITLE = "Introduction: Before Any Injection"
CASE_TITLE = "Case: Margaret Okafor, a Morning of Injections"

# Chapter 13 keeps its original figure list (figures.py); later chapters use figures_chNN.py + figures_chNN.json
FIGS = {s: dict(file=f[1], alt=f[6], cap=f[7], w=FG.dims(s)[0], h=FG.dims(s)[1], credit=FG.credit(s)) for s, f in FG.FIGS.items()}
