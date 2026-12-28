// Chapter 26. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch26_.*\.pptx$/.test(f));
exports.caps = {
  f1: "The hepatobiliary tree.",
  f2: "The pancreas and duodenum.",
  f3: "A normal liver compared with a cirrhotic liver.",
  f4: "Decompensated cirrhosis at the bedside.",
  f5: "Gallstones removed from a gallbladder.",
  f6: "Structures removed in a Whipple procedure, shaded blue.",
  f7: "Reconstruction after a Whipple procedure." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f3", topics: ["Liver tests, jaundice and acetaminophen", "Viral hepatitis and steatotic liver disease", "Cirrhosis and its emergencies", "Gallstones, pancreatitis and pancreatic cancer"],
    n: `Welcome to Chapter 26. The liver, biliary tree and pancreas work as one system. When one part fails, the effects spread quickly to the others and to the rest of the body.

We follow Michel Tremblay, 61, who has cirrhosis, and Priya Sharma, 52, who has gallstones.

Timing for two hours: liver tests, hepatitis and steatotic liver disease, about 35 minutes; cirrhosis, about 40; gallstones and pancreatitis, about 30; pancreatic cancer and wrap-up, about 15.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Explain how **injury, blockage and portal hypertension** cause what you see", "Compare **hepatitis A, B and C** and protect the liver", "Recognize **red flags in cirrhosis** and check hold limits", "Tell apart the **gallstone conditions**", "Care for clients with **pancreatitis and cancer**", "Tell apart **RPN, RN and UCP** roles; give stigma-free care"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things. You will also escalate with SBAR and teach clients to protect the liver from acetaminophen, alcohol and fat-related injury.

Going Deeper boxes are required for RN students and optional for PN students.` });
  S({ dark: true, k: "Michel Tremblay · Case 1, emergency department", t: "Vomiting coffee-ground material", max: 21, body: [
    { vit: [["Heart rate", "118", "", "bad"], ["Blood pressure", "92/56", "", "bad"], ["Resp. rate", "22"], ["Hemoglobin", "82", "140–180 g/L", "bad"], ["Platelets", "78", "150–400", "bad"], ["INR", "1.7", "0.9–1.1", "bad"]] },
    { p: "Michel, 61, has **alcohol-related cirrhosis** and known **esophageal varices**. He has vomited twice and passed **two black, sticky stools**. He is alert and anxious. He takes spironolactone, furosemide and **nadolol**." },
    { box: "ask", b: "What do you do first? Which of his home medications would worry you right now?" }],
    n: `His last drink was two days ago. SpO₂ 95% on room air, temperature 36.8 °C, weight 78 kg. His abdomen is distended with shifting dullness. Creatinine 98, sodium 131, albumin 27, bilirubin 48. Child-Pugh class B.

Points to listen for (chapter question 1, RN): stay with him and call for help (the RN, the most responsible provider or the rapid response team), raise the head of the bed, have suction ready and confirm two large-bore IVs. Hold the diuretics and the beta-blocker and clarify them with the prescriber. A beta-blocker lowers blood pressure and hides the fast heart rate that warns of shock.

Chapter question 2: with a low platelet count and a high INR, clarify an order for an IM injection.` });
  S({ k: "Introduction", t: "One shared outlet: where is the blockage?", split: .52, max: 21, left: [
    { ul: ["**Cystic duct** blocked: the **gallbladder** is affected", "**Common bile duct** blocked: bile backs up into the **whole liver**", "**Shared outlet** blocked: bile **and pancreatic juice** back up together"] },
    { box: "key", h: "Portal vein", b: "Blood from the gut passes **through the liver first**. When scar stiffens the liver, **pressure backs up**." }], right: [{ fig: "f1" }], src: "From the introduction to the chapter.",
    n: `Portal hypertension explains swollen veins that bleed (varices), an enlarged spleen and fluid in the abdomen (ascites).

When liver cells fail, the liver stops making albumin and clotting factors, clearing ammonia and drugs, and removing bilirubin. You will see edema, bleeding, confusion and jaundice.

The gallbladder squeezes bile out after a fatty meal, which is when gallbladder pain often starts. Pancreatic enzymes stay inactive until they reach the duodenum. In pancreatitis they switch on inside the gland.` });

  d.part("Liver injury and hepatitis");
  S({ k: "26.1 Reading liver tests", t: "Injury, blockage or function?", max: 21, body: [
    { table: [["Question", "Look at", "What it tells you"], ["**Are cells injured?**", "**ALT and AST**", "Rise, often far more than ALP: viral hepatitis, drug injury"], ["**Is bile blocked?**", "**ALP and bilirubin**", "Rise more than ALT and AST: stone, tumour"], ["**Is the liver working?**", "**Albumin, INR**", "Albumin falls over **weeks;** INR rises within **a day or two** of severe injury"]], w: [3.4, 3, 5.6], less: 0 },
    { box: "safety", h: "A rising INR in a client with hepatitis", b: "The liver is **failing: report it**." },
    { box: "key", b: "In advanced cirrhosis, ALT and AST can be **nearly normal**: few healthy cells are left to injure." }], src: "From section 26.1 of the chapter.",
    n: `Enzymes show injury, not function. Function is judged by what the liver makes.

Reference ranges in this chapter: ALT 5 to 35 U/L, AST 7 to 40, ALP 40 to 160, total bilirubin 3 to 22 µmol/L, albumin 35 to 50 g/L, INR 0.9 to 1.1. Always read a result against your own laboratory's range.

Then try chapter question 15.` });
  S({ k: "26.1 Jaundice", t: "Before, in or after the liver", max: 20, body: [
    { table: [["Type", "What goes wrong", "What you will find"], ["**Before the liver**", "Too many red cells break down", "No bilirubin in the urine; stools not pale. ALT, AST, ALP usually normal"], ["**In the liver**", "Damaged cells cannot process bilirubin", "ALT and AST high; urine may be dark"], ["**After the liver**", "**Bile cannot drain**", "**Dark urine, pale stools, itching.** Bilirubin and ALP high"]], w: [2.8, 4.2, 5], less: 0 },
    { box: "safety", h: "Report", b: "**Dark urine with pale stools** needs prompt imaging, **especially painless jaundice in an older adult**." },
    { box: "key", h: "Look in natural light", b: "Check the **sclera and inside the mouth:** skin tone can hide jaundice." }], src: "From Table 26.3 of the chapter.",
    n: `Before the liver: hemolysis. In the liver: hepatitis or cirrhosis. After the liver: a stone in the common bile duct, or cancer in the head of the pancreas.

A long blockage also causes a rising INR, because bile is needed to absorb vitamin K. Look for bruising, use bleeding precautions and report INR trends. Give phytonadione [vitamin K] as prescribed, IV doses slowly, and note whether the INR improves.

Itching: short nails, cool cloths, emollients. Give cholestyramine [bile acid sequestrant] as prescribed, at a different time from other oral medications.

Before this slide, ask chapter question 28.` });
  S({ k: "26.1 Acetaminophen", t: "Count every source before each dose", max: 21, body: [
    { stat: "4000 mg", b: "**Maximum adult dose in 24 hours** on Canadian non-prescription labels" },
    { cards: [{ h: "Before any dose", c: "accent5", b: ["Add up **every active order**", "Add what was taken **at home** in the last 24 hours"] }, { h: "Ask for a lower limit", c: "accent4", b: ["**Chronic liver disease, heavy alcohol use**", "**Low body weight, malnutrition**"] }], dot: true },
    { box: "safety", h: "Reported an overdose, but looks well?", b: "**Immediate assessment. Report at once.** The antidote, **acetylcysteine,** works best when started early." }], src: "Source: Health Canada (2016), for dosing. Other points from section 26.1.",
    n: `Accidental overdose often happens with several products that each contain acetaminophen [non-opioid analgesic and antipyretic]: a combination opioid, a cold remedy and a regular pain reliever. In hospital the same risk arises when an as-needed order and a combination product are both active. Clarify the lower daily limit with the prescriber. For people with cirrhosis the usual limit is 2000 mg in 24 hours.

Acetaminophen is the leading cause of serious liver injury in Canada (Health Canada, 2015). A small part of each dose becomes a toxic by-product that glutathione neutralizes. Fasting, malnutrition and chronic heavy alcohol use lower glutathione.

The first hours can be symptom-free or bring only nausea. Record the product, amount and time taken. Expect a blood level at least 4 hours after the overdose, and acetylcysteine started without waiting for the results; it protects the liver best within 10 hours. Teach clients to read ingredient lists. Children under 12 are dosed by weight, not age, when the weight is known, with the dosing device supplied.

Before this slide, ask chapter question 17.` });
  S({ k: "26.1 Check your understanding", t: "How much acetaminophen in 24 hours?", max: 21, body: [
    { table: [["Time", "Medication", "Given"], ["0200", "oxycodone–acetaminophen 5 mg/325 mg", "2 tablets"], ["0800", "oxycodone–acetaminophen 5 mg/325 mg", "2 tablets"], ["1000", "acetaminophen 500 mg", "2 tablets"], ["1400", "oxycodone–acetaminophen 5 mg/325 mg", "2 tablets"], ["1800", "acetaminophen 500 mg", "2 tablets"]], w: [2, 7, 3], less: 0 },
    { box: "ask", b: "A client, 58, was admitted with cellulitis. Add up the total in milligrams. Can you give another dose of either product?" }], src: "From chapter question 18.",
    n: `Give students two minutes to calculate alone, then compare with a partner.

Answer: 3,950 mg. Combination tablets: 2 × 325 mg × 3 doses = 1,950 mg. Plain tablets: 2 × 500 mg × 2 doses = 2,000 mg. That is only 50 mg below the label maximum, so another dose of either product would exceed it. Clarify the orders with the prescriber.

Common errors: 2,000 mg misses the combination tablets; 2,975 mg counts one combination tablet per dose instead of two.` });
  S({ k: "26.1 Acute liver failure", t: "New confusion with a rising INR", max: 22, body: [
    { cards: [{ h: "What you will see", c: "accent2", b: ["**Confusion or drowsiness,** can reach coma within hours", "**Rising INR,** bleeding", "**Low blood glucose**", "Infection, low BP, kidney injury"] }, { h: "What to do first", c: "accent5", b: ["**Level of consciousness,** pupils, Glasgow Coma Scale, often", "**Point-of-care glucose**", "**Bleeding precautions**", "Strict intake and output"] }], dot: true },
    { box: "safety", h: "Acute hepatitis or an overdose", b: "**Any new confusion, drowsiness or rising INR:** report to the most responsible provider **immediately**" }], src: "From section 26.1 of the chapter.",
    n: `Acute liver failure is the rapid loss of liver function in a person who did not have chronic liver disease. It is a medical emergency. In Canada the most common cause is acetaminophen toxicity (Health Canada, 2015).

Low blood glucose can be mistaken for worsening encephalopathy, so check it early.` });
  S({ k: "26.2 Viral hepatitis", t: "A comes from food and water, B and C from blood", max: 20, body: [
    { table: [["", "Hepatitis A", "Hepatitis B", "Hepatitis C"], ["Spread", "**Fecal–oral**", "**Blood, body fluids:** birth, sex, shared drug-use equipment, needlestick", "**Blood:** mainly shared drug-use equipment"], ["Chronic?", "**No**", "Yes; highest risk when infected **very young**", "**Yes, in most**"], ["Vaccine?", "**Yes**", "**Yes**", "**No:** harm reduction, screening"], ["Treatment", "Supportive care", "Antivirals **control,** rarely cure", "Oral antivirals **cure most**"]], w: [1.8, 2.6, 4.2, 3.6], less: 0 },
    { box: "safety", h: "Acute hepatitis", b: "**Confusion, drowsiness or a rising INR:** notify the most responsible provider immediately and check glucose." }], src: "From Table 26.4 of the chapter.",
    n: `Chronic means longer than six months. Chronic infection is what leads to cirrhosis and liver cancer many years later. Hepatitis C also spreads through unsterile tattooing or medical procedures. Hepatitis A also spreads by close contact; prevent it with vaccine, hand hygiene, and safe food and water.

Hepatitis D infects only people who also have hepatitis B, so preventing B prevents it. Hepatitis E spreads through contaminated water or undercooked pork or game.

Acute hepatitis may cause no symptoms, or fatigue, nausea, right upper quadrant discomfort, dark urine and jaundice.

Care: routine practices, with contact precautions for hepatitis A and E when the client is incontinent or cannot manage their own hygiene. Rest, nutrition, fluids, and no alcohol or drugs that can harm the liver. Everyone with chronic hepatitis B needs lifelong monitoring. After exposure to hepatitis B: immune globulin.` });
  S({ k: "26.2 Hepatitis B markers", t: "Three results tell you the status", max: 20, body: [
    { table: [["HBsAg", "Anti-HBc", "Anti-HBs", "Likely status", "Do"], ["Negative", "Negative", "Negative", "**Never infected, not immune**", "**Offer vaccination**"], ["Negative", "Negative", "**Positive**", "Immune from **vaccination**", "No action needed"], ["Negative", "**Positive**", "**Positive**", "Immune after **past infection**", "**Tell the prescriber** before treatment that suppresses immunity"], ["**Positive**", "**Positive**", "Negative", "**Infected now**", "Report to public health; link to care; vaccinate contacts"]], w: [1.7, 1.7, 1.7, 3.3, 4], less: 0 },
    { box: "canada", h: "Canadian guidance", b: "**Screen all adults 18 and older once.** Vaccinate **all infants,** ideally at birth." }], src: "Sources: Coffin et al. (2018), for the markers; Osiowy et al. (2025), for screening and vaccination.",
    n: `HBsAg is the surface antigen. Anti-HBc is the core antibody: it forms only after a real infection, never after vaccination. Anti-HBs is the surface antibody, the protective one.

After a past infection the virus can reactivate when treatment suppresses the immune system.

Before this slide, ask chapter question 19.` });
  S({ k: "26.2 Hepatitis C and equity", t: "Curable, and often undiagnosed", max: 20, big: true, body: [
    { stat: "2 in 5", b: "people living with chronic hepatitis C in Canada in 2021 **did not know they had it**" },
    { cards: [{ h: "Test and cure", c: "accent3", b: ["Antibody: **ever exposed**. **HCV RNA: infected now**", "Short course of antivirals **cures most people**", "Cure gives **no immunity**"] }, { h: "Care without stigma", c: "accent5", b: ["“A person who uses drugs,” not “an addict”", "**Offer testing to every client**"] }], dot: true },
    { box: "canada", h: "Ontario", b: "Ontario Health recommends funding **one-time screening for all adults 18 and older**. As of November 2026, the Ministry was **still reviewing** it." }], src: "Sources: Challacombe (2025), for rates; Shah et al. (2018), for treatment; Ontario Health (2026), for screening.",
    n: `Ontario Health recommends publicly funding one-time screening while prioritizing people at higher risk. The Ministry of Health was still reviewing this recommendation as of November 2026.

Cure is confirmed when HCV RNA cannot be detected 12 weeks after treatment ends, a sustained virologic response. People who had cirrhosis before cure still need regular checks for liver cancer. Harm reduction still matters, because reinfection is possible.

In the 2021 estimates, about 3.3% of First Nations people were living with chronic hepatitis C, compared with 0.56% of the overall population. The gap reflects colonization, intergenerational trauma, racism in health care, and poorer access to housing, harm reduction and specialist care, not individual behaviour. Offer Indigenous patient navigators or Elders when the client wishes.

RN level, before this slide: chapter question 20.` });
  S({ k: "26.3 Steatotic liver disease", t: "Fat in the liver, usually with no symptoms", max: 20, body: [
    { cards: [{ h: "Metabolic (MASLD)", c: "accent3", b: ["Excess weight, **type 2 diabetes,** high BP, abnormal lipids", "**MASH:** with inflammation; it scars the liver", "Gradual weight loss, good control"] }, { h: "Alcohol-related", c: "accent4", b: ["Ask everyone, with **AUDIT-C**", "Ask about the **last drink** and past withdrawal", "**CIWA-Ar** protocol for withdrawal"] }], dot: true },
    { box: "meds", h: "Thiamine [vitamin B1]", b: "Give **before or with fluids that contain glucose**." },
    { box: "safety", h: "Report promptly", b: "**Fast-worsening jaundice, fever, tender enlarged liver** with heavy drinking: alcohol-associated hepatitis can be fatal" }], src: "Sources: Rinella et al. (2023), for the terms; Jophlin et al. (2024), for alcohol care.",
    n: `MASLD is metabolic dysfunction-associated steatotic liver disease; MASH is metabolic dysfunction-associated steatohepatitis. It is usually found through mildly raised enzymes or an ultrasound. It affects an estimated 10 million Canadians (Liver Canada, 2025). In MASLD, heart and metabolic disease cause more deaths than liver disease does.

Not drinking is the most effective treatment for alcohol-related liver disease. Stop tobacco, vaccinate against hepatitis A and B, and review medications and supplements.

Thiamine prevents Wernicke encephalopathy; using glucose uses up what is left. For withdrawal with poor liver function, a short-acting benzodiazepine such as lorazepam is often preferred. High doses need careful monitoring because they can worsen encephalopathy.

Canada's guidance: 2 standard drinks or fewer a week is low risk, 3 to 6 moderate, 7 or more increasingly high. With any liver disease, any alcohol use may be harmful.

Going Deeper, RN required and PN optional: prednisolone [corticosteroid] may treat severe alcohol-associated hepatitis when there is no untreated infection or gastrointestinal bleeding. Screen for infection first, then monitor temperature, glucose and stools.` });

  d.part("Cirrhosis");
  S({ k: "26.4 Cirrhosis", t: "Scar around lumps of regrowing cells", split: .54, max: 20, left: [
    { cards: [{ h: "Pressure problems", c: "accent4", b: ["**Varices** that can bleed", "**Enlarged spleen** traps platelets", "**Ascites**"] }, { h: "Failing-cell problems", c: "accent3", b: ["Low **albumin,** high **INR**", "**Jaundice**", "**Toxins** reach the brain"] }], cols: 1, dot: true },
    { box: "key", h: "Decompensated", b: "**Ascites, encephalopathy or bleeding** has appeared. Consider **transplant assessment;** offer palliative care at any stage." }], right: [{ fig: "f3" }], src: "From section 26.4 of the chapter.",
    n: `Repeated injury from alcohol, chronic hepatitis B or C, or metabolic risk factors kills liver cells. Scar forms around nodules, blood cannot flow easily, and pressure rises in the portal vein.

In compensated cirrhosis the remaining liver still meets the body's needs, and the person may feel well.

How ascites forms: high pressure pushes fluid out, low albumin cannot hold it in, and the kidneys retain sodium and water. That is why a low-sodium diet and a diuretic that blocks aldosterone are the main treatments.

Transplant is the only cure for decompensated cirrhosis.` });
  S({ k: "26.4 What you will see", t: "Read the belly, the skin and the hands", split: .62, max: 20, left: [
    { table: [["Cue", "Do"], ["**Swollen abdomen,** bulging flanks", "**Weigh daily,** same scale; measure girth at marked points; watch breathing"], ["**Bruising,** low platelets", "Bleeding precautions; **avoid IM injections** when platelets are low or the INR is high"], ["**Flapping hands,** confusion, sleep reversed", "**Assess orientation every shift;** look for a trigger; keep safe"]], w: [4, 6], less: 0 },
    { box: "key", b: "**Family often notices confusion first.** Listen without judgment." }], right: [{ fig: "f4" }], src: "From Table 26.6 of the chapter.",
    n: `The picture shows tense ascites, dilated veins on the abdominal wall where portal blood is rerouted, and scattered bruises.

Assess every shift: level of consciousness, asterixis, vital signs, intake and output, stools and any bleeding. Watch the INR, platelets, sodium and creatinine. Restrict fluids for low sodium only if prescribed.

After an upper endoscopy: airway, gag reflex, bleeding. During and after a paracentesis: leakage at the site and low blood pressure.

A blood ammonia level is not needed to diagnose hepatic encephalopathy (Vilstrup et al., 2014).

Nutrition: do not restrict protein; small, frequent meals and a late-evening snack. A high INR does not protect the client from clots, so assess the need for clot prevention.

Chapter question 4: what do you say to a wife who is frightened and angry about the drinking?` });
  S({ k: "26.4 Red flags in cirrhosis", t: "Call now, or notify the same shift", max: 20, big: true, body: [
    { box: "safety", h: "Rapid response or most responsible provider, immediately", b: ["**Vomiting blood,** coffee-ground emesis, **black stools,** or a sudden fall in hemoglobin", "**Falling level of consciousness,** unprotected airway, new seizures", "**Fever, abdominal pain or unexplained worsening** with ascites", "**Urine below 0.5 mL/kg/h or falling hour by hour,** or creatinine **up 26.5 or more in 48 hours**", "**Systolic below 90,** or a new, rising heart rate"] },
    { box: "key", h: "Prescriber, same shift", b: "New asterixis or confusion. **Fewer than two bowel movements a day** on lactulose. Potassium **below 3.5 or above 5.0**. Sodium **falling below 130**. Rapid weight loss on diuretics." }], src: "From the Clinical Safety box in section 26.4. On kidney injury: Kidney Disease: Improving Global Outcomes (2012).",
    n: `Creatinine is in µmol/L; potassium and sodium are in mmol/L. Low blood pressure or a rising heart rate matters even more in a client taking a beta-blocker or a diuretic.

Any client with ascites who gets worse needs a diagnostic paracentesis. Beta-blockers need caution when sodium is below 130 mmol/L.

Report a rising creatinine or falling urine output early: in advanced cirrhosis the kidneys can fail after an infection, a bleed or too much diuretic (hepatorenal syndrome).

Report with SBAR, and do not wait for the next set of vital signs when the trend shows the client is getting worse.` });
  S({ k: "26.4 Variceal bleeding", t: "Stay, call, protect the airway", max: 21, body: [
    { steps: ["**Stay and call for help:** RN, most responsible provider or rapid response", "**Airway:** head of bed up, suction ready", "**Vital signs and alertness,** again and again", "**Two large-bore IVs**", "**NPO;** expect urgent blood work and endoscopy", "**Hold diuretics and beta-blockers;** clarify with the prescriber"], cols: 2 },
    { box: "key", h: "Expect orders for", b: "A drug that **lowers portal pressure,** an **antibiotic,** and **endoscopy to band the varices**" }], src: "From section 26.4 of the chapter.",
    n: `The client vomits blood or coffee-ground material, passes black, sticky stools and can go into shock.

Prevention: carvedilol [non-selective beta-blocker with alpha-1 blocking activity] is preferred; propranolol and nadolol [non-selective beta-blockers] are alternatives (de Franchis et al., 2022).

Going Deeper, RN required and PN optional: transfuse sparingly, at a hemoglobin of about 70 g/L, because too much blood raises portal pressure and can restart bleeding. Start octreotide [somatostatin analogue] as soon as bleeding is suspected; monitor glucose and heart rate. Give a short course of an antibiotic such as ceftriaxone [third-generation cephalosporin]; check for beta-lactam allergy first. Endoscopy with banding within 12 hours.

RN level, before this slide: chapter question 3.` });
  S({ dark: true, k: "Michel Tremblay · day 3, after band ligation", t: "“He's not himself,” says his wife", max: 21, body: [
    { table: [["", "Day 2, 0800", "Day 3, 0800"], ["Orientation", "Person, place and time", "**Thinks it is March.** Hands flap"], ["Temperature", "37.0 °C", "**38.1 °C**"], ["Heart rate, blood pressure", "94, 106/64", "104, 108/64"], ["Creatinine (50–110)", "104", "**141**"], ["Potassium (3.5–5.1)", "3.7", "**3.2**"], ["Hemoglobin", "84", "86"]], w: [4, 4, 4], less: 0 },
    { p: "It is November. He has had **no bowel movement since admission**. His abdomen is **diffusely tender**." },
    { box: "ask", b: "Which changes do you report? Which one is most dangerous?" }],
    n: `He slept most of yesterday and was awake and restless overnight. White cells rose from 9.6 to 13.8. Sodium 129. Capillary glucose 6.2, normal. SpO₂ 95% on room air.

Answers (chapter questions 5 to 7): report the new fever, the new disorientation and the rising creatinine. The most dangerous is possible infected ascites (fever, tender abdomen and high white cells): call the rapid response team or the most responsible provider immediately. Also report the potassium of 3.2 and the sodium of 129 the same shift. No stool and low potassium are triggers for encephalopathy. The hemoglobin is low but stable.

Creatinine rose from 98 on arrival to 141 in 48 hours: that meets the definition of acute kidney injury (chapter question 12, RN).` });
  S({ k: "26.4 Hepatic encephalopathy", t: "Check glucose and bleeding, then find the trigger", max: 20, body: [
    { cards: [{ h: "Check first", c: "accent2", b: ["**Point-of-care glucose**", "**Vital signs, stools for blood**", "**Opioids, benzodiazepines** on the record"] }, { h: "Common triggers", c: "accent4", b: ["**Infection, GI bleeding**", "**Constipation, dehydration,** too much diuretic", "**Low potassium,** sedating drugs"] }, { h: "Treat", c: "accent5", b: ["**Lactulose** as prescribed", "Target: **2 to 3 soft stools a day**", "Fall precautions, reorient"] }], dot: true },
    { box: "safety", h: "Hard to rouse, or coughs on fluids", b: "**No oral medication.** Hold the dose, **assess the airway,** ask the prescriber about **another route**." }], src: "From section 26.4 of the chapter. On triggers and lactulose: Vilstrup et al. (2014).",
    n: `Ammonia and other toxins made in the gut bypass the liver and reach the brain. Grade 1: subtle change in attention or sleep. Grade 2: disorientation with asterixis. Grade 3: marked drowsiness and confusion. Grade 4: coma.

Lactulose [osmotic laxative] traps ammonia in the bowel and speeds it out. Rifaximin [non-absorbable rifamycin antibiotic] may be added to prevent another episode; it does not replace lactulose. Another route may be an enema or a nasogastric tube. Clarify any sedating drug with the prescriber. Keep the bed low.

What happened to Michel: when the nurse brought the lactulose, he was harder to rouse and coughed when he sipped water.

Before this slide, ask chapter question 8, then chapter question 9 (RN).` });
  S({ k: "26.4 Ascites", t: "Sometimes the only sign of infection is “not right”", max: 21, body: [
    { cards: [{ h: "Treating ascites", c: "accent3", b: ["Sodium about **2 g a day**", "Usually **spironolactone** with **furosemide**", "**Paracentesis** when large and tense", "More than **5 L** removed: **IV albumin**"] }, { h: "Infected ascites", c: "accent2", b: ["May cause **fever, abdominal pain**", "Or only **new confusion, worse kidney function**", "**Report right away**", "Antibiotics and IV albumin"] }], dot: true },
    { box: "deeper", h: "Going deeper · RN required, PN optional", b: "During albumin 25%: **new crackles, rising respiratory rate, falling SpO₂** mean **fluid overload**. Stop the infusion and notify." }], src: "From section 26.4 of the chapter. On treatment: Biggins et al. (2021).",
    n: `Spontaneous bacterial peritonitis, SBP, is infection of the ascitic fluid, usually from gut bacteria. The sodium limit is about 2 g, or 90 mmol, a day. Spironolactone [mineralocorticoid receptor antagonist, potassium-sparing diuretic]; furosemide [loop diuretic].

Albumin [colloid volume expander] prevents a drop in blood pressure and kidney injury. It is a blood product: follow your hospital's policy, including consent.

Going Deeper: SBP is diagnosed when ascitic fluid neutrophils exceed 0.25 × 10⁹/L. Michel's count was 0.62. Albumin doses: 6 to 8 g for every litre removed when more than 5 L is drained; in SBP, 1.5 g/kg on day 1 and 1 g/kg on day 3. Low sodium is corrected slowly, about 4 to 6 mmol/L in 24 hours, to avoid brain injury.

RN level: before this slide, chapter question 10; afterwards, the calculation in question 11.` });
  S({ k: "26.4 Medications", t: "Check the hold limits before every dose", max: 20, body: [
    { table: [["Medication", "Hold and clarify when"], ["**spironolactone** [potassium-sparing diuretic]", "**Potassium above 5.0,** rising creatinine, low sodium with symptoms, active bleeding"], ["**furosemide** [loop diuretic]", "**Low BP, potassium below 3.5,** acute kidney injury, encephalopathy, active bleeding"], ["**carvedilol, propranolol, nadolol** [non-selective beta-blocker]", "**Systolic below 90,** slow heart rate with symptoms, acute kidney injury, suspected or active variceal bleeding"], ["**lactulose** [osmotic laxative]", "**More than 3 to 4 loose stools a day,** dehydration"], ["**rifaximin** [rifamycin antibiotic]", "Severe diarrhea"]], w: [4.8, 7.2], less: 0 }], src: "From Table 26.7 of the chapter.",
    n: `Monitor weight, potassium, sodium and creatinine with spironolactone; weight, potassium, creatinine and blood pressure with furosemide. Too much furosemide can trigger encephalopathy and kidney injury. Beta-blockers: heart rate, blood pressure and sodium; use with caution when sodium is below 130 mmol/L. Carvedilol also blocks alpha-1. Too much lactulose causes dehydration and low potassium.

RN drugs, used mainly for unstable clients. Octreotide: hold and clarify for a slow heart rate. Ceftriaxone: allergy or anaphylaxis. Albumin 25%: signs of fluid overload or pulmonary edema.

Then try chapter question 22: five medications due at 0800, three days of trends.` });
  S({ k: "26.4 Scope in practice", t: "Match the nurse to the client", max: 20, body: [
    { table: [["", "RPN, independently", "RN involvement needed"], ["Complexity", "**Compensated** cirrhosis, unrelated stable problem; ascites controlled on stable doses", "**Decompensated,** several problems at once"], ["Predictability", "**Stable** mental status, vital signs, laboratory trends", "**Changing alertness,** rising creatinine, falling hemoglobin"], ["Risk", "Low risk of sudden deterioration", "Recent bleeding, **octreotide,** large paracentesis, severe withdrawal"]], w: [2.2, 5, 5], less: 0 },
    { box: "scope", h: "RPNs consult for", b: "**New confusion or asterixis;** black stools, vomiting blood, a drop in hemoglobin; **systolic below 90,** new fast heart rate; **fever or new abdominal pain with ascites;** falling urine, rising creatinine; rising **CIWA-Ar** scores" }], src: "From Table 26.8 and the Scope in Practice box. See also College of Nurses of Ontario (2026b).",
    n: `Before taking on any activity, each nurse, RPN or RN, confirms their authority, their competence and a practice context that supports it. Consult the RN or prescriber, or transfer care, when needs go beyond these. Consult too when CIWA-Ar scores rise despite treatment, or in any situation beyond the RPN's individual competence.

An unregulated care provider may be assigned to weigh the client before breakfast on the same scale and report the result. Before assigning, the nurse confirms that the provider is competent to do the task for this client and knows when, how and to whom to report (College of Nurses of Ontario, 2025). Ongoing assessment, care planning and evaluation stay with the nurse.

Then try chapter question 16. RN level, before this slide: chapter question 21.` });
  S({ k: "26.4 Living with cirrhosis", t: "What to teach before going home", max: 21, body: [
    { cards: [{ h: "Every day", c: "accent5", b: ["**No alcohol**", "**Weigh** every morning, same scale", "**Lactulose:** 2 to 3 soft stools; do not stop it", "Sodium about **2 g;** enough **protein;** bedtime snack"] }, { h: "Avoid", c: "accent4", b: ["**Ibuprofen, naproxen**", "Acetaminophen **above the lower limit** your team gives you"] }], dot: true },
    { box: "safety", h: "Emergency department or 911", b: "**Vomiting blood** or coffee grounds. **Black stools.** **Confused or very sleepy.** Fever or new belly pain. Very little urine." }], src: "From the Patient Education box in section 26.4.",
    n: `Weigh after voiding and before breakfast. Call the clinic if weight goes up by the amount the team gives you. Do not cut out protein unless the liver team says so. Family members should watch for confusion.

Lactulose protects the brain. Ibuprofen and naproxen [NSAIDs] can harm the kidneys and cause bleeding. The acetaminophen limit is usually no more than 2000 mg a day.

Ask about hepatitis A and B, influenza and pneumococcal vaccines, and keep the liver ultrasound appointments every 6 months.

How Michel did: by day 7 he was oriented, with no asterixis and three soft bowel movements a day (chapter question 13). Creatinine was 102.` });
  d.q("q12", { k: "Check your understanding", t: "“Two beers on the weekend”", why: [["D", "**Any alcohol harms a scarred liver.** Offering support links him to help without judgment"], ["Not A", "That low-risk level is for the **general population**"], ["Not B", "It is the **alcohol** that harms, whatever the drink"], ["Not C", "Lactulose treats encephalopathy; it does **not protect the liver**"]],
    n: `Give students 30 seconds alone, then ask for a show of hands before anyone explains.`,
    na: `Not drinking is the most effective treatment for alcohol-related liver disease. Ask: what supports exist where you practise, and how would you offer them without judgment?` });

  d.part("Gallstones and pancreatitis");
  S({ k: "26.5 Liver cancer", t: "An ultrasound every 6 months can find it early", max: 22, body: [
    { cards: [{ h: "Who is at risk", c: "accent4", b: ["**Cirrhosis of any cause**", "**Chronic hepatitis B,** even without cirrhosis", "Alcohol, tobacco, MASH, diabetes add risk"] }, { h: "What you will see", c: "accent2", b: ["Early: usually **nothing**", "Later: right upper pain, a mass, weight loss, jaundice", "**Cirrhosis suddenly worse, no clear trigger**"] }], dot: true },
    { box: "teach", h: "Teach", b: "Keep **every 6-month ultrasound appointment**. Early cancer **can be cured;** late cancer usually cannot." }], src: "Sources: Singal et al. (2023), for risk and surveillance; Canadian Cancer Society (n.d.-a), for signs.",
    n: `Hepatocellular carcinoma, HCC, is the most common primary liver cancer. Surveillance is for people with cirrhosis and many with chronic hepatitis B: ultrasound with a blood test for alpha-fetoprotein, AFP, about every 6 months. Travel costs and having no regular care provider cause many missed appointments.

Options: surgery, transplant, ablation, chemotherapy delivered into the artery that feeds the tumour (TACE), and drug therapy. Offer advance care planning to everyone receiving palliative treatment or supportive care.

Cancer often spreads to the liver from elsewhere, because blood from the gut passes through it first.` });
  S({ k: "26.6 Gallstones", t: "Where is the stone? Is the bile infected?", split: .66, max: 20, left: [
    { table: [["Condition", "Where", "Clue"], ["**Biliary colic**", "Cystic duct, short time", "Pain for hours, **settles;** no fever"], ["**Cholecystitis**", "Stuck in cystic duct", "Pain **does not settle, fever,** Murphy sign"], ["**Common duct stone**", "Common bile duct", "Pain with **jaundice**"], ["**Cholangitis**", "Common duct, **infected**", "**Fever, jaundice, right upper pain**"], ["**Gallstone pancreatitis**", "Shared outlet", "Pain **through to the back,** high lipase"]], w: [3.6, 3.2, 4.2], less: 0 }], right: [{ fig: "f5" }], src: "From Table 26.9 of the chapter.",
    n: `Stones that stay loose in the gallbladder usually cause no symptoms and need no treatment. Biliary colic often follows a fatty meal. Lipase in gallstone pancreatitis is more than three times normal.

Murphy sign: the client stops breathing in when the examiner presses under the right ribs. Pain may spread to the right shoulder. An inflamed gallbladder can perforate if pressure keeps rising.

Risk: women, increasing age, pregnancy, obesity, rapid weight loss (HealthLink BC, 2023a).

Fever, jaundice and right upper quadrant pain together are the Charcot triad; it can progress to septic shock.

Before this slide, ask chapter question 31.` });
  S({ k: "26.6 Biliary care", t: "Find sepsis and blockage early", max: 21, body: [
    { cards: [{ h: "Cholecystitis", c: "accent3", b: ["IV fluids, pain relief, antibiotics", "**Gallbladder out,** usually same admission", "**Shoulder-tip pain** from gas is common"] }, { h: "Duct stone: ERCP", c: "accent4", b: ["Afterwards watch for **pain, bleeding, pancreatitis**", "**Black stools with a rising heart rate:** act now"] }], dot: true },
    { box: "safety", h: "Rapid response or most responsible provider, immediately", b: "**Shaking chills and jaundice, low BP, new confusion,** lactate above 2 or falling urine: **cholangitis with sepsis**. Severe pain to the back with rising lipase. **Sudden rigid abdomen.**" }], src: "From section 26.6 of the chapter.",
    n: `ERCP is endoscopic retrograde cholangiopancreatography. Afterwards, also monitor the airway and gag reflex, as after any upper endoscopy. Draw blood cultures before antibiotics when ordered, and report a high INR before any procedure. Confirm NPO status and consent.

In acute cholangitis, antibiotics are started at once. In moderate or severe cholangitis, or when antibiotics are not working, infected bile must be drained (Miura et al., 2018), usually by ERCP.

Hydromorphone [opioid agonist]: high-alert, double-check concentration and dose; hold and notify if sedation increases or the respiratory rate falls. Piperacillin–tazobactam [extended-spectrum penicillin with beta-lactamase inhibitor]: ask about penicillin allergy. Ondansetron can lengthen the QT interval.

After surgery, watch for a bile leak or bile duct injury: increasing pain, fever, jaundice, bile-coloured drainage. Teach the client to call or go to emergency for fever or chills, worsening pain, yellow skin or eyes, dark urine or pale stools, redness or drainage at an incision, or vomiting that will not stop.

Before this slide, ask chapter question 29.` });
  S({ k: "26.7 Acute pancreatitis", t: "The gland digests itself, and fluid leaks away", split: .54, max: 20, left: [
    { box: "key", h: "Two of three make the diagnosis", b: ["**Typical pain:** sudden, severe, constant, often through to the back", "**Lipase more than 3 times** the upper limit", "**Typical imaging**"] },
    { ul: ["Mostly **gallstones** and **alcohol**", "Vessels leak: **fast heart rate, low BP, low urine**", "**Rising hematocrit and urea:** too little fluid", "**Twitching, tingling:** low calcium"] }], right: [{ fig: "f2" }], src: "From section 26.7 of the chapter. On diagnosis: Banks et al. (2013) and Tenner et al. (2024).",
    n: `Enzymes switch on inside the gland, digest the pancreas and the fat around it, and set off inflammation throughout the body. Large amounts of fluid move out of the bloodstream into the tissues: third spacing.

Other causes: very high triglycerides, some medications, ERCP. Lipase does not show severity, so it is not used to track recovery or decide when the client can eat.

Also watch for high blood glucose, crackles, and a positive Chvostek or Trousseau sign. For signs of low calcium, check the calcium, start cardiac monitoring if it is low and replace it as prescribed. Assess breathing every 1 to 4 hours, keep the head of the bed up and escalate early. Bluish colour around the umbilicus (Cullen sign) or on the flanks (Grey Turner sign) is uncommon but a sign of severe disease: escalate. On darker skin, look for a patch that is darker, purple or grey compared with the skin nearby, and feel for tenderness or firmness.

Before this slide, ask chapter question 23.` });
  S({ dark: true, k: "Priya Sharma · Case 2, severe pain after a large meal", t: "Is she getting enough fluid?", max: 21, body: [
    { table: [["", "On arrival", "2 hours later", "4 hours later"], ["Heart rate", "112", "116", "**118**"], ["Blood pressure", "108/66", "104/64", "**102/62**"], ["Urine output", "45 mL/h", "25 mL/h", "**20 mL/h**"], ["Hematocrit (0.37–0.47)", "0.50", "", "**0.52**"], ["Urea (2.9–8.2)", "9.6", "", "**11.2**"]], w: [4, 2.7, 2.7, 2.7], less: 0 },
    { p: "Priya, 52, has epigastric pain **radiating to her back**. **Lipase 4,720**. Ultrasound shows **gallstones** and a dilated common bile duct." },
    { box: "ask", b: "What do these trends tell you? What do you report, and what do you watch while fluid runs?" }],
    n: `The pain started 8 hours before arrival. She has vomited four times and rarely drinks alcohol. Temperature 37.6 °C, SpO₂ 96%. ALT 210, ALP 245, bilirubin 38, white cells 12.9, glucose 12.6, calcium 2.15, normal. The duct measured 9 mm.

Answers (chapter question 25, RN): the blood is more concentrated, the kidneys receive less blood, and the heart speeds up. The fluid targets are not being met, so report it. Watch vital signs and urine output hourly, and listen for crackles and a rising oxygen need, which suggest too much fluid.

Then try chapter question 27: put the steps in order.` });
  S({ k: "26.7 First 48 hours", t: "Fluid, breathing, pain, then early food", max: 21, body: [
    { steps: ["**Circulation:** IV fluids as prescribed; vital signs and urine **hourly early on**", "**Breathing:** failure can come from inflammation or **too much fluid**", "**Pain:** opioid with sedation and breathing checks", "**Glucose, calcium, potassium**", "**Feed early:** low-fat solids within **24 to 48 hours** if mild, as tolerated"] },
    { box: "safety", h: "Rapid response or most responsible provider, immediately", b: "**Systolic below 90. Rising oxygen need or respiratory distress. Urine below 0.5 mL/kg/h or falling hour by hour,** rising creatinine. **New confusion.** Lactate above 2. **Fever with jaundice.**" }], src: "From section 26.7 of the chapter. On fluids and feeding: Tenner et al. (2024).",
    n: `Guidance suggests moderately aggressive lactated Ringer's [isotonic crystalloid] rather than normal saline. That means no more than about 1.5 mL/kg/h to start, with a 10 mL/kg bolus first if the client is low on fluid; larger volumes caused more overload and worked no better. Watch closely for overload, especially with heart or kidney disease. Hold and clarify fluids for crackles, a rising oxygen need, or edema with signs of overload.

Hydromorphone: high-alert; hold for increasing sedation or a respiratory rate below the limit in the order. Insulin: high-alert, independent double-check as policy requires. Hold and clarify for a low capillary glucose, and follow the hypoglycemia protocol.

Antibiotics treat an infection; they are not given to prevent one. For mild gallstone pancreatitis the gallbladder is removed early, preferably before discharge. When alcohol is the cause, thiamine before or with fluids that contain glucose. Support stopping alcohol and tobacco.

Going Deeper, RN required and PN optional: mild disease has no organ failure or complications; moderately severe has organ failure that resolves within 48 hours, or a local or systemic complication; severe has organ failure lasting more than 48 hours.

Before this slide, ask chapter questions 24 (RN) and 30.` });
  S({ dark: true, k: "Priya Sharma · 24 hours after admission", t: "Shaking chills, and yellow eyes", max: 21, body: [
    { vit: [["Temperature", "39.2 °C", "", "bad"], ["Heart rate", "124", "", "bad"], ["Blood pressure", "88/50", "", "bad"], ["Lactate", "3.6", "0.5–2.5", "bad"], ["Bilirubin", "92", "was 38", "bad"], ["White cells", "18.4", "3.5–12.0", "bad"]] },
    { p: "She has **rigors** and is **newly confused**." },
    { box: "ask", b: "What has happened in the duct? Name two things to do now and two things to watch. Give the SBAR." }],
    n: `Answers (chapter question 26, RN). Condition: acute cholangitis with sepsis, infected bile trapped behind a blockage. Actions: call the rapid response team or the most responsible provider now, and draw the ordered blood cultures before the first antibiotic dose. Watch: urine output each hour, and blood pressure and heart rate.

Do not slow the fluids, and do not give more opioid to settle the chills. Another lipase would not help: it does not show severity.

She went on to have urgent ERCP with sphincterotomy, stone extraction and a biliary stent. In gallstone pancreatitis, ERCP is urgent only when cholangitis is also present (Tenner et al., 2024).` });

  d.part("Chronic pancreatitis and cancer");
  S({ k: "26.7 Chronic pancreatitis", t: "Permanent scar, greasy stools, diabetes", max: 22, body: [
    { cards: [{ h: "What you will see", c: "accent4", b: ["**Long-lasting or repeated pain**", "**Greasy, bulky, foul-smelling stools,** weight loss", "**Diabetes;** low glucose is more likely in treatment"] }, { h: "What to do", c: "accent5", b: ["Support **stopping alcohol and tobacco**", "Manage pain and diabetes"] }], dot: true },
    { box: "meds", h: "Pancrelipase [pancreatic enzyme replacement]", b: "**During or right after every meal and snack. Swallow capsules whole.**" }], src: "From section 26.7 of the chapter. On pancrelipase: BGP Pharma ULC (2024).",
    n: `Heavy alcohol use is the most common cause, and smoking adds to the risk (HealthLink BC, 2023b). Too little lipase reaches the intestine: steatorrhea. When the islets are destroyed, glucagon is often lost too, so low blood glucose is more likely during treatment.

Chronic pancreatitis raises the risk of pancreatic cancer. Monitor stool frequency and appearance, and weight. Clarify pancrelipase if the client is NPO.

Before this slide, ask chapter question 33.` });
  S({ k: "26.8 Pancreatic cancer", t: "Often found late", max: 21, body: [
    { stat: "12%", b: "**5-year net survival,** largely because the disease is usually found **after it has spread**" },
    { cards: [{ h: "Head of the pancreas", c: "accent2", b: ["**Painless jaundice,** dark urine, pale stools, itching"] }, { h: "Body and tail", c: "accent4", b: ["Silent, then **pain through to the back** or weight loss"] }, { h: "General signs", c: "accent3", b: ["Weight loss, fatigue, no appetite", "**New diabetes**"] }], dot: true },
    { box: "safety", h: "Report", b: "**Painless jaundice in an older adult needs prompt imaging.**" }], src: "Source: Canadian Cancer Society (n.d.-b, n.d.-c). Other points from section 26.8.",
    n: `Risk: older age, smoking, excess body weight, diabetes, chronic pancreatitis, family history. New diabetes may be an early sign. CT makes the diagnosis and biopsy confirms it. Look also for signs of deep vein thrombosis.

Supportive care: a stent placed during ERCP relieves jaundice and itching; report jaundice, dark urine or pale stools that do not improve. Opioids, and for some clients a nerve block, for pain. Pancrelipase for poor digestion. Early referral to palliative care, and support for family caregivers.

Before this slide, ask chapter question 32. RN level, afterwards: chapter question 35.` });
  S({ k: "26.8 After a Whipple procedure", t: "Three new joins, three things to watch", split: .54, max: 21, left: [
    { steps: ["**Bleeding:** vital signs, drain output, hemoglobin", "**A leak:** more abdominal pain, **fever, fast heart rate,** drain fluid **cloudy, bile-coloured or increasing**", "**Glucose** that swings high or low"] },
    { box: "key", b: "Surgery is the **only chance of cure,** but often not possible. Watch for **nausea, vomiting, a swollen abdomen:** the stomach empties slowly." }], right: [{ fig: "f7" }], src: "From section 26.8 of the chapter. On surgery: O'Kane et al. (2021).",
    n: `A pancreaticoduodenectomy, or Whipple procedure, is for a tumour in the head of the pancreas. The surgeon removes the head of the pancreas, the duodenum, the gallbladder, part of the bile duct and sometimes part of the stomach.

In the picture, find the three joins: small bowel to the remaining pancreas, to the bile duct, and to the stomach. Each can leak.

Report all three findings promptly. Give insulin as prescribed. Chemotherapy is given before or after surgery, and as the main treatment when surgery is not possible.

RN level, before this slide: chapter question 34.` });
  S({ dark: true, k: "26.8 Listening · practise in pairs", t: "“I don't want to be a burden”", max: 22, body: [
    { quote: "I don't want to be a burden on my daughter.", by: "A client, 74, receiving palliative care for pancreatic cancer. She says it quietly." },
    { box: "ask", h: "Role play", b: "What do you say first? Try it, then swap. How did it feel to be answered that way?" }],
    n: `Points to listen for (chapter question 36): invite the client to say more before you reassure or give information, for example, "Tell me more about what being a burden means to you and what worries you most."

Avoid false reassurance, changing the subject to the pain plan, or telling the client how to feel. Listening to and seeking to understand the client's experience comes first (College of Nurses of Ontario, 2026a).` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: in pairs, one student names a condition from today; the other says where the blockage or the injury is, and the first thing to report.

For next time: Case 1 and Case 2 online, and the practice questions for sections 26.1 to 26.8.`);
  d.closing(["Banks", "BGP Pharma", "Biggins", "Canadian Cancer Society. (n.d.-a)", "Canadian Cancer Society. (n.d.-b)", "Canadian Cancer Society. (n.d.-c)", "Challacombe", "Coffin", "College of Nurses of Ontario. (2026b)", "College of Nurses of Ontario. (2025)", "College of Nurses of Ontario. (2026a)", "de Franchis", "Health Canada. (2015)", "Health Canada. (2016)", "HealthLink BC. (2023a)", "HealthLink BC. (2023b)", "Jophlin", "Kidney Disease", "Liver Canada", "Miura", "O'Kane", "Ontario Health", "Osiowy", "Rinella", "Shah", "Singal", "Tenner", "Vilstrup"]);
};
