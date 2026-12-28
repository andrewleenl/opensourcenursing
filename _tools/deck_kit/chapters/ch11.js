// Chapter 11. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch11_.*\.pptx$/.test(f));
exports.caps = {};
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f8", topics: ["How the brain adapts, and why withdrawal follows", "Asking about substance use without judgment", "Alcohol: predict, measure and treat withdrawal", "Opioids, stimulants, nicotine and a safe discharge"],
    n: `Welcome to Chapter 11. Substance use reaches every acute care unit. Some clients are admitted for a hip fracture and also drink heavily every day. Others are admitted because of what a substance has done.

This chapter treats substance use as a treatable health condition with a biological basis, shaped by social and structural factors. It is not a moral failing, and this view leads to safer care.

Many of us have lived with this at home. Let students step out if they need to.

We follow Gerald Martin, 61, after hip surgery, and Leah Thompson, 32, with an infected heart valve.

The picture is a take-home naloxone kit from New Brunswick.

Timing for two hours: the brain and stigma, about 25 minutes; alcohol, about 40; opioids, about 35; stimulants, tobacco and cannabis, and going home, about 20.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Explain **tolerance, dependence and withdrawal**", "Screen with **person-first,** trauma-informed care", "Use **PAWSS and CIWA-Ar** in alcohol withdrawal", "Tell opioid **toxicity, withdrawal** and stimulant toxicity apart", "Give withdrawal medications **safely**", "Know when the **RPN consults the RN**"], cols: 2 }],
    n: `In full, the chapter asks you to: explain how repeated use of alcohol, opioids, stimulants and nicotine changes the brain; apply person-first, trauma-informed and culturally safe approaches when you screen adults and when a client becomes aggressive; analyze cues of alcohol withdrawal, thiamine deficiency and alcohol-related organ injury; tell opioid toxicity, opioid withdrawal and stimulant toxicity apart and choose priority actions; monitor medications for withdrawal, opioid agonist treatment and nicotine replacement against their hold parameters, and plan discharge teaching; and distinguish RPN and RN contributions and consultation triggers.

Going Deeper boxes are required for RN students and optional for PN students. Advanced boxes are optional for PN students.` });
  S({ dark: true, k: "Mr. Martin · Case 1, back from surgery", t: "A dozen beers a day, and now none", max: 22, body: [
    { vit: [["Last drink", "17 h", "ago"], ["Heart rate", "96"], ["Blood pressure", "148/88"], ["Magnesium", "0.62", "0.65–1.05", "bad"], ["Platelets", "112", "150–400", "bad"]] },
    { p: "Gerald Martin, 61, broke his hip on the ice. Two years ago he stopped drinking and “got the shakes and saw things.” He is **alert and calm**." },
    { box: "ask", b: "He looks fine. Which piece of his story worries you most, and what would you do before he has any symptoms?" }],
    n: `Mr. Martin is a retired long-haul truck driver who lives alone, 90 minutes from the hospital. He drinks "about a dozen beers a day, more on weekends" and has for 15 years. He also takes lorazepam 1 mg at bedtime, prescribed for sleep. T 37.2 °C, RR 18, SpO₂ 96% on room air. Potassium 3.4 mmol/L (LOW), AST 98 U/L (HIGH), ALT 52 U/L (HIGH), MCV 104 fL (HIGH).

Take ideas now. We come back to this on the PAWSS slide.

Answers (chapter questions 1 and 2): his past withdrawal with tremor and hallucinations, treated in hospital, is the strongest warning. His PAWSS is 6, which is high risk. The RPN reports it to the RN and prescriber and begins CIWA-Ar monitoring as ordered, before symptoms start. Do not hold his regular bedtime lorazepam: stopping it abruptly can worsen withdrawal.` });

  d.part("The brain and stigma");
  S({ k: "Introduction", t: "Every substance here raises dopamine", split: .5, max: 22, left: [
    { ul: ["Dopamine marks an experience as **worth repeating**", "A drug surge is **larger and faster** than a natural reward", "So the brain **learns it strongly**"] },
    { box: "canada", h: "In Canada", b: "About **1 hospital admission in 10** is related to alcohol or other drugs." }], right: [{ fig: "f1" }], src: "Source: Canadian Substance Use Costs and Harms Scientific Working Group (2026).",
    n: `The reward pathway runs from the ventral tegmental area to the nucleus accumbens. Find the mesolimbic pathway in the picture.

Two other systems matter. GABA is the main brake and glutamate the main accelerator: a healthy brain keeps them balanced. The body's own opioids calm us, reduce pain, and reduce the breathing centre's response to carbon dioxide.

Opioid deaths draw the headlines, but alcohol and tobacco cause most substance-related deaths and fill most of the beds.` });
  S({ k: "Introduction", t: "The brain pushes back", max: 22, body: [
    { cards: [{ h: "Tolerance", c: "accent3", b: ["Needs **more** for the same effect"] }, { h: "Dependence", c: "accent4", b: ["The body has **adapted**", "Can happen with **prescribed** drugs"] }, { h: "Withdrawal", c: "accent2", b: ["Signs when it is reduced or stopped", "Generally the **opposite** of the drug"] }], dot: true },
    { box: "key", b: "Take away a sedating drug and the client becomes **overactive**. Take away a stimulant and they become **flat and exhausted**." }], src: "From the introduction to the chapter.",
    n: `One rule for the whole chapter: identify which system the substance pushes, predict how the brain adapts, and expect what happens when the push suddenly stops in hospital.

Physical dependence on its own does not mean a person has a substance use disorder. That is a clinical diagnosis: a problematic pattern of use within 12 months that causes significant impairment or distress, graded from mild to severe.

Going Deeper, RN required and PN optional: breaking down ethanol makes excess NADH. This causes fatty liver, hypoglycemia in a client who has eaten little, and metabolic acidosis. Chronic drinking also induces a liver enzyme that makes people more vulnerable to liver injury from acetaminophen.

Ask: using the rule, what would you expect when opioids are stopped?` });
  S({ k: "11.1 Language", t: "Your charting follows the client from unit to unit", max: 20, big: true, body: [
    { table: [["Instead of", "Write or say", "Why"], ["Addict, alcoholic", "**Person who** uses drugs; **person with** an alcohol use disorder", "A label becomes an identity"], ["Drug-seeking", "**Requesting medication** for pain or withdrawal", "The label stops assessment"], ["Dirty urine", "**Positive** result", "It describes a test, not a person"], ["Non-compliant", "**Declined;** describe the barrier", "Invites problem-solving"]], w: [2.8, 5, 4.4], less: 0 },
    { box: "key", b: "Clients who expect judgment often **under-report**. Then you cannot see withdrawal coming." }], src: "From Table 11.2 of the chapter.",
    n: `Also: opioid agonist treatment (OAT), not "substitution therapy." It is evidence-based medical treatment, not a replacement addiction. Say "left before treatment was complete."

