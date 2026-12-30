// Chapter 7. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = "Ch07_Perioperative_Nursing_Lecture_Presentation.pptx";
exports.caps = {};
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "walk", topics: ["What surgery does to the body", "Getting the client ready, and keeping them safe", "The first hours: airway, sedation, pain", "Spotting complications on the unit and at home"],
    n: `Welcome to Chapter 7. Every operation is a controlled injury. The surgeon cuts tissue, and the anesthesia provider switches off consciousness, protective reflexes and often breathing.

Most clients recover well. When they do not, the first signs often appear in your observations: a respiratory rate creeping upward, a falling urine output, a drain that suddenly fills with blood, new confusion at night, or one calf warmer than the other.

We follow Evelyn Martin from the morning of her bowel surgery to day 3.

Timing for two hours: the stress response and preparation, about 35 minutes; the operating room and PACU, about 35; complications, about 40; wrap-up, about 10.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Explain the **surgical stress response**", "Find clients at **higher risk** before surgery", "Compare types of **anesthesia**, and what to watch", "Prioritize care in the **first hours** after surgery", "Link **complications** to early cues, escalation and prevention", "**Share care** between RNs and RPNs, and teach safely"], cols: 2 }],
    n: `In full, the chapter asks you to: explain how the stress response changes vital signs, fluid balance, glucose and wound healing; analyze preoperative data (ASA status, cardiac risk, medications, fasting, glycemia, frailty); compare general, neuraxial and regional anesthesia and procedural sedation; prioritize airway obstruction, hypoxemia, unstable circulation, hypothermia, pain, sedation, and nausea and vomiting; link atelectasis, pneumonia, venous thromboembolism, surgical site infection, dehiscence, ileus, acute kidney injury and delirium to early cues; and share care within each nurse's authority, competence and practice setting, report with SBAR, support consent, and give culturally safe teaching.

Going Deeper boxes are required for RN students and optional for PN students.` });
  S({ dark: true, k: "Mrs. Martin · Case 1, day of surgery, 0630", t: "Ready for the operating room at 0800?", max: 22, body: [
    { vit: [["Blood pressure", "146/84"], ["Heart rate", "82"], ["SpO₂, room air", "95%"], ["Glucose", "11.2", "target 5.0–10.0"], ["Hemoglobin", "112", "LOW"]] },
    { p: "Evelyn Martin, 74, has colon cancer and type 2 diabetes. Last solid food at **1900**, apple juice at **0500**. Last empagliflozin **two days ago**." },
    { box: "ask", b: "Which one finding do you report to the anesthesia provider first? What else do you want to know before she goes in?" }],
    n: `Mrs. Martin is a retired school bus driver. She lives with her husband on a farm about two hours from the regional hospital. She is having an elective open right hemicolectomy under general anesthesia, with a thoracic epidural for pain.

She takes metformin [biguanide], empagliflozin [SGLT2 inhibitor] and ramipril [ACE inhibitor]. She held her ramipril yesterday morning as instructed, and her metformin was stopped before surgery as ordered. She was told to stop empagliflozin three days before surgery but forgot. Former smoker, 84 kg, BMI 32, ASA III. She wears hearing aids. Her daughter says her mother "gets mixed up when she's tired."

Sodium, potassium and creatinine are normal. Beta-hydroxybutyrate is 0.2 mmol/L (less than 0.30, NORMAL).

Take answers now, and come back to them on the medication slide. Answer (chapter question 1): the empagliflozin. Her fasting times meet current guidance. The glucose should be reported, but it is not the most dangerous finding.

Question 2: document her baseline thinking, keep her hearing aids in until induction and return them in the PACU, and plan the trip home now.` });

  d.part("The stress response");
  S({ k: "7.1 The surgical stress response", t: "The body reacts as if to trauma", max: 24, split: .5, left: [
    { steps: ["**Injury signals** reach the brain", "**Stress hormones** surge", "Muscle breaks down; **glucose rises**", "**Salt and water** are kept", "Inflammation and **clotting** increase"] }], right: [
    { cards: [{ h: "So in the first 48 hours, expect", c: "accent3", b: ["Raised glucose", "Low, concentrated urine", "A low-grade temperature"] }], dot: true },
    { box: "key", b: "Expected does not mean ignored. **Watch the trend.**" }], src: "Sources: Desborough (2000); Cusack and Buggy (2020).",
    n: `Cortisol, adrenaline and noradrenaline rise. ADH keeps water, and aldosterone keeps sodium while excreting potassium. Urine output falls for the first day or two, and the client gains fluid weight. Capillaries leak, so a client can be edematous and dry inside the blood vessels at the same time.

The bigger the tissue injury, the bigger the response, so minimally invasive surgery reduces it. Spinal or epidural anesthesia reduces it another way, by blocking the nerve signals from the injured tissue.

In a smooth recovery the surge fades over several days. Infection, poor perfusion or uncontrolled pain switch it back on.

Older adults have less reserve. Frailty, rather than age alone, predicts who will struggle. Children lose heat quickly and can become dehydrated and hypoglycemic with long fasts.

Going Deeper, RN required and PN optional: stress hormones block the signal that moves glucose transporters to the surface of muscle and fat cells. It looks like temporary type 2 diabetes.` });
  S({ k: "7.1 Reading the stress response", t: "Expected, or a reason to escalate?", max: 20, big: true, body: [
    { table: [["You see", "It may mean", "You do"], ["Glucose 9–11 mmol/L, day 1", "Stress hormones", "Follow the order; report values outside target"], ["Urine 0.5–0.7 mL/kg/h, first 24 h", "Hormones holding water", "Keep monitoring; **escalate if it stays below 0.5**"], ["37.8 °C, evening of surgery, wound clean", "Inflammation", "Deep breathing, walking; watch for a rising trend"], ["Weight up 2 kg, day 2", "Fluid held and leaking", "Report; review IV rate, lungs, SpO₂"], ["**Heart rate 88 to 118 over 6 hours, day 3**", "**Not the normal response**", "Full vital signs; look for a cause; **SBAR**"]], w: [4.2, 3.2, 4.2], less: 0 }], src: "From Table 7.5 of the chapter.",
    n: `The glucose row is for a client without diabetes.

On day 3, look for bleeding, infection, pulmonary embolism or pain.

