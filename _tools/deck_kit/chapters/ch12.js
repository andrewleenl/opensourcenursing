// Chapter 12. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch12_.*\.pptx$/.test(f));
exports.caps = {};
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f6", topics: ["How oxygen gets in and carbon dioxide gets out", "Hypoxemia, hypercapnia and respiratory failure", "Assessment, pulse oximetry and blood gases", "Oxygen to a target, tracheostomy care and home oxygen"],
    n: `Welcome to Chapter 12. Every shift, you will care for a client who is not getting enough oxygen in, not getting enough carbon dioxide out, or both.

The first signs often appear at the bedside before any laboratory result: a respiratory rate that creeps up, a client who cannot finish a sentence, or a family member who says "he just isn't himself."

We follow Daniel Morin, 68, on the first day after bowel surgery, and later Grace Mensah, 54, who has pneumonia.

The picture is a wrist-worn pulse oximeter. Before you trust the number, check that the waveform is strong and regular and that the reading matches the client's palpated pulse.

Timing for two hours: normal breathing and hypoxemia, about 25 minutes; hypercapnia and respiratory failure, about 35; assessment and diagnostics, about 25; oxygen, airway care and home oxygen, about 35.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Explain what causes **hypoxemia and hypercapnia**", "Do a **focused respiratory assessment**", "Read **SpO₂, blood gases** and capnography trends", "Give oxygen **to a target,** and safe tracheostomy care", "Know when the **RPN consults the RN;** use SBAR", "Teach airway clearance and **home oxygen safety**"], cols: 2 }],
    n: `In full, the chapter asks you to: explain how ventilation, diffusion, perfusion and transport keep oxygen and carbon dioxide normal; perform and document a focused respiratory history and physical assessment, including work of breathing, level of consciousness and sedation; interpret pulse oximetry, arterial blood gases, capnography trends and basic imaging and spirometry reports, including the effect of skin pigmentation on pulse oximetry; select, apply and titrate oxygen devices to a prescribed target; differentiate RN and RPN responsibilities and communicate deterioration using SBAR; and teach airway clearance, incentive spirometry and safe home oxygen use.

Going Deeper boxes are required for RN students and optional for PN students. Advanced boxes are optional for PN students.` });
  S({ dark: true, k: "Mr. Morin · Case 1, 1400, first day after surgery", t: "Doing well, but look at his history", max: 22, body: [
    { vit: [["Resp. rate", "18"], ["SpO₂", "91%", "target 88–92%"], ["Oxygen", "1 L/min", "nasal cannula"], ["Sedation (POSS)", "2", "easily roused"], ["Pain", "5/10", "worse coughing"]] },
    { p: "Daniel Morin, 68, has a **hydromorphone PCA** after a laparotomy. He has **COPD** and **sleep apnea** and rarely uses his CPAP. He avoids deep breaths." },
    { box: "ask", b: "What could go wrong with his breathing tonight? Which parts of his history make you say so?" }],
    n: `Hydromorphone [opioid agonist]. PCA is patient-controlled analgesia. POSS is the Pasero Opioid-induced Sedation Scale.

He had an open right hemicolectomy for colon cancer. He has 40 pack-years, quit five years ago, and has hypertension and obesity (BMI 34). His usual SpO₂ at rest is 89 to 92%, and he does not use home oxygen. T 37.6 °C, HR 92, BP 138/82. He is slightly drowsy, easily roused and fully oriented. Breath sounds are diminished at both bases. His best incentive spirometer volume is 750 mL, down from 2,000 mL before surgery. Hemoglobin 118 g/L (LOW). His wife is Claire.

Answer (chapter question 1): untreated sleep apnea together with an opioid PCA, on top of his COPD, puts him at greatest risk of opioid-induced respiratory depression. Most events occur in the first 24 hours after surgery. Shallow breathing also puts him at risk of atelectasis.` });

  d.part("Oxygen in, carbon dioxide out");
  S({ k: "Introduction", t: "Four linked jobs. Name the one that failed", split: .55, max: 22, left: [
    { steps: ["**Ventilation:** air moves in and out. This clears **carbon dioxide**", "**Diffusion:** gases cross the thin membrane", "**Perfusion:** blood flows past the alveoli", "**Transport:** hemoglobin carries oxygen"] },
    { box: "key", b: "If alveolar ventilation **halves,** PaCO₂ roughly **doubles**." }], right: [{ fig: "f1" }], src: "From the introduction to the chapter.",
    n: `Name the process that has failed, and you can usually predict what will help.

About 150 mL of each breath stays in the conducting airways and does not exchange gas. This is why rapid, shallow breathing is inefficient. Gas exchange happens in the smallest bronchioles and about 300 million alveoli. Surfactant keeps small alveoli from collapsing.

Quiet inspiration is work by the diaphragm. Quiet expiration is passive. Accessory muscle use at rest cannot go on forever: fatigue is one of the final steps before ventilatory failure.

Air and blood must reach the same alveoli. Good blood flow with poor ventilation is a low V/Q: a mucus plug, pneumonia, collapse after surgery. No ventilation at all is a shunt. Good ventilation with poor blood flow is a high V/Q: pulmonary embolism, low cardiac output.

