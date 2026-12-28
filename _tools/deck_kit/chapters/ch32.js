// Chapter 32. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch32_.*\.pptx$/.test(f));
exports.caps = {
  f3: "Coup and contrecoup injury.",
  f4: "Signs of a basilar skull fracture.",
  f5: "Where the blood collects.",
  f7: "Brain herniation from an expanding mass.",
  f9: "Paraplegia, hemiplegia and tetraplegia.",
  f11: "Intact and damaged myelin.",
  f12: "The substantia nigra without and with Parkinson disease.",
  f14: "The neuromuscular junction in myasthenia gravis.",
  f16: "A healthy brain and a brain with severe Alzheimer disease." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f16", topics: ["Traumatic brain injury", "Spinal cord injury", "Multiple sclerosis, Parkinson disease, myasthenia gravis", "ALS, Huntington disease, Alzheimer disease and seizures"],
    n: `Welcome to Chapter 32. It builds on Chapter 30, the neurologic assessment and raised intracranial pressure, and Chapter 31, stroke.

The picture shows a healthy brain on the left and a brain with severe Alzheimer disease on the right, with a shrunken cortex and hippocampus and enlarged ventricles.

The chapter has two groups of conditions with one nursing logic, and ends with seizures. In trauma, we prevent the second injury. In chronic disease, we preserve function, give medications on time, prevent crises and support the person and family.

We follow Margaret Chen, 72, who fell down four stairs, and Liam Bouchard, 19, who dove into shallow water.

Timing for two hours: brain injury, about 40 minutes; spinal cord injury, about 35; chronic diseases, about 30; seizures and wrap-up, about 15.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Explain how a first injury leads to a **second injury**", "Tell apart the **brain bleeds,** and escalate rising pressure", "Use the **level of a cord injury** to predict its risks", "Respond at once to **autonomic dysreflexia**", "Link six **chronic diseases** to their medications and priorities", "Decide when to **consult or transfer,** and plan equitable care"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things. The six chronic diseases are multiple sclerosis, Parkinson disease, myasthenia gravis, ALS, Huntington disease and Alzheimer disease.

Going Deeper content is required for RN students and optional for PN students. Advanced content goes beyond entry level, mostly into critical care; PN students are not expected to learn it.` });
  S({ dark: true, k: "Margaret Chen · Case 1, emergency department", t: "“Out for maybe a minute”", max: 21, body: [
    { cards: [{ h: "What happened", c: "accent2", b: ["Fell down **four stairs,** struck the back of her head", "**Vomited once** in the car", "Takes **apixaban** [direct oral anticoagulant (factor Xa inhibitor)]"] }, { h: "Now", c: "accent5", b: ["**GCS 15.** Pupils 3 mm, equal, brisk. Moves all limbs equally", "BP **158/84,** heart rate **88,** irregular", "CT: **6 mm subdural hematoma,** no midline shift"] }], dot: true },
    { box: "ask", b: "She is alert and talking. Which one fact worries you most, and why?" }],
    n: `Mrs. Chen is 72, a retired teacher, and "sharp as a tack". She has atrial fibrillation and hypertension, and also takes ramipril [ACE inhibitor]. Headache 6 out of 10, a 4 cm scalp laceration, INR 1.3 (high), platelets normal.

Plan: admission to the surgical unit, neurological checks every hour, a repeat CT in 6 hours, and apixaban held.

Answer (chapter question 1): her use of apixaban. Anticoagulation lets a small bleed keep expanding over hours, so an alert older adult can deteriorate later. Record the time of the last dose and ask about reversal as soon as the bleed is found.` });

  d.part("Traumatic brain injury");
  S({ k: "Introduction", t: "Stable for hours, then worse within minutes", max: 22, body: [
    { cards: [{ h: "The fixed box", c: "accent3", b: ["Brain about **80%,** blood **10%,** cerebrospinal fluid **10%**", "One goes up, another must go down, or **pressure rises**"] }, { h: "When the buffers run out", c: "accent2", b: ["Even a **small added volume** causes a **large jump** in pressure", "Injured brain: **blood flow follows the blood pressure**"] }], dot: true },
    { box: "key", h: "The nurse's target is the second injury", b: "**Low blood pressure, low oxygen, swelling, fever, high or low glucose, seizures.**" }], src: "From the introduction to the chapter and section 32.1.",
    n: `This is the Monro-Kellie relationship. Early on, the brain compensates by pushing cerebrospinal fluid into the spinal canal and squeezing venous blood out.

Cerebral perfusion pressure, CPP, is mean arterial pressure minus intracranial pressure. Injured brain loses autoregulation: low pressure starves the tissue, and high pressure floods it and worsens swelling.

A high PaCO₂ widens the cerebral vessels and raises the pressure; a low PaCO₂ narrows them and can cause ischemia. Each 1 °C rise in temperature increases the brain's demand for oxygen, so fever is treated quickly after brain injury.` });
  S({ k: "32.1 Traumatic brain injury", t: "Grade it with the best score after resuscitation", split: .6, max: 20, left: [
    { table: [["Severity", "Glasgow Coma Scale"], ["**Mild** (often called concussion)", "**13 to 15**"], ["**Moderate**", "**9 to 12**"], ["**Severe**", "**3 to 8**"]], w: [4.4, 3], less: 0 },
    { box: "safety", b: "**8 or less:** the usual point at which a client **can no longer protect their own airway**." },
    { box: "canada", b: "Studies report **more than twice** the rate of traumatic brain and spinal cord injury in **Indigenous populations,** a gap rooted in colonial policy and unequal access to care." }], right: [{ fig: "f3" }], src: "Source: Salaheen et al. (2021), for rates. Other points from section 32.1.",
    n: `In the picture, the brain strikes the skull at the point of impact, the coup injury, and then rebounds against the opposite side, the contrecoup injury.

Falls and sport and recreation are among the most common causes in Canada (Public Health Agency of Canada, 2020), so fall prevention is also brain injury prevention.

Concussion disturbs how the brain works, so the CT is usually normal. Loss of consciousness is not needed for the diagnosis. Diffuse axonal injury is the severe end: the client is usually deeply unconscious from the moment of injury, yet the first CT may look nearly normal. Contusions often enlarge over the first 24 to 72 hours.

Because the drivers are structural, avoid framing that blames individuals. Ask how the client and family want to be involved, and plan discharge with the client's home community (Salaheen et al., 2021; Zeiler & Zeiler, 2017).

Children: an injury that does not match the history, or bruising in an infant who cannot yet move about, raises concern for abusive head trauma. You have a legal duty to report it to child protection services.` });
  S({ k: "32.1 Bleeding inside the skull", t: "Where the blood sits tells you what to expect", split: .64, max: 19, big: true, left: [
    { table: [["Bleed", "Typical course"], ["**1. Epidural,** usually arterial", "**Brief loss of consciousness, then lucid,** then **rapid decline**"], ["**2. Subdural,** usually venous", "**Acute,** within 72 hours. **Chronic:** weeks later, subtle **confusion, headache, falls**"], ["**3. Subarachnoid,** traumatic", "**Headache, stiff neck,** light hurts. Can cause hydrocephalus"], ["**4. Intracerebral**", "Deficits match the location. **May expand over the first day**"]], w: [3.2, 5], less: 0 },
    { box: "safety", b: "A “minor” fall **weeks earlier** matters. **Report new confusion; do not blame age.**" }], right: [{ fig: "f5" }], src: "From Table 32.2 of the chapter.",
    n: `The numbers in the picture match the rows in the table.

Epidural: classically the middle meningeal artery under a temporal bone fracture. The lucid interval lasts minutes to hours. It is a neurosurgical emergency. An alert client with a skull fracture still needs frequent neurological checks; escalate any drop in GCS immediately.

Chronic subdural is seen especially in older adults on anticoagulants or who use alcohol. Brain shrinkage stretches the bridging veins. Ask every older adult who has fallen whether they hit their head and what blood thinners they take, and compare their thinking now with the family's description of their baseline.

Intracerebral: expansion is most likely early and in clients on anticoagulants; discuss reversal with the prescriber as a priority.` });
  S({ k: "32.1 Basilar skull fracture", t: "Clear fluid from the nose: let it drain", split: .58, max: 21, left: [
    { ul: ["**Raccoon eyes:** bruising around the eyes", "**Battle's sign:** bruising behind the ear", "**Clear fluid** from the nose or ear; blood behind the eardrum", "Signs **often take hours** to appear; in darker skin, look for **swelling and tenderness**"] },
    { box: "safety", b: "**No nasal suctioning. No nasogastric tube. No packing. No nose-blowing.** Sterile gauze under the nose, and **report it**." }], right: [{ fig: "f4" }], src: "From section 32.1 and Table 32.3.",
    n: `The fracture can tear the dura and let cerebrospinal fluid leak, with a risk of meningitis: monitor temperature and watch for signs of meningitis.

A nasal tube can pass through the fracture into the skull. If a gastric tube is needed, the oral route is used instead.

In the picture, the blue shading marks the bruising and the orange arrows show the fluid draining.

Before this slide, ask chapter question 9.` });
  S({ k: "32.2 Who needs a CT scan?", t: "The Canadian CT Head Rule", max: 20, big: true, body: [
    { p: "For **alert adults with a minor head injury:** GCS 13 to 15 **with** loss of consciousness, memory loss or disorientation." },
    { cards: [{ h: "High risk: any one means CT", c: "accent2", b: ["**GCS below 15** two hours after injury", "Suspected **open or depressed** fracture", "Any sign of a **basilar fracture**", "**Vomiting** two or more times", "**Age 65 or older**"] }, { h: "Medium risk", c: "accent4", b: ["**No memory of 30 minutes or more** before the impact", "**Dangerous mechanism:** struck by a vehicle, or a fall from more than about **1 metre or five stairs**"] }], dot: true },
    { box: "safety", b: "**On an anticoagulant? Follow local protocol,** which usually means a CT **even when they look well**." }], src: "Source: Stiell et al. (2001a).",
    n: `The rule was not designed for clients taking warfarin [vitamin K antagonist anticoagulant] or with a bleeding disorder.

Ask about the mechanism, loss of consciousness, memory loss, seizure, headache, vomiting, blood thinners and alcohol. Keep the neck immobilized until it is cleared, because brain and cervical spine injuries often occur together.

A client with a falling GCS travels to CT with a nurse who can manage the airway. Never wait for the scheduled scan if the examination worsens.

"They're just drunk" is a trap. Blame a low GCS on alcohol only after injury has been excluded, and reassess as the client sobers.` });
  S({ k: "32.2 Preventing the second injury", t: "Nursing care that protects the brain", split: .6, max: 21, left: [
    { ul: ["**Airway first.** Prevent low oxygen; PaCO₂ in the ordered range", "**Blood pressure** at or above the target", "**Head of bed 30 degrees,** head and neck midline", "**Normal temperature.** Glucose per protocol", "Cluster care. **Prevent straining**", "**Avoid hypotonic fluids,** such as dextrose 5% in water"] }], right: [
    { table: [["Age", "Systolic at least"], ["15 to 49", "**110 mmHg**"], ["50 to 69", "**100 mmHg**"], ["70 and older", "**110 mmHg**"]], w: [2, 3], less: 0 },
    { box: "safety", b: "Check that a **finger fits under the collar**. A tight one can raise the pressure." }], src: "Source: Carney et al. (2017), for blood pressure in severe injury: targets that “may be considered”. Other points from section 32.2.",
    n: `Priorities in ranked order: airway and breathing; circulation and brain perfusion; neurological checks, often hourly, each compared with the last; pressure control and brain demand; preventing complications; family support and early rehabilitation.

Collars and breathing-tube ties must not press on the jugular veins. If the spine is not yet cleared, use reverse Trendelenburg and keep time flat short. The usual fluid is isotonic sodium chloride 0.9% [isotonic crystalloid].

An anticonvulsant may be ordered for 7 days or less to reduce early seizures; it does not prevent late ones. When one is used, levetiracetam [anticonvulsant] is suggested over phenytoin [hydantoin anticonvulsant] (Frontera et al., 2024).

For mild to moderate injury with bleeding on CT, tranexamic acid [antifibrinolytic] given within 3 hours may reduce deaths from head injury. The benefit was seen in a subgroup of one large trial, so its use follows local protocol (CRASH-3 Trial Collaborators, 2019). Document the time of injury precisely.

Report a serum sodium below 135, PaO₂ below 80, or PaCO₂ outside 35 to 45 unless a different target is ordered.` });
  S({ k: "Going deeper · RN required, PN optional", t: "Same pressure in the skull, less blood to the brain", max: 21, body: [
    { table: [["", "Before", "After more sedation"], ["Blood pressure", "132/66", "**104/56**"], ["Mean arterial pressure", "88", "**72**"], ["Intracranial pressure", "26", "26"], ["**Cerebral perfusion pressure**", "88 − 26 = **62**", "72 − 26 = **46**"]], w: [5, 3.6, 3.8], less: 0 },
    { box: "deeper", b: "**Target 60 to 70 mmHg.** The brain is now underperfused, although the pressure in the skull has not changed. **Report the perfusion pressure, not just the ICP.**" }], src: "From the Going Deeper box in section 32.2. Target: Carney et al. (2017).",
    n: `All values are in mmHg. Mean arterial pressure is estimated as systolic plus two times diastolic, divided by 3. An ICP above 22 mmHg is the treatment threshold (Carney et al., 2017), so 26 is already too high.

A drop in blood pressure after sedation, a position change or mannitol is never "just" a blood pressure problem in a brain-injured client. Prescribers may order fluids or norepinephrine [alpha- and beta-1-adrenergic agonist vasopressor].

An external ventricular drain measures the pressure and drains fluid. Clients with one are cared for by RNs, usually in critical care. Any nurse who sees a sudden stop or change in drainage, cloudy or bloody fluid, or a falling level of consciousness reports it at once.

Advanced, optional for PN students: the chapter covers ventilation, osmotic therapy and drain levelling. Then try chapter question 10 (RN).` });
  S({ k: "32.2 Red flags and escalation", t: "Act long before Cushing's triad", split: .62, max: 20, left: [
    { box: "safety", h: "Notify the provider urgently; rapid response or code by criteria", b: ["**Any drop in GCS,** above all 2 or more", "**New unequal, dilated or non-reactive pupil**", "**New weakness or posturing. Seizure**", "**Cushing's triad**", "**SpO₂ or systolic pressure** below target", "**Sudden change in drain output**"], dot: true },
    { box: "key", b: "A **falling level of consciousness** is the **most sensitive** sign. Cushing's triad is **pre-terminal**." }], right: [{ fig: "f7" }], src: "From section 32.2 of the chapter.",
    n: `Notify the most responsible provider urgently, and call a rapid response team or code according to your organization's criteria.

Also escalate an ICP above 22 mmHg that persists despite first-tier measures, or a CPP below 60 mmHg (Carney et al., 2017). A normal ICP with a falling GCS still needs escalation, because the reading may be wrong.

In the picture, number 1 is uncal herniation: a dilated, sluggish pupil on the same side as the lesion and weakness on the opposite side. Number 2 is central herniation: small pupils, then fixed pupils and abnormal breathing. Number 6 is tonsillar herniation, which compresses the medulla and causes respiratory and cardiac arrest. Numbers 3 to 5 are cingulate, transcalvarial and upward cerebellar.

Cushing's triad is a rising systolic pressure with a widening pulse pressure, bradycardia and irregular breathing.

For a new unilateral pupil change: call at once, raise the head of the bed to 30 degrees, keep the head midline, and support airway and oxygenation. Keep the client NPO pending neurosurgical review.` });
  S({ dark: true, k: "Margaret Chen · surgical unit, 3 hours after admission", t: "“The worst ever”", max: 20, big: true, body: [
    { table: [["", "13:00", "15:00", "16:00"], ["GCS", "15", "15", "**13** (3 4 6)"], ["Pupils", "Both 3 mm, brisk", "Both 3 mm, brisk", "**Left 4 mm, sluggish**; right 3 mm"], ["Hand grip", "Equal", "Equal", "**Right weaker**"], ["BP and heart rate", "158/84, 88", "162/82, 84", "**176/80, 62**"], ["Headache", "6", "7", "**“Worst ever”**; vomited"]], w: [2.8, 3, 3, 3.8], less: 0 },
    { box: "ask", b: "You are the RPN. Which findings are worse? What is the blood pressure doing? What do you do first?" }],
    n: `She is drowsy, opens her eyes only when spoken to, is unsure of the day and the hospital name, and follows commands. At 14:00 her values were still stable: GCS 15, 160/84, heart rate 86.

Answers (chapter questions 2 to 4): first, stay with her, call the rapid response team, and notify the RN and the most responsible provider immediately. Do not lay her flat. The GCS, the left pupil, the right grip and the headache with vomiting are all worse. The pulse pressure has widened from 74 to 96 while the heart rate has fallen from 88 to 62: an early drift toward Cushing's triad. Her respiratory rate is still 14 and regular, so the triad is not complete, and action starts now.` });
  S({ dark: true, k: "Margaret Chen · waiting for the operating room", t: "14 mm, with 7 mm of midline shift", max: 20, big: true, body: [
    { cards: [{ h: "The orders", c: "accent3", b: ["**prothrombin complex concentrate** [coagulation factor replacement] 2,000 units IV now", "**mannitol 20%** [osmotic diuretic] 0.5 g/kg IV over 20 minutes", "**levetiracetam** [anticonvulsant] 1,000 mg IV now", "Head of bed 30 degrees. **NPO.** SpO₂ 94% or higher"] }, { h: "Day 2 after surgery", c: "accent5", b: ["**GCS 15,** pupils equal, grips equal", "Mild headache", "**Sodium 129,** osmolality **268:** both low", "Asks when to restart her blood thinner"] }], dot: true },
    { box: "ask", b: "What do you check with each drug? On day 2, which finding do you report?" }],
    n: `Prothrombin complex concentrate is a blood product: follow verification and monitoring procedures. Here it counters a factor Xa inhibitor off-label, by local protocol (Guidelines and Protocols Advisory Committee, 2023). This hospital uses a fixed dose.

Mannitol: in-line filter, because crystals form. Monitor blood pressure, urine output and serum osmolality; confirm the local hold parameters before each dose. Diuresis can cause hypotension, which lowers perfusion pressure.

Do not hold the levetiracetam. If phenytoin is used instead, give it only with sodium chloride 0.9% at the ordered rate, never faster than 50 mg/min, and watch the IV site, blood pressure and rhythm. Neurological checks at least every 15 minutes while she waits.

Day 2: report the sodium of 129, which draws water into brain cells. Pass on her question about apixaban; it is not urgent. Before this slide, ask chapter questions 5 to 8 (RN). For question 5: the hematoma is still expanding and has used up the brain's compensatory reserve.` });
  S({ k: "32.2 Concussion and going home", t: "Rest a day or two, then build up slowly", max: 21, body: [
    { steps: ["**Relative rest,** 24 to 48 hours: light walking is fine, little screen time. **No alcohol or recreational drugs. No driving** until cleared", "**Slowly add activity** that does not bring on or worsen symptoms", "**Symptoms for more than 1 month?** Consider referral for specialized assessment"], cols: 1 },
    { box: "safety", h: "Go to the emergency department right away, or call 911", b: "**Headache that worsens or will not go away. Vomiting more than once. Increasing drowsiness. Confusion, slurred speech. Weakness or numbness. Seizure. Clear fluid or blood from nose or ears.**" }], src: "Sources: Marshall et al. (2023); Parachute (2024). Warning signs from the Patient Education box.",
    n: `Most adults recover within a month. Relative rest is not bed rest: usual activities at home and light walking are fine.

Driving waits until symptoms clear and the health care provider agrees. A family member or friend should stay with the client for the first 24 hours. Strange behaviour and being hard to wake are also emergency signs.

A client who takes a blood thinner should tell every health care provider about the injury, because bleeding can start slowly, even days later.

Before this slide, ask chapter question 12.` });
  S({ k: "32.2 Scope in practice", t: "Predictable, or still at risk of a bleed?", max: 20, big: true, body: [
    { cards: [{ h: "RPN can provide care independently", c: "accent5", b: ["**Several days past a mild injury,** GCS a stable 15", "**Stable repeat CT,** clear discharge plan"] }, { h: "RN care is required", c: "accent3", b: ["**First 24 to 72 hours** after a **moderate or severe** injury", "**Ventricular drain, hyperosmolar therapy,** or a contusion that may enlarge"] }], dot: true },
    { box: "scope", h: "RPN consultation triggers", b: "Any **drop in GCS or pupil change.** Worse **headache with vomiting. New confusion or agitation. Seizure. Systolic below target,** or **rising pulse pressure with a falling heart rate. Clear drainage** from nose or ear. **Sodium outside 135 to 145. Unsure** if a change is real." }], src: "From the Scope in Practice box in section 32.2. See also College of Nurses of Ontario (2025, 2026b).",
    n: `Before taking on any activity, each nurse confirms their authority, their competence and a practice context that supports it, and consults or transfers care when safe care requires it. The RPN consults the RN and escalates to the most responsible provider as needed. When in doubt, consult early.

Unregulated care providers (UCPs): before giving a task, such as bringing equipment or helping to reposition a client, the nurse confirms that the UCP is competent to do it safely for this client and knows when to ask for help and when, how and to whom to report. The nurse keeps the ongoing assessment and decisions.` });

  d.part("Spinal cord injury");
  S({ k: "32.3 Spinal cord injury", t: "The level tells you what is lost", split: .56, max: 19, big: true, left: [
    { table: [["Complete injury at", "Expect"], ["**C1 to C3**", "**Diaphragm paralysed:** ventilator"], ["**C4**", "May wean; **very weak cough**"], ["**C5**", "Breathes with the diaphragm; **assisted cough**"], ["**C6 to C8**", "Some self-care; at C7 to C8, can **transfer with training**"], ["**T1 to T6**", "Full arm use. **Risk of dysreflexia**"], ["**T7 to L1**", "Better balance and cough"], ["**L2 to S5**", "**May walk with braces**"]], w: [2.8, 5], less: 0 }], right: [{ fig: "f9" }, { box: "key", b: "**Sensation or movement at S4 to S5** means the injury is **incomplete:** a much better outlook." }], src: "From Table 32.7 and section 32.3.",
    n: `In the picture: paraplegia spares the arms; hemiplegia affects one side and usually comes from a brain lesion such as stroke; tetraplegia affects the arms, trunk, legs and pelvic organs.

Risk of dysreflexia applies to any injury at or above T6, not only T1 to T6. Bladder, bowel and sexual problems persist with lower injuries too.

The neurological level is the lowest segment with normal sensation and movement on both sides. The ASIA Impairment Scale runs from A, complete, to E, normal (Rupp et al., 2021). Landmarks: C6 thumb, T4 nipple line, T10 umbilicus, L4 knee.

Swelling can move the level up by one or two segments in the first days, so recheck it often and report any rise. In Canada, falls in older adults are now a leading cause (Thorogood et al., 2023).` });
  S({ k: "32.3 At the scene and on arrival", t: "Protect the spine until injury is excluded", max: 21, body: [
    { cards: [{ h: "Restrict motion if there is", c: "accent2", b: ["A **mechanism** that could injure the spine", "**Neck pain or tenderness**", "A **neurological deficit**", "**Altered consciousness or intoxication**"] }, { h: "Canadian C-Spine Rule: image if", c: "accent3", b: ["**Age 65 or older**", "**Dangerous mechanism:** diving, or a fall from 1 metre or five stairs or more", "**Tingling** in the arms or legs"] }], dot: true },
    { box: "safety", b: "**One person holds the head in neutral** while another applies the collar. **Log roll.** Never assume low blood pressure is neurogenic **until bleeding is excluded**." }], src: "Source: Stiell et al. (2001b), for the C-Spine Rule. Other points from section 32.3.",
    n: `The Canadian C-Spine Rule applies to alert, stable adult trauma clients with a GCS of 15. A high-speed or rollover collision is also a dangerous mechanism. If there is no high-risk factor, look for a low-risk factor that makes it safe to test movement: a simple rear-end collision, sitting up in the emergency department, walking at any time since the injury, neck pain that came on later, or no midline neck tenderness. If none is present, the client needs imaging and the neck is not moved. If one is present, a client who can actively turn the neck 45 degrees to the left and right does not need imaging.

CT shows fractures; MRI shows swelling, bleeding or compression of the cord. A falling hemoglobin or a rising lactate points to bleeding from other injuries. An early hemoglobin can be normal while a client is bleeding, so follow the trend.` });
  S({ k: "32.3 Incomplete cord syndromes", t: "Follow the tracts to predict the loss", max: 19, big: true, body: [
    { table: [["Syndrome", "Pattern of loss", "Nursing focus"], ["**Central cord**", "**Arms weaker than legs,** hands most", "**Fall prevention,** hand therapy"], ["**Brown-Séquard**", "**Same side:** movement, position sense. **Opposite side:** pain, temperature", "Protect the skin on the **side without pain sensation**"], ["**Anterior cord**", "Movement, pain and temperature. **Position sense kept**", "**Pressure injury prevention**"], ["**Conus medullaris, cauda equina**", "**Flaccid bladder and bowel, saddle numbness,** leg weakness that is often uneven", "Intermittent catheterization. **Cauda equina compression is a surgical emergency**"]], w: [2.8, 5, 4.6], less: 0 }], src: "From Table 32.8 of the chapter.",
    n: `Movement and position sense travel on the same side of the cord. Pain and temperature fibres cross soon after they enter it.

Central cord syndrome is typical of an older adult with an arthritic spine who overextends the neck, often in a fall. Partial recovery is common, legs first. Brown-Séquard often follows a stab wound and has a good functional outlook. Anterior cord syndrome follows a flexion injury or loss of flow in the anterior spinal artery, and has a poor motor outlook.

New saddle numbness with urinary retention: call the rapid response team or the most responsible provider urgently.

Before this slide, ask chapter questions 11 and 13.` });
  S({ k: "32.3 Three kinds of shock", t: "Slow heart and warm skin: neurogenic", max: 20, big: true, body: [
    { table: [["", "Spinal shock", "Neurogenic shock", "Hemorrhagic shock"], ["**What is lost**", "**Reflexes,** tone, sensation", "**Sympathetic tone**", "**Blood volume**"], ["**Blood pressure**", "May be normal", "**Low**", "**Low**"], ["**Heart rate**", "Variable", "**Slow**", "**Fast**"], ["**Skin below the injury**", "Flaccid, no reflexes", "**Warm and dry** (may look flushed)", "**Cool and clammy** (may look pale or grey)"], ["**Treatment**", "Supportive: skin, bladder, bowel", "**Fluids, then vasopressors**", "**Control bleeding;** blood products"]], w: [2.8, 3.2, 3.4, 3.4], less: 0 },
    { box: "safety", b: "**Suctioning, turning and low oxygen** can trigger severe bradycardia or asystole." }], src: "From Table 32.9 and section 32.3.",
    n: `Neurogenic shock follows injuries at or above about T6. The client also tends to lose body heat.

Spinal shock is a neurological state, not a circulatory one. It can last days to weeks; as it resolves, reflexes return and often become exaggerated, with spasticity.

For symptomatic bradycardia in neurogenic shock, atropine [anticholinergic] is given as ordered. In the acute phase, keep it at the bedside for clients with a cervical injury, and hyperoxygenate before suctioning.

Before this slide, ask chapter question 14 (RN).` });
  S({ dark: true, k: "Liam Bouchard · Case 2, intensive care", t: "The numbers slide all night", max: 20, big: true, body: [
    { table: [["", "20:00", "00:00", "04:00", "08:00"], ["Forced vital capacity, L", "1.6", "1.4", "1.1", "**0.9**"], ["Respiratory rate", "24", "26", "29", "**32**"], ["SpO₂ (oxygen)", "95% (4 L)", "94% (4 L)", "93% (6 L)", "**91% (6 L)**"], ["Speech", "Full sentences", "Full sentences", "Short sentences", "**Short phrases**"]], w: [3.6, 2.2, 2.2, 2.3, 2.3], less: 0 },
    { p: "19 years old, **C5 injury, AIS A.** Day 3, 08:15: pH **7.31,** PaCO₂ **49,** PaO₂ **64**." },
    { box: "ask", b: "What is failing? When should someone have called? What do you do now?" }],
    n: `Liam dove from a dock into shallow water. He had surgical decompression within 24 hours. On day 1 his BP was 82/46, heart rate 48, skin warm, dry and flushed, with a normal hemoglobin and lactate: neurogenic shock (chapter question 14, RN).

Answers (chapter question 18, RN): his breathing muscles are failing. The vital capacity fell steadily while the respiratory rate climbed, and the gas shows respiratory acidosis with low oxygen. Stay with him, notify the intensivist and respiratory therapist now, and prepare for intubation and ventilation. More oxygen alone does not correct hypoventilation. The falling vital capacity was reportable hours earlier: a low SpO₂ and a high PaCO₂ are late signs. After a cervical injury, a vital capacity below 15 mL/kg is a marker of the need for mechanical ventilation.

Norepinephrine is high-alert: check the concentration on the bag; a central line is preferred, leaking into tissue causes tissue death, it is never given as a bolus, and the rate is lowered gradually rather than stopped abruptly.

Then try question 16 (RN), the norepinephrine rate.` });
  S({ k: "32.4 Acute care", t: "Breathing, blood pressure, clots", max: 20, big: true, body: [
    { cards: [{ h: "Breathing", c: "accent2", b: ["**Forced vital capacity:** report a **downward trend**", "**Assisted cough,** incentive spirometry"] }, { h: "Blood pressure", c: "accent3", b: ["Report **hypotension, bradycardia, a rising level**", "Sitting up: **raise slowly,** stockings, binder"] }, { h: "Clots", c: "accent4", b: ["**May not feel calf pain**", "Look for **one swollen leg,** warmth, unexplained fever"] }], dot: true },
    { box: "safety", h: "Call rapid response or the provider urgently", b: "**Rising level. Falling vital capacity, weak cough. SpO₂ below target. PaCO₂ above 45. Low MAP or symptomatic bradycardia. One swollen leg or sudden breathlessness. Saddle numbness with retention.**" }], src: "From section 32.4 of the chapter.",
    n: `Surgical decompression within 24 hours is recommended as a treatment option for adults (Fehlings et al., 2024). High-dose methylprednisolone [corticosteroid] is no longer routine (Fehlings et al., 2017). Signs of dysreflexia that do not resolve when the trigger is removed are also a red flag, as are a rising respiratory rate and new accessory muscle use.

Midodrine [alpha-1 adrenergic agonist] for orthostatic hypotension: check lying and sitting pressure, hold for a high lying systolic pressure as ordered, and do not give it to a client who will lie flat after the dose.

Enoxaparin [low-molecular-weight heparin] is high-alert: verify the dose against weight and kidney function, watch platelets, and hold and clarify before spinal surgery or with new bleeding.

Advanced, optional for PN students: the guideline suggests a mean arterial pressure of at least 75 to 80 mmHg, without actively raising it above 90 to 95, for 3 to 7 days (Kwon et al., 2024).

Before this slide, ask chapter question 17 (RN).` });
  S({ k: "32.4 Autonomic dysreflexia", t: "A “normal” pressure can be a crisis", max: 21, body: [
    { stat: "20 to 40 mmHg", b: "**above the client's own baseline** systolic pressure, in adults. Usual resting systolic with an injury at T6 or above: often only **90 to 110**" },
    { cards: [{ h: "Above the injury", c: "accent2", b: ["**Pounding headache**", "**Flushed, sweating**", "Stuffy nose, blurred vision"] }, { h: "Below the injury", c: "accent3", b: ["**Pale, goosebumps**", "The trigger: most often a **full bladder** or a **full bowel**"] }], dot: true }], src: "Source: Emergency Care BC (2021).",
    n: `It affects people with injuries at or above T6, although it has been reported with injuries as low as T8 to T12. It usually appears after spinal shock resolves and can recur for life. Untreated, it can cause stroke, seizures and death. In children and adolescents the rise is 15 to 20 mmHg. In darker skin, flushing and pallor may not show: rely on the sweating, goosebumps, headache and blood pressure. The heart rate may be slow or fast.

Why it happens: a strong stimulus below the injury triggers a sympathetic surge. The brain's calming signals cannot pass down through the injured cord.

Practice story: Jordan, with a C6 injury, had a pressure of 142/88. His usual is 94/60. His RPN sat him up, lowered his legs, loosened his binder and called the RN. The catheter tubing was looped under his thigh; almost 700 mL drained, and he was 102/64 within 10 minutes. "Thanks for believing me. The last time this happened, someone told me 142 was fine."` });
  d.q("q20", { k: "Liam Bouchard · rehabilitation unit, 3 months later", t: "A sudden pounding headache", why: [["C", "**Upright, legs lowered,** tight things loosened, then the **bladder first**"], ["Not A", "Lying flat **raises** the blood pressure further"], ["Not B", "Pain relief **does not remove the trigger**"], ["Not D", "Medication comes only if the pressure **stays high after these steps**; leaving **delays** them"]],
    n: `Give students 30 seconds alone, then a show of hands. His face and neck are flushed and sweaty, and his skin is pale with goosebumps below the nipple line. Heart rate is 52.`,
    na: `The low urine volume makes a blocked or kinked catheter likely. The RPN stays with him and calls for help. Then try chapter question 20: what can the RPN ask the unregulated care provider to do?` });
  S({ k: "32.4 Clinical safety", t: "Dysreflexia: stay, sit them up, find the cause", max: 19, big: true, body: [
    { steps: ["**Stay. Call for help. Sit upright,** legs lowered if possible", "**Loosen** clothing, binder, stockings, leg-bag straps", "**Blood pressure every 2 to 5 minutes**", "**Bladder first:** kinks, blockage. No catheter? Catheterize, with **lidocaine jelly**", "Still **150 or higher? Medication first.** Then **bowel:** lidocaine jelly, wait 2 minutes, gently **remove stool**", "**Other triggers:** pressure injury, tight shoes, ingrown toenail"], cols: 2 },
    { box: "meds", h: "Systolic still 150 or above after the bladder check, or no cause found: medication as ordered", b: "**nifedipine** is **swallowed, never under the tongue**. **No nitroglycerin within 24 hours** of sildenafil or vardenafil, or **48 hours** of tadalafil." }], src: "Sources: Emergency Care BC (2021); for tadalafil, Eli Lilly Canada Inc. (2016).",
    n: `The lidocaine jelly [local anesthetic] is 2%, applied 2 minutes before catheterizing, to avoid a new painful stimulus. Irrigate gently or replace an indwelling catheter as ordered. Other triggers include sunburn, fracture, menstruation or labour, and sexual activity. Medication comes before the bowel check, because that check is itself a stimulus. It is also given if the cause cannot be removed.

Options: nitroglycerin spray [nitrate vasodilator], nifedipine [dihydropyridine calcium channel blocker], or captopril [ACE inhibitor]. Sildenafil, vardenafil and tadalafil are phosphodiesterase-5 inhibitors: ask every client about them before nitroglycerin. Watch for hypotension after the trigger is removed.

Monitor for at least 2 hours after the episode resolves, document the episode and its cause, and notify the most responsible provider.

Teaching: carry a wallet card with your usual blood pressure. Sit up, loosen, check bladder, bowel and skin. If it does not settle quickly, call 911 and show the card. Then try chapter question 21.` });
  S({ k: "32.4 Bladder, bowel, skin and spirit", t: "The daily routine prevents the crisis", max: 20, big: true, body: [
    { table: [["", "What the nurse does and teaches"], ["**Bladder**", "**Intermittent catheterization every 4 to 6 hours,** keeping each volume below the ordered amount"], ["**Bowel**", "**Same time every day:** fibre, fluids, suppository, stimulation. Constipation can trigger dysreflexia"], ["**Skin**", "Turn **at least every 2 hours**. In a wheelchair, **shift weight every 15 to 30 minutes**. Check twice a day"], ["**Spasms**", "**baclofen** [skeletal muscle relaxant, GABA-B agonist]: **never stop abruptly**"], ["**Mood**", "**Listen, name the feeling, invite more.** No false reassurance"]], w: [2, 10.4], less: 0 }], src: "From section 32.4. On therapeutic communication: College of Nurses of Ontario (2026a).",
    n: `During spinal shock the bladder is flaccid, so an indwelling catheter is used at first. Report cloudy, foul-smelling or bloody urine, fever or new spasms. Paralytic ileus is common in the first days: keep the client NPO until bowel sounds return.

Bowel program: polyethylene glycol 3350 [osmotic laxative], bisacodyl [stimulant laxative], and digital stimulation or manual removal, depending on the injury. Hold for loose stools.

While the spine is unstable, turn by log rolling. Inspect the skin at every turn, including the back of the head under a collar.

Baclofen withdrawal can cause seizures, high fever and rebound spasticity. Watch for sedation and weakness.

Peer mentors who live with spinal cord injury can help. Before this slide, ask chapter question 22: Liam says, "What's the point of all this therapy? I'm never going to walk again."` });

  d.part("Chronic neurological disease");
  S({ k: "32.5 Multiple sclerosis", t: "Damaged insulation, slower signals", split: .56, max: 21, left: [
    { ul: ["The immune system damages **myelin and axons** in the brain, cord and optic nerves", "**Painful, blurred vision in one eye.** Double vision, numbness, weakness, spasticity, bladder problems", "**Fatigue** is the most common symptom"] },
    { box: "canada", b: "About **290 of every 100,000** people aged 20 and older live with it. **7 in 10** are women." }], right: [{ fig: "f11" }], src: "Source: Public Health Agency of Canada (2024), for Canadian rates. Other points from section 32.5.",
    n: `In the picture, the myelin is intact on the left and thin and broken on the right.

It usually begins in young adults. The most common form at diagnosis is relapsing-remitting: attacks lasting at least 24 hours, followed by full or partial recovery. Other courses are secondary progressive, primary progressive and clinically isolated syndrome. Axon loss is permanent and causes progressive disability.

Depression and memory problems are common and often missed: screen for depression. MRI with gadolinium shows the lesions; complete the safety screen and check kidney function first.

Nursing priorities: safety and mobility, fatigue and heat, bladder and bowel, safe use of disease-modifying therapy, and mental health.` });
  S({ k: "32.5 Relapse or not?", t: "Old symptoms in the heat are not new damage", max: 20, big: true, body: [
    { table: [["", "True relapse", "Pseudo-relapse"], ["**Cause**", "**New inflammation;** at least **24 hours**", "**Heat, infection or stress**"], ["**Treatment**", "Disabling? Often **high-dose methylprednisolone** [corticosteroid]", "**Treat the trigger,** often a **urinary tract infection**"], ["**First, for both**", "**Urinalysis and culture before corticosteroids**", "**Urinalysis and culture.** Then cool, treat the fever"]], w: [2.2, 5.2, 5], less: 0 },
    { box: "teach", b: "Stay cool; no hot tubs. New symptoms **more than 24 hours: call the MS team**. **Urgent care:** fever on a drug that weakens immunity, new confusion or vision loss, trouble swallowing or breathing." }], src: "From section 32.5 of the chapter.",
    n: `A corticosteroid speeds recovery but does not change long-term disability. During the course, monitor capillary glucose, blood pressure, mood and sleep.

Disease-modifying therapies reduce how often relapses happen (McGinley et al., 2021). Many suppress the immune system: review vaccines before starting, watch for infection and track blood tests. Fingolimod [sphingosine-1-phosphate receptor modulator] can cause bradycardia with the first dose, so the heart rate is monitored, and it calls for effective contraception. Ask about pregnancy plans before any of these drugs. Natalizumab [integrin-blocking monoclonal antibody] carries a risk of a rare brain infection: report new confusion or vision change urgently. Interferon beta-1a [immunomodulator]: liver enzymes, blood count, rotate injection sites.

For spasticity, baclofen or tizanidine [alpha-2 adrenergic agonist muscle relaxant]: taper, do not stop abruptly. Oxybutynin [antimuscarinic] can cause retention and confusion in older adults.

Before this slide, ask chapter questions 23 and 29.` });
  S({ k: "32.6 Parkinson disease", t: "Slow, stiff, shaking at rest", split: .56, max: 21, left: [
    { ul: ["**Slowness** (bradykinesia): the essential feature", "**Rigidity. Resting tremor** that lessens with purposeful movement", "Later, **unsteadiness. Freezing** in doorways and turns", "Also **constipation, low pressure on standing, depression, hallucinations**"] },
    { box: "safety", b: "**Trouble swallowing** raises the risk of **aspiration pneumonia,** a leading cause of death in advanced disease." }], right: [{ fig: "f12" }], src: "From section 32.6 of the chapter.",
    n: `In the picture, the dark band is the substantia nigra, where dopamine is made. It is pale in Parkinson disease because those neurons have died. Movement symptoms appear only after a large share of them is lost.

Most people are diagnosed after age 60, and more men than women are affected (Public Health Agency of Canada, 2025). Other signs: a mask-like face, a soft voice, small handwriting, drooling and a shuffling walk. Drug-induced parkinsonism is common and reversible, so take a careful medication history.

Falls: clear pathways, and use a cue such as stepping over a line or counting a rhythm to break freezing. Check orthostatic blood pressure. Screen swallowing, refer to speech-language pathology, sit the person upright and time meals for "on" periods. Watch for delirium in hospital.` });
  S({ k: "32.6 Parkinson medications", t: "On time, every time, even when NPO", max: 20, big: true, body: [
    { box: "meds", h: "levodopa–carbidopa [dopamine precursor with a decarboxylase inhibitor]", b: "**Exact home times. NPO? Ask about other routes. Never stop abruptly.** High-protein meals can reduce absorption." },
    { cards: [{ h: "Question these orders", c: "accent2", b: ["**haloperidol** [first-generation antipsychotic]", "**metoclopramide** [dopamine antagonist prokinetic]", "**prochlorperazine** [phenothiazine antiemetic]"] }, { h: "Why it matters", c: "accent4", b: ["They **block dopamine** and can cause **sudden, severe worsening**", "A missed dose: **loss of movement and swallowing, falls, aspiration**"] }], dot: true }], src: "From section 32.6 of the chapter.",
    n: `Levodopa remains the gold standard (Grimes et al., 2019). Over years each dose wears off sooner, so the person cycles between "on" and "off" periods. Document both, and watch for dyskinesias, orthostatic hypotension and hallucinations. Sudden withdrawal risks severe rigidity, fever and a syndrome resembling neuroleptic malignant syndrome.

Question the three orders with the prescriber and pharmacist. Domperidone [peripheral dopamine antagonist] may be considered for nausea, with ECG monitoring.

Pramipexole [non-ergot dopamine agonist]: ask about gambling, shopping, hypersexuality and sudden sleep attacks. Rasagiline [monoamine oxidase-B inhibitor] interacts with some opioids and antidepressants, with a risk of serotonin syndrome; check with the pharmacist. Entacapone [catechol-O-methyltransferase inhibitor] turns urine orange-brown, which is harmless. Amantadine [NMDA receptor antagonist] can cause confusion.

With a deep brain stimulator, the person tells every provider before any MRI or procedure.

Before this slide, ask chapter questions 24 and 25 (25 is RN).` });
  S({ k: "32.7 Myasthenia gravis", t: "Weaker with use, better with rest", split: .56, max: 21, left: [
    { ul: ["Antibodies **block acetylcholine receptors** on the muscle", "First, usually: **drooping eyelids, double vision,** worse as the day goes on", "Then **voice, chewing, swallowing, breathing**", "**Sensation and reflexes are normal**"] },
    { box: "meds", h: "pyridostigmine [acetylcholinesterase inhibitor]", b: "**On time.** Do **not** raise your own dose. **Never crush** sustained-release tablets." }], right: [{ fig: "f14" }], src: "From section 32.7. Tablets: Bausch Health Canada (2019).",
    n: `In the picture, 1 is acetylcholine in the nerve ending, 2 is acetylcholine in the gap, 3 is the antibodies sitting on the receptors, and 4 is the muscle.

If chewing is difficult, pyridostigmine is taken about 30 to 60 minutes before meals unless the team advises otherwise. The 60 mg tablets are cross-scored and can be cut in half. The 180 mg sustained-release tablets must not be crushed or quartered.

Other treatment: corticosteroids, azathioprine [antimetabolite immunosuppressant], immune globulin or plasma exchange for crisis or before surgery, and removal of the thymus for selected clients (Narayanaswami et al., 2021).

Many drugs can worsen it: macrolide, aminoglycoside and fluoroquinolone antibiotics, magnesium sulfate, neuromuscular blockers, botulinum toxin, class Ia antiarrhythmics and, at first, high-dose corticosteroids (Sheikh et al., 2021). They are not absolutely forbidden: talk to the prescriber and pharmacist, and monitor more closely.

Then try chapter question 27, a tablet calculation.` });
  S({ k: "32.7 Two crises, one first priority", t: "Airway and breathing, then look at the pupils", max: 20, big: true, body: [
    { table: [["", "Myasthenic crisis", "Cholinergic crisis"], ["**Cause**", "**Too little** effective acetylcholine: infection, surgery, missed dose, a trigger drug", "**Too much** pyridostigmine"], ["**Pupils**", "Normal or dilated", "**Small**"], ["**Other signs**", "**Fast heart rate.** Drooping lids, weak voice and swallow", "**Twitching, sweating, drooling, excess bronchial secretions, cramps, diarrhea, slow heart rate**"], ["**Then**", "Immune globulin or plasma exchange; **remove triggers**", "**Hold the pyridostigmine** as ordered"]], w: [2, 5.4, 5], less: 0 },
    { box: "safety", b: "**Quiet nasal voice, weak cough, short breath count, falling vital capacity: call now.** High PaCO₂ is a **late** sign." }], src: "From Table 32.13 and section 32.7.",
    n: `Both cause severe weakness and threaten the airway: assess breathing and swallowing, and call for help. Cholinergic crisis is uncommon with usual doses. Atropine is kept ready to counter severe muscarinic effects.

The clinical judgment example: a 34-year-old with generalized myasthenia gravis is admitted with pneumonia and started on IV azithromycin [macrolide antibiotic]. By evening her voice is quieter and nasal, she coughs when drinking, and she can count to only 12 on one breath. This is impending myasthenic crisis. Keep her NPO and upright, measure vital capacity, review the antibiotic, and call the most responsible provider now, not at morning rounds. A vital capacity below 20 mL/kg is a red flag that calls for critical care assessment. If values keep falling, call the rapid response team.

The client calls 911 for trouble breathing, being unable to swallow saliva, or a voice that becomes very weak.

Before this slide, ask chapter questions 26 and 28 (RN).` });
  S({ k: "32.7 A common confusion", t: "Myasthenia gravis or Guillain–Barré syndrome?", max: 20, big: true, body: [
    { table: [["", "Myasthenia gravis", "Guillain–Barré syndrome"], ["**Site**", "Neuromuscular junction", "**Peripheral nerves** and roots"], ["**Course**", "Chronic, comes and goes", "**Sudden,** progressing over days to weeks"], ["**Pattern**", "**Eyes, voice, swallowing** first; tires with use", "Usually even weakness **rising from the legs**"], ["**Reflexes, sensation**", "**Normal**", "Reflexes **reduced or absent**; tingling, pain"], ["**Autonomic**", "Not typical", "**Pressure swings, dysrhythmias**"]], w: [2.8, 4.6, 5], less: 0 },
    { box: "key", h: "Shared priority", b: "**Serial forced vital capacity, swallowing assessment, early escalation.**" }], src: "From Table 32.14 of the chapter.",
    n: `Guillain-Barré syndrome is the most common cause of sudden flaccid paralysis worldwide. It often follows an infection, most often of the upper respiratory tract; the best-known organism is Campylobacter jejuni. Most people do well with immunotherapy, but some are left with disability, and some die (Shahrizaila et al., 2021).

Both are treated with immune globulin or plasma exchange. In Guillain-Barré syndrome, corticosteroids have not been shown to help. Monitor heart rhythm, blood pressure, pain, bladder and bowel, and prevent clots and pressure injuries. About 80% of people walk independently by 6 months (Leonhard et al., 2019).

Then try chapter question 30, which compares multiple sclerosis, Parkinson disease and myasthenia gravis.` });
  S({ k: "32.8 Three progressive diseases", t: "Plan early, with the whole family", max: 19, big: true, body: [
    { table: [["", "What you see", "Nursing priorities"], ["**ALS**", "Weakness, wasting, twitching **and** spasticity. Death usually from **respiratory failure**", "**Breathing:** non-invasive ventilation. **Swallowing and nutrition:** discuss a **feeding tube while breathing still allows it**. Communication aids early"], ["**Huntington**", "**Chorea,** slurred speech, trouble swallowing. **Depression** often years earlier", "**Ask directly about suicide.** High-calorie food **with swallowing precautions,** calm routine, safe room"], ["**Alzheimer**", "**Memory, then language and judgment**", "**Know the baseline.** Sudden change? **Suspect delirium**"]], w: [2, 4.8, 5.6], less: 0 },
    { box: "canada", b: "**Rural, remote and northern** clients may travel far for specialists: help **coordinate virtual and home care**." }], src: "From section 32.8 of the chapter.",
    n: `ALS is amyotrophic lateral sclerosis. About 80% of people die within 2 to 5 years of diagnosis (ALS Society of Canada, n.d.). Up to 50% develop changes in thinking or behaviour. Riluzole [glutamate release inhibitor] may modestly slow it. The Canadian recommendations stress specialized team care, nutrition, breathing, palliative care and caregiver support (Shoesmith et al., 2020). Support the person's choices about life-sustaining treatment.

Huntington disease: each child of an affected parent has a 50% chance of inheriting the gene (Huntington Society of Canada, n.d.). Offer genetic counselling. Tetrabenazine [vesicular monoamine transporter 2 inhibitor] reduces chorea but can worsen depression: monitor mood closely. Restraints do not stop chorea.

Alzheimer disease is the most common cause of dementia (Alzheimer Society of Canada, 2025). Avoid anticholinergics and sedatives where possible. Donepezil [cholinesterase inhibitor] and memantine [NMDA receptor antagonist] can modestly improve symptoms.

All three need palliative care and advance care planning from diagnosis onward. For ALS and Huntington disease, where the person raises it, support conversations about medical assistance in dying, within the law and your scope.

Before this slide, ask chapter questions 31 (RN), 32 and 33.` });

  d.part("Seizures");
  S({ k: "32.9 Seizure first response", t: "Stay, time it, call for help", max: 22, body: [
    { steps: ["**Note the time. Stay. Call for help**", "**Protect:** move hazards, cushion the head", "**Turn onto the side** when safe; suction as needed", "**Oxygen** as ordered. Capillary **glucose** early", "**Stay until recovery.** Reorient calmly", "**Record** what you saw, start to finish"], cols: 2 },
    { box: "safety", b: "**Do not restrain. Put nothing in the mouth.** Give nothing by mouth until **fully alert** and able to swallow safely." }], src: "Sources: Epilepsy Ontario (n.d.-a); Emergency Care BC (2023).",
    n: `Loosen anything tight around the neck. A person cannot swallow their tongue.

A seizure is a brief event caused by abnormal electrical activity. Not every seizure involves shaking: in a focal seizure with impaired consciousness the person may pause, stare, chew or pick at clothing (Epilepsy Ontario, n.d.-b). One seizure alone does not mean epilepsy (Epilepsy Ontario, n.d.-f).

Record where the movements began, which parts were involved, breathing and colour, incontinence or tongue biting, and how long recovery took. Then check for injury and ask about missed doses, sleep and alcohol.

Look first for a reversible cause: low glucose, low sodium or calcium, a head injury or a drug-related cause. For a client at known risk, check that bedside suction and oxygen work and that rescue medication has clear orders.

Before this slide, ask chapter question 34.` });
  S({ k: "32.9 Status epilepticus", t: "Five minutes is an emergency", max: 20, big: true, body: [
    { cards: [{ h: "Rapid response or code, by your criteria", c: "accent2", b: ["**Longer than 5 minutes**", "**A second seizure before recovery,** however short", "**Trouble breathing or waking;** awareness **not improving** in **5 to 10 minutes**", "**Injury** during the seizure"] }, { h: "What is given", c: "accent3", b: ["**First, a benzodiazepine:** IV **lorazepam**; no IV access, IM **midazolam**", "**Then an antiseizure drug for every client,** even if the seizure has stopped"] }], dot: true },
    { box: "safety", b: "**Benzodiazepines slow breathing.** Suction, oxygen and bag-valve mask ready. Watch **breathing and SpO₂** after each dose. **Never stop antiseizure drugs suddenly,** even when NPO." }], src: "Sources: Emergency Care BC (2023); Epilepsy Ontario (n.d.-a, n.d.-e); Sandoz Canada (2023).",
    n: `Report every seizure to the prescriber. If the person is unresponsive and not breathing normally after the seizure, call a code and start CPR.

Status epilepticus is unstable and unpredictable: the RPN stays with the client and escalates at once (College of Nurses of Ontario, 2026b), and an RN leads the ongoing care.

Lorazepam and midazolam are benzodiazepines. Midazolam is given per agency protocol. If the client is NPO, ask the prescriber about another route for regular antiseizure drugs.

Advanced, optional for PN students: IV lorazepam is given no faster than 2 mg/min, and fosphenytoin [hydantoin anticonvulsant] no faster than 150 mg PE/min with continuous ECG, blood pressure and respiratory monitoring. The chapter gives the doses, and how levetiracetam is infused. Seizures that continue after the second drug need continuous infusions in the ICU.

Before this slide, ask chapter question 35 (RN).` });
  S({ k: "32.9 Living with seizures", t: "Going home: what the person needs to know", max: 21, body: [
    { cards: [{ h: "Every day", c: "accent5", b: ["Medication **on time.** Do not **skip, double or stop** doses", "**Protect sleep.** Ask about alcohol", "Keep a **seizure diary**"] }, { h: "Until it is cleared", c: "accent4", b: ["**No driving, no swimming,** nothing that would put you or others at risk"] }], dot: true },
    { box: "teach", h: "Teach family and friends first aid. Call 911 for", b: "**A seizure over 5 minutes. A second before recovery. Not improving toward usual 5 to 10 minutes after it stops. Trouble breathing or waking. An injury.**" }], src: "Sources: Emergency Care BC (2023); Epilepsy Ontario (n.d.-a, n.d.-e).",
    n: `Clearance comes from the health care provider. If a dose is missed or the supply is running out, the person asks the pharmacist or prescriber. Someone who may be dependent on alcohol gets medical advice before cutting down, because withdrawal can cause seizures.

The diary holds the date, time, length and recovery, with sleep, missed doses and illness. The medication helps many people control their seizures but may not stop every one.

Uncontrolled tonic-clonic seizures are the main risk factor for sudden unexpected death in epilepsy, about 1 death per 1,000 adults with epilepsy each year. Better seizure control lowers the risk (Epilepsy Ontario, n.d.-c).

Before this slide, ask chapter question 36.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: in pairs, one person is a client with a C6 injury and a pounding headache; the other says out loud what they do, in order.

For next time: Case 1 and Case 2 online, and the practice questions for sections 32.1 to 32.9.`);
  d.closing(["ALS Society", "Alzheimer Society", "Bausch", "Carney", "College of Nurses of Ontario. (2026b)", "College of Nurses of Ontario. (2025)", "College of Nurses of Ontario. (2026a)", "CRASH-3", "Eli Lilly", "Emergency Care BC. (2021", "Emergency Care BC. (2023", "Epilepsy Ontario. (n.d.-a)", "Epilepsy Ontario. (n.d.-b)", "Epilepsy Ontario. (n.d.-c)", "Epilepsy Ontario. (n.d.-e)", "Epilepsy Ontario. (n.d.-f)", "Fehlings, M. G., Tetreault", "Fehlings, M. G., Wilson", "Frontera", "Grimes", "Guidelines and Protocols", "Huntington Society", "Kwon", "Leonhard", "Marshall", "McGinley", "Narayanaswami", "Parachute", "Public Health Agency of Canada. (2020)", "Public Health Agency of Canada. (2024", "Public Health Agency of Canada. (2025", "Rupp", "Salaheen", "Sandoz Canada. (2023)", "Shahrizaila", "Sheikh", "Shoesmith", "Stiell, I. G., Wells, G. A., Vandemheen, K., ", "Stiell, I. G., Wells, G. A., Vandemheen, K. L.", "Thorogood", "Zeiler"]);
};
