from lib import steps, box, table, doc, sbar, skill_open
from common import INITIATE_SHORT

CNOD = "CNO ({y:documentation})"
TRU = "Thompson Rivers University (TRU, 2018)"
SNP = "Standard nursing practice"
BC = "BC College of Nurses and Midwives (BCCNM, 2026a)"
NAC = "National Asthma Council Australia (2026)"
BAYER = "Bayer (2024)"
NSH = "Nova Scotia Health (2026)"
LUNG = "Canadian Lung Association (n.d.-b)"
GINA = "Global Initiative for Asthma (GINA, 2026)"
DPIAB = "MyHealth.Alberta.ca (2024c)"
AHSV = "Alberta Health Services (AHS, 2023d)"

INHALED = skill_open(
 '<p>Inhaled medications go straight to the airways, so a small dose works fast with fewer effects on the rest of the body. But the dose that reaches the lungs depends on <strong>technique</strong>, and many clients have never been shown. Each time that you give an inhaler is a chance to watch, correct and teach.</p>{{fig:neb_mask}}',
 "Inhaled medications", f'''<p><strong>Giving a substance by inhalation is a controlled act</strong> (CNO, {{y:scope}}), and this includes inhalers, nebulizers and oxygen. You need an order or a directive in every setting, because inhalation is not on the list of acts that nurses may initiate (O. Reg. 275/94, ss. 15, 15.1). When clients use their own inhaler by themselves, they are doing their own care. You still check, teach and document. Students do this under supervision.</p>''',
 ["MAR and the client's own inhaler", "Spacer (valved holding chamber) with a mouthpiece, or with a mask that fits", "For a nebulizer: cup, tubing, mouthpiece or mask, and a compressed air source", "Stethoscope, pulse oximeter and watch", "Water, a cup and a basin for rinsing", "Personal protective equipment if the client may have a respiratory infection"]) + '''
<h2 id="{ID}-type">Which device is it?</h2>
''' + table("Table 12.22 Three ways to inhale a medication", ["Device", "How the medication moves", "How to breathe in"], [
 ["Metered-dose inhaler (MDI), or “puffer”", "A gas pushes out a mist", "<strong>Slowly</strong> and deeply, through a spacer"],
 ["Dry powder inhaler (DPI)", "The client's own breath pulls out the powder", "<strong>Quickly</strong> and deeply. <strong>No spacer, and no shaking</strong> once it is loaded"],
 ["Nebulizer", "Air turns a liquid into a mist", "Normal, slow breaths until the mist stops"],
], "Soft mist inhalers are a fourth type. They give a slow mist, without a gas.") + '''
<p>Know the purpose too. A <strong>reliever</strong> opens the airways now. A <strong>controller</strong>, usually an inhaled corticosteroid (ICS), treats the swelling. Most are used every day, even on good days. Some asthma plans use one ICS-formoterol inhaler as the reliever, with or without daily doses (Global Initiative for Asthma [GINA], 2026). Follow the client's action plan. If two inhalers are due together, many agencies give the reliever first. Follow the order.</p>
<p><strong>Soft mist inhaler:</strong> turn the base until it clicks, open the cap, and breathe out, away from the device. Seal the lips, press the button at the start of a slow, deep breath, and hold for up to 10 seconds. Do not use a spacer (National Asthma Council Australia, 2026).</p>
<h2 id="{ID}-mdi">Steps: metered-dose inhaler with a spacer</h2>
<p>Use a spacer for an MDI whenever you can (<a href="#fig-mdi">{{ref:mdi}}</a>). Without one, more of the medication stays in the mouth and throat (Canadian Lung Association, n.d.-b). GINA (2026) says that an ICS from an MDI should be used with a spacer. Without a spacer, the client presses once <strong>just as a slow, deep breath begins</strong>, keeps breathing in, and holds for 5 to 10 seconds (Canadian Lung Association, n.d.-b).</p>
{{fig:mdi}}
''' + steps("Table 12.23 Giving an MDI with a spacer (★ critical step)", [
 (False, "Do the routine in Table 12.6.", "Sets up safe care.", "Section 12.1"),
 (True, "Assess breathing: rate, effort, sounds, SpO₂ and heart rate. Can the client speak in full sentences?", "You need a “before” to judge the “after”. A client who cannot speak a sentence needs urgent help.", GINA),
 (False, "Seat the client upright. Look inside the spacer and the mouthpiece for dust or small objects.", "Sitting up gives the lungs room. Loose objects can be inhaled.", NAC + "; " + TRU),
 (False, "Check the dose counter. If the inhaler is new, or has not been used lately, prime it as the label says.", "An empty inhaler can still spray gas with no medication.", TRU + "; " + NSH),
 (False, "<strong>Shake the inhaler</strong> 5 or 6 times, unless the label says not to. Take off the caps, and fit it into the spacer.", "In most MDIs, the medication and the gas separate between puffs. A few are solutions, and do not need it.", "GINA (2026); " + LUNG + "; " + NAC),
 (False, "Ask the client to breathe out, away from the spacer, and then to seal their lips around the mouthpiece (<a href=\"#fig-mdi\">{{ref:mdi}}</a>).", "Empty lungs can take a deeper breath. A leak loses medication.", LUNG),
 (False, "Press the canister <strong>once</strong>. The client breathes in <strong>slowly</strong> and deeply, over 3 to 5 seconds. A whistle means that the breath is too fast.", "A slow breath carries the mist past the throat and into the lungs.", "National Asthma Council Australia (2026); " + NSH),
 (False, "Ask them to hold the breath for up to 10 seconds, or for as long as is comfortable, and then to breathe out.", "It gives the medication time to settle.", NSH + "; " + LUNG),
 (False, "If they cannot hold a breath, leave the mouthpiece in place and let them take 4 to 6 normal breaths after each puff.", "The spacer holds the medication for a few breaths.", NSH + "; " + LUNG),
 (False, "For a second puff, <strong>wait 30 to 60 seconds, shake again</strong>, and repeat. Never press two puffs into the spacer at once.", "Two puffs together stick to each other and to the spacer.", "GINA (2026); " + NSH + "; " + LUNG),
 (False, "After an inhaled <strong>corticosteroid</strong>, ask the client to rinse, gargle and <strong>spit</strong>.", "Steroid left in the mouth can cause thrush and a hoarse voice.", "GINA (2026); " + NAC),
 (True, "Assess breathing again, at the time that fits the medication. Document the device, the number of puffs, and the “before” and “after”. If a reliever does not help, call for help.", "No relief is a warning sign, not a reason to wait. This step shows whether the dose reached the lungs.", "GINA (2026); " + CNOD)]) + '''
{{fig:spacer_mask}}
''' + box("deeper", "30 seconds or 1 minute?", '''<p>Nova Scotia Health (2026) says to wait 30 seconds between puffs. Canadian Lung Association (n.d.-b) advice is one minute. Use the time in the product's instructions or your policy. The parts that matter most are that the inhaler is shaken each time, and that only one puff goes in at a time.</p>''') + '''
<h2 id="{ID}-dpi">Steps: dry powder inhaler</h2>
{{fig:dpi}}
''' + steps("Table 12.24 Using a dry powder inhaler (★ critical step)", [
 (False, "Do the routine in Table 12.6.", "Sets up safe care.", "Section 12.1"),
 (False, "Assess breathing. Read the steps for <strong>this</strong> device (<a href=\"#fig-dpi\">{{ref:dpi}}</a> shows three types).", "Every device loads in its own way.", DPIAB),
 (False, "Load one dose, as the maker says. After that, keep the device level and do not shake it. (One type, the Easyhaler, is shaken <strong>before</strong> it is loaded.)", "The loose powder can fall out.", "Canadian Lung Association (n.d.-a); " + NAC),
 (False, "Ask the client to breathe out fully, <strong>away from the device</strong>. Never breathe into it.", "Breath blows the powder out, and its moisture makes the powder clump.", NAC),
 (True, "Seal the lips around the mouthpiece. Breathe in <strong>quickly and deeply</strong>, for 2 to 3 seconds. For a Diskus, breathe in steadily and deeply.", "The breath is the only force that moves the powder. After a weak breath, most of the dose stays in the device.", "AstraZeneca Canada (2021); GlaxoSmithKline (2025a), for the Diskus; " + NAC + ", for the 2 to 3 seconds"),
 (False, "Take the device out, and hold the breath for up to 10 seconds. Breathe out slowly, away from the device.", "The powder needs time to settle.", DPIAB),
 (False, "If a second dose is ordered, load again and repeat.", "One load holds one dose.", DPIAB),
 (False, "After a corticosteroid, rinse, gargle and spit.", "This lowers the risk of thrush.", "GINA (2026)"),
 (False, "Close the device and keep it dry. Do not wash it. Write the opening date on it, and check how long it lasts.", "Moisture ruins the powder. Some devices expire one month after opening.", DPIAB + "; Canadian Lung Association (n.d.-a)"),
 (False, "Assess breathing again, and document.", "The effect is part of the record.", CNOD)]) + '''
<p class="small">Source note: in step 5, no Ontario or Canadian source that gives a time for the breath was found in December 2026. The 2 to 3 seconds are from the National Asthma Council Australia (2026). Devices differ, so follow the instructions for the device: the Diskus monograph asks for a steady, deep breath (GlaxoSmithKline, 2025a).</p>
<h2 id="{ID}-neb">Steps: nebulizer</h2>
<p>A nebulizer is not stronger than an inhaler. In a review of 39 trials, children with an asthma attack did at least as well with an MDI and spacer, and they spent less time in the emergency department. In adults the results were similar, but less certain. These trials left out life-threatening attacks (Cates et al., 2013). A nebulizer is slower, it can spread germs, and it needs cleaning. Use it when it is ordered for a reason, such as a client who is too breathless to use a spacer.</p>
''' + steps("Table 12.25 Giving a medication by nebulizer (★ critical step)", [
 (False, "Do the routine in Table 12.6.", "Sets up safe care.", "Section 12.1"),
 (True, "Assess breathing, SpO₂ and heart rate. Can the client speak in full sentences?", "A client who cannot speak a sentence needs urgent help.", GINA),
 (False, "Ask: could this client have an infection that spreads through the air or by droplets? If so, follow your infection control policy, including the right mask and room.", "The mist and the coughing may carry germs. The studies are few and do not agree, so agencies differ on when a nebulizer may be used.", "Provincial Infectious Diseases Advisory Committee (2025)"),
 (False, "Clean your hands. Open the cup and discard anything left from an earlier dose.", "Old liquid grows bacteria and changes the dose.", TRU),
 (False, "Put in the ordered medication. <strong>Mix two medications only if pharmacy says that they are compatible.</strong>", "Some mixtures turn cloudy or do not work.", "AA Pharma (2023)"),
 (False, "Seat the client upright, at more than 45°. Connect the tubing to <strong>compressed air</strong>, or to oxygen if that is the order. Set the flow at 6 to 10 L/min, or as the maker says, and look for a steady mist.", "A low flow makes drops that are too large to reach the lungs.", "AA Pharma (2023); " + TRU),
 (True, "For a client with chronic obstructive pulmonary disease (COPD), or another risk of high carbon dioxide, <strong>use compressed air</strong>. If there is only oxygen, call the prescriber or respiratory therapist first. In an emergency, use oxygen for no more than 6 minutes, and watch the SpO₂ and alertness.", "High-flow oxygen can raise the carbon dioxide further. The 6-minute limit comes from ambulance care.", "O'Driscoll et al. (2017)"),
 (True, "If the client is on oxygen, keep it on by nasal prongs during the treatment. Know the target SpO₂, above all in clients with chronic lung disease.", "Without oxygen, a client can become hypoxic. Too much oxygen can harm some clients with COPD.", "O'Driscoll et al. (2017); Section 16.2"),
 (False, "Ask the client to seal their lips around the mouthpiece (<a href=\"#fig-neb\">{{ref:neb}}</a>) and breathe slowly, with a 2- to 3-second pause now and then.", "This is how the medication gets to the lungs.", "AA Pharma (2023)"),
 (True, "Use a mask only if they cannot manage a mouthpiece (<a href=\"#fig-neb_mask\">{{ref:neb_mask}}</a>). <strong>Fit it closely, so that no mist reaches the eyes.</strong> Ask about glaucoma first if the medication is ipratropium.", "Ipratropium mist in the eyes can cause acute glaucoma, with eye pain, halos and loss of sight.", "AA Pharma (2023)"),
 (False, "Keep the cup upright, and tap it near the end. Most treatments take about 10 minutes, and some take 15.", "Tapping brings down drops that cling to the side.", "AA Pharma (2023); " + TRU),
 (True, "Check the heart rate and how the client feels during the treatment. <strong>Stop</strong> and call if there is chest pain, a very fast or irregular pulse, or worse breathing.", "Salbutamol can cause a fast or irregular heartbeat. Rarely, a treatment makes the airways tighter.", "GlaxoSmithKline (2025b)"),
 (True, "<strong>Assess breathing, SpO₂ and heart rate again</strong>, before you clean the equipment. If the client is no better, call for help.", "No relief is a warning sign.", "GINA (2026)"),
 (False, "Rinse the mouth after a corticosteroid. Wash the face if a mask was used.", "It lowers the risk of thrush and sore skin.", "GINA (2026); " + TRU),
 (True, "Take the equipment apart, clean it, disinfect it, rinse with <strong>sterile</strong> water, and let it air dry, as policy says. Do not leave it wet in a bag. One client, one set.", "Nebulizers have spread serious lung infections. Tap water can carry germs.", "Provincial Infectious Diseases Advisory Committee (2013); Hospital for Sick Children (2022)"),
 (False, "Document the medication, the gas and flow, and the change.", "The “before” and “after” show whether it worked.", CNOD)]) + '''
''' + box("teach", "Show me how you use it", '''<p>Ask the client to <strong>show</strong> you, not tell you. Watch with a checklist. Praise what is right, correct one thing at a time, and watch again. You may need to repeat this two or three times, and at later visits (GINA, 2026). Also teach them to:</p>
<ul>
<li>wash the spacer once a week with mild soap and warm water, and let it air dry without wiping (Nova Scotia Health, 2026);</li>
<li>use the dose counter. Never float a canister in water to see whether it is empty (Nova Scotia Health, 2026);</li>
<li>carry the reliever everywhere, and tell someone if they need it more often;</li>
<li>return old inhalers to the pharmacy.</li>
</ul>''') + '''{{fig:neb}}''' + box("life", "inhaled medications at every age", '''<ul>
<li><strong>Babies and young children:</strong> use a spacer with a mask that fits snugly over the nose and mouth (<a href="#fig-spacer_mask">{{ref:spacer_mask}}</a>). Let the child take about 6 breaths for each puff (Canadian Lung Association, n.d.-b). A crying child gets very little medication, so calm them first.</li>
<li><strong>Older children:</strong> change to a mouthpiece as soon as they can seal their lips and follow instructions. One hospital suggests about age 4 (BC Children's Hospital, 2015).</li>
<li><strong>Older adults:</strong> weak hands may not be able to press a canister, and a weak breath may not empty a DPI. Ask for another device. A mask is an option for adults too.</li>
<li><strong>People who smoke:</strong> ask without judgment, and offer help to stop.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Call for help at once if the client is too breathless to speak, is drowsy or confused, has blue or grey lips, or has a quiet chest with no wheeze after being wheezy. Also report a reliever that does not help or does not last, a fast or irregular heart rate, and white patches in the mouth.</p>
''' + sbar("This is Tobias, RN in the clinic. I have an 11-year-old, Lila Ferreira, with asthma, and her reliever is not working.",
 "She had 4 puffs of salbutamol by spacer at 1310 and 4 more at 1330, as ordered.",
 "At 1345 her respirations are 34, heart rate 138 and SpO₂ 90% on room air. She speaks two words at a time and is using her neck muscles. I hear wheezes on both sides.",
 "I have sat her up, started oxygen under our directive, and called 911. I need you in room 2 now. Do you want more salbutamol while we wait?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-09-28 1005 Salbutamol 100 mcg/puff, 2 puffs by MDI with spacer and mouthpiece, 1 min apart. Before: RR 24, HR 88, SpO₂ 93% RA, expiratory wheeze both lungs. 1020 After: RR 18, HR 96, SpO₂ 96% RA, faint wheeze at right base. 1025 Budesonide 200 mcg by DPI, 1 inhalation; mouth rinsed and water spat out. On return demonstration, client breathed into DPI; corrected, and second demonstration correct. — T. Student, PN student")

RECTVAG = skill_open(
 '<p>The rectal and vaginal routes are used when a medication must act where it is placed, or when the client cannot take it by mouth. These are private areas, and some clients have a history of trauma. Consent, a clear explanation and a covered body matter as much as the technique.</p>{{fig:vaginal}}',
 "Rectal and vaginal medications", f'''<p>Putting an instrument, a hand or a finger beyond the <strong>anal verge</strong> or the <strong>labia majora</strong> is a controlled act (CNO, {{y:scope}}), and these routes need it. {INITIATE_SHORT} The medication itself may also need an order. Clients who insert their own medication are doing their own care, and many prefer this. Students do this under supervision.</p>''',
 ["MAR and the medication. Check the label for the route and for storage in the refrigerator", "Gloves", "Water-based lubricant", "Applicator, if the product has one", "Waterproof pad, drape, tissues, and a panty liner or pad", "Good light, a private space, and a second person if the client or policy asks for one"]) + '''
{{fig:supps}}
<h2 id="{ID}-rectal">Rectal medications</h2>
<p>Suppositories for constipation are only one kind. Others treat fever, pain, nausea or seizures when the client cannot swallow. Enemas can also carry medication. <strong>The steps for inserting a suppository are in Section 10.2</strong>, and enemas are in Section 10.3. That chapter also explains why the question “which end first?” has no firm answer. The checks here come before those steps.</p>
''' + table("Table 12.26 Before you give a medication by the rectal route", ["Ask", "Why", "What to do"], [
 ["Is this route safe for this client?", "Rectal bleeding, recent rectal or prostate surgery, a low platelet or neutrophil count, or severe diarrhea can make it dangerous.", "Hold it, and call the prescriber. See the list in the introduction to Chapter 10."],
 ["Does the client want it?", "They can refuse, or may prefer to do it themselves.", "Explain. Offer gloves, lubricant and instructions."],
 ["Is there another dose of the same medication?", "Acetaminophen comes in tablets, liquids, suppositories and cold remedies.", "Add up the total for 24 hours, from every route."],
 ["Is the rectum full of stool?", "Medication placed in stool is not well absorbed.", "Help the client to the toilet first."],
 ["Is it firm?", "A soft suppository is hard to insert.", "Cool it in its wrapper, as the label says."],
 ["Does the dose need part of a suppository?", "The medication may not be spread evenly.", "Never cut one unless pharmacy says that you can."],
], "Sources: TRU (2018); Ernstmeyer and Christman (2023); CNO ({y:medication}). Section 10.2 has the technique.") + '''
<p>A suppository for fever or pain must <strong>stay in</strong> to work. If the client passes it within a few minutes, look to see whether it is whole, do not simply give another, and ask the prescriber.</p>
<h2 id="{ID}-steps">Steps: vaginal medication</h2>
<p>Vaginal tablets, suppositories (ovules), creams and gels treat infection, dryness after menopause and other conditions. A vaginal suppository is larger and rounder than a rectal one (<a href="#fig-supps">{{ref:supps}}</a>).</p>
''' + steps("Table 12.27 Giving a vaginal medication (★ critical step)", [
 (False, "Do the routine in Table 12.6.", "Sets up safe care.", "Section 12.1"),
 (True, "Confirm that the product is for <strong>vaginal</strong> use. Ask about pregnancy, allergies, and latex condoms or a diaphragm.", "Products are not interchangeable. Some creams weaken latex. In pregnancy, the prescriber may not want an applicator used.", BC + "; " + BAYER),
 (True, "Explain each step, in plain words, and get consent. Ask whether the client would like to do it, and whether they want someone with them. Agree on a word or a sign that means “stop”.", "The law requires consent. Control over their own body lowers fear and pain.", "<em>Health Care Consent Act, 1996</em>; CNO ({y:consent}); Section 1.3"),
 (False, "Ask the client to empty the bladder.", "A full bladder makes it uncomfortable.", TRU + "; " + AHSV),
 (False, "Close the door and the curtain. Help the client to lie on their back with knees bent and feet flat. Cover them, and uncover only what you need. If they cannot lie this way, try the side.", "The position relaxes the muscles. Covering protects dignity.", TRU + "; " + AHSV),
 (False, "Clean your hands, put on gloves, and lubricate the tip of the suppository or applicator with a <strong>water-based</strong> product. Fill an applicator as the label says.", "Lubricant prevents friction. Petroleum jelly can irritate the lining.", AHSV),
 (False, "Gently separate the labia with your other hand. Look for discharge, sores, swelling or bleeding.", "New findings may need a swab or a call before treatment.", TRU),
 (False, "Ask the client to take a slow breath.", "Helps the client to relax.", "Alberta Health Services (AHS, 2023d)"),
 (True, "Slide the medication in along the <strong>back wall</strong>, toward the lower back (<a href=\"#fig-vaginal\">{{ref:vaginal}}</a>). Stop at the depth on the label, or when the client feels that it is far enough.", "The vagina slopes toward the back.", AHSV + "; " + TRU + "; " + BAYER),
 (True, "<strong>If there is resistance or pain, stop.</strong>", "Force can injure tissue.", "Alberta Health Services (AHS, 2023d)"),
 (False, "With an applicator, press the plunger (<a href=\"#fig-applicator\">{{ref:applicator}}</a>), then take the applicator out with the plunger still pressed in.", "If you pull back on the plunger, it draws the medication out.", BAYER + "; " + TRU),
 (False, "Wipe away extra lubricant, from front to back. Offer a pad, not a tampon.", "Leaking is normal. A tampon soaks up the medication.", BAYER + "; " + AHSV + "; American Society of Health-System Pharmacists (2010)"),
 (False, "Ask the client to stay lying down for as long as the label says. Bedtime is often the best time for a dose.", "Lying down keeps the medication in place.", TRU + "; American Society of Health-System Pharmacists (2010)"),
 (False, "With your gloves still on, wash a reusable applicator with mild soap and warm water, and keep it for this client only. Then take off your gloves and clean your hands.", "It prevents a new infection.", "Product label; " + SNP),
 (False, "Document the medication, what you saw, how the client tolerated it, and who was present.", "The record protects the client and you.", CNOD)]) + '''
{{fig:applicator}}
''' + box("deeper", "How far is far enough?", '''<p>Sources give different numbers. The Alberta sheet says about <strong>5 cm</strong> (AHS, 2023d). A Canadian textbook says <strong>8 to 10 cm</strong> (TRU, 2018). A national drug information service in the United States says to insert it as far as it will go comfortably (American Society of Health-System Pharmacists, 2010). Bodies differ, and the vagina may be shorter and drier after menopause. The Canadian label for one antifungal cream agrees: as far as it will comfortably go (Bayer, 2024). Use the product label first, and let the client's comfort set the limit.</p>''') + box("teach", "When clients do it themselves", '''<ul>
<li>Wash your hands before and after.</li>
<li>Lie down with your knees bent, or stand with one foot on a chair.</li>
<li>Use all the doses, even if you feel better.</li>
<li><strong>Is your period due soon? Ask first.</strong> Sources do not agree. The Canadian label for clotrimazole says to finish the treatment before a period starts (Bayer, 2024). A United States handout says to keep going through a period (American Society of Health-System Pharmacists, 2010). Follow your own product's label.</li>
<li>Wear a pad. Do not use tampons, and do not douche.</li>
<li>Ask whether you need to avoid sex, and whether the product can damage condoms.</li>
</ul>''') + box("life", "rectal and vaginal medications", '''<ul>
<li><strong>Infants and children:</strong> for rectal doses, use only the product and strength ordered for the child, and see the smaller depth in Section 10.2. Vaginal medication for a child is a specialist decision.</li>
<li><strong>Pregnancy:</strong> check with the prescriber before any vaginal product. They may advise against an applicator. Never insert anything if there is bleeding, or if the waters have broken, without an order.</li>
<li><strong>After menopause:</strong> tissue is thin and may bleed. Go slowly, with more lubricant.</li>
<li><strong>Trans and non-binary clients:</strong> ask which words they use for their body, and use those.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report bleeding, sores, severe pain, a foul smell, fever, an object that should not be there, or anything that makes you worry about abuse or assault. For suspected abuse, stay with the client, and follow the law and your agency's policy (Section 18.6).</p>
''' + sbar("This is Amara, RPN on the evening shift. I have stopped a vaginal treatment for Mrs. Oduya, because she is bleeding.",
 "She is 74. She has an order for estradiol vaginal tablets for dryness. Tonight was her first dose.",
 "When I separated the labia, I saw bright red blood, about the size of a two-dollar coin on the pad. I had not inserted anything. She has no pain. She says she has had spotting for a week, and has told no one.",
 "I have not given the tablet. Bleeding after menopause needs to be looked into. Can you see her tomorrow, and shall I hold the medication until then?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-10-01 2130 Clotrimazole 1% vaginal cream, 1 applicator, given with client's consent. Voided first. Supine, knees bent, draped. Small amount of white discharge, labia slightly red, no sores. No pain or resistance. Remained lying down; pad given. Would like to do tomorrow's dose herself; steps reviewed. H. Duval, RN, present at client's request. — T. Student, PN student")
