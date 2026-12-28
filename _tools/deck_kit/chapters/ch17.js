// Chapter 17. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch17_.*\.pptx$/.test(f));
exports.caps = {
  f3: "Myocardial infarction.",
  f1: "The main coronary arteries. Focus on three names: LAD, circumflex (Cx) and RCA.",
  f2: "Plaque in a coronary artery.",
  f4: "Placement of the chest electrodes V1 to V6.",
  f6: "Anterior STEMI. Orange boxes mark ST elevation; blue boxes mark ST depression on the opposite side of the heart.",
  f7: "Inferior STEMI: leads II, III and aVF sit slightly above the baseline. The changes can be subtle.",
  f8: "A stent in a coronary artery." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f3", topics: ["Angina: stable, or not any more?", "Heart attack: the first 10 minutes", "Opening the artery, and what can go wrong", "Leg arteries, the aorta and leg veins"],
    n: `Welcome to Chapter 17. The heart muscle depends on a few small arteries on its surface. Coronary artery disease is the slow narrowing of those arteries, most often by fatty plaque. Its sudden form, acute coronary syndrome, is one of the most time-sensitive emergencies you will meet.

In the picture, look at the heart on the left: a coronary artery narrowed by plaque, in the circular inset, leads to a grey area of damaged muscle on the surface of the heart. The two cutaway views show the inside of the heart.

We follow Gerald Fontaine, 64, who lives two and a half hours from the nearest hospital that performs PCI, and Margaret Kowalczyk, 71, who has no chest pain at all.

Timing for two hours: angina, about 30 minutes; recognizing and treating acute coronary syndrome, about 45; complications and going home, about 25; peripheral vascular disease, about 20.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Tell **stable angina** from an **acute coronary syndrome**", "Record a **12-lead ECG in 10 minutes;** see ST elevation", "Give and hold **cardiac medications** safely", "Catch **complications** early; use SBAR", "Teach and communicate in a **culturally safe** way", "Recognize threats to **limb or life** in vascular disease"], cols: 2 }],
    n: `The chapter's outcomes also ask you to link oxygen supply and demand to what you see, recognize presentations without chest pain, handle high-alert medications and dose calculations, report near misses, identify when an RPN must consult an RN, assign and supervise care safely, and teach leg and foot care.

Start with the eight must-know sentences in the Summary.

Going Deeper boxes are required for RN students and optional for PN students. Advanced boxes are optional for PN students.` });
  S({ dark: true, k: "Mr. Fontaine · Case 1, community emergency department, 0610", t: "“A tractor is parked on my chest”", max: 22, body: [
    { vit: [["Pain", "8/10", "", "bad"], ["Blood pressure", "96/58", "", "bad"], ["Heart rate", "48", "", "bad"], ["Resp. rate", "22", "", "bad"], ["SpO₂", "95%", "room air"]] },
    { p: "Gerald Fontaine, 64, farmer. It began at **0520** while he split wood, and **rest did not help**. It spreads to his **jaw and left shoulder**. He vomited once. He is pale and sweaty." },
    { box: "ask", b: "Is this a pulled muscle or his heart? Which cues tell you? What do you do first?" }],
    n: `His words: "It feels like a tractor is parked on my chest." His wife drove him in. Hypertension, dyslipidemia, 40 pack-years of smoking. Takes amlodipine [dihydropyridine calcium channel blocker]. No known allergies. Temperature 36.4 °C.

Answers (chapter questions 1 and 2). The cues for an acute coronary syndrome are discomfort that spreads to the jaw and shoulder and is not relieved by rest, with vomiting, pallor and sweating. First action: a 12-lead ECG within 10 minutes, shown to the most responsible provider immediately.

Do not give nitroglycerin yet. We will see why.` });

  d.part("Supply, demand and plaque");
  S({ k: "Introduction", t: "Three arteries do most of the work", split: .48, max: 22, left: [
    { table: [["Artery", "Supplies"], ["**LAD**", "**Front** wall of the left ventricle, most of the septum"], ["**Circumflex**", "**Side** wall"], ["**Right coronary (RCA)**", "Right ventricle, **bottom** wall in most people; usually the **SA and AV nodes**"]], w: [2, 3.6], less: 0 },
    { box: "key", h: "RCA blocked?", b: "Expect a **slow heart rate** and **heart block**." }], right: [{ fig: "f1" }], src: "From the introduction of the chapter.",
    n: `LAD is the left anterior descending artery. The smaller branches in the picture do not need to be memorized.

The left ventricle squeezes its own small vessels shut when it contracts, so it is fed mainly while it relaxes, in diastole. A low diastolic pressure pushes less blood into the coronary arteries, and tachycardia shortens diastole just when the heart works harder.

Come back to Mr. Fontaine: his heart rate is 48. Which artery might you suspect? Keep the answer for his ECG.` });
  S({ k: "Introduction", t: "Ischemia is supply losing to demand", max: 22, body: [
    { cards: [{ h: "Restore supply", c: "accent3", b: ["Help **reopen the artery**", "Correct **low oxygen** and **anemia**", "Support **blood pressure**"] }, { h: "Lower demand", c: "accent5", b: ["**Rest** and **pain relief**", "A **slower** heart rate", "Treat **fever** and **anxiety**"] }], dot: true },
    { cards: [{ h: "Angina", c: "accent4", b: ["Ischemia **without** permanent damage"] }, { h: "Myocardial infarction (MI)", c: "accent2", b: ["Heart muscle cells **die** after prolonged ischemia"] }], dot: false }], src: "Source: Thygesen et al. (2019), for the definition of infarction.",
    n: `Almost every nursing action for the heart either lowers demand or restores supply. Ask students to place each action they name in one column.

Heart muscle already takes most of the oxygen from its blood at rest, so it needs more flow to get more oxygen, and an artery narrowed by plaque cannot widen to deliver it.

Demand rises with a faster rate, a more forceful contraction (pain, fear, stimulant drugs) and a heavier load on the ventricle (high blood pressure or too much volume). Angina is chest discomfort, or an equivalent symptom.` });
  S({ k: "17.1 Atherosclerosis", t: "The plaque that tears may cause no symptoms", split: .54, max: 22, left: [
    { steps: ["The lining is **injured:** high BP, smoke, high glucose, high LDL", "**Fat moves in;** foam cells form", "A **cap** forms and the artery narrows", "The cap may **tear,** and a **clot** forms"] },
    { box: "key", h: "Stable or vulnerable?", b: "A **thick** cap rarely tears. A **thin** cap may cause no symptoms, yet it is the kind that tears." }], right: [{ fig: "f2" }], src: "From section 17.1 of the chapter.",
    n: `LDL is low-density lipoprotein cholesterol. The process begins decades before symptoms. A stable plaque may cause angina with exertion. Because a vulnerable plaque may cause no symptoms, a normal exercise test does not rule out a future heart attack.

Step 4 is how an acute coronary syndrome begins.` });
  S({ k: "17.1 Risk factors", t: "Risk is more than personal choices", max: 21, body: [
    { cards: [{ h: "Cannot change", c: "accent3", b: ["Age, male sex, **early** family history", "Inherited high cholesterol", "**South Asian** ancestry"] }, { h: "Can change", c: "accent5", b: ["**Tobacco,** hypertension, diabetes, high LDL", "Inactivity, diet, abdominal obesity"] }, { h: "Social conditions", c: "accent4", b: ["Low income, housing, shift work", "**Far** from cardiac care", "**Racism** and colonialism"] }], dot: true },
    { box: "canada", b: "From 1991 to 2001, cardiovascular death was **30% higher** in First Nations men and **76% higher** in First Nations women, at **every** level of income and education." }], src: "Source: Tjepkema et al. (2012), for the comparison with non-Indigenous people.",
    n: `Also: in women, risk rises after menopause; past preeclampsia or gestational diabetes; chronic kidney disease, heavy alcohol use and stimulant use.

Early family history: a first-degree male relative before 55 or female relative before 65 (Pearson et al., 2021).

This risk is linked to the lasting effects of colonial and racist policies, including food access and housing, not to individual choices alone (Anand et al., 2019). People of South Asian ancestry in Canada also carry more cardiovascular disease and diabetes (Rana et al., 2014).

A client who has experienced racism in care may delay seeking help. Respond to delay with respect, not blame. Advocate for escort travel, interpreters and discharge planning with community health nurses.

Prevention combines changes in health behaviours with medication (Jain et al., 2022). You help by measuring blood pressure accurately, supporting smoking cessation, screening for diabetes and dyslipidemia, and helping clients set realistic goals.

Discuss chapter question 32: a First Nations client waited three days to call because of how she was treated last time. What do you say?` });

  d.part("Angina");
  S({ k: "17.2 Stable angina", t: "Clients often do not call it “pain”", max: 22, body: [
    { cards: [{ h: "Classic angina", c: "accent3", b: ["**Pressure, tightness, heaviness** behind the breastbone", "Arm, neck, **jaw,** back or upper abdomen", "A few minutes; **eased by rest** or nitroglycerin"] }, { h: "Anginal equivalents", c: "accent4", b: ["**Breathless** on exertion", "Unusual **fatigue**", "**Nausea** or “indigestion”", "More common in **women, older adults, diabetes**"] }], dot: true },
    { box: "key", h: "Ask about discomfort, not only pain", b: "It does **not** change with breathing, position or pressing on the chest." }], src: "From section 17.2 of the chapter.",
    n: `Stable angina has a predictable pattern that has not changed recently. A predictable amount of exertion, emotional stress, cold or a heavy meal brings it on.

Why it hurts elsewhere: the heart's sensory nerves enter the spinal cord beside nerves from the chest wall, arm, neck and jaw. This is referred pain. In diabetes, nerve damage can blunt pain signals.

The resting ECG is often normal between episodes. An exercise stress test or coronary angiography looks for the narrowing. Blood tests: lipid profile, A1C, complete blood count and creatinine.` });
  S({ k: "17.2 When to escalate", t: "The day it stops being stable", split: .5, max: 22, left: [
    { box: "safety", h: "No longer stable if it is", b: ["**New**", "At **rest,** or **wakes** the client", "**More often,** longer, or with less activity", "**Not relieved** by rest and one nitroglycerin"], dot: true },
    { box: "key", b: "Treat it as **possible ACS**. **Notify the prescriber immediately.**" }], right: [
    { steps: ["**Stop** and rest", "Assess the discomfort; **vital signs**", "**12-lead ECG** within 10 minutes", "Ordered **nitroglycerin,** if safe", "Reassess pain and BP **after 5 minutes**"] }], src: "From section 17.2 of the chapter.",
    n: `ACS is acute coronary syndrome. Any one of the changes on the left is enough.

The right side is what you do first whenever a client reports chest discomfort.` });
  d.q("q11", { k: "17.2 Check your understanding", t: "Which client worries you?", why: [["A", "At rest and about 20 minutes: the predictable pattern is broken"], ["Not B", "Same trigger, same symptom, settles with rest: stable"], ["Not C", "Prompt relief with one dose fits stable angina"], ["Not D", "Heavy exertion brings it on, rest eases it: stable"]],
    na: `Unstable angina presents in three ways: at rest, new angina that limits ordinary activity, or a crescendo pattern. This client needs urgent assessment as possible ACS.` });
  S({ k: "17.2 Nitroglycerin", t: "Four checks before the spray", max: 22, body: [
    { cards: [{ h: "In hospital: check, then give", c: "accent2", b: ["Systolic BP **at least 90**", "No **sildenafil** in **24 hours**", "No **tadalafil** in **48 hours**", "No **right ventricular infarction**"] }, { h: "At home: teach", c: "accent5", b: ["**Stop and sit** or lie down", "**One dose** under the tongue. Do not swallow or inhale", "Worse, or not better in **5 minutes: 9-1-1**", "Do **not** drive yourself"] }], dot: true },
    { box: "meds", b: "Expect **headache and flushing**. Keep tablets in the **original glass bottle**." }], src: "Sources: Amsterdam et al. (2014), for the checks; HealthLink BC (2022), for calling 9-1-1.",
    n: `Nitroglycerin [nitrate vasodilator]. Sildenafil and tadalafil [phosphodiesterase-5 inhibitors]. Vardenafil [phosphodiesterase-5 inhibitor] must not be combined with nitroglycerin either (Sanofi-aventis Canada Inc., 2021b). Ask whether the client takes them and when the last dose was. Together with nitroglycerin they can drop the blood pressure dangerously.

Each spray gives 0.4 mg. Check BP before each dose and reassess pain and BP 5 minutes after each dose. In hospital, with an order and monitoring, the dose may be repeated twice, 5 to 10 minutes apart, for three doses in all.

Carry it, keep it away from heat and moisture, and replace it by the expiry date. Angina that comes more often, lasts longer, happens with less activity or wakes the client from sleep needs to be seen the same day.

Before this slide, ask chapter question 13. After it, try question 23: put the steps in order.` });
  S({ k: "17.2 Medications for angina", t: "What each one does, and when you hold it", max: 19, big: true, body: [
    { table: [["Medication", "Why", "Check, and when to hold"], ["**Metoprolol, bisoprolol**", "Slow the heart, lower demand", "**Hold and consult:** rate below 50–55 or systolic below 90–100, per order; heart block, heart failure or shock. **Never stop abruptly**"], ["**Long-acting nitrate, patch**", "Prevents episodes", "Daily **nitrate-free interval**; dizzy on standing"], ["**Amlodipine; diltiazem**", "Widen arteries", "BP, ankle swelling. Diltiazem: rate, heart block; **avoid in heart failure with a weak pump**"], ["**ASA**", "Stops platelets clumping", "GI bleeding, dark stools. Give **with food**"], ["**Atorvastatin**", "Lowers LDL, steadies plaque", "Report **unexplained muscle pain** or weakness"], ["**Ramipril**", "Lowers the heart's workload", "BP, **potassium, creatinine**. Dry cough. **Face or tongue swelling: report immediately**"]], w: [2.8, 3, 6.4], less: 0 }], src: "From Table 17.4 of the chapter.",
    n: `Classes: metoprolol, bisoprolol [beta-1 selective blocker]; isosorbide mononitrate [long-acting nitrate]; amlodipine [dihydropyridine calcium channel blocker]; diltiazem [non-dihydropyridine calcium channel blocker]; acetylsalicylic acid, ASA [antiplatelet]; atorvastatin, rosuvastatin [HMG-CoA reductase inhibitor (statin)]; ramipril, perindopril [ACE inhibitor].

Before a beta-blocker, also check for wheeze and signs of heart failure. Stopping it abruptly can cause rebound angina. For a patch, the nitrate-free interval can be patch off overnight.

Quick practice, chapter question 14: metoprolol 25 mg is due; hold if rate below 55 or systolic below 100. The client has a rate of 48 and BP 102/64, with no symptoms. Hold, document and notify: either parameter is enough. Then question 17: 25 mg from scored 50 mg tablets is half a tablet.` });

  d.part("Acute coronary syndromes");
  S({ k: "17.3 One disease, three levels", t: "How blocked is the artery?", max: 21, body: [
    { table: [["", "Unstable angina", "NSTEMI", "STEMI"], ["**ECG**", "Normal, or ST depression that **comes and goes**", "ST depression, T-wave inversion or **no change**", "**New, lasting ST elevation** in 2 or more neighbouring leads"], ["**Troponin**", "**No** rise", "**Rises, falls or both,** above the limit", "Rises, but **do not wait** for it"], ["**Artery**", "Partly blocked", "Partly, or fully for a short time", "**Completely** blocked"]], w: [1.6, 3.4, 3.4, 3.8], less: 0 },
    { box: "key", h: "Time is muscle", b: "Permanent injury begins after **about 20 minutes** of severe ischemia. Flow restored early saves the outer layers." }], src: "From Table 17.5 of the chapter. On timing: Thygesen et al. (2019).",
    n: `Two tests sort them: the 12-lead ECG and cardiac troponin, a protein that leaks into the blood when heart muscle cells are injured (Byrne et al., 2023). Unstable angina and NSTEMI are treated the same way early on. T-wave inversion can also come and go in unstable angina.

An MI is diagnosed when troponin rises and/or falls and there is also evidence of ischemia, such as symptoms or new ECG changes.

Triggers for a tear: early morning waking, heavy exertion, emotional stress or cold. Platelets clump and fibrin hardens the clot, which is why antiplatelets and anticoagulants are given.

Going Deeper, RN required and PN optional. Type 1 MI: a plaque tears and a clot forms. Type 2 MI: no new clot; supply falls or demand rises, for example in septic shock, severe anemia, rapid atrial fibrillation or hypoxemia. Treat the cause; antithrombotic medications may cause harm.` });
  S({ k: "17.3 What you will see", t: "Each cue has a cause and an action", max: 20, big: true, body: [
    { table: [["Cue", "Why", "What you do"], ["**Lasting pressure,** spreading", "Ischemic muscle", "Rate it. **ECG within 10 minutes.** Ordered ASA; nitroglycerin **if safe**"], ["**Sweating,** cool, pale or grey skin, anxious", "Stress response", "Check perfusion. **Stay with the client**"], ["**Nausea, vomiting**", "Vagus nerve", "Ordered antiemetic. Position to **prevent aspiration**"], ["**Breathless,** crackles, low SpO₂", "Left ventricle cannot empty", "Sit upright. Oxygen **only if SpO₂ below 90%**. Report"], ["**Slow pulse,** low BP", "RCA blocked: SA and AV nodes", "Monitor. **Right-sided leads.** Atropine and pacing available"], ["**New murmur**", "Valve support or septum damaged", "**Escalate urgently**"]], w: [3.2, 3.3, 5.7], less: 0 }], src: "From Table 17.6 of the chapter.",
    n: `Typical ACS is like angina but more severe: it lasts longer than 20 minutes, comes at rest, and is not relieved by rest or nitroglycerin. Atropine [anticholinergic].

Many clients present with breathlessness, fatigue, nausea, upper abdominal or back discomfort, or simply feeling unwell. Chest discomfort is still the most common symptom in both men and women (Heart and Stroke Foundation of Canada, n.d.-a).

Older adults: over 75, ACS often presents as breathlessness, sudden confusion, a fall, fainting or a decline in function. Bleeding risk is higher, so check weight and kidney function before clot-preventing medications.

Young adults: think about stimulant use, familial high cholesterol and a tear in a coronary artery wall. About 9 in 10 people with these tears are women, the average age is about 52, and only about 1 in 20 cases happen around pregnancy or childbirth (Saw et al., 2019). Beta-blockers are avoided in chest pain linked to cocaine.` });
  S({ dark: true, k: "Mrs. Kowalczyk · Case 2", t: "Two days of “indigestion,” no chest pain", max: 22, body: [
    { vit: [["Troponin, 0 h", "48", "less than 14 ng/L", "bad"], ["Troponin, 1 h", "79", "less than 14 ng/L", "bad"], ["Creatinine", "168", "50–110 µmol/L", "bad"], ["Blood pressure", "148/82"], ["SpO₂", "94%", "room air"]] },
    { p: "Margaret Kowalczyk, 71, has diabetes and chronic kidney disease. She is unusually **tired**, and **breathless on the stairs**. ECG: ST **depression** in V4 to V6, no ST elevation." },
    { box: "ask", b: "Which acute coronary syndrome is this? Her daughter asks, “How can that be when she never had chest pain?” What do you say?" }],
    n: `Type 2 diabetes for 20 years, chronic kidney disease, hypertension. Metformin [biguanide], empagliflozin [SGLT2 inhibitor], ramipril [ACE inhibitor], atorvastatin [statin]. HR 96, RR 22, temperature 36.8 °C, potassium 4.9, hemoglobin 124. The ECG also shows T-wave inversion.

Answers (chapter questions 18 and 20). NSTEMI: troponin is rising, with ischemic ECG changes and no ST elevation. Kidney disease can keep troponin steadily high, but hers is rising.

To the daughter: acknowledge how hard this is, without blame. Diabetes can dull heart pain, so tiredness, breathlessness or nausea may be the main signs.

The rule for every at-risk adult: record a 12-lead ECG within 10 minutes for any new, unexplained symptom between the nose and the navel, even without chest pain.` });
  S({ k: "17.4 Recording a 12-lead ECG", t: "Within 10 minutes, by feel, not by eye", split: .56, max: 22, left: [
    { table: [["Lead", "Where"], ["**V1, V2**", "**4th** space, right and left sternal border"], ["**V3**", "Midway between V2 and V4"], ["**V4**", "**5th** space, left midclavicular line"], ["**V5, V6**", "Level with V4: left anterior axillary, then left mid-axillary line"]], w: [1.5, 5.3], less: 0 },
    { box: "teach", h: "Label it", b: "**Time and symptoms:** “8/10 pain” or “pain-free.” Mark the sites for the repeat." }], right: [{ fig: "f4" }], src: "Source: Wong et al. (2019), for the 10-minute target.",
    n: `The Canadian target is an ECG recorded and read within 10 minutes of first medical contact.

An electrode one space too high or too low can create or hide ST changes.

For a right-sided ECG, place the chest electrodes in mirror image on the right side. V4R sits in the fifth intercostal space at the right midclavicular line. Label it clearly as right-sided.

Chapter question 27 asks for the V4 position. Ask it before this slide.` });
  S({ k: "17.4 Recognizing STEMI", t: "ST elevation: call for help at once", split: .44, max: 22, left: [
    { ul: ["The ST segment is normally **level with the baseline**", "**Depression** suggests ischemia", "**New elevation** in **two or more neighbouring leads** suggests a **blocked** artery"] },
    { box: "safety", b: "Clean tracing. Compare with the last one. **Call at once.** STEMI treatment does **not** wait for troponin." }], right: [{ fig: "f6" }], src: "Source: Thygesen et al. (2019), for ST elevation.",
    n: `Neighbouring, or contiguous, leads look at the same wall of the heart. The ST segment begins at the J point, where the QRS complex ends.

In the picture, orange boxes mark ST elevation in leads I, aVL and V1 to V5. Blue boxes mark ST depression in II, III and aVF.

ST elevation in leads II, III and aVF means the inferior (bottom) wall, usually supplied by the RCA; this is the pattern that calls for right-sided leads before nitroglycerin.

Pericarditis or a paced rhythm can also raise the ST segment; the prescriber tells them apart.

Going Deeper, RN required and PN optional: at least 1 mm of new elevation in two contiguous leads other than V2 and V3. In V2 and V3, at least 2 mm in men aged 40 or older, 2.5 mm in younger men and 1.5 mm in women.` });
  S({ dark: true, k: "Mr. Fontaine · his ECG", t: "ST elevation in II, III and aVF", max: 22, body: [
    { vit: [["ST elevation", "3 mm", "II, III, aVF", "bad"], ["Lead V4R", "1.5 mm", "right-sided ECG", "bad"], ["Blood pressure", "96/58", "", "bad"], ["Potassium", "3.4", "3.5–5.1", "bad"], ["Troponin T", "22", "less than 14 ng/L", "bad"]] },
    { p: "His neck veins are **distended** to the angle of the jaw at 45°. His lungs are **clear**. His heart rate is **48**." },
    { box: "ask", b: "Which artery is blocked? Which three signs together change his care? A physician who has not seen the right-sided ECG orders nitroglycerin. What do you say?" }],
    n: `Reciprocal ST depression in I and aVL. Magnesium 0.71, creatinine 96, hemoglobin 152, platelets 238, INR 1.0.

Answers. Artery (question 5, RN level): the right coronary artery. Three signs (question 4, RN level): hypotension, distended neck veins and clear lungs. With ST elevation in V4R, they show right ventricular infarction. Slow rate (question 6): the RCA also usually supplies the SA and AV nodes.

The order (question 3, RN level): do not give it. Tell the physician about V4R, the low blood pressure and the neck veins, and ask for a different plan, such as an IV fluid bolus.` });
  S({ k: "17.5 Clinical safety", t: "The nitrate trap in an inferior STEMI", max: 22, body: [
    { cards: [{ h: "Look for three signs", c: "accent4", b: ["**Hypotension**", "**Distended neck veins**", "**Clear lungs**", "Then record right-sided lead **V4R**"] }, { h: "If the right ventricle is involved", c: "accent2", b: ["**No nitrates, no diuretics**", "**IV fluid boluses** as ordered", "Reopen the artery **urgently**"] }], dot: true },
    { box: "key", h: "Why", b: "The weak right heart needs **full veins** to keep blood moving. Nitroglycerin widens the veins, and BP can fall **suddenly**." }], src: "Sources: Amsterdam et al. (2014); Byrne et al. (2023).",
    n: `Before giving nitrates in any inferior STEMI: look for the signs, record V4R, and check with the prescriber. ST elevation of 1 mm or more in V4R indicates right ventricular involvement.` });
  S({ k: "17.4 Going deeper · RN required, PN optional", t: "Which leads, which wall, which artery?", split: .52, max: 20, left: [
    { table: [["Leads", "Wall, likely artery", "Watch for"], ["**II, III, aVF**", "Inferior; RCA in most", "Slow rate, heart block, **low BP with nitrates**"], ["**V1–V4**", "Septum, anterior; LAD", "**Large infarct,** heart failure, shock"], ["**I, aVL, V5–V6**", "Lateral; circumflex or an LAD branch", "Often with other changes"]], w: [1.5, 2.3, 2.6], less: 0 },
    { box: "deeper", h: "Blind spot", b: "ST depression in **V1 to V3** may be a **posterior** STEMI. Record posterior leads." }], right: [{ fig: "f7" }], src: "From Table 17.7 and section 17.4 of the chapter.",
    n: `RN required, PN optional. ST depression on the opposite side of the heart, called reciprocal changes, supports a true infarction. V1 to V4 also: ventricular dysrhythmias.

Posterior leads V7 to V9 go around the left side of the back; ST elevation of at least 0.5 mm supports a posterior MI (Thygesen et al., 2019).` });
  S({ k: "17.4 Cardiac troponin", t: "The trend matters more than one number", max: 22, body: [
    { cards: [{ h: "Three rules", c: "accent3", b: ["**Rise or fall** means new injury. Kidney disease or heart failure can keep it **steadily** high", "Draw each sample at the **exact ordered time**", "It does **not** delay STEMI treatment"] }, { h: "Diagnostic traps", c: "accent4", b: ["A **normal first ECG** does not rule out ACS: **repeat** it", "**One negative** troponin does not rule out MI, unless on an approved rapid pathway"] }], dot: true },
    { box: "key", h: "Also flag", b: "Reduced **kidney function**, low **hemoglobin or platelets**, low **potassium or magnesium**" }], src: "Sources: Thygesen et al. (2019); Byrne et al. (2023), for rapid pathways.",
    n: `Rapid pathways test high-sensitivity troponin at presentation and again 1 or 2 hours later. A late sample can make the pathway unusable. The upper limit depends on the test; for one widely used troponin T test it is about 14 ng/L (Gore et al., 2014). Always use your own laboratory's limit.

Repeat the ECG whenever symptoms change or return and at protocol intervals: a STEMI can develop within minutes. Chest pain is not always ACS: sudden, severe tearing chest or back pain with unequal arm pressures suggests aortic dissection. Report it at once.

Troponin also rises in sepsis, pulmonary embolism, fast heart rhythms, stroke and kidney failure.

Kidney function matters for drug doses and contrast dye; the blood count, INR and aPTT are baselines before clot-preventing medications.

Reference ranges: potassium 3.5 to 5.1 and magnesium 0.65 to 1.05 mmol/L; creatinine 50 to 110 µmol/L; platelets 150 to 400 × 10⁹/L; INR 0.9 to 1.1; aPTT 25 to 40 s (Royal College of Physicians and Surgeons of Canada, 2018).` });

  d.part("Treatment");
  S({ k: "17.5 What to do first", t: "The first 10 minutes", max: 21, body: [
    { steps: ["**12-lead ECG;** show it to the provider **immediately**", "**Continuous monitoring,** defibrillator nearby", "**IV** and baseline blood work", "**ASA to chew,** as ordered: 162–325 mg", "**Oxygen only if SpO₂ is below 90%**", "**Nitroglycerin** for ongoing discomfort, **only if safe**", "Severe pain continues: ordered **IV opioid,** lowest effective dose"], cols: 2 },
    { box: "safety", b: "No ASA with a **true allergy** or **active bleeding**. Ventricular fibrillation is **most likely in the first hours**." }], src: "Sources: Wong et al. (2019), for the ECG and oxygen; Rao et al. (2025), for ASA.",
    n: `Start these together, usually under a protocol or medical directive.

ASA: two 81 mg tablets or one 325 mg tablet (Heart and Stroke Foundation of Canada, n.d.-a). Do not use enteric-coated tablets for the chewed dose. Routine oxygen does not improve outcomes (Byrne et al., 2023). A pulse oximeter can read falsely high in people with darker skin (Chapter 12, section 12.5). Opioids are high-alert: morphine or fentanyl [opioid agonist]. Have naloxone [opioid antagonist] available. Hold morphine and consult for a respiratory rate below 12, hypotension or oversedation.

Keep the history brief: exactly when it started; pattern and relief; previous MI or stents; phosphodiesterase-5 inhibitors; bleeding, stroke and allergies; stimulant use; who is with the client.` });
  S({ k: "17.5 Medications that stop the clot", t: "They all cause bleeding, so check and watch", max: 20, big: true, body: [
    { table: [["Medication", "Monitor", "Hold or consult first if"], ["**ASA**", "Bleeding, stomach upset", "True allergy, active bleeding"], ["**Ticagrelor**", "Bleeding, breathlessness, heart rate", "Active bleeding, **past bleed in the brain**"], ["**Clopidogrel**", "Bleeding", "Active bleeding"], ["**Heparin infusion** (high-alert)", "Bleeding, **platelets**, aPTT", "Active bleeding, **platelets down more than 30%**"], ["**Enoxaparin** (high-alert)", "Kidney function, platelets", "**Severe kidney impairment,** active bleeding"]], w: [3.4, 4, 4.8], less: 0 },
    { box: "safety", h: "High-alert: a second nurse checks independently", b: "**Dose, rate and pump programming.** An error caught in time is a **near miss: correct it and report it.**" }], src: "From Table 17.10 of the chapter. On reporting: College of Nurses of Ontario (2026a).",
    n: `Dual antiplatelet therapy is ASA plus a P2Y12 inhibitor, usually ticagrelor or clopidogrel [P2Y12 inhibitor antiplatelets], usually for at least 12 months unless bleeding risk is high; the cardiology team decides (Bainey et al., 2024; Rao et al., 2025). It is never stopped without the cardiology team. Ticagrelor is taken twice a day; its breathlessness is common and usually mild. Clopidogrel is used with fibrinolysis.

Unfractionated heparin [anticoagulant]: smart pump. Enoxaparin [low-molecular-weight heparin]: adjusted for kidney function and age; do not expel the air bubble when the whole prefilled syringe is the dose; for a part dose from a graduated syringe, expel the air bubble and the extra drug down to the ordered dose first (Sanofi-aventis Canada Inc., 2021a); rotate abdominal sites.

Medications that protect the heart: a beta-blocker by mouth within 24 hours, unless there are signs of heart failure, a risk of cardiogenic shock, bradycardia or heart block; a high-intensity statin early; an ACE inhibitor.

RN level: chapter question 12, a pump set at 81 instead of 18 mL/h, and question 19, enoxaparin for Mrs. Kowalczyk, whose creatinine is 168.

Every nurse caring for a client on IV heparin or nitroglycerin watches for bleeding, low BP and returning chest pain, and reports them at once.` });
  S({ dark: true, k: "Mr. Fontaine · freezing rain, no air transport", t: "PCI is about 180 minutes away", max: 21, body: [
    { table: [["From first medical contact to", "Canadian target"], ["12-lead ECG recorded and read", "**10 minutes** or less"], ["PCI, when he arrives at a PCI hospital", "**90 minutes** or less"], ["PCI, diagnosed in the field or at a hospital without PCI", "**120 minutes** or less"], ["Fibrinolysis, when PCI cannot be done within 120 minutes", "**30 minutes** or less"]], w: [8, 4], less: 0 },
    { box: "ask", b: "BP 108/66, pain 5 out of 10, no contraindications on the checklist. Which treatment fits the targets? What happens afterward?" }], src: "Source: Wong et al. (2019).",
    n: `His BP rose to 108/66 after an ordered IV bolus of 0.9% sodium chloride. The earliest arrival in the PCI centre's catheterization lab would be about 180 minutes after first medical contact.

PCI is percutaneous coronary intervention. Fibrinolysis uses a clot-dissolving drug such as tenecteplase [thrombolytic (tissue plasminogen activator)]. Primary PCI is preferred when it can meet the targets.

Answer (chapter question 7, RN level): fibrinolysis within 30 minutes, then transfer for angiography within 24 hours, even when it works.

Many people in Canada live hours from a hospital that can do PCI. Know how to activate your site's STEMI protocol.

In an NSTEMI or unstable angina the artery is usually not completely blocked. Very high-risk clients, such as those with shock, chest pain that does not settle or life-threatening dysrhythmias, need angiography within 2 hours; a confirmed NSTEMI is considered within 24 hours (Byrne et al., 2023).` });
  S({ k: "17.5 Going deeper · RN required, PN optional", t: "Caring for a client who receives fibrinolysis", max: 21, body: [
    { cards: [{ h: "Before", c: "accent4", b: ["Checklist; the **prescriber confirms**", "**Never** after a bleed in the brain", "Not with **active bleeding**"] }, { h: "Giving it", c: "accent2", b: ["**High-alert,** single bolus by **weight table**", "Draw up **only** the ordered dose; **discard the rest**", "**Independent** double-check"] }, { h: "After", c: "accent5", b: ["**Neurological checks** often; watch for **bleeding**", "Avoid **unnecessary** punctures and IM injections", "ECG at **60–90 minutes**"] }], dot: true },
    { box: "safety", h: "Sudden severe headache, new weakness or speech change, or less alert", b: "**Stop clot-preventing infusions** per protocol. **Rapid response. Urgent CT.**" }], src: "Sources: Hoffmann-La Roche Limited (2025), for contraindications; Wong et al. (2019), for the repeat ECG.",
    n: `Other contraindications: a bleeding disorder, ischemic stroke within 3 months, a known intracranial tumour, aneurysm or abnormal blood vessel, suspected aortic dissection, brain or spinal surgery or trauma within 2 months, and severe uncontrolled hypertension. Other recent major surgery is a caution, not a contraindication: the prescriber weighs the risk against the benefit.

Tenecteplase: the 50 mg vial is reconstituted with 10 mL of sterile water, giving 5 mg/mL (Hoffmann-La Roche Limited, 2025). Chapter question 16: 45 mg is 9 mL. A half dose may be considered over age 75 to lower the risk of bleeding in the brain (Wong et al., 2019). Brief reperfusion dysrhythmias are common and usually settle.

Before this slide, ask chapter question 8 and, for the safety box, question 10.` });
  S({ dark: true, k: "Mr. Fontaine · after the tenecteplase bolus at 0640", t: "Is the artery open?", max: 21, body: [
    { table: [["Time", "Pain", "BP", "Heart rate", "ST in lead III"], ["0640", "5/10", "108/66", "48", "**3 mm**"], ["0715", "3/10", "110/68", "56", "2 mm"], ["0755", "**0/10**", "116/70", "64", "**1 mm**"]], w: [2, 2, 2.4, 2.4, 3], less: 0 },
    { p: "At 0755 his troponin T is **1,840 ng/L** (less than 14)." },
    { box: "ask", b: "Which change is the best evidence that blood is flowing again? Which one tells you nothing about that?" }],
    n: `Answer (chapter question 9, RN level): his pain has gone and the ST elevation has fallen by more than half, from 3 to 1 mm, 75 minutes after the bolus. Reperfusion is judged at 60 to 90 minutes (Wong et al., 2019). Troponin rises after any infarction, so it does not show whether the artery is open.

If the pain and ST elevation had not settled, he would need urgent rescue PCI. Because it worked, angiography still follows within 24 hours.` });
  S({ k: "17.5 After PCI", t: "Watch the site, the rhythm and the kidneys", split: .64, max: 20, big: true, left: [
    { table: [["Access", "Nursing care"], ["**Wrist (radial)**", "Release the band **gradually** by protocol. Check hand colour, warmth, refill, feeling, movement; watch for **hematoma or bleeding**. **No BP or needles** on that arm"], ["**Groin (femoral)**", "Leg **straight,** bed rest as ordered. Site and pulses below it with **every** set of vital signs"]], w: [1.9, 5.6], less: 0 },
    { box: "safety", h: "Back or flank pain, falling BP, rising heart rate", b: "Suspect bleeding **behind the abdomen**. **Escalate immediately,** even if the dressing is dry." },
    { box: "safety", h: "New chest pain or ST changes", b: "Possible **clot in the stent**: an emergency" }], right: [{ fig: "f8" }], src: "From section 17.5 of the chapter.",
    n: `A catheter passes from the wrist or groin to the heart; a balloon opens the narrowing and a mesh stent holds it open. The wrist is favoured because it bleeds less (Rao et al., 2025).

Kidneys: contrast dye can injure them, especially with chronic kidney disease, diabetes or dehydration. Give fluids as ordered, record intake and output, and follow creatinine. Report a rising creatinine or falling urine output promptly with the potassium result, and check with the prescriber before giving medications that can lower kidney function or raise potassium during an acute illness, such as an ACE inhibitor (McFarlane et al., 2018). Metformin is held at the time of the contrast, or before it, when the eGFR is 30 mL/min/1.73 m² or less or there is an acute kidney injury. It is restarted no sooner than 48 hours later, and only when kidney function is stable and the team has reassessed it (Macdonald et al., 2022). Mrs. Kowalczyk's bow-tie is chapter question 22, RN level.

Before angiography or PCI: ask about an allergy to contrast dye, flag reduced kidney function and metformin use, review which antiplatelet and anticoagulant doses have been given, and record baseline pulses in both arms and legs.

UCPs: tell them not to take BP on that arm and to report at once any bleeding, swelling, numbness, tingling or a cool, pale hand. Assessing the hand stays with you (College of Nurses of Ontario, 2025). Chapter question 21.

Bypass surgery, CABG, is favoured when several arteries or the left main artery are diseased. P2Y12 inhibitors are usually held before planned surgery; the surgeon decides (Bainey et al., 2024).

Before this slide, ask chapter question 29.` });

  d.part("Complications and recovery");
  S({ k: "17.3 and 17.6 After the infarct", t: "What to expect, and when", max: 22, body: [
    { steps: ["**First hours:** ventricular fibrillation is **most likely**", "**Days 1 to 3:** low fever and raised white cells are **expected**", "**Days 3 to 7:** the dead area is **softest;** tears are rare but deadly", "**Weeks 1 to 8:** scar forms; the pump may weaken"] },
    { box: "safety", h: "In the first week", b: "**New murmur, sudden breathlessness or sudden hypotension** is an emergency." }], src: "Source: Damluji et al. (2021), for tears in the first week.",
    n: `Keep potassium and magnesium in range, because low levels make ventricular rhythms more likely. Bradycardia and AV block are common with an inferior MI, often temporary, and usually respond to atropine. A fast rate in atrial fibrillation worsens ischemia.

Over weeks, healthy muscle stretches and thickens to compensate. This remodelling can lead to chronic heart failure; ACE inhibitors and beta-blockers help limit it. After a large anterior MI a clot can form against the still wall and cause a stroke.

Going Deeper, RN required and PN optional: papillary muscle rupture, ventricular septal rupture and free wall rupture. Each needs immediate escalation, an urgent echocardiogram and usually surgery.

Before this slide, ask chapter question 15, RN level: which of four clients needs you now?` });
  S({ k: "17.6 Red flags", t: "Which findings bring the team running?", max: 19, big: true, body: [
    { table: [["Red flag", "Possible cause", "What you do"], ["**No pulse;** VF or pulseless VT", "Cardiac arrest", "**Code. CPR. Defibrillate**"], ["**Chest pain returns,** new ST changes", "New infarct, clot in stent", "**ECG now;** rapid response or provider"], ["**Systolic below 90** with cool skin, confusion or low urine", "Shock, right heart, bleeding", "**Rapid response.** Flat unless short of breath"], ["**Sudden breathlessness** or frothy sputum", "Pulmonary edema, torn valve support", "Upright; **rapid response;** listen for a murmur"], ["**Low BP, full neck veins, muffled heart**", "Tamponade", "**Rapid response or code**"], ["**Rate below 40,** or new complete block", "Electrical damage", "**Rapid response;** atropine, pacing as ordered"], ["Sharp pain with **breathing,** a rub", "Pericarditis", "Notify provider; **ECG**"]], w: [4.4, 3.5, 4.3], less: 0 }], src: "From Table 17.11 of the chapter.",
    n: `After returning chest pain, prepare for urgent angiography. In shock, prepare fluids and medications to support BP as ordered.

Rapid response criteria vary by agency. Follow your local policy.

Also in the table: a new loud systolic murmur, notify the most responsible provider immediately, urgent echocardiogram. A growing hematoma, or back or flank pain with tachycardia after femoral access: for groin bleeding, apply pressure above the puncture site and notify immediately. Signs of bleeding in the brain after fibrinolysis.

Cardiogenic shock: lasting hypotension with poor organ blood flow, such as cool, mottled skin, confusion or urine output below 0.5 mL/kg/h, most likely after a large anterior MI. The key treatment is reopening the artery promptly (Rao et al., 2025).

The red flag for pulmonary edema is sudden breathlessness, frothy sputum or SpO₂ below 90% despite oxygen. Pericarditis pain is worse with a deep breath or lying flat and eased by sitting forward, on day 2 to 3; NSAIDs other than ASA are generally avoided early after MI.

Bleeding checks: access sites, gums, urine, stool, neurological status, hemoglobin and platelets.` });
  S({ k: "17.7 SBAR", t: "An RN on 4 West calls the hospitalist", max: 20, big: true, body: [
    { table: [["SBAR", "What was said"], ["Situation", "“… He has had chest pressure for 15 minutes, 7 out of 10, with sweating. His 12-lead ECG shows new ST elevation in II, III and aVF.”"], ["Background", "“He is 70, admitted yesterday with pneumonia. He has type 2 diabetes, hypertension and a stent placed four years ago. …”"], ["Assessment", "“BP 98/60, heart rate 52 in sinus bradycardia … lungs clear, neck veins are distended. …”"], ["Recommendation", "“I need you to come now and to activate the STEMI protocol. …”"]], w: [2.6, 9.2], less: 0 },
    { box: "ask", b: "What did this nurse not do, and why did it matter? What else would you ask for?" }], src: "From section 17.7 of the chapter.",
    n: `The client is Mr. Daniel Bouchard, room 12. The nurse, Priya, also said: "I have not given nitroglycerin." "SpO₂ 95% on room air." "He takes ASA. No allergies or bleeding history." "I think he is having an inferior STEMI, possibly with right ventricular involvement."

Points to listen for: Priya held the nitroglycerin because of the three signs of right ventricular infarction. The rest of the request: "May I give chewable ASA now under our chest pain protocol and record right-sided leads while I wait? Should I start an IV fluid bolus?"

Read back any verbal order and document the time of each step.

Then practise with chapter question 31.` });
  S({ k: "17.5 Scope in practice", t: "“Something isn't right”", max: 21, body: [
    { cards: [{ h: "Usually RPN", c: "accent5", b: ["Stable angina, admitted for another reason", "**Day 3 or later,** uncomplicated NSTEMI with PCI, stable"] }, { h: "RN, or RPN closely with an RN", c: "accent3", b: ["**Active chest pain;** first 24–48 hours of an ACS", "IV heparin or nitroglycerin being **adjusted**", "**Unstable,** or recent fibrinolysis"] }], dot: true },
    { box: "scope", h: "RPNs consult promptly for", b: "**New or returning chest discomfort** or equivalent; systolic **below 90** or **down 30**; heart rate **below 50 or above 120,** or newly irregular; SpO₂ **below 90%,** crackles; **bleeding,** lost pulse; confusion, less urine" }], src: "From the Scope in Practice box in section 17.5. See also College of Nurses of Ontario (2026b).",
    n: `Also consult for increasing dyspnea, swelling at an access site, or any change that makes the client less predictable. Dysrhythmias, new heart failure and a recent femoral sheath also call for RN care.

The title comes from the practice story. An RPN cared for Mrs. Lavallée, 74, on day 3 after an NSTEMI and a stent. After lunch she felt "off," tired and queasy. BP 104/62, down from her usual 130s; heart rate from 68 to 92. The RPN recorded an ECG, checked her wrist, and remembered a dark stool that morning. The RPN consulted the RN using SBAR. Hemoglobin had dropped from 118 to 92 g/L: a GI bleed on two antiplatelet medicines. The RN took over her care.

Ask: which cues changed this client from predictable to less predictable? Points to listen for: the fall in BP, the rising heart rate, the dark stool, and feeling unwell.

Before this slide, ask chapter question 28.` });
  S({ k: "17.6 and 17.7 Recovery", t: "“I'm scared to do anything now”", max: 22, body: [
    { cards: [{ h: "Fear is common", c: "accent4", b: ["Worry about **activity and sex,** low mood", "**Acknowledge** it. Invite the client to say more", "Answer the questions **before discharge**"] }, { h: "Cardiac rehabilitation", c: "accent5", b: ["Improves **survival** and quality of life", "Many never go, often because **no one referred them**", "**Home-based and virtual** programs exist"] }], dot: true },
    { box: "teach", b: "**Recommend it yourself,** and confirm that the referral has been **sent** before the client leaves." }], src: "Source: Grace et al. (2014), for rehabilitation and referral.",
    n: `The title is from chapter question 26: a 57-year-old client, 4 days after an anterior STEMI, who fears never being able to have sex again. Which response is best? "Many people feel this way after a heart attack. Can you tell me more about what worries you most?"

Women and members of ethnocultural minority groups are referred less often. Rehabilitation includes supervised exercise, education, nutrition counselling, medication support and psychosocial care. For a client who lives three hours away, see chapter question 33.

Increase activity safely: mobilize early once stable, checking heart rate, BP and symptoms at each step.

Indigenous patient navigators and social workers support travel, culturally appropriate care and links to community resources.` });
  S({ k: "17.7 Client teaching", t: "Going home after a heart attack", max: 21, body: [
    { cards: [{ h: "Every day", c: "accent5", b: ["**Both antiplatelet medicines,** usually for at least a year", "**Never stop** them without your cardiologist", "Walk a little more; **stop smoking**"] }, { h: "Call the same day", c: "accent4", b: ["Blood in urine", "**Swollen or painful** wrist or groin", "Up **2 kg in 2 days**", "Feeling very **low** or anxious"] }, { h: "9-1-1 or emergency", c: "accent2", b: ["Discomfort **not relieved 5 minutes** after one nitroglycerin", "**Severe** shortness of breath", "**Fainting,** signs of stroke", "**Go to emergency:** black or bloody stools"] }], dot: true }], src: "From section 17.7. On weight gain: Heart and Stroke Foundation of Canada (n.d.-b).",
    n: `Also call the same day for unusual bruising, new swelling of the legs, or a weight gain of 2.5 kg or more in a week.

Take the statin, beta-blocker and ACE inhibitor too: they protect the heart over the long term, even when you feel well. Do not stop the antiplatelet medicines even for dental work or surgery without talking to your cardiologist. Stopping them early can cause a clot inside the stent. Ask when you can drive, work and resume sexual activity. Sex uses about as much energy as climbing two flights of stairs; for most people it is safe again two to eight weeks after a heart attack, and the cardiologist says when (Heart and Stroke Foundation of Canada, n.d.-c). Eat a heart-healthy diet, keep blood pressure and blood sugar in target, and limit alcohol.

Going home safely needs three things: one nitroglycerin dose and then 9-1-1 if not better in 5 minutes, both antiplatelet medicines every day, and a referral to cardiac rehabilitation.

Before this slide, ask chapter questions 24 and 25.` });

  d.part("Peripheral vascular disease");
  S({ k: "17.8 Peripheral arterial disease", t: "Angina of the leg", max: 22, body: [
    { cards: [{ h: "What you will see", c: "accent3", b: ["**Cramp with walking,** gone with a few minutes of rest", "Cool, shiny, hairless; weak pulses", "**Rest pain** in the toes, worse lying flat"] }, { h: "Check", c: "accent4", b: ["**Both feet:** pulses, colour, warmth", "**ABI below 0.90** is abnormal"] }, { h: "Teach", c: "accent5", b: ["**Stop smoking:** it matters most", "**Walk, rest, walk again**", "**Check feet daily**"] }], dot: true },
    { box: "safety", b: "**New rest pain, a new wound or a darkening toe** needs prompt review and an expedited vascular referral." }], src: "Sources: Beaumier et al. (2025); Evans et al. (2025), for the referral.",
    n: `ABI is the ankle-brachial index: ankle compared with arm systolic pressure. Smoking and diabetes are the strongest risk factors. An ABI above 1.40 means stiff, calcified arteries, common in diabetes, so a toe pressure is used. Rest pain eases with the foot hanging down.

Teaching: walk until the pain is moderate, rest until it settles, then walk again, aiming for 30 minutes three to five times a week. No bare feet, and well-fitted footwear.

Chronic limb-threatening ischemia is PAD with rest pain, gangrene or a leg wound unhealed after two weeks.

Medications protect the heart and brain too: ASA [antiplatelet] or clopidogrel [P2Y12 inhibitor antiplatelet], or for some clients low-dose rivaroxaban [direct oral anticoagulant (factor Xa inhibitor)] with ASA; a statin; and an ACE inhibitor or angiotensin receptor blocker for hypertension (Abramson et al., 2022; Bayer Inc., 2025).

Try chapter question 36: Mr. Laroche, whose ABI is 0.72.` });
  S({ k: "17.8 Vascular emergencies", t: "Limb or life: call at once", max: 21, body: [
    { cards: [{ h: "Acute limb ischemia: six Ps", c: "accent2", b: ["**Pain, pallor, pulseless, cold, paresthesia, paralysis**", "Numb or weak: the limb is **threatened**", "In bed, leg **level, not raised**", "**Note when it began.** Do not wait for imaging"] }, { h: "Ruptured aortic aneurysm", c: "accent4", b: ["**Sudden belly or back pain** with light-headedness or falling BP", "The bleeding is **inside**", "**Code or rapid response**"] }], dot: true },
    { box: "canada", h: "Screening", b: "Men aged **65 to 80** are offered a **one-time ultrasound** for abdominal aortic aneurysm." }], src: "Sources: Rosenberg et al. (2023); Forbes (n.d.); Canadian Task Force on Preventive Health Care (2017), for screening.",
    n: `Acute limb ischemia is often from an embolus in atrial fibrillation. The sixth P is poikilothermia, coldness. Call the most responsible provider or the rapid response team at once. Transfer must not wait for imaging; about 1 in 5 clients loses the limb.

On darker skin, pallor may show as a grey tone and can be hard to see: compare the two limbs, and check the nail beds, the temperature, the pulses and the capillary refill as well as the colour.

Advanced, optional for PN students: an IV heparin infusion is usually started at diagnosis, and the vascular team reopens the artery within hours.

An abdominal aortic aneurysm is a bulge of more than 3 cm. Most cause no symptoms until they rupture, and more than 80% of people with a rupture die (Kapila et al., 2021). As an aneurysm grows, some clients notice a pulsing feeling in the upper abdomen, like a second heartbeat. A vascular surgeon usually discusses repair when it reaches 5.0 to 5.5 cm. Vascular surgeons also suggest screening for women aged 65 to 80 who have smoked or have cardiovascular disease. A small aneurysm is rechecked every 6 to 12 months; teach not smoking and control of BP and cholesterol.

Before this slide, ask chapter question 34: Mr. Gill, whose left foot is cold and looks paler and greyer than the right.` });
  S({ k: "17.8 Leg ulcers", t: "No compression until the ABI is known", max: 20, body: [
    { table: [["", "Arterial ulcer", "Venous ulcer"], ["**Where**", "Toes, below the ankle", "Around the ankle"], ["**Wound**", "Deep, small, **punched out,** dry", "Shallow, irregular, **moist**"], ["**Pain**", "Eased with the foot **down**", "Eased by **raising** the legs"], ["**Skin, pulses**", "Cool, shiny, hairless; pulses **weak or absent**", "Swelling, brown staining; pulses **present**"]], w: [1.8, 5, 5], less: 0 },
    { box: "safety", h: "Compression is the main treatment for venous ulcers, but", b: "**up to 25%** of leg ulcers also have arterial disease. High compression needs an **ABI of 0.9 or more** and a trained clinician." }], src: "Sources: Beaumier et al. (2025); Evans et al. (2025).",
    n: `Below 0.9, compression needs a specialist's plan. Below 0.6, no compression is used unless a specialist directs it.

Why venous ulcers form: valves fail or the calf-muscle pump weakens, pressure in the leg veins stays high, fluid leaks into the tissues and the skin breaks down.

On darker skin the staining may look darker, purple or grey compared with the skin nearby.

New swelling of one leg may be a deep vein thrombosis: report it promptly.

Teach: raise the legs above heart level for 30 minutes three times a day, walk, do ankle exercises, care for the skin, and keep wearing compression garments after healing.

Before this slide, ask chapter question 35: Mrs. Okafor's ulcer.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: in pairs, recite the nitrate safety checks and the reasons an RPN calls an RN.

For next time: Case 1 and Case 2 online, and the practice questions for sections 17.1 to 17.8.`);
  d.closing(["Abramson", "Amsterdam", "Anand", "Bainey", "Bayer", "Beaumier", "Byrne", "Canadian Task Force", "College of Nurses of Ontario. (2026a)", "College of Nurses of Ontario. (2026b)", "College of Nurses of Ontario. (2025)", "Damluji", "Evans", "Forbes", "Gore", "Grace", "HealthLink", "Heart and Stroke Foundation of Canada. (n.d.-a)", "Heart and Stroke Foundation of Canada. (n.d.-b)", "Heart and Stroke Foundation of Canada. (n.d.-c)", "Hoffmann", "Jain", "Kapila", "Macdonald", "McFarlane", "Pearson", "Rana", "Rao", "Rosenberg", "Royal College", "Sanofi-aventis Canada Inc. (2021a)", "Sanofi-aventis Canada Inc. (2021b)", "Saw", "Thygesen", "Tjepkema", "Wong"]);
};
