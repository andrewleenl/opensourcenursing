// Chapter 15. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch15_.*\.pptx$/.test(f));
exports.caps = {};
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "er_team", topics: ["Two kinds of respiratory failure, and early cues", "High-flow oxygen, NIV, ventilators and ARDS", "Preventing and recognizing clots", "Anticoagulants, bleeding and HIT"],
    n: `Welcome to Chapter 15. The lungs must move air in and out, and the heart must push blood through the lungs. This chapter covers the two most dangerous ways that partnership breaks down: acute respiratory failure and pulmonary embolism.

The earliest cues are usually seen by the nurse: a rising respiratory rate, new restlessness, a heart rate that will not settle, or an oxygen requirement that keeps creeping up.

We follow Helen Okafor, 62, after surgery, and Linda Tremblay, 47, with sepsis.

ARDS is acute respiratory distress syndrome. NIV is non-invasive ventilation. HIT is heparin-induced thrombocytopenia.

Timing for two hours: respiratory failure, about 35 minutes; ventilatory support and ARDS, about 30; clots and pulmonary embolism, about 30; treatment, about 25.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Link **mismatch and shunt** to bedside findings", "Recognize respiratory failure from **trends**", "Care for clients on **HFNO, NIV or a ventilator**", "Prevent, recognize and confirm **DVT and PE**", "Give **anticoagulants** safely", "Tell **RN and RPN roles** apart; teach safely"], cols: 2 }],
    n: `HFNO is high-flow nasal oxygen. DVT is deep vein thrombosis. PE is pulmonary embolism.

In brief, the chapter asks you to: explain how hypoventilation, diffusion impairment, ventilation–perfusion mismatch and shunt cause respiratory failure, and link each to bedside findings and blood gases; recognize impending failure from trends and escalate with SBAR; describe care on high-flow oxygen, NIV or invasive ventilation, and in ARDS; apply Virchow's triad and Canadian pathways; give and monitor anticoagulants and thrombolytics, recognize bleeding and HIT, and report near misses; and distinguish RN and RPN roles, assign care safely and teach in a culturally safe way.

Going Deeper boxes are required for RN students and optional for PN students. Advanced boxes are optional for PN students.` });
  S({ dark: true, k: "Mrs. Okafor · Case 1, third day after surgery", t: "“I suddenly can't get my breath”", max: 22, body: [
    { vit: [["SpO₂", "87%", "room air", "bad"], ["Resp. rate", "28", "", "bad"], ["Heart rate", "116", "", "bad"], ["Blood pressure", "128/82", "was 142/86"], ["Temperature", "37.4 °C"]] },
    { p: "Helen Okafor, 62, had open surgery for endometrial cancer. It hurts on the right when she breathes in. Her chest has **no crackles**. Her **left calf is larger** than the right." },
    { box: "ask", b: "Which findings must you act on now? What do you do first?" }],
    n: `Open total abdominal hysterectomy with lymph node sampling. BMI 36, hypertension, quit smoking 10 years ago. She receives dalteparin [low-molecular-weight heparin] 5,000 units subcut once daily. Compression devices were ordered, but she often removes them because they keep her awake. The left calf is 2.5 cm larger and mildly tender. She says, "Something is really wrong."

Answers (chapter questions 1 and 2). Act on: sudden breathlessness with pleuritic pain, SpO₂ 87%, HR 116 and RR 28, and the swollen, tender calf. First: raise the head of the bed and apply oxygen to the prescribed target, then call the resident from the bedside. Do not leave her to phone, and do not stop to measure calves first.

Keep her blood pressure trend in mind. We come back to her.` });

  d.part("Acute respiratory failure");
  S({ k: "Introduction", t: "Air without blood, or blood without air", split: .55, max: 22, left: [
    { cards: [{ h: "Shunt: blood, no air", c: "accent3", b: ["Alveoli flooded or collapsed", "**ARDS, pneumonia**", "Responds **poorly** to oxygen"] }, { h: "Dead space: air, no blood", c: "accent2", b: ["A clot blocks blood flow", "**Pulmonary embolism**"] }], cols: 1, dot: true }], right: [{ fig: "f1" }], src: "From the introduction and Table 15.4 of the chapter.",
    n: `Dead space and shunt run through this whole chapter. In PE, blood diverted to the remaining open vessels overwhelms their ventilation, and this mismatch causes the hypoxemia.

PaCO₂ is the best single measure of whether ventilation is adequate. Shallow, rapid breathing is inefficient, so carbon dioxide can rise even when the respiratory rate looks high.

The right ventricle is thin-walled: good at moving volume, poor at generating high pressure quickly. If a large clot raises the resistance suddenly, it dilates and its output falls. That is why a lung clot can cause shock.` });
  S({ k: "15.1 Two types of failure", t: "Not enough oxygen in, or too much CO₂ left", max: 22, body: [
    { cards: [{ h: "Type 1: hypoxemic", c: "accent3", b: ["**PaO₂ below 60** mmHg", "PaCO₂ normal or low", "Pneumonia, ARDS, PE"] }, { h: "Type 2: hypercapnic", c: "accent4", b: ["**PaCO₂ above 50** with **pH below 7.35**", "**Ventilation** has failed", "Opioids, muscle weakness, COPD"] }], dot: true },
    { box: "ask", h: "Acute, or long-standing?", b: "Both clients have a PaCO₂ of 62. One has bicarbonate 34 and pH 7.36. The other has bicarbonate 25 and pH 7.22. Who worries you more?" }], src: "Source: Mirabile et al. (2023), for the definitions.",
    n: `Answer: the second client. That is acute and dangerous: the kidneys have had no time to compensate. The first is compensated chronic retention. Read the bicarbonate alongside the pH and PaCO₂.

Many clients have mixed failure. In hypoxemic failure, PaCO₂ is often low early, because the client breathes faster and harder. When the muscles tire, PaCO₂ starts to climb. This is a serious turning point.

In hypercapnic failure, carbon dioxide widens brain blood vessels: headache, drowsiness, then reduced consciousness, which weakens the drive to breathe further.