More from Table 7.4 on when to worry: sustained tachycardia despite good analgesia; glucose persistently above 10.0 mmol/L; hypotension in a client on long-term steroids, which may be adrenal insufficiency; a falling sodium, new confusion or seizure; low potassium with ileus or dysrhythmia; fever or a rising white cell count after day 3; calf pain or swelling, sudden dyspnea or tachycardia.

Enhanced Recovery After Surgery (ERAS) bundles care that limits the response: teaching, clear carbohydrate drinks up to 2 hours before surgery, minimally invasive surgery, opioid-sparing pain control, few tubes, normal temperature and fluid balance, and early eating and walking. Nurses deliver most of it (Ljungqvist et al., 2017).` });

  d.part("Before surgery");
  S({ k: "7.2 Preoperative assessment", t: "Six questions that prevent disasters", max: 22, body: [
    { steps: ["**Past anesthetics:** any problem, for them or blood relatives?", "**Heart and lungs:** chest pain, stents, pacemaker, snoring, smoking?", "**Allergies:** latex, chlorhexidine, tape, antibiotics?", "**Everything they take,** including cannabis and alcohol", "**Last solid food, last clear fluid:** what time?", "**Thinking, walking,** and who helps at home?"], cols: 2 },
    { box: "safety", b: "A relative with an **unexplained high fever or death** under anesthesia? Tell the anesthesia provider." }], src: "From Table 7.6 of the chapter.",
    n: `A family history like that may mean malignant hyperthermia susceptibility.

Also ask about stroke, heart failure, the ability to climb two flights of stairs, COPD, asthma, daytime sleepiness and witnessed pauses in breathing. Sleep apnea raises opioid risk. For diabetes, ask the type, usual glucose, A1C and awareness of low glucose. Ask about the type of allergic reaction. Ask about metal or devices in the body: a pacemaker, an implantable cardioverter-defibrillator (ICD), joint or other implants, and piercings. Electrosurgery can disturb a cardiac device, and metal jewellery can burn the skin. Tell the operating room team early. Record vital signs, weight, SpO₂ on room air, and loose teeth or dentures. Check the skin for rashes, infection, cuts, bruises and skin tears, and report broken or infected skin near the incision site. Ask about goals of care, substitute decision-maker, interpreter needs, and cultural or spiritual practices.

Before the client leaves for the operating room, jewellery, piercings, contact lenses, dentures, glasses and hearing aids are removed or kept as policy directs.

ASA Physical Status runs from I (healthy) to VI (brain-dead organ donor); E marks an emergency. ASA III is severe systemic disease with substantive functional limitation.

Cardiac risk: a client flagged as higher risk is likely to have troponin and ECG monitoring after surgery. Going Deeper, RN required and PN optional: the Revised Cardiac Risk Index, and BNP or NT-proBNP before surgery for clients at risk (Duceppe et al., 2017).` });
  S({ k: "7.2 Fasting", t: "“Nothing after midnight” is outdated", max: 24, body: [
    { cards: [{ h: "6 hours", c: "accent2", b: ["Solid food, infant formula, nonhuman milk"] }, { h: "4 hours", c: "accent4", b: ["Breast milk"] }, { h: "2 hours", c: "accent3", b: ["Clear fluids, **adults**"] }, { h: "1 hour", c: "accent5", b: ["Clear fluids, **infants and children**"] }] },
    { box: "ask", h: "Try it", b: "Surgery is at 0800. When does an adult stop solid food? When does the apple juice stop?" }], src: "Source: Canadian Anesthesiologists' Society (CAS, 2025).",
    n: `These are minimum times for elective procedures.

Answer: solids until 0200, clear fluids until 0600. Mrs. Martin met both.

Fasting lowers the risk of aspiration when protective airway reflexes are lost. Long fasts dehydrate clients, worsen insulin resistance and cause discomfort. ERAS pathways encourage clear carbohydrate drinks up to 2 hours before surgery when the anesthesia provider agrees.

Always follow the exact times the hospital gives the client.

Glucose: Diabetes Canada suggests a perioperative target of 5.0 to 10.0 mmol/L for people with known diabetes having minor or moderate surgery. It recommends scheduled basal and mealtime insulin with correction doses, not correction insulin alone.` });
  S({ k: "7.2 Medications before surgery", t: "Hold, stop or keep taking?", max: 20, big: true, body: [
    { table: [["Medication", "Usual plan", "Watch"], ["Ramipril, candesartan", "**Withhold 24 hours** before", "Report SBP below 100 or rising creatinine before restarting"], ["Metoprolol", "**Continue** if long-term; do not start new", "Hold and notify: HR below 50 or SBP below 100"], ["Apixaban, rivaroxaban", "Omit **1 full day** (low bleeding risk) or **2** (high)", "**High-alert.** Confirm the last dose date and time"], ["Empagliflozin, dapagliflozin", "**Stop at least 3 days** before", "Ketoacidosis, even with a near-normal glucose"], ["Insulin glargine", "**Continue,** often at a lower dose, as ordered", "**High-alert.** Check glucose; **never omit** in type 1 diabetes"]], w: [3, 4.4, 5], less: 0 }], src: "From Table 7.8 of the chapter. SBP: systolic blood pressure.",
    n: `The client's own prescriber orders always take precedence. Tell the anesthesia provider and surgeon about anything taken that should have been held.

Classes: ramipril [ACE inhibitor]; candesartan [angiotensin II receptor blocker]; metoprolol [beta-1 selective blocker]; apixaban, rivaroxaban [direct oral anticoagulants]; empagliflozin, dapagliflozin [SGLT2 inhibitors]; insulin glargine [long-acting insulin analogue].

Do not start metoprolol within 24 hours before surgery. The hold parameters apply unless the order says otherwise. SGLT2 inhibitors: check ketones if the client is nauseated, vomiting or breathing fast, even when glucose is normal. Insulin is high-alert: check capillary glucose before surgery and as ordered. After apixaban or rivaroxaban is held, it resumes as ordered: 1 day after low-risk and 2 to 3 days after high-risk surgery. Dabigatran is held longer when creatinine clearance is below 50 mL/min.

Also in the table. Acetylsalicylic acid (ASA): generally neither started nor continued when its only purpose is to prevent heart events around surgery. Exceptions: a recent coronary stent, or carotid endarterectomy. Never stop dual antiplatelet therapy after a recent stent without cardiology advice. Methadone and buprenorphine-naloxone: continue, and involve the acute pain service early. Cefazolin: given IV only when indicated, within 60 minutes before the incision; confirm allergy status.

