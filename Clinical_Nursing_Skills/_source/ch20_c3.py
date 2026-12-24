from lib import steps, box, table, doc, sbar, skill_open

STD = "Standard nursing practice"
POL = "Agency policy"
WA = "WA Country Health Service (2026)"
ACIC = "Agency for Clinical Innovation (2026a)"
ACIM = "Agency for Clinical Innovation (2026b)"
ACIO = "Agency for Clinical Innovation (2026c)"
HUK = "Hospice UK (2025)"

CBI = skill_open('''<p>After prostate or bladder surgery, or with heavy bleeding in the urinary tract, blood can clot in the bladder and block the catheter. <strong>Continuous bladder irrigation (CBI)</strong> runs sterile saline into the bladder through one channel of a catheter, and drains it through another (<a href="#fig-cbi">{{ref:cbi}}</a>). The flow rinses the blood out before it can clot.</p>
<p>The idea is simple. The danger is also simple: <strong>if fluid keeps going in and nothing comes out, the bladder stretches, hurts, bleeds more, and can tear.</strong> Your main job is to watch the outflow.</p>{{fig:cbi}}''',
 "bladder irrigation", '''<p><strong>You need an order.</strong> It should name the solution, what rate or colour to aim for, and when to call. The fluid goes past the opening of the urethra, through a catheter, so this is part of a controlled act. RNs do this in most hospitals. An RPN may, if the client is stable and the employer's policy allows it (CNO, {y:rpn}, {y:scope}).</p>
<p><strong>Inserting the three-way catheter, changing it, and irrigating by hand</strong> need an order, and extra training under most policies. After urological surgery, nurses do not change or take out the catheter unless the surgeon says so (Agency for Clinical Innovation, 2026b).</p>''',
 ["The order, and the rate or colour goal", "Bags of sterile 0.9% saline for irrigation, 2 to 3 L each, at room temperature", "Irrigation set with a Y connector, drip chamber and roller clamp", "IV pole", "Drainage bag of 4 L or more", "Large measuring jug", "Antiseptic swabs, sterile cap, clean and sterile gloves, gown and eye protection", "Labels, securement device, absorbent pads", "Intake and output record for irrigation", "Nearby: sterile tray and a 50 to 60 mL catheter-tip syringe"]) + '''
<h2 id="{ID}-evidence">How the system works</h2>
<p>A three-way catheter is wide, 18 Fr or larger, with a 30 mL balloon (Table 9.13 in Section 9.5). The wide channel lets small clots pass. After prostate surgery, the surgeon may pull the balloon gently against the bladder neck to press on the bleeding area, and tape the catheter to the thigh. Do not undo that pull without an order.</p>
''' + box("safety", "Saline only, gravity only", '''<p><strong>Use sterile 0.9% saline</strong>, unless the order says otherwise. Water or glycine can pass into the blood through open vessels. That thins the sodium and overloads the body. It is called <strong>transurethral resection (TUR) syndrome</strong>, and is now rare because most surgeons use saline. It can begin during surgery or in the first hours after it (Hahn, 1991). Signs: nausea, headache, confusion, restlessness, vision changes, a slow pulse, and blood pressure that goes up and then down. Call at once.</p>
<p><strong>Let the bag run in by gravity.</strong> An infusion pump can keep pushing when the drain is blocked. Never use one unless your agency has a pump and a policy made for bladder irrigation. <strong>Label the bag and the line “bladder irrigation”</strong>, and keep them away from the IV lines, so that nobody connects them to a vein.</p>''') + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 20.25 Steps for continuous bladder irrigation (★ critical step)", [
 (False, "Do the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Check the order, allergies and the type of surgery. Explain that the bladder may feel full or crampy. Offer pain medicine.", "Wrong fluid or rate can harm. Cramps are common, and easier to prevent than to stop.", ACIC),
 (True, "<strong>Check that the catheter is draining now.</strong> Look at colour and clots, and feel above the pubic bone. Do not start if it is not draining.", "Fluid going into a blocked bladder makes everything worse.", ACIC),
 (False, "Empty the drainage bag and write down the amount. <strong>This is your starting point at zero.</strong>", "You cannot work out the urine later without a clear start.", ACIC),
 (True, "Check the bag: sterile 0.9% saline, clear, in date. Number it, label it “bladder irrigation”, and write the time.", "Numbered bags make the total in easy to prove.", WA),
 (False, "Close the clamps. Spike the bags without touching the spike. Hang them above the client's bladder. Half fill the chamber, run saline through the tubing, and close the clamp.", "Air in the bladder causes cramps. A closed clamp stops a rush of fluid.", ACIC),
 (False, "Clean hands, sterile gloves. <strong>Scrub the irrigation port</strong> with antiseptic, let it dry, and connect the tubing. Never use the balloon port.", "The bladder is sterile. A clean join prevents infection.", ACIC),
 (True, "<strong>Check that the drain is open, with no kinks, and hangs below the bladder.</strong> Then open the roller clamp, and set the rate in the order.", "Out must be open before in.", ACIC + "; " + WA),
 (False, "Stay for the first minutes. Watch fluid come out. <strong>Set the rate by the colour: aim for light pink to clear</strong>, inside the limits of the order.", "The goal is thin, pale fluid with no clots. Faster than needed causes cramps and uses bags.", WA),
 (True, "Check often, every 15 minutes at first by many policies, then at least hourly: <strong>outflow, colour, clots, pain, lower belly, and how much is left in the bag.</strong>", "Most blocks happen when nobody is looking. An empty bag lets blood clot within minutes.", ACIO + "; times are agency policy"),
 (False, "Empty the drainage bag before it is three-quarters full (<a href=\"#fig-cbibag\">{{ref:cbibag}}</a>), and write it down. Start the next saline bag before the last one is empty.", "A full bag stops the drain. At 1 L an hour, a 4 L bag is full in 4 hours.", WA + "; " + STD),
 (False, "<strong>Work out the true urine output</strong> when each bag ends, or every 4 hours: total emptied − saline in.", "A low or minus number means fluid is staying inside, or the client is making too little urine.", ACIO),
 (False, "Keep the catheter secured, and clean around it (Section 9.7). Help the client move in bed and, when allowed, get up. Offer fluids if permitted.", "A moving catheter causes bleeding and cramps.", ACIO),
 (False, "Do the after-care routine (Section 1.1). Chart the rate, colour, clots, bag numbers, in, out, true urine, pain and teaching.", "The next nurse continues the same count.", ACIO),
]) + '''<p class="small">Source note: No open Ontario or Canadian procedure for continuous bladder irrigation was found in December 2026 (steps 3, 5, 8 and 10). Two Australian guides are cited instead. The Saskatchewan catheter procedure covers only irrigation by hand.</p>
{{tab:cbicolour}}
{{fig:cbibag}}
<h2 id="{ID}-calc">True urine output</h2>
{{tab:trueoutput}}
<p><strong>Example.</strong> At 0800, the drainage bag is empty. By 1200, you have emptied 1500 mL and 1350 mL, a total of 2850 mL. In the same 4 hours, 2400 mL of saline ran in.</p>
<p>2850 − 2400 = <strong>450 mL of urine</strong> in 4 hours, or about 112 mL an hour. That is fine for this client.</p>
<p>Hour-by-hour numbers are not reliable during irrigation, because the level in a hanging bag is hard to read (WA Country Health Service, 2026). Count over a full bag or a set time. If the result does not fit with how the client looks, add it up again.</p>
<h2 id="{ID}-blocked">When it stops draining</h2>
''' + box("safety", "No outflow: what to do, in order", '''<ol>
<li><strong>Close the irrigation clamp.</strong> Do this first, before you look for the cause.</li>
<li><strong>Look at the client:</strong> pain above the pubic bone, a strong urge to pass urine, a hard round belly, leaking around the catheter, sweating, pale. Take vital signs.</li>
<li><strong>Follow the tube</strong> from the client to the bag: kinks, a leg lying on it, a full bag, a closed clamp.</li>
<li><strong>Milk the drainage tubing</strong> gently if your policy allows it, to move a clot.</li>
<li><strong>Still blocked? Call.</strong> Irrigating by hand needs an order and training. If the surgery was in the last 72 hours, the surgical team must know first (Agency for Clinical Innovation, 2026b). The stitches can tear.</li>
<li>Restart only when it drains freely. Chart how much went in and came out.</li></ol>''') + '''
<p><strong>If you are ordered and trained to irrigate by hand:</strong> sterile technique, 0.9% saline, and a 50 to 60 mL catheter-tip syringe. Push gently, and let it come back. <strong>Never force it.</strong> A small syringe makes a higher pressure. Stop for strong pain, if you feel resistance, or if fluid goes in and does not return.</p>
''' + box("deeper", "Does it work?", '''<p>The evidence is thinner than you might expect. Hospitals use irrigation after prostate surgery by habit, and the best rate, the best time to stop and the best way to set the speed have had little research. In one hospital in China, nurses who used a colour card to set the speed had fewer blocked catheters and cramps than nurses who judged the colour by eye (Ma et al., 2020). It was a small study of 103 clients. Policies differ, and this section leans on two Australian guides because no Canadian one was open to read. So your own unit's order and policy decide the numbers.</p>''') + box("life", "who needs extra care", '''<ul>
<li><strong>Spinal cord injury at T6 or higher:</strong> a full bladder can set off <strong>autonomic dysreflexia</strong>: sudden very high blood pressure, pounding headache, flushed and sweating above the injury. Sit the client up, close the irrigation, clear the drain, and call an emergency (Agency for Clinical Innovation, 2026c).</li>
<li><strong>Dementia or delirium:</strong> the feeling of a full bladder may look like restlessness, or pulling on the catheter. Check the outflow before anything else.</li>
<li><strong>Heart or kidney failure:</strong> any fluid that stays in the body matters more. Weigh daily if ordered.</li>
<li><strong>Trans women and others with a prostate:</strong> ask for the name and words to use. The prostate is not removed in most gender-affirming surgery.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> no outflow, bright red thick drainage, clots that keep coming, strong pain or a hard belly, a fast pulse or falling blood pressure, confusion or other signs of TUR syndrome, or a true output of zero or less.</li>
<li><strong>The same shift:</strong> cramps not eased by medicine, leaking around the catheter, fever, or true urine under 0.5 mL/kg an hour.</li></ul>
''' + sbar("\"This is Dev on Urology. Giorgos Papadakis's bladder irrigation is blocked, and he is in a lot of pain.\"",
 "\"He had prostate surgery this morning, about 8 hours ago. The saline was running at about 500 mL an hour. The drainage was light pink until 1500.\"",
 "\"There has been no outflow for about 10 minutes. I closed the irrigation. The tubing is not kinked, and milking it did not help. His lower belly is hard, pain 9 out of 10. Pulse 112, blood pressure 158/90. Since the last count, 700 mL went in and 250 mL came out.\"",
 "\"I need you at the bedside now. Do you want me to set up for irrigation by hand? Can I give the ordered pain medicine?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2027-03-11 1200 CBI running by gravity, 0.9% saline, bag 3 of 2 L started 1130. 0800–1200: in 2400 mL, emptied 2850 mL, true urine 450 mL. Drainage light pink, 2 small clots at 0930, none since. Rate slowed at 1000 as per order (colour goal light pink). Abdomen soft, not tender. One bladder cramp 4/10 at 0930, settled after ordered medicine. Catheter secured to L thigh, meatus clean. T 37.0, P 82, R 16, BP 128/74. Taught to call for pain or fullness. ——— H. Iyer, BScN student")

BODY = skill_open('''<p>A nurse is often the person in the room when someone dies. This section has two parts. The first is comfort in the last days of life, for the client and for the family. The second is care after death.</p>
<p>The care that you give after a person dies is the last nursing care that they will ever receive. It shows respect, it helps the family to say goodbye, and it protects the people who handle the body next.</p>
<p>It is also a legal moment. Before anyone washes the body or takes out a tube, <strong>three questions need answers</strong>: Has the death been pronounced? Does the coroner need to know? Does Trillium Gift of Life Network need a call?</p>''',
 "pronouncing, certifying and care of the body", '''<p>Care of the body is not a controlled act. RNs, RPNs and support workers do it together.</p>
<ul><li><strong>Pronouncing</strong> means saying, after an assessment, that life has ended. No law limits it to one profession. A competent RN or RPN may pronounce an <strong>expected</strong> death if the employer's policy allows it (CNO, n.d.).</li>
<li><strong>Certifying</strong> means signing the medical certificate of death with the cause. A physician or nurse practitioner does this. Since July 1, 2025, an RN may do it in set cases of expected death, but <strong>not in a hospital, and not after medical assistance in dying (MAID)</strong>. An RPN may not (CNO, {y:deathcert}, n.d.).</li>
<li>Students do neither. You may help with the care, with your preceptor.</li></ul>''',
 ["The record: goals of care, faith and customs, next of kin, funeral home", "Gloves, gown and eye protection as needed", "Warm water, cloths, towels, comb, mouth care supplies", "Clean gown or the person's own clothes", "Absorbent pads, gauze, waterproof dressings, tape", "Two ID bands or tags", "Clean sheets; a body bag if policy requires it", "Valuables envelope and list, and a second staff member", "Chairs, tissues, water and time for the family"]) + '''
<h2 id="{ID}-dying">Before death: the last days of life</h2>
<p>When the goal of care is comfort, stop asking "What is the number?" and ask "Is this person comfortable?" Check with the prescriber which vital signs, blood tests and pills can stop. Make sure that an order for each likely symptom is ready before it is needed, by a route that still works when the client cannot swallow.</p>
<p><strong>What you may see.</strong> The client sleeps more, eats and drinks little, and passes little urine. Breathing changes: pauses, or deep breaths and then shallow ones (Cheyne-Stokes). The hands and feet turn cool, bluish or blotchy (Ian Anderson Program in End-of-Life Care, 2000). In dark skin, look at the nail beds and palms, and feel for the cold. Wet, noisy breathing happens in about half of people, often in the last one to two days (National Cancer Institute [NCI], 2025). None of these signs gives an exact time. Tell the family, "It could be hours or days," and call them in early.</p>
{{fig:hold_hand}}
<p><strong>What to do.</strong> Alberta's pathway asks for a check of all symptoms at least every 4 hours in a hospital or a care home (Alberta Health Services [AHS], 2019).</p>
<ul>
<li><strong>Pain:</strong> watch the face and body if the client cannot speak. A frown, guarding or moaning may be pain. It may also be a full bladder, constipation, or a need to be moved. Check for those too (AHS, 2019).</li>
<li><strong>Shortness of breath:</strong> raise the head, clear the space around the bed, and use a fan toward the face or an open window. Opioids help this feeling (AHS, 2019). Give them as ordered (Section 7.5).</li>
<li><strong>Noisy breathing:</strong> turn the client onto one side. Do not suction deeply. Tell the family that it is like snoring, and that it is unlikely to upset the client (AHS, 2019).</li>
<li><strong>Restlessness:</strong> look for a full bladder, pain or a medication effect. Keep the room calm and quiet. Call if it goes on.</li>
<li><strong>Mouth:</strong> moisten and clean it every 2 hours, and show the family how (AHS, 2019). See Section 4.4.</li>
<li><strong>Food and drink:</strong> offer it if the client wants it and can swallow. Do not force it, because it can go into the lungs. The family may fear that the client is starving. Say that the body no longer asks for food, and give them another way to care, such as moistening the lips (NCI, 2025).</li>
<li><strong>Skin:</strong> turn for comfort, about every 2 hours. Give pain medication first if turning hurts.</li>
<li><strong>Keep talking to the client</strong> (<a href="#fig-hold_hand">{{ref:hold_hand}}</a>). In a Canadian study, the brains of most unresponsive hospice clients still reacted to sound within hours of death (Blundon et al., 2020). Say who you are and what you are doing. Tell the family that they can still speak, sing or pray.</li>
</ul>
<p>Ask early about faith, customs and who should be there. Check the chart for the resuscitation decision, and for an implanted defibrillator that should be turned off (Section 19.3).</p>
<p><strong>Call the prescriber now</strong> if pain, breathlessness or distress is not settled soon after the ordered dose, if there is no order for a symptom, or if a seizure or heavy bleeding starts. Comfort care does not mean less care.</p>
<h2 id="{ID}-maid">When a client asks about medical assistance in dying</h2>
<p>Medical assistance in dying (MAID) is legal in Canada for adults who meet strict conditions. Two independent physicians or nurse practitioners must each assess the person (Department of Justice Canada, 2026). You do not decide who can have it. But a client may ask you first, perhaps at 0300, and what you say matters.</p>
<ol>
<li><strong>Stay, and listen.</strong> "Can you tell me more about what made you think of this?" The client may be asking for MAID. They may also be telling you about pain, fear, loneliness, or being a burden. Each of these needs an answer.</li>
<li><strong>Give facts, not advice.</strong> A nurse may give information about MAID that is lawful. A nurse must never encourage or pressure anyone to choose it (CNO, {y:maid}). Do not talk the client out of it, either.</li>
<li><strong>Tell the physician or nurse practitioner the same day.</strong> Chart the client's own words. In Ontario, a client or family can also call the care coordination service at any hour: 1-866-286-4023 (Government of Ontario, n.d.).</li>
<li><strong>Keep treating the symptoms.</strong> A question about MAID does not replace palliative care.</li>
<li><strong>If the client talks about ending their own life,</strong> or you are not sure what they mean, stay with them and get help now. Section 18.6 has the steps for safety.</li>
</ol>
''' + box("scope", "What an RN or RPN may and may not do in MAID", '''<p>These points are from CNO ({y:maid}).</p><ul><li><strong>You may</strong> teach, comfort the client and the family, and start an IV with an order. You may also act as an independent witness, if you meet the rules for one.</li><li><strong>You may not</strong> give the medication that causes death. Only a physician or nurse practitioner may. You also do not decide whether the client is eligible, or obtain the consent.</li><li><strong>You may object for reasons of conscience.</strong> Do not tell the client that you object, and do not judge. Tell your manager early. Keep giving all other care until another nurse takes over.</li></ul><p><strong>The law may change.</strong> A mental illness alone does not make a person eligible now. A federal bill from October 27, 2026 would keep it that way, and would allow requests to be made in advance (Department of Justice Canada, 2026). Check the current law.</p>''') + '''
<h2 id="{ID}-law">Stop and check first</h2>
{{tab:afterdeath}}
''' + table("Table 20.29 Calls after a death in Ontario", ["Call", "When", "Remember"], [
 ("Coroner", "Anyone who has reason to believe that a death was from violence, an accident, negligence or malpractice, or was sudden and unexpected, or was linked to a pregnancy, must call a coroner or the police at once (<em>Coroners Act</em>, s. 10)", "Do not wash, move or change the body until the coroner says so (s. 11). A fall or fracture that led to the death can count as an accident, even weeks later"),
 ("Coroner, special places", "The person in charge of a long-term care home reports <strong>every</strong> death (s. 10). Deaths in custody, in psychiatric facilities and in some group homes are also reported", "The coroner then decides whether to look into it"),
 ("Coroner, MAID", "The physician or nurse practitioner who gave MAID reports it (s. 10.1)", "Follow your MAID policy on tubes and lines"),
 ("Trillium Gift of Life Network", "In a designated hospital, within 1 hour of every death at age 79 or younger: 1-877-363-8456. Also before death, when your policy's triggers are met", "Trained staff speak with the family about donation. You do not bring it up. If the family asks, call"),
 ("Family, provider, spiritual care", "Right away, by the plan in the record", "Say “died”, not “passed” or “lost”. Give the news in person if you can"),
], "Sources: <em>Coroners Act</em> (1990); <em>Gift of Life Act</em> (1990); Trillium Gift of Life Network (2026b). In Quebec and other provinces, the laws and phone numbers differ.") + '''
<h3>How death is pronounced</h3>
<p>The nurse or provider confirms who the person is, and that there is no response, no breathing and no heart sound over a full minute or longer, as the policy says. The pupils are wide and do not react. The time of pronouncing is written down as the time of death. Cold skin, low blood pressure or opioids can make someone look dead, so nobody rushes this.</p>
{{tab:twopaths}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 20.31 Steps for care of the body after an expected death (★ critical step)", [
 (True, "<strong>Check that death has been pronounced</strong>, and by whom. Check if the coroner or Trillium Gift of Life Network must be called. If it may be a coroner's case, stop here.", "Washing or taking out a tube can destroy facts that the law needs, or prevent a donation.", "<em>Coroners Act</em>, s. 11; Trillium Gift of Life Network (2026b)"),
 (False, "<strong>Ask the family</strong> what matters now: time alone, prayer, who may touch the body, washing, clothing, what must stay on. Offer them a part in the care.", "Only the family knows their customs. Doing this once, and well, stays with them for life.", HUK),
 (False, "Do the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Two staff. Close the door. Use the person's name, and speak to them as you work.", "Respect does not end with death. It also helps you.", HUK),
 (True, "Use <strong>the same precautions as in life</strong>, with gloves for all contact. Add gown and eye protection if fluids may splash.", "Germs can still spread. Moving the body can push out air and fluid.", "PHAC (2013); Government of Nunavut (n.d.); " + HUK + "; Section 2.3"),
 (False, "Within 2 to 4 hours of the death, and sooner if you can: lay the body flat, arms at the sides, limbs straight, with <strong>one pillow under the head</strong>.", "Stiffness (rigor mortis) starts in a few hours. The pillow stops blood from darkening the face.", HUK),
 (False, "Close the eyes: light pressure for 30 seconds. If they will not stay closed, leave them. No tape.", "Tape and strong pressure mark the skin, and can harm eyes that may be donated.", HUK),
 (False, "Clean the mouth. <strong>Put clean dentures in</strong> soon. Support the chin with a small rolled towel. Do not tie the jaw.", "Dentures keep the shape of the face, and are hard to fit later. A tie leaves marks.", HUK),
 (False, "If policy allows, remove tubes, lines and drains, and cover the sites with gauze and a waterproof dressing.", "Sites can leak for hours.", HUK + "; " + POL),
 (True, "<strong>Look for an implant.</strong> Leave it in, and write it on the form.", "The people who receive the body need to know about it.", HUK + "; " + POL),
 (True, "If it is a defibrillator, have trained staff turn it off before the body is moved.", "A defibrillator that is still on can give a shock to the people who handle the body.", "CorHealth Ontario (2017)"),
 (False, "Wash what needs washing, with the family's customs in mind. Put a clean pad under the hips. Comb the hair. <strong>Do not shave.</strong>", "The bladder and bowel may empty. Shaving a warm face leaves brown marks.", HUK),
 (False, "Jewellery and belongings: <strong>two staff list them together</strong>. Say “yellow metal ring”, not “gold ring”. Ask the family what stays on, and tape it lightly. Get a signature.", "Lost rings hurt families, and cause complaints. You cannot know that it is gold.", HUK + "; the wording is standard practice"),
 (True, "<strong>Check the ID band and put on a second one</strong>, by policy: wrist or ankle. Name, date of birth, record number, date and time of death. Write down infections and implants.", "From now on, the body depends on the label. A mix-up cannot be put right.", "Trillium Gift of Life Network (2026a) (for a tissue donor); " + HUK + "; " + POL),
 (False, "Dress the body, or use a clean gown. Draw the sheet up to the shoulders. Make the room calm: clean bed, low light, chairs. Tell the family what they will see, and stay near.", "The family may remember this picture more than any other.", HUK),
 (False, "When the family is ready, cover the body fully with a sheet. Use a body bag if fluid leaks or policy requires it. Go with the body, or hand over to the next person with the form.", "The body must never be uncovered in a hallway. The handover keeps the chain of identity.", HUK),
 (False, "Do the after-care routine (Section 1.1). Chart. Tell the team, and the other clients if they ask. <strong>Take a few minutes for yourself and your colleagues.</strong>", "Grief is normal for nurses too.", "Zheng et al. (2018)"),
]) + '''
<p class="small">Source note: No open Ontario or Canadian nursing procedure for care of the body was found in December 2026. A United Kingdom guide (Hospice UK, 2025) is cited for putting on a second ID band (step 14) and for removing tubes and covering the sites (step 9).</p>
''' + box("safety", "Infection, radiation and cooling", '''<ul>
<li>Precautions stay the same after death. Write them on the form, so that the morgue and funeral home know.</li>
<li>For some rare infections, such as viral hemorrhagic fever, do not wash the body. Call infection control before you do anything.</li>
<li>If the person had radioactive treatment, call the radiation safety officer before you touch the body.</li>
<li>The body should be cooled within about 4 to 6 hours, so agree on a time with the family early (Hospice UK, 2025).</li></ul>''') + '''
<h2 id="{ID}-faith">Faith, culture and family wishes</h2>
<p>People of the same faith do not all want the same thing. <strong>Use this table to know what to ask, not what to assume.</strong></p>
''' + table("Table 20.32 Examples of customs to ask about", ["Community", "Some families may want", "Ask"], [
 ("First Nations, Inuit and Métis", "An Elder, prayer, or a smudge of the body. A large gathering. Chosen relatives who wash the body. Medicine pouches and other sacred items left where they are. Each Nation and family has its own ways, and many families are also Christian", "“Who should be here? Is there a ceremony, and what do you need from us? May I move this?”"),
 ("Jewish", "Someone to stay with the body until the burial. Washing by members of the burial society. A burial within a day or two, and no cremation. No autopsy unless the law requires it", "“Should we call your rabbi or burial society before we do anything?”"),
 ("Muslim", "Ritual washing, often by people of the same gender. The body kept covered. A burial as soon as possible. No autopsy unless it is needed", "“May we touch the body with gloves? Who will do the washing?”"),
 ("Hindu", "Chanting or hymns, a few drops of holy water in the mouth, paste or ash on the forehead, perhaps the body facing south. The certificate signed quickly, so that the family can take the body home", "“Is there anything that we must not take off?”"),
 ("Sikh", "The five articles of faith left on the body, and hair that is never cut or shaved. Prayer and hymns. Family washing and dressing. A cremation soon", "“Is there anything that must stay on? May I touch the turban?”"),
 ("Buddhist", "Quiet. The body left still for as long as possible, often until a priest or teacher has come. Family washing and wrapping", "“How long should we leave the body at rest?”"),
 ("Christian and others", "Prayer or a blessing, a cross or rosary. Many people have customs but no religion", "“Is there someone that you would like us to call?”"),
], "Sources: Alberta Health Services (2015), and common practice in Canadian hospitals. Spiritual care staff and the family are the best source.") + '''
<p>In Ontario, the duty to accommodate creed includes ceremony. Smudging at the time of a death in a hospital is one example of something that cannot wait, and organizations are asked to plan for it (Ontario Human Rights Commission, 2015). Find out today how your unit does this: who opens the room, and who manages the fire alarm.</p>
''' + box("canada", "ceremony is care, not an extra", '''<p>Colonization and residential schools did great harm to First Nations, Inuit and Métis ceremony, and they still shape how families see a hospital. The Canadian Partnership Against Cancer (2022) asks hospitals to change their policies to make room for ceremony, and for care of the body that fits the culture. At the bedside, this means:</p>
<ul><li><strong>Offer first.</strong> Do not wait for the family to ask: “Some families want a smudge or an Elder. Would that help?” Ask for the Indigenous patient navigator or liaison, if your agency has one.</li>
<li><strong>Do not wash, undress or move the body</strong> until you know who will do it.</li>
<li><strong>Do not touch a medicine bundle, pouch, pipe or feather</strong> without permission. Never put it in the valuables envelope on your own.</li>
<li><strong>Make room for many people.</strong> A large family at the bedside is there out of duty and love. Find a bigger room before you count visitors.</li>
<li><strong>If the coroner is involved, tell the family at once</strong>, and tell the coroner's office what the family needs, and by when. The time of burial may matter.</li>
<li><strong>If the death is far from home</strong>, ask early who will arrange and pay for the trip back, and call the social worker.</li></ul>''') + '''
<p>Families may also care for their own dead. In Ontario, a family may wash, dress and transport the body themselves once the paperwork is complete. The Bereavement Authority of Ontario (n.d.) explains how. Never say that only a funeral home can do it.</p>
''' + box("life", "children, babies and different settings", '''<ul>
<li><strong>Death of a baby or stillbirth:</strong> use the baby's name. Offer time, and offer more than once: holding, washing, dressing, photographs, hand and foot prints. Do not press. Cooling cots give families more time. The parent who gave birth also needs the care in Section 20.3 (Hendson &amp; Davies, 2018). A stillbirth has its own certificate.</li>
<li><strong>Death of a child:</strong> parents may want to carry the child, or lie beside them. Brothers and sisters can be there if they wish, with honest words: “He died. His body does not work any more.”</li>
<li><strong>At home:</strong> with a plan for an expected death, the family calls the nurse or provider, not 911. In Ontario, the plan is called EDITH, Expected Death in the Home (Ontario Health atHome, 2025).</li>
<li><strong>Long-term care:</strong> the home calls the coroner's office. Many homes have an honour walk. Tell the other residents, because they notice.</li>
<li><strong>Gender:</strong> keep the person's own name, pronouns, clothes and hair, even if the papers or a relative say something else.</li></ul>''') + box("judge", "Your own grief", '''<p>A review of studies found that nurses cope with a client's death through their own beliefs and experience, and also through support from outside: talking with colleagues, debriefing and good training (Zheng et al., 2018). Your first death may be hard, or you may feel nothing at first. Both are normal.</p>
<p>Tell your preceptor that it is your first. Ask for five minutes. Talk to someone on the same day. If you cannot sleep, or the pictures keep coming back, call your school's counselling service or your employee assistance program.</p>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> an unexpected death (start the emergency response unless there is a valid order not to), a death that may be a coroner's case, a missing ID band, or an implant or infection that nobody has written down.</li>
<li><strong>Before you leave:</strong> missing valuables, a conflict in the family, or wishes that you could not meet.</li></ul>
''' + sbar("\"This is Maya on 5 West. I'm calling about Mr. Arthur MacIsaac in Bed 12, who died at 1410. I'm not sure if this is a coroner's case.\"",
 "\"He was 78, with advanced heart failure and a comfort care plan. The death was expected. But he broke his hip in a fall here 9 days ago.\"",
 "\"I have not washed him, and I have left the IV and catheter in place. Dr. Wong pronounced him. The family is at the bedside.\"",
 "\"Could you or Dr. Wong call the coroner before we go on? I'll tell the family why we are waiting. I will also call Trillium Gift of Life now, because it has to be done within the hour.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-11-19 0640 Expected death pronounced at 0612 by L. Trudeau, RN. Wife and two sons present. Dr. Bhatt called 0618, will certify. Not a coroner's case per Dr. Bhatt. Trillium Gift of Life Network called 0625, ref. no. recorded, not eligible. Sons helped to wash and dress him in own shirt, as he wished. IV and catheter removed, sites dressed. Dentures in. Yellow metal ring left on L hand at wife's request, taped; watch and glasses given to wife, list signed (with P. Nowak, RPN). Pacemaker noted on form. ID bands on L wrist and R ankle. Moved to morgue 0930, covered, with porter. ——— E. Hussein, BScN student")
