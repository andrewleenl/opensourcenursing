// Chapter 6. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = "Ch06_Recognizing_Deterioration_and_Shock_Lecture_Presentation.pptx";
exports.caps = { f12: "Pericardial effusion progressing to cardiac tamponade." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "er_team", topics: ["Spotting deterioration, and getting help early", "What shock is, and its four types", "What to do first for each type", "Anaphylaxis, sepsis and safe infusions"],
    n: `Welcome to Chapter 6. Every sign of deterioration in this chapter is either a compensatory mechanism working hard or a compensatory mechanism failing.

We follow Gérald Thibault through one night of hidden bleeding, and Hana Yousef through a reaction to an antibiotic.

Timing for two hours: baseline and recognizing deterioration, about 35 minutes; shock and its assessment, about 25; hypovolemic shock and Mr. Thibault, about 25; the other types, about 25; wrap-up, about 10.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Explain how the body **delivers oxygen**, and defends blood pressure", "Recognize **early and late cues** of deterioration", "Tell the **four types of shock** apart", "**Prioritize** care for a client in shock", "**Escalate** with SBAR and rapid response", "Give **culturally safe** care and teaching"], cols: 2 }],
    n: `In full: explain how cardiac output, vascular tone, blood volume and oxygen content determine oxygen delivery; recognize trends in vital signs, early warning scores, the shock index, and changes in mental status, skin and urine output; differentiate hypovolemic, cardiogenic, obstructive and distributive shock and interpret key results; carry out care including fluids, blood, oxygen, positioning and safe monitoring of high-alert medications; distinguish RPN and RN accountabilities as instability increases; and teach clients and families, including anaphylaxis action plans and recovery after critical illness.

Going Deeper content is required for RN students and optional for PN students. Advanced content goes beyond entry-level depth.` });
  S({ dark: true, k: "Mr. Thibault · Case 1, 0200", t: "Black stools, and dizzy on standing", max: 22, body: [
    { vit: [["Heart rate", "98", "was 76"], ["Blood pressure", "124/96", "was 138/78"], ["Resp. rate", "22"], ["SpO₂, room air", "95%"], ["NEWS2", "4"]] },
    { p: "Gérald Thibault, 71, takes **apixaban, metoprolol** and, on his own, **naproxen**. He is restless. His skin is cool and clammy." },
    { box: "ask", b: "His blood pressure looks fine. Is it? Would you wait 4 hours for the next vital signs, as his score suggests?" }],
    n: `What he tells the RPN: two black, loose, foul-smelling stools since the evening, and dizziness on standing.

The full picture. Admitted 2 days ago for atrial fibrillation with a rapid ventricular rate, now controlled. Weight 82 kg. Apixaban [direct oral anticoagulant (factor Xa inhibitor)] 5 mg twice daily; metoprolol [beta-1 selective blocker] 50 mg twice daily; naproxen [NSAID] 500 mg twice daily, bought over the counter for knee pain. Admission hemoglobin 128 g/L (140 to 180, LOW). Temperature 36.6 °C, capillary refill 3 seconds, urine 90 mL in the past 4 hours. An RPN is caring for him on nights, working with an RN.

Answers (chapter questions 1 to 3): his pulse pressure has narrowed from 60 to 28 mmHg, a sign that his body is compensating for lost volume. His NEWS2 is 4, a low aggregate score, and it does not override judgment. The RPN consults the RN now. Do not walk him to the bathroom.` });

  d.part("The normal baseline");
  S({ k: "Introduction · Oxygen delivery", t: "Shock means the tissues are short of oxygen", max: 24, body: [
    { cards: [{ h: "The pump", c: "accent2", b: ["Heart rate and strength"] }, { h: "The volume", c: "accent3", b: ["Blood in the vessels"] }, { h: "The pipes", c: "accent4", b: ["Vessel tone, or a blockage"] }, { h: "The cargo", c: "accent5", b: ["Hemoglobin and its oxygen"] }] },
    { box: "key", b: "Shock is **poor perfusion**, not one blood pressure number. Early on, blood pressure can be **normal or even high**." }], src: "On the definition of shock: Vincent and De Backer (2013).",
    n: `Shock is a life-threatening state of circulatory failure. Oxygen delivery falls short of what the tissues need, or the cells cannot use the oxygen they receive.

Oxygen delivery depends on cardiac output and arterial oxygen content. Cardiac output is heart rate multiplied by stroke volume. Stroke volume depends on preload, contractility and afterload.

A client with an SpO₂ of 98% and a hemoglobin of 70 g/L carries far less oxygen than one with a hemoglobin of 140 g/L.

Going Deeper, RN required and PN optional: in the chapter's worked example, a bleeding client's oxygen delivery falls by about 60%, from about 935 to 380 mL/min, while the SpO₂ may still read 98%. Giving more oxygen to a bleeding client cannot replace giving blood.` });
  S({ k: "Introduction · Compensation", t: "The body hides the problem at first", split: .55, max: 22, left: [{ fig: "f2" }], right: [
    { steps: ["**Heart** beats faster and harder", "**Vessels** tighten: cool, pale, clammy skin", "**Kidneys** save water: urine falls"] },
    { box: "key", b: "In early **hypovolemic** shock, pulse pressure narrows before the systolic pressure drops." }],
    n: `The baroreceptor reflex works within seconds. Blood is redirected away from the skin, gut and kidneys toward the heart and brain. Hormones follow over minutes to hours: angiotensin II constricts vessels, and aldosterone and ADH hold sodium and water. Urine output falls, often well before the blood pressure drops. Thirst increases and glucose rises.

Pulse pressure is systolic minus diastolic. It narrows in early hypovolemic shock and often widens in distributive shock.

Mean arterial pressure: diastolic plus one-third of the pulse pressure. For 120/80 it is about 93 mmHg. Below a MAP of roughly 60 to 65 mmHg, protection of the brain and kidneys begins to fail.

Try it: what is the MAP at 92/48? 48 plus one-third of 44, about 63 mmHg.` });

  d.part("Recognizing deterioration");
  S({ k: "6.1 Reading the trend", t: "Deterioration is a trend, not a number", max: 20, big: true, body: [
    { table: [["What changes", "What it can mean", "What you do"], ["**Respiratory rate** climbing", "Often the first sign: acidosis, low oxygen, pain, fever", "**Count** a full 60 seconds; report the trend"], ["**Heart rate** climbing", "Falling stroke volume", "Look for bleeding or fluid loss; shock index"], ["**New confusion**, restlessness", "Poor brain perfusion, low oxygen, low glucose", "Check **glucose and SpO₂**; escalate"], ["**Urine** below 0.5 mL/kg/h", "Poor kidney perfusion", "Check for a blocked catheter or retention; report"], ["**“Something is wrong”**", "Can come before the numbers change", "Full vital signs; escalate if concerned"]], w: [3.2, 4.2, 4.4], less: 0 }], src: "From section 6.1 and Table 6.4 of the chapter.",
    n: `Compare every set with the client's baseline and the previous few sets.

Failure to rescue is death after a complication that could have been recognized and treated. Common causes: a respiratory rate that was estimated, values not compared with earlier ones, a busy shift, and doubt about whether a finding is bad enough to call.

Late signs: blood pressure in hypovolemic and cardiogenic shock, and SpO₂.

Beta-blockers, pacemakers and older age blunt the heart rate.

Older adults: a "normal" blood pressure can be a large drop for someone whose usual systolic is 160 mmHg. Children: hypotension is a late, pre-arrest sign. Pregnancy: a client may lose a lot of blood before vital signs change; after 20 weeks, use left lateral tilt rather than lying flat.` });
  S({ k: "6.1 Peripheral perfusion", t: "Ten seconds at the bedside", split: .54, max: 22, left: [{ fig: "f4" }], right: [
    { ul: ["Press until it blanches, then release", "More than **2 seconds** is slow", "Feel for **cool, clammy** skin", "Look for **mottling**, often at the knees first"] },
    { box: "safety", b: "A cold finger with a poor waveform gives an SpO₂ you **cannot trust**." }],
    n: `Slow refill with cool, mottled or clammy skin tells you the body is shutting down blood flow to the periphery.

The photo shows the test on the toe of a training manikin. You can use a fingertip or a nail bed.

Mottling is a patchy, lace-like purple discolouration that usually starts around the knees and spreads outward as perfusion worsens. In shock it is an ominous sign. In darker skin it may look darker, purple or grey, or be hard to see, so rely as well on skin temperature, clamminess and capillary refill. Lace-like patterns also have chronic and harmless causes, so interpret it with the rest of your assessment.

Activity: students test their own capillary refill now, then again after holding something cold.` });
  S({ k: "6.1 Early warning scores", t: "Let the score call for help. Never let it stop you", max: 22, body: [
    { cards: [{ h: "Score 5 or 6, or 3 in one sign", c: "accent4", b: ["**Urgent** response"] }, { h: "Score 7 or more", c: "accent2", b: ["**Emergency** response"] }] },
    { ul: ["**New confusion** scores 3 on its own", "**Shock index** = heart rate ÷ systolic. **Above 0.9** is a warning"] },
    { box: "judgment", b: "Worried about a client with a low score? **Escalate anyway.**" }], src: "On NEWS2: Royal College of Physicians (2017, 2020). On the shock index: Padkins et al. (2024).",
    n: `These are NEWS2 thresholds. NEWS2 is for adults aged 16 or older who are not pregnant; use your hospital's pediatric and obstetric early warning tools for children and pregnant clients. Several Canadian centres use the Hamilton Early Warning Score (HEWS). Learn the tool your hospital uses.

A guessed respiratory rate gives false reassurance.

NEWS2 has a separate SpO₂ scale for clients with a prescribed target of 88 to 92%. A threshold can be changed for one client only after the team assesses and documents it.

Shock index example: a heart rate of 108 and a systolic pressure of 112 give 0.96, while each number still looks acceptable. Ontario's massive hemorrhage recommendations list the shock index, with a cut-off between 1.0 and 1.4, among the triggers for a massive hemorrhage protocol (Ontario Regional Blood Coordinating Network, 2025).

qSOFA predicts outcome in suspected infection. It is not recommended on its own as a screening test.

Try it: work out the shock index for Mr. Thibault at 0200. It is 98 divided by 124, below 0.9.` });
  S({ k: "6.1 and 6.3 Escalation", t: "Who to call, and how fast", max: 20, big: true, body: [
    { table: [["Notify the MRP promptly", "Call rapid response now"], ["NEWS2 5 or 6, or 3 in one sign not listed at right", "**NEWS2 7 or more**"], ["Shock index above 0.9", "**Systolic 90 or less, or MAP below 65 mmHg**"], ["Lactate above range, or above 2 in suspected infection, up to 4.0 mmol/L", "**Lactate above 4.0 mmol/L**"], ["Urine below 0.5 mL/kg/h for 2 hours", "**New confusion** or drowsiness"], ["RPN consults the RN", "**Rate 25 or more, or 8 or less;** SpO₂ below target on oxygen"]], w: [5, 6.4], less: 0 },
    { box: "safety", b: "**You never need permission** to call when criteria are met, or when you are seriously concerned." }], src: "From Table 6.10 of the chapter. MRP: most responsible provider.",
    n: `Left column: use SBAR, expect assessment within 60 minutes (Royal College of Physicians, 2020), and increase vital signs to at least hourly.

Right column: stay with the client, monitor continuously, and prepare IV access, oxygen and emergency equipment.

Also in Table 6.10. Stridor, facial or tongue swelling, wheeze, or hypotension after a new drug, blood product or allergen: treat as anaphylaxis. Hypotension with distended neck veins and absent breath sounds on one side, or muffled heart sounds: suspect tension pneumothorax or tamponade, and call the response team or a code immediately. Unresponsive, no normal breathing, or no pulse: call a code blue and start CPR.

New confusion scores 3 on NEWS2, and it is also a reason to call the response team now. If a finding fits more than one row of the table, follow the more urgent row.` });
  S({ k: "6.1 SBAR", t: "Priya, the charge nurse, calls about Mrs. Leblanc", max: 20, big: true, body: [
    { table: [["SBAR", "What Priya says"], ["Situation", "“… I'm calling about Marie Leblanc in room 612, day 2 after a laparoscopic bowel resection. …”"], ["Background", "“She's 78 … Her usual blood pressure is in the 140s. …”"], ["Assessment", "“Heart rate 104 up from 88, blood pressure 118/76 down from 142/80, respiratory rate 24 … I'm worried about sepsis …”"], ["Recommendation", "“I'd like the team to assess her now. …”"]], w: [2.2, 9], less: 0 },
    { box: "ask", h: "Your turn", b: "Which single finding should have triggered escalation, even if every other vital sign had been normal?" }],
    n: `The story: an RPN on nights. Mrs. Leblanc, 78, is on day 2 after a laparoscopic bowel resection. At 0300 her husband said, "She's not herself. She keeps asking where she is." The RPN counted her breathing for a full minute and went straight to Priya, the RN in charge.

The full call.
S: "This is Priya, charge nurse on 6 West. I'm calling about Marie Leblanc in room 612, day 2 after a laparoscopic bowel resection. She has new confusion and a NEWS2 of 8."
B: "She's 78 and takes ramipril for hypertension. Her usual blood pressure is in the 140s. She was alert and walking on days."
A: "Heart rate 104 up from 88, blood pressure 118/76 down from 142/80, respiratory rate 24, SpO₂ 94% on room air, temperature 38.3, and only 40 mL of urine in 3 hours. Her abdomen is more tender than on days. I'm worried about sepsis, possibly from an anastomotic leak."
R: "I'd like the team to assess her now. Can I draw a lactate and blood cultures and start oxygen while you're on the way?"

Her lactate was 3.6 mmol/L, and she went to the operating room that morning. Her husband noticed first.

Answer: new confusion.` });
  S({ k: "6.1 Scope in practice", t: "When a stable client stops being stable", max: 22, body: [
    { table: [["", "RPN, autonomous", "RN involved, or RN provides care"], ["Complexity", "Stable, clear plan of care", "New organ dysfunction; frequent titration"], ["Predictability", "Vital signs stable over time", "Trending, new or worsening signs"], ["Risk", "Low; change is easy to detect", "High; change is subtle and fast"]], w: [2, 4, 5], less: 0 },
    { box: "scope", b: "**Any nurse** can call the rapid response team or a code directly. Consultation must **never delay help**." }], src: "From Table 6.5 of the chapter. On scope: College of Nurses of Ontario (2026b).",
    n: `Both RPNs and RNs are accountable for recognizing deterioration, acting on it and escalating.

The RPN consults the RN, and escalates according to hospital policy, for any of these: an early warning score at the urgent threshold or a single parameter scoring 3; new confusion or a decreased level of consciousness; a shock index above 0.9; systolic blood pressure of 90 mmHg or less, or a fall of 40 mmHg from baseline; urine output below 0.5 mL/kg/h for 2 consecutive hours; a new oxygen requirement or SpO₂ below target; new bleeding, chest pain or signs of anaphylaxis; or worry for any reason.

When a client becomes unstable, care is often transferred to an RN, or the RN works closely with the RPN, who keeps contributing.` });
  d.q("q14", { k: "6.1 Check your understanding", t: "Which finding needs follow-up right away?", why: [["C", "New confusion scores 3 on its own. With an infection and a pressure well below her baseline, it may signal sepsis"], ["Not A", "Within the normal range, though bisoprolol may be hiding a faster rate"], ["Not B", "Mildly raised; scores 0 on NEWS2"], ["Not D", "Within the normal range"]],
    n: "Ask students to cover the options and name the most worrying cue first.", na: "Her blood pressure is more than 30 mmHg below her baseline. Ask: what would you check at the bedside before you call? Glucose, SpO₂, orientation and a full set of vital signs." });

  d.part("Shock");
  S({ k: "6.2 Classification", t: "Four ways the circulation can fail", max: 20, big: true, body: [
    { table: [["", "Hypovolemic", "Cardiogenic", "Obstructive", "Distributive"], ["Problem", "Too little volume", "Pump failure", "Blocked flow", "Wide, leaky vessels"], ["Example", "Bleeding", "Heart attack", "Tension pneumothorax", "**Sepsis,** anaphylaxis"], ["Neck veins", "Flat", "**Distended**", "**Distended**", "Not distended"], ["Skin", "Cool, clammy", "Cool, clammy", "Cool, clammy", "Often **warm early**"], ["First", "Stop losses; volume or **blood**", "Restore coronary flow; **avoid overload**", "**Relieve** the blockage", "Treat the cause; fluids"]], w: [1.5, 2.6, 2.7, 2.6, 2.7], less: 0 },
    { box: "key", b: "Name the type. Fluid helps one client and **harms** another." }], src: "From Table 6.6 of the chapter.",
    n: `Septic shock is by far the most common type in intensive care. Real clients often have more than one type at once.

The distributive column describes early septic shock: preload is low to normal, and cardiac output is often normal or high once fluids are given. The skin is cool and mottled later. Vasopressors are part of treatment. Neurogenic shock is the third distributive form.

Obstructive neck veins are distended in tension pneumothorax, tamponade and massive pulmonary embolism; they may be flat if the client is also hypovolemic. Ventricular filling (preload) is still low in obstructive shock: the ventricles cannot fill even though the neck veins are distended.

Risks across all types: older age, frailty, chronic heart, lung, kidney or liver disease, immunosuppression, recent surgery or devices, beta-blockers and anticoagulants. Long transport times, poverty, language barriers and racism can delay care.` });
  S({ k: "6.2 Stages", t: "The window is before the pressure falls", split: .5, max: 22, left: [
    { cards: [{ h: "Compensating", c: "accent5", b: ["Fast heart and breathing", "Cool skin, anxious, less urine", "**Blood pressure near baseline**"] }, { h: "Failing", c: "accent2", b: ["**MAP below 65 mmHg**", "Confused, mottled, rising lactate"] }], cols: 1, dot: true }], right: [{ fig: "f6" }],
    n: `The chapter names four stages. Initial: few or no outward signs, and lactate may begin to rise. Compensatory. Progressive, or decompensated. Refractory: profound hypotension despite maximal therapy, bradycardia, no urine, coma and multiple organ failure.

Treatment that starts while compensation still holds is much more likely to reverse shock.

In the cell: oxygen falls below demand; cells switch to anaerobic metabolism and make lactate; ion pumps fail and potassium leaks out; capillaries leak; organs fail.

Lactate: above 2.5 mmol/L is above the reference interval. Above 4.0 mmol/L is critical in many Canadian laboratories. In a client with suspected infection, a lactate above 2 mmol/L already counts as abnormal and is reported. It also rises with liver failure, seizures, intense exercise, an epinephrine infusion or metformin toxicity. A falling lactate over the first hours is reassuring.

Complications: acute kidney injury, acute respiratory distress syndrome, disseminated intravascular coagulation with clotting and bleeding at once, and failure of the liver, gut, heart and brain.` });
  S({ k: "6.3 Assessment", t: "ABCDE: find it, treat it, move on", split: .56, max: 22, left: [
    { steps: ["**Airway:** stridor, hoarse voice, swelling", "**Breathing:** rate, crackles, wheeze, a silent side", "**Circulation:** pulses, skin, neck veins, urine", "**Disability:** alertness, pupils, **glucose**", "**Exposure:** bleeding, rash, drains; then **keep warm**"] }], right: [{ fig: "f7" }],
    n: `Assess and treat each in order, reassess after every intervention, and call for help early.

Neck veins, with the head of the bed at 30 to 45 degrees: distended veins in a hypotensive client point toward cardiogenic or obstructive shock. Flat veins suggest hypovolemia or vasodilation.

Disability: use AVPU or the Glasgow Coma Scale. Hypoglycemia can mimic or complicate shock.

History: ask about sudden or gradual onset, bleeding or fluid loss, chest pain, infection and devices, new medications, foods, contrast, blood products or stings, allergies, current medications and goals of care. Stopping long-term corticosteroids abruptly can cause adrenal crisis.

Insert an indwelling catheter only when ordered and when hourly measurement is truly needed.` });
  S({ k: "6.3 Clinical safety", t: "Five thoughts that delay rescue", max: 20, big: true, body: [
    { table: [["You think", "But"], ["“The blood pressure is fine.”", "It stays up until **late** in hypovolemic and cardiogenic shock"], ["“The heart rate isn't that high.”", "**Beta-blockers** and older age blunt it"], ["“The saturation is 98%.”", "It says nothing about **hemoglobin** or cardiac output"], ["“She's quiet now; she's settled.”", "She may be **losing brain perfusion**. Reassess"], ["“I'll recheck in an hour.”", "**Stay.** Vital signs at least every 15 minutes; escalate"]], w: [4.4, 7], less: 0 },
    { box: "safety", b: "Never send a client in suspected shock for tests **without a nurse** who can monitor and respond." }],
    n: `These are the five traps in the chapter's Clinical Safety box.

Pacemakers and spinal cord injury also blunt a fast heart rate. A heart rate of 90 in a client taking metoprolol [beta-1 selective blocker] may represent a large sympathetic effort.

Pulse oximeters can also read falsely high in people with darker skin (Chapter 12, section 12.5), so read the number together with the respiratory rate, work of breathing and mental status.

A drowsy client may also be retaining carbon dioxide.

Laboratory traps: hemoglobin may be normal at first in hemorrhage, because whole blood is lost. A rising PaCO₂ in a tiring client signals impending respiratory failure. Draw blood cultures before the first antimicrobial when this does not delay treatment.

Arterial lines: never inject medications into one. Report bleeding, a disconnection, or a cool, pale hand at once.

Ask: which of these five have you heard on a unit?` });

  d.part("Hypovolemic shock");
  S({ k: "6.4 Hypovolemic shock", t: "Stop the loss, then replace what was lost", max: 22, body: [
    { cards: [{ h: "Bleeding", c: "accent2", b: ["Pressure on the wound", "Hold anticoagulants and antiplatelets", "**Blood early,** not litres of crystalloid"] }, { h: "Other fluid loss", c: "accent3", b: ["Vomiting, diarrhea, burns, diuretics", "**Isotonic crystalloid** first"] }], dot: true },
    { box: "safety", h: "Break the cycle", b: "**Cold, acidosis and poor clotting** feed each other. Warm the client, the fluids and the blood." }], src: "On hemorrhage: American College of Surgeons Committee on Trauma (2018); Ontario Regional Blood Coordinating Network (2025).",
    n: `What you will see: tachycardia, narrowed pulse pressure, cool clammy skin, thirst, low urine, restlessness then confusion, flat neck veins. Source signs: melena, hematemesis, a distended tender abdomen, a rapidly filling drain. Never stand up a client you suspect is bleeding significantly.

Two large-bore IVs, 16 or 18 gauge, as ordered. In hemorrhage, limit initial crystalloid to about 1 L and move early to blood.

Bleeding that is not massive: red cells to keep hemoglobin above 70 g/L, higher with ischemic heart disease (Thrombosis Canada, 2020). For stomach or duodenal bleeding that is not from varices, a guideline suggests a threshold of 80 g/L. Massive bleeding: massive hemorrhage protocol, with red cells at the bedside within 10 minutes of activation, and temperature above 36 °C. Watch for low ionized calcium from citrate.

Tranexamic acid [antifibrinolytic]: as soon as possible and within 3 hours of injury or protocol activation. Not routine for gastrointestinal bleeding.

Reversal of apixaban or rivaroxaban [direct oral anticoagulants]: prothrombin complex concentrate as ordered; contraindicated in heparin-induced thrombocytopenia.

Safe transfusion: two-person identification, close observation in the first 15 minutes, warming, and watching for reactions and overload. Stop fluids and reassess for crackles, rising oxygen needs or distended neck veins.` });
  S({ dark: true, k: "Mr. Thibault · 0300", t: "Is his circulation keeping up?", max: 22, body: [
    { vit: [["Heart rate", "112", "was 98"], ["Blood pressure", "112/90", "was 124/96"], ["Resp. rate", "24", "was 22"], ["Urine", "15 mL", "past hour"], ["Hemoglobin", "98", "was 128"], ["Lactate", "2.8", "0.5–2.5"]] },
    { p: "His urea is **15.8**. His creatinine is **normal**. He weighs 82 kg." },
    { box: "ask", b: "Work out his shock index. Which findings show poor perfusion? Why is his heart rate only 112? Where is he bleeding?" }],
    n: `Full results: urea 15.8 mmol/L (2.9 to 8.2, HIGH); creatinine 104 µmol/L (50 to 110, NORMAL); INR 1.4 (0.9 to 1.1, HIGH); platelets 210 (150 to 400, NORMAL); lactate 2.8 mmol/L (0.5 to 2.5, HIGH); hemoglobin 98 g/L (140 to 180, LOW). SpO₂ 95% on room air.

Answers (chapter questions 4 to 6). Shock index 112 ÷ 112 = 1.0. Poor perfusion shows in the lactate, the urine output of about 0.18 mL/kg/h, and the shock index. SpO₂ does not reflect perfusion. Metoprolol blunts his heart rate.

A urea that is high compared with creatinine, with black stools, points to the upper gastrointestinal tract.

Ask: MRP or rapid response? His shock index, lactate and urine output meet the criteria to notify the MRP promptly. If you are worried, call the team.` });
  S({ dark: true, k: "Mr. Thibault · 0315", t: "He vomits bright red blood", max: 22, body: [
    { vit: [["Heart rate", "128", "", "bad"], ["Blood pressure", "86/64", "", "bad"], ["Resp. rate", "28", "", "bad"], ["SpO₂, room air", "92%", "", "bad"]] },
    { p: "About **300 mL**. He is drowsy but rouses to voice. The critical care response team is on its way." },
    { box: "ask", b: "What do you do in the next 30 seconds? What will the team ask for when it arrives?" }],
    n: `Answers (chapter questions 7 and 8).

First: turn him onto his side and suction the blood from his mouth. A drowsy client who is vomiting blood is at high risk of aspiration. Airway comes first.

Anticipate: two large-bore IVs and a group and crossmatch; pantoprazole [proton pump inhibitor] IV; hold apixaban and naproxen; transfuse red cells. Not tranexamic acid: Ontario's recommendations no longer advise it routinely for gastrointestinal bleeding. Keep him NPO.

His hemoglobin of 98 was drawn before this bleed. A single early value cannot rule out major bleeding.

Vital signs at least every 15 minutes, continuous cardiac monitoring, hourly urine.

Later: a bleeding duodenal ulcer is clipped at endoscopy. The best sign that his organs are perfused again is urine output of 45 mL/h for 3 consecutive hours (question 9).

Teaching for home: take the stomach-protecting medication exactly as prescribed; no ibuprofen or naproxen unless your health care provider tells you to; do not restart or stop a blood thinner on your own; limit alcohol. Call 911 for vomiting blood or coffee-ground material, black or bloody stools, faintness, a racing heart or shortness of breath.` });

  d.part("Cardiogenic and obstructive shock");
  S({ k: "6.5 Cardiogenic shock", t: "Cold and wet: the pump has failed", split: .5, max: 22, left: [
    { cards: [{ h: "Cold", c: "accent3", b: ["Low blood pressure, weak pulse", "Cool, clammy, mottled skin"] }, { h: "Wet", c: "accent4", b: ["**Crackles,** frothy sputum", "Distended neck veins"] }], cols: 1, dot: true }], right: [
    { steps: ["**Sit up** if blood pressure allows; oxygen", "**12-lead ECG** within minutes", "While hypotensive, **hold and clarify** beta-blockers, nitrates, ACE inhibitors"] },
    { box: "safety", b: "A large fluid bolus can make the lungs **worse**. Question the order." }], src: "Source: van Diepen et al. (2017).",
    n: `The most frequent cause is an acute myocardial infarction that damages a large area of the left ventricle.

The spiral: weak contraction, low output, less coronary flow, more ischemia. Blood backs up into the lungs. Compensation adds work to a heart that cannot cope.

Those drugs are held while the client is hypotensive, and the orders are clarified with the prescriber.

Management: emergency angiography and reperfusion; oxygen to target; noninvasive ventilation or intubation for respiratory failure; a small fluid challenge only if there is no pulmonary congestion and the client may be hypovolemic; furosemide [loop diuretic] once blood pressure is supported, and hold and clarify it if hypotensive or hypovolemic; treatment of dysrhythmias.

Heparin [anticoagulant] runs on a pump with an independent double check. Every nurse monitors for bleeding.

Reduce demand: treat pain, rest, reduce anxiety, treat fever. Strict intake and output, daily weight.

Many clients die despite full treatment. Early palliative care involvement and goals-of-care talks are part of good care.` });
  S({ k: "6.6 Obstructive shock", t: "Relieve the obstruction within minutes", max: 20, big: true, body: [
    { table: [["", "Tension pneumothorax", "Cardiac tamponade", "Massive pulmonary embolism"], ["What blocks", "Trapped air crushes the veins", "Fluid squeezes the heart", "Clot blocks the lungs"], ["Look for", "**No breath sounds on one side**", "**Muffled heart sounds;** sudden drop in chest drainage after heart surgery", "Sudden breathlessness, low oxygen"], ["Treatment", "Decompress, then chest tube", "Drain the fluid", "Anticoagulate; dissolve or remove the clot"]], w: [1.7, 3.3, 3.3, 3.5], less: 0 },
    { box: "safety", b: "Low pressure, distended neck veins and **clear lungs?** Think obstruction. Call the team or a code." }], src: "From Table 6.14 of the chapter. On pulmonary embolism: Konstantinides et al. (2020).",
    n: `Tension pneumothorax: sudden severe dyspnea, chest pain, tachycardia, hypotension, absent breath sounds and hyperresonance on the affected side. Tracheal deviation is late. In a ventilated client, airway pressures rise suddenly. It is a clinical diagnosis: do not wait for a chest radiograph. Neck veins may be flat if the client is also hypovolemic.

Tamponade: many clients do not show all of Beck's triad (hypotension, distended neck veins, muffled heart sounds). After cardiac surgery, a sudden drop in chest tube drainage with a rising heart rate and falling pressure can mean the tubes have clotted. In tamponade, positive-pressure ventilation and medications that lower preload can cause collapse and are used only with expert guidance. Pulsus paradoxus is a fall in systolic pressure of more than 10 mmHg during inspiration.

Pulmonary embolism: fluids are given cautiously. Heparin and alteplase [thrombolytic] run on a pump with an independent double check. Report bleeding, any neurological change or persistent hypotension at once.

Nurses call for help, give oxygen, bring the equipment, assist and monitor the response. Obstruction can recur.

Clear lungs help tell obstruction from heart failure.` });

  d.part("Distributive shock");
  S({ dark: true, k: "Ms. Yousef · Case 2, 1420", t: "Ten minutes into her first antibiotic dose", max: 22, body: [
    { vit: [["Blood pressure", "84/50", "was 118/76", "bad"], ["Heart rate", "124", "", "bad"], ["Resp. rate", "28", "", "bad"], ["SpO₂, room air", "91%", "", "bad"]] },
    { p: "Hana Yousef, 34, is itchy. Her throat feels tight, and she is **hoarse and wheezing**, with hives and swollen lips." },
    { box: "ask", b: "What is happening? What do you do first, second and third? What should someone have asked before the dose?" }],
    n: `Hana Yousef is waiting for surgery for acute appendicitis. She weighs 68 kg. Her chart lists no known allergies. Piperacillin-tazobactam [extended-spectrum penicillin with beta-lactamase inhibitor] IV was started at 1410.

She says: "I had a rash with amoxicillin when I was little, but I didn't think it mattered."

Let students commit to an order before you move on. The answers are on the next slide.

What should have been asked (chapter question 22): ask directly about past reactions to medications before the first dose of a new medication, especially an antibiotic, even when the chart says no known allergies. The record may be incomplete.` });
  S({ k: "6.7 Anaphylaxis", t: "Epinephrine first, into the thigh", split: .4, max: 22, left: [{ fig: "f15" }], right: [
    { steps: ["**Stop** the trigger. Call for help", "**Epinephrine IM,** mid-outer thigh: 0.01 mg/kg, maximum 0.5 mg", "**Lie flat,** legs raised, unless vomiting or struggling to breathe. Do not stand up", "**Oxygen** and IV fluid", "**Repeat** every 5 to 15 minutes if needed"] },
    { box: "safety", b: "Never delay it for an antihistamine." }], src: "Sources: Abrams et al. (2024); Li et al. (2021).",
    n: `The site is the mid-anterolateral thigh. Use the 1 mg/mL solution, usually under a medical directive. Calculation (chapter question 19): 68 kg × 0.01 mg/kg is 0.68 mg, so give the maximum, 0.5 mg, which is 0.5 mL.

Check the concentration, the dose in milligrams and the route every time. Giving the intramuscular dose intravenously can cause severe hypertension, dysrhythmias and myocardial ischemia.

Position for comfort if the client is vomiting or in respiratory distress. A pregnant client lies on the left side. Sitting or standing suddenly can cause cardiac arrest.

Salbutamol for wheeze that persists despite epinephrine. Avoid sedating antihistamines such as diphenhydramine. Glucocorticoids do not prevent biphasic reactions. No response to 2 or 3 doses and fluids: escalate to the critical care response team.

Anaphylaxis can occur without skin signs. In darker skin, flushing and the redness of hives can be hard to see, so look and feel for raised wheals and swelling. Beta-blockers can blunt the response to epinephrine.

Observation: up to 15% of reactions are biphasic, returning 1 to 48 hours later. A mild reaction that settled after one dose, with no symptoms for at least 1 hour, is monitored for 2 hours from its onset. A client who needed two doses, has severe or poorly controlled asthma, or lives alone or far from emergency care is monitored for 6 hours or overnight. Admit for at least 24 hours if severe, if more than two doses were needed, or if a drug was the cause. Document the allergy and report the reaction.` });
  d.q("q23", { k: "6.7 Check your understanding", t: "Who needs more teaching?", why: [["D", "Symptoms can return. Call 911 after using the auto-injector, even if you feel better"], ["Not A", "Correct: carry two, and check the expiry dates"], ["Not B", "Correct: it works through clothing"], ["Not C", "Correct: every provider needs to know"]],
    n: "Read the question aloud. Remind students that they are looking for the statement that is wrong.", na: `The home plan: carry two auto-injectors. Use one at the first sign of trouble breathing, throat tightness, tongue swelling, faintness, or hives with vomiting. Call 911. Lie down with your legs raised, or sit up if breathing is hard. Do not stand or walk until help arrives. If symptoms do not improve in 5 to 15 minutes, use the second one. Review the plan every year.

She also needs a referral to an allergist and medical identification.` });
  S({ k: "6.7 Septic shock", t: "Sepsis: the first hours", split: .52, max: 22, left: [
    { steps: ["**Lactate;** 2 sets of blood cultures **if no delay**", "**Antimicrobial** now, ideally within 1 hour", "**Crystalloid,** at least 30 mL/kg in 3 hours", "**Vasopressor** if MAP stays below 65 mmHg", "**Source control**"] }], right: [{ fig: "f13" }], src: "Source: Prescott et al. (2026), Surviving Sepsis Campaign.",
    n: `Cultures come before antimicrobials only if this does not delay treatment. The 1-hour goal is for possible septic shock or probable sepsis. Source control: ideally within 6 hours of diagnosis. For possible sepsis without shock, a rapid assessment may come first, with antimicrobials within 3 hours if concern for infection persists.

The fluid volume is for sepsis-induced hypoperfusion or septic shock. Balanced crystalloids such as Ringer's lactate are preferred. Reassess the response often.

Early, after fluids, the skin may be warm and flushed with bounding pulses and a wide pulse pressure. Later it is cool and mottled. Skin changes like those in the photo must be reported immediately.

Every nurse recognizes a MAP that stays low after fluids, reports it at once and keeps monitoring. Vasopressor choice is Advanced content.

Chapter 4 covers sepsis in full.` });
  S({ k: "6.7 Neurogenic shock", t: "Low pressure with a slow heart", max: 24, body: [
    { cards: [{ h: "What you see", c: "accent4", b: ["**Hypotension with bradycardia**", "**Warm, dry, pink** skin below the injury", "Poor temperature control"] }, { h: "What you do", c: "accent3", b: ["Spinal precautions; protect the airway", "Report low pressure or slow pulse **at once**", "Neck injury: atropine at the bedside for suctioning and turning"] }], dot: true },
    { box: "safety", b: "In a hypotensive trauma client, look for **bleeding first**." }], src: "Source: Dave et al. (2023).",
    n: `Most often follows spinal cord injury in the cervical or upper thoracic cord, especially above T6. Vessels below the injury dilate, and the heart loses its sympathetic input. In darker skin the pink colour may not show, so rely on the warmth and dryness.

It is different from spinal shock, the temporary loss of all reflexes, sensation and movement below the injury.

High cervical injuries can paralyze the diaphragm. Fluids are given carefully. Atropine [anticholinergic] or pacing is for symptomatic bradycardia. Keep atropine at the bedside during suctioning and turning after cervical cord injury.

Prevent hypothermia, pressure injuries and venous thromboembolism.

Chapter question 31: a 23-year-old man with a C5 injury, blood pressure 84/48, heart rate 46, warm dry skin. Neurogenic shock.` });
  S({ k: "6.7 Canadian context", t: "Assumptions can turn illness into shock", max: 22, split: .5, left: [
    { stat: "34 hours", b: "Brian Sinclair, of Sagkeeng First Nation, waited unattended in an emergency department in 2008. He died of a **treatable** bladder infection." }], right: [
    { steps: ["**Ask,** don't assume", "**Vital signs and glucose** for every confused client", "Involve **family** as the client wishes", "Offer an **Indigenous patient navigator**"] }], src: "Sources: Preston (2014); Turpel-Lafond (2020).",
    n: `Brian Sinclair was 45. Emergency department staff and security officers told the inquest that they had assumed he was intoxicated, homeless or already seen. The inquest report found that these assumptions were incorrect, and recommended ongoing cultural safety training for all health care workers.

In British Columbia, the In Plain Sight review found widespread Indigenous-specific racism in health care, including in emergency departments.

Stereotypes, such as assuming that confusion is caused by alcohol or that a request for help is drug-seeking, can turn a treatable infection or bleed into shock.

Culturally safe care means examining your own assumptions and completing a full assessment for every client who is confused or unwell.

Chapter question 35: a colleague says, "He probably just needs to sleep it off." What do you say, and what do you do?` });

  d.part("Care across all types");
  S({ k: "6.8 Ranked priorities", t: "The same order for every type of shock", max: 22, body: [
    { steps: ["**Airway and breathing:** open, suction, oxygen to target", "**Call for help,** then fluids, blood or drugs as ordered for the type", "**Find and treat the cause**", "**Monitor:** vital signs at least every 15 minutes, hourly urine, lactate", "**Prevent** complications", "**Comfort,** explain, involve the family"], cols: 2 },
    { box: "key", b: "Hypotensive? Flat, legs raised. **Side-lying** if vomiting or drowsy. **Sit up** if breathless." }], src: "From Table 6.18 of the chapter.",
    n: `The seventh priority in the table is to document and hand over: times of recognition, escalation, interventions and responses.

A non-rebreather mask needs 10 to 15 L/min and a reservoir bag that stays inflated. A client who needs one needs urgent assessment by the team.

Tilting the whole bed head-down (the Trendelenburg position) is not recommended for shock.

Fluids are drugs. After each bolus reassess heart rate, blood pressure, MAP, urine output, capillary refill, mental status, breath sounds and oxygen need. New crackles, a rising respiratory rate and oxygen need, distended neck veins or peripheral edema: report before giving more.

Prevent complications: VTE prophylaxis as ordered, pressure injury prevention, glucose monitoring, line and catheter care, normal temperature, mouth care and early mobility once stable.

Going Deeper, RN required and PN optional: the passive leg raise helps predict whether more fluid will raise cardiac output.` });
  S({ k: "6.8 Clinical safety: vasopressors", t: "Never flush it, never let it run dry", split: .5, max: 22, left: [
    { steps: ["**Smart pump** and an independent double check", "**Its own line,** labelled at both ends", "**No flush,** bolus or other drug through it", "**Next bag** ready before it runs out"] }], right: [
    { box: "safety", h: "Report at once", b: "A swollen, pale, cool or painful IV site. Cold, dusky fingers or toes. Falling urine. Abdominal pain." },
    { box: "scope", b: "An **RN**, or a nurse with the competence and organizational authority, titrates." }], src: "On high-alert medications: Institute for Safe Medication Practices Canada (2016).",
    n: `Label the line at the pump and near the client.

Vasoactive drugs are high-alert medications. A flush pushes the drug in the tubing into the client as a sudden bolus. None of these drugs treats the cause of shock. They buy time.

These clients are unstable and unpredictable, so RPNs do not usually take on titration but contribute monitoring and escalation.

A rising lactate is another sign of too much vasoconstriction.

Advanced content, optional for PN students. If norepinephrine leaks into the tissue: stop the infusion at that site, leave the catheter in to aspirate, and notify the prescriber for antidote orders such as phentolamine. Norepinephrine is the first-line vasopressor in septic shock. For a peripheral infusion, use a large, well-functioning vein above the wrist and check the site often.

Try it (chapter question 34): cuff reading 92/48. MAP is about 63 mmHg. Below a target of 65. For adults aged 65 or older, the 2026 guidelines suggest 60 to 65 mmHg.` });
  S({ k: "6.8 Recovery", t: "Surviving shock is the start of recovery", split: .55, max: 22, left: [
    { ul: ["Weakness and tiredness for **weeks or months**", "Trouble with sleep, memory or mood", "A little more activity **each day**", "Bring a medication list to every visit"] },
    { box: "teach", h: "Fever with shivering, confusion or fast breathing?", b: "Get help right away, and ask: “I had sepsis before. **Could this be sepsis?**”" }], right: [{ fig: "walk" }], src: "On follow-up after sepsis: Prescott et al. (2026).",
    n: `The cluster is often called post-intensive care syndrome. Clients who were ventilated for more than 48 hours are offered physical rehabilitation. Reconcile medications at each transition.

Get help right away for a fever with shivering, confusion, fast breathing, a racing heart, very little urine, or feeling much worse.

Also teach: eat regular meals with protein; tell your health care provider about nightmares, flashbacks, low mood or memory problems; keep vaccinations up to date.

Families: offer a quiet place and regular updates in plain language. Acknowledge fear, ask what worries them most, and give accurate information rather than false reassurance.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: each student writes the sentence they will use to call for help when the numbers look fine but the client does not. Hear three or four.

For next time: Case 1 and Case 2 online, and practice questions 6.1 to 6.8.`);
  d.closing(["Abrams", "American College of Surgeons", "College of Nurses of Ontario. (2026b)", "Dave", "Institute for Safe", "Konstantinides", "Li, L", "Ontario Regional", "Padkins", "Prescott", "Preston", "Royal College of Physicians. (2017)", "Royal College of Physicians. (2020)", "Thrombosis Canada. (2020)", "Turpel", "van Diepen", "Vincent"]);
};