Risk factors: older age, chronic lung or neuromuscular disease, smoking and vaping, obesity, untreated sleep apnea, opioids, benzodiazepines and alcohol, aspiration risk. Social: delayed primary care, crowded housing, wildfire smoke, distance from critical care, cost of medications and home oxygen.` });
  S({ k: "15.1 Five mechanisms", t: "Will more oxygen fix it?", max: 21, body: [
    { table: [["Mechanism", "Think of", "Does oxygen help?"], ["Low inspired oxygen", "Disconnected supply, altitude", "Corrects **readily**"], ["**Hypoventilation**", "Opioids, weakness, exhaustion", "Raises PaO₂. Does **not** lower CO₂: support **breathing**"], ["Diffusion problem", "Pulmonary edema, early ARDS", "Usually improves"], ["**V/Q mismatch**", "Pneumonia, asthma, COPD, PE", "Improves"], ["**Shunt**", "ARDS, collapsed lung", "**Poorly:** alveoli must be reopened"]], w: [3, 4, 5.2], less: 0 }], src: "From Table 15.4 of the chapter, after Mirabile et al. (2023).",
    n: `Knowing the mechanism tells you how the client will respond to oxygen and what else is needed. In shunt, the blood never meets the oxygen. Reopening alveoli takes PEEP (pressure held in the airways at the end of expiration) or prone positioning. Lobar pneumonia can also cause shunt.

V/Q mismatch is the most common reason hypoxemia responds to oxygen.

Ask students to name the mechanism for a client on a PCA pump who is hard to rouse. Answer: hypoventilation.` });
  S({ k: "15.1 What you will see", t: "Read the client before the monitor", max: 20, big: true, body: [
    { table: [["Cue", "It means", "What you do"], ["**Fast breathing,** neck muscles, tripod", "Heavier load", "Count a full minute. Sit up. Trend **every 15–30 minutes** when rising"], ["**New restlessness,** confusion", "Low oxygen or early high CO₂", "SpO₂ and **glucose first.** Do not sedate before assessing"], ["SpO₂ falling **despite more oxygen**", "Growing shunt", "Step up the device per order; **call the prescriber**"], ["**Drowsy,** headache, flushed", "CO₂ retained", "Blood gas; review opioids, sedatives"], ["**See-saw breathing**", "Diaphragm tiring", "**Urgent** escalation"], ["**Slow heart rate** in a hypoxic client", "**Pre-arrest**", "**Rapid response**"]], w: [3.8, 3.1, 5.3], less: 0 }], src: "From Table 15.5 of the chapter.",
    n: `Never wait for cyanosis. It is a late and unreliable sign, especially with anemia or darker skin. Check the lips, tongue, conjunctivae, nail beds and palms rather than skin alone. An oximeter can also read falsely high in darker skin: if the client looks worse than the number, act on the client and ask about a blood gas.

Rising lactate, cool mottled limbs and low urine output mean that tissues are not getting enough oxygen: report urgently.

Check the oxygen device, flow rate and tubing too. Equipment problems are a common and easily fixed cause of falling saturation.

Ask: did it start suddenly (PE, pneumothorax, aspiration) or gradually (pneumonia, heart failure, weakness)? Which opioids or sedatives in the last 24 hours? What are the client's goals of care?

With every blood gas, record the FiO₂ and device; hold firm pressure on the site, longer if anticoagulated. Report lactate above 2.5 mmol/L promptly. Collect cultures before the first antimicrobial dose when this will not delay treatment.

Going Deeper, RN required and PN optional: PaO₂ ÷ FiO₂. A PaO₂ of 75 mmHg on FiO₂ 0.60 gives 125. The PaO₂ looks reassuring until you account for the oxygen.` });
  S({ k: "15.1 When to escalate", t: "You do not need a falling SpO₂ to call", max: 22, body: [
    { cards: [{ h: "Typical calling criteria", c: "accent2", b: ["RR **above 28 or below 8**", "SpO₂ **below 90%** on oxygen", "HR **above 140 or below 40**", "Systolic **below 90**"] }, { h: "Also escalate for", c: "accent4", b: ["**Single words** only", "Oxygen needs **rising fast,** even with SpO₂ in target", "See-saw breathing, **silent chest,** stridor", "pH below 7.35 and PaCO₂ rising"] }], dot: true },
    { box: "safety", b: "An **acute change in mental status**, or **you are worried**: that is enough to call." }], src: "Sources: Agency for Healthcare Research and Quality (2019); Mirabile et al. (2023), for the blood gas.",
    n: `Escalate to the most responsible provider immediately, and call the rapid response or critical care outreach team by your facility's criteria. Criteria differ between hospitals.

Also: bradycardia or a new dysrhythmia in a hypoxic client, and a PaO₂ below 60 mmHg on supplemental oxygen. A silent chest matters in a client who was wheezy.

When an unregulated care provider takes vital signs, tell them which findings to report at once: new confusion or restlessness, an SpO₂ below target, or breathlessness that stops full sentences. Confirm when and how to report them (College of Nurses of Ontario, 2025). Chapter question 13 tests this.` });
  S({ k: "15.1 Clinical safety", t: "SpO₂ 97% can hide failing breathing", max: 22, split: .56, left: [
    { p: "After surgery, a client on opioids is **drowsy**. SpO₂ reads **97% on 4 L/min**." },
    { steps: ["Oxygen keeps SpO₂ **high**", "Breathing slows; **CO₂ builds up**", "When SpO₂ drops, it may be **nearly too late**"] }], right: [
    { box: "teach", h: "Check together", b: "**Sedation level, and rate and depth** of breathing. Capnography where available" },
    { box: "safety", h: "Hard to rouse?", b: "**Stop the opioid infusion.** Bag-valve-mask if needed. **Call for help.** Expect naloxone per protocol." }], src: "From the Clinical Safety box in section 15.1 of the chapter.",
    n: `Give oxygen to a prescribed target range rather than to 100%. Acutely ill adults receiving oxygen should not have it titrated to an SpO₂ above 96% (Siemieniuk et al., 2018). Clients at risk of hypercapnia have a lower target set by the prescriber.

Naloxone [opioid antagonist].

Before this slide, ask chapter question 12: a client on a hydromorphone PCA is difficult to rouse, RR 8 and shallow, SpO₂ 95% on 3 L/min. What do you do first? Stimulate the client, stop the infusion, and assess airway, breathing and sedation level.` });
  S({ k: "15.1 Nursing priorities", t: "Hypoxemia kills faster than anything else here", max: 22, body: [
    { steps: ["**Airway and breathing:** upright, oxygen to target, suction and bag-valve-mask ready", "**Monitor and escalate:** SpO₂, breathing, alertness; early SBAR", "**Circulation:** heart rate, BP, rhythm, urine, lactate", "**Medication safety:** review sedatives and opioids", "**Comfort and calm:** short yes-or-no questions", "**Prevention:** move, deep breaths, swallowing check, VTE orders"] }], src: "From section 15.1 of the chapter.",
    n: `These are in ranked order. VTE is venous thromboembolism.

