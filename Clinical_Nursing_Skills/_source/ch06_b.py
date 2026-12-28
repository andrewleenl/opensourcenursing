from lib import steps, box, table, doc, sbar, skill_open

TMU = "Lapum &amp; Hughes (2024)"
ORN = "Ernstmeyer &amp; Christman (2023)"
STD = "Standard nursing practice"
SCOPE = "<p>Physical assessment is not a controlled act and needs no order. RNs and RPNs both do it. "

TECH = skill_open(
 '<p>There are four basic techniques. <strong>Inspection</strong> is looking. <strong>Palpation</strong> is touching to feel. <strong>Percussion</strong> is tapping to hear whether air, fluid or solid tissue lies underneath. <strong>Auscultation</strong> is listening with a stethoscope. Every assessment in this chapter uses them.</p>',
 "Order, authority and limits", SCOPE + "Percussion and deep palpation are mostly used by nurse practitioners and physicians. Putting a finger, hand or instrument into a body opening, such as the rectum or vagina, is a controlled act, and is not part of this chapter. Telling a client a <em>diagnosis</em> is also a controlled act. RPNs are not authorized to do it unless it is delegated to them, and RNs may do it only as part of RN prescribing (College of Nurses of Ontario [CNO], {y:scope}). You may, and should, tell clients what you <em>found</em>.</p>",
 ["Stethoscope with a diaphragm and a bell", "Alcohol or other approved wipes", "Penlight", "Watch or clock that shows seconds", "Ruler or tape measure marked in millimetres", "Gloves if you may touch body fluids, broken skin or mucous membranes", "Drape or blanket"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 6.4 Using the four techniques (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Say which part of the body you need to see and touch, and why. Ask for permission each time you move to a new part.", "Touch without warning can frighten or offend. Consent is needed for each part of an assessment.", "CNO ({y:consent}); " + TMU),
 (False, "Offer the toilet. Close the curtain, warm the room, turn on good light, and turn off the television. Raise the bed to your working height.", "Comfort and quiet give better findings. Good light shows colour and shape.", TMU),
 (True, "Clean the stethoscope: earpieces first, and the diaphragm and bell last. Do this before every client. Warm your hands.", "Stethoscopes carry microorganisms from client to client. Alcohol wipes lower the number of bacteria.", TMU + "; Napolitani et al. (2020)"),
 (False, "<strong>Inspect first.</strong> Uncover one area at a time. Look at colour (<a href=\"#fig-cyanosis\">{{ref:cyanosis}}</a> shows cyanosis in three skin tones), shape, movement, swelling, wounds and devices. Compare the right side with the left.", "Looking takes nothing away from the client and guides what you do next. A difference between the sides is a clue.", TMU),
 (False, "Shine a penlight from one side, at a low angle, to look at a lump or a neck vein.", "Light from the side makes shadows, which show raised areas.", TMU),
 (False, "<strong>Palpate.</strong> Use the back of your hand for temperature, and your fingertips for texture, swelling and pulses. Do not use your thumb for a pulse.", "The skin on the back of the hand is thin and senses heat well. Your thumb has a pulse of its own.", TMU),
 (True, "<strong>Before you press anywhere, look for a reason not to</strong> (safety box below). Ask where it hurts, and touch that area last. Watch the client's face, not your hands.", "Pressing on a calf that holds a clot can send the clot to the lungs. Pain makes muscles tighten, and the face often shows it first.", "Sutham et al. (2020); " + TMU),
 (False, "<strong>Percuss</strong>, if this is within your role. Press one finger flat on the skin, and tap it with the tip of the other middle finger, using a loose wrist (<a href=\"#fig-percussion\">{{ref:percussion}}</a>).", "Air sounds hollow. Fluid and solid tissue sound dull.", TMU),
 (False, "<strong>Auscultate.</strong> Point the earpieces toward your nose. Tap the diaphragm gently to check that you can hear through the side that you want to use.", "Your ear canals point forward. A chest piece that is turned to the wrong side is silent.", TMU),
 (False, "Place the stethoscope on bare skin, never over clothing. Press the diaphragm firmly, and rest the bell lightly (<a href=\"#fig-stethoscope\">{{ref:stethoscope}}</a>).", "Cloth rubs, and hides or copies abnormal sounds.", ORN + "; " + TMU),
 (False, "Cover the client. Tell them what you found in plain words, and ask if they have questions.", "Silence worries people.", STD),
 (True, "Complete the after-care routine (Section 1.1): bed low, call bell in reach, hands clean, stethoscope clean. Chart what you found, and report anything new or worrying now.", "Prevents falls and the spread of infection. Findings that are not shared do not help the client.", "CNO ({y:documentation})"),
]) + '''
{{fig:stethoscope}}
{{fig:percussion}}
''' + table("Table 6.5 Percussion sounds", ["Sound", "What it is like", "Where it is expected"], [
 ["Resonance", "Low and hollow", "Normal lungs"],
 ["Hyperresonance", "Louder and booming", "Lungs holding too much air. It can be normal in small children."],
 ["Tympany", "High, like a drum", "Stomach or bowel filled with gas"],
 ["Dullness", "Short, like a thud", "Liver, a full bladder, or fluid"],
 ["Flatness", "Very short and soft", "Muscle or bone"]],
 "Based on Lapum and Hughes (2024).") + '''
{{fig:cyanosis}}
''' + box("safety", "When not to press", '''<ul>
<li>Do not press on a calf that may have a clot (Sutham et al., 2020), or on an injured, rigid or very painful abdomen.</li>
<li>If you see or feel a pulsing lump in the abdomen, leave the rest of the examination to the physician or nurse practitioner (Section 6.5).</li>
<li>Never press on both carotid arteries in the neck at once. This can cut the blood flow to the brain (Ernstmeyer &amp; Christman, 2023).</li>
<li>Do not move the neck or back if there may be a spinal injury.</li>
</ul>''') + box("life", "Adapting the techniques", '''<ul>
<li><strong>Infants and toddlers:</strong> start with what needs quiet. Listen to the heart and lungs while the child is calm on a parent's lap. Leave the ears, mouth and anything painful until last (Chapter 20).</li>
<li><strong>Older children and teenagers:</strong> let younger children hold the stethoscope. Offer teenagers time alone with you.</li>
<li><strong>Pregnancy:</strong> do not leave a client flat on their back in later pregnancy. Use a side tilt.</li>
<li><strong>Older adults:</strong> allow more time. Skin tears easily, so do not drag your hand across it. Check that hearing aids and glasses are on.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report any finding that is new, that is different between the two sides without a known reason, or that does not fit with how the client says they feel. Describe it: where it is, how big, what colour, how it feels, and since when. Avoid vague words, such as "looks fine" or "seems off".</p>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-07-15 1010. Firm, round swelling over outer side of left forearm, 3 cm × 2 cm, first noted by client this morning. Skin over it purple-brown and intact; same temperature as skin nearby. Tender to light touch, pain 3/10. No similar swelling on right arm. States bumped arm on door frame last night. Dr. Stoyanov informed at 1015. ——— L. Ibekwe, RPN")

H2T = skill_open(
 '<p>A head-to-toe screening assessment is a quick check of every body system, done in the same order each time. It gives you a <strong>baseline</strong> to compare later findings with, shows you what has changed since the last shift, and tells you which system needs a closer look. It is slow at first, and gets quick with practice.</p>{{fig:first_talk}}',
 "Order, authority and assignment", SCOPE + "The nurse who does the assessment must be able to act on it. An RPN who finds that a client is becoming less stable or less predictable consults an RN, nurse practitioner or physician, or transfers the care (CNO, {y:rpn}, {y:scope}). Unregulated care providers can report what they see, but the assessment belongs to the nurse.</p>",
 ["Stethoscope and wipes", "Equipment for vital signs (Chapter 5)", "Penlight", "Watch or clock that shows seconds", "Gloves", "The client's last assessment, care plan and orders", "Pain scale that suits the client (Section 7.1)"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 6.6 Head-to-toe screening assessment of an adult (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Read the last assessment, and know what to expect: diagnosis, surgery, lines, allergies and risks.", "You cannot see a change if you do not know where the client started.", STD),
 (True, "<strong>First look.</strong> From the doorway, check that the client is awake, breathing easily and a normal colour. If not, stop here and get help (Section 19.1).", "Airway, breathing and circulation come before a routine assessment. Concern about a client always overrides the routine.", "Royal College of Physicians [RCP] (2017); " + TMU),
 (True, "<strong>Brain and mood.</strong> Ask for the client's full name, where they are, and the date. Listen to the speech (<a href=\"#fig-first_talk\">{{ref:first_talk}}</a>). Ask, \"How are you different from yesterday?\"", "New confusion can be the first sign of serious illness. It scores 3 points by itself on an early warning score, which calls for an urgent review (Section 5.11).", "RCP (2017)"),
 (False, "Ask about pain.", "Pain is easy to miss if you do not ask.", "RCP (2017)"),
 (False, "<strong>Head and neck.</strong> Look at the face for drooping, and at the pupils for size and shape. Look at the lips and the inside of the mouth. Look at the neck veins with the head of the bed at 30 to 45 degrees.", "Shows stroke signs, colour, dryness and fluid overload.", TMU),
 (True, "<strong>Chest.</strong> Count the breathing and look at the effort.", "A change in breathing is an early sign that a client is getting worse. A rate of 25 or more, or 8 or less, scores 3.", "RCP (2017)"),
 (False, "Listen to the lungs (Section 6.3) and the heart (Section 6.4). Take the vital signs.", "These show how well the lungs and heart are working.", "RCP (2017)"),
 (True, "If the client uses oxygen, trace the tubing from the client to the source, and check the flow.", "Oxygen that is turned on may not be reaching the client.", "O'Driscoll et al. (2017)"),
 (False, "<strong>Abdomen.</strong> Look, listen, then feel (Section 6.5). Ask about appetite, nausea, the last bowel movement, gas, and urine.", "Finds constipation, a full bladder, and a bowel that is not working.", ORN),
 (False, "<strong>Arms and hands.</strong> Compare the warmth, colour, radial pulses, capillary refill and grip of the two sides. Look at intravenous (IV) sites.", "Shows blood flow, strength and IV problems.", ORN),
 (False, "<strong>Legs and feet.</strong> Take off the socks. Compare the warmth, colour, foot pulses, swelling and strength of the two sides. Ask about calf pain. Do not squeeze or rub the calves.", "Shows poor blood flow, fluid overload, a possible clot, and early heel damage.", ORN + "; Sutham et al. (2020)"),
 (False, "<strong>Back and skin.</strong> Help the client to turn or sit up. Listen to the back of the chest.", "You cannot check the back while the client is lying on it.", "National Pressure Injury Advisory Panel [NPIAP] et al. (2026)"),
 (True, "Look at the sacrum, hips, heels, and the skin under every device.", "Pressure injuries start over bone and under devices. In dark skin, colour alone does not show them, so feel for heat, coolness, firmness and pain (Section 4.10).", "National Pressure Injury Advisory Panel [NPIAP] et al. (2026)"),
 (False, "<strong>Lines, tubes and devices.</strong> Follow each one from the client to its end. Check the site, the date, the flow and how it is held. Measure and mark new drainage on a dressing.", "Finds wrong connections, blockage, leaking and infection.", STD),
 (False, "<strong>Room.</strong> Complete the after-care routine (Section 1.1): bed low and locked, call bell, water if allowed, glasses, and walking aid in reach. Ask, \"Is there anything that is worrying you?\"", "Prevents falls. The last question often brings out the most important answer.", STD),
 (True, "Compare with the last assessment. Report what is new or worse now. Chart the rest before you start the next client.", "A finding helps only if someone acts on it. Late charting delays care.", "RCP (2017); CNO ({y:documentation})"),
]) + '''
{{tab:head_to_toe}}
''' + table("Table 6.8 A finding on the screen, and where to look next", ["You notice", "Do next", "Where"], [
 ["Short of breath, new cough, low oxygen reading", "Focused respiratory assessment", "Section 6.3"],
 ["New confusion, drowsiness, \"not themselves\"", "Neurological checks and a delirium screen", "Sections 6.6 and 6.9"],
 ["Face droops, speech slurs, one arm is weak", "Call for emergency help first, and note the time the client was last well. Nothing by mouth.", "Sections 6.6, 6.10 and 19.1"],
 ["Painful, cold, numb or tight limb", "Neurovascular assessment", "Section 6.7"],
 ["Swelling of one leg", "Peripheral vascular assessment. No massage.", "Section 6.8"],
 ["Skin darker, redder, warmer or firmer over a bone", "Skin assessment and a turning plan", "Section 4.10"]]) + box("judge", "Within normal limits?", '''<p>Some charts let you tick "within normal limits" or "no change". Tick it only for what you looked at yourself, and only if you know how your agency defines normal. Never copy the last nurse's assessment forward. If something was left out, such as the back of a client who could not turn, chart that it was not done, and why.</p>''') + box("life", "Screening at different ages", '''<ul>
<li><strong>Children:</strong> go in the order that the child allows, not from head to toe. Ask the parent what is different today.</li>
<li><strong>Pregnancy and after birth:</strong> add bleeding, headache, changes in vision, upper abdominal pain, and leg swelling.</li>
<li><strong>Older adults:</strong> serious illness may show only as confusion, a fall, poor appetite or tiredness. Ask about usual walking, thinking and bladder control.</li>
<li><strong>Clients with dementia or a developmental disability:</strong> ask someone who knows them well what "well" looks like.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Call for emergency help for an airway problem, severe trouble breathing, chest pain, stroke signs, a client who is hard to wake, or heavy bleeding. Report any other new finding to the charge nurse, physician or nurse practitioner, within the time your agency sets.</p>
''' + sbar("\"This is Rosalind, RN on 5 South. I am calling about Femi Olawale, date of birth March 2, 1951. He is newly confused and is breathing fast.\"",
 "\"He had bowel surgery 3 days ago. Yesterday he was oriented and walking in the hall.\"",
 "\"On my 0800 assessment he does not know where he is. His respiratory rate is 26, oxygen saturation 91% on room air, blood pressure 98/56, heart rate 112 and temperature 38.4 °C. His NEWS2 is 14. There are crackles at the right base that were not there last night.\"",
 "\"I think that he has sepsis, perhaps from his chest. I have called the rapid response team, and I have started oxygen by the directive. Please come now. Do you want blood cultures, a lactate, fluids and antibiotics?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-07-19 0750. Awake, oriented to person, place and time. Speech clear, face symmetrical. Pupils equal, 3 mm. Neck veins flat at 30 degrees. Pain 2/10 at incision. Vital signs on flow sheet. Respirations easy, 16/min. Good air entry to both bases, no added sounds. Heart sounds S1 and S2 heard, rhythm regular. Abdomen soft, not distended; passed gas at 0700, last stool 2026-07-18. Urine clear yellow, voiding on own. Hands and feet warm, pulses equal, capillary refill 2 s. Grips and foot pushes strong and equal. No leg swelling or calf pain. Sacrum and heels intact, no pain or colour change. IV left forearm: site clean, no pain, running at 75 mL/h. Bed low, call bell in reach. ——— R. Castellano, RN")

RESP = skill_open(
 '<p>A focused respiratory assessment answers two questions: is this client breathing well enough now, and is it getting better or worse? You look at the breathing, listen at set points, and compare the two lungs.</p>{{fig:lungs_back}}',
 "Order and authority", SCOPE + "Starting oxygen needs an order or a directive in every setting (Section 16.2). If a client has severe trouble breathing, call for help first and finish the assessment later.</p>",
 ["Stethoscope and wipes", "Pulse oximeter (Section 5.9)", "Watch or clock that shows seconds", "Drape or blanket", "Tissues and gloves if the client is coughing up sputum", "Mask and eye protection if your risk assessment calls for them (Section 2.3)"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 6.9 Respiratory assessment (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Look first: can the client speak in full sentences? If they can say only a few words, look exhausted or drowsy, have grey or blue lips or make a harsh noise breathing in, call for emergency help.", "These are signs of severe distress. They need treatment before a full assessment.", "Global Initiative for Asthma [GINA] (2026); " + TMU),
 (False, "Ask about shortness of breath (at rest, on activity, lying flat), cough, sputum, chest pain, smoking or vaping, and what is normal for them.", "The story guides what you look for.", ORN),
 (True, "Count the breathing for a full minute (Section 5.5). Look at the depth, the rhythm, and the work: shoulders lifting, skin pulling in between the ribs, nostrils flaring, lips pursed.", "Hard work to breathe can come before the oxygen level falls. A rate of 25 or more calls for an urgent review.", "RCP (2017); " + ORN),
 (True, "Measure the oxygen saturation (SpO₂), and note any oxygen in use. Do not rely on the number alone, above all in a client with dark skin.", "Pulse oximeters can read higher than the true level in people with darker skin. If the client looks worse than the number, believe the client.", "Health Canada (2022); Section 5.9"),
 (False, "Help the client to sit up with arms crossed in front. If they cannot sit, turn them to one side and then the other. Drape the front of the chest.", "Opens the chest and moves the shoulder blades apart.", ORN),
 (False, "Look at the chest for shape, scars, drains and equal movement. Check that the trachea is in the midline. Near a chest tube or an injury, feel gently for crackling under the skin.", "One side that moves less may not be filling with air. Crackling is trapped air. A trachea pushed to one side, with severe breathlessness, is an emergency (Section 16.8).", ORN),
 (False, "Ask the client to breathe in and out through the mouth, a little deeper than usual. Place the diaphragm firmly on bare skin. Listen to one full breath in and out at each point.", "Nose breathing adds noise. Some sounds come only at the end of the breath in, and others only on the breath out.", ORN + "; " + TMU),
 (False, "Start on the back. Go from side to side at each level, from top to bottom (<a href=\"#fig-lungs_back\">{{ref:lungs_back}}</a>). Stay off the shoulder blades and the spine.", "Comparing the same level on each side shows you a difference. Bone blocks sound.", TMU),
 (False, "Listen to the sides (<a href=\"#fig-lungs_side\">{{ref:lungs_side}}</a>), then the front (<a href=\"#fig-lungs_front\">{{ref:lungs_front}}</a>), starting above the clavicles. Ask a client with large breasts to move them aside.", "The right middle lobe can be heard only from the front and the side. Breast tissue hides sound.", TMU),
 (False, "Let the client rest, and stop if they feel dizzy. If they are short of breath or tire easily, listen to the bases first.", "Many deep breaths cause dizziness. The bases are where fluid often collects.", ORN),
 (False, "If you hear an added sound, ask the client to cough, then listen again.", "Sounds from mucus in the large airways may clear or move with a cough.", STD),
 (True, "Decide: is air getting to every part of both lungs? Compare with the last assessment. Report new or worse findings now, and complete the after-care routine (Section 1.1).", "Air entry that is absent in one part is urgent, even without any added sound. In asthma, a silent chest is a sign of a severe or life-threatening attack.", "GINA (2026); " + TMU),
]) + '''
{{fig:lungs_side}}
{{fig:lungs_front}}
<h2 id="{ID}-sounds">What you may hear</h2>
<p><strong>Normal sounds.</strong> Over most of the lung you hear <strong>vesicular</strong> sounds, which are soft, like a light wind. Near the sternum and between the shoulder blades, <strong>bronchovesicular</strong> sounds are louder. Over the trachea, <strong>bronchial</strong> sounds are loud and harsh. Loud, harsh sounds in the outer part of a lung are not normal. They can mean that the lung is filled with fluid or pus.</p>
''' + table("Table 6.10 Added lung sounds: use these words", ["Word", "What you hear", "What it may mean"], [
 ["Crackles (fine or coarse)", "Short pops, like hair rubbed between the fingers (fine) or bubbling (coarse). Usually on the breath in.", "Fluid, infection, or small airways opening"],
 ["Wheezes", "Long, high, musical. Often on the breath out.", "Narrowed airways, as in asthma"],
 ["Rhonchi", "Long and low, like snoring. May change with a cough.", "Mucus in the larger airways"],
 ["Stridor", "Harsh and high, loudest over the neck, usually on the breath in", "<strong>Upper airway is closing: emergency</strong>"],
 ["Pleural rub", "Creaking or grating, with each breath", "Inflamed lining of the lung"],
 ["Decreased or absent", "Faint or no air entry", "Collapsed lung, fluid around the lung, a blocked airway, or very shallow breathing. <strong>New absence is urgent.</strong>"]],
 "Based on Ernstmeyer and Christman (2023), Lapum and Hughes (2024) and Melbye et al. (2016). Older words such as \"rales\" and \"creps\" mean crackles.") + box("deeper", "How far can you trust the stethoscope?", '''<p>Not as far as many people think. In 34 studies of adults with acute lung disease, auscultation found 37% of cases. When abnormal sounds were heard, disease was usually present: specificity was 89% (Arts et al., 2020). So an abnormal sound is useful, and a normal chest rules out little. If the client looks unwell, believe the client.</p>
<p>Listeners also disagree. A European Respiratory Society task force set out to standardize the words (Pasterkamp et al., 2016). When 12 physicians classified recordings, they agreed fairly well on "crackles" and "wheezes", but poorly on finer details (Melbye et al., 2016). Use simple words, say where you heard the sound, and say whether it was on the breath in or out.</p>''') + box("life", "Breathing at different ages", '''<ul>
<li><strong>Infants:</strong> breathing is uneven, with short pauses, so count for a full minute (Section 5.5). Watch for grunting, flaring nostrils and ribs pulling in.</li>
<li><strong>Children:</strong> ask a young child to "blow out the candle" on your penlight. Breath sounds are louder in a thin chest. Noise from the nose can sound like a lung problem.</li>
<li><strong>Pregnancy:</strong> mild breathlessness is common in late pregnancy. Sudden breathlessness is not.</li>
<li><strong>Older adults:</strong> cough is weaker, and pneumonia may come without fever or cough. Give more rest between deep breaths.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p><strong>Call for emergency help</strong> for stridor, a silent chest or side, speaking only in words, blue or grey lips, or increasing drowsiness. <strong>Report promptly</strong> any new crackles, wheezes or decreased air entry, a breathing rate outside the client's target, an SpO₂ below the ordered target (or below 92% if none is ordered and the client has no chronic lung disease; GINA, 2026; Ernstmeyer &amp; Christman, 2023), and blood in the sputum.</p>
''' + sbar("\"This is Navid, RPN on 2 West. Beatriz Figueiredo, date of birth July 19, 1944, is more short of breath than she was an hour ago.\"",
 "\"She has heart failure. Her weight is up 2 kg since Thursday, and she missed this morning's furosemide because she was at a test.\"",
 "\"She is sitting up, breathing 28 times a minute, with SpO₂ 89% on room air. I hear new fine crackles in the lower half of both lungs at the back. Both ankles are swollen.\"",
 "\"I think that fluid is building up. Her NEWS2 is 7. I have started oxygen by the directive, and she is now at 93% on 2 L/min. I have called the rapid response team, and the RN is with me. Please come now. Should I give the furosemide that she missed?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-07-21 1420. States \"a little short of breath\" walking to bathroom, none at rest. Speaking in full sentences. Respirations 20/min, regular, no use of accessory muscles. SpO₂ 94% on room air. Good air entry to left lung. Decreased air entry at right base at the back, with coarse crackles on breath in; unchanged after cough. Cough producing thick yellow sputum. Sitting at 60 degrees, deep breathing taught and shown back. Findings reported to Dr. Nakamura at 1430. ——— N. Rahimi, RPN")

CARD = skill_open(
 '<p>You listen to the heart to learn its rate and rhythm, and to notice sounds that should not be there. Most bedside nurses do not need to name a murmur. You do need to know the normal sounds well enough to say, "This is new, and it is not normal."</p>',
 "Order and authority", SCOPE + "If a client has chest pain or collapses, call for emergency help and start your agency's chest pain directive. Do not delay to listen to the heart.</p>",
 ["Stethoscope with a diaphragm and a bell", "Wipes", "Watch or clock that shows seconds", "Drape or blanket", "Quiet room"]) + '''
{{fig:heart_location}}
<h2 id="{ID}-sounds">What makes the sounds?</h2>
<p>The "lub-dub" of the heart is the sound of valves closing (<a href="#fig-valves_s1">{{ref:valves_s1}}</a> and <a href="#fig-valves_s2">{{ref:valves_s2}}</a>). Healthy valves open in silence.</p>
<ul>
<li><strong>S1 ("lub")</strong> is the mitral and tricuspid valves closing. It marks the start of <strong>systole</strong>, when the ventricles squeeze. You hear it at the same time as you feel a carotid pulse. It is loudest at the apex (<a href="#fig-heart_location">{{ref:heart_location}}</a>).</li>
<li><strong>S2 ("dub")</strong> is the aortic and pulmonic valves closing. It marks the start of <strong>diastole</strong>, when the ventricles fill. It is loudest at the top of the heart, in the second intercostal spaces.</li>
</ul>
{{fig:valves_s1}}
{{fig:valves_s2}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 6.11 Cardiac assessment (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Ask about chest pain or pressure, shortness of breath, dizziness, fainting, a racing heart and swelling. Chest pain now: stop and get help.", "Chest pain or pressure may be a heart attack. Early treatment limits the damage to the heart.", "Canadian Red Cross (2025)"),
 (False, "Raise the head of the bed to between 30 and 45 degrees. Turn the client's head a little away from you, shine a light from the side, and look for a full neck vein (<a href=\"#fig-jvd\">{{ref:jvd}}</a>).", "Distended jugular veins at this angle can mean too much fluid, or a heart that is not pumping well.", TMU),
 (False, "Drape the client, and uncover only the part of the chest that you need. Ask a client with large breasts to lift or move the left breast.", "Keeps dignity. Sound does not travel well through breast tissue.", ORN),
 (False, "Find the <strong>angle of Louis</strong>, the ridge that you feel as your finger slides down the sternum from the notch at the top. Slide your finger sideways onto the second rib. The space below that rib is the second intercostal space. Count down from there.", "The second rib is the reliable starting point. The first rib is hidden behind the clavicle.", STD),
 (False, "With the diaphragm, listen at each of the five areas in order: aortic, pulmonic, Erb's point, tricuspid, mitral (<a href=\"#fig-heart_areas\">{{ref:heart_areas}}</a>). Remember \"<strong>A</strong>ll <strong>P</strong>eople <strong>E</strong>njoy <strong>T</strong>ime <strong>M</strong>agazine\".", "Each valve is heard best where its blood flows, which is not where the valve lies.", ORN + "; " + TMU),
 (False, "At each area, first pick out S1 and S2. If you are not sure which is which, feel one carotid pulse gently while you listen. The sound that comes with the pulse is S1. Never press on both carotids.", "Every other sound is described by where it falls between S1 and S2. Pressing on both sides can cut the blood flow to the brain.", ORN),
 (True, "At the apex, count the rate for 60 seconds and decide whether the rhythm is regular (Section 5.3). If it is irregular and this is new, report it.", "With an uneven rhythm, the apex and a full minute give the fewest errors.", "BC Guidelines (2023); Sneed &amp; Hollerbach (1992)"),
 (False, "Listen between the beats for extra sounds. Ask the client to hold their breath for a few seconds if lung sounds get in the way. Do not go past 10 seconds.", "Lung noise can cover a soft sound.", ORN),
 (False, "Repeat at each area with the bell, resting it lightly. To hear S3 or S4, help the client onto their left side, and listen at the apex.", "S3 and S4 are low sounds. This position brings the apex closer to the chest wall.", ORN),
 (False, "Check the rest of the circulation: pulses, capillary refill and edema (Section 6.8), and the lungs (Section 6.3).", "The heart, lungs and vessels are one system.", STD),
 (True, "Compare with earlier findings, report anything new, and complete the after-care routine (Section 1.1).", "A new irregular rhythm may be atrial fibrillation, which raises the risk of stroke and needs an electrocardiogram (ECG). A new murmur or extra sound needs a prompt review too.", "BC Guidelines (2023); " + ORN),
]) + '''
{{fig:heart_areas}}
{{fig:jvd}}
''' + table("Table 6.12 Extra heart sounds", ["Sound", "What you hear", "What it may mean"], [
 ["S3", "Just after S2: \"lub-dub-dah\"", "Too much fluid, as in heart failure. Can be normal in pregnancy and in healthy young adults."],
 ["S4", "Just before S1: \"ta-lub-dub\"", "A stiff ventricle, or coronary artery disease"],
 ["Murmur", "A whoosh or blowing between the sounds", "Rough blood flow, often through a valve that is narrow or leaks. Some are harmless. <strong>A new one is reported.</strong>"],
 ["Pericardial rub", "Scratching or creaking, like leather, that goes on when the client holds their breath", "Inflamed sac around the heart"]],
 "Based on Ernstmeyer and Christman (2023), and Shahmohammadi et al. (2022).") + box("deeper", "Two names for the same place?", '''<p>You will see small differences between books. Some place the tricuspid area at the fourth space, some at the fourth to fifth. Some teach you to start at the apex and work up. These differences do not matter. What matters is that you listen at every area, in the same order each time, and chart the place where you heard something: "whooshing sound between S1 and S2, loudest in the second space, right of the sternum".</p>''') + box("life", "The heart at different ages", '''<ul>
<li><strong>Infants and children:</strong> the heart beats faster, and the apex is higher and closer to the midline (Section 5.3). Many healthy children have a soft, harmless murmur, but any murmur that is not already known is reported.</li>
<li><strong>Pregnancy:</strong> blood volume rises. A soft murmur or an S3 may be normal. It is still reported if it is new.</li>
<li><strong>Older adults:</strong> irregular rhythms and valve disease are common. Ask, "Has anyone told you that you have a murmur or an irregular heartbeat?"</li>
</ul>''') + '''
<h2 id="{ID}-ecg">Recording a 12-lead ECG</h2>
<p>An electrocardiogram (ECG) is a tracing of the electrical activity of the heart. Ten electrodes give 12 views of it. For new chest pain, get help first. Then the ECG should be recorded within 10 minutes of the first contact with the client (Emergency Health Services, 2019). Reading it takes more training. Your part is a clean tracing, with every electrode in the right place, because an electrode in the wrong place changes the tracing.</p>
<ol>
<li><strong>Start with an order or a directive, and two identifiers.</strong> Enter the client's name in the machine before you record.</li>
<li><strong>Explain, and give privacy.</strong> The test does not hurt. The client's chest has to be bare, so close the curtain, and offer a gown that opens at the front. Raise the head of the bed to about 45°.</li>
<li><strong>Prepare the skin.</strong> Wipe off lotion, oil and sweat. Remove hair only where it stops an electrode from sticking. Rub each spot lightly with the pad from the kit.</li>
<li><strong>Put one electrode on each limb</strong>, just above the wrist or the ankle. If a tremor or an amputation means that you have to go higher, write that on the ECG.</li>
<li><strong>Find V1 by counting.</strong> Slide a finger down from the notch at the top of the sternum to the angle of Louis. The space beside and just below it is the second space. Count down to the fourth. Then place all six (<a href="#fig-ecg_leads">{{ref:ecg_leads}}</a>):
<ul>
<li>V1: fourth space, right edge of the sternum</li>
<li>V2: fourth space, left edge of the sternum. Count again on this side.</li>
<li>V4: fifth space, left midclavicular line</li>
<li>V3: halfway between V2 and V4</li>
<li>V5: level with V4, at the front of the armpit (anterior axillary line)</li>
<li>V6: level with V4, below the middle of the armpit (midaxillary line)</li>
</ul></li>
<li><strong>Put V4, V5 and V6 under the breast, and not on it.</strong> Ask the client to lift the breast, or lift it with the back of your hand. Never use the nipples as a guide.</li>
<li><strong>Match the letters on the wires, and not the colours.</strong> Colours differ between countries. Then cover the client.</li>
<li><strong>Record.</strong> Ask the client to lie still, relax the shoulders, and not talk. If the lines are fuzzy or wander, check the electrodes and the skin, and record again.</li>
<li><strong>Give it at once to someone who can read it.</strong> Write on it whether the client has chest pain now. Do not rely on the reading that the machine prints.</li>
<li><strong>If it looks abnormal, look at the client first:</strong> are they awake, is there a pulse, do they have chest pain or trouble breathing? Get emergency help if so.</li>
</ol>
<p class="small">Sources: NHS Borders (n.d.); WisTech Open (2023); ACT Ambulance Service (n.d.), for finding V1. If a wound or a dressing covers a spot, leave that electrode off, and write it on the ECG.</p>
{{fig:ecg_leads}}
<h2 id="{ID}-telemetry">When the client is on a heart monitor</h2>
<p>A 12-lead ECG is one moment. <strong>Telemetry</strong> shows the heart rhythm all the time, on a screen that may be far from the room. The client wears a small box with five wires. The screen does not replace you: a normal line can hide a sick client, and a frightening line can be a loose wire. The points on electrodes, alarms and trips are from an Ontario hospital policy (Huron Perth Healthcare Alliance, 2018). Follow your own agency's.</p>
<ul>
<li><strong>Place the five electrodes on clean, dry, flat skin,</strong> away from bone. Follow the picture on the monitor or its case. In most systems, two go below the collarbones, two go below the ribs, and the fifth goes on a chest position from <a href="#fig-ecg_leads">{{ref:ecg_leads}}</a>, often V1.</li>
<li><strong>Change the electrodes every day,</strong> and look at the skin under them. In a project on two hospital units, a daily change was followed by 46% fewer alarms (Cvach et al., 2013). Fewer false alarms make it easier to notice a real one.</li>
<li><strong>Check the alarms at the start of every shift.</strong> Make sure that they are on, and that the limits fit this client. Never turn them off. Find out why one keeps ringing.</li>
<li><strong>Feel the pulse yourself</strong> when you take vital signs. If it is irregular, count the apical pulse (Section 5.3).</li>
<li><strong>Tell the person who watches the screen</strong> before the client goes for a test, has a shower or changes rooms. The signal may stop outside the unit. The Ontario policy sends a portable monitor and a qualified staff member with the client, unless the order says otherwise.</li>
<li><strong>Teach the client</strong> to call for chest pain, dizziness, a racing heart or trouble breathing, and to say when a wire comes off.</li>
</ul>
<p><strong>When an alarm rings or the screen looks wrong, go to the client first.</strong> No response and no normal breathing: call a code and start CPR (Section 19.2). Awake but unwell: take vital signs, and call for urgent help. Awake and well: check the electrodes, the wires and the battery. Then ask the nurse in charge to look at the rhythm with you.</p>
<h2 id="{ID}-report">What to report</h2>
<p><strong>Call for emergency help</strong> for chest pain, fainting, a very fast or very slow heart rate with symptoms, or cool, clammy skin with low blood pressure. <strong>Report promptly</strong> a new irregular rhythm, a new murmur or extra sound, distended neck veins, or sudden weight gain with swelling.</p>
''' + sbar("\"This is Astrid, RN on 6 East, about Tomasz Wojcik, date of birth November 8, 1957. He has a new irregular heartbeat.\"",
 "\"He had a knee replacement yesterday. His rhythm was regular at 0400. He has no history of heart problems.\"",
 "\"His apical rate is 134 and irregular. Blood pressure is 108/66, SpO₂ 95% on room air. He feels fluttering, but has no chest pain and is not short of breath.\"",
 "\"I would like an ECG now and a review within 15 minutes. Should I hold his morning medications until you have seen him?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-07-24 0915. Denies chest pain, dizziness and palpitations. Neck veins flat at 45 degrees. S1 and S2 heard at all five areas. Apical rate 76/min, regular, counted for 60 s. No extra sounds or murmurs heard. Radial and foot pulses equal. No edema. ——— A. Solberg, RN")
