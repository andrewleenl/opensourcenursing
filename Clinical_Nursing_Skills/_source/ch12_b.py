from lib import steps, box, table, doc, sbar, skill_open

CNOM = "College of Nurses of Ontario (CNO, {y:medication})"
CNOD = "CNO ({y:documentation})"
TRU = "Thompson Rivers University (TRU, 2018)"
ORN = "Ernstmeyer &amp; Christman (2023)"
BC = "BC College of Nurses and Midwives (BCCNM, 2026a)"
RPNAS = "Registered Psychiatric Nurses Association of Saskatchewan (RPNAS, 2024)"
PEI = "CRNPEI &amp; CLPNPEI (2020)"
CRTO = "College of Respiratory Therapists of Ontario (CRTO, 2022)"
DIV = "Canadian Society of Hospital Pharmacists Ontario Branch et al. (2022)"
IDC = "Institute for Safe Medication Practices Canada (ISMP Canada, 2005)"
SNP = "Standard nursing practice"
AP = "Agency policy"

RIGHTS = skill_open(
 '<p>Every medication, by every route, goes through the same checks. This section gives you the routine. Sections 12.2 to 12.10, and Chapters 13 and 14, build on it.</p>{{fig:cart}}',
 "Giving a medication", '''<p>RNs and RPNs need an order when the route is a controlled act, when the medication needs a prescription, or when the law for the setting requires an order, as it does in a hospital (CNO, {y:medication}). Give a medication only if you know what it is for, the usual dose, the effects to watch for, and when to hold it. If you do not know, look it up or ask first. Students give medications only under the supervision that their school and agency require.</p>''',
 ["Medication administration record (MAR), or the electronic version (eMAR), and a barcode scanner if used", "A reliable drug reference", "The medication, in its labelled package", "Anything needed for assessment: a blood pressure cuff, glucose meter or recent lab results", "Water, medicine cup and labels", "Medication cart or a secure container (<a href=\"#fig-cart\">{{ref:cart}}</a>)"]) + '''
{{fig:barcode_scan}}
<h2 id="{ID}-rights">The 10 rights</h2>
<p>The rights are a memory aid. They do not replace judgment, and they do not fix a bad system. The number differs between schools, and CNO does not give a list. The first five are about the dose in your hand. The other five are about the client, the record and the result.</p>
''' + table("Table 12.3 The 10 rights, and the question behind each one", ["Right", "Ask yourself", "A common trap"], [
 ["1. Client", "Do two identifiers match the MAR?", "Asking “Are you Mr. Roy?” Many people say yes to any name."],
 ["2. Medication", "Does the name on the label match the MAR, letter by letter? Any allergy?", "Two names that look or sound alike"],
 ["3. Dose", "Does the amount make sense for this person? Is my calculation right?", "A dose that needs many tablets or vials. Stop and recheck."],
 ["4. Route", "Is this form made for this route? Can the client take it this way today?", "An oral liquid in an injection syringe"],
 ["5. Time and frequency", "Is it due now? When was the last dose?", "A PRN dose that repeats a medication the client already takes"],
 ["6. Assessment and reason", "Why does this client need it? Is it safe today, with these vital signs and lab results?", "A blood pressure pill for a client whose pressure is now low"],
 ["7. Education", "Does the client know what it is, what it is for, and what to watch for?", "“Here are your pills,” and nothing more"],
 ["8. Right to refuse", "Does the client agree to take it? If not, do I know why?", "Pressing the client, or hiding the dose in food"],
 ["9. Documentation", "Is the record up to date? Will I sign only after I give it?", "Signing early, “to save time”"],
 ["10. Evaluation", "Did it work? Is there any side effect? When will I go back to check?", "Giving a pain medication and not asking about the pain again"],
], "Sources: nursing regulators in Prince Edward Island list all 10 (College of Registered Nurses of Prince Edward Island [CRNPEI] &amp; College of Licensed Practical Nurses of Prince Edward Island [CLPNPEI], 2020), and so does the regulator for registered psychiatric nurses in Saskatchewan (Registered Psychiatric Nurses Association of Saskatchewan [RPNAS], 2024). The Ontario list for respiratory therapists has nine of them, with the right form in place of education (College of Respiratory Therapists of Ontario [CRTO], 2022). CNO ({y:medication}) asks nurses to teach the client about the medication. The order, questions and traps are this book's.") + '''
<h2 id="{ID}-checks">The three checks</h2>
<p>Compare the label with the MAR three times (<a href="#fig-emar">{{ref:emar}}</a> shows one order on an eMAR): <strong>when you take the medication out</strong>, <strong>before you open or pour it</strong>, and <strong>after you prepare it, before the client takes it</strong> (Table 12.4). They are three separate chances to catch a mistake. The wording differs between schools. CNO does not describe the three checks, but two other regulators do (CRTO, 2022; RPNAS, 2024). Open packages at the bedside when you can, so that the label is there for the third check (Thompson Rivers University [TRU], 2018).</p>
{{tab:threechecks}}
{{tab:label}}
{{fig:emar}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 12.6 Giving a medication: the routine for every route (★ critical step)", [
 (False, "Review the client's record: diagnosis, allergies, recent vital signs and lab results. Look up any medication that you do not know well.", "You cannot judge whether a medication is appropriate without the whole picture.", CNOM + "; BCCNM (2026a)"),
 (True, "Check the MAR against the order, as your agency requires.", "A mistake in either one can show up here.", CNOM),
 (True, "If the order is unclear, incomplete or does not fit the client, <strong>stop. Do not give it.</strong> Contact the prescriber.", "A nurse who gives a wrong order also makes an error.", CNOM),
 (False, "Choose a quiet place and a quiet moment. Clean your hands. Prepare medications for <strong>one client at a time</strong>, and do not talk about other things.", "In a study of 4271 doses, each interruption went with about 13% more clinical errors. One client at a time prevents mix-ups.", "Institute for Safe Medication Practices Canada (ISMP Canada, 2023), for one client at a time; Westbrook et al. (2010), for interruptions; " + TRU),
 (False, "<strong>First check:</strong> take out the medication. Compare the label with the MAR for the client, medication, dose, route and time. Check the expiry date.", "The wrong product can be in the right drawer.", CRTO + "; CNO ({y:medication}), for the expiry date; " + RPNAS),
 (True, "Work out the dose if you need to. Ask whether the answer makes sense. Get an independent double check if your policy asks for one (Section 12.2).", "A sensible range catches a mistake of ten times.", "CRTO (2022); ISMP Canada (2024), for the double check"),
 (False, "<strong>Second check:</strong> compare the label with the MAR again before you open the package or pour the dose.", "You see what you expect to see. A second look is a new chance.", "CRTO (2022); RPNAS (2024)"),
 (False, "Prepare the dose. Leave a unit dose sealed until you are at the bedside.", "Keeps the label for the third check.", TRU),
 (False, "Label anything that you prepare away from the bedside and that is not in its own package.", "An unlabelled syringe or cup could hold anything.", "ISMP Canada (2018); " + TRU),
 (False, "Go to the client. Do the opening routine in Section 1.1.", "Starts the care safely.", "Section 1.1"),
 (True, "<strong>Confirm two identifiers</strong> against the MAR (Section 1.2).", "This step finds the right person. Nothing later will show that the dose went to someone else.", "ISMP Canada (2008); Accreditation Canada (2020)"),
 (True, "Ask about allergies.", "The right drug can still harm a client who is allergic to it.", "CRTO (2022)"),
 (True, "Do the assessment that this medication needs: for example, blood pressure, heart rate, blood glucose, or pain and sedation. Hold the dose and call if the result is outside the limits in the order.", "The client may have changed since the order was written.", CNOM + "; BCCNM (2026a)"),
 (False, "Say what the medication is, what it is for, and what to watch for. Ask whether the client has questions. If they say “That does not look like my pill,” <strong>stop and check</strong>.", "Clients have the right to know. They also catch errors.", "CNO ({y:medication}); ISMP Canada (2010), for questions; BCCNM (2026a)"),
 (True, "<strong>Third check:</strong> compare the label with the MAR once more, and scan the barcodes if your agency uses them (<a href=\"#fig-barcode_scan\">{{ref:barcode_scan}}</a>). Then give the medication, and <strong>stay until it has been taken</strong>.", "This is the last chance to catch a wrong dose. You can sign only for what you saw.", "CRTO (2022); ISMP Canada (2023); RPNAS (2024)"),
 (False, "<strong>Document right away, after you give it, and never before.</strong> Include the time, dose, route and site, and your assessment.", "A dose that is signed but not taken is missed. A dose that is taken but not signed may be given twice.", CNOD + "; BCCNM (2026a)"),
 (False, "Do the closing routine. Go back at the right time to see whether the medication worked, and to look for side effects.", "Giving the dose is the middle of the job, not the end.", "CRTO (2022); CNO ({y:medication}), for side effects")]) + '''