The team has three goals at once: restore safe gas exchange, reduce the work of breathing, and treat the cause. Examples of treating the cause: antimicrobials for pneumonia, salbutamol [short-acting beta-2 agonist] for bronchospasm, furosemide [loop diuretic] for cardiogenic pulmonary edema, anticoagulation for PE, and draining a large effusion or pneumothorax.

Reduce oxygen demand: treat fever, pain and anxiety, and cluster care.

Deterioration is usually preceded by hours of measurable change. That is your window.` });

  d.part("Ventilatory support and ARDS");
  S({ k: "15.2 The ladder of support", t: "Each step gives more help, and more risk", max: 21, body: [
    { table: [["Step", "What it does", "You watch for"], ["**High-flow nasal oxygen**", "Heated, humid, fast flow. Client can talk and eat", "**Failing:** RR stays high, neck muscles, FiO₂ creeping up"], ["**Non-invasive (NIV)**", "Tight mask. **CPAP:** one pressure. **Bilevel:** two, helps clear CO₂", "Leaks, skin, vomiting, falling alertness"], ["**Intubation, ventilator**", "Supports or takes over breathing", "Low blood pressure, tube position, alarms"]], w: [3.3, 4.6, 4.3], less: 0 },
    { box: "safety", b: "HFNO should **never delay intubation** in a client who is **tiring**, even if SpO₂ looks acceptable." }], src: "From section 15.2 of the chapter.",
    n: `HFNO is high-flow nasal oxygen. It also washes carbon dioxide out of the nose and throat. Check that the prongs do not block the nostrils completely, the humidifier has water and is heating, and the tubing is free of pooled water.

The strongest evidence supports bilevel NIV for COPD exacerbations with respiratory acidosis, pH 7.35 or lower, and bilevel NIV or CPAP for cardiogenic pulmonary edema (Rochwerg et al., 2017).

Reasons for intubation: cannot protect the airway, low oxygen that does not respond, worsening hypercapnic acidosis with falling consciousness, exhaustion, shock or arrest. Every nurse who sees these signs escalates at once.

Advanced, optional for PN students: the minutes around intubation are dangerous. Sedatives and positive pressure can cause sudden hypotension. Have IV fluids and a vasopressor ready as the team directs. Confirm the tube with continuous waveform capnography, chest rise, breath sounds and a chest X-ray.

After extubation, watch for stridor, rising work of breathing and a weak cough. Nothing by mouth until a swallowing screen is passed.` });
  S({ k: "15.2 Non-invasive ventilation", t: "Fear of the mask is a common reason it fails", max: 22, body: [
    { cards: [{ h: "Coach and check", c: "accent5", b: ["**Hold the mask gently** before you strap it", "Barrier dressing on nose and cheeks", "Recheck RR, alertness and **blood gas soon** after starting", "Confirm **goals of care**"] }, { h: "Unsafe when the client", c: "accent2", b: ["Cannot **protect the airway**", "Is **vomiting** or at high aspiration risk", "Is **unstable,** or cannot cooperate", "Has facial trauma or recent upper airway surgery"] }], dot: true },
    { box: "safety", h: "Vomiting under a full-face mask is an emergency", b: "Know how to take the mask off **quickly**." }], src: "From section 15.2 of the chapter.",
    n: `Recent esophageal surgery also makes NIV unsafe. Skin injury can develop within hours. Watch for stomach bloating and nausea.

A client whose PaCO₂ and pH are not improving, or whose level of consciousness is falling, needs urgent review for intubation. For some clients NIV is the highest level of treatment they have chosen; for others it is a bridge.

Before this slide, ask chapter question 11. Mr. Walter Bishop, 70, pulls his mask off: "I can't breathe with that thing on." What do you do? Role play it in pairs: one minute of coaching, holding the mask gently.` });
  S({ k: "15.2 Ventilator alarms", t: "Look at the client, then the screen", max: 20, big: true, body: [
    { table: [["Alarm", "Think of", "What you do"], ["**High pressure**", "Secretions, biting, kinks, bronchospasm, **pneumothorax**", "Breath sounds and chest symmetry; suction if secretions; check tubing"], ["**Low pressure or volume**", "**Disconnected,** cuff leak, tube moved", "Check connections and tube depth; if the tube may be out, **call for help** and bag by **face mask,** not the tube"], ["**Apnea, low rate**", "Too much sedation, brain change", "Check alertness; backup ventilation; notify"], ["**High rate**", "Pain, fear, delirium, low oxygen, acidosis, fever", "**Find the cause.** Do not just silence"]], w: [2.7, 4.4, 5.1], less: 0 },
    { box: "safety", h: "Never silence before you see", b: "Ventilated client **suddenly worse?** Call for help at once." }], src: "From Table 15.8 of the chapter.",
    n: `Report sudden loss of breath sounds on one side immediately. Insert a bite block if the client is biting the tube.

Keep a bag-valve-mask with oxygen, suction and a spare tube holder at every ventilated bedside, check them at the start of each shift, and know where the difficult-airway cart is. During turns, transfers and imaging, one person holds the tube and watches the depth marking.

Advanced, optional for PN students: if the cause is not obvious, disconnect the ventilator and support breathing with a bag-valve-mask and oxygen. Then work through DOPE: Displacement, Obstruction, Pneumothorax, Equipment failure.

RN practice, chapter question 14: high-pressure alarms, SpO₂ 78%, BP 82/50, no breath sounds on the left, trachea shifted to the right.` });
  S({ k: "15.2 Preventing harm", t: "Less sedation, clean teeth, more movement", max: 22, body: [
    { cards: [{ h: "Prevent pneumonia", c: "accent3", b: ["Head of bed **30–45°**", "Oral care **with toothbrushing**", "**Not** chlorhexidine", "Circuit changed only if **soiled or faulty**"] }, { h: "Prevent weakness and delirium", c: "accent5", b: ["Treat **pain first,** then light sedation", "Screen for **delirium** each shift", "**Move** early, when safe", "Invite the **family** in"] }], dot: true },
    { box: "scope", b: "Clients on **new HFNO, NIV for acute respiratory acidosis, or ICU ventilation**: RN-led. RPNs may care for clients on **stable, long-term** support." }], src: "Sources: Klompas et al. (2022), for pneumonia; College of Nurses of Ontario (2026b), for the Scope of Practice standard.",
    n: `Also for pneumonia prevention: avoid intubation where possible, and early enteral rather than parenteral nutrition.

Stable, long-term support means, for example, home CPAP or a long-term tracheostomy with established settings, when the setting supports it and the RPN is competent. RNs work with respiratory therapists and physicians.

Every nurse watches for delirium, weakness and pressure injury and reports them.

