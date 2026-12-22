"""Writes abbreviations.json (Appendix D of the PDF) from the chapters: every short form that a chapter spells out as "full name (ABC)".

    python _tools\\medsurg_pdf\\make_abbreviations.py

FIX holds the entries that the text cannot give by itself, DROP the ones to leave out (organizations, matching errors).
"""
import collections, glob, html, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..')
DROP = set('CC0 CCS CDC CAS CATIE CHPCA CIHI CNO CRTO CTS CUA HSF IASP GINA MCC NACI OARSI PHAC PIDAC RCPSC RNAO TRC UNDRIP WHO WCAG AODA AHA AHS AI ALL CML SIBICC CSBPR BCIT ROP STOPP MINS CKRT NWB SCALE GCS-P AOM P/F ACA AST AIS anti-dsDNA auto-PEEP HbSS HbF aSAH APD CAPD IAF'.split())
FIX = {  # the word(s) in full, where the automatic match is wrong, partial or has two meanings
 'AML': 'acute myeloid leukemia', 'ARO': 'antimicrobial-resistant organism', 'BNP': 'B-type natriuretic peptide', 'CRP': 'C-reactive protein', 'NMDA': 'N-methyl-D-aspartate', 'TXA2': 'thromboxane A2', 'GCS': 'Glasgow Coma Scale', 'LAD': 'left anterior descending (coronary artery)', 'HEWS': 'Hamilton Early Warning Score', 'POSS': 'Pasero Opioid-Induced Sedation Scale', 'FPS-R': 'Faces Pain Scale–Revised', 'TRAb': 'TSH-receptor antibodies', 'CNST': 'Canadian Nutrition Screening Tool', 'SCD': 'sickle cell disease', 'NRS': 'numeric rating scale', 'CCB': 'calcium channel blocker', 'SNRI': 'serotonin–norepinephrine reuptake inhibitor',
 'A1C': 'glycated hemoglobin', 'ACA': 'anterior cerebral artery', 'ACE': 'angiotensin-converting enzyme; also adverse childhood experiences', 'AIS': 'ASIA Impairment Scale', 'ALL': 'acute lymphoblastic leukemia',
 'AMD': 'age-related macular degeneration', 'ANA': 'antinuclear antibodies', 'AOM': 'acute otitis media', 'APD': 'automated peritoneal dialysis', 'aPTT': 'activated partial thromboplastin time', 'ARB': 'angiotensin receptor blocker',
 'ASA': 'acetylsalicylic acid; also the American Society of Anesthesiologists physical status classification', 'aSAH': 'aneurysmal subarachnoid hemorrhage', 'AST': 'aspartate aminotransferase', 'ATN': 'acute tubular necrosis', 'AV': 'atrioventricular; also arteriovenous',
 'BP': 'blood pressure', 'CAPD': 'continuous ambulatory peritoneal dialysis', 'CAR': 'chimeric antigen receptor', 'CBC': 'complete blood count', 'CaO2': 'arterial oxygen content', 'CKRT': 'continuous kidney replacement therapy (also CRRT)', 'CML': 'chronic myeloid leukemia', 'CO2': 'carbon dioxide', 'CrCl': 'creatinine clearance',
 'CTA': 'computed tomography angiography', 'CTPA': 'computed tomography pulmonary angiography', 'DMARD': 'disease-modifying antirheumatic drug', 'DMT': 'disease-modifying therapy', 'eGFR': 'estimated glomerular filtration rate', 'ESAS-r': 'Edmonton Symptom Assessment System–Revised', 'EVD': 'external ventricular drain',
 'FiO2': 'fraction of inspired oxygen', 'G6PD': 'glucose-6-phosphate dehydrogenase', 'GINA': None, 'HbA1c': 'glycated hemoglobin', 'HbS': 'hemoglobin S', 'HCO3': 'bicarbonate', 'HD': 'hemodialysis; also Huntington disease', 'HR': 'heart rate', 'ICD': 'implantable cardioverter-defibrillator', 'IgE': 'immunoglobulin E', 'IM': 'intramuscular',
 'KDIGO': 'Kidney Disease: Improving Global Outcomes (a guideline group)', 'LABA': 'long-acting beta-2 agonist', 'LPN': 'licensed practical nurse', 'MINS': 'myocardial injury after noncardiac surgery', 'mMRC': 'modified Medical Research Council dyspnea scale', 'MRSA': 'methicillin-resistant Staphylococcus aureus', 'NIV': 'non-invasive ventilation', 'NP': 'nurse practitioner', 'NPO': 'nil per os (nothing by mouth)', 'NSAID': 'nonsteroidal anti-inflammatory drug',
 'NSTE-ACS': 'non-ST-elevation acute coronary syndrome', 'NSTEMI': 'non-ST-elevation myocardial infarction', 'NWB': 'non-weight-bearing', 'PAC': 'premature atrial complex', 'PaCO2': 'partial pressure of carbon dioxide in arterial blood', 'PaO2': 'partial pressure of oxygen in arterial blood', 'PAO2': 'partial pressure of oxygen in the alveoli', 'PCA': 'patient-controlled analgesia; also posterior cerebral artery',
 'PD': 'peritoneal dialysis; also Parkinson disease', 'PE': 'pulmonary embolism', 'PHIPA': 'Personal Health Information Protection Act, 2004 (Ontario)', 'PN': 'practical nursing; also parenteral nutrition', 'PO': 'by mouth', 'PPE': 'personal protective equipment', 'PRN': 'as needed', 'P/F': 'ratio of PaO2 to FiO2', 'pMDI': 'pressurized metered-dose inhaler', 'qSOFA': 'quick Sequential Organ Failure Assessment', 'QTc': 'QT interval corrected for heart rate',
 'RN': 'registered nurse', 'RR': 'respiratory rate', 'SaO2': 'oxygen saturation of arterial blood', 'SBAR': 'Situation, Background, Assessment, Recommendation', 'SBP': 'systolic blood pressure; also spontaneous bacterial peritonitis', 'SCLC': 'small cell lung cancer', 'SI': 'International System of Units', 'SIADH': 'syndrome of inappropriate antidiuretic hormone', 'SpA': 'spondyloarthritis', 'SpO2': 'oxygen saturation measured by pulse oximetry', 'SSc': 'systemic sclerosis', 'STEMI': 'ST-elevation myocardial infarction', 'TST': 'tuberculin skin test', 'TVIA': 'trauma- and violence-informed approach', 'UCP': 'unregulated care provider', 'WBC': 'white blood cell'}
