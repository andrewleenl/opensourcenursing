// Chapter 13. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch13_.*\.pptx$/.test(f));
exports.caps = {};
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f6", topics: ["Pneumonia: early cues, CURB-65 and priorities", "Preventing hospital-acquired pneumonia; spotting sepsis", "Tuberculosis: isolation, drugs and cultural safety", "Lung cancer, chest tubes and oncologic emergencies"],
    n: `Welcome to Chapter 13. This chapter is about what happens when the lungs' defences fail. In infection, a microorganism gets past the barriers. In lung cancer, years of carcinogen exposure damage the DNA of airway cells.

You are often the first to notice the cues: a rising respiratory rate, new confusion, a falling oxygen saturation, a cough that has lasted too long, or a chest tube that suddenly bubbles.

We follow Frank Doucette, 78, with pneumonia, and Leah Mercier, 64, after lung surgery.

The picture shows a tuberculin skin test: an intradermal injection on the inner forearm that raises a small pale wheal.

Timing for two hours: defences and pneumonia, about 45 minutes; prevention, complications and sepsis, about 20; tuberculosis, about 20; lung cancer, about 35.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Link the **cues of pneumonia** to their causes", "Use **CURB-65** and lab values to judge severity", "Recognize **sepsis and respiratory failure** early", "Apply **airborne precautions** and TB drug safety", "Care for clients with **lung cancer and chest tubes**", "Give **culturally safe** care within RPN and RN roles"], cols: 2 }],
    n: `In full, the chapter asks you to: explain how the normal defences are overcome in bronchitis, viral infection, pneumonia and tuberculosis; use CURB-65 and Canadian SI laboratory values; recognize early deterioration, including sepsis, respiratory failure and pleural complications, and escalate with a structured SBAR report; apply airborne precautions, testing principles and the Canadian Tuberculosis Standards; describe the risk factors and screening criteria for lung cancer in Canada and plan care for diagnostic tests, lung resection, chest tubes and cancer treatment, including oncologic emergencies; and provide culturally safe, equity-informed care while differentiating RPN, RN and unregulated care provider contributions.

Going Deeper boxes are required for RN students and optional for PN students. Advanced boxes are optional for PN students.` });
  S({ dark: true, k: "Mr. Doucette · Case 1, emergency department", t: "“Mixed up” since this morning", max: 22, body: [
    { vit: [["Resp. rate", "28", "", "bad"], ["SpO₂", "88%", "room air", "bad"], ["Temperature", "38.9 °C", "", "bad"], ["Heart rate", "112", "", "bad"], ["Blood pressure", "104/62"]] },
    { p: "Frank Doucette, 78, has had cough and fever for three days. He brings up **rust-coloured** sputum, winces with deep breaths and called his daughter by his late wife's name." },
    { box: "ask", b: "Which finding is the most direct evidence of poor gas exchange? What do you do first?" }],
    n: `He lives with his daughter in a small town. He has hypertension and type 2 diabetes and quit smoking 15 years ago. He had an influenza vaccine last fall but has never had a pneumococcal vaccine. He is oriented to person only and speaks in short phrases. Crackles are heard over the right lower posterior chest.

Answers (chapter questions 1 and 2): the SpO₂ of 88% is the most direct evidence. First: apply oxygen and titrate it to the prescribed target. The specimen, the acetaminophen and the full history come after.

Keep his blood pressure in mind. We come back to it.` });

  d.part("Defences and viral infection");
  S({ k: "Introduction", t: "Five defences, and what weakens each one", max: 20, big: true, body: [
    { table: [["Defence", "What it does", "Weakened by"], ["**Cough and epiglottis**", "Keep material out", "**Stroke, sedation,** alcohol, dementia"], ["**Cilia and mucus**", "Sweep particles up and out", "**Tobacco smoke,** influenza"], ["**Macrophages**", "Engulf microbes in the alveoli", "Being overwhelmed"], ["**Inflammation**", "Brings in neutrophils", "It also makes capillaries **leak**"], ["**Adaptive immunity**", "Targets organisms; contains **TB**", "HIV, high-dose corticosteroids, biologics, malnutrition"]], w: [3.2, 4.3, 4.7], less: 0 }], src: "From the introduction to the chapter.",
    n: `Inflammation is a defence, but it also explains fever, tachycardia and the rise in white blood cells.

Two gas-exchange patterns matter. In V/Q mismatch, some alveoli get too little air for their blood flow, as in patchy pneumonia. Oxygen usually helps. In a shunt, blood flows past alveoli with no air at all, as when a lobe is filled with exudate. Oxygen helps less.

In early pneumonia, the client breathes faster, so carbon dioxide is often normal or low. A rising carbon dioxide level in a client who was breathing rapidly is a sign of tiring and impending respiratory failure.

Ask: which of these defences are weak in Mr. Doucette?` });
  S({ k: "13.1 Bronchitis and viruses", t: "Is it only bronchitis?", max: 20, big: true, body: [
    { table: [["Illness", "Know this", "Prevent or treat"], ["**Acute bronchitis**", "Cough for 1 to 3 weeks. Vital signs usually **normal**", "Fluids, rest, no smoke"], ["**Influenza**", "Sudden fever, aches. Can lead to **bacterial pneumonia**", "Yearly vaccine. Oseltamivir, best **within 48 hours**"], ["**RSV**", "Pneumonia in older adults", "Vaccine programs from age 75, or 65 to 74 at increased risk"], ["**COVID-19**", "Can affect both lungs; ARDS", "Nirmatrelvir/ritonavir within **5 days;** many interactions"]], w: [2.5, 5, 4.7], less: 0 },
    { box: "safety", b: "Persistent fever, fast breathing, low SpO₂ or focal crackles point to **pneumonia**. They need a provider assessment." }], src: "Sources: National Advisory Committee on Immunization (2026a, 2026b); Public Health Ontario (2024); Ontario Health (2024).",
    n: `ARDS is acute respiratory distress syndrome. RSV is respiratory syncytial virus.

Discoloured sputum alone does not prove bacterial infection. Antibiotics do not speed recovery from acute bronchitis and are not recommended (Choosing Wisely Canada, n.d.).

In hospital, use droplet and contact precautions for suspected or confirmed influenza, RSV or COVID-19, and do not wait for the test result (Provincial Infectious Diseases Advisory Committee, 2012).

A typical story: the client starts to recover from influenza, then several days later has a new fever, productive cough and shortness of breath.

