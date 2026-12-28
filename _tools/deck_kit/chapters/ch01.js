// Chapter 1. Every statement comes from the live chapter; the section is named in the kicker or the notes.
exports.title = "Medical-Surgical Nursing in Canada";
exports.file = "Ch01_Medical_Surgical_Nursing_in_Canada_Lecture_Presentation.pptx";
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "team_bedside", topics: ["The Canadian health system, and your scope of practice", "Catching a client who is getting worse", "Keeping clients safe from harm and infection", "Calling for help, and sending clients home safely"],
    n: `Welcome to Chapter 1. It sets the stage for every chapter that follows: where medical-surgical nursing happens in Canada, the rules that shape it, and the habits that keep clients safe.

We follow one client, Mr. Peters, from admission to discharge. He comes back four times today.

Timing for a two-hour class: system and scope, about 35 minutes; recognizing deterioration, about 35; safety and infection, about 30; communication, transitions and wrap-up, about 20.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Describe how care is **organized and funded**", "Use **authority, context and competence**", "Recognize and escalate **deterioration**", "Analyze a **patient safety incident**", "Break the **chain of infection**", "Report with **SBAR**, and plan a safe transition home"], cols: 2 }],
    n: `Six outcomes. The first two are about the system you work in and your scope. Three and four are the thinking and the safety work of every shift. Five and six are infection prevention and communication.

Going Deeper content is required for RN students and optional for PN students.

Ask: which one of these would worry you most on your first shift alone?

In full: give inclusive, culturally safe care; decide whether to act, consult or hand over; tell compensation from decompensation, then prioritize; use a systems approach and protect health information; use routine practices and the 4 Moments; plan teaching.` });
  S({ dark: true, k: "Mr. Peters · Day 1, 1500", t: "Meet Harold Peters, 81, admitted with pneumonia", max: 24, body: [
    { vit: [["Temperature", "37.9 °C"], ["Heart rate", "88"], ["Resp. rate", "20"], ["Blood pressure", "138/76"], ["SpO₂ on 2 L/min", "95%"], ["NEWS2", "3"]] },
    { cards: [{ h: "Who he is", b: ["Retired farmer, lives alone, walks with a cane"] }, { h: "His health", b: ["Hypertension, type 2 diabetes. Alert, with crackles at the right lung base"] }] },
    { box: "ask", b: "His daughter hands you a bag of his pill bottles. What will you do in his first hour?" }],
    n: `This is the anchor case. Give pairs two minutes, then collect answers.

Good answers (chapter question 2): confirm his identity with two person-specific identifiers; do a point-of-care risk assessment and wear droplet and contact PPE, because a virus swab is pending; start medication reconciliation with the pill bottles and involve the pharmacist; screen for falls and put his cane and call bell in reach. Do not give metformin from the home bottle.

A NEWS2 of 3 is 1 point for SpO2 95% and 2 points for supplemental oxygen. It is low risk: monitor at least every 4 to 6 hours, and a nurse (RN or RPN) assesses him and decides whether to monitor more often.

Admission labs: white blood cells 14.2 (3.5 to 12.0, HIGH), hemoglobin 138 g/L (males 140 to 180, LOW), sodium 134 mmol/L (135 to 145, LOW), creatinine 104 micromol/L (50 to 110, NORMAL).

More about him: he lives on a rural property in Hastings County. His daughter lives 30 minutes away and visits most days. Medications: ramipril [ACE inhibitor] and metformin [biguanide].` });

  d.part("The normal baseline");
  S({ k: "Introduction · Compensation and decompensation", t: "Compensation comes first, then decompensation", max: 24, body: [
    { cards: [{ h: "Compensation: working harder", c: "accent4", b: ["Faster heart rate and breathing", "Cool, pale skin", "Restlessness", "Falling urine output"] }, { h: "Decompensation: losing", c: "accent2", b: ["Blood pressure drops", "Oxygen saturation falls", "Consciousness changes", "Organs begin to fail"] }], dot: true },
    { box: "key", b: "Between the two, your assessment can save a life." }],
    n: `Compensation has a visible cost. This is why a client with early blood loss can have a near-normal blood pressure, but a fast heart rate and pale skin. On darker skin, pallor is harder to see: look for an ashen or grey tone, and check the conjunctivae, the inside of the lips, the palms and the nail beds.

Clients who deteriorate often show abnormal vital signs, such as a rising respiratory rate or new confusion, before a crisis (Royal College of Physicians, 2017).

Ask: which of these signs could you see from the doorway?

Normal first: feedback loops hold blood pressure, temperature, blood oxygen, sodium, glucose and pH close to a set point. When blood pressure falls, baroreceptors sense less stretch, the medulla responds, the heart beats faster and harder, arterioles narrow, and the kidneys hold on to sodium and water. You can only recognize what is abnormal if you know what normal looks like.` });
  S({ k: "Introduction · Normal adult benchmarks", t: "Know the numbers that score zero", max: 22, body: [
    { table: [["Vital sign", "Zero on NEWS2", "What it reflects"], ["Respiratory rate", "12–20 breaths/min", "Often the earliest sign"], ["SpO₂, Scale 1", "96% or higher on room air", "Hemoglobin saturation"], ["Systolic pressure", "111–219 mmHg", "Falls late in shock"], ["Pulse", "51–90 beats/min", "Rises early"], ["Consciousness", "Alert", "New confusion scores high"], ["Temperature", "36.1–38.0 °C", "Infection"]], w: [2.6, 3.4, 3.6], less: 0 },
    { box: "safety", b: "**Zero does not mean healthy.** A systolic pressure of 200 mmHg still needs follow-up." }], src: "Source: Royal College of Physicians (2017). Laboratory ranges in SI units are in Table 1.2 of the chapter.",
    n: `Table 1.2 of the chapter also gives the laboratory ranges in SI units. Point students to it; they will use it all year. Ranges differ slightly between laboratories, so always compare a result with the range your laboratory reports.

SpO2 Scale 2 (target 88 to 92%) is used only when a prescriber documents a lower target, as in hypercapnic respiratory failure.

Quick check: cover the middle column and ask for each range aloud.