Stigma works at three levels: individual attitudes, the words and habits of teams, and policies such as discharging clients for using in hospital (Canadian Centre on Substance Use and Addiction, 2019).

Fitness to practise applies to our own substance use too: a nurse seeks help when their health affects safe practice and never practises while impaired by any substance.

Activity (chapter question 10): rewrite this entry. "Client is drug-seeking and non-compliant; requesting meds early again."` });
  S({ k: "11.1 Trauma-informed, culturally safe care", t: "Assume trauma may be there. Do not ask for the story", max: 22, body: [
    { cards: [{ h: "Trauma-informed", c: "accent3", b: ["**Explain** before you touch", "Offer **choices**", "No surprise searches"] }, { h: "Culturally safe", c: "accent5", b: ["The **client** decides whether it is safe", "Ask how community, culture or **Elders** should be involved"] }], dot: true },
    { box: "canada", b: "In British Columbia in 2024, First Nations people died from toxic drugs at **6.7 times** the rate of others. This reflects colonization and racism, **not culture**." }], src: "Source: First Nations Health Authority (2025).",
    n: `Trauma-informed care is organized around safety, choice, collaboration, trustworthiness and strengths. Notice when a routine request may feel threatening.

The gaps reflect colonization, the residential school and child welfare systems, racism in health care, and unequal access to housing and treatment. They do not reflect individual or cultural characteristics. Past and present racism in hospitals is a reason many people delay care or leave early.

Know how to reach your hospital's Indigenous patient navigator or liaison.

Clients from rural, remote and northern communities may live far from withdrawal beds, OAT prescribers and pharmacies. Discharge plans must allow for this.` });
  S({ k: "11.1 Asking on admission", t: "Ask every adult. Ask for numbers", max: 22, split: .52, left: [
    { ul: ["**Alcohol:** days a week, drinks a day, **last drink**", "**Opioids:** what, how, how much, **last use**, and any treatment", "**Tobacco:** cigarettes a day, time to the **first one**", "Cannabis, and prescribed sedatives or stimulants"] }], right: [
    { box: "teach", h: "Words that work", b: "“… knowing helps me keep you safe here. In a typical week, on how many days do you have a drink?”" },
    { box: "safety", h: "Words that do not", b: "“You don't drink much, do you?”" }], src: "On alcohol: Wood et al. (2026); Paradis et al. (2023).",
    n: `The full opening: "Many people I care for drink alcohol or use other substances, and knowing helps me keep you safe here. In a typical week, on how many days do you have a drink? On those days, how many do you usually have? When was your last drink?"

A Canadian standard drink has 13 g of alcohol: 341 mL of 5% beer, 142 mL of 12% wine, or 43 mL of 40% spirits. Two or fewer drinks a week is low risk, 3 to 6 is moderate, and 7 or more is increasingly high. During pregnancy, no alcohol is the only safe option.

For anyone who drinks daily or heavily, record the time and amount of the last drink, past withdrawal seizures or delirium tremens, and other sedatives. For opioid agonist treatment, record the prescriber and the pharmacy.

Role play, four minutes: one student is Mr. Martin. The other asks, then says back what they heard.` });
  S({ k: "11.1 Practice story", t: "“He kept leaving to smoke”", max: 22, body: [
    { p: "Two days after bowel surgery, he unhooked his IV pump every couple of hours and went outside. Night shift charted “**non-compliant**.” He smoked **30 cigarettes a day** and had been offered nothing." },
    { cards: [{ h: "Why people leave early", c: "accent2", b: ["**Untreated withdrawal**", "Uncontrolled **pain**", "**Feeling judged**"] }, { h: "Harm reduction in hospital", c: "accent5", b: ["Treat withdrawal **early and well**", "**Nicotine** replacement", "**Naloxone** kits, and services they choose"] }], dot: true }], src: "From the Practice Story in section 11.1 of the chapter.",
    n: `The RPN sat down with him. He was 58, in nicotine withdrawal, not being difficult. The RPN called the RN, and together they used SBAR to call the prescriber. Within an hour he had a nicotine patch and a short-acting form for cravings, and he stopped leaving.

Harm reduction means policies and practices that reduce harm without requiring abstinence. Fear of losing housing or belongings also makes people leave.

Reflect: what cues pointed to withdrawal rather than "behaviour"? He left on a schedule, came back shaky and irritable, and smoked heavily.` });
  S({ k: "11.1 De-escalation", t: "Look for the unmet need behind the anger", max: 22, split: .46, left: [
    { cards: [{ h: "Warning signs", c: "accent2", b: ["Shouting, **threats**", "Pacing, **clenched fists**", "Throwing objects"] }], dot: true },
    { box: "safety", b: "Do not argue, lecture or say “calm down.”" }], right: [
    { steps: ["**Give space.** Leave if they intend harm", "**Quiet voice.** Name the feeling; ask what they need", "**Call early:** alarm or Code White", "Restraint is a **last resort**", "**Debrief** afterward"] }], src: "Sources: College of Nurses of Ontario (2026b); Ontario Ministry of Labour, Immigration, Training and Skills Development (2024).",
    n: `Intoxication, withdrawal, untreated pain and being kept from smoking can push a client toward aggression.

Use the Code White or personal alarm when violence occurs or is likely, and report the incident.

Restraint: Ontario's Patient Restraints Minimization Act, 2001 permits physical or chemical restraint only when needed to prevent serious bodily harm. Follow policy, and monitor and reassess any restrained client. After a Code White or restraint, the team debriefs and revises the care plan. One Canadian tool suggests offering the client a debrief within 72 hours.

Discuss chapter question 19: a man who uses fentanyl daily is sweating and yawning. His next dose of withdrawal medication is 2 hours away. He shouts, paces and says, "Nobody here cares if I get sick." What do you do?` });

  d.part("Alcohol withdrawal");
  S({ k: "11.2 Why it happens", t: "A weak brake and an oversized accelerator", max: 22, split: .52, left: [
    { steps: ["Alcohol **slows** the brain", "Over weeks, the brain **adapts:** weaker brake, stronger accelerator", "Drinking **stops**", "Nerves **fire too much**", "**Seizures, delirium**"] }], right: [
    { cards: [{ h: "High risk of severe withdrawal", c: "accent2", b: ["**Past seizures or delirium tremens**", "Long, heavy daily drinking", "Surgery, illness, older age", "Other sedatives"] }], dot: true },
    { box: "key", b: "Each episode can make the **next one worse**." }], src: "Source: Bayard et al. (2004).",
    n: `The brake is GABA-A. The accelerator is the NMDA receptor for glutamate. The overactivity spreads to the sympathetic nervous system: tachycardia, hypertension, tremor, sweating, fever and anxiety.

