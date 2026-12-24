from common import ref, about, link


def doi(d):
    return link("https://doi.org/" + d)


def coch(y, issue, title, art):
    return f'{title} <em>Cochrane Database of Systematic Reviews, {y}</em>({issue}), Article {art}. ' + doi("10.1002/14651858." + art)


SUMMARY = '''<h2 id="takeaways">Key takeaways</h2>
<ol class="takeaways">
<li><strong>Look for reasons, not points.</strong> A fall score does not tell you who will fall. Find each client's own reasons, and act on each one, whatever the score says.</li>
<li><strong>Teaching and a personal plan help most.</strong> Alarms, low beds, grip socks and sitters have weak evidence. Never rely on one of them alone.</li>
<li><strong>After a fall, check before you move.</strong> Airway, breathing, circulation, then neck, head, hips and limbs.</li>
<li><strong>Possible hip fracture:</strong> flat-lifting equipment. <strong>Possible neck or spine injury:</strong> keep still, and wait for a trained team.</li>
<li><strong>Nobody saw the fall?</strong> Treat it as a possible head injury, start neurological checks, and report any blood thinner.</li>
<li><strong>Every behaviour has a reason.</strong> Think of delirium, pain, the toilet, low oxygen and fear before you think of a restraint.</li>
<li><strong>A restraint needs three things:</strong> a risk of serious bodily harm, consent and an order. In an emergency you may act first, and then get the order right away.</li>
<li><strong>Applying one:</strong> never face down, nothing on the chest or neck, strap to the part of the frame that moves with the client, quick release, and fit as the maker says.</li>
<li><strong>In Ontario long-term care,</strong> the law says: check at least every hour, release at least every 2 hours, reassess at least every 8 hours. In a hospital, your policy sets the times.</li>
<li><strong>Seizure:</strong> time it, protect the head, turn the client to the side, and stay. Put nothing in the mouth. Do not hold the client down.</li>
<li><strong>At 5 minutes, a seizure is an emergency.</strong> Call the team, and give the ordered benzodiazepine.</li>
<li><strong>Ask about alcohol on admission.</strong> Shaking, sweating and a fast pulse a day later may be withdrawal, and it can kill.</li>
<li><strong>De-escalation:</strong> one person talks, 2 arm's lengths, a way out for both, short sentences, real choices, clear limits. If you do not feel safe, leave and call for help.</li>
<li><strong>Worried about suicide? Ask in plain words.</strong> If the answer is yes, or you are not sure, stay with the client and get help.</li>
<li><strong>Worried about abuse? Ask when you are alone with the client.</strong> You must report harm to a child, or to a person who lives in a long-term care or retirement home.</li>
<li><strong>Report every fall, every restraint and every threat.</strong> Then ask what you will change today.</li></ol>'''

CASE = '''<p class="case-intro">Fiorella Bianchi is 84, and she came in with pneumonia. She takes apixaban for an irregular heartbeat, and a diuretic. Today, zopiclone was ordered to help her sleep. She has never fallen before, so her fall score on admission says "low risk". She lives with her son, Dario. Adaeze Okoye, RPN, and Luc Deschamps, RN, share her care on a medical unit.</p>

<h3 class="stage">Stage 1 · 2030, day 1</h3>
<p>Adaeze is settling Mrs. Bianchi for the night. The evening dose of the diuretic was given at 2000. Mrs. Bianchi says, "I get up three times a night, but I don't like to bother anyone." She holds on to the furniture when she walks. Lying down, her blood pressure is 134/72. After one minute of standing, it is 110/64, and she is dizzy.</p>
<div class="qslot" data-qids="q1"></div>

<h3 class="stage">Stage 2 · 0410, day 3</h3>
<p>The plan worked for two nights. Tonight the unit is short of staff, and the 0400 toilet round is late. Adaeze finds Mrs. Bianchi on the floor beside her bed. Nobody saw her fall. She is awake, her breathing is easy, and there is no blood. She says, "My groin hurts. Just help me up, I need the toilet."</p>
<div class="qslot" data-qids="q2"></div>

<h3 class="stage">Stage 3 · 2200, day 5</h3>
<p>Scans showed a broken right hip and a very small subdural bleed. Apixaban was stopped. The hip was repaired yesterday, and a neurosurgeon is watching the bleed. The repeat scan today showed no change. Tonight, Mrs. Bianchi is confused, and her delirium screen is positive. She picks at her intravenous line and at her urinary catheter. Dario says, "Tie her hands and put all the rails up, before she hurts herself."</p>
<div class="qslot" data-qids="q3"></div>

<h3 class="stage">Stage 4 · 2215</h3>
<p>Luc explains why he does not want to use restraints. Dario's voice rises. "You people let her fall! Who is in charge here?" He is pacing at the foot of the bed, and his fists are tight. He has not threatened anyone. A nurse and a personal support worker come to the door.</p>
<div class="qslot" data-qids="q4"></div>

<h3 class="stage">Stage 5 · 1112, day 6</h3>
<p>The catheter is out, the line is capped and covered with a sleeve, and Mrs. Bianchi knows her son again. Then Dario calls out. Her left arm is jerking. Within seconds, her whole body stiffens and shakes. Adaeze notes the time, 1112, turns her to the side, and calls the rapid response team. Oxygen is on. Her glucose is 6.8 mmol/L. There is an order for intravenous lorazepam for a seizure that lasts 5 minutes or more. Luc is in the room, with the dose ready. It is now 1117, and she is still shaking.</p>
<div class="qslot" data-qids="q5"></div>
<p><strong>What happened next.</strong> The shaking stopped 2 minutes after the lorazepam. The scan showed that the bleed had grown a little, and the team started an antiseizure medication. She went to rehabilitation on day 16, without a restraint at any point. At the huddle after the fall, the unit moved the toilet round to the top of the night assignment sheet. Dario asked if he could tell the story at orientation. He does it twice a year.</p>
'''

