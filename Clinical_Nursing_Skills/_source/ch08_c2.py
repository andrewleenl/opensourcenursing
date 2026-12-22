from lib import steps, box, table, doc, sbar, skill_open

MEDS = skill_open(
 '<p>Some clients take all their medications through a feeding tube. It looks simple: crush, mix, push. It is in fact a common place for error. The wrong form can give a whole day\'s dose at once, the wrong syringe can send a medication into a vein, and a blocked tube can mean another insertion. The general rules of medication safety are in Chapter 12: the rights, the checks and the electronic record in Section 12.1, and oral forms and the "do not crush" list in Section 12.3. This section covers what is different about a tube.</p>',
 "An order for this route", '''<p>RNs and RPNs both give medications by tube. The order must name the <strong>enteral route</strong>. An order that says "by mouth" is not an order to give it by tube, because the form, the dose or the timing may have to change. If the order does not match the route, ask the prescriber. Giving a substance through a tube that goes past the nasal passages or into an artificial opening is part of a <strong>controlled act</strong> (College of Nurses of Ontario [CNO], {y:scope}). A pharmacist is the best person to ask about the form. Students follow their school's and agency's limits.</p>''',
 ["Medication administration record (MAR), with the enteral route ordered", "Each medication, in the form that the pharmacist has approved", "Water for mixing and flushing, at room temperature: drinking water or sterile water, as policy says", "Enteral syringes, of the type your agency uses, <strong>never</strong> an intravenous (IV, or luer) syringe", "One labelled cup for each medication", "Clean pill crusher, with a pouch for each tablet (<a href=\"#fig-crushers\">{{ref:crushers}}</a>)", "Equipment to check placement (Section 8.5)", "Gloves, and a mask for powder; hazardous medications need special handling, so ask the pharmacist"]) + '''
<h2 id="{ID}-form">Is this the right form?</h2>
''' + table("Table 8.20 Medication forms and enteral tubes", ["Form", "Through a tube?", "Why"], [
 ["Extended-release (names often end in ER, XR, SR, CR or LA)", "<strong>Never crush</strong>", "The whole dose is released at once, which can be fatal with opioids and heart medications"],
 ["Enteric-coated or delayed-release", "<strong>Do not crush</strong>", "The coating protects the stomach or the drug, and its pieces block the tube"],
 ["Sublingual or buccal", "Do not give by tube", "It is made to be absorbed in the mouth. Ask if the client can have it there"],
 ["Hazardous medications, such as those for cancer", "Do not crush on the unit", "The powder can harm you. The pharmacy prepares these"],
 ["Immediate-release tablet", "Often yes: crush to a fine powder and mix with water", "Coarse pieces block the tube"],
 ["Capsule", "Ask the pharmacist. Some can be opened. Beads must not be crushed", "Beads may be a slow-release form"],
 ["Liquid", "Often the best choice, but <strong>not always</strong>. Ask", "Some liquids are thick or grainy. A clarithromycin suspension blocked a child's tube within 2 days, and the child had to go to hospital"]],
 "Based on Institute for Safe Medication Practices Canada (ISMP Canada, 2013) and Alberta Health Services (AHS, n.d.-a). See Section 12.3.") + '''
<p>Where the tube ends also matters. A medication that needs stomach acid, or that acts in the stomach, may not work if it is given into the small bowel. Tell the pharmacist where the tip is.</p>
{{fig:crushers}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 8.21 Giving medications through an enteral tube (★ critical step)", [
 (True, "Do your medication checks (Section 12.1) and the routine in Section 1.1. Check that the order says the enteral route. Check allergies, vital signs and laboratory results that matter for each medication.", "The route is one of the rights. Many errors start with an order that still says \"by mouth\".", "CNO ({y:medication}); NSW Health (2023a)"),
 (True, "Check that each medication may be given by tube. <strong>Never crush extended-release or enteric-coated products.</strong> If you are not sure, do not guess: ask the pharmacist.", "Crushing can release a full day's dose at once, or block the tube.", "ISMP Canada (2013); AHS (n.d.-a)"),
 (False, "Prepare each medication in its own cup. Crush a tablet to a fine powder and mix it with water, in the amount the pharmacist or policy says, often 15 to 30 mL. Dilute thick liquids.", "Fine, well-mixed powder goes through. Thick liquid sticks.", "AHS (n.d.-a); ISMP Canada (2013)"),
 (True, "Draw up with <strong>enteral</strong> syringes only. Label any syringe that you do not give at once.", "An enteral syringe does not fit an IV line. Oral medication given into a vein can kill.", "Bischoff et al. (2022); London Health Sciences Centre (LHSC, 2025); Institute for Safe Medication Practices (2024)"),
 (True, "Raise the head of the bed to at least 30°. Stop the feed. Check the position of the tube (Section 8.5).", "Medication in a lung does harm, just as formula does.", "NSW Health (2023a); American Association of Critical-Care Nurses (AACN, 2016)"),
 (False, "Ask the pharmacist if the medication must be kept apart from formula. If so, hold the feed before and after for the time ordered.", "Some medications, such as phenytoin, stick to formula, and less is absorbed.", "Bischoff et al. (2022)"),
 (False, "Flush with water: 30 mL for most adults, or the amount ordered.", "It clears formula out of the tube, so that the two do not meet.", "Bischoff et al. (2022); LHSC (2025)"),
 (False, "Give <strong>one medication at a time</strong>. Let it run in by gravity, or push gently. If it does not flow, stop. Do not force it.", "Force can split the tube. It will not clear a block.", "Bischoff et al. (2022); NSW Health (2023a)"),
 (False, "Flush with water between medications: 10 to 30 mL in an adult, or as ordered. <strong>Never mix medications together, and never add one to the formula.</strong>", "Mixed medications can react, change or form a solid lump in the tube.", "Bischoff et al. (2022); Nova Scotia Health (2023); AHS (n.d.-a)"),
 (False, "Rinse the cup and the syringe with water and give that too.", "Some of the dose stays on the sides.", "Standard nursing practice"),
 (False, "Flush again after the last one: 30 mL for most adults, or as ordered.", "Medication left in the tube does not reach the client, and it blocks the tube.", "Bischoff et al. (2022); LHSC (2025)"),
 (False, "Restart the feed when it is safe to. Keep the head of the bed up for 30 to 60 minutes.", "A feed that nobody restarts means lost food, and a risk of low blood glucose.", "Nova Scotia Health (2023); Malcolm et al. (2018)"),
 (False, "Record each medication, and add all the water to the intake (Section 8.3). Come back to check the effect.", "Four medications with 30 mL flushes are 150 mL of water before you count what you mixed them in.", "CNO ({y:medication}); LHSC (2025)")]) + '''
