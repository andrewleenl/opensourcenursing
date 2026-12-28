// Chapter 8. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = "Ch08_Older_Adults_in_Acute_Care_Lecture_Presentation.pptx";
exports.caps = {};
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "team_bedside", topics: ["Why illness looks different with age", "Medications, frailty and bed rest", "Delirium, falls and hip fracture", "Skin, swallowing, and the client's rights"],
    n: `Welcome to Chapter 8. Picture two people admitted with pneumonia on the same day. One is 46, with a fever of 39.2 °C and a productive cough. The other is 88. He has no fever and no cough. His daughter says he "wasn't himself."

The infection was the same. The reserve was not. You are usually the first to see these changes, and your care decides much of whether a hospital stay restores independence or takes it away.

We follow Peggy Doucette, 86, from her bedroom floor to day 4 after hip surgery. Later we meet Joseph Tremblay, 79, who falls at night.

Timing for two hours: aging, medications and frailty, about 40 minutes; delirium, about 30; falls and hip fracture, about 20; skin, eating, law and wrap-up, about 30.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Explain why **illness looks different** in older adults", "Reduce **medication harm**", "Prevent **delirium, falls, pressure injuries, aspiration** and disability", "Prioritize and **escalate** when a client changes", "**Share care** between RPNs, RNs and care providers", "Apply **consent and restraint** law, and give culturally safe care"], cols: 2 }],
    n: `In full, the chapter asks you to: explain how the loss of physiological reserve (homeostenosis) changes the way acute illness presents, and separate atypical illness, delirium or an adverse drug event from the client's baseline; apply age-related changes in how drugs act, the 2023 AGS Beers Criteria and medication reconciliation; prevent delirium, falls, pressure injuries, aspiration and hospital-associated disability; use SBAR when a client changes; distinguish RPN, RN and unregulated care provider contributions; and apply Ontario consent, capacity and restraint legislation, cultural safety and equity.

Going Deeper boxes are required for RN students and optional for PN students.` });
  S({ dark: true, k: "Mrs. Doucette · Case 1, emergency department, 0815", t: "Found on the bedroom floor at 0730", max: 22, body: [
    { vit: [["Blood pressure", "106/60", "usual 140s/70s"], ["Heart rate", "104", "irregular"], ["Temperature", "35.8 °C"], ["SpO₂, room air", "93%"], ["Creatine kinase", "1,450", "20–160 U/L"]] },
    { p: "Peggy Doucette, 86, fell “in the night” and could not get up. Her right leg is **short and turned out**. She takes **apixaban** and **bisoprolol**." },
    { box: "ask", b: "Which of these numbers would you be tempted to call normal? What would change your mind?" }],
    n: `Mrs. Doucette lives alone in a seniors' apartment building. Her daughter Lisa lives 20 minutes away and holds power of attorney for personal care.

History: heart failure with preserved ejection fraction, permanent atrial fibrillation, hypertension, osteoarthritis, overactive bladder and mild memory problems. She fills her own pill organizer and walks with a rollator. Clinical Frailty Scale 5. Her glasses and right hearing aid were left at home.

Medications: apixaban [direct oral anticoagulant], last dose 2000 yesterday; furosemide [loop diuretic]; bisoprolol [beta-1 selective blocker]; ramipril [ACE inhibitor]; oxybutynin [antimuscarinic]; zopiclone [non-benzodiazepine hypnotic]; pantoprazole; acetaminophen as needed.

Pain 8/10 with any movement. Dry mouth. 4AT 2, Braden 14, 52 kg. Sodium 131 (LOW), urea 11.6 (HIGH), creatinine 128 (HIGH), hemoglobin 112 (LOW). X-ray: displaced right femoral neck fracture.

Answers (chapter questions 1 and 3). Her blood pressure is about 35 to 40 mmHg below her usual systolic. With a fast heart rate and raised urea, it suggests volume depletion from hours on the floor. Bisoprolol may be hiding an even faster heart rate. The creatine kinase comes from muscle breakdown, which can injure the kidneys. Pain and bleeding at the fracture also play a part.` });

  d.part("Illness looks different");
  S({ k: "Introduction", t: "Same pneumonia, different reserve", max: 22, body: [
    { cards: [{ h: "Age 46", c: "accent5", b: ["Fever 39.2 °C, cough, chest pain", "Home on **day 3**"] }, { h: "Age 88", c: "accent2", b: ["No fever, no cough", "**Two falls,** stopped eating, “wasn't himself”", "Leaves for **long-term care**"] }], dot: true },
    { box: "key", b: "**Reserve** is how much harder an organ can work under stress. It narrows with age, and at rest you cannot see it." }],
    n: `The name for this narrowing is homeostenosis. Resting values such as heart rate, sodium or creatinine often stay normal, so the loss is invisible until a stressor pushes the system too far.

In hospital the 88-year-old became delirious, developed a pressure injury on his heel and lost the strength to stand.

"Older adult" usually means 65 and older, but age alone is a poor guide. A fit 85-year-old who walks every day may have more reserve than a 68-year-old with heart failure, kidney disease and diabetes.

Terms to know. Frailty: a state of increased vulnerability, so that a minor stressor causes a large decline. Geriatric syndromes: common conditions with many causes, such as delirium, falls, incontinence, pressure injury, functional decline and unintended weight loss. Atypical presentation: acute illness that shows up as one of these, or as a vague change, instead of the classic signs.` });
  S({ k: "Normal baseline", t: "What aging changes, and what it means in illness", max: 20, big: true, body: [
    { table: [["System", "Normal change", "In acute illness"], ["Heart", "Stiffer; responds less to adrenaline", "Heart rate **rises less**; poor tolerance of too much or too little fluid"], ["Kidneys", "Filter less", "Drugs build up; dehydration comes quickly"], ["Immune system", "Weaker; **lower usual temperature**", "Infection with little or no fever"], ["Brain", "Less reserve; lighter sleep", "Delirium from minor stressors"], ["Muscle and bone", "Both are lost", "Weak after bed rest; falls and fractures"], ["Skin", "Thinner; slower to heal", "Tears and pressure injuries"]], w: [2.4, 4, 5.4], less: 0 }], src: "From Table 8.2 of the chapter.",
    n: `The rest of the table. Baroreflex: blunted, so blood pressure drops on standing, especially with diuretics, vasodilators, sedatives or bed rest. Respiratory: stiffer chest wall and weaker cough, so atelectasis, pneumonia and aspiration. Fluid and thirst: less body water and blunted thirst, so high sodium from water deficit; low sodium with thiazide diuretics, SSRIs or too much hypotonic fluid. Gastrointestinal: slower bowel and swallow, so constipation, aspiration and malnutrition. Genitourinary: smaller bladder, enlarged prostate in men, so night-time urgency, and retention with anticholinergic drugs or opioids. Sensory: a stiffer lens, a smaller pupil, high-frequency hearing loss and less taste and smell, so missed instructions are mistaken for confusion. Cataract and macular degeneration are common diseases, not normal aging.