Q = [
 dict(id="q1", tag="Core", level="Analyzing", skill=["18.1"],
  stem="Her fall score is low. What should Adaeze do?",
  opts=["Follow the low-risk plan tonight, and score her again in the morning",
        "Plan toilet help at set times, and ask for a medication review",
        "Turn on the bed alarm, and answer it as soon as it rings",
        "Ask her to use a bedpan tonight, and to stay in bed"],
  ans=["b"],
  rat="<strong>B is correct.</strong> She has four clear reasons to fall: she gets up often at night, she is unsteady, her blood pressure drops when she stands, and she has a new sleeping pill with a late diuretic. Actions that match the reasons are what guidelines advise, because a score cannot predict a fall (Montero-Odasso et al., 2022; NICE, 2025). <strong>A</strong> is incorrect: the risk is tonight, and a score should not overrule what you can see. <strong>C</strong> is incorrect: the alarm rings when she is already up and dizzy. It does not meet her need. <strong>D</strong> is incorrect: staying in bed makes her weaker, and she can walk to the toilet with help."),
 dict(id="q2", tag="Core", level="Applying", skill=["18.2"],
  stem="What should Adaeze do first?",
  opts=["Help her to sit up slowly against the side of the bed",
        "Bring a mechanical lift, and move her to a commode",
        "Phone the physician for an order for a hip X-ray",
        "Ask her to keep still, call for help, and check for injuries"],
  ans=["d"],
  rat="<strong>D is correct.</strong> Do not move a client until you have assessed them. Her airway and breathing are fine, so the next checks are the neck, the head, the hip and the limbs (Fraser Health, 2021). Groin pain points to a broken hip, and nobody saw the fall, so a head injury is possible as well. <strong>A</strong> is incorrect: sitting up can move a fracture, and can harm an injured neck. <strong>B</strong> is incorrect: with a possible hip fracture, use flat-lifting equipment, and only after the check (RCP, 2025b). <strong>C</strong> is incorrect: the call is needed soon, but the physician will ask for the findings that you do not have yet."),
 dict(id="q3", tag="Core", level="Analyzing", skill=["18.3"], multi=True,
  stem="Which actions should Luc take before anyone thinks about a restraint? Select all that apply.",
  opts=["Put all four side rails up for tonight, now that her son has agreed",
        "Look for a cause of the delirium, such as an infection or low oxygen",
        "Ask the prescriber if the catheter and the line can come out",
        "Ask for an \"as needed\" order for wrist restraints",
        "Cover the line with a sleeve, and ask Dario to sit with her",
        "Assess her pain, and give the ordered pain relief on time"],
  ans=["b", "c", "e", "f"],
  rat="<strong>B, C, E and F are correct.</strong> Delirium has a cause, and treating it is the first step. Untreated pain is a common one, and she had hip surgery yesterday. Removing a tube, hiding a tube, and having a trusted person near are less restrictive choices that fit the reason (Nova Scotia Health, 2026a). Ontario law expects alternatives before a restraint (<em>Patient Restraints Minimization Act, 2001</em>). <strong>A</strong> is incorrect: full rails that keep a person in bed are usually a restraint, and consent does not make them safe. A confused client can climb over them or be trapped. <strong>D</strong> is incorrect: a restraint needs a reason at the time, and not an order just in case."),
 dict(id="q4", tag="Core", level="Applying", skill=["18.6"],
  stem="What is the best response by Luc?",
  opts=["\"Please lower your voice. The other clients need their sleep.\"",
        "\"If you keep shouting, I will have to call security.\"",
        "\"You are scared for her. Can we sit over here and talk?\"",
        "\"The law is clear. We cannot do that without an order.\""],
  ans=["c"],
  rat="<strong>C is correct.</strong> Luc names the feeling, and offers a place with more space. One person talks, in short sentences (Richmond et al., 2012). <strong>A</strong> is incorrect: the request is fair, but it corrects him before he has been heard. <strong>B</strong> is incorrect: he has made no threat, and a threat from staff makes things worse. Call for backup quietly if you are worried. <strong>D</strong> is incorrect: it is true, but it argues with the request and misses the fear behind it. The rules can come later in the talk."),
 dict(id="q5", tag="Core", level="Applying", skill=["18.5"],
  stem="What should Luc do now?",
  opts=["Give the ordered lorazepam, and watch her breathing",
        "Allow 5 more minutes for the seizure to stop by itself",
        "Place a soft airway between her teeth, and then give the drug",
        "Phone the physician again, and then give the drug"],
  ans=["a"],
  rat="<strong>A is correct.</strong> The seizure has lasted 5 minutes. After this point it is unlikely to stop by itself, and guidelines say to give a benzodiazepine (Glauser et al., 2016; NICE, 2022). The drug can slow her breathing, so someone must watch it. Tell the rapid response team about the subdural bleed as they arrive, because it may have grown. <strong>B</strong> is incorrect: waiting is right in the first minutes, and not after 5. <strong>C</strong> is incorrect: nothing goes in the mouth during a seizure. <strong>D</strong> is incorrect: the order is already there, and the seizure goes on while you talk. Update the team once the drug is in."),
 dict(id="q6", tag="Core", level="Understanding", skill=["18.1"],
  stem="A nurse on your unit says, \"He is on the bed alarm, so he will not fall.\" Which reply is the most accurate?",
  opts=["\"Yes. Alarms cut falls by about a half in older clients.\"",
        "\"Yes, if we answer it within about a minute of the sound.\"",
        "\"It works best when all four side rails are up as well.\"",
        "\"It tells us that he is up. We still need to know why he gets up.\""],
  ans=["d"],
  rat="<strong>D is correct.</strong> In a trial with 27,672 hospital clients, more bed alarms did not lead to fewer falls (Shorr et al., 2012). An alarm calls a person, who may come too late. <strong>A</strong> is incorrect: no good trial shows this. <strong>B</strong> is incorrect: a fall takes a few seconds. <strong>C</strong> is incorrect: full rails are usually a restraint, and a client who climbs over them falls from higher up."),
 dict(id="q7", tag="Core", level="Remembering", skill=["18.4"], multi=True,
  stem="A resident of an Ontario long-term care home has a planned physical restraint in a wheelchair. Which of these does the law require? Select all that apply.",
  opts=["A physician renews the order every 12 hours",
        "Staff monitor the resident at least every hour",
        "The belt has a key lock that other residents cannot open",
        "The resident is released and repositioned at least every 2 hours",
        "The resident or the substitute decision-maker has given consent"],
  ans=["b", "d", "e"],
  rat="<strong>B, D and E are correct.</strong> O. Reg. 246/22 (s. 119) sets the hourly check and the release at least every 2 hours, and the <em>Fixing Long-Term Care Act, 2021</em> (s. 35) requires consent. <strong>A</strong> is incorrect: the rule is that a physician, a nurse practitioner or a member of the registered nursing staff reassesses the resident at least every 8 hours. <strong>C</strong> is incorrect: devices with locks that open only with a separate key or magnet are banned (s. 121). Staff must be able to release the resident at once."),
 dict(id="q8", tag="Core", level="Applying", skill=["18.4"],
  stem="You are helping to apply an ordered wrist restraint. Where should the strap be attached?",
  opts=["To the bed frame that moves with the client",
        "To the raised side rail, where staff can reach it fast",
        "To the fixed base, which stays still when the bed moves",
        "To the footboard, with a knot that cannot work loose"],
  ans=["a"],
  rat="<strong>A is correct.</strong> When the head of the bed goes up, the strap moves too, and it does not pull on the arm (TIDI Products, 2018). <strong>B</strong> is incorrect: lowering the rail pulls the limb, and the client may reach the strap. <strong>C</strong> is incorrect: the base stays still while the client moves, so the strap pulls tight. <strong>D</strong> is incorrect: the maker warns against the head board and footboard, and the tie must open with one pull."),
 dict(id="q9", tag="Core", level="Applying", skill=["18.5"],
  stem="A client's tonic-clonic seizure stopped 2 minutes ago, after lasting 90 seconds. He is drowsy, breathes normally, and pushes your hand away when you touch him. What should you do?",
  opts=["Apply soft wrist restraints until he is fully awake",
        "Give his missed antiseizure tablet with a sip of water",
        "Keep him on his side, speak softly, and stay with him",
        "Give the lorazepam that is ordered for a long seizure"],
  ans=["c"],
  rat="<strong>C is correct.</strong> He is in the post-ictal phase. Sleepiness and confusion are expected. The side position protects the airway, and staying lets you notice a second seizure or poor breathing (Epilepsy Ontario, n.d.). <strong>A</strong> is incorrect: pushing you away is confusion, and not violence. Holding or tying him makes it worse. <strong>B</strong> is incorrect: he can choke. Give nothing by mouth until he is fully awake, and ask for another route for the missed dose. <strong>D</strong> is incorrect: the seizure is over, and it lasted less than 5 minutes. The drug would make him sleepier and slow his breathing."),
 dict(id="q10", tag="RN", level="Evaluating", skill=["18.4"],
  stem="You are the RN in charge of an emergency department. A Black man of 24 has been in wrist restraints for 40 minutes. The note says \"aggressive\". He is now quiet, answers questions and asks for water. There is no order. What should you do first?",
  opts=["Call the physician to come and write the missing order",
        "Assess him, and remove the restraints if he is now safe",
        "Give the ordered sedative first, and then release one hand",
        "Correct the note to describe what he did"],
  ans=["b"],
  rat="<strong>B is correct.</strong> An emergency allows a restraint only while immediate action is needed to prevent serious bodily harm. If that danger has passed, the reason has gone (<em>Patient Restraints Minimization Act, 2001</em>, s. 6; CNO, n.d.). Check his breathing and alertness as well, because sudden quiet can be a warning. <strong>A</strong> is incorrect: an order does not create a reason. <strong>C</strong> is incorrect: sedating a calm person replaces one restraint with another. <strong>D</strong> is incorrect: never change another person's note. Add your own facts later, report that the order is missing, and raise the question of bias. Black clients are restrained more often than white clients (CMPA, 2024)."),
 dict(id="n1", tag="Core", level="Applying", skill=["18.2"], type="order",
  stem="You find a client on the floor of the hallway. Nobody saw the fall. Put your actions in order.",
  opts=["Move the client with the equipment that fits the injury",
        "Check airway, breathing, circulation and alertness",
        "Hold a huddle with the team, and change the plan",
        "Check the neck, then the head, the hips and the limbs",
        "Ask the client to keep still, and call for help"],
  ans=["e", "b", "d", "a", "c"],
  rat="<strong>The order is E, B, D, A, C.</strong> <strong>E:</strong> moving can turn a small injury into a large one, so the client keeps still. <strong>B:</strong> life comes before limbs. <strong>D:</strong> look for injuries that decide how to move the client. <strong>A:</strong> only now choose the lift. Use flat-lifting equipment for a possible hip fracture, and wait for a trained team if the neck may be injured. <strong>C:</strong> the huddle comes last, and it prevents the next fall (Fraser Health, 2021; RCP, 2025b)."),
 dict(id="n2", tag="Core", level="Understanding", skill=["18.3", "18.4"], type="matrix",
  stem="Choose the best name for each measure.",
  rows=["A lap tray that the client cannot open",
        "A locked unit that the client may not leave",
        "A sedative given because a client wanders at night",
        "A lap belt that the client can open, and knows how to open"],
  cols=["Physical restraint", "Chemical restraint", "Environmental restraint", "Not a restraint"], ans=[0, 2, 1, 3],
  rat="<strong>1, Physical:</strong> it limits movement, and the client cannot undo it. <strong>2, Environmental:</strong> it controls where the person can go. <strong>3, Chemical:</strong> the drug controls behaviour, and does not treat an illness (CNO, n.d.). <strong>4, Not a restraint:</strong> a device is not a restraint if the person can release it with both body and mind (<em>Fixing Long-Term Care Act, 2021</em>, s. 34). The purpose and the client decide, not the object."),
 dict(id="n3", tag="Core", level="Applying", skill=["18.4"], type="cloze",
  stem="You work on a hospital ward. Complete the rule for an emergency.",
  text="A nurse may apply a restraint before there is an order only if [[1]]. Then the nurse must [[2]].",
  drops=[["the family asks for it", "serious harm is about to happen", "two nurses agree to it"],
         ["renew it every 8 hours", "ask for an as-needed order", "get an order right away"]],
  ans=[1, 2],
  rat="<strong>Blank 1: serious harm is about to happen. Blank 2: get an order right away.</strong> The common-law duty allows action when it is immediately necessary to prevent serious bodily harm (<em>Patient Restraints Minimization Act, 2001</em>, s. 6). The physician or another authorized prescriber is called at once (Nova Scotia Health, 2026b). <strong>A family's request</strong> or <strong>a second nurse's agreement</strong> does not replace the danger. An <strong>as-needed order</strong> is never right for a physical restraint. The <strong>8 hours</strong> belong to the reassessment in long-term care."),
 dict(id="n4", tag="Core", level="Applying", skill=["18.5"], type="calc",
  stem="A child who weighs 22 kg has had a seizure for 5 minutes. The order is: midazolam 0.5 mg/kg inside the cheek, to a maximum of 10 mg. The solution contains 5 mg/mL. How many millilitres do you give?",
  ans=["2"], unit="mL", tol=0,
  rat="<strong>2 mL.</strong> By weight: 0.5 mg/kg × 22 kg = 11 mg. This is above the maximum, so the dose is 10 mg. Volume: 10 mg ÷ 5 mg/mL = 2 mL. The dose and the maximum match the Canadian Paediatric Society protocol (McKenzie et al., 2021). If you got 2.2 mL, you missed the maximum. Watch the breathing after the dose."),
 dict(id="n5", tag="Core", level="Applying", skill=["18.6"], multi=True,
  stem="A man in the waiting room is shouting about the delay. He holds up his hand and tells you to back off. Which actions should you take now? Select all that apply.",
  opts=["Stand between him and the exit until security arrives",
        "Step back to at least 2 arm's lengths away",
        "Explain all of the triage rules before he can interrupt",
        "Say one short sentence, and then wait for him to answer",
        "Ask two colleagues to come over and talk to him with you"],
  ans=["b", "d"],
  rat="<strong>B and D are correct.</strong> If a person tells you to move back, do it at once. Short sentences and silence give an upset person time to take it in (Richmond et al., 2012). <strong>A</strong> is incorrect: a person who feels trapped may fight. Keep the way out open for both of you. <strong>C</strong> is incorrect: he cannot take in long explanations now. <strong>E</strong> is incorrect: only one person talks. Colleagues stay near, quiet and ready to help."),
 dict(id="n6", tag="RN", level="Analyzing", skill=["18.2"], type="bowtie",
  data="<p><strong>Client:</strong> 79 years, takes warfarin. Found on the floor 6 hours ago, and nobody saw the fall. No wound. The first checks were normal.</p><table><tr><th>Time</th><th>GCS</th><th>Pain in the head</th><th>Other</th></tr><tr><td>0200</td><td>15</td><td>2/10</td><td>Chatting</td></tr><tr><td>0400</td><td>15</td><td>4/10</td><td>Wants to sleep</td></tr><tr><td>0600</td><td>14</td><td>6/10</td><td>Nausea</td></tr><tr><td>0700</td><td>13</td><td>8/10</td><td>Vomited twice</td></tr></table>",
  stem="Choose the most likely problem, the two actions that come first, and the two findings to follow most closely.",
  groups=[{"label": "Actions to take", "opts": ["Give the ordered opioid, and let the client rest", "Call the rapid response team, and ask for an urgent CT scan", "Repeat the checks in 4 hours, as scheduled", "Hold the next warfarin dose until it is reviewed"], "ans": ["b", "d"]},
          {"label": "Problem", "opts": ["Bleeding inside the skull", "Normal tiredness at night", "A stomach infection", "An opioid effect"], "ans": ["a"]},
          {"label": "What to monitor", "opts": ["Daily weight", "Urine colour", "GCS and pupils", "Breathing and vital signs"], "ans": ["c", "d"]}],
  rat="<strong>Problem: A, bleeding inside the skull.</strong> A falling GCS, a growing headache and vomiting in a client on a blood thinner are strong reasons for a CT scan, even without a wound (Clinical Excellence Commission [CEC], 2026). <strong>Tiredness</strong> or <strong>a stomach infection</strong> does not explain the whole trend, and no <strong>opioid</strong> has been given. <strong>Actions: B and D.</strong> The client is getting worse now. Blood thinners, sedatives and opioids are held until the physician has reviewed them (Fraser Health, 2021). <strong>A</strong> is wrong, because an opioid hides the signs. <strong>C</strong> is wrong, because the next change may be the last one. <strong>Monitor: C and D.</strong> They show first if the pressure on the brain is growing and if the airway is at risk (Section 6.6)."),
 dict(id="w1", tag="Core", level="Applying", multi=False, skill=["18.5"],
  stem="A client with epilepsy has been having a tonic-clonic seizure for 1 minute. Help is on the way. The order is for IV lorazepam if a seizure lasts 5 minutes or more. The drug is now at the bedside. What should the nurse do?",
  opts=["Give the lorazepam now, and then watch the client's breathing",
        "Keep time, turn the client on the side, and have the drug ready",
        "Hold the client's arms and legs until the jerking stops",
        "Place a soft airway between the teeth, and give oxygen"],
  ans=["b"],
  rat="<strong>B is correct.</strong> The order starts at 5 minutes. After that, a seizure is unlikely to stop by itself (Glauser et al., 2016; Trinka et al., 2015). Until then, the clock, the side position and a drug that is ready are the care. Turn the client as soon as you can do it without force. <strong>A</strong> is incorrect: it does not follow the order, and the drug can slow the breathing. <strong>C</strong> is incorrect: holding does not stop a seizure, and can break bones (Epilepsy Ontario, n.d.). <strong>D</strong> is incorrect: nothing goes in the mouth during a seizure."),
 dict(id="w2", tag="Core", level="Applying", multi=False, skill=["18.6"],
  stem="While a nurse changes a dressing on a surgical unit, the client says quietly, “My family would be better off without me.” What should the nurse say?",
  opts=["“You don't mean that. Your family loves you, and they need you.”",
        "“I will ask the doctor to talk to you about it on rounds tomorrow.”",
        "“Please promise me that you will not do anything to hurt yourself.”",
        "“Are you having thoughts of killing yourself? I'm here to listen.”"],
  ans=["d"],
  rat="<strong>D is correct.</strong> A plain and kind question shows that it is safe to talk. A review found no study in which asking led to more suicidal thoughts (Dazzi et al., 2014). If the answer is yes or unclear, the nurse stays, and gets help right away. <strong>A</strong> is incorrect: it closes the talk, although it is meant well. <strong>B</strong> is incorrect: tomorrow is too late to find out. <strong>C</strong> is incorrect: promises like this are not based on evidence, and should not be used (Shared Health, 2026). Reading this may be hard. You can call or text 9-8-8 at any hour."),
 dict(id="w3", tag="Core", level="Analyzing", multi=False, skill=["18.5"],
  stem="A client had surgery for a broken hip yesterday morning. Tonight the client is sweating, with shaking hands and a pulse of 116, and says, \"There are ants on the wall.\" The family says that the client drinks a bottle of wine every day. What should the nurse do first?",
  opts=["Give the ordered opioid, as these are signs of pain",
        "Turn off the lights, and let the client sleep",
        "Apply wrist restraints, so that the client stays in bed",
        "Stay with the client, and call for help right away"],
  ans=["d"],
  rat="<strong>D is correct.</strong> The last drink was more than a day ago. Shaking, sweating, a fast pulse and hallucinations point to severe alcohol withdrawal, which can bring seizures and can kill (BCCSU, 2019). The client needs treatment now, and must not be left alone. <strong>A</strong> is incorrect: pain may be there too, but it does not make a client see ants. <strong>B</strong> is incorrect: the room should be calm and well lit, and this client needs close watching. <strong>C</strong> is incorrect: restraints add fear and injury, and do not treat the cause (Section 18.3)."),
 dict(id="w4", tag="Core", level="Applying", multi=False, skill=["18.6"],
  stem="A client of 34 has bruises on both arms and says that she fell. Her husband answers most of the questions and stays beside the bed. What should the nurse do first?",
  opts=["Ask her about the bruises now, while the husband is there to add details",
        "Tell the husband that the bruises do not look like an injury from a fall",
        "Find a reason to see her alone, and then ask whether anyone has hurt her",
        "Call the police, because a nurse must report every injury from a partner"],
  ans=["c"],
  rat="<strong>C is correct.</strong> The question is asked only when no one else can hear it, because an answer in front of the husband could put her in danger (World Health Organization et al., 2014). <strong>A</strong> is incorrect: she cannot speak freely, and he may be the person who hurt her. <strong>B</strong> is incorrect: confronting him can make things worse for her. <strong>D</strong> is incorrect: Ontario has no general duty to report violence by a partner. The nurse respects her decision as much as possible (CNO, 2026). The rule is different if a child is at risk."),
 dict(id="w5", tag="Core", level="Applying", multi=True, skill=["18.6"],
  stem="In which situations does Ontario law require a nurse to make a report? Select all that apply.",
  opts=["A child of 6 says that a parent burned her hand on purpose",
        "A resident of a long-term care home has a slap mark, and says that a visitor did it",
        "A man of 45 tells the nurse that his partner pushed him last week, and he wants no help",
        "A resident of a retirement home says that a staff member takes money from her purse",
        "A woman of 78 who lives in her own home says that her son shouts at her"],
  ans=["a", "b", "d"],
  rat="<strong>A, B and D are correct.</strong> <strong>A:</strong> anyone who has reasonable grounds to suspect harm to a child under 16 must report it to a children's aid society. <strong>B</strong> and <strong>D:</strong> abuse of a person who lives in a long-term care or retirement home must be reported, and that includes misuse of money and harm by a visitor (Community Legal Education Ontario, 2019). <strong>C</strong> is incorrect: there is no general duty to report violence between adult partners (CNO, 2026). <strong>E</strong> is incorrect: the law does not require a report when an older adult lives at home. For C and E, the nurse still listens, asks about safety and offers help."),
]

