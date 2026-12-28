// Chapter 27. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch27_.*\.pptx$/.test(f));
exports.caps = {
  f1: "Gross anatomy of the kidney.",
  f2: "A closed urinary drainage system.",
  f3: "12-lead ECG, serum potassium 8.2 mmol/L.",
  f4: "Pitting edema during and after pressure.",
  f5: "A temporary hemodialysis catheter.",
  f6: "Overview of hemodialysis.",
  f7: "An arteriovenous (AV) fistula in use for hemodialysis.",
  f8: "Continuous ambulatory peritoneal dialysis (CAPD).",
  f9: "Placement of a transplanted kidney." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f7", topics: ["How healthy kidneys protect themselves", "Acute kidney injury and high potassium", "Chronic kidney disease", "Dialysis, transplant and conservative care"],
    n: `Welcome to Chapter 27. When the kidneys fail, nothing obvious happens at first. You watch the urine bag, the daily weight, the electrolytes and the medication list, so you are often the first to catch it.

We follow Walter Mercier, 74, after hip surgery, and Anita Persaud, 61, who lives with chronic kidney disease.

Timing for two hours: baseline and acute kidney injury, about 55 minutes; chronic kidney disease, about 30; dialysis, transplant and conservative care, about 35.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Link the findings to **what the kidneys can no longer do**", "**Recognize AKI** and sort its cause", "Prioritize care and **escalate red flags**", "Know what to **monitor and hold**, and sick-day guidance", "Compare **dialysis, transplant and conservative care**", "Plan **culturally safe** kidney care"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things. AKI is acute kidney injury; CKD is chronic kidney disease.

You will also assign routine tasks safely, and explain how social determinants of health, rurality and colonial policies shape kidney disease.

Going Deeper content is required for RN students and optional for PN students. Advanced content goes beyond entry-level depth; PN students are not expected to learn it.` });
  S({ dark: true, k: "Walter Mercier · Case 1, day 2 after hip surgery, 0700", t: "“Washed out,” with 110 mL of dark urine in 8 hours", max: 21, body: [
    { vit: [["Blood pressure", "96/58", "was 152/84", "bad"], ["Heart rate", "108", "", "bad"], ["Creatinine", "168", "was 98", "bad"], ["Urea", "15.8", "2.9–8.2", "bad"], ["Potassium", "5.4", "3.5–5.1", "bad"], ["Hemoglobin", "98", "140–180 g/L", "bad"]] },
    { p: "Walter, 74, weighs 80 kg. He is drowsy but oriented, his mouth is dry and his lungs are clear. **Ramipril, furosemide and ibuprofen** were all continued after surgery." },
    { box: "ask", b: "Is this kidney injury? What do you check, what do you hold, and whom do you call?" }],
    n: `He ate little yesterday because of nausea. Temperature 37.4 °C, RR 20, SpO₂ 95% on room air, capillary refill 3 seconds. He has an indwelling catheter. He also receives acetaminophen as needed, hydromorphone, enoxaparin and docusate.

Answers (chapter questions 1 to 3): yes. Creatinine is 1.7 times baseline, and urine is about 0.17 mL/kg/h. The pattern is prerenal, made worse by the three drugs. Hold ibuprofen, ramipril and furosemide, check the catheter and tubing for kinks or clots, then report to the prescriber using SBAR.` });

  d.part("Baseline");
  S({ k: "Introduction", t: "Five jobs that matter at the bedside", split: .54, max: 21, left: [
    { steps: ["**Remove wastes:** urea, creatinine, many drugs", "**Balance fluid and sodium:** blood pressure", "**Balance electrolytes,** especially **potassium**", "**Balance acid and base**", "**Make hormones:** red cells, bone, blood pressure"] },
    { box: "key", h: "Creatinine is late", b: "It takes **24 to 48 hours** to climb. **Urine output changes sooner:** read the two together." }], right: [{ fig: "f1" }], src: "From the introduction to the chapter.",
    n: `Hormones: renin for blood pressure, erythropoietin for red blood cells, and calcitriol, the active form of vitamin D, for calcium and bone.

The glomerular filtration rate, GFR, is the best single measure of kidney function: about 90 to 120 mL/min/1.73 m² in a healthy young adult. Creatinine also depends on muscle mass, so a frail older adult can have a "normal" creatinine and a much reduced GFR.

Use the picture to find where blood enters and where urine leaves. That helps you sort AKI into prerenal, intrarenal and postrenal causes.

AKI is sudden, over hours to days, and can often be reversed if caught early. CKD lasts more than 3 months and usually worsens slowly. Each raises the risk of the other.` });
  S({ k: "27.2 Clinical safety", t: "The triple whammy removes the kidney's protection", max: 21, body: [
    { cards: [{ h: "NSAID", c: "accent2", b: ["**Narrows the way in** (afferent arteriole)"] }, { h: "ACE inhibitor or ARB", c: "accent4", b: ["**Relaxes the way out** (efferent arteriole)"] }, { h: "Diuretic", c: "accent3", b: ["**Deepens the fluid deficit**"] }], dot: false },
    { box: "safety", h: "Hold and question these drugs when a client is", b: "**Dehydrated, hypotensive, or has a rising creatinine**" },
    { box: "ask", h: "Always ask", b: "Does the client buy **ibuprofen or naproxen** without a prescription? These are often missing from medication lists." }], src: "Source: Lapi et al. (2013), for the combined risk. Other points from section 27.2.",
    n: `When blood flow to the kidney is low, prostaglandins hold the afferent arteriole open and angiotensin II tightens the efferent arteriole. Together, prostaglandins and angiotensin II hold GFR steady: autoregulation. NSAIDs block prostaglandins; ACE inhibitors and ARBs block angiotensin II.

Each drug group is usually tolerated alone. The combination raises the risk of AKI. Ask every client about non-prescription ibuprofen and naproxen, especially older adults and anyone after surgery.

Use the case: Walter received all three.` });

  d.part("Acute kidney injury");
  S({ k: "27.1 Recognizing AKI", t: "Any one of three findings is enough", split: .58, max: 21, left: [
    { cards: [{ h: "Acute kidney injury", c: "accent2", b: ["Creatinine **up 26.5 µmol/L or more within 48 hours**", "Creatinine **1.5 times baseline or more** within the past 7 days", "Urine **below 0.5 mL/kg/h for 6 hours**"] }], cols: 1, dot: true },
    { box: "key", h: "Measure it properly", b: "**Actual weight. Bag below the bladder. No kinks. Every hourly total.** At 80 kg, the line is **40 mL/h**." }], right: [{ fig: "f2" }], src: "Source: Kidney Disease: Improving Global Outcomes (KDIGO) Acute Kidney Injury Work Group (2012).",
    n: `The rise to 1.5 times baseline is known or presumed to have happened within the past 7 days. Even a small, short-lived rise predicts worse outcomes, so report a rising trend early.

A missed hourly total, a bag that was not emptied, a kinked catheter or an estimated weight can hide AKI or make it appear.

Who is at risk: older age, CKD, diabetes, heart failure, liver disease, previous AKI; dehydration, hypotension, sepsis, major surgery, urinary retention and kidney-damaging drugs. In older adults after surgery, confusion, falls or poor intake may be the first clue.

Going Deeper, RN required and PN optional: stage by whichever measure gives the higher stage. Stage 1: 1.5 to 1.9 times baseline, or up 26.5 or more. Stage 2: 2.0 to 2.9 times. Stage 3: 3.0 times or more, 353.6 or more, or dialysis started. Urine output has its own limits for each stage. RN question: chapter question 12.` });
  S({ k: "27.1 Causes", t: "Before, in or after the kidney", max: 20, body: [
    { table: [["", "What is happening", "Common causes"], ["**Prerenal**", "**Too little blood** reaches healthy kidneys", "Vomiting, bleeding, sepsis, heart failure; the triple whammy when short of fluid"], ["**Intrarenal**", "The **tissue is injured**", "**Acute tubular necrosis** from long low BP or sepsis; gentamicin; muscle breakdown"], ["**Postrenal**", "**Urine cannot drain**", "Enlarged prostate, **blocked catheter,** retention from drugs"]], w: [2, 4, 6], less: 0 },
    { box: "key", h: "First two checks when urine falls", b: "**Is the catheter draining? What does the bladder scan show?** Postrenal is the easiest form to reverse." }], src: "From Table 27.3 and section 27.2 of the chapter.",
    n: `Prerenal AKI and ATN are the two most common patterns in hospital. Prerenal AKI reverses if blood flow is restored quickly. If low blood flow continues, tubular cells begin to die and it becomes acute tubular necrosis, ATN. ATN often recovers. In recovery, clients can pass large volumes of dilute urine; the danger shifts to dehydration and low potassium, magnesium and sodium.

Anticholinergic and opioid drugs can cause retention. After a blockage is relieved, urine volumes can be very large, so keep measuring.

Muscle breakdown, rhabdomyolysis: muscle pain, tea-coloured urine and a very high creatine kinase. Expect early, large-volume IV isotonic fluid as ordered, with close monitoring of urine output and potassium.

Iodinated contrast: the risk is mainly at an eGFR of 30 or less or with existing AKI. For a contrast scan, metformin is held only in these two situations (Macdonald et al., 2022).

Going Deeper: urine sodium is typically below 20 in prerenal AKI and above 40 in ATN, with muddy brown casts.

Before this slide, ask chapter question 13, and question 20: sort five clients.` });
  S({ k: "27.3 What you will see", t: "Small changes that make a pattern", split: .62, max: 20, left: [
    { table: [["Cue", "Kidney cannot"], ["**Crackles, edema, weight up**", "Remove **sodium and water**"], ["**Weakness, peaked T waves**", "Remove **potassium**"], ["**Deep, rapid breathing**", "Remove **acid**"], ["**Confusion, nausea, flapping hands, friction rub**", "Remove **wastes** (uremia)"]], w: [5.4, 4.6], less: 0 },
    { box: "key", b: "A gain of **1 kg** is about **1 L** of retained fluid. Weigh **daily, same scale, same time**." }], right: [{ fig: "f4" }], src: "From Table 27.4 of the chapter.",
    n: `Small amounts of dark urine with a fast heart rate and low blood pressure suggest prerenal AKI. Check lying and standing vital signs and mucous membranes.

Report a pericardial friction rub immediately: dialysis may be needed. For edema, note how deep the pit is and how long it takes to fill.

Ask about fluid losses and intake, every medication including non-prescription NSAIDs and herbal products, recent contrast, surgery or low blood pressure, a long time on the floor after a fall, and a weak stream or suprapubic fullness. Find the baseline creatinine.

Two more dangers: drugs cleared by the kidney build up, such as low-molecular-weight heparins and opioids, and AKI raises the risk of infection. Morphine and codeine are best avoided in kidney failure; hydromorphone is started at a reduced dose. Sepsis is the most common cause of death in hospitalized clients with AKI.` });
  S({ k: "27.3 Hyperkalemia", t: "Potassium can stop the heart without warning", split: .52, max: 20, left: [
    { box: "safety", h: "An emergency is any one of", b: ["**Weakness, paralysis, ECG change or dysrhythmia**", "Potassium **above 6.5**", "**Above 5.5** with significant kidney impairment **and** ongoing tissue breakdown or potassium absorption, such as a GI bleed"] },
    { ul: ["Tall, **peaked T waves** come first", "Then P waves are lost and the **QRS widens**", "**A normal ECG does not rule it out**"] }], right: [{ fig: "f3" }], src: "Source: Emergency Care BC (2022).",
    n: `Values are in mmol/L. In the picture, look at V2 to V4: the T waves are tall, narrow and pointed. The usual progression is peaked T waves, a long PR interval, loss of P waves, a wide QRS, and finally a sine-wave pattern, which can end in ventricular fibrillation or asystole.

Ongoing tissue breakdown means rhabdomyolysis or a crush injury.

A hemolyzed sample is common, so a redraw is ordered. ECG changes make it an emergency whatever the redraw shows: treatment is not delayed.

Report peaked T waves immediately. Expect cardiac monitoring and urgent treatment.` });
  S({ dark: true, k: "Walter Mercier · day 3, 1000, after 1 L of fluid", t: "His blood pressure is better. Is he?", max: 21, body: [
    { table: [["", "Day 2, 0700", "Day 3, 1000"], ["Weight", "80.4 kg", "**82.4 kg**"], ["Blood pressure", "96/58", "124/72"], ["SpO₂", "95% room air", "**92% on 2 L/min**"], ["Lungs", "Clear", "**Crackles at both bases**"], ["Urine", "110 mL in 8 hours", "**15–20 mL/h** for 12 hours"], ["Potassium", "5.4", "**6.4, peaked T waves**"]], w: [3.6, 4.2, 4.2], less: 0 },
    { box: "ask", b: "Name every problem you see. Which one do you treat first, and why?" }],
    n: `Creatinine 284, urea 21.4, bicarbonate 17, sodium 133. Urine sodium 52, with muddy brown casts. 2+ pitting edema of both ankles. On day 2 he took in 2,450 mL and passed 430 mL.

Answers (chapter questions 4 to 7): he is retaining fluid; 2.0 kg is about 2 L, which matches an intake about 2 L above his urine output. Hyperkalemia with peaked T waves is the priority, then oxygenation and fluid overload. RN level: this is now acute tubular necrosis. Start continuous cardiac monitoring, sit him upright, adjust oxygen as ordered, and report with SBAR. No more boluses, and have his enoxaparin dose reviewed with the prescriber or pharmacist before it is given.

Save this for after chapter question 9: one hour after insulin and dextrose his potassium was 5.6, but his glucose was 3.4 with sweating and tremor. Treat the low glucose immediately per protocol.` });
  S({ k: "27.4 Treating hyperkalemia", t: "Protect the heart, shift, then remove", max: 20, body: [
    { table: [["Step", "Medication, as ordered", "Watch"], ["**1. Protect**", "**calcium gluconate** [calcium salt] IV over 2–3 minutes", "**Cardiac monitor;** IV site for leakage. **Does not lower potassium**"], ["**2. Shift**", "**regular insulin** [short-acting insulin] IV with **dextrose 50%**", "**Glucose every hour for 6 hours.** Lasts about 2 hours; potassium can rise again"], ["**3. Remove**", "**Potassium binder,** furosemide if suitable, **dialysis**", "Potassium, urine output, weight, BP"]], w: [2, 5, 5.2], less: 0 },
    { box: "safety", h: "IV insulin is high-alert", b: "**Independent double-check** per agency policy. **Low glucose can appear several hours later.**" }], src: "From Table 27.6 of the chapter: Emergency Care BC (2022) and UK Kidney Association (2026).",
    n: `Usual orders in the chapter: calcium gluconate 10%, 10 mL (1 g), over 2 to 3 minutes, may be repeated after 5 minutes if ECG changes persist. Question it in hypercalcemia. If the client takes digoxin [cardiac glycoside], tell the prescriber before giving it: the monograph lists digoxin as a contraindication and says that, if calcium is still considered necessary, it is given slowly in small amounts with close ECG monitoring. Regular insulin 10 units IV, drawn up only in an insulin syringe marked in units, with 50 mL of dextrose 50%, then dextrose 10% as ordered; the dextrose 50% bolus may be held if glucose is above 13.9 mmol/L. Recheck potassium at 1 and 2 hours.

Added shift treatments: salbutamol [short-acting beta-2 agonist] 20 mg by nebulizer can cause tremor and a faster heart rate, and beta-blockers can block its effect; sodium bicarbonate only if metabolic acidosis is present. Question bicarbonate in fluid overload or high sodium, and never mix it with calcium in the same line.

Sodium zirconium cyclosilicate contains sodium: question it in significant edema or heart failure. Furosemide only if the client is volume overloaded or euvolemic and has some kidney function. Avoid sodium polystyrene sulfonate unless no alternative exists.

RN level, before this slide: chapter questions 8 and 19. Then try questions 9 and 10.` });
  S({ k: "27.4 Nursing priorities", t: "No drug heals an injured kidney", max: 21, body: [
    { steps: ["**Potassium:** cardiac monitoring, urgent ECG", "**Breathing:** upright, oxygen, limit fluids as ordered", "**Restore blood flow:** fluid boluses if **prerenal from fluid loss**", "**Remove the cause:** drugs, blockage", "**Measure exactly:** urine, weight, trends", "**Prevent infection,** falls, bleeding"], cols: 2 },
    { box: "safety", h: "After each bolus, reassess", b: "**New crackles, rising oxygen needs, or edema with low urine:** hold or question more fluid" },
    { box: "meds", h: "Question furosemide in a dry client", b: "It treats **fluid overload,** not the kidney injury itself." }], src: "From section 27.4 of the chapter: KDIGO Acute Kidney Injury Work Group (2012).",
    n: `Bleeding is treated with blood products. In heart failure the goal is better cardiac output, not more fluid.

NSAIDs are stopped. ACE inhibitors, ARBs, diuretics and SGLT2 inhibitors are usually held; if one is due and has not been reviewed, hold it and question the order. Metformin [biguanide] is held because it can cause lactic acidosis. Enoxaparin, gabapentin and many antibiotics need a lower dose or a substitute. Morphine is best avoided. Suggest acetaminophen in place of an NSAID, with the prescriber's agreement.

Large volumes of 0.9% sodium chloride can cause hyperchloremic acidosis. A rapid high-dose IV push of furosemide can damage hearing; follow rate limits.

Prepare for recovery or dialysis, and for follow-up.

Before this slide, ask chapter question 17.` });
  S({ k: "27.4 When to escalate", t: "Notify promptly, or call a rapid response", max: 20, big: true, body: [
    { table: [["Notify promptly with SBAR", "Call a rapid response"], ["**Any potassium above range**", "**Above 6.5,** widening QRS, any dysrhythmia, or above 5.5 with ongoing tissue breakdown"], ["**New crackles, low oxygen or respiratory distress** with low urine output", "**SpO₂ below target despite oxygen,** or RR above your agency's trigger"], ["**Urine below 0.5 mL/kg/h for 2 hours in a row,** or **none at any point,** once a blocked catheter is excluded", "**Systolic below 90** or mean arterial pressure below 65"], ["**Creatinine:** AKI criteria, or a sharp rise. **Falling bicarbonate,** new deep, rapid breathing", "**Any unstable client**"], ["**New confusion, friction rub, seizures, bleeding**", ""]], w: [6.2, 6], less: 0 },
    { box: "safety", b: "**ECG change or new muscle weakness:** cardiac monitor, 12-lead ECG, notify **immediately**." }], src: "From section 27.4 of the chapter.",
    n: `Creatinine: a rise of 26.5 µmol/L or more in 48 hours, or to 1.5 times baseline or more, or a sharp rise since the last result. Acidosis: a falling bicarbonate or pH, a critical value, or new Kussmaul breathing. A lower level of consciousness counts with new confusion.

A systolic below 90 or a mean arterial pressure below 65 mmHg is possible shock. A pulse oximeter can read falsely high in people with darker skin, so a displayed SpO₂ can hide real hypoxemia.

Before this slide, ask chapter question 15.` });
  S({ k: "27.4 Dialysis in AKI", t: "AEIOU: when dialysis cannot wait", split: .6, max: 21, left: [
    { table: [["", "Life-threatening, and"], ["**A**", "**Acidosis** that does not respond"], ["**E**", "**Electrolytes** that do not respond, mainly potassium"], ["**I**", "**Intoxication** with a toxin dialysis can remove"], ["**O**", "**Overload** that does not respond to diuretics"], ["**U**", "**Uremic** pericarditis, confusion, bleeding"]], w: [1, 9], less: 0 },
    { box: "safety", h: "This line", b: "**For dialysis only. Strict asepsis.**" }], right: [{ fig: "f5" }], src: "Source: KDIGO Acute Kidney Injury Work Group (2012), for the reasons. Other points from section 27.4.",
    n: `Lithium is an example of a toxin that dialysis can remove. Urgent dialysis needs a large, two-lumen catheter in the internal jugular or femoral vein. In the picture, the red lumen draws blood out and the blue lumen returns it.

Every nurse caring for a client on dialysis monitors vital signs and fluid balance and reports any change at once.

Advanced, optional for PN students: in intensive care, clients with unstable blood pressure usually receive continuous kidney replacement therapy, which removes fluid slowly over 24 hours. Watch for hypothermia, low phosphate, bleeding, infection and clotting of the circuit.` });
  S({ k: "27.4 Scope in practice", t: "Resolving and predictable, or unstable?", max: 21, body: [
    { cards: [{ h: "RPN, independently", c: "accent5", b: ["AKI **resolving,** predictable course", "Rising urine output, stable vital signs, **potassium in range**"] }, { h: "RN care", c: "accent3", b: ["**Hyperkalemic emergency,** ATN with overload, sepsis", "**New dialysis catheter,** IV insulin with dextrose"] }], dot: true },
    { box: "scope", h: "RPNs consult for", b: "**Urine below 0.5 mL/kg/h; any rise in creatinine or potassium;** ECG changes, palpitations; **new crackles,** rising RR, falling SpO₂; falling bicarbonate or deep, rapid breathing; **new confusion;** BP below the expected range" }], src: "From the Scope in Practice box. See also College of Nurses of Ontario (2026b).",
    n: `Consult the RN or most responsible provider promptly. New drowsiness counts, and so does any client whose course is no longer following the plan. Low blood pressure here means systolic below the client's expected range.

In an emergency the RN gives the IV medications and monitors the ECG, while the RPN takes hourly glucose readings and records intake and output. Collaboration is not a hand-off: they share responsibility for safety.

For a stable client, the nurse may assign a UCP to empty the drainage bag at set times and record the output, after confirming that the UCP is competent to do it for this client and knows when, how and to whom to report. Deciding what a result means stays with the nurse (College of Nurses of Ontario, 2025): chapter question 16.` });
  d.q("q8", { k: "Check your understanding", t: "Which statement shows Walter is ready for home?", why: [["B", "Follows the **sick-day plan,** and he calls for advice"], ["Not A", "Ibuprofen **contributed to his AKI;** food does not protect the kidney"], ["Not C", "Large volumes reflect **recovery**. Creatinine is still high: recheck"], ["Not D", "Too much water can cause **low sodium**"]],
    n: `By day 9 Walter had recovered without dialysis. Potassium was 3.3 and magnesium 0.62, both low, and were replaced as ordered.

Give students 30 seconds alone, then ask for a show of hands before anyone explains.`,
    na: `He restarts the medications when he is eating and drinking normally. Blood work is rechecked in 1 week and about 3 months after discharge.

Teach the red flags. He calls his health care provider or goes to the emergency department for: much less urine than usual; swelling of the legs or face; shortness of breath; new confusion; muscle weakness or a pounding, irregular heartbeat; or being unable to keep fluids down for more than a day. Ask the pharmacist before any non-prescription or herbal product.` });

  d.part("Chronic kidney disease");
  S({ k: "27.5 Chronic kidney disease", t: "More than 3 months, and often silent", max: 20, body: [
    { cards: [{ h: "Either one, for more than 3 months", c: "accent3", b: ["**eGFR below 60**", "**A marker of damage,** such as albumin in the urine: ACR **3 mg/mmol or more**"] }, { h: "Why it keeps getting worse", c: "accent4", b: ["Nephrons are lost; **the rest work harder**", "High pressure lets **albumin leak**", "**Scarring** destroys more"] }], dot: true },
    { table: [["G1", "G2", "G3a", "G3b", "G4", "G5"], ["90 or above", "60–89", "45–59", "30–44", "**15–29**", "**Below 15:** kidney failure"]], w: [2, 2, 2, 2, 2, 2.6], less: 0 },
    { box: "key", b: "**Diabetes and hypertension** cause most of it. Test people at risk with **both** a urine ACR and an eGFR." }], src: "Source: KDIGO CKD Work Group (2024). eGFR in mL/min/1.73 m².",
    n: `ACR is the albumin-to-creatinine ratio. Other markers: persistent blood in the urine, an abnormality on imaging such as polycystic kidneys, or a kidney transplant. G1 and G2 count as CKD only if a marker of damage is present. A single low eGFR during an acute illness does not diagnose CKD.

Albuminuria: A1 below 3 mg/mmol, A2 3 to 30, A3 above 30. More albumin means a higher risk of kidney failure, heart disease and death at every GFR. For people with diabetes, Diabetes Canada counts albuminuria from 2.0 mg/mmol, when at least 2 of 3 samples over at least 3 months are abnormal (Tobe et al., 2025).

Diabetes accounts for about 36% of kidney failure in Canada (Kidney Foundation of Canada, 2022a).

Going Deeper, RN required and PN optional: the Kidney Failure Risk Equation uses age, sex, eGFR and urine ACR to predict 2-year and 5-year risk.

Then try chapter questions 21 and 34.` });
  S({ k: "27.5 Equity and cultural safety", t: "“Most of those foods aren't sold at our store”", max: 21, body: [
    { stat: "2 to 3 times higher", b: "rates of progression to kidney failure for **First Nations people in Alberta** than for non-First Nations people, **at every level of eGFR and albuminuria**" },
    { cards: [{ h: "Culturally safe kidney care", c: "accent5", b: ["Ask **what matters** to the client and family", "Offer **home dialysis,** telehealth, coordinated travel where possible", "**Indigenous patient navigators, Elders** when the client wishes"] }], cols: 1, dot: true },
    { box: "ask", b: "Agnes, 58, from a fly-in community, has a potassium of 5.6 and a diet handout. What do you say?" }], src: "Source: Samuel et al. (2014), for rates. Other points from section 27.5.",
    n: `Biology does not explain this pattern. It reflects colonization, the Indian Act, residential schools, loss of traditional lands and foods, underfunding of health services and infrastructure on reserve, and racism in health care. Hemodialysis three times a week may mean moving away from family, land, language and ceremony.

Points to listen for (chapter question 33): believe the client, ask what foods they can get, and plan with them and the kidney dietitian around those foods. Do not repeat the handout or judge.

Her full words: "Most of those foods aren't sold at our store, and what is there costs too much." Ask about food and water security instead of assuming. Use plain language, with an interpreter if needed.` });
  S({ k: "27.6 Complications", t: "Almost every body system is affected", max: 20, body: [
    { table: [["The kidneys", "What you will see"], ["Keep **sodium and water**", "Rising BP, edema, crackles, **heart failure**"], ["Keep **potassium and acid**", "Weakness, ECG changes; fatigue, muscle and bone loss"], ["Make less **erythropoietin**", "**Anemia:** fatigue, pallor, breathless on exertion"], ["Keep **phosphate,** activate less **vitamin D**", "**Low calcium,** bone pain, fractures, stiff vessels"], ["Clear **drugs and insulin** slowly", "**Toxicity; low blood glucose**"], ["Keep **wastes**", "Nausea, itching, restless legs; later confusion, pericarditis, bleeding"]], w: [5, 7], less: 0 },
    { box: "key", b: "**Cardiovascular disease** is the leading cause of death in CKD." }], src: "From Table 27.9 of the chapter.",
    n: `Many changes do not appear until GFR is below about 30, G4. That is why routine blood and urine tests matter. Iron deficiency is also common in anemia. "Stiff vessels" means calcified blood vessels; parathyroid hormone rises too.

Low glucose is a risk with insulin or sulfonylureas. Infection and poor nutrition are common: slow wound healing and muscle wasting.

Ask about foamy urine, getting up at night to pass urine, fatigue, breathlessness, poor appetite, nausea, itching, poor sleep and restless legs. Ask about housing, income, distance to care and what matters most.

Then try chapter question 23: Anita's results.` });
  S({ k: "27.7 Slowing CKD", t: "Lower the pressure inside the filter", max: 20, body: [
    { cards: [{ h: "The team aims for", c: "accent3", b: ["Systolic **below 130;** higher may suit frailty, falls or orthostatic hypotension", "**ACE inhibitor or ARB** when there is albuminuria", "**SGLT2 inhibitor,** with or without diabetes"] }, { h: "Food and daily life", c: "accent5", b: ["Sodium **under 2 g a day**", "**No salt substitutes:** potassium chloride", "Potassium and phosphate limits **from blood results**"] }], dot: true },
    { box: "key", h: "A small early change is expected", b: "A small rise in creatinine after an ACE inhibitor or ARB, or a small dip in eGFR after an SGLT2 inhibitor. **Creatinine up more than 30% within 4 weeks** of starting or increasing an ACE inhibitor or ARB: **report it**." }], src: "Sources: Goupil et al. (2025), for blood pressure; KDIGO CKD Work Group (2024), for medicines and food.",
    n: `SGLT2 means sodium–glucose cotransporter 2. They can be started when eGFR is 20 or higher. Salt substitutes are usually potassium chloride; avoid them unless the kidney team approves. Bananas, orange juice and potatoes are high in potassium. Adults with G3 to G5: 0.8 g of protein per kg a day, with referral to a kidney dietitian.

Type 2 diabetes with CKD: Diabetes Canada recommends an ACE inhibitor or ARB first. An SGLT2 inhibitor, subcutaneous semaglutide [GLP-1 receptor agonist] and finerenone can be added (Tobe et al., 2025).

Priorities in order: find dangerous changes; support targets; keep medications safe; manage symptoms; prepare early for kidney failure; address equity and mental health.

Clients receive all routine vaccines, plus pneumococcal and hepatitis B. Hepatitis B is a higher dose, with a blood test afterwards.

Going Deeper, RN required and PN optional: KDIGO suggests systolic below 120 when tolerated, only with a standardized office technique (Cheung et al., 2021). Check which target the prescriber has set.

Before this slide, ask chapter question 28.` });
  S({ k: "27.7 Medications", t: "What to check, and when to hold", max: 20, big: true, body: [
    { table: [["Medication", "Hold or question if"], ["**ramipril** [ACE inhibitor], **losartan** [ARB]", "Creatinine up more than 30% in 4 weeks, high potassium, symptomatic low BP. **Never both together. Harmful in pregnancy**"], ["**empagliflozin, dapagliflozin** [SGLT2 inhibitor]", "Sick day, fasting, before major surgery. **Hold and report symptoms of ketoacidosis, even with near-normal glucose**"], ["**metformin** [biguanide]", "**Stopped below eGFR 30;** lower dose at 30–44; held on a **sick day** and in AKI"], ["**calcium carbonate, sevelamer** [phosphate binder]", "**With meals.** High calcium with calcium carbonate"], ["**darbepoetin alfa** [erythropoiesis-stimulating agent]", "**Hemoglobin 115 or higher,** up more than 10 in 2 weeks, uncontrolled BP, stroke, clot: **hold, call**"]], w: [5, 7.2], less: 0 }], src: "From Table 27.10 of the chapter.",
    n: `Ramipril and losartan: blood pressure, potassium and creatinine within 2 to 4 weeks of starting or changing the dose. Angioedema can occur with ACE inhibitors. Teach genital hygiene with SGLT2 inhibitors.

Darbepoetin: hemoglobin in g/L, checked weekly after starting or changing the dose until stable. Higher levels raise the risks of stroke, clots and hypertension.

Finerenone: started only when potassium is 4.8 mmol/L or less; hold or question at a potassium above the prescriber's limit, commonly 5.5. Semaglutide: report vomiting or diarrhea with poor fluid intake, because dehydration can worsen kidney function. Severe abdominal pain (possible pancreatitis): hold and report. Atorvastatin: unexplained muscle pain or weakness; dark urine with it is possible rhabdomyolysis. Iron sucrose: suspended during active infection; watch for hypersensitivity. Sodium zirconium cyclosilicate adds sodium: watch for edema. Phosphate binders: separate from levothyroxine and quinolones. NSAIDs are generally avoided in CKD, and so are antacids and laxatives that contain magnesium or aluminum and enemas that contain phosphate, unless the kidney team prescribes them.

Before this slide, ask chapter question 22, and question 31 (RN).` });
  S({ k: "27.7 Sick-day plan", t: "Cannot keep fluids down? Pause the SADMANS", max: 21, body: [
    { table: [["", "Pause for a short time"], ["**S**", "**Sulfonylureas**"], ["**A**", "**ACE inhibitors**"], ["**D**", "**Diuretics,** direct renin inhibitors"], ["**M**", "**Metformin**"], ["**A**", "**ARBs**"], ["**N**", "**NSAIDs**"], ["**S**", "**SGLT2 inhibitors**"]], w: [1, 11], less: 0 },
    { box: "teach", h: "Restart", b: "When **eating and drinking normally** again. Give the client a **written list**." }], src: "Source: Diabetes Canada (n.d.).",
    n: `Pause them when a client is vomiting, has diarrhea or cannot keep fluids down.

Teach the red flags in CKD: sudden swelling or rapid weight gain beyond the amount the team has asked the client to report, shortness of breath, much less urine, severe weakness or a pounding or irregular heartbeat, confusion, or chest pain. Contact the kidney team, or go to the emergency department if severe.

Activity, two minutes: students write a sick-day list for a client who takes metformin, ramipril and empagliflozin. All three are on it.

Then try chapter question 30.` });

  d.part("Kidney failure: the choices");
  S({ dark: true, k: "Anita Persaud · Case 2, kidney clinic", t: "Someone who likes “to manage things myself”", max: 21, body: [
    { vit: [["eGFR", "18", "60 or more", "bad"], ["Urine ACR", "92", "2.0 or less", "bad"], ["Potassium", "5.3", "3.5–5.1", "bad"], ["Hemoglobin", "94", "120–160 g/L", "bad"], ["Phosphate", "1.92", "1.0–1.5", "bad"], ["Blood pressure", "146/88", "", "bad"]] },
    { p: "Anita, 61, has had type 2 diabetes for 18 years. She works part-time at a library and lives on a farm, **90 km from the nearest dialysis unit**. She is tired and itchy." },
    { box: "ask", b: "She says, “I can't picture driving 90 km three times a week in a snowstorm.” What do you say first?" }],
    n: `Her chapter words: "someone who likes to manage things myself." eGFR is unchanged from 4 months ago; ACR was high on two samples. This is CKD G4 A3, very high risk, so planning for kidney failure should start now (chapter question 21). Bicarbonate 19, calcium 2.02. Her 2-year risk of kidney failure is 34%.

Points to listen for (chapter question 24): acknowledge what matters to her, the drive and her work, and explore options that fit her life, including home-based ones, before recommending anything.

Later: a large hernia and previous abdominal surgery made peritoneal dialysis unsuitable. She chose a satellite unit 30 km from home, plans to ask about home hemodialysis training once her fistula is working well, and is being assessed for transplant.` });
  S({ k: "27.8 Four options", t: "No option is right for everyone", max: 20, big: true, body: [
    { table: [["", "Hemodialysis, in centre or home", "Peritoneal dialysis", "Transplant", "Conservative"], ["Where", "Usually **3 times a week, 4–5 hours;** or at home after training","**Home,** daily or overnight", "Surgery, then clinic", "Home, community, palliative"], ["Food, fluid", "**Most** restricted", "Usually less", "**Least** restricted", "By comfort"], ["Main risks", "Low BP, access infection or clot, **high potassium between sessions**", "**Peritonitis,** hernia, high glucose", "**Rejection, infection,** cancer", "Uremic symptoms; shorter survival for some"]], w: [1.7, 3.2, 2.6, 2.4, 2.5], less: 0 },
    { box: "key", h: "When dialysis starts", b: "**Symptoms or complications,** or eGFR about **6**, whichever comes first. Planning begins **months to years earlier**." }], src: "From Table 27.11 of the chapter. On starting: Nesrallah et al. (2014).",
    n: `Dialysis is not started simply because eGFR has reached G5. Symptoms or complications: uremic symptoms, or fluid overload, hyperkalemia or acidosis that do not respond to treatment. The client's preferences are part of the decision.

Early planning means a permanent access is ready and the client does not start in an emergency through a catheter.

Your role: explain each option in plain language, explore what matters most, and support the choice.` });
  S({ k: "27.8 Vascular access", t: "Protect the arm: feel the thrill, hear the bruit", split: .56, max: 21, left: [
    { ul: ["**Fistula:** lowest infection and clotting", "**Graft:** used sooner, clots and infects more", "**Catheter:** used at once, **highest infection risk**"] },
    { box: "safety", h: "Every shift", b: "**Feel for a thrill, listen for a bruit.** Absent? **Report immediately**." },
    { box: "safety", h: "Never on the access arm", b: "**Blood pressures, blood draws, IVs,** tight sleeves, jewellery" }], right: [{ fig: "f7" }], src: "From the Clinical Safety box in section 27.8.",
    n: `A thrill is a buzzing vibration; a bruit is a continuous whooshing sound. A lost thrill or bruit may signal a clot, which often needs treatment within hours to save the access. Post a sign.

Check for infection: redness, warmth, drainage, fever. Check for steal syndrome: a cold, pale, painful or numb hand. After dialysis, check for bleeding from the needle sites. In darker skin, redness may look darker, purple or grey, and a pale hand may look grey: compare with the other arm and feel for warmth, swelling and tenderness.

A fistula takes weeks to months to grow strong enough. A dialysis catheter is accessed by trained staff with strict asepsis; never use it for routine infusions or blood sampling unless agency policy specifically allows it.

Before this slide, ask chapter question 25.` });
  S({ k: "27.8 Hemodialysis complications", t: "Fluid pulled off faster than it can refill", max: 21, body: [
    { cards: [{ h: "BP drops, cramps", c: "accent2", b: ["**Lie the client flat**", "**Reduce or pause** fluid removal", "**Saline as ordered**", "Review intake and dry weight"] }, { h: "First sessions", c: "accent4", b: ["**Headache, nausea, restless, confused,** rarely seizures", "Disequilibrium: **brief, gentle** first treatments"] }], dot: true },
    { box: "safety", h: "Emergencies", b: "**A disconnected line with hemorrhage. Air embolism. High potassium after a missed session.**" }], src: "From section 27.8 of the chapter.",
    n: `Intradialytic hypotension is most likely after a large weight gain between sessions. Early warnings are dizziness, nausea and painful cramps. Teach the client to limit sodium and fluid between sessions. Disequilibrium is most likely when urea is very high and is removed quickly.

Access problems: clotting, narrowing, infection and bleeding. Heparin is usually given to stop clotting in the machine.

A missed session: expect high potassium and fluid overload, and report promptly. RN level: chapter question 27, when Anita misses her Friday session because of a snowstorm.

Before this slide, ask chapter question 26.` });
  S({ k: "27.8 Peritoneal dialysis", t: "Cloudy fluid is an emergency", split: .56, max: 21, left: [
    { steps: ["Sterile fluid runs **into the abdomen**", "It **dwells** while wastes and water move in", "It is **drained and replaced**"] },
    { box: "safety", h: "Peritonitis", b: "**Cloudy drained fluid, abdominal pain.** Teach: **keep the bag and call the PD unit the same day**." },
    { box: "key", b: "Done at **home;** suits clients far from a unit. Needs training, space and **careful technique**." }], right: [{ fig: "f8" }], src: "Sources: Li et al. (2022), for signs of peritonitis; University Health Network (2026), for teaching.",
    n: `The client's own peritoneum is the membrane. In continuous ambulatory peritoneal dialysis, CAPD, the client does about four exchanges a day by hand. In automated peritoneal dialysis, APD, a machine does them overnight.

Other problems: exit-site infection, catheter blockage, hernias, high blood glucose from the dextrose, and weight gain.

Before this slide, ask chapter question 29.` });
  S({ k: "27.8 Transplant", t: "Longest survival, medicine for life", split: .56, max: 21, left: [
    { ul: ["**Best before dialysis** is needed; talk early about **living donation**", "**Immunosuppressants for life:** tacrolimus, mycophenolate, prednisone", "Risks: **infection, cancer,** diabetes, hypertension"] },
    { box: "safety", h: "Report: possible rejection", b: "**Less urine. Rising weight or edema. Fever. Tenderness over the graft.** A **rising creatinine** may be the only sign." }], right: [{ fig: "f9" }], src: "From section 27.8 of the chapter. On tacrolimus: Astellas Pharma Canada (2025).",
    n: `Longest survival and best quality of life are for suitable candidates. In the picture, the new kidney sits low in the abdomen, joined to the iliac vessels and the bladder. The diseased kidneys usually stay in place.

Tacrolimus [calcineurin inhibitor immunosuppressant]: trough blood levels just before the next dose, many interactions, and no grapefruit. Tremor, especially of the hands, is common: clients report it but never stop the drug on their own. They also report fever, and ask the transplant team before any vaccine, because live vaccines are avoided. These three are the common combination, not the only one. Mycophenolate mofetil [antimetabolite immunosuppressant]; prednisone [corticosteroid].

Before this slide, ask chapter question 32.` });
  S({ dark: true, k: "27.8 Conservative kidney management · practise in pairs", t: "Not “no treatment”", max: 22, body: [
    { quote: "I don't want to spend my last years hooked up to a machine.", by: "Margaret, 86, with kidney failure, heart failure and frailty. Her daughter looks upset." },
    { box: "ask", h: "Role play", b: "What do you say to Margaret? What do you say to her daughter? Swap roles, then compare." }],
    n: `Points to listen for (chapter question 35, RN): ask Margaret what matters most to her, arrange a team meeting about conservative kidney management, respect her choice, make sure she knows about all the options, and involve her daughter as Margaret wishes. Do not frighten her, and do not recruit her daughter to persuade her.

Conservative kidney management is planned, active care: medications that protect the kidney and control symptoms; care for anemia, fluid, itching, nausea, pain and breathlessness; palliative care, advance care planning and family support. It is often chosen by frail older adults with several illnesses, for whom dialysis may add burden without adding much life. KDIGO advises telling people about conservative care as well as dialysis and transplant (KDIGO CKD Work Group, 2024). Listen, respect the choice and involve the family members the client wants involved (College of Nurses of Ontario, 2026a).` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: in pairs, one student names a number from today, such as 0.5, 6.5 or 1 kg; the other says what it means and what to do.

For next time: Case 1 and Case 2 online, and the practice questions for sections 27.1 to 27.8.`);
  d.closing(["Astellas", "Cheung", "College of Nurses of Ontario. (2026b)", "College of Nurses of Ontario. (2025)", "College of Nurses of Ontario. (2026a)", "Diabetes Canada. (n.d.)", "Emergency Care BC", "Goupil", "Kidney Disease: Improving Global Outcomes (KDIGO) Acute", "Kidney Disease: Improving Global Outcomes (KDIGO) CKD Work", "Kidney Foundation of Canada. (2022a)", "Lapi", "Li, P. K.", "Macdonald", "Nesrallah", "Samuel", "Tobe", "UK Kidney", "University Health"]);
};