Influenza vaccine: everyone 6 months and older without contraindications, every year. Adults 65 and older should be offered high-dose, adjuvanted or recombinant vaccine. Pneumococcal vaccine: one dose of Pneu-C-20 or Pneu-C-21 for all adults 65 and older and for younger adults at increased risk (National Advisory Committee on Immunization, 2024). RSV programs also cover adults 18 and older in nursing homes and some others at high risk.

Antivirals are recommended for people with influenza-like illness who are at higher risk of complications, severely ill or in hospital. Oseltamivir [neuraminidase inhibitor] is still given after 48 hours to people who are severely ill or in hospital. The dose is reduced in kidney impairment. Take it with food; notify for new confusion or behaviour change. Nirmatrelvir/ritonavir [SARS-CoV-2 protease inhibitor with a booster] is for adults with mild to moderate COVID-19 at high risk of severe outcomes. High-alert: serious interactions with some anticoagulants, antiarrhythmics, statins and immunosuppressants. A pharmacist interaction check comes before the first dose.

Discuss chapter question 10: "Isn't it too late for that medicine?"` });

  d.part("Community-acquired pneumonia");
  S({ k: "13.2 Why it happens", t: "From a sip of saliva to a solid lung", max: 22, split: .52, left: [
    { steps: ["**Microaspiration:** mouth bacteria reach the alveoli", "**Alarm:** macrophages release cytokines", "**Flooding:** fluid, cells and fibrin fill the air spaces", "**Gas exchange fails:** low oxygen, faster breathing", "**Spill-over:** fever, low blood pressure, **sepsis**"] }], right: [
    { fig: "f3" }], src: "From section 13.2 of the chapter.",
    n: `The consolidation you see in the circle is exudate in the right middle lobe. Consolidated lung looks white where air-filled lung should look dark.

Community-acquired pneumonia develops in people who have not recently been in hospital, or within the first 48 hours after admission. Streptococcus pneumoniae is still the most common bacterial cause, but in many clients no organism is ever found.

Risk factors. Not modifiable: age 65 and older or under 2, chronic lung, heart, kidney or liver disease, diabetes, impaired swallowing, immunodeficiency. Modifiable: smoking, heavy alcohol use, sedating medications, poor oral hygiene, immobility, missed vaccines. Social: crowded housing, homelessness, low income, congregate living.

Solid lung carries sound well and does not resonate. That is why you hear bronchial breath sounds and dullness to percussion (chapter question 3).` });
  S({ k: "13.2 Early cues", t: "Watch the breathing rate and the thinking", max: 22, body: [
    { cards: [{ h: "In the lung", c: "accent3", b: ["**Fast breathing,** low SpO₂", "Crackles, bronchial sounds", "Cough, sputum, **pain on breathing in**"] }, { h: "In the body", c: "accent4", b: ["Fever, chills, fast heart rate", "**New confusion**", "Late: low blood pressure, little urine, mottled skin"] }], dot: true },
    { box: "key", h: "Older adults may have little or no fever", b: "Look for confusion, a **fall,** no appetite, “not being themselves.” Compare with **their** baseline." }], src: "From sections 13.1 and 13.2 and Table 13.4 of the chapter.",
    n: `A rising respiratory rate and new confusion are often the earliest cues that pneumonia is getting worse. Count for a full minute. A temperature of 37.4 °C can be significant in a person whose usual temperature is 36.2 °C. Ask the family how the client usually thinks and moves.

Low blood pressure, low urine output or mottled skin: escalate immediately and prepare for cultures, fluids and antibiotics.

In darker skin, mottling and cyanosis are harder to see. Feel for cool skin, check capillary refill, and look at the oral mucosa, tongue, conjunctivae and nail beds. A pulse oximeter can read falsely high in people with darker skin (Chapter 12, section 12.5).

Ask about onset, sputum, chest pain, recent hospital stays or antibiotics, choking with meals, smoking, alcohol, TB contacts and vaccines.

Tests: a chest X-ray showing a new infiltrate with compatible symptoms confirms the diagnosis. Collect a deep-cough sputum specimen, not saliva, ideally before antibiotics. Draw two sets of blood cultures before the first antibiotic dose when this does not delay treatment. Report a very high or very low white cell count, and a lactate above 2.0 mmol/L immediately.

Discuss chapter question 18: an 84-year-old with two falls, "isn't herself," T 37.4 °C, RR 26.` });
  S({ k: "13.2 CURB-65", t: "One point each. How sick is this client?", max: 22, split: .52, left: [
    { table: [["", "One point for"], ["**C**", "New **confusion**"], ["**U**", "**Urea** above 7 mmol/L"], ["**R**", "**Respiratory rate** 30 or more"], ["**B**", "**BP:** systolic below 90, or diastolic 60 or less"], ["**65**", "Age **65** or older"]], w: [1, 5], less: 0 }], right: [
    { cards: [{ h: "The score", c: "accent3", b: ["**0 or 1:** generally treated at home", "**2:** supports hospital care", "**3 or more: severe.** Close monitoring, assess for intensive care"] }], dot: true },
    { box: "key", b: "No score replaces **your assessment** of the client in front of you." }], src: "Source: Lim et al. (2003).",
    n: `The higher the score, the higher the risk of death.

