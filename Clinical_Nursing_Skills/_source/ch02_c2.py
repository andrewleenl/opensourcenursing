from lib import steps, box, table, doc, sbar, skill_open

PRECAUTIONS = skill_open(
 '<p>Additional precautions are added to routine practices when a client has, or may have, an infection that spreads by contact, by droplets or through the air. Setting them up means putting the client in the right place, getting the right equipment to the door, telling everyone who needs to know, and making sure that the client is not forgotten behind it (Provincial Infectious Diseases Advisory Committee [PIDAC], 2025b).</p>',
 "Nurses can start precautions", '<p>Starting additional precautions is not a controlled act. PIDAC (2025b) says that every health care setting should have a policy that lets <strong>any regulated health professional start them as soon as symptoms appear</strong>, without waiting for a laboratory result. RNs and RPNs do this. Students do it with their instructor or nurse. <strong>Stopping</strong> them is different: consult infection prevention and control (IPAC) first, or follow your agency\'s policy.</p>',
 ["The correct sign for the door or bed space", "A cart or caddy with gloves, gowns, medical masks, eye protection and, for airborne precautions, N95 respirators", "Hand rub inside and outside the room", "Waste container, laundry hamper and, if needed, a sharps container inside the room", "Dedicated equipment: thermometer, stethoscope, blood pressure cuff, commode", "Disinfectant your agency approves, including a sporicide for <em>C. difficile</em>", "Masks, tissues and hand rub for the client"]) + '''
<h2 id="{ID}-types">The three types</h2>
{{tab:precautions}}
''' + table("Table 2.16 Start with the symptom", ["What you see", "Start now, before the diagnosis"], [
 ["New diarrhea or vomiting that may be infectious", "Contact"],
 ["Draining wound that a dressing cannot contain", "Contact"],
 ["New cough, fever or shortness of breath with no diagnosis", "Droplet and contact"],
 ["Rash that could be measles or chickenpox", "Airborne, with contact. Add droplet if it could be measles"],
 ["Cough for weeks, weight loss, night sweats, or other reasons to suspect tuberculosis (TB)", "Airborne, with an N95"],
 ["Severe headache, stiff neck and fever (possible meningitis)", "Adult: droplet. Child: droplet and contact"]],
 "Source: PIDAC (2025b), Table 2 and Appendix N. Follow your agency's list.") + table("Table 2.17 Common infections and the precautions they need", ["Infection", "Precautions", "Continue at least until"], [
 ["<em>Clostridioides difficile</em>", "Contact", "Formed stool for at least 48 hours"],
 ["Norovirus", "Contact", "48 hours after symptoms stop"],
 ["MRSA (methicillin-resistant <em>Staphylococcus aureus</em>)", "Contact. Add droplet if it is in the sputum and the client is coughing", "Clearance criteria are met"],
 ["Scabies", "Contact", "24 hours after treatment is applied (typical scabies)"],
 ["Seasonal influenza", "Droplet and contact", "5 days after symptoms began, and no longer a risk"],
 ["Whooping cough (pertussis)", "Droplet", "5 days after treatment starts"],
 ["Meningococcal disease", "Droplet", "24 hours after effective treatment starts"],
 ["TB of the lungs or larynx", "Airborne", "TB is ruled out. If it is confirmed: 2 weeks of effective treatment, clear improvement, and 3 negative smears in a row if the first was positive. Or at least 4 weeks of effective treatment with no smears needed, unless the TB resists several drugs"],
 ["Chickenpox; shingles that is widespread or in a client with a weakened immune system", "Airborne and contact. Immune staff only", "All lesions are crusted and dry"],
 ["Measles", "Airborne, droplet and contact, with an N95. Immune staff only", "4 days after the rash starts. Longer if the client's immune system is weakened"]],
 "Source: PIDAC (2025b), Appendix N. These are minimum times. IPAC or your agency's policy decides when precautions stop.") + box("safety", "Measles: an N95 for everyone, even if you are immune", '''<p>You may have learned that nurses who are immune to measles do not need an N95. <strong>That has changed.</strong> Fully vaccinated health care workers have caught measles at work. Now only staff with presumed immunity should go into the room, <strong>and</strong> they all wear a fit-tested, seal-checked N95 (Public Health Agency of Canada [PHAC], 2025). Appendix N of the Ontario document says the same, and adds gloves, a gown and eye protection (PIDAC, 2025b). An older table in the same document still has the previous advice, so use Appendix N.</p>''') + box("canada", "Mask or N95 for respiratory viruses?", '''<p>For influenza, respiratory syncytial virus (RSV) and COVID-19, the Ontario minimum for direct care is a medical mask, eye protection, a gown and gloves. A fit-tested N95 is also an accepted choice, and you may choose one after your own risk assessment, for example for a procedure that creates more aerosols. The committee found too little evidence to say that one protects better than the other in this setting (PIDAC, 2025a). Your employer may require an N95. Follow that rule.</p>''') + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 2.18 Setting up additional precautions (★ critical step)", [
 (True, "When you see a symptom that could mean an infection, decide on the type of precautions and start them now. Combine types if you need to.", "Every hour of waiting exposes more people. Precautions are easy to stop if the test is negative.", "PIDAC (2025b)"),
 (False, "Keep others safe right away. Give the client a medical mask if they can tolerate it and the route is droplet or airborne. Draw the curtain, or close the door for airborne.", "Controls the source while you get organized.", "PIDAC (2025b)"),
 (True, "Place the client. <strong>Contact or droplet:</strong> a single room with its own toilet if possible. If there is none, stay at least 2 metres from others with the curtain drawn.", "Distance stops touch and droplets.", "PIDAC (2025b)"),
 (True, "<strong>Airborne:</strong> an airborne infection isolation room, with door and windows closed (<a href=\"#fig-negroom\">{{ref:negroom}}</a>).", "Only special airflow stops airborne particles.", "PIDAC (2025b)"),
 (True, "For an airborne infection isolation room, check that the monitor shows <strong>negative pressure</strong> (<a href=\"#fig-monitor\">{{ref:monitor}}</a>) before the client arrives, and every day. If your site has no such room, arrange a transfer, and keep the client masked in a single room with the door closed.", "If the pressure is wrong, air flows out into the hall.", "PIDAC (2025b); PHAC (2013)"),
 (False, "Put the correct sign where people will see it before they go in (<a href=\"#fig-signs\">{{ref:signs}}</a>). It names the precautions, not the diagnosis.", "Protects staff, visitors and the client's privacy.", "PIDAC (2025b)"),
 (False, "Stock clean equipment outside the room, with hand rub. Put the waste container and hamper inside, near the exit.", "Clean stays out, and dirty stays in.", "PIDAC (2025b)"),
 (False, "Keep a thermometer, stethoscope, cuff and commode for this client only. Leave paper charts and tablets outside.", "Shared items carry microorganisms to the next client.", "PIDAC (2025b)"),
 (False, "Explain to the client and family what the precautions are, why they are needed, what they can still do, and how to clean their hands. Check understanding.", "People who understand are less afraid and more able to help.", "PIDAC (2025b)"),
 (False, "Tell the nurse in charge, the physician or nurse practitioner, and IPAC. Ask about roommates and other people who may have been exposed.", "IPAC confirms that the precautions fit. Some infections must be reported to public health.", "PIDAC (2025b)"),
 (True, "Keep the same schedule of assessment, turning, fluids, medication and conversation as for any other client. Check the call bell each time you leave.", "Isolated clients are at risk of missed vital signs, medication errors, falls and loneliness.", "PIDAC (2025b)"),
 (False, "Limit transport to what is needed. Call ahead. The client wears a medical mask for droplet or airborne precautions, never an N95. Staff who move a client with TB wear an N95.", "Warns the next department, and controls the source.", "PIDAC (2025b)"),
 (False, "Document the type, the reason, the start time, who was told and what was taught. Review every day. Consult IPAC before you stop.", "Precautions should last as long as the risk does, and no longer.", "PIDAC (2025b)"),
]) + '''
{{fig:negroom}}
{{fig:monitor}}
{{fig:signs}}
<p>After a client on airborne precautions leaves, keep the door closed until the air has cleared. With 12 air changes an hour, it takes about 23 minutes to remove 99% of airborne particles, and about 35 minutes to remove 99.9% (PIDAC, 2025b). If nobody knows the number of air changes, two hours is a careful estimate (Public Health Ontario, 2026). Your agency may set one fixed time. Anyone who goes in sooner needs an N95.</p>
''' + box("rn", "Possible measles: the RN's first hour", '''<p>The RN in charge runs several jobs at once. Public Health Ontario (2026) sets out the main ones:</p>
<ul>
<li><strong>Room:</strong> mask on, then straight to an airborne infection isolation room with the door closed. If there is none, use a single room with the door closed, and arrange a transfer.</li>
<li><strong>Staff:</strong> assign only people with <em>proof</em> of immunity: two documented vaccine doses, or a blood test. For health care workers, being born before 1970 is not proof, and neither is "I think I had it." Then everyone who goes in wears the N95, eye protection, gown and gloves.</li>
<li><strong>Public health:</strong> call the local unit now. Do not wait for the laboratory.</li>
<li><strong>Contacts:</strong> start a list of everyone who shared the air. The virus can stay in the air for up to two hours, so include people who used the waiting area or the room after the client left.</li>
</ul>
<p>The list is urgent. Vaccine can protect a contact only within 72 hours of the exposure, and immune globulin only up to 6 days (Public Health Ontario, 2025b). Flag those at highest risk first: babies under 6 months, pregnant people who are not fully vaccinated, and people with a weakened immune system. Public health decides who is offered what.</p>''') + box("safety", "Extra care with C. difficile", '''<p>Use a dedicated commode if the client does not have their own toilet. The bathroom is cleaned twice a day with a sporicide, because ordinary disinfectants do not kill spores. Do not take a rectal temperature. Wear gloves and a gown, and see Section 2.2 for hand hygiene (PIDAC, 2013).</p>''') + box("life", "Being alone behind the door", '''<ul>
<li><strong>Children:</strong> a parent usually stays, and needs teaching and support too. Bring toys that can be cleaned or that go home with the child. Explain the mask and gown in simple words.</li>
<li><strong>Older adults:</strong> being alone can add to confusion, falls and poor intake. Put up a clock and a calendar, get glasses and hearing aids on, and plan short visits. In long-term care, balance precautions with the resident's home life, case by case.</li>
<li><strong>Indigenous clients and families:</strong> ask how to make room for ceremony, medicines or family presence, and bring in an Indigenous patient navigator if the client wants one.</li>
<li><strong>Clients who speak another language:</strong> use a professional interpreter by phone or video. Masks make a second language harder.</li>
<li><strong>Home and community:</strong> an airborne infection isolation room is not possible at home. Ask your agency and public health for a plan before you visit.</li>
</ul>''') + '''
<h2 id="{ID}-chemo">After chemotherapy: protect yourself from body fluids</h2>
<p>These precautions stop a drug, and not a germ. After chemotherapy, small amounts of the drug leave the body in urine, stool, vomit, blood and saliva (BC Cancer, 2026). The amounts are small, but you may meet them every shift for years. Some of these drugs can harm a pregnancy.</p>
<ul>
<li><strong>How long:</strong> usually for 48 hours after the last dose. If the client takes a cancer drug every day, it is the whole time, and 48 hours after the drug is stopped (BC Cancer, 2026). Look for a sign at the door, and ask what the stop date is.</li>
<li><strong>What to wear:</strong> two pairs of gloves and a protective gown, for body fluids, soiled linen and soiled equipment. Add face protection if anything could splash. This is the Ontario guideline (Kennedy et al., 2023). An ordinary cloth or thin isolation gown may let fluid through, so ask for the right one.</li>
<li><strong>Toilet:</strong> ask everyone to sit. Put the lid down before you flush (BC Cancer, 2026). Empty a bedpan, a urinal or a drainage bag close to the bowl, and slowly.</li>
<li><strong>Linen and waste:</strong> do not shake it. Use the bags that your agency has for cytotoxic waste.</li>
<li><strong>If it touches you:</strong> wash the skin with soap and water at once. Rinse an eye for 15 minutes (BC Cancer, 2026). Then report it, as you would report a splash of blood (Section 2.8).</li>
<li><strong>If you are pregnant, breastfeeding or trying to conceive,</strong> tell your manager or teacher. The Ontario guideline asks employers to consider other duties for you (Kennedy et al., 2023). You do not have to give a reason in front of others.</li>
</ul>
<p>Tell the client why you dress this way: "The medicine helps you. I do not need it, so I cover up." At home, family members wear gloves for body fluids, and wash soiled laundry twice, the first time on its own (BC Cancer, 2026). Hugging and eating together are safe.</p>
<h2 id="{ID}-report">What to report</h2>
''' + sbar("\"This is Noor Siddiqui, RPN, on 2 West, about Ms. Gloria Mensah in room 8. She has had four loose, watery stools since midnight.\"",
 "\"She is 71, and 6 days into antibiotics for pneumonia. She shares a room and a toilet with one other client.\"",
 "\"Her temperature is 38.1 °C, her abdomen is tender, and she feels weak. I think it could be <em>C. difficile</em>.\"",
 "\"I started contact precautions at 0715 and gave her a dedicated commode. Please come and assess her and order a stool test. Can we find her a single room? I will call infection control now.\"") + '''
<h2 id="{ID}-document">Documentation example</h2>
''' + doc("2026-03-03 0735. Loose watery stools x4 since 0000. T 38.1 °C, HR 98, BP 112/64, abdomen soft, tender LLQ. Contact precautions started 0715: sign posted, gown and gloves at door, dedicated commode and cuff. Reason and hand washing explained; client repeated back correctly. Dr. K. Yellowhorn and IPAC notified 0725. Stool specimen sent 0730 as ordered. ——— N. Siddiqui, RPN")

