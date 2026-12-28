"""Chapter 19: outcomes and introduction."""
from lib import box, table
from common import outcomes, INITIATE

OUTCOMES = outcomes(19)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''
<p>Most emergencies on a ward are not sudden. The breathing got faster at noon. The client was "not quite right" at three. By the time someone calls a code, the warning signs have often been in the chart for hours. The best emergency skill is therefore an early phone call, and Section 19.1 starts there.</p>
<p>It also covers the first minutes of a stroke, heavy bleeding and a fire. The other six skills are for the minutes when you cannot wait for anyone: CPR, the AED, choking, anaphylaxis, opioid toxicity and low blood sugar. Each is short. Each is built from a few steps that must be right the first time, so practise them aloud, with your hands, until they are dull.</p>
<p>This chapter does not replace a hands-on course. Your program and your employer will ask for a current basic life support (BLS) certificate. Vital signs and early warning scores are in Chapter 5, glucose testing is in Section 11.1, intramuscular (IM) injection is in Section 13.8, oxygen is in Section 16.2, suction is in Section 16.4, and seizures are in Section 18.5.</p>
{{tab:chain}}
''' + box("canada", "What has changed, and what older notes get wrong", '''<p>New resuscitation guidelines came out on October 22, 2025. Heart &amp; Stroke sets them for Canada, and other Canadian training programs build on them (Heart and Stroke Foundation of Canada [HSFC], 2025b). The main changes for nurses (HSFC, 2025a):</p>
<ul>
<li><strong>One chain of survival</strong> replaces the separate chains for adults, children, hospital and community. It is shown in Table 19.2.</li>
<li><strong>Choking:</strong> 5 back blows come first, then 5 abdominal thrusts, for adults and for children. Older Heart &amp; Stroke notes start with abdominal thrusts. Canadian Red Cross courses already used back blows (Canadian Red Cross, 2017).</li>
<li><strong>Babies:</strong> the two-finger method for compressions is no longer recommended. Use the heel of one hand, or two thumbs with the hands around the chest.</li>
<li><strong>A bra</strong> can be moved aside for the AED pads. It does not always have to come off.</li>
<li><strong>Opioids:</strong> naloxone is now part of the BLS sequence for nurses, beside the breaths and never instead of them.</li>
</ul>
<p>An older certificate may not match. The interim Heart &amp; Stroke materials of late 2025 taught the 2025 steps, but said that "exams and assessments will continue to follow the 2020 Guidelines" until the new materials arrived (HSFC, 2025d). The 2025 Canadian Red Cross guide lets first aiders alternate <em>any two</em> of back blows, abdominal thrusts and chest thrusts, and still shows two fingers for a baby (Canadian Red Cross, 2025). If your course and this chapter differ, ask your instructor, and follow your employer's policy at work.</p>''') + '''
<h2 id="authority">Who may do what in an emergency</h2>
<p>Several skills in this chapter contain a <strong>controlled act</strong>. Giving epinephrine, glucagon or naloxone by needle is one. Normally you need an order or a directive for it. Applying electricity for defibrillation is another (O. Reg. 107/96, s. 1), and using an AED counts. It is not one of the five acts that RNs and RPNs are authorized to perform (Table 1.9). Outside an emergency, a nurse may do it only when it has been delegated, with an order or a directive in place (CNO, n.d.). The law makes an exception for emergencies, shown in Table 19.3.</p>
''' + table("Table 19.3 Emergency law in plain words (Ontario, December 2026)", ["Rule", "What it says", "What it means for you"], [
 ("<em>Regulated Health Professions Act, 1991</em>, s. 29 (1) (a)", "A person may do a controlled act when they are giving first aid or temporary help in an emergency.", "You may act at once, within what you know how to do. The exception is for emergencies, not for routine care."),
 ("CNO scope of practice standard", "Where emergencies can be expected, the workplace should have a process that gives nurses the authority to act.", "Look for your unit's <strong>directives</strong> for hypoglycemia, anaphylaxis and naloxone on your first day."),
 ("<em>Health Care Consent Act, 1996</em>, s. 25", "Emergency treatment can be given without consent if the person is not capable and waiting for consent would prolong severe suffering or risk serious bodily harm.", "Treat now. Find the substitute decision-maker as soon as you can. Write down why it was an emergency."),
 ("<em>Health Care Consent Act, 1996</em>, s. 26", "No emergency treatment if you have good reason to believe that the person refused it earlier, when capable and aged 16 or older.", "A known wish counts, even in an emergency."),
 ("<em>Good Samaritan Act, 2001</em>", "Protects health professionals who give free emergency first aid outside a hospital or a place that is equipped for it.", "It is for the sidewalk, not for your shift."),
 ("<em>Good Samaritan Drug Overdose Act</em> (Canada)", "People at an overdose who call for help cannot be charged with simple drug possession.", "Tell people this. It saves lives. See Section 19.6."),
], "Sources: O. Reg. 107/96; CNO ({y:scope}); Health Canada (2026a); and the Acts named in the table.") + f'''<p>{INITIATE} The emergency exception applies in every setting.</p>
<p><strong>RN and RPN.</strong> Both recognize the emergency, call, and start. CNO lists "recognizes and responds immediately" to a client in trouble among the entry competencies for RPNs (CNO, {{y:rpn}}). A client whose condition is unstable needs an RN working with the RPN, and often a transfer of care. Nobody waits for the RN before calling the team or starting CPR.</p>
<h2 id="code-status">Code status: know it before you need it</h2>
<p>Everyone gets CPR unless there is a reason not to start: serious danger to the rescuer, clear signs of irreversible death, or a valid direction that refuses it (HSFC, 2025a). So learn each client's code status at the start of the shift, and say it at every handover.</p>
<ul>
<li><strong>In your agency,</strong> the plan of treatment or order in the chart guides you. It says what the client wants, not only "do not resuscitate" (DNR).</li>
<li><strong>At home or in a transfer,</strong> paramedics and firefighters follow the Ontario <strong>DNR Confirmation Form</strong>. It has a serial number, and a physician, RN(EC), RN or RPN may complete it. The original or a full copy must be there for the crew to see. If the person asks for CPR after all, paramedics must give it (Ontario Ministry of Health, 2023).</li>
<li><strong>DNR does not mean "do not treat".</strong> A client with a DNR order still gets help for choking, anaphylaxis, low sugar and pain, unless their plan says otherwise.</li>
<li><strong>If you cannot find out fast, start.</strong> You can stop when the plan is found.</li>
</ul>
''' + box("safety", "Four habits for every emergency", '''<ol>
<li><strong>Look before you touch.</strong> Traffic, needles, electricity, violence, smoke. You cannot help if you are hurt.</li>
<li><strong>Call early and out loud.</strong> Know the number: an internal code line in a hospital, 911 elsewhere. Say where you are first.</li>
<li><strong>Stay with the client.</strong> Send someone else for the cart.</li>
<li><strong>Say it, hear it back, say "done".</strong> This is <strong>closed-loop communication</strong>: "Naloxone 4 mg in the nose, please." "Naloxone 4 mg in the nose." "Naloxone given, 1412."</li>
</ol>''') + '''
<h2 id="after">After the emergency</h2>
<p>A short talk right after the event, and a longer one later, are both reasonable, and help the team to improve (HSFC, 2025a). Ask three questions: What went well? What was hard? What will we change? Restock the cart, report any incident or near miss, and check on each other. Crying, shaking or sleeping badly after a first code is common. Ask for help if it does not ease.</p>
'''