A history of withdrawal seizures or delirium tremens is the strongest single warning sign. Poor food and thiamine intake also adds risk. So do unstable housing, poverty, isolation and stigma that delays disclosure.

Repeated episodes becoming worse is called kindling.

Intoxication itself is dangerous too: at higher levels, alcohol causes stupor, respiratory depression, aspiration and death.` });
  S({ k: "11.2 Timeline", t: "Count the hours from the last drink", max: 20, big: true, body: [
    { table: [["Usual onset", "Phase", "You see"], ["**6 to 12 h**", "Minor withdrawal", "Tremor, sweating, anxiety, nausea, fast heart rate"], ["**8 to 48 h**", "Seizures", "Generalized, often single or a brief cluster"], ["**12 to 24 h**", "Hallucinosis", "Sees, feels or hears things, but is **oriented**"], ["**48 to 72 h**", "**Delirium tremens**", "**Confusion,** agitation, fever, very fast heart rate, heavy sweating"]], w: [2.2, 3, 7], less: 0 },
    { box: "safety", b: "A **focal** seizure, one **after 48 hours,** or one with **fever or head trauma** needs another cause ruled out." }], src: "Sources: Bayard et al. (2004); American Society of Addiction Medicine (2020).",
    n: `Minor symptoms can start while the blood alcohol level is still measurable. Symptoms in each phase can last several days. The risk of a seizure is highest at about 24 hours, and a seizure can come before other clear signs of withdrawal.

Delirium tremens carries a mortality of roughly 1% to 5%. The risk is higher with acute medical illness, daily heavy drinking, and past delirium tremens or withdrawal seizures.

The difference to remember: in hallucinosis the client knows where they are. In delirium tremens the confusion comes and goes and they are disoriented.

Falls are common. A head injury can mimic or complicate withdrawal.

