// Chapter 20. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch20_.*\.pptx$/.test(f));
exports.caps = {
  f1: "Hematopoiesis: one stem cell gives rise to a myeloid line and a lymphoid line.",
  f4: "Koilonychia (spoon nails) in iron deficiency.",
  f5: "Atrophic glossitis in untreated pernicious anemia.",
  f6: "Vaso-occlusion in sickle cell disease.",
  f7: "Petechiae on the lower leg of a person with immune thrombocytopenia.",
  f8: "X-linked recessive inheritance when the father is affected.",
  f9: "Normal blood compared with leukemia.",
  f12: "The ABO blood groups." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f9", topics: ["Anemia: find the cause", "Sickle cell pain is an emergency", "Bleeding, clotting and blood cancers", "Safe transfusion, and what to do in a reaction"],
    n: `Welcome to Chapter 20. Blood carries oxygen, delivers immune cells and seals its own leaks within minutes of an injury. Each disorder in this chapter is a break in one of those steps.

We follow Margaret Lindqvist, 74, who is tired and has black stools, and Kwabena Asante, 24, who has sickle cell anemia and severe pain.

Timing for two hours: blood basics and anemia, about 35 minutes; sickle cell disease, about 20; bleeding, clotting and cancers, about 35; transfusion, about 30.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Tell the main **anemias** apart", "Set priorities in **sickle cell disease**", "Match precautions to **bleeding or clotting**", "Recognize **blood cancer emergencies**", "Give blood **safely;** act on a reaction", "Know when to **consult or escalate**"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things. You will also give timely, anti-racist care in sickle cell disease, support informed consent and refusal, report near misses, assign tasks to unregulated care providers with clear instructions, and communicate with SBAR.

Going Deeper boxes are required for RN students and optional for PN students.` });
  S({ dark: true, k: "Ms. Lindqvist · Case 1, emergency department", t: "Three weeks of fatigue, a week of black stools", max: 21, body: [
    { vit: [["Heart rate", "108", "irregular", "bad"], ["Blood pressure", "112/64", "usual: 138/80", "bad"], ["Resp. rate", "22"], ["SpO₂", "96%", "room air"], ["Hemoglobin", "68", "120–160 g/L", "bad"], ["Ferritin", "6", "20–200 µg/L", "bad"]] },
    { p: "Margaret Lindqvist, 74, is **short of breath on her stairs** and dizzy when she stands. She takes **apixaban** for atrial fibrillation. Her fingernails are thin and spoon-shaped." },
    { box: "ask", b: "Her SpO₂ is 96%. Is she getting enough oxygen? Where might the blood be going?" }],
    n: `She has heart failure with preserved ejection fraction, atrial fibrillation and osteoarthritis of both knees, and lives alone on a farm in Prince Edward County. Conjunctivae and palmar creases are pale. Ankle edema 1+ is her baseline; lungs are clear.

MCV 71 fL (76–100, low), RDW 18.9% (11.5–15.5, high), platelets 452 (150–400, high), creatinine 96, normal.

Points to listen for: a normal SpO₂ does not show how much hemoglobin she has; black stools point to the gut. We answer both over the next slides. Then try chapter question 1.` });

  d.part("How blood works");
  S({ k: "Introduction", t: "One stem cell makes every blood cell", split: .4, max: 22, left: [
    { ul: ["**Myeloid line:** red cells, platelets, neutrophils, monocytes", "**Lymphoid line:** B and T lymphocytes"] },
    { box: "key", h: "Marrow failure lowers every line", b: "**Pancytopenia:** fatigue, bleeding and infection **together**" }], right: [{ fig: "f1" }], src: "From the chapter introduction.",
    n: `In adults, blood is made in the red marrow of flat bones such as the pelvis, sternum and vertebrae.

Aplastic anemia, leukemia, myeloma and chemotherapy damage the stem cell or crowd the marrow, so all lines fall.

Erythropoietin, made mainly by the kidney, drives red cell production; this is why kidney failure causes anemia. The reticulocyte count shows whether the marrow is responding: high in bleeding or hemolysis, low when production has failed.

Red cells live about 120 days. Iron is recycled, so iron deficiency in an adult usually comes from blood loss or poor absorption, rarely from diet alone.` });
  S({ k: "Introduction", t: "A normal SpO₂ can mislead", max: 22, body: [
    { cards: [{ h: "Hemoglobin 140 g/L, SpO₂ 98%", c: "accent5", b: ["Normal oxygen delivery"] }, { h: "Hemoglobin 70 g/L, SpO₂ 98%", c: "accent2", b: ["Only about **half** the normal oxygen"] }], dot: true },
    { p: "The oximeter measures the **percentage** of hemoglobin that is saturated, **not the amount** of hemoglobin." },
    { box: "safety", h: "Often the first signs that the body cannot keep up", b: "**Fast heart rate, breathlessness on exertion, chest pain:** especially in older adults and in coronary artery disease" }], src: "From the chapter introduction.",
    n: `The body compensates by raising the heart rate and stroke volume.

Going Deeper, RN required and PN optional: arterial oxygen content is about 1.34 × hemoglobin × SaO2. At 140 g/L it is about 184 mL per litre of blood; at 70 g/L, about 92. Extra oxygen adds very little when hemoglobin is already nearly saturated. The answer is to fix the hemoglobin, by treating the cause or transfusing when indicated, and to support cardiac output.

Before this slide, ask chapter question 3.` });
  S({ k: "Introduction · Hemostasis", t: "Where it bleeds tells you what failed", max: 21, body: [
    { cards: [{ h: "The platelet plug", c: "accent3", b: ["Too few or faulty **platelets,** or too little **von Willebrand factor**", "**Skin and mucous membranes:** petechiae, nosebleeds, gums, heavy periods"] }, { h: "The clotting factors", c: "accent4", b: ["**Hemophilia,** liver failure, warfarin", "**Deep** bleeding: joints, muscles, body cavities"] }], dot: true },
    { table: [["Medicine", "Watch", "Reversal"], ["Heparin", "aPTT or anti-Xa", "Protamine"], ["Warfarin", "INR", "Vitamin K; prothrombin complex concentrate if serious"]], w: [2.6, 3.4, 6], less: 0 }], src: "From the introduction and section 20.4 of the chapter.",
    n: `Hemostasis has overlapping phases: the vessel narrows, platelets plug the hole, clotting factors build a fibrin mesh, and then the clot is limited and dissolved, releasing D-dimer.

Heparin [anticoagulant]; protamine [heparin reversal agent]; warfarin [vitamin K antagonist anticoagulant]; vitamin K [vitamin, warfarin antidote]. Apixaban and rivaroxaban [factor Xa inhibitors] and dabigatran [direct thrombin inhibitor] each block a single step.

All anticoagulants are high-alert medications. Before giving one, check platelets, hemoglobin, kidney function and the relevant coagulation results. Hold and notify for active bleeding or results outside agency parameters.` });

  d.part("Anemia");
  S({ k: "20.1 Classification", t: "Anemia is a finding, not a diagnosis", max: 20, body: [
    { table: [["Cell size (MCV)", "Marrow (reticulocytes)", "Think of"], ["**Small,** below 80 fL", "Low", "**Iron deficiency;** thalassemia trait"], ["**Normal,** 80–100 fL", "Low", "Inflammation, **kidney disease,** marrow failure"], ["**Normal,** 80–100 fL", "**High**", "**Bleeding** or hemolysis"], ["**Large,** above 100 fL", "Low", "**B12 or folate** deficiency, alcohol, liver disease, some drugs"]], w: [3.3, 3.3, 5.4], less: 0 },
    { box: "key", h: "Only three reasons", b: "Blood is **lost,** too little is **made,** or cells are **destroyed** early. **Always ask why.**" }], src: "From Table 20.3 of the chapter. On the cut-offs: Gerber (2026).",
    n: `Statistics Canada used these World Health Organization thresholds: hemoglobin below 130 g/L in adult men, below 120 in non-pregnant women and below 110 in pregnancy (Cooper et al., 2012). Always read results against the range printed on the report.

These sizes are classification cut-offs. The laboratory reference interval in this book starts at 76 fL, so an MCV of 76 to 79 is within the reference interval but still classed as microcytic.

Hemolysis: high LDH and indirect bilirubin with a low haptoglobin.

Activity: put Ms. Lindqvist, MCV 71 with ferritin 6, in the right row.` });
  S({ k: "20.1 Iron deficiency anemia", t: "Find out where the iron went", split: .5, max: 21, left: [
    { ul: ["Fatigue, breathless on exertion, dizzy", "Look for pallor in the **conjunctivae, nail beds, palms**", "Spoon nails, sore smooth tongue, **craving ice**"] },
    { box: "safety", h: "The danger is a missed cause", b: "An adult man, or a woman **after menopause:** look for **bleeding in the gut**. It may be cancer." }], right: [{ fig: "f4" }], src: "From section 20.1 of the chapter.",
    n: `It is the most common anemia in Canada and worldwide. Look at the conjunctivae, nail beds and palmar creases rather than the skin, especially in clients with darker skin tones. Ferritin falls first, while hemoglobin is still normal. A low ferritin confirms it, but ferritin may look falsely normal in inflammation.

Ask about black stools, bowel change and weight loss; heavy menstrual bleeding, the leading cause in people who menstruate; NSAIDs, ASA, anticoagulants, proton pump inhibitors; diet, food security, celiac disease, surgery and pregnancy.

Canadian context: more than a third of young children in First Nations and Inuit communities in northern Ontario and Nunavut were anemic, linked to H. pylori (Christofides et al., 2005). The findings point away from blaming individual diet and towards structural causes: crowded housing, unsafe water, food cost and disruption of traditional food systems. Ask which foods are available and valued.` });
  S({ k: "20.1 Treatment and teaching", t: "Taking iron so that it works", max: 21, body: [
    { cards: [{ h: "Teach", c: "accent3", b: ["Water or **orange juice,** before a meal", "**2 hours apart** from antacids, calcium, milk, tea, coffee", "**Dark stools** are expected", "Keep going for **months**"] }, { h: "Safety", c: "accent4", b: ["**Lock it away from children:** overdose can kill", "**IV iron:** hives, wheeze or low BP: **stop,** notify"] }], dot: true },
    { box: "safety", h: "Notify the provider promptly", b: "Chest pain, fainting, a **new or sustained fast heart rate at rest,** new or worse breathlessness, low BP, **active bleeding** or a **falling hemoglobin**. **Shock:** rapid response." }], src: "From section 20.1 of the chapter.",
    n: `Oral iron: ferrous sulfate, fumarate or gluconate [oral iron supplement]. Ideally an hour before a meal; with a small snack if it upsets the stomach. Also separate it from levothyroxine and from tetracycline or fluoroquinolone antibiotics. Reticulocytes rise in 1 to 2 weeks.

Dark green or black is expected. Sticky, tar-like stools or red blood in the stool are not: get help right away. Notify the prescriber of abdominal pain with oral iron: it may be bleeding rather than an iron effect.

IV iron [intravenous iron]: vital signs before, during and after; watch for hypersensitivity and leakage at the site; anaphylaxis equipment available; caution in active infection.

Call a rapid response for hemorrhagic shock or myocardial ischemia. Transfuse only when symptoms or instability make it necessary: Choosing Wisely Canada (2020) advises against red cells when iron would work.

Then try chapter question 11.` });
  S({ dark: true, k: "Ms. Lindqvist · Stage 2, more information", t: "Naproxen, twice a day for three months", max: 21, body: [
    { vit: [["Lying", "112/64"], ["Standing", "96/58", "dizzy", "bad"], ["Heart rate, standing", "124", "", "bad"], ["Stool", "Black", "tarry, on rectal examination", "bad"]] },
    { p: "She took over-the-counter **naproxen** for her knees “because the arthritis has been so bad this year.” The provider holds apixaban and naproxen, starts IV **pantoprazole,** books gastroscopy and orders **one unit** of red cells **over 3 hours**." },
    { box: "ask", b: "What is the priority problem? Why only one unit, and why so slowly?" }],
    n: `ECG: atrial fibrillation at 106 with no acute ischemic changes. Troponin is within normal limits.

Priority (chapter question 5): ongoing blood loss that is reducing her circulating volume. The drop in pressure and rise in pulse on standing show it.

One unit, slowly (question 2): her heart failure puts her at risk of circulatory overload. One unit usually raises hemoglobin by about 10 g/L, and she is reassessed before another. The aim is to relieve symptoms, not to reach a normal number. IV iron sucrose follows once the bleeding is controlled.

Question 4 asks which factors contributed.` });
  S({ k: "20.2 Vitamin B12 deficiency", t: "Numb feet and falls can be B12", split: .55, max: 21, left: [
    { ul: ["**Large** red cells, smooth sore tongue", "**Numb, tingling feet,** unsteady walk, memory loss", "Nerve signs can come **before anemia**", "Causes: pernicious anemia, gut surgery, **metformin,** acid-lowering drugs"] },
    { box: "safety", b: "**Folic acid alone can hide it** while nerve damage gets worse. **Check B12 first.**" }], right: [{ fig: "f5" }], src: "Source: Silverstein et al. (2022), for drug causes and nerve signs.",
    n: `Affects about 5% of adults over 60. B12 below 148 pmol/L confirms deficiency; 148 to 221 is marginal. Check it in any older adult with new confusion or falls. Other causes: Crohn's disease, a vegan diet without supplements, recreational nitrous oxide.

Question an order for folic acid alone in a client with macrocytic anemia and neurologic symptoms.

Treatment: cyanocobalamin [vitamin B12 supplement], at least 1000 mcg by mouth daily, or injections when neurologic symptoms are severe or a rapid response is needed. It is lifelong when the cause cannot be reversed. Potassium may fall early: monitor it, and notify for low potassium or palpitations.

Notify promptly for new or worsening numbness, unsteady gait, confusion, chest pain or dyspnea. Prevent falls.

Then try chapter question 12: Mr. Lavoie.` });
  S({ k: "20.2 Other production anemias", t: "Three more reasons the marrow falls behind", max: 21, body: [
    { cards: [{ h: "Inflammation", c: "accent3", b: ["Iron is **locked away:** ferritin normal or high", "Treat the **underlying disease**"] }, { h: "Kidney disease", c: "accent4", b: ["Too little **erythropoietin**", "**Correct iron first,** then an ESA", "Target **115 g/L or less,** not normal"] }, { h: "Aplastic anemia", c: "accent2", b: ["The marrow is **empty:** all lines low", "**Bleeding and neutropenic** precautions"] }], dot: true },
    { box: "meds", h: "ESA: hold and notify", b: "Hemoglobin **near or above 115,** uncontrolled **BP,** or a new **stroke or clot**" }], src: "Source: KDIGO Anemia Work Group (2026), for kidney disease.",
    n: `ESA means erythropoiesis-stimulating agent: epoetin alfa, darbepoetin alfa. Higher hemoglobin targets increase the risk of hypertension, thrombosis and cardiovascular events. Check hemoglobin every 2 to 4 weeks after starting or changing the dose, and monitor BP because ESAs raise it. The dose is adjusted to avoid a rise of more than about 10 g/L every 2 weeks. The typical target is 100 to 115 g/L.

Iron by mouth is poorly absorbed while hepcidin, the hormone released in inflammation, is high.

Lifespan: toddlers who drink large amounts of cow's milk are at risk. In pregnancy hemoglobin normally falls because plasma volume expands faster than red cell mass. In older adults, fatigue and breathlessness are often put down to "just aging"; anemia always deserves a cause.` });

  d.part("Sickle cell disease");
  S({ k: "20.3 Sickle cell disease", t: "Stiff cells block small vessels", split: .48, max: 21, left: [
    { ul: ["**Inherited** from both parents", "Cells sickle when they give up oxygen, block vessels and **break early**", "**Result:** severe pain, organ damage, chronic hemolysis", "A damaged spleen: **lifelong infection risk**"] },
    { box: "teach", h: "Triggers", b: "**Dehydration, infection,** low oxygen, **cold,** hard exercise, stress, alcohol, pregnancy, surgery" }], right: [{ fig: "f6" }], src: "From section 20.3 of the chapter.",
    n: `A person with one HbS gene has sickle cell trait and usually has no symptoms. Red cell survival falls from about 120 days to 10 to 20.

Recognizing hemolysis of any cause: high reticulocytes, LDH and indirect bilirubin; low haptoglobin; jaundice; dark red-brown urine when cells burst inside vessels; a positive direct antiglobulin test when antibody is the cause. Chapter question 13.

Other hemolytic anemias: warm autoimmune, treated first with a corticosteroid; G6PD deficiency, triggered by infection, fava beans, primaquine or rasburicase; thalassemia trait, a mild microcytic anemia in which iron does not help and can cause harm over time.` });
  S({ k: "20.3 Acute complications", t: "Several of these can kill within hours", max: 19, big: true, body: [
    { table: [["Complication", "Cues", "What you do"], ["**Acute chest syndrome**", "Chest pain, fever, cough, fast breathing or **falling SpO₂;** new infiltrate", "**Escalate immediately.** Oxygen for hypoxemia, cultures, antibiotics; prepare for transfusion"], ["**Stroke**", "**Sudden** weakness, speech change, facial droop, seizure, severe headache", "**Stroke protocol;** urgent transfusion"], ["**Fever, sepsis**", "Fever, chills, lethargy", "Cultures and antibiotics **within 30 minutes** of arrival"], ["**Splenic sequestration**", "Mainly young children: **rapidly enlarging** spleen, pallor, falling Hb, shock", "**Emergency:** fluids and transfusion"], ["**Aplastic crisis**", "Profound fatigue, **very low reticulocytes**", "Transfusion support, droplet precautions"], ["**Priapism**", "Painful erection for several hours", "**Urgent urology** referral, analgesia, hydration"]], w: [2.8, 4.6, 4.8], less: 0 }], src: "From Table 20.7 of the chapter. On fever: Beck et al. (2022).",
    n: `Do not wait for the blood culture if it is delayed: give the antibiotics. The 30-minute target is a paediatric one (Beck et al., 2022).

Acute chest syndrome is a leading cause of death. It also needs incentive spirometry and analgesia. The stroke transfusion is often an exchange transfusion. Aplastic crisis is caused by parvovirus B19.

Compare hemoglobin with the client's own baseline: many adults with HbSS live well below the normal range. A chest X-ray is needed for any respiratory symptom or chest pain.` });
  S({ dark: true, k: "Mr. Asante · Case 2, emergency department, 2300", t: "Severe pain during exam week", max: 21, body: [
    { vit: [["Pain", "9 / 10", "back, both thighs", "bad"], ["Heart rate", "112", "", "bad"], ["Blood pressure", "128/76"], ["SpO₂", "96%", "room air"], ["Hemoglobin", "72", "usual: about 80", "bad"]] },
    { p: "Kwabena Asante, 24, has **sickle cell anemia**. Six hours of pain. His **home plan has not helped**. He hands the triage nurse a letter with his **individualized emergency pain plan**." },
    { box: "ask", b: "What set this off? What do you do first, and how soon?" }],
    n: `A week of exams, little sleep, not much to drink, and walking to campus in freezing weather. His home plan is oral hydromorphone [opioid agonist], fluids and warmth. Temperature 37.6, respiratory rate 20. Reticulocytes 310, LDH 480 and bilirubin 58 are all high, as expected with hemolysis.

Points to listen for: dehydration, cold and stress as triggers; start the analgesia in his plan now, without waiting for laboratory results. The next slide gives the time standard. Chapter question 19.` });
  S({ k: "20.3 What to do first", t: "Treat the pain within the hour", split: .5, max: 21, left: [
    { stat: "30 min", b: "from triage, or **60 minutes from arrival,** to the first dose of analgesia" },
    { ul: ["Opioid **promptly,** repeated until controlled", "**Acetaminophen and an NSAID** regularly", "Fluids **to maintenance needs,** warmth, **no cold packs,** spirometry"] }], right: [
    { box: "meds", h: "Opioids are high-alert", b: ["**Check the vial strength**", "IV dose **very slowly**", "**Hold and notify:** excessive sedation or a falling respiratory rate", "**Naloxone** available"], dot: true },
    { box: "safety", b: "Escalate **chest pain, falling SpO₂, fever** or **neurologic change** at once." }], src: "Sources: Ontario Health (2023); Beck et al. (2022); Sandoz Canada Inc. (2024), for IV rate and strengths.",
    n: `Follow the client's individualized plan. Reassess pain and sedation often after each dose, with respiratory rate and SpO₂. Pulse oximeters can read falsely high in people with darker skin, so a normal SpO₂ does not rule out hypoxemia. Normal vital signs or no swelling do not mean the pain is less real.

Rapid IV injection of an opioid increases the risk of hypotension and respiratory depression. Avoid meperidine: its metabolite can cause seizures. Give a regular laxative. Hold ibuprofen or ketorolac [NSAIDs] and notify for kidney impairment, bleeding or gastrointestinal symptoms. Acetaminophen can mask fever.

Long term, hydroxyurea [antimetabolite] raises fetal hemoglobin. Hold and notify for neutropenia or thrombocytopenia per protocol; it is a hazardous drug and needs contraception counselling. Children receive extra pneumococcal and meningococcal vaccines and daily penicillin in early childhood. Adults also need pneumococcal, meningococcal, Haemophilus influenzae type b and yearly influenza vaccines. Ask about penicillin allergy; alternatives are available.

Calculation, chapter question 14: hydromorphone 1.5 mg from 2 mg/mL is 0.75 mL.` });
  S({ k: "20.3 Anti-racist care", t: "Believe the client's pain", max: 22, body: [
    { quote: "The last time I came in, a nurse said I was just after drugs. I almost didn't come tonight.", by: "Mr. Asante" },
    { box: "canada", b: "Most people with sickle cell disease in Canada are **Black**. Clients describe racial stigma in emergency care, and some **delay or avoid** hospital because of it." },
    { box: "ask", h: "Role play in pairs", b: "Answer Mr. Asante. Then answer a colleague who says, “He's clearly drug-seeking. Look at him.”" }], src: "Source: Durgam et al. (2023).",
    n: `Ontario's quality standard opens with care in a system free from racism and anti-Black racism, discrimination and stigma (Ontario Health, 2023).

Points to listen for with Mr. Asante: say sorry that it happened, thank him for telling you, and tell him you believe him. Do not defend the other nurse.

With the colleague: pain is what the client reports. He was texting and laughing with his sister while rating his pain 7 out of 10; distraction is a common way of coping. Treat and reassess. Never document labels such as "drug-seeking." Speak up when a colleague delays analgesia.

Cultural safety is judged by the client's experience of care, not by the provider's intentions. Compare your answers with chapter questions 20 and 21.` });
  S({ dark: true, k: "Mr. Asante · 36 hours after admission", t: "A new pain on the right side of the chest", max: 22, body: [
    { vit: [["Temperature", "38.4 °C", "", "bad"], ["Heart rate", "118", "", "bad"], ["Resp. rate", "28", "", "bad"], ["SpO₂", "89%", "room air", "bad"], ["Hemoglobin", "64", "was 72", "bad"]] },
    { p: "The pain is worse on deep breathing, and he has a cough. **Crackles at the right base.** The chest X-ray shows a **new right lower lobe infiltrate**." },
    { box: "ask", b: "What is happening? Name two actions to take now and two things to monitor." }],
    n: `BP 122/70. He is alert.

Answer (chapter question 22, RN): acute chest syndrome. Actions: notify the most responsible provider or the rapid response team now, and apply oxygen titrated to the ordered SpO₂ target. Monitor his breathing and SpO₂, and his hemoglobin. Opioid toxicity does not fit: it slows breathing.

He is given one unit of red cells as part of his treatment and recovers over five days. At discharge he starts hydroxyurea. Question 26: "I'll stop the hydroxyurea once I've gone a few months without a crisis" shows he needs more teaching.` });

  d.part("Bleeding and clotting");
  S({ k: "20.4 Bleeding precautions", t: "Low platelets: protect skin, mouth and brain", split: .55, max: 21, left: [
    { ul: ["**Soft toothbrush,** electric razor", "**No** IM injections, rectal temperatures or suppositories", "**No ASA or NSAIDs** unless hematology approves", "Hold pressure **longer** on puncture sites", "Skin and mouth check **every shift**"] },
    { box: "safety", h: "New headache, vomiting or confusion", b: "Possible **bleeding in the brain:** neurologic assessment, **rapid response**" }], right: [{ fig: "f7" }], src: "From Table 20.9 and the patient teaching in section 20.4.",
    n: `Petechiae are pinpoint, flat spots that do not blanch. On darker skin they may look darker, purple or grey: check the conjunctivae, the inside of the mouth and the palms. Thrombocytopenia is a platelet count below 150.

Anticipate urgent CT and factor or platelet replacement if a brain bleed is suspected.

Immune thrombocytopenia: antibodies coat platelets and the spleen destroys them. In children it often follows a viral illness and usually resolves. Treatment depends on the platelet count and bleeding. When treatment is needed, a corticosteroid is usually first, with intravenous immune globulin when a fast response is needed. Platelet transfusion is reserved for life-threatening bleeding (Neunert et al., 2019). Monitor glucose and BP with corticosteroids, and watch for infusion reactions with immune globulin.

Teach: get help right away for a severe headache, any head injury, vomiting, confusion, black or bloody stools, blood in urine or vomit, or bleeding that will not stop with pressure.

Then try chapter question 16.` });
  d.q("q11", { k: "20.4 Check your understanding · RN", t: "Day 7 of heparin", why: [["C", "Down about **60% from the highest value** (260 to 105), after day 4, with a **new swollen calf**"], ["Not A", "More platelets can **worsen** the clotting"], ["Not B", "Low-molecular-weight heparin can react with the **same antibodies**"], ["Not D", "Waiting delays treatment; heat does not treat a clot"]],
    n: `Give the class a minute to look at the trend. Remind them to measure the fall from the highest count after heparin was started, not from day 0.`,
    na: `This pattern suggests heparin-induced thrombocytopenia with thrombosis. Hold the heparin and notify the prescriber urgently, because a non-heparin anticoagulant is needed (May & Cuker, 2024). The next slide explains why.` });
  S({ k: "20.4 Heparin-induced thrombocytopenia", t: "Platelets fall, but the danger is clotting", max: 22, body: [
    { steps: ["Heparin binds a **platelet protein**", "About **5 or more days** later, antibodies form", "Platelets clump and are removed: the **count falls**", "**Clots form:** DVT, PE, cold limb, stroke"], cols: 2 },
    { box: "safety", h: "Platelets down more than 30%, or a new clot", b: "**Hold all heparin, including flushes.** Notify the prescriber **at once**. Do not wait for test results to stop heparin." },
    { box: "meds", h: "Then", b: "A **non-heparin anticoagulant** such as argatroban. **No warfarin** in the acute phase." }], src: "Sources: Thrombosis Canada (2026), for the 30% fall; May and Cuker (2024); Apotex Inc. (2026), for warfarin.",
    n: `A fall within 1 day can happen if the client has been exposed to heparin recently. The fall is measured from the highest count after heparin was started.

Stopping all heparin also means removing heparin locks and heparin-coated catheters. Stopping alone does not stop the clotting, so argatroban [direct thrombin inhibitor] is started. Warfarin started while the count is still falling can cause limb ischemia and gangrene; it may be started only once the count has recovered to 150 or more. Platelet transfusion is generally avoided. Update the allergy record so heparin is never given again.

Going Deeper, RN required and PN optional: the 4Ts score weighs the degree of thrombocytopenia, the timing, new thrombosis and other causes.` });
  S({ k: "20.4 Inherited disorders", t: "Hemophilia and von Willebrand disease", split: .52, max: 21, left: [
    { cards: [{ h: "Hemophilia A and B", c: "accent4", b: ["Factor **VIII or IX** missing", "**Joints, muscles,** brain"] }, { h: "Von Willebrand", c: "accent3", b: ["Most **common**", "**Heavy periods,** often missed"] }], dot: true },
    { box: "safety", h: "A warm, swollen, painful joint in hemophilia", b: "**Factor first,** as ordered and as soon as possible. **Then** rest, ice, compression, elevation. No NSAIDs or ASA." }], right: [{ fig: "f8" }], src: "From section 20.4 of the chapter.",
    n: `Hemophilia A and B mainly affect males; carriers may have bleeding symptoms of their own. A negative family history does not rule it out. The aPTT is prolonged; PT and platelets are normal. Each son of a carrier mother has a 50% chance of having hemophilia. Severe disease is factor activity below 1% (Srivastava et al., 2020).

The most dangerous bleed is in the head, even after minor trauma. Deep muscle bleeds can cause compartment syndrome. Regular factor concentrate or, in hemophilia A, subcutaneous emicizumab prevents bleeds. Arrange physiotherapy after the bleed.

Von Willebrand disease affects men and women equally. Treatments: desmopressin [vasopressin analogue], tranexamic acid [antifibrinolytic] and von Willebrand factor concentrates. Desmopressin can cause water retention and low sodium: limit fluids as ordered and monitor sodium.

Before this slide, ask chapter question 17.` });
  S({ k: "20.4 Disseminated intravascular coagulation", t: "DIC: clotting everywhere, bleeding everywhere", max: 21, body: [
    { steps: ["A trigger: **sepsis,** major trauma, obstetric emergency, cancer or pancreatitis", "Tiny clots block small vessels: **organs fail**", "Platelets and factors are **used up**", "The client **bleeds from every site**"], cols: 2 },
    { table: [["Platelets", "INR and aPTT", "Fibrinogen", "D-dimer"], ["**Low** or falling", "**Prolonged**", "**Low** or falling", "**Very high**"]], w: [3, 3, 3, 3], less: 0 },
    { box: "safety", h: "Oozing from IV sites, wounds and gums in sepsis", b: "**Notify promptly.** Serial blood tests, no new punctures. **Treat the trigger.**" }], src: "From section 20.4 of the chapter.",
    n: `DIC is never a disease on its own. The trend matters more than a single value, so expect repeated coagulation panels.

Prepare blood components. Platelets, plasma and fibrinogen replacement are given to clients who are bleeding or need an invasive procedure, not simply to correct laboratory values. Check INR and platelets before invasive procedures, and draw the aPTT away from a heparin infusion.

RN level: chapter question 18, Mr. Laporte.` });

  d.part("Blood cancers");
  S({ k: "20.5 Leukemia", t: "Too many white cells, too few that work", max: 21, body: [
    { cards: [{ h: "Low red cells", c: "accent4", b: ["Fatigue, pallor, breathless"] }, { h: "Low platelets", c: "accent2", b: ["Petechiae, bruises, gums"] }, { h: "Low neutrophils", c: "accent3", b: ["Fever, infections that do not clear"] }], dot: true },
    { table: [["", "Acute", "Chronic"], ["**Myeloid**", "AML: older adults, marrow failure", "CML: **daily tablet,** never skipped"], ["**Lymphoid**", "ALL: most common childhood cancer", "CLL: older adults, often **watched** first"]], w: [2.2, 5, 5], less: 0 },
    { box: "safety", b: "Very high white count with **breathlessness, confusion or visual change:** possible **leukostasis,** an emergency" }], src: "From section 20.5 of the chapter.",
    n: `Leukemic cells crowd the marrow, so normal cells fall even when the total white count is very high. That is why the absolute neutrophil count matters. Bone pain in a child may show as a limp or refusing to walk.

Bone marrow aspiration and biopsy confirms the diagnosis: confirm consent, check platelets and anticoagulants, give analgesia as ordered, position prone or side-lying. Afterwards apply pressure, longer if platelets are low, watch for bleeding or hematoma, and teach the client to report increasing pain, swelling, fever or drainage.

Oozing from multiple sites or a falling fibrinogen, especially in acute promyelocytic leukemia: possible DIC.

Cytarabine [antimetabolite chemotherapy] is high-alert and hazardous: independent double check; hold and notify for new ataxia or slurred speech. CML: imatinib [tyrosine kinase inhibitor] works as long as it is taken consistently.` });
  S({ k: "20.5 Febrile neutropenia", t: "Fever may be the only sign", split: .5, max: 21, left: [
    { box: "key", h: "The definition", b: ["Temperature **above 38.3 °C,** or **above 38.0 °C for more than 1 hour**", "Chemotherapy in the past month", "Neutrophils **below 0.5,** or below 1.0 and expected to fall below 0.5 within 48 hours"], dot: true },
    { box: "teach", h: "Prevention", b: "**Hand hygiene** by everyone. Line care, mouth care, food safety, no sick visitors." }], right: [
    { steps: ["**Assess at once** and notify", "**Blood cultures**", "**IV antibiotics within 1 hour,** without waiting for results", "Watch for **sepsis**"] },
    { box: "safety", b: "**No rectal** temperatures or medications. **Teach clients:** no acetaminophen for a fever before calling for advice." }], src: "Sources: Alberta Health Services (2014); Health PEI (2025); Public Health Agency of Canada (2012), for hand hygiene.",
    n: `The neutrophil count is in × 10⁹/L. Neutrophils make pus, redness and swelling, so there may be very few local signs.

Draw cultures from each lumen of a central line and from a peripheral site. Then empiric antibiotics such as piperacillin-tazobactam at once; check the penicillin allergy history, but do not delay. Call a rapid response for signs of sepsis: hypotension, altered mentation, rising lactate.

"No acetaminophen" is client teaching: do not bring a fever down before calling for advice, because it can hide the fever. Call the cancer centre's urgent line or go to emergency for the temperature on the fever card, chills or shaking, or feeling suddenly very unwell.

Filgrastim [granulocyte colony-stimulating factor] shortens neutropenia after some regimens; notify for left upper abdominal or shoulder pain.

Then try chapter question 30.` });
  S({ k: "20.5 Practice story · SBAR", t: "A quiet fever on night shift", max: 20, big: true, body: [
    { table: [["SBAR", "What the RN said to the resident"], ["Situation", "“… new febrile neutropenia. Her temperature is 38.4, heart rate 104, BP 118/70.”"], ["Background", "“She is day 10 after her first cycle of chemotherapy for lymphoma. Her ANC this afternoon was 0.3. She has a PICC line and no known allergies.”"], ["Assessment", "“She is alert and her blood pressure is stable, but she meets the criteria for febrile neutropenia and is at high risk of sepsis.”"], ["Recommendation", "“I'd like you to assess her now. Can I get orders for cultures …, a lactate, a CBC, and the febrile neutropenia antibiotic order set …?”"]], w: [2.6, 9.2], less: 0 },
    { box: "ask", b: "The BP was normal. What if the RPN had rechecked in an hour?" }], src: "From the Practice Story in section 20.5.",
    n: `Before this slide, tell the story below up to the call and ask: which cues told the RPN to get the RN, although the BP was normal?

Mrs. Tanaka, 61, rang at 0200 because she felt "shivery." She looked fine, and part of the RPN wanted to recheck in an hour. The RPN went straight to Daniel, the RN on the pod.

Points to listen for: an ANC of 0.3 with a temperature of 38.4 meets the definition; a neutropenic client can look well right up until sepsis takes hold; her condition had just become unpredictable, so RN involvement was needed. An hour's wait would have delayed cultures and antibiotics.

Daniel drew the cultures and started the antibiotics. Two days later the cultures grew a gram-negative organism.` });
  S({ k: "20.5 Tumour lysis syndrome", t: "When cancer cells burst all at once", max: 21, body: [
    { table: [["In the blood", "What it does"], ["**Potassium up**", "Dangerous **heart rhythms**"], ["**Uric acid and phosphate up**", "Crystals block the kidney: **acute kidney injury**"], ["**Calcium down**", "Cramps, tetany, **seizures**"]], w: [4.2, 7.8], less: 0 },
    { cards: [{ h: "Prevent", c: "accent5", b: ["Low risk: **IV fluids** and allopurinol", "High risk: **IV fluids and rasburicase,** after a **G6PD** check"] }, { h: "Watch and notify urgently", c: "accent2", b: ["Rising **potassium,** falling **urine output,** ECG change", "Palpitations, cramps, tingling"] }], dot: true }], src: "Source: Howard et al. (2011).",
    n: `It can happen on its own or after treatment starts. Risk is highest with bulky, fast-growing tumours and high white counts, in the first days of treatment.

Nursing care: strict intake and output, daily weights, frequent electrolytes, creatinine and uric acid (as often as several times a day at first), and cardiac monitoring if potassium rises.

Allopurinol [xanthine oxidase inhibitor] prevents new uric acid: stop and notify for a rash. Rasburicase [recombinant urate oxidase] breaks down uric acid already present; in G6PD deficiency it can cause severe hemolysis and methemoglobinemia, so it is contraindicated. Watch for hypersensitivity. Uric acid samples go on ice.

Then try chapter question 29. RN level: question 28.` });
  S({ k: "20.6 Lymphoma and myeloma", t: "Two cancers of the lymphoid line", max: 21, body: [
    { cards: [{ h: "Lymphoma", c: "accent3", b: ["A **painless, rubbery node** that persists for weeks", "**B symptoms:** unexplained fever, drenching night sweats, unexplained weight loss", "Hodgkin: among the **most curable**"] }, { h: "Multiple myeloma: CRAB", c: "accent4", b: ["**C**alcium high", "**R**enal insufficiency", "**A**nemia", "**B**one lesions: pain, fractures"] }], dot: true },
    { box: "safety", h: "Two emergencies", b: "**Spinal cord compression:** back pain, weakness, bladder or bowel change. **Superior vena cava syndrome:** swollen face and arms, neck veins, breathless lying flat." }], src: "From section 20.6 of the chapter. On CRAB: Rajkumar et al. (2014).",
    n: `A lymph node biopsy gives the lymphoma diagnosis. Rituximab [anti-CD20 monoclonal antibody]: check hepatitis B status first, premedicate as ordered, increase the rate gradually; stop and notify for rigors, hypotension, wheeze or chest tightness.

Myeloma is a cancer of plasma cells, mainly in older adults; early back pain and fatigue are often put down to aging. Bortezomib: notify for new or worsening neuropathy. Lenalidomide: strict pregnancy prevention; notify for calf pain or dyspnea. Zoledronic acid: creatinine before each dose, hold and notify if it rises; report jaw pain.

Going Deeper, RN required and PN optional: the diagnosis needs at least 10% clonal plasma cells in the marrow plus a myeloma-defining event.

Then try chapter questions 31 and 32.` });
  S({ k: "20.6 Myeloma: cue to action", t: "New back pain with weak legs cannot wait", max: 20, body: [
    { table: [["Cue", "Think of", "What you do"], ["Back pain **worse lying down** or at night; **leg weakness,** numbness, retention", "Cord compression", "**Emergency.** Flat as ordered, **notify immediately**"], ["Constipation, thirst, **confusion**", "High calcium", "Calcium, creatinine; fluids unless restricted. **Notify promptly** for confusion or ECG change"], ["**Falling urine,** foamy urine", "Kidney injury", "Intake and output, **no NSAIDs** or contrast unless approved; report"], ["Headache, **blurred vision,** nosebleeds, drowsy", "Thick blood", "**Notify urgently**"]], w: [4.6, 2.4, 5.2], less: 0 }], src: "From Table 20.12 of the chapter.",
    n: `Cord compression: neurologic assessment; anticipate dexamethasone and urgent MRI.

Hypercalcemia: IV normal saline and a bisphosphonate as ordered. Thick blood, called hyperviscosity, comes from a high M-protein level: anticipate plasmapheresis.

Also in the table: sudden severe bone pain after a minor movement suggests a fracture: reposition gently with a lift sheet, prevent falls, give analgesia and arrange imaging. Recurrent pneumonia or urinary infection reflects low normal antibodies: teach early reporting of fever.

RN level: chapter question 27, which client to assess first.` });

  d.part("Transfusion");
  S({ k: "20.7 Blood components", t: "Four components, four different rules", max: 20, body: [
    { table: [["Component", "Given for", "How long"], ["**Red cells**", "Symptomatic anemia, acute blood loss", "Usually **1.5–2 hours,** up to 4 if at risk of overload"], ["**Platelets**", "Bleeding or prevention when platelets are low. **Never refrigerate**", "About **60 minutes**"], ["**Plasma**", "Bleeding with several factors low", "Usually **30 minutes to 2 hours**"], ["**Cryoprecipitate**", "**Low fibrinogen** with bleeding", "**10–30 minutes**"]], w: [2.6, 5.2, 4.4], less: 0 },
    { box: "key", h: "Red cells, platelets and plasma", b: "**50 mL/h for the first 15 minutes.** Each unit is finished **within 4 hours of issue**." }], src: "From Table 20.14 of the chapter. On times and rates: O'Reilly (2020).",
    n: `Platelets are also given before a procedure or for poor platelet function. Plasma is also given before a procedure with multiple factor deficiencies; it is frozen, so thawing takes time. For low fibrinogen, fibrinogen concentrate, a plasma protein product, is now the preferred product (Callum et al., 2023).

Canadian Blood Services collects, tests and distributes blood everywhere except Quebec, where Héma-Québec runs the system.

Massive hemorrhage: red cells, plasma and platelets are released in fixed ratios. Rapid cold, citrate-containing blood can cause hypothermia, low ionized calcium, high potassium and diluted clotting factors. Use blood warmers and monitor temperature, ionized calcium and potassium.` });
  S({ k: "20.7 Compatibility", t: "ABO antibodies are already there", split: .45, max: 21, left: [
    { ul: ["**Red cells:** group **O** can go to any ABO group", "**Plasma:** group **AB** can go to any ABO group", "**Rh-negative** and could become pregnant: Rh-negative red cells whenever possible"] },
    { box: "safety", h: "The sample decides everything", b: "**Two identifiers. Armband on. Label at the bedside,** in the client's presence, right away." }], right: [{ fig: "f12" }], src: "From section 20.7 of the chapter. On samples: O'Reilly (2020); Shared Health Manitoba (2026a).",
    n: `If a group O client receives group A red cells, anti-A destroys the donor cells immediately inside the vessels: an acute hemolytic reaction.

A group and screen gives the type and looks for other antibodies. A crossmatch confirms that one unit is compatible. An unlabelled or mismatched sample is rejected and must be redrawn (Northern Health, n.d.).

Near misses: in 2024 about 9 in 10 of the 10,331 transfusion errors reported nationally were caught before they reached the client (Government of Canada, 2026). Report every one, so the process can be fixed.

Then try chapter question 33.` });
  S({ k: "20.7 When to transfuse", t: "Transfuse the client, not the number", max: 21, body: [
    { cards: [{ h: "Stable adult, not bleeding", c: "accent3", b: ["Consider below **70 g/L**", "Uncorrected cardiovascular disease: may be considered below **80**", "**One unit,** then reassess"] }, { h: "Informed consent", c: "accent5", b: ["Benefits, risks, **alternatives**", "Ask **early,** without judgment, about beliefs"] }], dot: true },
    { box: "ask", b: "Ms. Abebe, 45, is capable and is a Jehovah's Witness. After surgery her hemoglobin is 68. She declines red cells. What do you do?" }], src: "Sources: Horizon Health Network (2025), for thresholds; O'Reilly (2020) and College of Nurses of Ontario (2025a), for consent.",
    n: `Choosing Wisely Canada (n.d.) recommends a restrictive strategy for hospitalized adults who are hemodynamically stable. One unit usually raises hemoglobin by about 10 g/L in an adult.

Risks explained include life-threatening ones. Some clients decline some or all components.

A capable client makes their own treatment decision, and their refusal must be respected (College of Nurses of Ontario, 2025a).

Ms. Abebe (chapter question 36): respect the refusal, document the discussion, and work with her on acceptable alternatives such as iron, an ESA, tranexamic acid and limiting blood draws. Her husband does not decide: she is capable. Her wish still stands if she later becomes drowsy.

In a true emergency, when the client cannot consent and no substitute decision-maker is available, Ontario's Health Care Consent Act, 1996 allows treatment without consent (CNO, 2025a), unless the team knows of a prior expressed wish.` });
  S({ k: "20.7 Giving blood safely", t: "Check, start slowly and stay", split: .58, max: 21, left: [
    { steps: ["**Order and consent**", "**Vital signs** within 30 minutes before; dedicated line", "Collect the unit **only when ready**", "**Bedside check** with the client: name, ID number, ABO and Rh, unit number, expiry, bag", "**50 mL/h for 15 minutes.** Stay, or observe closely", "**Repeat vital signs** at 15 minutes; increase the rate **only if there is no reaction**"] }], right: [
    { box: "safety", h: "Never in the line", b: "**Medications,** dextrose or any IV solution other than **0.9% sodium chloride**. Use a **170–260 micron** filter." },
    { box: "scope", h: "When a UCP takes vital signs", b: "Say **when,** and **what to report right away**. You assess." }], src: "Sources: O'Reilly (2020); College of Nurses of Ontario (2025b), for unregulated care providers.",
    n: `Most ABO-incompatible transfusions are caused by clerical errors (Laureano et al., 2022). If possible, ask the client to state and spell their name and give their date of birth. Follow your agency's rule for a second checker or electronic identification. Check special requirements such as irradiated units, and assess first for fever, rash, dyspnea or crackles.

IV: 20 to 22 gauge for routine adult transfusions; 16 to 18 gauge for rapid. Stay for the first 5 to 15 minutes. Recheck vital signs at 15 minutes and when the unit is finished, and more often if the client is unstable or at risk of overload. Treat any change within 6 hours of transfusion as a possible adverse event and report it. Circulatory overload can appear up to 12 hours after the transfusion. Document times, unit number, volume and vital signs.

RN calculation, question 34: 290 mL over 3 hours. 12.5 mL runs in the first 15 minutes; 277.5 mL over 2.75 hours is 101 mL/h.

Before this slide, ask chapter questions 6, 7 and 23. Question 24 is about the UCP.` });
  S({ dark: true, k: "Ms. Lindqvist · Stage 4, started at 1400", t: "“I can't catch my breath.”", max: 20, body: [
    { table: [["Time", "BP", "Heart rate", "Resp.", "SpO₂", "Notes"], ["1340", "114/66", "104", "22", "96%", "Baseline, lungs clear"], ["1500", "126/72", "106", "24", "95%", "No complaints"], ["1600", "144/82", "110", "26", "93%", "“a bit puffed” lying flat"], ["**1630**", "**168/94**", "**118**", "**30**", "**88%**", "Upright, crackles, neck veins distended"]], w: [1.3, 1.6, 1.7, 1.3, 1.3, 4.8], less: 0 },
    { box: "ask", b: "When did this begin? What is the first thing you do? Overload or lung injury: which finding tells you?" }],
    n: `Her temperature stayed between 36.8 and 36.9. No rash, hives or wheeze.

Answers (chapter questions 8, 9 and 10). The change began by 1500 and built over about 90 minutes: compare every set with baseline. First: stop the transfusion and keep the vein open with 0.9% sodium chloride through new tubing. High BP with distended neck veins points to circulatory overload, TACO; lung injury, TRALI, often comes with low BP and sometimes fever.

Outcome: comfortable on 2 L/min within two hours. Hemoglobin 77. Gastroscopy found a gastric ulcer. She stopped naproxen permanently and restarted apixaban on the gastroenterologist's advice.` });
  S({ k: "20.7 Any suspected reaction", t: "Stop first", max: 22, body: [
    { steps: ["**Stop the transfusion.** Do not flush the blood in the tubing", "**0.9% sodium chloride through new tubing**", "**Airway, breathing, circulation,** vital signs. Severe: rapid response", "**Recheck identity** against the unit tag", "Notify the **provider and the transfusion service**", "**Send** the bag, tubing and ordered samples; document"], cols: 2 },
    { box: "key", h: "Hives alone", b: "May be restarted **only on the prescriber's direction,** within the original **4-hour** window" }], src: "Source: Shared Health Manitoba (2026b).",
    n: `Suspect a reaction with a temperature rise, rigors, dyspnea, hives, back pain or any change in vital signs during or after a transfusion.

Notify the most responsible provider. Complete the adverse event report.

Clinical judgment from the chapter: twenty minutes into a unit of platelets, Mr. Haddad, 55, develops rigors, temperature 39.1, heart rate 128 and BP 88/50. The RPN stops the platelets, keeps the line open through new tubing and calls the RN, who calls the prescriber. Activity: in pairs, write the SBAR, then compare it with the one in section 20.7.` });
  S({ k: "20.7 Transfusion reactions", t: "Match the cues to the reaction", max: 18, big: true, body: [
    { table: [["Reaction", "Key cues", "After you stop"], ["**Febrile,** non-hemolytic", "Up more than 1 °C or above 38 °C, chills", "**Rule out** hemolysis and bacteria first"], ["**Minor allergic**", "Hives, itching; breathing and BP normal", "Antihistamine as ordered"], ["**Anaphylaxis**", "Wheeze, stridor, swelling, **low BP**", "**Rapid response, epinephrine** as ordered. Never restart"], ["**Acute hemolytic**", "Fever, **back or flank pain,** low BP, **dark urine**", "Blood bank, treat shock, urine output"], ["**Overload** (TACO)", "Breathless, crackles, **high BP,** neck veins", "**Sit up,** oxygen, diuretic as ordered"], ["**Lung injury** (TRALI)", "**Acute respiratory distress,** hypoxemia; sometimes fever and **low BP**", "Respiratory support, often critical care"], ["**Bacterial**", "**High fever,** rigors, low BP; often platelets", "Culture client **and** unit; antibiotics"]], w: [2.9, 4.9, 4.4], less: 0 }], src: "From Table 20.15 of the chapter. See also Laureano et al. (2022).",
    n: `Timing: anaphylaxis within minutes; acute hemolytic within minutes to hours; febrile up to 4 hours after; TRALI within 6 hours; TACO up to 12 hours.

Two late reactions. Delayed hemolytic: more than 24 hours after, median 1 to 2 weeks, with jaundice, low-grade fever and an unexplained fall in hemoglobin: report it. Transfusion-associated graft-versus-host disease: days to weeks, mortality above 90%, prevented with irradiated components for at-risk clients.

Prevent TACO with slower rates and single units. Risk factors: heart failure, coronary artery disease, kidney failure, extremes of age. Routine premedication does not prevent febrile reactions. Report TRALI so the donor can be investigated.

RN level: chapter question 35.` });
  S({ k: "20.7 Scope in practice", t: "RNs and RPNs both give blood", max: 20, body: [
    { table: [["Client", "Typical nursing role"], ["**Stable outpatient** on oral iron", "**RPN** autonomous care"], ["Stable, not bleeding, **one unit** for a known chronic anemia", "**RPN** can give and monitor, per policy and competence, with clear criteria for consulting"], ["Sickle cell pain **controlled** on an established plan", "**RPN,** with RN consultation available"], ["Febrile neutropenia, acute chest syndrome, HIT, DIC, tumour lysis", "**RN** care, RPN contributes"], ["**Evolving reaction** or massive hemorrhage", "**RN leads,** rapid response"]], w: [6.4, 5.6], less: 0 },
    { box: "scope", h: "RPNs consult for", b: "**Any new fever** if neutropenia is known or likely; any **transfusion change;** chest pain or **falling SpO₂** in sickle cell; **falling platelets on heparin;** new bleeding; **uncontrolled pain**" }], src: "From the Scope in Practice box and Table 20.16. See also College of Nurses of Ontario (2026).",
    n: `There must be an order, the agency must authorize it and the nurse must be competent. Check your authority, your competence and the context.

The transfusion trigger covers a temperature rise, rigors, dyspnea, hives, back pain or a change in vital signs, during or after. New bleeding means from more than one site. Also consult for neurologic change in sickle cell disease, abnormal potassium, calcium or creatinine during cancer treatment, and any time the client no longer matches the plan. The RN leads if the sickle cell plan changes.

Unregulated care providers may take routine vital signs when assigned. Assessing the client during a transfusion stays with the regulated nurse.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: in pairs, one student names a cue from today and the other gives the first action. Then swap.

For next time: Case 1 and Case 2 online, and the practice questions for sections 20.1 to 20.7.`);
  d.closing(["Alberta", "Apotex", "Beck", "Choosing Wisely Canada. (n.d.)", "Choosing Wisely Canada. (2020)", "Christofides", "College of Nurses of Ontario. (2025a)", "College of Nurses of Ontario. (2026)", "College of Nurses of Ontario. (2025b)", "Cooper", "Durgam", "Gerber", "Government of Canada", "Health PEI", "Horizon", "Howard", "KDIGO", "Laureano", "May", "Neunert", "Northern Health", "Ontario Health", "O'Reilly", "Public Health Agency of Canada. (2012)", "Rajkumar", "Sandoz", "Shared Health Manitoba. (2026a)", "Shared Health Manitoba. (2026b)", "Silverstein", "Thrombosis Canada. (2026)"]);
};
