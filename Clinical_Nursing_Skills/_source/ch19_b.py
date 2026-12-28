"""Chapter 19, skills 19.1 and 19.2."""
from lib import steps, box, table, doc, sbar, skill_open

RRT = skill_open('''<p>A <strong>rapid response team</strong> (RRT) brings critical care skill to a client who is getting worse on a ward, before the heart stops. At The Ottawa Hospital, for example, the daytime team is a critical care physician, a registered nurse (RN) and a respiratory therapist (Fernando et al., 2019). Other hospitals call it a critical care outreach team or a medical emergency team. This skill is to notice the change, trust it, call, and have the right things ready when the team walks in.</p>''',
"assessing and calling need no order",
'''<ul>
<li>This skill is <strong>not a controlled act</strong>. Any nurse or student may call the team. No one needs a prescriber's permission.</li>
<li>CNO expects the registered practical nurse (RPN) to recognize and respond immediately when a client's condition is deteriorating (CNO, {y:rpn}). An unstable client then needs an RN at the bedside, working with the RPN.</li>
<li>What you give while you wait, such as oxygen or intravenous (IV) fluid, needs an order or a directive. Many agencies have one.</li>
<li>Long-term care homes, clinics and private homes have no such team. There, the same signs mean a call to the physician or nurse practitioner at once, or 911.</li>
</ul>''',
["Vital signs equipment, with a working pulse oximeter", "The early warning score your agency uses", "The team's number, posted at the desk and on your badge", "Oxygen and suction, checked and ready", "Glucose meter", "The chart: last vital signs, medications, allergies, code status and recent blood work"]) + '''
<h2 id="{ID}-signs">What counts as a trigger?</h2>
<p>Agencies use a score, a list of single triggers, or both. Section 5.11 teaches the scores, with the National Early Warning Score 2 (NEWS2) as the example. Table 19.5 is the list of one Ontario hospital. <strong>Learn your own agency's list.</strong></p>
{{tab:ladder}}
''' + table("Table 19.5 Single triggers for a rapid response call: one Ontario example", ["Look at", "Call if", "What it may mean"], [
 ("Airway", "Threatened airway, stridor, or too many secretions", "Swelling, blockage, or a client too sleepy to protect the airway"),
 ("Breathing", "8 breaths a minute or fewer, or 30 or more", "Opioids, tiredness, pneumonia, a clot in the lung"),
 ("Oxygen", "SpO₂ below 90% on 50% oxygen or 6 L/min", "The lungs are failing to keep up"),
 ("Heart rate", "40 a minute or fewer, or 130 or more", "Bleeding, infection, a rhythm problem"),
 ("Systolic blood pressure", "90 mmHg or lower, 200 or higher, or a drop of 40 or more", "Shock, bleeding, stroke, a medication effect"),
 ("Consciousness", "A drop of more than 2 points on the Glasgow Coma Scale", "Low sugar, stroke, seizure, sepsis, high carbon dioxide"),
 ("Urine", "Less than 100 mL in 4 hours", "The kidneys are short of blood flow"),
 ("You", "<strong>You are worried</strong>, you need help, or treatment is not working", "You have seen a change that the numbers do not show yet"),
], "Triggers from The Ottawa Hospital (Fernando et al., 2019, Table S1 in Additional file 1). The last column is this book's explanation.") + '''
<p>A trigger list says when to call <strong>the team</strong>. Call the physician or nurse practitioner earlier. After a head injury, for example, report any drop on the Glasgow Coma Scale at once (Section 6.6).</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 19.6 Recognizing decline and calling the rapid response team (★ critical step)", [
 (True, "Look at the client first. Are they awake? Are they breathing normally?", "The answers tell you which team to call.", "Canadian Red Cross (2018)"),
 (True, "If not, this is a code blue: go to Section 19.2.", "The team is for a client who is getting worse. The code is for one whose heart or breathing has stopped.", "Canadian Red Cross (2018)"),
 (False, "Work through airway, breathing, circulation, disability and exposure (<strong>ABCDE</strong>). Fix each problem as you find it: sit them up, suction, give oxygen if your directive allows it, press on bleeding. <strong>One trigger from Table 19.5? Call the team now (step 8).</strong> Someone else can finish steps 4 to 7 while you wait.", "The order puts the fastest killers first.", "Ontario Ministry of Health (2023); Resuscitation Council UK [RCUK] (2025c), for the ABCDE order"),
 (False, "Take a full set of vital signs yourself, now. Count the breathing for 60 seconds. Check for drowsiness and new confusion.", "The breathing rate often changes early, and it is the sign that people guess.", "Section 5.5; Royal College of Physicians [RCP] (2017)"),
 (False, "Test the blood sugar of any client who is confused, drowsy or having a seizure.", "Low sugar can look like a stroke, alcohol or sepsis. It takes minutes to find and to fix.", "Section 19.7; Lega et al. (2023)"),
 (False, "Work out the score. Then look at the <strong>trend</strong> over the last 24 hours, not only at the number now.", "A slow drift is easy to miss when each nurse sees one point of it.", "RCP (2017)"),
 (False, "Ask aloud: \"Could this be sepsis?\" Look for infection, shivering, mottled skin and little urine.", "Sepsis was behind about 1 in 4 rapid response calls in a 2026 review.", "Soh et al. (2026); Prescott et al. (2026)"),
 (True, "<strong>Call.</strong> Use the team number if there is a trigger, a high score, or strong worry. If the first person does not act and you are still worried, call the next.", "A team can only help if somebody calls. A call that turns out to be nothing is still a good call.", "Heart and Stroke Foundation of Canada [HSFC] (2025a); agency policy"),
 (False, "Stay with the client. Send someone else for the cart (<a href=\"#fig-cart\">{{ref:cart}}</a>), the chart and the RN.", "A client who meets a trigger can stop breathing in the minute you are away.", "Agency policy"),
 (False, "Start what your directives let you start: oxygen to the target, a better position, IV access. Repeat the vital signs every few minutes.", "The team can work at once if the basics are done.", "Agency policy"),
 (False, "When the team arrives, say the code status aloud, and hand over with SBAR in under a minute. Then stay.", "You know this client, and the team does not. Your story helps them more than your tasks.", "Section 1.6"),
 (False, "Before the team leaves, agree on a plan: who watches, how often, and what to call back for.", "A client can get worse again after the first call.", "Agency policy"),
 (False, "Tell the client and family what is happening. Document the times, the findings, who came and what was done.", "Families often see the change first. The times show how fast the team worked.", "CNO ({y:documentation})"),
]) + '''
{{tab:roles}}
{{fig:cart}}
''' + box("judge", "sepsis cannot wait for a perfect score", '''<p><strong>Sepsis</strong> is an infection that has begun to damage the body's own organs. The 2026 international guideline (Prescott et al., 2026) says:</p>
<ul>
<li>Screen with a tool such as NEWS2, and not with the short qSOFA score alone.</li>
<li>Take blood cultures as soon as possible, ideally <strong>before</strong> the antibiotic (Section 14.2). Expect a lactate test too. Do not let a difficult vein hold back the antibiotic.</li>
<li>In shock, or when sepsis is probable, the antibiotic goes in <strong>within 1 hour</strong>. When sepsis is only possible and there is no shock, the team looks fast for another cause, and gives it within 3 hours if the worry stays.</li>
<li>For low blood pressure or a high lactate, expect an order for IV fluid: at least 30 mL for each kilogram in the first 3 hours.</li>
</ul>
<p>Your part is the call, the cultures, the IV line and the clock. Say the time aloud: "Sepsis suspected, 1420."</p>''') + box("rn", "the first hour of sepsis", '''<p>An RPN or a student may make the call. Once the client is unstable, the RN leads the bedside care until the team takes over. Florentyna Wisniewska, in the report below, has a blood pressure of 86/48 and weighs 60 kg.</p>
<ul>
<li><strong>Give out the jobs by name.</strong> One person on vital signs, one on the vein and the cultures, one writing times. Keep yourself free to look at the whole picture.</li>
<li><strong>Work out the mean arterial pressure (MAP).</strong> Add the systolic to twice the diastolic, and divide by 3: (86 + 48 + 48) ÷ 3 = 61 mmHg. In septic shock the first target is about 65. For a client aged 65 or older, 60 to 65 is enough (Prescott et al., 2026). She is 74, so 61 is just inside. She is also confused, mottled and passing little urine, so she still needs treatment now.</li>
<li><strong>Check the fluid order against the weight.</strong> 30 mL/kg × 60 kg = 1,800 mL over the first 3 hours. Ask for a plan if the client has heart or kidney failure. Reassess after each bolus: MAP, breathing, lung sounds, urine and capillary refill.</li>
<li><strong>Do not let the pressure wait for a central line.</strong> If the MAP stays low after fluid, or the client is in unstable shock, the team may start a vasopressor through a good peripheral vein (Prescott et al., 2026). Follow your policy on the size and place of the IV, and check the site often, because a leak can destroy tissue.</li>
<li><strong>Read the second lactate with the client.</strong> A falling lactate, warm skin and more urine mean that the plan is working. A lactate that does not fall means: call again, even if the blood pressure looks better.</li>
<li><strong>Decide who cares for this client next.</strong> She is unstable and her needs change by the minute, so the RN takes over the care, or works beside the RPN, until she is transferred.</li>
</ul>''') + box("canada", "\"just drunk\" is not an assessment", '''<p>Some clients are judged before they are assessed. In the 2020 review of racism in British Columbia health care, 26% of Indigenous people said that they were always treated as if they were drunk, or were asked about substance use. Among other people it was 5%. One man was sent away, and then to jail, with two cracks in his pelvis. He said that staff had taken him for a drunk (Turpel-Lafond, 2020). In Alberta, First Nations clients left emergency departments before their care was finished about twice as often as others, and the severity of the illness did not explain it. Some said that the first question was how much they had had to drink (McLane et al., 2024).</p>
<p>Make the skill the same for everyone:</p>
<ul>
<li><strong>Same triggers, same speed.</strong> Full vital signs, glucose, SpO₂ and a look for head injury come before any idea about alcohol. A person who <em>has</em> been drinking can also have sepsis, low sugar or a bleed in the brain.</li>
<li><strong>Chart what you see.</strong> Write "drowsy, speech slurred, glucose 2.4", not "intoxicated".</li>
<li><strong>Believe the person and the family</strong> when they say "this is not normal for him".</li>
<li><strong>If someone hands over a label, ask for the numbers.</strong> "What were his glucose and his breathing rate?"</li>
<li><strong>Offer the Indigenous patient navigator</strong> if your agency has one. If a client wants to leave, ask what would make it possible to stay.</li>
</ul>''') + box("deeper", "do these teams save lives?", '''<p>The evidence is mixed. A review of 29 studies found fewer deaths after teams were set up (Maharaj et al., 2015). A stricter Cochrane review of four randomized trials found little or no difference in deaths, with low certainty (McGaughey et al., 2021). One possible reason is that staff saw the triggers and did not call. The 2025 guidelines support early warning systems and rapid response teams for adults in hospital (HSFC, 2025a).</p>''') + box("life", "decline looks different at each age", '''<ul>
<li><strong>Children</strong> keep a normal blood pressure until very late. Trust fast breathing, a fast heart, grey or mottled skin, and a child who is too quiet. Use a pediatric score. Listen to the parent who says "this is not like my child".</li>
<li><strong>Pregnancy and the weeks after birth:</strong> NEWS2 does not fit. Use your agency's maternal score, and call the obstetric team too.</li>
<li><strong>Older adults:</strong> new confusion, a fall, or not eating may be the only sign. There may be no fever. A pressure of 110 is a large drop for someone who lives at 160.</li>
<li><strong>People with darker skin:</strong> look for a colour change in the gums, the inner eyelids and the palms. A pulse oximeter may read too high (Section 5.9).</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report at once: any trigger, a score that calls for it, a new change in alertness, or a client or relative who says that something is very wrong. Say how fast it changed, and what you need. A plain opening line works best: "I am worried about this client, and I need you here now."</p>
''' + sbar("\"Rapid response to 5 West, bed 12. This is Imani Boakye, RPN. My client is Florentyna Wisniewska, 74, full code. Her blood pressure is 86 over 48, and she is newly confused.\"",
"\"She had a kidney stone removed yesterday. She was clear and walking this morning. Her temperature was 38.4 at noon.\"",
"\"Now respirations 28, SpO₂ 91% on room air, pulse 118, temperature 38.9. Her NEWS2 is 15, up from 3. Glucose is 7.2. She has passed 60 mL of urine in 4 hours. I think this is sepsis.\"",
"\"I need the team now. Oxygen is on under the directive, the RN is putting in a second IV, and the culture bottles are here. Do you want fluid started?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1410 Found newly confused, skin mottled at knees. RR 28, SpO₂ 91% on room air, BP 86/48, P 118 reg, T 38.9 °C, capillary glucose 7.2 mmol/L. NEWS2 = 15; was 3 at 1000. Urine 60 mL since 1000, cloudy. 1411 rapid response team called; T. Roy, RN, at bedside. 1412 oxygen 2 L/min NP per directive, SpO₂ 95%. 1415 team arrived, SBAR given, full code confirmed. 1418 blood cultures × 2 and lactate drawn. 1420 Ringer's lactate 500 mL IV bolus, 1425 IV antibiotic, both started by T. Roy, RN, as ordered by Dr. L. Haddad. Daughter phoned 1430. 1435 lactate 3.8 mmol/L, Dr. Haddad told. 1440 BP 94/54, RR 24; second 500 mL bolus started. VS every 5 min, see flow sheet. Transferred to critical care 1505. ——— I. Boakye, RPN") + '''
<h2 id="{ID}-stroke">When a client may be having a stroke</h2>
<p>A stroke can start while a client is in bed for something else, and it can happen at any age. About 2 million brain cells die every minute without treatment (HSFC, 2022). Treatment depends on how fast you call, and on what you can tell the team.</p>
<ul>
<li><strong>Check with FAST.</strong> <strong>F</strong>ace: ask for a smile. Does one side droop? <strong>A</strong>rms: ask the client to raise both. Does one drift down? <strong>S</strong>peech: is it slurred, jumbled or gone? <strong>T</strong>ime: call now. British Columbia also teaches <strong>VAN</strong>: new trouble with <strong>v</strong>ision, with words (<strong>a</strong>phasia), or with noticing one side (<strong>n</strong>eglect) (Stroke Services BC, 2026).</li>
<li><strong>Call your agency's stroke code or the rapid response team right away,</strong> or 911 outside a hospital. Call even if the signs have gone away (HSFC, 2022).</li>
<li><strong>Find out when the client was last well.</strong> This is not the time when you found the signs. A client who went to bed well at 2200 and woke with a weak arm at 0600 was last well at 2200. Ask the last nurse, the family and the roommate. Never decide that it is too late to call. Some clients can be treated up to 24 hours after they were last seen well (Stroke Services BC, 2026).</li>
<li><strong>Test the blood sugar.</strong> Low sugar can look like a stroke. Also take the heart rate and rhythm, blood pressure, temperature and SpO₂, and watch for a seizure (HSFC, 2022).</li>
<li><strong>Do not treat a high blood pressure without an order.</strong> If it falls too fast, more of the brain can be damaged (HSFC, 2022). Tell the team the number.</li>
<li><strong>Nothing by mouth, not even pills,</strong> until a swallowing screen is done and passed (HSFC, 2022). See Section 6.10.</li>
<li><strong>Find the blood thinner on the MAR,</strong> and the time of the last dose. This can change the treatment (HSFC, 2022). Tell the team about recent surgery too.</li>
<li><strong>Stay with the client, and get ready to move.</strong> A scan of the brain comes first, and nothing should delay it.</li>
</ul>
<p><strong>Sudden chest pain or pressure</strong> is just as urgent: get help at once (Section 6.4).</p>
<h2 id="{ID}-bleed">When a client is bleeding heavily</h2>
<p>A client can bleed to death within minutes from a wound, a fresh incision, a dialysis fistula, or an arterial line that has come out. You do not need an order to press. Steps 1, 2 and 4 are critical steps.</p>
<ol>
<li><strong>Press hard, right away,</strong> on the exact place that bleeds. Use gauze, a towel, or your gloved hand if that is all you have. On a fistula, press with two fingers over the gauze (BC Renal, 2020), because a thick pad spreads the pressure. Call for help while you press (Canadian Red Cross, 2025).</li>
<li><strong>Keep pressing.</strong> Do not lift the dressing to look. If blood soaks through, leave it there and put another one on top (Canadian Red Cross, 2025). Then press harder. <strong>A fistula is different.</strong> Do not build a thick pad there. Keep two fingers on the exact place. If it still bleeds, check that you are pressing in the right place, and press harder (University Hospitals Birmingham NHS Foundation Trust, 2026).</li>
<li><strong>Send someone else</strong> to call the rapid response team, or 911 in the community, and to bring oxygen and supplies. Say "heavy bleeding" and where.</li>
<li><strong>If pressure does not control bleeding from an arm or a leg, use a tourniquet.</strong> Place it 5 to 10 cm above the wound, and at least 2.5 cm above a joint. Tighten it until the bleeding stops. Write down the time (Canadian Red Cross, 2025). It hurts, so say so before you tighten it. Do not loosen it. The team that takes over decides when it comes off. Where a tourniquet cannot go, such as the groin, push gauze firmly into a deep wound, layer by layer, and then press hard on top (AboutKidsHealth, 2025).</li>
<li><strong>If something is stuck in the wound, leave it there.</strong> Press around it, and not on it.</li>
<li><strong>Lay the client flat, and keep them warm.</strong> Give nothing to eat or drink. Check breathing, pulse, blood pressure and alertness again and again.</li>
<li><strong>Save what you can measure:</strong> dressings, pads and drains. Tell the team about blood thinners and the last dose.</li>
</ol>
<p><strong>Bleeding can also be hidden.</strong> Look under the client, behind the back and in the drains. A fast pulse, pale and clammy skin, restlessness, thirst, or a belly or thigh that grows hard can be the only signs. Do not wait for the blood pressure to fall.</p>
<h2 id="{ID}-fire">When there is a fire, and what the code colours mean</h2>
<p>Ontario hospitals use the same colours for overhead emergency calls. Learn the emergency number, the nearest alarm and two ways out on your first day on a unit. Many hospitals teach the word <strong>REACT</strong> for a fire (Holland Bloorview Kids Rehabilitation Hospital, n.d.; London Health Sciences Centre, n.d.):</p>
<ol>
<li><strong>R, remove</strong> anyone in danger from the room. Smoke kills more people than flames do.</li>
<li><strong>E, ensure</strong> that doors and windows are closed. A closed door holds back smoke.</li>
<li><strong>A, activate</strong> the nearest alarm.</li>
<li><strong>C, call</strong> the emergency number. Give the exact place, and say what is burning.</li>
<li><strong>T, try</strong> to put it out only if you are trained, someone is with you, and it is smaller than a small garbage can. If not, get out and keep the door closed.</li>
</ol>
<p>For an extinguisher, remember <strong>PASS</strong>: <strong>p</strong>ull the pin, <strong>a</strong>im at the base of the fire, <strong>s</strong>queeze the handle, and <strong>s</strong>weep from side to side (London Health Sciences Centre, n.d.). Some agencies teach <strong>RACE</strong> in place of REACT: remove, activate the alarm, close the door, extinguish (Regional Municipality of Durham, 2026).</p>
<p>If you can do it safely, turn off the oxygen in the room that is burning. Your agency says who may shut off oxygen for a whole unit, because other clients need it. Clear the burning room first, then the rooms beside it and across from it. Next come the clients who can walk, then those in wheelchairs, and then those who need to be carried or moved in bed. Go through the next set of fire doors on the same floor (London Health Sciences Centre, n.d.). Do not use an elevator unless the fire department says so. Count your clients when you arrive.</p>
<p><strong>The colours</strong> (Holland Bloorview Kids Rehabilitation Hospital, n.d.):</p>
<ul>
<li><strong>Blue:</strong> medical emergency. <strong>Red:</strong> fire. <strong>White:</strong> violent behaviour. <strong>Yellow:</strong> missing person.</li>
<li><strong>Green:</strong> evacuation. <strong>Orange:</strong> disaster outside the hospital. <strong>Brown:</strong> chemical spill. <strong>Grey:</strong> failure of a building system.</li>
<li><strong>Silver:</strong> a person with a weapon. <strong>Purple:</strong> hostage. <strong>Black:</strong> bomb threat.</li>
</ul>
<p>Some hospitals add others. At one Toronto hospital, <strong>Code Pink</strong> is a cardiac or breathing arrest in anyone aged 17 or younger, and <strong>Code Amber</strong> is a missing or abducted baby or child (North York General Hospital, n.d.). Find out which code your hospital calls for a child in cardiac arrest. In Code Silver, do not go to help. Hide, lock or block the door, and stay silent until the all clear.</p>
'''

CPR = skill_open('''<p><strong>Cardiopulmonary resuscitation</strong> (CPR) does the work of the heart and the lungs for a person whose heart has stopped. About 60,000 cardiac arrests happen outside hospital in Canada each year, and fewer than 1 person in 10 survives. CPR with an automated external defibrillator (AED) can double that chance (Heart and Stroke Foundation of Canada [HSFC], 2025b). What you control is the quality: fast enough, deep enough, all the way up, and almost no pauses. This section covers <strong>basic life support</strong> (BLS) for an adult.</p>''',
"start first, ask later",
'''<ul>
<li>CPR is <strong>not a controlled act</strong>, and it needs no order. <em>Not</em> starting needs a reason: a valid direction that refuses it, serious danger to you, or clear signs of irreversible death (HSFC, 2025a).</li>
<li>Registered nurses (RNs), registered practical nurses (RPNs) and students all start CPR. Keep your BLS certificate current, as your employer and program require.</li>
<li>Advanced steps, such as intubation, cardiac medications and manual defibrillation, belong to the code team.</li>
<li>Section 25 of the <em>Health Care Consent Act, 1996</em> lets you treat without consent in an emergency like this one.</li>
</ul>''',
["Code button or phone", "Gloves, gown, eye protection, and an N95 respirator or mask", "AED or defibrillator", "Bag-valve-mask (<a href=\"#fig-bvm\">{{ref:bvm}}</a>) with a filter, in the right size, and oxygen", "Oral airway (<a href=\"#fig-airways\">{{ref:airways}}</a>) and suction", "Firm surface: the bed's CPR setting, and a board if your agency uses one", "Step stool", "Clock or timer, and the resuscitation record"]) + '''
{{fig:hands}}
<h2 id="{ID}-steps">Steps</h2>
{{tab:bls}}
''' + steps("Table 19.9 Basic life support for an adult (★ critical step)", [
 (False, "Make sure that it is safe. Put on gloves if they are within reach.", "You cannot help if you are hurt.", "Standard nursing practice"),
 (True, "Tap the shoulders and shout: \"Are you okay?\" No response: shout for help, press the code button or call 911 on speaker, and send someone for the AED.", "Help and a shock both take time to arrive. Start that clock first.", "HSFC (2025a); Canadian Red Cross (2018, 2025)"),
 (False, "Put on gloves, a gown, eye protection, and an N95 respirator or a mask. None within reach? Have them brought with the cart, and wear them before you use the bag-valve-mask. Follow your agency's policy on whether compressions wait for them.", "Ontario asks for them before you respond, in case the client is intubated. Heart &amp; Stroke counts compressions as making aerosols, and Ontario does not.", "Provincial Infectious Diseases Advisory Committee [PIDAC] (2025); HSFC (2025a)"),
 (False, "Lay the client flat. <strong>Leave a hospital client in the bed.</strong> Press the CPR release to firm up the mattress.", "Moving to the floor costs time. A soft mattress hides poor depth.", "HSFC (2025a); Bray et al. (2025), for staying in the bed"),
 (True, "Check for <strong>normal breathing</strong> and a <strong>carotid pulse</strong> together, for <strong>no more than 10 seconds</strong>. Gasping is not normal breathing.", "Fingers are unreliable here. In a study with children, only 39% of staff decided within 10 seconds.", "Canadian Red Cross (2018); Scholefield et al. (2025)"),
 (True, "<strong>No pulse, or you are not sure: start compressions now.</strong> A definite pulse but no normal breathing: give 1 breath every 6 seconds, and check the pulse about every 2 minutes.", "CPR on a beating heart rarely does serious harm. Waiting does.", "HSFC (2025a); Canadian Red Cross (2012, 2018); Resuscitation Council UK [RCUK] (2025b), for the low risk of harm"),
 (False, "Set the bed height, or use a stool, so that the chest is at about the level of your knees. Do not delay compressions for this.", "A high bed wastes your body weight.", "HSFC (2025a)"),
 (False, "Bare the chest.", "You need to see where to put your hands.", "Canadian Red Cross (2017)"),
 (True, "Put the heel of one hand on the <strong>lower half of the breastbone</strong>, and the other hand on top (<a href=\"#fig-hands\">{{ref:hands}}</a>).", "The pressure goes on the bone and not on the ribs.", "Canadian Red Cross (2017); Bray et al. (2025)"),
 (True, "Lace and lift the fingers. Shoulders over hands, elbows straight (<a href=\"#fig-hands\">{{ref:hands}}</a>).", "Your weight goes straight down, and your fingers stay off the ribs.", "RCUK (2025b)"),
 (True, "Push hard and fast: <strong>at least 5 cm and not more than 6 cm deep, 100 to 120 a minute</strong>. Let the chest come <strong>all the way up</strong> each time. Count aloud.", "The push moves blood out. The release lets the heart fill.", "Canadian Red Cross (2017); British Columbia Emergency Health Services [BCEHS] (n.d.), for why the chest must come up"),
 (False, "After <strong>30 compressions, give 2 breaths</strong>. Tilt the head and lift the chin (<a href=\"#fig-tilt\">{{ref:tilt}}</a>). Give each breath over 1 second, just until the chest rises.", "Too much air fills the stomach and slows the blood coming back. Too little does nothing.", "HSFC (2025a); Canadian Red Cross (2017)"),
 (False, "Keep <strong>every pause under 10 seconds</strong>. If the chest does not rise, tilt the head again for the second breath, then go back to compressions.", "Blood flow to the heart and brain stops when you stop.", "BCEHS (n.d.), for the 10 seconds; Canadian Red Cross (2025), for the second breath"),
 (True, "Use the AED as soon as it arrives (Section 19.3). Compress while someone else puts on the pads (<a href=\"#fig-codeteam\">{{ref:codeteam}}</a>).", "With a shockable rhythm, each minute without a shock lowers the chance of success.", "HSFC (2025a); Canadian Red Cross (2017, 2018)"),
 (False, "<strong>Change compressors every 2 minutes</strong>, while the AED checks the rhythm. Change sooner if the depth fades.", "Tired people push less deeply, often before they notice it.", "Canadian Red Cross (2018)"),
 (False, "Once an advanced airway is in place, stop counting 30 to 2. Compress without stopping, and give 1 breath every 6 seconds.", "The tube keeps the air in the lungs, so the two no longer compete.", "HSFC (2025c)"),
 (False, "Go on until the client moves or breathes normally, a team takes over, a physician stops the code, or you cannot continue.", "Good CPR buys time to find the cause.", "Canadian Red Cross (2017)"),
 (False, "Hand over the times: found, CPR started, shocks, medications. Care for the family. Restock, debrief and document.", "The times are the backbone of the record.", "HSFC (2025a); agency policy"),
]) + '''
<p class="small">Source note: For the low risk of harm from CPR (step 6) and the position of the fingers and arms (step 10), we found no Canadian or ILCOR source that we could open in December 2026. Guidance from the United Kingdom is cited for those two details only.</p>
{{fig:tilt}}
{{fig:jaw}}
{{fig:bvm}}
{{fig:airways}}
{{fig:codeteam}}
<p><strong>Using the bag-valve-mask.</strong> Two people do it better than one. The first seals the mask with two hands and lifts the jaw up into it. The second squeezes the bag slowly. Watch the chest, not the bag. About 500 to 600 mL is enough for an adult, which is much less than a full squeeze (BCEHS, n.d.; HSFC, 2025c). Connect high-flow oxygen, and keep the filter on.</p>
<p><strong>An oral airway</strong> is only for a client who is unresponsive, and only if you are trained. Hold it against the cheek to choose the size. Turn it over as the tip reaches the back of the throat, so that the flange rests on the lips. If the client gags, stop and take it out (Canadian Red Cross, 2018).</p>
''' + table("Table 19.10 CPR numbers by age", ["Age", "Compressions", "Breaths"], [
 ("Adult", "100 to 120 a minute, 5 to 6 cm deep. Two hands.", "30:2 with one or two rescuers. Pulse but no normal breathing: 1 every 6 seconds."),
 ("Child, 1 year to puberty", "Same rate. One third of the depth of the chest, about 5 cm. One or two hands.", "30:2 alone, <strong>15:2 with two rescuers</strong>. Pulse but no normal breathing: 1 every 2 to 3 seconds."),
 ("Baby under 1 year, after the newborn period", "Same rate. One third of the depth of the chest, about 4 cm. <strong>Heel of one hand, or two thumbs with the hands around the chest.</strong>", "As for a child. Keep the head level, not tipped far back."),
 ("Adult with an advanced airway", "Without stopping.", "1 every 6 seconds (10 a minute)."),
], "Sources: HSFC (2025a, 2025c, 2025d); Canadian Red Cross (2017); RCUK (2025d); Schlesinger (2024a). Breathing rates for children and babies are from HSFC (2025f), and their depths and the 15:2 ratio are from Schlesinger (2024b). Two fingers for a baby is no longer recommended in the 2025 guidelines. In a child or baby, also start compressions when the pulse is below 60 a minute and the skin is pale, grey or mottled.") + box("deeper", "boards, beds and machines", '''<p>You will meet firm opinions about boards. The 2025 international review says that a team may use a board or not, because the evidence is weak. It suggests the bed's CPR setting when there is one, and it suggests <strong>against</strong> moving a client from the bed to the floor (Bray et al., 2025). If you use a board, slide it in during a pause that has to happen anyway. Push a little deeper on a mattress, because part of each push goes into the bed (RCUK, 2025b). Machines that compress the chest are not for routine use (HSFC, 2025a).</p>''') + box("rn", "when the pulse comes back", '''<p>The first minutes after the heart starts again are still an emergency, and the heart can stop again. The critical care team leads. The RN at the bedside watches five things against the 2025 targets for adults (HSFC, 2025a):</p>
<ul>
<li><strong>Oxygen:</strong> keep it at 100% until the SpO₂ can be read reliably. Then turn it down to hold 90 to 98%. A steady reading of 100% means: ask to turn it down.</li>
<li><strong>Breathing:</strong> 10 breaths a minute to start. It is easy to squeeze too fast (HSFC, 2025c). The target for carbon dioxide is 35 to 45 mmHg.</li>
<li><strong>Blood pressure:</strong> a mean arterial pressure of 65 mmHg or more. Below that, expect fluid or a vasopressor now, not at the next set of vital signs.</li>
<li><strong>Brain:</strong> if the client does not follow commands, temperature control starts early, with a target between 32 and 37.5 °C for at least 36 hours. Treat a fever, and report any twitching, because it may be a seizure.</li>
<li><strong>Sugar:</strong> test it, and treat a glucose below 3.9 mmol/L.</li>
</ul>
<p>Ask for a 12-lead electrocardiogram (ECG) as soon as the pulse is back. Keep the pads on. Name one nurse for the family, and one for the record.</p>''') + box("life", "when the steps change", '''<ul>
<li><strong>Pregnancy over 20 weeks:</strong> one person pushes the womb by hand to the client's <strong>left</strong> for the whole code. This works better than tilting the client. Call the obstetric and newborn teams with the code. An emergency birth within 5 minutes may be needed (HSFC, 2025a; RCUK, 2025e).</li>
<li><strong>Drowning:</strong> lack of oxygen is the cause, so trained rescuers may start with breaths. Do not delay CPR to fetch or apply an AED. Dry the chest before you use it (HSFC, 2025e; Bray et al., 2025).</li>
<li><strong>Children:</strong> many arrests start with a breathing problem, so the breaths matter even more. Alone with no phone, give 5 cycles (about 2 minutes) of CPR first. Then call and get the AED, and take the child with you if you can (Canadian Red Cross, 2025). If you saw the child collapse suddenly, call and get the AED first.</li>
<li><strong>Older adults:</strong> ribs may crack. It is unpleasant, and you go on. Check the hand position and the depth.</li>
<li><strong>A large body:</strong> same place, same depth, same rate (HSFC, 2025a).</li>
<li><strong>Possible neck injury:</strong> use a jaw thrust first (<a href="#fig-jaw">{{ref:jaw}}</a>). If the airway does not open, tilt the head. The airway comes before the neck (HSFC, 2025a).</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Tell the team leader, in this order: what you saw, when the client was last well, when CPR began, how many shocks, what was given, allergies, and code status. Name a possible cause if you can think of one: an opioid, low sugar, bleeding, a new medication, or a clot.</p>
''' + sbar("\"Cardiac arrest, 3 South, room 8. I'm Teodor Lindqvist, RN. CPR started at 0612, four minutes ago.\"",
"\"Mr. Anselm Friesen, 66, two days after a knee replacement. He was talking to us at 0550. Full code. Allergic to penicillin.\"",
"\"He collapsed when he stood up. No pulse, gasping. No shock advised so far. I'm worried about a clot in the lung.\"",
"\"Please take over as leader. The next compressor is ready. Who is on the airway? Can someone stay with his wife in the hall?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("0612 Collapsed beside bed on standing. Unresponsive, gasping, no carotid pulse. Code blue called 0612. CPR started 0612 on floor where he fell. 0613 bag-valve-mask with oxygen, visible chest rise, 30:2. 0614 AED pads on: no shock advised. Compressors changed every 2 min. 0616 code team arrived, Dr. S. Amin leading. Full code confirmed. IV patent L forearm. 0624 pulse 104, BP 88/50. Transferred to ICU with team 0640. Wife present, supported by chaplain. See resuscitation record for rhythm and medication times. ——— T. Lindqvist, RN")