New rows in the table. Clopidogrel: usually stopped 5 days before planned surgery; ticagrelor 3 to 5 days. Warfarin: usually stopped 5 days before; heparin bridging only for clients at high risk of clots. Metformin: stopped for surgery as ordered, and restarted when the client is eating and drinking and kidney function is normal. Semaglutide and dulaglutide slow stomach emptying: tell the anesthesia provider. Long-term prednisone: continue; never stop abruptly.

Back to Mrs. Martin: her empagliflozin was stopped too late. The anesthesiologist reviewed her before surgery went ahead.` });
  S({ k: "7.2 Consent and advocacy", t: "A signature is evidence, not consent", max: 22, body: [
    { cards: [{ h: "The surgeon", c: "accent3", b: ["**Obtains** informed consent", "Answers questions about the operation"] }, { h: "You", c: "accent5", b: ["Check that the form matches what the **client believes**", "Check capacity; arrange a qualified interpreter when needed"] }], dot: true },
    { box: "safety", h: "Stop and call the surgeon if", b: "the client is **confused**, has **unanswered questions**, or says they **did not agree**." }], src: "Sources: Health Care Consent Act, 1996; College of Nurses of Ontario (2025).",
    n: `If the client is not capable, the right substitute decision-maker must have consented. Consent can be withdrawn at any time.

Nurses advocate for the client's access to information about the treatment when it has not come from the surgeon.

Role play (chapter question 16): at 0700 a client with a signed form says, "The surgeon said they might have to open me up, but I don't really know what that means or why." What do you do? Tell the surgeon before the client goes to the operating room.` });
  S({ k: "7.2 Canadian context", t: "Surgery can mean leaving home and family", max: 22, split: .5, left: [
    { stat: "30%", b: "higher rate of **death after surgery** among Indigenous Peoples in a review of Canadian studies" }], right: [
    { steps: ["Make room for **family, Elders and ceremony**", "Arrange **interpreters and patient navigators**", "Plan the **trip home** with the community health centre", "Ask: can you **afford** the dressings and pills?"] }], src: "Source: McVicar et al. (2021).",
    n: `The comparison is with non-Indigenous people. The authors stress that the data are limited, and that the gap reflects access, the health effects of colonization and racism within health systems, not any feature of Indigenous people themselves.

For clients from rural, remote and fly-in communities, surgery often means travelling far from family, language and traditional foods, and returning home to limited follow-up.

Culturally safe care includes smudging and traditional medicines where facility policy allows.

Ask every client how they will get home and who will stay with them.

Discuss chapter question 18: a client from a fly-in community asks to smudge with his family before surgery. A good answer: "Let's plan that together. I'll check how our hospital arranges smudging and ask the Indigenous patient navigator to help."` });

  d.part("In the operating room");
  S({ k: "7.3 The Surgical Safety Checklist", t: "Three pauses, said out loud", max: 22, body: [
    { cards: [{ h: "Briefing", c: "accent3", b: ["Before anesthesia", "Identity, site, consent, allergies, airway"] }, { h: "Time out", c: "accent2", b: ["Before the incision", "Names and roles; antibiotic and clot prevention"] }, { h: "Debriefing", c: "accent5", b: ["Before leaving the room", "**Counts,** specimens, recovery concerns"] }], dot: true },
    { box: "safety", b: "Form says left, mark is on the right? **Any team member can stop** the process." }], src: "Source: Canadian Patient Safety Institute (CPSI, 2009).",
    n: `At the briefing the team also confirms aspiration risk, expected blood loss and equipment. The debriefing also covers the procedure, the sponge, needle and instrument counts, and equipment problems.

The checklist works only when the whole team says it aloud. Ticking boxes without stopping does not change outcomes.

The scrub nurse prepares and maintains the sterile field and passes instruments. The circulating nurse works outside it, coordinating the room, completing counts and documentation, positioning the client and acting as their advocate.

Counts happen before the procedure, before closure and at the end. Any discrepancy is resolved before the client leaves the room, using imaging if necessary.

Asepsis: only sterile items touch the sterile field; anything below table level is unsterile; announce and correct any break at once. Alcohol-based skin preparation is flammable, so it must be fully dry before drapes and electrosurgery.

Role play chapter question 19: the surgeon says, "It's the right knee. I discussed it with her. Let's go." What do you say?` });
  S({ k: "7.3 Types of anesthesia", t: "What it switches off, and what you watch", max: 20, big: true, body: [
    { table: [["Type", "What happens", "You watch"], ["General", "Unconscious; airway reflexes lost", "Airway, breathing, SpO₂; residual weakness"], ["Spinal", "Dense block of the lower body", "**Low blood pressure, slow heart;** block height; bladder"], ["Epidural", "Band of pain relief, can run for days", "Blood pressure, **leg weakness,** sedation, respiratory rate, site"], ["Nerve block", "One limb numb and weak", "Protect the limb; falls; toxicity"], ["Procedural sedation", "Drowsy; can become deep sedation", "Continuous SpO₂ and capnography"]], w: [2.6, 4.2, 5], less: 0 },
    { box: "safety", b: "After a spinal or epidural: severe back pain, **new or increasing** leg weakness or numbness, loss of bladder or bowel control. **Report immediately.**" }], src: "From Table 7.9 of the chapter.",
    n: `Those red flags also include new numbness that is increasing rather than resolving, and loss of bowel control. They can signal an epidural hematoma or abscess pressing on the spinal cord.

Spinal and epidural blocks also stop sympathetic nerves, so vessels dilate and less blood returns to the heart. A block above the fourth thoracic level can also cause bradycardia. Bladder sensation returns late.

Emergence is a high-risk moment for laryngospasm, aspiration, agitation and hypertension.

Drugs to know. Propofol and sevoflurane cause hypotension. Rocuronium can leave residual weakness; it is reversed by sugammadex, or neostigmine with an anticholinergic. Succinylcholine can cause hyperkalemia. Fentanyl can depress breathing beyond the anesthetic. Midazolam adds to opioid sedation and can cause delirium in older adults. Dexamethasone may raise glucose for the next day.