PRACTICE_QIDS = ["q6", "n1", "q7", "n2", "q8", "n3", "q9", "n4", "n5", "q10", "n6", "w1", "w2", "w3", "w4", "w5"]

TERMS = [
 ("Absence seizure", "A generalized seizure with a blank stare for a few seconds. It is most common in children."),
 ("Benzodiazepine", "A group of drugs that calm the brain, such as lorazepam and midazolam. It is the first treatment for a seizure that does not stop. It can slow breathing."),
 ("Chemical restraint", "A drug that is given to control behaviour or movement, and not to treat an illness."),
 ("CIWA-Ar", "A scale that scores ten signs of alcohol withdrawal. It guides how often to check and when to give medication."),
 ("Code white", "The usual name in Ontario hospitals for an emergency call about a violent person. Check your own agency's codes."),
 ("Common-law duty", "A duty that comes from court decisions. It lets a caregiver restrain a person when immediate action is needed to prevent serious bodily harm."),
 ("Critical incident", "In Ontario hospitals, an unintended event during treatment that leads to death or serious harm, and that is not mainly due to the illness or a known risk."),
 ("De-escalation", "Using words, voice and body position to help an upset person to regain control."),
 ("Delirium tremens", "The most serious form of alcohol withdrawal: severe confusion, hallucinations, fever, sweating and a racing pulse. It can kill."),
 ("Disclosure", "Telling the client, or the substitute decision-maker, what happened, what it means, and what is being done."),
 ("Eclampsia", "Seizures in pregnancy or the weeks after birth, linked with high blood pressure. It is an emergency."),
 ("Entrapment", "Being caught by the head, neck or chest in a gap of a bed system, such as between the rail and the mattress."),
 ("Environmental restraint", "A barrier that controls where a person can go, such as a locked unit."),
 ("Fall", "Coming to rest on the ground, the floor or a lower level without meaning to."),
 ("Flat-lifting equipment", "Equipment that lifts a client from the floor while they stay lying flat. It is used when a hip or pelvis may be broken."),
 ("Focal seizure", "A seizure that starts in one part of the brain. Consciousness may be preserved or impaired."),
 ("Functional/dissociative seizure", "A real, involuntary event that looks like an epileptic seizure, but is not caused by abnormal electrical activity."),
 ("Hip protector", "Underwear with a firm or soft shield over each hip bone, which spreads the force of a fall."),
 ("Huddle", "A short team meeting right after an event, to find out what happened and what to change."),
 ("Least restraint", "Using every other choice first, and then the smallest restraint for the shortest time."),
 ("Morse Fall Scale", "A scored fall risk tool that many hospitals use. It does not reliably predict who will fall."),
 ("Multifactorial assessment", "A check for many causes of falls, such as balance, blood pressure, medications, thinking, vision and toileting."),
 ("Physical restraint", "A device, or a person's hold, that limits movement and that the client cannot remove."),
 ("Positional asphyxia", "Death or collapse because the position of the body stops a person from breathing."),
 ("Post-ictal phase", "The recovery time after a seizure. The client may be sleepy, confused, sore or weak."),
 ("Quick-release tie", "A knot that holds when the limb pulls, and opens with one pull on the loose end."),
 ("Safety plan", "A plan that a client who has had thoughts of suicide makes with a trained person. It lists warning signs, ways to cope and people to call."),
 ("Seizure precautions", "What you set up before a seizure: a plan, suction, oxygen, a rescue drug, a low bed and a clear space."),
 ("Status epilepticus", "A seizure that does not stop. For a tonic-clonic seizure, treat it as an emergency at 5 minutes."),
 ("Subdural bleeding", "Blood between the brain and its tough outer cover. It can build up slowly after a blow to the head."),
 ("Tonic-clonic seizure", "A seizure with stiffness first, and then jerking of both sides of the body."),
 ("Universal fall precautions", "Basic safety steps for every client, whatever the risk."),
 ("Workplace violence", "Force, an attempt to use force, or a threat that could injure a worker at work."),
]

