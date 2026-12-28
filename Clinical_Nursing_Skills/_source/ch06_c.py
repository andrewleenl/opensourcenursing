from lib import steps, box, table, doc, sbar, skill_open
from ch06_b import TMU, ORN, STD, SCOPE

COOK = "Cook et al. (2025)"

ACI = "ACI (2026)"
BOA = "British Orthopaedic Association [BOA] (2025)"
GCSW = "Teasdale (2015)"
HI = "National Institute for Health and Care Excellence [NICE] (2023b)"

ABDO = skill_open(
 '<p>An abdominal assessment looks for pain, swelling, a full bladder, and a bowel that is blocked or not moving. The questions that you ask are at least as useful as the stethoscope.</p>',
 "Order, authority and limits", SCOPE + "Percussion, deep palpation and testing for rebound pain are mostly done by nurse practitioners and physicians. Do them only if you are trained and your agency expects it. Putting a finger into the rectum is a controlled act (Chapter 10).</p>",
 ["Stethoscope and wipes, with the diaphragm warmed in your hand", "Watch or clock that shows seconds", "Tape measure and a skin marker, if you are tracking girth", "Two pillows, for the head and under the knees", "Drape or blanket"]) + '''
{{fig:quadrants}}
<h2 id="{ID}-order">Why is the order different?</h2>
<p>For the abdomen, the order is <strong>look, listen, percuss, feel</strong>. The reason usually given is that touching the bowel changes its sounds. The evidence does not support this. In a trial with 80 healthy volunteers and 100 clients, percussion and palpation did not change the number of bowel sounds (Çalış et al., 2019).</p>
<p>Keep the order anyway. It is what your agency, your exams and most texts use (Lapum &amp; Hughes, 2024). It also leaves the part that may hurt until the end, and a client in pain becomes tense and hard to examine. But if you have already touched the abdomen, you have not spoiled the assessment.</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 6.13 Abdominal assessment (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Ask about pain, nausea, vomiting, appetite, the last bowel movement, <strong>passing gas</strong>, and urine. Ask about surgery, and about pregnancy if it is possible.", "Gas, stool and eating without nausea are better signs of a working bowel than sounds.", "Massey (2012); " + ORN),
 (False, "Offer the toilet. Help the client to lie flat, if they can, with knees bent on a pillow and arms at the sides. Cover the chest and the groin.", "A full bladder is uncomfortable, and can be taken for a lump. Bent knees relax the muscles.", ORN),
 (False, "<strong>Look.</strong> Is the abdomen flat, rounded or swollen? Is it the same on both sides? Note scars, bruises, hernias, stomas, tubes and dressings. Ask, \"Does it look bigger than usual to you?\"", "The client knows their own shape.", TMU),
 (True, "Look for a pulsing lump near the middle. If you see or feel one, stop there and have the physician or nurse practitioner examine the client today. <strong>If the client also has pain in the abdomen or back, has fainted or has low blood pressure, call for emergency help.</strong>", "It may be a widened aorta (an aneurysm). With pain, fainting or low blood pressure, it may be bursting. Fewer than half of people with a burst aneurysm have a lump that anyone can feel, so finding none rules out nothing.", "Fernando et al. (2022); Lederle &amp; Simel (1999)"),
 (False, "<strong>Listen.</strong> Place the diaphragm lightly in the right lower quadrant, then move clockwise: right upper, left upper, left lower (<a href=\"#fig-quadrants\">{{ref:quadrants}}</a>). If you hear a whooshing sound in time with the pulse (a <strong>bruit</strong>), stop there and report it now.", "Sounds are heard most reliably in the right lower quadrant, where the small bowel meets the large.", ORN + "; " + TMU),
 (False, "Describe the sounds as present, increased, decreased or not heard. You do not need to count them.", "Bowel activity comes in cycles of up to an hour, so a one-minute count means little.", ORN),
 (False, "Do not chart \"absent\" after a quick listen. Listen for as long as your agency asks (often 5 minutes in each quadrant). Then look at the whole client, and report how they are.", "Silence for a few seconds is normal. A silent abdomen <em>with</em> pain, swelling or vomiting is an emergency.", TMU + "; agency policy"),
 (True, "<strong>Before you tap or press, stop and check.</strong> Do not tap or press if the abdomen is injured, very painful or looks rigid, or if you heard a bruit. Tell the physician or nurse practitioner now.", "A rigid abdomen suggests infection or bleeding inside it. A bruit suggests poor blood flow.", "Sartelli et al. (2017); " + TMU),
 (False, "Percuss only if this is within your role. Gas sounds like a drum. Fluid, stool or a full bladder sounds dull.", "Helps to tell gas from fluid.", TMU),
 (False, "<strong>Feel last.</strong> Press lightly, about 1 cm deep, with the flat of your fingers (<a href=\"#fig-organs\">{{ref:organs}}</a> shows the organs underneath). Leave any painful area until the end, and watch the client's face. <strong>If the abdomen feels rigid, like a board, stop.</strong> Keep the client nothing by mouth and call for help.", "Finds tenderness, a lump or tight muscles without causing more pain.", ORN + "; Sartelli et al. (2017)"),
 (False, "Feel above the pubic bone for a full bladder: a smooth, firm, round shape in the midline. Use a bladder scanner if you suspect one (Chapter 9).", "A full bladder can cause pain and, in older adults, confusion.", ORN),
 (False, "To track swelling, measure around the abdomen at the umbilicus. Mark the skin at the edges of the tape, and have the client in the same position each time.", "Marks make the next measurement comparable.", STD),
 (True, "Help the client to a comfortable position, complete the after-care routine (Section 1.1), compare with last time, and report changes.", "Pain, swelling, nausea, gas and stool show whether the bowel is recovering. Bowel sounds do not.", "Massey (2012)"),
]) + '''<p class="small">Source note: No Ontario or Canadian source was found in December 2026 for which signs show that the bowel is recovering after surgery (step 14). A U.S. nursing study (Massey, 2012) is cited instead.</p>
{{fig:organs}}
<h2 id="{ID}-bowel">What can bowel sounds tell you?</h2>
<p>Very little on their own, and nurses should know this. Four facts:</p>
<ul>
<li><strong>They do not show where the problem is.</strong> Sound travels across the abdomen. A sound in one quadrant may come from another (Ernstmeyer &amp; Christman, 2023).</li>
<li><strong>They do not identify the problem.</strong> Clinicians who listened to recordings correctly named normal sounds 32% of the time, a blocked bowel 22%, and a bowel that had stopped after surgery 22% (Felder et al., 2014).</li>
<li><strong>They do not show that the bowel has recovered after surgery.</strong> In a study of 66 clients, the return of bowel sounds was not related to the first passing of gas (Massey, 2012).</li>
<li><strong>No one has proved how long to listen.</strong> One Canadian text says 5 minutes in <em>each</em> quadrant before you chart "absent" (Lapum &amp; Hughes, 2024). Other texts give shorter or longer times. We found no study that supports any one of them, so follow your agency's policy.</li>
</ul>
<p>So never hold or start food only because of bowel sounds. Look at the order, and at the whole picture: pain, swelling, nausea, gas, stool, and how the client looks.</p>
''' + table("Table 6.14 Where pain may come from", ["Place", "Organs there", "Think about"], [
 ["Right upper quadrant", "Liver, gallbladder", "Gallbladder or liver disease"],
 ["Left upper quadrant", "Stomach, spleen, pancreas", "Stomach or pancreas disease. After an injury, a torn spleen."],
 ["Upper middle (epigastric)", "Stomach, pancreas", "Stomach or pancreas disease, <strong>or a heart attack</strong> (Canadian Red Cross, 2025). Ask about chest pressure and sweating (Section 6.4)."],
 ["Right lower quadrant", "Appendix, end of the small bowel, right ovary", "Appendicitis. Pain often starts around the umbilicus and moves here."],
 ["Left lower quadrant", "Last part of the colon, left ovary", "Constipation, diverticulitis"],
 ["Above the pubic bone", "Bladder, uterus", "Full bladder, bladder infection, pregnancy"]]) + box("safety", "Pain in the abdomen that should not wait", '''<p>Get help at once for sudden severe pain, a rigid abdomen, fainting, vomiting blood or black stool, pain with a possible pregnancy, or pain in a client with a fast pulse and low blood pressure. Keep the client nothing by mouth until they have been seen, because they may need surgery.</p>''') + box("deeper", "Can a hand burst an aneurysm?", '''<p>Many books say never to press on a pulsing lump, because it could burst. The evidence does not show this. A review found no report of an aneurysm that burst because someone felt it (Lederle &amp; Simel, 1999). You still leave it alone, for a better reason: measuring the aorta is not your job, and a scan is the test. Your job is to see the lump, notice how the client looks, and get the right person to the bedside.</p>''') + box("life", "The abdomen at different ages", '''<ul>
