"""Chapter 19, skills 19.3 and 19.4."""
from lib import steps, box, table, doc, sbar, skill_open

AED = skill_open('''<p>An <strong>automated external defibrillator</strong> (AED) reads the heart rhythm. If the rhythm is one that a shock can stop, it tells you to give the shock. The shock does not start a silent heart. It stops an electrical storm, so that the heart can find its own beat again. Each minute without a shock lowers the chance that it will work by about 10% (Schlesinger, 2024a). The AED talks you through the steps. Your skill is to place the pads well, keep everyone clear, and lose almost no time from cardiopulmonary resuscitation (CPR).</p>{{fig:aedopen}}''',
"anyone may use an AED in an emergency",
'''<ul>
<li>Applying electricity for defibrillation is a <strong>controlled act</strong> (O. Reg. 107/96, s. 1), and it is not one of the five that nurses are authorized to perform. The emergency exception in section 29 (1) (a) of the <em>Regulated Health Professions Act, 1991</em> covers first aid and temporary help. Registered nurses (RNs), registered practical nurses (RPNs), students and the public may all use an AED in an emergency.</li>
<li>With a <strong>manual</strong> defibrillator, a person reads the rhythm and chooses the energy. Nurses who are expected to do this need delegation, with an order or a directive, as well as extra training (CNO, n.d.). Your agency sets this up in advance. Some hospital machines also have an AED setting. Learn how to turn it on.</li>
<li>Check the AED on the schedule that your agency sets, and sign the log.</li>
</ul>''',
["AED with a charged battery, and pads that have not expired", "Spare pads, and child pads or a child key", "Towel, razor and scissors (often in a small pouch on the case)", "Gloves"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 19.11 Using an AED on an adult (★ critical step)", [
 (False, "Keep CPR going. Put the AED beside the client's head, and <strong>turn it on first</strong> (<a href=\"#fig-aedopen\">{{ref:aedopen}}</a>).", "The voice leads you. One person compresses while the other runs the AED.", "Canadian Red Cross (2017); device instructions"),
 (False, "Bare the chest. Dry it if it is wet. With gloves on, peel off any medication patch you can see, and wipe the skin.", "Pads do not stick to wet skin. A patch blocks the current, and the medication can pass into your own skin.", "Canadian Red Cross (2017)"),
 (False, "Very thick hair under the pads: shave it fast. A bra may be moved aside instead of taken off.", "Pads need skin. Women get a public AED less often than men, partly because rescuers hesitate.", "Canadian Red Cross (2017); Heart and Stroke Foundation of Canada [HSFC] (2025a)"),
 (False, "Pad 1: upright on the client's <strong>right</strong> upper chest, just under the collarbone.", "The current must cross the heart from one side to the other.", "HSFC (2025d)"),
 (True, "Pad 2: sideways on the client's <strong>left</strong> side, below the armpit, with its middle in line with the middle of the armpit. Press both pads flat (<a href=\"#fig-aedpads\">{{ref:aedpads}}</a>).", "A pad on the front of the chest sends the current past much of the heart.", "HSFC (2025d)"),
 (False, "Keep the pads off a pacemaker or implanted defibrillator, and off each other. Do not let this delay the shock.", "The device can block the current.", "Canadian Red Cross (2017)"),
 (False, "Plug in the cable if it is not connected.", "Some models cannot read the rhythm until you do.", "Canadian Red Cross (2017); device instructions"),
 (False, "When the AED says that it is analyzing, stop CPR and say <strong>\"Nobody touch the client.\"</strong>", "Movement can look like a heart rhythm.", "Canadian Red Cross (2017)"),
 (True, "Move an oxygen mask, prongs or a bag-valve-mask <strong>at least 1 metre</strong> from the chest.", "A spark in extra oxygen can start a fire.", "Canadian Red Cross (2017), for the fire risk; Resuscitation Council UK [RCUK] (2025a), for the 1 metre"),
 (True, "Shock advised: look from head to toe, say <strong>\"I'm clear, you're clear, everybody's clear\"</strong>, and press the button.", "The shock can pass into anyone who touches the client.", "Canadian Red Cross (2017)"),
 (True, "<strong>Start compressions again at once</strong>, after a shock and after \"no shock advised\". Do not stop to feel for a pulse.", "Even when the shock works, the heart needs help for a while.", "Canadian Red Cross (2017); British Columbia Emergency Health Services (n.d.)"),
 (False, "Go on for 2 minutes, until the AED analyzes again. Change compressors then.", "One pause does two jobs.", "Canadian Red Cross (2017)"),
 (False, "If the client moves or breathes normally, stop CPR. Use the recovery position. <strong>Leave the pads and the AED on.</strong>", "The heart may stop again.", "Canadian Red Cross (2017)"),
 (False, "Tell the team the times and the number of shocks. Put new pads in the AED, check the status light, and document.", "A used AED without pads cannot help the next person.", "Canadian Red Cross (2017); agency policy"),
]) + '''
<p class="small">Source note: For the distance of 1 metre in step 9, we found no Ontario or Canadian source in December 2026. Guidance from the United Kingdom is cited instead.</p>
{{tab:pads}}
{{fig:aedpads}}
<p><strong>"No shock advised" does not mean that the client is well.</strong> It means that a shock cannot help this rhythm. If they are not breathing normally, go on with CPR.</p>
''' + table("Table 19.13 What if…? Special situations with an AED", ["You find", "Do this", "Why"], [
 ("Water", "Move the client out of the water or puddle. Dry the chest. Rain and snow are not a reason to wait.", "Anyone who touches the same puddle can get a shock."),
 ("A metal floor or stretcher", "Use the AED. Keep the pads off the metal.", "It is safe if the pads do not touch it."),
 ("A pacemaker or implanted defibrillator", "Move pad 1 clear of the bulge, or put one pad on the front and one on the back. Not sure? Place the pads as usual.", "How far? The Canadian Red Cross says about 2.5 cm. British guidance says more than 8 cm. Aim for the larger gap if there is room."),
 ("A medication patch", "Gloves on, peel off, wipe, carry on.", "It may hold nitroglycerin, nicotine or an opioid such as fentanyl."),
 ("A piercing or a necklace", "Do not stop to remove it. Place the pad beside it if you can.", "A small change is fine. A pad far from its place is worse."),
 ("A pregnant client", "Use the AED as usual. Keep the womb pushed to the left (Section 19.2).", "An AED is safe in pregnancy."),
 ("A child up to 8 years, or under 25 kg", "Child pads or the child key, one pad on the front and one on the back. None there? Use adult pads, and keep them from touching.", "A shock that is stronger than ideal is better than no shock."),
], "Sources: Canadian Red Cross (2017); RCUK (2025a, 2025d).") + box("safety", "ready when it is needed", '''<p>Look at the AED on your unit this week. Does the <strong>status light</strong> say ready? Are the <strong>pads</strong> sealed and in date (<a href="#fig-aedcheck">{{ref:aedcheck}}</a>)? Is the battery in date? Are there child pads? Is the cabinet unlocked? If a warning light is on, take the AED out of service, replace it, and report it (Canadian Red Cross, 2017).</p>
<p>The crash cart has its own checklist and schedule. Ontario infection control guidance says that each cart should also hold a manual resuscitation bag with a filter, in-line suction catheters, a filtered non-rebreather mask and protective equipment (Provincial Infectious Diseases Advisory Committee [PIDAC], 2025).</p>
{{fig:aedcheck}}''') + box("life", "AEDs at every age", '''<ul>
<li><strong>Babies:</strong> use baby or child pads if you have them, and adult pads if you do not.</li>
<li><strong>Children over 8 years or 25 kg:</strong> treat as adults.</li>
<li><strong>Older adults:</strong> look for a bulge under either collarbone, and for patches on the chest, the arms and the back.</li>
<li><strong>End of life:</strong> an implanted defibrillator can shock a person who is dying. Ask early whether the plan is to turn that function off.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report the time of the collapse, the time of the first shock, the number of shocks, and any sign of life. Report an AED that failed, a missing part or a skin burn as an incident. Keep the AED for the team: its memory holds the rhythm.</p>
''' + sbar("\"I'm Wren Fontaine, RPN in the dialysis clinic. We have a cardiac arrest, and one shock has been given.\"",
"\"Mr. Ignace Cardinal, 59. He was halfway through dialysis when he went limp at 1032. Full code.\"",
"\"Dialysis is stopped and clamped. CPR since 1032, first shock at 1035. He moved his arm at 1037. He is breathing 14 a minute, with a pulse of 92. He has not opened his eyes.\"",
"\"The pads are still on. Please take over the airway. The dialysis nurse is beside you and can give you this morning's potassium.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1032 Went limp in dialysis chair. No response, no normal breathing, no pulse. Chair laid flat. Code called, CPR started 1032. Dialysis nurse stopped dialysis and clamped the lines. 1034 AED on. Nitroglycerin patch removed from L chest, skin wiped. Pads R upper chest and L side of chest. 1035 shock advised, all clear, 1 shock given, CPR resumed at once. 1037 moving L arm, RR 14, P 92 regular. Recovery position, pads left on. Oxygen 15 L/min by non-rebreather, SpO₂ 97%. 1038 code team arrived, care handed over. Skin under pads intact. AED removed from service for download and new pads. ——— W. Fontaine, RPN")

CHOKE = skill_open('''<p><strong>Choking</strong> is a foreign body, most often food, that blocks the airway. A partly blocked airway lets air past, and the person coughs. A fully blocked airway is silent, and the person can lose consciousness within minutes. The skill is to tell the two apart, then to push air up from below the object with back blows and thrusts. If the person goes limp, the treatment becomes cardiopulmonary resuscitation (CPR).</p>
{{fig:backblow}}''',
"act at once, no order needed",
'''<ul>
<li>Back blows, thrusts and CPR are <strong>not controlled acts</strong>. Registered nurses (RNs), registered practical nurses (RPNs), students and the public all do them.</li>
<li>Ask "Are you choking? Can I help?" A nod is consent. If the person cannot answer, the emergency rules apply (<em>Health Care Consent Act, 1996</em>, s. 25).</li>
<li>Removing an object with forceps and a laryngoscope is for people trained in it, such as physicians, paramedics and respiratory therapists.</li>
<li>A client with a swallowing problem needs a plan before the next meal. See Section 8.2.</li>
</ul>''',
["Your hands", "Phone or code button", "Gloves", "At the bedside of a client at risk: suction with a Yankauer tip, and oxygen", "Bag-valve-mask and automated external defibrillator (AED), if the person goes limp"]) + '''
<h2 id="{ID}-steps">Steps</h2>
{{fig:chokesign}}
{{tab:choke}}
''' + steps("Table 19.15 Choking in an adult, awake and then unresponsive (★ critical step)", [
 (False, "Ask: \"Are you choking? Can you speak?\" Listen. A <strong>strong cough or speech</strong>: tell them to keep coughing, stay close, and keep watching. Do nothing else: no back blows, and no water.", "A strong cough works better than anything you can do.", "Heart and Stroke Foundation of Canada [HSFC] (2025a)"),
 (False, "<strong>Weak or silent cough, no speech, a high-pitched noise or none, hands at the throat (<a href=\"#fig-chokesign\">{{ref:chokesign}}</a>), blue or grey lips, or confusion:</strong> the blockage is severe. Call for help now, or send someone: the code line, or 911.", "It can turn into cardiac arrest very fast.", "HSFC (2025a, 2025d)"),
 (False, "Say: \"I'm going to help you.\" Stand at the side and a little behind. Put one arm across the chest, and lean the person well forward.", "When they lean forward, the object falls out and not back down.", "Canadian Red Cross (2025)"),
 (True, "Give <strong>5 back blows</strong>, hard, with the heel of your hand between the shoulder blades (<a href=\"#fig-backblow\">{{ref:backblow}}</a>). Check after each one.", "Back blows first is new in 2025. In Alberta, they cleared choking better than abdominal thrusts did, and they injure fewer people.", "HSFC (2025a, 2025d); Dunne et al. (2024)"),
 (True, "Still blocked: give <strong>5 abdominal thrusts</strong>. Stand behind.", "The thrust pushes air out of the lungs, like a cough.", "HSFC (2025d); Canadian Red Cross (2025)"),
 (True, "Put a fist just above the navel and well below the breastbone (<a href=\"#fig-thrust\">{{ref:thrust}}</a>). Grip it with the other hand.", "The force goes into the abdomen, and not onto bone.", "HSFC (2025d); Canadian Red Cross (2025)"),
 (True, "Pull in and up, each thrust separate.", "Each thrust has to work by itself.", "HSFC (2025d); Canadian Red Cross (2025)"),
 (True, "<strong>Late pregnancy, or your arms do not reach around:</strong> give 5 chest thrusts instead. Fist on the middle of the breastbone, and pull straight back.", "It avoids the womb, and it works when the belly is too large to hold.", "HSFC (2025a); Canadian Red Cross (2025)"),
 (False, "Repeat 5 and 5 until the object comes out or the person goes limp.", "Many people need more than one method.", "HSFC (2025a); Djärv et al. (2025)"),
 (True, "<strong>Limp:</strong> ease the person down. Make sure that the code or 911 has been called, and send for the AED.", "The person needs the team and the AED.", "HSFC (2025a); Canadian Red Cross (2025)"),
 (True, "Start CPR with <strong>30 compressions</strong>. Do not look for a pulse first.", "Compressions also push air up against the object.", "HSFC (2025a); Canadian Red Cross (2025)"),
 (True, "Before the 2 breaths, open the mouth and <strong>look</strong>. Take out an object only if you can see it. <strong>Never sweep a finger blindly.</strong>", "A blind sweep can push the object deeper, and it injures the throat.", "HSFC (2025a); Djärv et al. (2025)"),
 (False, "Give 2 breaths. If the chest does not rise, tilt the head again, try once more, and go back to compressions. Use the AED when it comes.", "Some air may pass after the object moves.", "HSFC (2025a)"),
 (False, "Once it is clear, give oxygen if the SpO₂ is low. Have a physician or nurse practitioner assess everyone who had a severe blockage or any thrusts.", "Thrusts can injure organs inside the belly or chest, and part of the object may still be there.", "Canadian Red Cross (2017)"),
 (False, "Stop the meal. Hold food, fluids and oral medications until swallowing has been assessed. Save the object. Report and document.", "The next bite may do the same.", "Agency policy; Section 8.2"),
]) + '''
{{fig:thrust}}
<p><strong>If you choke and you are alone:</strong> call 911 and leave the line open, go where people can see you, and thrust your own belly against a firm edge such as a chair back or a counter (Canadian Red Cross, 2025).</p>
''' + box("canada", "three answers to one question", '''<p>Canadian sources do not say exactly the same thing in December 2026.</p>
<ul>
<li><strong>Heart &amp; Stroke (2025):</strong> 5 back blows, then 5 abdominal thrusts. This chapter follows it.</li>
<li><strong>Canadian Red Cross (2025):</strong> any two of back blows, abdominal thrusts and chest thrusts, up to 5 of each.</li>
<li><strong>Older Heart &amp; Stroke courses:</strong> abdominal thrusts alone.</li>
</ul>
<p>All of them agree on what matters: act fast, change methods if one fails, and start CPR if the person goes limp. Use what your course and your employer teach, and do not stop to argue about the order.</p>''') + box("safety", "suction \"anti-choking\" devices", '''<p>You may see plunger-like devices for sale that promise to suck out food. The international first aid experts still make <strong>no recommendation</strong> about them (Djärv et al., 2025). In the United States, the regulator (Food and Drug Administration, 2026) has authorized one device, stops many others at the border, and says that a device is only a second option when back blows and thrusts have failed. Finding and unpacking one costs time. No Health Canada position was found when this chapter was written. Hospital suction with a Yankauer tip is for what you can see, and it must not go blindly down the throat (Section 16.4).</p>''') + box("life", "babies, children and older adults", '''<ul>
<li><strong>Baby under 1 year:</strong> lay the baby face down along your forearm, with the head lower than the body, and support the jaw. Give 5 back blows. Turn the baby face up on your thigh, head still low, and give 5 chest thrusts with the <strong>heel of one hand</strong> on the lower half of the breastbone, about one each second. <strong>Never give a baby abdominal thrusts</strong>: they can injure the liver. If the baby goes limp, start CPR (HSFC, 2025a, 2025d).</li>
<li><strong>Child over 1 year:</strong> the same 5 and 5 as an adult. Kneel behind a small child.</li>
<li><strong>Older adults</strong> choke more often. Risks are poor teeth or dentures, dementia, stroke, Parkinson disease, sedatives, and eating alone in bed. Sit them upright, go slowly, and use the right food texture.</li>
<li><strong>A person in a wheelchair:</strong> lock the brakes and lean them forward for the back blows. Kneel behind, and reach around the chair for thrusts if you can. If you cannot reach the belly, use chest thrusts.</li>
</ul>''') + box("teach", "cutting the risk at home", '''<ul>
<li>Sit up to eat. Small bites, no talking with a full mouth, no rush.</li>
<li>For children under 4: cut grapes and cherry tomatoes in quarters lengthwise, cook hard vegetables, and avoid hard candy, popcorn, whole nuts and round slices of sausage.</li>
<li>Keep coins, button batteries and balloons out of reach.</li>
<li>If someone chokes at the table, do not let them leave the room alone.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report at once: any severe choking, even if it cleared, and noisy breathing, a new cough, drooling, pain in the belly or chest, or a low SpO₂ after it. Over the next days, report a fever, a wet cough or fast breathing, which can mean that food went into the lungs.</p>
''' + sbar("\"This is Oriane Desrosiers, RPN at the long-term care home. A resident choked at lunch. The food is out, but his SpO₂ is 90%.\"",
"\"Mr. Baldeep Sohal, 81, had a stroke in May. He is on minced food. He was given a piece of sausage by mistake at 1215.\"",
"\"He went silent and grey. I gave 5 back blows and 4 abdominal thrusts, and a piece about 3 centimetres long came out. He is awake. Respirations 26, coarse sounds at the right base, and his belly is sore.\"",
"\"911 was called, and the paramedics are on the way. I think he needs to be seen in emergency, for aspiration and for injury from the thrusts. Do you agree? I'm holding food, and I've put oxygen on under the directive.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1215 In dining room, stopped talking, hands at throat, no cough, lips grey. 911 called by dietary aide 1215. 5 back blows, no relief. 4 abdominal thrusts; piece of sausage approx. 3 cm came out 1217. Stayed conscious. RR 26, SpO₂ 90% on room air, P 112, BP 148/84. Coarse crackles R base. Oxygen 3 L/min NP per directive, SpO₂ 94%. Abdomen soft, tender above navel, no bruising. NPO. Dr. Lam notified 1222: send to emergency. Son notified 1225. Tray had the wrong texture; incident report filed, kitchen informed. Paramedics took over 1231. ——— O. Desrosiers, RPN")