NSH = "https://library.nshealth.ca/Restraint/"
NICE = "National Institute for Health and Care Excellence. "
ONT = "https://www.ontario.ca/laws/"
RD = "Retrieved December 19, 2026, from "

REFS = [
 ref("rn"), ref("scope"), ref("rpn"), ref("consent"), ref("hcca"),
 'Accreditation Canada. (2020). <em>Required organizational practices: 2021 handbook</em>. Vitalité Health Network. ' + link("https://vitalitenb.ca/images/files/documents/medecins/2021_rop_handbook.pdf"),
 'Anderson, O., Boshier, P. R., &amp; Hanna, G. B. (2012). ' + coch(2012, 1, "Interventions designed to prevent healthcare bed-related injuries in patients.", "CD008931.pub3"),
 'Bellenger, E. N., Ibrahim, J. E., Lovell, J. J., &amp; Bugeja, L. (2018). The nature and extent of physical restraint–related deaths in nursing homes: A systematic review. <em>Journal of Aging and Health, 30</em>(7), 1042–1061. ' + doi("10.1177/0898264317704541"),
 'Beniczky, S., Trinka, E., Wirrell, E., Abdulla, F., Al Baradie, R., Alonso Vanegas, M., Auvin, S., Singh, M. B., Blumenfeld, H., Bogacz Fressola, A., Caraballo, R., Carreno, M., Cendes, F., Charway, A., Cook, M., Craiu, D., Ezeala-Adikaibe, B., Frauscher, B., French, J., . . . Cross, J. H. (2025). Updated classification of epileptic seizures: Position paper of the International League Against Epilepsy. <em>Epilepsia, 66</em>(6), 1804–1823. ' + doi("10.1111/epi.18338"),
 'Canadian Coalition for Seniors\' Mental Health. (2024). <em>Canadian clinical practice guidelines for assessing and managing behavioural and psychological symptoms of dementia (BPSD)</em>. ' + link("https://ccsmh.ca/wp-content/uploads/2024/03/CCSMH-BPSD-Clinical-Guidelines_FINAL_March-2024.pdf"),
 'Canadian Medical Protective Association. (2024). <em>Using restraints and helping ensure patient safety</em>. ' + link("https://cmpa-acpm.ca/en/advice-publications/browse-articles/2024/using-restraints-and-helping-ensure-patient-safety"),
 'Canadian Red Cross. (2017). <em>Comprehensive guide for first aid &amp; CPR</em>. ' + link("https://cdn.redcross.ca/prodmedia/crc/documents/Comprehensive_Guide_for_FirstAidCPR_en.pdf"),
 'Canadian Red Cross. (2025). <em>First aid &amp; CPR</em> [Learner guide]. ' + link("https://cdn.redcross.ca/prodmedia/crc/azure/documents/first-aid-program-2025/fa_cpr_learner_guide_en.pdf"),
 '<em>Child, Youth and Family Services Act, 2017</em>, S.O. 2017, c. 14, Sched. 1. ' + link("https://www.ontario.ca/laws/statute/17c14"),
 'Clinical Excellence Commission. (2026). <em>Post falls management guide</em> (Version 2.0). New South Wales Health. ' + link("https://cec.health.nsw.gov.au/__data/assets/pdf_file/0003/258465/Post-Falls-Management-Guide.pdf"),
 'College of Nurses of Ontario. (2026, June 10). <em>Dear CNO: Duty to report</em>. ' + link("https://cno.org/news/dear-cno-duty-to-report"),
 'College of Nurses of Ontario. (n.d.). <em>Understanding restraints</em>. ' + RD + link("https://cno.org/standards-learning/educational-tools/understanding-restraints"),
 'College of Physicians and Surgeons of Ontario. (2023, June). Adopt least restraint principles. <em>Dialogue</em>. ' + link("https://dialogue.cpso.on.ca/articles/adopt-least-restraint-principles"),
 'Alberta Health Services. (2018). <em>Alcohol withdrawal, adult inpatient orders</em> (Form 21050). ' + link("https://www.albertahealthservices.ca/frm-21050.pdf"),
 'British Columbia Centre on Substance Use. (2019). <em>Provincial guideline for the clinical management of high-risk drinking and alcohol use disorder</em>. ' + link("https://www.bccsu.ca/wp-content/uploads/2021/01/AUD-Guideline.pdf"),
 'Community Legal Education Ontario. (2019). <em>Elder abuse: The hidden crime</em>. ' + link("https://www.cleo.on.ca/en/publications/elderab/all"),
 'Faculty of Forensic &amp; Legal Medicine. (2024). <em>Guidelines for clinical management of non-fatal strangulation in acute and emergency care services</em>. ' + link("https://www.rightdecisions.scot.nhs.uk/media/peobucoy/non-fatal-strangulation.pdf"),
 'Government of Ontario. (2026a). <em>Information about elder abuse</em>. ' + link("https://ontario.ca/page/information-about-elder-abuse"),
 'Government of Ontario. (2026b). <em>Connect with supports for survivors of violence</em>. ' + link("https://www.ontario.ca/page/get-help-if-you-are-experiencing-violence"),
 'Victoria Department of Health. (2026). <em>Falls</em> [Older people in hospital]. State Government of Victoria. ' + link("https://www.health.vic.gov.au/older-people-in-hospital/falls-mobility-and-self-care/falls"),
 'Victoire, A., De Boos, J., &amp; Lynch, J. (2022). “I thought I was about to die”: Management of non-fatal strangulation in general practice. <em>Australian Journal of General Practice, 51</em>(11), 871–876. ' + link("https://doi.org/10.31128/AJGP-10-21-6195"),
 'Wood, E., Bright, J., Hsu, K., Goel, N., Ross, J. W. G., Hanson, A., Teed, R., Poulin, G., Denning, B., Corace, K., Chase, C., Halpape, K., Lim, R., Kealey, T., &amp; Rehm, J. (2023). Canadian guideline for the clinical management of high-risk drinking and alcohol use disorder. <em>Canadian Medical Association Journal, 195</em>(40), E1364–E1379. ' + link("https://doi.org/10.1503/cmaj.230715"),
 'Dazzi, T., Gribble, R., Wessely, S., &amp; Fear, N. T. (2014). Does asking about suicide and related behaviours induce suicidal ideation? What is the evidence? <em>Psychological Medicine, 44</em>(16), 3361–3363. ' + link("https://doi.org/10.1017/S0033291714001299"),
 '9-8-8: Suicide Crisis Helpline. (n.d.). <em>9-8-8: Suicide Crisis Helpline</em>. Retrieved December 22, 2026, from ' + link("https://988.ca/"),
 'Du, M., Wang, X., Yin, S., Shu, W., Hao, R., Zhao, S., Rao, H., Yeung, W.-L., Jayaram, M. B., &amp; Xia, J. (2017). ' + coch(2017, 4, "De-escalation techniques for psychosis-induced aggression or agitation.", "CD009922.pub2"),
 'Dyer, S. M., Kwok, W. S., Suen, J., Dawson, R., Kneale, D., Sutcliffe, K., Seppala, L. J., Hill, K. D., Kerse, N., Murray, G. R., van der Velde, N., Sherrington, C., &amp; Cameron, I. D. (2025). ' + coch(2025, 8, "Interventions for preventing falls in older people in care facilities.", "CD016064"),
 'Dykes, P. C., Burns, Z., Adelman, J., Benneyan, J., Bogaisky, M., Carter, E., Ergai, A., Lindros, M. E., Lipsitz, S. R., Scanlan, M., Shaykevich, S., &amp; Bates, D. W. (2020). Evaluation of a patient-centered fall-prevention tool kit to reduce falls and injuries: A nonrandomized controlled trial. <em>JAMA Network Open, 3</em>(11), Article e2025889. ' + doi("10.1001/jamanetworkopen.2020.25889"),
 'Epilepsy Ontario. (n.d.). <em>Seizure first aid</em>. ' + RD + link("https://epilepsyontario.org/about-epilepsy/first-aid/"),
 'Evans, D., Wood, J., &amp; Lambert, L. (2003). Patient injury and physical restraint devices: A systematic review. <em>Journal of Advanced Nursing, 41</em>(3), 274–282. ' + doi("10.1046/j.1365-2648.2003.02501.x"),
 '<em>Fixing Long-Term Care Act, 2021</em>, S.O. 2021, c. 39, Sched. 1. ' + link(ONT + "statute/21f39"),
 'Fraser Health. (2021). <em>Post-fall assessment and management algorithm: Acute care</em>. ' + link("https://www.fraserhealth.ca/-/media/Project/FraserHealth/FraserHealth/employees/clinical-resources/acute-care-orientation/Post-Fall-AlgorithmAcute-care-April-2021.pdf"),
 'General, O. Reg. 246/22. (2022). Under <em>Fixing Long-Term Care Act, 2021</em>, S.O. 2021, c. 39, Sched. 1. ' + link(ONT + "regulation/220246"),
 'Glauser, T., Shinnar, S., Gloss, D., Alldredge, B., Arya, R., Bainbridge, J., Bare, M., Bleck, T., Dodson, W. E., Garrity, L., Jagoda, A., Lowenstein, D., Pellock, J., Riviello, J., Sloan, E., &amp; Treiman, D. M. (2016). Evidence-based guideline: Treatment of convulsive status epilepticus in children and adults: Report of the Guideline Committee of the American Epilepsy Society. <em>Epilepsy Currents, 16</em>(1), 48–61. ' + doi("10.5698/1535-7597-16.1.48"),
 'Greeley, A. M., Tanner, E. P., Mak, S., Begashaw, M. M., Miake-Lye, I. M., &amp; Shekelle, P. G. (2020). Sitters as a patient safety strategy to reduce hospital falls: A systematic review. <em>Annals of Internal Medicine, 172</em>(5), 317–324. ' + doi("10.7326/M19-2628"),
 'Grewal, K., Atzema, C. L., Austin, P. C., de Wit, K., Sharma, S., Mittmann, N., Borgundvaag, B., &amp; McLeod, S. L. (2021). Intracranial hemorrhage after head injury among older patients on anticoagulation seen in the emergency department: A population-based cohort study. <em>Canadian Medical Association Journal, 193</em>(40), E1561–E1567. ' + doi("10.1503/cmaj.210811"),
 'Hartung, B., &amp; Lalonde, M. (2017). The use of non-slip socks to prevent falls among hospitalized older adults: A literature review. <em>Geriatric Nursing, 38</em>(5), 412–416. ' + doi("10.1016/j.gerinurse.2017.02.002"),
 'Health Canada. (2008). <em>Adult hospital beds: Patient entrapment hazards, side rail latching reliability, and other hazards</em> [Guidance document]. ' + link("https://www.canada.ca/en/health-canada/services/drugs-health-products/medical-devices/application-information/guidance-documents/guidance-document-adult-hospital-beds-patient-hazards-side-rail-other-hazards.html"),
 'Health PEI. (2025). <em>Violence assessment tool: Acute care</em>. ' + link("https://src.healthpei.ca/sites/src.healthpei.ca/files/OCHSW/Violence%20AssesmentToolAcuteCareJan2025.pdf"),
 'Health PEI. (2026). <em>Required Organizational Practice (ROP) of the month: Preventing falls and reducing injuries from falls</em>. Quality and Patient Safety Division. ' + link("https://src.healthpei.ca/sites/src.healthpei.ca/files/Accreditation/ROP%20of%20the%20Month/ROPoftheMonthPreventingFalls%26ReducingInjuriesfromFalls.pdf"),
 'Hingray, C., Popkirov, S., Kozlowska, K., Pretorius, C., Sarudiansky, M., El-Hage, W., Zhou, D., Ertan, D., LaFrance, W. C., Reuber, M., &amp; ILAE Functional/Dissociative Seizures Task Force. (2025). Functional/dissociative seizures: Proposal for a new diagnostic label and definition by the ILAE task force. <em>Epilepsia, 66</em>(11), 4162–4182. ' + doi("10.1111/epi.18574"),
 'Hospital Management, R.R.O. 1990, Reg. 965. (1990). Under <em>Public Hospitals Act</em>, R.S.O. 1990, c. P.40. ' + link(ONT + "regulation/900965"),
 'International Federation of Red Cross and Red Crescent Societies. (2020). <em>International first aid, resuscitation, and education guidelines 2020</em>. ' + link("https://www.ifrc.org/sites/default/files/2022-02/EN_GFARC_GUIDELINES_2020.pdf"),
 'Jazayeri, D., Heng, H., Slade, S. C., Seymour, B., Lui, R., Volpe, D., Jones, C., &amp; Morris, M. E. (2021). Benefits and risks of non-slip socks in hospitals: A rapid review. <em>International Journal for Quality in Health Care, 33</em>(2), Article mzab057. ' + doi("10.1093/intqhc/mzab057"),
 'Jones, K. J., Crowe, J., Allen, J. A., Skinner, A. M., High, R., Kennel, V., &amp; Reiter-Palmon, R. (2019). The impact of post-fall huddles on repeat fall rates and perceptions of safety culture: A quasi-experimental evaluation of a patient safety demonstration project. <em>BMC Health Services Research, 19</em>, Article 650. ' + doi("10.1186/s12913-019-4453-y"),
 'Kamel, G. (2021). <em>Rapport d\'enquête concernant le décès de Joyce Echaquan</em> [Report on the inquest into the death of Joyce Echaquan] (2020-00275). Bureau du coroner du Québec. ' + link("https://www.coroner.gouv.qc.ca/fileadmin/contenu/Enqu%C3%AAtes_publiques/Joyce_Echaquan/2020-EP00275-9.pdf"),
 'Knight, S., Jarvis, G. E., Ryder, A. G., Lashley, M., &amp; Rousseau, C. (2022). Ethnoracial differences in coercive referral and intervention among patients with first-episode psychosis. <em>Psychiatric Services, 73</em>(1), 2–8. ' + doi("10.1176/appi.ps.202000715"),
 'London Health Sciences Centre. (n.d.). <em>Seizure first aid</em>. Epilepsy Monitoring Unit. ' + RD + link("https://www.lhsc.on.ca/epilepsy-monitoring-unit/seizure-first-aid"),
 'London Health Sciences Centre. (2020). <em>Standard of care for use of restraints in CCTC</em>. Critical Care Trauma Centre. ' + link("https://www.lhsc.on.ca/critical-care-trauma-centre/standard-of-care-for-use-of-restraints-in-cctc"),
 'McKenzie, K. C., Hahn, C. D., &amp; Friedman, J. N. (2021). <em>Emergency management of the paediatric patient with convulsive status epilepticus</em> [Position statement, updated October 2026]. Canadian Paediatric Society. ' + link("https://cps.ca/en/documents/position/emergency-management-of-the-paediatric-patient-with-convulsive-status-epilepticus"),
 'McLennan, C., Dyer, S. M., Kwok, W. S., Suen, J., Marin, T. S., Haley, M., Murray, G. R., Sutcliffe, K., Kneale, D., Sherrington, C., &amp; Cameron, I. D. (2026). ' + coch(2026, 5, "Interventions for preventing falls in older people in hospitals.", "CD016065"),
 '<em>Mental Health Act</em>, R.S.O. 1990, c. M.7. ' + link(ONT + "statute/90m07"),
 'Montero-Odasso, M. M., Kamkar, N., Pieruccini-Faria, F., Osman, A., Sarquis-Adamson, Y., Close, J., Hogan, D. B., Hunter, S. W., Kenny, R. A., Lipsitz, L. A., Lord, S. R., Madden, K. M., Petrovic, M., Ryg, J., Speechley, M., Sultana, M., Tan, M. P., van der Velde, N., Verghese, J., . . . Task Force on Global Guidelines for Falls in Older Adults. (2021). Evaluation of clinical practice guidelines on fall prevention and management for older adults: A systematic review. <em>JAMA Network Open, 4</em>(12), Article e2138911. ' + doi("10.1001/jamanetworkopen.2021.38911"),
 'Montero-Odasso, M., van der Velde, N., Martin, F. C., Petrovic, M., Tan, M. P., Ryg, J., Aguilar-Navarro, S., Alexander, N. B., Becker, C., Blain, H., Bourke, R., Cameron, I. D., Camicioli, R., Clemson, L., Close, J., Delbaere, K., Duan, L., Duque, G., Dyer, S. M., . . . Rixt Zijlstra, G. A. (2022). World guidelines for falls prevention and management for older adults: A global initiative. <em>Age and Ageing, 51</em>(9), Article afac205. ' + doi("10.1093/ageing/afac205"),
 'Montreal Children\'s Hospital. (n.d.). <em>Seizure precautions package</em>. McGill University Health Centre. ' + RD + link("https://hopitaldemontrealpourenfants.ca/wp-content/uploads/2024/08/seizure_precautions_package_1-converted.pdf"),
 'Morris, M. E., Webster, K., Jones, C., Hill, A.-M., Haines, T., McPhail, S., Kiegaldie, D., Slade, S., Jazayeri, D., Heng, H., Shorr, R., Carey, L., Barker, A., &amp; Cameron, I. (2022). Interventions to reduce falls in hospitals: A systematic review and meta-analysis. <em>Age and Ageing, 51</em>(5), Article afac077. ' + doi("10.1093/ageing/afac077"),
 NICE + '(2015). <em>Violence and aggression: Short-term management in mental health, health and community settings</em> (NG10). ' + link("https://www.nice.org.uk/guidance/ng10"),
 NICE + '(2022). <em>Epilepsies in children, young people and adults</em> (NG217). ' + link("https://www.nice.org.uk/guidance/ng217"),
 NICE + '(2025). <em>Falls: Assessment and prevention in older people and in people 50 and over at higher risk</em> (NG249). ' + link("https://www.nice.org.uk/guidance/ng249"),
 'Nova Scotia Health. (2026a). <em>Restraint as a last resort: Contributing factors and alternatives</em>. ' + link(NSH + "Factors-Alternatives"),
 'Nova Scotia Health. (2026b). <em>Restraint as a last resort: Emergency use</em>. ' + link(NSH + "Emergency"),
 'Nova Scotia Health. (2026c). <em>Restraint as a last resort: Obtain authorized prescriber orders</em>. ' + link(NSH + "Authorized-Orders"),
 'Nova Scotia Health. (2026d). <em>Restraint as a last resort: Restraint monitoring and 5P rounding</em>. ' + link(NSH + "Monitoring-Rounding"),
 '<em>Occupational Health and Safety Act</em>, R.S.O. 1990, c. O.1. ' + link(ONT + "statute/90o01"),
 'Office of the Chief Coroner. (2023). <em>2023 coroner\'s inquests\' verdicts and recommendations</em>. Government of Ontario. ' + link("https://www.ontario.ca/page/2023-coroners-inquests-verdicts-and-recommendations"),
 'Ontario Health. (2021). <em>Delirium: Care for adults</em> [Quality standard]. ' + link("https://www.ontariohealth.ca/content/dam/ontariohealth/documents/filter-list/qs/qs-delirium-quality-standard-en.pdf"),
 'Ontario Ministry of Health. (2023). <em>Basic life support patient care standards</em> (Version 3.4). ' + link("https://files.ontario.ca/moh_2/moh-standards-basic-life-support-patient-care-standards-v3-4-en-2023-03-10.pdf"),
 '<em>Patient Restraints Minimization Act, 2001</em>, S.O. 2001, c. 16. ' + link(ONT + "statute/01p16"),
 'Posey Company. (2012). <em>Posey limb holders: Application instructions</em>. ' + link("https://www.rehabmart.com/pdfs/i9280-posey-limb-holders~1.pdf"),
 'Pu, D., Stephen, K., McDonald, C., Baker, J., Sinforosa, G., Hutchinson, A., Bradley, K., Woods-Lyon, K., Tuck, M., Brusco, N., O\'Brien, L., Mitchell, D., Steen, K., Webb-St. Mart, M., Hunter, P., Russo, P. L., Redley, B., Bowles, K.-A., Botti, M., . . . Haines, T. (2026). Investigating the effectiveness of mobilisation alarms to prevent hospital falls using disinvestment: A randomised clinical trial. <em>International Journal of Nursing Studies, 175</em>, Article 105320. ' + doi("10.1016/j.ijnurstu.2025.105320"),
 'Public Health Agency of Canada. (2025). <em>Falls among older adults in Canada: Data blog</em> [Updated November 2026]. ' + link("https://health-infobase.canada.ca/falls-in-older-adults/"),
 'Richmond, J. S., Berlin, J. S., Fishkind, A. B., Holloman, G. H., Zeller, S. L., Wilson, M. P., Rifai, M. A., &amp; Ng, A. T. (2012). Verbal de-escalation of the agitated patient: Consensus statement of the American Association for Emergency Psychiatry Project BETA De-escalation Workgroup. <em>Western Journal of Emergency Medicine, 13</em>(1), 17–25. ' + doi("10.5811/westjem.2011.9.6864"),
 'Royal College of Physicians. (2025a). <em>Post-fall medical examination resources</em> [Commentary, December 2025]. National Audit of Inpatient Falls. ' + link("https://rcp.ac.uk/media/xmte0pcc/post-fall-resources-december-2025-plain-text.pdf"),
 'Royal College of Physicians. (2025b). <em>Post-fall medical examination: Explanatory notes</em>. National Audit of Inpatient Falls. ' + link("https://www.rcp.ac.uk/media/4l2nnnlo/post-fall-medical-examination-explanatory-notes.pdf"),
 'Santesso, N., Carrasco-Labra, A., &amp; Brignardello-Petersen, R. (2014). ' + coch(2014, 3, "Hip protectors for preventing hip fractures in older people.", "CD001255.pub5"),
 'Shafer, P. O., Buelow, J. M., Noe, K., Shinnar, R., Dewar, S., Levisohn, P. M., Dean, P., Ficker, D., Pugh, M. J., &amp; Barkley, G. L. (2012). A consensus-based approach to patient safety in epilepsy monitoring units: Recommendations for preferred practices. <em>Epilepsy &amp; Behavior, 25</em>(3), 449–456. ' + doi("10.1016/j.yebeh.2012.07.014"),
 'Shorr, R. I., Chandler, A. M., Mion, L. C., Waters, T. M., Liu, M., Daniels, M. J., Kessler, L. A., &amp; Miller, S. T. (2012). Effects of an intervention to increase bed alarm use to prevent falls in hospitalized patients: A cluster randomized trial. <em>Annals of Internal Medicine, 157</em>(10), 692–699. ' + doi("10.7326/0003-4819-157-10-201211200-00005"),
 'Silbergleit, R., Durkalski, V., Lowenstein, D., Conwit, R., Pancioli, A., Palesch, Y., &amp; Barsan, W. (2012). Intramuscular versus intravenous therapy for prehospital status epilepticus. <em>New England Journal of Medicine, 366</em>(7), 591–600. ' + doi("10.1056/NEJMoa1107494"),
 'Mackenzie Health. (2021). <em>Suicide prevention and intervention</em>. ' + link("https://www.ppno.ca/wp-content/uploads/2022/07/Suicide-Prevention-and-Intervention.pdf"),
 'Shared Health. (2026). <em>Suicide prevention: Safety and mitigation within healthcare settings</em> (Provincial clinical policy 600.105.118). ' + link("https://professionals.wrha.mb.ca/files/Shared-Health-Policy-Suicide-Prevention-Safety-and-Mitigation-Within-Healthcare-Settings-600.105.118.pdf"),
 'Spencer, S., Johnson, P., &amp; Smith, I. C. (2018). ' + coch(2018, 7, "De-escalation techniques for managing non-psychosis induced aggression in adults.", "CD012034.pub2"),
 'Steinberg, A. (2021). Prone restraint cardiac arrest: A comprehensive review of the scientific literature and an explanation of the physiology. <em>Medicine, Science and the Law, 61</em>(3), 215–226. ' + doi("10.1177/0025802420988370"),
 'Stephen, S., Wong, E. W. W., Idris, A. M., &amp; Lim, A. K. H. (2019). Intracranial haemorrhage detected by cerebral computed tomography after falls in hospital acute medical wards. <em>BMC Health Services Research, 19</em>, Article 792. ' + doi("10.1186/s12913-019-4634-8"),
 'Sultana, M., Taylor, C., McPhee, D., Chandler, A., Hyde, H., Yekinni, I., Sayeed, N., &amp; Bessey, M. (2025). Reducing falls in inpatient older adults: Quality improvement initiative. <em>Journal of Alzheimer\'s Disease, 107</em>(1), 86–91. ' + doi("10.1177/13872877251360031"),
 'TIDI Products. (2018). <em>Posey limb holders: Application instructions</em>. ' + link("https://cdn.shopify.com/s/files/1/1046/1086/files/TIDI-Posey-Limb-Holders-2631-Application-Instructions.pdf"),
 'Trinka, E., Cock, H., Hesdorffer, D., Rossetti, A. O., Scheffer, I. E., Shinnar, S., Shorvon, S., &amp; Lowenstein, D. H. (2015). A definition and classification of status epilepticus: Report of the ILAE Task Force on Classification of Status Epilepticus. <em>Epilepsia, 56</em>(10), 1515–1523. ' + doi("10.1111/epi.13121"),
 'World Health Organization, UN Women, &amp; United Nations Population Fund. (2014). <em>Health care for women subjected to intimate partner violence or sexual violence: A clinical handbook</em> (WHO/RHR/14.26). ' + link("https://www.philippines.unfpa.org/sites/default/files/pub-pdf/WHO_RHR_14.26_eng_1.pdf"),
]

ABOUT = about(18, "Client safety: Falls, restraints, seizures and de-escalation", 9)
