from lib import steps, box, table, doc, sbar, skill_open

STD = "Standard nursing practice"
POL = "Agency policy"
MBP = "Manitoba Health (2019b)"
LH = "London Health Sciences Centre (2018)"
SOGC = "Robinson et al. (2022)"
PH6 = "PHAC (2019)"

FUNDUS = skill_open('''<p>After the placenta comes out, the place where it was attached is an open wound with large blood vessels. The uterus stops the bleeding by squeezing itself small and hard, which pinches those vessels shut. If it stays soft, the client can lose a large amount of blood in minutes.</p>
<p>The <strong>fundus</strong> is the top of the uterus. <strong>Lochia</strong> (LOH-kee-uh) is the normal bleeding and discharge after birth. Together they tell you if the uterus is doing its job. One Canadian schedule is every 15 minutes for the first hour, then at 2 hours. After a vaginal birth, it is then once a shift. After a Caesarean, it is every 4 hours for the first 24 hours, then once a shift (Manitoba Health, 2019b). Your unit's policy comes first.</p>''',
 "postpartum assessment", '''<p>Feeling the uterus through the abdomen and looking at a pad are not controlled acts. RNs and RPNs both do this. The first hours after birth, heavy bleeding, or a client whose condition is changing need an RN, and the RPN consults (CNO, {y:scope}).</p>
<p><strong>An internal check, oxytocin and other drugs, an IV, and a catheter all need an order or a directive.</strong> Rubbing a soft uterus, and calling for help, do not.</p>''',
 ["Gloves", "Clean pads and an absorbent under-pad", "Scale for weighing pads, with the dry weights", "Blood pressure cuff, thermometer, oximeter, watch", "Good light, and a drape", "Squeeze bottle with warm water", "Pain medicine if ordered and wanted", "The records: type of birth, blood lost so far, blood type, stitches, risk factors"]) + '''
<h2 id="{ID}-evidence">What you are looking for</h2>
{{fig:fundus}}
<p>Feel for four things: <strong>firm or soft</strong>, <strong>height</strong>, <strong>middle or to one side</strong>, and <strong>tender or not</strong>. The whole postpartum check is often taught as BUBBLE: <strong>B</strong>reasts, <strong>U</strong>terus, <strong>B</strong>ladder, <strong>B</strong>owels, <strong>L</strong>ochia, and <strong>E</strong>pisiotomy or other stitches. Add legs, mood, pain and the bond with the baby.</p>
{{fig:twohand}}
''' + box("judge", "Do not rub a firm uterus", '''<p>For many years, nurses rubbed every uterus, every time. Research did not show that routine rubbing prevents bleeding when oxytocin has been given (Hofmeyr et al., 2013), and Ontario midwives do not recommend it as a routine (Association of Ontario Midwives, 2024). It hurts, and it can tire the muscle. <strong>Feel every time. Rub only when it is soft.</strong></p>''') + '''
{{tab:lochia}}
{{fig:lochiapads}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 20.10 Steps for assessing the fundus and lochia (★ critical step)", [
 (False, "Do the before-care routine (Section 1.1). Look at the client first: alert, pale, sweating, short of breath? Read the total blood loss so far.", "A pale, restless client needs help now, not a full assessment.", STD),
 (False, "Explain what you will do, and that it may hurt. Ask for consent. Offer pain medicine ahead of time if it is ordered. Close the curtain.", "Some clients have had care that felt rough or forced. Let the client say stop.", STD),
 (True, "Take blood pressure, pulse, breathing and temperature. <strong>Look at the pulse first.</strong>", "A healthy client can lose 500 to 1000 mL with no change in blood pressure. A rising pulse comes first.", LH + "; " + MBP),
 (False, "Ask when the client last passed urine. <strong>Help the client to empty the bladder.</strong>", "A full bladder pushes the uterus up and to the side, and stops it from squeezing.", MBP + "; " + SOGC),
 (False, "Lay the bed flat or nearly flat. Knees bent, abdomen uncovered, legs covered. Put on gloves.", "Bent knees relax the abdomen. Lying flat gives a height that you can compare.", MBP),
 (True, "<strong>Put one hand just above the pubic bone and hold it there.</strong> With the side of the other hand, press in and down from above the navel until you feel the top of the uterus.", "The lower hand supports the uterus while you press on the top. It also keeps the height true.", MBP + "; " + LH),
 (False, "Judge it: firm or soft? How many fingers from the navel? In the middle? After a Caesarean, press gently from the side, away from the incision.", "It should be firm and in the middle. It drops about 1 cm a day.", MBP),
 (True, "<strong>If it is soft: call for help, and rub in circles until it is firm.</strong> Keep the lower hand in place. Look at the pad while you rub, and have someone empty the bladder.", "Rubbing makes the muscle squeeze and pushes out clots. A full bladder will make it soft again.", "Association of Ontario Midwives (2024); " + MBP + "; " + SOGC),
 (True, "Look at the pad. Note colour, amount, smell and clots. Ask when it was last changed. <strong>Turn the client and look underneath.</strong>", "Blood runs down and back. A pad can look almost dry while the sheet is soaked.", LH + "; " + MBP),
 (True, "If there is more than a light flow, <strong>weigh it</strong>. Wet weight − dry weight: 1 g is about 1 mL. Add it to the running total.", "People guess far too low by eye, above all when the loss is large.", SOGC + "; the 1 g to 1 mL rule is standard practice"),
 (False, "With the client on one side, look at the perineum: redness, swelling, bruising, discharge, and whether the edges of the stitches meet. After a Caesarean, look at the dressing.", "Severe pain or pressure with a firm uterus and little blood can be a hidden collection of blood.", MBP + "; " + LH),
 (False, "Check breasts, legs, bowels, pain and mood. Ask how the client feels, and how feeding is going.", "The fundus is one part of the whole person.", MBP),
 (False, "Give a clean pad, front to back. Do the after-care routine (Section 1.1). Chart. Set the time of the next check. <strong>Call right away if something is not as expected.</strong>", "Bleeding is found by the trend. A check that is skipped cannot show one.", STD),
]) + '''
{{fig:bladder}}
<h2 id="{ID}-pph">When it is a hemorrhage</h2>
''' + box("safety", "A postpartum hemorrhage is an emergency", '''<p>The Society of Obstetricians and Gynaecologists of Canada stages it by <strong>measured</strong> loss: 500 to 1000 mL, 1000 to 1500 mL, and over 1500 mL (Robinson et al., 2022). Other groups start at 1000 mL after any birth, or at any amount with signs of shock. Teams are now advised to act after a vaginal birth from 300 mL if a vital sign is abnormal, and at 500 mL in any case (World Health Organization, 2025). <strong>Do not wait for a number if the client looks ill.</strong></p>
<p><strong>Call the emergency team if</strong> a pad fills in 1 hour or less, the uterus will not stay firm, blood runs steadily, or the client is pale, sweaty, dizzy or confused. Stay. Rub the uterus, empty the bladder, lay the client flat, keep them warm, and give oxygen by your directive. Help with IV lines, drugs and weighing the blood. In a large trial, teams that measured the loss early and gave the whole bundle of treatment at once had far fewer severe outcomes: 1.6% compared with 4.3% (Gallos et al., 2023).</p>
<p><strong>The four Ts help you think:</strong> <em>tone</em> (a soft uterus, the most common cause), <em>trauma</em> (a tear), <em>tissue</em> (a piece of placenta left inside) and <em>thrombin</em> (blood that does not clot). Bright red bleeding with a <strong>firm</strong> uterus suggests a tear.</p>''') + box("rn", "stage the bleed, and lead the first minutes", '''<p>Anyone can find the bleed and start rubbing. The RN puts the numbers together, and leads until the team arrives. Use Carmen Leblanc, in the report below: 750 mL measured, pulse 118, blood pressure 104/60.</p>
<ul><li><strong>Compare the volume with the vital signs</strong> (Robinson et al., 2022). At 500 to 1000 mL, blood pressure is normal and the pulse is usually under 110. At 1000 to 1500 mL, the pulse is over 110, and systolic pressure is 80 to 100. Over 1500 mL, the pulse is over 120, systolic pressure is under 80, and the client is cool, pale, drowsy or restless.</li>
<li><strong>If they do not match, treat the client by the worse one.</strong> Carmen's volume fits the first stage, but her pulse fits the second. Some blood may still be in the uterus or under her.</li>
<li><strong>Shock index</strong> = pulse ÷ systolic pressure: 118 ÷ 104 = 1.1. In the first hour after birth, 1 or more means that the body is no longer keeping up (Pacagnella &amp; Borovac-Pinheiro, 2019). It supports your call. It never delays it.</li>
<li><strong>Say the history out loud before a second drug is given.</strong> Ergometrine is not for a client with high blood pressure, or on some HIV medicines. Carboprost is not for a client with asthma (Robinson et al., 2022).</li>
<li><strong>Have ready, by order or directive:</strong> two IV lines, a heart monitor and oximeter, a urinary catheter, warm blankets and warm fluids, and one person who keeps the running total.</li></ul>''') + '''
''' + table("Table 20.11 Three other dangers after birth", ["Danger", "What you may see", "What to do"], [
 ("High blood pressure (preeclampsia)", "140/90 or higher. Severe headache, vision changes, pain under the right ribs, sudden swelling. It can start after the birth, in someone who never had it", "Call the same day for 140/90. <strong>160 systolic or 110 diastolic, or any of these signs: call now.</strong> It can lead to a seizure or stroke"),
 ("Infection (sepsis)", "Temperature of 38 °C or higher, fast pulse, shivering, foul lochia, a tender uterus, confusion", "Call now. Screen for sepsis by your agency's tool (Section 19.1)"),
 ("Blood clot", "One leg swollen, warm and sore. Sudden shortness of breath or chest pain", "Call now. Do not rub the leg"),
], "Sources: Butalia et al. (2018); Manitoba Health (2019b); Provincial Council for Maternal and Child Health [PCMCH] (2026).") + '''
<h3>If the client's blood is Rh-negative</h3>
<p>An RhD-negative client with an RhD-positive baby needs <strong>Rh immune globulin within 72 hours</strong> of the birth. It stops the body from making antibodies that could harm a later baby. If 72 hours have passed, it should still be given as soon as anyone notices, up to 28 days after the birth (Clarke &amp; Hannon, 2018). It is a blood product, so it needs an order, consent and the checks in Section 14.12.</p>
''' + box("teach", "Going home: warning signs for a whole year", '''<p>Say these out loud, and give them in writing, in the client's language (PCMCH, 2026).</p>
<p><strong>Call 911</strong> for chest pain, trouble breathing, a seizure, fainting, or thoughts of harming yourself or the baby. You can also call or text <strong>9-8-8</strong>, the suicide crisis helpline.</p>
<p><strong>Get care the same day, and say “I had a baby”,</strong> for:</p>
<ul><li>a pad that fills in an hour, or clots bigger than an egg</li><li>a temperature of 38 °C or higher, or foul discharge</li><li>a bad headache, or a change in vision</li><li>a red, swollen or sore leg</li><li>belly pain that gets worse, or a wound that opens or leaks</li></ul>
<p>Change pads about every 4 hours, and use no tampons. Pour warm water over the perineum after using the toilet. Lochia goes from red to pink-brown to cream. If it turns bright red again, rest, and call if it stays.</p>''') + box("life", "mood, safety and different families", '''<ul>
<li><strong>Baby blues</strong> are common in the first days: tears, worry, quick mood changes. They pass in a week or two. Sadness or fear that lasts longer, or no feeling for the baby, can be depression. Partners can have it too. Units use a short questionnaire. Offer it in private, and always act on an answer about self-harm.</li>
<li><strong>Confusion, strange beliefs, or hearing voices</strong> in the days after birth is an emergency. Do not leave the client alone with the baby. Call now.</li>
<li><strong>Ask about safety at home</strong> when the client is alone, never in front of a partner or family member.</li>
<li><strong>Loss:</strong> a client whose baby died still needs every check in this section, and has milk and lochia too. Know before you walk in. See Section 20.8.</li>
<li><strong>Surrogacy, adoption, trans and non-binary parents:</strong> ask who will care for the baby and which words to use. The body still needs the same care.</li></ul>''') + '''
{{fig:peribottle}}
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> a soft uterus that does not become or stay firm, a pad filled within 1 hour, 500 mL or more of measured loss, a pulse over 100 with more bleeding, any sign in Table 20.11, or severe perineal pain or pressure.</li>
<li><strong>The same shift:</strong> a uterus that is higher than yesterday, clots bigger than a loonie, no urine 6 hours after birth, foul lochia, or pain not eased by medicine.</li></ul>
''' + sbar("\"This is Amir on Postpartum, Bed 8. Carmen Leblanc is bleeding heavily. I need help here now.\"",
 "\"She had her third baby 2 hours ago, a vaginal birth. The baby weighed 4400 g. Loss at birth was 400 mL. She is RhD-positive, with no known bleeding problem.\"",
 "\"Her uterus is soft, 2 fingers above the navel. It gets firm when I rub it, then soft again. She has soaked a pad in 20 minutes. I weighed 350 mL, so the total is 750 mL. Pulse 118, blood pressure 104/60.\"",
 "\"I'm rubbing the uterus, and a colleague is emptying her bladder. Please call the hemorrhage team, and bring the cart. Can I have the oxytocin order now?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-10-22 1415 4 h after vaginal birth. BP 112/68, P 78, R 16, T 36.9 °C oral. Voided 350 mL in toilet at 1400. Fundus firm, midline, 1 finger below umbilicus, not tender. Lochia rubra, light, stain about 7 cm since 1300, no clots, under-pad dry. Second-degree tear: edges together, mild swelling, no bruising. Pain 3/10, ice pack applied, declined analgesic. Calves soft, not tender. Holding baby, says she is “tired but happy”. Shown how to feel her own fundus. Next check 1800. ——— M. Nowak, BScN student")

FEEDING = skill_open('''<p>Human milk protects babies from infection, and it is the only food most babies need for the first 6 months. Breastfeeding also helps the parent's health. Still, it is a skill that two people learn together, and many parents stop before they want to, because of pain or worry about milk supply. Good help in the first days changes that.</p>
<p>Your job is to <strong>give clear information, support the parent's own choice, and watch a feed</strong>. Never judge. A parent may breastfeed, chestfeed, express milk, use donor milk or formula, or mix these. Every one of those babies needs to be held, fed on cue, and followed for growth.</p>''',
 "support for feeding", '''<p>Teaching about feeding is not a controlled act. RNs, RPNs, midwives and lactation consultants all do it. Get help early from a person with more training if there is pain, poor transfer of milk, or weight loss.</p>
<p><strong>Ask before you touch.</strong> Try “hands off” first: show with a doll or your own hands, and let the parent do it. Sugar gel, a feeding tube and medicines need an order.</p>''',
 ["A comfortable chair or bed, and pillows", "A cushion or footstool", "Privacy", "A doll or a cloth breast for teaching", "Clean cup or spoon for expressed milk", "Infant scale if needed (Section 20.2)", "A record of feeds and diapers", "Local lactation support numbers"]) + '''
<h2 id="{ID}-evidence">How it works</h2>
<p>The first milk, <strong>colostrum</strong>, is thick, yellow and small in amount. A newborn's stomach is also small, so it is enough. Around day 3 or 4 the breasts feel full, and the amount goes up. After that, supply follows demand: milk that is taken out tells the body to make more. This is why <strong>8 or more feeds in 24 hours</strong>, day and night, matter in the first weeks (PHAC, 2019).</p>
<p>Feed on <strong>cues</strong>, not the clock: stirring, hands to the mouth, turning the head and opening the mouth. Crying is a late cue. Calm the baby first, skin to skin, and then offer the breast.</p>
{{fig:crosscradle}}
{{fig:football}}
{{fig:sidelying}}
<p>There is no best position. The best one is where the parent is not in pain, the baby is held close, and the baby's nose and mouth are clear. Many parents also like to lean back, with the baby on the chest, so that the baby's own reflexes help.</p>
{{fig:latch}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 20.12 Steps for helping with a latch (★ critical step)", [
 (False, "Do the before-care routine (Section 1.1). Ask how feeding is going, what the parent hopes for, and what worries them. Ask which words to use.", "The plan must be the parent's. “Tell me about the last feed” opens more than “Is it going well?”", PH6),
 (True, "Check that the baby is stable and awake. A baby who is too sleepy to feed, breathing fast or limp needs an assessment first.", "Poor feeding is often the first sign of illness or low sugar.", "Narvey &amp; Marks (2019); Manitoba Health (2019a)"),
 (False, "Help the parent into a comfortable position with back, arms and feet supported. Offer pain medicine and a drink.", "A tense, sore parent slips down, and the latch slips too.", PH6),
 (False, "Unwrap the baby. <strong>Hold the baby chest to chest</strong>, with ear, shoulder and hip in one line. Bring the baby to the breast, not the breast to the baby.", "A baby cannot swallow well with a turned head. Leaning over hurts the parent's back and pulls on the nipple.", PH6),
 (False, "Start with the <strong>nose level with the nipple</strong>, and the head tipped back a little. Support the neck and shoulders. <strong>Do not push on the back of the head.</strong>", "With the head tipped back, the chin reaches the breast first and the nose stays clear. A pushed head makes the baby arch away.", PH6),
 (False, "If the parent holds the breast, keep the fingers well back from the areola. Touch the baby's lip with the nipple. <strong>Wait for a mouth as wide as a yawn.</strong>", "A small mouth takes only the nipple. That hurts, and moves little milk.", PH6),
 (False, "Bring the baby in quickly, <strong>chin first</strong>, with the nipple aimed at the roof of the mouth.", "The baby takes more of the breast from below. The nipple sits far back, where it is not rubbed.", PH6),
 (False, "<strong>Check the latch:</strong> chin in the breast, lower lip turned out, full round cheeks, nose clear. More of the areola shows above the mouth than below.", "These signs mean a deep latch. Dimpled cheeks or clicking sounds mean a shallow one.", PH6 + "; " + MBP),
 (True, "<strong>Watch for swallowing</strong>: deep, slow sucks with short pauses. Ask about pain.", "Sucking is not proof of drinking. A pull in the first seconds is common. Pain that goes on is not normal.", PH6),
 (False, "If it hurts or looks shallow, <strong>slide a clean finger into the corner of the mouth</strong> to break the seal. Take the baby off, and try again.", "Pulling a baby off causes cracks. Starting again is better than 20 minutes of damage.", STD),
 (False, "Let the baby finish the first side: slow sucks, loose hands, lets go. Offer the other side.", "The baby decides when the feed is over. Long or short can both be normal.", PH6),
 (False, "Look at the nipple after the feed. Round is good. A flat, creased or white tip means a shallow latch.", "The shape shows what happened inside the mouth.", PH6),
 (False, "Do the after-care routine (Section 1.1). Chart latch, swallowing, side, time, pain, diapers and teaching. Baby on the back in the cot if the parent is sleepy.", "The next nurse builds on what worked.", PH6),
]) + '''
<h2 id="{ID}-enough">Is the baby getting enough?</h2>
{{fig:diapers}}
{{tab:diapers}}
<p>Parents cannot see the amount, so they often worry. Count what comes out, and look at the baby: 8 or more feeds in 24 hours, swallowing that you can hear, content after most feeds, and weight that turns around by day 4 or 5 (Section 20.2). Frequent evening feeds, soft breasts after the first weeks, and a small amount from a pump do <strong>not</strong> mean low supply.</p>
{{fig:express}}
<p><strong>Hand expression</strong> is worth teaching to every parent who wants to give human milk. It gives drops of colostrum to a sleepy baby, softens a hard breast, and keeps milk coming when parent and baby are apart. If the baby is not feeding at the breast, start within the first 6 hours, and do it at least 8 times in 24 hours (Manitoba Health, 2019b; PHAC, 2019).</p>
''' + table("Table 20.14 Common problems", ["Problem", "What helps", "Get help when"], [
 ("Sore nipples", "Fix the latch first. Put on expressed milk or a little lanolin. No one cream has been shown to be better than others (Dennis et al., 2014)", "There are cracks, pus, burning or shooting pain, or pain through the whole feed"),
 ("Engorgement: both breasts hard and full, about day 3 to 5", "Feed often. Press softly around the areola, or express a little, so that the baby can latch. Cold packs after feeds. The research on other treatments is weak (Zakarija-Grkovic &amp; Stewart, 2020)", "The baby cannot latch, or there is a fever"),
 ("Mastitis: a red, hot, sore area, with or without fever", "<strong>Keep feeding from both sides, as usual. Do not massage hard, and do not pump extra to “empty” the breast.</strong> Rest, cold packs, and an anti-inflammatory if it is safe (Mitchell et al., 2022)", "It is not better in 24 hours, there is a high fever, or the parent looks ill. Antibiotics may be needed"),
 ("Baby too sleepy", "Skin to skin, diaper change, hand express drops onto the lips", "Two feeds in a row are missed"),
]) + box("deeper", "What has changed in mastitis care", '''<p>Older books say to use heat, massage the lump toward the nipple, and empty the breast. The Academy of Breastfeeding Medicine now explains mastitis as swelling that narrows the ducts. Deep massage and extra pumping can make the swelling worse, so it advises feeding on cue, cold, and rest (Mitchell et al., 2022). Not every expert accepts all of this protocol, because much of it rests on expert opinion (Douglas, 2023). All agree on two points: do not stop breastfeeding suddenly, and do not use force on the breast.</p>''') + box("teach", "Formula, donor milk and mixed feeding", '''<p>A healthy breastfed baby needs extra milk only for a medical reason, or because the parent has made an informed choice. If extra milk is needed, expressed milk comes first, then screened donor milk, then formula. Use a small amount, and protect the supply with expressing (PHAC, 2019).</p>
<p>When a parent chooses formula, teach it as fully as you teach a latch: a store-bought formula with iron, the exact amount of water and powder, clean equipment, water that was boiled, and throwing out what is left after a feed. Hold the baby half upright, let the baby set the pace, and never prop the bottle. If the parent does not want milk to come in, advise a comfortable bra and cold packs. Do not bind the breasts.</p>
<p>Milk shared between friends or bought online has not been tested. Milk banks screen donors and heat the milk.</p>''') + box("life", "HIV, medicines and different bodies", '''<ul>
<li><strong>HIV:</strong> in Canada, formula is still the recommended way to prevent transmission. When HIV is fully controlled by treatment, some parents choose to breastfeed, with a specialist team, close tests, and medicine for the baby (Khan et al., 2023). This is a health decision, not a child protection matter by itself. Do not advise alone: call the HIV team before the birth or at once.</li>
<li><strong>Medicines:</strong> most are compatible. Do not guess. Ask the pharmacist. <strong>Codeine is no longer recommended</strong> for a breastfeeding parent, because it can make a baby dangerously sleepy (Manitoba Health, 2019a). For cannabis, alcohol and other drugs, ask without judgment, and bring in the provider.</li>
<li><strong>After chest or breast surgery, and for trans parents:</strong> feeding may be possible, in full or in part. Ask about the goal, the words and how the parent wishes to be touched.</li>
<li><strong>Twins and early babies:</strong> they need early expressing and extra help. It can take weeks to feed fully at the breast.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> a baby who is limp, will not wake to feed, breathes hard or turns blue with feeds, or has signs of low sugar (Section 20.1).</li>
<li><strong>The same shift:</strong> fewer diapers than in Table 20.13, weight loss close to 10%, jaundice, cracked nipples, a red hot breast, or a parent who says that they cannot cope.</li></ul>
''' + sbar("\"I'm calling about baby Theo Papadakis. He is not latching well, and his diapers are behind for his age.\"",
 "\"He is 60 hours old, born at 37 weeks by Caesarean. His parent wants to breastfeed only. Birth weight 2950 g.\"",
 "\"I watched two feeds. The latch is shallow, with few swallows. He has had 1 wet diaper and no stool in 24 hours. Today he weighs 2685 g, a loss of 9%. He wakes, but he is sleepy. We hand expressed 8 mL and gave it by spoon.\"",
 "\"Could you see him this morning, and order a bilirubin test? I have asked for the lactation consultant, and I'd like a plan for extra expressed milk.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-12-08 1030 Day 2. Parent (uses “chestfeeding”) says R nipple sore with feeds, 5/10. Consent given to watch a feed. Shallow latch in cradle hold. Repositioned to football hold with pillow. Parent re-latched baby after 2 tries: chin in, lower lip out, regular swallows heard x 12 min. Pain 1/10 after first sucks. Nipple round after feed, small crack 2 mm, expressed milk applied. Baby: 3 wet, 2 green-brown stools in 24 h. Hand expression shown, parent repeated it correctly. Lactation clinic number given. ——— K. Bhatt, BScN student")
