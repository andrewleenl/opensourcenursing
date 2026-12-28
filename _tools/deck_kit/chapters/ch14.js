// Chapter 14. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch14_.*\.pptx$/.test(f));
exports.caps = { f9: "Chest X-ray in severe COPD: large, dark lungs, a low, flat diaphragm and a narrow heart." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "gown_o2", topics: ["Why air gets in easily but cannot get out", "Asthma: control, inhalers and the acute attack", "COPD: controlled oxygen, NIV and living well", "Bronchiectasis and cystic fibrosis"],
    n: `Welcome to Chapter 14. In obstructive lung disease, air goes in fairly easily but cannot get out fast enough or completely enough. This session follows that one problem through four conditions: asthma, COPD, bronchiectasis and cystic fibrosis.

Two clients come with us. Walter Fraser, 71, has a COPD exacerbation. Priya Sandhu, 24, has a severe asthma attack.

COPD is chronic obstructive pulmonary disease.

Timing for two hours: how obstruction works, about 15 minutes; asthma, about 40; COPD, about 50; bronchiectasis and cystic fibrosis, about 15.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Explain why **breathing out** is slow in four diseases", "Interpret **spirometry, peak flow** and blood gases", "Recognize a **worsening** attack and escalate", "Give **inhalers and controlled oxygen** safely", "Tell **RPN and RN** accountabilities apart", "Teach in a **culturally safe,** practical way"], cols: 2 }],
    n: `In full, the chapter asks you to: explain how narrowed airways, lost elastic recoil and retained mucus slow exhalation, and compare the four diseases; interpret spirometry, peak expiratory flow, pulse oximetry and arterial blood gases in Canadian reporting units; recognize a silent chest, a rising PaCO₂ and a falling level of consciousness, and escalate with SBAR; apply current Canadian and international recommendations; differentiate RPN and RN accountabilities by authority, competence, context and the client's complexity, predictability and risk; and plan teaching that addresses smoking, housing, exposures and access to care.

Going Deeper boxes are required for RN students and optional for PN students. Advanced boxes are optional for PN students.` });
  S({ dark: true, k: "Mr. Fraser · Case 1, emergency department", t: "Four days into a cold", max: 22, body: [
    { vit: [["SpO₂", "84%", "room air", "bad"], ["Resp. rate", "28", "", "bad"], ["Heart rate", "108", "", "bad"], ["Blood pressure", "146/88"], ["Temperature", "37.9 °C"]] },
    { p: "Walter Fraser, 71, a retired welder, has COPD. He is braced on the stretcher rails, speaking in short phrases. His sputum has turned **thick and yellow-green** and has doubled." },
    { box: "ask", b: "What do the sputum changes suggest? What oxygen order do you expect?" }],
    n: `He was diagnosed 8 years ago, has a 50 pack-year history and still smokes about 10 cigarettes a day. He takes tiotropium [long-acting muscarinic antagonist] daily and salbutamol [short-acting beta-2 agonist] as needed, now every 2 hours. He has had two courses of prednisone and antibiotics in the past year. Barrel chest, neck muscles in use, pursed lips, expiratory wheeze, coarse crackles at both bases. Alert and oriented.

Answers (chapter questions 1 and 2). More purulent sputum with more breathlessness and volume supports a 5-day antibiotic course. Expect controlled oxygen to a target SpO₂ of 88 to 92%: not a non-rebreather to 100%, and not "no oxygen until the blood gas."

Remember that he is alert and oriented now. We come back to him.` });

  d.part("How obstruction works");
  S({ k: "Introduction", t: "Three things every breath out needs", max: 22, body: [
    { cards: [{ h: "A wide airway", c: "accent3", b: ["Halve the radius: resistance rises about **16 times**", "So a little mucus or swelling matters"] }, { h: "Elastic recoil", c: "accent4", b: ["Recoil **empties** the lung", "Lost in **emphysema:** fills easily, empties slowly"] }, { h: "Airways that stay open", c: "accent5", b: ["Small airways can **collapse early**", "Pushing harder **does not help**"] }], dot: true },
    { box: "ask", h: "Try it", b: "Breathe in fully. Now breathe in and out only at the top. This is what trapped air feels like." }], src: "From the introduction to the chapter.",
    n: `Normal quiet exhalation is passive: stretched elastic fibres recoil.

Bronchioles have no cartilage. They stay open because of the outward pull of the alveolar walls attached around them, called radial traction. Its loss is central to emphysema.

The main cause of hypoxemia in asthma and COPD is V/Q mismatch, not a thickened barrier. The lung protects itself with hypoxic pulmonary vasoconstriction: arterioles narrow where ventilation is poor and send blood to better-ventilated areas. This matters later, when we talk about oxygen.

For the short breathing exercise, tell students to stop if they feel dizzy, and that nobody has to take part.` });
  S({ k: "14.1 Mechanisms", t: "Inside, in the wall, or outside the airway", max: 21, body: [
    { table: [["Where", "What goes wrong", "Seen in", "Reversible?"], ["**Inside**", "Mucus, plugs, pus", "Chronic bronchitis, asthma, bronchiectasis, CF", "Partly"], ["**In the wall**", "Muscle tightens, lining swells, scars form", "Asthma, chronic bronchitis", "Tightness and swelling: **yes.** Scars: **no**"], ["**Outside**", "Lost support and recoil", "Emphysema", "**No**"]], w: [2, 3.8, 3.7, 3.3], less: 0 },
    { box: "key", h: "Obstructive or restrictive?", b: "Obstructive: the problem is getting air **out**. Restrictive: the problem is getting air **in**." }], src: "From Table 14.3 of the chapter.",
    n: `CF is cystic fibrosis. Alpha-1 antitrypsin deficiency also causes emphysema.

Restrictive examples are pulmonary fibrosis and neuromuscular weakness: all lung volumes shrink. In obstruction, lung volumes tend to increase. Some clients have both.

Asthma is the classic variable, largely reversible obstruction. COPD is persistent obstruction that may improve partly but never returns to normal. Long-standing, poorly controlled asthma can itself cause fixed obstruction through remodelling.` });
  S({ k: "14.1 Air trapping", t: "Each breath leaves a little air behind", max: 22, body: [
    { steps: ["**Flat diaphragm:** neck and shoulder muscles take over, tripod position", "**Hard work:** breathless even at rest", "**Barrel chest,** hyperresonant to percussion", "**Blood pressure can fall:** less blood returns to the heart"] },
    { box: "key", h: "What helps", b: "**More time to breathe out:** a slower rate, pursed lips, and treating anxiety" }], src: "From section 14.1 of the chapter.",
    n: `This is hyperinflation. It can be long-standing, as in emphysema, or develop within minutes when fast breathing during exercise, anxiety or an exacerbation leaves less time to breathe out. Blood pressure falls especially when positive-pressure ventilation is added.

Going Deeper, RN required and PN optional: when a breath begins before exhalation is complete, pressure stays raised in the alveoli. This is auto-PEEP. The breathing muscles must overcome it before air moves in. Rapid manual bagging or high ventilator rates stack breaths on trapped air; pressure in the chest rises, venous return falls and blood pressure can collapse. Briefly disconnecting the bag or circuit to allow full exhalation is an emergency manoeuvre the team may use.

Long-term low oxygen narrows the pulmonary arterioles and raises pulmonary artery pressure. Over years the right ventricle thickens and may fail: cor pulmonale.` });
  S({ k: "14.1 Measuring it", t: "Does the airway open up again?", max: 22, body: [
    { cards: [{ h: "COPD", c: "accent4", b: ["FEV₁/FVC still **below 0.70** after a bronchodilator", "**Persistent**"] }, { h: "Asthma, in adults", c: "accent3", b: ["Low ratio, then FEV₁ rises **12% and 200 mL** or more", "Normal test does **not** rule it out"] }, { h: "Peak flow", c: "accent5", b: ["Best for **change over time**", "Varies **over 20%** in a day: supports asthma"] }], dot: true },
    { box: "ask", h: "Work it out", b: "FEV₁ 2.10 L before salbutamol and 2.45 L after. FEV₁/FVC was 0.66. Asthma pattern or COPD pattern?" }], src: "Sources: Bourbeau et al. (2023); Yang et al. (2021).",
    n: `FEV₁ is the volume breathed out in the first second. FVC is the total volume breathed out forcefully after a full breath in. The test is usually repeated 15 minutes after salbutamol. In asthma, the improvement can also follow a trial of controller therapy.

Answer (chapter question 9): FEV₁ rose 350 mL, about 17%. This is obstruction with significant reversibility, consistent with asthma.

A methacholine challenge is used when spirometry is normal but asthma is still suspected.

Nurse's role: spirometry is not a controlled act. Confirm the order and whether bronchodilators should be held, and for how long. Screen for recent eye, chest or abdominal surgery, a recent heart attack or an untreated pneumothorax. Stop and assess if the client becomes lightheaded, has chest pain or desaturates. Interpreting the result for diagnosis is the health care provider's role.` });

  d.part("Asthma");
  S({ k: "14.2 Asthma", t: "Three things narrow the airway at once", max: 22, body: [
    { fig: "f2" },
    { cards: [{ h: "Tight muscle", c: "accent3", b: ["Bronchodilators work in **minutes**"] }, { h: "Swollen wall", c: "accent4", b: ["Inhaled corticosteroids take **days to weeks**"] }, { h: "Mucus", c: "accent5", b: ["Inhaled corticosteroids **reduce** it"] }], dot: false }], src: "From section 14.2 of the chapter.",
    n: `Asthma is a chronic inflammatory disorder. The key word is variable: between flares a client may feel and test completely normal.

How it happens. Sensitization: the body makes IgE to an allergen, which coats mast cells. Early phase, within minutes: histamine and leukotrienes tighten and swell the airway. Late phase, 4 to 8 hours: eosinophils move in and inflammation becomes sustained. Remodelling, over months to years: scarring makes part of the obstruction permanent.

Triggers: viral infections (the most frequent cause of severe exacerbations), allergens, tobacco and cannabis smoke, wildfire smoke, cold dry air, exercise, strong odours, stress, reflux, beta-blockers and, in susceptible people, acetylsalicylic acid [NSAID].

A client who says their "puffer stopped working" after relying on a reliever alone is describing inflammation that no bronchodilator can treat.` });
  S({ k: "14.2 Assessing control", t: "Well controlled means all of these", max: 22, split: .56, left: [
    { ul: ["Daytime symptoms **2 days a week or fewer**", "Night symptoms **less than 1 night a week,** and mild", "Reliever **2 doses a week or fewer**", "Normal activity; no missed work or school", "Only mild, infrequent flare-ups", "FEV₁ or peak flow **90% or more** of personal best", "Peak flow varies **less than 10–15%** in a day"] }], right: [
    { box: "safety", h: "Higher risk of an attack", b: "A past severe attack, poor control, current smoking, or **more than two short-acting reliever inhalers a year**" },
    { box: "ask", b: "Salbutamol 4 days most weeks, and a cough at night once a week. Controlled?" }], src: "Source: Yang et al. (2021).",
    n: `Answer (chapter question 11): not well controlled. Review adherence, technique and triggers before any step-up.

Ask about symptom pattern, night waking, activity limits, reliever use, oral corticosteroid courses, emergency visits, intensive care and past intubation. Ask the client to show you their inhaler technique and describe their action plan.

Wheeze is a poor guide to severity, because air must move to produce it.

Social determinants: damp or crowded housing with mould, low income that limits access to controller medication, and limited access to primary care. Low socioeconomic status is among the factors that raise the risk of exacerbations.` });
  S({ k: "14.2 Long-term treatment", t: "A reliever alone leaves the inflammation untreated", max: 22, body: [
    { cards: [{ h: "Lower risk, very mild or mild", c: "accent3", b: ["As-needed salbutamol, **or** daily low-dose ICS, **or** as-needed budesonide-formoterol"] }, { h: "Mild, higher risk", c: "accent4", b: ["**Stop** the reliever-only plan", "Daily ICS, or as-needed budesonide-formoterol"] }, { h: "Still not controlled", c: "accent2", b: ["Check **adherence and technique**", "Then **step up**"] }], dot: true },
    { box: "safety", b: "**Never** a long-acting beta-2 agonist **alone** in asthma. Always with an inhaled corticosteroid (ICS)." }], src: "Sources: Yang et al. (2021); Global Initiative for Asthma (2026).",
    n: `This is the Canadian Thoracic Society approach for people aged 12 and older. Budesonide-formoterol is an inhaled corticosteroid with a fast long-acting beta-2 agonist. A daily ICS comes with an as-needed reliever. Budesonide-formoterol is preferred when the client still does not take a daily ICS despite education. Step up means a daily ICS and long-acting beta-2 agonist combination, adding montelukast, or a higher ICS dose. Severe asthma may need biologic agents.

Overuse of short-acting relievers is linked to more exacerbations and higher mortality. Asthma is an inflammatory disease, so almost every client needs an ICS-containing treatment. The guidelines differ on one point: the Canadian Thoracic Society still accepts as-needed salbutamol alone for very mild, well-controlled, lower-risk asthma; the Global Initiative for Asthma (2026) does not recommend it. Both agree that a client at higher risk must not be left on salbutamol alone.

Lifespan. Young children: a spacer with a correctly sized face mask; teach the caregiver, and monitor growth. Pregnancy: uncontrolled asthma is a greater risk than the usual controller medications; encourage clients to continue their ICS. Older adults: often mislabelled as COPD or heart failure; choose a device they can actually use.` });
  S({ k: "14.2 Medications", t: "What to teach, and what to watch", max: 20, big: true, body: [
    { table: [["Medication", "Teach", "Watch or report"], ["**Salbutamol**", "Rising use means **losing control**", "Fast heart rate; **low potassium** with frequent high doses"], ["**Fluticasone, budesonide**", "Daily, **even when well.** Rinse and spit", "Thrush, hoarseness. Do not stop high doses abruptly"], ["**Budesonide-formoterol**", "Know your own plan; count inhalations", "Use above the plan's **daily maximum**"], ["**Salmeterol**", "**Not a reliever**", "**Never alone** in asthma"], ["**Montelukast**", "Once daily, in the evening", "**Mood, sleep, behaviour.** Ask directly about suicide"]], w: [3.2, 4.2, 4.8], less: 0 },
    { box: "safety", h: "Montelukast and new low mood", b: "The client **stops the drug,** and the prescriber is told **right away**." }], src: "From Table 14.4 of the chapter. On montelukast: Mantra Pharma Inc. (2026); Yang et al. (2021).",
    n: `Classes: salbutamol [short-acting beta-2 agonist]; fluticasone propionate and budesonide [inhaled corticosteroids]; budesonide-formoterol [ICS/long-acting beta-2 agonist combination]; salmeterol [long-acting beta-2 agonist]; montelukast [leukotriene receptor antagonist].

Montelukast carries a Serious Warnings and Precautions box in Canada for neuropsychiatric events, which typically begin within 2 weeks of starting. If the client reports low mood or hopelessness, ask directly about thoughts of suicide.

Salbutamol: use with caution in tachydysrhythmias. Expect tremor and mild tachycardia.

Omalizumab [anti-IgE monoclonal antibody] and other biologics: observe for hypersensitivity reactions, including anaphylaxis, according to agency policy.

Before this slide, ask chapter question 13: ten days after starting montelukast, a 19-year-old says, "Lately I feel like nothing matters." What is the priority?` });
  S({ k: "14.2 Inhaler devices", t: "Slow for the puffer, fast for the powder", split: .56, max: 21, left: [
    { cards: [{ h: "Puffer (pMDI)", c: "accent3", b: ["Breathe in **slowly.** Use a **spacer**"] }, { h: "Dry powder inhaler (DPI)", c: "accent4", b: ["Breathe in **quickly and forcefully**", "**Never** with a spacer; may fail in a flare-up"] }], cols: 1, dot: true },
    { box: "safety", b: "Poor technique affects up to **70%** of clients. Check it at **every opportunity**." }], right: [{ fig: "f5" }], src: "Source: Yang et al. (2021).",
    n: `A pMDI is a pressurized metered-dose inhaler. The Canadian Thoracic Society recommends a spacer with all pMDIs, particularly those containing an inhaled corticosteroid. A spacer leaves less drug in the mouth and throat.

DPIs may not work well during an exacerbation or when FEV₁ is very low.

Teaching steps with a spacer: shake the puffer and attach it. Breathe out gently. Seal your lips around the mouthpiece. Press once. Breathe in slowly and deeply and hold for up to 10 seconds, or take 4 slow breaths. Wait about 30 seconds before a second puff. After a steroid inhaler, rinse, gargle and spit.

Activity: bring placebo devices if you have them. First ask chapter question 31, put the steps in order, then have students teach each other.` });
  S({ k: "14.2 Written action plan", t: "Green, yellow, red: know your zone", split: .6, max: 21, left: [
    { cards: [{ h: "Green: you feel well", c: "accent5", b: ["Take your controller **as usual**"] }, { h: "Yellow: symptoms or more reliever use", c: "accent4", b: ["Follow your **yellow-zone steps.** Call your provider"] }, { h: "Red: call 911", c: "accent2", b: ["Reliever not helping, cannot speak in full sentences, **blue or grey** lips or nails, drowsy or confused"] }], cols: 1, dot: false }], right: [{ fig: "f6" }], src: "From the Patient Education box in section 14.2 of the chapter.",
    n: `Every client with asthma should have a written action plan based on symptoms, peak flow or both. Personal best is measured when asthma is well controlled. Each reading is the highest of three blows. On a peak-flow plan, green is 80 to 100% of personal best, yellow is 60 to 80% and red is below 60% (Asthma Canada, n.d.). In the red zone, the client calls 911 and keeps taking the reliever as the plan says while waiting.

Yellow symptoms: coughing, wheezing, waking at night, or using your reliever more often. If you need your reliever more than twice a week, your asthma is not under control: call your health care provider.

Reduce triggers: avoid smoke of every kind, check air quality alerts in wildfire season, and get your flu shot and other recommended vaccines.

Going Deeper, RN required and PN optional: doubling the ICS dose during a flare is not recommended. For adults 16 and older with a severe exacerbation in the past year, options are a four- to five-fold increase in ICS for 7 to 14 days, or prednisone 30 to 50 mg daily for at least 5 days. Oral corticosteroids are not routinely added to action plans, except for clients with a recent severe exacerbation who do not respond to their reliever. Clients using budesonide-formoterol may step up to as many as four inhalations twice daily for 7 to 14 days (Yang et al., 2021).` });

  d.part("The acute asthma attack");
  S({ dark: true, k: "Ms. Sandhu · Case 2, a week of wildfire smoke", t: "Ten puffs at home, and little relief", max: 22, body: [
    { vit: [["SpO₂", "89%", "room air", "bad"], ["Resp. rate", "32", "", "bad"], ["Heart rate", "124", "", "bad"], ["PaCO₂", "31", "35–45", "bad"], ["pH", "7.48", "7.35–7.45", "bad"]] },
    { p: "Priya Sandhu, 24, sits hunched forward and speaks **two or three words** at a time. Loud wheeze. She stopped her inhaled corticosteroid two years ago because she “felt fine.”" },
    { box: "ask", b: "How severe is this? Why is her PaCO₂ low? What in her history worries you?" }],
    n: `BP 128/78, T 36.9 °C, PaO₂ 58 mmHg, bicarbonate 23 mmol/L. She is too breathless for a peak flow.

Answers (chapter questions 16 to 18). Severe: words only, hunched forward, RR above 30, HR above 120, SpO₂ below 90%. Do not wait for a peak flow to grade it. Hypoxemia and anxiety drive fast breathing, so PaCO₂ falls: respiratory alkalosis with hypoxemia.

First action: repeated salbutamol, with oxygen titrated to an SpO₂ of 92 to 95%. Not 100%, and no lorazepam.

Worrying history: only a reliever, three salbutamol inhalers in 6 months, no ICS, and an emergency visit last spring.` });
  S({ k: "14.3 Judging severity", t: "Listen to how the client talks (adults and adolescents)", max: 20, big: true, body: [
    { table: [["", "Mild to moderate", "Severe", "Life-threatening"], ["**Speech**", "Phrases", "**Words only**", ""], ["**Behaviour**", "Prefers sitting", "Hunched, **agitated**", "**Drowsy or confused**"], ["**Resp. rate**", "Increased", "Above **30**", ""], ["**Heart rate**", "100–120", "Above **120**", ""], ["**SpO₂, room air**", "90–95%", "Below **90%**", ""], ["**Peak flow**", "Above 50%", "**50% or less**", ""], ["**Chest**", "Wheeze", "Loud wheeze, or quieter", "**Silent chest**"]], w: [2.6, 3, 3.4, 3.2], less: 0 },
    { box: "safety", b: "**Any** life-threatening feature: escalate immediately. A **slowing** breathing rate in an exhausted client signals **impending arrest**." }], src: "Source: Global Initiative for Asthma (2025), for the severity criteria.",
    n: `An empty cell means that the severe criteria apply. Peak flow is a percentage of predicted or personal best. A heart rate that falls in an exhausted client is also a sign of impending arrest.

Begin treatment while you assess. Do not delay treatment to complete the assessment.

Ask every client about the risks for asthma-related death: a previous near-fatal attack needing intubation or intensive care; hospital or emergency care for asthma in the past year; current or recent oral corticosteroids; no ICS; overuse of a reliever, especially more than one inhaler a month; poor adherence or no written plan; psychiatric illness or psychosocial problems; and food allergy. Any client can have a severe attack, including clients whose asthma is usually mild.` });
  S({ k: "14.3 The first hour", t: "Open the airway, calm the swelling", max: 22, split: .62, left: [
    { steps: ["**Salbutamol** every 20 to 30 minutes for the first hour", "**Oxygen** if SpO₂ is below 92%; target **92–95%**", "**Prednisone** by mouth, within the first hour", "**Severe?** Add ipratropium", "**Not responding?** IV magnesium sulfate is considered"] }], right: [
    { box: "teach", h: "Watch", b: "Speech, alertness, breathing and SpO₂ at least **every 15 minutes** until improving. Heart rate, potassium, glucose" },
    { box: "safety", h: "No sedatives", b: "Agitation is often a sign of **low oxygen**. Sedation can stop breathing." }], src: "Source: Global Initiative for Asthma (2026), for the treatment steps.",
    n: `If the client also has signs of anaphylaxis, intramuscular epinephrine [alpha- and beta-adrenergic agonist] is given first, and the bronchodilator follows at once. Salbutamol by puffer with a spacer works as well as a nebulizer for most clients. If the client cannot swallow, methylprednisolone [corticosteroid] is given intravenously. High-flow, uncontrolled oxygen offers no benefit and may worsen outcomes. Ipratropium bromide [short-acting muscarinic antagonist] opens the airways through a different receptor.

Never give sedatives or anxiolytics to an agitated client with acute asthma unless the team is preparing to manage the airway.

Sit the client upright, stay with them, and ask calm, closed questions.

Escalation: a silent chest, drowsiness, a rising PaCO₂ or exhaustion means that the client needs intensive care and may need intubation.

Advanced, optional for PN students: the adult magnesium sulfate dose is a single 2 g infusion over 20 minutes (Global Initiative for Asthma, 2026). Monitor blood pressure, reflexes and respiratory rate. Calculation (chapter question 15): 2 g in 50 mL over 20 minutes is 150 mL/h. That is 100 mg per minute, within the monograph's maximum of 150 mg per minute (Baxter Corporation, 2023).` });
  S({ dark: true, k: "Ms. Sandhu · one hour later", t: "Her PaCO₂ is now in range. Is she better?", max: 21, body: [
    { table: [["", "Arrival", "One hour later"], ["**Resp. rate**", "32", "24"], ["**Speech**", "Two or three words", "Single words"], ["**Alertness**", "Alert, hunched forward", "Eyes close between questions"], ["**Wheeze**", "Loud", "Much quieter"], ["**SpO₂**", "89% on room air", "90% on 4 L/min"], ["**PaCO₂** (35–45)", "31", "44"]], w: [3, 4.4, 4.8], less: 0 },
    { box: "ask", b: "Improving or getting worse? What do you do in the next minute?" }],
    n: `She has had three treatments of salbutamol with ipratropium, and oral prednisone. pH is now 7.36. Potassium is 3.3 mmol/L (3.5 to 5.1, LOW).

Answers (chapter questions 19 and 20). She is deteriorating. A PaCO₂ back in the normal range in a client who is still working hard means the muscles are failing. Activate the rapid response team, stay with her, keep her upright, titrate oxygen toward 92 to 95%, and report with SBAR. Report the potassium. Do not lay her down, do not stop salbutamol, do not sedate.

Example call from the chapter: "I am concerned about respiratory failure. I need someone to assess now."

After IV magnesium and continued treatment, she was moved to the intensive care unit. She improved over the next 12 hours without needing intubation and stepped down to the medical unit. Discharge was planned two days later.` });
  S({ k: "14.3 Clinical safety", t: "Quiet can be dangerous", max: 24, body: [
    { table: [["You notice", "It can mean"], ["The wheeze **fades,** but the client still struggles", "**Too little air** is moving to make a sound"], ["The client becomes **quiet or drowsy**", "**CO₂ is building up;** exhaustion"], ["PaCO₂ is **back to normal,** but the client still works hard", "The **muscles are failing**"]], w: [6.4, 5.8], less: 0 },
    { box: "safety", h: "Any one of these", b: "Call **rapid response or emergency** now. Do **not** wait for blood gas results." }], src: "From the Clinical Safety box in section 14.3 of the chapter.",
    n: `The course of the blood gases. First, fast breathing lowers PaCO₂ below 35 mmHg. As the muscles tire, it returns to "normal." Above 45 mmHg with acidosis means impending respiratory arrest.

Going home after an attack. The client talks in full sentences, symptoms and peak flow are improving and stable on home doses, and SpO₂ is 92% or higher on room air (Global Initiative for Asthma, 2026). The plan: start or step up ICS-containing therapy, finish the oral corticosteroid course, check inhaler technique, give or update a written action plan, and arrange follow-up within 2 to 7 days. Identify the trigger. A severe attack should prompt a specialist referral (Yang et al., 2021).

Before class ends, try chapter question 22: is Ms. Sandhu ready to go home?` });

  d.part("COPD");
  S({ k: "14.4 COPD", t: "Bronchitis and emphysema, usually together", split: .5, max: 21, left: [
    { cards: [{ h: "Chronic bronchitis", c: "accent4", b: ["Productive cough most days, **3 months** a year, **2 years** in a row", "Mucus and thick walls"] }, { h: "Emphysema", c: "accent3", b: ["Alveolar walls **destroyed**", "Recoil lost; airways **collapse**"] }], cols: 1, dot: true },
    { box: "key", b: "Leading cause in Canada: **tobacco smoking**. The obstruction does **not** return to normal." }], right: [{ fig: "f8" }], src: "From section 14.4 of the chapter.",
    n: `Chronic bronchitis is a clinical diagnosis: at least 3 months in each of 2 consecutive years, after other causes have been excluded. Emphysema is an anatomic diagnosis. Most clients have a mixture.

Why it happens. Smoke brings neutrophils into the airways. They release proteases that digest elastic fibres. Alpha-1 antitrypsin normally blocks them, but smoke inactivates it. Inflammation persists after smoking stops, but quitting slows the loss of lung function.

Other risks: second-hand smoke, cannabis smoking, workplace dusts and fumes, wood smoke indoors, outdoor air pollution, and early-life lung problems.

Alpha-1 antitrypsin deficiency: consider targeted testing when COPD is diagnosed before age 65 or with fewer than 20 pack-years (Marciniuk et al., 2012). It can also cause liver disease. Try chapter question 23.

High risk of exacerbations: 2 or more moderate, or 1 or more severe, in the past year (Bourbeau et al., 2023). The Global Initiative for Chronic Obstructive Lung Disease (2026) sets the bar lower: one moderate exacerbation in the past year.` });
  S({ k: "14.4 What you will see", t: "Each sign points back to trapped air", max: 20, big: true, body: [
    { table: [["Cue", "Why", "What you do"], ["**Breathless on exertion**", "Air trapping", "Score it; teach pursed lips and pacing"], ["**Productive cough**", "Big mucous glands, damaged cilia", "Check amount and colour daily; huff cough"], ["**Tripod position**", "Flat diaphragm", "Over-bed table, pillows"], ["**Weight loss**", "Breathing burns energy", "Small, frequent, high-calorie, high-protein meals"], ["**Ankle swelling,** raised neck veins", "Right heart failing", "Daily weight, intake and output. **Report new edema**"], ["**Morning headache,** drowsy", "**CO₂ retained** overnight", "Blood gas as ordered. **Avoid sedatives**"]], w: [3.4, 3.4, 5.4], less: 0 }], src: "From Table 14.6 of the chapter.",
    n: `Score breathlessness with the mMRC scale or the COPD Assessment Test (CAT). Encourage fluids unless restricted. More purulent sputum suggests infection. Increasing accessory muscle use signals fatigue. Do not interrupt pursed-lip breathing: the back-pressure splints small airways open.

Barrel chest and diminished breath sounds: document the baseline, so that new asymmetry, such as a pneumothorax, is recognized.

Digital clubbing is not a feature of COPD alone. New clubbing should prompt investigation for lung cancer, bronchiectasis or another cause.

Many clients blame early breathlessness on ageing or "smoker's cough."

Before this slide, ask chapter question 30: Mr. Novak has two weeks of ankle edema, a raised jugular venous pressure and 3 kg of weight gain. What is failing, and what do you do?` });
  S({ k: "14.4 Diagnosis", t: "Spirometry confirms it; the X-ray shows the trapping", split: .58, max: 22, left: [
    { ul: ["**Spirometry** is required for the diagnosis", "**Blood gas:** in advanced disease, high PaCO₂, high bicarbonate, pH near normal", "**SpO₂** does **not** tell you the PaCO₂", "**Blood count:** hemoglobin may be high"] },
    { box: "safety", h: "Sudden one-sided chest pain and worse breathlessness", b: "Think **pneumothorax**. Urgent assessment." }], right: [{ fig: "f9" }], src: "From section 14.4 and Table 14.7 of the chapter.",
    n: `The post-bronchodilator FEV₁/FVC is below 0.70 (Bourbeau et al., 2023). Large air spaces called bullae can rupture and cause a pneumothorax.

Blood gas: perform an Allen test where policy requires, apply pressure for at least 5 minutes, and record the oxygen delivery at the time of sampling.

Report hemoglobin outside 140 to 180 g/L for men or 120 to 160 g/L for women.

Other complications: pneumonia, respiratory failure, pulmonary hypertension and cor pulmonale, atrial fibrillation, osteoporosis (worsened by corticosteroids), depression and anxiety, malnutrition and lung cancer.` });
  S({ k: "14.4 Canadian context", t: "COPD is not evenly shared", max: 22, split: .42, left: [
    { stat: "2.3–2.4×", b: "**higher** prevalence among **Registered First Nations peoples** than in non-Indigenous people (large Alberta study)" },
    { box: "safety", b: "Oximeters can read **too high** in darker skin. If it does not fit, confirm with a **blood gas**." }], right: [
    { box: "canada", h: "Why", b: "Colonial policies and their ongoing effects, not individual choices alone: crowded housing, wood smoke, food insecurity, poor access to testing and rehabilitation" },
    { cards: [{ h: "Culturally safe care", c: "accent5", b: ["Ask about the client's **priorities**", "**Commercial** and **ceremonial** tobacco are different", "Family, community, patient navigators"] }], dot: true }], src: "Sources: Ospina et al. (2015); Health Canada (n.d.), for oximeters.",
    n: `In the same study, prevalence was 1.86 to 2.10 times higher among Inuit and 1.59 to 1.67 times higher among Métis than in non-Indigenous people. Workplace exposures and higher commercial tobacco use also play a part.

Involve family and community supports when the client wishes. Understand that some clients have experienced racism in health care.

Before this slide, ask chapter question 36. Mr. Daniel Martin, 63, says, "Tobacco is also part of our ceremonies. Every nurse just tells me to quit." What do you say?` });
  S({ k: "14.5 Living with stable COPD", t: "Quitting slows the decline. Exercise eases breathlessness", max: 22, body: [
    { cards: [{ h: "Stop smoking", c: "accent2", b: ["The **single most effective** step", "Counselling **plus** medication works best"] }, { h: "Pulmonary rehabilitation", c: "accent5", b: ["Supervised exercise and teaching", "Less breathless, **better life**"] }, { h: "Vaccines and self-care", c: "accent3", b: ["Influenza, pneumococcal, COVID-19, **RSV** for some", "Action plan, pursed lips"] }], dot: true },
    { box: "key", b: "Each flare-up **speeds the loss** of lung function. Preventing them matters as much as treating them." }], src: "Sources: Global Initiative for Chronic Obstructive Lung Disease (2026); Bourbeau et al. (2023).",
    n: `Medicines that help people quit: nicotine replacement therapy [smoking cessation agent], varenicline [nicotinic receptor partial agonist], bupropion [aminoketone antidepressant]. Ask every client about smoking and vaping at every encounter, and offer help, not judgment.

RSV vaccination programs are strongly recommended for adults 75 and older, for adults 65 to 74 at increased risk of severe disease, and for adults 18 and older who live in nursing homes or other chronic care facilities or who use home oxygen (National Advisory Committee on Immunization, 2026).

Rehabilitation, with the right medications, is the best option for relieving symptoms.` });
  S({ k: "14.5 COPD medications", t: "Long-acting every day, short-acting for rescue", max: 20, big: true, body: [
    { table: [["Medication", "Teach", "Watch or report"], ["**Salbutamol, ipratropium**", "Rising use signals a **flare-up**", "Heart rate. Keep ipratropium mist **out of the eyes**"], ["**Tiotropium, umeclidinium** (LAMAs)", "Once daily; dry mouth is common", "**Eye pain,** trouble passing urine"], ["**Triple inhaler** (with ICS)", "Rinse mouth after use", "**Pneumonia:** fever, more sputum, new chest pain"], ["**Azithromycin,** long-term", "As prescribed", "**QT prolongation,** hearing loss"], ["**Prednisone,** short course", "Morning, with food", "**Glucose,** sleep, mood, fluid"]], w: [3.6, 3.7, 4.9], less: 0 },
    { box: "safety", h: "Oxygen is a high-alert medication here", b: "It is ordered to a **target range**. It is also a **fire hazard**." }], src: "From Table 14.8 of the chapter.",
    n: `LAMA is a long-acting muscarinic antagonist, LABA a long-acting beta-2 agonist, ICS an inhaled corticosteroid. Examples: umeclidinium-vilanterol [LAMA/LABA combination]; fluticasone furoate-umeclidinium-vilanterol [ICS/LAMA/LABA triple combination]. LAMA/LABA: monitor for tachycardia and dysrhythmias in clients with heart disease. LAMAs: caution in narrow-angle glaucoma, prostatic enlargement and urinary retention.

Every symptomatic client with spirometry-confirmed COPD receives a long-acting bronchodilator, with a short-acting one as needed. ICS alone, long-term oral corticosteroids and theophylline are not recommended for maintenance (Bourbeau et al., 2023).

Long-term azithromycin: check ECG, drug interactions and atypical mycobacterial infection before starting. Roflumilast [phosphodiesterase-4 inhibitor]: weigh regularly, report depression or suicidal thoughts, avoid in clients who are underweight.

Going Deeper, RN required and PN optional: treatment steps up from LAMA or LABA, to both, to a single triple inhaler. An eosinophil count of about 0.3 × 10⁹/L or higher identifies clients more likely to benefit from ICS.` });
  S({ k: "14.5 COPD flare-up: red flags", t: "Call early. These clients tire", max: 22, body: [
    { cards: [{ h: "Breathing", c: "accent2", b: ["RR **above 30,** see-saw breathing", "SpO₂ **below target** despite oxygen, or needing more"] }, { h: "CO₂ rising", c: "accent4", b: ["New **drowsiness,** confusion, headache, **flapping tremor**", "**pH 7.35 or less with PaCO₂ above 45**"] }, { h: "Something else", c: "accent3", b: ["Low BP, new dysrhythmia, chest pain", "**One-sided** pain, absent breath sounds"] }], dot: true },
    { box: "safety", b: "**Notify the provider promptly, or call rapid response.** Also if NIV brings no improvement in **1 to 2 hours**." }], src: "From section 14.5 of the chapter. On the blood gas threshold: Rochwerg et al. (2017).",
    n: `An exacerbation is dyspnea, cough and/or sputum that worsens over less than 14 days, usually triggered by a respiratory infection or air pollution. Increasing accessory muscle use is also a red flag, and so is a respiratory rate that slows in a client who is becoming drowsy. NIV is noninvasive ventilation. Worsening acidosis on NIV also signals the need for intensive care review.

Heart failure, pneumonia, pulmonary embolism, pneumothorax and acute coronary syndrome can mimic or accompany an exacerbation.

Compare with the client's baseline, which may already include a low SpO₂ and chronic CO₂ retention.` });
  S({ k: "14.5 What to do", t: "Controlled oxygen first, then open the airways", max: 22, split: .58, left: [
    { steps: ["**Oxygen** to **88–92%**", "**Salbutamol,** with or without ipratropium", "**Prednisone** 40 mg daily, 5 days", "**Antibiotics,** 5 days, if criteria met", "**Bilevel NIV** for acute respiratory acidosis"] }], right: [
    { box: "safety", h: "Nebulizer trap", b: "At risk of high CO₂? Drive it with **compressed air**, not oxygen. Give oxygen separately by nasal prongs." },
    { box: "key", h: "On NIV, watch", b: "Mask fit, **skin**, alertness, repeat blood gases" }], src: "Sources: O'Driscoll et al. (2017); Global Initiative for Chronic Obstructive Lung Disease (2026).",
    n: `The 88 to 92% target is for clients with COPD or other risk factors for CO₂ retention, pending blood gas results. Most other acutely ill adults: 94 to 98%. Venturi masks or low-flow nasal prongs allow precise titration.

Antibiotic criteria: more purulent sputum together with more dyspnea or sputum volume, or a need for ventilatory support.

Bilevel NIV is recommended at a pH of 7.35 or less with a PaCO₂ above 45 mmHg.

Ranked priorities: oxygenation and ventilation; airway clearance and bronchodilation; medication safety, including glucose and heart rhythm; breathing, comfort and skin; transition planning.

Calculation (chapter question 35): prednisone 40 mg from 5 mg tablets is 8 tablets.

Before this slide, ask chapter question 33: how do you give the ordered nebulizer to a client whose target is 88 to 92%?` });
  S({ dark: true, k: "Mr. Fraser · noon the same day", t: "“Drifting off” mid-sentence", max: 21, body: [
    { table: [["Time", "Oxygen", "SpO₂", "RR", "Level of consciousness"], ["1010", "Room air", "84%", "28", "Alert and oriented"], ["1020", "1 L/min, prongs", "89%", "26", "Alert and oriented"], ["1100", "6 L/min, mask", "95%", "22", "Alert; answers in phrases"], ["1200", "6 L/min, mask", "97%", "14", "Opens eyes to voice; falls asleep during questions"]], w: [1.3, 3, 1.4, 1.2, 5.3], less: 0 },
    { p: "At 1200 he has a **flapping tremor** and a headache. pH **7.27**, PaCO₂ **72**, bicarbonate **32**." },
    { box: "ask", b: "What went wrong at 1100? Which numbers looked reassuring, and were not?" }],
    n: `PaCO₂ is in mmHg (35 to 45) and bicarbonate in mmol/L (22 to 26). PaO₂ 88 mmHg. His oxygen was increased after he told a staff member he still felt breathless. The chest X-ray shows no consolidation and no pneumothorax.

Answers (chapter questions 3 to 5). His oxygen went above his target, and carbon dioxide has built up. The SpO₂ of 97% and the "better" respiratory rate of 14 were warnings. Cues that his ventilation is failing: drowsiness, flapping tremor, headache and the falling respiratory rate. The blood gas is acute-on-chronic respiratory acidosis: the high bicarbonate reflects chronic compensation, the low pH a new rise in CO₂.

Now ask what the plan should be. The next slide is the question.` });
  d.q("q6", { k: "14.5 Check your understanding", t: "Which plan of care is best?", why: [["B", "Oxygen back to target, and help now, treat the most dangerous problem"], ["Not A", "Never stop oxygen in a client who is hypoxemic"], ["Not C", "Corticosteroids act over hours; waiting delays help"], ["Not D", "6 L/min keeps him above target while he gets drowsier"]],
    na: `What happened next. He was started on bilevel NIV. After 1 hour he was easier to rouse and answered appropriately: pH 7.33, PaCO₂ 61 mmHg, SpO₂ 90%, RR 20. He was weaned off NIV over 3 days.

On day 4 he is on 1 L/min by nasal prongs during activity and room air at rest, SpO₂ 89 to 91%, and walking in the hall. Discharge planning: a triple-therapy inhaler, pulmonary rehabilitation, smoking-cessation support, an action plan and assessment for home oxygen.

Care on NIV (chapter question 7): keep him upright, check mask fit and the skin of the nose and cheeks, and monitor consciousness, respiratory rate and SpO₂ closely. No sedative at bedtime. Tell the team at once if he vomits, cannot clear secretions, cannot tolerate the mask or becomes less alert: NIV may no longer be safe, and intubation may be needed.` });
  S({ k: "14.5 Clinical safety", t: "A high SpO₂ can be a warning", max: 22, body: [
    { cards: [{ h: "Too much oxygen can", c: "accent2", b: ["Send blood back to **poorly ventilated** alveoli", "Make hemoglobin **carry less CO₂**", "In some clients, **slow the breathing**"] }, { h: "Above target in a client who retains CO₂?", c: "accent5", b: ["**Reduce** oxygen toward the target", "Check for **drowsiness**", "**Escalate;** blood gas"] }], dot: true },
    { box: "safety", b: "**Never withhold oxygen** from a client who is hypoxemic. With COPD or another risk of CO₂ retention, titrate it to **88–92%**." }], src: "Source: O'Driscoll et al. (2017).",
    n: `Uncontrolled high-concentration oxygen can raise PaCO₂ in some clients with COPD and cause acidosis, drowsiness and respiratory arrest. The first mechanism is release of hypoxic pulmonary vasoconstriction, which worsens V/Q mismatch. The second is the Haldane effect.

Advanced, optional for PN students: NIV is strongly recommended for acute or acute-on-chronic respiratory acidosis and reduces intubation and death. It is not recommended for a high PaCO₂ with a normal pH (Rochwerg et al., 2017). Invasive ventilation is used when NIV fails or cannot be used, or consciousness worsens, guided by goals of care.` });
  S({ k: "14.5 Scope in practice", t: "“Too sleepy,” with an SpO₂ of 96%", max: 21, body: [
    { cards: [{ h: "RPN, typically", c: "accent3", b: ["**Stable** COPD or asthma", "Recovering, **oxygen steady** in target", "Inhaler teaching"] }, { h: "RN, typically", c: "accent4", b: ["**Rising** oxygen needs, high PaCO₂, acidosis", "Starting or on **NIV**", "Silent chest, drowsiness, instability"] }], dot: true },
    { box: "scope", h: "RPNs consult for", b: "SpO₂ below target or more oxygen needed; RR **above 24** or more accessory muscle use; new drowsiness, confusion or headache; chest pain, fever, purulent sputum; **any less predictable course**" }], src: "From the Scope in Practice box in section 14.5 of the chapter. See also College of Nurses of Ontario (2026b).",
    n: `The Scope of Practice standard asks every nurse to confirm legal authority, a practice context that supports the activity, and their own competence. Organizations then match nurses to clients by complexity, predictability and risk.

Also triggers: a rising PaCO₂ or falling pH, and reliever use more frequent than ordered.

The story behind the title. At 0300, the wife of Mr. D., 74, told the RPN that he was "too sleepy." His SpO₂ was 96%, and someone had turned his oxygen up from 1 to 4 L/min. He was hard to rouse with a new hand tremor. The RPN turned the flow back toward his prescribed range, sat him up and called the RN using SBAR. The RN called the rapid response team. pH 7.28, PaCO₂ 72 mmHg. He was started on NIV and by morning was awake and talking.

Discuss: which cue showed that 96% was a warning? What system change could prevent this?

Oxygen is a medication. Treat the client first, then report through the incident reporting system (College of Nurses of Ontario, 2026a; chapter question 34).` });
  S({ k: "14.5 Client teaching", t: "Living well with COPD", max: 22, body: [
    { cards: [{ h: "Every day", c: "accent5", b: ["Long-acting inhaler, **even when well**", "**Pursed lips;** pace yourself", "Oxygen at the flow **prescribed.** No smoking, **no flames**"] }, { h: "Call your provider early", c: "accent4", b: ["More breathless than usual", "**More sputum,** or a new colour", "Follow your **action plan**"] }, { h: "Call 911", c: "accent2", b: ["Too breathless to speak", "**Blue or grey** lips or fingertips", "Chest pain, **confused or very sleepy**"] }], dot: true }], src: "From the Patient Education box in section 14.5 of the chapter.",
    n: `Bring your inhalers to every appointment. Stopping smoking is the most important thing you can do, at any age. Stay up to date with vaccines.

Home oxygen in Ontario: a stable client on the best treatment, including smoking cessation, with a resting PaO₂ of 55 mmHg or lower, or a persistent PaO₂ of 56 to 60 mmHg with cor pulmonale, pulmonary hypertension or another qualifying condition (College of Respiratory Therapists of Ontario, n.d.). Never smoke or allow flames, candles or gas stoves near oxygen. Keep cylinders upright, secured and away from heat (chapter question 8).

A palliative approach starts alongside treatment. A hand-held fan, positioning, pacing and, when breathlessness does not respond, low-dose opioids such as morphine [opioid agonist], prescribed and monitored by the team. Talk about NIV, intubation and resuscitation when the client is stable, not in a crisis.

Role play (chapter question 25): "I feel like I'm suffocating. I'm scared I'm going to die." His SpO₂ is 90%, within target. Listen for: staying with him, naming the fear, breathing slowly together.` });

  d.part("Bronchiectasis and cystic fibrosis");
  S({ k: "14.6 Bronchiectasis", t: "Mucus stays, and each infection makes it worse", split: .58, max: 21, left: [
    { steps: ["Mucus is **not cleared**", "**Infection** settles in", "**Inflammation** digests the wall", "Airways **widen,** and more mucus pools"] },
    { box: "teach", h: "Break the cycle", b: "**Airway clearance** once or twice daily, fluids, vaccines, a sputum diary" },
    { box: "safety", h: "More than a few tablespoons of blood", b: "**Emergency.** Bleeding side down if known; support the airway." }], right: [{ fig: "f11" }], src: "From section 14.6 of the chapter. On airway clearance: Chalmers et al. (2025); Polverino et al. (2017).",
    n: `The hallmark is a chronic cough with large volumes of sputum, often daily. High-resolution CT confirms the diagnosis. Report small streaks of blood in sputum.

Causes include past severe infection, cystic fibrosis, immune deficiency and COPD. In many adults, no single cause is found.

Airway clearance is for most clients, and above all for those with a chronic productive cough or trouble coughing up sputum, taught by a respiratory therapist or physiotherapist. Exacerbations are treated with 14 days of antibiotics guided by previous cultures. Long-term antibiotics are for clients at high risk of exacerbations (Chalmers et al., 2025); the earlier guideline set this at three or more exacerbations a year. Inhaled corticosteroids are not routine unless the client also has asthma or COPD.

The photograph shows clubbing in a 51-year-old man with chronic heart disease and emphysema. Clubbing is common in bronchiectasis, cystic fibrosis and lung cancer. It is not caused by COPD alone.` });
  S({ k: "14.6 Cystic fibrosis", t: "One faulty channel, many organs", max: 22, body: [
    { cards: [{ h: "What happens", c: "accent3", b: ["Chloride channel fails: **thick, sticky** mucus", "Lungs, **pancreas,** bowel, liver, sinuses"] }, { h: "Finding it", c: "accent4", b: ["**Newborn screening** in all provinces", "Sweat chloride **60 mmol/L or higher** is consistent with CF"] }, { h: "Care", c: "accent5", b: ["Airway clearance **daily**", "**Enzymes with every meal and snack**", "CFTR modulators, with fat"] }], dot: true },
    { box: "safety", b: "People with CF **should not share rooms** or close spaces with others who have CF." }], src: "From section 14.6 of the chapter. On sweat chloride: Farrell et al. (2017).",
    n: `CF is autosomal recessive: a child inherits a disease-causing variant from each parent. A sweat chloride of 30 to 59 mmol/L is intermediate and needs further evaluation; below 30 makes CF unlikely.

Treatment: airway clearance one or more times daily; dornase alfa [mucolytic enzyme] and hypertonic saline [mucoactive agent]; inhaled tobramycin [aminoglycoside antibiotic] for chronic Pseudomonas; pancrelipase [pancreatic enzyme replacement]; vitamins A, D, E and K; a high-energy diet with added salt. Elexacaftor-tezacaftor-ivacaftor [CFTR modulator]: take with fat-containing food, and monitor liver enzymes.

They can pass resistant organisms to one another.

Most people living with CF in Canada are now adults (Cystic Fibrosis Canada, n.d.). The move from pediatric to adult care is a time when adherence often falls. Screen for mental health needs.

Before this slide, ask chapter question 29: which actions are right for a 19-year-old with CF?` });
  S({ k: "14.6 Compare", t: "Four diseases, side by side", max: 20, big: true, body: [
    { table: [["", "Asthma", "COPD", "Bronchiectasis", "Cystic fibrosis"], ["**Starts**", "Any age, often childhood", "Usually after 40", "Any age", "Infancy"], ["**Hallmark**", "Episodes of wheeze, cough, tightness", "Slowly worse on exertion", "Daily, large-volume sputum", "Cough, poor growth, salty skin"], ["**Reverses?**", "Largely", "Partly at most", "Mostly fixed", "Mostly fixed"], ["**Key test**", "Spirometry with reversibility", "FEV₁/FVC below 0.70 after bronchodilator", "High-resolution CT", "Sweat chloride, genetic testing"], ["**Core care**", "ICS-containing treatment, action plan", "Quit smoking, long-acting inhalers, rehab", "Airway clearance, targeted antibiotics", "Airway clearance, enzymes, modulators"]], w: [1.6, 2.7, 2.7, 2.6, 2.6], less: 0 }], src: "From Table 14.9 of the chapter.",
    n: `Before you show this slide, run chapter question 32: match six findings to asthma, COPD or cystic fibrosis. Then use the table to check.

COPD also has a chronic cough. CFTR modulators improve function in cystic fibrosis.

Ask: which two of these diseases share the same core problem, failed mucociliary clearance?` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: tell your partner the oxygen target for Ms. Sandhu and the oxygen target for Mr. Fraser, and why they differ.

For next time: Case 1 and Case 2 online, and the practice questions for sections 14.1 to 14.6.`);
  d.closing(["Asthma Canada", "Baxter", "Bourbeau", "Chalmers", "College of Nurses of Ontario. (2026a)", "College of Nurses of Ontario. (2026b)", "College of Respiratory", "Cystic", "Farrell", "Global Initiative for Asthma. (2025)", "Global Initiative for Asthma. (2026)", "Global Initiative for Chronic", "Health Canada", "Mantra", "Marciniuk", "National Advisory", "O'Driscoll", "Ospina", "Polverino", "Rochwerg", "Yang"]);
};
