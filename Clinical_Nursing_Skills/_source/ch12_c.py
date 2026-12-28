from lib import steps, box, table, doc, sbar, skill_open

CNOM = "CNO ({y:medication})"
CNOD = "CNO ({y:documentation})"
TRU = "Thompson Rivers University (TRU, 2018)"
ORN = "Ernstmeyer &amp; Christman (2023)"
SNP = "Standard nursing practice"
BC = "BC College of Nurses and Midwives (BCCNM, 2026a)"
RPNAS = "Registered Psychiatric Nurses Association of Saskatchewan (RPNAS, 2024)"
CRTO = "College of Respiratory Therapists of Ontario (CRTO, 2022)"
NTG = "Sanofi-aventis Canada (2021)"

ORAL = skill_open(
 '<p>The oral route (PO, “by mouth”) is the most common, and for most clients it is the easiest. This section covers tablets, capsules and liquids. The main risks are choking, a wrong volume of liquid, and a tablet that should not have been crushed.</p>{{fig:splitter}}',
 "Oral medications", '''<p>Giving a medication by mouth is not a controlled act. You still need an order if the medication needs a prescription, or if the law for the setting requires an order (CNO, {y:medication}). If the client cannot have tablets, a nurse does not change the form or the route alone. Ask pharmacy and the prescriber. For medications through a feeding tube, see Section 8.7.</p>''',
 ["MAR and medications in their packages", "Disposable medicine cup, and an <strong>oral</strong> syringe for small volumes", "Water or another drink that the client can have", "Pill splitter (<a href=\"#fig-splitter\">{{ref:splitter}}</a>) or crushing device, if pharmacy has said that the product may be altered", "Applesauce, pudding or thickened fluid, if the care plan allows it", "Gloves, if you may touch the medication or the client's mouth"]) + '''
<h2 id="{ID}-swallow">Can this client swallow it?</h2>
<p>Before anything goes in the mouth, check that the client is awake, can sit up, and is allowed to take things by mouth. After a stroke, nothing goes by mouth until the client passes a swallowing screen, and that includes pills (Heart and Stroke Foundation of Canada, 2025; Section 6.10). If the client has a dysphagia plan, follow it for the drink and for the pills (Section 8.2). Look in the medical record for nausea, a feeding tube on suction, or a “nothing by mouth” (NPO) order. Ask which medications the client should still take while NPO. Do not guess.</p>
<h2 id="{ID}-crush">Can I split it, crush it or open it?</h2>
<p>Crushing changes how fast a medication works. In one Canadian report, a nurse crushed a <strong>slow-release</strong> hydromorphone tablet and tried to give it through a feeding tube. Crushing a slow-release tablet can release a large amount of medication all at once (ISMP Canada, 2013). In a Toronto case, slow-release oxycodone was crushed for a woman who could not swallow well after a stroke. She took in a 12-hour dose at once, and was found unresponsive (Cornish, 2005).</p>
<p>A <strong>Do Not Crush list</strong> names products that must not be altered. Use the one that your own hospital or pharmacy keeps, because it matches the products on your shelves (Cornish, 2005). No list is complete, and new products come out all the time. So the rule is simple: <strong>check with pharmacy before you split, crush or open anything</strong> (ISMP Canada, 2013).</p>
''' + table("Table 12.12 Oral forms, and whether they can be altered", ["Form", "What you may see on the label", "Split, crush or open?"], [
 ["Modified release", "ER, XR, XL, SR, CR, CD, XC, LA or “Contin”; “extended”, “slow”, “long-acting”", "<strong>Do not crush or chew.</strong> The full dose could come out at once. Split only if pharmacy confirms that this product can be split."],
 ["Enteric-coated", "EC; “enteric”", "<strong>Do not split, crush or chew.</strong> The coat protects the medication from the stomach, or the stomach from the medication."],
 ["Sublingual or buccal", "SL; “under the tongue”", "<strong>Do not crush.</strong> See Section 12.4."],
 ["Hazardous medication", "A cytotoxic or hazardous symbol", "<strong>Do not crush, split or open.</strong> The dust can harm you."],
 ["Irritating to the mouth or throat", "“Swallow whole with a full glass of water”", "<strong>Do not crush.</strong> It can cause ulcers."],
 ["Capsule", "Powder or small beads inside", "Ask. Some may be opened, but the beads must never be crushed."],
 ["Plain, scored tablet", "A line across the tablet", "It can often be split on the line. Confirm with pharmacy."],
 ["Orally disintegrating tablet", "ODT", "Place it on the tongue. No water is needed. Do not push it through the foil."],
], "Compiled from Cornish (2005), ISMP Canada (2013) and TRU (2018). Letters on a label are not standard, and some long-acting products have none. Always check.") + '''
<h2 id="{ID}-steps">Steps: tablets and capsules</h2>
''' + steps("Table 12.13 Giving tablets and capsules (★ critical step)", [
 (False, "Do the routine in Table 12.6, with the first two checks.", "Sets up safe care.", "Section 12.1"),
 (False, "Keep each dose in its package until you are at the bedside.", "The label stays with the medication.", TRU),
 (True, "Confirm two identifiers. Do the assessment that each medication needs. Explain each one.", "This is the last point at which you can hold the dose.", "ISMP Canada (2008); Accreditation Canada (2020), for identifiers; " + BC),
 (True, "Check that the client is awake and can swallow, and that they are allowed to take things by mouth.", "A sleepy client, or one with poor swallowing, can choke or aspirate.", "Heart and Stroke Foundation of Canada (2025); Section 6.10"),
 (True, "Help the client to sit upright. If they cannot sit, use a side-lying position.", "Both positions lower the risk of aspiration.", "Heart and Stroke Foundation of Canada (2021), for sitting upright; " + TRU),
 (True, "Do the third check. Open the package over the cup. Do not touch the medication with bare hands.", "Touch spreads germs, and some medications go through your skin.", CRTO + "; " + RPNAS + "; " + TRU),
 (True, "<strong>Do not crush, split or open anything until pharmacy has said that you can.</strong> Then crush each medication alone. Mix it with a <strong>small</strong> amount of soft food, and give it at once.", "A crushed slow-release opioid can give a 12-hour dose at once. And if the client stops halfway through a large bowl, you cannot know the dose.", "ISMP Canada (2013); Cornish (2005)"),
 (False, "Offer a sip of water first. Then give one tablet at a time, or as the client prefers, with enough water.", "A dry tablet can stick in the esophagus and burn it.", TRU + "; " + SNP),
 (False, "Suggest that the client keeps the head level or tips it slightly forward. Do not tip it back.", "A head that is tipped back opens the path to the airway.", "Section 8.1"),
 (True, "<strong>Stay until the client has swallowed everything.</strong> If you are not sure, ask to look in the mouth: under the tongue and in the cheeks.", "Pills can be held in the cheek, spat out, saved up or forgotten.", "CRTO (2022); BC College of Nurses and Midwives (BCCNM, 2026b)"),
 (False, "Ask the client to stay upright for 30 minutes.", "It helps the medication to reach the stomach and not come back up.", TRU + "; " + ORN),
 (False, "Document now. Then do the closing routine, and return to see the effect. After an oral pain medication, go back in 30 to 60 minutes.", "The record must match what the client took.", CNOD + "; " + ORN)]) + '''
<h2 id="{ID}-liquid">Steps: liquids</h2>
<p>With a liquid, the danger is the number. In one Canadian case, a baby was prescribed 2 mL of an antibiotic. The caregiver read the wrong scale on the syringe and gave 2 teaspoons, which is 10 mL: five times the dose (ISMP Canada, 2011). Use millilitres only.</p>
{{tab:measure}}
''' + steps("Table 12.15 Measuring and giving a liquid (★ critical step)", [
 (False, "Do steps 1 to 7 of Table 12.6, with the first two checks.", "Sets up safe care.", "Section 12.1"),
 (True, "Read the <strong>strength</strong> on the label: how many milligrams in how many millilitres? Work out the volume, and check that it makes sense.", "The same liquid can come in several strengths. A dose written only in millilitres hides this.", "ISMP Canada (2021)"),
 (False, "Shake a suspension well, unless the label says not to.", "The medication settles. Without shaking, the first doses are weak and the last ones are strong.", TRU + "; product label"),
 (True, "Choose the tool. For small or exact doses, use an <strong>oral syringe</strong> marked in mL. <strong>Never use a syringe that fits a needle or an IV line.</strong>", "An oral liquid in an injection syringe can be injected by mistake. People have died this way.", "CRTO (2022); U (2001), in an ISMP Canada column"),
 (False, "With a cup: put the bottle cap upside down on the table, and pour with the label facing your palm.", "The label stays readable, and the inside of the cap stays clean.", "Alberta Health Services (AHS, 2023c); " + SNP),
 (False, "Put the cup on a hard, level surface. Bend down so that your eye is level with the line (<a href=\"#fig-medcup\">{{ref:medcup}}</a>), and read the <strong>lowest part of the curve</strong> (the meniscus). Do not pour extra back into the bottle.", "Looking from above gives the wrong volume.", "AHS (2023c); " + SNP),
 (False, "With a syringe: draw up past the line, push out the air, then read at the edge of the plunger that touches the liquid.", "A bubble takes the place of medication.", SNP),
 (False, "<strong>Label the cup or syringe before you put it down:</strong> client, medication, strength, dose, volume and time. On a syringe, add “for oral use only”. If you prepare the dose at the bedside, keep the bottle beside you instead.", "No one can tell what is in a cup or a syringe by looking at it. You also need the label for the third check.", "ISMP Canada (2018), for labelling every syringe and container; " + SNP),
 (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "<strong>Confirm two identifiers</strong> against the MAR, ask about allergies, and do the <strong>third check</strong>: your label against the MAR.", "Nothing later will show that the dose went to someone else.", "ISMP Canada (2008); Accreditation Canada (2020); CRTO (2022), for allergies and the third check"),
 (True, "Sit the client up. Check that they are awake, can swallow, and are allowed to take things by mouth. If they have a dysphagia plan, check that it allows this liquid.", "Thin liquids can be harder to swallow safely than tablets.", "Heart and Stroke Foundation of Canada (2021), for sitting upright; Heart and Stroke Foundation of Canada (2025); Sections 6.10 and 8.2"),
 (False, "Give a syringe dose slowly into the side of the mouth, <strong>between the gum and the cheek</strong>, and wait for each swallow.", "Liquid squirted at the back of the throat can go into the airway.", ORN + "; Section 20.6"),
 (False, "Rinse the cup with a little water and offer that too, if the label and the client's fluid limit allow it.", "Thick liquids cling to the cup.", SNP),
 (False, "Document the dose in <strong>milligrams</strong> as ordered, and the volume if policy asks. Count the fluid if intake is measured.", "“5 mL” alone does not tell anyone the dose.", CNOD + "; ISMP Canada (2021)")]) + '''
{{fig:medcup}}
{{fig:childsyringe}}
''' + box("life", "oral medications at every age", '''<ul>
<li><strong>Infants:</strong> use an oral syringe with the baby held partly upright. Never mix a dose into a full bottle, because the baby may not finish it.</li>
<li><strong>Children:</strong> offer a choice that is real, such as which cup or which drink after (<a href="#fig-childsyringe">{{ref:childsyringe}}</a> shows a child taking a dose from an oral syringe). Never call medicine “candy”. See Section 20.6.</li>
<li><strong>Adults with arthritis or poor eyesight:</strong> ask pharmacy for easy-open lids or large print.</li>
<li><strong>Older adults:</strong> a dry mouth makes tablets stick. Offer water first. If there are many pills, ask for a medication review.</li>
</ul>''') + '''{{fig:organizer}}''' + box("teach", "Pills at home", '''<p>A weekly organizer can help (<a href="#fig-organizer">{{ref:organizer}}</a>). The pharmacy can also fill blister packs. Teach the client to take each medication with water, to measure liquids with the tool that came with them and never with a kitchen spoon (ISMP Canada, 2011), and to ask the pharmacist before they split, crush or open anything. Store all medications locked, and take old ones back to a pharmacy. Ask the client to show you how they will take the next dose. Use a professional interpreter for this teaching if the client needs one, and ask pharmacy for labels in a language that they read.</p>''') + box("teach", "When a dose is missed at home", '''<p>Every client will forget a dose one day, so plan for it before they go home. The right answer is not the same for every medication (MyHealth.Alberta.ca, 2024f).</p>
<ul>
<li><strong>Never take two doses to catch up,</strong> unless the prescriber has said so (NHS Specialist Pharmacy Service, 2025).</li>
<li><strong>Read the leaflet that came with the medication, or call the pharmacist.</strong> Ask before the client goes home, and write the answer beside each medication on their list.</li>
<li><strong>Some medications need a plan in writing:</strong> blood thinners, insulin, seizure and Parkinson medications, birth control pills, and methotrexate (NHS Specialist Pharmacy Service, 2025). One missed dose can matter, and so can one extra.</li>
<li><strong>If doses are missed often, ask why.</strong> The reason may be side effects, cost, too many pills, or a day that does not follow a routine. A phone alarm helps a person who forgets. It does not help a person who feels sick after every tablet.</li>
</ul>''') + box("canada", "Can the client get the medication at all?", '''<p>Teaching does not help a client who cannot pay. In a 2021 survey of adults who needed medication, 9% of non-Indigenous people skipped, cut or did not fill a prescription because of the cost. It was 11% for First Nations people living off reserve, 12% for Métis, and 23% for Inuit, although the number for Inuit is less certain (Statistics Canada, 2024). So ask everyone, in private and before they leave: <strong>“Is the cost of any of these a problem for you?”</strong> If it is, tell the prescriber and the pharmacist that day. There may be a covered product, or one of these plans:</p>
<ul>
<li><strong>Ontario Drug Benefit:</strong> for people aged 65 or older, and for people in long-term care homes, in home care, or on Ontario Works or the Ontario Disability Support Program (Government of Ontario, 2026a).</li>
<li><strong>OHIP+:</strong> for people aged 24 or younger who have no private plan (Government of Ontario, 2026b).</li>
<li><strong>Trillium Drug Program:</strong> for households that spend about 4% or more of their income after tax on prescriptions (Government of Ontario, 2026c).</li>
<li><strong>Non-Insured Health Benefits (NIHB):</strong> for registered First Nations people and recognized Inuit, on or off reserve. There is no deductible and no co-payment. Some medications need <strong>prior approval</strong>: the pharmacy calls the program, and the prescriber fills in a form (Indigenous Services Canada, 2026). Start this before discharge. Waiting for approval can delay the medication or the trip home (Swidrovich, 2019).</li>
</ul>
<p>If the client lives on a reserve or in a remote community, ask which pharmacy serves it, and on what days medications arrive. The client may need a supply to take home (Swidrovich, 2019).</p>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report coughing or choking, vomiting soon after a dose, pills found in the mouth or the bed, a refused dose, or a form that the client cannot take. If the client vomits, do not repeat the dose. Look for the pill, note the time, and call.</p>
''' + sbar("This is Emeka, the nursing student caring for Mrs. Laurier in room 310. She cannot swallow her potassium tablets.",
 "She has slow-release potassium chloride 20 mmol PO ordered twice a day. The tablets are large, and the label says to swallow them whole.",
 "She is alert, and she swallows water and small pills without coughing. She tried one tablet today and gagged. She has not had this dose.",
 "I have not crushed it, because it is slow-release. Could you order a liquid form? I have called pharmacy, and they stock one.") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-09-10 0930 Amoxicillin oral suspension 500 mg (10 mL of 250 mg/5 mL) PO given by oral syringe, client sitting upright. Swallowed without coughing. No rash or itching; tolerated previous doses. Reviewed need to finish the course. — E. Okonjo, nursing student")

SUBL = skill_open(
 '<p><strong>Sublingual (SL)</strong> means under the tongue. <strong>Buccal</strong> means between the cheek and the gum. The medication goes through the thin lining of the mouth straight into the blood, so it works fast and avoids being broken down by the liver first. Nitroglycerin for angina is the best-known example. Some opioids, and some medications for nausea, anxiety and opioid use disorder, are given this way too.</p>',
 "Sublingual and buccal medications", '''<p>These routes are not controlled acts. A prescription medication still needs an order, and in a hospital every medication does (CNO, {y:medication}). Some agencies have a directive for nitroglycerin in chest pain. A directive cannot be used for a controlled substance, such as buprenorphine (CNO, {y:medication}). A client may be allowed to keep their own nitroglycerin, if there is an order and the agency allows it.</p>''',
 ["MAR and the medication in its own container", "Gloves", "Water, to wet a dry mouth <strong>before</strong> the dose", "Blood pressure cuff and watch, for nitroglycerin", "Chair or bed, so that the client can sit or lie down"]) + '''
{{fig:sublingual}}
{{fig:nitro_spray}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 12.16 Giving a sublingual or buccal medication (★ critical step)", [
 (True, "If the client has <strong>new chest pain, call for help before you give the dose</strong>. Stay with the client.", "New chest pain may be a heart attack. Help should be on the way while you treat the pain.", "Heart and Stroke Foundation of Canada (n.d.)"),
 (False, "Do the routine in Table 12.6, with three checks and two identifiers.", "The checks are the same for every route.", BC),
 (True, "For nitroglycerin, ask whether the client has used a medication for <strong>erectile dysfunction or pulmonary hypertension</strong>, such as sildenafil, tadalafil, vardenafil or riociguat. If so, ask which one and when, <strong>do not give it</strong>, and call the prescriber.", "Together, they can cause a life-threatening drop in blood pressure.", NTG),
 (True, "For nitroglycerin, ask the client to <strong>sit or lie down</strong>. Check blood pressure, heart rate and pain. If the systolic pressure or heart rate is outside the limits in the order or directive, <strong>do not give it, and get help</strong>.", "It lowers blood pressure quickly, and the client can faint. Ontario paramedics, for example, need a systolic pressure of at least 100 mmHg and a heart rate of 60 to 159.", NTG + "; Ontario Ministry of Health (2025), for the limits; MyHealth.Alberta.ca (2024d)"),
 (False, "Look in the mouth. If it is dry, offer a sip of water before the dose. Choose an area with no sores.", "A tablet needs moisture to dissolve.", SNP),
 (False, "Put on gloves if you will place it yourself. Many clients can do this part.", "Gloves protect you from saliva and from the medication.", TRU),
 (False, "<strong>Sublingual:</strong> ask the client to lift the tongue, and place the tablet under it. <strong>Buccal:</strong> place it between the cheek and the gum (<a href=\"#fig-sublingual\">{{ref:sublingual}}</a>).", "The lining is thin here, with many blood vessels close to the surface.", TRU),
 (False, "If you wore gloves, take them off and clean your hands.", "Used gloves spread germs.", SNP),
 (False, "Ask the client to let it dissolve. <strong>No chewing, no swallowing, and no food or drink</strong> until it is gone.", "If it is swallowed, it may not work.", "MyHealth.Alberta.ca (2024d); " + TRU),
 (False, "For a spray (<a href=\"#fig-nitro_spray\">{{ref:nitro_spray}}</a>): do not shake it, unless the label says to. Spray onto or under the tongue, and close the mouth right away. Tell the client not to breathe it in.", "The maker says not to shake this pump spray. Other sprays may differ.", "Sanofi-aventis Canada (2021)"),
 (True, "Stay with the client. After nitroglycerin, recheck pain and blood pressure within 5 minutes. <strong>If the pain is worse or no better, get urgent help.</strong>", "Chest pain that does not ease may be a heart attack.", NTG + "; MyHealth.Alberta.ca (2024d)"),
 (False, "Document the time of each dose, the pain score and the vital signs. Help the client to stand slowly.", "The times guide the next dose, and dizziness can last.", CNOD)]) + box("safety", "Chest pain and nitroglycerin: when to call", '''<p>Teaching has changed, and sources differ. Alberta's public advice is to call 911 if the pain is worse, or is not getting better, <strong>within 5 minutes of one dose</strong> (MyHealth.Alberta.ca, 2024d). The product monograph for one spray allows 1 or 2 sprays, repeated twice at 5- to 10-minute intervals, and says to get emergency help if the pain goes on (Sanofi-aventis Canada, 2021).</p>
<p>In a hospital, new chest pain is an emergency from the start. Call for help, stay with the client, and follow the order or directive. Outside a hospital, teach the plan that the client's own prescriber gave them. If there is none, teach one dose, 5 minutes, then 911.</p>
<p><strong>Acetylsalicylic acid (ASA):</strong> after calling 911, a person with signs of a heart attack chews and swallows one 325 mg or two 81 mg tablets, unless they are allergic or cannot take it (Heart and Stroke Foundation of Canada, n.d.). In a hospital, follow the order or directive.</p>''') + box("teach", "Storing nitroglycerin", '''<ul>
<li>Keep tablets in their own dark glass container, tightly closed, away from heat and moisture. Do not put them in a pill organizer.</li>
<li>Check the expiry date. Old tablets may not work.</li>
<li>Prime a new spray as the label says, and prime it again if it has not been used for a while.</li>
<li>A headache or a tingling feeling under the tongue is common.</li>
</ul>
<p>(MyHealth.Alberta.ca, 2024d; Sanofi-aventis Canada, 2021)</p>''') + box("teach", "Buprenorphine-naloxone under the tongue", '''<p>This medication treats opioid use disorder. The way it is taken decides whether it works, and it affects the teeth: severe decay and tooth loss have been reported. The Canadian label gives these steps (Pharmascience, 2023):</p>
<ul>
<li>Place the tablet under the tongue. Once it is there, do not move it. Never cut, crush, chew or swallow it.</li>
<li>No food, drink or swallowing until it is gone. Stay with the client until then.</li>
<li>When it has dissolved, take a sip of water, swish it gently around the teeth and gums, and swallow.</li>
<li>Wait at least <strong>one hour</strong> before brushing the teeth. See a dentist regularly.</li>
</ul>''') + box("life", "sublingual and buccal doses", '''<ul>
<li><strong>Children:</strong> a young child may swallow or spit out the dose. Some buccal rescue medications for seizures are made for this reason as a liquid that goes inside the cheek.</li>
<li><strong>Older adults:</strong> a dry mouth slows the medication. Take out dentures that press on a buccal tablet. Falls are more likely after nitroglycerin.</li>
<li><strong>Clients with confusion:</strong> a tablet may be chewed or swallowed. Stay, and ask about another form.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report chest pain right away. Also report a fall in blood pressure, fainting, a severe headache, sores where the tablet sits, or a tablet that was swallowed.</p>
''' + sbar("This is Noor, RPN on 5 East. I need you now for Mr. Petrov in bed 7. He has chest pain that has not settled with nitroglycerin.",
 "He is 71, in with pneumonia, and has a history of angina. He has an order for nitroglycerin 0.4 mg SL PRN.",
 "The pain began at 1410: pressure, 6/10, into the left arm. The charge nurse has been with us since 1411. I gave one dose at 1412. At 1417 the pain is still 6/10. BP 134/80, heart rate 92, SpO₂ 95% on room air. He is pale.",
 "A 12-lead ECG was done at 1416, and we have sent it to you. I have now called the rapid response team. Please come. May I give a second dose now?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-09-13 1410 New chest pressure 6/10 radiating to left arm. Sitting in bed. Charge nurse called to bedside 1411, 12-lead ECG requested. BP 142/84, HR 90. Client has not taken sildenafil or a similar medication. 1412 Nitroglycerin spray 0.4 mg, 1 spray under tongue. 1416 ECG done and sent to Dr. Amani. 1417 Pain 6/10, BP 134/80, HR 92. Rapid response called and Dr. Amani phoned 1417; Dr. Amani at bedside 1420. — N. Barakat, RPN")