Do the next slide straight after this one: students calculate Mr. Doucette's score.` });
  S({ dark: true, k: "Mr. Doucette · one hour later", t: "Work out his CURB-65", max: 22, body: [
    { vit: [["Urea", "9.6", "2.9–8.2", "bad"], ["Lactate", "2.9", "0.5–2.5", "bad"], ["Resp. rate", "28"], ["Blood pressure", "104/62"], ["SpO₂", "93%", "on oxygen"]] },
    { p: "He is 78 and still **oriented to person only**. White cells 17.8, creatinine 128, sodium 133. The X-ray shows a solid right lower lobe." },
    { box: "ask", b: "What is his score? His blood pressure has not scored. Why should you still worry about it?" }],
    n: `Units: white blood cells 17.8 × 10⁹/L (HIGH), creatinine 128 µmol/L (50 to 110, HIGH), sodium 133 mmol/L (LOW).

Answer (chapter question 5): 3. One point each for confusion, urea above 7 mmol/L, and age. RR 28 is below 30. BP 104/62 is not below 90 systolic and the diastolic is not 60 or less. A score of 3 is severe.

He has hypertension, so 104 may be low for him. With a raised lactate, creatinine and confusion, think of sepsis before the pressure drops below 90.

Chapter question 4: which findings show the body-wide effects of the infection? Lactate, creatinine, heart rate and white cells. The consolidation and bronchial sounds are local.` });
  S({ k: "13.2 Nursing priorities", t: "Oxygen to a target, then watch for sepsis", max: 22, split: .58, left: [
    { steps: ["**Gas exchange:** sit up, oxygen, deep breathing, cough", "**Sepsis:** vital signs, thinking, urine, lactate. **No delay** to the first antibiotic", "**Fluids and fever:** intake and output", "**Rest,** then early walking", "**Teaching** from day one"] },
    { box: "safety", b: "Prescribed target. Do **not** let SpO₂ rise **above 96%**." }], right: [{ fig: "f4" }], src: "Source: Siemieniuk et al. (2018), for the oxygen limit.",
    n: `These are in ranked order. Hypoxemia is the most immediate threat, but too much oxygen also causes harm. Clients at risk of retaining carbon dioxide, such as many clients with COPD, are prescribed a lower target range (see Chapter 14).

Give analgesia so the client can breathe deeply and cough. Encourage fluids unless restricted. Suction only when the client cannot clear secretions. Use your agency's early warning score. Give antipyretics for comfort. Older adults lose strength quickly in bed.

Clinical judgment box, for discussion. Mrs. Kaur, 81, was admitted overnight. At 0800 she is drowsy, RR 26 (24 at 0400), HR 108, BP 98/58, SpO₂ 90% on 2 L/min. Is she just tired after a bad night? No: suspect worsening gas exchange and possible early sepsis. Increase oxygen to the target range, sit her upright, check her CURB-65 elements, notify the provider using SBAR or call the rapid response team if criteria are met, anticipate a lactate, blood cultures and a fluid bolus, and reassess within 30 to 60 minutes. If her breathing, blood pressure, alertness and saturation do not improve, escalate again.

Calculation (chapter question 14): ceftriaxone 1 g from a vial at about 100 mg/mL is 10 mL.` });
  S({ k: "13.2 Medications", t: "What to watch with each antibiotic", max: 20, big: true, body: [
    { table: [["Medication", "Watch", "Hold or notify"], ["**Amoxicillin, ceftriaxone**", "Allergy history, diarrhea", "Hives, wheeze, swelling: **anaphylaxis.** Frequent watery stools"], ["**Azithromycin**", "ECG if at risk, potassium, magnesium", "**Prolonged QTc,** palpitations, fainting"], ["**Levofloxacin**", "QTc, glucose, thinking", "**Tendon pain,** confusion, low or high glucose"], ["**Doxycycline**", "Take **upright** with a full glass of water", "Trouble swallowing, chest pain"], ["**Vancomycin**", "Drug levels, creatinine. Infuse **slowly**", "Rising creatinine. Flushing or upper-body rash: **slow it, notify**"]], w: [3.2, 4.4, 4.6], less: 0 }], src: "From Table 13.7 of the chapter.",
    n: `Classes: amoxicillin [aminopenicillin antibiotic]; ceftriaxone [third-generation cephalosporin]; azithromycin [macrolide antibiotic]; levofloxacin [fluoroquinolone antibiotic]; doxycycline [tetracycline antibiotic]; vancomycin [glycopeptide antibiotic].

Ceftriaxone has a small cross-reactivity with penicillin allergy. Frequent watery stools may be Clostridioides difficile. Do not give ceftriaxone at the same time through the same line as a calcium-containing fluid such as Ringer's lactate: use a separate line, or flush the line well between them (SteriMax Inc., 2024). Separate doxycycline from antacids, iron and calcium, and teach protection from the sun.

Piperacillin-tazobactam [extended-spectrum penicillin with beta-lactamase inhibitor] is used for hospital-acquired and ventilator-associated pneumonia; the dose is adjusted for kidney function. Check allergies; hold and notify for anaphylaxis.

In hospital, non-severe pneumonia is often treated with ceftriaxone plus azithromycin, or levofloxacin alone. For outpatients and for clients in hospital with non-severe pneumonia who become clinically stable, the updated American Thoracic Society guideline suggests fewer than five days of antibiotics, with a minimum of three days. Severe pneumonia is treated for five days or more (Jones et al., 2026).` });
  S({ k: "13.2 Red flags", t: "When pneumonia is getting worse", max: 22, body: [
    { cards: [{ h: "Breathing", c: "accent2", b: ["RR **30 or more**", "**Rising oxygen needs,** or below target", "Rising CO₂, falling pH"] }, { h: "Circulation", c: "accent2", b: ["Systolic **below 90**", "Heart rate keeps climbing", "**Low urine;** lactate above 2"] }, { h: "Also", c: "accent4", b: ["New or worse **confusion,** drowsier", "Sudden pleuritic pain", "**Fever after days** of antibiotics", "Coughing blood"] }], dot: true },
    { box: "safety", b: "**Notify the provider promptly,** or call rapid response or critical care outreach by your agency's criteria." }], src: "From section 13.2 of the chapter.",
    n: `Lactate is in mmol/L. The laboratory range goes up to 2.5, so a result above 2 can be printed as normal and still need reporting. The provider is the most responsible provider. Sudden pleuritic pain matters most with diminished breath sounds. New hemoptysis is also on the list.

Fever that persists or returns, worsening pleuritic pain, absent breath sounds and dullness suggest empyema: pus in the pleural space. Antibiotics reach it poorly, so it usually needs a chest tube and sometimes surgery (chapter question 15). A lung abscess causes weeks of fever, weight loss and large amounts of foul-smelling sputum.

If hypoxemia is severe and responds poorly to oxygen, think of ARDS.

Going Deeper, RN required and PN optional: the A–a gradient tells you whether low oxygen comes from the lungs or from breathing too little. The chapter has a worked example.` });
  S({ dark: true, k: "Mr. Doucette · two hours after reaching the unit", t: "The antibiotics have not arrived yet", max: 22, body: [
    { vit: [["Blood pressure", "88/50", "was 104/62", "bad"], ["Heart rate", "124", "", "bad"], ["Resp. rate", "32", "", "bad"], ["SpO₂", "89%", "on 4 L/min", "bad"], ["Urine", "20 mL", "in 2 hours", "bad"]] },
    { p: "He is **drowsy**. His knees are **mottled** and his hands are cool." },
    { box: "ask", b: "What is happening? What is your first action? Name four orders you should be ready for." }],
    n: `Answers (chapter questions 6 to 8). Septic shock: vasodilation and capillary leak are lowering tissue perfusion. The priority is to call the rapid response team and notify the provider using SBAR.

Prepare for: ceftriaxone and azithromycin as soon as possible, within one hour; blood cultures before the first dose if this does not delay it; an IV crystalloid bolus; oxygen to the prescribed target without letting SpO₂ rise above 96%. Do not hold the antibiotics to wait for sputum results. He already met the description of probable sepsis an hour after arrival, so the doses are late: report the missing doses in the same call.

What happened next. Lactate 3.8 fell to 2.6 in three hours, 1.8 the next morning and 1.4 mmol/L at 48 hours. BP 122/70, urine 60 mL/h, and his daughter says he is "back to himself." Crackles and yellow sputum continue: they clear slowly. The lactate is the best single sign that perfusion has recovered (chapter question 9).` });
  S({ k: "13.4 Sepsis", t: "The clock starts when infection is suspected", max: 22, body: [
    { cards: [{ h: "Probable sepsis, or shock", c: "accent2", b: ["Antimicrobials **immediately,** ideally within **1 hour**"] }, { h: "Possible sepsis, no shock", c: "accent4", b: ["Assess rapidly. Give within **3 hours** if concern persists"] }, { h: "Low perfusion or shock", c: "accent3", b: ["At least **30 mL/kg** IV crystalloid within **3 hours,** as boluses", "Reassess after each"] }], dot: true },
    { box: "safety", b: "Blood cultures come before the first dose **only when this does not delay it**." },
    { box: "ask", h: "Work it out", b: "82 kg, 30 mL/kg. What total volume, in mL?" }], src: "Source: Prescott et al. (2026), Surviving Sepsis Campaign.",
    n: `The guidelines treat these as medical emergencies. The 30 mL/kg is a suggested minimum for sepsis-induced hypoperfusion or septic shock, with further fluid guided by reassessment.

Early cues are subtle: a respiratory rate that keeps rising, new confusion, a heart rate above 100, cool or mottled extremities, falling urine output and a rising lactate.

Answer (chapter question 13): 30 × 82 = 2,460 mL. The fluid is given as boluses, with reassessment after each one. The three hours are a time limit for giving this fluid, not an infusion time to run it over.

Advanced, optional for PN students: vasopressors are added in critical care when blood pressure does not respond to fluids.` });
  S({ k: "13.4 SBAR", t: "“She just didn't seem like herself”", max: 20, big: true, body: [
    { table: [["SBAR", "What was said"], ["Situation", "“… She has new confusion and her vital signs have worsened over the past four hours. I'm concerned about sepsis.”"], ["Background", "“She's 86, admitted two days ago with right lower lobe pneumonia … she has been alert and oriented to person and place.”"], ["Assessment", "“Respiratory rate 28, heart rate 112, blood pressure 96/54 … temperature 37.6. Urine output about 15 mL an hour. …”"], ["Recommendation", "“I think she needs to be seen now. Could you assess her within 15 minutes? … Should we call the critical care outreach team?”"]], w: [2.6, 9.2], less: 0 },
    { box: "ask", b: "Her temperature was only 37.6 °C. Which cue would you have noticed first?" }], src: "From the Practice Story in section 13.4 of the chapter.",
    n: `An RPN tells this story about Mrs. Bélanger. She kept picking at her blanket and called the RPN by her daughter's name. Her respiratory rate was 28, up from 20 that morning. Her blood pressure had been in the 120s. Her urine bag had barely 60 mL in four hours.

"Her care plan no longer fit what I was seeing, so I went straight to the RN, Daniel, and we called the hospitalist together." Daniel took the lead on her care for the rest of the shift.

The rest of the call: "on ceftriaxone and azithromycin. History of hypertension and mild dementia"; "SpO₂ 90% on 2 litres ... Crackles are now heard in both bases. She is disoriented to place"; "Would you like a lactate, blood cultures, a chest X-ray and a fluid bolus?"

Her lactate was 3.4 mmol/L. By evening she was more alert.

Discuss: why was consulting the RN right, using complexity, predictability and risk?` });
  S({ k: "13.2 Scope in practice", t: "Stable and improving, or changing?", max: 22, body: [
    { cards: [{ h: "RPN-led", c: "accent3", b: ["**Stable, improving,** predictable", "Vital signs in **their** expected range", "Oxygen needs **low and steady**"] }, { h: "RN involved or leads", c: "accent4", b: ["**Sepsis** suspected", "Oxygen needs rising", "Plan revised often"] }], dot: true },
    { box: "scope", h: "RPNs consult for", b: "RR above baseline or reaching 30; SpO₂ below target; systolic below 90; new confusion; lactate above 2; falling urine; **anything that does not fit recovery**" }], src: "From the Scope in Practice box in section 13.2 of the chapter. See also College of Nurses of Ontario (2026).",
    n: `Several interacting chronic conditions also call for RN involvement. Rising oxygen requirements are an RPN consultation trigger too. The RPN consults the RN, and the team, with the most responsible provider, decides whether care should be transferred.

Unregulated care providers: a nurse may assign care for a stable client with predictable needs, such as help with walking, meals or hygiene, to an unregulated care provider whose competence has been confirmed. The nurse makes sure they know what to report, when and to whom, and keeps responsibility for assessment, teaching and the plan of care (College of Nurses of Ontario, 2025).

Before this slide, ask chapter question 17: Mrs. Lima's respiratory rate has gone from 18 to 26, her SpO₂ is 91%, and she keeps asking what day it is. What should the RPN do first?` });
  S({ k: "13.2 Client teaching", t: "Recovering from pneumonia at home", max: 22, body: [
    { cards: [{ h: "At home", c: "accent5", b: ["Finish the antibiotic **as prescribed**", "Spirometer, deep breaths, cough", "Fluids unless limited. **Walk a little more** each day", "Ask about **vaccines.** No smoking or vaping"] }, { h: "911 or emergency", c: "accent2", b: ["**More trouble breathing**", "Chest pain, coughing **blood**", "Confused, **very drowsy**", "Blue or grey lips or fingertips"] }], dot: true },
    { box: "teach", h: "Call your health care provider", b: "Fever no better after **2 to 3 days** of antibiotics, or you cannot keep fluids or medicines down" }], src: "From the Patient Education box in section 13.2 of the chapter.",
    n: `Call 911 or go to the emergency department. The list also includes not being able to speak in full sentences.

Tell clients: it is normal to feel tired and to cough for a few weeks after you go home.

Vaccines to ask about: influenza, pneumococcal, RSV and COVID-19. Avoid second-hand smoke, and ask about free programs to help you quit.

Discuss chapter question 19: "I had a pneumonia shot at 60, so ..." What needs more teaching?` });

  d.part("Hospital-acquired and aspiration pneumonia");
  S({ k: "13.3 Prevention", t: "Many risks come from care, so nurses can change them", max: 22, split: .52, left: [
    { ul: ["**Hand hygiene** before and after every contact", "**Oral care** with toothbrushing", "**Head of the bed up,** unless contraindicated", "**Move early,** reposition often", "**Less sedation**", "**Swallowing screen** before eating or drinking"] }], right: [
    { stat: "48 hours", b: "or more after admission: **hospital-acquired**" },
    { box: "ask", b: "Think of one client you cared for this month. Which of these was missed, and why?" }], src: "Source: Kalil et al. (2016), for the definition.",
    n: `Hand hygiene comes before and after every client contact and before handling respiratory equipment.

Hospital-acquired pneumonia is not linked to mechanical ventilation. Ventilator-associated pneumonia develops 48 hours or more after endotracheal intubation.

Head-of-bed elevation is for clients who are intubated, receiving tube feeding or at risk of aspiration. Swallowing screening is for clients with stroke, decreased level of consciousness or other swallowing risks. Oral care follows agency policy. Vaccinate eligible clients and health care workers.

Within days of admission, the mouth and throat of ill clients become colonized with gram-negative bacteria and Staphylococcus aureus, including resistant strains. They reach the lungs by microaspiration. Treatment is guided by the hospital's antibiogram, then narrowed when cultures return.

Before this slide, ask chapter question 12: which measures belong in the plan for a client on tube feeding?` });
  S({ k: "13.3 Clinical safety", t: "No cough at meals does not mean a safe swallow", max: 22, body: [
    { cards: [{ h: "Silent aspiration", c: "accent2", b: ["**Wet, gurgly voice**", "Throat clearing", "**Pocketing** food, long meals", "Low fever, new crackles"] }, { h: "Traps", c: "accent4", b: ["Opioid **plus** a sleeping pill", "**Feeding tubes** do not protect", "Lying flat after a meal"] }], dot: true },
    { box: "safety", h: "Failed the screen?", b: "Keep the client **NPO** and refer to a **speech-language pathologist**." }], src: "From the Clinical Safety box in section 13.3 of the chapter.",
    n: `Assess sedation before giving each dose, and report excessive drowsiness.

Feeding tubes: confirm placement according to agency policy before use, keep the head of the bed elevated during feeding and for a period afterward, and stop the feeding and assess if vomiting, coughing or respiratory distress develops.

Help clients stay upright for meals and for 30 minutes or more afterward when policy and their condition allow.

Two conditions. Aspiration pneumonitis is a chemical injury from stomach acid, within hours of vomiting; antibiotics are not routinely needed at first. Aspiration pneumonia is an infection from mouth and throat secretions (Mandell & Niederman, 2019). In an upright person it often affects the right lower lobe, because the right main bronchus is wider and more vertical.

Before this slide, ask chapter question 11: a client on day 3 after a stroke has a gurgly voice after sips and food in the cheek, but has not coughed. What do you do?` });

  d.part("Tuberculosis");
  S({ k: "13.5 TB infection or TB disease", t: "Same germ, two very different clients", max: 20, big: true, body: [
    { table: [["", "TB infection", "TB disease"], ["Bacteria", "Alive but **contained**", "**Multiplying**"], ["Feels", "Well", "**Cough over 2 to 3 weeks,** fever, night sweats, weight loss, blood in sputum"], ["Chest X-ray", "Normal or healed", "Often upper lobe, may show a **cavity**"], ["Spreads it?", "**No**", "**It can,** if in the lungs or larynx"], ["Testing", "Skin test or blood test (IGRA)", "X-ray and usually **three sputum** specimens"]], w: [2.2, 3.8, 6.2], less: 0 },
    { box: "key", b: "TB spreads through the **air**. It does not spread by dishes, surfaces or shaking hands." }], src: "Sources: Public Health Agency of Canada (2022a, 2022e, n.d.-b).",
    n: `An estimated 5% to 10% of infected people develop TB disease during their lifetime, with the highest risk in the first two years.

How it happens: macrophages engulf the bacilli; T cells help wall them off in a granuloma; if immunity weakens, the bacilli multiply, and the soft centre drains into a bronchus and leaves a cavity full of bacilli. Miliary TB, spread through the blood, is an emergency.

Risk for progression: HIV, immunosuppressive drugs, diabetes, dialysis, smoking, heavy alcohol use, malnutrition. Older adults and people living with HIV may have few or atypical symptoms.

Skin test: read at 48 to 72 hours. Measure the firm, raised area, not the redness. 5 mm or more is positive in some higher-risk groups, such as close contacts and people living with HIV; 10 mm is used in others. BCG can cause a false positive, so IGRA is sometimes preferred. Neither test diagnoses TB disease in adults.

Try chapter question 27: 8 mm of induration and 15 mm of redness in a household contact.

Sputum: a deep cough, after the mouth is rinsed with water. Early-morning specimens are the convention, but the three specimens can also be collected on the same day, at least one hour apart.

Ask questions privately and without judgment.` });
  S({ k: "13.5 Airborne precautions", t: "Suspect it, isolate it. Do not wait for results", max: 22, split: .54, left: [
    { steps: ["**Airborne isolation room,** door closed", "**Fit-tested N95** for you, every entry", "**Surgical mask for the client** outside the room; limit trips", "**Report** to public health"] }], right: [
    { box: "safety", h: "The biggest cause of spread in health care", b: "A person with infectious TB who has **not yet been recognized or isolated**" },
    { box: "ask", b: "Why does the client wear a surgical mask when you need an N95?" }], src: "Source: Public Health Agency of Canada (2022d).",
    n: `Answer: the surgical mask traps the client's secretions. It does not protect the wearer from droplet nuclei, so you need a respirator. A tight-fitting respirator is not recommended for the client, because it is uncomfortable for someone with limited breathing reserve.

The room is a single room under negative pressure. Report suspected and confirmed TB; public health leads contact investigation.

Stop airborne precautions only according to agency policy and the Canadian Tuberculosis Standards. For a client in hospital with drug-susceptible pulmonary TB, the criteria are clinical improvement and at least two weeks of effective treatment and, if the first sputum smears were positive, three consecutive negative sputum smears. Drug-resistant TB needs longer isolation.

Before this slide, ask chapter question 28. Activity: chapter question 33, put the steps of sputum collection in order. Sputum induction is done in an airborne isolation room.` });
  S({ k: "13.5 TB medications", t: "Four drugs, one liver, and the eyes", max: 20, big: true, body: [
    { table: [["Drug", "Watch for", "Teach or do"], ["**Isoniazid**", "**Liver** injury, numbness, tingling", "Vitamin B6 is often given with it"], ["**Rifampin**", "**Liver** injury, many interactions", "**Orange** urine, sweat and tears are expected"], ["**Pyrazinamide**", "**Liver** injury, joint pain, gout", "Ask about joint pain"], ["**Ethambutol**", "**Vision:** less sharp, red-green colour loss", "Regular vision and colour checks"]], w: [2.6, 5, 4.6], less: 0 },
    { box: "safety", h: "Hold and notify the prescriber", b: "**Jaundice, dark urine, right upper belly pain,** or **any change in vision**" },
    { box: "teach", b: "**Avoid alcohol.** Stopping early breeds **drug-resistant** TB." }], src: "From Table 13.9 of the chapter. On the regimen: Public Health Agency of Canada (2022b).",
    n: `Classes: isoniazid, pyrazinamide and ethambutol [antimycobacterials]; rifampin [rifamycin antimycobacterial]; pyridoxine [vitamin B6] prevents neuropathy.

Most clients start all four until susceptibility results are known. The intensive phase lasts two months with daily dosing, then typically isoniazid and rifampin for four more months.

Also hold and notify for nausea and vomiting or new numbness and tingling with isoniazid, fever with rash or flu-like symptoms with rifampin, and acute gout with pyrazinamide. Teach the client to stop the medicines and call the TB clinic right away for yellow skin or eyes, dark urine, right-sided belly pain, nausea or vomiting that does not go away, a rash, or any change in vision. Rifampin interacts with hormonal contraceptives, anticoagulants and antiretrovirals: a pharmacist check is essential. It can stain soft contact lenses and make some birth control pills less effective.

Directly observed therapy: a health care worker watches each dose. "This is a support, not a punishment."

TB infection is treated with rifapentine plus isoniazid once weekly for three months, or daily rifampin for four months, after TB disease is ruled out (Public Health Agency of Canada, 2022c). Rifapentine has been supplied in Canada through a Health Canada rule for drugs needed urgently for public health, so 3HP is usually arranged through a TB clinic or public health program. After a rifapentine plus isoniazid dose, notify for fever, dizziness, low blood pressure or signs of liver injury.

Before this slide, ask chapter question 30: three weeks into treatment, which finding needs immediate follow-up?` });
  S({ k: "13.5 Canadian context", t: "TB among Inuit: a health inequity, not biology", max: 22, split: .44, left: [
    { stat: "186.9", b: "per 100,000 among **Inuit** in 2024" },
    { stat: "0.4", b: "per 100,000 among **non-Indigenous people born in Canada**" }], right: [
    { box: "canada", h: "Why", b: "Overcrowded housing, food insecurity, poverty, barriers to care, and a colonial history of **forced removal to distant sanatoria**" },
    { cards: [{ h: "Culturally safe care", c: "accent5", b: ["Say **why** isolation is needed and **how long**", "**Interpreter** (Inuktitut), Inuit navigators", "Plan early with the **home community**"] }], dot: true }], src: "Source: Public Health Agency of Canada (n.d.-a).",
    n: `Rates were also higher among people born outside Canada (17.4 per 100,000) and First Nations (13.5 per 100,000). By number, most TB disease in Canada is in people born outside the country: about 83% of all people with TB disease in 2024.

In 2018, Inuit Tapiriit Kanatami and the Government of Canada committed to eliminating TB across Inuit Nunangat by 2030 (Indigenous Services Canada, 2018).

Acknowledge that historical trauma can make isolation and hospital stays frightening. Early planning with the community health centre keeps treatment, including directly observed therapy, going after discharge.

Role play (chapter question 31): an Inuk client from a small community in Nunavut is in airborne isolation. He is withdrawn and asks how long he will be "sent away." What do you say first?` });

  d.part("Lung cancer");
  S({ k: "13.6 Risk and screening", t: "Smoking and radon, and who gets a CT scan", max: 22, body: [
    { cards: [{ h: "Two main causes", c: "accent2", b: ["**Smoking** first", "**Radon** next: about **16%** of lung cancer deaths", "Together they **multiply** the risk"] }, { h: "Screen yearly, up to 3 years", c: "accent3", b: ["Age **55 to 74**", "**30 pack-years** or more", "Smokes now, or quit **less than 15 years** ago"] }], dot: true },
    { box: "teach", b: "Radon has no colour or smell. **The only way to know is to test the home.**" },
    { box: "ask", h: "Work it out", b: "1.5 packs a day for 24 years. How many pack-years?" }], src: "Sources: Health Canada (n.d.); Canadian Task Force on Preventive Health Care (2016).",
    n: `Answer: 36 pack-years. Then try chapter question 36: who meets the criteria?

Screening uses low-dose CT, not chest X-ray. Harms include false-positive results, radiation and invasive follow-up tests, so shared decision-making is essential. In Ontario, people aged 55 to 80 who have smoked daily for 20 years can be referred to the Ontario Lung Screening Program for a risk assessment (Ontario Health, n.d.).

Five-year net survival for non-small cell lung cancer falls from 62% at stage 1 to 3% at stage 4 (Canadian Cancer Society, n.d.-a). That is why early detection matters.

Radon guideline: 200 Bq/m³. Homes above it can be fixed fairly inexpensively. Other risks: second-hand smoke, asbestos and other workplace exposures, air pollution, age, family history, COPD.

Quitting: advice, counselling, varenicline [nicotinic receptor partial agonist], bupropion [aminoketone antidepressant], nicotine replacement or cytisine. The task force suggests against e-cigarettes except in certain circumstances (Canadian Task Force on Preventive Health Care, 2025). Community-led programs that distinguish commercial from ceremonial tobacco are more effective and more respectful.` });
  S({ k: "13.6 What you will see", t: "Early lung cancer is usually silent", split: .54, max: 22, left: [
    { ul: ["**Cough** that is new, changed or will not go", "**Coughing blood,** hoarse voice", "Pneumonia that **keeps returning** in one lobe", "Weight loss, fatigue, bone pain"] },
    { box: "safety", h: "Always report clubbing", b: "Painless, rounded fingertips with loss of the normal nail angle" }], right: [{ fig: "f7" }], src: "From section 13.6 of the chapter.",
    n: `In this person the clubbing is caused by pulmonary hypertension. It is still a sign that should always be reported.

Types. Non-small cell lung cancer is about 85% of cases in Canada (Phillips et al., 2024): adenocarcinoma, usually at the edge of the lung and the most common type in people who have never smoked; squamous cell, usually central; and large cell. Small cell grows fast and has usually spread by diagnosis.

Spread is most often to the brain, bones, liver and adrenal glands. Headache, seizures or confusion suggest the brain. Hoarseness comes from pressure on the nerve to the larynx. Facial and arm swelling suggests superior vena cava syndrome.` });
  S({ k: "13.7 Diagnostic tests", t: "After the biopsy, watch the breathing", split: .56, max: 22, left: [
    { cards: [{ h: "Bronchoscopy", c: "accent3", b: ["NPO before, and after **until the gag reflex returns**", "Watch for bleeding, low SpO₂, **pneumothorax**"] }, { h: "CT-guided needle biopsy", c: "accent4", b: ["**Sudden dyspnea, chest pain, falling SpO₂?** Think pneumothorax"] }, { h: "CT with contrast", c: "accent5", b: ["Check **allergies and creatinine** first"] }], cols: 1, dot: false }], right: [{ fig: "f8" }], src: "From Table 13.12 of the chapter.",
    n: `Encourage fluids after contrast unless restricted. Watch for hemoptysis after a needle biopsy, with a follow-up chest X-ray as ordered. For a thoracentesis, position the client upright, leaning over a table, and monitor respiratory status and the puncture site.

Molecular testing looks for changes such as EGFR and ALK that targeted drugs can block. Results may take one to two weeks.

Staging: T is the tumour, N is lymph nodes, M is distant spread. Stage 1 usually means surgery; stage 2, surgery often followed by systemic therapy; stage 3, chemotherapy and radiation, sometimes surgery; stage 4, systemic therapy and palliative care.

Role play (chapter question 24). Ms. Mercier's final pathology report shows cancer in one hilar lymph node, so her cancer is now stage 2 and more treatment is planned. She says: "They told me the gene results take two weeks. I can't stand waiting."` });
  S({ k: "13.7 After lung surgery", t: "Pain control lets the lung re-expand", split: .58, max: 22, left: [
    { steps: ["**Breathing:** head up, cough with splinting, spirometer, walk", "**Pain:** assess, treat **before** breathing exercises", "**Chest tube** and bleeding", "**Heart rhythm,** fluid balance", "**Movement:** walk, shoulder exercises"] },
    { box: "safety", b: "A **sudden rise** in bright red drainage, falling BP **or** dropping hemoglobin: suspect **bleeding**." }], right: [{ fig: "f9" }], src: "From section 13.7 of the chapter.",
    n: `A lobectomy removes one lobe. A pneumonectomy removes a whole lung.

Atrial fibrillation is a common complication after lung resection (Batchelor et al., 2019). Use multimodal analgesia as prescribed. Walking within 24 hours of surgery also helps prevent venous thromboembolism: give the prescribed prophylaxis and report calf pain or swelling.

After a pneumonectomy, there is often no chest tube, or the tube is managed differently, because the empty space slowly fills with fluid. Follow the surgeon's orders for positioning: many avoid placing the client fully on the non-operative side, which would compress the only remaining lung. The remaining lung is vulnerable to fluid overload. Watch for mediastinal shift: tracheal deviation, severe dyspnea and hypotension.

Meet Leah Mercier, 64: day 1 after a right upper lobectomy for stage 1 adenocarcinoma found by screening. She has a right chest tube on suction and a PCA. That evening she takes shallow breaths, rates her pain 7 out of 10 and has declined her spirometer. SpO₂ 91% on 2 L/min. What do you do first (chapter question 22)? Check her PCA use, give prescribed analgesia, then coach the spirometer.` });
  d.q("q17", { k: "13.7 Check your understanding", t: "What is the nurse's first action?", why: [["B", "Water restores a one-way seal and stops air going in"], ["Not A", "Prolonged clamping can trap air: tension pneumothorax"], ["Not C", "Dry gauze does not seal, and waiting delays care"], ["Not D", "Forceful coughing does not restore a seal"]],
    na: `Follow agency policy: sterile water, or connect a new system. Then assess the client and notify the provider.` });
  S({ k: "13.7 Clinical safety", t: "Chest tube traps", max: 20, big: true, body: [
    { table: [["You see", "It means", "You do"], ["**Continuous bubbling,** water-seal chamber", "**Air leak,** lung or loose connection", "Check connections. New or increasing: **notify promptly**"], ["Gentle bubbling, **suction** chamber (wet)", "Expected", "Keep watching"], ["**No tidaling**", "Lung re-expanded, **or** a kink or clot", "Assess the client **and** the tubing"], ["**Tube pulled out**", "Air can enter the chest", "Sterile dressing per policy; assess breathing; notify **immediately**"]], w: [4, 3.7, 4.5], less: 0 },
    { box: "safety", h: "Do not clamp routinely, for transport or for bubbling", b: "Clamping a tube that drains air can cause a **tension pneumothorax**." }], src: "From the Clinical Safety box in section 13.7 of the chapter.",
    n: `Clamp only on a specific prescriber order or agency procedure.

A dry-suction unit has no water in the suction-control chamber, so nothing bubbles there. An indicator on the unit shows that the suction is at the set level (Ernstmeyer & Christman, 2023).

An air leak with crackling under the skin (subcutaneous emphysema) that is spreading, or with worsening dyspnea, needs prompt notification.

Keep the drainage system below chest level and the tubing free of loops and kinks.

Tidaling is the water level rising and falling with breathing. It is expected.

Before this slide, ask chapter question 20: which finding in Ms. Mercier's drainage system needs immediate follow-up?` });
  S({ dark: true, k: "Ms. Mercier · second day after surgery", t: "Read the trend. What do you report?", max: 20, big: true, body: [
    { table: [["Time", "Heart rate, rhythm", "BP", "Chest tube drainage", "Hemoglobin"], ["0800", "84, regular", "126/74", "40 mL, serosanguineous", "121"], ["1000", "90, regular", "122/72", "30 mL, serosanguineous", ""], ["1200", "136, irregularly irregular", "108/64", "50 mL, serosanguineous", ""], ["1400", "128, irregularly irregular", "94/58", "220 mL, bright red", "98"]], w: [1.3, 3.5, 1.5, 3.8, 1.9], less: 0 },
    { box: "ask", b: "Two different problems are developing. Name both. When should the first call have been made?" }],
    n: `Hemoglobin is in g/L (120 to 160).

Answer (chapter question 23): atrial fibrillation with a rapid rate from 1200, and active bleeding by 1400, with bright red drainage, falling blood pressure and a hemoglobin that has dropped from 121 to 98 g/L. The first call should have been at 1200.

Tidaling is present at every check, which is expected.

Practise the SBAR call in pairs.` });
  S({ k: "13.7 Systemic treatment", t: "New cough on immunotherapy? Same-day call", max: 22, body: [
    { cards: [{ h: "Chemotherapy", c: "accent4", b: ["**Cisplatin: high-alert,** independent double check", "Kidneys, magnesium, potassium, **hearing**"] }, { h: "Targeted", c: "accent3", b: ["**Osimertinib:** rash, diarrhea, QTc", "New cough, dyspnea or fever: **hold, notify**"] }, { h: "Immunotherapy", c: "accent2", b: ["**Pembrolizumab** can inflame almost **any organ,** even months later"] }], dot: true },
    { box: "safety", h: "On pembrolizumab, notify oncology urgently for", b: "New cough or dyspnea, diarrhea, jaundice, profound fatigue" }], src: "From Table 13.14 of the chapter.",
    n: `Classes: cisplatin [platinum-based antineoplastic]; osimertinib [EGFR tyrosine kinase inhibitor]; pembrolizumab [PD-1 inhibitor].

Cisplatin: hydration before and after; monitor the complete blood count; notify for rising creatinine, tinnitus or reduced urine output. Teach the client to report a fever at once (febrile neutropenia, Chapter 9). Pembrolizumab: baseline and ongoing liver enzymes, thyroid function, glucose and creatinine. Ask about cough, diarrhea, rash and fatigue at every visit. Teach clients to carry an immunotherapy alert card.

Dexamethasone [corticosteroid]: check glucose, mood, sleep and signs of infection; notify for glucose above the prescribed range; give in the morning when possible. Morphine [opioid agonist]: high-alert; pain and dyspnea scores, sedation and respiratory rate; hold and notify for excessive sedation or respiratory depression; start a bowel regimen.

Radiation: fatigue, skin changes, painful swallowing and, weeks to months later, pneumonitis.

Case, eight months later (chapter question 26): Ms. Mercier has recurrent disease and has been on pembrolizumab for three months. She calls with a new dry cough, breathlessness walking to her mailbox and an SpO₂ of 90%. Arrange urgent same-day assessment.` });
  S({ k: "13.7 Oncologic emergencies", t: "Swollen face, back pain or confusion: call now", max: 20, big: true, body: [
    { table: [["Emergency", "You see", "You do"], ["**Superior vena cava** syndrome", "Swollen face and arms, neck veins, worse lying flat", "**Head up.** Avoid IVs and cuffs on the arms if possible"], ["**Spinal cord** compression", "New **back pain,** weak legs, numbness, bladder or bowel changes", "Report **immediately;** neurological checks"], ["**Low sodium** (SIADH)", "Headache, nausea, **confusion,** seizures", "Fluid restriction as ordered; seizure precautions"], ["**High calcium**", "Thirst, constipation, **confusion**", "IV fluids as prescribed; ECG"], ["**Massive bleeding,** blocked airway", "Large amounts of blood, stridor", "**Emergency help;** bleeding side down if known"]], w: [3.3, 4.8, 4.1], less: 0 }], src: "From Table 13.15 of the chapter.",
    n: `Superior vena cava syndrome: give oxygen as prescribed and notify urgently. Stridor or confusion is an emergency.

SIADH is most often seen with small cell cancer. For severe symptoms such as seizures, hypertonic saline (3% sodium chloride, a high-alert infusion) may be ordered. Correct sodium only as slowly as prescribed. High calcium also causes fatigue, a large urine output and dysrhythmias; monitor calcium and kidney function and use safety precautions for confusion. Cord compression: dexamethasone as ordered and urgent imaging. Massive hemoptysis: suction and oxygen, and prepare for bronchoscopy.

Before this slide, ask chapter questions 32 and 35. Mr. Mehta has small cell cancer, new confusion and a sodium of 121 mmol/L. Another client has a full feeling in the head and swollen neck veins.

Breathlessness in advanced disease: positioning, a fan to the face, energy conservation, oxygen when hypoxemic, and low-dose opioids.` });
  S({ k: "13.7 Client teaching", t: "Going home after lung surgery", max: 22, body: [
    { cards: [{ h: "Every day", c: "accent5", b: ["Spirometer. **Hug a pillow** to cough", "Walk farther. **Shoulder exercises**", "Take pain medicine, so you can breathe deeply", "No smoking or vaping"] }, { h: "Call your surgeon", c: "accent4", b: ["Fever **above 38 °C**", "Incision red, swollen, pus", "Racing or **irregular heartbeat**", "**Calf pain;** more cough, coloured sputum"] }, { h: "Call 911", c: "accent2", b: ["Sudden severe **shortness of breath**", "**Chest pain,** fainting", "**Coughing up** more than a small amount of blood"] }], dot: true }], src: "From the Patient Education box in section 13.7 of the chapter.",
    n: `Calf swelling also means a call to the surgeon. Do not lift heavy objects or drive until your surgeon says it is safe. Take a laxative as ordered while you are taking opioids; a stool softener alone is not enough.

Tell the client: "The rest of your lung will expand to fill more of the space, and your breathing usually improves over several weeks to months."

Ms. Mercier's husband smokes and asks what would help him quit (chapter question 25). Counselling and medicines such as varenicline work; his provider can help him choose.

Early palliative care improves symptom management in advanced disease and helps clients make decisions that reflect their values.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: write the one vital sign you will count more carefully this week, and why.

For next time: Case 1 and Case 2 online, and the practice questions for sections 13.1 to 13.7.`);
  d.closing(["Canadian Cancer Society. (n.d.-a)", "Canadian Task Force on Preventive Health Care. (2016)", "Canadian Task Force on Preventive Health Care. (2025)", "College of Nurses of Ontario. (2026)", "College of Nurses of Ontario. (2025)", "Health Canada", "Indigenous Services", "Kalil", "Lim", "Mandell", "National Advisory Committee on Immunization. (2024)", "National Advisory Committee on Immunization. (2026a)", "National Advisory Committee on Immunization. (2026b)", "Ontario Health. (n.d.)", "Ontario Health. (2024)", "Phillips", "Prescott", "Public Health Agency of Canada. (2022a)", "Public Health Agency of Canada. (2022b)", "Public Health Agency of Canada. (2022c)", "Public Health Agency of Canada. (2022d)", "Public Health Agency of Canada. (n.d.-a)", "Public Health Agency of Canada. (n.d.-b)", "Public Health Ontario", "Siemieniuk"]);
};
