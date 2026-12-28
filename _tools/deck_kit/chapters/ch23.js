// Chapter 23. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch23_.*\.pptx$/.test(f));
exports.caps = {
  f1: "Major glands of the endocrine system.",
  f4: "Large goitre, probably from iodine deficiency (historical photograph).",
  f5: "Graves disease, historical watercolour: prominent, staring eyes and a full neck.",
  f6: "Thyroid surgery.",
  f7: "Parathyroid hormone (PTH) and calcium balance.",
  f8: "Positive Trousseau sign (recreation).",
  f10: "The hypothalamic–pituitary–adrenal (HPA) axis.",
  f11: "Clinical features of Cushing syndrome.",
  f14: "Pituitary tumour pressing on the optic chiasm.",
  f15: "Facial features of acromegaly." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f14", topics: ["Thyroid: too fast, too slow", "Neck surgery: airway, then calcium", "Cortisol: the dose you must not miss", "Pituitary: watch the urine and the sodium"],
    n: `Welcome to Chapter 23. Endocrine glands send chemical messages through the blood. When a message is too loud or too quiet, almost every body system feels it. Endocrine disorders often first appear as vague fatigue, weight change, confusion or an abnormal electrolyte result.

We follow Amira Haddad, 38, after a total thyroidectomy, and Leonard Bissonnette, 67, who has not been able to keep his prednisone down.

Timing for two hours: feedback and thyroid, about 45 minutes; calcium, about 20; adrenal, about 30; pituitary and water balance, about 25. Diabetes is covered in Chapter 22.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Read **paired hormone** results", "Recognize **endocrine emergencies**", "Care for clients after **neck, adrenal or pituitary surgery**", "Give endocrine medicines **safely**", "Teach **sick-day rules** and red flags", "Decide when to **consult** and **escalate**"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things. The emergencies are thyroid storm, myxedema coma, acute hypocalcemia, adrenal crisis, pheochromocytoma crisis and severe hyponatremia. You will also respond to a client's fears after an emergency, report near misses and use SBAR.

Going Deeper boxes are required for RN students and optional for PN students. Advanced boxes are optional for PN students.` });
  S({ dark: true, k: "Amira Haddad · Case 1, surgical unit, 12:30", t: "Back from a total thyroidectomy", max: 22, body: [
    { vit: [["Heart rate", "84"], ["Blood pressure", "126/78"], ["Resp. rate", "16"], ["SpO₂", "97%", "room air"], ["Temperature", "36.9 °C"], ["Pain", "4/10"]] },
    { p: "Amira, 38, had surgery for **Graves disease**. She is alert. Her voice is **mildly hoarse but strong**. The front neck dressing is dry. Neck checks are ordered **every hour for 4 hours,** then every 4 hours." },
    { box: "ask", b: "What are you looking for at each neck check? Who should be responsible for her first 24 hours: RN, RPN or UCP?" }],
    n: `Before surgery she took methimazole for eight months, propranolol, and potassium iodide for 10 days. She had moderate Graves eye disease. Her free T4 was 21, normal. Her TSH was still low at 0.05, which is expected: TSH can stay suppressed for months, so free T4 shows control (chapter question 1).

Points to listen for: swelling or tightness of the neck, blood at the back of the neck, stridor, voice change, trouble swallowing, tingling.

Who (chapter question 2): the RN is responsible, with the RPN contributing to monitoring and reporting changes. Neck checks are assessments, so they are not given to the UCP.` });

  d.part("Feedback and the thyroid");
  S({ k: "Introduction", t: "Four glands, one connected system", split: .52, max: 21, left: [
    { ul: ["**Pituitary** drives the thyroid and adrenal glands", "**Thyroid** sets the metabolic rate", "**Parathyroids** hold calcium steady", "**Adrenals** support blood pressure, glucose and stress"] },
    { box: "key", h: "Negative feedback works like a thermostat", b: "Hormone **rises:** the signal switches **off**. Hormone **falls:** the signal switches **on**." }], right: [{ fig: "f1" }], src: "From the chapter introduction.",
    n: `The hypothalamus sits above the pituitary: TRH, TSH, then T4 and T3; CRH, ACTH, then cortisol. The parathyroid glands sense calcium directly, with no pituitary hormone involved.

Water-soluble hormones act within seconds to minutes. Cortisol and thyroid hormone switch genes on or off, so effects take hours to days and last after the level falls.

Cortisol peaks in the early morning and is lowest around midnight. Timing the specimen is a nursing responsibility.

Going Deeper, RN required and PN optional: thyroxine has a half-life of about one week, so TSH is rechecked 4 to 6 weeks after a dose change, not days later.` });
  S({ k: "Introduction and 23.1", t: "Read the results in pairs", max: 21, body: [
    { table: [["TSH", "Free T4", "Usual meaning"], ["**High**", "**Low**", "**Primary hypothyroidism:** the thyroid is failing"], ["High", "Normal", "Subclinical hypothyroidism"], ["**Low**", "**High**", "**Hyperthyroidism**"], ["Low", "Normal", "Subclinical hyperthyroidism"], ["Low or normal", "Low", "**Pituitary or hypothalamus,** or severe other illness"]], w: [2.6, 2.4, 7], less: 0 },
    { box: "key", h: "The rule for every axis", b: "**Opposite directions:** the target gland is the problem. **Same direction:** look higher up, to the pituitary." }], src: "From Tables 23.2 and 23.5 of the chapter.",
    n: `Adult reference values: TSH 0.4 to 4.8 mIU/L; free T4 13 to 27 pmol/L. TSH is the most sensitive single test when the pituitary works normally.

Try it, chapter question 10: TSH 9.8, free T4 9, positive TPO antibodies, eight months of fatigue and constipation. Answer: overt primary hypothyroidism, most likely from Hashimoto thyroiditis. Ask before showing the slide if you want a real challenge.

Ask about biotin, which can interfere with some tests.

In Canada, routine TSH screening is not recommended for adults who have no symptoms and are not pregnant (Birtwhistle et al., 2019). It does not apply to people with symptoms or signs.` });
  S({ k: "23.1 Goitre", t: "A goitre tells you size, not function", split: .6, max: 21, left: [
    { ul: ["Hormone output can be **low, normal or high**", "**Look** while the client sips water, then **feel gently**", "**Listen** for a bruit", "**Ask** about swallowing, voice, breathing lying flat"] },
    { box: "safety", h: "Red flags", b: "**Stridor,** new trouble breathing, rapid growth, or a hard fixed mass. **Stridor: rapid response, keep upright, stay.**" }], right: [{ fig: "f4" }], src: "From section 23.1 of the chapter.",
    n: `Avoid vigorous palpation when thyrotoxicosis is suspected. A bruit reflects the high blood flow of an overactive gland. Also ask about past neck radiation and family history.

Canadian table salt has been iodized since 1949, so autoimmune disease is the usual cause of hypothyroidism here, and goitres this large are now rare.

Nodules are common and most are benign. Work-up starts with TSH and ultrasound; worrying features lead to a fine-needle biopsy. Hold pressure afterwards and teach the client to watch for neck swelling. Before a radioactive iodine scan, confirm the client is not pregnant or breastfeeding.

Before this slide, ask chapter question 15: put the assessment steps in order.` });
  S({ k: "23.2 and 23.3 What you will see", t: "Thyroid hormone sets the pace", split: .66, max: 20, left: [
    { table: [["", "Too little", "Too much"], ["Heat", "**Cold,** low temperature", "**Hot,** sweating"], ["Heart", "**Slow**", "**Fast,** palpitations, atrial fibrillation"], ["Weight", "Gain, puffy face", "**Loss,** despite eating more"], ["Bowels", "Constipation", "Frequent loose stools"], ["Mind", "Slow, low mood", "Nervous, tremor, poor sleep"]], w: [1.6, 3.8, 4.2], less: 0 },
    { box: "safety", h: "Report", b: "**Any loss of vision or colour vision** in Graves eye disease: urgent. **New chest pain** on levothyroxine." }], right: [{ fig: "f5" }], src: "From Tables 23.6 and 23.8 and the red flags in sections 23.2 and 23.3.",
    n: `Usual causes: Hashimoto thyroiditis for too little, Graves disease for too much. In Graves, antibodies act like TSH and are not under pituitary control.

Low thyroid also brings hyponatremia and greater sensitivity to sedatives and opioids: use the lowest effective doses and monitor sedation and respiratory rate closely. Warm with blankets, not heating pads. In older adults, do not put these signs down to aging.

High thyroid: cool room, calm environment, high-calorie, high-protein meals, fall-risk assessment for muscle weakness. Eyes: lubricating drops, sunglasses, head of bed up, lids taped at night if they do not close. Smoking raises the risk and severity of Graves eye disease.

Complications of too much: atrial fibrillation and stroke, heart failure, osteoporosis.` });
  S({ k: "23.2 Levothyroxine", t: "Empty stomach, same time, every day", max: 21, body: [
    { cards: [{ h: "Teach", c: "accent5", b: ["With **water, 30 to 60 minutes before breakfast,** or at bedtime well after supper", "**4 hours apart** from calcium, iron and antacids", "Better over **weeks.** Usually for life", "**Pregnant or planning?** Tell the provider right away"] }, { h: "Before you give it", c: "accent3", b: ["**Apical pulse;** ask about chest pain and palpitations", "**Hold and notify:** new chest pain or palpitations, **resting** rate above the agency's parameter, new irregular rhythm"] }], dot: true },
    { box: "safety", h: "Older adults and heart disease", b: "**Start low, go slowly.** A sudden rise in metabolism can bring on **angina or a dysrhythmia**." }], src: "Source: Jonklaas et al. (2014), for timing and starting low. Hold rules from section 23.2.",
    n: `Levothyroxine [thyroid hormone] replaces the missing T4. TSH is rechecked 4 to 6 weeks after each dose change, and after a brand or formulation change. Too much shows as palpitations, tremor, insomnia, heat intolerance and weight loss; over years, atrial fibrillation and bone loss.

The dose usually needs to go up in pregnancy, with closer monitoring.

Get help right away for chest pain, a racing or irregular heartbeat, or being very sleepy, confused or unusually cold.

Before this slide, ask chapter question 11: breakfast is at 08:00; when do you schedule the dose? Then question 12, a calculation: 0.15 mg from 75 mcg tablets is 2 tablets.` });
  S({ k: "23.3 Treating Graves disease", t: "Three treatments, one choice made together", max: 21, body: [
    { cards: [{ h: "Antithyroid drug", c: "accent3", b: ["**Methimazole** for most", "Works over **several weeks**", "**Propylthiouracil:** first trimester, storm, or a reaction to methimazole"] }, { h: "Radioactive iodine", c: "accent4", b: ["Shrinks the gland over **weeks to months**", "**Never in pregnancy or breastfeeding**", "Most then need levothyroxine"] }, { h: "Surgery", c: "accent5", b: ["Rapid and definitive", "Thyroid levels **normal first**", "Levothyroxine **for life**"] }], dot: true },
    { box: "safety", h: "On an antithyroid drug: fever, sore throat or mouth ulcers", b: "**Notify immediately. Hold the next dose** until an urgent CBC with differential is reviewed. Jaundice, dark urine or right upper abdominal pain: **hold, notify urgently**." }], src: "Source: Ross et al. (2016), for treatment. Red flags from section 23.3.",
    n: `At home: stop the medicine and get a blood test the same day. In hospital, follow agency policy on holding until the CBC is reviewed. Also hold methimazole and report a rash. The danger is agranulocytosis, a severe drop in neutrophils, usually early in treatment. Propylthiouracil carries a higher risk of severe liver injury. Methimazole is avoided in the first trimester. Baseline CBC and liver tests come before the first dose.

A beta-blocker such as propranolol [non-selective beta-blocker] slows the heart and eases tremor meanwhile. Hold for a heart rate or systolic pressure below agency parameters, or new wheeze. Use with caution in asthma. It can mask hypoglycemia. Potassium iodide before surgery: report a rash or other signs of iodine sensitivity.

Radioactive iodine can worsen active eye disease. Afterwards follow the written instructions about distance from children and pregnant people, and avoid pregnancy for the time advised.

Before this slide, ask chapter question 17.` });
  S({ k: "23.2 and 23.3 Emergencies", t: "Storm and coma: call, stay, support", max: 21, body: [
    { cards: [{ h: "Thyroid storm", c: "accent2", b: ["**High fever,** very fast heart rate", "**Agitation,** delirium, seizures", "Vomiting, diarrhea, jaundice", "Triggers: infection, surgery, **stopping antithyroid drugs**"] }, { h: "Myxedema coma", c: "accent3", b: ["**Low temperature, altered mental status**", "**Slow, shallow breathing;** slow heart, low BP", "Low sodium, low glucose", "Triggers: infection, cold, **sedatives, stopping levothyroxine**"] }], dot: true },
    { box: "safety", h: "Every nurse", b: "**Recognize early, call a rapid response, stay.** Myxedema: rewarm with **blankets only**. Active external heat can cause collapse." }], src: "From sections 23.2 and 23.3 of the chapter.",
    n: `Both are treated in critical care. In storm, treatment starts on clinical suspicion. Triggers also include trauma, childbirth and an iodine load. Also call a rapid response for new atrial fibrillation with unstable blood pressure.

RN level: before this slide, ask chapter question 14. Rose Ducharme, 81, stopped levothyroxine three months ago and was given hydromorphone. T 34.6, HR 48, BP 88/52, RR 8 and shallow. Ask which emergency this is and what to do first.

Advanced, optional for PN students. Storm: propylthiouracil or methimazole, then potassium iodide at least one hour later, propranolol, hydrocortisone, fluids, cooling with acetaminophen. Avoid ASA: it raises free hormone levels (Kopp et al., 2026). Myxedema: IV levothyroxine, with IV hydrocortisone until adrenal insufficiency has been excluded; draw cortisol first if it will not delay treatment.` });

  d.part("Neck surgery and calcium");
  S({ k: "23.3 After thyroidectomy", t: "Airway, voice, then calcium", split: .56, max: 21, left: [
    { steps: ["**Airway:** effort, stridor, swelling, **back of the neck**", "**Voice:** ask the client to speak, regularly", "**Calcium:** ask about **tingling,** mouth and fingers", "**Position:** semi-Fowler's, head neutral, hands support the neck"] },
    { box: "key", b: "Some **hoarseness** is common. **Weak, breathy and persisting** suggests nerve injury." }], right: [{ fig: "f6" }], src: "From section 23.3 of the chapter.",
    n: `The parathyroid glands and the recurrent laryngeal nerves lie within millimetres of the surgical field. Injury to both nerves can block the airway.

Low parathyroid function is the most common complication after surgery on both sides of the thyroid (Orloff et al., 2018). Calcium may not reach its lowest point until 24 to 72 hours after surgery, often after the client has gone home. Monitor calcium and PTH as ordered.

Hoarseness from the breathing tube is common. After total thyroidectomy, levothyroxine is started and continued for life.` });
  S({ k: "23.3 Clinical safety", t: "A swelling neck is an airway emergency", max: 22, body: [
    { cards: [{ h: "Warning signs", c: "accent2", b: ["**Swelling or tense neck,** tight dressing", "New trouble **swallowing,** voice change", "**Restless, stridor,** falling SpO₂"] }, { h: "Act", c: "accent5", b: ["**Stay.** Rapid response **and** the surgeon", "**Sit upright, oxygen**", "Follow the **airway protocol**"] }], dot: true },
    { box: "safety", b: "**Do not wait for the SpO₂ to fall.** Stridor and a swelling neck are enough to act on." }], src: "From the Clinical Safety box in section 23.3.",
    n: `Blood collects in a closed space around the trachea. Within minutes pressure can compress the airway and make intubation difficult.

Follow the agency's post-thyroidectomy airway protocol. Current guidance is to keep an emergency box at the bedside with what the responding team needs to open the wound, and emergency airway equipment ready on the unit.` });
  d.q("q11", { k: "Prioritize · RN", t: "Whom do you assess first?", why: [["C", "A tight neck and new trouble swallowing suggest an **expanding hematoma**"], ["Not A", "Constipation is **expected** in hypothyroidism and not urgent"], ["Not B", "Needs lubrication and comfort. **Vision loss** would be urgent"], ["Not D", "Mild high calcium with fatigue is **expected** and stable"]],
    n: `Give students 30 seconds alone, then ask for a show of hands before anyone explains.`,
    na: `Airway threats come first. A hematoma can obstruct the airway within minutes. Ask: what would you do in the next 60 seconds? Stay, call the rapid response and the surgeon, sit the client upright, apply oxygen.` });
  S({ k: "23.3 Scope in practice", t: "Predictable with the RPN, high-risk with the RN", max: 21, body: [
    { table: [["Client", "Usual care provider"], ["Stable hypothyroidism, long-standing dose, elective procedure", "**RPN**"], ["Day 2 after thyroidectomy, airway clear, calcium in range", "**RPN,** RN consultation if cues change"], ["**First 24 hours** after total thyroidectomy", "**RN,** RPN contributes to monitoring"], ["Suspected storm or myxedema coma, **IV calcium,** new atrial fibrillation", "**RN,** critical care as needed"]], w: [7.4, 4.6], less: 0 },
    { box: "scope", h: "RPNs consult for", b: "**Stridor, neck swelling,** tight dressing; worsening voice; **tingling;** low calcium; fast or **new irregular** rhythm; **rising temperature with agitation or confusion;** less alert" }], src: "From Table 23.11 and the Scope in Practice box. See also College of Nurses of Ontario (2026c).",
    n: `Each nurse confirms their authority, their competence and a practice context that supports the activity.

The day 2 client is on oral supplements and preparing for discharge. Consulting does not replace a rapid response: stridor or a swelling neck needs one at once. Also consult for a positive Chvostek or Trousseau sign and a heart rate above agency parameters.

Unregulated care providers may measure vital signs and intake and output where policy allows. Say exactly which results to report right away; assessment and decisions stay with the nurse (College of Nurses of Ontario, 2025).` });
  S({ k: "23.3 Equity and cultural safety", t: "Care that is 600 km away", max: 22, body: [
    { cards: [{ h: "Barriers people report", c: "accent4", b: ["Hard to get a **specialist referral**", "No transportation, **high travel costs**", "**Racism** in health care, concerns **dismissed**"] }, { h: "What you can do", c: "accent5", b: ["Ask about **travel, escorts and costs**", "**Local blood draws,** virtual visits, written plans", "Take symptoms **seriously** and document them", "Respect **traditional medicines**"] }], dot: true },
    { box: "ask", b: "Jessie Morin, 34, is Métis: “The last time I went south for care, nobody listened to me.” What do you say?" }], src: "Source: Statistics Canada (2024), for the barriers. Responses from section 23.3.",
    n: `Before this slide, ask chapter question 19.

First Nations, Métis and Inuit people report these barriers. They must be understood in the context of past and present colonialism (National Collaborating Centre for Indigenous Health, 2019). Connect clients with Indigenous health navigators where available.

Points to listen for: say you are sorry it happened, ask Jessie to tell you about it, and plan together. Avoid reassurance that the team is different, choosing for Jessie, or predicting missed visits. Jessie and the endocrinologist are choosing between radioactive iodine and surgery.` });
  S({ k: "23.4 Calcium balance", t: "Calcium falls, parathyroid hormone brings it back", split: .55, max: 21, left: [
    { ul: ["**PTH** acts on **bone, kidney** and, through vitamin D, the **gut**", "In parathyroid disease, **phosphate** generally moves the **opposite** way", "**Low magnesium** blocks PTH: replace it, or calcium will not correct"] },
    { table: [["Test", "Adult range"], ["Calcium, total", "2.10–2.50 mmol/L"], ["Calcium, ionized", "1.15–1.35 mmol/L"], ["Magnesium", "0.65–1.05 mmol/L"]], w: [4, 5], less: 0 }], right: [{ fig: "f7" }], src: "From section 23.4 of the chapter. On ranges: Royal College of Physicians and Surgeons of Canada (2018).",
    n: `Ionized calcium is the active form and drives symptoms. PTH 1.1 to 6.9 pmol/L.

Going Deeper, RN required and PN optional: when albumin is low, total calcium falls although ionized calcium may be normal. Corrected calcium = total + 0.02 × (40 − albumin). Example: 1.96 with albumin 25 gives 2.26, within range. It is only an estimate, so measure ionized calcium directly when the result will change treatment.` });
  S({ k: "23.4 High calcium", t: "Stones, bones, groans and moans", max: 21, body: [
    { cards: [{ h: "Stones", c: "accent4", b: ["Flank pain, blood in urine", "**Thirst, dehydration**"] }, { h: "Bones", c: "accent3", b: ["Bone pain, **fractures**"] }, { h: "Groans", c: "accent5", b: ["Nausea, **constipation,** abdominal pain"] }, { h: "Moans", c: "accent2", b: ["Fatigue, low mood, **confusion**"] }], dot: true },
    { cards: [{ h: "Care", c: "accent3", b: ["**Fluids** unless restricted; prevent falls", "Surgery is the **only cure** for primary disease"] }, { h: "Severe", c: "accent2", b: ["**IV 0.9% sodium chloride first,** cardiac monitor", "**Digoxin** toxicity is more likely"] }], dot: true }], src: "From section 23.4 of the chapter. On surgery: Bilezikian et al. (2022).",
    n: `Primary hyperparathyroidism: high calcium with a PTH that is high or inappropriately normal, usually from one benign adenoma. Most cases are found on routine bloodwork.

The heart: shortened QT, bradycardia, heart block. Report new confusion and severe epigastric pain.

Severe hypercalcemia: after volume, a drug that stops bone breakdown, such as zoledronic acid [bisphosphonate]: report reduced urine output. Furosemide only after volume is restored. Strict intake and output, frequent neurological checks.

After parathyroidectomy calcium can fall sharply: hungry bone syndrome. Airway and voice checks are the same as after thyroid surgery.

Before this slide, ask chapter question 18.` });
  S({ dark: true, k: "Amira Haddad · day 1 after surgery, 06:30", t: "“Pins and needles” in her lips and fingers", max: 21, body: [
    { vit: [["Ionized calcium", "0.96", "1.15–1.35", "bad"], ["PTH", "0.4", "1.1–6.9", "bad"], ["Magnesium", "0.58", "0.65–1.05", "bad"], ["Phosphate", "1.62", "1.0–1.5", "bad"], ["QTc", "498 ms", "12-lead ECG", "bad"]] },
    { p: "It began about 05:00. She is anxious and rubbing a **cramp in her right hand**. When the BP cuff inflates, her **hand flexes at the wrist**. Neck soft, **no stridor,** voice unchanged. RR 20, HR 92, SpO₂ 97%." },
    { box: "ask", b: "What has happened? What could happen next? Give the SBAR to the resident." }],
    n: `Total calcium 1.84, albumin 39, normal. Tapping in front of her ear makes her upper lip twitch.

Answers (chapter questions 4 and 5): loss of parathyroid hormone after gland injury or removal. The urgent concern is laryngospasm, seizure or a ventricular dysrhythmia from a further fall in ionized calcium. Her neck is soft, so this is not a hematoma.

SBAR, points to listen for. S: tingling in her lips and fingertips since 05:00, a hand cramp, positive Trousseau and Chvostek signs, day 1 after total thyroidectomy. B: Graves disease; ionized calcium 0.96, PTH 0.4, magnesium 0.58, QTc 498; airway clear. A: symptomatic hypocalcemia with a prolonged QT interval, could get worse quickly. R: come now; treatment orders; how often to recheck bloodwork.

RN level, chapter question 6: why magnesium as well as calcium?` });
  S({ k: "23.4 Low calcium", t: "Tingling comes before the spasm", split: .52, max: 21, left: [
    { cards: [{ h: "Early", c: "accent4", b: ["**Tingling:** mouth, fingers, toes; cramps, anxiety", "**Trousseau:** cuff up, hand spasms", "**Chvostek:** tap the face, lip twitches"] }, { h: "Severe: rapid response", c: "accent2", b: ["**Stridor,** noisy breathing", "**Seizure**", "**New dysrhythmia**"] }], cols: 1, dot: true },
    { box: "safety", b: "**After neck surgery: tingling or a long QT? Notify the provider immediately.**" }], right: [{ fig: "f8" }], src: "From section 23.4 of the chapter.",
    n: `Trousseau: inflate the cuff above systolic pressure for up to three minutes and watch for carpal spasm. Chvostek: tap the facial nerve just in front of the ear.

Notify the most responsible provider immediately for tingling, a positive sign, a calcium result below range or a prolonged QT interval after neck surgery. A long QT raises the risk of dangerous ventricular dysrhythmias.

Before this slide, ask chapter question 3: which of Amira's findings come from low calcium? Afterwards, try question 16: high or low calcium?` });
  S({ k: "23.4 Clinical safety", t: "Give IV calcium slowly, on a monitor", max: 21, body: [
    { table: [["Check", "Why"], ["**The product:** gluconate, **not chloride**", "Chloride delivers **far more calcium** per mL"], ["**Diluted, slow,** continuous **ECG**", "Too fast: **slow heart, low BP,** dysrhythmia"], ["**On digoxin?**", "Calcium greatly raises the risk of **toxicity**"], ["**The vein:** patent, preferably large, checked often", "Leaks damage tissue. **Stop** at swelling or pain"], ["**Never with** phosphate or bicarbonate", "It **precipitates** in the line"]], w: [5.6, 6.4], less: 0 },
    { box: "key", h: "Wrong product in your hand?", b: "**Do not hang it.** Get the right one and **report the near miss**." }], src: "Sources: NHS Lanarkshire Area Drug and Therapeutics Committee (2025), for the calcium products; College of Nurses of Ontario (2026b), for reporting. Other checks from section 23.4.",
    n: `Calcium gluconate [calcium salt]. Independent double check if your agency requires one. Stop and report bradycardia, hypotension or IV site swelling. Recheck calcium at the ordered intervals: overcorrection harms the kidneys.

Magnesium sulfate IV [electrolyte replacement]: hold and report loss of reflexes or slowed breathing. Infusion-rate errors cause toxicity. It is a high-alert medication: follow the agency's independent double check.

Mild low calcium after surgery: oral calcium carbonate, with calcitriol when PTH is low.

Advanced, optional for PN students: 10 to 20 mL of 10% calcium gluconate in 50 to 100 mL of 5% dextrose or 0.9% sodium chloride over about 10 minutes, with ECG monitoring, then an infusion.

RN level: before this slide, ask chapter questions 7 and 20; afterwards, question 21. The calculation: 120 mL over 10 minutes is 720 mL/h.` });
  S({ dark: true, k: "Amira Haddad · after treatment, day 1 to day 2", t: "Is the treatment working?", max: 21, body: [
    { table: [["", "06:00", "12:00", "16:00", "20:00", "Day 2, 06:00"], ["Ionized calcium (1.15–1.35)", "**0.96**", "1.08", "1.11", "1.13", "**1.17**"], ["QTc", "**498 ms**", "466 ms", "", "", "442 ms"], ["Tingling, cramps", "**Yes**", "No", "No", "No", "No"]], w: [3.8, 1.5, 1.5, 1.4, 1.4, 2.4], less: 0 },
    { box: "ask", b: "What does the trend show? She goes home on levothyroxine, calcium and calcitriol. What must she keep apart, and when does she call 911?" }],
    n: `Answers. The trend shows that treatment is working: ionized calcium rose at every check and is now in range, the QTc has shortened and the symptoms have gone (chapter question 8).

Keep calcium at least 4 hours apart from the thyroid pill (chapter question 9). Go for blood tests on the dates given. For tingling or cramps: take the extra dose as the care team directed and call them.

Call 911 if hands or feet spasm and will not relax, there is trouble breathing or noisy breathing, or a seizure.

Magnesium on day 2 is 0.78, normal. Low calcium after surgery is often temporary.` });

  d.part("Adrenal disorders");
  S({ k: "23.5 Adrenal cortex", t: "Steroid drugs switch off the body's own supply", split: .56, max: 21, left: [
    { ul: ["**Cortisol:** glucose, blood pressure, stress response", "**Aldosterone:** keeps sodium and water, loses potassium", "Illness and surgery **should raise** cortisol"] },
    { box: "safety", h: "Long-term prednisone or dexamethasone", b: "ACTH and the client's own cortisol are **suppressed**. **Taper. Never stop suddenly.**" }], right: [{ fig: "f10" }], src: "From section 23.5 of the chapter. On tapering: Beuschlein et al. (2024).",
    n: `Too much cortisol reshapes the body over months. A sudden lack can kill within hours. Because so many clients take glucocorticoids, every nurse will meet both problems.

At least 1% of the population uses long-term glucocorticoids and is at risk (Beuschlein et al., 2024). After they stop, the axis can stay suppressed for months.

Primary aldosteronism, too much aldosterone, is a common and rarely looked for cause of hypertension, sometimes with low potassium. Treatment is surgery for one-sided disease, or spironolactone: hold and report potassium above range. The risk is greater with ACE inhibitors or kidney disease.` });
  S({ k: "23.5 Cushing syndrome", t: "Too much cortisol thins skin, muscle and bone", split: .56, max: 21, left: [
    { ul: ["Most common cause: **glucocorticoid drugs**", "Round face, **thin arms and legs,** purple striae", "**High glucose, high BP,** low potassium", "Weak muscles, **fractures**"] },
    { box: "safety", h: "Infection can hide", b: "**Do not rely on fever.** Inspect wounds and lines closely; report **subtle** redness, drainage or pain." }], right: [{ fig: "f11" }], src: "From section 23.5 of the chapter.",
    n: `Ask about every form of glucocorticoid: tablets, inhalers, joint injections, creams and over-the-counter products. On darker skin, striae may look darker than the skin nearby, and facial redness may not show: look for fullness.

Nursing priorities: prevent and detect infection early, control glucose and blood pressure, protect fragile skin, prevent falls and fractures, support body image and mood.

Tests: late-night salivary cortisol, 24-hour urine free cortisol, overnight 1 mg dexamethasone suppression. For the 24-hour urine: discard the first void, then collect every void for 24 hours, kept cold; restart if one is missed.

Treatment: reduce the drug slowly, or remove the tumour. After successful surgery cortisol falls suddenly, so replacement is needed, sometimes for many months.

On prednisone, report signs of infection, high glucose and black stools.

Before this slide, ask chapter question 29. Then try question 30.` });
  S({ k: "23.5 Adrenal insufficiency", t: "Too little cortisol: low BP, low sodium, low glucose", max: 20, body: [
    { table: [["", "Primary (Addison)", "Secondary, or from steroid drugs"], ["The problem", "**Adrenal cortex destroyed**", "**No ACTH signal**"], ["What is lost", "Cortisol **and aldosterone**", "**Cortisol;** aldosterone largely kept"], ["Potassium", "**High**", "Usually not high"], ["Skin", "**Darkened,** also gums and creases", "Not darkened"], ["Replace", "Hydrocortisone **and fludrocortisone**", "Glucocorticoid"]], w: [2.2, 4.9, 4.9], less: 0 },
    { box: "key", h: "Both", b: "Fatigue, weight loss, nausea, **dizzy on standing**. **Vomiting is a warning of crisis** in a known client." }], src: "From section 23.5 of the chapter.",
    n: `In primary disease the client may crave salt: do not restrict it. Hydrocortisone 15 to 25 mg a day in two or three doses, the largest on waking (Bornstein et al., 2016). Fludrocortisone [mineralocorticoid]: report hypertension, edema or low potassium.

Diagnosis: an 8 a.m. cortisol, low; ACTH is high in primary disease. Note any glucocorticoid taken in the past 24 hours.

In older adults crisis may present as falls, confusion or "failure to thrive." Hydrocortisone is the preferred replacement in children and pregnancy. Dexamethasone is avoided in pregnancy because it crosses the placenta.` });
  S({ dark: true, k: "Leonard Bissonnette · Case 2, emergency department", t: "Vomiting for three days, “not making sense”", max: 21, body: [
    { vit: [["Blood pressure", "86/52", "after 1 L", "bad"], ["Heart rate", "116", "", "bad"], ["Temperature", "38.0 °C", "", "bad"], ["Sodium", "129", "135–145", "bad"], ["Glucose", "3.3", "4.0–11.0", "bad"], ["Potassium", "4.6", "3.5–5.1"]] },
    { p: "Leonard, 67, has taken **prednisone 10 mg daily for 14 months**. He has not kept it down for **two days**. He is drowsy and knows only his own name." },
    { box: "ask", b: "Why is his pressure still low after a litre of fluid? What does he need now, before any result comes back?" }],
    n: `His first BP was 84/50. RR 22, SpO₂ 95%, creatinine 132, abdomen tender.

Answers (chapter questions 22 and 23): adrenal crisis from interrupted glucocorticoid therapy with a suppressed axis. Give the ordered hydrocortisone 100 mg IV now, without waiting for the cortisol result.

His normal potassium fits: aldosterone is largely preserved when the cause is a steroid drug.

He is drowsy with a glucose of 3.3, which is Level 3 hypoglycemia: dextrose at once.` });
  S({ k: "23.5 Adrenal crisis", t: "Hydrocortisone first, results later", max: 21, body: [
    { steps: ["**Hydrocortisone 100 mg IV or IM** immediately", "**IV fluid** resuscitation", "**Low glucose:** treat at once, recheck in 15 minutes", "**Continue** hydrocortisone, 200 mg over 24 hours", "**Look for the trigger:** gastroenteritis, infection, surgery, a missed dose"] },
    { box: "safety", h: "Think of it", b: "**Unexplained low BP, low glucose, vomiting or confusion** in anyone on long-term glucocorticoids: “could this be adrenal crisis?”" }], src: "Source: Bornstein et al. (2016), for doses.",
    n: `Hydrocortisone [corticosteroid] is given on an order or a directive: call a rapid response or the most responsible provider at once and have it ready. It continues by continuous infusion or divided doses. Check capillary glucose first. Draw cortisol and ACTH before the first dose only if it will not delay treatment.

Low glucose with drowsiness or confusion, with IV access: 10 to 25 g, which is 20 to 50 mL of 50% dextrose, IV over 1 to 3 minutes (Lega et al., 2023).

Expect hypotension that responds poorly to fluids alone, vomiting, abdominal pain, confusion, fever, low sodium and low glucose; in primary disease, high potassium.

Later that day Leonard is dizzy on standing, 108/64 lying and 94/58 standing: chapter question 25, fall prevention. The handover: question 24.` });
  S({ k: "23.5 Clinical safety", t: "The dose you must not miss", max: 22, body: [
    { cards: [{ h: "Never", c: "accent2", b: ["Stop or hold **without an order**", "Hold a dose for **NPO** status without a specific order", "Let the supply **run out**"] }, { h: "Always", c: "accent5", b: ["**Vomiting, diarrhea or cannot take it? Notify immediately** for an injected dose", "Before surgery: **confirm the stress-dose plan**", "In handover: **say when the next dose is due**"] }], dot: true },
    { box: "teach", h: "Sick-day rules", b: "Fever or in bed: **raise the dose as the plan says**. Cannot keep pills down: **emergency injection, then emergency department or 911**." }], src: "From the Clinical Safety and Patient Education boxes in section 23.5.",
    n: `This applies to long-term glucocorticoids and to replacement therapy. If the client is NPO, ask the prescriber how the dose will be given, for example as IV hydrocortisone.

Teach: always wear medical identification, carry the steroid emergency card, and tell every health care provider, dentist and surgeon. At the hospital, tell staff "I have adrenal insufficiency and need hydrocortisone right away." Contact the care team when the dose is raised.

Before this slide, ask chapter question 27.` });
  S({ dark: true, k: "Leonard Bissonnette · two weeks after discharge", t: "“I'm scared to go to our camp up north”", max: 22, body: [
    { quote: "Since that night I'm scared to go to our camp up north. It's two hours from a hospital. Maybe I should just stay home from now on.", by: "Leonard, 67. His daughter looks worried." },
    { box: "ask", h: "Role play in threes: nurse, Leonard, daughter", b: "What do you say first? Then build a plan together that lets him go." }],
    n: `Points to listen for (chapter question 28): name the fear and ask what worries him most before planning. Do not say there is nothing to worry about, tell him to stay home, or hand the decision to his daughter.

The plan: the injectable hydrocortisone kit and who can use it, the steroid emergency card and medical identification, the sick-day rules, enough prednisone, and where to get help near the camp. The aim is that fear does not shrink his life.` });
  S({ k: "23.6 Pheochromocytoma", t: "Alpha before beta", max: 21, body: [
    { cards: [{ h: "Suspect it", c: "accent4", b: ["**Headache, sweating, palpitations** in episodes", "**High BP,** constant or in episodes", "Often mistaken for **panic attacks**"] }, { h: "After the tumour is out", c: "accent3", b: ["**Low BP** and **low glucose**", "Watch both closely for **24 to 48 hours**"] }], dot: true },
    { box: "safety", h: "Before surgery", b: "**Alpha-blocker first,** 7 to 14 days. A **beta-blocker given first** can trigger a **hypertensive crisis:** clarify the order." },
    { box: "safety", h: "Hands off", b: "**No deep abdominal palpation:** pressure on the tumour can release a surge." }], src: "Source: Lenders et al. (2014).",
    n: `A tumour of the adrenal medulla that secretes catecholamines. Alpha-blockers: doxazosin or, where it can be obtained, phenoxybenzamine. If a beta-blocker is given first, the beta-2 widening of vessels is lost, and catecholamines act on alpha receptors unopposed. A beta-blocker is added only after adequate alpha-blockade, if needed for tachycardia. Metoclopramide, morphine, tricyclic antidepressants and glucocorticoids can also trigger an episode. A high-sodium diet and generous fluids refill blood volume.

Test: plasma free metanephrines, lying down for at least 30 minutes before the draw, or a complete 24-hour urine. About one-third are inherited, so genetic testing is considered.

Call a rapid response for very high blood pressure with severe headache, chest pain, visual changes, confusion or signs of stroke, and for hypotension or shock after removal. Removal of both adrenal glands means lifelong replacement.

RN level: before this slide, ask chapter questions 31 and 32.` });

  d.part("Pituitary and water balance");
  S({ k: "23.7 Pituitary tumours", t: "Too much of one hormone, too little of others", split: .6, max: 20, left: [
    { table: [["Tumour makes", "What you see"], ["**Prolactin,** most common", "No periods, milk discharge, low libido, infertility"], ["**Growth hormone**", "**Acromegaly:** larger hands, feet, jaw; sleep apnea, diabetes"], ["**ACTH**", "Cushing disease"], ["**No active hormone**", "Pressure: headache, **side vision lost**"]], w: [3.8, 6.2], less: 0 },
    { box: "safety", h: "Rapid response", b: "**Sudden severe headache with vision loss:** possible bleeding into the tumour" }], right: [{ fig: "f15" }], src: "From section 23.7 of the chapter.",
    n: `Ask about bumping into objects or missing things to the side, double vision, and changes in ring or shoe size. The lost outer fields of both eyes are bitemporal hemianopia, from pressure on the optic chiasm.

Bleeding into the tumour is pituitary apoplexy; it also brings acute adrenal insufficiency.

Prolactinoma: cabergoline [dopamine agonist] is first-line; dizziness can occur at the start. Antipsychotics commonly raise prolactin; do not stop them without the prescriber. Acromegaly: surgery is the main treatment; the large tongue and airway make anesthesia harder.

Hypopituitarism: when ACTH and TSH are both low, the glucocorticoid is started before thyroid hormone, or adrenal crisis can follow.` });
  S({ k: "23.7 After surgery through the nose", t: "Eyes, nose, urine and cortisol", max: 21, body: [
    { cards: [{ h: "Eyes and brain", c: "accent3", b: ["Consciousness, pupils, **vision** against baseline", "**New vision loss:** report immediately"] }, { h: "Nose", c: "accent4", b: ["**Clear watery drip** or salty taste: report", "**Do not pack or suction**"] }, { h: "Water", c: "accent5", b: ["Frequent **intake and output**", "**Specific gravity, sodium**"] }], dot: true },
    { box: "teach", h: "Avoid", b: "Blowing the nose, sneezing with the mouth closed, **straining, bending forward, straws**" },
    { box: "safety", h: "Cortisol", b: "Give the ordered **glucocorticoid on time:** ACTH may be impaired." }], src: "From section 23.7 of the chapter.",
    n: `Notify immediately: urine output well above intake with a low specific gravity, or sodium outside the range or changing faster than the ordered target. Seizure or a new drop in level of consciousness: rapid response.

Clear drainage may be cerebrospinal fluid, with a risk of meningitis. Keep the head of the bed elevated and notify the surgeon. New visual loss may signal bleeding.

Comfort: mouth care while nasal packing forces mouth breathing, humidified air.

RN level: before this slide, ask chapter question 35.` });
  S({ k: "23.7 Water balance", t: "Too little ADH floods out, too much holds on", max: 21, body: [
    { table: [["", "AVP deficiency", "SIADH"], ["ADH", "Too little", "Too much"], ["Urine", "**Large volumes, dilute**", "**Low volume, concentrated**"], ["Sodium", "High or high-normal", "**Low**"], ["Danger", "Dehydration, high sodium", "**Brain swelling:** confusion, falls, seizures"], ["Treat", "**Water, desmopressin**", "**Restrict fluids,** treat the cause"]], w: [1.8, 4.9, 5.3], less: 0 },
    { box: "safety", b: "**Vomiting, seizure or reduced consciousness** with low sodium: **rapid response**" }], src: "From Table 23.21 of the chapter.",
    n: `AVP means arginine vasopressin, another name for antidiuretic hormone, ADH. In 2022 central diabetes insipidus was renamed AVP deficiency, because the old name was confused with diabetes mellitus and clients were harmed (Arima et al., 2022).

AVP deficiency: a client who can drink usually keeps sodium near normal. A sedated, confused or NPO client quickly becomes hypernatremic. After desmopressin [vasopressin analogue], drinking large volumes by habit can drop the sodium: teach drinking to thirst. In known AVP deficiency, do not omit or delay a dose: if the client is NPO or the product is not available, notify the prescriber and pharmacy right away.

SIADH causes: brain disorders, pneumonia, small cell lung cancer, selective serotonin reuptake inhibitors, carbamazepine, pain and nausea after surgery. Older adults may show unsteadiness, falls and inattention. Use seizure precautions and daily weights.

Before this slide, ask chapter questions 33 and 36.` });
  S({ k: "23.7 Correcting low sodium", t: "Raise it slowly", split: .42, max: 21, left: [
    { stat: "10 mmol/L", b: "the **maximum** rise in sodium in the **first 24 hours** (chronic hyponatremia)" },
    { box: "safety", h: "Too fast", b: "**Osmotic demyelination:** devastating, often **permanent** brain damage" }], right: [
    { table: [["Time", "Sodium", "Urine"], ["06:00", "116", "30 mL/h"], ["10:00", "120", "40 mL/h"], ["14:00", "122", "250 mL/h, pale"], ["18:00", "124", "**450 mL/h, dilute**"]], w: [2.2, 2.2, 4], less: 0 },
    { box: "ask", h: "RN", b: "This client with **chronic SIADH** had a seizure at 06:00 and received 3% sodium chloride. Is the correction safe?" }], src: "Source: Spasovski et al. (2014), for the limit.",
    n: `The limit applies to chronic hyponatremia. After the first day the limit is 8 mmol/L in each 24 hours.

Answer (chapter question 34, RN): sodium has risen 8 mmol/L in 12 hours and a water diuresis has started, so the 24-hour limit is likely to be passed. Report it now; the team may slow the rise.

Going Deeper, RN required and PN optional: over about 48 hours brain cells adapt by moving solutes out. If sodium then rises quickly, the cells shrink and lose their myelin.

Advanced, optional for PN students: 150 mL of 3% sodium chloride IV over 20 minutes, with sodium checked and a second dose given, repeated twice or until sodium has risen by 5 mmol/L.` });
  S({ k: "23.7 Practice story · SBAR", t: "“It's just the IV fluid coming off”", max: 20, big: true, body: [
    { table: [["SBAR", "What the RN said to the neurosurgery resident"], ["Situation", "“… Mr. Lam in room 12, day 1 after transsphenoidal pituitary surgery. He's had urine output of 420 and 450 mL in the last two hours with a specific gravity of 1.002, and he's very thirsty.”"], ["Background", "“… IV capped at noon. … Morning sodium was 143 mmol/L …”"], ["Assessment", "“… He's alert and his vital signs are stable, but he's losing water faster than he can drink it, and his sodium will rise.”"], ["Recommendation", "“I'd like you to assess him, and I'm requesting a stat serum sodium and osmolality and urine osmolality. …”"]], w: [2.6, 9.2], less: 0 },
    { box: "ask", b: "What do you think is wrong? Which one fact proves the visitor's explanation wrong? What will you watch for once treatment starts?" }], src: "From the Practice Story in section 23.7.",
    n: `A visitor said, "It's just the IV fluid coming off." The RPN measured the specific gravity and told Priya, the RN, right away, because rising output after pituitary surgery was a consultation trigger.

Points to listen for: arginine vasopressin deficiency. The IV had been capped since noon, so it could not explain the urine. After desmopressin, watch for water retention and a falling sodium: intake and output, daily weight, serum sodium.

The stat sodium was 149, high, and osmolality 305, high. By evening his output had dropped.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: in pairs, one student names a surgery or a drug from this chapter; the other names the first thing to check. Then swap.

For next time: Case 1 and Case 2 online, and the practice questions for sections 23.1 to 23.7.`);
  d.closing(["Arima", "Beuschlein", "Bilezikian", "Birtwhistle", "Bornstein", "College of Nurses of Ontario. (2026b)", "College of Nurses of Ontario. (2026c)", "College of Nurses of Ontario. (2025)", "Jonklaas", "Kopp", "Lega", "Lenders", "National Collaborating", "NHS Lanarkshire", "Orloff", "Ross", "Royal College", "Spasovski", "Statistics Canada"]);
};