''' + box("safety", "The syringe that fits the wrong line", '''<p>For many years, the tips of IV and feeding syringes fitted each other. Formula, breast milk and oral medications have been given into veins by mistake. ISMP Canada (2011) warned about severe harm to a baby after breast milk went into an IV line. New enteral connectors (the international design is called <strong>ENFit</strong>) do not fit IV lines. Until every device in Canada has changed, protect the client with your habits:</p>
<ul>
<li>Use enteral syringes for enteral medications, always. If the syringe does not fit, stop. Do not look for an adapter.</li>
<li>Trace the line from your hand to the client's body before you connect.</li>
<li>Label lines when the client has more than one.</li>
</ul>''') + box("judge", "Do the numbers on flushes", '''<p>Sources give different flush volumes. A European guideline says 30 mL before, between and after medications (Bischoff et al., 2022). A Nova Scotia guide says 10 to 30 mL between them (Nova Scotia Health, 2023). Four medications at 30 mL means 5 flushes, or 150 mL, each time. Three times a day, that is 450 mL. For a client with heart failure or a fluid limit, this matters. Ask for an order that fits the client.</p>''') + box("teach", "Teaching clients and families", '''<ul>
<li>Tell every pharmacy and prescriber, "I take my medications through a tube."</li>
<li>Do not crush anything new until the pharmacist says that it is all right.</li>
<li>One at a time, with water in between. Never put medication in the formula bag.</li>
<li>If the tube blocks, try warm water gently. Then call. Do not use a wire, juice or cola.</li>
</ul>''') + box("life", "Children and older adults", '''<ul>
<li><strong>Children:</strong> flushes are much smaller, so follow the order. Use an oral or enteral syringe that measures small doses exactly. With some low-volume tips, the fluid in the tip can change the dose. Follow the maker's directions.</li>
<li><strong>Older adults:</strong> they often have many medications. A tube is a good reason to ask for a medication review: does the client still need them all?</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
''' + sbar("This is Tamar, student nurse on 3 East. I have a question about Mr. Figueroa's metoprolol before I give it.",
 "He now has a nasogastric (NG) tube and takes nothing by mouth. His order was written before the tube went in. It says metoprolol SR 100 mg by mouth once a day.",
 "SR is a slow-release tablet, so I have not crushed it. The 0900 dose is due now. BP 148/84, pulse 78.",
 "Could you change the order to a form and a route that work with his tube? I have asked the pharmacist what would be equal. Should he have anything in the meantime?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-08-23 0900 Feed stopped. Tube mark 55 cm, unchanged; head of bed 40°. Acetaminophen liquid 650 mg and ramipril 5 mg (capsule opened, per pharmacist) given separately via NG tube, with 30 mL water before, between and after. Tube flowed freely. Water total 120 mL, with mixing. Feed restarted 0912 at 60 mL/h. — T. Student, PN student")

GTUBE = skill_open(
 '<p>A <strong>gastrostomy tube (G-tube)</strong> goes through the wall of the abdomen into the stomach (<a href="#fig-gtube">{{ref:gtube}}</a>). One common type is the <strong>percutaneous endoscopic gastrostomy (PEG)</strong> tube, which is placed with a camera. A <strong>jejunostomy</strong> tube ends in the small bowel, and a <strong>gastrojejunostomy (GJ)</strong> tube goes through the stomach into the small bowel. The opening is called the <strong>stoma</strong>, and the passage through the abdominal wall is the <strong>tract</strong>. This section covers the care of the site, what to do when a tube comes out, and how to remove a nasogastric tube.</p>',
 "Know what you may do with this tube", '''<p>Putting an instrument, a hand or a finger into an artificial opening in the body is a <strong>controlled act</strong> (College of Nurses of Ontario [CNO], {y:scope}). Daily cleaning of the skin is not. Replacing a G-tube, and moving or turning one, depends on the type of tube, the order and the policy, and needs extra training. Removing an NG tube needs an order. <strong>Never pull out a PEG tube yourself.</strong> Some have a hard inner bumper, and only a trained person can remove them.</p>''',
 ["Order or care plan: type of tube, date of insertion, length at the skin", "Gloves", "Saline and gauze for a new site; mild soap, water and a soft cloth for a healed one", "Dressing, only if ordered or if there is drainage", "Measuring tape", "For NG removal: towel, tissues, 60 mL enteral syringe, bag for waste, supplies for mouth care"]) + '''
{{fig:gtube}}
{{fig:peg_kit}}
<h2 id="{ID}-steps">Steps: caring for the site</h2>
''' + steps("Table 8.22 Caring for a gastrostomy site (★ critical step)", [
 (False, "Do the routine in Section 1.1.", "Sets up safe care.", "Section 1.1"),
 (False, "Find out the type of tube, the date it was first inserted, and how often it may be turned or moved.", "A new tract is easy to damage. Some tubes must never be turned.", "Bischoff et al. (2022)"),
 (False, "Ask about pain. Look at the stoma, and at the skin under the outer disc, for redness, swelling, drainage, bleeding or extra tissue (<a href='#fig-peg_site'>{{ref:peg_site}}</a>). On darker skin, feel for warmth and firmness, and compare with nearby skin.", "Infection and pressure from the disc are easier to treat early. Redness may be hard to see on darker skin.", "Bischoff et al. (2022); Section 6.1"),
 (True, "Read the number on the tube at the skin (<a href=\"#fig-peg_kit\">{{ref:peg_kit}}</a>), or measure the length outside. Compare it with the chart.", "A change means that the tube has moved in or out. Feed could then go to the wrong place.", "National Institute for Health and Care Excellence (NICE, 2017); Nova Scotia Health (2023)"),
 (False, "For about the first week, or until healed: clean once a day with saline, using clean or aseptic technique as ordered. After that: mild soap and water.", "A new opening is a wound. Once it is healed, ordinary washing is enough.", "Bischoff et al. (2022); Nova Scotia Health (2023)"),
 (False, "Start at the stoma and work outward. Use a clean piece each time. Clean the tube from the skin outward, and under the disc.", "This moves germs away from the opening.", "Nova Scotia Health (2023)"),
 (False, "Dry the skin well. Leave a healed, dry site open to the air. If there is drainage, use a thin dressing over the disc, or under it only if it does not pull. Change it when it is wet.", "Wet skin breaks down. A thick pad under the disc puts pressure on the stomach wall.", "Bischoff et al. (2022); Nova Scotia Health (2023)"),
 (True, "Check that the outer disc is not tight: there should be a small gap of about 5 mm between the disc and the skin. Report a disc that is tight or that presses into the skin.", "A tight disc can pull the inner bumper into the stomach wall. This is <strong>buried bumper syndrome</strong>, and it is serious.", "Bischoff et al. (2022); Nova Scotia Health (2023)"),
 (True, "Turn or move the tube <strong>only</strong> if the order or policy says so for this tube. Never turn a GJ or jejunostomy tube, or one that is stitched in place.", "Turning can pull a small bowel tube out of position.", "Bischoff et al. (2022); Nova Scotia Health (2023)"),
 (False, "Secure the tube to the abdomen without tension. Use a binder or clothing over it if the client pulls at it. Complete the closing routine and record.", "Pulling widens the opening, causes leaks and can pull the tube out.", "Bischoff et al. (2022); agency policy")]) + '''
{{fig:peg_site}}
<p><strong>Sources differ on the details.</strong> The European guideline advises turning a healed PEG tube daily, and moving it in and out at least once a week. It sets the gap at 5 to 10 mm (Bischoff et al., 2022). The Nova Scotia guide starts gentle daily turning 24 hours after insertion, and uses a gap of 2 to 5 mm (Nova Scotia Health, 2023). A gap of 5 mm fits both. Follow the order for your client's tube.</p>
''' + table("Table 8.23 Problems at a gastrostomy site", ["What you see", "What it may be", "What to do"], [
 ["Spreading redness, warmth, pus, more pain, fever", "Infection", "Report today. Mark the edge of the redness. Do not start an ointment without an order"],
 ["Tube hard to move, pain with flushing, leaking", "Buried bumper", "Stop using the tube. Report at once"],
 ["Moist, red, raised tissue that bleeds easily", "Extra granulation tissue, often from rubbing or leaking", "Secure the tube. Report; it can be treated"],
 ["Formula or stomach fluid on the skin", "A loose tube, a balloon that has lost water, constipation, or a wide tract", "Protect the skin with a barrier product. Report. Do not just add more gauze"],
 ["Sudden severe abdominal pain, a hard abdomen or fever after a feed", "Leak into the abdomen (peritonitis)", "<strong>Stop the feed. Emergency</strong>"]],
 "Based on Bischoff et al. (2022) and Royal Children's Hospital Melbourne (2026).") + '''
