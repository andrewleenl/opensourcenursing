// Chapter 18. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch18_.*\.pptx$/.test(f));
exports.caps = {
  f1: "The renin-angiotensin-aldosterone system (RAAS).",
  f2: "A normal heart (left) and a dilated heart (right): the picture of HFrEF.",
  f6: "Mitral regurgitation (left) and mitral stenosis (right).",
  f9: "Osler's nodes on the hand of a man with endocarditis." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "gown_o2", topics: ["Heart failure: the four pillars", "When the lungs flood", "Valves, rheumatic fever, endocarditis", "Myocarditis, pericarditis and tamponade"],
    n: `Welcome to Chapter 18. Every condition in this chapter is a problem of flow. A healthy heart pumps about 5 litres of blood each minute at rest and keeps it moving in one direction. Heart failure, valve disease and inflammation of the heart each break part of that system.

We follow Léo Castonguay, 74, who has slept in his recliner for two nights because he cannot breathe lying down, and Kayla Moreau, 29, who has had a fever for six days.

Timing for two hours: heart failure, about one hour; valves and rheumatic fever, about 20; endocarditis, about 15; heart muscle and pericardium, about 20.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Link each sign to **left-sided or right-sided** failure", "Recognize the **red flags** of pulmonary edema", "Give heart failure medications **safely**", "Prioritize, prevent **falls**, report with SBAR", "Give safe care in **valve disease** and **inflammation** of the heart", "Give **culturally safe,** harm-reduction-informed care"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things. Medication safety includes dose calculations, reporting near misses, knowing what to check first and when to hold a dose, and teaching self-management. You will also describe when an RPN consults an RN.

Going Deeper boxes are required for RN students and optional for PN students. Advanced boxes are optional for PN students.` });
  S({ dark: true, k: "Mr. Castonguay · Case 1, emergency department", t: "Two nights in a recliner", max: 22, body: [
    { vit: [["SpO₂", "86%", "room air", "bad"], ["Resp. rate", "30", "", "bad"], ["Heart rate", "112", "regular", "bad"], ["Blood pressure", "164/96", "", "bad"], ["Weight", "+3.2 kg", "in four days", "bad"]] },
    { p: "Léo Castonguay, 74, has heart failure. He sits bolt upright, sweating, speaking in **short phrases**. Crackles to the **mid-lung fields**. Edema to both **knees**. He ran out of **furosemide** three days ago." },
    { box: "ask", b: "What do you do first? Which of his signs come from the lungs, and which from the body's veins?" }],
    n: `Retired mechanic. HFrEF with an ejection fraction of 30% after a myocardial infarction six years ago; type 2 diabetes, hypertension and stage 3a chronic kidney disease. Last night he woke up gasping. Over a holiday weekend he ate ham, soup and pickles. JVP 9 cm above the sternal angle, 3+ pitting edema. Temperature 36.9 °C.

Medications: sacubitril-valsartan, bisoprolol, spironolactone, dapagliflozin and furosemide [loop diuretic].

Answers (chapter questions 1 and 2). First: keep him upright with his legs down and give oxygen, titrated to an SpO₂ of 92% or higher. Lungs: sleeping upright and waking gasping, crackles, SpO₂ 86%, RR 30 with short phrases. Body's veins: the edema and the raised JVP.` });

  d.part("Heart failure");
  S({ k: "Introduction", t: "Three things set each heartbeat's output", max: 22, body: [
    { table: [["", "What it means", "At the bedside"], ["**Preload**", "Stretch on the **full** ventricle", "Neck veins, edema, crackles. **Diuretics** lower it"], ["**Afterload**", "Resistance the ventricle pushes **against**", "Blood pressure. **Vasodilators** lower it"], ["**Contractility**", "Strength of the **squeeze**", "Ejection fraction, pulse strength"]], w: [2.2, 4.4, 5.4], less: 0 },
    { box: "key", h: "A failing ventricle is already overstretched", b: "Extra filling adds **no output**. It only pushes fluid into the **lungs or the body**." }], src: "From Table 18.2 of the chapter.",
    n: `Cardiac output is heart rate multiplied by stroke volume. Almost every heart failure medication works by changing one of these three.

The ejection fraction is the percentage of the blood in the ventricle that is pumped out with each beat. A normal left ventricular ejection fraction, LVEF, is about 50% to 70%, measured by echocardiogram.` });
  S({ k: "Introduction", t: "The rescue that harms the heart", split: .45, max: 22, left: [
    { steps: ["**Output falls**", "**Sympathetic system:** faster, harder beats; tight vessels", "**RAAS:** kidneys keep **sodium and water**", "BP is held up, but the heart **works harder**"] },
    { box: "key", b: "In heart failure this **never switches off**. The main medications **block both systems**." }], right: [{ fig: "f1" }], src: "From the introduction of the chapter.",
    n: `In the figure follow three things: low kidney blood flow releases renin; angiotensin II constricts the arterioles; and aldosterone and antidiuretic hormone make the kidneys keep salt and water. The rest does not need to be memorized.

More volume means higher preload; tighter vessels mean higher afterload. Over months this scars the ventricle and changes its shape, which is called remodelling.

The stretched heart also releases natriuretic peptides. BNP or NT-proBNP is measured in the blood as a test for heart failure.` });
  S({ k: "18.1 Types of heart failure", t: "Weak pump or stiff pump", split: .55, max: 21, left: [
    { table: [["", "HFrEF", "HFpEF"], ["**LVEF**", "**40% or less**", "**50% or more**"], ["**Ventricle**", "Weak, stretched: cannot **pump**", "Thick, stiff: cannot **fill**"], ["**Often**", "After a myocardial infarction", "Older adult with long-standing hypertension, diabetes or atrial fibrillation"]], w: [1.4, 2.5, 3], less: 0 },
    { box: "key", b: "Know your client's **LVEF:** it decides the treatment." }], right: [{ fig: "f2" }], src: "Source: Canadian Cardiovascular Society (2021), for sorting by LVEF.",
    n: `HFrEF is heart failure with reduced ejection fraction; HFpEF is heart failure with preserved ejection fraction, more often in a woman. Heart failure is a syndrome, not a single disease.

Most common causes: coronary artery disease, especially a past myocardial infarction, and long-standing hypertension. Others: valve disease, diabetes, atrial fibrillation, cardiomyopathy, myocarditis, heavy alcohol or stimulant use, and some chemotherapy drugs. Cost matters too: salty processed food is cheaper than fresh food, and some clients skip doses they cannot afford.

NYHA class describes how much symptoms limit activity, from class I, no limitation, to class IV, symptoms at rest.

Before this slide, ask chapter question 10: an LVEF of 62% with a thick wall.` });
  S({ k: "18.1 What you will see", t: "It backs up behind the failing side", max: 21, body: [
    { cards: [{ h: "Left side: the lungs", c: "accent3", b: ["**Breathless** on exertion, then at rest", "Cannot lie flat; **wakes gasping**", "**Crackles;** pink, frothy sputum", "New extra heart sound, **S3**"] }, { h: "Right side: the body", c: "accent4", b: ["**Distended neck veins**", "**Pitting edema:** legs, or sacrum in bed", "**Weight gain**", "Swollen liver and abdomen"] }, { h: "Low output", c: "accent2", b: ["**Fatigue,** confusion", "Cool, pale skin", "**Low urine** output"] }], dot: true },
    { box: "teach", h: "Older adults", b: "Often **no classic breathlessness**. Look for new **confusion, falls** or a **poor appetite**." }], src: "From Table 18.5 of the chapter.",
    n: `The most common cause of right-sided failure is left-sided failure, so many clients have signs of both.

What you do: count the respiratory rate for a full minute; ask how many pillows the client sleeps on and whether they wake breathless; note how high the crackles reach. Report a new S3 together with other signs of fluid overload. For low output check mental status, skin temperature, capillary refill and urine output. On darker skin, pallor or a grey tone shows best in the conjunctivae, inside the lips and mouth, the nail beds and the palms. Ask about appetite and abdominal fullness.

In older adults thirst is blunted, so dehydration from diuretics and fluid overload both happen easily. Check BP lying and standing. Talk about goals of care early, because heart failure shortens life.

Complications to watch for: acute pulmonary edema, cardiogenic shock, dysrhythmias that can cause sudden death, stroke, kidney injury and electrolyte problems.` });
  S({ k: "18.1 Measuring fluid", t: "Weigh every day: 1 kg is about 1 litre", split: .5, max: 22, left: [
    { ul: ["**Same** time, scale and similar clothing", "Several litres can collect **before edema shows**", "Edema: how **deep,** and how far **up the leg**", "Neck veins: head of bed at **30 to 45°**"] },
    { box: "safety", h: "Report the same day", b: "A gain of **more than 2 kg in 2 days,** or **2.5 kg in a week**. Assess the client." }], right: [{ fig: "f5" }], src: "Sources: Canadian Cardiovascular Society (2021); Heart and Stroke Foundation of Canada (n.d.-a).",
    n: `In the picture: a finger presses over the shin, and the dent stays after the finger is removed. High pressure in the veins pushes fluid into the tissues, and gravity pulls it downward.

Distended neck veins mean that the pressure in the right atrium is high. Figure 18.4 in the chapter shows this.` });
  S({ k: "18.2 Chronic heart failure", t: "Tests that change what you do", max: 21, body: [
    { table: [["Test", "What to know", "What you do"], ["**NT-proBNP**", "**Acute** breathlessness and **below 300 ng/L:** acute heart failure unlikely", "Report. Kidney disease and age raise it"], ["**Potassium, creatinine**", "Both can change with the medications", "Check **before giving** them; report changes"], ["**Troponin**", "Can be slightly, **steadily** raised", "**Rising,** or chest pain: report **immediately**"], ["**ECG**", "Old infarct, atrial fibrillation", "On admission and with any **new symptom**"]], w: [2.8, 4.6, 4.6], less: 0 },
    { box: "ask", b: "What would you ask a client who comes to the clinic more breathless than last month?" }], src: "From Table 18.6 of the chapter. On NT-proBNP: Canadian Cardiovascular Society (2021).",
    n: `Points to listen for: what they can do before getting short of breath, pillows, waking up gasping, weight change, salty food, missed doses, a new medication (especially an NSAID), infection, chest pain, cost of medications and who helps at home.

An echocardiogram shows the LVEF and valves; a chest radiograph shows fluid in the lungs. Report a low hemoglobin: anemia makes breathlessness worse. Potassium 3.5 to 5.1 mmol/L; creatinine 50 to 110 µmol/L (Royal College of Physicians and Surgeons of Canada, 2018).

Priorities: daily weight, intake and output and diuretics as prescribed; space activities; medication reconciliation at every transition; teach-back with the family. Screen for low mood and caregiver strain, and support advance care planning. Listen first before you offer solutions.

Report the same day: the weight gain, more pillows, increasing edema, dizziness on standing, or potassium or creatinine outside the expected range.` });
  S({ k: "18.2 The four pillars", t: "HFrEF: four classes that lower the risk of death", max: 19, big: true, body: [
    { table: [["Pillar", "Check first", "Hold and notify the prescriber if"], ["**1. Sacubitril-valsartan** (or ramipril, or candesartan)", "BP lying and standing, potassium, creatinine", "**Dizzy with low BP;** potassium above the set range; creatinine up **more than about 30%,** or up with **less urine**. **Lip, tongue or face swelling: stop, call for help**"], ["**2. Bisoprolol** or carvedilol", "**Apical rate,** BP", "**Slow rate or low BP with symptoms,** new heart block, shock or severe low output. **Never stop abruptly**"], ["**3. Spironolactone** or eplerenone", "**Potassium,** creatinine", "Potassium **5.6 or higher**"], ["**4. Dapagliflozin** or empagliflozin", "Fluid status, BP", "**Vomiting, diarrhea, not eating or drinking,** or fasting for surgery"]], w: [3.4, 2.9, 5.9], less: 0 }], src: "From Table 18.7 of the chapter.",
    n: `These are for HFrEF. An SGLT2 inhibitor is also recommended for clients with heart failure and an LVEF above 40%. Each lowers the risk of death and hospital admission, and Canadian guidelines recommend starting all four as soon as possible after diagnosis (McDonald et al., 2021). They work slowly, over months.

Classes: sacubitril-valsartan [angiotensin receptor-neprilysin inhibitor], ramipril [ACE inhibitor], candesartan [angiotensin II receptor blocker]; bisoprolol [beta-1 selective blocker], carvedilol [non-selective beta-blocker with alpha-1 blocking activity]; spironolactone and eplerenone [mineralocorticoid receptor antagonists, potassium-sparing diuretics]; dapagliflozin and empagliflozin [SGLT2 inhibitors].

A smaller creatinine rise without a fall in urine output is expected. RAAS blockers are not used in pregnancy. Expect tiredness for the first weeks after each beta-blocker increase; follow the prescriber's parameters. In acute decompensation the usual beta-blocker is generally continued unless the client is in shock or has severe low output.

For pillar 3, potassium and creatinine are checked within about 1 week of starting or changing the dose. Report a rising creatinine. Generally avoided when the eGFR is below 30. SGLT2 inhibitors are not used in type 1 diabetes.

Before every heart failure medication, check the blood pressure, heart rate, potassium and creatinine; if a hold parameter is met, hold the dose and notify the prescriber.` });
  d.q("q10", { k: "18.2 Check your understanding", t: "Bisoprolol is due", why: [["D", "A slow rate and low BP **with symptoms** are reasons to hold and notify"], ["Not A", "The dose could deepen the slow rate and low BP"], ["Not B", "Nurses do not change a prescribed dose on their own"], ["Not C", "Rest and fluids do not make it safe"]],
    na: `The prescriber decides whether to adjust the dose (McDonald et al., 2021). Never stop a beta-blocker abruptly: this can cause a fast heart rate and chest pain.` });
  S({ k: "18.2 Added for some clients", t: "Two more medicines to check carefully", max: 21, body: [
    { cards: [{ h: "Furosemide: congestion", c: "accent3", b: ["Relieves symptoms **quickly**", "**Report before giving:** dizzy, low BP, dry mouth, **low potassium,** rising creatinine", "**Report:** the weight is not falling"] }, { h: "Digoxin: atrial fibrillation", c: "accent4", b: ["Apical rate for a **full minute**", "**Hold and notify:** below **60,** nausea, vision changes, new irregular rhythm", "Toxicity is likelier with **low potassium,** kidney impairment, older age"] }], dot: true },
    { box: "meds", h: "Potassium goes both ways", b: "Furosemide **lowers** it. Pillars 1 and 3 **raise** it. Check the **latest** result." }], src: "From Table 18.7 and section 18.2 of the chapter.",
    n: `Furosemide [loop diuretic]: check daily weight, intake and output, BP, potassium, sodium and creatinine. The prescriber decides whether the dose is held. Diuretics have not been shown to lengthen life, so the goal is the lowest dose that keeps the client free of congestion (Canadian Cardiovascular Society, 2021). Metolazone [thiazide-like diuretic], sometimes added for a short time, can cause a severe loss of potassium and sodium.

Digoxin [cardiac glycoside] slows the heart rate in atrial fibrillation and slightly strengthens the heartbeat. Below 60 beats per minute is a common agency parameter. Check potassium and kidney function. The gap between a helpful and a toxic dose is narrow.` });
  S({ k: "18.2 Clinical safety", t: "Five traps in heart failure therapy", max: 21, body: [
    { steps: ["**ACE inhibitor, then sacubitril-valsartan:** wait at least **36 hours**", "**ARNI or ACE inhibitor + MRA:** potassium climbs fast with **poor intake, dehydration** or kidney injury", "**NSAID** + RAAS blocker + diuretic: **kidney injury,** fluid retention", "**SGLT2 inhibitor** and ill: **ketoacidosis,** even with near-normal glucose", "A **pillar missing** from the discharge list: clarify it"] },
    { box: "safety", h: "An unsafe order", b: "**Do not give it. Clarify it with the prescriber. Report the near miss.**" }], src: "Sources: Canadian Cardiovascular Society (2021), for 36 hours; College of Nurses of Ontario (2026a), for reporting.",
    n: `An ACE inhibitor and an ARNI must never be taken together, because of the risk of angioedema. No waiting period is needed when switching from an ARB.

Potassium: check the most recent result before you give an MRA or a potassium supplement.

NSAIDs: teach clients to avoid over-the-counter ones and to ask a pharmacist before any new product.

Ketoacidosis: in DKA the plasma glucose is usually 14.0 mmol/L or higher, but with an SGLT2 inhibitor it can be much lower (Goguen & Gilbert, 2018). Nausea, abdominal pain, malaise and fast breathing need ketone testing, not reassurance.

Medications held during an acute illness should be restarted before discharge whenever possible (McDonald et al., 2021).

Before this slide, ask chapter question 14, the ramipril switch, and for RN students question 12.` });
  S({ k: "18.2 Client teaching", t: "Living well with heart failure", max: 21, body: [
    { cards: [{ h: "Every day", c: "accent5", b: ["**Weigh** after you urinate, before breakfast", "Sodium: about **2 to 3 g** a day", "**Every** heart medicine, even when well", "**No NSAIDs** unless approved"] }, { h: "Call the same day", c: "accent4", b: ["Up **more than 2 kg in 2 days** or 2.5 kg in a week", "**More pillows** at night", "More swelling", "**Dizzy** on standing"] }, { h: "Call 911", c: "accent2", b: ["Breathless **at rest,** cannot lie down", "**Pink, frothy** sputum", "**Chest pain,** fainting", "**More than one** ICD shock"] }], dot: true }], src: "Source: Canadian Cardiovascular Society (2021), for sodium and weight.",
    n: `Ask before using a salt substitute, because many contain potassium. If cost or side effects are a problem, tell your nurse or pharmacist; do not just stop. On sick days, ask your provider or pharmacist which medicines to pause, especially an SGLT2 inhibitor.

An ICD, implantable cardioverter defibrillator, is considered when the LVEF stays at 35% or less despite at least three months of treatment.

Going Deeper, RN required and PN optional: most left ventricular assist devices give continuous flow, so the client may have no palpable pulse, and an automatic cuff may not read. This is expected. Judge perfusion by mental status, skin and capillary refill, and measure BP by Doppler. Care includes preventing driveline infection, anticoagulation and responding to alarms. Chapter question 19.

After this slide, try chapter question 8. Question 9 is about his wife's strain at home.` });

  d.part("When the lungs flood");
  S({ k: "18.3 Acute pulmonary edema", t: "Sit up, oxygen, call for help", max: 21, body: [
    { cards: [{ h: "What you will see", c: "accent4", b: ["Bolt upright, cannot finish a **sentence**", "Sweating, cool skin, **falling SpO₂**", "**Crackles climbing** from the bases", "BP often **high** at first"] }, { h: "What to do first", c: "accent2", b: ["**Upright, legs down**", "**Oxygen** to keep SpO₂ **92% or higher**", "**Call for help;** CPAP or BiPAP if no better", "**IV diuretic** as ordered", "**Stay** with the client"] }], dot: true },
    { box: "safety", h: "A low blood pressure is more dangerous", b: "It suggests **cardiogenic shock:** the heart cannot perfuse the organs." }], src: "Source: Canadian Cardiovascular Society (2021), for the oxygen target.",
    n: `Acute decompensated heart failure, ADHF, is a rapid onset or worsening that needs urgent care. Common triggers: extra sodium or fluid; missed or stopped medications; NSAIDs and corticosteroids; new or fast atrial fibrillation; ischemia; infection, fever or anemia; uncontrolled hypertension or worsening kidney function.

Legs down pools blood in the legs and lowers the volume returning to the heart. CPAP and BiPAP are non-invasive ventilation: air under pressure pushes fluid back out of the alveoli.

Check the respiratory rate, work of breathing, SpO₂, lungs, BP, heart rate and rhythm, mental status, skin and urine output. Expect a 12-lead ECG, chest radiograph and blood work. Weigh the client once they are stable enough to be weighed safely. A pulse oximeter can read falsely high in a client with darker skin, so judge the SpO₂ together with the respiratory rate and the work of breathing. Find out why the client decompensated.` });
  S({ dark: true, k: "Mr. Castonguay · his results", t: "Which problem comes first?", max: 21, body: [
    { table: [["Result", "Value", "Reference"], ["**PaCO₂ / pH**", "**48** mmHg / **7.33**", "35–45 / 7.35–7.45"], ["**PaO₂**", "**58** mmHg", "80–100"], ["**Potassium**", "**5.3** mmol/L", "3.5–5.1"], ["**Creatinine**", "**156** µmol/L (baseline 128)", "50–110"], ["**Troponin T**", "**22,** then 23 ng/L", "below 14"]], w: [3.4, 4.8, 3.6], less: 0 },
    { box: "ask", b: "He is breathing 30 times a minute. Which result worries you most, and why?" }],
    n: `Also: NT-proBNP 7,420 ng/L; sodium 131; hemoglobin 126 g/L; bicarbonate 25, normal; fluid in the lungs on the radiograph; no new ST changes. The blood gas was drawn on room air.

Answer (chapter question 4). Breathing comes first: low PaO₂, high PaCO₂ and crackles show that fluid in the alveoli is blocking gas exchange. The potassium is above the range but below the red-flag level of 5.5. The troponin is slightly raised and steady. The creatinine needs follow-up but does not threaten his life in the next few minutes.

Going Deeper, RN required and PN optional (question 3): a rising PaCO₂ in a client who is breathing fast suggests the client is tiring and needs ventilatory support.` });
  S({ k: "18.3 Medications and monitoring", t: "After the IV diuretic, measure the response", max: 21, body: [
    { cards: [{ h: "Furosemide IV", c: "accent3", b: ["Judge by **urine,** lungs, SpO₂, next weight", "**Low potassium** can trigger dysrhythmias: report it"] }, { h: "Nitroglycerin", c: "accent2", b: ["Only if systolic BP is **above 100**", "BP before **each** dose", "Light-headed or BP falls: **no more,** report"] }, { h: "Prevent a fall", c: "accent5", b: ["Offer the toilet at **regular times**", "**Call bell** in reach; sit first", "BP **lying and standing**"] }], dot: true },
    { box: "key", h: "How often", b: "Vital signs, SpO₂ and lungs at least every **1 to 4 hours** in the acute phase. Electrolytes and creatinine at least **daily**." }], src: "Source: Canadian Cardiovascular Society (2021), for nitroglycerin.",
    n: `Furosemide [loop diuretic]: the usual first dose is 20 to 80 mg IV. Strict intake and output; an indwelling catheter only when output cannot be measured accurately another way. Daily weight before breakfast. Replace potassium and magnesium as ordered.

Nitroglycerin [nitrate vasodilator] is added when the response to the diuretic is not enough. Before the first dose, ask whether the client takes a phosphodiesterase-5 inhibitor such as sildenafil. If so, do not give nitroglycerin and tell the prescriber: the two together can cause a life-threatening fall in blood pressure.

Beta-blockers are generally continued unless the client is in shock or has severe low output.

Practice, chapter question 15: furosemide 60 mg from 10 mg/mL is 6 mL. Give a dose of this size slowly, over 1 to 2 minutes (Marcan Pharmaceuticals Inc., 2024).

Advanced, optional for PN students: IV nitroglycerin runs on a pump and is titrated in small steps, as prescribed, with continuous BP and heart rate monitoring. Clients with low BP and poor perfusion are cared for in critical care, where inotropes or vasopressors are used. Question 16 is an RN-level pump calculation.

Before this slide, ask chapter question 13.` });
  S({ k: "18.3 Red flags", t: "When to call, and whom", max: 19, big: true, body: [
    { table: [["Red flag", "What to do"], ["Breathing rate staying **above about 28 to 30,** cannot speak in sentences", "**Rapid response.** Upright, oxygen, prepare for a mask"], ["SpO₂ **below 92% despite oxygen**", "Increase oxygen per protocol; provider **immediately**"], ["**Pink, frothy** sputum", "**Rapid response**"], ["Systolic **below about 90,** cool, confused, little urine", "**Rapid response. No vasodilators**"], ["**New chest pain** or ECG change", "ECG **within minutes;** provider immediately"], ["New **irregular** rhythm, or heart rate **above about 120**", "ECG, cardiac monitor, notify provider"], ["Potassium **above 5.5 or below 3.0;** creatinine rising fast", "Notify promptly, monitor. High: **hold potassium-raising drugs**"], ["**Fainting,** or an ICD shock", "Assess immediately; notify provider"]], w: [6, 6.2], less: 0 }], src: "From Table 18.8 of the chapter.",
    n: `Provider here means the most responsible provider, MRP. The first row also includes use of accessory muscles, and the mask is non-invasive ventilation, CPAP or BiPAP. Little urine is below 0.5 mL/kg/h; prepare for transfer to critical care. Hold potassium-raising drugs until you have orders. Repeated shocks or fainting need emergency assessment.

Exact numbers vary by organization. Follow your agency's early warning score and rapid response criteria.` });
  S({ dark: true, k: "Mr. Castonguay · five minutes after his second nitroglycerin", t: "He says he feels light-headed", max: 22, body: [
    { vit: [["BP on arrival", "164/96"], ["BP now", "92/58", "", "bad"], ["Order", "0.4 mg", "every 5 min, up to 3"], ["Condition", "> 100", "systolic BP"]] },
    { p: "An **RPN** is caring for him with an **RN**. He has had two of three possible doses." },
    { box: "ask", b: "What does the RPN do first? Should the head of the bed go down?" }],
    n: `Answer (chapter question 6): withhold further nitroglycerin and consult the RN right away. The condition in the order is no longer met. This is an unexpected change that makes him less predictable. Do not lay him flat: that increases venous return and worsens his pulmonary edema.

His other orders: furosemide 80 mg IV now, BiPAP if his breathing does not improve, hold this morning's spironolactone, repeat electrolytes in 6 hours, continuous cardiac monitoring, strict intake and output, daily weight. Then try question 5.` });
  S({ dark: true, k: "Mr. Castonguay · flow sheet", t: "Is the treatment working?", max: 20, body: [
    { table: [["", "Breathing", "Fluid", "Potassium"], ["**Day 1, 0900**", "RR 30, **86%** on room air", "Up 3.2 kg at home", "**5.3**"], ["**Day 1, 1500**", "RR 22, **94%** on 3 L/min; crackles at the bases", "Urine **1,900 mL**", "4.4"], ["**Day 2, 0600**", "RR 20, **95%** on 2 L/min", "**Down 1.6 kg**", "**3.4**"], ["**Day 4, 0600**", "RR 18, **95%** on room air", "0.5 kg above dry weight", "4.2"]], w: [2.2, 4.6, 3.2, 1.8], less: 0 },
    { box: "ask", b: "Which findings show improvement? Which one is a harm of the treatment? What must happen before he goes home?" }],
    n: `Potassium reference 3.5 to 5.1 mmol/L. Urine output is for the 6 hours after the furosemide. Weights: 90.2 kg at 1100 on day 1, his first hospital weight; 88.6 kg on day 2; 88.0 kg on day 4. His dry weight is 87.5 kg.

Answer (chapter question 7): urine output, breathing, crackles limited to the bases and weight loss show improvement. The potassium of 3.4 on day 2 is an adverse effect of the diuresis; it was replaced as ordered. Spironolactone was restarted on day 4.

Before discharge: he is close to his dry weight, his medications have been restarted, potassium and creatinine are acceptable, and the trigger has been dealt with. He and his wife show how they will weigh daily, limit sodium and use the action plan. An early follow-up visit is booked.` });
  S({ k: "18.3 Scope in practice", t: "Who cares for this client?", max: 21, body: [
    { cards: [{ h: "RPN independent care", c: "accent5", b: ["**Stable chronic** heart failure, **predictable** outcomes", "Weight, vital signs, potassium and oxygen needs are **steady**", "Established oral medications"] }, { h: "RN, or close RPN–RN collaboration", c: "accent3", b: ["ADHF in the **first 24 to 48 hours**", "Infusions, non-invasive ventilation", "Diagnosis still **unclear**"] }], dot: true },
    { box: "scope", h: "RPNs consult the RN or provider promptly for", b: "More **oxygen,** faster breathing, crackles **higher**; falling **BP** or **urine**; new rhythm or **confusion**; **chest pain**; potassium or creatinine out of range; up **more than 2 kg in 2 days**" }], src: "From the Scope in Practice box in section 18.3. See also College of Nurses of Ontario (2026b).",
    n: `Also consult for an SpO₂ below target, symptomatic hypotension, or a change in heart rate. Falling urine output counts even when the client is receiving diuretics. Infusions means IV diuretics with fast-changing electrolytes, or a nitroglycerin or inotrope infusion.

Before you perform an activity, check your authority, your competence and the context. As complexity, unpredictability and risk increase, so does the need for RN involvement. Recognizing the change and consulting early is itself a core competency.` });
  S({ k: "18.3 Practice story · SBAR", t: "“Her weight told me before her lungs did”", max: 20, big: true, body: [
    { table: [["SBAR", "What the RPN said"], ["Situation", "“I'm calling about Mrs. B., 78, in room 12, with cellulitis and HFrEF. She has signs of increasing fluid overload.”"], ["Background", "“Her LVEF is 30%. She has normal saline … running at 100 mL/h … and last night's furosemide 40 mg PO was held for a systolic BP of 94.”"], ["Assessment", "“Her weight is up 1.8 kg overnight. She has new crackles at both bases and new orthopnea, and her SpO₂ is 93% on room air, down from 97%. …”"], ["Recommendation", "“Could you assess her and review her IV fluid and diuretic? …”"]], w: [2.6, 9.2], less: 0 },
    { box: "ask", b: "Which cues made this client less predictable? What would have changed if her systolic BP had been 84 mmHg?" }], src: "From the Practice Story in section 18.3.",
    n: `It was 0500. The RN colleague assessed her with the RPN. The assessment went on: "BP is now 112/70, HR 96, RR 22. I think she is becoming fluid overloaded." The recommendation: "I will recheck her vital signs and SpO₂ every hour and call if her breathing gets worse." The MRP stopped the IV fluid and ordered IV furosemide.

Points to listen for: the weight, the extra pillow, new crackles, and the falling SpO₂. A systolic BP of 84 is below about 90: a red flag for low output or cardiogenic shock. Call the rapid response team, do not give vasodilators, and prepare for transfer to critical care. Check for cool, mottled skin, confusion and low urine output.` });

  d.part("Valves and rheumatic fever");
  S({ k: "18.4 Valve disease", t: "Will not open, or will not close", split: .44, max: 22, left: [
    { cards: [{ h: "Stenosis: will not open", c: "accent3", b: ["Blocks **forward** flow", "The chamber behind **thickens**"] }, { h: "Regurgitation: will not close", c: "accent4", b: ["Blood **leaks backward**", "The chamber **stretches**"] }], cols: 1, dot: true },
    { box: "safety", b: "A valve that fails **suddenly** causes **pulmonary edema or shock**." }], right: [{ fig: "f6" }], src: "From section 18.4 of the chapter.",
    n: `The left-sided valves, mitral and aortic, are affected far more often, because they work against higher pressures. Common causes: calcium build-up on the aortic valve with age, degeneration of the mitral valve, rheumatic heart disease and endocarditis.

The turbulent flow makes a sound called a murmur. The heart adapts for years, then heart failure and often atrial fibrillation follow.

Going Deeper, RN required and PN optional: the murmurs of aortic stenosis and mitral regurgitation are systolic; those of aortic regurgitation and mitral stenosis are diastolic. A new diastolic murmur is abnormal.` });
  S({ k: "18.4 What you will see", t: "Exertion often brings out the symptoms", max: 21, body: [
    { table: [["Valve problem", "What you will see"], ["**Aortic stenosis**", "**Chest pain, fainting, breathlessness on exertion**. Often none for years"], ["**Aortic regurgitation**", "Breathless on exertion, palpitations, **bounding pulses**"], ["**Mitral stenosis**", "Breathless, tired. Atrial fibrillation, **clots and stroke**"], ["**Mitral regurgitation**", "Tired, breathless on exertion, atrial fibrillation"]], w: [3.6, 8.4], less: 0 },
    { box: "safety", h: "Severe aortic stenosis", b: "**Nitroglycerin** or a **large diuretic dose** can cause a **severe fall in BP**. Monitor closely; report hypotension." }], src: "From Table 18.9 and section 18.4 of the chapter.",
    n: `Aortic regurgitation also gives a wide pulse pressure. Mitral stenosis is almost always from rheumatic heart disease. Sudden mitral regurgitation causes pulmonary edema.

In aortic stenosis, chest pain, fainting or breathlessness on exertion are red flags: once they appear, the outlook worsens quickly without valve replacement. For any client, escalate a new murmur or sudden breathlessness.

The main test is an echocardiogram. For a transesophageal echocardiogram keep the client NPO beforehand as directed; afterward give nothing by mouth until the gag reflex returns.

Medications cannot fix a valve; the treatment is repair or replacement. After a valve procedure check the access site and the pulses beyond it, the rhythm (a new heart block can occur), bleeding, signs of stroke, urine output and kidney function.

Before this slide, ask chapter question 17.` });
  S({ k: "18.4 Clinical safety", t: "Mechanical valve: warfarin for life", max: 21, body: [
    { cards: [{ h: "Keep it safe", c: "accent3", b: ["**INR before each dose,** against the client's **own target**", "**Never** a direct oral anticoagulant: **question the order**", "Held for a procedure? Confirm the **written bridging plan**"] }, { h: "Emergency: possible clot", c: "accent2", b: ["New **breathlessness**", "Valve **click** changed or lost; new murmur", "Signs of **stroke**", "**Cold, painful limb**"] }], dot: true },
    { box: "teach", b: "Keep **green leafy vegetables** about the same each week. **Brush, floss,** see a dentist. Ask your pharmacist before any **new medicine or supplement**." }], src: "Source: Otto et al. (2021), for INR targets.",
    n: `Warfarin [vitamin K antagonist anticoagulant]. The INR target is usually 2.5 for a mechanical aortic valve, and 3.0 for a mechanical mitral valve or when the client has other risk factors for clots. A direct oral anticoagulant is, for example, apixaban [factor Xa inhibitor].

Teach the client to call 911 for sudden weakness on one side, trouble speaking, severe chest pain or severe shortness of breath. Teach the client to tell the dentist about the artificial valve before every visit, because an antibiotic is needed before some dental procedures.

Report an INR outside the target, and bleeding, black stools or blood in the urine. Many antibiotics, amiodarone and ASA interact with warfarin. Bridging uses heparin or enoxaparin.

A tissue valve usually needs no lifelong anticoagulant but wears out over the years. TAVI places a tissue valve through a catheter.

Before this slide, ask chapter question 18: the INR is 1.8, the target 3.0, and the dose is due.` });
  S({ k: "18.5 Acute rheumatic fever", t: "Two to four weeks after a sore throat", max: 21, body: [
    { cards: [{ h: "Suspect it", c: "accent4", b: ["**Fever**", "Swollen joints; pain **moves** joint to joint", "**New murmur** or signs of heart failure"] }, { h: "Penicillin", c: "accent3", b: ["Given even if the **swab is negative**", "Then **long-term,** to prevent another episode", "Benzathine penicillin G: **IM only, never IV**", "**Allergies** first; watch for **anaphylaxis**"] }], dot: true },
    { box: "safety", h: "Notify the provider promptly", b: "Moving joint pain or fever after a sore throat, **with** a new murmur, heart failure signs, chest pain or a **heart rate faster than the fever explains**" }], src: "Source: Gewitz et al. (2015), for the diagnosis.",
    n: `It follows an untreated or partly treated group A streptococcal infection and mainly affects children aged 5 to 15. Rheumatic heart disease is the permanent valve damage, most often mitral. Each new episode adds damage, so helping the client stay on schedule is the most important nursing goal.

Less often the child has jerky movements they cannot control (Sydenham chorea) or a rash. There is no single test: a throat swab, antistreptolysin O titre, CRP, ECG and echocardiogram, with the Jones criteria. Limit exertion while the heart is inflamed. For joint pain give the prescribed anti-inflammatory, naproxen [NSAID] or ASA [salicylate; anti-inflammatory], and keep the child safe during chorea. ASA is avoided in children with a viral illness unless a specialist directs it.

Penicillin V [penicillin antibiotic]; benzathine penicillin G [long-acting penicillin antibiotic]. Long-term prevention is an intramuscular injection of benzathine penicillin G every 4 weeks (every 3 weeks in some high-risk situations) or daily oral penicillin. With lasting valve damage, prevention continues for 10 years after the last episode or until age 40, whichever is longer, and sometimes for life (Armstrong, 2010).

Known rheumatic heart disease with new breathlessness, palpitations, an irregular pulse, coughing up blood or signs of stroke needs urgent assessment. A client with it needs specialist review before and during pregnancy.

Then try chapter questions 26 and 34.` });
  S({ k: "18.5 Canadian context", t: "A preventable disease of housing and access", max: 22, body: [
    { p: "In remote First Nations communities in northwestern Ontario, the rate of rheumatic fever was **about 75 times** the estimated rate for Canada as a whole." },
    { box: "canada", h: "Not individual choices", b: "Overcrowded housing and gaps in drug coverage and follow-up are the results of **colonial policies** and long **underinvestment**." },
    { box: "ask", h: "Discuss", b: "Thomas, 11, is in hospital far from home. His mother says, “Everyone here thinks I should have brought him in sooner. …” What do you say?" }], src: "Source: Gordon et al. (2015).",
    n: `His mother goes on: "And I can't stay away from my other kids for weeks." This is chapter question 28. Points to listen for: challenge assumptions that blame families, respect the wish for care close to home, and work with community health representatives, Indigenous patient navigators and the family.

Also: think of rheumatic fever in a child or young adult from a high-risk community who has joint pain, fever or a new murmur, and coordinate the long-term antibiotic between the hospital, the nursing station and the community. Advocate when coverage gaps threaten it.` });

  d.part("Infective endocarditis");
  S({ dark: true, k: "Kayla Moreau · Case 2, emergency department", t: "Six days of fever and a new murmur", max: 22, body: [
    { vit: [["Temperature", "39.3 °C", "", "bad"], ["Heart rate", "118", "", "bad"], ["Blood pressure", "102/60"], ["SpO₂", "92%", "room air", "bad"], ["Lactate", "2.8", "0.5–2.5 mmol/L", "bad"]] },
    { p: "Kayla, 29, injects hydromorphone. She has a cough and **sharp chest pain when she breathes in**. There is a small **abscess** on her left forearm and small round opacities in **both lungs**." },
    { box: "ask", b: "What do you suspect? Three blood culture sets and vancomycin are ordered. Which comes first?" }],
    n: `RR 26. She sometimes shares equipment when supplies run out, and has been staying with friends since losing her apartment. The new systolic murmur is at the left lower sternal border. WBC 17.6, CRP 162, hemoglobin 104, creatinine 84.

Answers (chapter questions 20 and 21): right-sided infective endocarditis, with emboli to the lungs. Draw the three sets from separate venipuncture sites, then start vancomycin [glycopeptide antibiotic] without delay.` });
  S({ k: "18.6 What you will see", t: "Infected clumps on the valve break off", split: .56, max: 20, left: [
    { table: [["Cue", "Why"], ["**Fever,** chills, night sweats", "Bacteria in the blood"], ["**New murmur,** crackles", "The valve is destroyed and leaks"], ["Pain on **breathing in,** blood in sputum", "Emboli to the **lungs**"], ["Weakness, speech change, severe headache", "Embolus or bleed in the **brain**"], ["Flank pain, blood in urine", "Emboli to **kidney or spleen**"]], w: [3.8, 3.4], less: 0 },
    { box: "safety", b: "Older adult, or already on antibiotics? Fever can be **mild or absent**." }], right: [{ fig: "f8" }], src: "From Table 18.10 of the chapter.",
    n: `The picture shows Janeway lesions: painless, flat red spots on the palms and soles. On darker skin they can look purple, grey or darker than the skin nearby instead of red. Osler's nodes are tender bumps on the pads of the fingers and toes. Look also for splinter hemorrhages under the nails and petechiae inside the eyelids. Inspect the hands, feet, nails and eyes, and document.

At risk: an artificial valve, previous endocarditis, valve or congenital heart disease, injecting drugs, poor oral health, long-term IV lines or hemodialysis access. Right-sided endocarditis sends emboli to the lungs; left-sided sends them to the brain, spleen, kidneys and limbs. Without treatment it is almost always fatal.

For sudden weakness, a change in speech, confusion or a severe headache, activate the stroke protocol immediately. Report a new murmur or signs of heart failure immediately.` });
  S({ k: "18.6 What to do first", t: "Cultures first, then weeks of antibiotics", max: 21, body: [
    { cards: [{ h: "Before the first dose", c: "accent3", b: ["At least **three sets,** each from a **separate site**", "Signs of **sepsis:** draw quickly, do not delay antibiotics"] }, { h: "Four to six weeks IV", c: "accent5", b: ["**Every** dose on schedule", "**Vancomycin:** infuse slowly; check creatinine, **hearing**"] }, { h: "Rapid response", c: "accent2", b: ["**Sepsis** or septic shock", "New or worse **breathlessness** with crackles", "New **neurological** deficit", "New **heart block** or slow rate"] }], dot: true },
    { box: "key", h: "Notify the provider promptly", b: "**Fever or positive cultures** after several days of antibiotics, a new murmur, new emboli, less urine, or **thoughts of leaving**" }], src: "Source: Baddour et al. (2015), for cultures and length of treatment.",
    n: `Also notify for a rising creatinine and for signs of antibiotic toxicity.

Antibiotics given first can stop the bacteria from growing in the culture, so the organism is never identified. Four to six weeks is usual, because the bacteria are sheltered inside the vegetation, a clump of platelets and fibrin. When results are known the antibiotic is matched, for example cefazolin [first-generation cephalosporin] or cloxacillin [penicillinase-resistant penicillin]: confirm the allergy history and monitor for rash, diarrhea and C. difficile.

The vancomycin dose is guided by serum levels. A fast infusion can cause flushing and low BP. Anticoagulants are not used to treat endocarditis, and they raise the risk of bleeding in the brain: if the client already takes one, ask before giving it. Surgery is considered for heart failure from valve damage, infection that antibiotics cannot control, and large vegetations causing emboli.

An antibiotic before certain dental procedures is only for clients at the highest risk, such as an artificial valve or previous endocarditis; good oral health matters more (Wilson et al., 2021).

RN level: chapter questions 24 and 25 return to Kayla on day 5.` });
  S({ dark: true, k: "Kayla Moreau · day 2", t: "“I can't do this. I'm leaving.”", max: 22, body: [
    { p: "She is **restless, sweating and yawning,** with a runny nose and stomach cramps. Her last use was **20 hours ago**. She needs weeks of IV cefazolin." },
    { box: "ask", h: "Discuss in pairs", b: "What is happening to her? Write the first two sentences you would say. Then read them aloud." }],
    n: `Chapter question 23. Points to listen for: these are symptoms of opioid withdrawal, a common and treatable reason people leave hospital before treatment is complete. Name it without judgment and offer prompt treatment of withdrawal and pain, including opioid agonist therapy through addiction medicine. Threats, security or frightening her do not help. A capable client cannot be detained, and clients can always return.

All three culture sets grew methicillin-susceptible Staphylococcus aureus, and the echocardiogram showed a 1.6 cm vegetation on the tricuspid valve. She has a PICC; for its teaching see question 22.` });
  S({ k: "18.6 Harm reduction", t: "Care that helps clients finish treatment", max: 22, body: [
    { cards: [{ h: "In hospital", c: "accent5", b: ["“**A person who** injects drugs”; no moralizing", "Treat **withdrawal and pain early**", "Involve **addiction medicine** and social work"] }, { h: "Teach", c: "accent3", b: ["**New, sterile** equipment every time", "Do **not use alone;** carry **naloxone**", "Keep the IV line **clean and dry**"] }], dot: true },
    { box: "safety", h: "Go to emergency for", b: "**Fever,** chills, new shortness of breath, **chest pain,** sudden weakness, trouble speaking or a **severe headache**" }], src: "From section 18.6 of the chapter. On the rise in Ontario: Weir et al. (2019).",
    n: `Endocarditis related to injection drug use has risen sharply in Ontario. Many people leave before treatment is finished, usually because of untreated withdrawal, uncontrolled pain or feeling judged.

Opioid agonist therapy: methadone [opioid agonist] or buprenorphine-naloxone [partial opioid agonist with opioid antagonist]. Offer harm-reduction supplies, a naloxone [opioid antagonist] kit and information about local harm-reduction services, such as supervised consumption services where they are available.

Plan home or outpatient IV therapy with the client; do not assume what they can manage. Also teach: finish every dose, never use the line to inject anything else, and tell us right away if the site becomes red, swollen or painful.` });

  d.part("Heart muscle and pericardium");
  S({ k: "18.7 Heart muscle disease", t: "Inflamed, stretched, thick or stiff", max: 20, body: [
    { table: [["", "What is wrong", "What it means for care"], ["**Myocarditis**", "Inflamed, often after a **virus**", "**Continuous monitoring;** no strenuous exercise"], ["**Dilated**", "Enlarged, thin, weak", "Care as for **HFrEF**"], ["**Hypertrophic**", "Thick, inherited; can **block outflow**", "Fainting on exertion, **sudden death**. Screen relatives"], ["**Restrictive**", "Stiff, cannot fill", "**Careful** diuretics"]], w: [2.4, 4.4, 5.2], less: 0 },
    { box: "safety", h: "Hypertrophic with obstruction: low BP or dehydrated", b: "Low BP is treated **first with fluid**. Clarify any order for a **diuretic or vasodilator**." }], src: "From Table 18.11 of the chapter. On fluid first: Ommen et al. (2024).",
    n: `Myocarditis: chest pain, breathlessness, fatigue, palpitations, fainting; raised troponin. An important cause of sudden cardiac death in young people. Hospital admission is recommended. Know where the defibrillator is. Report fainting, palpitations or a new rhythm immediately. Strenuous exercise and competitive sport are restricted at first for about one month, then according to recovery (Schulz-Menger et al., 2025). Myocarditis is a rare side effect of mRNA COVID-19 vaccines, and the benefits of vaccination outweigh this risk (Office of the Chief Science Advisor of Canada, 2021).

In obstructive HCM, anything that makes the left ventricle smaller makes the blockage worse: dehydration, vasodilators, large diuretic doses, hard straining. A fast atrial fibrillation needs prompt treatment.

Late in pregnancy or in the months after delivery, breathlessness and edema can be peripartum cardiomyopathy. Listen carefully and report.

Before this slide, ask chapter question 36. RN level: question 33.` });
  S({ k: "18.8 Acute pericarditis", t: "Chest pain that eases on leaning forward", max: 21, body: [
    { cards: [{ h: "What you will see", c: "accent3", b: ["**Sharp;** worse lying flat, breathing deeply or coughing", "Scratchy **friction rub,** may come and go", "ST elevation in **many leads at once**"] }, { h: "Medications", c: "accent5", b: ["High-dose **ASA or an NSAID:** with food", "**Colchicine:** about 3 months for a first episode, even after the pain goes", "Severe **diarrhea,** muscle pain or weakness: **report**"] }], dot: true },
    { box: "safety", h: "Any chest pain", b: "**12-lead ECG promptly.** A **raised troponin** suggests the heart muscle is inflamed too: **report it**." }], src: "Sources: Cremer et al. (2024); Schulz-Menger et al. (2025).",
    n: `Most cases follow a viral illness or have no known cause. In a myocardial infarction, the ST change follows the territory of one coronary artery.

ASA [salicylate; anti-inflammatory], ibuprofen [NSAID], colchicine [antigout anti-inflammatory]. Give stomach protection as ordered; use with caution in heart failure and kidney disease; report bleeding or a rising creatinine. Older adults and clients with kidney impairment need lower colchicine doses; check for interacting drugs such as clarithromycin. Colchicine continues longer if the pericarditis returns, as prescribed.

Clients are admitted for a fever, a large effusion, signs of tamponade, a raised troponin, no response to treatment, a weak immune system, or an anticoagulant. No hard exercise or competitive sport until the provider says it is safe. Go to emergency or call 911 if more short of breath, faint or light-headed, or if the pain becomes severe or changes.

Before this slide, ask chapter question 29. After it, try question 30.` });
  S({ k: "18.8 Cardiac tamponade", t: "The heart is squeezed and cannot fill", split: .58, max: 20, left: [
    { cards: [{ h: "Look for", c: "accent4", b: ["**Low BP**", "**Distended neck veins**", "**Muffled** heart sounds", "Fast heart rate, breathlessness, a feeling of doom"] }, { h: "Do", c: "accent2", b: ["**Call for help immediately**", "**Stay;** monitor", "Prepare for **drainage**", "**No diuretics, no vasodilators**"] }], dot: true },
    { box: "safety", h: "After heart surgery", b: "Chest tube drainage **suddenly drops** while the client gets **worse:** check the tube per protocol, **escalate immediately**." }], right: [{ fig: "f10" }], src: "Source: Stashko and Meer (2023), for the three classic signs.",
    n: `Often not all three signs are present, so look for the wider pattern: also cool skin, falling urine output and confusion. How fast the fluid collects matters more than how much there is. Tamponade can kill within minutes.

Distended neck veins with low BP are not fluid overload here. Removing fluid can cause cardiac arrest. IV fluid may be ordered for a short time while drainage is arranged. If there is no pulse but the monitor shows a rhythm, start CPR and tell the team that tamponade is possible. The treatment is pericardiocentesis, or surgery after heart surgery or when the blood has clotted. Afterward watch for tamponade returning, a pneumothorax or bleeding.

After heart surgery report a rising central venous pressure with a falling BP immediately. Clients on anticoagulants who have pericarditis are at higher risk: report new chest pain or a falling BP promptly.

Going Deeper, RN required and PN optional: pulsus paradoxus is a fall in systolic BP of more than 10 mmHg during a normal breath in.

Before this slide, ask chapter question 31. RN level: question 32.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: in pairs, name the four pillars and one reason to hold each. Then say why a diuretic helps in pulmonary edema and harms in tamponade.

For next time: Case 1 and Case 2 online, and the practice questions for sections 18.1 to 18.8.`);
  d.closing(["Armstrong", "Baddour", "Canadian Cardiovascular Society", "College of Nurses of Ontario. (2026a)", "College of Nurses of Ontario. (2026b)", "Cremer", "Gewitz", "Goguen", "Gordon", "Heart and Stroke Foundation of Canada. (n.d.-a)", "Marcan", "McDonald", "Office of the Chief", "Ommen", "Otto", "Royal College", "Schulz-Menger", "Stashko", "Weir", "Wilson"]);
};