Local anesthetic toxicity starts with numbness around the mouth, a metallic taste, ringing in the ears and agitation. It can progress to seizures and cardiac arrest.` });
  S({ k: "7.3 Neuraxial anesthesia", t: "Two needles, two different spaces", split: .5, max: 20, left: [{ fig: "f3" }, { p: "**Spinal:** one injection into the fluid around the nerves." }], right: [{ fig: "f4" }, { p: "**Epidural:** a catheter outside the dura, for repeated or continuous doses." }],
    n: `Spinal: the needle passes below the end of the spinal cord, and local anesthetic mixes with cerebrospinal fluid. Afterward, monitor for hypotension and track the return of movement and sensation in the legs. A post-dural puncture headache is another possible effect: worse when the client sits or stands, easier lying flat. Report it to the anesthesia provider.

Epidural: the needle stops outside the dura. The picture shows a labour epidural. The same technique provides surgical anesthesia and postoperative analgesia.

Both cause hypotension as the expected early complication. Both can cause urinary retention.

Mrs. Martin has a thoracic epidural.` });
  S({ k: "7.3 Positioning, warmth and fire", t: "The client cannot say “that hurts”", split: .58, max: 22, left: [
    { ul: ["**Pad** heels, elbows and stirrups; arms under 90°", "**Both legs together,** slowly, in lithotomy", "Return pad on **clean, dry muscle**", "**Below 36.0 °C** is hypothermia: warm early"] },
    { box: "key", b: "Cold clients **bleed more, get more infections** and wake slowly." }], right: [{ fig: "f6" }], src: "On positioning: Operating Room Nurses Association of Canada (2023). On hypothermia: National Institute for Health and Care Excellence (2016).",
    n: `Supine: pressure on the back of the head, sacrum and heels, and ulnar nerve compression at the elbow. Lithotomy: common peroneal nerve injury at the fibular head, compartment syndrome in long cases, and hypotension when the legs come down. Trendelenburg: harder breathing, and pressure in the skull and eyes. Prone or lateral: protect the eyes, face, ear and neck.

Electrosurgery: a poorly attached return pad, or one over bone, scar or hair, can burn.

Hypothermia: anesthesia dilates vessels, and warm core blood mixes with cooler blood. For clients at 36.0 °C or above, start active warming at least 30 minutes before induction unless this would delay emergency surgery. Shivering can multiply oxygen use. Use forced-air blankets, warmed fluids, and keep the client covered.

Laparoscopy: carbon dioxide inflates the abdomen. Leftover gas irritates the diaphragm and causes shoulder-tip pain, which eases with walking, position changes and time.` });
  S({ k: "7.3 Clinical safety", t: "Malignant hyperthermia: rare, fast, deadly", max: 22, body: [
    { cards: [{ h: "Recognize", c: "accent2", b: ["Rising **end-tidal CO₂** despite more ventilation", "Fast heart rate", "**Rigid muscles,** often the jaw"] }, { h: "Act", c: "accent4", b: ["Call for **help and the MH cart**", "Alert the **anesthesia provider** at once"] }], dot: true },
    { box: "deeper", h: "Advanced · optional for PN students", b: "The team stops the trigger, hyperventilates with 100% oxygen, gives **dantrolene**, cools, and treats high potassium." }], src: "Source: Rosenberg et al. (2015).",
    n: `Malignant hyperthermia is a rare inherited muscle disorder. The triggers are volatile inhaled anesthetics, such as sevoflurane, and succinylcholine. Calcium floods out of storage inside muscle cells, muscles contract nonstop and metabolism races.

A rising temperature is among the first three signs in about two-thirds of reactions, but it is not always raised at first. Do not wait for a fever.

Later: acidosis, high potassium, a rising creatine kinase and dark urine.

It can also appear in the PACU, so recovery nurses need to know the signs.

Advanced, optional for PN students: dantrolene [skeletal muscle relaxant; ryanodine receptor antagonist] 2.5 mg/kg IV, repeated until the signs settle. In Canada it comes as 20 mg vials, each needing 60 mL of sterile water. Try it (chapter question 15): 72 kg needs 180 mg, which is 9 vials. That is why several people work at once.` });

  d.part("The first hours");
  S({ k: "7.4 The PACU primary survey", t: "Airway and breathing first", max: 20, big: true, body: [
    { table: [["You see", "Think", "You do"], ["**Snoring, see-saw breathing**", "Tongue blocking the airway", "Jaw thrust or chin lift; airway; call for help"], ["**Rate 8, hard to rouse**", "Opioid effect", "Stimulate, support breathing, **stop opioid,** naloxone per order"], ["Cannot lift head, weak cough", "Leftover muscle relaxant", "Support breathing; notify anesthesia"], ["Low BP, **fast** heart, drain filling", "Bleeding", "Lower the head of the bed; notify surgeon and anesthesia **urgently**"], ["Low BP, **slow** heart after a spinal", "High block", "Check block height; notify anesthesia"]], w: [3.8, 3, 5.2], less: 0 },
    { box: "safety", b: "Agitated? Check **SpO₂, pain, bladder and glucose** before you blame the anesthetic." }], src: "From Table 7.11 of the chapter.",
    n: `The first hour after anesthesia is the most dangerous hour of recovery.

If a blocked airway is not immediately relieved, call for help. Laryngospasm causes high-pitched stridor or silent obstruction and needs the anesthesia provider at once.

A drain that suddenly fills with blood is an early sign of bleeding. For low blood pressure with bleeding: check the dressing and drains, lower the head of the bed, give a fluid bolus per order. For a high block: fluids and a vasopressor per order.

After naloxone [opioid antagonist], monitor for renarcotization: it can wear off before the opioid.

Shivering at 35.4 °C: forced-air warming, warm blankets and fluids, oxygen while shivering, recheck the temperature.

Handover from the anesthesia provider: the procedure and anesthetic, airway problems, events, fluids and blood loss, drugs given, drains and the pain plan. Then ask, "Was there anything that worried you?"

Advanced, optional for PN students: capnography is required for clients who arrive intubated or deeply sedated.` });
  S({ dark: true, k: "Mrs. Martin · PACU, 1215", t: "Low blood pressure, and a slow heart", max: 22, body: [
    { vit: [["Blood pressure", "88/50", "was 146/84", "bad"], ["Heart rate", "54", "was 82", "bad"], ["Temperature", "35.6 °C", "shivering", "bad"], ["Resp. rate", "14"], ["SpO₂ on 3 L/min", "95%"], ["POSS", "2"]] },
    { p: "Her epidural block reaches **T3**. The plan was T6. Dressing dry, drain 40 mL, urine 30 mL/h." },
    { box: "ask", b: "She lost 400 mL of blood in surgery. Is she bleeding? What else would explain these numbers? Who do you call?" }],
    n: `The epidural runs bupivacaine [amide local anesthetic] with hydromorphone [opioid agonist]. The sensory block to ice is T3 to L1; she moves both feet. Surgery lasted 3 hours 40 minutes.

