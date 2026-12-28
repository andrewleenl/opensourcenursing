// Chapter 5. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = "Ch05_Pain_Assessment_and_Management_Lecture_Presentation.pptx";
exports.caps = { f5: "A PCA pump set up for intravenous morphine [opioid agonist] 1 mg/mL." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "phone", topics: ["How injury becomes pain, and why some pain stays", "Assessing pain and sedation together", "Acute, neuropathic and chronic pain", "Giving analgesics safely"],
    n: `Welcome to Chapter 5. Pain brings more people into the health care system than any other symptom, and nurses are the team members who stay with a person in pain hour after hour.

We follow one client, Raymond Bouchard, who has broken ribs and a PCA pump, through one difficult night.

Timing for two hours: the pathway and types of pain, about 25 minutes; assessment, about 20; acute pain and Raymond's case, about 40; neuropathic and chronic pain, about 15; medications and other strategies, about 15; wrap-up, about 5.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["**Classify pain** by duration and by mechanism", "Explain **sensitization**, and the harm of unrelieved pain", "Choose a valid **pain and sedation tool**", "Give analgesics with the right **monitoring and hold parameters**", "Act on **advancing opioid sedation**, and escalate with SBAR", "Plan **culturally safe**, integrative pain care"], cols: 2 }],
    n: `In full: explain transduction, transmission, perception and modulation, and classify pain as nociceptive, neuropathic or nociplastic to predict which treatments are likely to help; relate peripheral and central sensitization to hyperalgesia, allodynia and persistent postsurgical pain; select tools for clients who can self-report, for older adults living with dementia and, for RN students, for critically ill adults who cannot speak; describe how each group of analgesics interrupts the pathway; recognize advancing opioid-induced sedation, including giving naloxone [opioid antagonist]; and plan equitable care with nonpharmacological strategies, self-management teaching and Canadian opioid stewardship guidance.

Going Deeper content is required for RN students and optional for PN students. Advanced content goes beyond entry-level depth.` });
  S({ dark: true, k: "Raymond Bouchard · Case 1, day 1, 1400", t: "Four broken ribs, and reluctant to cough", max: 22, body: [
    { vit: [["Pain, breathing", "8/10", "6/10 at rest", "bad"], ["Heart rate", "112", "", "bad"], ["Resp. rate", "24", "shallow", "bad"], ["Blood pressure", "158/94"], ["SpO₂ on 2 L/min", "93%"], ["Sedation (POSS)", "1", "awake, alert"]] },
    { p: "Raymond, 66, fell from a ladder. He has **sleep apnea**, and his CPAP machine is **still at home**. He does not take opioids at home." },
    { box: "ask", b: "What type of pain is this? What is it doing to his breathing? What makes an opioid riskier for him?" }],
    n: `The full picture. Fractures of ribs 4 to 7 on the right, no pneumothorax. Hypertension and a body mass index of 34 kg/m². His daughter Nicole plans to stay overnight. He reaches 500 mL on the incentive spirometer, and breath sounds are diminished at the right base. Temperature 37.3 °C. The PCA was started at 1300.

Bloodwork: hemoglobin 131 g/L (140 to 180, LOW); creatinine 128 µmol/L (50 to 110, HIGH); eGFR 53 mL/min/1.73 m² (60 or higher, LOW); potassium 4.3 mmol/L (3.5 to 5.1, NORMAL); random glucose 12.4 mmol/L (4.0 to 11.0, HIGH).

Orders: hydromorphone [opioid agonist] IV PCA, 0.2 mg demand dose, 10-minute lockout, 4-hour limit 2 mg, no basal infusion; acetaminophen [non-opioid analgesic and antipyretic] 1,000 mg orally every 6 hours; gabapentin [gabapentinoid anticonvulsant] 300 mg orally at bedtime, started today; naloxone [opioid antagonist] 0.1 mg IV every 2 minutes as needed for POSS 4 or respiratory rate below 8/min; oxygen to keep SpO₂ 92% or higher; incentive spirometer hourly while awake; head of bed elevated 30 degrees.

Answers (chapter questions 1 and 2): acute nociceptive pain with a stress response and splinting. His risks are sleep apnea without CPAP, being opioid-naive, reduced kidney function and the new gabapentin.` });

  d.part("How pain works");
  S({ k: "Introduction", t: "Pain is an experience, not a measurement", max: 24, body: [
    { cards: [{ h: "Nociception", c: "accent3", b: ["The nervous system **detects** a harmful stimulus"] }, { h: "Pain", c: "accent4", b: ["An unpleasant sensory and emotional **experience**"] }] },
    { box: "key", b: "Start with **the client's report**, not the size of the incision or the X-ray." }], src: "On the definition of pain: Raja et al. (2020).",
    n: `The International Association for the Study of Pain defines pain as an unpleasant sensory and emotional experience associated with, or resembling that associated with, actual or potential tissue damage.

Three features change how you work. Pain is an experience, so biological, psychological and social factors always shape it. Pain can exist where no injury can be found. Pain and nociception can come apart: a person can feel pain in a hand that no longer exists. And a person who cannot describe pain may still be in pain.

Acute pain is protective. It becomes a clinical problem when it is undertreated and harms recovery, or when it persists long after it has stopped protecting anything.

Treating pain well and using opioids safely are not opposites. Both depend on careful assessment.` });
  S({ k: "Introduction · The pathway", t: "Four steps from injury to pain", split: .55, max: 22, left: [{ fig: "f1" }], right: [
    { steps: ["**Transduction:** injury becomes a signal", "**Transmission:** nerve and spinal cord carry it", "**Perception:** the brain builds pain", "**Modulation:** the brain turns it up or down"] }],
    n: `Each step is a place where treatment can interrupt pain.

Transduction: injured cells release chemicals such as bradykinin, histamine and prostaglandins. NSAIDs act here by blocking COX. Local anesthetics block the sodium channels that carry the signal.

Transmission: fast A-delta fibres carry the sharp first pain. Slow C fibres carry the dull, aching second pain that dominates ongoing postoperative pain. Signals enter the dorsal horn, and most then cross the cord and climb to the thalamus and cortex.

Perception: there is no single pain centre. The same stimulus can hurt more in a frightened, sleep-deprived person. That does not mean the pain is imagined.

Modulation: a descending pathway releases serotonin, norepinephrine and the body's own opioids. Opioid analgesics borrow this system. SNRI and tricyclic antidepressants strengthen it.` });
  S({ k: "5.1 Classification by mechanism", t: "Three mechanisms, three treatment plans", max: 20, big: true, body: [
    { table: [["", "Nociceptive", "Neuropathic", "Nociplastic"], ["What is wrong", "Tissue is damaged or threatened", "A **nerve** is damaged or diseased", "Pain **processing** is amplified"], ["Clients say", "Sharp, aching, throbbing, cramping", "**Burning, shooting, electric**, with numbness", "“Hurts everywhere”"], ["Examples", "Incision, fracture, renal colic", "Diabetic neuropathy, phantom limb", "Fibromyalgia"], ["Usually responds to", "Acetaminophen, NSAIDs, opioids, regional blocks", "Gabapentinoids, tricyclics, SNRIs", "Graded activity, sleep and mood care"]], w: [2, 3.3, 3.3, 3], less: 0 },
    { box: "ask", b: "Think of a client you have cared for. Which mechanism fits their pain, and what would you ask to be sure?" }], src: "From Table 5.3 of the chapter.",
    n: `Also classify by duration. Acute pain is expected to ease as tissue heals. Chronic pain persists or recurs for longer than three months. Breakthrough pain is a short flare on top of controlled baseline pain. Incident pain is breakthrough pain with a predictable trigger, such as coughing or a dressing change, so you can treat it before it starts.

Nociceptive pain is somatic (skin, muscle, bone, joints) or visceral (internal organs). Visceral pain is diffuse, deep and cramping, and often comes with nausea, sweating and pallor.

Neuropathic pain responds poorly to acetaminophen and NSAIDs, and only partly to opioids.

Nociplastic pain is real. Analgesics help less.

Many people have mixed pain. Sciatica combines pain from the inflamed disc with pain from the compressed nerve root.` });
  S({ k: "5.1 Referred pain", t: "The pain may be far from the problem", split: .52, max: 22, left: [{ fig: "f2" }], right: [
    { ul: ["**Left arm and jaw:** may be cardiac", "**Right shoulder tip after laparoscopy:** may be leftover gas", "**Shoulder tip after trauma:** may be a ruptured spleen"] },
    { box: "safety", b: "In an older adult, a heart attack may present as **confusion, a fall or breathlessness**." }],
    n: `Nerves from the organ and the skin meet on the same dorsal horn neurons, and the brain blames the more familiar source, the skin.

Shoulder-tip pain after trauma may signal blood under the diaphragm from a ruptured spleen.

Older adults: visceral pain may be blunted or atypical, so a myocardial infarction or a perforated bowel can present with confusion, falls or breathlessness. Pain is not a normal part of ageing and is never a reason to skip assessment.

Infants and children have working pain pathways from birth. Immaturity does not protect them from pain.` });
  S({ k: "5.2 Sensitization", t: "When touch starts to hurt", split: .54, max: 22, left: [{ fig: "f4" }], right: [
    { cards: [{ h: "Hyperalgesia", c: "accent4", b: ["Something painful hurts **more than it should**"] }, { h: "Allodynia", c: "accent2", b: ["Something harmless hurts, like a **bedsheet**"] }], cols: 1 },
    { box: "key", b: "Good acute pain control helps protect against **chronic pain**." }], src: "On central sensitization: Woolf (2011).",
    n: `Peripheral sensitization happens in the tissue. Prostaglandins and bradykinin lower the firing threshold, so a fresh incision is tender. NSAIDs reduce this.

Central sensitization happens in the spinal cord. Intense or prolonged input makes each new stimulus produce a bigger response.

Gate control: touch fibres activate inhibitory nerve cells that tend to close the gate. That is why rubbing a bumped shin helps.

Chronic postsurgical pain develops or increases after surgery and lasts beyond three months, once infection, cancer recurrence and other causes have been excluded. Risk is higher after thoracotomy, mastectomy, amputation and hernia repair, when acute pain is severe, and with existing chronic pain, anxiety or depression.

Going Deeper, RN required and PN optional: low-dose ketamine [NMDA receptor antagonist] around major surgery can reduce opioid needs. In opioid-induced hyperalgesia, pain spreads and gets worse, not better, when the dose rises. The response is to reduce or rotate the opioid and add non-opioid strategies, not to keep escalating.` });
  S({ k: "5.2 The cost of unrelieved pain", t: "Untreated pain harms the whole body", max: 20, big: true, body: [
    { table: [["What you see", "Why", "What you do"], ["Fast heart rate, high blood pressure", "Stress response", "Treat pain promptly; report **new chest pain** at once"], ["Shallow breathing, won't cough", "Splinting, then atelectasis", "Analgesia **before** deep breathing; splint with a pillow"], ["Lying still, calf pain or swelling", "Clot risk", "Treat pain before mobilizing; give ordered prophylaxis"], ["Distended abdomen, no flatus", "Slow gut", "Opioid-sparing plan; bowel regimen"], ["New confusion in an older adult", "Pain can **contribute** to delirium", "Assess pain; **do not just sedate**"]], w: [3.4, 2.8, 5.2], less: 0 }], src: "From Table 5.4 of the chapter.",
    n: `Relieving acute pain is not only humane. It protects the heart, lungs, circulation, gut and brain, and lowers the risk that acute pain becomes chronic.

Also in the table: rising blood glucose in a client with or without diabetes. Monitor capillary glucose as ordered and report persistent hyperglycemia, which impairs wound healing and immunity.

In an older adult with agitation, fluctuating attention or disorientation, excessive or anticholinergic medication can also contribute. Assess pain with a tool suited to cognition, screen for delirium, and correct the cause.

Auscultate every shift, assess calves, and monitor bowel function.

Link to Raymond: he has the first two rows already.` });

  d.part("Assessing pain");
  S({ k: "5.3 Principles", t: "Believe the report", split: .56, max: 22, left: [
    { steps: ["**Self-report** comes first", "**Function,** not only a number", "**Reassess** at the drug's peak effect"] },
    { box: "key", b: "If a client cannot self-report, use a **validated behavioural tool** and compare scores over time." }], right: [{ fig: "team_bedside" }], src: "On good practice in assessment: Registered Nurses' Association of Ontario (RNAO, 2025).",
    n: `Behaviour, vital signs and your impression do not override what the client tells you.

Screen on admission, at regular intervals, with each new report of pain, before and after procedures, and after every intervention.

Ask: "Can you take a deep breath, walk to the bathroom, sleep?"

Peak effect, as a guide: about 30 minutes after an intravenous dose and 60 minutes after an oral dose (Ernstmeyer & Christman, 2023). Follow your agency's policy where it differs.

When self-report is limited: first try self-report in a simple form. Then look for causes of pain, such as surgery, fracture or a pressure injury. Observe behaviour with a validated tool, and ask family members who know the person's usual behaviour. When pain is likely, try an analgesic and watch for a change.

PQRSTU: provoking and palliating, quality, region and radiation, severity, timing, understanding and impact. Also ask, without judgment, about over-the-counter products, cannabis and other substances; and about allergies, kidney and liver disease, and sleep apnea.

Tachycardia and hypertension may come with acute pain, but their absence never rules pain out.

Practice: Amara, day 2 after knee replacement, rates her pain 8/10 while chatting on her phone. Distraction can lower pain briefly. Neither the phone nor the laughter makes the report false.` });
  S({ k: "5.3 Choosing a tool", t: "Match the tool to the client", max: 20, big: true, body: [
    { table: [["Tool", "Who it is for", "How it works"], ["Numeric Rating Scale", "Adults and older children who can self-report", "0 to 10"], ["Verbal Rating Scale", "People who find numbers hard", "None to very severe"], ["Faces Pain Scale–Revised", "Children from about 4 years; language or literacy barriers", "Point to one of six faces"], ["PAINAD", "**Dementia,** cannot reliably self-report", "Five behaviours, total 0 to 10"], ["CPOT", "**Critically ill,** cannot self-report", "Behaviours; above 2 suggests pain"], ["DN4", "Screening for **nerve pain**", "4 or more out of 10"]], w: [3, 5, 3.4], less: 0 },
    { box: "safety", b: "A behavioural score is **not equal** to a self-reported number. Watch the change." }], src: "From Table 5.6 of the chapter, which gives the source for each tool. The CPOT score is from Gélinas et al. (2009).",
    n: `PAINAD scores breathing, negative vocalization, facial expression, body language and consolability, each 0 to 2.

Every nurse recognizes and reports pain behaviours in a client who cannot speak. Scoring the CPOT itself is Advanced content, optional for PN students: facial expression, body movements, muscle tension, and ventilator compliance or vocalization, each 0 to 2, total 0 to 8.

A behavioural tool shows the presence of pain behaviour, not its exact intensity. A rise from baseline, or a fall after treatment, guides action.

Case 2 in the chapter: Elsie Martin, 79, lives with moderate Alzheimer's disease and has a hip fracture. Overnight her PAINAD went from 2 to 4 to 7 and she tried to climb out of bed. Her nerve block, placed 14 hours earlier, had likely worn off. Unrelieved pain was contributing to her delirium.` });
  S({ k: "5.3 Sedation", t: "Check sedation every time you check pain", max: 20, big: true, body: [
    { table: [["POSS", "What you see", "What you do"], ["S", "Sleeping, easy to arouse", "Continue monitoring. May give opioid as ordered"], ["1", "Awake and alert", "May give opioid as ordered"], ["2", "Slightly drowsy, easily aroused", "May give opioid; **watch closely**"], ["3", "**Drifts off in the middle of a conversation**", "**Stop the opioid.** Rouse; monitor closely; notify the prescriber"], ["4", "Minimal or no response", "**Stop.** Support breathing; call for help; give **naloxone** per order"]], w: [1, 4.4, 6.2], less: 0, hot: [4, 5] },
    { box: "key", b: "Drowsiness usually comes **before** respiratory depression." }], src: "On the scale: Pasero (2009). On sedation and breathing: Jungquist et al. (2020).",
    n: `This is Table 5.7, the Pasero Opioid-Induced Sedation Scale.

At POSS 3, hold or stop opioids, rouse the client, monitor sedation and respiration closely until sedation is less than 3, and notify the prescriber to reduce the dose and add non-sedating analgesia. At POSS 4, also stimulate, support breathing, call for help and give naloxone [opioid antagonist] per order or protocol.

You do not automatically wake a sleeping client for a pain score, but you still check sedation and breathing. Watch rate, depth and regularity for at least a full minute, listen for snoring and note pauses. If you cannot judge these from the bedside, wake the person.

A high pain score in a drowsy client is a reason to call, not to give more opioid.

Quick drill: read out five short descriptions and have students hold up fingers for the POSS level.` });
  S({ k: "5.3 Canadian context", t: "Pain care is not delivered equally", max: 22, split: .5, left: [
    { stat: "84%", b: "of Indigenous respondents in B.C. reported **discrimination in health care**" }], right: [
    { steps: ["**Believe** the client's report", "Use a **professional interpreter**, not family", "Ask about an **Elder** or traditional medicines", "**Reflect** on your own assumptions"] }], src: "Sources: Turpel-Lafond (2020), the In Plain Sight review; Canadian Pain Task Force (2021).",
    n: `Common stereotypes in the review included assuming that Indigenous patients were intoxicated or drug-seeking. Poor or absent pain management was one result.

The Canadian Pain Task Force reported that chronic pain affects Indigenous Peoples, racialized communities, people living in poverty, people who use substances, Veterans, women, sexually and gender diverse people and trauma survivors more than others, and that these groups face more barriers to care.

In a United States study, white medical students and residents who held false beliefs about biological differences between Black and white people rated a Black patient's pain lower and made less accurate treatment recommendations (Hoffman et al., 2016).

Offer an Elder, Knowledge Keeper or Indigenous patient navigator, and ask open questions. If the client uses traditional medicines, respect the choice, check for interactions or safety concerns, and document.

Practice story: Lorraine, a 44-year-old Cree woman with a broken ankle, takes methadone [opioid agonist]. The handover was: "Watch her, she's on methadone, she's here for the drugs." The RPN confirmed her dose with the pharmacy and brought in the RN. That evening Lorraine said it was the first time a hospital had believed her.

Ask: what would you say if you heard that at handover?` });

  d.part("Acute pain");
  S({ k: "5.4 Red flags", t: "Pain that signals a new problem", max: 20, big: true, body: [
    { table: [["What you find", "Think of", "What you do"], ["**Out of proportion,** worse on passive stretch, tense limb", "Compartment syndrome", "Notify MRP **immediately;** loosen dressings; keep at **heart level**"], ["New chest pain or breathlessness", "Heart attack, pulmonary embolism", "Rapid response or MRP; vital signs, ECG per protocol"], ["Sudden severe abdominal pain, rigid", "Leak, perforation, bleeding", "**Rapid response;** keep NPO"], ["Epidural: back pain, weak legs, bladder change", "Hematoma or abscess", "**Stop** the infusion; notify anesthesia and MRP"], ["POSS 3 or 4, rate below 10/min, snoring with pauses", "Opioid effect", "**Stop** opioids; stimulate; support airway"]], w: [4.4, 2.6, 4.8], less: 0 }], src: "From Table 5.10 of the chapter. MRP: most responsible provider.",
    n: `Escalate pain that is out of proportion to the injury, rising despite analgesia or different from the expected course.

Compartment syndrome: loosen dressings to skin, do not elevate above the heart, and do frequent neurovascular checks. Pulses are often present until late.

Chest pain also includes pressure, or jaw or arm pain. Obtain vital signs, SpO₂ and an ECG per protocol.

Abdominal: rigidity with a rising heart rate and falling blood pressure. Prepare for urgent assessment.

Epidural: numbness and bowel change count too. This is a neurosurgical emergency.

Opioid sedation: follow the naloxone order. Call a rapid response if the client is not rousable or breathing is inadequate.

Also in the table: local anesthetic systemic toxicity, coming up on its own slide.` });
  S({ k: "5.4 Goals and multimodal analgesia", t: "The goal is function, not zero pain", max: 24, body: [
    { cards: [{ h: "Good enough to", c: "accent5", b: ["Breathe deeply and cough", "Move and sleep", "Take part in recovery"] }, { h: "Build the plan", c: "accent3", b: ["**Scheduled** acetaminophen, plus an NSAID if safe", "Regional block, cold, positioning", "**Opioid only** if pain stays moderate to severe"] }], dot: true },
    { box: "key", b: "Give an as-needed dose **before** activity, not after." }], src: "Sources: Chou et al. (2016); Health Quality Ontario (2018).",
    n: `Multimodal analgesia combines drugs and techniques that act at different points in the pathway, so each can be used at a lower dose.

NSAIDs are included only if not contraindicated.

When opioids are prescribed at discharge for acute pain, Ontario's quality standard calls for the lowest effective dose of the least potent immediate-release opioid. Three days or less is often enough, and more than seven days is rarely indicated.

Nursing priorities, in order: airway and breathing; red flags; pain relief to a functional goal; prevention of complications with deep breathing, early mobilization, VTE prophylaxis and a bowel regimen; safety with regional techniques; teaching and discharge planning.` });
  S({ k: "5.4 Patient-controlled analgesia", t: "PCA is safe only if the rules hold", split: .42, max: 22, left: [{ fig: "f5" }], right: [
    { steps: ["**Only the client** presses the button", "**Avoid a continuous infusion** in opioid-naive adults", "The client can **understand and use** it"] },
    { box: "safety", b: "**Independent double check** at set-up, at each syringe change and at handover." }], src: "On continuous infusions: Chou et al. (2016).",
    n: `A sedated person stops pressing the button. That is the built-in safety feature.

"PCA by proxy", when a family member or staff member presses the button for a sleeping person, bypasses it and has caused deaths. Teach families why on the first day.

A basal infusion keeps flowing even after the person is sedated.

PCA is not appropriate for people who are confused or too weak to press the button.

Double check the drug, concentration and settings against the order. Check that the line is connected and patent. Teach the client to press before pain becomes severe and before planned activity.

Monitor pain, sedation and respiration at the frequency set by policy, more often in the first 24 hours and after any setting change.` });
  S({ dark: true, k: "Raymond · Night 2", t: "What is happening to Raymond?", max: 22, body: [
    { table: [["Time", "POSS", "RR", "SpO₂ on 2 L/min", "What the nurse sees"], ["2230", "2", "14", "95%", "Pain 6/10"], ["0030", "2", "12", "93%", "Snoring"], ["0230", "?", "**9**", "**89%**", "Shallow; snoring with pauses; drifts off mid-answer"]], w: [1.2, 1.1, 1, 2.4, 5.6], less: 0 },
    { p: "Nicole says, “He kept groaning in his sleep, so **I pressed the button for him** …”" },
    { box: "ask", b: "What is his POSS level? What went wrong? What do you do first, and what do you not do?" }],
    n: `At 0230 he is lying flat, heart rate 66, blood pressure 114/66. The pump shows 10 demand doses between 2230 and 0230, the maximum allowed.

Answers (chapter questions 3 to 5). POSS 3 with respiratory depression that developed over four hours. Doses pressed by his daughter bypassed the safety feature while he was already sedated, on top of new gabapentin.

First: stop the PCA, rouse him firmly and coach him to take deep breaths, staying with him while calling for help. Do not only turn up the oxygen: saturation may look better while carbon dioxide keeps rising. Do not leave the room to make the call.

His naloxone order is for POSS 4 or a respiratory rate below 8/min, so have it ready.

Be kind to Nicole. She was trying to help, and nobody had taught her.` });
  S({ dark: true, k: "Raymond · Minutes later", t: "Now he is POSS 4", max: 22, body: [
    { vit: [["Resp. rate", "6", "", "bad"], ["SpO₂ on 2 L/min", "84%", "", "bad"], ["Opens eyes to", "Pain only", "not to voice", "bad"]] },
    { p: "You have an order for naloxone 0.1 mg IV every 2 minutes as needed." },
    { box: "ask", b: "Name three actions for the team. Why not give one large dose of naloxone? Once he wakes up, is the danger over?" }],
    n: `Chapter question 6 is tagged RN because it describes an unstable client. Any nurse who finds this calls for help and acts within the order and agency policy.

Call a rapid response. Open the airway, and support ventilation with a bag-valve-mask if his breathing remains inadequate. Give naloxone 0.1 mg IV and repeat every 2 minutes as ordered until he is rousable with adequate breathing.

One large dose would reverse the opioid abruptly: severe pain, nausea and vomiting, tachycardia and hypertension, and acute withdrawal in people with physical dependence.

After two doses he is awake, POSS 2, respiratory rate 14, SpO₂ 95%, pain 7/10 and nauseated. The danger is not over (question 7). Naloxone often wears off before the opioid, so keep checking his sedation and breathing closely.

Later: the acute pain service stops the PCA and gabapentin, his CPAP is brought in, and a nerve block catheter is placed. Twelve hours later he rates his pain 3/10 with deep breathing, coughs effectively and reaches 1,250 mL on the spirometer.` });
  S({ k: "5.7 Naloxone", t: "Naloxone often wears off first", split: .48, max: 22, left: [{ fig: "f11" }], right: [
    { ul: ["After surgery: **small, titrated doses** per order", "The aim is **breathing**, not full reversal", "Repeat doses may be needed"] },
    { box: "safety", b: "Keep watching for **re-sedation**, even when the client looks well." }], src: "Source: Strides Pharma Canada (2020).",
    n: `Naloxone [opioid antagonist] competes with opioids at mu receptors. Many agencies have their own protocol; follow the order and policy.

Advanced content, optional for PN students. For postoperative opioid depression, Canadian product monographs describe intravenous increments of 0.1 to 0.2 mg every two to three minutes until breathing is adequate. For suspected overdose, they describe an initial intravenous dose of 0.4 to 2 mg, repeated every two to three minutes if needed.

An infusion may be needed. Naloxone is active in the body for only about 30 to 120 minutes, which is shorter than the effect of most opioids (Health Canada, 2026).

In the community, take-home kits are given into the nose or a muscle. Naloxone can begin to work within about two minutes. If there is no response in two to three minutes, more doses can safely be given (Health Canada, 2026). After a dose, check sedation and breathing every few minutes, then watch closely for re-sedation.

Kits are free through pharmacies and harm reduction programs in every province and territory.` });
  S({ k: "5.7 SBAR", t: "Jordan, the RN, calls about Mr. Novak", max: 20, big: true, body: [
    { table: [["SBAR", "What Jordan says"], ["Situation", "“… He has advancing opioid-induced sedation: POSS 3 and respiratory rate 8.”"], ["Background", "“He is 72, post right hip arthroplasty yesterday, with obstructive sleep apnea and an eGFR of 48. …”"], ["Assessment", "“… I've stopped the PCA. With stimulation he is now POSS 2, respiratory rate 12, SpO₂ 94% on CPAP with 2 L/min. …”"], ["Recommendation", "“I recommend we keep the PCA off … Could you come and assess him now? …”"]], w: [2.2, 9], less: 0 },
    { box: "ask", h: "Your turn", b: "In pairs, give the SBAR for Raymond at 0230." }],
    n: `Mr. Novak is a different client from Raymond. Before calling, the nurse stopped the PCA, woke him, coached deep breaths, raised the head of the bed, applied his CPAP and called for help. He roused to voice and his breathing improved with stimulation, so naloxone and a rapid response were not needed yet. If he had not roused, the nurse would have called a rapid response and given naloxone per order.

The full call:
S: "This is Jordan, RN on 5 West, calling about Mr. Novak in room 12. He has advancing opioid-induced sedation: POSS 3 and respiratory rate 8."
B: "He is 72, post right hip arthroplasty yesterday, with obstructive sleep apnea and an eGFR of 48. He's on a hydromorphone PCA, 0.2 mg demand, 10-minute lockout, and gabapentin 300 mg was given at 2200."
A: "He had 12 demand doses in the last 4 hours. I've stopped the PCA. With stimulation he is now POSS 2, respiratory rate 12, SpO₂ 94% on CPAP with 2 L/min. I think he is at risk of respiratory arrest if the opioid continues at this rate."
R: "I recommend we keep the PCA off, review the dose and the gabapentin, and add continuous capnography. Could you come and assess him now? I have naloxone 0.1 mg IV ready per order if he becomes POSS 4 or his rate drops below 8."` });
  S({ k: "5.4 Epidurals and nerve blocks", t: "Numb the region, then protect the client", split: .5, max: 22, left: [{ fig: "f6" }], right: [
    { ul: ["Check blood pressure, sedation and breathing", "Check **leg strength** and sensory level", "Check the bladder and the catheter site", "Falls risk **before** the first walk"] },
    { box: "safety", b: "New back pain or leg weakness with an epidural is an **emergency**." }],
    n: `Local anesthetic blocks sympathetic as well as sensory fibres. Expect possible hypotension, leg weakness or numbness, and urinary retention. The opioid part can cause itching, nausea or respiratory depression. Epidural morphine can depress breathing for up to 24 hours after a dose, so keep checking sedation and breathing for at least 24 hours after the last dose.

Hold and report: blood pressure below the ordered parameter, a rising block or leg weakness, new back pain, or signs of local anesthetic toxicity (next slide).

Check the sensory level using ice and the dermatome map in Figure 5.3. Epidural lines are labelled and coloured to prevent wrong-route connections. Agency policy decides which nurse may adjust or stop the infusion.

New back pain, new or increasing leg weakness or numbness, or bladder or bowel change: stop the epidural infusion and notify anesthesia and the MRP immediately. Report platelets below 150 × 10⁹/L, an INR above 1.1, or any anticoagulant or antiplatelet therapy before catheter insertion or removal.

Peripheral nerve blocks: protect the numb limb from pressure and injury, and plan for pain as a single-shot block wears off. In adults with hip fracture, blocks reduce pain on movement and lower the risk of acute delirium and chest infection (Guay & Kopp, 2020).` });
  S({ k: "5.4 Clinical safety: LAST", t: "Local anesthetic systemic toxicity", max: 22, split: .5, left: [
    { cards: [{ h: "Early signs", c: "accent4", b: ["**Numb lips, metallic taste**", "Ringing ears, dizziness", "Agitation or confusion"] }, { h: "Then", c: "accent2", b: ["Twitching, seizures", "Arrhythmia, cardiac arrest"] }], cols: 1, dot: true }], right: [
    { steps: ["**Stop** the local anesthetic", "**Call** for help and a rapid response", "**Airway** and oxygen; manage seizures", "**Lipid emulsion 20%** kit to the bedside"] }], src: "Source: Neal et al. (2018).",
    n: `Local anesthetic that reaches the circulation in high concentration blocks sodium channels in the brain and heart. Heart signs start with hypertension and tachycardia, then bradycardia, conduction block, ventricular arrhythmias and cardiac arrest.

Toxicity can appear within minutes of a block or hours into an infusion. Older adults, people with low muscle mass, and those with heart, kidney or liver disease are at higher risk.

Bring the LAST checklist with the kit. Know where the kit is kept on your unit.

Ask: a client with a nerve block catheter says her lips "feel funny" and her hands are twitching. What is your first action? Stop the infusion.` });
  S({ k: "5.4 Scope in practice", t: "RPN and RN roles in acute pain", max: 22, body: [
    { cards: [{ h: "Typically RPN, autonomous", c: "accent3", b: ["Pain **improving** on oral medication", "Stable vital signs, **POSS 1 to 2**"] }, { h: "Typically RN, or RPN with RN consultation", c: "accent4", b: ["PCA in the **first 24 hours**", "Epidural or continuous block", "Sleep apnea, high opioid needs, **unexpected** rise in pain"] }], dot: true },
    { box: "scope", h: "RPNs consult the RN for", b: "**POSS 3 or higher**, rate below 10/min, low SpO₂, rising pain or any red flag." }], src: "Client examples from section 5.4 of the chapter. On authority and consultation: College of Nurses of Ontario (2026b).",
    n: `Both RPNs and RNs assess pain and sedation, give analgesics on an order, monitor, teach and document. Each nurse must have the authority, the competence and a practice context that supports the activity. Agency policy applies.

RN care, or RPN care with RN consultation, also covers PCA after a setting change and combinations of sedating drugs.

Full list of consultation triggers: POSS 3 or higher; respiratory rate below 10/min or a new snoring-with-pauses pattern; SpO₂ falling below the client's target; pain that is rising despite treatment or does not fit the expected course; any red flag in Table 5.10; new leg weakness or numbness with an epidural; and suspected local anesthetic systemic toxicity.

Unregulated care providers may be assigned repositioning, comfort measures and reporting changes in behaviour. Assessing pain, deciding on an as-needed dose and evaluating its effect stay with the nurse (College of Nurses of Ontario, 2025).` });
  d.q("q14", { k: "5.4 Check your understanding", t: "Which client should the nurse assess first?", why: [["B", "POSS 3 is unacceptable sedation. Sleep apnea, age and the first 24 hours of PCA add to the risk"], ["Not A", "Expected, moderate pain with movement, and safe sedation"], ["Not C", "POSS 2 is acceptable. The request can wait a few minutes"], ["Not D", "Sleeping, easy to rouse, with regular breathing: POSS S"]],
    n: "Give one minute alone, then compare in pairs.", na: "Ask: what do you do in the first minute in that room? Stop the PCA, rouse the client, coach deep breaths and call for help." });

  d.part("Neuropathic and chronic pain");
  S({ k: "5.5 Neuropathic pain", t: "Listen for burning, shooting, electric", split: .5, max: 22, left: [{ fig: "f7" }], right: [
    { ul: ["**After shingles:** pain more than 90 days after the rash began", "**Diabetes:** starts in the toes, worse at night", "**After amputation:** phantom limb pain"] },
    { box: "safety", b: "A client with painful neuropathy may **not feel** a blister or a too-hot bath." }], src: "On diabetic neuropathy: Bril et al. (2018).",
    n: `Neuropathic pain is caused by a lesion or disease of the somatosensory nervous system. The DN4 screens for it.

Postherpetic neuralgia is pain that lasts for more than 90 days (about three months) after the rash began. The recombinant zoster vaccine is recommended for adults 50 years and older without contraindications (National Advisory Committee on Immunization, 2018), and strongly for adults 18 and older who are or will be immunocompromised (2025).

Diabetes: Diabetes Canada recommends yearly screening, for example with a 10 g monofilament. Teach daily foot checks, bath water tested with the elbow, and never walking barefoot.

Complex regional pain syndrome: out-of-proportion pain after an injury, with changes in colour, temperature, sweating and swelling. Report it early.

Escalate quickly: rapidly progressing weakness, new bladder or bowel dysfunction or saddle numbness with back pain; shingles affecting the tip of the nose or the eye; new neuropathic pain in a client with known cancer; and foot ulcers or signs of infection in a client with neuropathy.` });
  S({ k: "5.5 Medications for nerve pain", t: "Start low, go slowly, watch sedation", max: 20, big: true, body: [
    { table: [["Medication [class]", "Watch for", "Safety"], ["Gabapentin, pregabalin [gabapentinoids]", "Sedation, unsteadiness, edema; dose by eGFR", "**Adds to opioid sedation.** Do not stop suddenly"], ["Amitriptyline, nortriptyline [tricyclics]", "Dry mouth, urinary retention, low standing BP", "Avoid amitriptyline in **older adults** if possible"], ["Duloxetine, venlafaxine [SNRIs]", "Nausea, mood, blood pressure", "**Serotonin syndrome** with tramadol, other serotonergic drugs or MAO inhibitors"], ["Lidocaine 5% plaster [local anesthetic]; not marketed in Canada", "Skin under the patch", "Intact skin only; no heat"]], w: [4, 4, 4], less: 0 },
    { box: "key", b: "Gabapentinoid plus opioid: **49% higher odds** of opioid-related death in Ontario." }], src: "From Table 5.11 of the chapter. On the odds of death: Gomes et al. (2017).",
    n: `Gabapentinoids, tricyclics and SNRIs are first-line; tramadol and other opioids are second-line (Moulin et al., 2014). A 2025 international review keeps the same first-line drugs and moves opioids to third-line (Soliman et al., 2025). Complete relief is uncommon. These drugs may take two to four weeks to help.

Gabapentinoids: hold and report if the client is difficult to rouse or newly confused, especially with opioids.

Tricyclics: also drowsiness and constipation; a baseline ECG may be ordered in people with heart disease; dangerous in overdose. Amitriptyline is potentially inappropriate for older adults (American Geriatrics Society Beers Criteria Update Expert Panel, 2023).

SNRIs: monitor mood and suicidal thinking when starting. Venlafaxine can raise blood pressure. Taper to avoid discontinuation symptoms.

Tramadol [weak opioid agonist and SNRI] lowers the seizure threshold and can cause serotonin syndrome with SNRIs or tricyclics. Look for agitation, sweating, tremor, fever, a fast heart rate, brisk reflexes and clonus. Hold the serotonergic drugs and notify the prescriber urgently.

Lidocaine plasters go on for the ordered hours, then off.

High-concentration capsaicin patches are applied by trained staff.

The lidocaine 5% plaster and the capsaicin 8% patch were not listed in Health Canada's Drug Product Database at the time of writing. Clients in Canada are more likely to use a lidocaine cream or ointment or a low-strength capsaicin cream.` });
  S({ k: "5.6 Chronic pain", t: "A condition in its own right", max: 22, split: .5, left: [
    { stat: "1 in 5", b: "people in Canada live with **chronic pain**" },
    { p: "It lasts or returns for **more than three months**." }], right: [
    { ul: ["Ask about their **usual** pain, and a tolerable score", "Verify home opioid doses **before** the first dose", "Separate **new** pain from usual pain", "Screen for mood, sleep and substance use"] }], src: "Source: Canadian Pain Task Force (2021).",
    n: `The biopsychosocial model: biological, psychological and social factors keep one another going. Treatment works by breaking the loop at several points at once, which is why interdisciplinary care works better than any single drug. Chronic pain is closely tied to depression, anxiety, sleep disorders, substance use and suicide risk, so screen for these.

Verify doses with the pharmacy or the provincial drug information system.

Someone who usually lives at 5/10 may function well at 4/10, while a new 8/10 needs investigation.

Management: self-management and function first, psychological and physical therapies, medication matched to mechanism, and culturally safe care.

Opioids for chronic non-cancer pain: optimize non-opioid and non-drug therapy first. For people starting, restrict the dose to less than 90 mg morphine equivalents per day; less than 50 mg is suggested. For people already on 90 mg or more, a gradual, collaborative taper is suggested (Busse et al., 2017). Abrupt withdrawal can cause severe withdrawal, uncontrolled pain and a turn to the unregulated drug supply.` });
  S({ k: "5.6 Clients who take opioids every day", t: "Three words that are often confused", max: 22, body: [
    { cards: [{ h: "Tolerance", c: "accent3", b: ["Needs **more** for the same effect. Expected"] }, { h: "Physical dependence", c: "accent3", b: ["**Withdrawal** if stopped suddenly. Expected"] }, { h: "Opioid use disorder", c: "accent4", b: ["Use despite harm. A **treatable** condition"] }] },
    { box: "safety", b: "**Continue** methadone or buprenorphine–naloxone. This client usually needs **more** opioid for acute pain, not less." }], src: "On acute pain with opioid agonist therapy: Health Quality Ontario (2018).",
    n: `Tolerance to sedation and respiratory depression develops, but tolerance to constipation does not.

Physical dependence is not addiction. Opioid use disorder is a problematic pattern of use with impaired control, compulsive use and continued use despite harm.

A stable methadone [opioid agonist] dose does not treat acute pain. Stopping opioid agonist therapy in hospital risks withdrawal, uncontrolled pain, leaving against advice and overdose after discharge.

Buprenorphine [partial opioid agonist], with or without naloxone [opioid antagonist], and methadone are equal first-line treatments for opioid use disorder, with slow-release oral morphine as a second-line option (Yakovenko et al., 2024).

Use multimodal and regional analgesia, involve the acute pain or addiction medicine service, and take a nonjudgmental approach.` });

  d.part("Medications and other strategies");
  S({ k: "5.7 Acetaminophen and NSAIDs", t: "Common drugs, serious limits", max: 22, body: [
    { cards: [{ h: "Acetaminophen", c: "accent3", b: ["Danger: **liver injury**", "Adult maximum **4,000 mg in 24 hours**, all products", "Lower if frail, underweight or with liver disease"] }, { h: "NSAIDs", c: "accent4", b: ["Danger: **kidneys, stomach, heart, bleeding**", "Report black stools, falling urine or new wheeze"] }], dot: true },
    { box: "safety", b: "Count the acetaminophen in **combination tablets** too." }], src: "On the acetaminophen maximum: Health Canada (2016).",
    n: `Acetaminophen [non-opioid analgesic and antipyretic]: the liver turns a small part of each dose into a toxic product. Fasting, malnutrition and heavy alcohol use reduce the protection. The prescriber may set a lower limit. Hold and report if the next dose would exceed the maximum, or for jaundice or a rising ALT. It can mask fever.

NSAIDs: ibuprofen, naproxen, ketorolac, and celecoxib [COX-2 selective NSAID]. They block prostaglandins that also protect the stomach and kidneys. Hold and report: falling urine output or rising creatinine, black stools or hematemesis, new bronchospasm, uncontrolled blood pressure. Avoid in reduced kidney function, heart failure, active ulcer or bleeding, and NSAID-exacerbated asthma. The risk to the kidney is higher with dehydration and with ACE inhibitors, angiotensin receptor blockers and diuretics.

Older adults: avoid long-term NSAID use unless other options have failed and a proton pump inhibitor is used (American Geriatrics Society Beers Criteria Update Expert Panel, 2023).` });
  S({ k: "5.7 Opioids", t: "High-alert drugs, with similar names", split: .42, max: 22, left: [{ fig: "f9" }], right: [
    { ul: ["**HYDROmorphone** is several times stronger than **morphine**", "Morphine builds up in **kidney impairment**", "**Fentanyl patch:** only for opioid-tolerant clients with **stable pain;** no heat"] },
    { box: "safety", b: "Start a **bowel regimen** with the opioid. Constipation does not lessen with time." }], src: "Sources: Institute for Safe Medication Practices Canada (2013); Greenall et al. (2008).",
    n: `Mix-ups between hydromorphone and morphine [opioid agonists], and between concentrations, have caused fatal overdoses in Canadian hospitals. Use separate storage, tall-man lettering, standard concentrations, and an independent double check for PCA, epidural and continuous infusions and for high-concentration products.

Hold and report: POSS 3 or 4; respiratory rate below the ordered parameter, often below 10/min, or shallow, irregular breathing; snoring with pauses; SpO₂ below target.

Know the client's opioid status. A dose that is safe for an opioid-tolerant client can be fatal for an opioid-naive one.

Fentanyl patch: remove the old patch before applying a new one, fold it sticky sides together, dispose of it per policy, and record the site, date and time. Never use a patch for acute or postoperative pain, and never cut one. Heat from fever, heating pads or hot baths increases absorption. Drug keeps absorbing for many hours after removal.

Codeine's effect ranges from almost none to dangerous, depending on the liver enzyme CYP2D6. Methadone prolongs the QT interval. Oxycodone combined with acetaminophen counts toward the daily total.

Other effects: nausea, itching, urinary retention, delirium, falls and hypotension. Report any error or near miss promptly.

NSAIDs add to the effect of anticoagulants and antiplatelet drugs. Check for these before giving one.

Calculation (chapter question 31): hydromorphone 0.5 mg from 2 mg/mL is 0.25 mL.` });
  S({ k: "5.7 Monitoring opioids", t: "Oxygen saturation is a late sign", split: .48, max: 22, left: [{ fig: "f10" }], right: [
    { ul: ["Count breaths for a **full minute**", "Listen for **snoring and pauses**", "Check **before and after** every dose"] },
    { box: "safety", h: "Oxygen can hide the problem", b: "On oxygen, saturation can stay normal while **carbon dioxide climbs**." }], src: "Source: Jungquist et al. (2020).",
    n: `Breathing becomes slower and shallower, the upper airway relaxes, carbon dioxide rises and, eventually, saturation falls. Pulse oximeters can also read falsely high in people with darker skin, so read the number together with sedation and breathing.

Continuous capnography detects hypoventilation earlier and is recommended for higher-risk clients where available.

Risk is highest in the first 24 hours after surgery, after dose increases, in opioid-naive clients, and with sleep apnea, older age, obesity, kidney or lung disease. It rises when opioids are combined with other sedating drugs, such as benzodiazepines and gabapentinoids.

Older adults: start low, go slow, but go. Use lower doses and longer intervals, titrate carefully, and still treat pain. Avoid meperidine, skeletal muscle relaxants such as cyclobenzaprine, and first-generation antihistamines such as diphenhydramine. Avoid combining opioids with benzodiazepines or gabapentinoids where possible. Children receive weight-based doses that must be checked carefully.` });
  S({ k: "Going deeper · RN required, PN optional", t: "Checking an opioid conversion", max: 22, body: [
    { table: [["Oral opioid", "Multiply by", "Example, per day"], ["Morphine", "1", "60 mg = 60 mg morphine equivalents"], ["Oxycodone", "1.5", "40 mg = 60 mg"], ["Hydromorphone", "**5**", "12 mg = 60 mg"], ["Codeine", "0.15", "240 mg = 36 mg"]], w: [3, 2.4, 5.4], c: "accent6", less: 0 },
    { box: "ask", h: "Try it", b: "Oral hydromorphone 4 mg every 4 hours, around the clock. How many morphine equivalents a day?" }], src: "From Table 5.12 of the chapter: Centre for Effective Practice (2017).",
    n: `Answer (chapter question 32): 4 mg × 6 doses = 24 mg a day. 24 × 5 = 120 mg of morphine equivalents per day.

The factor for codeine ranges from 0.1 to 0.2.

You check conversions to catch errors before they reach the client, not to replace the prescriber's calculation. Cross-tolerance between opioids is incomplete, so one switching method in the tool reduces the converted total daily dose by 25% to 50%.` });
  S({ k: "5.8 Nonpharmacological care", t: "More than medication alone", split: .42, max: 22, left: [{ fig: "f12" }], right: [
    { ul: ["**Cold:** new injury or surgery, first 24 to 72 hours", "**Heat:** muscle spasm and stiffness", "**Movement,** splinting, music, slow breathing", "**What matters** to this client: prayer, an Elder, family"] },
    { box: "safety", b: "Cloth barrier, 15 to 20 minutes, then check the skin. **No heat over a fentanyl patch.**" }], src: "From section 5.8 of the chapter.",
    n: `These strategies do not replace adequate analgesia in severe acute pain, and they are not a way of withholding medication.

Heat is not for fresh injuries, bleeding or acute inflammation. Use extra caution with heat or cold, or avoid them, over areas with reduced sensation or poor circulation and in people who cannot report discomfort.

TENS: do not place pads over the front of the neck, the eyes, broken or numb skin, or the chest of someone with a pacemaker or implanted defibrillator. Avoid the abdomen in pregnancy except as directed for labour.

Massage: avoid it over a suspected deep vein thrombosis, open wounds or fragile skin.

If a client asks for an Elder or a smudge: welcome the request, contact the Indigenous health team or navigator, and follow the agency's smudging policy.` });
  S({ k: "5.4 Client teaching", t: "Going home with pain medicine", split: .56, max: 22, left: [
    { ul: ["Take acetaminophen **regularly at first**, as directed", "Opioid: lowest dose, shortest time", "**No alcohol,** driving, sleeping pills or other sedating medicines with it", "**Lock it up;** return what is left", "Ask about a free **naloxone kit**"] },
    { box: "teach", h: "Call 911 for", b: "Very hard to wake, slow breathing, or snoring or gurgling sounds." }], right: [{ fig: "walk" }],
    n: `Anti-inflammatories are also taken regularly at first, as directed. The opioid is only for pain they do not control. Check labels: many cold, flu and combination pain products also contain acetaminophen. The adult maximum is 4,000 mg in 24 hours from all sources, and the team may set a lower limit.

Call the surgeon's office or go to the emergency department if pain is suddenly much worse, the wound is red or darker than the skin around it, swollen or draining, a cast feels too tight, or there is new chest pain, calf pain or shortness of breath.

Take pain medicine about 30 to 60 minutes before physiotherapy, a walk or a dressing change.

Do not fall asleep on a heating pad. Tell the team if you feel low or hopeless. Help is available.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: each student writes the two things they will check before every opioid dose. Hear three or four. You are listening for sedation and breathing.

For next time: Case 1 and Case 2 online, and practice questions 5.1 to 5.8.`);
  d.closing(["American Geriatrics", "Bril", "Busse", "Canadian Pain Task Force", "Centre for Effective", "Chou", "College of Nurses of Ontario. (2026b)", "College of Nurses of Ontario. (2025)", "Gélinas, C., Harel", "Gomes", "Greenall", "Guay", "Health Canada. (2016)", "Health Canada. (2026", "Health Quality Ontario", "Hoffman", "Institute for Safe", "Jungquist", "Moulin", "National Advisory Committee on Immunization. (2018)", "National Advisory Committee on Immunization. (2025)", "Neal", "Pasero", "Raja", "Registered Nurses", "Soliman", "Strides", "Turpel", "Woolf", "Yakovenko"]);
};