New confusion scores the same as responding only to voice. A systolic pressure of 200 mmHg scores zero, but it is severe hypertension. Fever or hypothermia can signal infection.` });

  d.part("The system and your scope");
  S({ k: "1.1 Lifespan considerations", t: "Who is on a medical-surgical unit?", split: .52, max: 22, left: [
    { cards: [{ h: "Older adults: less reserve", c: "accent4", b: ["Compensate for **less time**", "Early signs: new confusion, a fall, loss of appetite"] }, { h: "Younger adults: large reserve", c: "accent3", b: ["Blood pressure may stay normal until **very late**"] }], cols: 1 },
    { box: "safety", b: "Never dismiss a climbing heart rate because the blood pressure “looks fine.”" }], right: [{ fig: "walk" }],
    n: `Ageing reduces physiological reserve: less ability to raise cardiac output, a weaker thirst response, lower kidney function and a weaker fever response. Chapter 8 covers the care of older adults.

Ask: Mr. Peters is 81. Which early sign of trouble would you watch for? (New confusion. Keep that answer in mind for tonight.)

Older adults may show confusion, a fall or loss of appetite rather than fever or pain. New confusion or drowsiness is decompensation, even when it is the first thing you notice. Younger adults may keep a normal blood pressure even with major blood loss. Take a pale (ashen or grey on darker skin), anxious, restless young adult seriously.

In 2025, 19.5% of people in Canada were aged 65 or older (Statistics Canada, 2025). On admission, assess cognition, function, mobility, skin and social supports.

Medical-surgical nursing is the care of adults who are acutely ill with a medical condition, or who are having or recovering from surgery. Acuity is how ill the client is. Complexity is how many factors interact. Both can change within hours.` });
  S({ k: "1.2 The Canadian health system", t: "Five criteria, and what they mean at the bedside", max: 22, body: [
    { table: [["Criterion", "What it means"], ["Public administration", "The insurance plan is public and non-profit"], ["Comprehensiveness", "No charge for medically necessary inpatient care"], ["Universality", "Income and health do not affect coverage"], ["Portability", "Covered when visiting another province"], ["Accessibility", "Wait times, distance and racism are still barriers"]], w: [3, 7], less: 0 },
    { box: "canada", b: "A drug that was free in hospital may be **costly at home**, and a client who cannot afford it may not take it." }], src: "The five criteria: Canada Health Act (1985). Their meaning for nurses is from Table 1.3 of the chapter.",
    n: `Canada has 13 provincial and territorial health insurance plans, not one national system. They share these criteria because of the Canada Health Act, passed in 1984.

Universality: some people still fall outside a plan and may need help from social work.

Outpatient prescription drugs, dental care, home care and long-term care are funded differently in each province. The Canadian Dental Care Plan now covers residents with no access to private dental insurance and an adjusted family net income below $90,000. Ask about drug coverage before discharge: in Ontario, the Ontario Drug Benefit, OHIP+, the Trillium Drug Program and Non-Insured Health Benefits.

The provinces and territories deliver care and regulate the professions. The federal government also funds or delivers some services directly, including primary care for First Nations living on reserve in some regions.

The Act covers only hospital and physician services. Medically necessary inpatient care includes nursing, drugs given in hospital and tests. Nurses often see gaps in access first, and can influence decisions through advocacy.

In remote and isolated First Nations communities, nurses are the main providers of primary, urgent and emergency care. Clients from rural and northern communities may arrive after a long transfer, far from family. Plan early for travel home and follow-up.` });
  S({ k: "1.2 Equity, cultural safety and Indigenous health", t: "Cultural safety is defined by the client", max: 24, body: [
    { steps: ["**Ask** how the client wishes to be addressed, and who to involve", "**Offer** a professional interpreter, not family", "**Welcome** navigators, Elders and traditional practices", "**Examine** your own assumptions"] },
    { box: "canada", h: "Joyce's Principle", b: "Fair access to care, without discrimination." }], src: "Sources: Canadian Institute for Health Information (2024); Council of the Atikamekw of Manawan et al. (2020); Indigenous Services Canada (n.d.-b); College of Nurses of Ontario (2026a).",
    n: `In September 2020, Joyce Echaquan, an Atikamekw woman, died in a Quebec hospital after recording staff making degrading comments to her. The coroner's inquest concluded that racism and prejudice from staff contributed to her death. Her Nation created Joyce's Principle.

This content can be painful for some students. Say so before you begin, and allow people to step out.

CNO's Code of Conduct requires inclusive and culturally safe care through cultural humility: a lifelong habit of reflecting on your own biases and power, and of being open to learning from the client. Care is culturally safe when the client experiences it as respectful and free of discrimination. Chapter 2 covers this in depth.

Why it matters: gaps in health for First Nations, Inuit and Métis Peoples are rooted in colonization, residential schools and ongoing systemic racism. Clients who speak neither English nor French had a 30% higher rate of harmful events in hospital. Navigators, Elders and traditional practices are offered when the client wishes.` });
  S({ k: "1.3 Scope of Practice standard", t: "Three questions before you perform an activity", max: 24, body: [
    { cards: [{ h: "Authority", b: ["Does the law **allow** me to do this?"] }, { h: "Context", b: ["Does my practice setting **support** it?"] }, { h: "Competence", b: ["Do I have the **knowledge, skill and judgment**?"] }] },
    { box: "scope", b: "**All three must be present.** Legal authority alone is not enough." }], src: "Source: College of Nurses of Ontario (2026b).",
    n: `Try one with the class: you learned to insert nasogastric tubes in lab last month, a client has an order for one, and you have never done it on a person. Authority: yes. Context: probably, check the policy. Competence: not yet on your own. So get help from someone who is competent.

In Ontario hospitals, RNs and RPNs always need an order to perform a controlled act, because the Public Hospitals Act, 1990 requires it.

Authority: know how each controlled act is authorized, by order, directive, delegation or initiation. An order may be for one client, or a directive: an order written in advance for any client who meets set conditions. Delegation is different: a person who has the authority to perform a controlled act temporarily grants it to someone who does not. Context: the setting must permit it, and have the resources, policies and support to do it safely. Competence: know this client's needs, the risks and benefits, and how to manage what might happen.