Advanced, optional for PN students: the ABCDEF bundle. Assess, prevent and manage pain; Both spontaneous awakening and breathing trials; Choice of analgesia and sedation; Delirium; Early mobility and exercise; Family engagement. Complete use is linked with less delirium, less time on the ventilator and better survival (Pun et al., 2019).

Other complications: lung injury from large breaths, low blood pressure, oxygen toxicity, pressure injury and VTE.

Before this slide, ask chapter question 15: which action prevents ventilator-associated pneumonia?` });
  S({ dark: true, k: "Ms. Tremblay · Case 2, day 2 on the medical unit", t: "Restless and breathless at 0600", max: 22, body: [
    { vit: [["SpO₂", "89%", "on 6 L/min", "bad"], ["Resp. rate", "30", "", "bad"], ["Heart rate", "122", "", "bad"], ["Blood pressure", "96/58", "", "bad"], ["Lactate", "3.4", "0.5–2.5", "bad"]] },
    { p: "Linda Tremblay, 47, is being treated for a **kidney infection**. Yesterday she needed 2 L/min. Now she has fine crackles at both bases. T 39.1 °C." },
    { box: "ask", b: "Which finding best shows that her breathing is getting worse? Why would a kidney infection affect her lungs?" }],
    n: `Acute pyelonephritis with type 2 diabetes, on piperacillin-tazobactam [extended-spectrum penicillin with beta-lactamase inhibitor] IV.

Answers (chapter question 18). A respiratory rate of 30 with a tripled oxygen requirement. Sepsis injures the lungs from the blood side, through inflammatory chemicals in the circulation: this is an indirect cause of ARDS.

What happened next. High-flow nasal oxygen at 50 L/min, FiO₂ 0.70. Two hours later RR 34 and only two or three words at a time. pH 7.22, PaCO₂ 48, PaO₂ 63 mmHg. New opacities in both lungs, normal left ventricular function on echocardiography, BNP 38 ng/L. She was intubated in the ICU.` });
  S({ k: "15.3 ARDS", t: "Leaky lungs that oxygen cannot reach", split: .58, max: 22, left: [
    { steps: ["**Trigger:** pneumonia, aspiration, sepsis, trauma, pancreatitis", "**Leak:** protein-rich fluid floods the alveoli", "**Collapse:** surfactant is lost", "**Shunt:** more oxygen helps little; lungs are stiff"] },
    { box: "safety", b: "Sepsis or pneumonia, and **oxygen needs keep rising**? Escalate **urgently**." }], right: [{ fig: "f5" }], src: "From section 15.3 of the chapter.",
    n: `ARDS is a widespread inflammatory injury of both lungs, within 1 week of a known insult or new or worsening symptoms, with opacities in both lungs not fully explained by effusions, collapse or nodules, and respiratory failure not fully explained by heart failure or fluid overload (Matthay et al., 2024). It can also be recognized without intubation: a PaO₂ to FiO₂ ratio of 300 or less, or an SpO₂ to FiO₂ ratio of 315 or less when the SpO₂ is 97% or less, on high-flow oxygen at 30 L/min or more, or on NIV or CPAP with at least 5 cmH₂O.

Severity by the PaO₂ to FiO₂ ratio in intubated clients, on PEEP of 5 cmH₂O or more: mild 201 to 300, moderate 101 to 200, severe 100 or less.

Escalate urgently to the most responsible provider and the outreach or rapid response team when the oxygen requirement keeps rising, when a client on HFNO or NIV still has a high respiratory rate and accessory muscle use, when PaCO₂ starts to rise or consciousness falls, or when signs of shock appear.` });
  S({ k: "15.3 ARDS or heart failure?", t: "Both lungs are white. Why?", max: 21, body: [
    { table: [["", "ARDS", "Cardiogenic pulmonary edema"], ["**Cause**", "Leaky capillaries", "High pressure from a failing left ventricle"], ["**History**", "Sepsis, pneumonia, aspiration, trauma", "Heart failure, ischemia, valve disease, fluid overload"], ["**Diuretics**", "Little immediate improvement", "Often **rapid** improvement"], ["**Echo, BNP**", "Left ventricle often normal; BNP normal or mildly raised", "Reduced function; BNP usually **high**"], ["**Oxygen**", "**Poor** response", "Usually better; CPAP or NIV often helps quickly"]], w: [2, 4.8, 5.4], less: 0 }], src: "From Table 15.10 of the chapter.",
    n: `Before this slide, ask chapter question 20: which findings support ARDS in Ms. Tremblay?

Hers fit ARDS: new opacities in both lungs with normal left ventricular function, BNP 38 ng/L, onset within 48 hours of sepsis, and hypoxemia that responds poorly to a high FiO₂.` });
  S({ k: "15.3 ARDS care and recovery", t: "Treat the cause, protect the lungs, plan for after", max: 22, body: [
    { cards: [{ h: "The team", c: "accent3", b: ["Treats the **trigger**", "Generally avoids **extra fluid** once shock has resolved", "Leads ventilation and **prone positioning**"] }, { h: "Every nurse", c: "accent4", b: ["Trends **oxygen needs,** work of breathing, alertness", "**Escalates** any worsening"] }, { h: "Months later", c: "accent5", b: ["Weakness, memory, mood, **nightmares**", "Ask about **rehabilitation**"] }], dot: true },
    { box: "key", b: "**No medication** reverses the lung injury itself. The lungs need time and protection." }], src: "From section 15.3 of the chapter.",
    n: `In a Toronto group followed for 5 years, lung function returned to near normal, yet survivors still had exercise limits, reduced quality of life and psychological problems, and families felt distress (Herridge et al., 2011).

Ms. Tremblay was extubated on day 9. She needs help to stand and has nightmares about "being trapped." Discuss what you would tell her daughter (chapter question 24).

Advanced, optional for PN students. Tidal volume 4 to 8 mL/kg of predicted body weight and plateau pressure below 30 cmH₂O; prone positioning for more than 12 hours a day in severe ARDS (Fan et al., 2017; Qadir et al., 2024). Proning is a planned team procedure, usually with one person dedicated to the airway. Before the turn, check tube security and depth, empty the stomach of feeds as ordered, secure lines, protect the eyes. After the turn, confirm tube position, chest movement and capnography; pad the face, chest, hips and knees. Prepare the family for facial swelling. RN calculation, chapter question 21: 57 kg × 6 mL/kg = 342 mL, not 504 mL.

RN level: a client on a neuromuscular blocker cannot move, breathe or signal distress. Confirm deep sedation and analgesia before and throughout paralysis.

