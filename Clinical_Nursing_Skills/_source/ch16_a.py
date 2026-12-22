from lib import box, table
from common import outcomes, INITIATE

OUTCOMES = outcomes(16)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''<p>Oxygen is one of the most common treatments in a hospital, and people forget that it is a medication. It is easy to turn a dial up. It is harder to say why, how far, and when to turn it down again. The same is true of suction. It can save a life in ten seconds, and it can also drop a client's oxygen level and tear the lining of the airway.</p>
<p>This chapter has nine skills. They follow one idea: <strong>give the least that works, then look at the client again.</strong> Some skills that belong with these are in other chapters: counting respirations (Section 5.5), pulse oximetry (Section 5.9), early warning scores (Section 5.11), listening to the lungs (Section 6.3), inhalers and nebulizers (Section 12.9), the nasopharyngeal swab (Section 11.7), choking (Section 19.4) and calling the rapid response team (Section 19.1).</p>
''' + box("canada", "What has changed, and what older notes get wrong", '''<ul>
<li><strong>More oxygen is not safer.</strong> In 25 trials with 16,037 acutely ill adults, more clients died in hospital when oxygen was given freely than when it was given with limits (Chu et al., 2018). Every client on oxygen needs a target, with a top as well as a bottom.</li>
<li><strong>The "hypoxic drive" is not the main story.</strong> Too much oxygen can raise carbon dioxide in some people with chronic obstructive pulmonary disease (COPD). The main reason is that it upsets the match between air and blood flow in the lungs (Abdo &amp; Heunks, 2012). It is never a reason to leave a client short of oxygen.</li>
<li><strong>Incentive spirometers do little on their own.</strong> Walking, pain relief, deep breathing and coughing matter more (Restrepo et al., 2011).</li>
<li><strong>No routine saline down a tracheostomy.</strong> It can lower the oxygen level, and it is not needed as a routine (Blakeman et al., 2022).</li>
<li><strong>Shallow suction first.</strong> Pushing the catheter in until it hits the airway is now a second choice (Blakeman et al., 2022).</li>
<li><strong>Do not strip or milk chest tubes, and do not clamp them as a habit</strong> (Asciak et al., 2023; Doyle &amp; McCutcheon, 2015; London Health Sciences Centre, 2023; Sydney Children's Hospitals Network, 2025).</li>
</ul>''') + '''
<h2 id="authority">Who may do what</h2>
<p>A <strong>controlled act</strong> is a procedure that the law limits to certain professions, because it can do harm. Three of the controlled acts authorized to nursing matter here (College of Nurses of Ontario [CNO], {y:scope}):</p>
<ul>
<li><strong>Giving a substance by inhalation.</strong> Oxygen is a substance that is given by inhalation.</li>
<li><strong>Putting an instrument beyond the point in the nasal passages where they normally narrow, or beyond the larynx.</strong> A nasopharyngeal suction catheter goes past the first of these points.</li>
<li><strong>Putting an instrument into an artificial opening into the body.</strong> A tracheostomy is an artificial opening.</li>
</ul>
<p>''' + INITIATE + '''</p>
<p><strong>Oxygen is different.</strong> Giving a substance by inhalation is <strong>not</strong> on the list of acts that nurses may initiate (O. Reg. 275/94, ss. 15, 15.1). In every setting, a nurse needs an order or a directive to give oxygen. A <strong>directive</strong> is an order for a number of clients who meet set conditions. Many hospitals have one for oxygen, so that a nurse can start it at once and then call. The law also allows a controlled act without an order when someone gives temporary assistance in an emergency. The practice standard says that a workplace where emergencies are likely should not lean on this exception. It should have a process in place (CNO, {y:scope}). Read your agency's oxygen directive on your first day, not during the emergency.</p>
''' + table("Table 16.2 The skills in this chapter and the law in Ontario", ["Skill", "Controlled act?", "What you need"], [
 ("Deep breathing, coughing, incentive spirometer, peak flow", "No", "The care plan. Some agencies want an order for the device."),
 ("Oxygen by any device", "Yes: a substance by inhalation", "An order or directive in every setting. It should give a target oxygen saturation."),
 ("Mouth (Yankauer) suction", "No: the tip stays in the mouth", "Competence and agency policy"),
 ("Nasopharyngeal suction", "Yes: past the narrowing of the nose", "Hospital: an order or directive. Outside: a competent nurse may initiate it if the employer agrees."),
 ("Tracheostomy care and suction", "Yes: an instrument in an artificial opening", "Hospital: an order or directive. Outside: a competent nurse may initiate it if the employer agrees."),
 ("Watching a chest drainage system", "No, if you only monitor", "The care plan. Suction level, removal and irrigation need an order."),
 ("Sputum by coughing", "No", "An order for the laboratory test"),
], "Sources: CNO ({y:scope}); O. Reg. 275/94. Your employer may set tighter limits.") + '''
<h2 id="together">RNs, RPNs and respiratory therapists</h2>
<p>Registered nurses (RNs) and registered practical nurses (RPNs) have the same authority for these acts. What differs is the client. An RPN works alone when the client is stable and predictable. When a client needs more oxygen every hour, has a new tracheostomy, or bleeds into a chest drain, the RPN consults the RN, and care may move to the RN. Registered respiratory therapists (RRTs) are the experts on oxygen devices and airways. Call them early.</p>
''' + box("safety", "Look at the client, not only at the number", '''<p>A pulse oximeter shows <strong>oxygen saturation (SpO₂)</strong>, the percentage of hemoglobin that carries oxygen. It can be wrong. It often reads <strong>too high in people with dark skin</strong>, and low oxygen is then missed (Health Canada, 2022; Sjoding et al., 2020). Section 5.9 explains this. The earliest signs of trouble are a faster breathing rate, restlessness, and a client who cannot finish a sentence. Act on those signs, even when the number looks fine.</p>''') + '''
<h2 id="aerosol">Before you suction: protect yourself</h2>
<p>Suction sprays droplets. Public Health Ontario's advisory committee lists open deep suctioning with the procedures that carry a higher risk of spreading respiratory infection. Anyone within 2 metres wears a medical mask, eye protection, a gown and gloves, even if the client has no symptoms. Close the door of a single room if you can (Provincial Infectious Diseases Advisory Committee [PIDAC], 2025a). Wear a fit-tested N95 respirator if the client may have tuberculosis (TB) or another airborne infection (PIDAC, 2025b). For mouth suction alone, do a risk assessment first (Section 2.3). Masks and eye protection are in Section 2.4.</p>
'''
