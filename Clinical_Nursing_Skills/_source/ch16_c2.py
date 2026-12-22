from lib import steps, box, table, doc, sbar, skill_open

TRACHCARE = skill_open('''<p>A <strong>tracheostomy</strong> is an opening in the front of the neck into the trachea (windpipe). The opening is called the <strong>stoma</strong>. A tube keeps it open (<a href="#fig-trach_in">{{ref:trach_in}}</a>). People have one because they need a ventilator for a long time, because the upper airway is blocked, or because they cannot clear their own mucus.</p>
<p>Tracheostomy care has four parts: keep the tube <strong>open</strong>, keep it <strong>in</strong>, keep the skin <strong>healthy</strong>, and be <strong>ready</strong> for an emergency. A plug of mucus or a tube that slips out can kill within minutes.</p>''',
"an instrument in an artificial opening",
'''<ul>
<li>Putting an instrument into an <strong>artificial opening into the body</strong> is a controlled act authorized to RNs and RPNs. This covers the inner cannula and the suction catheter. Cleaning the skin around the stoma and changing ties are not controlled acts, but they can lose the airway, so they need the same competence.</li>
<li><strong>In a hospital</strong> you need an order or directive. <strong>Outside</strong>, competent RNs and RPNs may initiate it, if the employer agrees (O. Reg. 275/94, ss. 15, 15.1).</li>
<li><strong>Changing the whole tube</strong> is not a task for students or for most nurses. Staff with special training do it, and never alone for the first change.</li>
<li><strong>A new tracheostomy</strong> (the first 7 to 10 days) is high risk. The path has not healed, and it can close. An RPN works with the RN and RRT for this client.</li>
</ul>''',
["<strong>At the bedside at all times:</strong> working suction and catheters, oxygen with humidity, two spare tubes (the same size and one size smaller), obturator, spare inner cannulas, 10 mL syringe, cuff manometer, lubricant, scissors, a bag-valve-mask, and a call system the client can use", "<strong>For the care:</strong> clean gloves, mask, eye protection and gown", "Sterile normal saline or sterile water, and clean containers", "Tracheostomy brush, or a new disposable inner cannula", "Clean gauze, cotton-tipped swabs, and a pre-cut tracheostomy dressing", "New ties or a soft neck band (<a href=\"#fig-trachworn\">{{ref:trachworn}}</a>), and <strong>a second person</strong>"]) + box("safety", "the first question about any neck stoma", '''<p>Does air still pass from the mouth to the lungs? With a <strong>tracheostomy</strong>, it often does. After a <strong>laryngectomy</strong> (removal of the voice box), it never does. The neck stoma is then the <strong>only</strong> airway. Oxygen by face mask does nothing for that client. Put a clear sign above the bed, and say it at every handover (Faculty of Intensive Care Medicine [FICM] &amp; Intensive Care Society, 2020).</p>''') + '''
{{fig:trach_in}}
{{fig:trachparts}}
{{fig:trachcuff}}
{{fig:trach_kit}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 16.12 Tracheostomy care with an inner cannula (★ critical step)", [
 (True, "At the start of every shift, check the bedside equipment, piece by piece (<a href=\"#fig-trach_kit\">{{ref:trach_kit}}</a>), and test the suction. The same bag goes with the client when they leave the unit.", "If the tube blocks or falls out, you have minutes.", "FICM &amp; Intensive Care Society (2020); National Tracheostomy Safety Project [NTSP] (2013); Doyle &amp; McCutcheon (2015)"),
 (False, "Do the before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "Give the client a way to call and answer: a bell, a board or a nod. Put on gloves, mask, eye protection and gown.", "The client cannot call out. A cough sprays mucus.", "PIDAC (2025a)"),
 (False, "Assess breathing, SpO₂, mucus, the stoma and the neck. Suction first if needed (Section 16.7).", "A cough during care can push out mucus, and the tube with it.", "College of Respiratory Therapists of Ontario [CRTO] (2010); National Tracheostomy Safety Project (2013); NHS Greater Glasgow and Clyde (2022)"),
 (False, "Hold the flange still with one hand. With the other, unlock the inner cannula and slide it out along its curve (<a href=\"#fig-trachparts\">{{ref:trachparts}}</a>).", "Any pull on the outer tube can move it out of the trachea.", "Nova Scotia Health (2026)"),
 (True, "Put the clean spare in <strong>at once</strong>, and lock it. Then clean the used one. Throw away a disposable one.", "An unlocked cannula falls out with a cough. Some outer tubes also need the inner one to connect to a breathing bag.", "McGrath et al. (2012); NTSP (2013); Nova Scotia Health (2026)"),
 (False, "Clean a reusable cannula with a brush, in the solution your agency uses. Rinse with sterile water or saline, shake dry, and check that you can see through it. Store it dry and labelled.", "Dried mucus narrows the tube.", "Nova Scotia Health (2026)"),
 (False, "Take off the old dressing. Look for redness, swelling, pus, bleeding, hard new tissue and pressure marks. Change your gloves.", "Moist skin under the flange breaks down fast.", "FICM &amp; Intensive Care Society (2020)"),
 (False, "Clean from the stoma outward with gauze or swabs wet with saline, one wipe each (<a href=\"#fig-trach_care\">{{ref:trach_care}}</a>). Dry the skin well.", "Work from the cleanest area to the dirtiest. Wet skin breaks down.", "Doyle &amp; McCutcheon (2015); Nova Scotia Health (2026)"),
 (False, "Slide a <strong>pre-cut</strong> dressing under the flange. Never cut ordinary gauze to fit.", "Loose threads from cut gauze can be breathed in.", "NTSP (2013); NHS Greater Glasgow and Clyde (2022); Nova Scotia Health (2026); Doyle &amp; McCutcheon (2015)"),
 (True, "<strong>Change the ties (<a href=\"#fig-ties\">{{ref:ties}}</a>) with two people.</strong> A gloved helper holds the flange the whole time. Fasten the new ties before the old ones come off.", "The tube can easily come out at this moment.", "NTSP (2013); Nova Scotia Health (2026); Doyle &amp; McCutcheon (2015)"),
 (True, "Check the fit. One or two fingers should slide under the ties. Use the number in your agency policy.", "Too loose, and the tube can come out. Too tight, and the skin and neck veins are squeezed.", "NTSP (2013) and NHS Greater Glasgow and Clyde (2022): one finger; Nova Scotia Health (2026): two; Doyle &amp; McCutcheon (2015): one little finger"),
 (True, "If there is a cuff that should be up (<a href=\"#fig-trachcuff\">{{ref:trachcuff}}</a>), measure it with a manometer, at least once a shift. Keep it as low as still makes a seal: ideally under 25 cmH₂O, and <strong>never over 30</strong>.", "High pressure cuts off blood flow to the lining of the trachea.", "FICM &amp; Intensive Care Society (2020); Seegobin &amp; van Hasselt (1984)"),
 (False, "Reconnect the humidity and oxygen. Check breathing and SpO₂. Do the after-care routine, with the call system in the client's hand. Document.", "Dry air makes plugs. The nose no longer warms and wets the air.", "FICM &amp; Intensive Care Society (2020)"),
]) + '''
<p class="small">Source note: For step 13, we found no Ontario or Canadian source for the cuff pressure in December 2026. The numbers come from a British guideline and a primary study.</p>
{{fig:trach_care}}
{{fig:ties}}
{{fig:trachworn}}
<h3>How often?</h3>
''' + table("Table 16.13 How often to do each part of tracheostomy care", ["Care", "How often", "Source"], [
 ("Check and clean the inner cannula", "At least every 8 to 12 hours. More often with a lot of mucus", "FICM &amp; Intensive Care Society (2020). Others say at least every 8 hours (NTSP, 2013) or every 4 hours (NHS Greater Glasgow and Clyde, 2022)"),
 ("Look at and clean the stoma", "At least once or twice a day, and when wet", "FICM &amp; Intensive Care Society (2020); Nova Scotia Health (2026)"),
 ("Dressing", "At least daily, and when wet or soiled", "Nova Scotia Health (2026)"),
 ("Ties", "When wet, soiled or loose", "Nova Scotia Health (2026)"),
 ("Cuff pressure", "At least once a shift", "FICM &amp; Intensive Care Society (2020)"),
 ("Humidity", "All the time", "FICM &amp; Intensive Care Society (2020)"),
]) + '''
<p>Clean technique is usual for tracheostomy care, and sterile technique for suction in hospital (Doyle &amp; McCutcheon, 2015). Some agencies use sterile technique for both in the first days.</p>
<p><strong>Alone with the ties?</strong> Two people is the best way, and it is a must when the tracheostomy is less than 24 hours old, or when the client is confused or restless. Doyle and McCutcheon (2015) accept one person for a settled client, but only if the new ties are secured before the old ones come off.</p>
<p> <strong>The range 20 to 30 cmH₂O</strong> for the cuff is in many policies (Wu et al., 2024). It comes from studies of breathing tubes in clients on ventilators. The British guideline aims lower, at under 25 cmH₂O.</p>
<h3>Speaking, eating and the cuff</h3>
<p>Air has to pass the vocal folds to make a voice. A <strong>speaking valve</strong> lets air in through the tube and sends it out through the mouth. <strong>The cuff must be completely deflated before a speaking valve goes on.</strong> If it is up, the client can breathe in but not out, and can suffocate (FICM &amp; Intensive Care Society, 2020). Suction above the cuff before you deflate it (Doyle &amp; McCutcheon, 2015). Take the valve off for sleep if that is the plan. A client needs a swallowing assessment before they eat or drink.</p>
<h2 id="{ID}-emergency">When the client cannot breathe</h2>
{{tab:trach_emerg}}
''' + box("safety", "the tube is blocked, or it is out", '''<p><strong>Call first.</strong> Say "airway emergency, tracheostomy". Then work through Table 16.14. These steps come from the United Kingdom's National Tracheostomy Safety Project (McGrath et al., 2012).</p>
<ul>
<li><strong>Most plugs come out with the inner cannula.</strong> Take it out, look, and put in a clean one if the client needs the breathing bag.</li>
<li><strong>A suction catheter that will not pass</strong> means that the tube is blocked or no longer in the trachea. Do not force it. Do not squeeze a breathing bag onto it: air can be pushed into the tissues of the neck.</li>
<li><strong>The tube is out:</strong> stay with the client. Give oxygen to the face <strong>and</strong> the stoma. If the client is not breathing, cover the stoma with a gloved hand and gauze, and ventilate by mouth with a bag-valve-mask. If the upper airway is blocked or gone, use a small mask over the stoma.</li>
<li><strong>Putting a tube back in</strong> is for trained staff. In the first week, the path may have closed, and the tube can go into the wrong place.</li>
<li><strong>Bright red, spurting blood</strong> can come from a large artery near the trachea. Call a code. Inflate the cuff, and press on the bleeding if you can (Doyle &amp; McCutcheon, 2015; NTSP, 2013).</li>
</ul>''') + box("life", "tracheostomy care at every age", '''<ul>
<li><strong>Infants and children:</strong> the tube is small and blocks fast, and many have no inner cannula. Short necks make ties hard to fit and skin folds moist. Keep small toys, sand, water and powders away from the stoma. Pediatric ties are always a two-person task.</li>
<li><strong>Older adults:</strong> thin skin tears under ties. Poor sight and stiff hands make self-care harder, so plan a helper before discharge.</li>
<li><strong>At home:</strong> teach the client and one other person the whole skill, with return demonstration, and the emergency steps. No swimming. Cover the stoma in cold and dusty air.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p><strong>Call a code or the rapid response team</strong> for trouble breathing, a blocked tube, a tube that is out or half out, or heavy bleeding. <strong>Call the prescriber or RRT now</strong> for swelling or a crackling feeling under the skin of the neck, blood in the mucus that is new, a cuff that will not stay up, or a tube that pulses with the heartbeat. Report the same shift: redness, pus, a bad smell, thicker mucus, or a pressure mark.</p>
''' + sbar("\"This is Oluwaseun, RN on the step-down unit. I have an airway emergency with Ms. Beatrix Lund's tracheostomy in bed 2. The rapid response team is on the way.\"",
"\"She has a size 6 cuffed tube, placed 12 days ago. Her upper airway is open.\"",
"\"She suddenly could not catch her breath. SpO₂ dropped to 84%. I put oxygen on her face and her neck, and took out the inner cannula. It was full of dried mucus. I put in a clean one and the suction catheter passes now. Her SpO₂ is 93%, and she is breathing at 26.\"",
"\"Please come now. I'd like the RRT to check the tube and review her humidity, because the mucus was very thick.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2010 Tracheostomy care with A. Pelletier, RPN. Size 6 cuffed tube, day 12. Resp 18, SpO₂ 96% on 28% humidified oxygen. Inner cannula changed; old one had thin white mucus, open. Stoma pink, clean, no pus or new tissue. Cleaned with normal saline, dried, pre-cut dressing applied. Ties changed with second person holding flange; two fingers fit under. Skin of neck intact. Cuff 24 cmH₂O by manometer. Emergency kit checked: size 6 and size 5 tubes, obturator, inner cannulas, syringe, suction working. Client nodded yes to comfort, writing board and bell in reach. ——— O. Adebayo, RN")

TRACHSUCTION = skill_open('''<p>A client with a tracheostomy cannot close the vocal folds to build a strong cough, and the tube itself makes more mucus. <strong>Tracheostomy suction</strong> removes the mucus that the client cannot cough out of the tube.</p>
<p>It is done when there is a <strong>sign</strong> that it is needed, never by the clock. Each pass takes oxygen out of the lungs along with the mucus and can scratch the trachea. Ask the client to cough first. Many can clear the tube into a tissue.</p>''',
"a controlled act",
'''<ul>
<li>The catheter goes into an <strong>artificial opening into the body</strong>. That is a controlled act authorized to RNs and RPNs. The rules on orders and initiation are the same as in Section 16.6.</li>
<li>The hospital order or directive should cover extra oxygen before suction, because oxygen also needs an order.</li>
<li><strong>Normal saline into the tube</strong> is a substance that needs an order. It is not a routine part of suction.</li>
</ul>''',
["Order or directive", "Suction unit, set and tested", "Sterile suction catheters, <strong>no wider than half the inside of the tube</strong>", "Sterile gloves, or one sterile and one clean", "Sterile water or saline in a sterile container, to rinse", "Medical mask, eye protection and gown", "Oxygen, pulse oximeter and stethoscope", "The emergency equipment in Section 16.6", "The length of the tube, written at the bedside"]) + '''
<h2 id="{ID}-when">When to suction</h2>
<p><strong>Suction now for:</strong> mucus that you can see or hear in the tube, coarse sounds over the trachea, a drop in SpO₂, more effort to breathe, or a client who asks for it. In adults, what you hear and see are the best guides (Blakeman et al., 2022). <strong>Do not suction</strong> just because two hours have passed. But do check at least every two hours in hospital (Doyle &amp; McCutcheon, 2015).</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 16.15 Open suction of a tracheostomy in an adult (★ critical step)", [
 (False, "Assess the need, the breath sounds, the pulse and the SpO₂. Ask the client to cough.", "Suction without a reason does harm without a benefit.", "Blakeman et al. (2022)"),
 (False, "Do the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Agree on a signal for “stop”. Sit the client partly upright. Put on a mask, eye protection and a gown.", "Suction feels like choking. Mucus sprays from the tube.", "PIDAC (2025a)"),
 (True, "Choose the catheter: <strong>half the inside diameter of the tube, or less</strong>. Inside diameter in mm × 1.5 = the largest French size.", "Air must get past the catheter, or the suction empties the lungs.", "Blakeman et al. (2022)"),
 (True, "Set the suction <strong>as low as still clears the mucus</strong>: 80 to 120 mmHg for most adults.", "High suction tears the lining and lowers the oxygen level.", "Doyle &amp; McCutcheon (2015); Blakeman et al. (2022)"),
 (False, "If the inner cannula has holes (fenestrated), change it for a plain one first.", "The catheter can go through the hole and injure the trachea.", "FICM &amp; Intensive Care Society (2020)"),
 (False, "Give extra oxygen before the first pass, as ordered.", "Suction lowers the oxygen level.", "Blakeman et al. (2022)"),
 (True, "Open the supplies. Put on sterile gloves. Keep the catheter sterile, and test it in the sterile water.", "The catheter goes past the body's own filters, straight to the lungs.", "Blakeman et al. (2022); Doyle &amp; McCutcheon (2015)"),
 (True, "Port open, no suction. Pass the catheter only to <strong>the end of the tube</strong> (the measured length). Do not push on until it hits something.", "This is shallow suction. Deep suction injures the airway, and is for when shallow suction fails.", "Blakeman et al. (2022)"),
 (True, "Cover the port (<a href=\"#fig-suction_port\">{{ref:suction_port}}</a>). Turn the catheter as you take it out. <strong>10 seconds is a safe aim, and 15 is the most.</strong>", "Short passes protect the oxygen level.", "NHS Greater Glasgow and Clyde (2022): 10; Blakeman et al. (2022): 15"),
 (True, "Give the oxygen back at once. Watch the SpO₂, the pulse and the face. Wait until they recover before another pass.", "A slow or irregular pulse means stop.", "AARC (2004); Blakeman et al. (2022); Doyle &amp; McCutcheon (2015)"),
 (False, "Rinse the catheter. Repeat only if you still hear mucus, up to three passes.", "Each pass adds harm.", "College of Respiratory Therapists of Ontario [CRTO] (2010), to rinse and repeat; National Tracheostomy Safety Project (2013), for three passes"),
 (False, "Suction the mouth last, with a Yankauer. Never put a catheter that has been in the mouth into the tube.", "Mouth germs cause pneumonia.", "Standard nursing practice"),
 (False, "Return the oxygen to the ordered level. Listen to the chest. Put the humidity back. Do the after-care routine, throw away the catheter, and document.", "You need to know if it worked.", "College of Respiratory Therapists of Ontario [CRTO] (2010); National Tracheostomy Safety Project (2013); AARC (2004)"),
]) + '''
<p class="small">Source note: For the limit of three passes (step 12) and for turning the oxygen back down (step 14), we found no Ontario or Canadian source in December 2026. A British guideline is cited instead.</p>
{{tab:depth}}
<h3>Where the sources disagree</h3>
<ul>
<li><strong>Depth:</strong> older steps say to go in until you feel resistance, then pull back about 1 cm (Doyle &amp; McCutcheon, 2015). That is deep suction. The newer guideline says shallow first, and deep only if shallow does not work (Blakeman et al., 2022).</li>
<li><strong>Pressure:</strong> Canadian teaching uses 80 to 120 mmHg (Doyle &amp; McCutcheon, 2015). The American guideline sets a ceiling of 200 mmHg for adults, and also says as low as possible (Blakeman et al., 2022). A ceiling is not a goal.</li>
<li><strong>Sterile or clean:</strong> no study has compared the two for client outcomes. The guideline still chooses sterile for open suction (Blakeman et al., 2022). At home, people use clean technique (Nova Scotia Health, 2026).</li>
<li><strong>Saline:</strong> a review of 16 studies of clients on ventilators found more harm than benefit. Saline brought up more mucus, but in several studies the oxygen level fell and took longer to recover (Chang et al., 2023). Do not use it as a routine. Thick mucus needs <strong>humidity</strong>, and fluids if they are allowed.</li>
</ul>
{{fig:suction_port}}
{{fig:closedsuct}}
<p><strong>Closed suction</strong> (<a href="#fig-closedsuct">{{ref:closedsuct}}</a>) is used mostly with a ventilator. The same rules apply: need, size, depth, time and oxygen. Pull the catheter all the way back into its sleeve when you finish. A catheter left in the tube blocks the air.</p>
''' + box("life", "tracheostomy suction at every age", '''<ul>
<li><strong>Infants and children:</strong> keep the pressure under 120 mmHg (Blakeman et al., 2022). Pre-measure the depth for every child, and post it at the bedside. The heart slows easily.</li>
<li><strong>Older adults and people with heart disease:</strong> low oxygen can set off an irregular heartbeat. Give more rest between passes.</li>
<li><strong>Dementia or fear:</strong> show the catheter, count aloud, and stop when you said you would.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p><strong>A catheter that will not pass is an emergency.</strong> Go to the steps in Section 16.6. Get help now for an SpO₂ that does not recover, a slow or irregular pulse, or fresh blood. Report the same shift: mucus that is thicker, green, bloody or foul, suction that is needed more often, or a fever.</p>
''' + sbar("\"This is Ingrid, RPN at the rehabilitation hospital. Mr. Pascal Etienne needs suction much more often, and his mucus has changed.\"",
"\"He has had his tracheostomy for five months. He usually clears it himself, and needs suction about once a shift.\"",
"\"Since noon I have suctioned him five times. The mucus is thick and green, and it was thin and white yesterday. His temperature is 38.3, respirations 24, pulse 102, and SpO₂ 92% on his usual 28%. The catheter passes easily. I hear coarse crackles on the right.\"",
"\"I think he has a chest infection. I'd like the RN and the physician to assess him now. Do you want a sputum culture before antibiotics start?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1105 Mucus heard in tube, coarse sounds over trachea, weak cough. Resp 22, pulse 88, SpO₂ 93% on 28% humidified oxygen. Extra oxygen per directive. Open suction with sterile technique, 12 Fr catheter, size 8 tube, 100 mmHg, to 10 cm (tube length), 2 passes of 8 s, 1 min apart. Moderate thick white mucus, no blood. Lowest SpO₂ 91%, pulse 88–96, regular. 1112 Resp 18, SpO₂ 96% on 28%, chest clear at both sides. Humidifier water refilled. Client gave thumbs up. ——— I. Magnusson, RPN")