Older adults: talk early and honestly about goals of care. Glasses, hearing aids, sleep and early mobility reduce delirium.` });

  d.part("Clots: DVT and pulmonary embolism");
  S({ k: "15.4 Virchow's triad", t: "Most hospitalized clients have more than one", split: .5, max: 22, left: [
    { cards: [{ h: "Stasis", c: "accent3", b: ["Bed rest, casts, anesthesia, long trips"] }, { h: "Vein wall injury", c: "accent2", b: ["Surgery, trauma, central lines, past DVT"] }, { h: "Blood that clots easily", c: "accent4", b: ["**Cancer,** estrogen, pregnancy, sepsis"] }], cols: 1, dot: false },
    { box: "ask", b: "Find all three in Mrs. Okafor." }], right: [{ fig: "f6" }], src: "From section 15.4 of the chapter.",
    n: `Answer for Mrs. Okafor: vein injury from open pelvic surgery; stasis from limited walking and from removing her compression devices; clotting tendency from cancer and inflammation. Obesity adds a minor risk.

VTE affects at least 1 in 1,000 people each year. Major risk factors: active cancer, major trauma, surgery under general anesthesia lasting 30 minutes or more, bed confinement for 3 days or more, emergency caesarean section, and age over 70. Minor: estrogen therapy, pregnancy and the postpartum period, obesity, travel lasting more than 6 hours (BC Ministry of Health, 2024).

An unprovoked clot is much more likely to come back after treatment stops.` });
  S({ k: "15.4 Deep vein thrombosis", t: "One leg swollen? Compare, measure, never massage", split: .66, max: 22, left: [
    { ul: ["**Swelling of one leg,** pain, warmth, redness, edema", "Many hospital DVTs cause **no symptoms**", "Homans' sign is **unreliable**", "Measure both calves at the **same level**", "Check pulses, capillary refill, sensation"] },
    { box: "safety", h: "Whole leg swollen and mottled or discoloured", b: "The **limb** may be at risk. Escalate **urgently**." }], right: [{ fig: "f7" }], src: "Source: BC Ministry of Health (2024), for limb-threatening swelling and testing.",
    n: `Never massage a leg suspected of having a DVT. On darker skin, redness may look darker brown, purple or grey, or may not be visible, so rely on warmth, swelling, firmness, tenderness and a difference in calf size.

Cellulitis, muscle strain and heart failure can look similar, so diagnosis combines probability with testing. Outpatients: the prescriber calculates a Wells score. If DVT is unlikely, a D-dimer is checked. If likely, ultrasound is ordered promptly, and anticoagulation is started if testing will be delayed. Hospitalized clients go straight to imaging, because illness and surgery raise D-dimer. On compression ultrasound, a vein containing clot does not collapse.

A proximal DVT, in the popliteal, femoral or iliac veins, carries a much higher risk of PE than DVT confined to the calf.

About one-third of people develop post-thrombotic syndrome: lasting swelling, aching, heaviness and skin changes.` });
  S({ k: "15.4 Prevention", t: "The device works only when it is on the leg", max: 22, body: [
    { cards: [{ h: "Medication", c: "accent3", b: ["**LMWH** preferred at moderate to high risk", "Confirm the **vial strength** of heparin", "Not with **active bleeding,** very low platelets or an untreated bleeding disorder"] }, { h: "Compression device (IPC)", c: "accent4", b: ["For moderate to high clot risk **with** high bleeding risk", "Off **only** for bathing and walking", "**Never** on a leg with suspected DVT"] }, { h: "Movement", c: "accent5", b: ["Walk early, **ankle pumps,** enough fluid", "Adds to the medicine; does **not replace** it"] }], dot: true },
    { box: "key", h: "Reassess VTE risk", b: "At **admission, transfer, change in condition and discharge**. Was a held dose ever restarted?" }], src: "Source: Thrombosis Canada (2025c, 2026c).",
    n: `LMWH is low-molecular-weight heparin. Usual prophylaxis: dalteparin 5,000 units, enoxaparin 40 mg or tinzaparin 4,500 units [low-molecular-weight heparins], subcut once daily; or heparin [anticoagulant] 5,000 units subcut two or three times daily. Enoxaparin is reduced to 30 mg once daily when creatinine clearance is below 30 mL/min. Doses are adjusted for very low or very high body weight.

Heparin vials include a concentrated 10,000 units/mL (Pfizer Canada ULC, 2026). Calculation, chapter question 31: 5,000 units from 10,000 units/mL is 0.5 mL.

In medical inpatients, a platelet count below 50 × 10⁹/L is generally a contraindication. When bleeding risk falls, medication prophylaxis should be started. Fitted compression stockings are used if IPC is unavailable. Mechanical prophylaxis is also contraindicated with poor arterial flow to the legs or peripheral neuropathy.

Before this slide, ask chapter questions 25 and 26.` });
  S({ k: "15.5 Pulmonary embolism", t: "The right heart fails, and pressure falls", split: .56, max: 22, left: [
    { steps: ["Clot **blocks** the pulmonary arteries", "The right ventricle **stretches**", "It squeezes the left: **output and BP fall**", "The strained heart gets **less blood**", "**Obstructive shock,** then arrest"] },
    { box: "key", b: "Early deaths come mainly from **right heart failure**, more than from clot size." }], right: [{ fig: "f8" }], src: "Source: Thrombosis Canada (2026b).",
    n: `Without treatment, this cycle ends in obstructive shock and cardiac arrest. Troponin rises when the right ventricle is injured; BNP rises when it is stretched.

At the same time, gas exchange fails: lung beyond the clot is ventilated but not perfused. The client breathes faster, so PaCO₂ is usually low. A small clot near the lung surface can cause pulmonary infarction: pleuritic pain, hemoptysis and sometimes a pleural rub.

Before this slide, ask chapter question 29: put the steps in order.` });
  S({ k: "15.5 Recognizing PE", t: "Sudden breathlessness, and the lungs sound clear", max: 22, body: [
    { cards: [{ h: "Suspect it", c: "accent3", b: ["**Sudden** dyspnea", "Chest pain on breathing in, blood in sputum", "Fast heart rate, low SpO₂", "One **swollen leg;** a sense of doom"] }, { h: "Getting worse", c: "accent4", b: ["HR **over 110** and staying there", "**Rising oxygen needs**", "Systolic **90–100**", "**Fainting** or nearly"] }, { h: "Rapid response or code", c: "accent2", b: ["Systolic **below 90,** or down **more than 40**", "Fainting, **shock**", "Falling alertness"] }], dot: true },
    { box: "safety", b: "Do **not** dismiss dyspnea because the chest is clear. Oxygen to target, full vital signs, **notify the provider**." }], src: "Sources: Shared Health (2024); Thrombosis Canada (2026b), for the warning signs.",
    n: `Suspect PE when a client with VTE risk factors has sudden dyspnea, pleuritic chest pain, tachycardia or hypoxemia, even when the lungs sound clear.