Answers (chapter questions 3 and 4). The most likely cause is sympathetic blockade from an epidural that has spread above the fourth thoracic level. Bleeding usually gives a fast heart rate, and her dressing and drain do not suggest it. Notify the anesthesia provider.

Her urine output of 30 mL/h is 0.36 mL/kg/h. Watch it, and report it if it stays below 0.5 mL/kg/h for 2 hours.

Her temperature is perioperative hypothermia. Warm her actively.

What happened: she was warmed, the anesthesia provider reduced the epidural rate, and her blood pressure recovered.` });
  S({ k: "7.4 Pain and opioid safety", t: "Sedation usually comes before slow breathing", max: 20, split: .62, left: [
    { table: [["POSS", "You see", "You do"], ["S, 1, 2", "Easy to rouse", "Acceptable"], ["**3**", "**Drifts off mid-conversation**", "**Lower the dose;** watch closely; notify prescriber"], ["**4**", "**Minimal or no response**", "**Stop the opioid;** consider naloxone; notify"]], w: [1.3, 3, 3.4], less: 0 },
    { box: "safety", b: "PCA: **only the client** presses the button. Not family, not staff." }], right: [{ fig: "f7" }], src: "On the scale: Pasero (2009).",
    n: `Check sedation with the POSS every time you give an opioid.

POSS 3: unacceptable. Monitor respiratory status and sedation closely until stable below 3, decrease the opioid dose, notify the prescriber. POSS 4: unacceptable. Stop the opioid, consider naloxone, notify the prescriber, monitor closely.

Hold hydromorphone or morphine for POSS 3 or 4 or a respiratory rate below the ordered threshold. Extra caution with sleep apnea, older age and other sedatives. Hydromorphone comes in more than one concentration, including 10 mg/mL. Read the vial before you calculate. Try it (chapter question 23): 0.4 mg from a 2 mg/mL vial is 0.2 mL.

Naloxone: titrate small doses, for example 0.1 to 0.2 mg IV every 2 to 3 minutes, as ordered.

Multimodal analgesia comes first. Acetaminophen: count the total daily dose from all sources. Ketorolac or celecoxib: hold and notify for low urine output, a rising creatinine, active bleeding or a history of GI bleed.

Uncontrolled pain keeps the stress response active and stops clients from breathing deeply and walking.` });
  d.q("q20", { k: "7.4 Check your understanding", t: "What is the priority for Ms. Thompson?", why: [["B", "POSS 3 is unacceptable. Stop, stay, rouse, monitor and notify"], ["Not A", "Naloxone is titrated in small doses, for respiratory depression"], ["Not C", "Drifting off mid-sentence is a warning, not comfort"], ["Not D", "Oxygen can hide slow breathing while carbon dioxide rises; more opioid is unsafe"]],
    n: "Before you show the question: Leah Thompson, 54, is in day surgery after a laparoscopic cholecystectomy. She has had several small doses of hydromorphone [opioid agonist].", na: "By 1600 she is alert, POSS 2, with a respiratory rate of 16 and pain 3 out of 10 after acetaminophen [non-opioid analgesic and antipyretic]." });
  S({ k: "7.4 Nausea and vomiting", t: "Two rules for the client who is vomiting", max: 22, split: .5, left: [
    { cards: [{ h: "Who is at risk", c: "accent4", b: ["Female sex", "**Non-smoker**", "Past PONV or motion sickness", "**Opioids** after surgery"] }], dot: true }], right: [
    { steps: ["**Side-lying,** suction ready", "Rescue with a **different class** from the one used to prevent it"] },
    { box: "safety", h: "Older adults", b: "Avoid **dimenhydrinate** or use it with caution. It can cause delirium." }], src: "Source: Gan et al. (2020).",
    n: `Postoperative nausea and vomiting (PONV) affects about 30% of surgical clients and up to 80% of those at high risk.

Prevention for clients at risk uses drugs from different classes, such as ondansetron [5-HT3 receptor antagonist antiemetic] and dexamethasone [corticosteroid].

Ms. Thompson had both for prevention, and is now vomiting. What next? Dimenhydrinate [antihistamine antiemetic]: a new class (chapter question 21).

Ondansetron: caution with other QT-prolonging drugs and low potassium or magnesium. Dexamethasone: report glucose above target. Dimenhydrinate: watch for sedation, confusion and urinary retention.

Going home the same day: a responsible adult drives the client home and stays overnight. A PADSS score of 9 or more out of 10 is one validated sign of readiness. Ms. Thompson scores 9, but plans to go home alone. That needs follow-up before she leaves (question 26).` });

  d.part("Lungs and clots");
  S({ k: "7.5 Atelectasis", t: "Lungs close quietly after anesthesia", split: .5, max: 22, left: [{ fig: "f8" }], right: [
    { steps: ["**Sit up,** treat the pain", "**Breathe deeply,** every hour awake", "**Splint and cough**", "**Walk,** early and often"] },
    { box: "key", b: "It develops in about **90%** of clients during general anesthesia." }], src: "Source: Hedenstierna and Edmark (2010).",
    n: `Small airways close in the lower lung, the air behind them is absorbed, and alveoli collapse. Blood passes through lung that is not getting air. Secretions pool, and pneumonia can follow.

What you see in the first 24 to 48 hours: reduced breath sounds and fine crackles at the bases, and a modest fall in SpO₂. A low-grade temperature is common in the same period, but it comes from the stress response.

Pneumonia usually appears from about day 3: productive cough, rising temperature and white cell count, focal crackles.

Demonstrate the incentive spirometer. The order (chapter question 29): sit upright, breathe out normally away from the device, seal the lips, breathe in slowly and deeply, hold for a few seconds and breathe out slowly, then splint and cough. Teach it before surgery.

