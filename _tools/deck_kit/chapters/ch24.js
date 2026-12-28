// Chapter 24. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch24_.*\.pptx$/.test(f));
exports.caps = {
  f2: "Regions and wall layers of the stomach.",
  f3: "Oral candidiasis (thrush).",
  f4: "Gastroesophageal reflux disease (GERD).",
  f5: "Types of hiatal hernia: C sliding, D paraesophageal.",
  f7: "Gastric ulcer.",
  f8: "How Helicobacter pylori damages the gastric mucosa.",
  f9: "Esophageal varices and endoscopic band ligation.",
  f10: "Reconstruction after total gastrectomy (Roux-en-Y).",
  f12: "Roux-en-Y gastric bypass.",
  f13: "Position of a nasogastric (NG) tube.",
  f15: "Three-chamber parenteral nutrition (PN) bag." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f2", topics: ["Finding malnutrition, screening the swallow", "Reflux and ulcers", "Upper GI bleeding", "Surgery, feeding tubes and refeeding"],
    n: `Welcome to Chapter 24. We follow food and fluid from the mouth to the duodenum. When swallowing, acid control or mucosal protection breaks down, the harm reaches far beyond the gut: aspiration pneumonia, hemorrhage, cancer, and malnutrition that slows healing everywhere else.

We follow Gordon Lavoie, 68, who arrives with black stools, and later Lillian Okafor, 61, who starts tube feeds after her stomach is removed.

Timing for two hours: nutrition and swallowing, about 25 minutes; reflux and ulcers, about 30; bleeding, about 30; cancer, surgery and feeding, about 35.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["**Screen for malnutrition** and food insecurity", "Explain how **swallowing and reflux** go wrong", "Plan care for **gastritis and ulcers**", "Recognize and **escalate a GI bleed**", "Care for clients after **stomach surgery,** free of weight bias", "Give **tube and IV nutrition** safely"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things. You will also use SBAR, calculate doses, match the client with RN or RPN care as the condition changes, and assign routine tasks to unregulated care providers with clear reporting parameters.

Going Deeper boxes are required for RN students and optional for PN students. Advanced boxes are optional for PN students.` });
  S({ dark: true, k: "Gordon Lavoie · Case 1, emergency department", t: "Black, sticky stools for two days", max: 21, body: [
    { vit: [["Heart rate", "108", "", "bad"], ["Blood pressure", "112/68", "usual 138/84", "bad"], ["Resp. rate", "20"], ["SpO₂", "96%", "room air"], ["Hemoglobin", "98", "140–180 g/L", "bad"], ["Urea", "14.2", "2.9–8.2", "bad"]] },
    { p: "Gordon, 68, felt **lightheaded when he stood up**. He is pale, with cool hands. He takes **naproxen** two or three times a day for his knees, and **ASA** “for my heart.”" },
    { box: "ask", b: "Why might he be bleeding? His creatinine is normal, so why is his urea high?" }],
    n: `He describes a dull, gnawing epigastric discomfort over the past month that "settles when I eat." He also takes ramipril. History: osteoarthritis, hypertension, 40 pack-years of smoking. One or two beers on weekends. No known liver disease. Creatinine 96, INR 1.0, platelets 245, all normal.

Answers (chapter questions 1 and 2): naproxen and ASA together reduce the prostaglandins that protect the lining, and ASA also impairs platelets. The urea is high because digested blood from an upper GI source is absorbed as urea, and kidney perfusion may be reduced.

He took both drugs on his own: over-the-counter naproxen for three months.` });

  d.part("Nutrition and swallowing");
  S({ k: "24.1 Malnutrition", t: "Common in hospital, and often missed", split: .42, max: 21, left: [
    { stat: "45%", b: "of medical and surgical clients staying **longer than two days** were malnourished **on admission**" },
    { box: "key", b: "A client with a **high BMI** can be malnourished too." }], right: [
    { cards: [{ h: "Screen everyone on admission", c: "accent5", b: ["Canadian Nutrition Screening Tool: **weight loss without trying? Eating less?**", "**Yes to both: refer to the dietitian**"] }, { h: "What tells you most", c: "accent3", b: ["**Unintended weight loss** over weeks to months", "Muscle loss: temples, clavicles, hands", "**Not albumin:** inflammation lowers it"] }], cols: 1, dot: true }], src: "Sources: Eckert and Cahill (2018), for the 45%; Laporte et al. (2015), for the tool.",
    n: `This is a Canadian study. Malnourished clients stayed 34% to 53% longer.

Notify the most responsible provider and the dietitian promptly for a positive screen, unintended weight loss with poor intake, inability to eat or swallow safely, persistent vomiting, or several days NPO or on clear fluids without a nutrition plan. A severely malnourished client needs a refeeding risk assessment before the first feed.

Edema can hide weight loss. Compare with usual weight, not ideal weight. Screen again when status changes.

At mealtimes: analgesics and antiemetics before meals, mouth care, dentures and glasses in, sit upright, open packages. Question long NPO orders.

Assign to a UCP whose competence has been confirmed: weights and percentage of meals eaten, with what to report and when. Assessment stays with you (College of Nurses of Ontario, 2025).

Before this slide, ask chapter question 12.` });
  S({ k: "24.1 Food insecurity and equity", t: "Low income, not a lack of cooking knowledge", max: 21, body: [
    { cards: [{ h: "Who lives with food insecurity", c: "accent4", b: ["**22.9%** of people in the 10 provinces (2023)", "**40.4%** of Black people", "**36.8%** of Indigenous Peoples"] }, { h: "What you can do", c: "accent5", b: ["Ask **in private,** without judgment", "Act on the answer: **social work,** food programs, income supports", "Ask about **traditional foods** and whether family can bring them in"] }], dot: true },
    { box: "teach", h: "Words to use", b: "“Are there times when you run out of food or money for food?”" }], src: "Sources: Fafard St-Germain et al. (2025) and PROOF (2024), for rates.",
    n: `In northern and remote communities, high food costs and climate-related changes to harvesting weaken access to both store-bought and traditional foods. The national surveys leave out people living on First Nations reserves and in some remote northern communities, so the situation for Indigenous communities is likely even worse. Involve Indigenous patient navigators where available. Canada's food guide notes that culture and food traditions can be part of healthy eating (Health Canada, 2019).

Plan for discharge from day one: food access, cooking ability and finances. Social risks such as living alone will not resolve at discharge unless the plan addresses them.

Unintended weight loss in an older adult is not "just aging": report it. A child crossing growth percentiles downward needs assessment.` });
  S({ k: "24.2 Nausea and vomiting", t: "Look at it, count the losses, match the drug", max: 20, body: [
    { table: [["Antiemetic", "Check or hold", "Take care"], ["**ondansetron** [5-HT3 receptor antagonist antiemetic]", "**Long QTc: hold, notify.** Correct low potassium and magnesium before IV doses", "Age 75 and over: first IV dose **no more than 8 mg**"], ["**metoclopramide** [dopamine antagonist prokinetic]", "Involuntary movements: **hold, notify**", "**Not** in suspected bowel obstruction, perforation or GI bleed"], ["**dimenhydrinate** [antihistamine antiemetic]", "Sedation, confusion, urinary retention", "Poor choice for **frail older adults**"]], w: [3.8, 4.2, 4], less: 0 },
    { box: "key", h: "Prolonged vomiting or gastric suction", b: "Loses acid, chloride and potassium: **metabolic alkalosis with low chloride and low potassium**" }], src: "From Table 24.5 of the chapter. On ondansetron: GlaxoSmithKline Inc. (2014).",
    n: `Inspect the vomitus. Undigested food hours after eating suggests gastric outlet obstruction or achalasia. Coffee-ground material is blood altered by acid. Bright red blood signals active upper GI bleeding. Feculent vomitus points to a lower bowel obstruction.

Ondansetron: also hold and notify if the client takes other drugs that prolong the QT interval. In adults older than 65, every IV dose is diluted in 50–100 mL and infused over at least 15 minutes, and the first IV dose must not exceed 16 mg, or 8 mg at age 75 and older. Prochlorperazine [phenothiazine antiemetic]: use with caution in older adults with dementia and in Parkinson disease; monitor for sedation, hypotension and extrapyramidal effects.

Volume loss activates aldosterone, so the kidneys excrete potassium and more hydrogen, which keeps the alkalosis going.

Metoclopramide: watch for restlessness (akathisia), dystonia and drowsiness; the risk of tardive dyskinesia rises with longer use. It can worsen Parkinson disease, so it is given cautiously, if at all, to a client who has it.

Domperidone [peripheral dopamine antagonist prokinetic]: before giving, check for a prolonged QTc, heart disease such as heart failure, low potassium or magnesium, and other QT-prolonging drugs. Hold and notify if any is present. It is not given in suspected GI bleeding, obstruction or perforation. The maximum is 10 mg three times a day, for the shortest time.

Before this slide, ask chapter question 13.` });
  S({ k: "24.2 The mouth", t: "A painful mouth is a fast route to poor intake", split: .56, max: 21, left: [
    { ul: ["**Thrush:** creamy white plaques that **wipe off** to a raw red base", "**Higher risk:** antibiotics, inhaled corticosteroids, weak immunity, diabetes, dentures", "**Painful swallowing** suggests spread to the esophagus"] },
    { box: "teach", h: "Care", b: "Soft toothbrush **twice daily,** clean dentures, **rinse after inhaled corticosteroids**. Soft, cool, non-acidic foods; pain relief before meals." }], right: [{ fig: "f3" }], src: "From section 24.2 of the chapter.",
    n: `Treatment: nystatin [polyene antifungal] suspension, swished and swallowed, with fluconazole [azole antifungal] for more extensive or esophageal disease. Spread into the esophagus suggests significant immunosuppression.

Oral mucositis from chemotherapy or head and neck radiation causes painful ulcers that can make eating and drinking impossible.` });
  S({ k: "24.2 Dysphagia", t: "Trouble starting the swallow, or food that sticks", max: 21, body: [
    { cards: [{ h: "Mouth and throat", c: "accent2", b: ["**Coughs, chokes,** wet or gurgly voice", "Pockets food, drools", "**Some aspirate with no cough at all**", "Think stroke, Parkinson disease, dementia"] }, { h: "Esophagus", c: "accent3", b: ["Food **sticks in the chest**", "**Solids, getting worse:** narrowing or cancer", "**Solids and liquids from the start:** a motility disorder such as achalasia"] }], dot: true },
    { box: "safety", h: "New neurological deficit or less alert", b: "**Swallow screen before anything by mouth.** Failed: **NPO, including oral medications,** until the speech-language pathologist's full assessment." }], src: "Source: Heart and Stroke Foundation of Canada (2025), for screening.",
    n: `The screen is done by a trained professional with a valid tool, before medications, food or liquid. Recurrent pneumonia can be the first sign of silent aspiration.

Achalasia: the lower esophageal sphincter fails to relax and peristalsis is lost. Food pools above it. Clients regurgitate undigested food that is not sour and may cough at night. Treatment opens the sphincter: balloon dilation, myotomy or botulinum toxin [acetylcholine release inhibitor] injection.

After dilation or myotomy, report immediately: new or worsening chest pain, fever, tachycardia, crepitus in the neck or chest, or shortness of breath. These suggest perforation. The client stays NPO until the team confirms it is safe to start fluids.

Before this slide, ask chapter questions 14 and 15.` });
  S({ k: "24.2 Clinical safety", t: "“Just a sip of water with your pills”", max: 22, body: [
    { steps: ["**Screen passed?** Orders match the speech-language plan?", "Sit **fully upright**", "**One pill at a time,** in puree if ordered", "**Ask the pharmacist before crushing.** Never crush enteric-coated or extended-release", "**Watch** for cough, voice change, falling SpO₂"] },
    { box: "safety", b: "Pills given to a client with an **unscreened or failed** swallow: one of the most common routes to **aspiration in hospital**" }], src: "From the Clinical Safety box in section 24.2. On oral hygiene: Heart and Stroke Foundation of Canada (2025).",
    n: `Watch during and after the meal. Mouth care at least twice daily reduces the bacteria in anything that is aspirated.

For a client who has failed the screen, notify the prescriber and ask for a speech-language pathology assessment and another route for essential medications.` });

  d.part("Reflux and ulcers");
  S({ k: "24.3 GERD", t: "The barrier opens at the wrong time", split: .58, max: 21, left: [
    { ul: ["**Heartburn** after meals or lying down; sour fluid in the mouth", "Chronic **cough, hoarseness,** wheeze", "Worse with obesity, smoking, alcohol, **large, fatty or late meals**", "Also calcium channel blockers, nitrates, NSAIDs"] },
    { box: "safety", h: "New chest pain", b: "**Possibly cardiac first:** get an ECG, notify the prescriber. Never blame reflux without a cardiac assessment." }], right: [{ fig: "f4" }], src: "From section 24.3 of the chapter.",
    n: `The lower esophageal sphincter and the diaphragm form the antireflux barrier. Most often the sphincter relaxes briefly after a meal stretches the stomach. Acid contact lasts longer with weak peristalsis, less saliva and lying flat. Injury heals by scarring, which can narrow the esophagus, or by a change to acid-resistant cells: Barrett esophagus.

Anticholinergics, benzodiazepines, bisphosphonates, potassium tablets and pregnancy also add to risk.

Assess aspiration risk with regurgitation, especially at night.` });
  S({ k: "24.3 Alarm features", t: "Investigate, do not just try more antacid", max: 22, body: [
    { cards: [{ h: "Alarm features", c: "accent2", b: ["**Trouble or pain swallowing**", "**Weight loss** without a reason, no appetite", "**Anemia or GI bleeding**", "**Recurrent vomiting**"] }, { h: "New dyspepsia", c: "accent3", b: ["**60 and over:** endoscopy suggested", "**Under 60, no alarm features:** H. pylori breath or stool test, treat if positive"] }], dot: true },
    { box: "safety", h: "After endoscopy", b: "**NPO until the gag reflex returns.** Report chest pain, fever, crepitus or bleeding." }], src: "Sources: Groulx et al. (2020), for alarm features; Moayyedi et al. (2017), for dyspepsia.",
    n: `Endoscopy here means esophagogastroduodenoscopy, EGD. NPO beforehand as ordered; monitor sedation and vital signs.

After a barium swallow, encourage fluids and watch for constipation.

Then try chapter question 17, RN level: a 64-year-old with early fullness, weight loss and anemia. Early fullness is a sign of gastric cancer and is reported in the same way as the alarm features.` });
  S({ k: "24.3 Treatment and teaching", t: "Morning pill, smaller meals, bed raised", max: 21, body: [
    { cards: [{ h: "Pantoprazole", c: "accent5", b: ["**In the morning,** before, with or after breakfast. **Swallow whole**", "Long term: low B12 and magnesium, **C. difficile**", "Ask at each encounter: **still needed?**"] }, { h: "Living with reflux", c: "accent3", b: ["Finish eating **2 to 3 hours** before lying down", "**Blocks or a wedge,** not extra pillows", "Quit smoking; lose excess weight"] }], dot: true },
    { box: "teach", h: "Call 911", b: "**Chest pain,** especially if it spreads to the arm, jaw or back, or comes with shortness of breath or sweating" }], src: "Sources: Takeda Canada Inc. (2026), for timing; Farrell et al. (2017), for long-term use.",
    n: `Pantoprazole [proton pump inhibitor]. For proton pump inhibitors as a class, guidelines advise taking the dose 30 to 60 minutes before the first meal of the day; check this timing when symptoms persist on treatment. Get help right away if food gets stuck, swallowing hurts, weight drops without trying, there is vomiting of blood or coffee grounds, or stools turn black.

Deprescribing is recommended for adults who completed at least four weeks of treatment for heartburn or mild to moderate GERD and whose symptoms are controlled. It does not apply to Barrett esophagus, severe esophagitis or a history of bleeding ulcer.

Calcium carbonate [antacid]: separate from other medicines by about two hours. Famotidine [H2 receptor antagonist]: monitor for confusion in older adults and in kidney impairment.

After fundoplication: soft diet slowly, small bites, and report retching, because vomiting can disrupt the wrap.

Before this slide, ask chapter question 16.` });
  S({ k: "24.3 Hiatal hernia and Barrett esophagus", t: "Two reasons reflux needs a closer look", split: .58, max: 20, left: [
    { cards: [{ h: "Hiatal hernia", c: "accent3", b: ["**Sliding:** far more common, adds to reflux", "**Paraesophageal:** can twist and strangulate"] }, { h: "Barrett esophagus", c: "accent4", b: ["Lining changes; can progress to **cancer**", "**Stay on acid suppression;** regular endoscopy"] }], cols: 1, dot: true },
    { box: "safety", h: "Surgical emergency", b: "**Sudden severe chest or epigastric pain, retching with nothing coming up,** a nasogastric tube that will not pass" }], right: [{ fig: "f5" }], src: "From section 24.3 of the chapter. On cancer risk: Groulx et al. (2020).",
    n: `Panel A is normal; B is an early stage.

Barrett esophagus is confirmed on biopsy. The gastroenterologist sets the surveillance intervals. GERD is associated with a five- to sevenfold higher likelihood of esophageal adenocarcinoma.

Even so, the Canadian Task Force on Preventive Health Care recommends not screening adults with chronic GERD for this cancer, because screening has not been shown to improve survival. That does not apply to people with alarm symptoms.` });
  S({ k: "24.4 Peptic ulcer disease", t: "Two main causes: H. pylori and NSAIDs", split: .54, max: 21, left: [
    { cards: [{ h: "H. pylori", c: "accent4", b: ["Swims through the mucus, makes its own **shield from acid**", "**Inflames** the lining; also the major cause of stomach cancer"] }, { h: "NSAIDs and ASA", c: "accent2", b: ["Block **protective prostaglandins,** by any route", "Often **painless:** first sign may be a bleed"] }], cols: 1, dot: true },
    { box: "key", b: "**Ask about over-the-counter pain relievers.** Clients often do not count them as medications." }], right: [{ fig: "f8" }], src: "From section 24.4 of the chapter.",
    n: `The stomach defends itself with mucus and bicarbonate, tight junctions, rich blood flow and prostaglandins. An ulcer forms when acid, pepsin, H. pylori, alcohol or NSAIDs outweigh those defences.

NSAIDs still cause ulcers when enteric-coated, rectal or IV, because the effect is systemic. ASA also blocks platelets permanently.

Risk rises with age, a previous ulcer or bleed, high doses, and combining NSAIDs with anticoagulants, antiplatelets, corticosteroids or selective serotonin reuptake inhibitors. Smoking and heavy alcohol use add to it.

Gastritis is inflammation of the lining. Autoimmune gastritis destroys the cells that make intrinsic factor, so vitamin B12 falls: pernicious anemia.` });
  S({ k: "24.4 What you will see", t: "Pain patterns help, but do not rely on them", split: .6, max: 20, left: [
    { table: [["Complication", "What you will see"], ["**Bleeding,** the most common", "Black stool or bloody vomit, dizzy, fast heart rate, low BP"], ["**Perforation**", "**Sudden severe pain, rigid abdomen,** shallow breathing, then fever and shock"], ["**Outlet obstruction**", "Early fullness, vomiting food hours after meals"], ["**Penetration**", "Constant pain that spreads to the back"]], w: [3.6, 6.4], less: 0 },
    { box: "safety", h: "Perforation", b: "**Call immediately. NPO.** Expect fluids, antibiotics, surgery. Steroids and older age **can hide the signs**." }], right: [{ fig: "f7" }], src: "From Table 24.9 and section 24.5 of the chapter.",
    n: `Duodenal ulcer pain often comes two to three hours after meals or at night and eases with food. Gastric ulcer pain may worsen with eating. Many clients, especially older adults and those on NSAIDs, have no pain until a complication occurs.

Perforation: pain spreads across the abdomen, sometimes to the shoulder. The client lies still, bowel sounds disappear, and peritonitis can lead to septic shock within hours. An upright chest X-ray or CT shows free air. A nasogastric tube is inserted as ordered; give analgesia.

Gastric ulcers are biopsied, because a cancer can look like an ulcer.

RN level: chapter question 27, Pavel Novak.` });
  S({ k: "24.4 Treating H. pylori", t: "Every dose, for the full 14 days", max: 20, body: [
    { table: [["In the regimen", "Teach and check"], ["**pantoprazole** [proton pump inhibitor]", "Morning, and evening too if ordered twice daily; swallow whole"], ["**bismuth subsalicylate** [bismuth compound]", "**Black stool and tongue are expected.** Ask about ASA allergy, anticoagulants"], ["**metronidazole** [nitroimidazole antibiotic]", "**No alcohol** during treatment and for a few days after"], ["**tetracycline** [tetracycline antibiotic]", "Full glass of water, upright. **Not in pregnancy.** Apart from dairy, antacids, iron, calcium"]], w: [4.6, 7.4], less: 0 },
    { box: "safety", h: "Black, sticky and tarry, with dizziness or weakness", b: "That may be **bleeding:** get help right away." }], src: "Sources: Fallone et al. (2016), for 14 days; Takeda Canada Inc. (2026), for pantoprazole.",
    n: `This is bismuth quadruple therapy. The other first-line choice is a proton pump inhibitor with amoxicillin [aminopenicillin antibiotic], metronidazole and clarithromycin [macrolide antibiotic]: confirm penicillin allergy status; review clarithromycin for interactions and QT-prolonging drugs. Amoxicillin: report watery diarrhea, which could be C. difficile.

A breath or stool test afterwards, at least four weeks after treatment ends, confirms that the germ is gone. Proton pump inhibitors, antibiotics and bismuth can cause false-negative results, so they are held first for the period the lab or prescriber specifies.

Avoid ibuprofen, naproxen and ASA unless the health care provider says they are needed. Acetaminophen is usually a safer choice. Misoprostol [prostaglandin E1 analogue] must not be used in pregnancy.

Get urgent help for vomiting blood or coffee-ground material, black tarry stools, fainting, or sudden severe abdominal pain.

Then try the calculation, chapter question 19: 112 tablets.` });
  S({ k: "24.4 Equity and cultural safety", t: "“People say we get it because we're not clean”", max: 22, body: [
    { stat: "66% vs 22%", b: "H. pylori in Indigenous and non-Indigenous participants, **western Canadian Arctic** community projects" },
    { box: "ask", b: "Mary, 52, lives in a small Arctic community and has just tested positive. “Half my family has had this,” she adds. What do you say?" }], src: "Source: Fagan-Garcia et al. (2019).",
    n: `Points to listen for (chapter question 18): this germ is common and treatable, and it is not about being clean. Then plan the 14 days together: pharmacy access, cost, travel, and the follow-up test. Avoid a lecture on hygiene, handing over the prescription without answering the concern, or saying treatment may not help.

After the discussion: the pattern reflects social and economic conditions, including the health effects of colonial policies, not individual behaviour.

Nurses do not act on stereotypes or assumptions, and they listen to each client's lived experience (College of Nurses of Ontario, 2026a). The research was community-driven, answering questions that residents themselves raised.` });

  d.part("Upper GI bleeding");
  S({ k: "24.5 Upper GI bleeding", t: "The trend tells you before the blood does", max: 21, body: [
    { cards: [{ h: "Early signs", c: "accent4", b: ["**Heart rate up, BP drifting down**", "**Dizzy,** pale, cool, clammy", "**Black, tarry stool**"] }, { h: "What can fool you", c: "accent3", b: ["The **first hemoglobin** may look near normal", "**Beta-blockers and older age** can hide a fast heart rate", "Young clients can hold their BP"] }], dot: true },
    { box: "safety", h: "Call the provider now; rapid response per agency criteria", b: "Ongoing **bloody vomit or stool,** falling BP or rising heart rate, **new confusion or agitation,** fainting, chest pain, **low urine output,** a hemoglobin drop, **sudden severe pain with rigidity**" }], src: "From section 24.5 of the chapter.",
    n: `Peptic ulcer is the most common cause. Others: erosive esophagitis or gastritis, a Mallory–Weiss tear, cancer, varices. Bright red or maroon blood per rectum can also come from a very brisk upper bleed.

Whole blood is lost, so the concentration does not change at first. It falls over hours as fluid moves in.

Going Deeper, RN required and PN optional: shock index is heart rate divided by systolic pressure. As heart rate rises from 88 to 118 and systolic pressure falls from 128 to 102, it climbs from 0.69 to 1.16. The rising trend shows that compensation is being used up.

Inspect emesis and stool yourself. On dark skin, look for pallor in the conjunctivae, the inside of the lips and mouth, the nail beds and the palms. Measure orthostatic vital signs only if the client is stable and it is safe.` });
  S({ dark: true, k: "Gordon Lavoie · one hour after admission", t: "“I feel like I'm going to pass out”", max: 21, body: [
    { vit: [["Heart rate", "122", "was 108", "bad"], ["Blood pressure", "96/58", "was 112/68", "bad"], ["Hemoglobin", "84", "was 98", "bad"], ["Lactate", "3.1", "0.5–2.5", "bad"], ["Urine", "20 mL", "past hour", "bad"], ["SpO₂", "94%", "room air", "bad"]] },
    { p: "He vomits about **300 mL of coffee-ground material streaked with bright red blood**. He is restless; his skin is cool and clammy. Then he retches again and is **drowsier than 15 minutes ago**. One 20-gauge IV." },
    { box: "ask", b: "What is the most urgent problem? What do you do **first,** and what comes next?" }],
    n: `Answers, RN level (chapter questions 5 and 7): the overall problem is hypovolemic shock with poor tissue perfusion. The moment he is vomiting and becoming drowsy, his airway comes first: turn him onto his side, suction ready. Then circulation: a second large-bore IV, the ordered crystalloid, group and screen and crossmatch.

Anticipate (chapter question 6): NPO for endoscopy. No ibuprofen, no metoclopramide, no oral fluids.

Restlessness here is reduced blood flow to the brain, not anxiety. The RN has assumed his care. His daughter is at the bedside and frightened: explain what is happening once his airway is safe.` });
  S({ k: "24.5 Priorities in order", t: "Airway, circulation, then find the source", max: 21, body: [
    { steps: ["**Airway:** upright or side-lying, suction at the bedside", "**Circulation:** two large-bore IVs, fluid and blood products as ordered", "**Watch:** vital signs, alertness, urine, losses, hemoglobin", "**Prepare for endoscopy:** NPO, consent, safe sedation", "**Medications:** hold blood thinners and NSAIDs as ordered; explain and support"] },
    { box: "key", b: "Bleeding not from varices: endoscopy is suggested **within 24 hours**. Transfusion threshold: hemoglobin **below 80 g/L,** **higher with cardiovascular disease**." }], src: "Source: Barkun et al. (2019), for endoscopy and transfusion.",
    n: `Losses means emesis and stool. Blood thinners here means anticoagulants and antiplatelets. Explain what is happening and support the family.

Protect the airway when a client is vomiting blood with a reduced level of consciousness: side-lying, suction, call for help. Blood in the airway can kill faster than blood loss. Give oxygen if hypoxemic.

These are for nonvariceal bleeding. After successful endoscopic treatment of a high-risk ulcer: high-dose proton pump inhibitor for three days, usually an 80 mg IV bolus then an infusion of 8 mg/h; then by mouth twice daily until day 14, then once daily. Rebleeding is most likely in the first days.

Confirm consent for blood products. Send the group and screen early.

RN calculation, chapter question 30: 8 mg/h from 80 mg in 100 mL is 10 mL/h.` });
  S({ k: "24.5 Variceal bleeding", t: "Swollen veins that can bleed torrentially", split: .54, max: 21, left: [
    { ul: ["Usually from **cirrhosis** and portal hypertension", "**A medical emergency**"] },
    { box: "safety", h: "Every nurse", b: "**Recognize it, call for help at once, protect the airway.** Anticipate blood products, a **vasoactive drug, antibiotics** and **urgent endoscopy** as ordered." }], right: [{ fig: "f9" }], src: "From section 24.5 of the chapter.",
    n: `Portal hypertension is covered in Chapter 26.

Advanced, optional for PN students (Gralnek et al., 2022): a vasoactive drug such as octreotide [somatostatin analogue] from presentation for up to five days; ceftriaxone [third-generation cephalosporin] for up to seven days in advanced chronic liver disease; endoscopy within 12 hours once resuscitated, with band ligation. Transfuse at a hemoglobin of 70 g/L or below, with a target of 70 to 90 g/L. Over-transfusion raises portal pressure and can restart bleeding.

RN level: chapter question 31.` });
  S({ dark: true, k: "Gordon Lavoie · that afternoon", t: "Is he getting better?", max: 21, body: [
    { table: [["", "14:30", "15:00", "15:30"], ["Heart rate", "124", "112", "104"], ["Blood pressure", "94/56", "104/62", "112/66"], ["Alertness", "Drowsy, rouses to voice", "Rouses easily, oriented", "Alert and oriented"], ["Urine, past hour", "20 mL", "", "45 mL"], ["Hemoglobin", "", "", "**76 g/L**"]], w: [2.6, 3.4, 3.4, 3], less: 0 },
    { box: "ask", b: "What has improved? What still worries you? How would you explain the hemoglobin?" }],
    n: `Answers (chapter question 8, RN): perfusion is improving, but the bleeding source has not been treated and hemoglobin is still falling, so close watching continues. Hemoglobin keeps falling for hours after a bleed as fluid moves into the vessels. It was 84 before that. A hemoglobin of 76 g/L is a further drop and is below the 80 g/L transfusion threshold: the provider orders two units of red blood cells.

His breathing rate went from 24 to 18 and SpO₂ from 94 to 97%. He has not vomited since 14:30.

What happened next: endoscopy found a duodenal ulcer with a visible vessel, treated with clips and heat. Biopsies were positive for H. pylori. By day 4, after the two units of red blood cells given on the day of admission, his hemoglobin was 92 and stable for 24 hours, and he was eating a regular diet.` });
  S({ k: "24.5 Scope in practice", t: "The match can change hour by hour", max: 21, body: [
    { table: [["Client", "Typical assignment"], ["**Day 3** after successful endoscopy, stable, eating, on oral medication", "**RPN,** independently"], ["**First 24 hours** after endoscopic therapy, IV proton pump inhibitor infusion", "**RN,** or RPN with ready RN consultation, clear parameters and agency policy"], ["**Active bleeding,** low BP, several units of blood, less alert", "**RN**"]], w: [6.6, 5.4], less: 0 },
    { box: "scope", h: "RPNs consult for", b: "**New bloody or coffee-ground vomit, black or bloody stool;** rising heart rate or falling BP; dizziness or fainting; **any drop in hemoglobin;** new confusion; low urine output; chest pain, shortness of breath; **severe or rigid abdomen**" }], src: "From Table 24.13 and the Scope in Practice box. See also College of Nurses of Ontario (2026b).",
    n: `Each nurse confirms their authority, their competence and a practice context that supports the activity. The nurse's competence also decides the middle row.

Consultation means sharing findings promptly with the RN and the most responsible provider, and transferring care when the client's needs exceed the RPN's competence. RNs and RPNs both remain accountable for their own decisions (College of Nurses of Ontario, 2019, 2023). Abdominal pain that is sudden, severe or comes with rigidity is a trigger.

Before this slide, ask chapter question 10: Mr. Lavoie on day 4.` });
  S({ k: "24.5 Practice story · SBAR", t: "The quiet bleed at 03:00", max: 20, big: true, body: [
    { table: [["SBAR", "What the RPN said to the hospitalist"], ["Situation", "“I'm calling about Mr. D. in bed 12, 74 years old, admitted for pneumonia. He has a large black, tarry stool and feels lightheaded. Heart rate 112, BP 104/62, both changed significantly since 2200.”"], ["Background", "“He takes apixaban for atrial fibrillation and was taking naproxen at home. His hemoglobin was 128 g/L on admission yesterday.”"], ["Assessment", "“I think he may have an upper GI bleed. He is alert, his skin is cool, he has one 20-gauge IV …”"], ["Recommendation", "“Can you come and assess him? Can I send a CBC, group and screen, INR and urea now, start a second large-bore IV, and hold his apixaban? Should he be NPO?”"]], w: [2.6, 9.2], less: 0 },
    { box: "ask", b: "He never vomited blood. What would change if his heart rate had stayed at 80 because he took a beta-blocker?" }], src: "From the Practice Story in section 24.5.",
    n: `He rang to use the commode and said he felt "woozy." The RPN helped him back to bed and got the RN, Priya, right away. At 22:00 his heart rate was in the 80s and his BP 130/70. Priya took over his care once he became unstable. He had a bleeding duodenal ulcer.

Points to listen for: a beta-blocker can hide the warning sign you usually rely on, so act on the black stool, the dizziness and the falling pressure.` });

  d.part("Cancer, surgery and feeding");
  S({ k: "24.6 Esophageal and gastric cancer", t: "Quiet at first, so act on the alarm features", max: 21, body: [
    { cards: [{ h: "Esophagus", c: "accent4", b: ["Trouble swallowing that **progresses:** solids, then soft foods and liquids", "Risks: **Barrett,** reflux, smoking, **heavy alcohol use**"] }, { h: "Stomach", c: "accent3", b: ["Early fullness, weight loss, **iron deficiency anemia**", "Main risk: **chronic H. pylori**"] }], dot: true },
    { box: "safety", h: "After esophagectomy: fever, fast heart rate, new atrial fibrillation, cloudy chest drainage", b: "Suspect a **leak at the join**. **NPO, head up, do not touch the nasogastric tube, notify the surgical team urgently**." }], src: "From section 24.6 of the chapter. On adenocarcinoma risks: Groulx et al. (2020).",
    n: `Hoarseness or coughing while eating suggests local spread. Refer to the dietitian early: nutrition before treatment affects tolerance and recovery.

The safety box comes from the Clinical Judgment box: a 66-year-old, day 4, temperature 38.4, heart rate 118, up from 90, with increased chest pain. Head of the bed at least 30 to 45 degrees. The nasogastric tube crosses a fresh join, so do not manipulate or reinsert it. Obtain blood cultures, lactate and CBC as ordered. Pneumonia is the other leading possibility.

When cure is not possible, care focuses on relieving dysphagia, nutrition and palliative care.` });
  S({ k: "24.6 After gastrectomy", t: "No reservoir, no brake: dumping syndrome", split: .6, max: 20, left: [
    { table: [["", "Early", "Late"], ["When", "**Within 1 hour** of a meal", "**1 to 3 hours** after"], ["Why", "Fluid pulled into the bowel", "**Low glucose** after an insulin surge"], ["See", "Cramps, diarrhea, **flushing, palpitations**", "**Sweaty, shaky, hungry,** confused"]], w: [1.4, 4.2, 4.2], less: 0 },
    { box: "teach", h: "Teach", b: "**Six or more small meals. Drinks between meals,** not with them. Protein and higher-fibre foods; limit sweets and juice. After **total** gastrectomy: **vitamin B12 for life**." }], right: [{ fig: "f10" }], src: "From section 24.6 of the chapter. On dumping: Scarpellini et al. (2020).",
    n: `Late dumping with a glucose below 3.9 mmol/L, if the client can swallow safely: 15 g of fast-acting carbohydrate, preferably glucose tablets, recheck in 15 minutes, and 15 g more if still below 3.9. If the next meal is more than one hour away, a snack with carbohydrate and protein follows (Lega et al., 2023). A client who takes acarbose must use glucose (dextrose), not sucrose (table sugar), because acarbose blocks the breakdown of sucrose. Lying down for a short time after meals can ease early dumping.

B12 deficiency: anemia with large red cells, a smooth sore tongue, and numbness or tingling in the hands and feet. Iron and calcium deficiency follow procedures that bypass the duodenum.

Early risks: bleeding, anastomotic leak (fever, fast heart rate, abdominal pain, change in drain output), pneumonia, venous thromboembolism.

Call the surgical team for fever, worsening abdominal pain, vomiting, trouble swallowing or black stools.

Before this slide, ask chapter questions 25 and 29.` });
  S({ k: "24.7 Obesity care", t: "A chronic disease, not a matter of willpower", max: 22, body: [
    { cards: [{ h: "Know", c: "accent3", b: ["Genes, appetite hormones, environment", "The body **defends its weight** after dieting", "**Weight bias worsens health** on its own"] }, { h: "Do", c: "accent5", b: ["**Ask permission** before discussing weight", "Say “**a person living with obesity**”", "Have the **right-size equipment** ready", "Do **not** blame every symptom on weight"] }], dot: true }], src: "Source: Wharton et al. (2020). On equipment and language: section 24.7.",
    n: `The guideline asks health professionals to recognize their own bias first and to move beyond "eat less, move more." BMI does not show who has complications. Success is measured by the outcomes that matter to the client.

Semaglutide [GLP-1 receptor agonist] slows stomach emptying, so a client may still have a full stomach after the usual fasting period. Before any procedure with sedation or anesthesia, ask whether the client takes one of these drugs, including a weekly injection, and make sure the anesthesia provider or proceduralist knows. Tirzepatide [GIP and GLP-1 receptor agonist] is also approved in Canada for obesity. Nausea, vomiting and constipation are common.

Nurses do not act on stereotypes or assumptions (College of Nurses of Ontario, 2026a).

Before this slide, ask chapter question 33.

Activity, two minutes in pairs: practise asking permission to talk about weight.` });
  S({ k: "24.7 After bariatric surgery", t: "Small meals, steady sips, supplements for life", split: .58, max: 20, left: [
    { ul: ["**Sleep apnea:** own CPAP, continuous SpO₂, opioids with caution", "**Walk early;** compression and clot prevention as ordered", "**Staged diet,** protein first, sip all day but **not with meals**", "**Vitamins and minerals for life**", "Gastric bypass: **avoid NSAIDs,** and ASA unless the bariatric team approves"] },
    { box: "teach", h: "Go to emergency for", b: "**Racing heart, fever, worsening belly or left shoulder pain,** repeated vomiting, cannot keep fluids down, black stools, **calf pain or swelling**" }], right: [{ fig: "f12" }], src: "From section 24.7 of the chapter. On lifelong follow-up: Shiau and Biertho (2020).",
    n: `The figure shows Roux-en-Y gastric bypass: a small pouch joined to the jejunum. A sleeve gastrectomy leaves a narrow tube and keeps the pylorus; it can worsen or cause GERD.

Position semi-upright. Review every medication: liquid or chewable forms may be needed at first, and extended-release products may absorb unpredictably. NSAIDs can cause ulcers at the join.

Dehydration is one of the most common reasons people come back to hospital. Iron, calcium, vitamin D and B12 deficiencies are common after bypass. Blood work is done at set intervals.

Then try chapter question 35, RN level.` });
  d.q("q27", { k: "Check your understanding", t: "What do you think is happening?", why: [["B", "Lasting fast heart rate, fever, fast breathing, left shoulder pain and unease can be the **earliest signs of a leak**"], ["Not A", "Port-site pain does not explain a **sustained** fast heart rate and fever"], ["Not C", "Calling it anxiety risks **missing a leak**"], ["Not D", "Dumping is linked to **meals** and does not cause fever"]],
    n: `Give students 30 seconds alone, then compare with a neighbour.`,
    na: `Abdominal examination is less reliable in clients with obesity, so report these cues promptly to the surgical team. "A bad feeling" is a cue: a sense of unease belongs on the list.` });
  S({ k: "24.8 Enteral feeding", t: "If the gut works, use it, and check the tube", split: .58, max: 20, left: [
    { ul: ["**First use** of a blindly placed tube: **X-ray**", "**Then,** before each feed or medication: **external length, pH, look of the aspirate**", "**Never by listening** for injected air", "Head of the bed **30–45 degrees** unless contraindicated", "**Trace every line** to its source"] },
    { box: "safety", h: "Coughing or falling SpO₂ during a feed", b: "**Stop the feed. Sit up. Suction if needed, assess breathing.** Notify; **recheck the tube** before restarting." }], right: [{ fig: "f13" }], src: "Source: Boullata et al. (2017), for tube checks and position.",
    n: `Acid-suppressing drugs and continuous feeding can raise gastric pH, so interpret with care. Get an abdominal X-ray when bedside checks are not confirmatory. If breathing worsens or SpO₂ does not recover, call the rapid response team at once.

Medications: never crush enteric-coated or extended-release products, and check with the pharmacist before crushing anything. Liquid forms when available, each one separately, flush before, between and after per policy, never into the formula. Use enteral syringes and connectors.

Flush with at least 30 mL of water before and after each intermittent feed, and every four hours during a continuous feed. Blocked tube: warm water and gentle pressure, never a stylet. Distension or vomiting: hold the feed, assess, notify. Diarrhea: review medications before blaming the formula.

A jejunostomy tube that falls out is never replaced blindly: cover the site and notify the surgeon. A PEG tube is for long-term feeding: daily site care. If it falls out, cover the site and notify the prescriber at once. In the first four weeks this is an emergency: do not try to put a tube back in. After four weeks a replacement is placed quickly, as ordered, before the tract closes.

Before this slide, ask chapter questions 28 and 34.` });
  S({ k: "24.8 Parenteral nutrition", t: "Never stop it suddenly, never run it faster", split: .6, max: 21, left: [
    { ul: ["For a gut that **cannot be used** or cannot absorb enough", "**Dedicated lumen,** strict aseptic technique, pump", "**Nothing added** to the bag or the line", "Glucose, daily weight, intake and output, blood work"] },
    { box: "safety", h: "The bag runs out", b: "Risk: **rebound low glucose**. Follow the agency protocol, usually a **dextrose infusion** such as 10%, and **check glucose**. **Never speed up the next bag** to catch up." }], right: [{ fig: "f15" }], src: "From section 24.8 of the chapter.",
    n: `Most agencies treat parenteral nutrition as a high-alert medication. It is hypertonic, so most is given through a central venous catheter or PICC. Use the in-line filter that agency policy requires.

Risks: central line bloodstream infection, high and low glucose, refeeding syndrome, fluid overload, electrolyte imbalance, liver problems with long-term use.

RN level: before this slide, ask chapter question 36.` });
  S({ dark: true, k: "Lillian Okafor · Case 2, day 2 of tube feeds", t: "“Hard to take a deep breath”", max: 21, body: [
    { table: [["", "Before feeds", "Day 1", "Day 2"], ["Phosphate (1.0–1.5)", "1.04", "0.78", "**0.52**"], ["Potassium (3.5–5.1)", "3.6", "3.4", "**3.1**"], ["Magnesium (0.65–1.05)", "0.74", "0.68", "**0.61**"]], w: [4, 2.6, 2.6, 2.6], less: 0 },
    { p: "Lillian, 61, had a total gastrectomy. She lost **12 kg in three months** and took only sips for 10 days before admission. Now she is **weak,** RR 26 and shallow, HR 104, SpO₂ 93%." },
    { box: "ask", b: "What has feeding done to her electrolytes? What do you do first?" }],
    n: `Her glucose rose from 6.1 to 11.8, high. The feed was advanced on schedule on Day 1, although her potassium and phosphate had fallen that morning. That was the first warning: a 25% fall in phosphate with a low potassium already met the definition of moderate refeeding syndrome and should have been reported before the feed was advanced. Electrolytes are checked every 12 hours; the table shows the morning results.

Answers, RN level (chapter questions 22 and 23): severe refeeding syndrome. Phosphate has fallen by half, and her breathing muscles are weak. First: notify the prescriber urgently, and expect the feed not to be advanced while IV electrolytes are replaced.

Her risk factors before the first feed: weight loss, little intake for many days, visible temple wasting, although all three electrolytes were in range. Normal values before feeding do not rule out depleted stores.` });
  S({ k: "24.8 Refeeding syndrome", t: "Thiamine first, start low, check often", max: 21, body: [
    { steps: ["**Check** potassium, magnesium and phosphate **before** feeding. Severely low: **correct first**", "**Thiamine 100 mg** before feeding or dextrose, then daily for 5–7 days or longer", "**Start low,** advance by about a third of the goal every 1–2 days", "**High risk:** check the three electrolytes **every 12 hours for 3 days**"] },
    { box: "safety", h: "IV potassium and phosphate", b: "**High-alert. Slowly by pump, never IV push.** Potassium phosphate **contains potassium** and can precipitate calcium." }], src: "Source: da Silva et al. (2020), for the steps. Safety points from Table 24.18.",
    n: `Insulin surges when carbohydrate arrives and drives phosphate, potassium and magnesium into cells. It happens within five days of restarting calories, by mouth, tube or vein.

At risk: severe malnutrition, minimal intake for many days, recent weight loss, low electrolytes, alcohol use disorder, anorexia nervosa, prolonged vomiting or NPO, cancer cachexia.

The starting amount is 100 to 150 g of dextrose, or 10 to 20 kcal/kg, in the first 24 hours. Thiamine given after dextrose can come too late: Wernicke encephalopathy.

Clarify potassium if urine output is low. Hold phosphate and clarify if kidney function is impaired or calcium is low. Magnesium sulfate: loss of reflexes or slowed breathing signals toxicity; use it with caution in kidney impairment. Potassium chloride: use premixed bags and a pump, and monitor potassium, the ECG and urine output.

Before this slide, ask chapter questions 21 and 24.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: in pairs, one student names a client from today; the other says the first thing to check and whom to call. Then swap.

For next time: Case 1 and Case 2 online, and the practice questions for sections 24.1 to 24.8.`);
  d.closing(["Barkun", "Boullata", "College of Nurses of Ontario. (2019)", "College of Nurses of Ontario. (2023)", "College of Nurses of Ontario. (2026b)", "College of Nurses of Ontario. (2025)", "College of Nurses of Ontario. (2026a)", "da Silva", "Eckert", "Fafard", "Fagan", "Fallone", "Farrell", "GlaxoSmithKline", "Gralnek", "Groulx", "Health Canada", "Heart and Stroke", "Laporte", "Lega", "Moayyedi", "PROOF", "Scarpellini", "Shiau", "Takeda", "Wharton"]);
};