Other warning signs: a shock index (heart rate divided by systolic pressure) above 1, lactate above 2.0 mmol/L, more than 4 L/min by nasal prongs, and new right ventricular strain on ECG, troponin or imaging. Distended neck veins and a new murmur suggest right heart strain. Cardiac arrest is also a reason to call a code. If the client faints, lie them flat and call a rapid response. For confirmed intermediate-high or high-risk PE, request review by the pulmonary embolism response team where there is one.

Stay with a client who feels doom, and treat it as a physical cue, not only an emotional one.

Older adults may show only new confusion, a fall or unexplained tachycardia. In pregnancy, specific Canadian diagnostic guidance applies, and LMWH is the treatment of choice.` });
  S({ k: "15.5 Confirming PE", t: "In hospital, go straight to imaging", max: 22, body: [
    { cards: [{ h: "Outpatient, PE unlikely", c: "accent3", b: ["**PERC** checklist, then **D-dimer** if any item is present", "Positive D-dimer: **CT**"] }, { h: "PE likely", c: "accent4", b: ["**Anticoagulate urgently,** unless bleeding risk is high", "Then imaging. **No D-dimer**"] }, { h: "Unstable", c: "accent2", b: ["Resuscitate", "**Urgent** imaging or bedside echo"] }], dot: true },
    { box: "teach", h: "Before CT pulmonary angiography", b: "**Creatinine, contrast allergy, large-bore IV.** Unstable? Monitor, oxygen and an **escort**." }], src: "Source: BC Ministry of Health (2024).",
    n: `Hospitalized clients go straight to imaging, because D-dimer is raised in most inpatients.

The prescriber estimates probability with the Wells score. PERC criteria: age 50 or older, heart rate 100 or more, SpO₂ below 95% on room air, swelling of one leg, hemoptysis, surgery or trauma within 4 weeks, prior VTE, estrogen use (Kline et al., 2008). If none is present in a client whose PE is unlikely, no further testing is needed. PERC must not be used when PE is likely. After age 50, a normal D-dimer is below age × 10 µg/L FEU.

The IV is preferably in the antecubital fossa. A V/Q scan is used when contrast is contraindicated, and often in pregnancy. A normal ECG does not exclude PE, and a chest X-ray is often normal.

Try chapter question 27: a 44-year-old in a walk-in clinic.` });
  S({ k: "15.5 SBAR", t: "0300: the compression devices are on the floor", max: 20, big: true, body: [
    { table: [["SBAR", "What was said"], ["Situation", "“… He has new, sudden shortness of breath and his saturation is 88% on room air. I'm worried about a pulmonary embolism.”"], ["Background", "“… He has metastatic prostate cancer. His dalteparin has been held for a low platelet count, and he hasn't been wearing his compression devices.”"], ["Assessment", "“Respiratory rate 28, heart rate 118, BP 108 over 70, down from 134 systolic. … His left calf is swollen and tender.”"], ["Recommendation", "“I'd like you to assess him now. … I'll call a rapid response if his systolic drops below 90 or he becomes confused.”"]], w: [2.6, 9.2], less: 0 },
    { box: "ask", b: "Why does this fit PE better than worsening pneumonia?" }], src: "From the Clinical Judgment box in section 15.5; SBAR structure after Toronto Rehabilitation Institute & Canadian Patient Safety Institute (2010).",
    n: `Mr. Peter Haldane, 71, was admitted 3 days ago with pneumonia, which was improving. He woke "short of breath and scared."

Points to listen for: a sudden setback while his pneumonia was improving, new hypoxemia and tachycardia, no new chest findings, active cancer, no medication prophylaxis and a swollen calf. His platelet count had recovered from 42 to 96 × 10⁹/L, above the usual limit of 50 for prophylaxis, but the dalteparin was never restarted.

More of the call: "Saturation 93% now on 4 litres by nasal prongs. Chest is clear." "Would you like a CT pulmonary angiogram, ECG, troponin, BNP, blood gas and creatinine? Should we start anticoagulation? His platelet count this morning was 96."