Higher risk: chronic lung disease, upper abdominal or chest incisions, smoking, obesity, poor pain control, too much sedation, and teaching given without an interpreter in a language the client does not use easily.` });
  S({ k: "7.5 Venous thromboembolism", t: "Surgery hits all three corners", split: .5, max: 22, left: [{ fig: "f9" }], right: [
    { steps: ["**Walk:** the best mechanical protection", "**Stockings or compression devices:** right size, skin checks", "**Anticoagulant** on time, as ordered"] },
    { box: "safety", b: "New swelling, pain or warmth in **one calf**: tell the MRP the same shift. Breathing changes too? **Rapid response now.** Do not massage." }], src: "On prophylaxis: Anderson et al. (2019). MRP: most responsible provider.",
    n: `Virchow's triad: immobility slows blood flow, surgery injures vessel walls, and the stress response, cancer and dehydration make blood clot more easily. Remove stockings and compression devices regularly for skin checks, and otherwise keep them on while the client is in bed.

A clot in the popliteal vein or above is more likely to embolize than one in the calf.

Highest risk: major orthopedic, pelvic, abdominal and cancer surgery, and previous VTE. Missed doses of prophylaxis are a risk you can change. After hip or knee replacement or hip fracture surgery, prophylaxis continues for 14 to 35 days, so many clients go home on an anticoagulant and need teaching.

Enoxaparin [low-molecular-weight heparin], high-alert: notify if platelets fall by more than 30%, for active bleeding or for reduced kidney function. Time doses around epidural insertion and removal per protocol. A heparin infusion needs an independent double check. Apixaban and rivaroxaban: confirm timing after surgery and around neuraxial catheters.

After a short laparoscopic gallbladder operation, routine drug prophylaxis is not suggested unless the client has other risk factors, such as previous VTE, an inherited clotting disorder or cancer.` });
  S({ k: "7.5 Deep vein thrombosis and embolism", t: "Compare the legs. Then watch the breathing", split: .36, max: 22, left: [{ fig: "f10" }], right: [
    { cards: [{ h: "Pulmonary embolism looks like", c: "accent2", b: ["**Sudden** shortness of breath", "Sharp chest pain on breathing in", "Fast heart rate, falling SpO₂", "Fainting or low blood pressure"] }], dot: true },
    { box: "safety", h: "Call rapid response now", b: "Oxygen, IV access, **bed rest** until assessed. Stay. Prepare for anticoagulation." }], src: "From section 7.5 and Table 7.14 of the chapter.",
    n: `If your facility has no rapid response team, call the most responsible provider right away.

A fragment breaks off, travels through the right side of the heart and lodges in a lung artery. Lung that gets air no longer gets blood. A large clot strains the right ventricle and can cause cardiac arrest.

It can happen at any time, often after day 3 and after discharge.

How to tell them apart: atelectasis and pneumonia are gradual, with crackles. An embolism is often sudden, and the chest may be clear.

Test: CT pulmonary angiography. D-dimer is less useful after surgery, because surgery itself raises it.` });
  S({ k: "7.5 SBAR", t: "Priya, the RN, calls about Mr. Ross", max: 20, big: true, body: [
    { table: [["SBAR", "What Priya says"], ["Situation", "“… In the last 30 minutes he has developed sudden shortness of breath and a heart rate of 124. …”"], ["Background", "“He is 72 and on postoperative day 3 … his enoxaparin was held last night because of a dressing ooze.”"], ["Assessment", "“Respiratory rate 28, SpO₂ 88% on room air … his right calf is swollen and tender. … I think this is a PE.”"], ["Recommendation", "“I'd like you to come and assess him now. … I've activated the rapid response team …”"]], w: [2.2, 9.4], less: 0 },
    { box: "ask", h: "Your turn", b: "An RPN and a care provider are also on the unit. Who does what while Priya makes this call?" }],
    n: `The full call.
S: "This is Priya, RN on 5 West. I'm calling about Mr. Daniel Ross in room 512. In the last 30 minutes he has developed sudden shortness of breath and a heart rate of 124. I'm concerned he may have a pulmonary embolism."
B: "He is 72 and on postoperative day 3 after an open bowel resection for cancer. He has had trouble walking because of pain and dizziness, and his enoxaparin was held last night because of a dressing ooze."
A: "Respiratory rate 28, SpO₂ 88% on room air and 93% on 4 L by nasal prongs, BP 104/66 down from 132/78, temperature 37.6. He has new right-sided pleuritic chest pain and his right calf is swollen and tender. Chest sounds are clear. I think this is a PE."
R: "I'd like you to come and assess him now. Would you like a CT pulmonary angiogram, an ECG and bloods, and should I give anything while you come? I've activated the rapid response team, he's on continuous monitoring, and I've placed a second IV."

Who does what: the RN leads the assessment and starts oxygen under the unit's directive. The RPN takes over the RN's other stable clients. The unregulated care provider stays with the other clients and does not walk Mr. Ross to the washroom. The surgical resident orders imaging and decides on anticoagulation.` });

  d.part("Wounds");
  S({ k: "7.6 Surgical site infection", t: "Redness that spreads after day 3", split: .4, max: 22, left: [{ fig: "f14" }], right: [
    { cards: [{ h: "Normal, first 2 or 3 days", c: "accent5", b: ["Mild redness and swelling along the edge"] }, { h: "Notify the surgeon", c: "accent2", b: ["**Spreading** redness, warmth", "Pain that is **increasing**", "Pus or odour"] }], cols: 1, dot: true }], src: "On surgical site infection: Berríos-Torres et al. (2017).",
    n: `Look at the incision at least once a shift and with every dressing change: redness, swelling, warmth, drainage, odour, and whether the edges are together. If unsure, mark the margins. On darker skin, inflammation may not look red: look for an area that is darker, purple or greyer than the skin around it, and rely on warmth, firmness, swelling, new pain and drainage.

Culture pus as ordered, not a surface swab of skin. Check temperature, white cell count and glucose.

About half of surgical site infections are considered preventable.

What slows healing: low oxygen, anemia, low blood volume, hypothermia, smoking, high glucose, malnutrition, long-term corticosteroids, obesity and older age.

Healing phases: hemostasis in minutes, inflammation over hours to days, proliferation over days to weeks, and remodelling for weeks to a year or more. The incision stays weaker than intact skin for months, which is why clients have lifting limits.

Another warning: a tense, purple swelling with rising pain and a falling hemoglobin is a hematoma. Notify the surgeon.` });
  S({ k: "7.6 Clinical safety: evisceration", t: "“Something gave way”", max: 22, split: .56, left: [
    { steps: ["**Stay.** Call for help; surgeon **now**", "**Cover** with sterile dressings, moist with sterile 0.9% sodium chloride", "**Never push** the organs back", "**Low Fowler's,** knees slightly flexed", "**NPO,** vital signs, IV access; watch for shock"] }], right: [{ fig: "f15" }, { box: "safety", h: "May be the first sign", b: "A sudden **pink gush** from an abdominal wound" }], src: "From the Clinical Safety box in section 7.6 of the chapter.",
    n: `Dehiscence is the partial or complete separation of the wound layers. Evisceration is organs protruding through a fully separated abdominal wound. It is a surgical emergency.