Background: the regulator's job is to protect the public. The Regulated Health Professions Act, 1991 lists the controlled acts, the Nursing Act, 1991 authorizes nurses to perform certain ones, and CNO sets the standards.

Fit to practise: never practise while impaired by any substance. Fatigue and illness count too. Accept extra hours only if you can still give safe care, and tell your manager when fatigue is affecting your work.

Examples of controlled acts: wound packing, removing sutures, injections, oxygen, urinary catheters, suctioning and nasogastric tubes. RNs and RPNs share the same ones.` });
  S({ k: "1.3 Scope in practice", t: "Match the client's needs to nursing knowledge", max: 22, body: [
    { table: [["Client factor", "Autonomous RPN practice", "RN involvement, or RN as primary nurse"], ["Complexity", "Well defined and established", "Many conditions; needs keep changing"], ["Predictability", "Changes can be anticipated", "Response is hard to predict"], ["Risk of negative outcomes", "Low; deterioration is clear and gradual", "High; may be subtle, rapid or severe"]], w: [2.6, 4, 4.6], less: 0 },
    { box: "scope", b: "The question is always **this client, in this setting, at this time**." }],
    n: `RNs and RPNs share the same controlled acts. One exception: an RN who has completed CNO-approved education may also prescribe certain medications set out in regulation. The main difference is foundational education: an RN needs a baccalaureate nursing degree, and an RPN needs a practical nursing diploma. Both study the same body of nursing knowledge, but RNs study longer, which gives them more depth and breadth.

Ask: where does Mr. Peters sit on day 1? (Needs well defined, NEWS2 low: he fits RPN practice, with Priya, the RN, on the team.) Keep the answer. He moves tonight.

This is not a list of tasks. The deciding factor is whether you have the knowledge, skill and judgment. For RPN practice, coping and supports are in place. RN involvement also fits when needs are not yet established.` });
  S({ k: "1.3 Scope in practice", t: "RPNs: when to consult an RN", max: 24, body: [
    { steps: ["**Early warning score** rises, or vital signs leave expected limits", "**New confusion** or decreased consciousness", "**Unexpected response** to treatment", "**High-alert medication** outside your competence or policy", "**Changing faster** than planned, or you are unsure"] },
    { box: "scope", b: "RNs and RPNs share the same controlled acts. **Consulting is not a failure.**" }], src: "On knowing your limits and seeking help: College of Nurses of Ontario (2026b).",
    n: `Consult the most responsible provider as well, as required.

RN students: these are also the moments when an RPN colleague will come to you. How you respond decides whether they come sooner next time.

Unregulated care providers: you may assign routine care within their role, teach a task for a specific client when policy permits, and in limited cases delegate a controlled act under CNO's requirements. You remain accountable for deciding what is safe to assign, giving clear direction and following up. For example, an unregulated care provider may take vital signs on a stable client when agency policy allows, but you interpret them. A client's first walk after surgery needs a nurse's assessment, so it is not assigned. Assessment, clinical judgment and care of unstable clients are never handed to an unregulated care provider.

