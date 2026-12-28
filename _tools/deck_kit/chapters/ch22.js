// Chapter 22. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch22_.*\.pptx$/.test(f));
exports.caps = {
  f1: "How insulin and glucagon keep blood glucose in range. US units: 70–130 mg/dL is about 3.9–7.2 mmol/L.",
  f2: "Main signs and symptoms of diabetes. Blue: more common in type 1.",
  f3: "Capillary blood glucose testing.",
  f4: "An insulin pen and a U-100 insulin syringe with a vial.",
  f6: "Mechanism of diabetic ketoacidosis.",
  f8: "Proliferative diabetic retinopathy.",
  f9: "Neuropathic ulcer on the ball of the foot.",
  f10: "Ischemic ulcers on the toes." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "teach", topics: ["Two diseases, one high glucose", "Insulin: life-saving and high-alert", "Emergencies: too high and too low", "Eyes, kidneys, nerves and feet"],
    n: `Welcome to Chapter 22. You will care for clients with diabetes on almost every unit. Over years, high glucose damages vessels and nerves. Over hours, too little insulin can be life-threatening. Within minutes, too much insulin can starve the brain of glucose.

We follow Aiden Moreau, 19, who stopped his long-acting insulin while he was sick, and Harold Kowalski, 71, whose glucose falls in the night.

Timing for two hours: types and diagnosis, about 25 minutes; medications, about 30; high and low glucose emergencies, about 40; chronic complications and hospital care, about 25.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Tell **type 1, type 2** and gestational apart", "Give insulin and other agents **safely**", "Recognize **DKA, HHS and hypoglycemia**", "Assess **feet** and plan **screening**", "Decide when to **consult,** and protect **privacy**", "Teach **sick days, lows, feet and cost**"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things. You will also report near misses, prioritize and escalate, report a change using SBAR, plan culturally safe teaching, and respond therapeutically to the emotional load of living with diabetes.

DKA is diabetic ketoacidosis. HHS is hyperosmolar hyperglycemic state.

Going Deeper boxes are required for RN students and optional for PN students. Advanced boxes are optional for PN students.` });
  S({ dark: true, k: "Aiden Moreau · Case 1, emergency department", t: "Two days of vomiting, drowsy, breathing deeply", max: 21, body: [
    { vit: [["Heart rate", "124", "", "bad"], ["Blood pressure", "96/58", "", "bad"], ["Resp. rate", "30", "deep, regular", "bad"], ["Temperature", "37.9 °C"], ["SpO₂", "98%", "room air"], ["Glucose meter", "HI", "above its range", "bad"]] },
    { quote: "I haven't taken my long-acting insulin for two nights because I wasn't eating and figured I'd go low.", by: "Aiden, 19, type 1 diabetes for 6 years" },
    { box: "ask", b: "Which findings worry you most? His roommate asks what is wrong, so he can text Aiden's parents. What do you say?" }],
    n: `He takes insulin glargine 22 units at bedtime and insulin lispro with meals. Dry mucous membranes, a fruity odour on his breath, diffuse abdominal tenderness. Oriented to person, place and time. Weight 68 kg.

Points to listen for: deep, rapid breathing; a fast heart rate with low blood pressure; drowsiness; a meter reading above its range; missed basal insulin during illness. We return to his results later.

The roommate (chapter question 1): explain that you cannot share Aiden's health information, then ask Aiden what, if anything, he wants shared.` });

  d.part("Types and diagnosis");
  S({ k: "Introduction", t: "Insulin stores glucose, glucagon releases it", split: .5, max: 21, left: [
    { cards: [{ h: "Insulin", c: "accent3", b: ["**Lowers glucose:** into liver, muscle and fat", "**Stops fat breakdown,** so ketones stay low", "**Drives potassium into cells**"] }], dot: true },
    { box: "key", h: "Four hormones push glucose up", b: "**Glucagon, epinephrine, cortisol, growth hormone.** All rise with infection, surgery, trauma or heart attack." }], right: [{ fig: "f1" }], src: "From the chapter introduction.",
    n: `The brain cannot store or make glucose, so it depends on a steady supply. In health a little insulin is always present, so ketone levels stay low.

Giving insulin lowers serum potassium. Keep this in mind for the emergency section.

Incretin hormones such as GLP-1 come from the gut after a meal and boost insulin release. Sulfonylureas, such as gliclazide, trigger insulin release whether glucose is high or not, so a skipped meal can cause hypoglycemia. Glucocorticoids also raise glucose. Epinephrine causes the shakiness and sweating that warn of a low.

About 4.0 million people in Canada were living with diagnosed diabetes in 2024, about 10% of the population (Diabetes Canada, 2024).` });
  S({ k: "22.1 Classification", t: "Type 1 has no insulin, type 2 resists it", max: 21, body: [
    { table: [["", "Type 1", "Type 2"], ["What goes wrong", "**Beta cells destroyed,** usually autoimmune", "**Insulin resistance,** then falling supply"], ["Usual age", "Usually under 25, **can be any age**", "Usually over 25, more adolescents now"], ["Onset", "**Days to weeks**", "**Gradual,** often silent"], ["Ketoacidosis", "**Common**", "Rare"], ["First treatment", "**Insulin, for life**", "Healthy behaviour, noninsulin agents"]], w: [2.6, 4.8, 4.8], less: 0 },
    { box: "key", h: "Also", b: "**Gestational** diabetes, and other types, such as from **glucocorticoids** or pancreatic disease" }], src: "Adapted from Punthakee et al. (2018); onset from sections 22.2 and 22.3.",
    n: `Type 2 accounts for about 90% of diabetes in Canada. No single test or feature reliably separates the types at diagnosis. Islet autoantibodies, such as GAD65, and a low C-peptide support type 1.

LADA, latent autoimmune diabetes in adults, is a slow autoimmune form often mistaken for type 2.

Soon after a type 1 diagnosis, insulin needs often fall for weeks to months. This honeymoon phase is temporary: insulin should not be stopped.

Pregnancy: screen all pregnant people without known diabetes at 24 to 28 weeks, earlier when the risk of undiagnosed type 2 diabetes is high (Feig et al., 2018). The preferred approach is a 50 g glucose challenge test, then a 75 g oral glucose tolerance test if it is abnormal. After gestational diabetes, a 75 g test is done between 6 weeks and 6 months after the birth, with periodic testing afterward.

Before this slide, ask chapter question 15: which client most likely has type 1?` });
  S({ k: "22.1 Diagnosis", t: "Four tests can diagnose diabetes", max: 21, body: [
    { table: [["Test (plasma glucose in mmol/L)", "Prediabetes", "Diabetes"], ["**Fasting** glucose", "6.1–6.9", "**7.0 or higher**"], ["**A1C**", "6.0–6.4%", "**6.5% or higher**"], ["**2 hours** after 75 g of glucose", "7.8–11.0", "**11.1 or higher**"], ["**Random** glucose", "Not used", "**11.1 or higher**"]], w: [5.6, 3.2, 3.2], less: 0 },
    { box: "key", b: "**No symptoms? Confirm on another day.** Classic symptoms: one result in the diabetes range is enough." },
    { box: "safety", b: "**Finger-stick meters are for monitoring,** not for diagnosis." }], src: "Source: Punthakee et al. (2018).",
    n: `Fasting means no caloric intake for at least 8 hours. The A1C reflects average glucose over roughly 2 to 3 months. It is not used for suspected type 1, and it can mislead after recent blood loss, in iron deficiency or with hemoglobinopathies.

When type 1 is likely, such as in a younger, lean or symptomatic person with ketones, treatment starts without waiting for a second test.

Screening for type 2: a fasting glucose and/or A1C every 3 years from age 40, and for anyone at high risk on a risk calculator; every 6 to 12 months may be needed at very high risk (Ekoé et al., 2018). Dark velvety skin in the folds, acanthosis nigricans, should prompt screening.

Usual targets for most adults: A1C 7.0% or lower, 4.0 to 7.0 before meals, 5.0 to 10.0 two hours after (Imran et al., 2018).

Then try chapter question 14: Mr. Chen.` });
  S({ k: "22.1 Symptoms", t: "Glucose spills into urine and takes water along", split: .5, max: 21, left: [
    { ul: ["Above about **10 mmol/L,** glucose enters the urine", "**Passing urine often, thirst,** hunger with weight loss", "**Fatigue,** blurred vision", "Infections, **slow healing**"] },
    { box: "safety", h: "Treat as an emergency", b: "**Deep rapid breathing, fruity breath, abdominal pain, vomiting:** check glucose and ketones, **notify immediately**" }], right: [{ fig: "f2" }], src: "From section 22.1 of the chapter.",
    n: `The clinical words: polyuria, polydipsia, polyphagia. Many people with type 2 diabetes have no symptoms. Some first present with a foot ulcer, a myocardial infarction or vision loss.

What you do: intake and output; mucous membranes and orthostatic vital signs; daily weight; fall risk; skin, feet and perineum. Notify the most responsible provider.

In the history, ask how lows are recognized and treated, and whether any low needed another person's help. Ask about vision, numb or burning feet, foot wounds, dizziness on standing, drug coverage, food security, cultural practices and mood. Check injection sites for lumps.` });
  S({ k: "22.2 and 22.3 Treatment", t: "Replace insulin, or help it work", max: 21, body: [
    { cards: [{ h: "Type 1", c: "accent2", b: ["**Automated insulin delivery** preferred: a pump linked to a sensor", "Or **basal** plus **mealtime** insulin, or a pump", "With a **glucose sensor**"] }, { h: "Type 2", c: "accent3", b: ["**Healthy behaviour** from diagnosis", "**Metformin** first for most people", "**SGLT2 inhibitor or GLP-1 agonist** for heart or kidney disease", "Insulin **right away** if ketosis or severe symptoms"] }], dot: true },
    { box: "key", b: "Usual A1C target for most adults: **7.0% or lower,** individualized, while avoiding lows" }], src: "Sources: Halperin et al. (2025); Lipscombe et al. (2018); Shah et al. (2024); Imran et al. (2018).",
    n: `Premixed insulins are generally unsuitable in type 1. Healthy behaviour change is matched to culture, preferences and resources.

Type 1: automated insulin delivery (AID) is now the preferred treatment for people who are willing and able to wear and operate the devices (Halperin et al., 2025). When AID is not possible or not chosen, a sensor (continuous glucose monitoring) is recommended with injections or a pump; it helps people who do not feel their lows.

Type 2: medication is added if targets are not reached within 3 months of behaviour change. If A1C is more than 1.5% above target at diagnosis, a second agent starts together with metformin. The SGLT2 inhibitor or GLP-1 agonist with proven benefit is recommended for cardiovascular disease or high risk, heart failure or chronic kidney disease, even if A1C is at target. Insulin is also started for a hyperosmolar state or weight loss from hyperglycemia, and may be tapered later. Some people achieve remission.

Activity goal: at least 150 minutes of aerobic exercise a week plus at least two sessions of resistance exercise.

Vascular protection: blood pressure control to below 130/80 mmHg, a statin for most adults, and an ACE inhibitor or ARB when albuminuria, or chronic kidney disease with hypertension, is present.

Going Deeper, RN required and PN optional: ketone production depends on the ratio of insulin to glucagon at the liver, not on glucose. Even a little insulin keeps it in check, which is why DKA is uncommon in type 2.` });
  S({ k: "22.3 Equity and cultural safety", t: "Build the relationship before the plan", max: 21, body: [
    { cards: [{ h: "Who carries the burden", c: "accent4", b: ["Lowest income: roughly **twice the rate**", "**First Nations** (off reserve) 1.9 times, **Métis** 1.5", "**South Asian** 2.3 times, **Black** 2.1"] }, { h: "Culturally safe care", c: "accent5", b: ["Ask **what matters most**", "**Offer,** do not assume: Elders, healers, community programs", "Fit advice to **traditional foods** and local cost", "**Explore barriers.** Avoid “non-adherent”"] }], dot: true },
    { box: "ask", b: "Mrs. Linklater, 54: “My mother lost her leg to sugar diabetes. The doctors just told her what to do and never listened.” Your reply?" }], src: "Sources: Public Health Agency of Canada (2019), for rates; Crowshoe et al. (2018), for care.",
    n: `Before this slide, ask chapter question 22: Mrs. Linklater.

The lowest income group is compared with the highest. The other comparison groups: First Nations off reserve and Métis adults with non-Indigenous adults; South Asian and Black adults with White adults. The burden is highest among First Nations people living on reserve: an age-standardized rate of 17.2%, compared with 5.0% in the general population (Crowshoe et al., 2018). The Agency states that the inequities experienced by First Nations, Inuit and Métis peoples are a direct result of colonial policies, including residential schools. Diabetes Canada recommends screening Indigenous peoples earlier and more often.

Points to listen for: ask to hear more about her mother's experience and what matters most to her. Avoid promises, blame and a list of rules.

A plain-language picture for teaching: insulin is like a key; in type 2 diabetes the locks have become stiff.` });

  d.part("Medications");
  S({ k: "22.4 Monitoring", t: "Each tool answers a different question", split: .55, max: 21, left: [
    { table: [["Tool", "Question it answers"], ["**A1C**", "How has it been over **2 to 3 months?**"], ["**Finger-stick**", "What is it **right now?**"], ["**Sensor** (CGM)", "Which way is it **heading,** how fast?"]], w: [3.4, 6], less: 0 },
    { ul: ["**Clean, dry hands,** side of the fingertip, in-date strips"] },
    { box: "safety", b: "Sensor **low,** or **does not match** the symptoms? **Confirm with a finger-stick.**" }], right: [{ fig: "f3" }], src: "From section 22.4 of the chapter.",
    n: `Sugar on the skin falsely raises the reading. A1C is measured about every 3 months while therapy is being adjusted.

The sensor measures tissue fluid, which lags behind blood glucose. Sensor reports give the time in range, the share of readings between 3.9 and 10.0; the usual goal is more than 70%.

Capillary readings become unreliable in severe acidosis and shock, when laboratory plasma glucose is needed (Goguen & Gilbert, 2018).` });
  S({ k: "22.4 Insulin", t: "Know the peak: that is when lows happen", max: 20, big: true, body: [
    { table: [["Type", "Examples", "Onset", "Peak", "Lasts"], ["**Rapid** (clear)", "aspart, lispro, glulisine", "9–20 min", "1–2 h", "3–5 h"], ["**Short** (clear)", "regular", "30 min", "2–3 h", "About 6.5 h"], ["**Intermediate** (cloudy)", "NPH", "1–3 h", "**5–8 h**", "Up to 18 h"], ["**Long** (clear)", "glargine, degludec", "About 90 min", "None pronounced", "About 24 to over 30 h"]], w: [3, 3.8, 1.8, 2, 1.8], less: 0 },
    { cards: [{ h: "Rapid", c: "accent2", b: ["Give when the **meal is ready.** Not eating? **Hold** the mealtime dose, notify"] }, { h: "Long", c: "accent3", b: ["**Never mix.** Usually **continues when NPO;** prescriber reviews the dose"] }] }], src: "Source: Diabetes Canada (n.d.-a). Values are estimates and vary between people.",
    n: `Faster-acting aspart starts in about 4 minutes and is given at the start of the meal. Regular insulin is given about 30 minutes before meals and is the only insulin given intravenously in most protocols. NPH: roll gently; when mixed with regular in one syringe, draw up the clear insulin first; its peak can cause lows in the afternoon or overnight. Degludec lasts about 42 hours. Premixed insulins need regular meals.

Concentrated insulins, such as U-200 or U-300, are given only with their own pen and never drawn into a syringe.

Then try chapter question 21: Mrs. Fischer's afternoon lows. Work out which insulin is peaking at 1500.` });
  S({ k: "22.4 Clinical safety", t: "Insulin is a high-alert medication", max: 21, body: [
    { cards: [{ h: "How errors happen", c: "accent2", b: ["Two **clear insulins** mixed up", "“U” read as a **zero**", "**Millilitres** instead of units", "Mealtime dose, **no meal**", "**Basal dose missed** in a transfer"] }, { h: "What protects the client", c: "accent5", b: ["**Check glucose, confirm the meal** is on the unit", "Write “**units**” in full", "**Independent double checks** per policy", "**One pen, one client,** always"] }], dot: true },
    { box: "safety", b: "**Report every error and every near miss** promptly, even if nothing reached the client." }], src: "Sources: Kasprzak (2016), for reported harm; College of Nurses of Ontario (2026b), for reporting.",
    n: `Reconcile insulin type, dose and timing at every admission, transfer and discharge. Double checks matter particularly for IV insulin infusions and pump rate changes. Never share a pen between clients, even when the needle is changed.

A tuberculin syringe marked in millilitres must never be used for insulin: confusing millilitres with units can cause a tenfold overdose (Koczmara et al., 2004).

Then try chapter questions 17 and 20: Mr. Okafor's lispro and the wrong clear pen, and Mr. Ortega's late tray. Question 30 puts the steps in order.` });
  S({ k: "22.4 Giving insulin", t: "Rotate, change the needle, hold it in", split: .52, max: 21, left: [
    { ul: ["**Abdomen** absorbs fastest", "**Rotate** within the area: lumps absorb erratically", "**New needle** each time; hold in for **several seconds**", "**Refrigerate** unopened. Never freeze or leave in direct heat"] },
    { box: "safety", h: "Pump: no long-acting reserve", b: "If delivery stops, glucose rises and **ketones build within a few hours**." }], right: [{ fig: "f4" }], src: "From section 22.4 of the chapter.",
    n: `The lumps are lipohypertrophy, a rubbery swelling of fat tissue that causes unexplained highs and lows. Chapter question 19: Ms. Nair. The pen or vial in use can stay at room temperature for the period the manufacturer states.

Sites and technique: abdomen, outer thighs and buttocks. A 4 mm pen needle suits every body size and goes in at 90 degrees. Prime the pen before each dose, and count slowly to 10 before taking the needle out.

A pump uses only rapid-acting insulin. A kinked or dislodged cannula, an empty reservoir or a pump failure stops it. Many pumps now work with a sensor as an automated insulin delivery system: an algorithm raises, lowers or stops the basal insulin. The cautions are the same. In hospital a client may keep managing their own pump only if they are alert, able to do so safely, and policy allows it. Some procedures, such as radiology, may need the pump removed: check the manufacturer's instructions and agency policy.

Young adults: ask who manages the diabetes at home, whether they have an adult diabetes team, and whether cost has become a barrier.` });
  S({ k: "22.4 Non-insulin agents", t: "What to watch, and when to hold", max: 19, big: true, body: [
    { table: [["Class and example", "Watch for", "Hold or stop, and consult"], ["**metformin** [biguanide]", "GI upset, low B12; rare lactic acidosis", "**eGFR below 30:** contraindicated. Dehydrating illness; contrast per policy"], ["**gliclazide** [sulfonylurea]", "**Hypoglycemia,** weight gain", "**NPO, not eating** or glucose low"], ["**empagliflozin** [SGLT2 inhibitor]", "Yeast and urine infection, dehydration, **DKA with near-normal glucose**", "Acute illness with poor intake, or dehydration. **At least 3 days before surgery** or long fasting"], ["**semaglutide** [GLP-1 agonist]", "Nausea, vomiting, dehydration", "Report **severe persistent abdominal pain**"], ["**sitagliptin** [DPP-4 inhibitor]", "Generally well tolerated", "Most need a lower dose if eGFR is reduced"], ["**pioglitazone** [thiazolidinedione]", "Edema, weight gain, fractures", "**Avoid in heart failure**"]], w: [3.7, 4, 4.6], less: 0 }], src: "From Table 22.7 of the chapter. On SGLT2 inhibitors before surgery: Health Canada (2024).",
    n: `Metformin: give with meals; check eGFR at least yearly. The maximum is 1,000 mg a day if eGFR is 30 to below 45. Contrast policies differ: some agencies hold metformin only when the eGFR is 30 or lower or the client has acute kidney injury.

Sulfonylureas: the risk of lows rises with age, kidney disease and missed meals. In older adults gliclazide or glimepiride is preferred over glyburide.

SGLT2 inhibitors protect the heart and kidneys. They are not indicated in type 1 diabetes. Assess for DKA with nausea, vomiting, abdominal pain or malaise, even if glucose is normal.

GLP-1 agonists and DPP-4 inhibitors do not cause hypoglycemia on their own. Review the timing of weekly injections around procedures with the prescriber. Pioglitazone: report new dyspnea or rapid weight gain.

Combination tablets contain two agents: check every component.

Then try chapter questions 16 and 18.` });
  S({ k: "22.4 Sick days", t: "Keep the basal insulin, pause the SADMANS drugs", max: 21, body: [
    { table: [["When a client cannot keep enough fluid down, stop for a short time", "Why"], ["**S**ulfonylureas", "Low glucose"], ["**A**CE inhibitors, **D**iuretics, **A**RBs, **N**SAIDs", "Kidney injury"], ["**M**etformin", "Builds up: lactic acidosis"], ["**S**GLT2 inhibitors", "Dehydration, DKA"]], w: [8.4, 3.6], less: 0 },
    { cards: [{ h: "Teach", c: "accent5", b: ["**Never stop basal insulin,** even if you cannot eat", "Check **glucose more often**", "**Ketones** if type 1 or on an SGLT2 inhibitor"] }, { h: "Go to emergency", c: "accent2", b: ["Vomiting for **more than a few hours**", "**Moderate or high ketones**", "Fast or deep breathing, **drowsy, confused**"] }], dot: true }], src: "Source: Diabetes Canada (n.d.-b), for the SADMANS list. Teaching from section 22.4.",
    n: `Illness usually raises glucose. Sip sugar-free fluids often, especially when glucose is high, for example above 14.0 or the level set by the team. If the person cannot eat and glucose is not high, small amounts of juice or regular soft drink give the insulin something to work on (Alberta Health Services, 2026).

If fluids will not stay down, stop the listed medicines and call the health care team. Restart when eating and drinking normally, as directed. A client taking a diuretic for heart failure should contact their provider rather than stop it on their own.

The D in SADMANS also covers direct renin inhibitors.

Aiden stopped the one drug that must continue.

Before this slide, ask chapter question 13.` });

  d.part("When glucose is too high");
  S({ k: "22.5 Hyperglycemic emergencies", t: "DKA is acid, HHS is extremely dry", max: 21, body: [
    { table: [["", "DKA", "HHS"], ["Typical client", "**Type 1,** often younger; or on an SGLT2 inhibitor", "**Older adult, type 2,** often with infection"], ["Onset", "Hours to a day or two", "**Days to weeks**"], ["Glucose", "Usually 14.0 or higher", "Typically **34.0 or higher**"], ["pH, bicarbonate", "**pH 7.30 or lower,** 15 or lower", "Little or no acidosis, near normal"], ["Ketones", "**High**", "Absent or mild"], ["Osmolality", "Usually 320 or lower", "**Above 320**"], ["Mental status", "Alert to drowsy; coma if severe", "**Confusion,** seizures or coma common"]], w: [2.6, 4.8, 4.8], less: 0 }], src: "Source: Goguen and Gilbert (2018).",
    n: `The DKA values are typical, not absolute: there are no universally agreed criteria. A 2024 international consensus report does set criteria, and it judges recovery by blood ketones with the pH or bicarbonate, not by the anion gap, so follow your agency's order set (Umpierrez et al., 2024). The anion gap is above 12 in DKA. The fluid deficit is large in DKA and larger in HHS.

Why HHS has little ketoacidosis: enough insulin remains to block fat breakdown. Without nausea and breathlessness to bring the person in early, fluid loss continues for days.

Triggers: new diabetes, missed insulin, pump failure, infection, myocardial infarction, an acute abdominal problem, trauma, and drugs such as glucocorticoids, atypical antipsychotics, cocaine and SGLT2 inhibitors. Diuretics, lithium and cardiac surgery can also trigger HHS. In DKA, glucose can be lower than 14.0 with SGLT2 inhibitors. Cost, food insecurity and unstable housing contribute to missed insulin.

RN level: chapter question 29, Mrs. Gagnon.` });
  S({ k: "22.5 How DKA develops", t: "No insulin: sugar, water loss, then acid", split: .5, max: 21, left: [
    { steps: ["**Insulin falls,** stress hormones rise", "The **liver overproduces** glucose", "Urine drains **water, sodium, potassium**", "Fat breaks down into **ketones**", "Blood turns **acid;** breathing deepens to compensate"] },
    { box: "safety", h: "Potassium looks normal or high", b: "**The body's store is low.** Expect a **fast fall** once insulin and fluids start." }], right: [{ fig: "f6" }], src: "From section 22.5 of the chapter.",
    n: `Insulin deficiency and acidosis shift potassium out of cells, while the urine carries it away.

Deep, rapid breathing is Kussmaul breathing: never mistake it for anxiety. Vomiting worsens dehydration.

Low sodium at presentation is expected, because glucose draws water into plasma. It should rise as glucose falls: report a falling sodium during treatment.

Ketones: blood or capillary beta-hydroxybutyrate is preferred. A negative urine ketone test does not rule out DKA. Above 1.5 mmol/L needs further testing.

Figure letters: A muscle, B amino acids, C liver, D adipose tissue, E fatty acids, F glucagon, G blood. The numbers in the figure do not match the five steps on the slide.

Before this slide, ask chapter question 3, RN level: why is Aiden's potassium high?` });
  S({ dark: true, k: "Aiden Moreau · results at 40 minutes", t: "Find the acid, the ketones and the potassium", max: 21, body: [
    { vit: [["Glucose", "31.2", "4.0–11.0", "bad"], ["Arterial pH", "7.08", "7.35–7.45", "bad"], ["Bicarbonate", "8", "23–29", "bad"], ["Potassium", "5.6", "3.5–5.1", "bad"], ["Anion gap", "25", "5–12", "bad"], ["Ketones", "6.8", "below 0.30", "bad"]] },
    { p: "Sodium 131, low. Creatinine 128, high. Orders: IV 0.9% sodium chloride, **regular insulin infusion,** **potassium per protocol,** cardiac monitor." },
    { box: "ask", b: "What is the first priority? In what order do these orders happen, and what do you check before the insulin starts?" }],
    n: `Ketones means capillary beta-hydroxybutyrate. PaCO₂ 28, urea 9.8, chloride 98.

Answers (chapter questions 4 and 5, RN): the priority is severe fluid volume deficit reducing perfusion. Fluids first, confirm that potassium is at least 3.3 mmol/L, then start insulin.

Going Deeper, RN required and PN optional. Anion gap = sodium − (chloride + bicarbonate): 131 − (98 + 8) = 25. Osmolality = (2 × sodium) + glucose + urea: 303.

RN calculation, chapter question 6: 0.1 units/kg/h × 68 kg = 6.8 units/h; at 1 unit/mL, 6.8 mL/h.` });
  S({ k: "22.5 Red flags", t: "Call the provider or rapid response team", max: 21, body: [
    { cards: [{ h: "Notify immediately", c: "accent2", b: ["Meter reads “**HI**,” or glucose stays high **with ketones, vomiting or abdominal pain**", "**Deep rapid breathing,** falling consciousness, new confusion", "Systolic **below 90,** heart rate **above 120,** urine **below 0.5 mL/kg/h**", "Potassium **below 3.3 or above 5.5,** or new ECG changes"] }, { h: "During treatment: cerebral edema?", c: "accent4", b: ["**New headache** or vomiting", "**Slow heart rate,** rising BP", "**Falling level of consciousness**"] }], dot: true },
    { box: "scope", h: "Every nurse", b: "Monitors vital signs, **hourly urine output,** glucose and consciousness as ordered, and **reports any change at once**." }], src: "From section 22.5 of the chapter. Follow your agency's early warning criteria.",
    n: `The ketones in the first item are moderate or high.

Priorities in order: airway, breathing and level of consciousness (position on the side, suction ready); circulating volume (two large-bore IVs, fluids as ordered); potassium and cardiac rhythm; safe insulin infusion by the RN; neurologic checks with vital signs; then the cause, comfort and teaching.

In DKA, keep the client NPO at first and give an antiemetic as ordered. Position to prevent aspiration if the client is drowsy.

Look for the trigger: fever, cough, dysuria, a wound or chest pain. Obtain cultures and ECG as ordered.` });
  S({ k: "22.5 Infusions · Advanced · optional for PN students", t: "Fluids, potassium, insulin, then dextrose", max: 21, body: [
    { steps: ["**Fluids first:** 0.9% sodium chloride as ordered", "**Potassium at least 3.3** before insulin. Below that: **withhold insulin,** replace", "**Regular insulin** at 0.1 units/kg/h. **Glucose every hour**", "**Glucose reaches 14.0:** add dextrose, **keep the insulin running**", "**Anion gap closed** and eating: give basal insulin and **keep the infusion running** for 1 to 2 hours"] },
    { box: "safety", b: "Potassium chloride in a **DKA protocol:** no more than **40 mmol/h,** and only with **continuous cardiac monitoring**. On a **general unit** by peripheral line: much lower, **often 10 mmol/h**." }], src: "Sources: Goguen and Gilbert (2018); BC Emergency Medicine Network (n.d.) and Umpierrez et al. (2024), for the overlap.",
    n: `Fluids: 1 to 2 L/h if in shock; otherwise about 500 mL/h for 4 hours, then 250 mL/h for 4 hours. Once hypotension is corrected, usually 0.45% sodium chloride with potassium chloride. Older adults and those with heart or kidney failure need individualized rates and close assessment for fluid overload.

If potassium is normal or low, add potassium chloride to the IV fluid, 10 to 40 mmol/L. If it is above 5.0 to 5.5, add potassium once it falls into that range and urine output is established.

A bolus of insulin is not routinely recommended in adults. Keep glucose at 12.0 to 14.0 with dextrose. Bicarbonate only in shock or when pH is 7.0 or lower. Osmolality should fall no more than 3 mmol/kg per hour.

Stopping IV insulin abruptly lets ketoacidosis return. HHS is treated in a similar way with more cautious fluids. RN level: chapter question 11.` });
  S({ k: "22.5 Clinical safety", t: "Five traps in DKA", max: 21, body: [
    { table: [["Trap", "Remember"], ["**Potassium looks normal**", "It hides a large deficit. **No insulin infusion without a current potassium**"], ["**Glucose is falling fast**", "Ketones clear more slowly. **Add dextrose, continue insulin**"], ["**Glucose is near normal**", "On an **SGLT2 inhibitor** and unwell: **check for DKA**"], ["**Urine ketones are negative**", "This **does not rule out** DKA"], ["**The insulin pump is still on**", "**Disconnect it** when IV insulin starts for DKA"]], w: [4.8, 7.2], less: 0 }], src: "From the Clinical Safety box in section 22.5.",
    n: `Insulin drives potassium into cells within an hour, and severe hypokalemia can cause fatal dysrhythmias.

Unwell on an SGLT2 inhibitor means nausea, vomiting, abdominal pain or malaise (Goguen & Gilbert, 2018).

Running the pump and the infusion together risks hypoglycemia, and the pump may be the cause of the episode.` });
  d.q("q8", { k: "Aiden Moreau · 6 hours after arrival · RN", t: "What order do you anticipate?", why: [["D", "Glucose is **below 14.0** but the **anion gap is still high:** dextrose in, insulin on"], ["Not A", "Stopping insulin with a gap of 17 lets **ketoacidosis worsen**"], ["Not B", "Correction-only insulin leaves him **without enough insulin** while still acidotic"], ["Not C", "Bicarbonate only in **shock or pH 7.0 or lower**"]],
    n: `Ask students to find the number that tells them whether the ketoacidosis has resolved before they choose.`,
    na: `At two hours his potassium was 3.1: the priority was to pause the insulin infusion, start potassium replacement per protocol and notify the physician (chapter question 7, RN).

At 14 hours glucose is 9.2, pH 7.36, bicarbonate 20 and the anion gap 10. The anion gap shows that ketoacidosis has resolved. Bicarbonate can stay low for longer because of the chloride in the fluids (chapter question 10, RN).` });

  d.part("When glucose is too low");
  S({ k: "22.6 Hypoglycemia", t: "Below 3.9: judge the level by the person", max: 21, body: [
    { table: [["Level", "Typical glucose", "What you see"], ["**1**", "Often 3.0–3.9", "**Trembling, sweating,** palpitations, hunger, anxiety"], ["**2**", "Often below 3.0", "Poor concentration, drowsy, headache; **mental status not significantly affected**"], ["**3**", "**Any low reading**", "**Needs another person's help:** mental or physical state clearly altered"]], w: [1.3, 3, 7.7], less: 0 },
    { box: "safety", h: "The warning can be missing", b: "**Beta-blockers** can hide a fast heart rate. **Older adults** may show only **confusion, a fall or changed behaviour**. Repeated lows blunt the warning." },
    { box: "key", h: "In hospital, look for", b: "NPO without an insulin change, **late trays,** stopped feeds, tapering steroids, recovering kidneys" }], src: "Source: Lega et al. (2023), for the levels.",
    n: `The alert value applies to people treated with insulin or an insulin secretagogue such as a sulfonylurea.

Client risks: older age, long duration of insulin therapy, a previous severe low, autonomic neuropathy, chronic kidney disease, cognitive impairment, pregnancy; A1C below 7.0% on insulin or a sulfonylurea; missed or smaller meals; unplanned exercise; alcohol; low income and food insecurity.

Older adults: A1C targets are 7.0% or lower if functionally independent, 7.1 to 8.0% if functionally dependent, 7.1 to 8.5% if frail or living with dementia, when therapy includes insulin or a sulfonylurea (Meneilly et al., 2018).

In hospital, also watch for mealtime insulin given before the client leaves the unit for a test. Beta-blockers, such as metoprolol, can also delay recovery from a low.

Every low in hospital is a cue to review the dose.

Then try chapter question 31: match six clients to a level.` });
  S({ k: "22.6 Treatment", t: "Can this client swallow safely?", max: 21, body: [
    { table: [["Client", "Give", "Then"], ["**Level 1 or 2**", "**15 g** fast-acting carbohydrate by mouth", "**Recheck in 15 minutes.** Below 3.9? Repeat 15 g"], ["**Level 3,** can swallow", "**20 g** by mouth, or glucagon", "Recheck in 15 minutes. Below 3.9? 15 g more"], ["**Level 3,** cannot swallow", "**Glucagon** 1 mg SC or IM, or 3 mg intranasal", "**On their side.** Unconscious: call for help"], ["**Unconscious, with IV**", "**Dextrose 50%, 20–50 mL IV** over 1–3 minutes", "Recheck; food once alert"]], w: [3.1, 4.7, 4.4], less: 0 },
    { box: "safety", b: "**Nothing by mouth** if unconscious or unable to swallow safely. **Do not wait for an order** where a nurse-initiated protocol exists." },
    { box: "key", h: "Next meal more than 1 hour away?", b: "Snack: **15 g of carbohydrate plus a protein**" }], src: "Sources: Lega et al. (2023); Malcolm et al. (2018).",
    n: `15 g examples: glucose tablets, 15 mL (3 teaspoons) of sugar in water, 150 mL of juice or regular soft drink, 15 mL of honey, 5 sugar cubes. Tablets work faster than milk, orange juice or gel, and gel must be swallowed to work.

Help means emergency services in the community or the rapid response team in hospital. Recovery after glucagon may take several minutes; nausea and vomiting are common.

A client taking acarbose [alpha-glucosidase inhibitor] must use glucose tablets, not table sugar.

Dextrose 50%, 20 to 50 mL, is 10 to 25 g of glucose.

Before this slide, ask chapter question 32: Mr. Osei.` });
  S({ dark: true, k: "Harold Kowalski · Case 2, day 2, 0310", t: "Sweating and unconscious", max: 22, body: [
    { vit: [["Glucose", "2.6", "4.0–11.0", "bad"], ["eGFR", "41", "60 or more", "bad"], ["A1C", "6.4%", "4.8–6.0%", "bad"], ["IV access", "Saline lock", "right forearm"]] },
    { p: "Harold, 71, type 2 diabetes for 18 years, was admitted with an infected foot. He ate **a third of his supper**. He had his usual **gliclazide** and **insulin glargine 30 units**. He does not respond to his name or a firm touch." },
    { box: "ask", b: "What do you do first? Why did this happen? At 0325 he is alert and his glucose is 5.8. Breakfast is at 0800. What now?" }],
    n: `Answers. First (chapter question 23): 20 to 50 mL of dextrose 50% IV through the saline lock, and call for help. Do not wait to recheck or for the team.

Why (chapter question 24): a sulfonylurea, basal insulin, poor intake and reduced kidney clearance.

At 0325 (chapter question 25): offer a snack with 15 g of carbohydrate and a protein, and keep monitoring. Sulfonylurea-related lows can recur for many hours. Notify the most responsible provider and ask for a medication review.

RN level, chapter question 28: with an A1C of 6.4% and a Level 3 low, recommend stopping gliclazide and choosing a drug with a lower risk of lows.

If time allows, compare with Mr. K. in the Clinical Judgment box: he is awake but cannot swallow safely and has no IV access, so he is given glucagon.` });
  S({ k: "22.6 Teaching", t: "Carry sugar, tell people, check before driving", max: 21, body: [
    { cards: [{ h: "Every day", c: "accent5", b: ["Carry **15 g of fast-acting sugar**", "Wear **diabetes identification**", "**Below 3.9: 15 g,** wait 15 minutes, check. Still below 3.9: **15 g more**"] }, { h: "Family and friends", c: "accent3", b: ["Know how to give **glucagon**", "**On their side, call 911**", "**Nothing in the mouth** if they cannot swallow"] }, { h: "Driving", c: "accent2", b: ["Check **before,** then at least **every 4 hours**", "**Below 4.0: do not drive**", "After a low: **5.0 or higher and 40 minutes**"] }], dot: true },
    { box: "teach", h: "A low at the wheel", b: "**Pull over, remove the keys,** treat it." }], src: "Sources: Lega et al. (2023), for glucagon; Houlden et al. (2018), for driving.",
    n: `Ask the health care provider for a glucagon prescription, and teach family, roommates or coworkers to use it. They act if the person cannot swallow or is unconscious.

Driving: every 4 hours on longer drives, or use a continuous glucose monitor. After treating a low, both conditions apply: glucose at least 5.0 mmol/L and at least 40 minutes have passed.` });

  d.part("Chronic complications");
  S({ k: "22.7 Eyes, kidneys and nerves", t: "Early damage is silent, so screen", split: .56, max: 20, left: [
    { cards: [{ h: "Eyes", c: "accent3", b: ["Vision is **often normal** at first", "**Sudden vision loss:** report promptly"] }, { h: "Kidneys", c: "accent4", b: ["First sign: **albumin in the urine**", "**Avoid NSAIDs.** Lows are more likely"] }, { h: "Nerves", c: "accent5", b: ["Numb or burning, from the **toes up**", "Dizzy on standing, slow stomach"] }, { h: "Heart and vessels", c: "accent2", b: ["Leading cause of **death**", "Heart attack **may have no chest pain**"] }], cols: 2, dot: true }], right: [{ fig: "f8" }], src: "From section 22.7 of the chapter. On cause of death: Houlden (2018).",
    n: `Retinopathy: capillaries leak, then close; fragile new vessels can bleed or pull the retina away. Macular edema can occur at any stage. Treatment: injections into the eye and laser.

Kidney disease: eGFR below 60 and/or an albumin-to-creatinine ratio of 2.0 or higher on at least 2 of 3 samples over 3 months. Exercise, fever, urinary infection and menstruation can falsely raise the ratio: chapter question 33. Treatment: glucose and BP control, an ACE inhibitor or an ARB for hypertension or albuminuria, but not both, and an SGLT2 inhibitor when appropriate. In type 2 diabetes with albuminuria that continues, finerenone may be added, with potassium monitoring. Monitor potassium and creatinine after an ACE inhibitor or ARB starts.

Autonomic neuropathy also causes resting tachycardia, bowel, bladder and erectile problems, and hypoglycemia unawareness.

A heart attack may show as dyspnea, fatigue or nausea: keep a low threshold for an ECG in a client with diabetes who is unwell.` });
  S({ k: "22.7 Screening", t: "Type 1 waits 5 years, type 2 starts at diagnosis", max: 21, body: [
    { table: [["Look for", "Test", "Type 1", "Type 2"], ["**Eye** disease", "Dilated eye exam or retinal photo", "Yearly from **5 years** after diagnosis", "**At diagnosis,** then every 1–2 years"], ["**Kidney** disease", "Urine albumin ratio, creatinine with eGFR", "Yearly from **5 years** after diagnosis", "**At diagnosis,** then yearly"], ["**Nerve** damage", "10 g monofilament or tuning fork, great toe", "Yearly, after 5 years of diabetes **past puberty**", "**At diagnosis,** then yearly"], ["**Feet**", "Skin, structure, pulses, sensation, footwear", "**At least yearly,** more often if high risk", "**At least yearly,** more often if high risk"]], w: [2, 3.8, 3.2, 3.2], less: 0 }], src: "From Table 22.13 of the chapter.",
    n: `Eye screening in type 1 applies from age 15. In type 2, every 1 to 2 years is for people with no or minimal retinopathy. The tuning fork is 128 Hz. In type 1, nerve screening is yearly after 5 years of post-pubertal diabetes.

Why the difference: type 2 can be present for years before diagnosis, while complications of type 1 track with years of high glucose.

Inlow's 60-second Diabetic Foot Screen, a validated Canadian tool, gives a risk category, a rescreening interval and a care plan (Blanchette et al., 2022).` });
  S({ k: "22.7 The diabetic foot", t: "Painless pressure, or poor blood flow", split: .5, max: 20, left: [
    { table: [["", "Neuropathic", "Ischemic"], ["Where", "**Sole,** pressure points", "**Toes,** lateral foot"], ["Looks", "Round, **thick callus,** pink base", "**Pale, dry** or black"], ["Pain", "Usually **painless**", "Often **painful**"], ["Foot", "**Warm,** pulses felt", "**Cool,** weak pulses"], ["Key care", "**Take pressure off**", "**Vascular assessment**"]], w: [1.6, 3.8, 3.4], less: 0 }], right: [{ fig: "f9" }], src: "From Table 22.12 of the chapter.",
    n: `Neuropathic: metatarsal heads, heel, great toe; offload with a total contact cast or walker boot, debridement, moist wound healing. Ischemic pain is often worse with leg elevation, unless neuropathy coexists; avoid aggressive debridement until perfusion is known.

Foot ulcers affect up to 25% of people with diabetes in their lifetime, and about 85% of diabetes-related amputations are preceded by one (Diabetes Canada, 2024).

Report spreading redness, new warmth, swelling or fever at once. On dark skin, redness may look purple, grey-brown or simply darker than the skin around it: compare the two feet, and rely on warmth, swelling, firmness and drainage as well as colour. A warm, red, swollen numb foot may also be acute Charcot neuroarthropathy, which needs months of immobilization. Antibiotics are not needed for uninfected neuropathic ulcers, but deep infections need prompt surgical debridement (Embil et al., 2018).

Before this slide, ask chapter questions 26 and 27: Harold's foot on day 3.` });
  S({ k: "22.7 Foot care teaching", t: "Look every day, act the same day", split: .6, max: 21, left: [
    { ul: ["**Look** at feet and legs daily: soles and between toes", "**Wash, dry between the toes.** Moisturizer elsewhere only", "Test bath water with **hand or elbow**", "**Never barefoot.** Check inside shoes", "**No home treatment** of corns, calluses, warts or wounds"] },
    { box: "safety", h: "See a provider the same day", b: "Any **new sore, blister, swelling, warmth, redness or pain** in the foot or leg" }], right: [{ fig: "f10" }], src: "Source: Embil et al. (2018).",
    n: `Use a mirror or ask someone to help if the person cannot see their feet. Wear well-fitting shoes and socks. See a foot care specialist for corns, calluses, ingrown toenails, warts or wounds. Trim toenails straight across. No hot water bottle or electric blanket on the feet.

The picture shows ischemic ulcers on the toes of an 80-year-old with type 2 diabetes and heart failure.

Up to 80% of diabetes-related amputations can be prevented with screening, foot care, footwear teaching and team care (Blanchette et al., 2022).

Then try chapter question 34: Mr. Rivera.` });

  d.part("Diabetes in hospital");
  S({ k: "22.8 In hospital", t: "Basal, mealtime and correction, not a sliding scale", max: 20, body: [
    { table: [["Insulin", "Covers", "Not eating or NPO"], ["**Basal**", "The liver's background glucose", "**Give,** unless ordered otherwise; dose often reduced"], ["**Mealtime** (bolus)", "Carbohydrate in the meal", "**Hold**"], ["**Correction**", "Glucose above target before the meal", "**Give as ordered**"]], w: [3, 4.6, 4.6], less: 0 },
    { box: "key", h: "Targets, if safely achieved", b: "Noncritically ill: **5.0–8.0** before meals, random **below 10.0**. Around most surgery: **5.0–10.0**." },
    { box: "safety", b: "**Tube or IV feeding stopped?** Its insulin is still working. **Dextrose IV fluids or an insulin change** per protocol; notify the prescriber." }], src: "Source: Malcolm et al. (2018).",
    n: `A sliding scale alone waits for glucose to rise and then reacts. In type 1 diabetes it leaves the client without basal insulin and can cause DKA in hospital.

NPO: hold oral agents as ordered. SGLT2 inhibitors stop at least 3 days before surgery or long fasting, with monitoring for DKA afterward (Health Canada, 2024). Metformin and sulfonylureas are commonly held on the day of surgery. The metformin monograph says to stop it 2 days before, so follow the order and agency protocol. Keep oral or IV glucose available, especially off the unit.

Critically ill clients: 6.0 to 10.0. IV insulin: check glucose every 1 to 2 hours until stable. Prednisone [corticosteroid] raises glucose most in the afternoon and evening; insulin must be reduced as the steroid is tapered.

RN and RPN calculation, chapter question 36: 60 g ÷ 10 = 6 units; (12.4 − 8.0) ÷ 2.0 = 2.2, rounded down to 2; total 8 units.` });
  S({ k: "22.8 Scope in practice", t: "Stable with the RPN, unstable with the RN", max: 21, body: [
    { cards: [{ h: "Well suited to RPN care", c: "accent5", b: ["Established **type 2, stable** glucose", "Routine oral agents or **scheduled** insulin", "**Eating predictably**"] }, { h: "Requires RN care", c: "accent3", b: ["**DKA, HHS,** IV insulin", "**Recurrent or unexplained** severe lows", "**Rapid change** in sepsis or on high-dose steroids", "New diagnosis with **unstable glucose** or **complex learning needs**"] }], dot: true },
    { box: "scope", h: "RPNs consult promptly for", b: "Glucose **below 3.9** not responding to the first treatment, any **Level 3 low;** glucose **persistently above target or “HI”;** **ketones;** vomiting or **not eating** on insulin or a sulfonylurea; new confusion, chest pain or low BP; a **worse foot wound**" }], src: "From the Scope in Practice box in section 22.8. See also College of Nurses of Ontario (2026c).",
    n: `Glucose above target means persistently above. Also consult for Kussmaul breathing, a new foot wound or signs of infection, and any uncertainty about an insulin order or pump. The consultation is with the RN and/or the most responsible provider. Any client whose condition becomes less predictable moves to RN care.

In DKA or HHS an RPN may contribute, for example with capillary glucose checks and comfort care, while the RN manages the insulin infusion, the potassium protocol and ongoing assessment.

In Ontario, pricking the skin for a capillary glucose check is a controlled act (a procedure below the dermis). Unregulated care providers may do it only when an authorized health professional has delegated the act and agency policy supports this. Say exactly which results to report right away; the nurse interprets every result (College of Nurses of Ontario, 2025, 2026c).

Then try chapter question 35: Ms. Thompson.` });
  S({ k: "22.8 Practice story · SBAR", t: "“Her numbers didn't fit”", max: 20, big: true, body: [
    { table: [["SBAR", "What the RN said to the surgical resident"], ["Situation", "“… Mrs. L. in room 12, post-op day 2 bowel resection. She has vomited twice, her respiratory rate is 26, and her capillary ketone is 3.2 mmol/L with a glucose of 9.8 mmol/L. …”"], ["Background", "“She has type 2 diabetes. She took empagliflozin the morning before surgery. …”"], ["Assessment", "“Heart rate 112, blood pressure 104/66 … She's alert but lethargic, with dry mucous membranes. I think she may be acidotic.”"], ["Recommendation", "“Could you assess her within the next 15 minutes? … Should we start IV fluids now and notify critical care outreach?”"]], w: [2.6, 9.2], less: 0 },
    { box: "ask", b: "Her glucose was 9.8. What would have been missed by looking at the glucose alone? When did she stop being predictable?" }], src: "From the Practice Story in section 22.8.",
    n: `The RPN noticed that Mrs. L., 66, felt "awful," had vomited twice and was breathing faster. The RPN remembered the empagliflozin, checked a capillary ketone, and went straight to the RN.

Points to listen for: an SGLT2 inhibitor taken too close to surgery, vomiting, fast breathing and ketones point to euglycemic DKA. The RN also asked for a venous blood gas, electrolytes with anion gap and serum beta-hydroxybutyrate.

Her bicarbonate was 13 and her anion gap 22. She went to step-down for an insulin infusion with dextrose.` });
  S({ dark: true, k: "Aiden Moreau · the morning of discharge", t: "“Everyone's going to think I'm an idiot.”", max: 22, body: [
    { p: "Aiden looks away. “I can't believe I let this happen. Everyone's going to think I'm an idiot.”" },
    { cards: [{ h: "Before he goes, he can", c: "accent3", b: ["**Name each medication,** dose, timing and purpose", "**Show** his injection technique", "Treat a **low,** explain **glucagon**"] }, { h: "And he has", c: "accent5", b: ["A **sick-day plan**", "Daily **foot checks**", "Supplies he **can afford,** follow-up booked"] }], dot: true },
    { box: "ask", h: "Role play in pairs", b: "What do you say first? Then use teach-back for his sick-day plan." }],
    n: `Points to listen for (chapter question 12): acknowledge the feeling and ask what has been hardest. Do not reassure too quickly, lecture or change the subject. Let the diabetes team know, so that distress can be assessed and supported. Diabetes distress affects about one in three people with diabetes (Robinson et al., 2023).

Teach-back: "Can you show me how you'll treat a low at home?" Listen for: he never stops his basal insulin when sick, checks glucose more often and checks ketones, and knows when to go to emergency. He should also know his target range and when to call for help.

Ask, "Will you be able to get these medications and supplies?" Coverage differs across provinces and territories. A pharmacist or social worker can help. Refer him to a community diabetes education program.

Protect his privacy: check with him first about what he wants shared (College of Nurses of Ontario, 2026a).` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary. The one marked RN is about DKA treatment.

Closing activity, two minutes: in pairs, one student names a glucose reading and a client; the other says what to do first. Then swap.

For next time: Case 1 and Case 2 online, and the practice questions for sections 22.1 to 22.8.`);
  d.closing(["Alberta", "BC Emergency", "Blanchette", "College of Nurses of Ontario. (2026b)", "College of Nurses of Ontario. (2026c)", "College of Nurses of Ontario. (2025)", "College of Nurses of Ontario. (2026a)", "Crowshoe", "Diabetes Canada. (2024)", "Diabetes Canada. (n.d.-a)", "Diabetes Canada. (n.d.-b)", "Ekoé", "Embil", "Feig", "Goguen", "Halperin", "Health Canada", "Houlden, R. L. (2018)", "Houlden, R. L., Berard", "Imran", "Kasprzak", "Koczmara", "Lega", "Lipscombe", "Malcolm", "Meneilly", "Public Health Agency", "Punthakee", "Robinson", "Shah", "Umpierrez"]);
};
