from lib import steps, box, table, doc, sbar, skill_open

POL = "Agency policy"
WA = "Western Australia Department of Health (2025)"
DM = "Doyle &amp; McCutcheon (2015)"
ISL = "Island Health (2021)"
FHP = "Fraser Health (2023b)"
FHC = "Fraser Health (2023a)"
BEBA = "Berta (2020)"
HSE = "HSE (2026)"

REMOVE = skill_open('''<p>Looking at an IV site takes 20 seconds. It finds problems while they are still small. Taking out a catheter that is not needed is the best way to prevent them.</p>{{fig:infiltrated}}''',
 "site checks and removal", '''<p>Checking and removing a peripheral IV are not controlled acts. Find out first why the IV is there. Do not remove it only because it is inconvenient: a client with chest pain, a seizure risk or a transfusion under way may need the access. Central lines are different. They are removed only by trained staff under policy.</p>''',
 ["Good light", "Clean gloves", "Sterile gauze and tape", "Adhesive remover if the skin is fragile", "Swab for culture, if there is pus and it is ordered", "Replacement IV supplies, if the client still needs an IV"]) + '''
<h2 id="{ID}-often">How often to check</h2>
''' + table("Table 14.21 How often to check a peripheral IV site", ["Client", "At least"], [
 ("Alert adult, ordinary fluid, can tell you about pain", "Every 4 hours"),
 ("Critically ill, sedated, confused, numb arm, or IV over a joint", "Every 1 to 2 hours"),
 ("Newborn or child", "Every hour"),
 ("A drug that can destroy tissue (a vesicant)", "Every 30 minutes, or more often"),
 ("A drug that narrows the vessels (such as norepinephrine), or vesicant chemotherapy that is given in short infusions", "Every 6 to 10 minutes (Fraser Health, 2023b), or as your policy says"),
 ("Locked IV, not in use", "Every shift, and at each flush"),
 ("Client at home", "Each visit. Teach the client to look every day."),
], "Sources: Fraser Health (2023b); Ernstmeyer &amp; Christman (2023). Other guidance asks for a check on every shift (Western Australia Department of Health, 2025) or twice a day (HSE, 2026). Follow agency policy.") + '''
<p><strong>Look</strong> for redness, swelling, leaking, a loose or wet dressing (<a href="#fig-site_problems">{{ref:site_problems}}</a>). <strong>Feel</strong> for warmth, cold, hardness and a cord. <strong>Ask</strong>, "Is it sore?" <strong>Compare</strong> with the other arm. On brown or black skin, redness is harder to see, so rely on warmth, swelling and pain.</p>
{{fig:site_problems}}
''' + table("Table 14.22 Grading a site problem", ["Grade", "Phlebitis (inflamed vein)", "Infiltration (fluid in the tissue)"], [
 ("0", "No signs", "No signs"),
 ("1", "Redness, with or without pain", "Pale, cool, swelling less than 3 cm"),
 ("2", "Pain with redness or swelling", "Swelling 3 to 15 cm"),
 ("3", "As above, with a red streak and a cord that you can feel", "Swelling more than 15 cm, skin looks see-through, some pain, perhaps numb"),
 ("4", "Cord longer than 3 cm, or pus", "Tight, leaking or bruised skin, poor circulation, strong pain. <strong>Any</strong> leak of blood or of a drug that harms tissue is grade 4"),
], "Short form of the scales in Fraser Health (2023b), which come from the Infusion Nurses Society. Other scales exist. Use the one that your agency charts.") + box("canada", "Change it by the date, or only when needed?", '''<p>This question is open, and your policy decides.</p>
<ul>
<li>A Cochrane review of 14 studies with more than 11,000 people compared a change every 3 to 4 days with a change only when there was a problem. It found no clear difference in bloodstream infection or death. Catheters that were left in blocked or leaked a little more often, and cost less. Most of the evidence was of low certainty (Charles et al., 2026).</li>
<li>A very large Swiss hospital study saw more bloodstream infections when routine changes every 96 hours were stopped. The numbers were small: 0.90 against 0.13 for every 10,000 catheter days (Buetti et al., 2021).</li>
<li>The 2011 United States guideline says not to change adult catheters more often than every 72 to 96 hours, and calls "only when needed" an unresolved question (O'Grady et al., 2011). Western Australia's 2025 guideline still asks for removal by 72 hours.</li>
<li>The World Health Organization accepts either way for adults, as long as the site is checked at least once a day (WHO, 2024).</li></ul>
<p>All sides agree on this: <strong>check the site well, and take the catheter out the same day that it stops being needed.</strong> Replace one that went in during an emergency as soon as you can, within 24 hours (HSE, 2026).</p>''') + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 14.23 Assessing and removing a peripheral IV (★ critical step)", [
 (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Check the order or the reason, the next IV drug, and any blood thinner.", "If the client will need another IV tonight, plan it now.", "LHSC (2025d), for blood thinners; Doyle &amp; McCutcheon (2015)"),
 (True, "<strong>Look, feel, ask and compare</strong> through the clear dressing. Grade what you find.", "Pain is often the first sign. Nothing later in this table will find a leak that you missed here.", "LHSC (2025e); Fraser Health (2023b); HSE (2026)"),
 (True, "<strong>If there is a problem, stop the infusion first.</strong> Then decide if it is extravasation. If it is, go to the box below, and <strong>do not pull the catheter yet</strong>.", "An antidote may have to go in through the same catheter.", "Tarpey et al. (2023)"),
 (False, "Clean your hands and put on gloves. Close the clamps. Open the gauze.", "There will be a drop of blood.", "HSE (2026); Doyle &amp; McCutcheon (2015)"),
 (False, "Hold the hub still. Peel the dressing and tape toward the site, low and slow.", "Peeling straight up can tear thin skin.", "LHSC (2025c), for central lines; Doyle &amp; McCutcheon (2015)"),
 (False, "If you see pus, ask for an order for a swab.", "Germs that are found can be treated.", FHP),
 (False, "Hold gauze over the site <strong>without pressing</strong>. Pull the catheter straight out, slowly, level with the skin (<a href=\"#fig-removal\">{{ref:removal}}</a>).", "Pressing while it slides out hurts and scrapes the vein.", "LHSC (2025d), for central lines; Doyle &amp; McCutcheon (2015)"),
 (False, "Then press for 2 to 3 minutes, or at least 5 if the client takes a blood thinner.", "This prevents a bruise.", "Liu (2025); Doyle &amp; McCutcheon (2015)"),
 (True, "<strong>Look at the catheter. Is it whole, with a smooth tip?</strong> If a piece is missing, press on the vein above the site, keep the client still, and call for help at once.", "A broken piece can travel to the heart or lungs.", "Ontario Ministry of Health (2023); Wang et al. (2024); LHSC (2025d); HSE (2026)"),
 (False, "Cover with clean gauze and tape. Put the catheter in the sharps container, if your policy asks for it.", "The hole can let in germs until it closes.", "HSE (2026); LHSC (2025d); Doyle &amp; McCutcheon (2015)"),
 (False, "Complete your after-care routine (Section 1.1). Ask the client to report pain, redness or swelling (<a href=\"#fig-infiltrated\">{{ref:infiltrated}}</a>). Check the site for 2 days.", "Phlebitis can show up after the catheter is out.", HSE + "; CNO ({y:documentation})"),
]) + '''
<p class="small">Source note: For steps 5 and 9, no open Ontario or Canadian guideline, standard or policy was found in December 2026. The Irish health service, a medical manual and a Canadian open textbook are cited instead. LHSC presses for at least 5 minutes, but that is after a central line.</p>
{{fig:removal}}
''' + box("safety", "Extravasation: first steps", '''<p>Extravasation is a leak of a drug that can kill tissue, such as norepinephrine, concentrated potassium or calcium, strong glucose, or some chemotherapy.</p>
<ol><li><strong>Stop the infusion.</strong></li>
<li><strong>Leave the catheter in. Do not flush.</strong></li>
<li>Disconnect the tubing. With a small syringe, try to draw back the drug.</li>
<li>Call the prescriber and pharmacy now. Ask about an antidote.</li>
<li>Take the catheter out when they say so. Do not press hard.</li>
<li>Raise the arm. Mark the edge with a pen. Measure, and take a photo if policy allows.</li>
<li><strong>Ask: warm or cold?</strong> It depends on the drug. The wrong one can make the damage worse.</li></ol>
<p>Sources: Ernstmeyer and Christman (2023); Tarpey et al. (2023).</p>''') + box("life", "site checks", '''<ul>
<li><strong>Infants and children:</strong> they may only cry or stop using the hand. Uncover the site each hour. Never hide it under a bandage that you cannot open.</li>
<li><strong>Older adults:</strong> loose skin can hold a lot of fluid before it looks swollen. Compare both arms.</li>
<li><strong>Confusion, stroke or nerve damage:</strong> the client may not feel pain. Check more often.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li>Extravasation, right away, and any infiltration of grade 3 or 4.</li>
<li>Phlebitis of grade 2 or more, pus, or fever.</li>
<li>Numbness, a cold hand, or a tight, very painful arm: this is urgent.</li></ul>
''' + sbar("\"This is Daniela Moretti, RN, on 5 East. Mrs. Petrosyan in bed 9 has a leak of calcium gluconate at her IV site.\"",
 "\"She was getting 1 g in 100 mL by a 22 gauge in the left forearm. About 40 mL went in before she said that it burned.\"",
 "\"The area is 5 by 4 cm, firm, pale and painful. Her fingers are warm, and she can move and feel them. I stopped it, left the catheter in, drew back, and did not flush.\"",
 "\"I need you to see her now. Do you want an antidote through this catheter? Pharmacy is on the other line about warm or cold. She also needs a new IV and a calcium plan.\"") + '''
<h2 id="{ID}-document">Documentation example</h2>
''' + doc("1500 L forearm IV (day 3): red, warm, sore 3/10, no cord or pus. Phlebitis grade 2. Infusion stopped. Catheter removed, tip intact. Pressure x 3 min, gauze applied. J. Roy, RN, aware. Client drinking well; Dr. Tran changed antibiotic to oral, no new IV needed. ——— Mika Laurent, BScN student")

CENTRAL = skill_open('''<p>A central line is a catheter whose tip lies in a large vein near the heart (<a href="#fig-cvc_types">{{ref:cvc_types}}</a>). A peripherally inserted central catheter (PICC) is one kind: it goes in at the upper arm (<a href="#fig-picc_drawing">{{ref:picc_drawing}}</a>). An implanted port is another: it sits fully under the skin (<a href="#fig-port">{{ref:port}}</a>). These lines last for weeks or longer and can carry strong drugs. They also give germs and air a short road to the heart.</p>{{fig:picc_drawing}}''',
 "central lines", '''<p>You need an order or directive for the flush, and training and certification from your employer. Policies differ on who does this care, and on what an RPN may do with a central line. Read yours. Placing and removing central lines is for specially trained staff. Students do this skill only beside a qualified nurse.</p>''',
 ["Central line dressing kit or sterile tray", "Masks for you, the client and anyone close", "Clean gloves and sterile gloves", "2% chlorhexidine in 70% alcohol swabsticks (2 or 3)", "Skin barrier film", "Securement device", "Clear dressing with a chlorhexidine pad, unless the client is allergic to it", "New cap for each lumen", "10 mL size syringes of 0.9% sodium chloride, 2 to 3 for each lumen", "Measuring tape"]) + '''
<h2 id="{ID}-types">Know the line</h2>
{{fig:cvc_types}}
{{fig:port}}
<p>A <strong>midline</strong> looks like a PICC, but its tip ends in the upper arm. It is not a central line. Never guess. Read the insertion record. Before first use, the tip must have been confirmed, often by X-ray. For a PICC:</p>
<ul><li>no blood pressure, needle or tourniquet on that arm (Alberta Health Services, 2025)</li>
<li>no scissors near the line</li>
<li>a cap on every lumen, and clamps closed when not in use</li>
<li>no heavy lifting, no swimming, and a waterproof cover in the shower.</li></ul>
''' + table("Table 14.24 Usual care times for central lines in adults", ["Care", "Usual time", "Source"], [
 ("Clear dressing", "At least every 7 days, and <strong>at once if it is wet, loose or soiled</strong>", "Buetti et al. (2022); Fraser Health (2023a)"),
 ("Gauze dressing", "At least every 2 days. Some hospitals change it every day", "Buetti et al. (2022); Ontario Health atHome (2025); LHSC (2025a)"),
 ("Cap", "Every 7 days, and if it holds blood or is taken off", "Fraser Health (2023a)"),
 ("Flush, in use", "10 mL before. 10 to 20 mL after. 20 mL after blood or a blood sample", "Fraser Health (2023a); Ontario Health atHome (2025)"),
 ("Flush, not in use", "At home: PICC every 7 days, port every 4 weeks. In hospital, a PICC may be flushed every 12 hours", "Ontario Health atHome (2025); Fraser Health (2023a)"),
 ("Heparin lock", "Only if it is ordered", "Ontario Health atHome (2025); López-Briz et al. (2022)"),
], "Follow agency policy. The place of care changes the schedule.") + '''
<p><strong>Why a chlorhexidine dressing?</strong> A pad or gel with chlorhexidine at the hole in the skin helps to keep germs out. A North American guideline recommends one for central lines in clients over 2 months of age (Buetti et al., 2022). The benefit is less clear for a long-term catheter whose site has healed. Never use one on a client who is allergic to chlorhexidine.</p>
{{fig:picc_check}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 14.25 Changing a PICC dressing and flushing the line (★ critical step)", [
 (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "<strong>Ask about allergy to chlorhexidine and tape.</strong>", "Chlorhexidine can, rarely, cause anaphylaxis.", "HSE (2026); LHSC (2025c)"),
 (False, "Read the insertion record: type, number of lumens, and the length outside the skin.", "You need the first measurement to see if it has moved.", "LHSC (2025c); Fraser Health (2023a)"),
 (False, "Lay the client down with the arm out from the body. Close doors and turn off fans.", "Moving air carries germs. Lying down lowers the risk from air in the line.", "LHSC (2023); Hamilton Health Sciences (2015), for drafts; McCarthy et al. (2016)"),
 (True, "<strong>Everyone close by puts on a mask.</strong> The client wears one, or turns the head away.", "Germs from the nose and mouth live on skin and grow on catheters.", "CANNT (2023); LHSC (2025a, 2025c); AboutKidsHealth (2021), only for turning the head away"),
 (True, "Clean your hands. Open the sterile supplies.", "Clean hands come before sterile supplies.", "CANNT (2023); LHSC (2025a, 2025c)"),
 (False, "Put on clean gloves. Peel the old dressing <strong>toward the site</strong>, holding the catheter still. Do not use scissors.", "Pulling away from the site can pull the catheter out.", "LHSC (2025a, 2025c); Hamilton Health Sciences (2015), for scissors; Standard nursing practice"),
 (False, "Look at and feel the site.", "Changes at the site can be the first sign of trouble.", "LHSC (2025c); Fraser Health (2023a), for the limits; HSE (2026); Toronto East Health Network (n.d.), for not pushing it back"),
 (True, "<strong>Measure the length outside the skin, and compare it with the length at insertion.</strong> If it has changed, do not use the line. Stop any infusion, secure the catheter as it is, and call.", "The tip may have left the large vein, and may have to be checked.", "LHSC (2025c); Fraser Health (2023a); HSE (2026)"),
 (True, "Never push it back in.", "The part that was outside is not sterile.", "Toronto East Health Network (n.d.)"),
 (False, "Take off the gloves. Clean your hands. <strong>Put on sterile gloves.</strong>", "From here on, the site and everything that touches it is sterile (Section 15.1). The 2011 United States guideline accepts clean gloves with a no-touch technique, so policies differ.", "LHSC (2025a, 2025c); O'Grady et al. (2011)"),
 (True, "<strong>Scrub with chlorhexidine and alcohol</strong> for 30 seconds, up and down, then side to side, over the whole area of the dressing. Use a second swab for the skin under the catheter, and for the catheter.", "Friction in two directions gets into the skin folds.", "LHSC (2025a, 2025c); LHSC (2025e), for 30 seconds; Fraser Health (2023a)"),
 (False, "<strong>Let it dry completely. LHSC waits at least 2 minutes.</strong> Do not blow or fan.", "Wet antiseptic under a dressing burns the skin, and it has not finished working.", "LHSC (2025a, 2025c); Fraser Health (2023a)"),
 (False, "Put skin barrier where the dressing will stick, but not under the chlorhexidine pad. Wait for 1 minute. Put on a new securement device.", "It protects the skin and holds the catheter still.", "LHSC (2025a, 2025c)"),
 (False, "Put the <strong>pad over the hole in the skin</strong>. Press the dressing down from the middle to the edges without stretching it. Write the date (<a href=\"#fig-picc_check\">{{ref:picc_check}}</a>).", "A stretched dressing blisters the skin.", "LHSC (2025a, 2025c)"),
 (False, "Get the flushes ready. Push the air out of each syringe. If a cap is due, fill the new one with saline first.", "Air in a new cap or a syringe would go into the central line.", "Standard nursing practice"),
 (True, "One lumen at a time: clamp, change the cap if it is due, and <strong>scrub for 15 seconds and dry</strong>. Never leave a lumen open.", "Germs on the hub go straight to the heart, and an open lumen can pull in air.", "CANNT (2023); LHSC (2023, 2024); Fraser Health (2023a); Island Health (2021); HSE (2026)"),
 (True, "Connect a <strong>10 mL size syringe</strong> with a twist. Then open the clamp.", "A smaller syringe pushes with more pressure.", "CANNT (2023); ISMP (2015)"),
 (True, "<strong>Draw back for blood.</strong> If there is none, do not use the line for drugs. Check for a closed clamp or a kink, and call.", "No blood return means that the line is not safe to use for drugs yet.", "CANNT (2023); Hoffmann-La Roche (2018); Ontario Health atHome (2025); Fraser Health (2023a); ISMP (2015)"),
 (True, "Then flush 10 mL, or 20 mL after blood, with push-pause. Stop if there is resistance, pain or swelling.", "A hard flush also means that the line is not safe to use yet.", "CANNT (2023); Hoffmann-La Roche (2018); Ontario Health atHome (2025); Fraser Health (2023a); ISMP (2015)"),
 (False, "Clamp and disconnect in the order that the cap needs. Do the same for each lumen. Secure the ends.", "A lumen that is never flushed will block.", "Ontario Health atHome (2025)"),
 (False, "Complete your after-care routine (Section 1.1). Chart the site, length, blood return for each lumen, flushes and next due date.", "The next nurse compares with your numbers.", "LHSC (2025c); Fraser Health (2023a); CNO ({y:documentation})"),
]) + '''<p class="small">Source note: some Ontario hospitals ask for more than steps 5 and 20. At London Health Sciences Centre, everyone within one metre of the open site also wears a gown, a cap and an eye shield (LHSC, 2025c), and each PICC lumen is flushed with 20 mL after blood sampling and each time a locked line is used (LHSC, 2025b). Follow your agency's policy.</p>
<p class="small">Source note: For step 9, no Ontario limit was found in December 2026, and policies differ. Fraser Health (2023a) stops the infusion at more than 4 cm out or 2 cm in. Alberta Health Services (2024) tells clients to call if the PICC looks longer than normal. LHSC procedures are for adult critical care, and CANNT is for adults on hemodialysis. Follow agency policy.</p>
''' + box("safety", "Air embolism: seal it first", '''<p>Air can be pulled into a central line that is open, cracked or just removed, above all when the client sits up and breathes in. <strong>Clamp the line, or cover the hole with an airtight dressing or your gloved hand. Then call the emergency team.</strong> Table 14.26 gives the signs, and the actions in order (McCarthy et al., 2016). The position on the left side is still taught and used, but the proof that it helps is weak (Davare et al., 2016). Give the oxygen by non-rebreather mask.</p>
<p>When a central line is taken out, the client lies flat and breathes out or bears down, and the hole gets an airtight dressing. The client then stays flat for 30 minutes (McCarthy et al., 2016). This is work for trained staff.</p>''') + '''
{{tab:air}}
''' + box("judge", "the client with a PICC uses drugs", '''<p>A client who injects drugs needs weeks of IV antibiotics through a PICC. Some staff want the line out. A Canadian study talked with clients who use drugs, and with their care providers. Most of the clients said that they had been watched more closely, and threatened with discharge, during past hospital stays. At those times, they were too sick to use the line at all. Some providers chose a weaker treatment or removed the PICC (Guta et al., 2021).</p>
<p>What changes in your care? Do the same line checks that you do for everyone, and say why: \"I check the length and the caps on every PICC.\" Ask about pain and withdrawal, and get them treated. Talk openly and without judgement about the risks of injecting into the line, safer ways, and medical alternatives, as the authors of the study suggest. If a cap is loose or the dressing has been opened, treat it as a line problem. Tell the team. The decision to keep or remove the line belongs to the client and the prescriber, and not to a rumour.</p>''') + box("life", "central lines", '''<ul>
<li><strong>Children:</strong> two adults, distraction, and smaller flushes by pediatric policy. Keep the line under clothing.</li>
<li><strong>Older adults:</strong> use adhesive remover. Skin tears let in germs.</li>
<li><strong>Kidney disease:</strong> a PICC can ruin veins that will be needed for a fistula. Ask the kidney team before one is placed. Dialysis catheters are only for dialysis staff.</li>
<li><strong>At home:</strong> teach the client to check each day, keep clamps with them, and call for fever, swelling or a wet dressing.</li></ul>''') + '''
<h2 id="{ID}-pn">When food goes through the line: parenteral nutrition</h2>
<p>Parenteral nutrition (PN, also called TPN) is a complete liquid diet that goes into a vein. It is for clients whose gut cannot be used. It is rich in sugar, amino acids, fat and electrolytes, so most of it goes through a central line. Germs grow well in it, and a wrong rate can do harm within hours. The points below come from Nova Scotia, British Columbia, Western Australia and the United Kingdom, so check each one against your agency's policy.</p>
<ul>
<li><strong>Two people check every new bag</strong> at the bedside: the client, the order against the label, each ingredient, the volume, the rate, the expiry time, and the pump (WA Country Health Service [WACHS], 2025). In Nova Scotia, the double check is done again at each handover and transfer (Nova Scotia Health, 2026). The order can change every day. If the bag leaks, or the fat has separated into a layer on top, do not hang it. Send it back to pharmacy.</li>
<li><strong>One lumen for PN, and nothing else.</strong> Label it. Do not give a medication or blood through it, and do not draw blood from it (WACHS, 2025).</li>
<li><strong>Always a pump, and always a filter</strong> with pores no larger than 1.2 microns. A person has died from an embolism after PN was given without one (Medicines and Healthcare products Regulatory Agency [MHRA], 2026).</li>
<li><strong>New tubing and a new filter with each new bag</strong> (MHRA, 2026). Finish or discard a bag within 24 hours. Do not disconnect it for a walk, a wash or most tests, because each break means a new bag and new tubing (Nova Scotia Health, 2026). If the line comes apart, do not reconnect it. Clamp and cap the catheter, and call (WACHS, 2025).</li>
<li><strong>Never speed it up to catch up</strong> (Doyle &amp; McCutcheon, 2015). If it is behind, tell the prescriber.</li>
<li><strong>Never let it stop suddenly.</strong> The body is still making insulin for all that sugar. Glucose can fall within 15 to 30 minutes (Nova Scotia Health, 2023). If the bag runs out or the line fails, call at once for an order for another sugar solution at the same rate. One policy uses 10% dextrose (WACHS, 2025), and an older textbook uses 5% (Doyle &amp; McCutcheon, 2015). Then test the glucose often.</li>
<li><strong>Watch:</strong> glucose before the first bag, and as often as ordered after that; temperature and the site, because fever may be the first sign of a line infection; weight each day; intake and output; and the blood work. Low phosphate, potassium or magnesium in the first days can mean refeeding syndrome (Section 8.6).</li>
</ul>
<p>The client may not eat for weeks. Mouth care matters more, not less (Section 4.3). Ask how the client is coping with meals that they can only watch.</p>
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Fever or chills</strong>, above all soon after a flush: think of a bloodstream infection.</li>
<li>Swelling of the arm, neck or face, or pain in the arm or shoulder: think of a clot.</li>
<li>No blood return, a lumen that will not flush, a leak, or a catheter that has moved.</li>
<li>A line that nobody needs. Ask every day, "Can it come out?" Every extra day is another chance for infection (HSE, 2026; WHO, 2026).</li></ul>
<h2 id="{ID}-document">Documentation example</h2>
''' + doc("1330 R arm double-lumen PICC dressing changed, sterile technique, masks worn. Site clean, no redness or pus. External length 3 cm, same as insertion. Chlorhexidine 2%/alcohol 70%, dried 2 min. New securement, chlorhexidine dressing and 2 caps. Both lumens: blood return, flushed with 10 mL 0.9% NaCl each, no resistance. Next due in 7 days. ——— Daniela Moretti, RN")

BLOOD = skill_open('''<p>A transfusion can save a life. The blood supply in Canada is very safe. The greatest danger at the bedside is a human one: <strong>giving the right blood to the wrong person</strong>. The checks are simple, and they must be done the same way every time.</p>{{fig:blood_bag}}''',
 "transfusion", '''<p>You need an order, and informed consent that the prescriber has obtained and charted (CNO, {y:consent}). In Canada, 2 regulated health professionals must be available during a transfusion, and many hospitals ask both to do the bedside check (Berta, 2020). Employer policy decides who may start blood. For an RPN, it also depends on how stable the client is (CNO, {y:rpn}). Students often watch and help with vital signs. Do not act as one of the two checkers unless your policy clearly allows it.</p>''',
 ["Order, signed consent, and a valid group and screen", "Working IV: 20 to 22 gauge suits most adults", "Blood set with a 170 to 260 micron filter (<a href=\"#fig-blood_chamber\">{{ref:blood_chamber}}</a>)", "0.9% sodium chloride, with its own line or flush syringes", "Pump that is approved for blood", "Vital signs equipment", "Gloves", "Reaction kit or forms"]) + '''
<h2 id="{ID}-know">What you need to know first</h2>
''' + table("Table 14.27 Common blood components", ["Component", "Usual time for an adult", "Remember"], [
 ("Red blood cells", "About 2 hours for one unit", "Must match the ABO and Rh rules. One unit at a time, then reassess."),
 ("Platelets", "About 60 minutes", "Kept at room temperature, so germs can grow. Use a new blood set."),
 ("Plasma", "30 to 120 minutes", "Watch for fluid overload and allergy."),
], "Every component must be finished within 4 hours of leaving the blood bank. Source: ORBCoN (2026).") + '''
<ul>
<li><strong>Only 0.9% sodium chloride</strong> may share the line. Glucose can burst red cells. Ringer's lactate holds calcium, which can make blood clot. <strong>No drugs</strong> in the bag or the line.</li>
<li><strong>Some people refuse blood.</strong> Jehovah's Witnesses often do, for reasons of faith. Respect this, and tell the prescriber early so that other treatment can be planned.</li></ul>
{{tab:transfusion_time}}
{{fig:blood_chamber}}
''' + box("canada", "The 30-minute rule is now 60 minutes", '''<p>You may hear that red cells must be back in the blood bank within 30 minutes. That was the old Canadian rule. Canadian research found no more growth of bacteria in red cells after 60 minutes at room temperature than after 30 (Ramirez-Arcos et al., 2016). Now an unused unit of red cells may go back into stock if the bag is intact and looks normal. It must also have been kept at the right temperature, or have been <strong>out of controlled storage for no more than 60 minutes</strong> (Newfoundland and Labrador Provincial Blood Coordinating Program [NLPBCP], 2021; Rotin &amp; Mack, 2025).</p>
<p>This is a limit for the blood bank, not extra time for you. Ontario guidance is to return blood as soon as possible (ORBCoN, 2026), and some hospitals also check the temperature of the unit. The 4-hour limit still runs from the time of issue. Platelets and plasma have their own storage rules, so ask the blood bank.</p>''') + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 14.29 Giving a transfusion (★ critical step)", [
 (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "<strong>Check the order, the consent, and the group and screen.</strong>", "Blood given without consent, or against a refusal, cannot be taken back.", BEBA + "; CNO ({y:consent})"),
 (False, "Ask about past reactions and heart or kidney disease.", "Age, heart failure, kidney disease and extra fluid raise the risk of fluid overload. Tell the prescriber.", BEBA),
 (False, "<strong>Get everything ready before you ask for the blood:</strong> a working IV, the blood set, saline, the pump, and the second checker.", "The 4-hour clock starts when the blood leaves the blood bank.", BEBA + "; ORBCoN (2026)"),
 (False, "Take temperature, pulse, breathing rate, blood pressure and oxygen saturation <strong>within the 30 minutes before the start</strong>. If there is already a fever, ask before you go on.", "You cannot see a change without a baseline.", BEBA),
 (False, "Teach the client to call at once for chills, itching, trouble breathing, back pain, pain at the site, or a feeling that something is wrong.", "The client often notices first.", BEBA),
 (False, "Pick up one unit. <strong>Start it without delay.</strong> If you cannot, send it back to the blood bank at once. Never put it in a ward fridge.", "Blood that gets warm grows germs. After 60 minutes out of controlled storage, an unused red cell unit usually has to be thrown away.", BEBA + "; ORBCoN (2026); NLPBCP (2021); Rotin &amp; Mack (2025)"),
 (True, "<strong>At the bedside, with a second checker if policy asks: the client spells their name and says their date of birth.</strong> Match the full name and number on the armband, the order, the blood label and the chart label (<a href=\"#fig-blood_check\">{{ref:blood_check}}</a>). All letters and numbers must match.", "This is the last chance to catch a mix-up. At the desk, it does not count.", BEBA + "; ORBCoN (2026)"),
 (False, "If the client cannot answer, match the armband to the order and the labels with the second checker, as your policy says. <strong>No armband, no blood.</strong>", "This client cannot catch a mix-up for you.", BEBA),
 (True, "Check the <strong>blood group</strong> of the client and the unit, the <strong>unit number</strong> on the bag and papers, and the <strong>expiry</strong> (<a href=\"#fig-blood_bag\">{{ref:blood_bag}}</a>).", "A wrong ABO group can kill.", BEBA),
 (True, "Look for clots, leaks or odd colour.", "Any of these can mean that the blood is not safe.", BEBA),
 (True, "<strong>If anything does not match, do not start.</strong> Call the blood bank.", "The blood bank has to solve it before anything is given.", BEBA),
 (False, "Clean your hands and put on gloves. Look at the site. Scrub the cap for 15 seconds, let it dry, and flush with saline.", "The IV must work before the blood goes up.", BEBA + ", for a working IV; " + HSE),
 (False, "Prime the blood set with blood. If you primed with saline, run blood through to the end of the tubing first. Scrub the cap again, and connect.", "If saline fills the tubing, the client gets less blood than you think.", BEBA + "; ORBCoN (2026)"),
 (True, "<strong>Start at 50 mL/h for the first 15 minutes (<a href=\"#fig-blood_pole\">{{ref:blood_pole}}</a>), and stay with the client.</strong>", "The most serious reactions often start early, after a small amount. The first 15 minutes are a test dose of about 12.5 mL.", BEBA + "; ORBCoN (2026)"),
 (False, "Keep the label on the bag until the end.", "The label ties this unit to this client.", "Berta (2020); ORBCoN (2026)"),
 (True, "<strong>Take vital signs at 15 minutes.</strong> If all is well, go up to the ordered rate.", "This is a Canadian standard.", BEBA + "; ORBCoN (2026)"),
 (False, "Go on checking as policy says, often every hour, and at the end. Check older clients and those with heart disease more often.", "Overload can come on slowly.", BEBA),
 (True, "<strong>Finish within 4 hours of issue.</strong> If some is left at 4 hours, stop and discard it as policy says. Change the set after 4 units or 4 hours.", "Germs grow in warm blood.", BEBA + "; ORBCoN (2026)"),
 (False, "Flush the line with saline. Take the last vital signs. Keep watching for at least 30 minutes.", "Reactions can start up to 4 hours later, and breathing trouble up to 24 hours later.", BEBA + "; ORBCoN (2026)"),
 (False, "Complete your after-care routine (Section 1.1). Chart the unit number, start and end times, volume, vital signs, and how the client felt. Put the chart label in the record. Give written advice to those who go home.", "Every unit must be traceable from donor to client.", BEBA),
]) + '''
{{fig:blood_check}}
{{fig:blood_pole}}
<h2 id="{ID}-reaction">If you suspect a reaction</h2>
<p>A fever is a temperature of 38 °C or more <strong>and</strong> at least 1 °C above the baseline (Berta, 2020). Take any new sign seriously. Stop first, and think after.</p>
{{tab:reaction}}
''' + table("Table 14.31 Reactions: what you see, and what it may be", ["Signs", "It may be", "Remember"], [
 ("Fever of 38 to 38.9 °C, no other sign", "Simple fever reaction", "Stop and call. The prescriber may allow a restart."),
 ("<strong>Fever of 39 °C or more, shaking chills, or fever with any other sign;</strong> back pain, red urine, low blood pressure", "Wrong blood (hemolysis), or germs in the bag", "Emergency. Never restart. Keep the bag. Cultures and antibiotics may be ordered."),
 ("Hives or itching on less than two thirds of the body, nothing else", "Mild allergy", "Stop and call. It may be restarted with an order."),
 ("Hives on two thirds of the body or more, nothing else", "Wider allergy", "Stop and call. Do not restart this unit."),
 ("Hives with trouble breathing, swelling of the face, low blood pressure", "Anaphylaxis", "Emergency. Epinephrine (Section 19.5)."),
 ("Short of breath, <strong>high</strong> blood pressure, crackles, during the unit or up to 12 hours after", "Too much fluid (TACO)", "Sit the client up. Oxygen. A diuretic may be ordered."),
 ("Short of breath, <strong>low</strong> blood pressure, fever, within 6 hours", "Lung injury (TRALI)", "Emergency. May need a ventilator."),
], "TACO: transfusion-associated circulatory overload. TRALI: transfusion-related acute lung injury. Source: Berta (2020).") + box("judge", "\"It's only a chill\"", '''<p>Ten minutes into a unit, a client says that they feel cold and asks for a blanket. The temperature is 37.2 °C, up from 36.8 °C. This does not meet the definition of fever. Shaking chills count as a high-risk sign without any fever, and some reactions begin with a vague bad feeling. Stop the blood, keep the vein open with saline, take all vital signs, check the armband against the label again, and call. A unit that is stopped for nothing costs an hour. A unit that goes on can cost a life.</p>''') + box("rn", "Who will not tolerate the volume?", '''<p>The order gives a rate. You still have to decide if this client can take it. Assess for <strong>TACO</strong> (too much fluid) before you send for the unit, and not after it arrives.</p>
<p><strong>Risk factors:</strong> older age, past heart failure or heart attack, a weak left ventricle, poor kidney function, and more fluid in than out (Berta, 2020).</p>
<p><strong>If there is a risk, call the prescriber first and ask:</strong></p>
<ul><li>Does the client need a second unit, or can we give one and reassess?</li>
<li>Can it run more slowly, up to the 4-hour limit? Can the blood bank divide the unit?</li>
<li>Is a diuretic needed before the blood? By vein, furosemide works fully in 20 to 60 minutes (Berta, 2020).</li>
<li>Can the other IV fluid stop while the blood runs?</li></ul>
<p><strong>During the unit,</strong> listen to the chest with each set of vital signs. <strong>TACO or TRALI?</strong> Both bring sudden trouble breathing. High blood pressure and crackles after a lot of fluid point to TACO. Low blood pressure, within 6 hours, points to TRALI. Fever can come with either. A diuretic helps TACO, and its value in TRALI is uncertain (Berta, 2020), so report the blood pressure and the fluid balance in your first sentence. For either one, stop the blood and do not restart it.</p>''') + box("life", "transfusion", '''<ul>
<li><strong>Children:</strong> volume is ordered in mL/kg. The first 15 minutes run at 1 mL/kg/h, up to 50 mL/h (Berta, 2020). Blood may come in small bags.</li>
<li><strong>Older adults, under 50 kg, heart or kidney disease:</strong> one unit at a time, slowly, up to 4 hours. Ask about a diuretic before the unit.</li>
<li><strong>Pregnancy, or possible future pregnancy:</strong> Rh and other antibodies matter for the baby. Tell the blood bank.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li>Every suspected reaction, even a mild one, to the prescriber and to the blood bank.</li>
<li>Any mismatch in a name or number, even if it looks like a typing error.</li>
<li>Blood that leaked into the tissue: stop, do not flush, and call. Raise the arm and do not press on it (ORBCoN, 2026).</li></ul>
''' + sbar("\"This is Daniela Moretti, RN, on 5 East. Mr. Baranov in bed 2 may be having a transfusion reaction. Please come now.\"",
 "\"He is 68, with a hemoglobin of 66 g/L from a bleeding ulcer. His first unit of red cells started at 1410. About 12 mL went in.\"",
 "\"At 1425 he has shaking chills and back pain. Temperature 38.4 °C, up from 36.9 °C. Pulse 112, blood pressure 98/56, breathing rate 24, saturation 94% on room air.\"",
 "\"I have stopped the blood and am running saline through new tubing. The name and unit number match. Please see him now. I will call the blood bank. What blood work do you want?\"") + '''
<h2 id="{ID}-document">Documentation example</h2>
''' + doc("Unit issued 1400. 1405 T 36.8, P 84, BP 124/72, R 16, SpO2 97% RA. Consent on chart. Red cells, unit C0000 26 123456, group and patient ID checked at bedside with S. Gauthier, RN; client spelled name, gave DOB. 1410 started at 50 mL/h, 20 G R forearm. Stayed x 15 min. 1425 T 36.9, P 82, BP 126/70, R 16, SpO2 97%: no symptoms, rate to 150 mL/h. 1630 finished, 290 mL, line flushed. T 36.8, P 80, BP 128/72, R 16, SpO2 97%. 1700 no symptoms, feels well. Chart label filed. ——— Daniela Moretti, RN")