SHARPS = skill_open(
 '<p>A needlestick can pass hepatitis B, hepatitis C or human immunodeficiency virus (HIV) from one person to another in a second. Most injuries can be prevented by how you plan, hold and discard a sharp. When one does happen, what you do in the first minutes and hours makes a real difference. This section covers both, using guidance from Ontario, the Public Health Agency of Canada (PHAC) and the Canadian Centre for Occupational Health and Safety [CCOHS] (2024). Chapter 13 teaches the sharps steps for injections.</p>',
 "Safe sharps are the law in Ontario", '''<p>Handling sharps is part of many controlled acts, but preventing and responding to an injury needs no order. It is a duty.</p>
<ul>
<li>Employers must provide safety-engineered needles, and workers must use them, with narrow exceptions (O. Reg. 474/07).</li>
<li>Used needles must go straight into a puncture-resistant container, without being bent or recapped (O. Reg. 67/93, s. 114).</li>
<li>Medication for exposure to HIV, hepatitis B vaccine and immune globulin need an order or a directive.</li>
</ul>''',
 ["Safety-engineered device that you have been taught to use", "Sharps container, upright, within arm's reach and below its fill line", "Gloves, and face protection if blood may spray", "Good light, and a second person if the client may move", "For first aid: soap, running water, and an eyewash station"]) + '''
<h2 id="{ID}-steps">Steps: preventing an injury</h2>
''' + steps("Table 2.19 Handling sharps safely (★ critical step)", [
 (True, "Before you start, put a sharps container within reach. Check that it is below the fill line (<a href=\"#fig-sharps_wall\">{{ref:sharps_wall}}</a>), or less than three-quarters full.", "The shorter the trip to the container, the lower the risk. Overfilled containers injure people.", "PIDAC (2026); CCOHS (2024)"),
 (False, "Use a safety-engineered device, and know how its safety feature works before you use it on a client.", "It is required, and fumbling with a new device is a risk.", "O. Reg. 474/07"),
 (False, "Explain the procedure. Get help if the client may move suddenly. Clear the area and turn on the light.", "Sudden movement and clutter cause injuries.", "CCOHS (2024); Standard nursing practice"),
 (False, "Keep your eyes on the sharp while it is exposed (<a href=\"#fig-needle_open\">{{ref:needle_open}}</a>). Never pass it from hand to hand. If someone else needs it, put it down in a tray or agreed space.", "Passing is a common moment for injury to a colleague.", "CCOHS (2024)"),
 (True, "Right after use, turn on the safety feature (<a href=\"#fig-needle_shut\">{{ref:needle_shut}}</a>). <strong>Do not bend, break or recap</strong> a used needle.", "Recapping moves your other hand toward the point.", "O. Reg. 67/93; PIDAC (2026)"),
 (True, "Drop the whole device into the sharps container yourself, at once. Do not set it on the bed, the tray or a table. Never reach in.", "A sharp left behind injures the next person, often a cleaner or the client.", "O. Reg. 67/93; PIDAC (2026)"),
 (False, "Close and replace the container when it reaches the fill line. Do not push sharps down.", "Pushing down can force a point back up.", "PIDAC (2026); Standard nursing practice"),
 (False, "Count your sharps and check the bed and the floor before you leave.", "Finds a lost needle before someone else does.", "Standard nursing practice"),
]) + '''
{{fig:sharps_wall}}
{{fig:needle_open}}
{{fig:needle_shut}}
<p>Safety devices help, but they do not remove the risk. A Cochrane review found that the evidence for them was mostly of low quality and that results varied between devices (Reddy et al., 2017). The feature works only if you activate it, every time.</p>
<h2 id="{ID}-response">Steps: after a needlestick or splash</h2>
{{tab:needlestick}}
''' + steps("Table 2.21 First response to a blood or body fluid exposure (★ critical step)", [
 (False, "Stop. Make the client safe, and drop the sharp in the container if it is in your hand. Call for help.", "A loose sharp can injure someone else. A colleague can take over care.", "Standard nursing practice"),
 (True, "<strong>Needlestick or cut:</strong> take off your gloves. Encourage the wound to bleed, and then wash it right away, well but gently, with soap and warm running water. <strong>Do not scrub or use bleach.</strong>", "Bleeding and washing carry blood out of the wound. Antiseptics and bleach have not been shown to lower the risk.", "PIDAC (2026); PHAC (2013); Simcoe Muskoka District Health Unit (2014)"),
 (True, "<strong>Splash to the eyes, nose or mouth:</strong> flush well with running water. Use an eyewash station for the eyes (<a href=\"#fig-eyewash\">{{ref:eyewash}}</a>). <strong>Broken skin:</strong> rinse well with running water.", "Mucous membranes and broken skin are a way in.", "PHAC (2013)"),
 (False, "Report it <strong>now</strong> to the nurse in charge. Students: also tell your instructor. Do not wait until the end of the shift.", "The treatment that prevents HIV works best in the first hours.", "PHAC (2013); CCOHS (2024)"),
 (True, "Go for medical assessment at once: occupational health, or the emergency department if it is closed. If HIV medication is needed, it should start as soon as possible, best within 1 to 2 hours, and <strong>never later than 72 hours</strong> after the exposure.", "This treatment is called post-exposure prophylaxis (PEP). Delay makes it less likely to work, and after 72 hours it is not started.", "PIDAC (2026); Tan et al. (2025)"),
 (False, "Give the facts: the time, the type of device, whether it had been in a vein or artery, how deep it went, how much fluid, and your gloves or face protection.", "These decide how high the risk is.", "PIDAC (2026); Standard nursing practice"),
 (True, "Give your hepatitis B history: how many vaccine doses you had, and your antibody (anti-HBs) result. If you are not protected, hepatitis B immune globulin should be given <strong>within 48 hours</strong>.", "It works much less well after 48 hours, and its benefit after 7 days is not known. A level of 10 IU/L or more after a full vaccine series protects you.", "PHAC (2022)"),
 (False, "Let someone else speak with the source client about a blood test. Testing needs that person's consent. Do not look in their record for your own purposes.", "You are now involved. The client has the right to privacy and to decide freely.", "PIDAC (2026); Standard nursing practice"),
 (False, "Complete the incident report the same day. Your employer, or your school, completes the insurance claim.", "Protects your right to care and benefits, and helps to prevent the next injury.", "Agency policy"),
 (False, "Go to every follow-up visit and blood test, and ask about support.", "An early negative test does not rule out infection. Waiting for results is stressful.", "Tan et al. (2025)"),
]) + '''
{{fig:eyewash}}
''' + box("judge", "Should you make the wound bleed?", '''<p>This chapter follows Ontario's guide for clinical offices, from the Provincial Infectious Diseases Advisory Committee, which says to <em>encourage</em> bleeding, and then to wash well but gently, without scrubbing (PIDAC, 2026). That advice dates from 2013, and you will see other advice. A guide from one Ontario public health unit says to let the wound bleed freely, and adds that antiseptics have not been shown to help (Simcoe Muskoka District Health Unit, 2014). The national guideline does not mention bleeding at all. It says to rinse and wash gently (PHAC, 2013).</p>
<p>They all agree on the part that matters most: <strong>wash right away with soap and water, and then get help fast</strong>. Encouraging the wound to bleed takes only a moment. Never let it delay washing and reporting. If your agency's policy differs, follow it.</p>''') + table("Table 2.22 Risk and protection after one needlestick from an infected source", ["Virus", "Average chance of infection", "What can prevent it", "Follow-up tests"], [
 ["Hepatitis B", "6% to 30% if you are not immune. Close to none if you are", "Vaccine before exposure. After exposure: vaccine, and immune globulin within 48 hours if needed", "As directed, based on your immunity and the source"],
 ["Hepatitis C", "About 1.8% in older studies. Only 0.1% in a large 13-year series from one centre (Egro et al., 2017)", "No vaccine and no PEP. It can be treated if infection is found", "Antibody test, with a last test at 6 months. An RNA test at 3 to 6 weeks may be added"],
 ["HIV", "About 0.3%", "PEP for 28 days, started as soon as possible, within 72 hours", "With PEP: at the start, at 4 to 6 weeks and at 12 weeks"]],
 "Sources: CCOHS (2024); PHAC (2022); PIDAC (2026); Tan et al. (2025). Your own risk depends on the device, the depth, the amount of blood and the source's treatment.") + '''
<p>PEP is not needed after every needlestick. It is not started when the source is known to be HIV negative, or when the source's HIV status is unknown but the person comes from the general population. It <em>is</em> started after a needlestick when the source has HIV with a viral load above 200 copies/mL, or has unknown status and comes from a group where HIV is common (Tan et al., 2025). If the source has HIV with a viral load below 200 copies/mL, it is decided case by case. This is a decision for a clinician. Your job is to get there in time for it to be made. Tell them if you are or could be pregnant, or are breastfeeding or chestfeeding, and list your medications.</p>
''' + box("rn", "A colleague was just stuck: what the RN in charge sorts out", '''<ul>
<li><strong>Send them now.</strong> Take over the client. Do not hold your colleague back for the incident form or the source's results. An HIV test is done when PEP starts, but PEP does not wait for it (Tan et al., 2025).</li>
<li><strong>HIV: ask how, and from whom.</strong> A needlestick with real exposure to blood, from a source with a viral load above 200 copies/mL, means PEP. A splash to the eyes, mouth or broken skin from the same source is decided case by case (Tan et al., 2025).</li>
<li><strong>Hepatitis B: ask for the number.</strong> A known anti-HBs level of 10 IU/L or more after a full vaccine series needs no treatment. Vaccinated but never tested means a blood level as soon as possible. If results for your colleague and the source will not be back within 48 hours, they are treated as possibly exposed. The dose of immune globulin is 0.06 mL/kg, given intramuscularly (PHAC, 2022).</li>
<li><strong>Hepatitis C:</strong> nothing prevents it after the injury, so the follow-up tests matter. Make sure that they are booked.</li>
<li><strong>The source client:</strong> ask someone who was not hurt to explain the test and ask for consent, and have the consent talk charted (PIDAC, 2026).</li>
</ul>''') + box("deeper", "If the source person says no to testing", '''<p>The answer is respected, and your care goes ahead without the result. In Ontario, the <em>Mandatory Blood Testing Act, 2006</em> lets a person who was exposed in certain circumstances apply to the medical officer of health for a blood test of the other person. The application needs a report from a physician or nurse practitioner made within 30 days of the exposure. Occupational health can tell you whether it applies to you. It is far too slow to guide the decision about PEP, so do not wait for it.</p>''') + box("life", "Different people, different risks", '''<ul>
<li><strong>Children:</strong> have a second person to hold and comfort the child. Keep sharps and the container out of the child's sight and reach.</li>
<li><strong>Older adults and clients who are confused:</strong> a tremor or a sudden pull can cause an injury. Explain each step, and do not rush.</li>
<li><strong>Pregnant or breastfeeding staff:</strong> report at once, and say so. Do not assume that you cannot be treated.</li>
<li><strong>Home and community:</strong> carry a small sharps container. Look before you sit, or before you put your hand into bedding or a bag.</li>
</ul>''') + box("teach", "Used needles and lancets at home", '''<p>Never put used sharps in the garbage or the recycling. They can hurt family members, pets and the workers who handle the waste (Health Products Stewardship Association [HPSA], n.d.). Before the client goes home, teach them to:</p>
<ul>
<li><strong>Get a free sharps container</strong> from a pharmacy that takes part in the Ontario Sharps Collection Program.</li>
<li><strong>Drop each sharp in right after use:</strong> needles, pen needles, lancets, syringes, auto-injectors and infusion sets. Put nothing else in it.</li>
<li><strong>Keep it where children and pets cannot reach it.</strong></li>
<li><strong>Close it for good when it is full,</strong> and take it back to a pharmacy that takes part. This is also free.</li>
<li><strong>Take unwanted medications back too,</strong> but never in the sharps container.</li>
</ul>
<p>The program is for people at home. It does not take containers from hospitals, long-term care homes or offices (HPSA, n.d.).</p>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report every exposure, even a scratch from a needle that looked clean. Report near misses as well: a needle left on a tray, or a container that is too full.</p>
''' + sbar("\"This is Kai Desjardins, nursing student with Ms. Alvarez on 5 South. I stuck my left index finger with a used insulin needle at 0835, about 5 minutes ago.\"",
 "\"It was a pen needle, just after a subcutaneous injection. I was wearing gloves. I don't know the client's hepatitis or HIV status. I had three doses of hepatitis B vaccine, and my antibody level was 45 two years ago.\"",
 "\"I have a small puncture that bled a little. I washed it with soap and water right away. The client is safe, and the needle is in the sharps container.\"",
 "\"I need to be seen now. Can you take over my client, and can someone else ask the client about testing? Where should I go at this hour?\"") + '''
<h2 id="{ID}-document">Documentation example</h2>
<p>Write the facts in the incident report. Your own injury, and your name, do not go in the client's health record.</p>
''' + doc("Incident report, 2026-03-08 0905. At 0835, in rm 14, sustained puncture to L index finger from used insulin pen needle while engaging safety shield after subcut injection. Gloves worn. Small amount of bleeding. Washed with soap and running water at 0836. Needle placed in sharps container. Charge nurse J. Whiteduck, RN, and instructor M. Alvarez, RN, informed 0840. Sent to occupational health 0850. ——— K. Desjardins, PN student")
