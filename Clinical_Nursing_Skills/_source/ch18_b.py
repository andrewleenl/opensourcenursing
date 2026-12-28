from lib import steps, box, table, doc, sbar, skill_open

STD, AP = "Standard nursing practice", "Agency policy"
WFG, NF = "Montero-Odasso et al. (2022)", "NICE (2025)"
FH, RCP, CEC = "Fraser Health (2021)", "RCP (2025b)", "CEC (2026)"

FALLS = skill_open(
 '<p>A <strong>fall</strong> is when a person comes to rest on the ground, the floor or a lower level without meaning to. Fall prevention has two layers. <strong>Universal precautions</strong> are for every client, every time (<a href="#fig-room">{{ref:room}}</a>). A <strong>personal plan</strong> comes from finding this client\'s own reasons to fall, and acting on each one.</p>',
 "Who does this", '<p>This is not a controlled act, and it does not need an order. RNs and RPNs assess, plan and act. The whole team shares the work: physiotherapy for walking and strength, occupational therapy for equipment, pharmacy and the prescriber for medications, and support staff for safe toileting. An order is needed to change a medication. A restraint is never a fall prevention tool (Section 18.4).</p>',
 ["The client's own shoes, glasses, hearing aids and walking aid", "A call bell that works", "Your agency's fall assessment form", "Blood pressure equipment, for lying and standing readings", "A light for the night, and a clear path to the toilet"]) + '''
{{fig:room}}
<h2 id="{ID}-score">What about the fall risk score?</h2>
<p>Many hospitals still use a scored tool on admission, after a fall and when the client changes. The <strong>Morse Fall Scale</strong> is a common one, including in Ontario (Sultana et al., 2025). Accreditation Canada also expects a fall program. Its <strong>Required Organizational Practice</strong> (ROP), called "Preventing Falls and Reducing Injuries from Falls", asks for universal precautions, screening, teaching, and a regular look at whether the program works. The current standard is behind a paywall, but one health authority's summary of it is free to read (Health PEI, 2026). So is an older handbook, with the list of bedside precautions (Accreditation Canada, 2020). So you will fill in the form, and you should do it accurately.</p>
{{fig:wristbands}}
<p>But know its limits. Nobody can predict a fall with any accuracy, and a score can distract you from the reasons (NICE, 2025). World guidelines advise against scored screening tools in hospitals, and recommend a <strong>multifactorial assessment</strong>, which means a check for many causes, for every hospital client older than 65 (Montero-Odasso et al., 2022). NICE (2025) offers one to everyone 65 and older in hospital, and to people aged 50 to 64 who have a higher risk. In long-term care, treat every resident as being at high risk (Montero-Odasso et al., 2022). The Ontario nursing guideline advises screening every adult on admission, after a major change in health, and at least once a year. Use the history of falls, gait, balance and mobility, and your own judgment. An adult who is at risk then needs a full assessment (Registered Nurses' Association of Ontario [RNAO], 2017).</p>
<p>Two traps follow from the score. A <strong>low</strong> score can make you skip the assessment. A <strong>high</strong> score can end in a coloured wristband (<a href="#fig-wristbands">{{ref:wristbands}}</a>) and nothing else.</p>
<h2 id="{ID}-reasons">Look for reasons, and act on each one</h2>
''' + table("Table 18.3 Reasons to fall, and what to do", ["Look for", "Ask or check", "Act"], [
  ("Past falls, and fear of falling", "\"Have you fallen in the last year? What happened?\"", "Plan for the same time, place and activity. Fear makes people move less and grow weaker"),
  ("Weakness, poor balance or a new walking aid", "Watch the client stand, walk and turn", "Physiotherapy. The right help and aid (Sections 3.9 and 3.10). Keep the client moving"),
  ("A drop in blood pressure on standing", "Lying and standing blood pressure (Section 5.8)", "Sit first, then stand. Report it. Ask for a medication review"),
  ("Medications", "Sleeping pills, sedatives, opioids, antidepressants, antipsychotics, blood pressure pills, diuretics, and drugs that lower glucose", "Ask the prescriber or pharmacist for a review. Do not stop a drug on your own"),
  ("Delirium or dementia", "A sudden change in thinking (Section 6.9)", "Find the cause. Stay close at the risky times"),
  ("The toilet: urgency, leaking, diuretics, constipation, waking at night", "When do they usually go?", "Offer help before the need is urgent: on waking, after meals, before bed, and on rounds (Section 9.2)"),
  ("Eyes, ears and feet", "Where are the glasses? Are the shoes loose?", "Put them within reach. Treat foot pain and long nails"),
  ("Tubes, pumps and oxygen tubing", "Is each one still needed?", "Ask for it to be removed. Secure the rest"),
  ("Bones and blood", "Osteoporosis, or a blood thinner?", "These do not cause a fall. They make the injury worse, so say so at handover"),
 ], "Sources: Montero-Odasso et al. (2022); NICE (2025); standard nursing practice.") + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 18.4 Preventing falls (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Assess on admission, after a fall, after a transfer, and when the client changes. Fill in your agency's tool.", "Risk changes with a new drug, a new room or a new infection.", AP + "; " + WFG),
 (True, "Whatever the score, go through Table 18.3 with the client and family. Write down each reason that you find.", "A list of reasons leads to actions. A number does not.", NF + "; " + WFG),
 (False, "For each reason, write one action, who does it, and when.", "Plans that fit the person work better than one list for everyone.", "McLennan et al. (2026); " + WFG),
 (True, "Lock the brakes on the bed, chair and commode. Lower the bed: feet flat on the floor and knees level with the hips for a client who gets up, or the lowest height for one who may roll out.", "If the bed or chair rolls, the client lands on the floor. A bed that is too high or too low is hard to stand up from.", "Accreditation Canada (2020); " + STD.lower() + ", for the height"),
 (False, "Put the call bell in the client's hand (<a href=\"#fig-callbell\">{{ref:callbell}}</a>). Ask them to show you how it works. Say what you will do: \"Press this before you get up. I want you to call.\"", "Many clients do not call because they do not want to bother you.", "Accreditation Canada (2020); " + NF),
 (False, "Put glasses, water, phone, tissues and the walking aid on the side that the client can reach.", "Reaching and twisting tip people out of bed.", "Accreditation Canada (2020)"),
 (False, "Help the client into their own shoes that fit well, with a back and a non-slip sole.", "The safest footwear in hospital is usually the client's own.", "Hartung &amp; Lalonde (2017)"),
 (False, "Offer the toilet at planned times.", "A confused client may not wait, and may not use the bell.", STD),
 (True, "<strong>Stay within reach</strong> of a client who is unsteady or confused while they use the toilet.", "They may stand up alone and fall. Give privacy with a blanket or a half-closed door, not by leaving.", "Victoria Department of Health (2026)"),
 (False, "Clear the floor. Clean up spills at once. Turn on a light at night.", "These protect visitors and staff too.", "Accreditation Canada (2020)"),
 (False, "Teach the client and family what <em>their</em> risks are, and ask them to say the plan back.", "Teaching tailored to the client probably reduces falls in hospital.", "McLennan et al. (2026); Morris et al. (2022)"),
 (False, "Get the client up and walking as the activity order allows, with the help that they need.", "Bed rest is not protection. It causes weakness.", NF),
 (False, "Tell the next nurse the reasons, not just the score. Complete the after-care routine. Chart the plan.", "\"High risk\" tells the next nurse nothing. \"Dizzy on standing, up to void at 0200\" does.", STD),
]) + '''<p class="small">Source note: no Ontario or Canadian source was found in December 2026 for staying within reach of a client on the toilet who may fall (step 10). Guidance from the state of Victoria, Australia, is cited instead.</p>
{{fig:callbell}}
{{fig:grabbar}}
<h2 id="{ID}-works">What works, and what does not?</h2>
<p>Preventing falls in hospital is very difficult, and honest reviews say so (McLennan et al., 2026). This is what we know.</p>
''' + table("Table 18.5 The evidence for common fall prevention measures", ["Measure", "What the evidence shows", "So"], [
  ("Teaching tailored to the client", "Probably reduces falls in hospital (McLennan et al., 2026). In one review it was the only single measure that did (Morris et al., 2022)", "Do it, and repeat it"),
  ("A plan for several risks at once", "Probably helps, above all when it is tailored, and when staff, clients and families shape it (Dyer et al., 2025; McLennan et al., 2026)", "Do it"),
  ("A bedside poster or plan that the client and family help to make", "In 14 hospital units, falls fell by 15% and falls with injury by 34%. The units were not chosen by chance (Dykes et al., 2020)", "Promising"),
  ("Bed and chair alarms", "More alarms did not mean fewer falls among 27,672 hospital clients (Shorr et al., 2012). Using fewer alarms was no worse in a large trial (Pu et al., 2026)", "An alarm tells you that the client is already up. Never rely on it alone"),
  ("Low-low beds", "No clear effect on falls or injuries in the trials (Anderson et al., 2012)", "Use one for a client who may roll out. Too low is hard to stand up from"),
  ("Grip (non-slip) socks (<a href=\"#fig-socks\">{{ref:socks}}</a>)", "No strong evidence, and some concern about spreading germs (Jazayeri et al., 2021)", "Shoes first. If socks, change them often, and never wear them in bed and on the floor"),
  ("Sitters", "Two weak studies suggest that they help. Video monitoring can replace some sitters (Greeley et al., 2020)", "Useful for some clients. Give the sitter a task: walk, talk, toilet"),
  ("Hip protectors (<a href=\"#fig-hipprotector\">{{ref:hipprotector}}</a>)", "In long-term care, they probably prevent about 11 hip fractures for every 1,000 people. Many people stop wearing them (Santesso et al., 2014)", "Offer them in long-term care. Check the skin"),
  ("Restraints and side rails", "No good evidence that they prevent falls. They can cause harm (Evans et al., 2003; Montero-Odasso et al., 2022)", "Do not use them for this"),
 ], "\"No clear effect\" does not mean \"proven useless\". It means: do not count on it, and do not let it replace the plan.") + '''
{{fig:socks}}
{{fig:hipprotector}}
''' + box("life", "Falls at different ages", '''<ul>
<li><strong>Babies and toddlers:</strong> keep one hand on the child whenever the side of the crib or the table is open. Put the crib sides fully up when you step away. A crib side is a safety barrier for a small child, not a restraint. Newborns can also fall from the arms of a sleepy parent. Offer to put the baby in the bassinet.</li>
<li><strong>Pregnancy and after birth:</strong> balance changes late in pregnancy. After an epidural or blood loss, check leg strength and go with the client the first time they stand.</li>
<li><strong>Adults of any age:</strong> new opioids, surgery, alcohol withdrawal and an intravenous pole can make a 30-year-old fall.</li>
<li><strong>Older adults:</strong> a fall is often the first sign of an infection, dehydration or delirium. Ask "why now?"</li></ul>''') + box("teach", "Teaching before going home", '''<p>Strength and balance exercise is the best-supported way to prevent falls at home (Montero-Odasso et al., 2022). Ask about stairs, loose rugs, lighting and bathroom grab bars (<a href="#fig-grabbar">{{ref:grabbar}}</a>). Review every medication. Teach the client how to get up, and how to call for help if they cannot.</p>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report a new reason to fall on the same shift: dizziness on standing, new confusion, new weakness, or a client who keeps getting up alone.</p>
''' + sbar("\"This is Adaeze Okoye, RPN on 5 East. Phyllis Tamang, date of birth April 9, 1944, nearly fell in the bathroom at 0215.\"",
 "\"She came in yesterday with a bladder infection. Zopiclone was started last night for sleep. She also takes a water pill at 2100.\"",
 "\"She is alert, with no injury. Lying, her blood pressure was 138/76. After 1 minute standing it was 108/64, and she was dizzy. She gets up to void about every 2 hours at night.\"",
 "\"I would like the zopiclone and the time of the water pill reviewed today. I have put her on a 2-hourly toilet plan, with one person to help. Do you want an order for a physiotherapy visit?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2027-01-16 0250. Found holding bathroom sink at 0215, \"dizzy\". Did not fall. No injury. BP lying 138/76, HR 78; standing 1 min 108/64, HR 94, dizzy. Reasons found: drop in BP on standing, new zopiclone, evening diuretic, up to void q2h. Plan: assist x 1 to toilet q2h overnight, sits 2 min before standing, own shoes, call bell in hand. Client taught and repeated plan back. Dr. Varga notified 0235; will review both medications. ——— A. Okoye, RPN")

POSTFALL = skill_open(
 '<p>After a fall, the first job is to find injuries <strong>before anyone moves the client</strong>. The next jobs are to move them safely, watch for an injury that shows up later, tell the people who need to know, and find out why it happened.</p>',
 "Who does this", '<p>Assessing a client after a fall is not a controlled act and does not need an order. RNs and RPNs do it. After a serious injury, or when the client is unstable, the RN leads and the rapid response team or physician comes. An RPN who finds the client starts the assessment, calls for help and stays. Orders are needed for imaging, for new medications, and for stopping or restarting an anticoagulant. Hold the next dose until you reach the prescriber (Table 18.7).</p>',
 ["Vital signs equipment, oxygen saturation probe and glucose meter", "Penlight, and a neurological flow sheet (Section 6.6)", "Gloves and dressings", "A blanket and a pillow", "Mechanical lift. Flat-lifting equipment, or a trained team that brings it", "Enough staff"]) + '''
{{tab:afterfall}}
<p>The steps draw on three hospital guides: one from Fraser Health (2021) in British Columbia, one from the Royal College of Physicians (RCP) in the United Kingdom (RCP, 2025b), and one from the Clinical Excellence Commission (CEC) in Australia (CEC, 2026). Where they differ, the text says so.</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 18.7 Care after a fall (★ critical step)", [
 (False, "Stay with the client, and call for help. Say: \"Keep still. Let me check you first.\" Make the area safe. Put on gloves if there is blood.", "The first wish of everyone, client included, is to get up. Moving can turn a small injury into a large one.", FH + "; " + CEC),
 (True, "Check airway, breathing, circulation, alertness and heavy bleeding. Look also for a seizure, or a new drop in alertness.", "Life comes before limbs. The fall may be the result of a cardiac arrest, a stroke or a seizure.", "Ontario Ministry of Health (2023), for the first checks; Fraser Health (2021)"),
 (True, "If the client is not responding, has trouble breathing or is not stable, call the code team or rapid response team, or 911 outside a hospital. Press on any heavy bleeding.", "These clients need help right away.", "Ontario Ministry of Health (2023), for the first checks; Fraser Health (2021)"),
 (True, "If the client does not respond <strong>and</strong> is not breathing normally, start CPR now, unless you know that their goals of care say no CPR. Tell the team the goals of care when they arrive.", "CPR is only for a client who does not respond. If the client responds but has trouble breathing, stay, give oxygen as your order or directive says, and wait for the team. The client may already have said what care they want.", "International Federation of Red Cross and Red Crescent Societies (2020), for CPR; Fraser Health (2021), for goals of care"),
 (True, "<strong>Neck and spine.</strong> Ask about new neck or back pain, tingling, numbness or weakness.", "The client may feel an injury that you cannot see.", FH + "; " + RCP),
 (True, "If the client has any new neck or back pain, tingling, numbness or weakness, or is unconscious, or cannot tell you after a blow to the head, hold the head and neck still <em>in the position that you found them</em>, unless the airway is blocked. Wait for a trained team, and do not use a lift, a sling or flat-lifting equipment.", "If the neck is injured, moving it can do more harm.", FH + "; " + RCP),
 (False, "<strong>Head.</strong> Ask: \"Did you hit your head?\" Look and feel for a cut, a bump or a bruise. If nobody saw the fall, or the client is unsure, treat it as a possible head injury.", "Clients who are confused, or who blacked out, cannot tell you. Count every part above the neck as the head.", RCP + "; " + FH),
 (True, "<strong>Hips, pelvis and legs.</strong> Ask about pain in the groin, hip or thigh. Look for a leg that is short or turned out (<a href=\"#fig-hipleg\">{{ref:hipleg}}</a>), or that the client cannot move.", "Some broken hips look normal. Pain is enough. Hip pain is sometimes felt in the knee.", RCP),
 (True, "Do not stand or sit the client up if you suspect a fracture (<a href=\"#fig-hipfx\">{{ref:hipfx}}</a>).", "Weight on a broken bone can do more harm.", RCP),
 (False, "Check arms, wrists, ribs and skin. Compare the two sides. Check colour, warmth, movement and sensation below any injury.", "Wrists break when people put out a hand.", FH),
 (False, "Take vital signs, oxygen saturation, glucose, pain, the Glasgow Coma Scale (GCS) and pupils (Section 6.6).", "They find injuries, and they find causes: low blood pressure, low glucose, low oxygen, an infection.", FH),
 (False, "<strong>Move the client the right way.</strong> No sign of injury (alert, no new pain, moves everything as usual) and able to rise: give a chair to lean on, with you beside them. Not able: a mechanical lift. Possible hip or pelvis fracture: flat-lifting equipment and trained staff. Not sure: use the higher level of help.", "Do not pull a client up by the arms. It hurts the client's shoulders and your back.", RCP + "; " + FH),
 (True, "Call the physician or nurse practitioner after <em>every</em> fall. Say clearly if the client takes an anticoagulant or antiplatelet drug.", "A small bleed in the head can grow slowly, and faster with a blood thinner.", "Grewal et al. (2021), for bleeding in the head with warfarin; Fraser Health (2021); CEC (2026)"),
 (True, "<strong>Hold the next dose</strong> of any anticoagulant, antiplatelet drug, sedative or opioid until you have talked to the prescriber.", "A blood thinner can make a bleed grow. Sedatives and opioids hide the early signs.", "Fraser Health (2021)"),
 (False, "Ask about nothing by mouth if surgery or a scan is likely.", "The client may need an empty stomach.", "CEC (2026)"),
 (False, "Ask for pain relief in the same call, and make sure that it is given.", "Pain relief within 30 minutes of an injury is the standard in the United Kingdom.", RCP),
 (True, "Start the repeated checks in Table 18.8, or those in your order or policy. Call at once if anything gets worse.", "Some injuries only show hours later.", FH + "; " + RCP),
 (False, "Tell the client what you found. Tell the family or substitute decision-maker, as the client wishes and as policy says.", "People forgive a fall more easily than silence.", FH + "; Reg. 965"),
 (False, "Hold a short huddle with the team and the client. Change the plan. Chart, and complete the incident report. Complete the after-care routine.", "The client can fall again tonight for the same reason.", FH + "; Jones et al. (2019)"),
]) + '''
{{fig:hipleg}}
{{fig:hipfx}}
<h2 id="{ID}-watch">How long do you keep watching?</h2>
<p>Agencies differ. This is the schedule of one Canadian health authority, for acute care.</p>
''' + table("Table 18.8 Checks after a fall: one Canadian schedule", ["The fall", "What", "How often"], [
  ("Not seen, or a possible blow to the head", "Vital signs and neurological checks", "Every 15 minutes for 4 checks, then every hour for 4 checks, then every 4 hours for 24 hours"),
  ("Seen, and the head was not hit", "Vital signs and neurological checks", "Every hour for 2 checks, then vital signs every 4 hours for 24 hours"),
  ("Possible injury to nerves or blood vessels of a limb", "Colour, warmth, movement and sensation", "Every 15 minutes for 1 hour, then every hour for 4 checks, then every 4 hours for 24 hours"),
 ], "Source: Fraser Health (2021), British Columbia. Move to the next stage only if the client is stable. Table 6.18 gives the NICE schedule, which has more checks between 6 and 24 hours. Your order or policy comes first. The Australian guide asks for checks at least every hour for 4 hours, and then every 4 hours for 24 hours (CEC, 2026). It also keeps every client nil by mouth until a medical review.") + '''<h3>Did an illness cause the fall?</h3>
<p>A fall can be the first sign that a client is ill. Once the client is safe, look for these causes (CEC, 2026; Fraser Health, 2021), and report what you find in the same call:</p>
<ul>
<li><strong>Fainting:</strong> "Did you black out?" Take a lying and standing blood pressure when it is safe for the client to stand (Section 5.8).</li>
<li><strong>Heart attack:</strong> chest pain or pressure, pain in the arm, back or jaw, sweating, nausea or shortness of breath.</li>
<li><strong>Stroke:</strong> a droop on one side of the face, weakness, or a change in speech or vision.</li>
<li><strong>Sepsis:</strong> signs of infection, with fast breathing, low blood pressure or new confusion (Section 5.11).</li>
<li><strong>Delirium:</strong> a sudden change in thinking that comes and goes (Section 6.9).</li>
</ul>
<p>Chest pain or a sign of stroke is an emergency. Call the rapid response team, or 911, at once.</p>
''' + box("rn", "when the checks begin to drift", '''<p>An RPN can do these checks on a stable client. When a result changes, or the client takes a blood thinner, the RN takes over the thinking.</p>
<ul>
<li><strong>Read the row, not the cell.</strong> Put the last four sets side by side. A GCS of 15, 15, 14, 14 with a growing headache is a trend, even if each change looks small. Section 6.6 gives the limits for a call.</li>
<li><strong>Make the case for a scan.</strong> The strong reasons are a blood thinner or antiplatelet drug, a GCS that drops or goes up and down, new confusion, vomiting, a large bruise on the face or scalp, and a severe headache that lasts. An older person on a blood thinner can bleed without hitting the head at all (CEC, 2026). Say which of these the client has, and ask: "Do you want a CT scan now?"</li>
<li><strong>Bring the facts that change treatment:</strong> name and dose of the blood thinner, time of the last dose, kidney function, the latest clotting tests, and the goals of care. Reversing a blood thinner is the prescriber's decision, and these facts drive it.</li>
<li><strong>Do not explain a change away.</strong> "She is just tired" and "the opioid made him sleepy" are guesses until the head has been ruled out. Wake the client for every check, also at night.</li>
<li><strong>Change the assignment.</strong> Checks every 15 minutes do not fit beside a full client load. Move other clients, or ask for help, and say so to the charge nurse. Stop the checks early only with an order.</li>
</ul>''') + '''
{{fig:subdural}}
''' + box("safety", "Call the physician, or the rapid response team, now if", '''<ul>
<li>the GCS drops, or the client is sleepier, more confused or "just not right"</li>
<li>a headache is severe or growing, or the client vomits again</li>
<li>there is a seizure (Section 18.5), or new weakness, new numbness or unequal pupils</li>
<li>vital signs reach your agency's early warning triggers (Sections 5.11 and 19.1)</li>
<li>clear fluid or blood comes from the nose or an ear</li>
<li>pain in the hip, neck, back or belly is new or growing.</li></ul>
<p>Report a blood thinner even if the client looks well. In one hospital study, about 1 in 100 clients who fell had a bleed (<a href="#fig-subdural">{{ref:subdural}}</a>) inside the skull (Stephen et al., 2019). The Australian guide lists a blood thinner, a change in the GCS, vomiting and a lasting severe headache as strong reasons for a CT scan (CEC, 2026).</p>''') + '''
<h2 id="{ID}-tell">Tell, report and learn</h2>
<ul>
<li><strong>Disclose.</strong> The client has a right to know what happened. In Ontario, hospitals must have a system to disclose a <strong>critical incident</strong>, which is an unintended event during treatment that leads to death or serious harm (Hospital Management, R.R.O. 1990, Reg. 965, s. 2). Give the facts: what happened, what you found, and what you are doing. Do not guess at causes, and do not blame. Say that you are sorry that it happened.</li>
<li><strong>Chart the facts.</strong> Write what you saw and did, and quote the client. Write "found on floor" if you did not see the fall.</li>
<li><strong>Complete the incident report.</strong> It goes into the safety system, and not into the chart. Do not write "incident report completed" in the chart, unless your agency asks you to.</li>
<li><strong>In long-term care,</strong> the home must report to the Ministry's Director if an injury sends a resident to hospital and leads to a significant change in health. The limit is 1 business day (O. Reg. 246/22, s. 115). Tell the charge nurse at once.</li>
<li><strong>Huddle.</strong> In 16 small hospitals, those that held a huddle after more of their falls had fewer repeat falls (Jones et al., 2019). Ask: What was the client trying to do? What was different? What will we change now?</li></ul>
''' + box("life", "After a fall at different ages", '''<ul>
<li><strong>Infants and young children:</strong> call the physician after any blow to the head in a baby. Watch for vomiting, a bulging soft spot, sleepiness, or a cry that nobody can settle. If the story does not fit the injury, you have a duty to report suspected child abuse (Section 18.6).</li>
<li><strong>Pregnancy:</strong> after 20 weeks, even a small fall onto the belly can separate the placenta. Ask about pain, bleeding, fluid and the baby's movements, and call the obstetric team. Tilt the client onto the left side only if the neck and spine are clear. If not, keep the client still: the team can push the uterus to the left by hand, or tilt the client with the spine secured (Jain et al., 2015).</li>
<li><strong>Older adults:</strong> do not settle for "seems fine". Of people who break a hip during a hospital stay in the United Kingdom, 13% die within 30 days (RCP, 2025a).</li>
<li><strong>Dementia:</strong> watch the face when you touch or move each part. A client who will not walk today, and walked yesterday, has an injury until proven otherwise.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
''' + sbar("\"This is Luc Deschamps, RN on 2 West. Gordon Maclean, date of birth January 22, 1941, was found on the floor beside his bed at 0340. Nobody saw the fall. I need you to see him now.\"",
 "\"He was admitted 3 days ago with heart failure. He takes apixaban, and his last dose was at 2100. He does not know if he hit his head.\"",
 "\"His airway is clear. GCS 15, pupils equal and brisk. No neck pain. Blood pressure 146/82, heart rate 92, SpO₂ 95% on room air, glucose 6.4. He has pain of 8 out of 10 in his left groin. His left leg is shorter and turned out. I have not moved him.\"",
 "\"I suspect a broken hip and a possible head injury. Please come now, and order pain relief, a hip X-ray and a CT scan of the head. Should I hold the apixaban and keep him nil by mouth? Neuro checks are every 15 minutes.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2027-01-18 0410. Found on floor on left side beside bed at 0340. Fall not seen. Said, \"I was going to the bathroom.\" Unsure if hit head. Kept still. GCS E4 V5 M6 = 15, pupils 3 mm, equal, brisk. Denies neck pain, tingling. BP 146/82, HR 92, RR 18, SpO₂ 95% RA, glucose 6.4 mmol/L. Pain 8/10 L groin; L leg short and turned out; L foot warm, pulse present, moves toes. Dr. Varga notified 0345, at bedside 0355. Moved to bed 0402 with flat-lift board x 4 staff. Morphine given per order, see MAR. Apixaban held per order. Hip X-ray and CT head ordered; NPO since 0345. Neuro checks q15 min started 0345. 0400: GCS 15, pupils equal, brisk; BP 144/80, HR 90. Wife called 0405. ——— L. Deschamps, RN")