The photo shows dehiscence after an inguinal hernia repair. It is now healing by secondary intention, with red granulation tissue.

Keep the dressings moist. Reassure the client calmly, and prepare them for a return to the operating room.

Risk factors: infection, obesity, malnutrition, diabetes, corticosteroids, smoking, and sudden pressure from coughing, vomiting, straining or distension. Splinting helps.

Chapter question 31: a client on day 5 says, "Something just popped." A loop of bowel is visible. You have called for help. What next?` });
  S({ k: "7.6 Surgical drains", t: "Squeeze the bulb, then close it", split: .42, max: 22, left: [{ fig: "f16" }], right: [
    { ul: ["**Expected:** bloody, then pink, then clear, and **less each day**", "Empty, measure, describe, record"] },
    { box: "safety", h: "Report", b: "**Sudden increase,** bright red blood, clots, cloudy or foul fluid, bile or bowel content, or a drain that **stops** with new pain or swelling." }], src: "From section 7.6 of the chapter.",
    n: `The Jackson-Pratt drain works by gentle suction. Squeeze the bulb before you close it.

Bright red and increasing output is active bleeding: full vital signs, notify the surgeon immediately, and prepare for blood work and a possible return to the operating room.

Chapter question 32: six hours after abdominal surgery, a drain that gave 30 mL in 8 hours gives 180 mL of bright red blood in one hour. Blood pressure 98/60, heart rate 112. The RPN stays with the client and calls the RN and the rapid response team right away, and the surgeon is notified.

Clients often go home with these. Teach emptying and re-compressing before discharge.` });

  d.part("Other complications");
  S({ k: "7.7 Fluid, kidney, bowel and heart", t: "Four problems that build quietly", max: 20, big: true, body: [
    { table: [["You see", "Think", "You do"], ["**Confusion, nausea** on hypotonic IV fluid", "Low sodium", "Check sodium; report; review the fluid; seizure precautions if low"], ["Restless, high BP, no void for 8 h", "Full bladder", "**Bladder scan;** catheterize per order"], ["Urine 20 mL/h for 3 h at 70 kg", "Kidney injury", "Check the catheter; report; **hold NSAIDs** pending review"], ["Swollen belly, no gas, vomiting, day 3", "Ileus", "NPO as ordered; potassium; walk; fewer opioids"], ["**High troponin, no chest pain**", "Heart muscle injury", "ECG; **report urgently**"]], w: [4.4, 2.6, 5], less: 0 }], src: "From Table 7.17 of the chapter.",
    n: `Sodium: ADH keeps free water, so large volumes of hypotonic fluid dilute sodium. When it falls quickly it can cause confusion, seizures and brain swelling. Isotonic fluids lower the risk.

Too dry or too wet: hypovolemia gives a fast heart rate, falling pressure, cool hands and concentrated urine. Overload gives weight gain, edema, crackles and a falling SpO₂.

Acute kidney injury: creatinine up 26.5 µmol/L or more within 48 hours, up to 1.5 times baseline within 7 days, or urine below 0.5 mL/kg/h for 6 hours (Kidney Disease: Improving Global Outcomes, 2012). Rule out a kinked catheter.

Ileus or obstruction: obstruction typically causes cramping pain and high-pitched bowel sounds.

Myocardial injury after noncardiac surgery: most clients have no chest pain. Do ordered troponins on time. Treat and report fast heart rate, low pressure, low oxygen, anemia and pain (Writing Committee for the VISION Study Investigators, 2017).` });
  S({ dark: true, k: "Mrs. Martin · Day 2, 0230", t: "“Get the bus out before the kids get cold”", max: 22, body: [
    { vit: [["SpO₂, room air", "89%", "", "bad"], ["Resp. rate", "24"], ["Heart rate", "108"], ["Temperature", "37.9 °C"], ["Sodium", "130", "yesterday", "bad"]] },
    { p: "She is climbing over the rails. **No void** since the catheter came out at 1400. **Dimenhydrinate** at 2200. Her nasal prongs are on the pillow." },
    { box: "ask", b: "How many causes can you find? What do you do first?" }],
    n: `The full picture: oriented to name only. Hydromorphone 1 mg orally at 2330. IV 0.45% sodium chloride [hypotonic crystalloid] at 100 mL/h. Fine crackles and less air entry at both bases. Suprapubic fullness. Incision clean and dry. White cells 10.2 (NORMAL). Blood pressure 158/88. Yesterday she said it "hurts too much to breathe deep" and has not used her spirometer since. Her baseline: alert and fully oriented.

Answers (chapter questions 5 to 9). Causes: low oxygen, low sodium, urinary retention and dimenhydrinate. The lungs suggest atelectasis. This is hyperactive delirium.

First: put her prongs back at the ordered flow, sit her up and coach deep breaths. Then a bladder scan, a review of the IV fluid and sodium, and a request to stop the dimenhydrinate. No sedative to settle her.

What happened: SpO₂ rose to 95%. The scan showed 840 mL. The IV was changed to Ringer's lactate. Her daughter came at 0800 and stayed.

Day 3: she follows the conversation, and her delirium screen is negative (question 10). She asks if she is losing her mind. What would you say (question 11)?` });
  S({ k: "7.7 Postoperative delirium", t: "Look for the cause before you sedate", max: 22, body: [
    { cards: [{ h: "Prevent it", c: "accent5", b: ["**Glasses and hearing aids** on", "Walk, eat, drink, sleep", "Family at the bedside", "Good pain control, less opioid"] }, { h: "Find the cause", c: "accent2", b: ["Low oxygen", "Full bladder", "Low sodium", "Infection, or a **high-risk drug**"] }], dot: true },
    { box: "key", b: "**Quiet and drowsy** can be delirium too, and it is often missed. Screen every older surgical client at least **once each shift**." }], src: "Sources: American Geriatrics Society Expert Panel (2015); National Institute for Health and Care Excellence (NICE, 2023).",
    n: `Delirium is a sudden, fluctuating disturbance of attention and awareness with a physical cause. It is the most common postoperative complication in older adults. It may be hyperactive, hypoactive or mixed.

