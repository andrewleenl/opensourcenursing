from lib import steps, box, table, doc, sbar, skill_open

CHEST = skill_open('''<p>The <strong>pleural space</strong> is the thin gap between the lung and the chest wall. It is sealed, and the pressure in it is lower than in the air around us. That holds the lung open. If air (a <strong>pneumothorax</strong>; <a href="#fig-pneumo">{{ref:pneumo}}</a>), blood (a <strong>hemothorax</strong>) or fluid (a <strong>pleural effusion</strong>) gets in, the lung cannot fill. A <strong>chest tube</strong> lets it out (<a href="#fig-ctplace">{{ref:ctplace}}</a>). A <strong>drainage system</strong> collects it, and a <strong>water seal</strong> stops air from going back (<a href="#fig-chambers">{{ref:chambers}}</a>).</p>
<p>The nurse does not put the tube in. The nurse is the person who notices first when something goes wrong.</p>{{fig:pneumo}}''',
"monitoring needs no order, but changes do",
'''<ul>
<li>Watching, measuring and recording are <strong>not controlled acts</strong>. RNs and RPNs may do them.</li>
<li>An <strong>order</strong> is needed for the amount of suction or for no suction, for clamping, for flushing, and for removing the tube. Physicians, nurse practitioners and specially trained staff remove chest tubes.</li>
<li>A client with a new chest tube, an air leak or bleeding is not stable. An RPN shares this client with the RN, under agency policy.</li>
<li>Some clients go home with a small tube and a one-way valve or bottles. A nurse in the community follows the care plan and the maker's steps.</li>
</ul>''',
["The drainage unit, upright on its stand or hung on the bed frame", "<strong>At the bedside and on every trip:</strong> a bottle of sterile water, two padded (non-toothed) clamps, sterile gauze, petrolatum gauze if your agency uses it, and waterproof tape", "Suction, only if it is ordered", "Pulse oximeter, stethoscope and vital signs equipment", "Gloves, and a mask and eye protection for splashes", "Marker, flow sheet, and a pillow to splint the chest"]) + '''
{{fig:ctplace}}
<h2 id="{ID}-unit">How the unit works</h2>
{{fig:chambers}}
{{fig:ctunit}}
<p>Newer units use a dial and a spring instead of water to set the suction (dry suction; <a href="#fig-ctunit">{{ref:ctunit}}</a>). Some use a valve instead of a water seal, and electronic units show the air leak as a number. Learn the one on your unit. In every type, <strong>the order sets the suction, through the water level or the dial. The wall gauge does not.</strong> A common order for adults is −20 cmH₂O (Doyle &amp; McCutcheon, 2015). The British Thoracic Society says that suction is not needed as a routine, and that it must be prescribed (Asciak et al., 2023). If suction is off, the suction port must stay <strong>open to the air</strong>.</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 16.17 Monitoring a chest drainage system (★ critical step)", [
 (False, "Start with the client: breathing rate and effort, SpO₂, pulse, blood pressure, pain, breath sounds on both sides, and the position of the trachea.", "The client may show trouble before the box does.", "London Health Sciences Centre (2023); Doyle &amp; McCutcheon (2015); Ernstmeyer &amp; Christman (2023a)"),
 (False, "Do the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Check the order: suction or water seal, limits for drainage, and activity.", "You cannot tell what is wrong until you know what was ordered.", "CNO ({y:scope})"),
 (False, "Check the bedside supplies: sterile water, two padded clamps, gauze and tape.", "In an emergency the first minute counts.", "London Health Sciences Centre (2023); Doyle &amp; McCutcheon (2015)"),
 (False, "Look at the site. Is the dressing dry and sealed, the stitch in place and the depth mark unchanged (<a href=\"#fig-ctsite\">{{ref:ctsite}}</a>)? Press gently around it for a crackling feeling.", "Crackling means air under the skin (<strong>subcutaneous emphysema</strong>). Holes of the tube outside the skin let air in.", "Asciak et al. (2023); McGill University Health Centre (2025), for crackling; Sydney Children's Hospitals Network (2025); Doyle &amp; McCutcheon (2015), for the depth mark"),
 (True, "Follow the tubing from the chest to the unit. Every connection is tight and secured. No kinks, no clamps, no hanging loops, nobody lying on it.", "Fluid in a low loop, or a kink, blocks the drain.", "Asciak et al. (2023); London Health Sciences Centre (2023); Sydney Children's Hospitals Network (2025); Doyle &amp; McCutcheon (2015)"),
 (True, "Keep the unit <strong>upright, and below the chest at all times</strong>.", "If it is raised, fluid runs back into the chest. If it tips over, the water seal is lost.", "Asciak et al. (2023); Doyle &amp; McCutcheon (2015)"),
 (True, "Check the water seal. The water should be at the <strong>2 cm</strong> line. Add sterile water if it is low.", "It is the one-way door. Water evaporates.", "London Health Sciences Centre (2023); Doyle &amp; McCutcheon (2015)"),
 (True, "Ask for a breath in and out, then a cough. Look for <strong>tidaling</strong> (the water moving with the breath) and <strong>bubbling</strong>.", "These show whether the tube is open and whether air is leaking (Table 16.18).", "Asciak et al. (2023); London Health Sciences Centre (2023); Doyle &amp; McCutcheon (2015)"),
 (False, "Check the suction against the order, at the unit. No suction ordered? The port is open to the air.", "A blocked port can trap air in the chest.", "London Health Sciences Centre (2023), for the order; Sydney Children's Hospitals Network (2025), for the open port"),
 (False, "Read the drainage at eye level. Mark the level, the date and the time on the unit. Note the colour, and work out the amount since the last mark.", "The change matters more than the total.", "London Health Sciences Centre (2023), for the trend; Sydney Children's Hospitals Network (2025), for eye level; Doyle &amp; McCutcheon (2015), for marking the unit"),
 (True, "Compare with the limits in Table 16.19 and in the order. Report now if one is passed.", "Bleeding, or a tube that is blocked, can kill quickly.", "Forrester (2026); London Health Sciences Centre (2023); Ernstmeyer &amp; Christman (2023a)"),
 (False, "Treat pain. Help the client to change position, breathe deeply, cough with a pillow (Section 16.1) and walk, with the unit held low.", "Pain stops deep breaths. Movement helps the lung to fill.", "McGill University Health Centre (2025); Asciak et al. (2023), for pain relief; Sydney Children's Hospitals Network (2025)"),
 (False, "Do the after-care routine. Document, and repeat on time: often every 15 minutes to 1 hour at first, then every 2 to 4 hours when stable.", "Trends show up only when the checks are regular.", "Doyle &amp; McCutcheon (2015); Ernstmeyer &amp; Christman (2023a)"),
]) + '''
<p class="small">Source note: For the open suction port (step 10) and for reading the drainage at eye level (step 11), we found no Ontario or Canadian guideline in December 2026. A guideline from a hospital network in Sydney, Australia is cited instead.</p>
{{fig:ctsite}}
{{tab:seal}}
<h2 id="{ID}-limits">How much drainage is too much?</h2>
<p>There is no single number. Policies differ, and the limit depends on why the tube is there. Write the limit from the order on your worksheet.</p>
''' + table("Table 16.19 Changes in a chest drainage system that need a call", ["What you see", "What it may mean", "What to do"], [
 ("More than 200 mL an hour, for 2 to 4 hours; or more than 1,500 mL when the tube first goes in", "Serious bleeding. These are the amounts at which surgeons think about opening the chest after an injury (Forrester, 2026). Open RN says to report 200 mL an hour for 4 hours (Ernstmeyer &amp; Christman, 2023a). <strong>Do not wait that long:</strong> call after the first such hour.", "Call now. Vital signs every few minutes. Expect blood work and perhaps surgery."),
 ("Bright red blood that flows freely, at any amount", "New bleeding", "Call now."),
 ("A pleural effusion that drains fast, with a new repeated cough or chest pain", "The lung is filling too quickly. Fluid can leak into it (re-expansion pulmonary edema).", "The British Thoracic Society says to clamp the tube promptly in this case (Asciak et al., 2023). Follow the order. Call now."),
 ("Drainage that stops suddenly", "A clot or a kink. After bleeding, blood can then build up in the chest (London Health Sciences Centre, 2023).", "Check the client, then the tubing. Call now."),
 ("New, bigger or constant bubbling", "An air leak", "Check every connection and the site. Call if it goes on."),
 ("No tidaling", "A blocked tube, or a lung that has filled again", "Breath sounds and SpO₂. Check for kinks. Call."),
 ("Cloudy, milky or foul drainage, or a fever", "Infection or a lymph leak", "Report the same shift."),
]) + '''
<h3>Do not clamp, strip or milk</h3>
<p><strong>Clamping</strong> a tube that still lets air out can cause a <strong>tension pneumothorax</strong>: trapped air pushes on the heart and the other lung, and the client can die within minutes. Do not clamp for a walk, a transfer or an X-ray. Detach the wall suction, leave the port open, and keep the unit low. A clamp is used only for a moment to change the unit or to find a leak, or when the physician orders it (Asciak et al., 2023; London Health Sciences Centre, 2023; Sydney Children's Hospitals Network, 2025).</p>
<p><strong>Stripping</strong> means squeezing the tube and sliding your fingers along it. <strong>Milking</strong> means kneading it. Both can create very high suction inside the chest, and there is no evidence of a benefit (Doyle &amp; McCutcheon, 2015). A hospital network guideline from Sydney, Australia also advises against it outside intensive care (Sydney Children's Hospitals Network, 2025). A Cochrane review found too little good research to recommend any method of clearing drains after heart surgery (Wallen et al., 2004). Keep the tubing straight instead, and call if it looks blocked.</p>
<h2 id="{ID}-emergency">Two emergencies</h2>
{{fig:ct_emerg}}
{{tab:ct_emerg}}
''' + box("safety", "disconnected, or pulled out", '''<p><strong>The tube comes apart from the unit.</strong> Put the open end of the chest tube in the bottle of sterile water, at least 2 cm under the surface. That makes a new water seal. London Health Sciences Centre (2023) also accepts a quick reconnection, if the ends are clean. Call for help. Clean the connection, and attach a new unit. Doyle and McCutcheon (2015) tell the nurse to clamp for a moment while doing this. The London centre warns that a clamp can cause a tension pneumothorax, most of all when there was an air leak. The water is the safer first move.</p>
<p><strong>The tube comes out of the chest.</strong> Cover the hole at once with your gloved hand, and call for help. Then put on a sterile dressing. <strong>Sources disagree on the tape.</strong> Open RN teaches tape on three sides (<a href="#fig-ct_emerg">{{ref:ct_emerg}}</a>), so that trapped air can get out (Ernstmeyer &amp; Christman, 2023a). The Canadian text teaches a tight seal (Doyle &amp; McCutcheon, 2015). The Sydney guideline uses three sides when the tube was draining air, and a full seal when it was draining fluid (Sydney Children's Hospitals Network, 2025). Know your agency's rule. With either one, watch for a tension pneumothorax. If the client gets worse after you seal the hole, lift an edge of the dressing to let air out, and call a code.</p>
<p><strong>Signs of a tension pneumothorax:</strong> severe and rising distress, falling SpO₂ and blood pressure, a fast pulse, no breath sounds on one side, and a trachea pushed to the other side (a late sign).</p>''') + box("rn", "read the trend, not one hour", '''<p>These points come from the critical care unit at London Health Sciences Centre (2023). Use them to decide how fast to act, and whether an RPN can keep this client.</p>
<ul>
<li><strong>Grade the air leak.</strong> The water seal has numbered columns. Record the highest column with bubbles, such as 1 of 7 or 5 of 7. A leak of 4 or more is large. Turn the suction off for a moment to look, if the client is steady and your policy allows it. A leak that grows is new trouble until you find the cause.</li>
<li><strong>Blood should slow down, hour by hour.</strong> A hemothorax that drains fast, or does not slow, may need surgery. One gush after a turn can be blood that had pooled in a pocket. If the flow goes on after that, treat it as bleeding.</li>
<li><strong>A bloody tube that stops suddenly is not good news.</strong> If a clot blocks it, blood builds up and presses on the heart, as in a tension pneumothorax. Look for falling blood pressure, a fast pulse and quiet breath sounds on that side, and call a rapid response.</li>
<li><strong>A still water seal has three causes:</strong> the lung is full again, the tube is blocked, or it is in the wrong place. A client who is comfortable, with clear breath sounds and no air leak, points to the first. A client who is worse points to the others. A chest X-ray decides.</li>
<li><strong>An end held under water must still bubble</strong> if there was a leak before. No bubbles? It may be too deep. Lift it, but keep it at least 2 cm under.</li>
</ul>''') + box("life", "chest drains at every age", '''<ul>
<li><strong>Children:</strong> limits go by weight, not by a fixed number. One children's hospital tells nurses to call for more than 5 mL/kg in 1 hour, or more than 3 mL/kg an hour for 3 hours (Royal Children's Hospital Melbourne, 2022). Use a doll to explain, and keep the unit out of reach and out of the crib.</li>
<li><strong>Older adults:</strong> blood pressure drops sooner with bleeding or with fast drainage. Tubing is a fall hazard. Walk with two people at first.</li>
<li><strong>At home:</strong> a client with a small drain needs a phone number for day and night, spare dressings, and a plan for a tube that falls out: cover it and call 911.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p><strong>Call the rapid response team or a code</strong> for signs of a tension pneumothorax, heavy bleeding, or a tube that has come out with trouble breathing. <strong>Call the prescriber now</strong> for anything in the first six rows of Table 16.19, for new crackling under the skin, or for an SpO₂ below the target.</p>
''' + sbar("\"This is Jiho, RN on thoracic surgery. Mrs. Philippa Garrow in bed 7 is bleeding into her chest drain. I need you here now.\"",
"\"She had part of her right lung removed this morning. The tube is on −20 suction. Drainage was 60 to 80 mL an hour until 1400.\"",
"\"In the last hour she drained 260 mL of bright red blood. Her blood pressure is 96 over 58. It was 128 over 74. Her pulse is 118, and her SpO₂ is 92% on 3 litres. There is tidaling and no air leak. The tubing is clear.\"",
"\"I've called the rapid response team. Please come to the bedside. Do you want a blood count, cross-match and a chest X-ray now?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1600 Right chest tube to water-seal unit at −20 cmH₂O suction as ordered. Resp 18, easy. SpO₂ 95% on room air. Breath sounds quieter at right base, clear elsewhere. Pain 3/10. Dressing dry and intact, depth mark 14 cm, no crackling under skin. Connections secured, no loops. Water seal at 2 cm, tidaling with breaths, small bubbles with cough only (1 of 7). Drainage 40 mL since 1200, pale pink; total 320 mL, level marked. Unit upright on floor stand. Sterile water, 2 clamps, gauze and tape at bedside. Walked 30 m with unit below waist, off suction, port open. ——— J. Seo, RN")

SPUTUM = skill_open('''<p><strong>Sputum</strong> is mucus from the lungs. It is not saliva from the mouth or drip from the nose. A laboratory looks for the germ that causes an infection, and tests which antibiotics work. The common tests are <strong>culture and sensitivity</strong> for bacteria, and <strong>acid-fast bacilli (AFB)</strong> smear and culture for tuberculosis (TB).</p>
<p>The quality of the sample decides the quality of the answer. A cup of saliva can lead to the wrong antibiotic, or to no answer at all. Under the microscope, many pus cells suggest that the sample came from the lungs (<a href="#fig-gram">{{ref:gram}}</a>). Many flat cells from the lining of the mouth suggest saliva.</p>
{{fig:gram}}''',
"no controlled act when the client coughs it up",
'''<ul>
<li>Collecting sputum that a client coughs up is <strong>not a controlled act</strong>. The test itself needs an order. RNs and RPNs may collect it.</li>
<li><strong>Sputum by suction</strong> is a controlled act, through the nose or through a tracheostomy (Sections 16.5 and 16.7).</li>
<li><strong>Induced sputum</strong>, with an inhaled salt-water mist, needs an order, because the mist is a substance given by inhalation. Specially trained staff do it in an airborne infection isolation room.</li>
</ul>''',
["Order and requisition, filled in with the test, the site and current antibiotics", "The right sterile container: a screw-cap specimen jar, or the tuberculosis kit from the public health laboratory", "Labels, biohazard bag, and tissues", "Gloves, medical mask and eye protection; <strong>an N95 respirator if TB is possible</strong>", "Water and a cup for a mouth rinse (bacterial culture only)", "Pillow to splint an incision"]) + '''
<h2 id="{ID}-tb">Bacteria or TB: the rules differ</h2>
''' + table("Table 16.21 Sputum for a bacterial culture and for tuberculosis", ["Question", "Bacterial culture", "Tuberculosis (AFB)"], [
 ("When?", "Early morning is best, before food. Collect <strong>before the first dose of antibiotic</strong> if that does not delay treatment.", "Early morning is best. Before TB treatment starts."),
 ("How many?", "Usually one", "<strong>Three.</strong> On the same day at least 1 hour apart, or on three mornings in a row"),
 ("How much?", "Follow the laboratory guide", "<strong>5 to 10 mL each.</strong> Several coughs may go into one jar, but do not mix the three samples."),
 ("Rinse the mouth?", "<strong>Yes, with water.</strong> Take out dentures. No mouthwash, because it can kill the bacteria.", "<strong>Not with tap water.</strong> It can hold harmless germs from the same family as TB and give a false positive."),
 ("Where, and what to wear?", "Privacy. Mask and eye protection within reach of the cough", "<strong>Airborne precautions:</strong> isolation room with the door closed, and a fit-tested N95 for staff"),
 ("Storage", "Send it at once. If there is a delay, follow the laboratory guide; most want it in a fridge.", "Keep it at 2 to 8 °C if it will wait for more than 1 hour."),
], "Sources: Behr et al. (2022); MyHealth.Alberta.ca (2024c); PIDAC (2025b); Public Health Ontario [PHO] (2026).") + '''
<p>Sources do not fully agree on the timing for TB. The <em>Canadian Tuberculosis Standards</em> strongly recommend three samples on the <strong>same day</strong>, at least 1 hour apart, because people do not have to come back (Behr et al., 2022). The Ontario laboratory accepts that, and calls three mornings in a row the best choice (PHO, 2026). Follow your order.</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 16.22 Collecting a sputum specimen by coughing (★ critical step)", [
 (False, "Read the order.", "It tells you which test the specimen is for.", "PIDAC (2025b)"),
 (True, "<strong>Could this be TB?</strong> Think of a cough that has lasted for weeks, weight loss, fever, night sweats, blood in the sputum, or close contact with TB.", "Each of these is a reason to think of TB.", "PIDAC (2025b)"),
 (True, "If yes, start airborne precautions before you collect.", "One cough can spread TB through the air to everyone in the room.", "PIDAC (2025b)"),
 (False, "Do the before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "Explain the evening before: no food or mouthwash first thing, and sputum, not spit.", "Mucus pools overnight, so the first cough of the day brings up the most.", "MyHealth.Alberta.ca (2024c); PHO (2026)"),
 (False, "Check the container: the right type, sterile, not expired, and not cracked. Do not touch the inside of the jar or lid.", "Germs from your hands will grow too.", "Standard nursing practice"),
 (True, "Put on gloves and the right mask. Stand to the side of the cough. Leave the room for TB if the client can manage alone.", "Gloves do not protect you from what you breathe in.", "PIDAC (2025b)"),
 (True, "Rinse or no rinse? <strong>Culture:</strong> dentures out, rinse with water, spit it out. <strong>TB:</strong> no tap water.", "Food and mouth germs spoil a culture. Tap water can give a false positive for TB.", "MyHealth.Alberta.ca (2024c); PHO (2026)"),
 (False, "Sit the client up. Support any incision. Ask for two or three slow, deep breaths, then a deep cough from the chest.", "It moves mucus from the lungs to the mouth.", "MyHealth.Alberta.ca (2024c)"),
 (False, "The client spits straight into the jar, without touching the rim, and repeats until there is enough.", "Sputum that sits in the mouth mixes with saliva.", "Standard nursing practice"),
 (False, "<strong>Look at it</strong> (<a href=\"#fig-sputum\">{{ref:sputum}}</a>). Thick, or with streaks of colour? Send it. Thin, clear and foamy? That is saliva. Try again.", "A laboratory may reject saliva. A wrong result can mislead treatment.", "PHO (2026)"),
 (False, "Close the lid tightly. Wipe the outside if it is soiled. Take off your gloves and clean your hands.", "Leaks put porters and laboratory staff at risk.", "Standard nursing practice"),
 (True, "Label the <strong>jar, not the lid</strong>, in front of the client. Check it against the band and the requisition (Chapter 11). Add the time, and “induced” if it was.", "A sample with the wrong name treats the wrong person.", "PHO (2026)"),
 (False, "Put it in a biohazard bag, with the requisition in the outside pocket. Send it now, or store it as the laboratory says.", "Germs go on growing, or die, while the sample waits.", "PHO (2026); agency policy"),
 (False, "Offer mouth care. Do the after-care routine. Document, and tell the team when the antibiotic can start.", "The first dose is often waiting for this sample.", "Standard nursing practice"),
]) + '''
{{fig:sputum}}
<p><strong>If the client cannot bring anything up:</strong> try again after fluids, a hot drink, a walk, a nebulizer that is already ordered, or huffing (Section 16.1). Then tell the prescriber. Do not send saliva to tick the box. From a tracheostomy, collect by suction into a sterile trap between the catheter and the tubing. Ask for sputum early: antibiotics can turn a culture negative. But <strong>do not hold the first antibiotic dose</strong> for a very sick client while you wait for a cough.</p>
''' + box("life", "sputum at every age", '''<ul>
<li><strong>Young children</strong> swallow their sputum. For TB, the team may collect stomach fluid early in the morning, or induce sputum (Behr et al., 2022). Do not ask a toddler to fill a jar.</li>
<li><strong>Older adults:</strong> a dry mouth and a weak cough make it hard. Plan it after fluids and mouth care the evening before. Confusion may be the only sign of pneumonia.</li>
<li><strong>Stigma and language:</strong> TB affects people of every background. It is linked to crowded housing and to unfair access to care. Use a trained interpreter. Explain the mask as a rule for the room, not a judgment of the person.</li>
<li><strong>First Nations, Inuit and Métis clients:</strong> from the 1930s to the 1960s, many people with TB were sent far from home to a sanatorium, for long periods. Some never came back, and some families were never told where they were buried (Dunn et al., 2022). An isolation room can bring that history into the present. Say why the room is needed, how long it may last, and what ends it. Ask who should be told and who should visit, and make that happen.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report at once: more than a few streaks of blood, any client with possible TB who is not in an isolation room, or worse breathing after the cough. A positive TB smear goes to the prescriber and to infection prevention and control the same hour. TB is reportable to public health in Ontario. Report the same shift: no sample after several tries, or an antibiotic that was started before the sample.</p>
''' + sbar("\"This is Lucian, RPN on the medical unit. I think Mr. Emeka Ilo in bed 15 could have TB, and he is in a four-bed room.\"",
"\"He came in last night with pneumonia. There is an order for a sputum culture.\"",
"\"He told me that he has been coughing for six weeks, with night sweats, and that he has lost 7 kilograms. His sputum has streaks of blood. I have put a medical mask on him, and I closed the curtain.\"",
"\"I need an airborne isolation room now, and I've called infection control. Can you order three AFB samples as well as the culture? I have not collected anything yet.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("0650 Sputum for culture and sensitivity collected before first antibiotic dose. Dentures out, mouth rinsed with water. After 3 deep breaths and cough with pillow support, client produced about 5 mL of thick, rust-coloured sputum, not foamy. Container labelled at bedside, matched with band and requisition. To laboratory with porter at 0700. SpO₂ 93% on 2 L/min after cough, resp 20. No TB risk factors on screening. Antibiotic nurse informed; first dose given 0710. ——— L. Marchetti, RPN")