<h2 id="{ID}-out">The tube has come out</h2>
<p>Time matters, and so does the age of the tract (Table 8.24).</p>
{{tab:tube_out}}
<ul>
<li><strong>First inserted less than 4 weeks ago:</strong> this is an <strong>emergency</strong>. The stomach may not have sealed to the abdominal wall. A tube pushed in blindly can end up in the abdomen, outside the stomach, and the next feed would go there too. Put nothing in the opening. Cover it, stop everything that goes by tube, and call the physician at once (Bischoff et al., 2022; Nova Scotia Health, 2023). Between 2 and 4 weeks, a physician may decide to try a new tube, but contrast and an X-ray must confirm its position before it is used.</li>
<li><strong>First inserted more than 4 weeks ago:</strong> a trained person can usually replace it right away, or use a balloon catheter of the same size to hold the tract open for a short time (Bischoff et al., 2022). The opening can close very quickly, so do not leave it until the morning. In children, the aim is within 4 hours (Royal Children's Hospital Melbourne, 2026).</li>
<li><strong>Poor healing:</strong> malnutrition, diabetes and a weak immune system slow the healing of the tract (Bischoff et al., 2022). If you do not know the date, treat the tract as new.</li>
<li><strong>After any replacement:</strong> do not feed until the position has been confirmed, for example with a pH of 5 or lower, or with contrast and an X-ray if there is any doubt (Bischoff et al., 2022). This is the limit in the European guideline for gastrostomy tubes. Your agency may use 5.5, as for a nasogastric tube (Section 8.5).</li>
</ul>
<h2 id="{ID}-remove">Steps: removing a nasogastric tube</h2>
''' + steps("Table 8.25 Removing a nasogastric tube (★ critical step)", [
 (False, "Check the order. Check that the client no longer needs the tube: they can eat and drink safely, or there is another plan for food, fluid and medications. For a drainage tube, ask about nausea and check the abdomen.", "Removing it too early may mean putting in another one.", "NSW Health (2023a); Doyle &amp; McCutcheon (2015)"),
 (False, "Do the routine in Section 1.1.", "Sets up safe care.", "Section 1.1"),
 (False, "Sit the client up. Place a towel on the chest and give the client tissues. Put on gloves, and eye protection if there could be a splash.", "Removal causes tears, a runny nose and sometimes gagging.", "NSW Health (2023a); Doyle &amp; McCutcheon (2015)"),
 (True, "Turn off the feed or the suction, and disconnect it.", "Formula that is still running can go into the airway as the tube comes out. Suction can tear the lining.", "NSW Health (2023a)"),
 (False, "Push 10 to 20 mL of air through the tube to clear it. Unpin it from the gown and take off the tape.", "Clearing the tube keeps fluid from dripping into the throat. This is the only reason to push in air. It is not a test of position.", "NSW Health (2023a), for the tape; Doyle &amp; McCutcheon (2015), for the air"),
 (True, "Ask the client to take a deep breath and hold it. Pinch the tube closed, and pull it out in one smooth, steady movement. If it does not come easily, stop and get help.", "Holding the breath closes the airway. Pinching keeps fluid in the tube. A tube that is stuck may be knotted or caught.", "NSW Health (2023a); Doyle &amp; McCutcheon (2015)"),
 (False, "Wrap the tube in the towel or bag. Check that the whole tube is there. Offer tissues, mouth care and a nose wipe.", "The sight of the tube is unpleasant. A missing piece must be reported.", "NSW Health (2023a); Doyle &amp; McCutcheon (2015)"),
 (False, "Look at the nostril for pressure injury. Measure and record any drainage.", "The tube may have hidden damage to the skin.", "London Health Sciences Centre (LHSC, 2025)"),
 (False, "Watch for nausea, vomiting, a swollen abdomen and trouble with breathing. Do not give food or fluid until you know that the client may have it. Complete the closing routine.", "The first hours show whether the client can manage without the tube.", "NSW Health (2023a)")]) + '''
<p class="small">Source note: no Ontario or Canadian guideline was found in December 2026 for how to take the tube out (steps 3 to 7). An Australian guideline, NSW Health (2023a), is cited, with a Canadian open textbook, Doyle and McCutcheon (2015), for the air in step 5 and the held breath in step 6.</p>
''' + box("life", "Children, older adults and life with a tube", '''<ul>
<li><strong>Children:</strong> many have a low, flat "button" tube. Families often know the tube better than you do, so ask them. They should have a spare tube or a catheter ready at all times (Hospital for Sick Children, 2026b). Some services call the specialist team for any tube that comes out within 12 weeks of the first insertion (Royal Children's Hospital Melbourne, 2026).</li>
<li><strong>Older adults with dementia:</strong> a tube that is pulled out again and again is a message. Look for pain and itching, and ask whether the tube still fits the person's goals.</li>
<li><strong>Everyone:</strong> once the site is healed, clients can shower, bathe and swim with the site covered (Nova Scotia Health, 2023). Ask how the tube affects clothing, sleep, sex and eating with others. People may not raise these things on their own.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
''' + sbar("I am calling from Mr. Teodor Ilic's home. His gastrostomy tube came out about 20 minutes ago.",
 "He is 72 and has had throat cancer. The PEG tube was first put in 12 days ago. It is his only way to take food and medications.",
 "The tube came out whole. I have covered the opening with clean gauze and put nothing in it. His abdomen is soft. Pain 2 out of 10. BP 128/76, pulse 88, temperature 36.9 °C. His last feed ended two hours ago.",
 "The tract is less than 4 weeks old, so I am sending him to emergency now, with the tube. Can you tell the team that placed it? He has missed his 1200 medications.") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-08-26 1000 PEG site care (inserted 2026-06-12). 3.5 cm mark at skin, same as chart. Skin intact, no redness, warmth or pain; small amount of dried clear drainage cleaned with soap and water. Disc 5 mm from skin. Tube turned once, per order; moves freely. Left open to air and secured. Client washed own site with coaching. — T. Student, PN student") + doc("2026-08-29 1430 NG tube removed as ordered. No feed since 1400. Cleared with 20 mL air; removed intact on held breath. Right nostril skin intact. Mouth care given. 1530 No nausea; abdomen soft. Swallowing plan in place: level 5 food, level 2 drinks. — T. Student, RN student")