Who does what: the RN stays with him, starts oxygen and calls. An RPN can monitor the RN's other clients. Reassess vital signs every 15 minutes, and document the call, the orders and the read-back.` });
  S({ k: "15.4 Canadian context", t: "Choose a drug the client can follow up at home", max: 22, split: .5, left: [
    { box: "canada", h: "Distance and trust", b: "In a **fly-in community**, suspected PE may mean a nursing station, an **air transfer** and long separation from family. For First Nations, Inuit and Métis clients, this sits within the effects of **colonialism** on health and trust." }], right: [
    { cards: [{ h: "Culturally safe care", c: "accent5", b: ["Ask **who** should be part of decisions", "**Interpreter,** patient navigator, teach-back", "Ask **respectfully** about traditional medicines; support them where safe; review with the pharmacist", "No lab nearby? A drug **without frequent INR tests** may be safer"] }], dot: true }], src: "Sources: Mendelson et al. (2026); National Collaborating Centre for Indigenous Health (2019).",
    n: `Most hospital beds are in community hospitals, and few hospitals have organized emergency systems for PE. Canadian experts call equitable access to PE treatment a national priority. Critical care capacity varies widely and is lowest in the territories (Fowler et al., 2015).

Welcome medical escorts and family, including during transfers.

Before this slide, ask chapter question 36. Ms. Ellen Sutherland, 59, lives in a fly-in First Nations community and drinks a tea made from plants her grandmother taught her to gather. How do you begin that conversation?` });

  d.part("Treatment");
  S({ dark: true, k: "Mrs. Okafor · her results come back", t: "What do these results tell you?", max: 22, body: [
    { vit: [["PaO₂", "56", "80–100", "bad"], ["PaCO₂", "30", "35–45", "bad"], ["pH", "7.49", "7.35–7.45", "bad"], ["Troponin I", "96", "45 or less", "bad"], ["BNP", "310", "50 or less", "bad"]] },
    { p: "CT shows clots in **both lungs** and a right ventricle larger than the left. Her blood pressure is still normal. The team starts IV heparin." },
    { box: "ask", h: "Work it out", b: "98 kg. Heparin 20 units/kg/h. Bag: 25,000 units in 500 mL. What pump rate, in mL/h? Who double-checks it?" }],
    n: `Troponin and BNP in ng/L. ECG: sinus tachycardia, new incomplete right bundle branch block, T-wave inversion V1 to V3. RV/LV ratio 1.2. Bicarbonate 23, platelets 246, creatinine 68.

Answers (chapter questions 4 to 6). Acute respiratory alkalosis with hypoxemia. Troponin, the ventricular ratio and the ECG changes show right ventricular strain. Pump rate: 20 × 98 = 1,960 units/h; 25,000 ÷ 500 = 50 units/mL; 1,960 ÷ 50 = 39.2 mL/h. A second nurse independently double-checks concentration, rate and pump programming.

Risk classes decide treatment. High risk: unstable. Intermediate-high: normal blood pressure, a raised severity score, and both right ventricular dilation and raised troponin. Intermediate-low: normal blood pressure, a raised severity score, and one of the two but not both. Low: normal blood pressure, a low severity score and no right ventricular strain (Thrombosis Canada, 2026b). Mrs. Okafor is intermediate-high. Classes are not fixed: she could become high risk within hours.` });
  S({ k: "15.6 Anticoagulants", t: "They stop the clot growing. They do not dissolve it", max: 19, big: true, body: [
    { table: [["Medication", "Monitor", "Remember"], ["**Heparin, IV** (high-alert)", "aPTT, platelets, CBC", "**Independent double-check.** Protamine reverses it"], ["**Enoxaparin, dalteparin**", "CBC, creatinine", "Specialist advice if CrCl below 30. Do not expel the air bubble"], ["**Apixaban, rivaroxaban**", "Creatinine, liver enzymes, CBC", "**Missed doses** lose protection. Rivaroxaban **with food**"], ["**Dabigatran**", "Kidney function closely", "Not if CrCl below 30. Swallow **whole**"], ["**Warfarin**", "**INR 2.0–3.0**", "Overlap with an injectable. Diet, alcohol, drug interactions"]], w: [3.3, 3.2, 5.7], less: 0 },
    { box: "safety", h: "IV heparin: stop and notify", b: "For **bleeding**, or a **platelet fall of more than 30% after day 5**" }], src: "From Table 15.15 of the chapter.",
    n: `CrCl is creatinine clearance in mL/min. Classes: heparin [anticoagulant]; enoxaparin, dalteparin and tinzaparin [low-molecular-weight heparins]; apixaban, rivaroxaban and edoxaban [direct factor Xa inhibitors]; dabigatran [direct thrombin inhibitor]; warfarin [vitamin K antagonist].

For most clients with low-risk PE and for DVT, a direct oral anticoagulant is preferred. Treatment lasts at least 3 months. DOACs should not be prescribed in pregnancy or breastfeeding (Thrombosis Canada, 2025b). Avoid intramuscular injections.

Rivaroxaban: caution at CrCl 15 to 30, not recommended below 15. Apixaban: caution at CrCl 15 to 29, not recommended below 15 or on dialysis. LMWH builds up in kidney failure; rotate abdominal sites.

Reversal: protamine sulfate for heparin, given slowly, only partly effective for LMWH; for life-threatening bleeding on apixaban or rivaroxaban, prothrombin complex concentrate to aid hemostasis (andexanet alfa is no longer marketed in Canada); idarucizumab for dabigatran. Warfarin with INR above 4.5 but below 10 and no bleeding: hold doses as directed; vitamin K is not routinely needed. Major bleeding needs urgent reversal per protocol.

Dabigatran and edoxaban start only after at least 5 days of LMWH. Before a procedure: stop IV heparin 4 to 6 hours ahead, and give the last once-daily therapeutic LMWH dose 2 days ahead. IV heparin is paused during an alteplase infusion. Vitamin K may be given if the INR is above 10.

A caught pump error is a near miss: correct it and report it (College of Nurses of Ontario, 2026a; chapter question 32).` });
  S({ dark: true, k: "Mrs. Okafor · 1000 to 1400, one flow sheet", t: "Her pressure is still above 90. Is she safe?", max: 21, body: [
    { table: [["Time", "Oxygen", "SpO₂", "HR", "BP", "RR", "Urine"], ["1000", "Room air", "87%", "116", "128/82", "28", ""], ["1200", "4 L/min", "91%", "118", "112/74", "28", "60 mL"], ["1400", "6 L/min", "90%", "124", "**94/60**", "32", "**20 mL**"]], w: [1.3, 2, 1.5, 1.4, 2, 1.3, 1.8], less: 0 },
    { p: "At 1400 she is **dizzy** when she sits up. Her skin is cool and clammy. Lactate **2.9**." },
    { box: "ask", b: "What was her pressure before surgery? What has changed most? What is the priority problem?" }],
    n: `Urine is the total since the last entry, over 2 hours. Capillary refill 4 seconds. Preoperative baseline BP 142/86.

Answer (chapter question 7): falling cardiac output from a failing right ventricle, as her PE progresses into obstructive shock. A systolic drop from 142 to 94 is 48 mmHg: more than the 40 mmHg that calls for a rapid response, even though she is above 90. Her shock index is 124 ÷ 94 = 1.3.

Then go to the question on the next slide.` });
  d.q("q6", { k: "15.6 Check your understanding", t: "Which plan should you put in place?", why: [["D", "A drop of more than 40 with signs of shock needs the team now"], ["Not A", "A large, fast bolus can overstretch a failing right ventricle"], ["Not B", "The clot is the problem: anticoagulation continues"], ["Not C", "She is close to fainting. She stays in bed, on a monitor"]],
    na: `What happened next. She was transferred to the ICU. Because she had major surgery 3 days ago, systemic thrombolysis was contraindicated, so she received low-dose alteplase through catheters placed via the right femoral vein. Forty-eight hours later: HR 92, BP 132/80, SpO₂ 95% on 2 L/min, and better right ventricular function. She has been switched to apixaban, and discharge teaching begins.` });
  S({ k: "15.6 Thrombolysis and bleeding", t: "Alteplase breaks down every clot in the body", max: 22, body: [
    { cards: [{ h: "During thrombolysis", c: "accent3", b: ["**Neurological checks,** vital signs often", "**No new punctures,** no IM injections", "Inspect sites, gums, urine, stool", "**Bed rest,** fall precautions"] }, { h: "Any significant bleed", c: "accent4", b: ["**Stop or hold** the anticoagulant", "**Pressure** where possible", "Check **BP and perfusion;** CBC, clotting, creatinine", "Time of the **last dose;** notify"] }], dot: true },
    { box: "safety", h: "Sudden headache, new weakness, speech change, or less alert", b: "**Stop the infusion** and call the provider **immediately**. Major bleeding: the same." }], src: "From section 15.6 of the chapter.",
    n: `Alteplase [thrombolytic (tissue plasminogen activator)] is high-alert. Systemic thrombolysis is first-line for high-risk PE when there are no contraindications. It causes major bleeding in about 9.9% of clients and bleeding in the brain in about 1.7% (Thrombosis Canada, 2026b). Contraindications include previous bleeding in the brain, recent ischemic stroke, a brain tumour, recent major surgery or trauma, and active bleeding (Konstantinides et al., 2020). Use two dedicated IV lines and continuous cardiac monitoring.

After femoral access, check the site, distal pulses and the limb (chapter question 9).

Supporting a client with PE: oxygen to target; only small, prescribed fluid challenges; norepinephrine for hypotension; pain relief, with opioids used cautiously.

Going Deeper, RN required and PN optional: full-dose thrombolysis is not recommended in intermediate-high risk PE. A vena cava filter is for a recent proximal DVT or acute PE when anticoagulation cannot be given; a retrievable filter is removed once anticoagulation is established. The team is cautious about intubation, because sedation and positive pressure can cause collapse in a failing right ventricle.` });
  S({ k: "15.6 Heparin-induced thrombocytopenia", t: "“The platelet count was still normal”", max: 22, body: [
    { vit: [["Day 3 (peak)", "310"], ["Day 7", "152", "150–400"], ["Fall", "Over half", "", "bad"]] },
    { cards: [{ h: "Think HIT", c: "accent2", b: ["Fall of **more than 30%,** starting **5 to 10 days** after heparin: **report at once**", "It causes **clots,** not usually bleeding", "Compare with the **peak,** not the range"] }, { h: "Act", c: "accent5", b: ["**Stop all heparin:** LMWH, flushes, locks", "Non-heparin anticoagulant **as prescribed**", "**No warfarin** until the count recovers to **150 or more**"] }], dot: true }], src: "Source: Thrombosis Canada (2026a).",
    n: `Platelets in × 10⁹/L. HIT can start within 24 hours if the client received heparin in the past 3 months.

The practice story: Mrs. Arsenault, 66, on IV heparin for a DVT, said her other leg felt tight. An RPN noticed the trend and went straight to Jasmine, the RN. The resident suspected HIT. The infusion was stopped, the flushes were removed from her bedside, the pharmacist helped set up argatroban [direct thrombin inhibitor], and an ultrasound showed a new DVT. "The trend matters more than the single number."

Also: avoid platelet transfusion unless the client is bleeding or needs a high-risk procedure. Remove heparin-coated catheters. Document HIT as an adverse drug reaction. Warfarin during acute HIT can cause limb ischemia and gangrene (Apotex Inc., 2026); it may be started only once the count has stopped falling and returned to 150 or more, and it overlaps with the non-heparin anticoagulant for at least 5 days.

RN practice: chapter question 28, the bow-tie on Mr. Fortin.` });
  S({ k: "15.6 Scope in practice", t: "Stable on tablets, or on a drip?", max: 21, body: [
    { table: [["Client", "Typical role"], ["Low-risk PE or DVT, on an **established DOAC,** stable, going home", "**RPN** can care and teach autonomously"], ["Intermediate-low risk PE on LMWH, oxygen **stable or falling**", "**RPN** may provide care, with clear triggers and an **RN readily available**"], ["Intermediate-high or high-risk PE, **IV heparin titration,** thrombolysis, HFNO, NIV or ventilator for acute failure", "**RN** provides care"]], w: [7.2, 5], less: 0 },
    { box: "scope", h: "RPNs consult for", b: "More breathless, more oxygen, HR **above 110**, falling BP, fainting, chest pain, **bleeding**, new leg swelling, new confusion, platelet fall, **any heparin infusion order**, or whenever **unsure**" }], src: "From Table 15.16 of the chapter; College of Nurses of Ontario (2026b), for the standard.",
    n: `Heart rate means persistently above 110. The platelet trigger is a fall of more than 30% after day 5 of heparin. SpO₂ below target, light-headedness and hemoptysis are also triggers. The RPN consults the RN and notifies the most responsible provider as appropriate.

Signs of bleeding: black or bloody stools, blood in urine, vomiting blood, severe headache, new neurological change, or a large hematoma.

Before this slide, ask chapter question 35: which client is most appropriate to assign to an RPN?` });
  S({ k: "15.6 Client teaching", t: "Going home on a blood thinner", max: 22, body: [
    { cards: [{ h: "Every day", c: "accent5", b: ["**Same time,** exactly as prescribed", "**Never double** a dose", "Do not stop without asking", "**Ask before** ibuprofen, ASA, herbal products"] }, { h: "Emergency department", c: "accent4", b: ["**Black** or bloody stools, blood in urine", "Bleeding that **will not stop**", "A **head injury**"] }, { h: "Call 911", c: "accent2", b: ["New or worse breathlessness, chest pain, **fainting,** coughing blood", "**Sudden severe headache**", "Weak on one side, trouble speaking"] }], dot: true }], src: "From the Patient Education box in section 15.6 of the chapter. See also Thrombosis Canada (2024).",
    n: `ASA is acetylsalicylic acid [antiplatelet, salicylate]; ibuprofen [NSAID]. If you miss a dose, follow the instructions your pharmacist gave you. Take rivaroxaban with food. Treatment usually lasts at least 3 months. Tell every health care provider, dentist and pharmacist. Avoid contact sports; walking is encouraged. Vomiting blood is also a reason to go to the emergency department. Call the same day for nosebleeds or gum bleeding that keeps coming back, unusual bruising, or a new swollen, painful leg.

What to expect: most people feel much better within a month and close to normal within 3 to 6 months. Almost half of PE survivors report lasting breathlessness on exertion (Mendelson et al., 2026). Still short of breath a few months from now? Tell your provider.

Use teach-back. Before this slide, ask chapter question 10: which statement shows that Mrs. Okafor needs more teaching?` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: write one trend you will check on your next shift that you do not usually check.

For next time: Case 1 and Case 2 online, and the practice questions for sections 15.1 to 15.6.`);
  d.closing(["Agency for", "Apotex", "BC Ministry", "College of Nurses of Ontario. (2026a)", "College of Nurses of Ontario. (2026b)", "College of Nurses of Ontario. (2025)", "Fan", "Fowler", "Herridge", "Kline", "Klompas", "Konstantinides", "Matthay", "Mendelson", "Mirabile", "National Collaborating", "Pfizer", "Pun", "Qadir", "Rochwerg", "Shared Health", "Siemieniuk", "Thrombosis Canada. (2025b)", "Thrombosis Canada. (2025c)", "Thrombosis Canada. (2026a)", "Thrombosis Canada. (2026b)", "Thrombosis Canada. (2026c)", "Toronto"]);
};
