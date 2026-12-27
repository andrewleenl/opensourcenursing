// Chapter 19. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch19_.*\.pptx$/.test(f));
exports.caps = {
  f1: "The renin–angiotensin–aldosterone system.",
  f2: "An aneroid sphygmomanometer for manual (auscultatory) measurement.",
  f3: "Main target organs of persistent high blood pressure.",
  f5: "Ischemic stroke (1a, 2a): a clot blocks an artery. Hemorrhagic stroke (1b, 2b): an artery ruptures and bleeds." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f2", topics: ["Measuring blood pressure properly", "Why pressure rises, and what it damages", "Medicines: check, give, hold, report", "When high pressure is an emergency"],
    n: `Welcome to Chapter 19. Hypertension affects about one in four Canadian adults, and Hypertension Canada calls it the most common modifiable risk factor for cardiovascular disease and death (Goupil et al., 2025). It rarely causes symptoms, so nurses often find it: in a clinic, at admission, or when a routine vital sign comes back high.

We follow Daniel Fortier, 61, a truck driver whose monitor reads 192/112, and Abena Mensah, 44, who feels well.

Timing for two hours: measurement and causes, about 45 minutes; organ damage and assessment, about 20; treatment, about 30; emergencies and special populations, about 25.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["**Measure** blood pressure with the standardized technique", "Relate **organ damage** to its causes", "Give antihypertensives **safely:** check, hold, report", "Recognize an **emergency;** report with SBAR", "Decide when an **RPN consults**", "Apply **equity and cultural safety**"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things. You will also explain how the body controls blood pressure, apply current Hypertension Canada thresholds, calculate doses, report near misses and support adherence without judgment.

Going Deeper boxes are required for RN students and optional for PN students. Advanced boxes are optional for PN students.` });
  S({ dark: true, k: "Mr. Fortier · Case 1, medical unit, day 2, 0800", t: "The monitor reads 192/112", max: 22, body: [
    { vit: [["Blood pressure", "192/112", "", "bad"], ["Heart rate", "96"], ["Resp. rate", "20"], ["SpO₂", "94%", "room air"], ["Temperature", "37.8 °C"]] },
    { p: "Daniel Fortier, 61, has influenza and a COPD exacerbation, with hypertension and type 2 diabetes. The cuff went on as he **climbed back into bed** after walking to the bathroom. “I've got a **bit of a headache**, but I've had worse.”" },
    { box: "ask", b: "You are the RPN. What do you do first? What could be raising this number?" }],
    n: `Long-haul truck driver. Smokes about 15 cigarettes a day; his partner says he snores like a freight train. Home medications: irbesartan/hydrochlorothiazide [ARB/thiazide diuretic single-pill combination] 300/25 mg daily and metformin [biguanide]. Prednisone [corticosteroid] 40 mg daily was started on admission, and his home medications were ordered to continue. He arrived after the morning medication round, so no dose of irbesartan/hydrochlorothiazide was given yesterday.

Answers (chapter questions 1 and 2). First: quickly screen him for signs of organ damage and repeat the reading with the standardized technique; do not treat a number taken just after activity. Contributors: prednisone, walking just before the reading, and possible sleep apnea.` });

  d.part("What sets blood pressure");
  S({ k: "Introduction", t: "Pressure is flow multiplied by resistance", max: 22, body: [
    { cards: [{ h: "Cardiac output", c: "accent3", b: ["Heart rate × stroke volume", "Up with **more fluid** or a **faster heart**"] }, { h: "Vascular resistance", c: "accent4", b: ["Set by the **small arteries and arterioles**", "Up with **narrow** or **stiff, thick** vessels"] }], dot: true },
    { cards: [{ h: "Seconds: the baroreflex", c: "accent5", b: ["Corrects changes when you **stand up**", "**Resets** to a lasting high pressure"] }, { h: "Long term: the kidney", c: "accent1", b: ["Excretes **sodium and water**", "Hypertension lasts only if the kidney **needs a higher pressure** to do it"] }], dot: true }], src: "Sources: Betts et al. (2022); Oparil et al. (2018).",
    n: `MAP equals cardiac output times systemic vascular resistance. Mean arterial pressure is about the diastolic plus one third of the pulse pressure: 120/80 gives about 93 mmHg. About 70 to 100 mmHg perfuses the brain, heart and kidneys.

The baroreflex is slower in older adults, so they often feel dizzy on standing.

For each condition and each drug, ask one question: which part of the system has shifted, and what does that do to cardiac output, vascular resistance or sodium balance?` });
  S({ k: "Introduction", t: "Where the medicines interrupt the cascade", split: .42, max: 22, left: [
    { steps: ["Less blood to the kidney: **renin**", "**ACE** makes **angiotensin II**", "Vessels **constrict**", "**Aldosterone:** keep sodium and water, lose potassium"] },
    { box: "meds", b: "**ACE inhibitors** stop step 2. **ARBs** block angiotensin II at its receptor." }], right: [{ fig: "f1" }], src: "Sources: Betts et al. (2022); Oparil et al. (2018).",
    n: `Angiotensin II also triggers antidiuretic hormone and sympathetic activity. The red feedback line in the figure shows how restored blood flow to the kidney switches renin release off.

Natriuretic peptides, released when the heart is stretched, work against this system. Healthy vessel lining releases nitric oxide, which relaxes the vessel; in hypertension this fails, which is called endothelial dysfunction.` });

  d.part("Measure it right");
  S({ k: "19.1 Canadian thresholds", t: "Hypertension starts at 130/80", max: 21, body: [
    { table: [["Situation", "Threshold or target"], ["**Diagnosis**", "**130/80** or higher, standardized measurement"], ["**Start medication**", "**140/90** or higher; or systolic **130–139 at high risk**"], ["**Lifestyle first,** recheck in 3–6 months", "Systolic 130–139, **not** at high risk"], ["**Treatment target**", "Systolic **below 130,** if well tolerated"], ["**Severe, no acute organ damage**", "**Above 180** systolic or **above 120** diastolic"]], w: [5, 7], less: 0 },
    { box: "key", h: "High cardiovascular risk: any one of", b: "Cardiovascular disease, **diabetes, chronic kidney disease,** 10-year risk of 20% or more, or **age 75 or older**" }], src: "Sources: Goupil et al. (2025); Emergency Care BC (2020), for severe elevation.",
    n: `In 2025 Hypertension Canada lowered its threshold. The diagnosis needs a validated device. No diastolic target is set.

A person with a mean office reading of 180 systolic or 110 diastolic or higher can be diagnosed at the first visit (Rabi et al., 2020).

Primary hypertension has no single cause. Secondary hypertension has an identifiable cause. Resistant hypertension is pressure above target despite the highest tolerated doses of three drugs: an ACE inhibitor or ARB, a thiazide or thiazide-like diuretic, and a long-acting dihydropyridine calcium channel blocker.` });
  S({ k: "19.1 Standardized technique", t: "Quick readings run 5 to 10 mmHg too high", split: .56, max: 22, left: [
    { steps: ["**30 minutes** without caffeine, tobacco or exercise", "Back supported, **feet flat,** legs uncrossed", "Rest quietly about **5 minutes.** No talking", "**Bare, supported arm;** correct cuff size, middle at **heart level**", "**Three readings, one minute apart:** average them"] }], right: [
    { box: "safety", h: "Falsely high", b: ["Cuff **too small**", "Arm **hanging down**", "Back unsupported, **legs crossed**", "**Talking,** or no rest"], dot: true },
    { box: "key", h: "Falsely low", b: "Cuff **too large**" }], src: "Source: Goupil et al. (2025), for the technique.",
    n: `The 5 to 10 mmHg is an average, compared with standardized readings. The lower edge of the cuff sits about 3 cm above the elbow crease. Measure arm circumference and choose the cuff the manufacturer specifies.

Persistent or frequent arrhythmias such as atrial fibrillation: measure manually, because automated devices may be inaccurate.

At the first assessment, measure both arms and use the arm with the higher reading from then on.

Activity: in pairs, one student takes a blood pressure while the other watches for errors.

Before this slide, ask chapter question 11. Question 10 is about cuff size.` });
  S({ k: "19.1 Confirming the diagnosis", t: "One high reading is not a diagnosis", max: 22, body: [
    { steps: ["A high reading **anywhere:** measure in the office with the standardized technique", "Average **130/80 or higher:** home or 24-hour readings", "Out-of-office average **also high:** hypertension confirmed"] },
    { cards: [{ h: "White-coat", c: "accent3", b: ["High in the office, **normal at home**", "Check at least **yearly**"] }, { h: "Masked", c: "accent4", b: ["Normal in the office, **high at home**"] }], dot: true }], src: "Source: Goupil et al. (2025).",
    n: `Home protocol: two readings, one minute apart, in the morning before medications and again in the evening, every day for a week, with a validated upper-arm device. Ambulatory monitoring records pressure every 20 to 30 minutes for 24 hours.

A person whose first office average is 180/110 or higher can be diagnosed at once (Rabi et al., 2020).

Then try chapter question 12: office 148/94, home 122/76.` });
  S({ k: "19.1 Clinical safety", t: "Trust the person, then check the number", max: 22, body: [
    { cards: [{ h: "Right technique?", c: "accent3", b: ["Cuff size, arm position", "Just walked in, smoked or had coffee?"] }, { h: "Right device?", c: "accent5", b: ["**Irregular rhythm:** confirm manually"] }, { h: "Right person?", c: "accent4", b: ["**Look at them.** Calm, or confused, vomiting, short of breath?"] }], dot: true },
    { box: "safety", b: "Signs of organ damage? **Never delay escalation** while you recheck a reading." },
    { box: "scope", h: "When a UCP takes vital signs", b: "Say **which readings to report right away**. Recheck any high reading **yourself**." }], src: "From section 19.1 of the chapter. On unregulated care providers: College of Nurses of Ontario (2025).",
    n: `An automated monitor will show a number even when the cuff is upside down over a sweater sleeve. A pressure of 210/120 in someone who is confused, vomiting or short of breath is a very different problem from the same number in someone calm and well.

UCP is an unregulated care provider. Examples of what to report right away: a systolic pressure above 180 mmHg or any new symptom.` });
  S({ dark: true, k: "Mr. Fortier · standardized average", t: "186/108 on a standardized recheck", max: 21, body: [
    { vit: [["Blood pressure", "186/108", "average of three", "bad"], ["Potassium", "3.3", "3.5–5.1 mmol/L", "bad"], ["Creatinine", "118", "50–110 µmol/L", "bad"], ["Glucose, fasting", "12.4", "3.9–6.1 mmol/L", "bad"]] },
    { p: "Alert, clear speech, equal grip. No chest pain, no change in vision. He “ran out of the blood pressure pill about **four days ago**” and has been taking a **cold and sinus product** with **pseudoephedrine and ibuprofen**." },
    { box: "ask", b: "Is this an emergency? What explains the pressure? What explains the potassium?" }],
    n: `His creatinine was 92 three months ago. Sodium 136, normal. His breathlessness and wheeze are unchanged from yesterday.

Answers (chapter questions 3 and 4). There are no signs of acute organ damage. The likely causes are the missed pills, the decongestant and the NSAID, with prednisone adding to them. Prednisone can increase potassium loss and raise glucose, and the thiazide he took until four days ago also lowers potassium. The rise in creatinine must be reported; ibuprofen may be adding to it.

What he has is severe hypertension without acute organ damage, managed with oral medication and a plan. We return to him after we look at emergencies.` });

  d.part("Causes");
  S({ k: "19.2 Primary hypertension", t: "Silent, common and shaped by daily life", max: 21, body: [
    { cards: [{ h: "Cannot change", c: "accent3", b: ["**Age:** stiffer arteries", "**Family history**", "Ancestry, with **social** causes too"] }, { h: "Can change", c: "accent5", b: ["**High sodium,** low potassium intake", "Weight, inactivity", "**Alcohol, tobacco**"] }, { h: "Living conditions", c: "accent4", b: ["Income, **food access**", "**Racism,** colonization", "Shift work, housing"] }], dot: true },
    { box: "key", h: "Why it lasts", b: "The **kidney resets** to need a higher pressure, and small arteries **thicken and narrow**. Stop the pills and pressure usually **drifts back up**." }], src: "Sources: Oparil et al. (2018); Goupil et al. (2025).",
    n: `Most people feel well, so it is found by measurement, not by complaint. When symptoms appear, they usually reflect target-organ damage or a severe acute rise.

About 70% of Canadians aged 70 to 79 have hypertension (DeGuire et al., 2019). In Ontario it is more common among Black and South Asian adults than among White adults (Chiu et al., 2015); these differences reflect social and structural factors as well as biology. Canadians average 2,760 mg of sodium a day (Health Canada, 2018). Diabetes, high cholesterol and chronic kidney disease multiply cardiovascular risk.

Going Deeper, RN required and PN optional: each drug triggers a compensation that a second drug blocks. A thiazide lowers volume, renin rises, and an ACE inhibitor or ARB blocks that response. This is why starting most clients on a low-dose two-drug combination is recommended, and about 70% need more than one class.

Then try chapter question 13: he felt fine and stopped his pills.` });
  S({ k: "19.3 Secondary hypertension", t: "Clues that something else is the cause", max: 20, body: [
    { table: [["Cause", "Clues you may notice"], ["**Kidney disease**", "Low eGFR, albumin in urine, edema"], ["**Narrowed renal artery**", "Onset **before 30 or after 55;** creatinine up **30% or more** on an ACE inhibitor or ARB"], ["**Too much aldosterone**", "Unexplained **low potassium**"], ["**Pheochromocytoma**", "**Episodes** of headache, palpitations, sweating or pallor"], ["**Sleep apnea**", "**Loud snoring,** pauses in breathing, sleepy by day"]], w: [3.6, 8.4], less: 0 },
    { box: "safety", h: "Sudden severe rise soon after starting a beta-blocker", b: "With headache, palpitations and sweating: **hold further doses, notify the provider immediately**." }], src: "From Table 19.6 of the chapter. On the beta-blocker: Rabi et al. (2020).",
    n: `Only a small share of clients have a secondary cause, but some can be cured or greatly improved. Also suspect one with a sudden onset or worsening at any age, resistant hypertension, an abdominal bruit, or severe hypertension. Cushing syndrome: central weight gain, rounded face, thin skin, easy bruising, high glucose.

The beta-blocker: in an undiagnosed pheochromocytoma, a beta-blocker given alone leaves the tumour's catecholamines acting unopposed on the alpha receptors.

Low potassium leads to screening with blood aldosterone and renin; low potassium alone does not make the diagnosis.

Then try chapter question 14.` });
  S({ k: "19.3 Drug causes", t: "“What have you been taking for pain or for a cold?”", max: 21, body: [
    { cards: [{ h: "Keep sodium and water", c: "accent3", b: ["**Ibuprofen, naproxen** and other NSAIDs", "**Prednisone**", "Natural **licorice**"] }, { h: "Constrict or stimulate", c: "accent4", b: ["**Pseudoephedrine** in cold products", "Stimulants, **venlafaxine**", "Ginseng, yohimbine"] }, { h: "Hormones, transplant drugs", c: "accent5", b: ["**Birth control pills** with estrogen", "Cyclosporine, tacrolimus"] }], dot: true },
    { box: "meds", h: "NSAIDs do two kinds of harm", b: "They **raise** the pressure, and **ACE inhibitors, ARBs and diuretics work less well**. Report regular use to the prescriber." }], src: "Sources: Hulisz and Lagzdins (2008); Oparil et al. (2018).",
    n: `Ask every client about over-the-counter pain and cold remedies: clients often do not think of them as medications. Suggest the client review pain-relief options with the pharmacist or prescriber before continuing.

Classes: ibuprofen, naproxen [NSAIDs]; celecoxib [COX-2 selective NSAID]; prednisone [corticosteroid]; pseudoephedrine [sympathomimetic decongestant]; methylphenidate, dextroamphetamine, methamphetamine [CNS stimulants]; venlafaxine [SNRI antidepressant]; combined oral contraceptives [estrogen–progestin]; cyclosporine, tacrolimus [calcineurin inhibitor immunosuppressants]. Caffeine causes small, short-lived rises.` });

  d.part("Organ damage and assessment");
  S({ k: "19.4 Target-organ damage", t: "Each organ gives its own warning", max: 19, big: true, body: [
    { table: [["Cue", "Think of", "What you do"], ["**Chest pain** or pressure", "Ischemia", "Stop activity, vital signs, **12-lead ECG** per protocol; provider **immediately**"], ["**Face droop, arm weakness,** speech change", "Stroke", "**Last known well,** stroke protocol. **Do not lower BP unless ordered**"], ["Severe headache **with confusion,** vomiting or seizure", "Brain swelling", "Safety, **glucose, rapid response** or provider immediately"], ["**Tearing** chest or back pain, unequal arms", "Aortic dissection", "**Rapid response or 911.** Keep still; both arms if possible"], ["Breathless, crackles, edema", "Heart failure", "SpO₂, lungs, weight. **Report** if new or worse"], ["Creatinine up, **albumin in urine**", "Kidney damage", "Trend, review **NSAIDs,** report new decline"]], w: [4, 2.4, 5.8], less: 0 }], src: "From Table 19.8 of the chapter.",
    n: `High pressure raises the heart's workload and injures blood vessels directly. The organs with a rich arteriolar supply suffer most: heart, brain, kidneys and eyes, along with the large arteries.

The left ventricle thickens and stiffens, so it fills poorly and the client becomes breathless on exertion (chapter question 15).

For stroke, also do a neurological check. For breathlessness, consult the RN or provider if SpO₂ is falling or work of breathing increases.

Also in the table: blurred vision or visual loss needs urgent assessment if new with very high pressure; calf pain on walking, relieved by rest, with cool, pale feet (in darker skin, a foot that looks grey or ashen beside the other one) and weak pulses suggests peripheral artery disease: report non-healing wounds.` });
  S({ k: "19.4 The brain", t: "Two ways high pressure causes a stroke", split: .42, max: 22, left: [
    { ul: ["**Blocked:** plaque and clots in arteries to the brain", "**Bleeding:** small deep arteries weaken and rupture", "Repeated small injuries add to **vascular dementia**"] },
    { box: "safety", b: "**Do not lower the BP** unless ordered. Stroke protocols set their **own targets**." }], right: [{ fig: "f5" }], src: "Sources: Rabi et al. (2020); Emergency Care BC (2020), for blood pressure in stroke.",
    n: `Stroke is one of the most feared results of uncontrolled blood pressure. In the figure, 1a and 2a show a clot and the injured brain tissue beyond it; 1b and 2b show a ruptured artery and blood in the brain.

Stroke is covered in Chapter 31.` });
  S({ k: "19.5 Assessment", t: "Accurate BP, risk, damage, secondary cause", max: 21, body: [
    { cards: [{ h: "Ask", c: "accent3", b: ["**All** medications, over-the-counter and herbal", "How pills are **really** taken; cost, side effects", "**Pregnant,** or planning to be?", "Chest pain, breathlessness, vision, weakness"] }, { h: "Check", c: "accent5", b: ["BP in **both arms** the first time", "**Standing** BP: older adults, anyone dizzy", "Heart **rhythm,** edema, pulses, crackles", "Speech, face, limb strength, **vision**"] }], dot: true },
    { box: "key", h: "Baseline tests", b: "Urinalysis, sodium, **potassium, creatinine,** fasting glucose or A1c, lipids, **12-lead ECG**" }], src: "Sources: Goupil et al. (2025); Rabi et al. (2020), for the tests.",
    n: `Also ask about snoring and daytime sleepiness, episodes of headache, sweating and palpitations, diabetes, kidney disease, past events, diet, activity, alcohol, tobacco, living situation, income and what matters most. Side effects such as cough or ankle swelling often lead people to stop quietly.

Report abnormal potassium before giving potassium-affecting drugs. Establish a baseline creatinine before ACE inhibitors, ARBs or diuretics, and report a rising creatinine promptly. A urine albumin-to-creatinine ratio of 3 mg/mmol or more indicates kidney damage. Report new rhythm abnormalities or ischemic ECG changes immediately.` });
  S({ k: "19.5 Clinical judgment", t: "A high reading at admission", max: 22, body: [
    { p: "Mr. Okafor, 67, has **cellulitis** of the lower leg. His admission BP is **172/96**. He is febrile and in pain, and has just walked in. He has not had today's **ramipril**. He has been taking **ibuprofen** for his leg." },
    { box: "judgment", h: "Work it through in pairs", b: ["Which cues matter?", "What is **most likely?** What is **less likely but serious?**", "What will you do in the next **10 minutes?**"], dot: true }], src: "From section 19.5 of the chapter.",
    n: `Points to listen for, using the clinical judgment steps (National Council of State Boards of Nursing, 2019).

Analyze: pain, fever, recent exertion, a missed dose and an NSAID can each raise pressure. Most likely an expected rise; less likely but serious, an acute rise with organ involvement.

Act: recheck with the standardized technique after rest; assess for chest pain, dyspnea, neurological or visual change; reconcile medications; treat pain. After 5 minutes' rest the average of three readings is 158/90 with no symptoms. Give ramipril [ACE inhibitor] as ordered, report the NSAID use to the prescriber, and document.

Evaluate: recheck in the time set by agency policy and the care plan; if pressure climbs or symptoms develop, escalate.` });

  d.part("Treatment");
  S({ k: "19.6 Health behaviour", t: "Lifestyle change is for everyone", max: 21, body: [
    { table: [["Behaviour", "Aim", "How you help"], ["**Sodium**", "Less than **2,000 mg** a day", "Read labels: breads, mixed dishes, **processed meats**"], ["**Activity**", "**150–300 minutes** a week, moderate aerobic", "Brisk walking counts"], ["**Potassium**", "More fruit and vegetables", "**Not** if at risk of high potassium"], ["**Alcohol**", "Less; **2 or fewer** standard drinks a week is low risk", "Ask how many **per week**"], ["**Tobacco**", "Stop", "Offer **support and referral**"]], w: [2.2, 4.7, 5.1], less: 0 }], src: "Sources: Goupil et al. (2025); Health Canada (2018), for sodium in foods; Paradis et al. (2023), for alcohol.",
    n: `More than 70% of sodium in a Western diet comes from processed foods. Caution with potassium in kidney disease and with ACE inhibitors, ARBs or spironolactone; check potassium before recommending potassium-based salt substitutes. Three to six drinks a week is moderate risk.

Eating pattern: the DASH (Dietary Approaches to Stop Hypertension) pattern is vegetables, fruit, whole grains, low-fat dairy and plant protein, with less saturated fat. Calcium and magnesium supplements are not recommended for lowering blood pressure (Rabi et al., 2020).

Weight loss lowers blood pressure; the waist aim is under 102 cm for men or 88 cm for women (Rabi et al., 2020). Lower cut-offs, 90 cm in men and 80 cm in women, are used for people of Asian or South and Central American descent (Punthakee et al., 2018). Use non-stigmatizing language and small, specific goals.` });
  S({ dark: true, k: "Ms. Mensah · Case 2, community health centre", t: "A pharmacy kiosk said 146/92", max: 22, body: [
    { vit: [["Pharmacy kiosk", "146/92"], ["Office average", "138/88", "", "bad"], ["Home average", "136/86", "one week", "bad"], ["10-year risk", "< 20%"]] },
    { p: "Abena Mensah, 44, feels well. No diabetes, kidney disease or cardiovascular disease. Four or five standard drinks of wine a week; a **food-court lunch** most workdays. She “might still want **one more child**.”" },
    { box: "ask", b: "Does she have hypertension? Does she need medication today? What would you teach first?" }],
    n: `She uses a copper intrauterine device. Her mother had a stroke at 63. Potassium 4.2, creatinine 74, urine albumin-to-creatinine ratio 1.2 and ECG are normal.

Answers (chapter questions 16, 17 and 18). Yes: office and home averages are both 130/80 or higher. She is not at high risk and both averages are below 140/90, so lifestyle change comes first, with reassessment in 3 to 6 months. Teach sodium, activity, alcohol and home monitoring.

Five months later, despite less salt and more walking, her home average is 144/92, and perindopril/indapamide is prescribed. Her wish for another child now matters a great deal: see question 19.` });
  S({ k: "19.6 Drug therapy", t: "Two drugs in one pill, then step up", split: .56, max: 22, left: [
    { steps: ["**Two first-line drugs,** low dose, ideally **one pill**", "**Increase** the dose", "**Add amlodipine**", "**Add spironolactone,** and/or refer to a specialist"] },
    { p: "First-line: ACE inhibitor **or** ARB; thiazide or thiazide-like diuretic; long-acting dihydropyridine calcium channel blocker." }], right: [
    { box: "safety", h: "Two rules", b: ["**Never** an ACE inhibitor **with** an ARB", "**Neither** if pregnant or trying to conceive"], dot: true },
    { box: "key", h: "Follow up", b: "Every **1 to 3 months** until at target, then every **6 to 12 months**" }], src: "Source: Goupil et al. (2025).",
    n: `A typical sequence, moving up only while pressure is still above target: irbesartan/hydrochlorothiazide 150/12.5 mg once daily; then 300/25 mg; then amlodipine 5 mg, increasing to 10 mg; then spironolactone 12.5 mg, increasing to 25 mg. A single drug may be used first if there is a high risk of symptomatic hypotension. Check potassium 2 to 4 weeks after starting spironolactone and after any dose change.

Beta-blockers are not first-line for uncomplicated hypertension. They are used for another specific reason, such as heart failure, angina, a previous myocardial infarction, or rate or rhythm control.

If an order would combine an ACE inhibitor with an ARB, do not give it: hold the dose, clarify it with the prescriber, and report the near miss (College of Nurses of Ontario, 2026a). Chapter question 26.

Calculation, question 24: 12.5 mg from 25 mg scored tablets is half a tablet. Frailty, falls risk, orthostatic hypotension and goals of care may justify a higher target.` });
  S({ k: "19.6 Nursing safety", t: "What to watch for with each drug", max: 19, big: true, body: [
    { table: [["Drug", "Watch for", "Before you give it, and when to hold"], ["**Ramipril, perindopril**", "Dry cough, high potassium, **angioedema**", "BP. **Hold and notify:** below the ordered parameter, symptomatic low BP, potassium above the reference range, or creatinine up more than 30% from baseline"], ["**Irbesartan, candesartan**", "Dizziness, high potassium", "As above"], ["**Hydrochlorothiazide, indapamide**", "**Low potassium, low sodium,** gout, dehydration", "BP. **Report low potassium before the dose.** Give in the morning"], ["**Amlodipine**", "**Ankle swelling,** headache, flushing", "BP. Check for other signs of heart failure"], ["**Spironolactone**", "**High potassium**", "Potassium, creatinine. **Report urine below 30 mL/h**"], ["**Metoprolol**", "Slow pulse, low BP, worse heart failure, wheeze, **hides low glucose**", "**Apical rate** and BP. **Withhold below 60** unless ordered otherwise. **Never stop suddenly**"]], w: [3.1, 3.5, 5.6], less: 0 }], src: "From Table 19.12 of the chapter.",
    n: `Classes: ramipril, perindopril [ACE inhibitors]; irbesartan, candesartan [angiotensin II receptor blockers]; hydrochlorothiazide [thiazide diuretic]; indapamide [thiazide-like diuretic]; amlodipine [dihydropyridine calcium channel blocker]; spironolactone [mineralocorticoid receptor antagonist, potassium-sparing diuretic]; metoprolol [beta-1 selective blocker].

ARBs can cause angioedema too, less often. Low potassium increases the risk of dysrhythmias, especially with digoxin. For amlodipine, hold and notify if BP is below the ordered parameter or the client is symptomatic. Nifedipine extended-release is in the same class: do not crush the tablets, and avoid grapefruit and grapefruit juice, which can as much as double its blood level (Bayer Inc., 2023). Thiazides can also raise uric acid, glucose and calcium: teach the client to report new confusion, nausea, unsteadiness or a painful, swollen joint. High potassium can cause fatal dysrhythmias. For spironolactone take extra care with an ACE inhibitor or ARB, in kidney disease and in older adults; no potassium supplements or salt substitutes unless prescribed. Withhold metoprolol and notify the prescriber; taper it as directed.

When an order has no parameter and you are concerned about a low reading, hold the dose and consult before giving it.

In chronic kidney disease with albuminuria, an ACE inhibitor or ARB is the preferred first drug. Creatinine often rises a little in the first weeks; the drug is continued unless it rises by more than 30% within 4 weeks of starting or of a dose increase (KDIGO CKD Work Group, 2024).

Sick days: with vomiting, diarrhea or poor intake, report to the prescriber before giving ACE inhibitors, ARBs, diuretics or NSAIDs.

Other drugs you will see (Table 19.12): clonidine, diltiazem, verapamil, hydralazine, furosemide. Never stop clonidine suddenly: blood pressure can rebound.

Before this slide, ask chapter question 23.` });
  d.q("q22", { k: "Ms. Mensah · on the phone to the clinic", t: "“A bit puffy this afternoon”", why: [["D", "Lip swelling on an ACE inhibitor suggests **angioedema,** which can progress to airway obstruction"], ["Not A", "Waiting risks a blocked airway"], ["Not B", "Ice does not protect the airway, and she keeps taking the drug"], ["Not C", "It continues the drug that caused the swelling"]],
    na: `ACE also breaks down bradykinin, so bradykinin builds up. It explains the dry cough she has had for three weeks and the rare but dangerous angioedema. Angioedema is an emergency: stop the drug and call for help. Being able to speak now does not make waiting safe.` });
  S({ k: "19.6 Adherence and teaching", t: "“How often do you miss a dose?”", max: 21, body: [
    { cards: [{ h: "Make it easier", c: "accent5", b: ["**One pill,** one co-payment", "**Blister pack,** phone alarm", "**Home readings** show it works", "Community **pharmacist**"] }, { h: "Teach", c: "accent3", b: ["It works though you **can't feel it**", "**Stand up slowly**", "No **salt substitutes** unless approved", "Ask before **cold or pain** remedies"] }, { h: "Call 911", c: "accent2", b: ["**Lips, tongue, face or throat swell**", "Trouble **breathing** or swallowing"] }], dot: true },
    { box: "ask", b: "Mr. Fortier: “When the pills run out, I just go without until I get home.” What do you say?" }], src: "From section 19.6 of the chapter.",
    n: `The chapter's suggested wording: "Many people find it hard to take pills every day. How often do you miss a dose?"

Mr. Fortier (chapter question 9). Points to listen for: acknowledge how hard it is on the road, no blame, and explore what would work, such as a pharmacy that can sync or ship refills, a single-pill combination or blister packs. Compare your answers with option D.

Get help right away (call 911) if your reading is very high and you have chest pain, trouble breathing, weakness or numbness on one side, trouble speaking, a sudden severe headache, confusion or a change in vision.

Call your provider soon for a dry cough that won't go away, swollen ankles, muscle weakness or cramps, or feeling faint. If you are pregnant or planning a pregnancy, talk to your provider right away.

Take pills at the same time every day.` });

  d.part("Urgency and emergency");
  S({ k: "19.7 Two definitions", t: "The organ decides, not the number", max: 21, body: [
    { cards: [{ h: "Urgency", c: "accent4", b: ["**Above 180** systolic or **above 120** diastolic", "**No** acute organ damage", "Usually restart or adjust **oral** medication, treat the trigger", "**Early follow-up**"] }, { h: "Emergency", c: "accent2", b: ["Acute rise **with acute organ damage**", "**Call for help at once**", "Emergency department or critical care", "**Controlled** lowering"] }], dot: true },
    { box: "safety", h: "Do not lower the pressure quickly without an order and a plan", b: "No extra doses, no “as needed” medications. The brain, heart and kidneys can **lose their blood flow**." }], src: "Source: Emergency Care BC (2020).",
    n: `A headache in a non-pregnant person, or a nosebleed, is not by itself evidence of organ damage. Do not give immediate-release nifedipine to drop the number quickly without an order and a plan.

The chapter's plain name for urgency is severe hypertension without acute organ damage. The word "urgency" can mislead: this pressure needs a plan, not rapid lowering.

Triggers: stopping medication, NSAIDs, decongestants or stimulants, kidney disease, pheochromocytoma. Look for a cause you can fix while the plan is made: pain, recent exertion, a missed dose of a home medication, or a drug that raises pressure.

Going Deeper, RN required and PN optional: in chronic hypertension the brain gets used to a higher pressure. A sudden drop to a "normal" value can fall below that person's lower limit. Most emergencies are treated by lowering pressure by a controlled 20% to 25% in the first hour. Exceptions include aortic dissection. Chapter question 31.

Advanced, optional for PN students: IV labetalol and other high-alert infusions, titrated by RNs, usually in critical care. Keep the client lying down during IV labetalol and for about 3 hours afterward (Sandoz Canada Inc., 2022). Question 32 is a pump calculation. In acute ischemic stroke, a client eligible for thrombolysis has pressure lowered and kept below 185/110 mmHg before and during thrombolysis and for the next 24 hours (Heart and Stroke Foundation of Canada, 2022). Question 33.` });
  S({ k: "19.7 Red flags", t: "Severe pressure plus one of these: call now", max: 21, body: [
    { cards: [{ h: "Brain", c: "accent2", b: ["Headache **with** confusion, drowsiness, vomiting", "**Weakness, droop,** speech", "**Seizure**"] }, { h: "Heart and lungs", c: "accent4", b: ["**Chest pain**", "Sudden breathlessness", "Falling **SpO₂**"] }, { h: "Aorta", c: "accent1", b: ["**Tearing** pain", "Arms differ by **more than 20** mmHg"] }, { h: "Eyes, kidneys", c: "accent3", b: ["Blurred or **lost vision**", "**Falling urine,** blood in urine"] }], cols: 4, dot: true },
    { box: "safety", b: "**Rapid response,** or 911 in the community. **No symptoms?** Repeated readings above 180 or 120: notify the provider **promptly**." }], src: "Source: Emergency Care BC (2020).",
    n: `The rapid response list in the chapter: chest pain, acute dyspnea, new neurological deficit, decreased level of consciousness, seizure, sudden tearing pain, or visual loss.

Aortic pain can be in the chest, back or abdomen, with new pulse deficits. Kidneys: also a rising creatinine. In pregnancy or after a recent birth: headache, visual change, right upper quadrant pain, seizure.

Do not lower blood pressure in a person with suspected acute ischemic stroke unless ordered.

Then try chapter questions 27, 28 and 30. Question 28 is tearing pain between the shoulder blades.` });
  S({ dark: true, k: "Mr. Fortier · 0830, day 2", t: "Urgency or emergency?", max: 22, body: [
    { p: "Standardized average **186/108**. Alert, clear speech, equal grip. No chest pain or change in vision. Potassium **3.3**. His morning medications are due at **0900**. His next vital signs are due at **1200**." },
    { box: "ask", h: "Discuss: you are the RPN", b: ["Can this wait until 1200?", "**Whom** do you call, and what do you ask for?", "What is a **safe goal** for the next several hours?"], dot: true }],
    n: `Answers (chapter questions 5 and 6). It does not wait. Notify the RN and the provider now with SBAR: the average, no red flags, four missed days, the cold product and ibuprofen, and the morning results, including potassium and creatinine. Ask about his 0900 irbesartan/hydrochlorothiazide, stopping the cold product and ibuprofen, and the potassium. Do not give anything extra to drop the number quickly.

The goal is a gradual fall over hours to days with no new symptoms, not a normal reading within the hour.` });
  S({ dark: true, k: "Mr. Fortier · day 2 to day 3", t: "Is he on track?", max: 21, body: [
    { table: [["Time", "BP", "Notes"], ["Day 2, 0900", "**186/108**", "Irbesartan/hydrochlorothiazide and potassium given"], ["Day 2, 1000", "176/102", "Headache gone; no new symptoms"], ["Day 2, 1400", "164/98", "No new symptoms"], ["Day 2, 2200", "152/92", "No new symptoms"], ["Day 3, 0600", "**148/88**", "Potassium **3.8**, creatinine **104**"]], w: [2.6, 2.4, 7], less: 0 },
    { box: "ask", b: "What does the trend tell you? Has he reached his target? What must he be able to do before he goes home?" }], 
    n: `Reference ranges: potassium 3.5 to 5.1 mmol/L; creatinine 50 to 110 µmol/L.

Answer (chapter question 7): a gradual, controlled fall without symptoms, and the potassium and creatinine have recovered. He is not at the target of below 130 systolic, so follow-up is essential.

The provider's orders at 0845 included rechecking BP in 1 hour and every 4 hours, and notifying if systolic was above 180 after 2 hours or if any neurological, cardiac or visual symptom developed.

He goes home with a validated monitor and primary care follow-up within one month. Then try question 8: which statement shows he needs more teaching?` });
  S({ k: "19.7 Scope in practice", t: "As risk rises, so does the RN's role", max: 20, body: [
    { table: [["Client", "Typical nursing role"], ["**Stable,** established oral medications, usual readings", "**RPN** assesses, gives medications, teaches"], ["New drug or dose, borderline labs, dizzy older adult", "RPN **consults** the RN or prescriber on trends and holds"], ["**Urgency**", "RPN rechecks, screens for red flags, **notifies the RN and provider**"], ["**Emergency,** IV infusion", "**RN** assumes care. RPN starts the rapid response"]], w: [5, 7], less: 0 },
    { box: "scope", h: "RPNs consult for", b: "**Above 180 or 120** on repeat; any **red flag;** BP below the hold parameter or symptomatic low BP; apical rate **below 60** before a beta-blocker; abnormal **potassium;** **angioedema**" }], src: "From Table 19.13 of the chapter. See also College of Nurses of Ontario (2026b).",
    n: `The apical rate trigger applies unless other parameters are ordered. The potassium trigger is for a client on an ACE inhibitor, ARB, diuretic or spironolactone. Also consult for any client whose condition is changing faster than the care plan expected.

Before you perform an activity, check your authority, your competence and the context.` });
  S({ k: "19.7 Practice story · SBAR", t: "“Her words didn't sound right”", max: 20, big: true, body: [
    { table: [["SBAR", "What the RPN said"], ["Situation", "“This is Mrs. Lindqvist, 74, in bed 12. Her blood pressure is 204/118, she has new word-finding difficulty and right hand weakness …”"], ["Background", "“… She has hypertension, type 2 diabetes and atrial fibrillation; she takes apixaban … She was last known well at 0530 …”"], ["Assessment", "“Her heart rate is 102 and irregular, SpO₂ 95% on room air, glucose 7.8 mmol/L. I'm concerned she's having a stroke …”"], ["Recommendation", "“I think she needs an urgent stroke assessment and CT. …”"]], w: [2.6, 9.2], less: 0 },
    { box: "ask", b: "Why call a rapid response before measuring again? Why would an extra antihypertensive dose have been unsafe?" }], src: "From the Practice Story in section 19.7.",
    n: `At 0600 she called the water jug a "glass basket." Her right grip was weaker than her left. The RPN pressed the call bell for the RN partner, Jas, and called the rapid response team. The request went on: "Should I hold her oral medications and keep her NPO until a swallow screen is done?"

Points to listen for: signs of organ damage mean you never delay escalation to recheck. In a suspected ischemic stroke, pressure is not lowered unless ordered; a fall could cut blood flow to the injured brain. She needs an urgent stroke assessment and CT. Jas took over as the primary nurse for the transfer.` });

  d.part("Special populations and equity");
  S({ k: "19.8 Pregnancy", t: "Its own thresholds and medicines", max: 21, body: [
    { cards: [{ h: "Thresholds", c: "accent3", b: ["**140/90** or higher: hypertension", "**160/110** or higher: **severe,** treat urgently", "**Preeclampsia:** gestational hypertension with new protein in urine, or other adverse conditions in mother or fetus"] }, { h: "Medicines", c: "accent5", b: ["**No ACE inhibitor, no ARB**", "Severe: short-acting oral nifedipine, oral or IV labetalol, IV hydralazine", "**Magnesium sulfate** is for seizures, not for BP"] }], dot: true },
    { box: "safety", h: "Up to 6 weeks after birth", b: "**Severe headache, visual change, upper abdominal pain, breathlessness:** warning signs of preeclampsia" }], src: "Sources: Magee et al. (2022); Emergency Care BC (2020), for 6 weeks.",
    n: `The diagnosis is based on the average of at least two readings taken at least 15 minutes apart in the same arm. Either value, systolic or diastolic, is enough. Before 20 weeks it is chronic; at or after 20 weeks, gestational.

Fetal heart rate is monitored continuously until pressure is stable. Pregnancy is the one setting in this chapter where short-acting nifedipine is used to lower pressure quickly. It is given only on an order, and the capsule is swallowed whole. Nifedipine [dihydropyridine calcium channel blocker], hydralazine [direct vasodilator], labetalol [alpha- and beta-adrenergic blocker], magnesium sulfate [anticonvulsant electrolyte].

Ongoing treatment in pregnancy: labetalol, methyldopa [centrally acting alpha-2 adrenergic agonist] or long-acting nifedipine. Treatment starts at 140/90 mmHg and aims for a diastolic pressure of 85 mmHg. A person who takes an ACE inhibitor or ARB and plans a pregnancy is usually changed to another drug first (Magee et al., 2022).

People at increased risk of preeclampsia: low-dose acetylsalicylic acid at bedtime, started before 16 weeks, is recommended.

Before this slide, ask chapter question 34.` });
  S({ k: "19.4 and 19.8 Older adults", t: "Treat the pressure, prevent the fall", split: .5, max: 22, left: [
    { box: "key", h: "Orthostatic hypotension", b: "A fall of at least **20 systolic or 10 diastolic** within **3 minutes** of standing" },
    { ul: ["Stiff arteries: often only the **systolic** is high", "**Slower baroreflex**", "Same target, but **frailty, falls** and **goals of care** can justify a higher one"] }], right: [
    { steps: ["Lie quietly about **5 minutes**", "Measure **lying down**", "Help the client **stand;** stay beside them, ask about dizziness", "Measure **within 3 minutes**", "Back to a safe seat; compare and **report**"] }], src: "Sources: Freeman et al. (2011), for orthostatic hypotension; Goupil et al. (2025), for targets.",
    n: `Measure lying or sitting and standing pressures in older clients who are starting or increasing antihypertensives. Review the medication list for drugs that add to hypotension, teach clients to rise slowly, and ask about dizziness and near-falls at every visit. Older adults are also more vulnerable to electrolyte problems and to acute kidney injury during other illness.

Before this slide, ask chapter question 29, the order of the steps. After it, try question 35: Mrs. Baptiste.` });
  S({ k: "19.8 Equity and cultural safety", t: "Control depends on life outside the clinic", max: 21, body: [
    { cards: [{ h: "What gets in the way", c: "accent4", b: ["Price of **fresh food** and pills", "**Transportation,** time off work", "**Trust** in the health system"] }, { h: "Culturally safe care", c: "accent5", b: ["Ask what the client **knows and values** first", "Respect **traditional and country foods**", "Welcome family and **Elders,** if wished", "**Realistic** follow-up"] }], dot: true },
    { box: "canada", b: "In First Nations communities in northwest Ontario, of adults with kidney disease **and** hypertension, only **56%** were taking an ACE inhibitor or ARB: a gap in **access to standard kidney-protective care**." }], src: "Source: Kelly et al. (2019), for northwest Ontario.",
    n: `First Nations, Inuit and Métis peoples carry a higher burden of cardiovascular and kidney disease, rooted in colonization, residential schools, forced relocation, loss of traditional food systems and continuing barriers to care. In the study, 59% of adults with chronic kidney disease had hypertension.

Cultural safety is defined by the person receiving care. Reflect on your own assumptions and the power you hold. Follow-up can be by telephone, home monitor, or with nursing station staff. Connect with Indigenous patient navigators and community health representatives.

Ask whether cost keeps the client from filling prescriptions or buying a monitor, and involve the pharmacist or social worker to find drug coverage. Registered First Nations and recognized Inuit clients are covered for prescription drugs and for medical supplies and equipment through the federal Non-Insured Health Benefits program (Indigenous Services Canada, 2026).

Do not assume a client is low-risk because they are young or feel well.

Then try chapter question 36: Ms. Lavallée, in a fly-in community.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: in pairs, name two errors that make a reading falsely high, two drugs to ask about, and two red flags.

For next time: Case 1 and Case 2 online, and the practice questions for sections 19.1 to 19.8.`);
  d.closing(["Bayer", "Betts", "Chiu", "College of Nurses of Ontario. (2026a)", "College of Nurses of Ontario. (2026b)", "College of Nurses of Ontario. (2025)", "DeGuire", "Emergency Care BC", "Freeman", "Goupil", "Health Canada", "Heart and Stroke Foundation of Canada. (2022)", "Hulisz", "Indigenous Services", "Kelly", "Kidney Disease", "Magee", "National Council", "Oparil", "Paradis", "Punthakee", "Rabi", "Sandoz"]);
};