In detail: the score rises or reaches the agency's threshold; new agitation counts too; an unexpected response could be a fall in blood pressure after a new medication; high-alert includes a new infusion or titration. CNO expects every nurse to know the limits of their competence, and to seek help.` });

  d.part("Recognizing deterioration");
  S({ k: "1.4 Clinical reasoning", t: "What nurses do, and how they think", max: 20, body: [{ fig: "f1", mid: .5 }, { table: [["Nursing process", "Clinical judgment step", "Ask yourself"], ["Assessment", "Recognize cues", "What matters most?"], ["Diagnosis or analysis", "Analyze cues; prioritize hypotheses", "What is most urgent?"], ["Planning", "Generate solutions", "What will get us there?"], ["Implementation", "Take action", "What do I do first?"], ["Evaluation", "Evaluate outcomes", "Did it work?"]], w: [3, 4.4, 4] }], src: "Source: Dickison et al. (2019), NCSBN Clinical Judgment Measurement Model.",
    n: `The phases overlap. When a client changes, you may move through the whole cycle in seconds.

The nursing process describes what nurses do. The clinical judgment model describes how they think while doing it. The model was built to measure clinical judgment in entry-level nurses.

A cue is something relevant and important. A respiratory rate of 26 is a cue. The colour of the client's blanket is not.` });
  S({ k: "1.4 Setting priorities", t: "Who needs you first?", split: .5, max: 22, left: [{ steps: ["**Airway, breathing, circulation**", "**Physiological needs**", "**Actual** before potential problems", "**Acute and unexpected** before chronic", "**Unstable** before stable clients"] }, { box: "key", b: "The client whose condition is changing is seen first." }], right: [{ fig: "f2" }],
    n: `Maslow is a guide, not a rigid rule. An immediate safety threat, such as a high risk of falling, may come before a less urgent physical need.

The small text in the pyramid gives examples for each level. Students need the order, not the examples.

Threats to oxygen and perfusion cause harm within minutes. A potential problem comes first when it is life-threatening and likely.` });
  d.q(17, { k: "1.4 Check your understanding", t: "Which client should the nurse assess first?", order: "BADC", why: [["B", "New restlessness, fast breathing and falling SpO₂ point to impaired oxygenation, which can worsen within minutes"], ["Not A", "Expected pain in a stable client is a lower priority than a threat to oxygenation"], ["Not C", "Family connection matters, but it is not urgent"], ["Not D", "Teaching is important, but it can be scheduled once urgent needs are met"]],
    n: "Ask students to put all four in order, not only the first.",
    na: "Unstable clients and acute changes come first. Ask: who could help with the other three while you are with this client?" });
  S({ k: "1.4 Early warning scores and escalation", t: "NEWS2: the score sets the response", max: 20, big: true, body: [
    { table: [["Score", "Monitor at least", "Response"], ["0", "Every 12 hours", "Continue routine monitoring"], ["1–4", "Every 4–6 hours", "A nurse (RN or RPN) assesses, and decides whether to monitor more often or escalate"], ["3 in any one sign", "Every hour", "A nurse informs the medical team, who review urgently"], ["5–6", "Every hour", "**Urgent:** a nurse informs the medical team at once; review by a clinician competent in acute illness"], ["7 or more", "Continuously", "**Emergency:** team with critical care and airway skills"]], w: [2.1, 2.3, 7], hot: [4, 5], less: 0 },
    { box: "judgment", h: "Three habits", b: "Watch **trends**. Count breaths for a **full 60 seconds**. Take the client's words seriously." }], src: "Source: Royal College of Physicians (2017). Always follow your agency's version and escalation policy.",
    n: `NEWS2 scores seven things: respiratory rate, oxygen saturation, use of supplemental oxygen, systolic blood pressure, pulse, level of consciousness (including new confusion) and temperature.

At a score of 5 or 6, care continues where the client can be closely monitored.

Canadian hospitals use NEWS2 or similar tools, such as the Hamilton Early Warning Score. The source says "a registered nurse": in Ontario, read this as an RN or an RPN, and the RPN consults an RN. Pulse oximeters can read falsely high in people with darker skin, so the oxygen level may be lower than the score suggests (Chapter 12, section 12.5).

Trends matter: a heart rate of 98 means something different if it was 72 four hours ago.

Try it: count a partner's breathing for a full 60 seconds without telling them.

At 7 or more, consider transfer to a higher level of care. "I feel like something is wrong" is a cue.

A low score doesn't cancel a nurse's worry. In the practice story in section 1.7, a client scored only 3, but the RPN saw that she had changed, and told the RN. She was back in the operating room hours later.` });
  S({ k: "1.4 Recognizing deterioration", t: "What you see, and what you do", max: 20, min: 14, big: true, body: [
    { table: [["What you see", "Think of", "What you do"], ["Breathing faster than 20", "Low oxygen, sepsis, pain", "**Count a full minute;** SpO₂; sit upright; escalate per policy"], ["Heart rate climbing", "Fluid loss, bleeding, fever", "Compare with baseline; report the trend"], ["New confusion or drowsiness", "Low oxygen, sepsis, **low glucose**, drugs", "SpO₂ and glucose; review medications; escalate"], ["Cool, pale, mottled skin", "Blood sent to vital organs", "Blood pressure trend, urine, consciousness; report"], ["Urine below 0.5 mL/kg/h", "Poor perfusion, kidney injury", "Check catheter or bladder; creatinine; report"], ["Falling blood pressure", "Compensation is failing: **late**", "**Emergency:** call for help"]], w: [3, 3.6, 5.2], hot: [6], less: 0 }],
    n: `Read down the first column. These are the six cues students will see most often.

Two that are easy to miss: a respiratory rate that is guessed and not counted, and new confusion that is put down to dementia. Never assume that it is "just" dementia or sundowning.

Ask: which one is the late sign? (Falling blood pressure.)

More for the discussion. Fast breathing can also mean metabolic acidosis or anxiety: check the work of breathing and the early warning score. A climbing heart rate can also mean hypoxemia or pain: look for the cause. Falling urine output: check catheter patency or bladder volume, and review fluid balance. Skin: on darker skin, pallor looks ashen or grey; check the conjunctivae, the inside of the lips, the palms and the nail beds. Falling blood pressure: follow the escalation policy; lie the client flat if tolerated, with the head raised if breathing is difficult.` });
  S({ dark: true, k: "Mr. Peters · Day 2, 0300", t: "He says it is 1975, and he must check on the cattle", max: 22, body: [
    { vit: [["Temperature", "38.9 °C", "was 37.9"], ["Heart rate", "118", "was 88"], ["Resp. rate", "28", "was 20", "bad"], ["Blood pressure", "102/60", "was 138/76", "bad"], ["SpO₂ on 2 L/min", "89%", "was 95%", "bad"], ["NEWS2", "15", "was 3", "bad"]] },
    { p: "He is on the edge of the bed, pulling at his cannula and trying to stand. **At 2200 he was oriented.**" },
    { box: "ask", b: "Which findings show compensation, and which show that it is failing? What will Jordan, the RPN, do first?" }],
    n: `Give groups three minutes. Half the room sorts the findings; the other half decides on the first action. The answers are on the next two slides.

Do not rush this one. It is the centre of the chapter.

Jordan also finds: breathing is now shallow, crackles extend to the mid-zone, his skin is warm and flushed, and he has voided 150 mL since 2200.` });
  S({ dark: true, k: "Mr. Peters · Analyze the cues", t: "Still compensating, or starting to fail?", max: 24, body: [
    { cards: [{ h: "Compensating", c: "accent4", b: ["Heart rate 118, up from 88", "Respiratory rate 28, up from 20"] }, { h: "Starting to fail", c: "accent2", b: ["Blood pressure 102/60", "New confusion", "SpO₂ 89% on the same oxygen"] }], dot: true },
    { box: "judgment", b: "Most urgent explanation: **low oxygen to the brain, with developing sepsis**." }],
    n: `The fever and flushed skin show an ongoing inflammatory response. They do not by themselves show failing compensation.

A respiratory rate of 25 or more scores the maximum 3 points on NEWS2. A total of 15 is far above the emergency threshold of 7.

From chapter questions 4, 5 and 6. When new confusion appears over a few hours together with abnormal vital signs, look for low oxygen, poor perfusion, sepsis and low glucose, and escalate.

The respiratory rate of 28 is the most sensitive early sign. Blood pressure was 138/76, and SpO2 was 95%.` });
  S({ dark: true, k: "Mr. Peters · Take action", t: "Stay, support breathing, and bring help to the bedside", max: 24, body: [
    { steps: ["**Stay with him.** Do not leave to find the RN.", "**Raise the head of the bed;** put the cannula back on.", "**Call for the RN.**", "**Priya, the RN,** increases oxygen under a medical directive and calls the rapid response team."] },
    { box: "safety", h: "When to escalate", b: "Your agency's threshold is reached, **or you are worried**." }],
    n: `Breathing and safety come first. Charting comes after he is safe and help is called. Acetaminophen for the fever can also wait.

A nurse's worry is a valid reason to escalate, even when the numbers look acceptable. Most hospitals let any staff member, and often clients and families, call the rapid response team directly.

Failure to rescue is when a team does not recognize or respond to a complication in time, and the client dies or is seriously harmed. Early warning scores and rapid response teams exist to prevent it.

New orders: blood cultures from two sites, serum lactate, complete blood count, electrolytes and creatinine; 500 mL of Ringer's lactate [balanced isotonic crystalloid] IV over 30 minutes; oxygen to keep SpO2 at 92% or higher; hold ramipril and metformin; continue both antibiotics.

Escalate when the score reaches your agency's threshold, a vital sign is severely abnormal, consciousness changes, treatment is not working, or you are worried.

Mr. Peters is reassigned from Jordan to Priya (chapter question 10): he is unstable and could worsen quickly, and the RN's greater depth and breadth of knowledge fits these needs. It is not a sanction. Jordan saw the change, acted and consulted promptly.` });

  d.part("Patient safety");
  S({ k: "1.5 Patient safety", t: "Hospital care itself can cause harm", split: .42, max: 22, left: [{ stat: "1 in 17", b: "hospital stays in Canada involved at least one harmful event in 2024 to 2025." }, { box: "key", b: "Nurses are often the last line of defence." }],
    right: [{ fig: "gown_o2" }, { p: "Delirium, bleeding, pressure injuries, falls, infections, complications of procedures" }], src: "Source: Canadian Institute for Health Information (2025).",
    n: `Hospital harm is unintended harm during an acute care stay that could potentially be prevented with evidence-informed practices.

Ask: which of the harms on this list could happen to Mr. Peters tonight? (Nearly all of them. He is confused, has an IV and is trying to stand.)

That is about 153,000 of 2.6 million stays. Clients who were harmed stayed almost five times longer. You give medications, move clients and notice changes.` });
  S({ k: "1.5 Thinking in systems", t: "Harm happens when the holes line up", split: .55, max: 22, left: [{ fig: "f3" }], right: [
    { cards: [{ h: "Active failures", b: ["Unsafe acts at the bedside"] }, { h: "Latent conditions", b: ["Weaknesses built in: short staffing, look-alike packaging"] }], cols: 1 },
    { box: "key", h: "Just culture", b: "Honest errors help us fix the system. Reckless behaviour is still held to account." }], src: "Source: Reason (2000).",
    n: `Each slice is a defence: policies, technology, double checks, staff. Every slice has holes.

Example from chapter question 30: a client gets the wrong insulin. The nurse had eight clients, two similar pens were stored side by side, and the labels used small print. Ask: which of these are latent conditions? (All three.) What would you change?

The people closest to the client often see the holes first, so safe organizations want staff to report errors and near misses without fear.

The person approach asks for blame, retraining or discipline. The system approach asks why the system let the error reach the client.` });
  S({ k: "1.5 Client identification", t: "At least two identifiers, stated by the client", split: .5, max: 22, left: [{ steps: ["Ask the client to **state** their name and date of birth", "**Compare** with the wristband and the order", "**Scan** the barcode"] }, { box: "safety", b: "“Are you Anita Desjardins?” invites a yes from the wrong client." }], right: [{ fig: "f4" }], src: "Source: Health Standards Organization (2024). Client identification is a Required Organizational Practice.",
    n: `Other person-specific identifiers include a health card number. Use a name-alert flag if your unit allows it.

Required Organizational Practices are evidence-informed practices that accredited organizations must have in place. They also cover medication reconciliation, high-alert medications, infusion pump safety, hand hygiene, falls and pressure injuries.

Practise in pairs: one of you is the client. Ask the question without giving away the answer.

Ask for the full name. Compare with the order or medication record. Scan before medications, blood products and specimen collection. A confused or hard-of-hearing client may say yes to a name read aloud, and Anita Desrosiers is next door. A room or bed number is never an identifier.` });
  S({ k: "1.5 High-alert medications", t: "Know when to hold, and when to call", max: 18, min: 14, big: true, body: [
    { table: [["Medication [class]", "Watch", "Hold and escalate", "Caution"], ["Heparin, IV [anticoagulant]", "aPTT or anti-Xa, platelets, bleeding", "Report bleeding, aPTT outside target or a large platelet drop", "Independent double check"], ["Insulin [antidiabetic hormone]", "Glucose, meals, potassium with IV insulin", "Follow the order if not eating or fasting", "Write “units” in full"], ["Hydromorphone [opioid agonist]", "**Sedation,** breathing, pain", "Hold if very sedated, or breathing slow or shallow; notify", "Not morphine: do not mix up"], ["Potassium chloride, IV", "Potassium, IV site, rhythm when ordered", "**Stop** and report site pain, chest discomfort or palpitations", "Premixed only; never IV push"]], w: [2.7, 2.9, 4, 2.7], less: 0 },
    { box: "safety", b: "On opioids and oxygen, SpO₂ can look normal. **Check sedation, and count the breaths.**" }], src: "From Table 1.9 of the chapter, which also covers chemotherapy.",
    n: `High-alert medications are drugs whose errors cause more serious harm than errors with other drugs.

In an independent double check, a second practitioner verifies the medication, dose, calculation and pump settings, working independently of the first. Two people looking at the same screen together is not independent.

Heparin: use the weight-based nomogram and a smart pump with a drug library. The double check covers concentration, weight, dose and pump programming. A large platelet drop suggests possible heparin-induced thrombocytopenia, which causes new clots, not bleeding. It is usually a fall of more than 30% that begins 5 to 10 days after heparin is started.

Insulin: watch for sweating, tremor, confusion and seizures. It also lowers potassium. Never store insulin vials beside heparin vials.

Potassium chloride: rapid or concentrated infusion can cause fatal dysrhythmias.

Chemotherapy: chemotherapy-competent nurses only. Stop and follow the extravasation protocol for pain, swelling or redness at the site.

Naloxone is an opioid antagonist.

If you have time, do chapter question 20 on the board: heparin 18 units/kg/h, 82 kg, 25,000 units in 500 mL. The answer is 30 mL/h.

The missing details: heparin, double check at the start and with every rate change. Insulin: follow the order and protocol, treat hypoglycemia per protocol, and use insulin syringes or pens only. Hydromorphone: naloxone under an order or directive if needed; avoid high-concentration products on general units. Potassium chloride: follow the maximum rate set by policy. Sedation usually comes before slow breathing.

ISMP Canada keeps a Do Not Use list of dangerous abbreviations, symbols and dose designations: write "units", not "U"; write "at", not "@"; write drug names in full.` });
  S({ k: "1.5 Reporting and disclosure", t: "Report all three. Always disclose harm", max: 22, body: [
    { table: [["Type of incident", "What happened", "Report?", "Disclose?"], ["Harmful incident", "Reached the client; harm", "Yes", "Always"], ["No-harm incident", "Reached the client; no detectable harm", "Yes", "Generally yes"], ["Near miss", "Did not reach the client", "Yes", "Generally no, unless a safety risk continues"]], w: [2.8, 4, 1.4, 3.6], less: 0 },
    { box: "ask", b: "The barcode system warns you that this heparin bag is for the client next door. What now?" }], src: "Source: Disclosure Working Group (2011).",
    n: `Answer (chapter question 24): this is a near miss. Report it, so the system can be improved. Disclosure is generally not needed unless an ongoing safety risk remains. Do not look for a pharmacy worker to blame.

A report states facts, not blame. Disclosure is a formal, open discussion with the client and family. The most responsible provider usually leads it, and nurses take part. Saying sorry is part of disclosure: under Ontario's Apology Act, 2009, an apology is not an admission of fault or liability. Under Vanessa's Law, hospitals must also report serious adverse drug reactions and medical device incidents to Health Canada within 30 days of documenting them.

Reports and audits drive quality improvement, often with Plan-Do-Study-Act cycles.

If you are involved in an incident: make the client safe, notify the charge nurse and the prescriber, document the facts in the health record, and complete an incident report.` });
  S({ k: "1.5 Documentation and privacy", t: "Chart the facts, and open only your own clients' records", max: 24, body: [
    { cards: [{ h: "Good documentation", b: ["Timely, accurate, objective, complete", "**Never** before care happens, or under another login"] }, { h: "Privacy: PHIPA, 2004", b: ["**Circle of care:** implied consent", "**Anyone else:** express consent, unless the law allows"] }], dot: true },
    { box: "safety", h: "Snooping", b: "Opening any other record is a breach, even out of curiosity." }], src: "Sources: Information and Privacy Commissioner of Ontario (n.d., 2005); Personal Health Information Protection Act (2004).",
    n: `Ask: your neighbour was admitted to another unit, and their family asks you how they are doing. What do you do? (You do not open the chart, and you do not share anything.)

Electronic health records support safety through barcode scanning and allergy alerts. They also create hazards: alert fatigue, copy-and-paste errors and choosing the wrong client from a list.

Chart what you found, what you did, how the client responded, when you notified a prescriber, and what was decided.

Implied consent covers sharing what that care needs. Anyone else means, for example, an employer or a caller. Under a lockbox, a client may withhold all or part of the record. Report any breach to your manager or privacy office at once. Wilful misuse is an offence, with fines of up to $200,000.` });

  d.part("Infection prevention");
  S({ k: "1.6 The chain of infection", t: "Break any one link, and transmission stops", split: .5, max: 22, left: [{ fig: "f5" }], right: [
    { cards: [{ h: "How nurses break it", c: "accent5", b: ["**Clean** your hands and equipment", "**Remove** catheters when no longer needed", "**Protect** the host: vaccination and nutrition"] }], dot: true },
    { p: "**7.9%** of hospital clients had a health care–associated infection on a survey day in 2017." }], src: "Source: Mitchell et al. (2019).",
    n: `The six links: infectious agent, reservoir, portal of exit, mode of transmission, portal of entry, susceptible host.

Medical-surgical clients are often highly susceptible: they are older, have chronic disease, have surgical wounds and have devices that bypass natural barriers.

Ask: name each link for Mr. Peters if he has a respiratory virus. Which link is easiest for you to break?

The survey covered Canadian acute care hospitals. More than a third of the infections were linked to a device.` });
  S({ k: "1.6 Hand hygiene", t: "The 4 Moments for Hand Hygiene", split: .5, max: 22, left: [{ steps: ["**Before** contact with the client or their environment", "**Before** an aseptic procedure", "**After** body fluid exposure risk", "**After** contact, when leaving"] }, { box: "key", b: "Gloves are not a substitute." }], right: [{ fig: "f6" }], src: "Sources: Public Health Ontario (n.d.); PIDAC (2012).",
    n: `Hand hygiene is the single most important practice for preventing the spread of infection.

Cover the palms, backs of the hands, between the fingers, the thumbs and the fingertips. The poster on the right shows the positions. Do it together now if you have hand rub in the room, and time it.

Take off rings and watches before care, because they trap organisms.

Moments 1 and 2 protect the client. Moments 3 and 4 protect you and the environment.

Aseptic procedures include a dressing change, oral care or an IV medication. After body fluid exposure risk includes after removing gloves. Use hand rub, and rub until dry. Use soap and water if hands are visibly soiled. After caring for a client with C. difficile, wash with soap and water at a staff hand washing sink if one is immediately available, not at the client's sink; if not, use hand rub. Rub or lather for at least 15 seconds. No artificial nails or nail enhancements.` });
  d.q(32, { k: "1.6 Check your understanding", t: "Which action is correct?", order: "BCAD", why: [["C", "Accessing an IV line is an aseptic procedure: Moment 2. The bed rails and pillow may have contaminated the hands"], ["Not A", "That was Moment 1. The hands have since touched the client's environment"], ["Not B", "Contaminated hands can contaminate the gloves"], ["Not D", "The port must also be disinfected, but that does not clean the nurse's hands"]],
    n: " Ask for a show of hands before you move on.",
    na: "Ask: how many times would you clean your hands in this one short visit? Walk through it: entering, before the flush, leaving." });
  S({ k: "1.6 Routine practices", t: "What will you wear? Decide before every interaction", split: .55, left: [
    { p: "A **point-of-care risk assessment** is a quick judgment about the task, the client and the environment." },
    { table: [["Task", "Protection"], ["Blood pressure on intact skin", "Clean hands"], ["Emptying a urinary drainage bag", "Gloves, and possibly eye protection"], ["Suctioning a coughing client", "Gloves, gown, mask and eye protection"]], w: [3, 3.4] },
    { box: "safety", b: "Touching the contaminated front of PPE can move organisms to your own hands and face. Clean your hands during and after removal." }], right: [{ fig: "f7" }], src: "Source: PIDAC (2012).",
    n: `Routine practices are used with every client, every time, because any client may carry an organism without signs of infection.

Read each task aloud and let students answer before you point to the table.

Put PPE on in an order that keeps the cleanest items clean. Take it off in an order that keeps you from contaminating yourself. Putting on: hand hygiene, gown, mask or N95 respirator, eye protection, gloves. Taking off: gloves, gown, hand hygiene, eye protection, mask or N95 respirator, hand hygiene.

The nurse in the photograph wears a sleeveless apron. That does not meet contact precautions in Ontario, which call for a long-sleeved gown.` });
  S({ k: "1.6 Additional precautions", t: "Then add precautions by route", max: 22, body: [
    { table: [["Route", "Used for", "Add"], ["Contact", "Antibiotic-resistant organisms, C. difficile", "Gloves and gown; dedicated equipment"], ["Droplet", "Pertussis, mumps, meningococcal disease", "Mask and eye protection within two metres"], ["Airborne", "Tuberculosis, measles, varicella", "Fit-tested N95 and a negative-pressure room"]], w: [1.7, 4.4, 5.4], less: 0 },
    { box: "ask", b: "Mr. Peters has a respiratory virus swab pending. Which precautions will you use, and why?" }], src: "Source: PIDAC (2012).",
    n: `Answer: droplet and contact precautions together, until the result is known. Many respiratory infections, such as influenza, call for both. A sign on the door tells everyone what to wear.

Contact precautions also need extra cleaning. For droplet precautions, use a single room where possible. Begin as soon as an infection is suspected, not after the laboratory confirms it. Stop when agency criteria are met, because unnecessary isolation reduces contact with staff and family.

During an aerosol-generating medical procedure, such as intubation, open suctioning or non-invasive ventilation, staff within two metres wear at least a mask, eye protection, a gown and gloves. A fit-tested N95 respirator may replace the mask after a point-of-care risk assessment, and agencies may require one.` });

  d.part("Working together");
  S({ dark: true, k: "1.7 Communicating a change: SBAR", t: "Priya calls the most responsible provider at 0310", max: 17, min: 14, big: true, body: [
    { table: [["SBAR", "What she says"], ["Situation", "“… His NEWS2 score has gone from 3 on admission to 15, and he is newly confused. I've called the rapid response team under our policy.”"], ["Background", "“He was admitted yesterday with right lower lobe pneumonia. He is on ceftriaxone and azithromycin, with oxygen at 2 L/min by nasal cannula. …”"], ["Assessment", "“… I think he is developing sepsis and worsening hypoxemia.”"], ["Recommendation", "“… I need you to come and see him now. …”"]], w: [2.2, 9], less: 0 },
    { box: "key", b: "The **R** matters most. End with a clear request, then **read back** any order." }],
    n: `Read it aloud, or ask a student to. It takes about 40 seconds.

Prepare before you call: assess the client, and have the chart, current vital signs, medication record and recent results at hand. Saying only "I just wanted to let you know" leaves the listener to guess.

Close the loop: read back the orders, document the call, the time and the plan, and agree on when the client will be reassessed. If an order seems unsafe, question it before it is carried out.

Drug classes: ceftriaxone [third-generation cephalosporin], azithromycin [macrolide antibiotic].

Then have pairs write their own SBAR for a client they cared for in clinical, with no names, and say it aloud.

The full call, to read aloud:

S: "This is Priya, the RN on 4 West. I'm calling about Harold Peters, 81, in room 412. His NEWS2 score has gone from 3 on admission to 15, and he is newly confused. I've called the rapid response team under our policy."

B: "He was admitted yesterday with right lower lobe pneumonia. He is on ceftriaxone and azithromycin, with oxygen at 2 L/min by nasal cannula. His history includes hypertension and type 2 diabetes. He has no known allergies."

A: "Respiratory rate 28, SpO₂ 89% on 2 litres, heart rate 118, blood pressure 102/60, temperature 38.9 °C. He was oriented at 2200 and now doesn't know where he is. Crackles in the right base are louder. I think he is developing sepsis and worsening hypoxemia."

R: "I've sat him up and increased his oxygen under our medical directive. I need you to come and see him now. Can we draw blood cultures, a lactate, a complete blood count, electrolytes and creatinine, and would you like a fluid bolus started? I'm also asking whether he should be assessed for transfer to a higher level of care."` });
  S({ k: "1.7 Transitions and discharge", t: "Discharge planning starts on admission", split: .6, max: 22, left: [
    { box: "teach", h: "A red-flag plan, in plain language", b: ["**Call 911:** severe trouble breathing, chest pain, fainting, hard to wake", "**Emergency today:** more short of breath, fever comes back", "**Call your provider:** not improving, or questions about medicines"] },
    { p: "**Teach-back:** ask the client to explain it to you." }], right: [{ fig: "teach" }], src: "On medication reconciliation: Health Standards Organization (2024).",
    n: `On day 1, learn where the client lives, who supports them, how they managed before, and what might stop them going home.

Medication example (chapter question 34): ramipril was held in hospital for low blood pressure, and the discharge prescription does not mention it. Clarify with the prescriber before the client leaves.

Alternate level of care (ALC) clients, most of them older adults, are at risk of deconditioning, delirium and falls while they wait. Active nursing care and mobility continue.

Teach-back line to practise: "So that I know I explained it well, can you tell me what you would do if your breathing got worse tonight?"

Medication reconciliation: build the home list, the best possible medication history (BPMH), from the client or family and at least one other reliable source. Compare it with the orders at admission, transfer and discharge, and resolve differences with the prescriber.

The full red-flag plan. Call 911: severe trouble breathing, chest pain, fainting, or confused and hard to wake. Emergency department today: more short of breath, fever comes back, cannot keep fluids down. Call your provider: not improving, new pain, warmth, swelling, redness or another change in colour at a wound or IV site, questions about medicines.

Teach-back: if the client cannot explain or show you what to do, teach it again more clearly.

The team: pharmacist, physiotherapist and occupational therapist, respiratory therapist, social worker or care coordinator, Indigenous patient navigator, spiritual care, and always the client and family. Ask: which three does Mr. Peters need before he goes home?` });
  S({ dark: true, k: "Mr. Peters · Evaluate", t: "Is it working?", max: 22, body: [
    { table: [["Finding", "0300", "0400", "0500"], ["Respiratory rate", "28", "25", "**22**"], ["SpO₂", "89% on 2 L/min", "92% on 4 L/min", "94% on 4 L/min"], ["Heart rate", "118", "110", "102"], ["Blood pressure", "102/60", "110/64", "118/68"], ["Temperature", "38.9 °C", "38.6 °C", "38.1 °C"]], w: [2.6, 3, 3, 3], less: 0 },
    { box: "ask", b: "Which finding is the best evidence that he is responding to treatment?" }],
    n: `Answer (chapter question 9): the respiratory rate, which falls at each reading. The SpO2 of 94% now needs twice the oxygen, so it is weaker evidence. 50 mL of urine in two hours is still low.

Discharge teaching (chapter question 11): if he says "Once I'm home I'll go back to taking my metformin pills the way I always have", he needs more teaching. Use his medication list, and check with teach-back.

He goes home on oral amoxicillin-clavulanate [aminopenicillin with beta-lactamase inhibitor], with home care nursing visits.

At 0500 he is better, not finished: oriented to person and place, but not time. His NEWS2 score has gone from 15 to 13 to 10, still above 7, so continuous monitoring goes on. Only 50 mL of urine since 0300. At 0700 his creatinine is 118 µmol/L (50 to 110, HIGH).

Day 5, going home tomorrow: SpO₂ 95% on room air, walking with his cane. Ramipril is restarted. Metformin stays on hold until his creatinine is rechecked.` });
  S({ k: "Going deeper · RN required, PN optional", t: "Why the heart rate rises first", max: 22, body: [
    { table: [["Measure", "Healthy adult", "Pneumonia and anemia"], ["Hemoglobin", "140 g/L", "100 g/L"], ["SaO₂", "0.97", "0.88"], ["Arterial oxygen content", "About 182 mL/L", "About 118 mL/L"], ["Cardiac output needed", "5 L/min", "**About 7.7 L/min**"]], w: [4.4, 3.4, 3.6], c: "accent6", less: 0 },
    { box: "deeper", b: "**Tachycardia is the body defending oxygen delivery.** A falling blood pressure means that compensation is failing." }],
    n: `RN content. PN classes may skip this slide.

Arterial oxygen content (mL/L) is about 1.34 x hemoglobin (g/L) x SaO2. Oxygen delivery (mL/min) is cardiac output (L/min) x arterial oxygen content (mL/L).

Work the first column on the board: 1.34 x 140 x 0.97 is about 182 mL/L, and 182 x 5 is about 910 mL/min. Then ask students to work out the second column.

Oxygen delivery is cardiac output times arterial oxygen content. Almost all of that oxygen is carried on hemoglobin. The last row is the cardiac output needed to deliver 910 mL/min. Stroke volume can rise only so much, so most of the increase comes from heart rate.` });
  d.part("Wrap-up");
  d.takeaways(`These seven points are word for word from the chapter summary.

Closing activity, two minutes: each student writes down the one that a new graduate is most likely to forget on a busy night shift, and one thing they will do so that they don't. Hear three or four.

For next time: read Chapter 1, and do Case 1, Case 2 and the practice questions online. Chapter 2 is on equity, cultural safety and Indigenous health.`);
  d.closing(["Canada Health Act, R.S.C. 1985, c. C-6.", "Canadian Institute for Health Information. (2024). Improving patient safety and quality of care: Applying an equity lens to hospital harm.", "Canadian Institute for Health Information. (2025). Patient harm in Canadian hospitals? It does happen.", "College of Nurses of Ontario. (n.d.-c). Risking fatigue by working long hours [Practice support FAQ].", "College of Nurses of Ontario. (2026b). Scope of practice [Practice standard] (Pub. No. 49041).", "College of Nurses of Ontario. (2026a). Code of conduct [Practice standard] (Pub. No. 49040).", "Council of the Atikamekw of Manawan & Council de la Nation Atikamekw. (2020). Joyce's Principle [Brief].", "Dickison, P., Haerling, K. A., & Lasater, K. (2019). Integrating the National Council of State Boards of Nursing Clinical Judgment Model into nursing educational frameworks. Journal of Nursing Education, 58(2), 72–78.", "Disclosure Working Group. (2011). Canadian disclosure guidelines: Being open with patients and families. Canadian Patient Safety Institute.", "Health Standards Organization. (2024). Required organizational practices: 2024 handbook (Qmentum Global). Accreditation Canada.", "Indigenous Services Canada. (n.d.-a). Working as a nurse in a remote or isolated community.", "Indigenous Services Canada. (n.d.-b). Government of Canada actions to address anti-Indigenous racism in health systems.", "Information and Privacy Commissioner of Ontario. (n.d.). Consent and your personal health information.", "Information and Privacy Commissioner of Ontario. (2005). Lock-box fact sheet (Fact Sheet No. 8).", "Mitchell, R., Taylor, G., Rudnick, W., et al. (2019). Trends in health care–associated infections in acute care hospitals in Canada. CMAJ, 191(36), E981–E988.", "Personal Health Information Protection Act, 2004, S.O. 2004, c. 3, Sched. A.", "Provincial Infectious Diseases Advisory Committee (PIDAC). (2012). Routine practices and additional precautions in all health care settings (3rd ed.). Public Health Ontario.", "Public Health Ontario. (n.d.). Your 4 moments for hand hygiene [Poster series]. Just Clean Your Hands.", "Reason, J. (2000). Human error: Models and management. BMJ, 320(7237), 768–770.", "Royal College of Physicians. (2017). National Early Warning Score (NEWS) 2 [Updated report of a working party].", "Statistics Canada. (2025, September 24). Canada's population estimates: Age and gender, July 1, 2025. The Daily."],
    "These are the sources named on the slides, in APA 7th style. The full reference list, with links, is on the References page of the chapter at opensourcenursing.ca.", "Every picture is shown whole, under the open licence listed here. Keep these credits if you copy a slide into another presentation.");
};
