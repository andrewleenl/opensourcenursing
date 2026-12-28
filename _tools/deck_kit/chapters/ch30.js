// Chapter 30. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch30_.*\.pptx$/.test(f));
exports.caps = {
  f1: "Lobes of the cerebrum, side view.",
  f2: "Major structures of the brain.",
  f4: "The cerebrospinal fluid system.",
  f5: "Pupillary light reflex pathways.",
  f6: "Positive Babinski sign.",
  f7: "Lumbar puncture, lying and sitting.",
  f8: "Epidural hematoma on CT.",
  f9: "Acute subdural hematoma on CT.",
  f10: "Types of brain herniation.",
  f12: "Intraventricular catheter.",
  f13: "Bedside external ventricular drain." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f1", topics: ["The neurologic check", "Why pressure rises in the skull", "Early signs, late signs and escalation", "Treatment, drains and family support"],
    n: `Welcome to Chapter 30. Few changes on a nursing unit carry as much weight as a client who is "just not themselves." It is often the first and only early sign that pressure is building inside the skull.

We follow Harold Mercer, 74, after a fall, and Daniel Okafor, 52, with morning headaches.

The picture shows the four lobes. The frontal lobe plans movement and governs attention, judgment and personality; in most people the left frontal lobe also holds the expressive speech area. The parietal lobe interprets touch and position, the temporal lobe handles hearing, memory and language, and the occipital lobe handles vision. Each hemisphere controls the opposite side of the body.

Timing for two hours: the neurologic check and tests, about 40 minutes; pressure and its causes, about 25; signs and escalation, about 25; treatment, drains and family support, about 30.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Use **brain, fluid and blood flow** to predict what rising volume does", "Perform and document a **structured neurologic assessment**", "Tell apart the **major causes** of raised pressure", "Recognize **early and late signs,** and escalate with SBAR", "Give **safe care,** and know when the **RPN consults the RN**", "Teach and support **clients and families** in a culturally safe way"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things. ICP is intracranial pressure, the pressure inside the skull.

Going Deeper content is required for RN students and optional for PN students. Content marked Advanced goes beyond entry level, mostly into critical care; PN students are not expected to learn it.

Stroke is in Chapter 31. Traumatic brain injury, spinal cord injury and chronic neurologic disorders are in Chapter 32.` });
  S({ dark: true, k: "Harold Mercer · Case 1, emergency department, 1100", t: "A fall three days ago", max: 22, body: [
    { cards: [{ h: "What his daughter reports", c: "accent4", b: ["He **struck the left side of his head** on the counter", "Headache since yesterday; **asks the same questions repeatedly**", "**Unsteady** walking to the car this morning"] }, { h: "What the nurse finds", c: "accent3", b: ["**GCS E4 V4 M6 (14).** Pupils 3 mm, equal, brisk. No drift", "BP 158/84, heart rate 84 irregular, SpO₂ 96%", "**Apixaban at 0800 today;** INR 1.4 (0.9–1.1)"] }], dot: true },
    { box: "ask", b: "What worries you most about this history? What will you check, and how often?" }],
    n: `Mr. Mercer is 74 and slipped in his kitchen. He knows his name, but thinks it is spring and that he is at his doctor's office. Apixaban [direct oral anticoagulant (factor Xa inhibitor)] 5 mg twice daily is for atrial fibrillation; ramipril [ACE inhibitor] is for hypertension. Glucose is 6.4 mmol/L and platelets 210.

Answers (chapter questions 1 and 2): apixaban taken a few hours ago is still active, so a bleed is more likely to keep expanding. Check GCS, pupils and limb strength as ordered, and report any decline right away. The next anticoagulant dose is held and the prescriber notified. He needs help to walk.

CT at 1300 shows a left acute-on-chronic subdural hematoma with 6 mm of midline shift. He is admitted with neurologic checks every hour, prothrombin complex concentrate [coagulation factor replacement] given at 1530, and surgery planned for the evening.` });

  d.part("The neurologic check");
  S({ k: "Introduction", t: "Why consciousness changes first", split: .56, max: 22, left: [
    { ul: ["The brain **cannot store oxygen or glucose,** and has little room to swell", "**The brainstem** holds the network that keeps the cortex **awake,** and the heart and breathing centres", "Pressure on it from above **lowers consciousness** before almost any other sign appears"] },
    { box: "key", b: "Consciousness needs **arousal** (brainstem) and **awareness** (both hemispheres working)." }], right: [{ fig: "f2" }], src: "From the introduction and section 30.1 of the chapter.",
    n: `The network is the reticular activating system. In the picture, find the midbrain, pons and medulla: together they are the brainstem. The cerebellum, behind it, coordinates balance and smooth movement on the same side of the body.

Three membranes cover the brain: the dura, the arachnoid and the pia. Blood can collect between the skull and the dura (epidural) or between the dura and the arachnoid (subdural).

Venous blood leaves through the internal jugular veins, so anything that blocks them can raise ICP: a tight endotracheal tube tie, a poorly fitted collar or a sharply flexed neck.` });
  S({ k: "30.1 Level of consciousness", t: "Describe what the client did, not a label", max: 21, body: [
    { table: [["Hard to compare", "The next nurse can detect a change"], ["“drowsy”", "“Opens eyes only when name is called loudly, oriented to person only”"]], w: [3.4, 9], less: 0 },
    { cards: [{ h: "Before you blame the brain, check", c: "accent3", b: ["**Glucose, SpO₂, temperature**", "Recent **opioids or sedatives**", "**Urinary retention,** signs of infection"] }, { h: "Before you score, ask", c: "accent4", b: ["What is this client's **baseline?**", "**Language, hearing or aphasia?**", "Use a **professional interpreter,** not family"] }], dot: true },
    { box: "safety", b: "**Never assume “just delirium”** after a fall, a head injury, neurosurgery or with a known brain lesion." }], src: "From section 30.1 of the chapter.",
    n: `Ask for the client's name, where they are, the date or season, and why they are in hospital. Orientation to time is usually lost first and orientation to person last. Ask open questions, not yes or no questions.

An older adult with dementia may never be oriented to the date, so the question is whether today is different from yesterday. Family may fill in missing answers without meaning to.

Delirium is common and dangerous in its own right.` });
  S({ k: "30.1 Glasgow Coma Scale", t: "Three behaviours, scored separately", max: 19, big: true, body: [
    { table: [["Score", "Eye opening (E)", "Verbal response (V)", "Motor response (M)"], ["**6**", "Not used", "Not used", "**Obeys** a two-part command"], ["**5**", "Not used", "**Oriented:** name, place, date", "**Localizes:** hand above the clavicle"], ["**4**", "**Spontaneous**", "**Confused** conversation", "**Normal flexion:** withdraws"], ["**3**", "To **sound**", "**Words,** no conversation", "**Abnormal flexion**"], ["**2**", "To **pressure**", "**Sounds** only", "**Extension**"], ["**1**", "None", "None", "None"]], w: [1.3, 3, 4, 4.4], less: 0 },
    { box: "key", b: "Report **E, V and M,** not only the total. **8 or lower:** the client usually **cannot protect their airway**." }], src: "From Table 30.2. Source: Teasdale and Jennett (1974).",
    n: `The total runs from 3 to 15. "GCS 13" could be E3 V4 M6 (drowsy, confused, obeys) or E4 V3 M6 (awake, inappropriate words, obeys), which are different problems.

The motor score is the most powerful single predictor and the most reliable sign of deterioration. Score the best motor response from the better limb, and record any right and left difference separately.

A GCS of 8 or lower is commonly used to define severe brain injury (Carney et al., 2017). Intubation is considered for a GCS of 8 or lower, loss of protective airway reflexes, or rapidly falling consciousness.

The GCS-Pupils score subtracts the number of pupils that do not react to light (0, 1 or 2) from the GCS total. A GCS of 6 with one non-reactive pupil is a GCS-P of 5 (Brennan et al., 2018).` });
  S({ k: "30.1 Glasgow Coma Scale", t: "Same steps every time, so scores match", split: .58, max: 21, left: [
    { steps: ["**Check** for anything that interferes", "**Observe** before you speak or touch", "**Stimulate in steps:** normal voice, louder voice, then pressure", "**Rate the best response** for each part"] }], right: [
    { box: "key", h: "Cannot be tested?", b: "Write **“V = NT, intubated”**. A score of 1 means **nothing interfered** and the client **still did not respond**." },
    { box: "safety", h: "Pressure", b: "**Trapezius squeeze.** Not a sternal rub: it can bruise. **Stop at the best response.**" }], src: "From section 30.1 of the chapter.",
    n: `Things that interfere: an endotracheal tube or tracheostomy, swollen eyelids, sedatives or neuromuscular blockers, hearing loss, a language barrier, aphasia, or a spinal cord injury.

A trapezius squeeze is central pressure, so it shows whether the client localizes. A fingertip stimulus can trigger a spinal reflex that looks purposeful.

Before this slide, ask chapter question 28: put the steps in order.` });
  d.q("q9", { k: "Check your understanding", t: "Score this client", why: [["B", "**E2 + V3 + M5 = 10.** Eyes to pressure, single words, hand reaches toward the squeeze"], ["Not A", "Scores the motor response as **flexion (M4)**"], ["Not C", "Scores eye opening **to sound (E3)**"], ["Not D", "Scores **E3 and V4.** Words without conversation are V3"]],
    n: `Give students one minute to write E, V and M separately before they add. Then compare in pairs.`,
    na: `Localizing means bringing a hand toward a central stimulus. Ask the class to say the score aloud the way they would at handover: "GCS 10: E2, V3, M5."` });
  S({ dark: true, k: "30.1 Clinical judgment · Mrs. Varga, 0300", t: "Two points lower than last evening", max: 22, body: [
    { table: [["", "Evening", "0300"], ["GCS", "E4 V5 M6 (15)", "**E3 V4 M6 (13)**"], ["What you see", "Alert, oriented", "**Opens eyes to her name; confused about where she is;** obeys commands"]], w: [2.8, 3.8, 5.8], less: 0 },
    { p: "Ilse Varga, 81, was admitted **after a fall** at her retirement residence." },
    { box: "ask", b: "What do you check in the next few minutes? Can this wait for morning rounds?" }],
    n: `Points to listen for: check capillary glucose and SpO₂, assess pupils and limb strength, review the medication record and anticoagulant use, and prepare an SBAR report. An intracranial bleed is the most dangerous possibility and cannot be ruled out at the bedside.

Her glucose is 6.2 mmol/L and SpO₂ 95%. The nurse reports to the most responsible provider immediately rather than waiting for morning rounds, and anticipates an urgent CT scan. Repeat checks at the ordered frequency; any further drop is escalated, for example with a rapid response call.

NICE (National Institute for Health and Care Excellence, 2023) lists signs that need urgent reassessment by the supervising doctor. They include a sustained drop of even one point lasting 30 minutes or more, with greater weight given to a drop in the motor score; three or more points in eye or verbal response; or two or more points in motor response. In practice, report any downward change in GCS, any new pupil abnormality and any new weakness promptly.` });
  S({ k: "30.2 Pupils", t: "One pupil that is newly larger is an emergency", split: .56, max: 21, left: [
    { ul: ["In dim light: **size in mm, shape, equal, reaction**", "The **lit pupil** constricts, and so does **the other one**", "A swelling mass squeezes **cranial nerve III** on the **same side:** sluggish, then dilated and oval, then **fixed**"] },
    { box: "safety", h: "Drowsy, with a new one-sided dilated or sluggish pupil?", b: "**Escalate immediately.**" },
    { box: "key", h: "Check the chart, but do not delay", b: "**Eye drops, eye surgery, a prosthetic eye,** a long-standing difference" }], right: [{ fig: "f5" }], src: "From section 30.2 and Table 30.4 of the chapter.",
    n: `Constriction of the lit pupil is the direct response; constriction of the other pupil is the consensual response. Normal pupils are round, equal and usually 2 to 5 mm across.

The numbered steps in the picture: 1, light is shone on one eye only; 2, signals reach both sides of the midbrain; 3, both sides are stimulated; 4, the right and left oculomotor nerves constrict both pupils.

Both pupils fixed and dilated: emergency response; review recent medications such as atropine [anticholinergic], and support the airway and circulation. Small pinpoint pupils on both sides: damage to the pons or an opioid effect. Check the respiratory rate and recent opioid doses, for example hydromorphone [opioid agonist], and consider naloxone [opioid antagonist] per protocol.

Weak cough, absent gag, or a wet or hoarse voice means a high aspiration risk: keep NPO and request a swallowing assessment. Nurses do not perform the "doll's eyes" test.

Then try chapter question 12.` });
  S({ k: "30.2 Motor function and reflexes", t: "Compare right with left, every time", split: .6, max: 21, left: [
    { table: [["Finding", "What it suggests"], ["**Pronator drift**", "Subtle weakness: lesion in the **opposite** hemisphere"], ["**Abnormal flexion** (M3): arms drawn in", "Damage **above** the brainstem"], ["**Extension** (M2): arms straight, turned in", "**Midbrain or upper pons;** worse outlook"], ["**Babinski sign** in an adult", "Upper motor neuron lesion"]], w: [4, 4.4], less: 0 },
    { box: "safety", h: "Report immediately", b: "**Withdrawal to posturing, or flexion to extension**" }], right: [{ fig: "f6" }], src: "From section 30.2 and Table 30.4 of the chapter.",
    n: `The neuro check includes level of consciousness and GCS, pupils, strength of all four limbs, and vital signs, repeated at the ordered frequency.

Grade strength from 0 to 5: 0 is no contraction, 1 a visible contraction, 2 movement but not against gravity, 3 movement against gravity but not resistance, 4 movement against some resistance, and 5 full strength. Grasping can be a reflex, so always ask the client to let go as well. For drift, both arms are held straight out, palms up, eyes closed, for 20 to 30 seconds; a weak arm drifts down and turns palm-down. Report new drift as a focal deficit, and assess speech and face for signs of stroke.

Going from localizing to flexion or extension posturing needs immediate escalation; protect the airway. The Babinski sign is normal in infants. Report a new finding.

Vital signs change late in raised ICP. Papilledema, a swollen optic disc seen by the provider, develops over time, so its absence does not rule out an acute rise.` });

  d.part("Tests");
  S({ k: "30.3 Canadian CT Head Rule", t: "Who needs a CT after a minor head injury?", max: 20, big: true, body: [
    { cards: [{ h: "High risk: any one", c: "accent2", b: ["**GCS lower than 15** two hours after injury", "Suspected **open or depressed** skull fracture", "Any sign of **basal skull fracture**", "**Vomiting two or more times**", "**Age 65 or older**"] }, { h: "Medium risk: any one", c: "accent4", b: ["**Amnesia** for events 30 minutes or more before the impact", "**Dangerous mechanism:** pedestrian struck, ejected from a vehicle, fall of about 1 metre or five stairs"] }], dot: true },
    { box: "safety", h: "The rule does not apply to", b: "**Anticoagulant or bleeding disorder. Under 16. GCS below 13. Obvious open skull fracture.** Assess and image on clinical grounds." }], src: "From Table 30.5. Source: Stiell et al. (2001).",
    n: `Minor head injury here means blunt trauma with loss of consciousness, amnesia or disorientation, and a GCS of 13 to 15. Non-contrast CT is the first imaging test for almost every acute neurologic change.

Signs of a basal skull fracture: blood behind the eardrum, "raccoon eyes," cerebrospinal fluid leaking from the ear or nose, and bruising behind the ear (Battle sign). On darker skin, the bruise may show as an area darker than the skin nearby; compare both sides and feel for swelling and tenderness. With these signs, avoid nasal tubes and nasotracheal suctioning. Report any clear fluid leaking from the nose or ear.

A client taking an anticoagulant is managed more cautiously, because even a small bleed can keep expanding.

Before this slide, ask chapter question 13.` });
  S({ k: "30.3 Clinical safety", t: "Lumbar puncture: has the imaging been reviewed?", max: 21, body: [
    { fig: "f7" },
    { box: "safety", h: "Confirm with the provider before it begins, if there is", b: "**Decreased consciousness, a new focal deficit, papilledema or a recent seizure.** Removing fluid from below can pull brain tissue **down onto the medulla**." }], src: "From the Clinical Safety box in section 30.3.",
    n: `Lumbar CSF drainage is contraindicated in a client with a mass lesion, such as a brain tumour, or with non-communicating hydrocephalus. Imaging usually comes first when raised ICP is suspected. The herniation this can cause is called tonsillar. In suspected bacterial meningitis, imaging must not delay treatment: blood samples are taken and the prescribed antibiotics are given first. Tell the provider about an anticoagulant, a prolonged INR or a low platelet count.

Afterward, check the site for leakage or bleeding, monitor neurologic status, and watch for a headache that worsens on sitting up and eases on lying flat.

Other tests: treat a glucose below 4.0 mmol/L immediately and report one above 11.0. Report low sodium. Report a prolonged INR or aPTT, or platelets below 150, before any procedure. Do not put decreased consciousness down to intoxication until a brain injury has been excluded. Electroencephalography can show seizures without visible jerking, in a client who simply stays drowsy or confused. Before MRI, complete the agency safety screen for metal and devices.

Before this slide, ask chapter question 14 (RN).` });

  d.part("Pressure and its causes");
  S({ k: "30.4 Monro–Kellie doctrine", t: "A rigid box with three things inside", split: .56, max: 21, left: [
    { ul: ["**Brain, blood and cerebrospinal fluid.** If one grows, another must shrink, or **pressure rises**", "**Fluid and venous blood** can move out. The room gained is **small**", "**Once the reserve is used up,** a cough, a suction pass or a fever causes a **large rise**"] },
    { box: "safety", b: "A **normal reading** or a well-looking client **does not mean the danger has passed**." }], right: [{ fig: "f4" }], src: "From section 30.4 of the chapter. Source: Pinto and Adeyinka (2025).",
    n: `In the picture, the fluid is blue: in the ventricles and in a thin layer around the brain and spinal cord. The adult brain makes about 400 to 600 mL of cerebrospinal fluid (CSF) a day, but the skull holds only about 150 mL of CSF at a time (Margetis & Baker, 2025). Production continues whether or not absorption keeps pace.

Normal adult ICP is roughly 7 to 15 mmHg when lying flat. A slowly growing tumour may become large before symptoms appear. An arterial bleed can overwhelm compensation quickly.

Compliance is the change in volume the skull can accept for a given change in pressure. This is why care is spaced out, and why analgesia, sedation and careful positioning matter.

Going Deeper, RN required and PN optional: if ICP now takes several minutes to recover after routine care, compliance is falling, even if the resting ICP still looks acceptable. Report it.` });
  S({ k: "30.4 Cerebral perfusion pressure", t: "Low blood pressure hurts the brain too", max: 21, body: [
    { box: "key", h: "Cerebral perfusion pressure (CPP)", b: "**CPP = MAP − ICP.** MAP = (systolic BP + 2 × diastolic BP) ÷ 3" },
    { table: [["Blood pressure", "MAP", "ICP", "CPP"], ["120/70", "87", "12", "**75**"], ["120/70", "87", "**30**", "**57:** brain underperfused"]], w: [3.2, 2.4, 2.4, 4.4], less: 0 },
    { box: "safety", h: "Every nurse", b: "**Report a falling blood pressure or level of consciousness at once.**" }], src: "From section 30.4 of the chapter.",
    n: `MAP is mean arterial pressure. Blood flows into the brain only if the pressure pushing in is greater than the pressure pushing back. In severe brain injury, the prescriber sets each client's ICP and CPP targets.

Going Deeper, RN required and PN optional. A client has 104/56 mmHg and an ICP of 24. MAP is 72, so CPP is 48. First check that the transducer is levelled and zeroed correctly. Then look for causes you can correct: pain, poor head position, a full bladder, ventilator asynchrony, fever. Notify the provider. Injured brain often loses autoregulation, so ICP and MAP are always read together.

Advanced, optional for PN students: in severe traumatic brain injury, the Brain Trauma Foundation recommends treating ICP above 22 mmHg and a CPP target between 60 and 70 mmHg (Carney et al., 2017).

Then try chapter question 15 (RN).` });
  S({ k: "30.4 Secondary brain injury", t: "Prevent the second injury", max: 22, body: [
    { cards: [{ h: "Supply and glucose", c: "accent2", b: ["**Hypotension**", "**Low oxygen**", "Low or high **glucose**"] }, { h: "Too much volume", c: "accent4", b: ["**High carbon dioxide**", "**Low sodium**", "**Bent or turned neck,** tight ties or collar"] }, { h: "Too much demand or strain", c: "accent3", b: ["**Fever**", "**Seizures**", "**Pain, agitation, coughing**"] }], dot: true },
    { box: "key", b: "The first injury is **done at the moment of impact or bleed**. The second develops over **hours and days**, and **much of nursing care prevents it**." }], src: "From section 30.4 of the chapter.",
    n: `High carbon dioxide widens the vessels and raises ICP. Too low a carbon dioxide narrows them and causes ischemia. Low sodium lets water shift into brain cells and worsens edema. High pressure in the chest also blocks venous outflow.

Ask the class to name one nursing action for each item.` });
  S({ k: "30.5 Causes", t: "Four kinds of swelling, four treatments", max: 20, big: true, body: [
    { table: [["Edema", "What happens", "Treatment"], ["**Vasogenic:** tumour, abscess, meningitis, contusion", "Leaky blood–brain barrier", "**dexamethasone** [corticosteroid] if from a **tumour**"], ["**Cellular:** ischemic stroke, hypoxia, severe brain injury", "Cells lose their pump and swell", "Oxygen and perfusion. **Corticosteroids do not help;** avoided in head injury"], ["**Osmotic:** sodium falls fast", "Water moves into the brain", "**Avoid hypotonic fluids;** correct sodium at prescribed rates"], ["**Interstitial:** obstructive hydrocephalus", "Fluid forced out of the ventricles", "**Drain or shunt**"]], w: [4.4, 3.4, 4.6], less: 0 }], src: "From Table 30.8. Source: Ota and Singh (2026), for more than one type at once.",
    n: `More than one type is often present at once. Osmotherapy is used for acute crises in vasogenic and cellular edema. In a large trial of adults with head injury, methylprednisolone [corticosteroid] increased the risk of death (Roberts et al., 2004).

Hydrocephalus is a build-up of cerebrospinal fluid. In the obstructive type, flow is blocked inside the ventricles. In the communicating type, fluid is not reabsorbed properly, for example after meningitis. Acute obstruction can raise ICP within hours. A blocked or infected shunt is also urgent: report headache, vomiting, drowsiness, a seizure, fever or redness over the tubing at once.

Brain tumours cause headache that is often worse on waking or with coughing and straining, nausea and vomiting, seizures, personality change and focal deficits, usually over weeks. A brain abscess grows faster and often comes with fever.` });
  S({ k: "30.5 Intracranial hematomas", t: "Lens or crescent, minutes or weeks", max: 19, big: true, split: .6, left: [
    { table: [["", "Epidural", "Acute subdural", "Chronic subdural"], ["**Source**", "**Artery**", "Bridging veins", "Bridging veins, **slow ooze**"], ["**Time**", "**Minutes to hours;** may seem well first", "Hours", "**Weeks**"], ["**Treatment**", "**Emergency** craniotomy", "Craniotomy or craniectomy", "Burr-hole drainage"]], w: [1.9, 2.4, 2.2, 2.2], less: 0 },
    { box: "safety", h: "Older adult, new confusion or unsteadiness", b: "**Ask about falls and anticoagulants.** The injury may be forgotten. It is easily mistaken for **dementia or delirium**." }], right: [{ fig: "f9" }], src: "From Table 30.9 and section 30.5 of the chapter.",
    n: `The picture is an acute subdural hematoma. Single arrows mark the crescent over the client's left hemisphere, which is on the right side of the image; double arrows mark the midline shift. An epidural hematoma is lens-shaped.

The classic epidural story, though not universal, is a brief loss of consciousness, a lucid interval when the client seems well, then rapid deterioration.

With age the brain shrinks and stretches the bridging veins, and there is more space in the skull, so a subdural hematoma can grow larger before it causes symptoms. Heavy alcohol use also raises the risk. Take every fall in an older adult seriously, and advocate for imaging when a change is unexplained.

Before this slide, ask chapter question 26. Then try question 27 (RN): Anna Kowalczyk, 82, who takes warfarin.` });
  S({ k: "30.5 Equity and cultural safety", t: "Hours from a scanner, and a harmful assumption", max: 22, body: [
    { stat: "About 1.84 times", b: "the Quebec rate: brain injury needing **hospital admission** in the **Cree communities of Eeyou Istchee**" },
    { cards: [{ h: "Distance is a safety issue", c: "accent3", b: ["CT and neurosurgery may be **many hours by air**", "Early recognition, **accurate trends** and clear SBAR can decide the outcome"] }, { h: "Do not assume alcohol", c: "accent2", b: ["This stereotype has **delayed diagnosis** for Indigenous clients", "**Assess every client fully.** Offer interpreters"] }], dot: true }], src: "Source: Lasry et al. (2016), for the rate. Other points from the Canadian Context box in section 30.5.",
    n: `Factors linked to this risk include rural location with less access to health services, substandard living conditions, and marginalization that followed the loss of land and forced attendance at residential schools (Zeiler & Zeiler, 2017).

Invite family and community supports, including Indigenous patient navigators and Elders, where the client wishes.

Prevention: falls (footwear, home hazards, sedating medications, vision loss), helmets and seat belts, and controlled blood pressure. A blood thinner is never stopped without the prescriber. Chapter question 17 covers this teaching.` });

  d.part("Signs and escalation");
  S({ k: "30.6 Early and late signs", t: "Act on the early signs", max: 21, body: [
    { cards: [{ h: "Early: the cortex is struggling", c: "accent4", b: ["**More drowsy,** restless or slightly confused", "**Headache worse on waking,** coughing or straining", "**Vomiting,** sometimes without nausea", "**New drift;** trouble finding words"] }, { h: "Late: the brainstem is compressed", c: "accent2", b: ["GCS falling toward **coma**", "**Fixed, dilated pupil**", "**Abnormal flexion or extension**", "**Cushing triad:** rising systolic with widening pulse pressure, slowing heart rate, irregular breathing"] }], dot: true },
    { box: "safety", h: "Cushing triad", b: "**Call a rapid response or code. Do not lower the blood pressure without a provider order:** it is keeping blood flowing to the brain." }], src: "From Table 30.10 and section 30.6 of the chapter.",
    n: `By the time a fixed, dilated pupil develops, herniation may already be under way.

For early signs: do a full GCS-P, check glucose, SpO₂ and recent sedatives, and report any drop. Raise the head of the bed about 30 degrees, give analgesia and an antiemetic as prescribed, prevent straining, and position on the side if consciousness is reduced.

Infants and young children: a tense or bulging fontanelle, irritability, poor feeding, a high-pitched cry and vomiting are warning signs. Chronic raised ICP can show as a growing head circumference. Bradycardia is especially concerning in children.

Before this slide, ask chapter question 29.` });
  S({ k: "30.6 Brain herniation", t: "Tissue shifts to where the pressure is lower", split: .56, max: 20, big: true, left: [
    { table: [["Type", "Key signs at the bedside"], ["**Uncal**", "**Dilated pupil on the side of the lesion,** then falling consciousness, weakness **usually opposite**"], ["**Central**", "Steady decline, **small then mid-size pupils,** cyclic breathing, posturing"], ["**Tonsillar**", "**Stiff neck, Cushing triad,** irregular breathing, then **apnea and cardiac arrest**"], ["**Upward**", "Rapid decline, vomiting, abnormal eye movements"]], w: [1.8, 5.6], less: 0 }], right: [{ fig: "f10" }], src: "From Table 30.11 of the chapter.",
    n: `In the picture, follow the arrows. Uncal: over the edge of the tentorium. Central: straight down. Tonsillar: through the opening at the base of the skull. Cingulate (subfalcine): under the midline fold; it is the most common type and shows as midline shift on CT. Transcalvarial: out through a skull defect.

Upward herniation can be triggered by draining cerebrospinal fluid from above too quickly.

Students do not need to name the type to act. A new pupil change, posturing or the Cushing triad calls for an immediate response whatever the type.` });
  S({ k: "30.6 When to escalate", t: "A downward trend is never just charted", max: 19, big: true, body: [
    { table: [["Finding", "Who to call"], ["**Any 1-point drop in GCS,** especially motor. New or worse **headache, vomiting, confusion or agitation**", "**Most responsible provider, immediately, with SBAR.** Prepare for urgent CT"], ["Drop of **2 or more in motor,** or **3 or more in eye or verbal.** New **unequal or sluggish pupil,** new **limb weakness, seizure**", "**Rapid response team** or agency emergency pathway. **Stay.** Airway equipment"], ["**Fixed dilated pupil, posturing, Cushing triad, irregular breathing or apnea. GCS 8 or lower, or loss of airway reflexes**", "**Code or rapid response, immediately.** Support airway and breathing"]], w: [7, 5.4], less: 0 }], src: "From Table 30.12. Source: National Institute for Health and Care Excellence (2023), for the 2- and 3-point drops.",
    n: `Follow your agency's policy. Increase the frequency of neuro checks as ordered. For the last row, anticipate emergency osmotherapy, brief hyperventilation by the airway team, and emergency imaging or surgery.

A spontaneous drop of one point or more in the motor score, a new pupil change, a new focal motor deficit, or signs of herniation or the Cushing triad each calls for an immediate provider response (Hawryluk et al., 2019).

Then try chapter question 32 (RN): which of four clients does the nurse assess first?` });
  S({ dark: true, k: "Harold Mercer · step-down unit, 1730", t: "“He's really sleepy all of a sudden”", max: 20, big: true, body: [
    { table: [["", "1530", "1630", "1730"], ["GCS", "E4 V4 M6 (14)", "E4 V4 M6 (14)", "**E3 V3 M5 (11)**"], ["Pupils, left / right", "3 brisk / 3 brisk", "3 brisk / 3 brisk", "**5 sluggish** / 3 brisk"], ["Strength", "5/5", "5/5", "**Right arm 4/5, drift**"], ["Blood pressure", "154/82", "160/80", "**172/70**"], ["Heart rate", "82", "76", "**58**"], ["Resp. rate", "16", "16", "**14, slightly irregular**"]], w: [3, 3, 3, 3.6], less: 0 },
    { box: "ask", b: "Which changes matter most? What do you do first? What would be harmful?" }],
    n: `His daughter called the nurse. SpO₂ is 95% and glucose 7.1 mmol/L.

Answers (chapter questions 3 to 7, RN): the falling GCS, the widening pulse pressure (80 to 102), the slowing heart rate and the new arm drift. The left mass is pressing on the left oculomotor nerve and the motor pathway: early uncal herniation. Stay with him and call for help: activate the rapid response team and notify neurosurgery immediately using SBAR. Keep the head of the bed at 30 degrees with the head and neck midline, bring airway and suction equipment, and increase checks as ordered. Harmful: lowering the blood pressure without a provider's assessment, lying flat, D5W, or waiting an hour.

At 1745, a bolus of 3% sodium chloride [hyperosmolar crystalloid] is given. At 1805: E2 V2 M4 (8), left pupil 6 mm and non-reactive, 186/64, heart rate 50, respirations 10 and irregular, SpO₂ 92% on room air. Ask: is it working? No (question 8, RN). He needs oxygen, airway protection and emergency surgery now.` });
  S({ k: "30.6 SBAR", t: "Say what changed, and what you need", max: 19, big: true, body: [
    { table: [["", "What the nurse says about Joan Fraser, 81"], ["**Situation**", "“Her **level of consciousness has dropped** and her **right pupil has changed** since the 1400 check.”"], ["**Background**", "“… admitted this morning with a **right subdural hematoma** after a fall. She takes **warfarin** …”"], ["**Assessment**", "“Her GCS has gone from **E4 V5 M6 (15) at 1400 to E3 V4 M5 (12) now** … she has a **new left arm drift** … I am worried that the bleed is getting bigger.”"], ["**Recommendation**", "“**I need you to see her now. I have called a rapid response.** What do you want done before you arrive …?”"]], w: [2.8, 9.4], less: 0 }], src: "From the Clinical Judgment box in section 30.6.",
    n: `The nurse, Priya, is an RN on a neurosurgical step-down unit and calls the neurosurgery resident.

Background, in full: warfarin [vitamin K antagonist anticoagulant] is for atrial fibrillation; vitamin K [vitamin] and prothrombin complex concentrate [coagulation factor replacement] were given at 1100. She is waiting for the operating room.

Assessment, in full: her right pupil is 5 mm and sluggish, the left is 3 mm and brisk. BP is 168/74, up from 148/80 at 1400, heart rate 62, respirations 16.

Who does what: the RN leads assessment and communication and coordinates the response. The RPN continues care for the nurse's other stable clients and helps with monitoring and documentation. The respiratory therapist prepares the airway.` });
  S({ k: "30.6 Scope in practice", t: "Stable for 24 hours, or changing?", max: 20, big: true, body: [
    { cards: [{ h: "RPN, independently", c: "accent5", b: ["**Small, stable chronic subdural hematoma** awaiting outpatient follow-up", "Alert, **GCS 15 and unchanged for 24 hours**", "Routine neuro checks and teaching"] }, { h: "RN care", c: "accent3", b: ["**Expanding hematoma, declining GCS**", "**External ventricular drain,** ongoing osmotherapy", "Rapidly changing **sodium**"] }], dot: true },
    { box: "scope", h: "The RPN consults the RN immediately for", b: "Any **drop in GCS.** New **pupil change, weakness, speech change or seizure. Blood pressure rising while heart rate falls.** Also: new or worse **headache,** new **vomiting, sodium** outside the prescribed range, or **any uncertainty**." }], src: "From the Scope in Practice box in section 30.6. See also College of Nurses of Ontario (2025, 2026b).",
    n: `Before taking on any activity, each nurse confirms their authority, their competence and a practice context that supports it. Both RPNs and RNs are expected to assess clients, and to recognize and respond immediately when a client's condition is deteriorating. When a client becomes unpredictable, care is transferred to the RN.

Unregulated care providers (UCPs): a nurse may assign routine care, such as help with hygiene, only after confirming that the UCP is competent to do it safely for this client, and knows when, how and to whom to report. The nurse keeps responsibility for ongoing assessment.

Practice story: Jordan, an RPN, did the crossword with Mr. Delorme, 79, every morning. He took warfarin and had bumped his head three weeks earlier. On day four his pen "kept wandering." His GCS was still 15, but he was quieter, had a "different" headache, and his right arm drifted. Jordan went straight to Ana, the RN. CT showed a chronic subdural hematoma with fresh bleeding.

Before this slide, ask chapter question 16. Then try question 21.` });

  d.part("Treatment");
  S({ k: "30.7 Basic care", t: "Most of these measures are nursing actions", max: 20, big: true, body: [
    { steps: ["**Head of bed 30 to 45 degrees,** head and neck midline, no tight ties", "**Airway and oxygen:** pre-oxygenate, **keep suction passes brief**", "**Treat pain and agitation** as prescribed", "**Prevent and treat fever**", "**Isotonic IV fluids:** 0.9% sodium chloride. **No D5W or 0.45%**", "**Prevent low blood pressure**", "**Prevent straining** and a full bladder", "**Space out care.** Calm, dim room"], cols: 2 }], src: "From section 30.7 of the chapter. Source: Hawryluk et al. (2019).",
    n: `Avoid sharp hip flexion and the prone position. Keep carbon dioxide in the normal range unless the provider orders otherwise. Acetaminophen [non-opioid analgesic and antipyretic] is used with cooling; respect the maximum daily dose from all sources. Avoid low and high glucose, and low sodium. Isotonic fluid is used unless the prescriber orders otherwise. A prescribed stool softener prevents straining.

Priorities in order: airway and breathing; perfusion of the brain; early detection of deterioration; then preventing spikes in pressure, balancing fluid, sodium and glucose, preventing complications such as seizures, clots and pressure injury, and supporting the family.

Fentanyl [opioid agonist] is high-alert: independent double check for infusions, and hypotension lowers the perfusion pressure.` });
  S({ k: "30.7 Seizure", t: "Stay, time it, turn them", split: .56, max: 22, left: [
    { steps: ["**Stay and call for help**", "**Time** the seizure", "**Clear hard objects;** cushion the head", "Turn the client **onto their side**"] }], right: [
    { box: "safety", h: "Do not", b: "**Restrain the client,** or put **anything in the mouth**" },
    { box: "safety", h: "Emergency treatment", b: "**Longer than 5 minutes,** or **repeats without recovery** in between" }], src: "Sources: Canadian Epilepsy Alliance (n.d.); London Health Sciences Centre (n.d.).",
    n: `The chapter's escalation table also lists a seizure as a reason to call the rapid response team or follow the agency emergency pathway.

After a moderate or severe traumatic brain injury, an anticonvulsant may be ordered for 7 days or less to prevent early seizures. When one is used, levetiracetam [anticonvulsant] is suggested over phenytoin [hydantoin anticonvulsant] (Frontera et al., 2024). The older Brain Trauma Foundation guideline recommended phenytoin (Carney et al., 2017). Infuse phenytoin no faster than 50 mg per minute in adults, with cardiac monitoring, and only with 0.9% sodium chloride; check blood pressure and rhythm during IV loading, follow phenytoin levels, and watch for purple-glove syndrome and drug interactions. Levetiracetam IV: dilute the dose in 100 mL and infuse over 15 minutes (PENDOPHARM, 2021). Watch for mood changes.

Before this slide, ask chapter question 22. Question 25 is a dose calculation.` });
  S({ dark: true, k: "Daniel Okafor · Case 2, day 2", t: "The headache is better, but he feels “wired”", max: 21, body: [
    { cards: [{ h: "On admission", c: "accent4", b: ["Three weeks of **headaches worst on waking;** vomited twice", "**Searching for words;** right grip 4/5", "**4.5 cm left frontal mass** with extensive edema"] }, { h: "Day 2", c: "accent3", b: ["Headache much better, no vomiting", "“**couldn't sleep a wink**”", "**Glucose 13.2** before lunch; no history of diabetes"] }], dot: true },
    { box: "ask", b: "What explains the sleep and the glucose? What must he know before he goes home?" }],
    n: `Mr. Okafor is 52. The provider sees blurred optic disc margins in both eyes. Orders: dexamethasone [corticosteroid] 4 mg every 6 hours, levetiracetam [anticonvulsant] 500 mg twice daily and pantoprazole [proton pump inhibitor] 40 mg daily.

Answers (chapter questions 18 to 20): his symptoms came from the tumour and the edema around it, with the left frontal lesion affecting speech. The high glucose, the insomnia and feeling "wired" are effects of dexamethasone. He must never stop it suddenly (question 24).

Later that afternoon he has a generalized tonic-clonic seizure. After surgery, question 23 (RN) asks which findings need immediate follow-up: clear, watery fluid from the nose; new trouble naming objects with worse arm drift; and urine output of 350 mL/h for 2 hours with a serum sodium of 151 mmol/L.` });
  S({ k: "30.7 Medications", t: "Shrink the edema, reverse the anticoagulant", max: 20, big: true, body: [
    { table: [["Medication", "Check, hold or teach"], ["**dexamethasone** [corticosteroid]: **tumour** edema, **not** traumatic brain injury", "**Glucose,** mood, sleep, infection, stomach. With food, earlier in the day. **Never stop abruptly**"], ["**prothrombin complex concentrate** [coagulation factor replacement]", "For **warfarin** (with vitamin K), **apixaban, rivaroxaban**. Watch for **clots;** check INR"], ["**idarucizumab** [monoclonal antibody reversal agent]", "For **dabigatran**"], ["**desmopressin** [vasopressin analogue]", "Urine output, sodium. **Hold and notify if sodium falls below the prescribed range**"]], w: [5.4, 7], less: 0 },
    { box: "safety", h: "Bleeding in the skull, on an anticoagulant", b: "**Time of the last dose? Send coagulation tests. Give the reversal promptly, as ordered.**" }], src: "From Table 30.14 and section 30.7. On reversal: National Advisory Committee on Blood and Blood Products (2022).",
    n: `Stopping dexamethasone too quickly can cause adrenal insufficiency (Pharmascience Inc., 2023). Experts urge the lowest dose that controls symptoms (Lee & Wen, 2016).

Warfarin [vitamin K antagonist anticoagulant]; vitamin K [vitamin]; apixaban and rivaroxaban [direct oral anticoagulant (factor Xa inhibitor)]; dabigatran [direct oral anticoagulant (direct thrombin inhibitor)]. Warfarin reversal follows agency protocol. When bleeding is in the brain, platelets are transfused if the count is below 100; in other significant bleeding, below 50 (Lafrance et al., 2025; Province of British Columbia, 2023).

Desmopressin is for central diabetes insipidus, on the next slide.

Before this slide, ask chapter question 19.` });
  S({ k: "30.7 Sodium and water", t: "Three disorders the fluid record helps sort out", max: 21, body: [
    { table: [["", "SIADH", "Cerebral salt wasting", "Central diabetes insipidus"], ["**What happens**", "Too much ADH: **water kept**", "Kidneys lose **sodium and water**", "ADH fails: **large, dilute urine**"], ["**Sodium**", "**Low**", "**Low**", "**High**"], ["**Volume**", "Normal or high", "**Low**", "**Low**"], ["**Treatment**", "Often **restrict** fluids", "**Give** sodium and fluid", "Fluid and **desmopressin**"]], w: [2.3, 3.2, 3.4, 3.7], less: 0 },
    { box: "safety", h: "Report promptly, with a serum sodium", b: "**A sudden large increase in urine output** in a client with brain injury" }], src: "From section 30.7 of the chapter.",
    n: `ADH is antidiuretic hormone. SIADH is the syndrome of inappropriate antidiuretic hormone. Injury near the hypothalamus and pituitary often disrupts water balance.

SIADH and cerebral salt wasting both lower sodium and worsen cerebral edema, but they are treated differently. Accurate intake and output and daily weights help the team tell them apart.` });
  S({ k: "30.7 Osmotherapy · Advanced · optional for PN students", t: "Draw water out of the brain", max: 20, big: true, body: [
    { cards: [{ h: "mannitol [osmotic diuretic]", c: "accent3", b: ["**Brisk diuresis:** can cause **low blood pressure** and kidney injury", "**In-line filter.** No visible crystals", "**Hold and notify** if hypotensive or anuric"] }, { h: "3% sodium chloride [hyperosmolar crystalloid]", c: "accent5", b: ["Expands volume: watch for **fluid overload**", "**Sodium every 4 to 6 hours** or as ordered", "**Large or central vein** preferred, per policy"] }], dot: true },
    { box: "safety", h: "Before each dose: latest sodium and osmolality", b: "**Hold and notify if the prescribed limit is reached,** often sodium **155 mmol/L** or osmolality **320 mmol/kg**." }], src: "From Table 30.15. Source: Hawryluk et al. (2019), for the limits.",
    n: `The takeaway for RN students: before each dose of osmotherapy, check the latest serum sodium and osmolality. Every nurse reports at once a sodium outside the prescribed range.

Mannitol is an IV bolus of 0.25 to 1 g/kg; monitor potassium, creatinine and urine output. 23.4% sodium chloride [concentrated electrolyte] is high-alert: reserved for emergencies, central line only, independent double check, stored separately.

The team moves up in tiers: deeper sedation, osmotherapy and drainage first; then changes to ventilation, paralysis and blood pressure support; then barbiturate coma, decompressive craniectomy or mild cooling. Hyperventilation is only a short bridge during herniation. Going Deeper, RN required: it narrows the vessels, which lowers ICP within minutes but also reduces blood flow to injured brain.

Norepinephrine [alpha- and beta-1-adrenergic agonist vasopressor] is high-alert, preferably through a central line, titrated to the prescribed target. Propofol [sedative-hypnotic] can cause hypotension, and high doses over long periods can cause propofol infusion syndrome. Handle it with strict asepsis.

Before this slide, ask chapter question 33 (RN). Then try question 34 (RN).` });
  S({ k: "30.8 External ventricular drain", t: "Clamp before you move, unclamp after", split: .58, max: 20, big: true, left: [
    { steps: ["**Clamp** as agency policy directs", "**Move** the client", "**Re-level** to the **tragus** of the ear", "**Unclamp,** and document both times"] },
    { box: "safety", h: "Report at once", b: "**Drop in consciousness. Cloudy or bloody CSF. Leakage at the site.**" },
    { box: "safety", h: "Never", b: "**Flush the drain,** or change its **prescribed height** without an order" }], right: [{ fig: "f13" }], src: "From the Clinical Safety box and section 30.8 of the chapter.",
    n: `The drain sits in a lateral ventricle. It measures ICP and drains cerebrospinal fluid (CSF) by gravity into the drip chamber on the pole. The neurosurgeon prescribes the height.

Left open while the client sits up or moves, it can drain a large volume in minutes. Left clamped afterward, ICP rises silently. Never leave a drain clamped longer than ordered. Confirm the drain's status aloud at every transfer, transport and handover.

Normal CSF is clear and colourless. Report new or increasing blood, cloudiness, or a sudden change in volume, either a large increase or no drainage. Watch for overdrainage: a sudden large volume, headache or falling consciousness. If the drain is overdraining, clamp it and notify immediately. Keep the system closed, use strict aseptic technique for any access, keep the dressing dry, and watch for fever and neck stiffness.

Advanced, optional for PN students: the zero reference is levelled at the start of each shift, after every position change and before every reading. If ICP stays above the prescribed threshold, often 22 mmHg, for more than a few minutes after you correct the levelling and obvious triggers, notify the provider and begin the ordered protocol.

Before this slide, ask chapter question 30 (RN). Then try question 31 (RN).` });
  S({ dark: true, k: "Harold Mercer · intensive care, postoperative day 1", t: "Which result means stop and call?", max: 20, big: true, body: [
    { table: [["", "0600", "1000", "1400"], ["ICP (mmHg)", "16", "15", "16"], ["CPP (mmHg)", "68", "67", "66"], ["Serum sodium (135–145)", "149", "153", "157"], ["Serum osmolality (285–295)", "308", "316", "324"], ["Drain", "11 mL/h, blood-tinged", "9 mL/h, light pink", "9 mL/h, light pink"]], w: [3.9, 2.9, 2.9, 2.9], less: 0 },
    { p: "3% sodium chloride is running. The order: **hold and notify** if sodium reaches **155 mmol/L** or osmolality reaches **320 mmol/kg**." },
    { box: "ask", b: "What do you do at 1400?" }],
    n: `That evening he had a craniotomy to remove the hematoma, and an external ventricular drain was placed. During a sedation break he opens his eyes to voice and obeys commands with both hands: E3 M6, with V = NT (intubated).

Answer (chapter question 10, RN): sodium of 157 and osmolality of 324 have both passed their limits. Hold the infusion and notify the prescriber. Ask as well whether the infusion is still the right plan: the chapter's tiers advise doses as needed rather than scheduled infusions. An ICP of 16 is below the usual treatment threshold, a CPP of 66 is within the usual target, and the drainage is expected.` });

  d.part("Clients and families");
  S({ dark: true, k: "Harold Mercer · postoperative day 1 · practise in pairs", t: "“Is he out of the woods now?”", max: 23, body: [
    { quote: "Is he out of the woods now?", by: "Mr. Mercer's daughter asks the nurse at the bedside." },
    { box: "ask", h: "Role play", b: "Answer her truthfully. What has improved? What is the team still watching? Swap roles, then compare." }],
    n: `Points to listen for (chapter question 9): say what has improved, such as following commands this morning; say that he still needs very close watching; and ask what worries her most. Do not promise a full recovery, do not tell her not to worry, and do not take away hope without a reason. Offer a conversation with the provider about the outlook.` });
  S({ k: "30.7 Going home after brain surgery", t: "What to do, and when to call 911", max: 20, big: true, body: [
    { cards: [{ h: "At home", c: "accent5", b: ["Skull not replaced? **Helmet whenever out of bed.** Do not lie on that side", "**Seizure medication exactly as prescribed. No driving** until cleared", "**dexamethasone** with food in the morning; **never stop suddenly**", "**Ask before** restarting blood thinners or taking ibuprofen"] }, { h: "Call the surgeon the same day", c: "accent4", b: ["**Redness, swelling or drainage** at the incision", "**38 °C or higher**", "**More swelling** at the skull defect"] }], dot: true },
    { box: "safety", h: "Call 911 or go to the nearest emergency department", b: "**Severe or worsening headache. Vomiting that will not stop. New confusion, unusual sleepiness. Seizure. New weakness, numbness, trouble speaking. Clear fluid** from nose, ear or wound. **Fever with a stiff neck.**" }], src: "From the Patient Education box in section 30.7.",
    n: `In a decompressive craniectomy, a large section of skull is removed and not replaced, so the swollen brain can expand outward. The bone flap is replaced weeks to months later. Do not press on the soft area.

Keep the incision clean and dry, with no creams. The team will explain how to lower the dexamethasone dose. Ibuprofen [NSAID] can increase bleeding. Make the home safer to prevent falls.

Fatigue, trouble concentrating and mood changes are common for weeks to months. Rest, pace yourself, and tell the team if they are not improving.

Before this slide, ask chapter questions 24 and 36.` });
  S({ k: "30.6 Death determined by neurologic criteria", t: "Prepare the family for what they will see", max: 21, body: [
    { cards: [{ h: "Explain", c: "accent3", b: ["**This is death:** brain function has stopped permanently", "The chest still rises because of the **ventilator**", "Limbs may move when touched: a **spinal reflex, not brain function**"] }, { h: "Do", c: "accent5", b: ["**Maintain physiologic support** so the examination can be completed", "Arrange **spiritual care and cultural supports**", "**Notify the donation organization** per provincial policy"] }], dot: true },
    { box: "canada", b: "In Ontario, the hospital notifies **Trillium Gift of Life Network**. Its **specially trained staff** approach eligible families about donation." }], src: "Sources: Shemie et al. (2023); Trillium Gift of Life Network (n.d.).",
    n: `Physicians make the determination. They first confirm the cause and exclude conditions that can mimic it, such as hypothermia, sedating drugs, severe metabolic problems and neuromuscular blockade. The term "brain death" has been replaced by death determination by neurologic criteria.

Never say that the client is "brain dead but still alive." Hospitals notify the network when a patient has died, or before death according to their referral indicators (Halton Healthcare, n.d.). The bedside nurse does not ask the family to decide about donation while explaining the determination.

Before this slide, ask chapter question 35 (RN).` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary. The point about osmotherapy is marked RN.

Closing activity, two minutes: in pairs, give a one-sentence report of a client whose GCS has dropped, using E, V and M.

For next time: Case 1 and Case 2 online, and the practice questions for sections 30.1 to 30.8.`);
  d.closing(["Brennan", "Canadian Epilepsy", "Carney", "College of Nurses of Ontario. (2026b)", "College of Nurses of Ontario. (2025)", "Frontera", "Halton", "Hawryluk", "Lafrance", "Lasry", "Lee, E.", "London Health Sciences Centre. (n.d.)", "Margetis", "National Advisory", "National Institute for Health and Care Excellence. (2023)", "Ota", "PENDOPHARM", "Pharmascience", "Pinto", "Province of British Columbia", "Roberts", "Shemie", "Stiell", "Teasdale, G., & Jennett", "Trillium", "Zeiler"]);
};
