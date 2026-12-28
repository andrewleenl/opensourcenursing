from lib import steps, box, table, doc, sbar, skill_open

CNOM = "CNO ({y:medication})"
CNOD = "CNO ({y:documentation})"
TRU = "Thompson Rivers University (TRU, 2018)"
SNP = "Standard nursing practice"
BC = "BC College of Nurses and Midwives (BCCNM, 2026a)"
TIM = "Apotex (2023)"
CIPRO = "Novartis Pharmaceuticals Canada (2017)"
FLON = "GlaxoSmithKline Consumer Healthcare (2019)"
STER = "Galderma Canada (2022)"
PATCH = "Alberta Health Services (AHS, 2021)"
FENT = "Teva Canada (2022)"
NTP = "USpharma (2019)"
EYEAB = "MyHealth.Alberta.ca (2024a)"
EYEAHS = "AHS (2022)"
EARAHS = "AHS (2023a)"
NOSEAHS = "AHS (2023b)"

TOPICAL = skill_open(
 '<p><strong>Topical</strong> medications act on the skin where you put them: creams, ointments, lotions, gels and powders. A <strong>transdermal patch</strong> is different. It sits on the skin, but the medication goes into the blood and acts on the whole body, for hours or days. A patch is as powerful as a tablet, and its errors are easy to miss.</p>{{fig:patch_clear}}',
 "Topical medications and patches", '''<p>Putting medication on the skin is not a controlled act. You need an order for a prescription product, and for every product in a hospital (CNO, {y:medication}). Opioid patches are controlled substances, so they need a client-specific order, a count, and whatever witness your policy asks for. Some creams go into a wound below the skin. For that care, see Chapter 15.</p>''',
 ["MAR and the product", "Gloves: clean for intact skin, sterile if policy asks for them on broken skin", "Water, a soft cloth and a towel", "Tongue depressor or cotton-tipped applicator, to take cream from a jar", "For a patch: scissors or clippers for hair, a sticker label if policy uses one, and a secure container for the used patch", "A witness for an opioid patch, if policy asks for one"]) + '''
<h2 id="{ID}-cream">Steps: creams, ointments and lotions</h2>
''' + steps("Table 12.17 Applying a topical medication (★ critical step)", [
 (False, "Do the routine in Table 12.6, with three checks and two identifiers.", "Sets up safe care.", "Section 12.1"),
 (False, "Read how much to use: a “thin layer” is not the same as “apply generously”.", "The amount is part of the dose.", BC + "; " + TRU),
 (False, "Put on gloves. Uncover only the area that you need.", "Gloves protect the client from germs. They also protect <strong>you</strong> from the medication, which can go through your skin.", TRU),
 (True, "Look at the skin: colour, warmth, swelling, broken areas, rash. If there is something new, stop and report it.", "Broken or inflamed skin absorbs more medication, and a rash may be a reaction to it.", STER),
 (False, "Gently wash off the old layer with water and a soft cloth. Pat dry. If the skin is very dry, apply the cream while it is still slightly damp.", "Old cream blocks the new dose. Damp skin holds moisture.", TRU),
 (False, "Change your gloves, with hand hygiene between.", "Used gloves carry old medication and germs.", TRU),
 (False, "Take the cream from a jar with a clean tongue depressor. Do not put gloved fingers into the jar.", "The whole jar can become contaminated.", TRU),
 (False, "Warm it in your gloved hands, then smooth it on with long, even strokes, in the direction of the hair. Do not rub hard.", "Rubbing against the hair irritates the follicles.", TRU),
 (False, "Cover the area only if the order says so. Do not put a tight dressing over a steroid cream.", "A cover that keeps the air out increases how much medication goes into the blood.", STER),
 (False, "Take off your gloves and clean your hands. Document the product, the site, and how the skin looks.", "The next nurse needs to know whether the skin is better or worse.", TRU + "; " + CNOD)]) + '''
<h2 id="{ID}-patch">Steps: changing a transdermal patch</h2>
<p>A common and serious mistake is to add a new patch and leave the old one on. Patches can be clear, small, or hidden on the back (<a href="#fig-patch_clear">{{ref:patch_clear}}</a>). A used patch is still dangerous: 10% to 95% of the medication can be left in it (AHS, 2021).</p>
''' + steps("Table 12.18 Changing a transdermal patch (★ critical step)", [
 (False, "Do the routine in Table 12.6.", "Sets up safe care.", "Section 12.1"),
 (True, "For an opioid patch, first check <strong>sedation and breathing</strong> (Section 7.5), and check that the client has been taking opioids regularly. If they have not, do not apply it, and call the prescriber. If the client is hard to wake or is breathing slowly, <strong>take off every opioid patch and call for help</strong>.", "A fentanyl patch can stop the breathing of a person who is not used to opioids.", FENT + "; " + PATCH),
 (True, "Put on gloves. <strong>Find and remove the old patch.</strong> Look where the MAR says it is, then check the rest of the skin, including folds.", "Two patches give a double dose.", PATCH + "; " + FENT),
 (True, "If the old patch is missing, <strong>do not put on a new one yet</strong>. Search all of the skin, the bed and the clothes, and assess the client. Report it, call the prescriber, and follow the new plan.", "A new patch could give a double dose. A lost opioid patch can harm a child, a visitor or a pet, or it may have been taken.", "Institute for Safe Medication Practices Canada (ISMP Canada, 2016a)"),
 (True, "Fold the old patch in half with the <strong>sticky sides together</strong>. Put it straight into the secure container, with a witness if policy says so. Never cut it.", "The medication left in it can poison someone.", PATCH + "; " + FENT),
 (False, "Look at the old site, and report any rash (<a href=\"#fig-patch_rash\">{{ref:patch_rash}}</a>). Choose a <strong>new</strong> site: flat, dry, intact, with little hair, on the chest, back, flank or upper arm. Read the product's own rules about sites.", "The same site absorbs too much and becomes sore.", PATCH),
 (False, "Take off your gloves and clean your hands, with <strong>water only</strong> after an opioid patch. Put on clean gloves.", "Used gloves soil the new site.", FENT + ", for water only; " + SNP),
 (False, "Clean the skin with <strong>water only</strong> for an opioid patch, and dry it well. No soap, alcohol, oil or lotion. If there is hair, clip it.", "These products change how much medication goes through the skin. Shaving makes tiny cuts.", FENT + "; " + PATCH),
 (False, "If policy asks for a label, write the date, time and your initials on a <strong>sticker</strong> before you apply it. Do not cover the printing on the patch.", "Makers generally advise against writing on a patch, because the pen or ink can damage it.", PATCH),
 (False, "Peel off the backing without touching the sticky side.", "Medication on your fingers goes into you, not the client.", TRU),
 (False, "Place the patch and press it flat with the palm of your hand. Hold a fentanyl patch for at least <strong>30 seconds</strong>. Check that all the edges are sealed (<a href=\"#fig-patch_apply\">{{ref:patch_apply}}</a> shows a corner that has started to lift).", "A loose patch gives an uncertain dose, and it can fall off onto someone else.", FENT + "; " + PATCH),
 (False, "Take off your gloves. After an opioid patch, rinse your hands with <strong>water only</strong>.", "Soap and alcohol can help the medication to pass through your skin.", FENT),
 (False, "Document at once: the old patch removed and discarded, and the <strong>time, strength and exact site</strong> of the new one. Set the date of the next change.", "The next nurse must be able to find it.", PATCH + "; " + CNOD),
 (False, "Check on every shift that the patch is still there and still stuck. If an edge lifts, use first aid tape or a <strong>clear</strong> film. Never hide it under a dressing that you cannot see through.", "Hidden patches are forgotten.", PATCH)]) + '''
{{fig:patch_apply}}
{{fig:patch_rash}}
''' + box("safety", "Heat, MRI, shocks and scissors", '''<ul>
<li><strong>Heat:</strong> no heating pad, electric blanket, hot tub, sauna or sunbathing over a patch. In one study, a heating pad more than doubled the exposure to fentanyl (Teva Canada, 2022). Watch a client with a high fever closely.</li>
<li><strong>Magnetic resonance imaging (MRI):</strong> some patches have a metal layer that can burn the skin. Ask about patches before every scan. Remove the patch unless it is certain that it has no metal, and ask the prescriber about a replacement (Health Canada, 2005).</li>
<li><strong>Defibrillation and cardioversion:</strong> take off a nitroglycerin patch first (USpharma, 2019). In a cardiac arrest, pull it off with gloves and go on. Do not delay the shock.</li>
<li><strong>Cutting:</strong> never cut a patch, unless the maker's instructions say that you can. A cut patch can release too much (TRU, 2018; AHS, 2021).</li>
<li><strong>After a patch comes off:</strong> fentanyl keeps entering the blood from the skin. After an overdose, watch sedation and breathing for at least 24 hours, because naloxone wears off sooner (Teva Canada, 2022; Section 19.6).</li>
</ul>''') + box("deeper", "Patches do not all follow the same rules", '''<ul>
<li><strong>Nitroglycerin</strong> usually goes on for 12 to 14 hours and comes off for 10 to 12 hours. The break keeps it working, because the body gets used to it (USpharma, 2019). Both times must be on the MAR. This monograph allows the site to be shaved, but many patch instructions do not.</li>
<li><strong>Fentanyl</strong> is usually changed every 72 hours (Teva Canada, 2022), and <strong>buprenorphine</strong> every 7 days. One patch can overlap several nurses and several shifts.</li>
<li><strong>How soon can you use a site again?</strong> Sources differ: at least one week in one textbook (TRU, 2018), and three weeks in an opioid patch procedure (AHS, 2021). Follow the product's monograph.</li>
<li><strong>How long do you press?</strong> TRU (2018) says 10 seconds. The fentanyl monograph says 30.</li>
<li>In Ontario, the <strong>patch-for-patch</strong> rule means that most people must return used fentanyl patches to the pharmacy to get new ones (Tsang et al., 2017). Teach clients to save them in the way the pharmacy asks.</li>
</ul>''') + box("life", "skin medications and age", '''<ul>
<li><strong>Infants and children:</strong> the skin is thin, and the body is small for its skin area, so more medication is absorbed. Use thin layers and watch for licking. A used patch can kill a child.</li>
<li><strong>Older adults:</strong> fragile skin tears when a patch comes off. Peel slowly, and support the skin. People with less body fat may react differently to a patch.</li>
<li><strong>Clients with confusion:</strong> put the patch on the upper back, where it is harder to pull off (AHS, 2021).</li>
<li><strong>Darker skin:</strong> redness may be hard to see. Feel for warmth and swelling, and ask about itching.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report a missing patch, two patches found together, a rash, new sleepiness or confusion, slow breathing, and fever in a client with an opioid patch.</p>
''' + sbar("This is Delphine, RPN on 2 North. Mrs. Aydin in room 14 is hard to wake, and she is wearing two fentanyl patches. I need you at the bedside now.",
 "She is 78. Her patch of 25 mcg/h was due to be changed this morning. I found the new one on her left chest, and the old one still on her upper back.",
 "Sedation score 3: she opens her eyes when I shake her shoulder, then falls asleep. Respirations are 8, SpO₂ 89% on room air, pupils small.",
 "I have removed both patches, opened her airway, started oxygen, and called the rapid response team. Please bring naloxone.") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-09-16 0900 Fentanyl 12 mcg/h patch removed from right upper back, folded and placed in secure container, witnessed by L. Amoako, RN. Old site: skin intact, no redness. New fentanyl 12 mcg/h patch applied to left upper back, pressed 30 s, edges sealed. Next change 2026-09-19 at 0900. Pain 2/10, sedation score 1, respirations 14/min. Reminded client and daughter: no heating pad. — D. Rousseau, RPN")

EYE = skill_open(
 '<p>Eye drops and ointments treat infection, glaucoma, dryness and inflammation, and they open the pupil for an examination. The eye holds less than one drop, so a second drop at the same time is wasted. Technique matters for three reasons: to get the medication into the eye, to keep the bottle clean, and to keep the medication out of the rest of the body.</p>{{fig:eye}}',
 "Eye medications", '''<p>Eye medications are not controlled acts. A prescription product needs an order, and in a hospital every product does (CNO, {y:medication}). Write “left eye”, “right eye” or “both eyes” in full, never OS, OD or OU (ISMP Canada, 2025a). If you must flush a chemical out of an eye, that is an emergency: start flushing with water at once, and call for help. The steps are at the end of this section.</p>''',
 ["MAR, and drops or ointment labelled <strong>ophthalmic</strong> or “for the eye”", "Gloves, if there is discharge, or if policy asks for them", "Tissues or gauze, and warm water or saline to clean the lids", "The client's own bottle: never share one"]) + '''
{{fig:tear_system}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 12.19 Giving eye drops and ointment (★ critical step)", [
 (False, "Do the routine in Table 12.6.", "Sets up safe care.", "Section 12.1"),
 (True, "Check that the label says it is <strong>for the eye</strong>, and check <strong>which eye</strong>. Check the expiry date and the date that it was opened.", "Eye, ear and nose drops come in bottles that look alike. An open bottle does not stay clean for long. The label for timolol drops says one month.", BC + "; " + TIM),
 (True, "For a beta blocker drop such as timolol, ask about <strong>asthma (ever), COPD, heart failure and heart block</strong>, and count the heart rate. If there is any of these, or the rate is below the limit in the order, hold the drop and call. If the order gives no limit, ask for one.", "The drop reaches the blood. It can tighten the airways, slow the heart and make heart failure worse. Deaths have been reported.", TIM),
 (False, "Ask about contact lenses. Help the client to take them out, if the label says so. They can go back in after 15 minutes, or as the label says. With an infected eye, the client should not wear them.", "Lenses can hold germs and medication against the eye.", EYEAB + "; Apotex (2023), for the 15 minutes"),
 (False, "Seat the client with the head back, or lying down. Give them a tissue. If both eyes need drops, start with the <strong>less affected</strong> eye.", "This lowers the chance of carrying an infection to the better eye.", EYEAHS),
 (False, "Clean your hands and put on gloves if needed. Wipe any discharge from the inner corner to the outer corner, with a clean piece of gauze for each wipe.", "Wiping outward keeps germs away from the tear duct.", "Section 4.8"),
 (False, "After wiping, change your gloves, with hand hygiene between. Do this again before the other eye.", "Used gloves carry germs to the bottle and the other eye.", SNP),
 (False, "Ask the client to look up. With one finger, pull the lower lid gently down to make a pouch.", "Looking up moves the sensitive cornea out of the way.", EYEAB),
 (True, "Hold the bottle above the pouch. <strong>Do not let the tip touch</strong> the eye, the lid, the lashes or your glove. Let <strong>one drop</strong> fall into the pouch (<a href=\"#fig-eye\">{{ref:eye}}</a>).", "Germs on the tip get into the drops. They can cause an infection that damages the eye, and even sight. One drop fills the eye.", TIM),
 (False, "Ask the client to close the eye gently, not to squeeze it. Wipe away any extra.", "Squeezing pushes the medication out.", SNP),
 (True, "For drops that affect the whole body, such as beta blockers for glaucoma, <strong>press gently on the inner corner of the closed eye (<a href=\"#fig-tear_system\">{{ref:tear_system}}</a>), or keep the eye gently closed, for at least 2 minutes</strong>.", "It stops the drop from draining into the nose and the blood, where a beta blocker can slow the heart and tighten the airways.", TIM + "; Zimmerman et al. (1984)"),
 (False, "If there is a second drop, wait <strong>at least 5 minutes</strong>, or longer if the label says so. Canadian timolol labels say <strong>at least 10 minutes</strong>. If the order does not say which goes first, ask pharmacy.", "A second drop washes out the first.", EYEAB + "; " + TIM + "; Sandoz Canada (2023)"),
 (False, "Give <strong>drops before ointment</strong>, at least 10 minutes apart. For ointment, put a thin line along the pouch, then ask the client to close the eye for 30 to 60 seconds.", "Ointment forms a layer that keeps drops out.", EYEAB),
 (False, "Warn the client that vision may be blurred. Keep them safe from falls, and no driving until it clears.", "Ointment and some drops blur vision.", EYEAB),
 (False, "Put the cap back on. Take off your gloves and clean your hands. Document the eye, the time, and how the eye looks.", "The next nurse can compare.", CNOD)]) + box("deeper", "How long to press on the tear duct", '''<p>In a study of timolol, a beta blocker for glaucoma, pressing on the tear duct or simply keeping the eyes closed cut the amount in the blood by more than 60% (Zimmerman et al., 1984). The Canadian label for one timolol product says 2 minutes (Apotex, 2023). That is the time in the steps above. A review suggests 5 minutes (Flach, 2008), and one handout says 30 to 60 seconds (MyHealth.Alberta.ca, 2024a). A Cochrane review found too little research to say whether teaching people a technique improves their eye health (Xu et al., 2017).</p>
<p>So the exact time is not settled. What is clear is why you do it: timolol can slow the heart and tighten the airways. Its label says that people who have asthma, <strong>or who have ever had it</strong>, must not use it. The same is true for severe chronic obstructive pulmonary disease (COPD), a slow heart rate (sinus bradycardia), sick sinus syndrome, second- or third-degree heart block, overt heart failure and cardiogenic shock. In milder COPD, it needs caution (Apotex, 2023). This is why the steps ask about these conditions, and count the heart rate, before the drop goes in.</p>''') + box("teach", "Keep the bottle clean", '''<p>In a study of 40 people who had trouble with their eye drops, about half contaminated the bottle tip when they used it (Davies et al., 2016). Ask the client to show you. These tips help: rest the hand on the forehead, lie down, use a mirror, or ask the pharmacy for a holder that fits over the bottle. Remind them to finish the treatment, to write the opening date on the bottle, and never to share it.</p>''') + box("life", "eye medications at every age", '''<ul>
<li><strong>Babies and young children:</strong> lay the child on the back. If the eyes are shut tight, put the drop in the inner corner and wait. It will run in when the eye opens. A second adult holds the child gently.</li>
<li><strong>Adults with tremor or arthritis:</strong> ask about a drop aid, or a once-a-day product.</li>
<li><strong>Older adults:</strong> the heart may respond strongly to beta blocker drops. Ask about dizziness and falls.</li>
</ul>''') + '''
<h2 id="{ID}-flush">When a chemical gets into an eye</h2>
<p>A cleaning product, a disinfectant or the wrong drops can burn an eye within minutes. Flush first, and ask questions while the water runs.</p>
<ol>
<li><strong>Start now, with the nearest clean water:</strong> an eyewash station, a tap, or a bag of normal saline with IV tubing. Do not go to look for something better. Call for help from where you are. If the chemical is a <strong>dry powder</strong>, such as lime or cement, quickly brush it off the skin with a gloved hand first (Canadian Centre for Occupational Health and Safety, 2024).</li>
<li><strong>Take out contact lenses</strong> if they come out easily. If one does not, flush with it in place (MyHealth.Alberta.ca, 2024e).</li>
<li><strong>Protect the other eye.</strong> Turn the head so that the injured eye is lower, and the water runs away from the good one. Wear gloves and eye protection.</li>
<li><strong>Hold the lids open.</strong> The eye will want to squeeze shut. With IV tubing, hold the end 3 to 5 cm away, and let the fluid run over the whole eye and under both lids. Never aim it straight at the cornea (Brady, 2025). Ask the client to look up, down, left and right.</li>
<li><strong>Keep going.</strong> At home, the advice is 30 minutes, or until the pain stops, whichever is longer (MyHealth.Alberta.ca, 2024e). In a hospital, the team tests the eye with pH paper. Flushing goes on until the pH is normal, about 7. The pH is tested again 20 minutes later, because the chemical can keep coming out of the tissue. An alkali, such as oven or drain cleaner, can need hours (Brady, 2025).</li>
<li><strong>Find out what it was.</strong> Send someone for the container or the safety data sheet. A poison centre can advise you at any hour: 1-844-764-7669.</li>
</ol>
<p>The client needs a physician or a nurse practitioner right away, even if the eye feels better. Check the vision only after the flushing. Do not cover the eye or press on it. <strong>One exception:</strong> if something has cut or gone through the eye, do not flush it unless the physician tells you to (Brady, 2025). Keep the client still, and get help.</p>
<h2 id="{ID}-report">What to report</h2>
<p>Report at once: sudden loss of vision, severe pain, or the wrong medication in the eye. Also report new redness, swelling or thick discharge, a slow heart rate, and wheezing.</p>
''' + sbar("This is Anneke, RN on 6 East. Mr. Solano in bed 3 became wheezy after his first dose of timolol eye drops.",
 "He started timolol 0.5%, one drop in both eyes twice a day, this morning. He told me just now that he had asthma as a child. It is not on his chart.",
 "Onset was 15 minutes after the drops. Wheezes on both sides, respirations 24, SpO₂ 93% on room air, heart rate 54. He can speak in full sentences.",
 "I am holding the timolol. Could you see him now, and order a bronchodilator? I will add asthma to his history, and I will file a report.") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-09-19 0820 Right eye: no redness or discharge. HR 68, regular. No history of asthma, COPD, heart failure or heart block. Timolol 0.5%, 1 drop in right eye; eye closed and inner corner pressed for 2 min. Bottle opened 2026-09-17. 0835 Artificial tears, 1 drop in right eye, put in by client himself, with correct technique on return demonstration. — J. Marchetti, RN")

EAR = skill_open(
 '<p>Ear drops treat infection and pain in the ear canal, or soften wax. Two small things make a big difference to the client: the drops must be <strong>warm</strong>, and the canal must be <strong>straight</strong>.</p>',
 "Ear medications", '''<p>Putting drops into the opening of the ear canal is not a controlled act. Putting an instrument, a hand or a finger <strong>beyond the external ear canal</strong> is (CNO, {y:scope}), so do not push a dropper, a wick or a swab inward. A prescription product needs an order, and in a hospital every product does (CNO, {y:medication}). Write “left ear” or “right ear” in full (ISMP Canada, 2025a).</p>''',
 ["MAR, and drops labelled <strong>otic</strong> or “for the ear” (<a href=\"#fig-earbottle\">{{ref:earbottle}}</a>)", "Gloves, if there is drainage", "Tissue or a damp cloth for the outer ear", "A bed, or a pillow, so that the client can lie on one side"]) + '''
{{fig:earbottle}}
{{fig:ear}}
{{fig:ear_photo}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 12.20 Giving ear drops (★ critical step)", [
 (False, "Do the routine in Table 12.6.", "Sets up safe care.", "Section 12.1"),
 (True, "Check that the label says <strong>for the ear</strong>, and check which ear.", "Eye, ear and nose bottles look alike. Ear drops in an eye can injure it.", "College of Respiratory Therapists of Ontario (CRTO, 2022); " + CIPRO),
 (True, "Ask about a hole in the ear drum, ear tubes, recent ear surgery, or blood or pus from the ear. If the client has any of these, <strong>do not give the drops until the prescriber confirms</strong> that the product is safe.", "Some drops, such as gentamicin, can damage hearing if they pass through the ear drum. Others are made to be safe there.", "Hui (2013); American Academy of Pediatrics (AAP, 2022)"),
 (False, "<strong>Warm the bottle</strong> in your hand for 1 to 2 minutes. Never use hot water or a microwave.", "Cold drops can cause pain and dizziness.", CIPRO + "; MyHealth.Alberta.ca (2024b)"),
 (False, "Shake the bottle if the label says so. Help the client to lie with the affected ear up.", "Gravity does the work.", EARAHS),
 (False, "Wipe the outer ear if there is drainage. Do not put anything into the canal.", "A swab pushes wax and germs deeper.", "Section 4.8"),
 (False, "<strong>Straighten the canal.</strong> In an adult, pull the top of the ear gently <strong>up and back</strong> (<a href=\"#fig-ear\">{{ref:ear}}</a> b). In a child under 3 years, pull the lobe <strong>down and back</strong> (<a href=\"#fig-ear\">{{ref:ear}}</a> a).", "A curved canal stops the drops from reaching the end.", EARAHS + "; AAP (2022)"),
 (False, "Hold the tip just above the opening, without touching the ear (<a href=\"#fig-ear_photo\">{{ref:ear_photo}}</a>). Let the ordered number of drops run down the <strong>side</strong> of the canal.", "A drop that lands in the middle can trap air. A clean tip keeps the bottle clean.", EARAHS + "; AAP (2022)"),
 (False, "If the label says so, press the small flap in front of the canal (the tragus) a few times (<a href=\"#fig-ear2\">{{ref:ear2}}</a>).", "It helps to push the drops down.", CIPRO),
 (False, "Ask the client to stay on their side for as long as the label says. If it does not say, 5 minutes is reasonable.", "The medication needs time to spread.", EARAHS + "; MyHealth.Alberta.ca (2024b)"),
 (False, "Use a cotton ball only if it is ordered. Place it loosely at the opening.", "Dry cotton soaks up the medication.", EARAHS),
 (False, "Repeat on the other side if ordered. Help the client to sit up slowly. Document the ear, the drops, and any drainage, pain or dizziness.", "Dizziness after ear drops is a fall risk.", CNOD)]) + '''
{{fig:ear2}}
''' + box("deeper", "Sources do not agree on age and time", '''<p>Most North American sources change the direction of the pull at about <strong>3 years</strong> (AAP, 2022; AHS, 2023a). One hospital for children pulls the ear lobe back at every age (Great Ormond Street Hospital, 2024). One SickKids handout says up and back, and does not give an age limit (Hospital for Sick Children, 2013). The goal is the same: a canal that you can see into. If one direction does not open it, try the other, gently.</p>
<p>The time on the side also varies: 60 seconds for one product (Novartis Pharmaceuticals Canada, 2017), 3 to 5 minutes (MyHealth.Alberta.ca, 2024b), and 5 to 10 minutes (AHS, 2023a).</p>''') + box("life", "ear drops at every age", '''<ul>
<li><strong>Babies and small children:</strong> lay the child across your lap, or on a parent's lap with the head turned. Distract, and praise.</li>
<li><strong>Adults with hearing aids:</strong> take the aid out first. Keep it out until the ear is dry.</li>
<li><strong>Older adults:</strong> wax that blocks the canal is common, and it stops drops from working. Report it. Wax removal is a separate skill.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report strong pain, new hearing loss, ringing, dizziness that does not pass, blood or pus, swelling behind the ear, or fever.</p>
''' + sbar("This is Kofi, the practical nursing student with Ms. Trang in room 6. I have not given her ear drops, because I found something new.",
 "She has gentamicin ear drops ordered three times a day for the left ear. This would be her second day.",
 "Today there is yellow, blood-streaked drainage on her pillow. She says that the pain stopped suddenly at 0500, and that she hears less on that side.",
 "I am worried that the ear drum has a hole. I am holding the drops. Could you look at her ear before we go on?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-09-22 1330 Ciprofloxacin and dexamethasone otic suspension, 4 drops in right ear. Bottle warmed in hand. Client on left side for 5 min. Scant clear drainage on outer ear, wiped away. Pain 3/10, was 5/10 yesterday. No dizziness on sitting up. — A. Student, PN student")

NOSE = skill_open(
 '<p>Nasal sprays treat allergies and congestion. Some nasal sprays act on the whole body instead: naloxone is the best-known example (Section 19.6). Many clients spray straight up the middle and then sniff hard. Both habits cause trouble: nosebleeds, and medication that ends up in the throat.</p>{{fig:nose_adult}}',
 "Nasal medications", '''<p>Spraying medication just inside the nostril is not a controlled act. Going <strong>beyond the point where the nasal passages normally narrow</strong> is (CNO, {y:scope}), so the tip stays just inside. A prescription product needs an order, and in a hospital every product does (CNO, {y:medication}).</p>''',
 ["MAR, and the spray labelled for the nose", "Tissues", "Gloves, if you will touch secretions", "A clean cloth to wipe the tip", "The product's instructions for priming"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 12.21 Giving a nasal spray (★ critical step)", [
 (False, "Do the routine in Table 12.6.", "Sets up safe care.", "Section 12.1"),
 (True, "Ask about nosebleeds, and about recent surgery, injury or sores in the nose. If there are any, <strong>hold a steroid spray and call</strong>.", "A steroid slows healing. Holes in the septum have been reported.", FLON),
 (False, "Ask the client to blow their nose <strong>gently</strong>.", "Mucus blocks the medication.", FLON + "; Kelleher (2016), a letter; AHS (2023b)"),
 (False, "Shake and prime the spray as the label says (<a href=\"#fig-nose_prime\">{{ref:nose_prime}}</a>).", "The first spray from a new pump may be mostly air.", FLON),
 (False, "Seat the client upright, with the head tipped <strong>slightly forward</strong> or level. Do not tip it back for a spray.", "With the head back, the medication runs down the throat.", "Kelleher (2016), a letter; AHS (2023b)"),
 (False, "Use the <strong>opposite hand</strong>: the right hand for the left nostril, and the left hand for the right nostril.", "The spray then points away from the middle wall without effort. In one study, 78% of nosebleeds were on the same side as the hand that held the bottle.", "Benninger (2008); Kelleher (2016), a letter"),
 (True, "Put the tip just inside the nostril (<a href=\"#fig-nose_adult\">{{ref:nose_adult}}</a>). Aim <strong>up and slightly outward, toward the eye on the same side</strong>, and away from the septum.", "The septum is thin. A spray that hits it over and over can make it dry, sore and bloody, and may help to wear a hole in it.", FLON + "; Kelleher (2016), a letter"),
 (False, "Ask the client to press the pump while they breathe in <strong>gently</strong> through the nose. No hard sniff.", "A hard sniff pulls the medication past the nose and into the throat.", FLON + ", for a gentle sniff; Kelleher (2016), a letter"),
 (False, "Ask them to breathe out through the mouth. Repeat on the other side if ordered. Wait for a few minutes before they blow their nose.", "It needs time to settle on the lining.", FLON + "; " + SNP),
 (False, "Wipe the tip and put the cap on. Document the product, the nostril and the number of sprays.", "One client, one bottle: never share.", "AHS (2023b); " + CNOD)]) + '''
{{fig:nose_prime}}
''' + box("deeper", "How strong is this evidence?", '''<p>Not very strong. A review of research on nasal steroid sprays found no clear proof that one technique is best (Benninger et al., 2004). But there is a clue about safety. In a small group of people whose nose bled while they used a steroid spray, 25 of 32 bleeds (78%) were on the <strong>same side as the hand</strong> that held the bottle (Benninger, 2008). That supports using the opposite hand and aiming outward.</p>
<p>Handouts also differ. One Alberta sheet tells clients to block the other nostril while they inhale (AHS, 2023b), and many drawings show the same. The Canadian label for one fluticasone spray also says to close the other nostril, and to sniff gently (GlaxoSmithKline Consumer Healthcare, 2019). Kelleher (2016) advises against blocking it, and against a strong sniff. That is a physician's letter to a journal, not a study, and the reply printed under it says that no technique has been shown to be best. If a product's own instructions are different, follow the label.</p>''') + box("teach", "Two kinds of spray", '''<ul>
<li><strong>Steroid sprays</strong> for allergies work slowly. They need to be used every day, and it can take days to weeks to feel the full effect.</li>
<li><strong>Decongestant sprays</strong> work in minutes, but use for more than a few days can make the stuffiness worse when they are stopped (rebound congestion). Teach clients to follow the limit on the label.</li>
</ul>''') + box("life", "nasal medications at every age", '''<ul>
<li><strong>Babies:</strong> they breathe mainly through the nose. Saline drops before a feed may help. Use only products made for infants.</li>
<li><strong>Drops, not a spray:</strong> the client lies down with the head back, so that gravity carries the drops in (AHS, 2023b).</li>
<li><strong>Older adults:</strong> a dry lining bleeds easily. Ask about blood thinners. Decongestants can raise blood pressure.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report nosebleeds that keep coming back or that do not stop with 10 minutes of firm pressure, a sore or a hole in the septum, and a fast heart rate or high blood pressure after a decongestant.</p>
''' + sbar("This is Renée, RPN at the clinic. Mr. Haldane has had a nosebleed on the right side every day this week since he started his steroid spray.",
 "He uses fluticasone, two sprays in each nostril once a day. He also takes apixaban.",
 "There is no bleeding now. The right side of the septum is red, with a small crust. When he showed me, he used his right hand for the right nostril and aimed at the middle.",
 "I have corrected his technique. He has not had today's dose. Should he stop the spray until you have looked at his nose?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-09-25 0845 Fluticasone nasal spray 50 mcg, 2 sprays in each nostril. Nose blown gently first. Client demonstrated opposite-hand technique, aiming away from septum, with no hard sniff. Lining moist, no bleeding. Taught to use daily and to report nosebleeds. — T. Student, nursing student")