<p class="small">Source note: CNO does not describe the three checks or a way to confirm that a dose was swallowed. For steps 5, 6, 7 and 15, the Ontario source is the guideline for respiratory therapists (CRTO, 2022). No Ontario or Canadian guideline that covers every part of step 9 was found in December 2026. ISMP Canada (2018) covers labelling every syringe and container, and an open textbook from British Columbia covers the rest (TRU, 2018).</p>
<h2 id="{ID}-time">How late is late?</h2>
<p>For years, students were taught that every dose must be given within 30 minutes. That rule can push nurses to rush, or to prepare doses early. Many agencies now use different windows for different medications. Follow your agency's policy. One example is in Table 12.7.</p>
''' + table("Table 12.7 One example of dose windows", ["Type of medication", "Give it within"], [
 ["<strong>Time-critical:</strong> a delay of more than 30 minutes could cause harm or a poor effect", "The exact time if needed, or 30 minutes before or after"],
 ["Scheduled more often than every 4 hours", "30 minutes before or after"],
 ["More often than daily, but not more often than every 4 hours", "1 hour before or after"],
 ["Daily, weekly or monthly", "2 hours before or after"],
], "Source: TRU (2018), adapted there from the Institute for Safe Medication Practices. Your agency decides which medications are time-critical. Insulin that goes with a meal is a common example. First and STAT doses have their own rules.") + box("deeper", "Does barcode scanning make medications safe?", '''<p>It helps. In one large hospital study, errors other than timing errors fell from 11.5% of doses to 6.8% when the hospital used barcodes with an electronic record (Poon et al., 2010). It does not remove all errors, and it works only when it is used as designed.</p>
<p>Nurses find ways around it when the system slows them down. Researchers have described 15 kinds of workaround, such as scanning a spare wristband at the desk, or carrying doses for several clients on one tray (Koppel et al., 2008). In a study of 5793 doses, nurses used at least one workaround in about two-thirds. Errors were much more likely when they did (van der Veen et al., 2018).</p>
<p><strong>Scan the band on the client and the package in your hand, every time.</strong> Read the alert before you override it. If the scanner does not work, or a band will not scan, report it, so that the cause can be fixed. The scanner does not know that the client's blood pressure is low. You do.</p>''') + '''
<h2 id="{ID}-refuse">When a client says no</h2>
<p>A capable client has the right to refuse. Find out why: perhaps the tablet is hard to swallow, or it makes them dizzy. Explain what the medication does and what may happen without it. Do not argue, threaten, or hide it in food. Ask about cost too, because some people go without a medication that they cannot pay for (Section 12.3). Then document the refusal, the reason and what you explained, and tell the prescriber (CRNPEI &amp; CLPNPEI, 2020). Some missed doses are urgent, such as an anticoagulant, insulin or a medication for seizures. For those, call right away. Consent and substitute decision-makers are covered in Section 1.3.</p>
''' + box("safety", "Habits that cause harm", '''<ul>
<li><strong>Leaving medication at the bedside.</strong> You do not know who took it or when. The exceptions are in a written order or policy, such as a rescue inhaler that the client may keep.</li>
<li><strong>Preparing doses early,</strong> or for several clients at once ("pre-pouring"). It has led to harm in Canada. Prepare each dose just before you give it, for one client at a time (ISMP Canada, 2023).</li>
<li><strong>Giving a medication that someone else prepared.</strong> You cannot check what you did not see. A dose that pharmacy prepared is different (BCCNM, 2026a).</li>
<li><strong>Using one client's supply for another.</strong></li>
<li><strong>Documenting before you give.</strong></li>
<li><strong>Leaving the cart or the screen open</strong> when you step away.</li>
</ul>''') + box("life", "medications across the lifespan", '''<ul>
<li><strong>Children:</strong> doses go by weight, in kilograms. The margin for error is small. A parent can help to identify a child, but still check the band. See Section 20.6.</li>
<li><strong>Pregnancy and breastfeeding:</strong> ask. Check every new medication with pharmacy or the prescriber.</li>
<li><strong>Older adults:</strong> kidneys and livers clear drugs more slowly, and many older adults take several medications. Watch for falls, confusion and sleepiness after any change.</li>
<li><strong>Clients who cannot say their name:</strong> use the band and a photo if policy allows. Never use a room number.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report an unclear order, a held or refused dose, a late time-critical dose, an unexpected effect, and any error or near miss.</p>
''' + sbar("This is Dana, the practical nursing student with Mr. Iqbal in bed 12, with my instructor. I am holding his 0900 metoprolol and I need direction.",
 "He takes 50 mg twice a day for high blood pressure. The order says to hold it and call if his heart rate is under 55.",
 "His apical heart rate is 48, counted for one full minute. His blood pressure is 102/58. He feels tired, but he is not dizzy and has no chest pain.",
 "I have not given the dose. Could you assess him, and tell me whether to keep holding it? I will recheck his vital signs in 15 minutes.") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-09-04 0910 Metoprolol 50 mg PO, due 0900, held. Apical heart rate 48, regular, counted for 1 min. BP 102/58. Client reports feeling tired; no dizziness or chest pain. Dr. Amani notified at 0905: hold dose, repeat vital signs at 0925, 12-lead ECG ordered. Client informed and agrees. — D. Ferrante, PN student")

HIGHALERT = skill_open(
 '<p>A <strong>high-alert medication</strong> is one that can cause serious harm if there is a mistake. Mistakes with these medications may not happen more often, but their results are worse. This section covers three safeguards: knowing which medications they are, doing a truly independent double check, and counting controlled substances.</p>',
 "High-alert medications and controlled substances", '''<p>RNs and RPNs may both give high-alert medications if they have the knowledge, skill and judgment, and if the agency allows it. Orders for controlled substances must be client-specific orders, never a directive (CNO, {y:medication}). Hospitals can allow their staff to give and carry controlled substances under the <em>Controlled Substances Regulations</em> (Ontario College of Pharmacists, 2026), so your employer's policy tells you who may do it. Students need direct supervision. They usually cannot be the second checker or the witness.</p>''',
 ["MAR and the original order", "Your agency's high-alert list and double check policy", "A calculator, and paper for a separate calculation", "Controlled substance record: a count sheet, or an automated dispensing cabinet (<a href=\"#fig-adc\">{{ref:adc}}</a>)", "A second qualified person", "An approved container for waste"]) + '''
{{fig:adc}}
<h2 id="{ID}-list">Which medications are high-alert?</h2>
<p>ISMP Canada published a Canadian list in 2024, for all settings. Each organization is asked to adapt it (ISMP Canada, 2024). Learn your own agency's list.</p>
''' + table("Table 12.8 Main groups on the Canadian high-alert list", ["Group", "Why a mistake is serious"], [
 ["Insulins", "Low blood sugar can come on fast. Insulin is ordered in units."],
 ["Opioids", "Sedation and slow breathing. The strengths and names are easy to confuse."],
 ["Antithrombotics and thrombolytics (blood thinners and clot dissolvers)", "Bleeding, or a clot if a dose is missed"],
 ["Electrolyte infusions, such as concentrated potassium", "Can stop the heart"],
 ["Chemotherapy and other cancer medications", "A narrow margin between a treatment dose and a toxic dose"],
 ["Benzodiazepines and anesthetics", "Deep sedation and slow breathing"],
 ["Neuromuscular blockers", "Stop the muscles of breathing"],
 ["Some heart and blood pressure medications", "Sudden, large changes in blood pressure or rhythm"],
 ["Medications into the spine (epidural or intrathecal)", "A wrong drug here can paralyze or kill"],
 ["Certain single medications, such as methotrexate, epinephrine, oxytocin and acetylcysteine", "Unusual dosing, or effects that cannot be reversed"],
], "Groups from the Canadian list (ISMP Canada, 2024), as summarized by the University of Calgary (2024). Reasons are simplified.") + box("safety", "Methotrexate: weekly, not daily", '''<p>For arthritis and psoriasis, low-dose oral methotrexate is taken <strong>once a week</strong>. When it is given every day by mistake, it can destroy the bone marrow and the lining of the mouth and bowel, as in one Canadian teaching case (University of Calgary, 2024). If you see a <strong>daily</strong> order for a client with one of these conditions, stop and call. Tell the client which day of the week is methotrexate day.</p>''') + '''
<h3>Names that look alike</h3>
<p><strong>TALLman lettering</strong> uses capital letters to show the part of a name that is different, such as <strong>HYDROmorphone</strong> and morphine, or <strong>dimenhyDRINATE</strong> and <strong>diphenhydrAMINE</strong> (ISMP Canada, 2015). HYDROmorphone is much stronger than morphine, milligram for milligram, so this mix-up can be fatal. Capital letters help some readers, but the proof is mixed. They do not replace the three checks.</p>
<h2 id="{ID}-idc">The independent double check</h2>
<p>In an <strong>independent double check</strong>, a second person checks the work without being told what to expect (ISMP Canada, 2005). It is not a signature, and it is not a sign that your work is poor.</p>
{{tab:idc}}
''' + steps("Table 12.10 Doing an independent double check (★ critical step)", [
 (False, "Do the routine in Table 12.6 up to the second check.", "Sets up safe care.", "Section 12.1"),
 (False, "Find a second person who is qualified and allowed to check.", "The second person must be able to read the order and do the calculation.", "ISMP Canada (2016b)"),
 (True, "<strong>First person:</strong> work out the dose, then prepare the medication. Do not say your answer, and cover your calculation.", "If the second person hears your answer, they tend to see it.", IDC),
 (False, "Hand over the order, the medication and its container. Say only what you need: “Please do an independent check for this client.”", "Anything more is a hint.", IDC),
 (True, "<strong>Second person:</strong> read the client's name, the second identifier and the order yourself. Work out the dose from the start.", "A new calculation finds mistakes that a glance at the old one will miss.", IDC),
 (False, "<strong>Second person:</strong> read the label, the volume in the syringe, or the numbers on the pump <strong>out loud, before</strong> you look at what the first person wrote.", "Starting from a different place makes an error easier to see.", IDC),
 (True, "Compare the two answers.", "One of you may be wrong, or both.", IDC + "; CNO ({y:medication})"),
 (True, "If they differ, <strong>stop</strong>. Both start again from the order.", "If the dose is still not clear, do not give it. Never agree just to save time: the check works only if both of you are sure.", IDC + "; CNO ({y:medication})"),
 (True, "For an infusion, trace the line from the bag to the client, and check the client's two identifiers together.", "A correct dose can still run into the wrong line or the wrong person.", "ISMP Canada (2008), for two identifiers; " + BC + "; Section 14.4"),
 (False, "Both people sign. Give the medication right away.", "The check belongs to this dose at this moment.", CNOD + "; " + PEI)]) + box("deeper", "How good is the evidence for double checks?", '''<p>In principle, people find about 95% of other people's mistakes. So an error that happens 1 time in 20 would reach the client only 1 time in 400 (ISMP Canada, 2005). Real life is not so neat. A review of 13 studies found only three of good quality. Only one of those showed fewer errors. In one study, nurses did the calculation step independently only 30% of the time (Koyama et al., 2020). ISMP Canada's advice fits with this: <strong>a few well-placed checks</strong> work better than a check on everything.</p>
<p>If you work alone, for example in home care, ISMP Canada (2016b) suggests checking with the client or a family member who is able and trained, moving the dose to a time when two staff overlap, or doing a full self-check. A self-check is weaker, because you already know the answer you expect.</p>''') + '''
<h2 id="{ID}-controlled">Counting, signing and wasting controlled substances</h2>
<p><strong>Controlled substances</strong> include opioids, benzodiazepines and some other medications that can be misused. <strong>Diversion</strong> means that a medication goes somewhere other than to the client. It harms clients, who miss their pain relief, and it harms co-workers. Nurses must take steps to prevent it (CNO, {y:medication}). In long-term care homes, controlled substances stay in a separate double-locked cupboard, or in a separate locked area inside the locked cart. The count sheets are audited every month (O. Reg. 246/22, ss. 138, 139).</p>
<p>In a hospital, federal rules say who may destroy a controlled substance: the person in charge of the hospital, a pharmacist, a pharmacy technician, or a practitioner, such as a physician or nurse practitioner. The witness may be one of these, or any other health professional. There is one exception: a health professional may discard what is left in an <strong>open ampule</strong>, and the law does not ask for a witness (<em>Controlled Substances Regulations</em>, 2025, s. 174). Your agency may still ask for one, and this book teaches you to have one. For part of a tablet, or what is left in a syringe, ask what your pharmacy's policy says before you waste it.</p>
''' + steps("Table 12.11 Handling a controlled substance (★ critical step)", [
 (False, "At shift change, two nurses count each controlled substance together and compare it with the record. One counts, and the other reads the record.", "Each nurse takes over a known amount. A problem is found within one shift.", DIV),
 (True, "If the count is wrong, <strong>report it right away</strong>, as policy says. Do not go home, and do not “fix” the sheet.", "A missing opioid can harm someone today. It is easiest to find when everyone is still there.", DIV),
 (True, "Before you take out a dose, do the first check, and assess pain and sedation. Check when the last dose was given, by every route (Section 7.5).", "A long-acting tablet, a patch and a PRN dose can add up. In one hospital, 94% of clients with serious opioid sedation had a drop in alertness on record first.", "Vila et al. (2005); Teva Canada (2022)"),
 (False, "Count what is there, take out only what you need, and sign at once: client, dose, time, and the number left.", "A dose that is not on the sheet looks like a missing dose, or is given again.", DIV + "; " + CNOD),
 (False, "If you need only part of a tablet, ampule or syringe, the rest is <strong>waste</strong>. Find the witness that your policy asks for <strong>before</strong> you discard it.", "A witness who comes afterward has seen nothing.", DIV + "; " + PEI),
 (True, "The witness sees the medication, sees the amount, and <strong>watches you discard it</strong>. Then you both sign.", "The signature says “I saw it.” Never sign for waste that you did not see.", DIV + "; " + PEI),
 (False, "Discard it where no one can get it back, as policy says. Do not use a regular garbage bag or a sink unless your policy tells you to.", "Waste has been taken from garbage and misused.", "ISMP Canada (2016a); " + DIV),
 (False, "Keep the dose in your hand or in your sight until you give it. Never put it in your pocket for later.", "Pockets lead to mix-ups, lost doses and questions.", PEI + "; CNO ({y:medication})"),
 (False, "Give the medication with the routine in Table 12.6. Reassess pain, sedation and breathing at the right time, and document.", "Relief and sedation both need a second look.", "BCCNM (2026a); Section 7.5")]) + box("rn", "When high-alert medications add up", '''<p>One high-alert order can be safe, and three together may not be. No single line on the MAR shows this. When a client is unstable or takes several of these medications, the RN looks at the <strong>whole list</strong> and leads the plan.</p>
<p><strong>Example.</strong> A woman of 81, two days after a hip repair, has hydromorphone 1 to 2 mg PO every 4 hours PRN. She also takes lorazepam at night from home. Her kidney function has dropped since yesterday. At 2200 her pain is 6/10, she is drowsy but wakes when you speak, and her respirations are 12.</p>
<ul>
<li><strong>See the pattern.</strong> An opioid with a benzodiazepine can cause deep sedation, slow breathing and death, and weak kidneys clear many medications more slowly (Teva Canada, 2022). Each order passes its own check. The combination does not.</li>
<li><strong>Do not let the pain score alone choose the dose.</strong> In one hospital, serious sedation more than doubled after treatment was tied to the score (Vila et al., 2005). Her drowsiness counts for more than the 6/10.</li>
<li><strong>Set the plan before the next dose is due.</strong> Hold the lorazepam and the range order, and call the prescriber and the pharmacist tonight. Ask for other pain relief, a clear dose instead of a range, how often to check sedation and breathing, and when to call.</li>
<li><strong>Look at who is giving the care.</strong> If she may change quickly, decide with the team whether the RN takes over, or works closely with the RPN, and say who does each check.</li>
</ul>''') + box("life", "high-alert medications and age", '''<ul>
<li><strong>Infants and children:</strong> tiny volumes and weight-based doses mean that a misplaced decimal point gives ten times the dose. Many agencies double check every high-alert dose for a child.</li>
<li><strong>Older adults:</strong> start low and watch closely, above all with opioids, insulin and blood thinners.</li>
<li><strong>Clients at home:</strong> teach safe, locked storage. Children, pets and visitors can be poisoned by one opioid dose. Ask about a naloxone kit (Section 19.6).</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report a wrong count, a missing dose or patch, a broken seal, waste without a witness, and any sign that a co-worker may be taking medication. Report it to your manager through the proper channel. You do not need proof, and it is not your job to investigate.</p>
''' + sbar("This is Priyanka, RPN on 3 South. Our hydromorphone count is short by one tablet, and I have not let anyone leave.",
 "It is the 0700 shift count. The sheet says 14 tablets of hydromorphone 2 mg. We counted 13, twice, with two nurses.",
 "The last entry was at 0430 for bed 9. Her MAR shows a dose at 0430 and another at 0615 that is not on the count sheet. It may be a missed signature, but we have not confirmed that.",
 "Could you come now and review the record with us? I will start the incident report. Nobody has changed the sheet.") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-09-07 1005 Hydromorphone 1 mg subcut given, left abdomen, for abdominal incision pain 7/10. Sedation score 1 (awake, alert), respirations 16/min before dose. Ampule 2 mg/mL: 0.5 mL (1 mg) given, 0.5 mL (1 mg) wasted, witnessed by T. Abara, RN. Count 23, correct. 1105 Pain 3/10, sedation score 1, respirations 16/min. Client walking in hall. — P. Nair, RPN")