PROPER = ['Canadian', 'Glasgow', 'Edmonton', 'Faces Pain Scale', 'New York Heart Association', 'Pasero', 'Hamilton', 'Guérin', 'Huntington', 'Parkinson', 'Hodgkin', 'Guillain', 'Barré', 'American Sign Language', 'Confusion Assessment Method', 'Clinical Frailty Scale', 'National Early Warning Score', 'National Institutes of Health Stroke Scale', 'Interim Federal Health Program', 'Non-Insured Health Benefits', 'Regulated Health Professions Act', 'International Dysphagia Diet Standardisation Initiative', 'Palliative Performance Scale', 'Prediction of Alcohol Withdrawal Severity Scale', 'Pain Assessment in Advanced Dementia', 'Critical-Care Pain Observation Tool', 'Clinical Opiate Withdrawal Scale', 'Clinical Institute Withdrawal Assessment for Alcohol, Revised', 'Revised Cardiac Risk Index', 'Clinical Judgment Measurement Model', 'Advanced Trauma Life Support', 'Sequential Organ Failure Assessment', 'COPD', 'CKD', 'QT', 'TSH', 'Clostridioides', 'Enterobacterales', 'Pneumocystis', 'Subjective Global Assessment', 'Kidney Failure Risk Equation', 'Nurse Specialized in Wound, Ostomy and Continence', 'Post-Anesthetic Discharge Scoring System', 'Calmette', 'Bacille', 'Pulmonary Embolism Rule-Out Criteria']


def main():
    found = collections.defaultdict(collections.Counter)
    for f in sorted(glob.glob(os.path.join(ROOT, 'Medical-Surgical_Nursing', 'Ch[0-9][0-9]_*.html'))):
        d = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', open(f, encoding='utf-8').read(), re.S)[1])
        for p in d['pages']:
            if p['id'] == 'references':
                continue
            t = html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'</?(?:p|li|td|th|h\d|tr)\b[^>]*>', '\n', (p.get('html') or '') + ' ' + (p.get('case') or ''))))
            for m in re.finditer(r'((?:[\w’\'–/-]+,? ){1,9})\(([A-Za-z][A-Za-z0-9/&-]{1,9})(?:\)|[;,])', t):
                short = m[2] if m[2].isupper() else re.sub(r's$', '', m[2])
                want = re.sub(r'[^A-Z]', '', short).lower()
                if len(want) < 2:
                    continue
                w = m[1].strip().split()
                for n in range(1, len(w) + 1):
                    if w[-n][0].lower() != want[0]:
                        continue
                    left = iter(' '.join(w[-n:]).lower())
                    if all(c in left for c in want):
                        found[short][' '.join(w[-n:]).lower()] += 1
                        break
    out = {}
    for a, c in found.items():
        if a not in DROP:
            out[a] = c.most_common(1)[0][0]
    out.update({k: v for k, v in FIX.items() if v})
    for a, v in out.items():
        for p in PROPER:
            v = re.sub(r'\b%s\b' % re.escape(p), p, v, flags=re.I)
        out[a] = v
    json.dump(dict(sorted(out.items(), key=lambda x: x[0].lower())), open(os.path.join(HERE, 'abbreviations.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    return out


if __name__ == '__main__':
    print(len(main()), 'abbreviations')