Ask: Mr. Martin's last drink was at 2030. What do you watch for tonight, and tomorrow night?` });
  S({ k: "11.2 Two tools", t: "One predicts, one measures", max: 22, body: [
    { cards: [{ h: "PAWSS: will it be severe?", c: "accent3", b: ["On admission, **before symptoms**", "**4 or more:** high risk", "**Act now:** report, start scoring as ordered"] }, { h: "CIWA-Ar: how bad is it now?", c: "accent4", b: ["Ten items, **0 to 67**", "About **15 or more:** severe", "In most hospitals, the score **triggers the dose**"] }], dot: true },
    { box: "key", b: "Before a benzodiazepine for a high score, check **blood glucose and SpO₂**." }], src: "Sources: Maldonado et al. (2015); Sullivan et al. (1989).",
    n: `PAWSS is the Prediction of Alcohol Withdrawal Severity Scale. Use it for anyone who has had alcohol in the past 30 days or has a positive blood alcohol level. It asks about previous withdrawal, seizures, delirium tremens, blackouts, combining alcohol with other depressants, and signs of autonomic overactivity.

CIWA-Ar rates nausea and vomiting, tremor, sweats, anxiety, agitation, tactile, auditory and visual disturbances, headache, and orientation. Follow the thresholds on your agency's order set.

Why check glucose and oxygen: sepsis, hypoglycemia, hypoxemia, pain, opioid or nicotine withdrawal, thyrotoxicosis and anxiety can all raise the score.

Back to Mr. Martin: his PAWSS is 6 while he looks calm. Act on it now.` });
  S({ dark: true, k: "Mr. Martin · 0200, 30 hours after his last drink", t: "“Like bugs are crawling on my arms”", max: 22, body: [
    { vit: [["CIWA-Ar", "18", "", "bad"], ["Heart rate", "118", "was 96", "bad"], ["Blood pressure", "166/98", "", "bad"], ["Temperature", "37.9 °C", "", "bad"], ["Glucose", "4.6", "NORMAL"]] },
    { p: "He is restless and sweating, and his hands shake when he reaches for water. **He knows where he is and the date.**" },
    { box: "ask", b: "What is happening in his brain? Is this delirium tremens? What else could cause a temperature and a fast heart rate on this unit?" }],
    n: `RR 22, SpO₂ 95% on room air, incision pain 4/10. Normal saline is running at 75 mL/h.

Answers (chapter questions 3 and 4): alcohol withdrawal, with weakened GABA inhibition and excess NMDA receptor activity. It is not delirium tremens, because he is oriented. A score of 18 is in the severe range and needs treatment per the order set. The temperature and heart rate fit withdrawal, but after surgery also check for infection or bleeding.

Calculation (chapter question 13): lorazepam 2 mg IV from a 4 mg/mL vial, diluted with an equal volume of 0.9% sodium chloride. That is 0.5 mL of drug plus 0.5 mL of diluent, 1 mL in total. Give it slowly, no faster than 2 mg per minute, after checking sedation, respiratory rate and SpO₂.` });
  S({ k: "11.2 Clinical safety", t: "The CIWA-Ar only works if the client can answer", max: 22, body: [
    { cards: [{ h: "Not valid if the client is", c: "accent2", b: ["**Sedated** or already **delirious**", "Intubated, or aphasic"] }, { h: "Cues are masked by", c: "accent4", b: ["**Beta-blockers** and **clonidine**"] }], dot: true },
    { box: "safety", h: "New confusion? Escalate, whatever the score", b: "The CIWA-Ar depends on what the client can tell you." },
    { box: "key", b: "A **low score** in a confused client does not rule withdrawal in or out." }], src: "From the Clinical Safety box in section 11.2 of the chapter.",
    n: `Ask before you show this slide (chapter question 12): a man with pneumonia drinks heavily. Overnight he mumbles and picks at the air. His CIWA-Ar score is 4. What does the 4 tell you?

A falsely low score in a delirious client can lead to under-treatment of delirium tremens. Use your agency's alternative sedation or delirium tool. Beta-blockers and clonidine blunt heart rate and tremor without treating the overactivity.

Answer: nothing reliable. The score is not valid, because the CIWA-Ar relies on his report. The new confusion needs escalation.

Call the most responsible provider promptly, and the rapid response team or your agency's criteria, for: a seizure, or a score that keeps rising despite medication given as ordered; new confusion, disorientation or hallucinations with fever, tachycardia or hypertension; decreased consciousness, slowed or shallow breathing or falling SpO₂ after sedating medication; ataxia, eye movement abnormalities or confusion suggesting Wernicke encephalopathy; hematemesis, melena or signs of shock in a client with known liver disease.` });
  S({ k: "11.2 Treatment", t: "Replace the brake, then watch the breathing", max: 20, big: true, body: [
    { table: [["Medication", "When", "Check before each dose"], ["**Lorazepam, diazepam**", "**High risk.** Prevent seizures and delirium tremens", "CIWA-Ar, **sedation, RR, SpO₂**"], ["Gabapentin", "Option for low risk", "Sedation, dizziness, falls, **kidney function**"], ["Clonidine", "Option for low risk; does **not** prevent seizures", "**Blood pressure and heart rate**"], ["Thiamine", "Every heavy drinker at risk", "Give **before glucose**"]], w: [3.2, 4.8, 4.4], less: 0 },
    { box: "safety", b: "Hard to rouse, or breathing slows? **Hold it and notify,** even if the score is still high." }], src: "Source: Canadian Research Initiative in Substance Matters (2023). See also Table 11.5 of the chapter.",
    n: `Lorazepam and diazepam [benzodiazepines]: high-alert when combined with opioids or other sedatives. Lorazepam has no active metabolites and is often chosen when liver function is poor. Diazepam's long-acting metabolites build up in liver disease and older adults. Follow the parameters on the order.

Gabapentin [gabapentinoid anticonvulsant] adds to respiratory depression with opioids. Clonidine [alpha-2 adrenergic agonist]: hold for hypotension or bradycardia per order. Carbamazepine is another low-risk option. Thiamine by IV: rare hypersensitivity reactions can occur.

Symptom-triggered dosing is only as safe as the assessment behind it. Clients who cannot report symptoms may receive a scheduled regimen.

Nursing priorities in order: airway, breathing and seizure safety (bed low, suction and oxygen at the bedside); accurate, timely scoring; thiamine and electrolytes; delirium and fall prevention; engagement and planning. Everyone who completes withdrawal management should be offered ongoing care.

Before this slide, ask chapter question 14: lorazepam and hydromorphone are both ordered, and he is becoming harder to rouse while his score is still 10 or more. What do you do?` });
  S({ k: "11.2 Scope in practice", t: "When does the RPN call the RN?", max: 22, body: [
    { cards: [{ h: "RPN independently", c: "accent3", b: ["**PAWSS below 4,** CIWA-Ar stable or falling", "Vital signs in range, no other acute illness", "Stable on opioid treatment or nicotine"] }, { h: "RN care, or RPN with the RN", c: "accent4", b: ["**PAWSS 4 or more,** past seizures", "Sepsis, bleed, head injury, liver failure", "**Benzodiazepine plus opioid**"] }], dot: true },
    { box: "scope", h: "RPNs consult for", b: "A score still rising after **two doses**; new confusion; a seizure; low RR or SpO₂; low glucose; a plan to leave" }], src: "From the Scope in Practice box in section 11.2 of the chapter.",
    n: `RN care or ongoing RN consultation also covers a past history of delirium tremens and a CIWA-Ar that rises despite treatment.

The full list of RPN triggers: a CIWA-Ar score that continues to rise after two treatment doses, any new confusion, a seizure, a respiratory rate or SpO₂ below the ordered parameter, hypoglycemia, a client who cannot reliably report symptoms, and a plan to leave the unit or hospital.

Each nurse considers authority, competence and context, and consults or transfers care when that is needed for safe care (College of Nurses of Ontario, 2026c).

Discuss chapter question 18: which of four clients would you assign to an RPN?` });
  S({ k: "11.3 Thiamine and glucose", t: "Thiamine first, but never delay glucose for a low", max: 22, split: .5, left: [
    { cards: [{ h: "Suspect Wernicke encephalopathy", c: "accent2", b: ["**Confusion** or memory trouble", "**Wide, unsteady gait**", "**Eye signs,** such as nystagmus", "Poor diet"] }], dot: true },
    { box: "key", b: "In people who drink heavily, **two of the four** are enough." }], right: [
    { box: "safety", h: "Low blood glucose", b: "**Treat it now.** Give thiamine first or at the same time, and notify the prescriber." },
    { box: "meds", h: "Not low", b: "Thiamine goes in **before** dextrose fluids or feeding." },
    { box: "judgment", b: "An emergency: **reversible if treated early**." }], src: "Source: Galvin et al. (2010).",
    n: `Brain cells need thiamine [vitamin B1] to turn glucose into energy. The body stores only a few weeks' supply. A glucose load suddenly raises the demand and can tip a client into acute injury. Untreated, many survivors develop Korsakoff syndrome: severe difficulty forming new memories, with confabulation. It is often permanent.

Treatment when Wernicke encephalopathy is suspected: the Canadian guideline suggests parenteral thiamine 200 to 300 mg daily for at least 5 days, then oral thiamine. European guidelines recommend a higher dose, 200 mg three times daily, preferably IV, before any carbohydrate. Follow the order set. For low-risk withdrawal, oral thiamine 200 mg daily is advised, but absorption is limited in people who drink heavily.

Case: a 52-year-old with pneumonia drinks about 10 drinks a day. On day two he cannot recall the nurse's name, walks with a wide stance and has jerky eye movements. His CIWA-Ar is 6. What do you do? Check glucose and SpO₂, notify urgently for parenteral thiamine, hold dextrose until thiamine is given unless he is hypoglycemic, and start fall precautions. Also consider hypoglycemia, hypoxemia, head injury and delirium from infection.` });
  S({ k: "11.3 Electrolytes", t: "Feeding can make low levels lower", max: 22, body: [
    { cards: [{ h: "Magnesium", c: "accent3", b: ["Low: seizures, tremor, arrhythmias", "**Potassium will not correct** until it does"] }, { h: "Phosphate", c: "accent4", b: ["Very low: **weak muscles,** even the diaphragm"] }, { h: "Refeeding", c: "accent2", b: ["Levels **fall in the first days** of feeding", "Watch **72 hours:** weakness, dyspnea, edema"] }], dot: true },
    { box: "safety", b: "Concentrated IV potassium and magnesium are **high-alert:** by pump, **never IV push,** with an independent double check per policy." }], src: "From section 11.3 of the chapter.",
    n: `Refeeding syndrome: insulin release drives glucose, phosphate, potassium and magnesium into cells. The result can be heart failure, arrhythmias, respiratory failure and Wernicke encephalopathy. Make sure ordered electrolytes are drawn and reported, and slow feeding as ordered.

Report low magnesium and expect cardiac monitoring and IV magnesium as ordered. Thiamine may not work fully until low magnesium is corrected. Low sodium may be seen in heavy beer drinkers with poor intake, and it is corrected slowly, as ordered.

Older adults: the same amount of alcohol produces a higher blood level. Withdrawal may show as delirium more than tremor. Long-acting benzodiazepines build up. Younger adults are more likely to drink in heavy episodes, so ask about the largest number of drinks on one occasion.` });
  S({ dark: true, k: "Mr. Martin · 0600, 34 hours after his last drink", t: "The seizure has stopped. What comes first?", max: 22, body: [
    { vit: [["Seizure", "90 s"], ["Breathing", "10 / min", "snoring", "bad"], ["SpO₂", "88%", "room air", "bad"], ["Glucose", "3.4", "4.0–11.0", "bad"], ["Orders", "4", "just written"]] },
    { p: "He is drowsy and confused. The orders are lorazepam IV, thiamine 200 mg IV, dextrose IV and magnesium IV." },
    { box: "ask", b: "Put your first three actions in order. Say why each one comes before the next." }],
    n: `The RPN had given lorazepam 2 mg by mouth at 0210, 0310 and 0410 under the symptom-triggered order, and by 0510 his CIWA-Ar had fallen from 18 to 9. At 0600 the RPN found him in a generalized tonic-clonic seizure and called for the RN.

Answers (chapter questions 5 to 7). First: turn him onto his side, open his airway, suction as needed and give oxygen, while help is called. The snoring and SpO₂ of 88% are partial airway obstruction. Second: treat the low glucose, with thiamine before or with the dextrose. Then lorazepam to prevent another seizure, once the airway is secure, because a sedative could worsen his breathing.

The likely cause is an alcohol withdrawal seizure: generalized, about 34 hours after his last drink. He fell, and he had a temperature of 37.9 °C, so the team still checks for head injury, infection and hypoglycemia.

By POD 3: CIWA-Ar 3, heart rate 84, sleeping and oriented. He would like to "cut way back" and asks about medications that might help.` });
  S({ k: "11.4 Liver disease", t: "Cirrhosis: lost function, and blocked blood", split: .56, max: 20, left: [
    { cards: [{ h: "The liver stops working", c: "accent4", b: ["Low albumin: **edema, ascites**", "Fewer clotting factors: **bleeding**", "Toxins reach the brain: **flapping hands, confusion**"] }, { h: "Blood cannot get through", c: "accent2", b: ["**Varices** in the esophagus", "Large spleen: **low platelets**"] }], cols: 1, dot: true }], right: [{ fig: "f4" }], src: "From section 11.4 of the chapter. Chapter 26 has the detail.",
    n: `The picture shows palmar erythema. On darker skin, palmar redness and spider angiomas may not show, so ask whether the palms or skin have changed. Look for jaundice in the sclera and on the hard palate. The failing liver clears estrogen poorly, which also contributes to spider angiomas.

Care: weigh daily, measure abdominal girth and intake and output, and use bleeding precautions: a soft toothbrush, an electric razor, and no IM injections when possible.

Hepatic encephalopathy ranges from sleep reversal and poor concentration to asterixis, confusion and coma. It can look like withdrawal or Wernicke encephalopathy, and they can coexist. Discuss chapter question 17.

Pancreatitis: severe, constant epigastric pain radiating to the back, with a raised lipase. Priorities are fluids with strict intake and output, pain control, and watching for hypovolemia and breathing problems. Expect withdrawal in the same client.

The heart: cardiomyopathy, high blood pressure and atrial fibrillation. Tachycardia in withdrawal may also reflect an arrhythmia, dehydration, bleeding or infection.` });
  S({ k: "11.4 Variceal bleed", t: "Vomiting blood with cirrhosis: call at once", split: .54, max: 22, left: [
    { steps: ["**Call for help** immediately", "**Protect the airway:** on the side if drowsy and vomiting", "**Two large-bore IVs**", "Expect blood, drugs, endoscopy"] },
    { box: "safety", b: "**No nasogastric tube** unless specifically ordered." }], right: [{ fig: "f5" }], src: "From the Clinical Safety box in section 11.4 of the chapter.",
    n: `Suspect a bleed in a client with cirrhosis who vomits blood or coffee-ground material, passes black tarry stool, or becomes newly tachycardic, hypotensive, pale (on darker skin, check the conjunctivae and inside the lips) or confused.

Anticipate a type and crossmatch, blood products, vasoactive medication, antibiotics and urgent endoscopy as ordered. Low platelets and a raised INR increase the bleeding risk.

The CT image shows varices at the orange arrowheads in a 62-year-old woman with cirrhosis.

Before this slide, ask chapter question 16: 300 mL of bright red blood, heart rate 124, blood pressure 92/58. What is first?` });
  S({ k: "11.2 Client teaching", t: "Going home after alcohol withdrawal", max: 22, body: [
    { cards: [{ h: "At home", c: "accent5", b: ["Do **not** stop suddenly on your own. Talk to your provider first", "Keep taking **thiamine;** eat regular meals", "Medicines can **reduce cravings.** Ask"] }, { h: "Call 911", c: "accent2", b: ["A **seizure**", "**Confusion,** or seeing things that are not there", "Chest pain; vomiting blood; **black stools**"] }], dot: true },
    { box: "teach", b: "“If you drink again and then stop suddenly, withdrawal can be worse than this time.”" }], src: "From the Patient Education box in section 11.2 of the chapter.",
    n: `Explain it in the chapter's words: "Your brain got used to alcohol. When you stopped, it became overexcited, which caused the shaking, sweating and poor sleep. The medicine replaced alcohol's calming effect for a few days while your brain settled."

Drinking less is better for health. During pregnancy, no alcohol is the only safe option.

Offer referral to ongoing alcohol use disorder care. Naltrexone, a first-line medicine, must not be given to a client who takes any opioid, because it can bring on sudden withdrawal.

Role play with chapter question 9. Mr. Martin says, "A sleeping pill with a few beers at night should be fine once I'm home." What do you say?

Points to listen for: a sleeping pill such as lorazepam together with alcohol adds to sedation and slows breathing. Talk to the provider before taking the two together or stopping either one.` });

  d.part("Opioids");
  S({ k: "11.5 The unregulated supply", t: "Nobody knows what is in it", split: .56, max: 22, left: [
    { ul: ["**Fentanyl:** tiny differences can kill", "**Nitazenes:** may need more naloxone"] },
    { cards: [{ h: "Naloxone does not reverse", c: "accent2", b: ["**Benzodiazepines** mixed into opioids", "**Xylazine** and **medetomidine:** sedation, slow heart, low blood pressure"] }], dot: true },
    { box: "canada", b: "In 2025, an average of **15 opioid deaths a day**." }], right: [{ fig: "f6" }], src: "Sources: Public Health Agency of Canada (2025, 2026); Health Canada (2025); Ontario Poison Centre (2026).",
    n: `The picture: two milligrams of fentanyl beside a U.S. one-cent coin, described by the U.S. Drug Enforcement Administration as a lethal dose for most people.

Opioid-related deaths fell 23% in 2025, to 5,608. The crisis is driven mainly by a toxic, unpredictable unregulated supply, not by heroin or diverted prescriptions.

Nitazenes are highly potent synthetic opioids. Larger or repeated naloxone doses may be needed. Xylazine is a veterinary sedative. Its wounds are severe, heal slowly and can appear away from injection sites. Medetomidine is another veterinary sedative, now found in Ontario's unregulated opioid supply. Its sedation persists after naloxone. Withdrawal can begin within 4 to 6 hours of the last use, with vomiting, tremor, a fast heart rate and severe hypertension: report these signs at once.

Before this slide, ask chapter question 26: after two doses of naloxone he breathes at 12 a minute but stays deeply sedated, heart rate 48, blood pressure 86/50. What is going on? A non-opioid sedative such as xylazine is likely contributing. Keep supporting airway, breathing and circulation.` });
  S({ k: "11.5 and 11.6 Two opposite pictures", t: "Too much opioid, or too little?", max: 20, big: true, body: [
    { table: [["", "Toxicity", "Withdrawal"], ["Consciousness", "**Drowsy to unresponsive**", "Alert, anxious, restless"], ["Breathing", "**Slow, shallow;** may stop", "Normal or fast"], ["Pupils", "**Pinpoint** (unless stimulants too)", "**Dilated**"], ["Skin and gut", "Cool, possibly blue; constipation", "Sweating, **gooseflesh,** vomiting, diarrhea"], ["Danger", "**Respiratory arrest**", "Dehydration, leaving care, later overdose"]], w: [2.6, 4.8, 4.8], less: 0 },
    { box: "safety", h: "Sedation usually comes first", b: "Falls asleep mid-sentence? **Hold the next opioid and notify,** even if the respiratory rate is acceptable." }], src: "From Table 11.7 and the Clinical Safety box in section 11.5 of the chapter.",
    n: `Heart rate and blood pressure are low or normal in toxicity and high in withdrawal.

Opioids blunt the breathing centre's response to carbon dioxide. Rising carbon dioxide deepens sedation, which slows breathing further. On supplemental oxygen, SpO₂ may stay normal while carbon dioxide rises. SpO₂ can also read falsely high in people with darker skin; look for grey or bluish lips, gums, tongue and nail beds. End-tidal CO₂ monitoring detects this earlier. Benzodiazepines, gabapentinoids, antihistamines and alcohol multiply the risk.

Withdrawal is measured with the COWS, 11 items scored by the nurse: 5 to 12 mild, 13 to 24 moderate, 25 to 36 moderately severe, more than 36 severe. Rate an item only if it seems related to withdrawal.

After a time without opioids, tolerance falls. A return to the usual amount can kill.

Activity (chapter question 34): sort six clients by the state each one suggests.` });
  S({ k: "11.5 Responding to toxicity", t: "Breathe for them first. Then give naloxone", max: 22, split: .54, left: [
    { steps: ["**Shout,** firm sternal rub. Call a code or rapid response", "**Breathing and pulse** together, 10 seconds. No pulse? **CPR**", "**Open the airway; bag-mask** with oxygen", "**Naloxone,** as ordered", "**Keep watching:** toxicity can return"] }], right: [
    { box: "key", h: "The goal of naloxone", b: "**Adequate breathing,** not full wakefulness" },
    { box: "safety", h: "Too much, too fast", b: "Sudden withdrawal: vomiting, agitation, a fast heart" },
    { box: "meds", h: "After the last IV or IM dose", b: "Observe for at least **6 hours**" }], src: "Sources: Centre intégré universitaire de santé et de services sociaux de la Capitale-Nationale (n.d.); Heart and Stroke Foundation of Canada (2025).",
    n: `Suction if needed. Without IV access, give intramuscular or intranasal naloxone [opioid antagonist]. Naloxone is not a substitute for breathing support. If there is no pulse, start CPR: naloxone must not delay or interrupt it. Recheck the pulse often.

The 6 hours come from Quebec's antidote guidance. After a sustained-release opioid was swallowed, the observation period is at least 12 hours. Naloxone can wear off before the opioid does.

Take-home kits: nasal spray 4 mg/0.1 mL, one spray in one nostril, and a second dose in the other nostril with a new device if there is no response after 2 to 3 minutes; or 0.4 mg/1 mL for injection into the thigh or upper arm muscle. No prescription is needed in suspected opioid overdose emergencies.

If the client wakes in withdrawal, explain what happened, keep them safe, and notify the prescriber so it can be treated.

Advanced, optional for PN students: the Quebec adult range is 0.1 to 0.4 mg IV every 2 to 3 minutes as needed. For suspected opioid dependence, start at 0.04 to 0.05 mg IV and titrate upward.

Simulation (chapter question 33): slumped in a chair, blue lips, pinpoint pupils, strong pulse. Call out the steps in order.` });
  S({ dark: true, k: "Ms. Thompson · Case 2, 40 minutes after naloxone", t: "“I'm leaving. I can't do this.”", max: 22, body: [
    { vit: [["COWS", "16", "", "bad"], ["Heart rate", "112", "", "bad"], ["Blood pressure", "150/92", "", "bad"], ["Resp. rate", "18", "was 4"], ["SpO₂", "96%", "room air"]] },
    { p: "Leah Thompson, 32, has an infected heart valve and needs **six weeks** of IV antibiotics. She uses fentanyl daily. She is vomiting, sweating, yawning and pacing." },
    { box: "ask", b: "What has caused this? She has left hospital twice before. What would you say to her right now?" }],
    n: `On day 2 she was found on the bathroom floor: respirations 4 with gurgling, blue lips, pinpoint pupils, pulse 52. She was ventilated and given naloxone. She has gooseflesh and dilated pupils. She left hospital twice before "because of dope sickness."

Answers (chapter questions 22 and 23): naloxone pushed the opioid off her receptors, which precipitated withdrawal. The best response: "What you're feeling can be treated today, and the team is ready to start. What would help you stay?" It names the problem, offers treatment and gives her a choice. If you doubt her capacity, for example from intoxication, delirium or low oxygen, stay with her and notify the provider urgently. If she is capable and still leaves, explain the risks without threats, offer a naloxone kit and follow-up, and document.

She stayed. In week 5 she is stable on buprenorphine-naloxone 16 mg daily, and her wound is healing.` });
  S({ k: "11.5 SBAR", t: "After an overdose on the unit", max: 20, big: true, body: [
    { table: [["SBAR", "What the RN says"], ["Situation", "“… Twenty minutes ago he was found unresponsive in the bathroom with a respiratory rate of 4 and pinpoint pupils. We gave 0.4 mg naloxone IM and bag-mask ventilation. …”"], ["Background", "“… He reports daily fentanyl use and is not on opioid agonist treatment.”"], ["Assessment", "“… He is now in moderate withdrawal, with a COWS score of 14, and is asking to leave.”"], ["Recommendation", "“Please assess him within the hour and consider an addiction medicine consult to start opioid agonist treatment today. …”"]], w: [2.6, 9.2], less: 0 },
    { box: "ask", h: "Your turn", b: "He is awake and breathing well. Why is this call still urgent?" }], src: "From section 11.5 of the chapter.",
    n: `The rest of the call. Situation: "This is the RN on 5 West calling about Mr. T., 34, in room 12. ... He is now awake and breathing 16 per minute, SpO₂ 95% on room air." Background: "He was admitted three days ago with a right forearm abscess on IV antibiotics." Assessment: "I think this was opioid toxicity from fentanyl he used on the unit." Recommendation: "Can we also have continuous SpO₂ monitoring and a take-home naloxone kit?"

Why urgent: toxicity can return as the naloxone wears off, he is in withdrawal, and he may leave untreated.

Who does what: the RN or RPN at the bedside recognizes the emergency, ventilates, gives naloxone under the order or directive, and monitors. The RN coordinates escalation with the team. The client decides on treatment goals.

Activity: in pairs, make the call.` });
  S({ k: "11.6 Opioid agonist treatment (OAT)", t: "Start it here, and never leave a gap", split: .56, max: 22, left: [
    { ul: ["First choices: **buprenorphine** or **methadone**", "“Detox” **alone** should not be offered: relapse, illness and death increase afterward"] },
    { box: "meds", h: "Buprenorphine: right time, right place", b: "Too early can cause **sudden withdrawal**. Check the COWS. It dissolves **under the tongue**." },
    { box: "safety", h: "Methadone builds up for days", b: "Check **sedation and breathing**." }], right: [{ fig: "f9" }], src: "Source: Yakovenko et al. (2024).",
    n: `Buprenorphine [partial opioid agonist] binds tightly but activates only partly, so its effect on breathing has a ceiling. A standard start waits for at least moderate withdrawal on the COWS. Low-dose initiation starts very small doses while the client continues a full agonist, so no withdrawal period is needed. Do not swallow or chew the film or tablet. Hold and notify for excessive sedation per order.

Naloxone in the product discourages injection. Under the tongue, very little is absorbed.

Methadone [opioid agonist] is high-alert: a long, variable half-life causes delayed toxicity, especially in the first week and after dose increases. Check sedation and respiratory rate, and hold for sedation per order and notify. Verify the dose and the last dispensed dose with the community pharmacy. Ask whether doses were missed and report them before you give the dose: Canadian guidance has the prescriber lower methadone after 3 missed doses in a row and adjust buprenorphine after 6 or more missed days. ECG for QTc as ordered. Sedation adds to that of benzodiazepines, alcohol and gabapentinoids.

Slow-release oral morphine is second line. Swallow capsules whole unless the product allows sprinkling. Crushing or chewing releases the full dose at once.

Psychosocial support can be offered but should not be mandatory.

Before this slide, ask chapter question 29: a woman with a broken femur uses fentanyl daily and wants help to stop. What plan fits the guideline?` });
  d.q("q25", { k: "11.6 Check your understanding", t: "What should the nurse do first?", why: [["D", "It prevents both a double dose and a missed dose"], ["Not A", "She has had today's dose; another risks overdose"], ["Not B", "Treatment should continue without a gap"], ["Not C", "No part doses without checking and an order"]],
    na: `Methadone is a high-alert medication that accumulates.

The same step applies to buprenorphine-naloxone: verify the last community dose with the dispensing pharmacy before giving it.` });
  S({ k: "11.6 Acute pain", t: "On opioid treatment and in pain? Treat both", max: 22, body: [
    { cards: [{ h: "Keep", c: "accent5", b: ["**Continue OAT.** It is **not** the pain treatment"] }, { h: "Add", c: "accent3", b: ["Scheduled acetaminophen, an anti-inflammatory if safe, ice", "**Short-acting opioids** as ordered"] }, { h: "Watch", c: "accent2", b: ["Pain and **sedation** before and after each dose", "RR, SpO₂"] }], dot: true },
    { box: "key", b: "**Believe the pain.** People with opioid use disorder often need **more** opioid, not less." }], src: "Source: Health Quality Ontario (2018).",
    n: `The reasons are tolerance and greater pain sensitivity. Methadone doses can be divided and given every 8 to 12 hours to improve pain relief. Communicate any change to the original prescriber. Regional anesthesia and positioning also help.

Hydromorphone [opioid agonist] is high-alert with look-alike concentrations. Hold it if the client is sedated, per order.

Injection-related infections: skin bacteria cause cellulitis, abscesses, bone and joint infection and endocarditis. The tricuspid valve is commonly involved, and fragments can travel to the lungs, causing cough and chest pain.

Practice story. Ms. K., 29, needed six weeks of antibiotics and had left two hospitals within 48 hours. This time buprenorphine-naloxone was started at a low dose on admission. The RPN noticed that her pain was worse in the evenings, so her analgesia schedule was moved. She finished. She said, "Nobody treated me like I was going to steal something."

Before this slide, ask chapter question 30: what is the best plan the day after ankle surgery?` });

  d.part("Stimulants, tobacco and cannabis");
  S({ k: "11.7 Stimulant toxicity", t: "Everything runs too fast and too hot", split: .56, max: 22, left: [
    { ul: ["**Agitated,** paranoid, large pupils, **sweating**", "Fast heart, high blood pressure", "**Chest pain?** Treat as a possible heart attack: ECG, call"] },
    { cards: [{ h: "Do", c: "accent5", b: ["**Quiet room,** few people", "**Take the temperature early.** If high, cool quickly", "**Benzodiazepine** as ordered", "Fluids; watch for **dark urine**"] }], dot: true }], right: [{ fig: "f10" }], src: "Source: Chary (2026a).",
    n: `Cocaine's effects are intense and short. Methamphetamine lasts many hours. The sweating helps you tell this from anticholinergic toxicity, in which the skin is hot and dry.

Heat and exertion break down muscle (rhabdomyolysis). This releases potassium, myoglobin and creatine kinase and injures the kidneys. Monitor the heart rhythm continuously as ordered, report raised potassium, creatinine or creatine kinase, and keep strict intake and output. Dangers: ischemia, aortic dissection, arrhythmia, stroke, seizures.

Notify the provider immediately for a high temperature. Cool with ice packs or a cooling device, remove blankets, and give cool IV fluids as ordered. Watch RR and SpO₂ after a benzodiazepine, especially if opioids may be involved. Struggling against restraint without sedation may add to heat and muscle breakdown. Acetaminophen and other antipyretics do not help. For chest pain, follow acute coronary syndrome protocols as ordered. After cocaine, expect a benzodiazepine first, then nitroglycerin if needed; beta-blockers are avoided in cocaine toxicity. For a seizure, protect the airway, time it, notify, and give a benzodiazepine as ordered. Check glucose. Never use a urine drug screen alone to make a decision or to judge the client.

Stimulant withdrawal is real: symptoms typically start within 24 hours of the last use. After a binge people "crash," with exhaustion and low mood. Ask directly about thoughts of suicide.

Before this slide, ask chapter question 31: temperature 40.1 °C, heart rate 142, creatine kinase 8,400. What do you anticipate?` });
  S({ k: "11.8 Tobacco", t: "Irritable on day one? Think nicotine", split: .56, max: 22, left: [
    { ul: ["Starts **within hours** of the last cigarette", "Can be mistaken for alcohol withdrawal or delirium"] },
    { cards: [{ h: "Nicotine replacement", c: "accent5", b: ["**Patch:** steady level all day", "**Gum, lozenge, spray:** sudden cravings", "New site daily. **Old patch off**"] }], dot: true },
    { box: "safety", b: "Nausea, dizziness, palpitations: the dose **may be too high**." }], right: [{ fig: "f11" }], src: "Source: CorHealth Ontario (2017).",
    n: `Signs: irritability, anxiety, restlessness, poor concentration, low mood, increased appetite, poor sleep and strong cravings.

Tobacco causes more substance-related deaths in Canada than any other substance. Most of the harm comes from smoke, not from nicotine.

A sample Ontario medical directive starts a 14 mg patch daily for up to 9 cigarettes a day, 21 mg for 10 to 29, and 28 mg (a 21 mg patch plus a 7 mg patch) for 30 or more. Label it with date, time and initials. Check for and remove the old patch with every transdermal drug. With opioid patches such as fentanyl, a patch left on, or a patch exposed to heat, can cause toxicity. Clean, dry, hairless skin. Remove it before MRI if the product contains metal. Ask the prescriber about removing it at night if vivid dreams disturb sleep. Gum: chew and park, and avoid acidic drinks just before use.

The Ottawa Model documents every patient's smoking status, treats in hospital and follows up after discharge. Readmission rates were lower at 30 days and at one year (Mullen et al., 2017).

Before this slide, ask chapter question 35: she smoked 6 a day and has a 21 mg patch. She is nauseated, dizzy and has palpitations.` });
  S({ k: "11.8 Cannabis", t: "Heavy use can cause the vomiting", max: 22, body: [
    { cards: [{ h: "Intoxication", c: "accent4", b: ["Panic, fast heart, psychosis", "**Edibles act late,** so people take more"] }, { h: "Hyperemesis syndrome", c: "accent2", b: ["Repeated vomiting after **heavy, long-term use**", "Only **stopping cannabis** ends it"] }, { h: "Withdrawal", c: "accent3", b: ["Irritable, poor sleep, no appetite", "Usually mild"] }], dot: true },
    { box: "teach", b: "Ask every adult **directly and privately,** including about vaping and edibles." }], src: "Sources: Renard (2026); Seabrook and Gilliland (2025).",
    n: `Psychosis is more likely with high-potency products or edibles. Intoxication also causes anxiety and poor coordination.

Hyperemesis syndrome has three phases: nausea and morning discomfort, when people often use more cannabis thinking it will help; intense vomiting and dehydration, when hot showers or baths bring temporary relief; and recovery once cannabis is stopped entirely. Care: fluids, electrolytes, comfort and teaching.

Withdrawal appears in the first days of admission in people who use daily. Vivid dreams and anxiety are common.

Ask about frequency and potency.

Before this slide, ask chapter question 36: a third visit in two months with severe vomiting and a normal lipase. Which question would you ask?` });
  S({ k: "11.8 Safe transitions", t: "Going home is the most dangerous point", max: 22, split: .5, left: [
    { cards: [{ h: "Before they leave", c: "accent3", b: ["**Naloxone kit** and teaching", "**OAT:** dose, last dose time, pharmacy", "Nicotine supply, alcohol care, wound follow-up"] }], dot: true },
    { box: "safety", h: "Why", b: "Tolerance falls **within days**. The usual amount could stop their breathing." }], right: [
    { cards: [{ h: "Teach", c: "accent5", b: ["“Start with **much less** and go slowly.”", "“Try **not to use alone**.”", "**Missed OAT doses?** Call before restarting"] }], dot: true },
    { box: "teach", h: "Call 911", b: "Cannot be woken; very slow or no breathing; blue or grey lips; gurgling or snoring sounds" }], src: "From section 11.8 of the chapter.",
    n: `Offer a kit to every client who uses opioids or who might be around someone who does. Communicate any OAT dose change to the original prescriber. A gap of even a day or two can mean withdrawal, a return to unregulated opioids and loss of a place in a program.

Arrange social supports with the client: housing, income, food, peer or cultural supports, including Indigenous patient navigators where the client wishes.

The chapter's words: "While you were here, your body got used to less opioid. Your usual amount could now stop your breathing. If you use, start with much less and go slowly." "If you do, tell someone who can check on you, or use a supervised consumption or overdose prevention site if one is near you." "Drug checking services can test a sample." "Show the people around you where it is and how to use it."

While waiting for 911: give naloxone, support breathing, and stay with them.

Discuss chapter question 25: Ms. Thompson has been taking 16 mg daily, but her discharge prescription says 8 mg. What do you do?` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: write one label you have heard or used about a client. Rewrite it as something you could chart.

For next time: Case 1 and Case 2 online, and the practice questions for sections 11.1 to 11.8.`);
  d.closing(["American Society of Addiction Medicine", "Bayard", "Canadian Centre on Substance", "Canadian Research", "Canadian Substance Use Costs and Harms Scientific Working Group. (2026)", "Centre int", "Chary, M. (2026a)", "College of Nurses of Ontario. (2026c)", "College of Nurses of Ontario. (2026b)", "CorHealth", "First Nations", "Galvin", "Health Canada. (2025)", "Health Quality", "Heart and Stroke", "Maldonado", "Mullen", "Ontario Ministry", "Ontario Poison", "Paradis", "Patient Restraints", "Public Health Agency of Canada. (2025)", "Public Health Agency of Canada. (2026", "Renard", "Seabrook", "Sullivan", "Wood", "Yakovenko"]);
};