Opioids, benzodiazepines, alcohol, anesthetics and brain injury blunt the medulla's response to carbon dioxide.` });
  S({ k: "Introduction", t: "Below about 90%, saturation falls off a cliff", split: .5, max: 22, left: [
    { ul: ["**Flat part:** large falls in PaO₂ barely change SpO₂", "**Steep part:** small changes cause **large falls**"] },
    { stat: "90%", b: "saturation is about a PaO₂ of **60 mmHg**" },
    { box: "key", b: "97% drifting to 92% is **not** a small change." }], right: [{ fig: "f4" }], src: "From the introduction to the chapter.",
    n: `A client who has drifted from 97% to 92% may have lost a large amount of PaO₂ and is close to the edge of the cliff. A PaO₂ of 60 mmHg defines hypoxemic respiratory failure.

PaO₂ is oxygen dissolved in arterial blood. SaO₂ is the percentage of hemoglobin sites carrying oxygen. SpO₂ is the oximeter's estimate.

Oxygen delivery also depends on hemoglobin and cardiac output. A client with 98% saturation but a hemoglobin of 60 g/L may still have tissue hypoxia.

Normal adult values at sea level on room air: pH 7.35 to 7.45; PaCO₂ 35 to 45 mmHg; PaO₂ 80 to 100 mmHg; arterial bicarbonate 22 to 26 mmol/L; SaO₂ 94 to 99%; respiratory rate 12 to 20; hemoglobin 120 to 160 g/L for females and 140 to 180 g/L for males. Use your agency's ranges.` });

  d.part("Hypoxemia");
  S({ k: "12.1 Hypoxemia and tissue hypoxia", t: "A normal PaO₂ does not mean the tissues are fine", max: 20, big: true, body: [
    { p: "**Hypoxemia:** too little oxygen in arterial **blood**. **Hypoxia:** too little oxygen in the **tissues**." },
    { table: [["Type of hypoxia", "What is wrong", "Example"], ["**Hypoxemic**", "Arterial blood carries too little oxygen", "Pneumonia, opioids"], ["**Anemic**", "Too little working hemoglobin", "Bleeding, **carbon monoxide**"], ["**Circulatory**", "Blood does not arrive fast enough", "Shock, heart failure"], ["**Histotoxic**", "Cells cannot use the oxygen", "Cyanide, some severe sepsis"]], w: [2.8, 5.2, 4.2], less: 0 }], src: "From section 12.1 of the chapter.",
    n: `A PaO₂ below 60 mmHg, or an SpO₂ below about 90%, is generally treated as clinically significant hypoxemia.

Risk factors. Not modifiable: older age, genetic lung conditions, past lung injury, neuromuscular disease. Modifiable: smoking and vaping, obesity and sleep apnea, immobility and shallow breathing after surgery, opioids, benzodiazepines or alcohol, uncontrolled heart failure or lung disease, and missed vaccines. Social: low income, crowded or poorly ventilated housing, workplace dust and smoke, wildfire smoke, distance from care, and racism in health care that delays care-seeking.

Chronic hypoxemia leads to pulmonary hypertension, right-sided heart failure and extra red cells. Clubbing develops in some chronic lung and heart diseases. COPD alone does not cause it, so report new clubbing.

Ask: a client with carbon monoxide poisoning has an SpO₂ of 98%. Can you trust it? No. Hemoglobin bound to carbon monoxide reads as oxygenated.` });
  S({ k: "12.1 Five mechanisms", t: "How they respond to oxygen is a clue", max: 20, big: true, body: [
    { table: [["Mechanism", "Think of", "Give oxygen and"], ["Low inspired oxygen", "Altitude, an **empty tank**", "It corrects readily"], ["**Hypoventilation**", "Opioids, weak muscles", "SpO₂ improves, but **CO₂ keeps rising**"], ["**V/Q mismatch** (most common)", "COPD, asthma, pneumonia, embolism", "It usually improves with modest oxygen"], ["**Shunt**", "Dense pneumonia, ARDS, collapse", "It responds **poorly,** even to high levels"], ["Diffusion problem", "Fibrosis, emphysema", "It improves"]], w: [3.6, 4.2, 4.4], less: 0 },
    { box: "safety", b: "Still 86% on a non-rebreather? That needs **urgent escalation**." }], src: "Source: Sarkar et al. (2017).",
    n: `ARDS is acute respiratory distress syndrome.

Compare two clients. With mild pneumonia and V/Q mismatch, saturation may rise from 88% to 94% on 2 L/min by nasal cannula. With a large shunt from consolidated lung, it may stay at 86% despite a non-rebreather mask.

In hypoventilation, oxygen hides the problem.

Going Deeper, RN required and PN optional: the A–a gradient compares alveolar oxygen with arterial oxygen. In opioid toxicity it is normal: the lungs work, but the client is not breathing enough, so they need naloxone [opioid antagonist] and stimulation. In pneumonia it is markedly raised: the lungs are failing to transfer oxygen. The chapter has both worked examples.

Before this slide, ask chapter question 14: a dense left lower lobe pneumonia with an SpO₂ of 85% on 15 L/min. Which mechanism?` });
  S({ k: "12.1 What you will see", t: "Early signs are the body coping. Late signs are failure", max: 22, body: [
    { cards: [{ h: "Early", c: "accent5", b: ["**Rising respiratory rate**", "Fast heart rate", "Restless, anxious"] }, { h: "Struggling", c: "accent4", b: ["Neck muscles, **tripod**", "**Short phrases**", "New **confusion**"] }, { h: "Late: call now", c: "accent2", b: ["Blue lips and tongue", "**Slow heart rate**", "Drowsy, hard to rouse"] }], dot: true },
    { box: "key", b: "Newly confused or drowsy? Check **respiratory rate, SpO₂ and sedation** first." }], src: "From section 12.1 and Table 12.5 of the chapter.",
    n: `A rising respiratory rate is often the first sign. Count for a full 60 seconds and compare with the trend.

The steps: arterial oxygen falls; chemoreceptors increase the drive to breathe, and heart rate and cardiac output rise; that extra work uses more oxygen, which can trigger ischemia in coronary disease; tissues switch to anaerobic metabolism and make lactate; then compensation fails. Bradycardia in a hypoxemic adult is a pre-arrest sign: call the rapid response or code team and support the airway and ventilation.

Restlessness: do not put it down to "sundowning" or give a sedative first. Accessory muscles: sit the client up, give oxygen to the prescribed target, and escalate if the work of breathing is increasing. Also report rising lactate and falling urine output.

Older adults have a blunted response to low oxygen and high carbon dioxide. The first sign is often new confusion or a fall.` });

  d.part("Hypercapnia");
  S({ k: "12.2 Hypercapnia", t: "High carbon dioxide: is it new?", max: 22, body: [
    { p: "**Hypercapnia** is a PaCO₂ **above 45 mmHg**. It almost always means that too little air is reaching the alveoli." },
    { cards: [{ h: "Acute", c: "accent2", b: ["Minutes to hours", "**pH falls**", "Oversedated with opioids"] }, { h: "Chronic", c: "accent3", b: ["Kidneys keep bicarbonate", "**pH near normal**", "Severe, stable COPD"] }, { h: "Acute on chronic", c: "accent4", b: ["Bicarbonate already high", "**pH falls anyway**", "COPD flare, or **too much oxygen**"] }], dot: true },
    { box: "key", b: "What matters is the change from **their** baseline, and above all the **pH**." }], src: "From section 12.2 of the chapter.",
    n: `When the rise in PaCO₂ lowers arterial pH below 7.35, the client has respiratory acidosis.

A client with chronic hypercapnic COPD may have a PaCO₂ of 55 mmHg, a bicarbonate of 32 mmol/L and a pH of 7.37. This client is compensated. Aggressive treatment of "the number" would be harmful.

Oxygen is never withheld from a hypoxemic client because they have COPD. It is titrated to a lower target, usually 88 to 92%, in clients at risk of hypercapnic respiratory failure (O'Driscoll et al., 2017).

Going Deeper, RN required and PN optional: the old explanation, that oxygen removes a hypoxic drive so the client stops breathing, is incomplete (Abdo & Heunks, 2012). High-concentration oxygen reopens vessels to poorly ventilated alveoli and worsens V/Q mismatch. Fully oxygenated hemoglobin carries less carbon dioxide (the Haldane effect). High oxygen also washes out nitrogen, so alveoli collapse.` });
  S({ k: "12.2 Causes", t: "Won't breathe, can't breathe, or blocked", max: 22, body: [
    { cards: [{ h: "Won't breathe", c: "accent2", b: ["**Opioids,** benzodiazepines, alcohol", "Stroke, brain injury"] }, { h: "Can't breathe", c: "accent4", b: ["Weak muscles or nerves", "**Painful incision,** rib fractures, obesity"] }, { h: "Airways and lungs", c: "accent3", b: ["COPD, severe asthma", "**Sleep apnea,** obstruction"] }], dot: true },
    { box: "safety", h: "Highest risk with opioids: the first 24 hours after surgery", b: "Sleep apnea, heart or lung disease, older age, new to opioids, weak kidneys, other sedating drugs" }], src: "Source: Gupta et al. (2018), for sleep apnea, heart or lung disease and the first 24 hours.",
    n: `Neuromuscular causes: spinal cord injury, Guillain–Barré syndrome, myasthenia gravis, muscle relaxant left over after surgery, and severe low potassium or phosphate. Chest wall and abdominal causes: tight abdominal binders and abdominal distension as well.

Most opioid-induced events occur within the first 24 hours after surgery, and sleep apnea, cardiac disease and respiratory disease raise the risk (Gupta et al., 2018). Other sedating drugs include benzodiazepines, gabapentinoids, sedating antihistamines and alcohol.

Why it spirals: carbon dioxide builds up, pH falls, vessels in the brain dilate and cause headache, and then the brain itself is depressed. This CO₂ narcosis reduces the drive to breathe even more. The cycle ends in respiratory arrest if no one interrupts it.

Ask: how many of these risks does Mr. Morin have?` });
  S({ k: "12.2 Clinical safety", t: "A normal SpO₂ does not mean they are breathing well", max: 22, split: .48, left: [
    { cards: [{ h: "Look for", c: "accent4", b: ["**Slow, shallow** breaths, pauses", "**Drifts off** mid-sentence", "Headache; warm, flushed skin", "Loud snoring, then silence"] }], dot: true },
    { box: "key", b: "**Sedation** usually comes before slow breathing." }], right: [
    { box: "safety", h: "Drowsy with a falling SpO₂?", b: "Do **not** just turn up the oxygen. **Stimulate,** ask for deep breaths, **stop the opioid infusion or PCA,** call for help." },
    { box: "teach", h: "PCA", b: "**Only the client** presses the button." }], src: "Sources: Nisbet and Mooney-Cotter (2009); Government of Alberta (n.d.).",
    n: `Pulse oximetry measures oxygenation, not ventilation. On oxygen, SpO₂ can stay normal while carbon dioxide rises. By the time saturation falls, the client may be close to respiratory arrest.

Assess sedation and the rate and depth of breathing before and after every opioid dose. Use a validated scale such as the POSS, as your agency directs. Hold the opioid and notify the prescriber for unacceptable sedation. On the POSS, S, 1 and 2 are acceptable. Level 3 (frequently drowsy, drifts off during conversation) and level 4 (somnolent, little or no response) are unacceptable. At level 4, stop the opioid, call for help, stay with the client, support breathing and give naloxone per order or directive.

PCA: a client who becomes too sleepy to press it does not get more opioid. That is the pump's built-in safety check. When a family or staff member presses it, that check is lost.

Where capnography is available, a rising end-tidal CO₂ trend or a falling respiratory rate warns earlier than pulse oximetry. A flapping tremor of the hands can appear in severe cases.` });
  S({ dark: true, k: "Mr. Morin · 2200", t: "“Sleeping really deeply”", max: 22, body: [
    { vit: [["Resp. rate", "8", "shallow, pauses", "bad"], ["Sedation (POSS)", "3", "drifts off", "bad"], ["SpO₂", "96%", "target 88–92%", "bad"], ["Oxygen", "6 L/min", "was 1", "bad"], ["PCA doses", "9", "in 2 hours", "bad"]] },
    { p: "His oxygen alarm sounded at 87%, so his wife and the care provider **turned it up**. Claire also **pressed his PCA button** when he grimaced in his sleep." },
    { box: "ask", b: "His SpO₂ is higher than it was at 1400. Is he better? What is the first thing you do?" }],
    n: `HR 104, BP 156/88. Skin warm, flushed and sweaty. Pupils small and equal. The care provider is an unregulated care provider (UCP).

Answers (chapter questions 4 to 9). He is worse. The SpO₂ is above his target and does not measure his breathing. The best explanation is acute hypercapnia from opioid-induced hypoventilation. The most important cue is breathing of 8 a minute with pauses, in a client who needs a loud voice to rouse.

First: pause the PCA and stimulate him to breathe while supporting his airway. Then raise the head of the bed, coach slow deep breaths, turn the oxygen down in steps toward 88 to 92%, and stay with him with continuous monitoring. The RN calls the most responsible provider. Do not remove the oxygen completely: stopping it suddenly can cause a rapid, dangerous fall in saturation.

To the UCP (chapter question 3): "I'll assess him now. Next time the alarm sounds, please come and get me instead of changing his oxygen."

Blood gas at 2205 on 6 L/min: pH 7.26, PaCO₂ 68 mmHg, bicarbonate 30 mmol/L, PaO₂ 86 mmHg. This is acute-on-chronic respiratory acidosis (chapter question 12).` });
  S({ k: "12.2 Naloxone", t: "He woke up at 2245. Is he safe?", max: 20, big: true, body: [
    { table: [["Time", "Resp. rate", "POSS", "What happened"], ["2207", "8", "3", "Naloxone 0.1 mg IV; repeated at 2210"], ["**2245**", "**16**", "**2**", "Awake and talking, pain 6/10"], ["2315", "13", "2", "SpO₂ 90% on 1 L/min"], ["**2345**", "**9**", "**3**", "**Drowsy again.** No opioid since 2200"]], w: [1.6, 2, 1.6, 7], less: 0 },
    { box: "meds", h: "Naloxone [opioid antagonist]", b: "**Small, repeated doses** restore breathing without removing all pain relief. Too much, too fast: severe pain, vomiting, high blood pressure." },
    { box: "ask", b: "What explains 2345? What do you do now?" }], src: "Source: Hikma Canada Limited (2022). Record from Case 1.",
    n: `Answer (chapter question 10): naloxone often wears off sooner than the opioid it reverses, so respiratory depression returns. Keep monitoring sedation and respiratory rate after the client wakes, and repeat the dose per the order or directive.

For postoperative opioid depression, 0.1 to 0.2 mg IV every 2 to 3 minutes until breathing and alertness are adequate. Many hospitals dilute a 0.4 mg ampoule with 9 mL of 0.9% sodium chloride, to make 10 mL of 0.04 mg/mL (Centre intégré universitaire de santé et de services sociaux de la Capitale-Nationale, n.d.).

Calculation (chapter question 11): 0.1 mg ÷ 0.04 mg/mL = 2.5 mL.

Other effects of abrupt full reversal: agitation, tachycardia and, rarely, pulmonary edema. In physical dependence it causes withdrawal.

Authority: giving naloxone by injection or inhalation normally requires an order or directive. An emergency exception may apply, depending on the practice environment (College of Nurses of Ontario, n.d.-b).

Next morning: pH 7.36, PaCO₂ 50 mmHg, with a lower PCA dose, continuous oximetry and capnography, his own CPAP machine, and PCA teaching for both of them.` });

  d.part("Respiratory failure");
  S({ k: "12.3 Acute respiratory failure", t: "Two types, two problems, two targets", max: 20, big: true, body: [
    { table: [["", "Type 1: hypoxemic", "Type 2: hypercapnic"], ["Blood gas", "PaO₂ **below 60,** PaCO₂ normal or low", "PaCO₂ **above 45** with pH **below 7.35**"], ["Problem", "Oxygen cannot reach the **blood**", "Not enough air **moves**"], ["Think of", "Pneumonia, edema, ARDS, embolism", "COPD flare, opioids, weak muscles, tiring asthma"], ["Usual first target", "**92–96%** for most", "**88–92%** if at risk"]], w: [2.4, 4.9, 4.9], less: 0 },
    { box: "judgment", b: "Catch the client while they are **still compensating**. When reserve runs out, muscles tire and CO₂ rises." }], src: "Sources: Beasley et al. (2015); Siemieniuk et al. (2018); O'Driscoll et al. (2017). See Table 12.7 of the chapter.",
    n: `PaO₂ is often low in Type 2 as well.

Acute-on-chronic failure is a sudden worsening in a client whose chronic failure was compensated, common in COPD exacerbations.

Advanced, optional for PN students. Support escalates step by step: conventional oxygen to a target; heated humidified high-flow nasal cannula for acute hypoxemic failure; non-invasive ventilation (NIV), the preferred first step for acute hypercapnic failure from COPD; then intubation and ventilation in intensive care if non-invasive support fails, the client cannot protect the airway, or in arrest.

Escalation respects the client's goals of care. Some clients with advanced lung disease accept NIV but choose not to be intubated. Others choose comfort-focused care. Confirm and document goals early, ideally before a crisis.` });
  S({ k: "12.3 Red flags", t: "When to call, and whom", max: 20, big: true, body: [
    { table: [["You find", "You do"], ["RR **25 or more,** or **8 or less**", "Urgent assessment by the provider or rapid response; continuous monitoring"], ["SpO₂ below target **despite more oxygen,** or needing more", "Notify the provider promptly"], ["New confusion or agitation, or **hard to rouse**", "Check airway, breathing, sedation; **stop sedating drugs**; rapid response if not quickly reversed"], ["Cannot speak in sentences; **see-saw** chest and belly", "**Rapid response;** sit upright"], ["pH below 7.35 with PaCO₂ above 45", "Notify the provider **immediately**"], ["Hypoxemic client with **slow heart rate,** low BP or sudden drop in consciousness", "**Call a code;** bag-mask per policy"]], w: [5.2, 7], less: 0 }], src: "From Table 12.8 of the chapter. Follow your agency's escalation algorithm.",
    n: `The provider is the most responsible provider (MRP).

These are the common triggers. NEWS2 gives its highest weighting to a respiratory rate of 25 or more or 8 or fewer, and to an SpO₂ of 91% or less on the standard scale. It has a separate saturation scale for clients with a prescribed 88 to 92% target, so they are not over-scored (Royal College of Physicians, 2017). Being on oxygen scores points by itself.

Calculate the score with every set of vital signs. Trust your judgment too: escalate a client who worries you even if the score is low.

Anticipate a blood gas, chest X-ray and more respiratory support. For acidosis with high carbon dioxide, NIV is usually indicated if the client is not improving with controlled oxygen and medical treatment.` });
  S({ k: "12.3 SBAR", t: "Priya, RN, calls about Mr. Morin", max: 20, big: true, body: [
    { table: [["SBAR", "What Priya says"], ["Situation", "“… He is very drowsy and his respiratory rate has dropped to 8. I am concerned he has opioid-induced respiratory depression.”"], ["Background", "“He has COPD and sleep apnea. … his prescribed target is 88 to 92 percent. He has a hydromorphone PCA. …”"], ["Assessment", "“… POSS 3. Respiratory rate 8, shallow. SpO₂ 96 percent on 6 litres. … I have paused the PCA, I am turning his oxygen down in steps …”"], ["Recommendation", "“I would like you to come and assess him now. I am giving naloxone now under our opioid reversal directive, and I would like an order for an arterial blood gas. …”"]], w: [2.6, 9.2], less: 0 },
    { box: "ask", h: "Your turn", b: "Who does what next: the nurse, the MRP and the respiratory therapist?" }], src: "From section 12.3 of the chapter.",
    n: `The rest of the call. Situation: "This is Priya, RN on 5 West. I'm calling about Mr. Daniel Morin in bed 12, 68 years old, day 1 after a laparotomy." Background: "His usual saturation is 89 to 92 percent ... Earlier this evening his oxygen alarm went off at 87 percent, and his wife and the UCP turned his oxygen up from 1 to 6 litres by nasal cannula." Assessment: "He rouses to loud voice but drifts off mid-sentence ... Heart rate 104, blood pressure 156 over 88, skin warm and flushed. I have paused the PCA, I am turning his oxygen down in steps toward his 88 to 92 percent target range, and I'm keeping him stimulated." Recommendation: "Should I call the rapid response team while I wait for you?"

Who does what: you recognize and report the change, start immediate safety actions and monitor the response. The MRP diagnoses and orders treatment. The respiratory therapist manages high-flow oxygen and NIV.

Activity: in pairs, make the call without looking.` });
  S({ k: "12.3 Scope in practice", t: "Match the nurse to the client", max: 22, body: [
    { cards: [{ h: "RPN", c: "accent3", b: ["**Stable** on low-flow oxygen with a clear target", "Stable COPD on a **Venturi mask;** consults if the target cannot be kept"] }, { h: "RN leads", c: "accent4", b: ["Oxygen need **rising;** new high-flow or NIV", "**Acute respiratory acidosis,** falling consciousness, rapid response"] }], dot: true },
    { box: "scope", h: "RPNs consult for", b: "Below target at the **top of the order**; a **new** oxygen need; RR below 12 or above 20; new drowsiness, confusion or agitation; POSS unacceptable; acidemia; more work to breathe" }], src: "From Table 12.9 and the Scope in Practice box in the chapter.",
    n: `Also consult for any client whose condition is changing faster than expected. Consult the RN, and escalate per agency policy.

Each nurse considers authority, competence and context, and consults or transfers care when needed (College of Nurses of Ontario, 2026). As complexity, unpredictability and risk increase, so does the need for RN involvement.

Unregulated care providers often take vital signs and may be the first to hear an alarm. The nurse makes sure they know when, how and to whom to report, and remains responsible for ongoing assessment. Titrating oxygen is a nursing decision made after assessing the client.

Before this slide, ask chapter question 36: which of four clients would you assign to an RPN?` });
  S({ k: "12.3 Canadian context", t: "Confusion is not intoxication until you have checked", max: 22, body: [
    { cards: [{ h: "What the evidence shows", c: "accent2", b: ["COPD was **2.3 to 2.4 times** more common among Registered First Nations people in Alberta", "This reflects **colonization, not biology**"] }, { h: "What you do", c: "accent5", b: ["Check **oxygen and carbon dioxide** first", "Support **family,** navigators, interpreters", "Plan for **home:** vendors, power, follow-up"] }], dot: true },
    { box: "canada", b: "Assuming that symptoms come from alcohol or drugs **can be lethal**." }], src: "Sources: Ospina et al. (2015); Turpel-Lafond (2020).",
    n: `The gap reflects residential schools, under-funded housing and distance from specialist care. The comparison is with non-Indigenous people.

The In Plain Sight review found widespread Indigenous-specific racism in British Columbia health care, including assumptions that symptoms were caused by alcohol or drug use. Confusion from hypoxemia or CO₂ narcosis mistaken for intoxication delays treatment.

Assess every confused or drowsy client for hypoxemia and hypercapnia before attributing the change to substance use. Support traditional practices. For example, plan smudging with the client, the family and the Indigenous health team under the agency's smudging policy. Non-Insured Health Benefits covers oxygen equipment and supplies for eligible First Nations and Inuit clients.

Ask: how might this assumption show up in a handover report? What would you say?` });

  d.part("Assessment and diagnostics");
  S({ k: "12.4 Look first", t: "In danger now? What is failing? Better or worse?", split: .56, max: 22, left: [
    { ul: ["**Alertness and sedation** come first", "**Count for 60 seconds,** without saying so", "**Work of breathing:** can they finish a sentence?", "**Chest:** equal movement? Barrel shape?"] },
    { box: "safety", h: "Colour across skin tones", b: "Look at the **mouth, tongue and conjunctivae** in good light. Cyanosis may look grey, and it is **late** in every skin tone." }], right: [{ fig: "f5" }], src: "From section 12.4 of the chapter.",
    n: `If the client is struggling, deal with airway, breathing and position, give oxygen to the prescribed target and call for help before you take a detailed history.

History: when the breathlessness started; cough and sputum colour; blood; pain on breathing; lung and heart disease; usual oxygen level; oxygen or CPAP at home; inhalers and technique; pain, sleeping or anxiety pills; smoking, vaping, work and home heating; recent surgery, travel, leg swelling or fever. Frothy pink sputum suggests pulmonary edema. Coughing blood needs urgent follow-up.

Nail beds and palms also help. Never rely on colour alone.

The picture shows digital clubbing in lighter skin. It is a sign of chronic disease, not of acute hypoxemia.

Feel for crepitus and the position of the trachea. A trachea shifted to one side is a late sign of tension pneumothorax and an emergency. Percussion: dull over fluid or consolidation, hyperresonant over extra air.` });
  S({ k: "12.4 Listen", t: "What the sounds suggest", max: 20, big: true, body: [
    { table: [["You hear", "Think of"], ["**Quiet or absent**", "Little air moving, effusion, **pneumothorax**, “silent chest” in severe asthma"], ["**Fine crackles,** late in the breath in", "Pulmonary edema, early pneumonia, atelectasis, fibrosis"], ["**Coarse crackles,** rhonchi", "Secretions in larger airways; coarse crackles may clear with coughing"], ["**Wheeze,** usually breathing out", "Narrow airways: asthma, COPD, sometimes heart failure"], ["**Bronchial** sounds at the edges", "Consolidated lung, as in lobar pneumonia"]], w: [4.4, 7.8], less: 0 },
    { box: "safety", h: "Stridor", b: "Loud and high-pitched on the breath in, heard **without a stethoscope**. An **emergency**." }], src: "From Table 12.11 of the chapter.",
    n: `Listen on bare skin. Compare side to side from the apices to the bases, at least one full breath at each site.

Stridor means upper airway obstruction: swelling, a foreign body, or after extubation. A pleural friction rub is a grating sound in both phases of breathing.

Vesicular sounds are normal: soft, low-pitched, with inspiration longer than expiration.

Before this slide, ask chapter question 19: a 24-year-old has sudden sharp left chest pain, reduced expansion, absent breath sounds and a hyperresonant note on the left. What do you suspect?` });
  S({ k: "12.4 Clinical judgment", t: "“Chatty and trying to get out of bed”", max: 22, body: [
    { vit: [["Resp. rate", "26", "", "bad"], ["SpO₂", "89%", "room air", "bad"], ["Heart rate", "112", "", "bad"], ["Temperature", "38.4 °C", "", "bad"]] },
    { p: "Helen Tremblay, 81, came in two days ago with a urinary tract infection. She is usually oriented. At 0300 she is not. You hear **fine crackles** at the right base." },
    { box: "ask", b: "A colleague suggests a sedative so she can sleep. What do you think is happening, and what do you do instead?" }], src: "From the Clinical Judgment box in section 12.4 of the chapter.",
    n: `Answer. Fast breathing, low saturation and crackles cluster together. The confusion is likely delirium from hypoxemia and infection, not "sundowning." Most urgent: hypoxemia from a new pneumonia. Also consider sepsis.

Generate solutions, then act: sit her upright and stay with her rather than giving a sedative. She has no oxygen order, so start oxygen under the agency's medical directive or emergency policy, aim for 92 to 96%, and notify the MRP at once using SBAR for an order and a target.

Evaluate: 30 minutes later her SpO₂ is 94%, respiratory rate 22, and she is calmer and oriented.

The unregulated care provider reported the change. That report mattered.` });
  S({ k: "12.5 Pulse oximetry", t: "The oximeter can read too high in darker skin", max: 22, split: .5, left: [
    { stat: "About 3 times", b: "as often, a low arterial saturation was **missed** at an SpO₂ of 92–96% in **Black** clients as in White clients" },
    { box: "canada", h: "This is a device bias", b: "It is **not** a characteristic of any group of people." }], right: [
    { cards: [{ h: "Also less reliable with", c: "accent4", b: ["**Cold hands,** shock, movement", "Nail polish, bright light, loose probe", "**Carbon monoxide:** falsely normal"] }], dot: true },
    { box: "safety", b: "Low-normal SpO₂ in darker skin? Watch the **trend and the client,** and ask early about a **blood gas**." }], src: "Sources: Sjoding et al. (2020); Health Canada (n.d.).",
    n: `In the study, "missed" means an arterial saturation below 88% despite an SpO₂ of 92 to 96%.

Read SpO₂ together with the respiratory rate, work of breathing and mental status. Watch the trend, never one number on its own. Pay attention to downward trends even within the normal range. The arterial blood gas remains the reference standard.

Severe anemia also makes the reading less reliable, and readings become less accurate as the true saturation falls.

Do not use a finger probe on a limb with a blood pressure cuff or arterial line, or over nail polish. Use an earlobe or forehead sensor if perfusion is poor.` });
  S({ k: "12.5 Arterial blood gases", t: "Five questions, always in the same order", max: 22, split: .56, left: [
    { steps: ["**pH:** below 7.35 acid, above 7.45 alkaline", "**PaCO₂:** opposite way to pH? **Respiratory**", "**HCO₃⁻:** same way as pH? **Metabolic**", "**Compensating?** Is the other value correcting?", "**PaO₂:** below 60? Does it fit the oxygen given?"] }], right: [
    { box: "ask", h: "Try it", b: "pH **7.26**, PaCO₂ **68**, HCO₃⁻ **30**, PaO₂ **86** on 6 L/min" },
    { box: "safety", h: "After a radial puncture", b: "**Firm pressure** for several minutes, longer with anticoagulants. Check the site and hand." },
    { box: "key", b: "Record the **device and flow**." }], src: "From section 12.5 of the chapter.",
    n: `This is Mr. Morin's blood gas from 2205. Low pH with high PaCO₂: respiratory acidosis. The bicarbonate is raised, because he retains carbon dioxide from COPD, but the pH is still low. So it is acute-on-chronic respiratory acidosis.

If the pH is back in the normal range, compensation is complete.

Patterns: acute respiratory acidosis has low pH, high PaCO₂ and normal or slightly high bicarbonate, as in opioid toxicity. Chronic: low-normal pH, high PaCO₂, high bicarbonate. Acute respiratory alkalosis with hypoxemia: high pH and low PaCO₂, as in early pneumonia, embolism or asthma. Mixed acidosis: very low pH, high PaCO₂, low bicarbonate, as in shock with respiratory failure or cardiac arrest.

Before a radial puncture, assess collateral circulation per agency policy. PaO₂ cannot be interpreted without knowing the FiO₂.` });
  S({ dark: true, k: "Ms. Mensah · Case 2, pneumonia, on room air", t: "“I can't catch my breath”", max: 22, body: [
    { vit: [["SpO₂ (oximeter)", "93%"], ["SaO₂ (blood)", "87%", "", "bad"], ["PaO₂", "54", "80–100", "bad"], ["PaCO₂", "31", "35–45", "bad"], ["pH", "7.47", "7.35–7.45", "bad"], ["HCO₃⁻", "23", "22–26"]] },
    { p: "Grace Mensah, 54, is a personal support worker who came from Ghana 20 years ago. RR 28, short phrases. Later that shift, on a mask, she says, “**Everyone keeps telling me my oxygen is fine, but I feel terrible.**”" },
    { box: "ask", b: "Interpret the blood gas. Why do the two saturations differ? What do you say to her?" }],
    n: `T 38.9 °C, HR 112, BP 118/70, right lower lobe pneumonia. Bicarbonate is in mmol/L. She has no chronic lung disease and is a non-smoker. She has dark brown skin; her lips and the inside of her mouth are pink. The RN asked for the blood gas because her work of breathing seemed out of proportion to her saturation.

Answers (chapter questions 21 to 23 and 25). Uncompensated respiratory alkalosis with hypoxemia. The oximeter is overestimating her saturation, a known bias in people with darker skin. Believe her: tell her that the blood test shows her oxygen is lower than the finger reading, and that you are going to act on how she feels. Give oxygen to her prescribed target of 92 to 96% and interpret SpO₂ with her respiratory rate, work of breathing and mental status. Because her oximeter reads higher than her blood gas, ask the provider whether her target should be raised or guided by blood gases.

If her muscles tire, carbon dioxide rises and oxygen falls further.` });
  S({ k: "12.5 Other tests", t: "Each test answers a different question", split: .56, max: 22, left: [
    { ul: ["**Capnography:** slow breathing and rising CO₂, **breath by breath**", "**Chest X-ray:** usually the first image", "**Spirometry:** needed to diagnose **COPD**", "**Lactate:** high suggests tissue hypoxia or sepsis", "**Sputum:** before antibiotics when possible"] },
    { box: "ask", b: "Find the edge of the collapsed lung. What would you hear on that side?" }], right: [{ fig: "f7" }], src: "From section 12.5 of the chapter.",
    n: `Answer: reduced breath sounds, on the client's left side, with reduced chest movement. The client might also have sudden pleuritic pain and a falling SpO₂.

Capnography works even when oxygen keeps SpO₂ normal. Many hospitals use it for high-risk clients receiving opioids, such as those with sleep apnea (Gupta et al., 2018). In significant lung disease, EtCO₂ may underestimate PaCO₂, so trends matter more than single numbers.

A post-bronchodilator FEV₁/FVC ratio below 0.70 confirms persistent airflow obstruction (Global Initiative for Chronic Obstructive Lung Disease, 2024).

CT pulmonary angiography is the usual test for pulmonary embolism. A complete blood count shows low hemoglobin, infection, or the high hemoglobin of chronic hypoxemia. Report lactate above the laboratory's upper limit promptly. Collect a deep cough sample, not saliva.` });

  d.part("Oxygen therapy");
  S({ k: "12.6 Oxygen is a drug", t: "Every client on oxygen needs a target", max: 22, body: [
    { cards: [{ h: "92–96%", c: "accent3", b: ["**Most** acutely ill adults", "Some agencies use 94–98%"] }, { h: "88–92%", c: "accent4", b: ["**At risk of high CO₂:** COPD, obesity hypoventilation, neuromuscular disease"] }, { h: "Comfort", c: "accent5", b: ["**End of life:** if it relieves distress"] }], dot: true },
    { box: "safety", b: "Target 88–92%, sitting at 98%? **Turn it down.** Check that the **alarm limits** match the target." },
    { box: "key", b: "Oxygen treats **hypoxemia,** not breathlessness or anxiety on its own." }], src: "Sources: Beasley et al. (2015); Siemieniuk et al. (2018); O'Driscoll et al. (2017).",
    n: `Oxygen has an indication, a dose, a target, expected effects and adverse effects. The evidence then available linked liberal oxygen to higher mortality, so a panel strongly recommended that acutely ill adult medical clients have oxygen stopped or reduced at a saturation no higher than 96%. A later trial in 16,500 ventilated adults in intensive care did not find that a lower target reduced deaths (Martin et al., 2025). Oxygen is still a drug with an upper limit.

Giving oxygen to clients with acute stroke or myocardial infarction whose saturation is 93% or higher is not recommended.

The 88 to 92% group also includes chest wall deformity, cystic fibrosis and bronchiectasis, pending blood gas results. At end of life, routine saturation monitoring may not be appropriate.

Authority in Ontario: administering a substance by inhalation is a controlled act. RNs and RPNs need an order or medical directive to start or titrate oxygen, except in emergencies covered by agency policy and legislation. Respiratory therapists can start, titrate and stop oxygen without an order (College of Respiratory Therapists of Ontario, 2024).

Write the target in the care plan and give it in handover.

Before this slide, ask chapter question 30: choose the target for six clients.` });
  S({ k: "12.6 Delivery devices", t: "Match the device to the need", max: 20, big: true, body: [
    { table: [["Device", "Flow", "Oxygen (FiO₂)", "Remember"], ["**Nasal cannula**", "1–6 L/min", "24–44%", "Can eat and talk. Check ears and nares"], ["**Simple mask**", "6–10 L/min", "About 35–50%", "**Never below 6 L/min**"], ["**Venturi mask**", "On the adaptor", "24–60%, **precise**", "For those **at risk of high CO₂.** Keep ports uncovered"], ["**Non-rebreather**", "10–15 L/min or more", "About 60–80%", "**Fill the bag first.** Needs urgent review"], ["**High-flow cannula**", "Up to 60 L/min", "21–100%", "With the respiratory therapist; **continuous monitoring**"]], w: [2.7, 2.6, 2.5, 4.4], less: 0 }], src: "Source: Ernstmeyer and Christman (2023).",
    n: `With low-flow devices, the delivered FiO₂ varies with the breathing pattern. High-flow devices deliver a more precise FiO₂.

Nasal cannula: about 4% per litre. Humidify above 4 L/min or for longer use, per agency policy.

Non-rebreather: the minimum flow is 10 to 15 L/min. Keep the bag at least partly inflated on inspiration. It is a short-term bridge.

Venturi: use the flow printed on the adaptor, and consult the respiratory therapist before changing settings.

Clients with a tracheostomy bypass the nose and always need humidified gas.

Activity: put the devices on the desks. Students set each one up and say its lowest safe flow.` });
  d.q("q24", { k: "12.6 Check your understanding", t: "Which action should the nurse take?", why: [["A", "6 L/min or more flushes carbon dioxide out of the mask"], ["Not B", "The SpO₂ is fine, but the device is being used unsafely"], ["Not C", "Lower flow means even more rebreathing"], ["Not D", "Humidity does not fix rebreathing"]],
    na: `If the client needs only low-flow oxygen, a nasal cannula is the better device.` });
  S({ k: "12.6 Titrating oxygen", t: "Needing more oxygen is a change in condition", max: 22, split: .55, left: [
    { steps: ["**Confirm** the order and the target. At risk of high CO₂?", "**Choose** the device; set the flow", "**Reassess** within a few minutes of any change", "**Titrate** up or down. Needing more? **Assess and report**", "**Wean** stepwise when SpO₂ stays at or above the top of the range", "**Document** device, flow, SpO₂, response"] }], right: [
    { cards: [{ h: "Hazards", c: "accent2", b: ["**Too much** oxygen", "**High CO₂,** and hiding slow breathing", "Collapsed alveoli", "**Fire**", "**Pressure injury:** ears, nose"] }], dot: true }], src: "From section 12.6 of the chapter.",
    n: `Reassess SpO₂, respiratory rate, work of breathing and level of consciousness. A need for more oxygen means assess the client and inform the MRP or the RN. Reduce the flow stepwise. Document with every set of vital signs.

Fire: oxygen makes materials ignite more easily and burn faster and hotter. No smoking or vaping where oxygen is used. Before transport, check that the portable cylinder is turned on and holds enough oxygen for the trip.

Medications often used alongside. Salbutamol [short-acting beta-2 agonist]: watch heart rate, tremor and potassium with frequent dosing; notify if the heart rate exceeds the ordered parameter or there is a new dysrhythmia. Ipratropium [short-acting muscarinic antagonist]: keep it out of the eyes; report urinary retention or eye pain. Furosemide [loop diuretic]: hold and notify if systolic pressure or potassium is below the ordered parameter; rapid IV doses can harm hearing. Prednisone [corticosteroid]: watch blood glucose and notify for hyperglycemia above the ordered parameters; give with food in the morning; do not stop abruptly after prolonged courses. Hydromorphone is high-alert: check pain, sedation and breathing before and after doses.

Before this slide, ask chapter question 29: put the steps for starting oxygen in order.` });
  S({ k: "12.6 Practice story", t: "“Her numbers looked perfect”", max: 22, body: [
    { vit: [["SpO₂", "99%", "target 88–92%", "bad"], ["Device", "Mask", "non-rebreather"], ["Alertness", "Sleepy", "unusual for her", "bad"], ["Alarm", "Silent", "no high limit", "bad"]] },
    { p: "Mrs. Kowalski had a COPD flare. Marcus, her RPN, paged the RN and began stepping her oxygen down. The respiratory therapist changed her to a **28% Venturi mask**. Her carbon dioxide was well above her baseline, and her pH was low." },
    { box: "ask", b: "Why did Marcus need to consult the RN as well as start bringing the oxygen down toward the target?" }], src: "From the Practice Story in section 12.6 of the chapter.",
    n: `Marcus says: "A client with COPD on high-concentration oxygen who is drowsier than usual is outside what I manage on my own, so I paged Jen, the RN, and started stepping her oxygen down toward her target while I stayed with her."

Points for discussion: she was unstable. The drowsiness suggested CO₂ narcosis, she needed a blood gas and possibly non-invasive ventilation, and her care had become complex and unpredictable.

"Her monitor never alarmed: it had no high limit. Now I check the alarm limits against the target on every client."

Then try the bow-tie, chapter question 28: a 72-year-old man with COPD on a non-rebreather, SpO₂ 99% and becoming drowsy.` });
  S({ dark: true, k: "Ms. Mensah · 1600 to 1700, high-flow oxygen", t: "Is the treatment working?", max: 20, big: true, split: .66, left: [
    { table: [["", "1600", "1630", "1700"], ["FiO₂", "0.60", "0.70", "0.80"], ["Resp. rate", "34", "35", "36"], ["SpO₂", "90%", "92%", "93%"], ["Alertness", "Alert", "Alert", "Drowsy, hard to keep awake"]], w: [2, 1.6, 1.6, 2.6], less: 0 },
    { box: "ask", b: "Her SpO₂ is rising. Which findings tell you the treatment is working, and which tell you it is not?" }], right: [{ fig: "f10" }],
    n: `She had stayed at 88 to 90% on a non-rebreather mask, using her neck muscles to breathe. At 1600 the respiratory therapist and MRP started heated humidified high-flow nasal cannula at 50 L/min.

Answer (chapter question 24): it is failing. The FiO₂ has had to rise to hold her saturation, her respiratory rate is still climbing, and she has become drowsy. Escalate now.

What every nurse does with high-flow oxygen or NIV: check prong or mask fit and the skin beneath it, give mouth care, watch for vomiting, check level of consciousness often, and make sure the client can remove the mask or call for help. Report at once a client who is drowsier, needs more oxygen or is not improving.

CPAP holds the airway open with one constant pressure. Advanced, optional for PN students: bilevel NIV gives a higher pressure on inspiration to assist each breath. High-flow oxygen washes carbon dioxide out of the upper airway and reduces the work of breathing.` });

  d.part("Airway care and home oxygen");
  S({ k: "12.7 Airway clearance", t: "Oxygen treats the result. This treats the cause", split: .56, max: 22, left: [
    { ul: ["**Sit up,** or lean forward in COPD", "One-sided disease: **healthier lung down,** unless contraindicated", "**Walk early.** Sit in a chair", "**Deep breaths, cough,** splint the incision", "**Treat pain,** so they can breathe deeply"] },
    { box: "teach", h: "Incentive spirometer", b: "Sit up, seal lips, breathe in **slowly,** hold about 5 seconds, rest. About **10 breaths every hour** while awake." }], right: [{ fig: "f11" }], src: "Sources: Restrepo et al. (2011); Ernstmeyer and Christman (2023), for incentive spirometry.",
    n: `Priorities in order: airway; breathing and ventilation; oxygenation; circulation and oxygen delivery; then treat the cause, teach and plan for discharge.

Upright positions lower the abdominal contents away from the diaphragm. With the healthier lung down, gravity sends more blood to the better-ventilated lung.

The spirometer is used with, not instead of, deep breathing, early mobilization and effective analgesia. Acetaminophen [non-opioid analgesic and antipyretic] alongside opioids lowers the opioid dose and the risk of respiratory depression.

To huff, the client takes a medium-sized breath in, then pushes the air out quickly with the mouth slightly open. Chapter 14 covers pursed-lip breathing.

Suction only when secretions cannot be cleared by coughing. Pre-oxygenate and limit the duration per agency policy. Cluster care and plan rest.

Smoking cessation is respiratory treatment. Ask every client about tobacco, advise quitting without judgment, and connect them with support.

Role play (chapter question 2): teach Mr. Morin and Claire how to use the spirometer.` });
  S({ k: "12.7 Tracheostomy care", t: "Suction when assessment shows a need", max: 22, split: .53, left: [
    { steps: ["**Pre-oxygenate** per policy", "**80–120 mmHg,** the lowest that works", "Insert with **no suction,** to the end of the tube; deeper only if needed", "Suction while withdrawing: **10 seconds** at most", "Re-oxygenate. **Three passes** at most"] }], right: [
    { cards: [{ h: "Always at the bedside", c: "accent3", b: ["**Two spare tubes:** same size, one smaller", "Obturator, spare inner cannula, dilators", "Suction, humidified oxygen, 10 mL syringe", "Manual resuscitation bag with a mask"] }], dot: true },
    { box: "safety", b: "**No routine saline.** Never cut gauze for the dressing." }], src: "Sources: Doyle and McCutcheon (2015); Blakeman et al. (2022).",
    n: `Sterile technique. Choose a catheter that fills less than half of the tube's inner width. Go deeper, until you feel resistance and then back about 1 cm, only if shallow suctioning does not clear the secretions (Blakeman et al., 2022). Apply suction intermittently while rotating and withdrawing the catheter. Reassess breathing and SpO₂, and document. Saline does not loosen secretions; use it only if prescribed. Loose gauze fibres can enter the tube.

Signs of need: noisy, gurgling or wheezy breathing, a rising respiratory rate, a falling SpO₂, restlessness or a change in colour.

At least every 2 hours, check respiratory rate and effort, SpO₂, secretions, stoma, ties and humidification. Head of bed at 30° or higher. Call bell and a way to communicate within reach. Nothing by mouth until a swallowing assessment allows it. The emergency equipment goes with the client off the unit.

Clean or replace the inner cannula at least every 8 hours. Secure new ties before removing the old ones, with a second person holding the tube if it is less than 24 hours old or the client is confused or agitated. One finger fits under the ties, or follow policy.

Report redness, swelling or pus, fever, more or discoloured secretions, food in secretions, coughing with eating, and a rising oxygen need.

Scope: suctioning a tracheostomy is a controlled act that RNs and RPNs may initiate when the regulation's conditions are met, they are competent and the setting supports it.` });
  S({ k: "12.7 Clinical safety", t: "The tube is blocked, or it is out", max: 22, split: .46, left: [
    { cards: [{ h: "Warning signs", c: "accent2", b: ["**Sudden distress,** falling SpO₂", "Little or no air through the tube", "Suction catheter **will not pass**", "Tube loose or out", "Bright red or pulsing bleeding"] }], dot: true },
    { box: "safety", h: "Completely out?", b: "**Do not force it back in.** Call a trained professional." }], right: [
    { steps: ["**Call for help** and stay", "Oxygen to the **face and the stoma**", "Remove any **speaking valve or cap**", "**Remove the inner cannula.** Plug? Replace it", "Try to **pass a suction catheter**", "Will not pass? **Deflate the cuff**"] }], src: "Sources: Doyle and McCutcheon (2015); McGrath et al. (2012).",
    n: `Call the rapid response or code team per agency policy. Deflating the cuff lets the client breathe around the tube. After a laryngectomy, air cannot reach the lungs through the mouth or nose, so give the oxygen over the stoma; if you are not sure, give it over the face as well.

Advanced, optional for PN students: keep a cuff inflated as ordered, check its pressure once a shift and as needed, and suction above it before deflating it. No swallowing assessment or feeding happens with it inflated. If the tube is completely out and the stoma is less than 7 days old, hold the stoma open with tracheal dilators. If the client is not breathing adequately, cover the stoma and ventilate by bag-valve mask over the mouth and nose with 100% oxygen until the code team arrives. After a laryngectomy, ventilate through the stoma. Reinserting a tube is a controlled act that needs authority, competence and an order or policy.

Teaching for home: clean the inner cannula and stoma at least twice a day, change ties with a helper, keep humidity at 40 to 60%, no swimming, and carry a spare tube. Call the health care provider for fever or signs of infection. Call 911 if breathing is still blocked after the inner cannula is changed, or if the tube comes out and cannot be replaced.

Simulation (chapter question 33): three days after a tracheostomy, the SpO₂ falls from 95% to 84% and almost no air moves. Go.` });
  S({ k: "12.7 Long-term home oxygen", t: "It helps people live longer, and it feeds fire", split: .56, max: 22, left: [
    { ul: ["For **chronic, severe** low oxygen **at rest**", "**Many hours each day** improves survival"] },
    { box: "canada", h: "Ontario funding", b: "Resting PaO₂ of **55 mmHg or less** on room air. At 56 to 60, other conditions must be met. Covers **75%** of the cost." },
    { box: "safety", b: "There is **no safe way** to smoke or vape in a home where oxygen is used." }], right: [{ fig: "f12" }], src: "Sources: Global Initiative for Chronic Obstructive Lung Disease (2024); Ontario Ministry of Health (2023); Ontario (n.d.).",
    n: `The Assistive Devices Program funds it. A PaO₂ consistently from 56 to 60 mmHg qualifies only with cor pulmonale, pulmonary hypertension or persistent erythrocytosis, or with exercise limited by hypoxemia (SpO₂ below 88%) or nocturnal hypoxemia. Some clients are eligible for full coverage.

Smoking materials are the main cause of fires, injuries and deaths involving medical oxygen. This includes cannabis and electronic cigarettes. Oxygen soaks into clothing, hair and bedding, so a spark can ignite quickly.

A concentrator needs electricity, space for air to circulate and a backup cylinder. Rural and northern clients may face long distances to vendors, power failures and the cost of running it all day.

Before this slide, ask chapter question 35: who meets the criteria on the blood gas alone?` });
  S({ k: "12.7 Patient education", t: "Going home with oxygen", max: 22, body: [
    { cards: [{ h: "Every day", c: "accent5", b: ["Use the **prescribed flow.** Do not turn it up", "No flames, candles or **gas stoves** nearby", "**Water-based** lip balm and lotion", "Backup tank; tubing secured"] }, { h: "Call your provider today", c: "accent4", b: ["More short of breath than usual", "More mucus, or a **new colour**", "Fever; rescue inhaler more often"] }, { h: "Call 911", c: "accent2", b: ["Cannot speak in **full sentences**", "Lips or fingertips **blue or grey**", "Very sleepy, confused; chest pain"] }], dot: true },
    { box: "teach", b: "“Oxygen … will not take away all of your shortness of breath.”" }], src: "From the Patient Education box in section 12.7 of the chapter.",
    n: `The provider is the health care provider. In the chapter's words: "Your lungs cannot get enough oxygen into your blood. Oxygen protects your heart, brain and other organs and can help you live longer, but it will not take away all of your shortness of breath."

No smoking or vaping near the oxygen. Ask visitors not to smoke, and put "No smoking" signs at the door. No petroleum jelly, oily creams or aerosol sprays near the oxygen. Keep the concentrator in an open space, away from heaters and curtains. Pad the tubing over the ears. Use saline gel for a dry nose.

Keep moving, do breathing exercises, use inhalers the way you were shown, and get flu, pneumonia and COVID-19 vaccines, and the RSV vaccine if it is recommended.

Use teach-back for when to call and what not to do near oxygen. Offer written materials in the client's preferred language, with interpreters and Indigenous patient navigators where available.

Before this slide, ask chapter question 34: which statements show that the teaching worked?` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: Mr. Morin had an SpO₂ of 96% at his sickest. Write one sentence that explains this to a new classmate.

For next time: Case 1 and Case 2 online, and the practice questions for sections 12.1 to 12.7.`);
  d.closing(["Abdo", "Beasley", "Blakeman", "Centre int", "College of Nurses of Ontario. (2026)", "College of Nurses of Ontario. (n.d.-b)", "College of Respiratory", "Doyle", "Ernstmeyer", "Global", "Government of Alberta", "Gupta", "Health Canada", "Hikma", "Martin", "McGrath", "Nisbet", "O'Driscoll", "Ontario. (n.d.)", "Ontario Ministry of Health", "Ospina", "Restrepo", "Royal College of Physicians. (2017)", "Sarkar", "Siemieniuk", "Sjoding", "Turpel"]);
};