Most changes are gradual, and other systems make up for them while the person is well.` });
  S({ k: "8.1 The cascade to dependency", t: "How one illness can cost independence", max: 22, body: [
    { steps: ["**Reduced reserve**", "**A stressor:** illness, surgery, a new drug", "**The weakest system fails:** delirium, a fall", "**Hospital hazards:** bed rest, catheters, sedatives", "**More drugs and devices**", "**Decline** and dependence"], cols: 2 },
    { box: "key", h: "Where nursing has the most influence", b: "Spot the early cue (step 3). Prevent the hazards (steps 4 and 5)." }], src: "From section 8.1 of the chapter.",
    n: `Every organ has less reserve, but not equally. In many older adults the weakest link is the brain, so the first sign of a urinary tract infection or pneumonia is delirium. The disease may be in the lungs, but the visible failure is somewhere else.

Hospital hazards also include broken sleep and missing glasses or hearing aids.

Examples of step 5: an antipsychotic for delirium, a catheter for incontinence, restraints for falls risk. Each creates new risks.

Take it seriously when a family member says the client is "not themselves," or a personal support worker says the client "isn't eating like usual." These are often the earliest cues the team will get.` });
  S({ k: "8.1 Atypical presentation", t: "The change is the symptom", max: 20, big: true, body: [
    { table: [["You see", "It may mean", "You do"], ["She “isn't herself”", "Delirium from infection, drugs, low oxygen", "4AT or CAM; vital signs, SpO₂, **glucose**; notify"], ["Found on the floor", "Illness, blood pressure drop, arrhythmia, drug", "**Assess before moving;** look for the cause"], ["Stopped eating", "Infection, constipation, depression, mouth pain", "Mouth, swallowing, bowels, weight, drugs"], ["New incontinence", "Retention, infection, delirium, immobility", "**Bladder scan;** check toilet access"], ["“Won't follow instructions”", "Hearing or vision loss, language, delirium", "Glasses, hearing aids, interpreter; screen"]], w: [3, 4.4, 4.8], less: 0 }], src: "From Table 8.4 of the chapter.",
    n: `Compare each finding with the client's own baseline. Then check vital signs, glucose and medications, and look for the cause.

Other patterns. Acute coronary syndrome may present as breathlessness, fatigue, confusion or a fall instead of chest pain. Low glucose, sodium problems and adverse drug events may show only as a change in behaviour. Depression may show as poor appetite and slowed movement rather than sadness.

New incontinence: send a urinalysis only if there are urinary symptoms or systemic signs.

After a fall, also take lying and standing blood pressure and review the drugs.

The most important single piece of information is the baseline: what the client could do, how they thought and how they moved two weeks before this illness began. Ask the client, the family and any home care workers, and record it where the whole team can see it.

Discuss chapter question 13: an 88-year-old with two falls today, 37.5 °C (usual 36.1 °C), respiratory rate 24, normal white cells. Is infection unlikely? No.` });
  S({ k: "8.1 Near-normal numbers", t: "Compare with this person, not the textbook", max: 22, body: [
    { cards: [{ h: "Heart rate 92", c: "accent2", b: ["At 85, with sepsis or bleeding: may equal **130** in a younger adult"] }, { h: "37.6 °C", c: "accent4", b: ["May be a **real fever** if the usual is 36.2 °C"] }, { h: "Normal creatinine", c: "accent3", b: ["Can hide **poor kidney function** when muscle mass is low"] }, { h: "Normal white cells", c: "accent6", b: ["Do **not** rule out serious infection"] }], cols: 2 },
    { box: "safety", b: "Low blood pressure, cool skin and confusion with a heart rate of 92? **Escalate urgently.**" }], src: "From section 8.1 and Tables 8.3 and 8.4 of the chapter.",
    n: `Many older adults also take beta-blockers, which blunt the heart rate further.

More from Table 8.3, using Canadian SI ranges. Sodium: high and low are both common, and both cause confusion, falls and lethargy. Urea: a rise that is greater than the rise in creatinine suggests dehydration or gastrointestinal bleeding. Hemoglobin: anemia is common, but do not dismiss it as "normal for age." Glucose: hypoglycemia may present as confusion or a fall instead of sweating and tremor. Creatine kinase: raised after a long lie on the floor. Lactate: a raised value suggests poor tissue perfusion even when blood pressure looks acceptable. Albumin: low values signal inflammation and frailty.

The stiff ventricle is sensitive to fluid both ways. Too little drops the blood pressure. Too much IV fluid quickly causes pulmonary edema. Keep accurate intake and output, daily weights and lung assessment.` });
  S({ k: "8.1 Sensory loss", t: "Confused, or unable to see and hear you?", split: .5, max: 20, left: [{ fig: "f1" }, { p: "**Cataract:** everything is hazy. A bed rail or wet floor is **much harder to see**." }], right: [{ fig: "f2" }, { p: "**Macular degeneration:** the centre is gone. Labels and faces disappear." }],
    n: `Before you conclude that a client is cognitively impaired, check that their glasses are on, clean and the right pair, and that their hearing aids are in and working.

Hearing: age-related loss (presbycusis) affects high pitches first, so consonants such as "s," "f" and "th" disappear and speech sounds mumbled. Face the person, lower the pitch of your voice instead of shouting, reduce background noise and confirm understanding with teach-back. A pocket amplifier helps clients without hearing aids.

A person with macular degeneration may walk safely along a hallway because side vision remains, yet be unable to read a medication label or menu.