<li><strong>Infants and toddlers:</strong> a rounded abdomen is normal. Feel it while the child is sucking or on a parent's lap. Green vomit in a baby is an emergency.</li>
<li><strong>Children:</strong> put your hand over the child's own hand if they are ticklish. Ask them to point with one finger to where it hurts.</li>
<li><strong>Pregnancy:</strong> do not leave the client flat on their back. In later pregnancy, tilt them to the side.</li>
<li><strong>Older adults:</strong> serious disease may cause only mild pain and no fever. Muscles may not tighten. Take new pain seriously.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report new or worse pain, swelling, vomiting, no gas or stool when they are expected, blood, a lump, and a full bladder that the client cannot empty.</p>
''' + sbar("\"This is Declan, RPN on Surgery. Noor Bakhshi, date of birth January 17, 1968, has a swollen, painful abdomen and is vomiting.\"",
 "\"She had part of her colon removed 4 days ago. She started clear fluids yesterday.\"",
 "\"Since noon her pain has gone from 3 to 7. Her abdomen is larger and tight, and tender all over, but not rigid. She has vomited 300 mL of green fluid twice, and has not passed gas since yesterday. Heart rate is 108, blood pressure 112/70, respiratory rate 22, SpO₂ 95% on room air and temperature 37.9 °C.\"",
 "\"She is now nothing by mouth, and her IV is still running. I am worried about a blocked bowel or a leak. Can you come and see her now? Would you like an abdominal X-ray, blood work or a nasogastric tube?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-07-28 1105. Denies pain and nausea. Ate all of breakfast. Passing gas; last stool this morning, soft, brown. Abdomen rounded, same on both sides, old scar in right lower quadrant. Bowel sounds present. Soft, no tenderness or lumps on light palpation. Bladder not felt. Voided 350 mL clear yellow urine at 1030. ——— D. Dunbar, RPN")

NEURO = skill_open(
 '<p>Neurological checks (often called "neuro vitals") are a short set of tests repeated at set times: level of consciousness, pupils, limb strength and vital signs. They are used after a head injury, a fall with a blow to the head, a stroke, a seizure, brain surgery, or any time a client becomes drowsy or confused. Their purpose is to catch a <strong>change</strong> early. The <strong>Glasgow Coma Scale (GCS)</strong> is the standard way to measure level of consciousness.</p>',
 "Order and authority", SCOPE + "The frequency is set by an order or a protocol. You can always check more often if you are worried, and you should. Assess a new client together with the nurse who is handing over, so that you both score the same way.</p>",
 ["Penlight with a pupil gauge", "Neurological flow sheet, with the last results", "Equipment for vital signs (Chapter 5), and a glucose meter", "Pen, for pressure on the side of a fingertip", "Hearing aids, glasses, or an interpreter if needed"]) + '''
{{tab:gcs}}
<p><strong>After a stroke, this scale is not enough.</strong> Once you are trained, use a stroke scale too, such as the National Institutes of Health Stroke Scale (NIHSS; Heart and Stroke Foundation of Canada [HSF], 2022).</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 6.16 Neurological checks (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "<strong>Check</strong> for anything that could hide a response: another language, deafness, a breathing tube, sedation, swollen eyes, aphasia, or weakness from before.", "A low score for another reason can be taken for brain injury.", GCSW),
 (False, "<strong>Observe.</strong> Before you speak or touch, watch for eye opening, speech and movement on both sides.", "Eyes that open before any stimulus score 4.", GCSW),
 (True, "<strong>Stimulate</strong>, in order. First speak, then shout. If there is no response, touch the shoulder or shake it gently.", "Use no more force than you need.", COOK + "; " + GCSW),
 (True, "Only if there is still no response, press on the side of a fingertip with the barrel of a pen, <strong>never on the nail bed</strong>. Build up the pressure, and hold it for no more than 1 to 2 seconds. Then let go, and watch for up to 30 seconds.", "Pressing for longer does not help. A client with a brain injury can take up to 30 seconds to respond. Pressure on the nail bed can damage it.", COOK + "; " + GCSW),
 (True, "If there is still no response, squeeze the trapezius muscle, where the neck meets the shoulder, between your thumb and two fingers. <strong>Do not do this</strong> if the collarbone or upper spine may be broken. Use the same short pressure, and watch again.", "Pressure on a broken bone can do harm.", COOK + "; " + GCSW),
 (True, "The last choice is the notch above the eye, pressed in the same way. <strong>Do not press there</strong> if the face or skull may be broken, or if the client has glaucoma.", "Pressure on a broken bone or a diseased eye can do harm.", COOK + "; " + GCSW),
 (False, "<strong>Verbal.</strong> Ask for name, place and date. Score \"orientated\" only if all are right.", "Some clients can chat well and still not know where they are.", GCSW),
 (False, "<strong>Motor.</strong> Give a two-part request: \"Squeeze my fingers. Now let go.\" Or, \"Open your mouth and put out your tongue.\" Score the best arm (<a href=\"#fig-motor\">{{ref:motor}}</a> shows abnormal flexion and extension).", "Squeezing alone can be a reflex. Letting go on request is not.", GCSW),
 (True, "<strong>Rate</strong> each part by the best response that you saw. Chart all three, then the total: \"E3 V4 M6 = 13/15\". If a part cannot be tested, write NT and no total.", "The same total can mean very different things. A false 1 makes the client look worse than they are.", GCSW + "; " + HI),
 (False, "<strong>Pupils.</strong> Dim the light. Ask the client to look at a far wall. Measure the size of each pupil in millimetres, and check that they are round and equal (<a href=\"#fig-pupils\">{{ref:pupils}}</a> shows unequal pupils).", "Normal pupils are about 2 to 4 mm in bright light and 4 to 8 mm in dim light (<a href=\"#fig-pupil_size\">{{ref:pupil_size}}</a>).", TMU),
 (True, "Bring the light in from the side of one eye for 1 to 2 seconds (<a href=\"#fig-pupil_light\">{{ref:pupil_light}}</a>). Watch that pupil, then do it again and watch the <em>other</em> one. Repeat for the other eye.", "Both pupils should shrink together. A pupil that is newly large, slow or fixed can mean pressure on a nerve from swelling in the brain, and calls for an urgent review.", HI + "; " + TMU),
 (False, "Chart brisk, sluggish or no reaction.", "The next nurse will compare with your words.", HI + "; " + TMU),
 (False, "<strong>Arms.</strong> Have the client squeeze two of your fingers with each hand, then push and pull against you (<a href=\"#fig-arm_strength\">{{ref:arm_strength}}</a>). Then ask for both arms out, palms up, eyes closed, for about 30 seconds. Watch for one arm that turns in or sinks.", "The sinking arm (pronator drift) shows mild weakness that a grip test can miss.", TMU),
 (False, "<strong>Legs.</strong> Ask the client to lift each leg off the bed and hold it, then to push down and pull up with the feet against your hands. Compare the two sides. Grade each limb from 0 to 5 if your flow sheet asks for it (see \"Grading muscle strength\" below).", "Weakness on one side is an important finding. A number shows a slow loss from one check to the next.", STD + "; " + ORN),
 (False, "Take the vital signs and SpO₂. If the client is newly drowsy, confused or weak on one side, or has had a seizure, check the blood glucose now (Section 11.1). Look at the face for drooping, and listen for slurred speech.", "The brain controls breathing, heart rate and blood pressure. Low blood glucose can look like a stroke, and is corrected at once.", HI + "; HSF (2022)"),
 (True, "Compare with the last check. If it is worse, ask a second trained nurse to confirm if one is free, and report it at once. Do not wait for the next check.", "Early treatment can save brain tissue.", HI),
 (False, "Complete the after-care routine (Section 1.1).", "Leaves the client safe.", "Section 1.1"),
]) + '''
{{fig:arm_strength}}
{{fig:motor}}
{{tab:motor}}
<h3 id="{ID}-strength">Grading muscle strength, 0 to 5</h3>
<p>Your flow sheet may ask for a number for each arm and leg. This is the usual scale (Ernstmeyer &amp; Christman, 2023):</p>
<ul>
<li><strong>5:</strong> moves against gravity and your full resistance</li>
<li><strong>4:</strong> moves against gravity and some resistance</li>
<li><strong>3:</strong> lifts against gravity, but not against resistance</li>
<li><strong>2:</strong> moves only when gravity is taken away, such as sliding along the bed</li>
<li><strong>1:</strong> a flicker in the muscle, but no movement</li>
<li><strong>0:</strong> no contraction at all.</li>
</ul>
<p>Chart the limb, the side and the grade: "left arm 4/5, right arm 5/5". A limb that is newly weaker than at the last check is reported at once, even if it has lost only one grade. Do not mix this scale up with the motor part of the GCS, which scores the best arm response out of 6.</p>
<h2 id="{ID}-pupils">Looking at pupils</h2>
{{fig:pupils}}
{{fig:pupil_light}}
<p>The pupils react through two nerves: the optic nerve (II) carries the light signal in, and the oculomotor nerve (III) carries the answer back to both eyes (<a href="#fig-pupil_reflex">{{ref:pupil_reflex}}</a>).</p>
{{fig:pupil_reflex}}
{{fig:pupil_size}}
<p>In very dark brown eyes, the edge of the pupil is hard to see. Hold a second, weaker light at the side of the eye, and take your time. Ask about eye drops, eye surgery, an artificial eye, and whether the pupils have always been unequal. Some healthy people have a small difference. Opioids make both pupils small.</p>
<h2 id="{ID}-often">How often, and when to call</h2>
''' + table("Table 6.18 Checks after a head injury: minimum frequency in the NICE guideline", ["When", "How often"], [
 ["GCS below 15", "Every 30 minutes until it is 15"],
 ["GCS 15, first 2 hours", "Every 30 minutes"],
 ["Next 4 hours", "Every hour"],
 ["After that", "Every 2 hours"],
 ["GCS falls again", "Back to every 30 minutes"]],
 "NICE (2023b) is a guideline from the United Kingdom. Your order or agency protocol comes first.") + box("safety", "When to call, and what needs an urgent review", '''<p><strong>Report any drop in the score at once</strong> to the nurse in charge or the prescriber, and check again within minutes. <strong>A total of 8 or less is an emergency.</strong> The airway may close (NICE, 2023b). Call the rapid response team or a code, open the airway, turn the client on the side if the spine is safe, and stay.</p>
<p>Even if you have already called, ask for an urgent bedside review if</p>
<ul>
<li>the GCS falls by 1 point and stays down for 30 minutes. Give more weight to a drop in the motor part</li>
<li>the motor part falls by 2 or more, or the eye or verbal part falls by 3 or more</li>
<li>the client becomes agitated or behaves in an abnormal way</li>
<li>a severe or growing headache, or vomiting that does not stop, develops</li>
<li>one pupil is newly larger, or an arm, a leg or one side of the face is newly weak.</li>
</ul>
<p>The list is the NICE (2023b) triggers. If you are worried, ask before any of them is met. New face drooping, arm weakness or speech trouble (<a href="#fig-facial_droop">{{ref:facial_droop}}</a>) is a possible stroke: activate your agency's stroke response, and tell the team when the client was last well (Section 19.1).</p>''') + '''
<h3>Read the vital signs with the score</h3>
<p>When pressure builds up inside the skull, the body raises the blood pressure to push blood into the brain. Later, the heart slows and the breathing becomes uneven. A rising systolic pressure with a widening gap between systolic and diastolic, a slow pulse and irregular breathing are together called <strong>Cushing's triad</strong> (Dinallo &amp; Waseem, 2023).</p>
<p>It is a <strong>late</strong> sign. The brain may be about to be pushed down onto the brainstem, so call the rapid response team at once, even if only two of the three signs are there. Do not wait for it. Headache, nausea, vomiting and a drop in the level of consciousness come earlier, and so may a high blood pressure with a <em>fast</em> pulse (Dinallo &amp; Waseem, 2023). Look at the trend across several checks, because each number alone may look harmless. Low blood pressure with a fast pulse is a different pattern: think of bleeding or sepsis.</p>
''' + '''
{{fig:facial_droop}}
''' + box("deeper", "The words changed, and a score was added", '''<p>In 2014 the authors of the GCS updated it. "To pain" became "to pressure", because the aim is to get a response, not to cause pain. "Withdrawal" became "normal flexion". Do not rub the sternum with your knuckles, although you may still see it done: it tears and bruises the skin. The same standard advises against pressing on the nail bed (Cook et al., 2025). NT (not testable) replaced scoring 1 for a missing part (Teasdale et al., 2014).</p>
<p>You may also see the <strong>GCS-Pupils score (GCS-P)</strong>. Take the GCS total, and subtract 2 if neither pupil reacts to light, 1 if one does not react, and 0 if both react. The range is 1 to 15. It predicts the outcome after a brain injury better than the GCS alone (Brennan et al., 2018). It does not replace charting the three parts and the pupils.</p>''') + box("rn", "Deciding what the trend means", '''<ul>
<li><strong>Find the true baseline.</strong> A client with dementia or an old brain injury may never score 15 (NICE, 2023b). Ask what their score was last week. Put that number at the top of the flow sheet, so that the next nurse does not chase an old problem or miss a new one.</li>
<li><strong>Weigh the parts, not the total.</strong> A drop of 1 in the motor part matters more than a drop of 1 in the others.</li>
<li><strong>Do not let a normal scan end the story.</strong> If the client is worse now, ask for another assessment, and say the words "repeat scan". NICE (2023b) asks the team to consider an immediate scan when a client gets worse, and another one if the first was normal but the score is not 15 after 24 hours.</li>
<li><strong>Match the nurse to the client.</strong> A client on checks every 30 minutes, with a score that moves, is neither stable nor predictable. Decide with the RPN who will care for this client, and who will cover the rest of the assignment (CNO, {y:rn}, {y:scope}).</li>
<li><strong>Have the facts ready before the physician calls back:</strong> the time of the injury, the three parts of each score, the pupils, every blood thinner with the time of the last dose, and the goals of care.</li>
</ul>''') + box("life", "Neurological checks at different ages", '''<ul>
<li><strong>Children younger than 5:</strong> use a pediatric version of the GCS. A baby cannot be "orientated". Ask a parent whether the child is responding in the usual way. Feel the soft spot (fontanelle): a bulging one is an emergency.</li>
<li><strong>Pregnancy:</strong> a severe headache or changes in vision after 20 weeks can be pre-eclampsia. Report them now.</li>
<li><strong>Older adults:</strong> the usual score may be below 15 in a client with dementia. A brain bleed can develop slowly, even after a small bump. The risk is higher with blood thinners. Compare with the client's usual thinking (Section 18.2 covers care after a fall).</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
''' + sbar("\"This is Bilal, RN on 3 North. Delphine Arsenault, date of birth August 30, 1946, hit her head in a fall at 0200, and is now harder to wake.\"",
 "\"She takes apixaban. Her first CT scan at 0330 was normal. Her GCS was 15 until 0600.\"",
 "\"At 0630 her GCS is 13: E3 V4 M6. At 0600 it was E4 V5 M6. Her right pupil is 5 mm and sluggish, and the left is 3 mm and brisk. Her left arm drifts and is 4/5. Her right arm is 5/5. Blood pressure is 168/90, heart rate 58 and blood glucose 6.1 mmol/L.\"",
 "\"I am worried about a bleed. Please come now. I have called the rapid response team and I am staying with her. Do you want another CT scan?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-08-02 1600. Neurological check, every 2 h. E4 V5 M6 = 15/15. Pupils equal and round, 3 mm, both brisk to light. Grips and foot pushes equal, strength 5/5 in all four limbs. No arm drift. Face symmetrical, speech clear. Headache 2/10, unchanged. BP 132/78, HR 72 regular, RR 16, SpO₂ 97% on room air. No change from 1400. ——— B. Warsame, RN")

NV = skill_open(
 '<p>A neurovascular assessment checks the nerves and the blood supply of an arm or leg. It is done after a fracture, a cast or splint, limb or joint surgery, traction, a burn, a crush injury, or a procedure through an artery. The most serious problem that it looks for is <strong>acute compartment syndrome</strong>. Pressure builds up inside a closed space of muscle until blood cannot get in (<a href="#fig-compartment">{{ref:compartment}}</a>). Muscle and nerve can be damaged for good within hours, and the client can lose the limb.</p>{{fig:compartment}}',
 "Order and authority", SCOPE + "The frequency comes from the order or the protocol, and you can check more often. Loosening a bandage may be covered by your agency's policy. Splitting or removing a cast needs an order and a person who is trained to do it. Find out before your shift who that is and how to reach them.</p>",
 ["Pain scale that suits the client (Section 7.1)", "Watch or clock that shows seconds", "Good light", "Skin marker and tape measure", "Doppler device if a pulse may be hard to feel", "Neurovascular flow sheet, with the last results"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 6.19 Neurovascular assessment of a limb (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Ask about nerve blocks, epidurals, opioid pumps, and weakness or numbness from before.", "A block or a strong opioid can hide the pain that warns you. Check more closely.", BOA),
 (True, "Take rings, bracelets and tight clothing off the injured limb now, before it swells more. If a ring will not come off, report it at once.", "A swollen limb turns a ring into a tourniquet.", "Canadian Red Cross (2025); " + ACI),
 (False, "Remove nail polish if you can.", "Polish hides colour.", ACI),
 (False, "Assess the <strong>healthy</strong> limb first, and then the injured one, at the same points.", "The healthy limb is the client's own normal.", ACI),
 (True, "<strong>Pain.</strong> Ask for a score at rest, the place, and what it feels like. Ask whether the last pain medication worked.", "Pain that is out of proportion, pain on passive movement, or pain that medication no longer helps is the most important early sign.", "BOA (2025); " + ACI),
 (True, "Then gently bend and straighten the fingers or toes yourself, and ask about pain. If an order limits movement, ask the surgeon first.", "Pain when someone else moves the fingers or toes is an early warning sign.", "BOA (2025); " + ACI),
 (False, "<strong>Colour and warmth.</strong> Compare the nail beds and skin. Feel with the back of your hand, below the cast or injury (<a href=\"#fig-cast\">{{ref:cast}}</a>).", "Pale and cool suggests poor arterial flow. Dusky suggests that blood is not draining. These colours are hard to see in dark skin, so give more weight to warmth, feeling and pain.", ACI + "; Polfer et al. (2018)"),
 (False, "<strong>Capillary refill.</strong> Press a nail or fingertip for 5 seconds, let go, and count until the colour returns (Section 6.8).", "Slow refill compared with the healthy side is a warning. Normal refill does not prove that all is well.", ACI + "; Taylor et al. (2012)"),
 (False, "<strong>Pulses.</strong> Feel the pulse below the injury on both sides. Mark the spot with a pen. If you cannot feel it, use a Doppler. If the cast covers the pulse, chart that, and rely on the other checks.", "The mark lets every nurse check the same place.", ACI + "; standard nursing practice"),
 (True, "<strong>Sensation.</strong> With the client's eyes closed, touch each nerve area lightly (Table 6.20; <a href=\"#fig-hand_nerves\">{{ref:hand_nerves}}</a>). Ask, \"What do you feel? Is it the same on both sides?\"", "Numbness is an early sign that a nerve is short of blood.", ACI + "; Taylor et al. (2012)"),
 (True, "Ask about tingling.", "Tingling is another early sign.", ACI + "; Taylor et al. (2012)"),
 (False, "<strong>Movement.</strong> Ask the client to make each movement in Table 6.20. Ask why, if they cannot.", "Being unable to move is a late sign. Report it at once.", ACI),
 (False, "<strong>Swelling and bleeding.</strong> Feel whether the limb above and below the cast is soft or tight. Mark the edge of any blood on the cast, with the time.", "A tight, shiny limb is a warning. The mark shows whether bleeding goes on.", ACI),
 (True, "Compare with the last check. If anything is worse, <strong>call now</strong>, and follow the safety box below. Do not wait to see if it settles.", "Surgery must follow quickly to save the muscle.", BOA),
 (False, "Teach the client and family to call you for more pain, tingling, numbness, or a cast that feels too tight. Complete the after-care routine (Section 1.1), and chart every part that you tested.", "The client feels the change before you can see it.", ACI),
]) + table("Table 6.20 Testing the nerves of the hand and foot", ["Nerve", "Touch here", "Ask the client to"], [
 ["Radial", "Back of the hand, between the thumb and index finger", "Straighten the thumb (\"thumbs up\")"],
 ["Median", "Palm side, near the thumb and index finger", "Touch the thumb to the little finger"],
 ["Ulnar", "Little finger and the nearest side of the ring finger", "Spread the fingers apart"],
 ["Peroneal", "Top of the foot, above all between the big toe and the second toe", "Pull the foot and toes up"],
 ["Tibial", "Sole of the foot", "Point the foot and toes down"]],
 "Based on ACI (2026) and Taylor et al. (2012). If the cast stops the ankle from moving, test the toes.") + '''
{{fig:hand_nerves}}
{{fig:cast}}
''' + box("safety", "If you suspect compartment syndrome", '''<p>This is a surgical emergency. Minutes count.</p>
<ol>
<li><strong>Call</strong> the surgeon or the on-call physician now, and the rapid response team if no one comes at once.</li>
<li><strong>Ask for the cast, splint and bandages to be released right away</strong>, down to the skin. Loosen what your policy allows you to loosen.</li>
<li><strong>Keep the limb at the level of the heart, not higher.</strong> Raising it above the heart lowers the blood flow into it (ACI, 2026). A British standard says to elevate the limb, but does not say how high (BOA, 2025). Ask the surgeon if you are not sure.</li>
<li><strong>Keep the client nothing by mouth</strong>, because surgery may be needed (ACI, 2026).</li>
<li><strong>Check again</strong> within 30 minutes, or sooner, after the dressings are released (BOA, 2025). Stay with the client.</li>
<li><strong>Treat the pain</strong> as ordered. Chart the dose, the time and how well it worked. Needing more and more is a sign in itself.</li>
</ol>''') + box("deeper", "The Ps, and what they are worth", '''<p>Students learn five, six or seven Ps: pain, paresthesia (tingling), pallor, paralysis, pulselessness, poikilothermia (the limb takes on the temperature of the room), and pressure (a tight limb). They are a good checklist, but they do not arrive together. Pain comes first. The pulse is usually still there, and capillary refill is often normal, even when compartment syndrome is well established (Taylor et al., 2012).</p>
<p>A review looked at how well each clinical sign finds compartment syndrome in the lower leg (Ulmer, 2002). Alone, each sign was poor at finding it (sensitivity 13% to 19%). The negative predictive value was high (97% to 98%), but mostly because few of the people studied had the condition. Each sign alone misses more than 8 in 10 cases, so a missing sign does not make a client safe. One sign is a reason to call. Pain can also be missing late on, when the nerve has died.</p>''') + '''
<h2 id="{ID}-cast">Caring for a new cast</h2>
<ul>
<li><strong>Let it dry.</strong> Fibreglass is ready soon. Plaster takes about 48 hours, and sometimes longer (Hôpital Montfort, 2016; HealthLink BC, 2023). Until then, lift it with your open palms, rest it on a soft pillow, and leave it uncovered. Fingertips and hard edges make dents that press on the skin.</li>
<li><strong>Raise the limb</strong> on a pillow, above the level of the heart, to limit swelling. If you suspect compartment syndrome, keep it at heart level instead, and call.</li>
<li><strong>Move the fingers or toes</strong> often, if they were not injured.</li>
<li><strong>Check the edges every shift</strong> for red, rubbed or broken skin. Report a warm or painful spot under the cast, a bad smell, drainage or a new fever. There may be a sore or an infection that you cannot see.</li>
<li><strong>Keep it dry, and put nothing inside.</strong> For an itch, blow cool air from a hair dryer into the cast. Never use a ruler, a needle, powder or lotion.</li>
<li><strong>No weight on it</strong> until the order says so, and never on a cast that is not made for walking.</li>
</ul>
<p>Teach the same points before the client goes home, with a number to call. The danger signs are the ones in this section: pain that grows, numbness, tingling, a cold, pale or blue hand or foot, or a cast that feels too tight. New chest pain or trouble breathing needs 911, because a clot can form in a limb that does not move.</p>
<h2 id="{ID}-often">How often?</h2>
<p>Guidelines differ, so follow the order or your agency's protocol. One British standard says every hour for a client at risk of compartment syndrome (BOA, 2025). An Australian guide gives a minimum for adults (ACI, 2026): every hour for the first 8 hours, every 2 hours for the next 24 hours, then every 4 hours up to 60 hours. Start again after surgery or a new cast. If you find a change, check at least every 30 minutes until the client is reviewed.</p>
''' + box("life", "Limbs at different ages", '''<ul>
<li><strong>Children:</strong> they may not be able to say what they feel. Watch for the three As: <strong>anxiety</strong>, <strong>agitation</strong>, and a growing need for <strong>analgesia</strong> (pain medication) (ACI, 2026). A quiet child with fingers that do not move also needs a check. Any broken arm or leg puts a child at risk.</li>
<li><strong>Young adults:</strong> men under 35 with a broken shin bone or forearm are at higher risk of compartment syndrome (ACI, 2026).</li>
<li><strong>Older adults:</strong> diabetes or poor circulation may mean numb feet and weak pulses from before. Find out what was normal before the injury. Use a pain tool for dementia if one is needed.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
''' + sbar("\"This is Harleen, RN on Orthopedics. I think that Kofi Danso, date of birth May 5, 2002, has compartment syndrome in his right forearm.\"",
 "\"He broke both bones of his forearm playing soccer, and had a cast put on at 1400.\"",
 "\"Over the last hour his pain went from 4 to 9, even with hydromorphone at 1830. He cries out when I straighten his fingers. His thumb and index finger are tingling. The radial pulse is there, and refill is 2 seconds.\"",
 "\"I need you here now, and I need an order to split the cast. The arm is at heart level, and he is nothing by mouth. If you cannot come within minutes, who can?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-08-06 1300. Neurovascular check, right arm, 4 h after below-elbow cast. Pain 3/10 at rest, no increase when fingers moved by nurse; 5/10 before acetaminophen 1 g at 1200. Fingers warm, same colour as left. Capillary refill 2 s both sides. Left radial pulse 2/3; right not reachable under cast. Light touch normal over radial, median and ulnar areas, no tingling. Thumbs up, thumb to little finger, and finger spread all full. Fingers slightly swollen, soft. Cast dry and intact. Arm raised on pillows above heart level. Client can state 4 reasons to call the nurse. ——— H. Bhullar, RN")
