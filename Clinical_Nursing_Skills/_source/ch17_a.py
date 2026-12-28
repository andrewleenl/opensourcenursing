from lib import box, table
from common import outcomes

OUTCOMES = outcomes(17)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''<p><strong>Perioperative</strong> means all the time around an operation: before it (<strong>preoperative</strong>), during it (<strong>intraoperative</strong>) and after it (<strong>postoperative</strong>). Nurses in the operating room have special training. This chapter is about the two parts that every nurse does: getting a client ready, and looking after the client who comes back.</p>
<p>The time after surgery is the dangerous part. A study led from Canada followed 40,004 people aged 45 or older after operations that were not on the heart. In the first 30 days, 1.8% died. Almost all of these deaths, 99.3%, came after the operation was over. Bleeding, injury to the heart muscle and severe infection were linked to the most deaths (Spence et al., 2019). These problems give early signs, and the nurse at the bedside is the person most likely to see them.</p>
''' + box("canada", "consent, fasting and recovery", '''<ul>
<li><strong>Consent.</strong> In Ontario, the person who proposes the treatment must get the consent (<em>Health Care Consent Act, 1996</em>; CNO, {y:consent}). For an operation, that is the surgeon.</li>
<li><strong>Fasting.</strong> The Canadian Anesthesiologists' Society updates its guidelines every year. Adults may drink clear fluids until 2 hours before anesthesia, and children until 1 hour before (Dobson et al., 2026).</li>
<li><strong>Recovery.</strong> Enhanced Recovery Canada joins many small steps into one plan: shorter fasting, warmth, fewer opioids, early food and early walking (Healthcare Excellence Canada, 2023). Many hospitals now use such a plan. Know yours.</li></ul>''') + '''
<h2 id="consent">Consent for surgery: who does what</h2>
<p>This is often misunderstood, so be clear about it. <strong>You do not get the consent for surgery. You check it.</strong></p>
''' + table("Table 17.2 Consent for an operation in Ontario", ["Person", "Does", "Does not"], [
 ("Surgeon (or the person who proposes the treatment)", "Decides if the client is capable of this decision. Explains the nature of the operation, the benefits, the main risks and side effects, the other options, and what happens without it. Answers questions", "Hand this task to a nurse who only has the form"),
 ("Anesthesiologist", "Explains the anesthetic and its risks, and gets consent for it", "Rely on the consent for the operation alone"),
 ("Nurse", "Checks that consent is there, and that it matches the operation and the side. Checks for consent to blood products, or a refusal. Asks the client to say it in their own words. Witnesses a signature if policy allows it. Calls the surgeon if there is doubt", "Explain the operation for the first time, or push a client who hesitates to sign"),
 ("Client", "Agrees, refuses, or changes their mind at any time, even on the stretcher. Has a trained interpreter if English is a barrier", "Lose that right by signing a form"),
], "Sources: <em>Health Care Consent Act, 1996</em>, ss. 10, 11; CNO ({y:consent}); University Health Network (2026) for the interpreter. A witness confirms only who signed. In an emergency, or when a client is not capable, other rules apply (Section 1.3).") + '''
<h2 id="changed">What has changed</h2>
<p>Surgical care is full of habits. Some are older than the evidence. You may still see the first column in practice.</p>
''' + table("Table 17.3 Old habits and current evidence", ["You may still see", "What the evidence supports", "Section"], [
 ("Nothing by mouth after midnight", "Clear fluids until 2 hours before, or 1 hour for children (Dobson et al., 2026)", "17.1"),
 ("Shaving the skin the evening before", "No hair removal. If hair is in the way, clip it on the day (Tanner &amp; Melen, 2021)", "17.1"),
 ("Dentures, glasses and hearing aids taken away early", "Keep them until the last moment, and give them back at once (Busse et al., 2025)", "17.1"),
 ("Stockings for every client", "Stockings add little for clients who also get a blood thinner (Shalhoub et al., 2020), and are not used after a stroke (Heart and Stroke Foundation of Canada, 2022)", "17.3"),
 ("Bed rest on the day of surgery", "Up in a chair the same day, if safe (Healthcare Excellence Canada, 2023)", "17.5"),
 ("Coughing hard every hour, for everyone", "Deep breaths and walking for all. Coughing for clients with mucus to clear (Strickland et al., 2013). The Canadian pathway for bowel surgery still encourages coughing exercises for all (Healthcare Excellence Canada, 2023), so follow your agency's plan", "17.5"),
 ("Waiting for bowel sounds before any food", "Early food is safe for most clients, also after bowel and gynecologic surgery (Charoenkwan et al., 2024; Healthcare Excellence Canada, 2023)", "17.2"),
 ("Cleaning or changing every new incision each day", "Leave the first dressing for 48 hours if it is dry (NICE, 2020; Tecson et al., 2025)", "17.6"),
]) + '''
<h2 id="scope">Scope: what needs an order</h2>
<p>Assessing, teaching, walking a client and looking at an incision are not controlled acts. <strong>Stockings and compression devices need an order</strong>, because they can harm a client with poor circulation. Medications, IV lines, catheters, bladder scans by protocol and wound care below the skin surface have their own rules (Chapters 9, 12, 14 and 15).</p>
<p>RNs and RPNs both care for clients before and after surgery. An RPN works together with an RN, or the RN takes over, when the client is unstable or the outcome is hard to predict. That is common in the first hours after major surgery (CNO, {y:rpn}, {y:scope}).</p>
<p class="small">Short names for two sources in this chapter: the National Institute for Health and Care Excellence (NICE) writes guidelines for the United Kingdom. The Canadian Patient Safety Institute (CPSI) is now part of Healthcare Excellence Canada.</p>'''