Mrs. Doucette's glasses and hearing aid are still at home. Who will ask Lisa to bring them?` });
  S({ k: "8.1 Red flags", t: "What you find, and what you do", max: 20, big: true, body: [
    { table: [["You find", "You do"], ["**Sudden** drowsiness, agitation or change in consciousness", "Airway, breathing, SpO₂, **glucose**; notify the MRP immediately"], ["Systolic BP **below 90,** or **40 or more** below usual", "Rapid response or urgent review; hold BP drugs and diuretics pending review"], ["Respiratory rate **25 or more,** or SpO₂ below target", "Sit up; oxygen per order; urgent review or rapid response"], ["New weakness, facial droop or speech change", "**Stroke protocol** immediately; time last known well"], ["Head strike on an **anticoagulant**", "Neurological checks; notify promptly; expect urgent CT"], ["Urine below 0.5 mL/kg/h for **2 h in a row**, or no void for 8 h with a palpable bladder", "Bladder scan; notify the provider"]], w: [5.6, 6.2], less: 0 }], src: "From Table 8.5 of the chapter. MRP: most responsible provider.",
    n: `Because older adults have little reserve, they can move from "a bit off" to critically ill quickly. Combine any early warning score with what you see and what the family tells you.

Call the rapid response team if the client is hard to rouse or vital signs meet criteria. For a suspected stroke, activate the stroke protocol or rapid response.

Possible causes. Change in consciousness: delirium from sepsis, low oxygen, low glucose, stroke, bleeding in the brain or drug toxicity. Low blood pressure: low blood volume, sepsis, bleeding, arrhythmia or medication effect. Fast breathing: pneumonia, aspiration, heart failure, pulmonary embolism. Low urine: acute kidney injury or retention; review kidney-harming and anticholinergic drugs.` });

  d.part("Medications");
  S({ k: "8.2 High-risk medications", t: "Question these before you give them", max: 20, big: true, body: [
    { table: [["Medication", "Why it is risky", "When to hold, or what to do"], ["Zopiclone, lorazepam", "Delirium, falls, hip fracture; slow breathing with opioids", "Drowsy or **newly confused**"], ["Diphenhydramine, oxybutynin", "Confusion, retention, constipation", "Ask the prescriber for an **alternative**; review the reason"], ["Hydromorphone, morphine", "Sedation, slow breathing. **High-alert**", "Hard to rouse, or rate below the agency threshold (often 10)"], ["Furosemide", "Dehydration, night-time falls", "Systolic below 90 or **potassium below 3.5**"], ["Bisoprolol", "**Hides** a fast heart rate", "Heart rate below 50 or systolic below 90"], ["Insulin, gliclazide", "Low glucose looks like confusion. **High-alert**", "Fasting or not eating: hold or adjust per order"]], w: [3.4, 4.2, 4.6], less: 0 }], src: "From Table 8.6 of the chapter. Hold parameters are common examples: follow the order and agency policy.",
    n: `Classes: zopiclone [non-benzodiazepine hypnotic]; lorazepam [benzodiazepine]; diphenhydramine [first-generation antihistamine]; oxybutynin [antimuscarinic]; hydromorphone, morphine [opioid agonists]; furosemide [loop diuretic]; bisoprolol [beta-1 selective blocker]; insulin [antidiabetic hormone]; gliclazide [sulfonylurea].

Zopiclone and lorazepam: taper long-term use, do not stop abruptly. The zopiclone dose for an older adult should not exceed 5 mg. A benzodiazepine is still appropriate for alcohol withdrawal. Hydromorphone and morphine are high-alert: independent double-check per policy. Check the pain score and sedation score before and after each dose, plus respiratory rate and SpO₂. Opioids: start low and go slow, scheduled acetaminophen as the base, bowel regimen from the first dose. Morphine builds up in kidney impairment. Bisoprolol: check the apical heart rate and blood pressure before giving. Do not stop abruptly unless ordered.

Apixaban and warfarin are high-alert too: watch for bleeding, hemoglobin and creatinine, and INR for warfarin. Ibuprofen, naproxen and ketorolac: question the order if the client has kidney impairment or heart failure, or takes an anticoagulant. Falls are not by themselves a reason to stop an anticoagulant. That is a prescriber decision.

Haloperidol and quetiapine [antipsychotics]: sedation, falls, aspiration, QT prolongation, and a higher death rate in people with dementia. Avoid haloperidol in Parkinson disease and Lewy body dementia.

The AGS Beers Criteria list drugs that may be inappropriate (American Geriatrics Society Beers Criteria Update Expert Panel, 2023).

Why levels rise: less body water, less muscle, slower liver, and kidneys that clear less. Gabapentin, enoxaparin, dabigatran, metformin and morphine build up unless the dose is adjusted.

Going Deeper, RN required and PN optional: Cockcroft–Gault. With the same "normal" creatinine of 95 µmol/L, a 50-year-old woman of 70 kg clears about 69 mL/min; a 90-year-old woman of 45 kg clears about 25. Raise a dose that looks wrong with the pharmacist or prescriber.` });
  S({ k: "8.2 Prescribing cascades", t: "Is a drug causing the new symptom?", max: 22, body: [
    { cards: [{ h: "Amlodipine", c: "accent3", b: ["Ankles swell, so **furosemide** is added", "Then urgency, incontinence and **falls**"] }, { h: "Donepezil", c: "accent6", b: ["Incontinence, so **oxybutynin** is added", "Then **worse memory**"] }], dot: true },
    { box: "meds", h: "Ask at every admission", b: "What do you take **without a prescription?** Many sleep aids and cold remedies contain diphenhydramine or acetaminophen." }], src: "From section 8.2 of the chapter.",
    n: `A prescribing cascade happens when the side effect of one drug is mistaken for a new condition and treated with another drug. Amlodipine [dihydropyridine calcium channel blocker]; donepezil [cholinesterase inhibitor], which oxybutynin works against.

One in four Canadian seniors on public drug programs was prescribed 10 or more drug classes in 2021 (Canadian Institute for Health Information, 2022).

Anticholinergic burden: the effects of these drugs add up. Confusion, delirium, constipation, urinary retention, dry mouth, blurred vision, fast heart rate and falls.

Best possible medication history: at least two sources, such as the client and family, the bottles or blister packs, and the pharmacy record. Ask to see the pill organizer. Reconcile at admission, transfer and discharge. Do not restart home drugs on autopilot: metformin when kidney function is falling, antihypertensives when blood pressure is low, long-term sedatives.

Acetaminophen: count the total from all sources. The labelled adult maximum is 4,000 mg in 24 hours, but the safe amount may be lower with liver disease, heavy alcohol use or long-term use (Health Canada, 2026). Prescribers often set a lower limit for frail or underweight older adults (Boudrias-Dalle and Chen, 2023).

Deprescribing is a planned, supervised reduction. Seizures can follow abrupt benzodiazepine withdrawal, so tapers are gradual. Review PRN use every shift.` });

  d.part("Frailty and bed rest");
  S({ k: "8.3 Frailty", t: "Rate the person two weeks ago, not today", max: 20, body: [
    { table: [["Clinical Frailty Scale", "At baseline, the person"], ["1–3", "Is active and independent"], ["4", "Is independent, but slowed or tired"], ["**5**", "Needs help with **shopping, money, heavy housework**"], ["6", "Needs help with **all outside activities**; often bathing"], ["7–8", "Depends on others for all personal care"], ["9", "Is terminally ill"]], w: [3, 8], less: 0 },
    { box: "key", b: "Walked to church last week, bed-bound with pneumonia today? That is **not an 8**." }], src: "From Table 8.7 of the chapter. Scale: Rockwood and Theou (2020).",
    n: `The Clinical Frailty Scale is a Canadian, nine-level summary. Level 8 also means approaching the end of life, and unable to recover even from a minor illness. Level 9 means a life expectancy under six months without otherwise living with severe frailty.

The score helps the team anticipate risk, plan care and guide goals-of-care conversations. It does not decide on its own whether a person should receive a treatment.

Frailty can improve with nutrition, activity and treatment of reversible problems. It worsens quickly with bed rest and acute illness.

Sarcopenia is the age-related loss of muscle mass, strength and function. It slows walking, weakens the grip and raises the risk of falls and fractures.

Mrs. Doucette is a 5: she needs help with shopping and heavy housework.` });
  S({ k: "8.3 Hospital-associated disability", t: "Bed rest is not rest", split: .56, max: 22, left: [
    { stat: "1 in 3", b: "hospitalized patients over 70 **lose the ability** to do a basic daily activity without help, even when the illness is treated" },
    { ul: ["Chair for every meal", "Walk **three times a day**", "Remove lines and tubes you no longer need"] },
    { box: "key", b: "Fear of falls is not, on its own, a reason to stay in bed." }], right: [{ fig: "f4" }], src: "Sources: Covinsky et al. (2011); Liu et al. (2018).",
    n: `The figure is about one-third. If no one records baseline function, no one notices when it is lost.

Bed rest causes rapid muscle loss, dizziness on standing, atelectasis and pneumonia, leg vein clots, pressure injuries, constipation, urinary retention, incontinence, low mood and delirium.

Chair for every meal unless there is a clear reason not to. Walk to the bathroom instead of using a bedpan or commode when it is safe. Set a daily mobility goal, keep the walking aid, glasses and footwear within reach, and record the distance and help needed. Question a "bed rest" order when the reason is unclear. Ontario's MOVE ON program aimed for three times a day; it increased mobilization and shortened stays.

Clots and collapsed alveoli may present quietly: a little calf swelling blamed on "dependent edema," or new breathlessness, fast heart rate, low SpO₂ or delirium. Prevention: early walking, enough fluid, and an anticoagulant such as enoxaparin or heparin when ordered. When a client is bleeding or at high risk of bleeding, intermittent pneumatic compression devices are used until an anticoagulant is safe. Stockings, if ordered, must fit and be removed daily to inspect the skin.

The picture shows an incentive spirometer. Many older adults need repeated coaching; leaving it at the bedside is not enough.` });

  d.part("Delirium");
  S({ k: "8.4 Three kinds of confusion", t: "Delirium, dementia or depression?", max: 20, body: [
    { table: [["", "Delirium", "Dementia", "Depression"], ["Starts over", "**Hours to days**", "Months to years", "Weeks to months"], ["Course", "**Fluctuates;** often worse at night", "Slow; steady day to day", "Often worse in the morning"], ["Attention", "**Impaired**", "Usually intact until late", "Poor concentration"], ["Alertness", "Hyperalert, drowsy or changing", "Normal until late", "Normal"], ["Reversible?", "Often", "No", "Treatable"]], w: [2, 3.6, 3.2, 3.2], less: 0 },
    { box: "safety", b: "Delirium is a **medical emergency**. Ask the family: “Is this how she usually is?”" }], src: "From Table 8.8 of the chapter.",
    n: `Delirium may last weeks and leave lasting decline. Hallucinations, often visual, are common in delirium. In dementia they come later, except in Lewy body dementia.

The three overlap. Dementia is the strongest single risk factor for delirium, so delirium on top of dementia is easy to miss.

Delirium affects as many as half of older adults in hospital (Inouye et al., 2014). It is linked to longer stays, falls, pressure injuries, long-term care, later cognitive decline and death.

Why it happens: a vulnerable brain plus an acute insult. Acetylcholine activity falls and dopamine activity rises. That is why anticholinergic drugs are such strong triggers. Going Deeper, RN required and PN optional: making acetylcholine depends on glucose and oxygen, so low levels of either reduce it.

Depression: ask directly about mood and about thoughts of death or self-harm. Asking does not plant the idea. Report concerns to the provider.` });
  S({ k: "8.4 Screening", t: "The quiet client is the one we miss", max: 22, split: .5, left: [
    { cards: [{ h: "Hyperactive", c: "accent4", b: ["Restless, pulling at lines, calling out"] }, { h: "Hypoactive: more common, worse outlook", c: "accent2", b: ["**Quiet, drowsy, slow, not eating**"] }], cols: 1 }], right: [
    { cards: [{ h: "4AT: under two minutes", c: "accent3", b: ["Alertness", "Orientation", "Months of the year **backward**", "**Acute change** or fluctuation"] }], dot: true },
    { box: "key", b: "**4 or more** suggests possible delirium. Report it." }], src: "From section 8.4 of the chapter. On the 4AT: Tieges et al. (2021).",
    n: `Mixed delirium alternates between the two.

Screen at least once each shift and whenever behaviour changes. A 4AT score of 1 to 3 suggests possible cognitive impairment. It can be scored even when the client is too drowsy to complete testing.

The Confusion Assessment Method (CAM) requires (1) acute onset and fluctuating course and (2) inattention, plus either (3) disorganized thinking or (4) an altered level of consciousness (Inouye et al., 1990).

A positive screen is not a diagnosis, but it is a call to action: look for causes and start the delirium care plan.

Try it: in pairs, say the months of the year backward. Notice how much attention it takes.

Discuss chapter question 19: an RPN's client was doing crosswords yesterday and is drifting off mid-sentence today. What is the right action? Screen with the 4AT and consult the RN.` });
  S({ k: "8.4 Prevention", t: "Ordinary nursing care prevents delirium", max: 22, split: .36, left: [
    { stat: "½", b: "Programs like this cut delirium by **about half**" }, { box: "safety", h: "Not first", b: "Antipsychotics do **not** prevent delirium." }], right: [
    { steps: ["**Orient:** clock, whiteboard, family", "**See and hear:** glasses, hearing aids", "**Move:** three times a day, as able", "**Drink and eat:** upright, dentures in", "**Sleep:** dark, quiet, clustered care", "**Toilet:** regularly; avoid catheters; prevent constipation", "**Drugs:** treat pain; question sedatives"] }], src: "Sources: Hshieh et al. (2015); Ontario Health (2021).",
    n: `This is the Hospital Elder Life Program approach. It also reduced falls.

"No catheter" means avoid catheters, or remove them when there is no longer a reason. For sleep, use a warm drink, back rub or music instead of a sedative. Untreated pain is itself a trigger.

When delirium develops: keep the client safe, find and treat the cause, continue these measures and support the family. Look for infection, low oxygen, dehydration, sodium and glucose problems, pain, urinary retention, constipation, alcohol or sedative withdrawal, and medications.

Antipsychotics are reserved for people in severe distress from delirium or at immediate risk of harming themselves or others, combined with first-line strategies, reviewed daily and stopped as soon as possible (Ontario Health, 2021).

Benzodiazepines can worsen delirium and should not be used for it, except in alcohol or benzodiazepine withdrawal.` });
  S({ dark: true, k: "Mrs. Doucette · Day 1 after surgery, 0200", t: "“Quiet and sleepy” by day, climbing out by night", max: 22, body: [
    { vit: [["4AT", "10", "was 2", "bad"], ["SpO₂, room air", "90%", "was 93%", "bad"], ["Resp. rate", "22"], ["Sodium", "128", "was 131", "bad"], ["Glucose", "6.8", "NORMAL"]] },
    { p: "She is pulling at her IV and calling for her late husband. **Oxybutynin** and **zopiclone** at 2200. Urinary catheter. **No bowel movement for 3 days.** Crackles at the right base." },
    { box: "ask", b: "How many possible triggers can you find? What did the day shift miss?" }],
    n: `She had a right hip hemiarthroplasty under spinal anesthesia 30 hours after she arrived at hospital. The day nurse charted "quiet and sleepy, ate little." She cannot name the months backward past October. Hydromorphone 1 mg orally three times since surgery. Glasses and hearing aid still at home. Catheter draining 20 to 30 mL/h of dark urine. Temperature 37.4 °C, heart rate 96, blood pressure 128/70, hemoglobin 94. A 3 cm area of non-blanchable redness over the sacrum, skin intact.

Answers (chapter questions 5 and 6). The acute change, the fluctuation and the failed attention test point to delirium. Precipitating factors: low sodium, oxybutynin and zopiclone, low oxygen with crackles, constipation and the catheter. Her memory problems came before admission, so they are a predisposing factor. Her glucose is normal.

The day shift missed hypoactive delirium.

The redness is a stage 1 pressure injury (chapter question 4).` });
  d.q("q7", { k: "8.4 Check your understanding", t: "What should the nurse do first?", why: [["C", "Safety and low oxygen come first; then call"], ["Not A", "Sedation could mask a client who is getting worse"], ["Not B", "Restraints increase agitation, injury and delirium"], ["Not D", "Lisa can help once her mother is safe and assessed"]],
    n: "This is Mrs. Doucette at 0200. Give students a minute to choose, then a minute to compare with a neighbour.",
    na: `Low oxygen is a dangerous trigger that the nurse can address at once, by sitting her up and applying oxygen per protocol.

Then the SBAR. A strong recommendation (chapter question 8): "Please assess her now. Could we stop the oxybutynin, review her zopiclone for a lower dose and a taper, get a chest X-ray and electrolytes, and start a bowel regimen?"

What happened: the catheter came out on postoperative day 2. Lisa brought in her glasses and hearing aid. She sat in a chair for meals and walked with the physiotherapist twice a day. On day 4 her 4AT was 1, she named the months backward, and the sacral redness blanched.` });
  S({ k: "8.4 SBAR", t: "Sam, the RN, calls about Mrs. Abebe", max: 20, big: true, body: [
    { table: [["SBAR", "What Sam says"], ["Situation", "“… She has a new positive delirium screen, 4AT 12, and a bladder scan of 720 mL.”"], ["Background", "“… She has mild dementia, but her daughter reports she does crosswords at home. She received diphenhydramine at 2300 …”"], ["Assessment", "“… I think she has delirium, likely triggered by urinary retention and the anticholinergic and opioid drugs. …”"], ["Recommendation", "“I'd like an order for in-and-out catheterization now, to stop the diphenhydramine … Could you assess her this morning?”"]], w: [2.6, 9.2], less: 0 },
    { box: "ask", b: "The night report said, “that's her dementia.” What must be ruled out before anyone accepts that?" }], src: "From the Practice Story in section 8.4 of the chapter.",
    n: `Ruth Abebe, 84, was admitted two days ago with left leg cellulitis, on cefazolin [first-generation cephalosporin]. At 0800 she was curled up, picking at her blanket, and could not say what meal it was.

Also ask what made the RPN stop: her daughter's note on the whiteboard, "Mom does her own crosswords at home!" The RPN did a 4AT, told the RN and scanned her bladder.

The rest of the call. Background: hydromorphone 1 mg twice overnight. Assessment: temperature 37.8 °C, heart rate 98, blood pressure 142/80, respiratory rate 20, SpO₂ 95% on room air, capillary glucose 6.4. "Spreading infection also needs to be ruled out." Recommendation: review her pain plan with scheduled acetaminophen, and a CBC, electrolytes and creatinine.

The hospitalist came within the hour. The pharmacist flagged two other anticholinergic drugs. Two days later her 4AT was 1, and she was back to her crosswords.

Activity: in threes, make the call for Mrs. Doucette.` });
  S({ k: "8.4 Scope in practice", t: "Who cares for the client with delirium?", max: 22, body: [
    { cards: [{ h: "RPN", c: "accent3", b: ["**Stable, predictable** clients", "Screening, prevention, teaching"] }, { h: "RN takes on or joins", c: "accent4", b: ["**Cause unknown,** or unstable", "Antipsychotics or restraint"] }, { h: "Care provider (UCP)", c: "accent5", b: ["Walking, meals, toileting"] }], dot: true },
    { box: "scope", h: "RPNs consult for", b: "a new positive or **rising 4AT**, new drowsiness, a new fall, a PRN sedative, any restraint, or a family who says the client “is not herself.”" }], src: "From the Scope in Practice box in section 8.4 of the chapter. See also College of Nurses of Ontario (2025, 2026b).",
    n: `CNO asks every nurse to consider authority, competence and context before taking on an activity, and to consult or transfer care when needed.

RNs also take on or join care when several problems interact, such as delirium with sepsis and acute kidney injury.

All the RPN consultation triggers: a new positive 4AT or CAM, or a rising 4AT score; a new change in level of consciousness; a new fall; vital signs outside expected parameters; a new need for a PRN antipsychotic or sedative; consideration of any restraint; refusal of food, fluids or essential medications; or a family who reports that the client "is not herself." Notify the provider as appropriate.

Tell the UCP exactly which changes to report and when. Assessment, delirium screening and decisions about PRN medications stay with the nurse (CNO, 2025).

Discuss chapter question 11: which task for Mrs. Doucette goes to the UCP? Helping her sit in a chair for meals, and reporting at once if she seems drowsier or more agitated.` });
  S({ k: "8.4 Responsive behaviours", t: "Behaviour is communication", max: 22, body: [
    { cards: [{ h: "Look for the need", c: "accent3", b: ["Pain, hunger, a **full bladder**", "Fear, noise, being rushed"] }, { h: "Calm it", c: "accent5", b: ["Approach **from the front**, slowly", "One instruction at a time"] }, { h: "Unsafe? Leave", c: "accent2", b: ["Keep a clear way out", "**Call for help,** such as a Code White"] }], dot: true },
    { box: "canada", h: "Restraint is a last resort", b: "Only to prevent **serious bodily harm**. Four raised bed rails count as a restraint." }], src: "Sources: Alzheimer Society of Canada (n.d.); University Health Network (2026); Patient Restraints Minimization Act, 2001.",
    n: `Responsive behaviours include agitation, resistance to care, calling out, wandering and aggression. Other causes: thirst, constipation, not understanding.

Warning signs of aggression: pacing, a louder or changed voice, swearing, glaring, clenched jaws or fists (Canadian Centre for Occupational Health and Safety, 2023). Alert other staff. Speak slowly in a calm, gentle voice, do not argue and give the person space. Past trauma can contribute, and being held or restrained may recall it. Afterward, debrief and complete an incident report.

Restraints may be physical, chemical (drugs given to control behaviour) or environmental (locked doors). They do not reliably prevent falls or injuries. They increase agitation, delirium, pressure injuries and serious injury, including strangulation.

Alternatives: treat the cause, family or a trained sitter, a low bed with floor mats, regular toileting, hiding IV lines, removing unneeded devices. If a restraint is used, it is the least restrictive option for the shortest possible time. Monitor and reassess often, and document. Fasten ties with a quick-release knot to a part of the bed frame that moves with the client, never to a bed rail. Check circulation, skin and breathing, and release at regular intervals. Health Care Consent Act rules apply when restraint is part of a plan of treatment.

Choosing Wisely Canada (2017) recommends against antipsychotics as the first choice for behavioural symptoms of dementia.` });

  d.part("Falls and hip fracture");
  S({ k: "8.5 Falls", t: "A fall is also a symptom", max: 22, split: .5, left: [
    { cards: [{ h: "Measure the drop", c: "accent3", b: ["Lying **5 minutes**", "Standing **1** and **3 minutes**"] }], dot: true },
    { box: "key", h: "Orthostatic hypotension", b: "A sustained drop of **20 or more** systolic, or **10 or more** diastolic" }], right: [
    { steps: ["Treat **new confusion or dizziness**", "Review sedatives and blood pressure drugs", "Toilet **before sleep, on waking, after diuretics**", "Bed low, brakes on, bell and glasses in reach", "Keep them **walking**"] }], src: "From section 8.5 of the chapter.",
    n: `Falls are the leading cause of injury-related hospital stays and injury deaths among Canadians aged 65 and older (Public Health Agency of Canada, 2022).

Most falls have several causes. In the person: weakness, gait and balance problems, previous falls, poor vision, delirium, orthostatic hypotension, arrhythmias, urgency, foot problems, pain, acute illness. Around the person: medications, poor lighting, wet or cluttered floors, beds at the wrong height, tubing, poor footwear, missing walking aids. In hospital, many falls happen at night on the way to or from the bathroom.

Watch for dizziness while you measure. The drop is within three minutes of standing. Dehydration, bed rest, diuretics, vasodilators, alpha-blockers such as tamsulosin, antipsychotics and Parkinson disease make it worse.

Assess risk on admission, after any fall and when the condition changes. Teach the client to sit on the edge of the bed before standing. Non-slip footwear.

Alarms may alert staff but do not prevent falls on their own. Four raised rails turn a fall from bed into a fall from greater height.

Try chapter question 21: 134/78 lying, 118/70 at 1 minute, 108/66 at 3 minutes. Is that orthostatic hypotension? Yes.` });
  S({ k: "8.5 After a fall", t: "Assess before you move", max: 22, body: [
    { steps: ["**Stay.** Call for help", "Consciousness, **airway, breathing, circulation**", "Pain, head injury, bleeding, deformity", "**Hip or spine injury?** Short, turned-out leg", "Move with a **lift or enough staff**", "Vital signs, **glucose**; find the cause"], cols: 2 },
    { box: "safety", h: "Start neurological observations if", b: "they hit their head, **no one saw the fall**, or they take an anticoagulant. Head strike on an anticoagulant: **notify the provider promptly**." }], src: "From section 8.5 of the chapter.",
    n: `Signs of hip fracture also include inability to bear weight.

Take lying and standing blood pressure when it is safe.

Then notify the provider and the substitute decision-maker or family, complete an incident report, and hold a post-fall review to find the cause. A fall often signals a new acute illness.

Simulation idea: one student lies on the floor beside a bed. The others say each step aloud, in order, before anyone moves them.` });
  S({ dark: true, k: "Mr. Tremblay · Case 2, day 3", t: "“The room spun” when he stood up", max: 20, body: [
    { p: "Joseph Tremblay, 79, was found on the floor at 0440 with a cut above his right eyebrow. His last **apixaban** was at 2000." },
    { table: [["Time", "GCS", "Pupils", "Headache", "Also"], ["0440", "15", "3 mm, equal, brisk", "2/10", "Alert, oriented"], ["0540", "15", "3 mm, equal, brisk", "3/10", "Alert, oriented"], ["0640", "14", "3 mm, equal, brisk", "5/10", "Confused about place; vomited once"], ["0745", "13", "**Right 5 mm, sluggish;** left 3 mm", "7/10", "Drowsy, opens eyes to voice"]], w: [1.4, 1.2, 3.8, 1.7, 4], less: 0 },
    { box: "ask", b: "At what time would you have called? What do you say now?" }],
    n: `Mr. Tremblay lives with his wife on a farm in rural Hastings County. He had an ischemic stroke two years ago, with mild left-sided weakness and dysphagia. He was admitted with aspiration pneumonia. He takes apixaban 5 mg twice daily for atrial fibrillation, and tamsulosin at bedtime. GCS: Glasgow Coma Scale.

He was reported promptly at 0440, because he struck his head while taking an anticoagulant, and a CT of the head at 0530 showed no bleeding. The change at 0640 was reported at once, and a repeat CT was ordered. A first scan with no bleeding does not rule out a bleed that develops later.

Answers (chapter question 27): an expanding intracranial hemorrhage. Call the rapid response team or the provider immediately. Have the time of his last apixaban dose ready, and prepare him for the urgent repeat CT of the head. Monitor pupils and level of consciousness.

Do not give hydromorphone for the headache: it would sedate him and hide a further fall in consciousness.` });
  S({ k: "8.5 Head injury", t: "Fine at first, worse hours or days later", split: .6, max: 22, left: [
    { ul: ["The brain shrinks with age and **stretches the veins**", "A minor fall can tear them", "Blood collects **slowly**"] },
    { box: "safety", h: "Escalate immediately", b: "Falling Glasgow Coma Scale, worse headache, vomiting, new confusion or drowsiness, **unequal pupils**, one-sided weakness, seizure" }], right: [{ fig: "f6" }], src: "From section 8.5 of the chapter.",
    n: `The picture shows a subdural hemorrhage with the brain pushed toward the other side.

Anticoagulants and antiplatelet drugs raise both the risk and the size of the bleed. Older adults on anticoagulants who strike their head need prompt provider assessment and often urgent CT, even when they look well.

New or worse headache, and unequal or sluggish pupils, both count. Escalation is often through the rapid response team.

The Canadian CT Head Rule, which helps decide who needs a scan, was not designed for people taking anticoagulants (Stiell et al., 2001).` });
  S({ k: "8.5 Hip fracture", t: "Surgery within 48 hours", split: .56, max: 22, left: [
    { cards: [{ h: "Before", c: "accent3", b: ["**Time of last anticoagulant** dose", "Pain control, often a nerve block", "Delirium screen; float the heels"] }, { h: "After", c: "accent5", b: ["Usually up **the day after surgery**", "**Treat the bones** too"] }], cols: 1, dot: true }], right: [{ fig: "f8" }], src: "Sources: Canadian Institute for Health Information (2024); Ontario Health (2024).",
    n: `The benchmark is repair within 48 hours. In Ontario the clock starts at the client's first arrival at any hospital, so time in the emergency department and time before a transfer both count. Delays prolong bed rest and pain and raise the risk of delirium, pressure injury, pneumonia, venous thromboembolism and death.

Classic signs: hip or groin pain, inability to bear weight, and a shortened, externally rotated leg. An impacted fracture may allow some walking and can be missed.

Fractures inside the capsule can cut off the blood supply to the femoral head, so displaced ones are usually treated by replacing the head. Fractures outside the capsule usually heal well once fixed with a screw or nail.

Before surgery: scheduled acetaminophen, cautious opioid doses, fluid and electrolyte balance. Delirium screening within 8 hours of arrival is an Ontario quality measure. A long lie causes dehydration, hypothermia, pressure damage and muscle breakdown that can injure the kidneys.

After surgery: weight bearing as tolerated unless the surgeon orders otherwise. Prevent delirium, clots, pneumonia, pressure injury, constipation and retention. Dislocation precautions depend on the surgical approach and orders. Sudden severe hip pain, a shortened and rotated leg and inability to move it suggest dislocation: keep the client in bed and notify the surgeon.

A person with a hip or spine fragility fracture is at high risk, and treatment is recommended: alendronate or zoledronic acid [bisphosphonates] (Morin et al., 2023).` });
  S({ k: "8.5 Client teaching", t: "Going home after a hip fracture", max: 22, split: .5, left: [
    { cards: [{ h: "Every day", c: "accent5", b: ["Alendronate **on waking**, full glass of plain water, **30 minutes** before food or pills; stay upright", "Walker or cane **every time** you walk", "Sit a minute before standing", "Night lights on, rugs gone"] }], dot: true }], right: [
    { box: "safety", h: "Call 911", b: "You fall and **hit your head** while on a blood thinner" },
    { box: "teach", h: "Call your provider", b: "The leg is more swollen, red or painful; the wound leaks or opens; you have a fever" }], src: "From the Patient Education box in section 8.5 of the chapter.",
    n: `At least 30 minutes before food or other medicines, and stay upright for at least 30 minutes afterward.

Call 911 for a head strike on a blood thinner especially if there is then a headache, vomiting, drowsiness, confusion or weakness.

Also: eat calcium-rich foods every day and take a vitamin D supplement. Ask the pharmacist to review all medicines, including sleep aids bought without a prescription. Balance, functional and resistance training at least twice a week (Morin et al., 2023).

Before any discharge: start planning on admission. Reconcile medications and explain every change, ideally with an updated written list. Communicate any delirium that occurred, even if it has resolved. Confirm equipment, home care and follow-up. Teach red flags with teach-back. Recognize the caregiver's needs: caregiver strain is a common reason a discharge home does not succeed.

Role play: Lisa asks about "the bone pills." Teach her in one minute, then ask her to tell you back.` });

  d.part("Skin, eating and toileting");
  S({ k: "8.6 Pressure injuries", t: "Name the stage by what you can see", split: .6, max: 20, left: [
    { table: [["Stage", "What you see"], ["1", "Intact skin; redness that **does not blanch**"], ["2", "Partial thickness: pink, moist, or a **blister**"], ["3", "Full thickness: **fat** visible"], ["4", "**Muscle, tendon or bone** exposed"], ["Unstageable", "Base hidden by **slough or eschar**"], ["Deep tissue", "Deep red, **maroon or purple**; does not blanch"]], w: [2.2, 5], less: 0 },
    { box: "key", b: "Darker skin: also **feel** for warmth, coolness, firmness or bogginess, and ask about pain." }], right: [{ fig: "f11" }], src: "From Table 8.10 of the chapter. Staging: Edsberg et al. (2016).",
    n: `Stage 2: the blister may be intact or ruptured and is filled with serum. Fat is not visible. Stage 4 can also expose fascia, ligament or cartilage, or these can be felt directly. A deep tissue injury can be intact or non-intact skin, or a blood-filled blister. Unstageable and deep tissue injuries are not in the picture.

Stage 1 may look different in darkly pigmented skin. Changes in sensation, temperature or firmness may come first.

Moisture-associated skin damage is not staged as a pressure injury. A healing stage 3 is documented as a healing stage 3, not as stage 2.

Pressure squeezes tissue between bone and mattress. Deep tissue may die before the surface shows damage, which is why some injuries open over several days.

Back to Mrs. Doucette: 3 cm of non-blanchable redness, skin intact. What stage? Stage 1.` });
  S({ k: "8.6 Prevention", t: "Relieve the pressure, protect the skin", split: .56, max: 22, left: [
    { ul: ["Turn on a schedule that fits **their** risk; tilt **30 degrees**", "**Float the heels**", "Lift, never drag", "Keep skin clean and dry; check **under devices**", "Low Braden subscale? **Treat that one**"] },
    { box: "safety", h: "Skin tear", b: "Ease a viable flap back. Non-adherent dressing with an **arrow**. **No adhesive strips.**" }], right: [{ fig: "f10" }], src: "Sources: Bergstrom et al. (1987); LeBlanc et al. (2018).",
    n: `The sacrum, coccyx and heels are the most common sites in hospitalized older adults. Red marks show lying on the back; blue marks show side-lying.

Keep the head of the bed at or below 30 degrees when it is safe. Use high-specification foam for at-risk clients, or a powered surface for higher risk. The surface adds to repositioning; it does not replace it. Avoid layers of pads. Do not massage or rub reddened skin over a bony prominence, because this damages fragile tissue. Involve the dietitian. Check under tubing, masks, catheters, splints and stockings at least each shift.

The Braden Scale runs from 6 to 23, and lower scores mean higher risk. A low moisture score calls for a continence and skin-care plan; a low nutrition score calls for a dietitian. Reassess when the condition changes.

Skin tears: control bleeding, gently clean the wound, ease the flap back, cover with a non-adherent, moisture-balancing dressing. The arrow shows the direction of removal. Prevent them with moisturizer, sleeves, padded equipment and safe handling. Flat purple patches (actinic purpura, formerly called senile purpura) warn that the skin will also tear easily.` });
  S({ k: "8.7 Swallowing", t: "Aspiration is often silent", max: 22, split: .5, left: [
    { cards: [{ h: "Look for", c: "accent2", b: ["**New confusion,** fast breathing", "Falling SpO₂, low-grade fever", "**Wet, gurgly voice** or cough at meals"] }], dot: true },
    { box: "safety", b: "Any sign during a meal? **Stop and report.**" }], right: [
    { steps: ["**At risk,** such as after a stroke? Screen before food, drink or pills", "Fails? **Nil by mouth;** refer to speech-language pathology", "Close to **90 degrees;** stay up 30 to 60 minutes", "Small bites and sips", "Oral care **twice a day** or more"] }], src: "From section 8.7 of the chapter. On how it develops: Mandell and Niederman (2019).",
    n: `Screen clients at risk, such as those after stroke. Causes of dysphagia include stroke, dementia, Parkinson disease, sedation, delirium and weakness after illness.

Follow the food texture and fluid thickness ordered, usually described with IDDSI levels. Also watch for throat clearing, food pocketing and long chewing. Oral care, including dentures, reduces the bacteria in anything that is aspirated.

Check with the pharmacist before crushing tablets. Extended-release and enteric-coated tablets must not be crushed.

Mr. Tremblay's wife said he "coughs a lot at meals lately." He came in with right lower lobe pneumonia.

Discuss chapter question 33: at lunch a client coughs after each sip, his voice sounds wet, and his SpO₂ falls from 95% to 91%. What do you do? Stop oral intake, sit him up and report to the provider and speech-language pathology.` });
  S({ k: "8.7 Food and fluid", t: "Two questions find the client at risk", max: 22, body: [
    { cards: [{ h: "Ask", c: "accent3", b: ["Lost weight in **6 months** without trying?", "Eating less than usual for **more than a week?**", "Two yeses: **dietitian**"] }, { h: "Dry?", c: "accent4", b: ["Less urine, dark urine", "Dizzy on standing, new confusion", "Skin turgor and dry mouth are **unreliable**"] }], dot: true },
    { box: "safety", h: "Sodium, high or low", b: "Both cause confusion. Long-standing changes are corrected **slowly, as ordered**, to protect the brain." }], src: "Sources: Allard et al. (2016); Eckert and Cahill (2018).",
    n: `Nearly half of patients admitted to Canadian medical and surgical units are malnourished on admission (Allard et al., 2016). Prevent more of it: avoid unnecessary fasting, open containers, put dentures in, help with eating and record intake.

Also signs of dehydration: rising urea, creatinine and sodium, and weight loss.

High sodium (above 145 mmol/L) usually reflects a water deficit. Correcting a chronic high sodium too quickly can cause brain swelling. Low sodium (below 135) is linked with thiazide diuretics, SSRIs, surgery, pneumonia, pain, heart failure and too much hypotonic IV fluid. Rapid correction can cause osmotic demyelination. A severe or rapidly falling sodium can cause seizures and coma.

Offer fluids regularly, unless fluid is restricted for heart failure or hyponatremia.

Clinical safety: older adults with heart failure or chronic kidney disease can have too much fluid in their tissues and lungs while too little blood reaches their organs (a low effective circulating volume). IV fluid can quickly cause pulmonary edema. Report trends together: weight, intake and output, lung sounds, edema, orthostatic vital signs, sodium, urea and creatinine. Ask for the fluid plan to be reviewed at least daily.` });
  S({ k: "8.7 Catheters and bowels", t: "Ask every day: does it still need to be in?", split: .56, max: 22, left: [
    { ul: ["Incontinence alone is **not a reason**", "Catheters bring infection, delirium and bed rest", "Out? **Watch voiding;** scan for what is left"] },
    { box: "safety", h: "Bacteria in the urine", b: "Without urinary or systemic signs, keep looking for the cause of confusion." },
    { box: "meds", h: "Bowels", b: "A regimen with **every opioid**. Report **3 days** without a movement." }], right: [{ fig: "f12" }], src: "Source: Choosing Wisely Canada (2017, 2024a).",
    n: `Good reasons for a catheter: acute retention or obstruction, accurate output measurement in critically ill clients, selected surgeries, comfort at the end of life, and healing of open sacral or perineal wounds in an incontinent client.

New incontinence in hospital is a symptom, not a normal part of aging. Assess the pattern, do a bladder scan, look for constipation, review medications and make toileting easy.

Bacteria in the urine are common in older adults and usually do not need treatment. Choosing Wisely Canada advises against antimicrobials for bacteriuria unless specific urinary symptoms are present.

Constipation causes discomfort, poor appetite, nausea, urinary retention, overflow diarrhea and delirium. Keep a daily bowel record. Give the ordered regimen, such as polyethylene glycol 3350 [osmotic laxative] or sennosides [stimulant laxative].

Discuss chapter question 34: which catheter comes out today? The one put in "to keep her dry."` });

  d.part("Rights and safety");
  S({ k: "8.8 Consent and capacity", t: "An older adult is presumed capable", max: 22, split: .5, left: [
    { ul: ["Age, dementia or a choice you disagree with is **not proof** of incapacity", "Capacity is about **this decision, at this time**", "They can **understand** the information and **appreciate** what may happen"] },
    { box: "judgment", h: "Your role", b: "Report changes in understanding. Find the decision-maker early." }], right: [
    { cards: [{ h: "If incapable, who decides?", c: "accent3", b: ["1. Court-appointed guardian", "2. Attorney for personal care", "3. Board-appointed representative", "4. Spouse or partner", "5. Child or parent", "6. Then other relatives"] }] }], src: "Source: Health Care Consent Act, 1996.",
    n: `A person may be capable in the morning and not at night during delirium. Presume capacity unless there are reasonable grounds to believe otherwise. The practitioner proposing the treatment determines capacity for that treatment and obtains consent.

The full order: guardian of the person; attorney for personal care; representative appointed by the Consent and Capacity Board; spouse or partner; child or parent; parent with right of access only; brother or sister; any other relative; and, as a last resort, the Public Guardian and Trustee. The highest-ranking person who is available, capable and willing acts. If two people of the same highest rank cannot agree, the Public Guardian and Trustee decides.

Give information in a way the client can understand: glasses, hearing aids, interpreters, plain language.

Substitute decision-makers follow wishes the person expressed while capable. If none are known, they decide in the person's best interests.

Discuss chapter question 35: a client is incapable, with no guardian or attorney for personal care. Her husband and adult son disagree about a feeding tube. Who decides? Her husband: a spouse ranks above a child.

Lisa holds power of attorney for personal care for Mrs. Doucette. Does she decide everything? No: only personal care decisions, including treatment, that her mother is not capable of making.` });
  S({ k: "8.8 Elder abuse", t: "You may be the only one they see alone", max: 22, body: [
    { cards: [{ h: "Notice", c: "accent2", b: ["Bruises on **inner arms, torso, ears**", "Untreated pressure injury, missing glasses", "A caregiver who **answers for them**", "**Sudden changes in money** or legal papers"] }, { h: "Act", c: "accent3", b: ["Speak with the client **privately**", "Chart what you see and **their own words**", "Make sure they are **safe now**", "Follow policy; involve social work"] }], dot: true }], src: "From section 8.8 of the chapter. See also National Initiative for the Care of the Elderly (2016); Personal Health Information Protection Act (2004).",
    n: `Abuse can be physical, sexual, psychological or financial, or neglect. In a national survey, psychological and financial abuse were reported most often. It is often hidden by fear, dependence, shame or cognitive impairment.

More warning signs: injuries at different stages of healing, delays in seeking care, explanations that do not match the injury, poor hygiene, dehydration or malnutrition without a medical cause, missing hearing aids or dentures, fear or withdrawal around a caregiver, and a caregiver who will not leave the client alone.

Share what you find only with the people who need it to keep the client safe. Ontario law allows a hospital to disclose health information without consent when it believes on reasonable grounds that this is necessary to eliminate or reduce a significant risk of serious bodily harm (section 40(1)).

In Ontario, suspected abuse of a long-term care resident by anyone, or neglect by the home or its staff, with harm or a risk of harm, must be reported immediately to the Director at the Ministry of Long-Term Care. For a retirement home resident, the report goes to the Registrar of the Retirement Homes Regulatory Authority. Other provinces have different rules.

Flat purple patches on the forearms after minor bumps are more likely actinic purpura (once called senile purpura).` });
  S({ k: "8.8 Canadian context", t: "History shapes the encounter", max: 22, body: [
    { cards: [{ h: "It may recall past harm", c: "accent4", b: ["**Residential schools,** Indian hospitals, the Sixties Scoop", "Restraint, separation, others deciding"] }, { h: "Culturally safe care", c: "accent5", b: ["Ask **what matters**, and how to address them", "Welcome family and community", "Offer navigators, **traditional medicines** and ceremony, as they wish"] }], dot: true },
    { box: "canada", h: "For every client", b: "Use **professional interpreters**, not family, for clinical conversations. Check your own assumptions about age." }], src: "From the Canadian Context box in section 8.8 of the chapter.",
    n: `Many First Nations, Métis and Inuit older adults lived through these, or are children of survivors. For some, institutions, restraints, separation from family or having decisions made for them can recall past trauma. So delirium care, restraint decisions and discharge to long-term care far from home carry particular weight.

Indigenous communities often use "Elder" for a respected knowledge keeper, a role not defined by age. Ask people how they would like to be addressed. Offer traditional medicines and ceremonies according to the person's wishes and agency policy. The client is the expert on their own culture.

Income matters too. Seniors with the lowest incomes were more likely to be prescribed 10 or more drug classes than those with the highest: 25.5% compared with 16.5% (Canadian Institute for Health Information, 2022).

Rural older adults may travel long distances for specialist care. Language barriers, racism, ageism and discrimination against 2SLGBTQI+ older adults can all reduce the quality of care.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: each student names one thing they will check on their next older client before calling them "confused."

For next time: Case 1 and Case 2 online, and the practice questions for sections 8.1 to 8.8.`);
  d.closing(["Allard", "Alzheimer Society", "American Geriatrics", "Bergstrom", "Boudrias", "Canadian Centre", "Canadian Institute for Health Information. (2022", "Canadian Institute for Health Information. (2024", "Choosing Wisely Canada. (2017)", "Choosing Wisely Canada. (2024a)", "College of Nurses of Ontario. (2026b)", "College of Nurses of Ontario. (2025)", "Covinsky", "Eckert", "Edsberg", "Health Canada. (2026", "Health Care Consent", "Hshieh", "Inouye, S. K., van", "Inouye, S. K., West", "LeBlanc", "Liu", "Mandell", "Morin", "National Initiative", "Ontario Health. (2021)", "Ontario Health. (2024)", "Patient Restraints", "Personal Health", "Public Health Agency of Canada. (2022)", "Rockwood", "Stiell", "Tieges", "University Health"]);
};
