from lib import steps, box, table, doc, sbar, skill_open

STD, AP = "Standard nursing practice", "Agency policy"
EO, CPS = "Epilepsy Ontario (n.d.)", "McKenzie et al. (2021)"
AES, NSE = "Glauser et al. (2016)", "NICE (2022)"
BETA = "Richmond et al. (2012)"

SEIZURE = skill_open(
 '<p>A <strong>seizure</strong> is a burst of abnormal electrical activity in the brain (<a href="#fig-eeg">{{ref:eeg}}</a>). It may cause shaking, stiffness, staring, or a change in feeling or behaviour. Most seizures stop on their own within a few minutes. Your job is to prevent injury, keep the airway clear, watch closely, and act when a seizure does not stop. <strong>Seizure precautions</strong> are what you set up beforehand.</p>{{fig:eeg}}',
 "Who does this", '<p>First aid for a seizure needs no order. RNs and RPNs both do it, and either can call the code or rapid response team. Giving a <strong>benzodiazepine</strong>, which is the drug that stops a long seizure, needs an order, a directive or the client\'s own emergency plan. Use the 10 rights (Chapter 12), even in a hurry. Injecting a medication is a controlled act. A long seizure is an unstable situation. The RN leads, or comes at once, and the RPN stays and keeps working as part of the team.</p>',
 ["A clock or watch", "Suction, checked and ready, with a rigid tip (Section 16.4)", "Oxygen, tubing and a mask (Section 16.2)", "Pulse oximeter, glucose meter and vital signs equipment", "Something soft and flat for under the head", "Gloves", "The ordered rescue medication, with its route and dose on the plan"]) + '''
<h2 id="{ID}-types">What you may see</h2>
<p>The names changed in 2025. The International League Against Epilepsy now sorts seizures into four groups, and asks one main question: is <strong>consciousness</strong> preserved or impaired? (Beniczky et al., 2025). To test it, speak to the client during the seizure, ask them to do something simple, and later ask what they remember.</p>
''' + table("Table 18.15 Seizure types in plain words", ["Type", "What it looks like", "Older names you may still hear"], [
  ("Focal, consciousness preserved", "One part of the body jerks or tingles, or there is an odd smell or feeling. The client can answer you", "Simple partial, focal aware, \"aura\""),
  ("Focal, consciousness impaired", "Stares, chews, picks at clothing, wanders. Does not answer, or answers oddly", "Complex partial"),
  ("Generalized tonic-clonic", "Goes stiff, may cry out and fall, then both sides jerk. May turn blue, bite the tongue or pass urine", "Grand mal"),
  ("Generalized absence", "A blank stare for a few seconds, most often in a child", "Petit mal"),
 ], "Source: Beniczky et al. (2025), simplified. The other two groups are \"unknown\" and \"unclassified\". If you are not sure, do not name it. Describe what you saw.") + '''
<h2 id="{ID}-before">Before: set up seizure precautions</h2>
<p>Use them for a client with recent seizures, a new brain injury, stroke or brain surgery, withdrawal from alcohol or a sedative, eclampsia risk, or a change in antiseizure medication. An expert panel on epilepsy units advises a plan for each client (Shafer et al., 2012). Some clients bring a wrist sensor that detects shaking (<a href="#fig-sensor">{{ref:sensor}}</a>). It can miss seizures without shaking, so it does not replace your checks.</p>
<ul>
<li><strong>Know the plan.</strong> Ask: What do your seizures look like? How long do they last? What sets them off? What helps? Find the rescue medication order <em>now</em>. If there is none, ask for one.</li>
<li><strong>Test the suction and the oxygen</strong> at the start of each shift.</li>
<li><strong>Give antiseizure medication on time.</strong> A missed dose is a common trigger. If the client cannot swallow or is nil by mouth, call for another route. Do not skip the dose.</li>
<li><strong>Bed low, floor clear, call bell in reach.</strong> Someone stays close when the client showers or walks. A shower chair is safer than a bath.</li>
<li><strong>Padded rails?</strong> This is an old tradition. We found no good study that shows that padding prevents injury. Raised rails have their own risks (Section 18.3). Follow your policy, and never wrap rails so that you cannot see the client.</li></ul>
{{fig:sensor}}
<h2 id="{ID}-steps">During and after: steps</h2>
''' + steps("Table 18.16 Care during and after a seizure (★ critical step)", [
 (False, "<strong>Note the time.</strong> Stay with the client, and call for help.", "Everything that follows depends on the clock. One minute feels like five.", EO + "; " + NSE),
 (False, "Protect the head with something soft and flat. If the client is standing or sitting, guide them down. Move hard objects. Take off glasses. Loosen tight clothing at the neck.", "Most injuries come from the fall and from hitting things.", EO + "; Canadian Red Cross (2025)"),
 (False, "<strong>Do not hold the client down.</strong> Do not move them, unless they are in danger where they are.", "Holding does not stop a seizure. It can break bones and tear muscles.", EO + "; Canadian Red Cross (2025); London Health Sciences Centre (n.d.)"),
 (True, "<strong>Put nothing in the mouth.</strong> No spoon, fingers, airway, pills or drink.", "You can break teeth, block the airway or be bitten. A person cannot swallow their tongue.", "Canadian Red Cross (2017); " + EO),
 (True, "Turn the client onto their side as soon as you can do it without force (<a href=\"#fig-recovery\">{{ref:recovery}}</a>). Keep the mouth pointing down.", "Saliva and vomit run out, and not into the lungs.", "Canadian Red Cross (2025); " + EO),
 (False, "Give oxygen by mask if saturation is low, or as your order or directive says. Suction only what is in the cheek and easy to reach. Do not force the teeth.", "Breathing is poor while the chest is stiff. It usually returns when the stiff part ends.", "Montreal Children's Hospital (n.d.); " + CPS),
 (False, "Check the glucose as soon as you safely can, and treat a low result (Section 19.7).", "Low glucose causes seizures, and it is easy to fix.", NSE + "; " + CPS),
 (False, "Watch and remember: how it started, which side, head and eye position, colour, whether they answer, and what changed.", "Your description may be the best clue to the cause.", STD),
 (True, "<strong>At 5 minutes, it is an emergency.</strong> Call the code or rapid response team, or 911. Give the ordered benzodiazepine, by the ordered route, now.", "After 5 minutes, a convulsive seizure is unlikely to stop by itself.", AES + "; " + NSE + "; Trinka et al. (2015)"),
 (True, "After the drug, watch breathing, saturation and blood pressure without a break. If the seizure goes on for 5 to 10 minutes after the dose, a second dose is usual, if ordered.", "Benzodiazepines can slow the breathing. So can a seizure that is not treated.", NSE + "; " + AES),
 (False, "When it stops, note the time.", "The team will ask how long it lasted.", EO),
 (True, "Keep the client on the side.", "Fluid can run out of the mouth, and not into the airway.", "International Federation of Red Cross and Red Crescent Societies (2020); " + EO),
 (True, "Check airway, breathing, pulse, saturation, glucose and GCS. If they do not respond and do not breathe normally, start CPR.", "Sleep after a seizure is normal. Not breathing is not.", "International Federation of Red Cross and Red Crescent Societies (2020); " + CPS + ", for children; " + EO),
 (False, "Look for injury: tongue (<a href=\"#fig-tongue\">{{ref:tongue}}</a>), head, shoulders, back and hips. Clean and cover the client, and protect their privacy. Tell them what happened, as many times as they need.", "Many people wake up confused, wet, sore and ashamed.", EO + "; " + STD.lower()),
 (False, "Give nothing by mouth until the client is fully awake and can swallow safely. Stay until they are back to normal. Report, chart, and complete the after-care routine.", "A sleepy client can choke.", EO),
]) + '''
{{tab:seizurecare}}
{{tab:clock}}
<h2 id="{ID}-call">When to call at once, before 5 minutes</h2>
<p>In hospital, call for help with every seizure. Outside, call 911 for any of these (Epilepsy Ontario, n.d.):</p>
<ul>
<li>it is the first seizure, or you do not know</li>
<li>a second seizure starts before full recovery</li>
<li>the person has trouble breathing, or has trouble waking up afterward</li>
<li>the person is pregnant, injured, or has diabetes</li>
<li>it happened in water</li>
<li>the person is a baby younger than 6 months</li>
<li>they are not back to usual 5 to 10 minutes after it stops.</li></ul>
''' + box("deeper", "Status epilepticus and the rescue drugs", '''<p><strong>Status epilepticus</strong> is a seizure that does not stop. For a tonic-clonic seizure, treat at 5 minutes. By 30 minutes there is a risk of lasting damage to the brain (Trinka et al., 2015).</p>
<p>The first drug is a benzodiazepine. The route depends on what is ready. In hospital, lorazepam is often given into a vein. Midazolam works into a muscle, the cheek or the nose. In one large trial of clients treated by paramedics, midazolam into the muscle stopped the seizure by arrival at hospital in 73%, and lorazepam into the vein in 63%. Finding a vein takes time (Silbergleit et al., 2012). The main lesson is <strong>speed</strong>: the drug that is ready and ordered is the right one. Doses are on the order. Section 12.4 covers the cheek route, and Section 13.8 covers the muscle.</p>
<p>Missed medication, low glucose, alcohol withdrawal, infection, stroke and eclampsia can all cause it. The team treats the cause at the same time (NICE, 2022).</p>''') + '''
<h2 id="{ID}-recovery">The recovery phase</h2>
<p>The time after a seizure is called the <strong>post-ictal phase</strong>. The client may sleep, be confused, have a headache, or be weak on one side for a while. They may push you away. This is confusion, not violence: stand back, speak softly, guide, and do not hold. New weakness on one side can also be a stroke. Report it, and do not assume.</p>
{{fig:recovery}}
{{fig:tongue}}
''' + box("judge", "Functional (dissociative) seizures are real", '''<p>Some seizures look like epilepsy, but do not come from abnormal electrical activity. The current name is <strong>functional/dissociative seizures</strong>. Expert groups have moved away from "pseudoseizure" and "non-epileptic attack", because the old words suggest that the person is faking (Hingray et al., 2025). They are not. They are not doing it on purpose, and they cannot stop because you ask.</p>
<p>You cannot tell the two apart at the bedside, and some people have both. So give the same first aid, the same time limit and the same respect. Never test a person by dropping their hand on their face, pressing hard, or using a strong smell. The difference matters to the prescriber, because repeated benzodiazepines can harm and do not help. Describe exactly what you saw, and let the team decide.</p>''') + box("life", "Seizures at different ages", '''<ul>
<li><strong>Babies:</strong> a seizure may be only lip smacking, cycling legs, or a pause in breathing. Call at once for any baby under 6 months.</li>
<li><strong>Young children:</strong> fever is a common trigger. The same rules apply: side, time, nothing in the mouth, and help at 5 minutes. Do not put the child in a cold bath.</li>
<li><strong>Pregnancy, and the weeks after birth:</strong> a seizure may be <strong>eclampsia</strong>, which is an emergency for two people. Call the obstetric team at once. Keep the client on the left side, and give oxygen. The treatment is magnesium sulphate, as ordered.</li>
<li><strong>Older adults:</strong> staring, sudden confusion or a fall that nobody can explain may be a seizure. Stroke and drugs are common causes. Broken bones are easy to miss.</li></ul>''') + box("teach", "Teaching for home", '''<ul>
<li>Take the medication every day, and do not run out. Do not stop it suddenly.</li>
<li>Write a seizure action plan. Teach family, friends and coworkers first aid and the rescue medication.</li>
<li>Showers, not baths. Never swim alone. Use the back burners of the stove.</li>
<li>Ask the prescriber about driving. In Ontario, prescribers must report some conditions that make driving unsafe.</li>
<li>Sleep, alcohol, illness and missed doses are common triggers. Keep a seizure diary.</li></ul>''') + '''
<h2 id="{ID}-alcohol">When a client may be in alcohol withdrawal</h2>
<p>A client who drinks heavily, and who cannot drink in hospital, may go into withdrawal. It usually starts 6 to 24 hours after the last drink, is worst at 24 to 48 hours, and passes in 5 to 7 days (British Columbia Centre on Substance Use [BCCSU], 2019). It can cause seizures. The most serious form, <strong>delirium tremens</strong>, brings severe confusion, hallucinations, and a racing pulse, fever and sweating. People die of it without treatment.</p>
<ul>
<li><strong>Ask every client, kindly and as a routine:</strong> "How much do you drink in a week? When was your last drink? Have you ever been shaky, had a seizure or seen things when you stopped?" Say why: "It helps us to keep you safe here." Past withdrawal seizures or delirium tremens mean a high risk (Wood et al., 2023).</li>
<li><strong>Know the early signs:</strong> shaking hands, sweating, nausea, anxiety, poor sleep, and a fast pulse. After surgery, they are easy to mistake for pain or an infection. Those can be there as well, so check.</li>
<li><strong>Use the scale that is ordered.</strong> The CIWA-Ar scores ten signs of withdrawal. In Alberta's order set, a score of 0 to 9 is repeated every 4 hours, and a score of 10 or more every hour. Medication is given by the score. The CIWA-Ar does not work for a client who is confused, or who cannot answer. Ask for another plan (Alberta Health Services [AHS], 2018).</li>
<li><strong>Check breathing and sedation before each dose</strong> of a benzodiazepine. Hold it and call if the client breathes fewer than 10 times a minute (AHS, 2018).</li>
<li><strong>Thiamine</strong> (vitamin B1) is usually ordered. Alberta's order set gives it by IV before any IV fluid that contains dextrose (AHS, 2018). If you see an order for dextrose and none for thiamine, ask.</li>
<li><strong>Keep the room calm and well lit,</strong> with seizure and falls precautions. Offer fluids and food. Stay with a client who is frightened.</li>
</ul>
<p><strong>Call right away</strong> for a seizure, new confusion, hallucinations, a fever, a score of 20 or more, or a client who is hard to wake. Withdrawal is an illness, and not bad behaviour. Speak of "a client with alcohol use disorder". Before the client goes home, ask about a referral. Withdrawal care alone is not treatment for alcohol use disorder (BCCSU, 2019).</p>
<h2 id="{ID}-report">What to report</h2>
''' + sbar("\"This is Adaeze Okoye, RPN on 6 North. I need the rapid response team to bed 18. Devon Abernathy, date of birth June 27, 1991, has been having a tonic-clonic seizure for 1 minute. It is his first one that we know of.\"",
 "\"He was admitted yesterday for alcohol withdrawal. There is no history of epilepsy. He has an intravenous line, and an order for intravenous lorazepam for a seizure that lasts 5 minutes or more.\"",
 "\"It started at 1402 in the right hand, and then spread to both sides. He is on his side, on oxygen by mask, with a saturation of 91%. Someone is checking his glucose. The RN is getting the lorazepam ready.\"",
 "\"Please come now. We will give the lorazepam at 1407 if he is still seizing.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
<p>Write what you saw, in order, with times. Leave out labels that you are not sure of.</p>
''' + doc("2026-10-01 1445. 1402: called out, R hand jerking about 10 sec, then stiff all over, then jerking both arms and legs. Eyes open, turned to R. No answer to name. Lips blue-grey. Turned to L side, head cushioned. O₂ 10 L/min by mask, SpO₂ 91%. Glucose 5.8 mmol/L. Rapid response called 1403. 1407: lorazepam IV given by M. Zelenko, RN, see MAR. 1409: jerking stopped; total 7 min. 1410: RR 14, regular, SpO₂ 96%. GCS E2 V2 M5 = 9. Small bite R side of tongue, no bleeding. Incontinent of urine, cleaned and changed. 1430: GCS 14, knows name and place, not date; headache 4/10; moves all limbs, equal. No memory of seizure; told what happened. NPO until fully awake. Side-lying, 1:1. Dr. Varga at bedside. ——— A. Okoye, RPN")

DEESC = skill_open(
 '<p><strong>De-escalation</strong> means using your words, voice and body to help an upset person to regain control. It keeps the client safe, keeps you safe, and prevents most restraints. It is a skill, like an injection: you learn it by practising.</p>',
 "Who does this, and your rights at work", '''<p>Everyone who works with clients needs this skill. It needs no order. Violence is <strong>not</strong> "part of the job".</p>
<p>Under Ontario's <em>Occupational Health and Safety Act</em>, <strong>workplace violence</strong> is the use of physical force that could injure a worker, an attempt to use it, or words or actions that a worker could reasonably see as a threat (s. 1). Your employer must assess the risk, have a program, give you a way to call for help right away, and let you report. It must also tell you about a person with a history of violent behaviour if you are likely to meet them and could be hurt, but share no more personal information than is needed (ss. 32.0.2 to 32.0.5). You must report hazards to your supervisor (s. 28).</p>''',
 ["A personal alarm or phone, tested at the start of the shift", "Your agency's violence risk tool and the client's behaviour plan", "Knowledge of the exits, and of how to call the emergency code", "Closed shoes. Hair and lanyard that cannot be grabbed (breakaway only)", "Something to offer: water, a blanket, a quiet place"]) + '''
{{fig:alarm}}
<h2 id="{ID}-signs">See it coming</h2>
<p>Most violence does not come "out of nowhere". Behaviour climbs, and the earlier you act, the easier it is.</p>
''' + table("Table 18.19 Signs that a person is becoming more upset", ["Stage", "What you may see", "What helps"], [
  ("Uneasy", "Pacing, wringing hands, short answers, asks the same question", "Ask what is wrong. Offer help, information, food, or a quieter place"),
  ("Upset", "Loud voice, swearing, stares, tight jaw, fists, refuses everything", "One person, calm voice, space. Listen. Clear choices. Quietly call for backup"),
  ("Danger", "Threats, hits or throws things, steps toward you, picks up a weapon", "Leave, and call the emergency code. Keep other people away"),
 ], "Sources: Health PEI (2025); Richmond et al. (2012). These are signs, not proof. Pain, deafness, delirium, autism or fear can look the same.") + '''
<p><strong>Look for the cause.</strong> Think of low oxygen, low glucose, head injury, infection, pain, delirium, withdrawal, psychosis, and fear. Many people are angry for a good reason: a six-hour wait, bad news, or a lifetime of being treated badly by the health system. A formal tool, such as the Violence Assessment Tool, helps the team to agree on the level of risk. Do not let it replace your judgment, and assess again when things change.</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 18.20 De-escalating an agitated person (★ critical step)", [
 (False, "Before you go in: read the plan and any alert. Tell a colleague. Know the way out. Take off your stethoscope, and put away sharp things.", "The best time to plan an exit is before you need it.", BETA + "; " + STD.lower()),
 (False, "Stand at least <strong>2 arm's lengths</strong> away. If the person tells you to move back, do so at once.", "People who are frightened need more space.", BETA),
 (True, "Keep the way to the door open for <strong>both</strong> of you. Do not block the person in, and do not get cornered.", "A trapped person fights.", BETA),
 (False, "<strong>One person talks.</strong> Others stay back, stay quiet, and move other people away.", "Many voices confuse and threaten.", BETA + "; NICE (2015)"),
 (False, "Stand at an angle, with knees a little bent, and open hands in view. Keep your face and voice calm, slow and low. Do not stare.", "The person reads your body before your words.", BETA),
 (False, "Say your name and role, and that you want to help. Ask what they want to be called.", "\"Hi, I'm Sunita. I'm a nurse. I want to help you feel safe here.\"", BETA),
 (False, "Use short sentences and plain words. Then <strong>wait</strong>. Repeat if you need to.", "An upset brain takes in little. You may have to say the same thing a dozen times.", BETA),
 (False, "Listen, and say back what you hear. Find something true that you can agree with. Do not argue, order, threaten or say \"calm down\".", "\"You have waited six hours in pain. I would be angry too.\"", BETA),
 (False, "Ask what they want, and offer real choices: \"Would you like to sit here, or in the quiet room?\" Offer food, a drink or a blanket. Never promise what you cannot do.", "Choice gives back some control. One lie ends the trust.", BETA),
 (False, "Set clear limits with respect. Name the behaviour, not the person: \"I want to help. I can't do that while you throw things.\"", "Limits work best when they are fair, calm and explained.", BETA),
 (True, "<strong>Leave, and call for help</strong>, if there is a threat, a weapon, or a feeling that you are not safe. Use your alarm (<a href=\"#fig-alarm\">{{ref:alarm}}</a>).", "You cannot help anyone if you are hurt.", BETA + "; <em>Occupational Health and Safety Act</em>, s. 32.0.2; Health PEI (2025)"),
 (False, "Follow the agency's code (often <strong>code white</strong> for a violent person).", "The code brings the people who are trained for this.", BETA + "; <em>Occupational Health and Safety Act</em>, s. 32.0.2; Health PEI (2025)"),
 (True, "Do not try to take a weapon or block the door.", "Both you and the client need to be able to leave the room, without feeling that the other is in the way.", "Richmond et al. (2012)"),
 (False, "Afterward, check everyone for injury. Debrief with the client: what happened, what helped, what we should do next time. Debrief with staff. Update the plan.", "This prevents the next one.", BETA + "; NICE (2015)"),
 (False, "Report every incident and every threat, even without injury. Tell your supervisor, complete the report, and chart the facts. Complete the after-care routine.", "What is not reported is not fixed. You also protect the next nurse, and your right to benefits.", "<em>Occupational Health and Safety Act</em>, s. 28; " + AP.lower()),
]) + '''
{{tab:stance}}
<h2 id="{ID}-words">Words that help, and words that do not</h2>
''' + table("Table 18.22 What to say", ["Instead of", "Try", "Why"], [
  ("\"Calm down.\"", "\"I can see this is really hard. Tell me what happened.\"", "Nobody has ever calmed down because they were told to"),
  ("\"You can't be in here.\"", "\"Let's talk over here, where it is quieter.\"", "Says what to do, not only what not to do"),
  ("\"That's our policy.\"", "\"I can't change the wait. I can check your pain now, and tell you what comes next.\"", "Honest, and gives something"),
  ("\"If you don't stop, I'll call security.\"", "\"I want to keep helping. I need you to put the chair down.\"", "A limit, and not a threat. Call security without announcing it"),
  ("\"Why are you so angry?\"", "\"What do you need right now?\"", "\"Why\" sounds like blame"),
 ], "Examples written for this book, based on the principles in Richmond et al. (2012).") + box("deeper", "How good is the evidence?", '''<p>Weak, and it is important to say so. Cochrane reviews looked for trials of de-escalation. For people without psychosis, one review found a single study, of very low quality, in nursing homes (Spencer et al., 2018). For people with psychosis, the other found no trial at all (Du et al., 2017). The steps above come from expert consensus. The experts report that talking often works in less than 5 minutes (Richmond et al., 2012). We teach it because the other choices, which are force and sedation, do harm.</p>''') + box("safety", "Can you refuse unsafe work?", '''<p>Workers in Ontario may refuse work when workplace violence is likely to endanger them. For nurses and other health care workers, this right has limits. You cannot refuse if the danger is a normal part of the work, or if refusing would directly put another person's life, health or safety in danger (<em>Occupational Health and Safety Act</em>, s. 43). In practice: step out of danger, get help, tell your supervisor what must change before you go back in, and make sure that the client is not left without care. CNO expects you to act for client safety, and your own safety is part of that.</p>''') + box("judge", "Flags and alerts", '''<p>An alert on the chart or door can warn staff who have not met the client. It can also follow a person for years, and change how everyone treats them. Write behaviours and triggers, not labels: "Hits out when woken by touch. Call his name from the door first." Tell the client about the alert, if that is safe, and review it. Ask whether it would have been placed on another client who did the same thing. An alert that rests on a stereotype can lead straight to security, force and missed illness (Section 18.4). Remember that many workers see an alert as a judgment, and bring that into the room.</p>''') + box("life", "De-escalation at different ages", '''<ul>
<li><strong>Children and teens:</strong> get down to their level. Fewer adults, fewer words. Ask the parent what helps. A parent who is shouting is often a frightened one.</li>
<li><strong>Dementia:</strong> do not correct or argue. Join the feeling ("You miss your wife"), and then change the subject or the place. Approach from the front, slowly.</li>
<li><strong>Autism or developmental disability:</strong> less light, less noise, no touch, more time. Repeated movements may be how they calm themselves. Do not stop them.</li>
<li><strong>Deafness, or another language:</strong> get an interpreter early. Shouting in the wrong language helps nobody.</li>
<li><strong>Psychosis:</strong> do not agree with a false belief, and do not attack it. "I don't hear the voices. I can see that they frighten you."</li></ul>''') + '''
<h2 id="{ID}-suicide">When a client may be thinking about suicide</h2>
<p>This can happen on any unit, and not only in mental health. A client may say "I don't want to be here anymore", give away belongings, or seem to have lost hope. Take it seriously every time.</p>
<ol>
<li><strong>Ask, in plain words.</strong> Sit down, in private: "Sometimes people who feel this way think about killing themselves. Are you having thoughts like that?" Asking does not put the idea there. A review found no study in which asking led to more suicidal thoughts (Dazzi et al., 2014).</li>
<li><strong>Listen more than you talk.</strong> Stay calm, and do not argue, judge or promise that all will be well. "Thank you for telling me. I am going to stay with you, and we will get help."</li>
<li><strong>Do not promise to keep it a secret.</strong> Say who you have to tell, and why.</li>
<li><strong>If the answer is yes, or you are not sure, do not leave the client alone.</strong> Use the call bell or ask a colleague to get the nurse in charge. A plan, and an intent to act on it, are warning signs of a high risk. One Ontario hospital keeps a client at high risk under constant observation until a further assessment is done and the risk has settled (Mackenzie Health, 2021).</li>
<li><strong>Tell the prescriber right away,</strong> and ask for a mental health assessment. A screening tool helps. If you believe that the client is at risk, act on that, whatever the score says (Mackenzie Health, 2021).</li>
<li><strong>Make the space safer.</strong> Follow your agency's checklist for the room, the belongings and what visitors bring. Explain each step, and protect the client's dignity.</li>
<li><strong>Watch as ordered.</strong> With <strong>constant care</strong>, one person stays with one client all the time, also in the bathroom. Do not leave until the next person has taken over, face to face. Pass on the risk and the plan at every handover, break and test.</li>
</ol>
<p>Do not ask the client to promise not to act on the thoughts. Manitoba's provincial policy says that such promises are not based on evidence and should not be used (Shared Health, 2026). What helps more is a <strong>safety plan</strong>, made with the client by someone with the training. It lists the client's own warning signs, reasons for living, ways to cope and people to call. Before any client who has been at risk goes home, make sure that the client has a copy of the plan, a follow-up visit, and someone to call. Anyone in Canada can call or text <strong>9-8-8</strong>, the Suicide Crisis Helpline, at any hour (9-8-8: Suicide Crisis Helpline, n.d.). In immediate danger outside a hospital, call 911.</p>
<p><strong>Chart</strong> the client's own words, what you asked, who you told and when, and how the client is being watched. The line is there for you too. If this part is hard to read, or a client's story stays with you, talk to someone you trust, your school's counsellor, or 9-8-8.</p>
<h2 id="{ID}-abuse">When you think that someone is hurting your client</h2>
<p>Abuse can be physical, sexual or emotional. It can also be about money, or about care that someone does not give. It happens to people of every age, gender and income. Clients may tell a nurse first, or a nurse may be the first to notice.</p>
<p><strong>What may make you wonder.</strong> No single sign proves abuse. Look again at injuries that happen often or that the story does not explain, and at a partner or relative who answers for the client or will not leave (World Health Organization [WHO] et al., 2014). In older adults, look also for fear, withdrawal, poor hygiene, too little food, unpaid bills and unusual bank withdrawals (Government of Ontario, 2026a).</p>
<p><strong>How to ask.</strong></p>
<ul>
<li><strong>Only when you are alone with the client.</strong> No partner, relative or friend should hear, and no child older than 2 years (WHO et al., 2014). You may need a reason, such as a form that the visitor can fill out at the desk. If the client needs an interpreter, use a professional.</li>
<li><strong>Say why you are asking, and use plain words.</strong> "Many people have trouble with someone at home. Are you afraid of anyone? Has anyone hurt you, or threatened to?"</li>
<li><strong>If the answer is yes, believe the client.</strong> "It is not your fault. Thank you for telling me." Do not confront the other person. That can put the client, and you, in danger (Government of Ontario, 2026a).</li>
<li><strong>If the answer is no, do not push.</strong> Say what help exists, and leave the door open.</li>
<li><strong>Ask whether it is safe to go home.</strong> The danger is higher if the violence is getting worse, a weapon has been used, the client was beaten while pregnant or has been strangled, or the client believes that this person could kill them (WHO et al., 2014). Get help before the client leaves.</li>
</ul>
<p><strong>Ask about pressure on the neck, and use those words.</strong> People often say "choked", or say nothing. About half have no mark on the skin (Faculty of Forensic &amp; Legal Medicine, 2024), but strangulation can tear an artery in the neck and cause a stroke later. It is also a strong warning: the risk of being killed by that partner is about seven times higher (Victoire et al., 2022). Tell the prescriber right away, even if the client looks well. Call for emergency help for trouble breathing, a changed voice, trouble swallowing, a swollen neck, a severe headache, confusion, weakness or a seizure (Faculty of Forensic &amp; Legal Medicine, 2024).</p>
<p><strong>What must you report?</strong> In Ontario, it depends on who is being hurt.</p>
<ul>
<li><strong>A child under 16:</strong> you must report a reasonable suspicion yourself, right away, to a children's aid society. For ages 16 and 17, you may (<em>Child, Youth and Family Services Act, 2017</em>, s. 125).</li>
<li><strong>A person who lives in a long-term care home:</strong> you must report harm, or a risk of harm, to the ministry: 1-866-434-0144. For a <strong>retirement home</strong>, you must report to the Retirement Homes Regulatory Authority: 1-855-275-7472. This is so whoever caused the harm: staff, family or another resident (Community Legal Education Ontario, 2019).</li>
<li><strong>An adult who is hurt by a partner:</strong> there is no general duty to report. Respect the client's decision as much as possible. Some facts can be shared without consent, but only to reduce a serious risk of harm. Ask your manager before you do. If a child is also at risk, the duty to report the child's situation still applies (CNO, 2026).</li>
<li><strong>An older adult who lives at home:</strong> the law does not require a report (Community Legal Education Ontario, 2019). Ask what they want, and offer help.</li>
<li><strong>Abuse by a nurse or another member of the team:</strong> your duty to protect clients from harm covers this too (CNO, 2026). Tell the nurse in charge or your employer, whoever it is.</li>
</ul>
<p>Tell the nurse in charge and the prescriber, and ask for social work. Chart what you saw and the client's own words, in quotation marks. Tell the client what you will write. Do not leave it where a visitor can read it.</p>
<p><strong>Numbers to offer, at any hour:</strong> 911 for immediate danger; Assaulted Women's Helpline, 1-866-863-0511; Talk4Healing, for Indigenous women, 1-855-554-4325; Seniors Safety Line, 1-866-299-1011; and 211 for local services (Government of Ontario, 2026a, 2026b). Ask whether it is safe to take a paper home. A list of helplines in a pocket can put a client in danger. Students: tell your instructor or preceptor at once. For a child, you still make the report yourself.</p>
<h2 id="{ID}-you">After it happens to you</h2>
<p>Being hit, threatened, or called a racist or sexist name hurts, even when the client is ill. Get first aid, and have injuries recorded. Tell your supervisor the same day. Your employer reports a work injury to the Workplace Safety and Insurance Board, and you may have a claim. Use the debrief, the employee assistance program and your union. Students: tell your instructor at once, and follow your school's process. Poor sleep, replaying the event, or dreading a room are normal at first. If they last, get help.</p>
<h2 id="{ID}-report">What to report</h2>
''' + sbar("\"This is Sunita Deol, RN in the emergency department. I need a second nurse and security near room 4, but out of sight for now. Rowan Ellery, date of birth March 14, 1997, is getting more upset.\"",
 "\"They came in at 0900 with belly pain. They have waited 6 hours, and they have had nothing for the pain. Nobody has explained the delay. There is no history of violence on the chart.\"",
 "\"They are pacing, shouting and hitting the wall with an open hand. They have not threatened anyone. They calmed a little when I listened. Pain is 9 out of 10. Glucose is 5.5, and they know where they are.\"",
 "\"I think that this is pain and fear. Please come and assess them now, and order pain relief. I will keep talking with them. If there is a threat, I will leave and call a code white.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-10-03 1525. 1455: pacing, shouting \"nobody is listening to me\", struck wall x 3 with open hand. No threats. Pain 9/10 R lower belly. 6 h wait, no analgesia. 1 nurse talked with client at 2 arm's lengths, door open; second nurse and security nearby. Listened; gave reason for delay; offered quiet room, accepted 1505. Dr. Varga assessed 1510. Morphine given 1515 per order, see MAR. 1525: sitting, voice normal, pain 6/10, \"sorry, I was scared.\" Talked about what helps: tell them the plan and times. Added to care plan. No injury to client or staff. Supervisor told 1520. ——— S. Deol, RN")