Use a validated tool such as the Confusion Assessment Method, compared with the client's known baseline.

Avoid benzodiazepines and anticholinergic antiemetics such as dimenhydrinate. Restraints can make agitation and delirium worse and are a last resort. An antipsychotic does not treat the cause; it is kept for severe distress or immediate risk of harm.

After an episode, many clients feel frightened or embarrassed. Tell the client and family that delirium is common after surgery, has physical causes and is usually temporary. Invite them to talk about it.

Practice story: Mr. Okafor, 70, tried to climb out of bed on the second night. The RPN had asked at handover, "Was there anything that worried you?" and had a baseline. The RN found a bladder holding more than 700 mL. After catheterization he settled without a sedative.` });
  S({ k: "7.7 Red flags", t: "What you find, and who you call", max: 20, big: true, body: [
    { table: [["You find", "You call"], ["Blocked airway, rate below 8, **POSS 4**", "**Rapid response or code,** immediately"], ["Sudden breathlessness, chest pain, low oxygen", "**Rapid response,** now"], ["Falling BP, rising heart rate, bright red drain", "**Rapid response and surgeon,** immediately"], ["Above 38.0 °C with fast heart, low BP or confusion, after day 2", "**Rapid response or MRP,** urgently; sepsis protocol"], ["New back pain with leg weakness or numbness after a spinal or epidural", "**Anesthesia provider,** immediately"], ["Abdominal gush or visible bowel", "**Surgeon,** immediately; moist sterile dressing"], ["Urine below 0.5 mL/kg/h for 2 hours in a row; new confusion", "**RN or MRP:** promptly for urine, the same shift for confusion"]], w: [6.2, 5.6], less: 0 }], src: "From Table 7.18 of the chapter. MRP: most responsible provider.",
    n: `Your facility's early warning score and rapid response criteria take precedence over these general thresholds.

Call urgently for low urine output if the client is hypotensive, and urgently for confusion if vital signs are abnormal. Check the catheter first, and do not wait for the 6 hours in the definition of acute kidney injury.

Also in the table: SpO₂ falling despite oxygen, and an expanding swelling at the wound. A rising end-tidal carbon dioxide with a fast heart rate and rigidity in the operating room or PACU: call for help and the MH cart, and the anesthesia provider immediately. New leg numbness after neuraxial anesthesia counts too, and needs urgent imaging.

Activity: call out a finding from the left column, and have students answer with who they call and the first sentence they say.` });
  S({ k: "7.2 Scope in practice", t: "Who cares for which surgical client?", max: 22, body: [
    { cards: [{ h: "Most suitable for RPN care", c: "accent3", b: ["ASA I–II, low-risk planned surgery", "**Stable, predictable,** clear plan"] }, { h: "RN, or close RN collaboration", c: "accent4", b: ["First hours after **major surgery**", "Epidural, ASA III or higher, new confusion, bleeding"] }], dot: true },
    { box: "scope", h: "RPNs consult promptly for", b: "new oxygen need, rate below 10 or above 24, **POSS 3 or 4**, falling BP, low urine, new confusion, or a client **changing faster than planned**." }], src: "On scope: College of Nurses of Ontario (2026).",
    n: `Consult the RN or the most responsible provider.

RN care or close collaboration also covers unstable or changing vital signs, a high-dose opioid infusion, uncontrolled glucose, and a rapidly changing plan.

All the consultation triggers: SpO₂ below the client's target or a new oxygen requirement; respiratory rate below 10 or above 24; POSS 3 or 4; systolic pressure more than 20% below baseline, or heart rate above 110; urine output below 0.5 mL/kg/h for 2 consecutive hours; glucose outside 5.0 to 10.0 mmol/L; new confusion; a dressing soaking through or drain output rising sharply; calf pain or one-sided leg swelling; or any time the client is changing faster than the plan anticipated.

Starting an IV, giving IV medications and changing a care plan depend on orders, competence and employer policy, for RPNs and RNs alike.

Phase I PACU and circulating roles commonly require extra education and employer authorization.` });
  S({ k: "7.7 Client teaching", t: "Going home: what is normal, what is not", max: 22, body: [
    { cards: [{ h: "Normal: first week or two", c: "accent5", b: ["Pain that **improves** each day", "Tiredness", "Mild redness at the incision"] }, { h: "Call the surgeon today", c: "accent4", b: ["Spreading redness or darker colour, pus, **38 °C or higher**", "Swelling, pain or warmth in **one calf**", "Cannot keep fluids down; **no urine for 8 hours**"] }, { h: "Call 911", c: "accent2", b: ["**Sudden** breathlessness, chest pain", "Coughing up blood, fainting", "Wound open with tissue showing; heavy bleeding"] }], dot: true }], src: "From the Patient Education box in section 7.7 of the chapter.",
    n: `Call the surgeon or clinic the same day also for: a bad smell from the wound, pain that is getting worse, warmth in one calf, or no bowel movement or gas for 3 days with a swollen belly. Heavy bleeding means bleeding that does not stop with firm pressure.

Keep doing: walk several times a day, a little further each day. Keep using the breathing device. Drink fluids and eat protein. Keep the incision clean and dry, and do not soak it. Lift nothing heavier than about a full kettle until the surgeon says it is safe. Store opioids safely and return leftover tablets to a pharmacy.

After same-day surgery: an adult drives you home and stays overnight. No driving, alcohol, cannabis or important decisions for 24 hours.

If English is not the client's first language, give this in their language or with an interpreter. If they live far away, name the nearest clinic or nursing station.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: each student names the one complication they would worry about most for Mrs. Martin on the drive home, and the first sign of it.

For next time: Case 1 and Case 2 online, and the practice questions for sections 7.1 to 7.7.`);
  d.closing(["American Geriatrics", "Anderson", "Berríos", "Canadian Anesthesiologists' Society. (2025)", "Canadian Patient Safety Institute. (2009)", "College of Nurses of Ontario. (2025)", "College of Nurses of Ontario. (2026)", "Cusack", "Desborough", "Duceppe", "Gan", "Health Care Consent", "Hedenstierna", "Kidney Disease", "Ljungqvist", "McVicar", "National Institute for Health and Care Excellence. (2016)", "National Institute for Health and Care Excellence. (2023)", "Operating Room", "Pasero", "Rosenberg", "Writing Committee"]);
};
