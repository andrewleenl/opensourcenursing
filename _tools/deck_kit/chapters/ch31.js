// Chapter 31. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch31_.*\.pptx$/.test(f));
exports.caps = {
  f3: "Ischemic and hemorrhagic stroke.",
  f4: "Motor and sensory regions of the brain.",
  f6: "The FAST signs of stroke.",
  f8: "Thrombectomy with a stent retriever.",
  f10: "Intracerebral hemorrhage on CT.",
  f11: "Subarachnoid hemorrhage on CT.",
  f12: "Right homonymous hemianopia." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f3", topics: ["Recognizing stroke and TIA", "Acute ischemic stroke: the first hours", "Bleeding strokes", "The stroke unit, recovery and prevention"],
    n: `Welcome to Chapter 31. It builds on the neurologic assessment in Chapter 30.

The picture shows the two main kinds of stroke. On the left, a clot blocks an artery: ischemic stroke, by far the more common type. On the right, a vessel ruptures: hemorrhagic stroke.

We follow Gilles Ouellet, 68, from his kitchen table to discharge, and Nadia Haddad, 49, who has a sudden, explosive headache.

Timing for two hours: recognizing stroke and TIA, about 30 minutes; acute ischemic stroke, about 35; bleeding strokes, about 25; the stroke unit, recovery and prevention, about 30.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Explain how a **blocked or bleeding** vessel injures the brain", "Tell apart **TIA, ischemic stroke and the two bleeding strokes**", "Apply **Canadian stroke recommendations** to nursing care", "Recognize **deterioration,** and escalate with SBAR", "Match the client to the **RPN or RN;** assign care safely", "Plan **culturally safe teaching** for recovery and prevention"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things. TIA is transient ischemic attack.

Going Deeper content is required for RN students and optional for PN students. Advanced content goes beyond entry level, mostly into critical care; PN students are not expected to learn it.

About one-quarter of Canadians living with stroke are younger than 65 (Public Health Agency of Canada, n.d.).` });
  S({ dark: true, k: "Gilles Ouellet · Case 1, 07:40 at home", t: "He cannot answer her, and his right arm hangs limply", max: 21, body: [
    { cards: [{ h: "At the kitchen table", c: "accent2", b: ["**Right side of his mouth droops**", "Denise **last saw him normal at 06:50**", "Paramedics: glucose **6.4**"] }, { h: "In the emergency department, 08:15", c: "accent3", b: ["**Eyes turned to the left.** No meaningful speech", "**Right arm** cannot lift; right leg drifts", "BP **194/106,** heart rate **112, irregularly irregular**"] }], dot: true },
    { box: "ask", b: "Which one fact on this slide decides which treatments he can still be offered? Which side of the brain is affected?" }],
    n: `Mr. Ouellet is 68 and lives about 45 minutes by road from a regional stroke centre. He has hypertension and paroxysmal atrial fibrillation, and was prescribed apixaban [direct oral anticoagulant (factor Xa inhibitor)] and ramipril [ACE inhibitor]. His score on the National Institutes of Health Stroke Scale (NIHSS) is 16. SpO₂ is 95% on room air.

Answers (chapter questions 1 to 3): the time he was last known well, 06:50, decides which treatments can still be offered. The left side of the brain is affected. Eyes turned toward the lesion with no speech are cortical signs, and point to a large blocked artery. Imaging must exclude a hemorrhage before any clot-dissolving drug.` });

  d.part("Recognizing stroke");
  S({ k: "Introduction", t: "Time is brain", max: 23, body: [
    { stat: "1.9 million", b: "neurons lost **every minute** that a large ischemic stroke goes untreated (estimate)" },
    { cards: [{ h: "Core", c: "accent2", b: ["At the centre, cells **die within minutes**"] }, { h: "Penumbra", c: "accent5", b: ["Around it, tissue has **stopped working but can still be saved** for a time"] }], dot: false },
    { box: "key", b: "Around a stroke, **flow follows the blood pressure**. A sudden drop can **enlarge the infarct**." }], src: "Source: Saver (2006), for neurons lost. Other points from the introduction to the chapter.",
    n: `The brain is about 2% of body weight but uses about 20% of the body's oxygen (Claassen et al., 2021), and it stores almost no glucose or oxygen. Every acute stroke treatment aims to save the penumbra. If flow does not return, the core grows outward and takes it over.

The healthy brain keeps its blood flow steady when blood pressure changes. This is autoregulation, and injured tissue loses it. Both hypotension and severe hypertension are dangerous after stroke.

Going Deeper, RN required and PN optional: cerebral perfusion pressure is mean arterial pressure minus intracranial pressure. With 150/80 mmHg and an ICP of 22, it is 81. If an antihypertensive brings the pressure to 110/60, it falls to 55, about a third less. This is why nobody adjusts blood pressure casually after a stroke.` });
  S({ k: "31.3 Recognizing stroke", t: "FAST, and the last time they were well", split: .58, max: 22, left: [
    { ul: ["**F**ace drooping", "**A**rm weakness", "**S**peech difficulty", "**T**ime to call 9-1-1"] },
    { box: "key", h: "Last known well", b: "Woke up with symptoms? It is when they **went to sleep, or were last seen normal,** not when they were found." },
    { box: "canada", b: "Only **16%** of people in Canada know **all three** FAST signs." }], right: [{ fig: "f6" }], src: "Source: Heart and Stroke Foundation of Canada (2024), for the statistic. Other points from section 31.3.",
    n: `One in three people in Canada cannot name any sign of stroke. Every nurse is a stroke educator, in hospital and outside it.

Record the time the client was last known well, because it decides which reperfusion treatments can still be offered. Calling 9-1-1 lets paramedics start the prehospital stroke pathway, and a client likely to have a large blocked artery may go directly to a centre that offers thrombectomy.

New stroke symptoms in an inpatient: activate the in-hospital code stroke. In the community: call 9-1-1.

Children can have strokes, and their signs are often missed. Sudden one-sided weakness or speech change needs the same urgent assessment as in an adult.` });
  S({ k: "31.1 Classifying stroke", t: "Four conditions, opposite treatments", max: 20, body: [
    { table: [["", "What happens", "Think"], ["**Transient ischemic attack (TIA)**", "Brief blockage; **symptoms resolve,** no infarct on imaging", "**A warning,** not a reassurance"], ["**Ischemic stroke**", "An artery is **blocked**", "**Reopen** the artery"], ["**Intracerebral hemorrhage**", "Bleeding **into the brain**", "**Stop** the bleeding, control pressure"], ["**Subarachnoid hemorrhage**", "Bleeding **around the brain,** most often an aneurysm", "**Secure** the aneurysm"]], w: [3.8, 5, 3.9], less: 0 },
    { box: "safety", b: "**A clot-dissolving drug can save an ischemic brain and kill a client who is bleeding.**" }], src: "From section 31.1 of the chapter.",
    n: `Causes of ischemic stroke: plaque in a large artery; a clot from the heart, with atrial fibrillation as the classic source; blockage of a small deep artery, called a lacunar stroke, usually from chronic hypertension or diabetes; and other or undetermined causes.

Intracerebral hemorrhage is the more deadly type and can account for half or more of all stroke deaths (Shoamanesh et al., 2021).

Trauma is the most common cause of subarachnoid hemorrhage overall. This chapter covers spontaneous hemorrhage from a ruptured aneurysm.` });
  S({ k: "31.1 Before any treatment", t: "Rule out the mimic, then image", max: 23, body: [
    { cards: [{ h: "Capillary glucose, every client", c: "accent4", b: ["**Low glucose can mimic a stroke**", "Below 4.0? **Treat now, per protocol,** then **reassess the deficit**", "Deficit still there? **Stroke evaluation continues**"] }, { h: "Brain imaging, before the drug", c: "accent3", b: ["**Only imaging** can tell ischemic stroke from hemorrhage", "**No thrombolytic or antiplatelet** until it has excluded bleeding"] }], dot: true },
    { box: "key", b: "Early CT **may look normal** in ischemic stroke. Its first job is to **exclude hemorrhage**." }], src: "From sections 31.1 and 31.3 of the chapter. On imaging first: Heart and Stroke Foundation of Canada (2020a).",
    n: `Other conditions that can look like a TIA or minor stroke: migraine, a seizure, inner-ear vertigo and fainting (Perry et al., 2022).

Before this slide, ask chapter question 16 (RN): Laura Chen, 58, has type 1 diabetes, sudden right-sided weakness and a glucose of 2.6.` });
  S({ k: "31.1 Localizing the lesion", t: "The artery tells you what to look for", max: 19, big: true, body: [
    { table: [["Artery", "Typical deficits"], ["**Middle cerebral**", "**Face and arm worse than leg.** Eyes turn **toward** the lesion. Usually left: **aphasia**. Usually right: **neglect** of the left side"], ["**Anterior cerebral**", "**Leg worse than arm.** Incontinence, apathy"], ["**Posterior cerebral**", "**Loss of the same half of vision in both eyes.** Memory problems"], ["**Vertebrobasilar**", "**Vertigo, double vision, slurred speech, trouble swallowing, unsteadiness,** crossed signs, falling consciousness"], ["**Small deep** (lacunar)", "**Pure** weakness or **pure** sensory loss. No aphasia, neglect or visual field loss"]], w: [3, 9.4], less: 0 }], src: "From Table 31.3 of the chapter.",
    n: `Motor and sensory pathways cross, so a lesion in one hemisphere causes weakness and sensory loss on the opposite side of the body. A brainstem stroke can cause crossed signs: cranial nerve deficits on the same side as the lesion and limb weakness on the opposite side.

Posterior circulation strokes need special attention. Dizziness, double vision, unsteadiness and slurred speech can be vague, can come and go over more than 48 hours, and are easily mistaken for a mimic. They still need urgent assessment and vascular imaging (Heart and Stroke Foundation of Canada, 2022).

Before this slide, ask chapter questions 12 and 21.` });
  S({ k: "31.1 Left or right hemisphere", t: "Words on the left, awareness on the right", split: .58, max: 20, left: [
    { cards: [{ h: "Left: right-sided weakness", c: "accent3", b: ["Trouble **finding or understanding words**", "**Short sentences, yes/no, gestures, pictures.** Allow time"] }, { h: "Right: left-sided weakness", c: "accent2", b: ["May **ignore the left** and **deny being weak**", "**High fall risk:** supervise transfers"] }], cols: 1, dot: true },
    { box: "safety", b: "**Do not assume** a client with aphasia cannot understand." }], right: [{ fig: "f4" }], src: "From Table 31.4 of the chapter.",
    n: `In most people, including most left-handed people, the left hemisphere controls language. The right hemisphere controls spatial attention and awareness of the body.

In the picture, find Broca's area for producing speech and Wernicke's area for understanding it.

Neglect means ignoring one side of space. Anosognosia means being unaware of the deficit. Place the call bell and personal items where the client can find them, then gradually cue scanning toward the left. Refer clients with aphasia to speech-language pathology.

Gaze deviation, weakness of one whole side, and either aphasia or neglect suggest a large blocked artery. Report the findings precisely, for example "left gaze preference, right hemiplegia and global aphasia, last known well at 06:50."` });
  d.q("q11", { k: "Check your understanding", t: "Keep Mrs. Novak safe", why: [["B", "Items on her **intact side,** where she can find them, and **every transfer supervised**"], ["Not A", "She **denies her weakness,** so she cannot be relied on to know when she needs help"], ["Not C", "Early on, items on the **neglected side may not be found**"], ["Not D", "Neglect and denial make **unsupervised walking a high fall risk**"]],
    n: `Give students 30 seconds alone, then a show of hands.`,
    na: `Scanning toward the left is cued gradually, following the occupational therapist's plan.` });

  d.part("Transient ischemic attack");
  S({ k: "31.2 Transient ischemic attack", t: "The client who “feels fine now” is in danger", max: 21, body: [
    { table: [["Time since symptoms", "What to do"], ["**Within 48 hours,** especially weakness, speech or persistent symptoms", "**Emergency department now,** with brain imaging and stroke care"], ["**After 48 hours**", "**Full evaluation as soon as possible** by a clinician with stroke expertise"]], w: [5, 7.4], less: 0 },
    { cards: [{ h: "Ask", c: "accent3", b: ["**When were you last completely normal?**", "**What happened?** Has it happened before?", "**Atrial fibrillation?** Are you taking your blood thinner?"] }, { h: "Check", c: "accent4", b: ["**Blood pressure, pulse rhythm, glucose**", "Speech, face, arm drift, sensation, **vision**"] }], dot: true }], src: "Source: Heart and Stroke Foundation of Canada (2022), for timing. Other points from section 31.2.",
    n: `A TIA is a brief episode of neurologic dysfunction that resolves completely, with no infarct on imaging. The source of the clot is still there. The median time to the next event is about 24 hours (Perry et al., 2022). Within 4.5 hours it is also an emergency because the client may still be able to receive acute treatment if symptoms return or persist.

Brief vision loss in one eye, like a curtain coming down, signals ischemia from the carotid artery on the same side. Repeated events over hours to days suggest a critically narrowed artery.

Clinicians may be less likely to diagnose TIA or minor stroke in women with atypical symptoms, although women are just as likely to have ischemia (Perry et al., 2022). Take the story seriously.

Before this slide, ask chapter question 14: Mr. Mehta's symptoms were six hours ago.` });
  S({ k: "31.2 Preventing the next stroke", t: "Find the source, then match the treatment", max: 20, big: true, body: [
    { table: [["Source found", "Treatment, once imaging has excluded bleeding"], ["**High-risk TIA or minor stroke,** not from the heart, bleeding risk not high", "**clopidogrel** [P2Y12 inhibitor antiplatelet] **plus ASA** [antiplatelet] for **21 days, then one**"], ["**Atrial fibrillation**", "**Anticoagulant** in place of antiplatelets"], ["**Carotid narrowing of 50% to 99%** on the same side as the brain ischemia", "**Surgery** evaluated without delay; ideally **within 14 days** if stable"]], w: [5.4, 7], less: 0 },
    { box: "teach", h: "Teach before they leave", b: "**Any FAST sign: call 9-1-1, even if it goes away. Do not drive yourself.** Start the new medications today." }], src: "From section 31.2. Source: Heart and Stroke Foundation of Canada (2020b).",
    n: `ASA is acetylsalicylic acid. Antiplatelet therapy should begin within 24 hours of symptom onset, ideally within 12. The two-drug regimen starts with a loading dose; then clopidogrel 75 mg and ASA 81 mg daily for 21 days. An alternative is ASA plus ticagrelor [P2Y12 inhibitor antiplatelet] for 30 days. Longer use of two drugs is not recommended without a specific reason, because bleeding risk rises. Here, minor stroke means an NIHSS of 0 to 3. When atrial fibrillation is the source, an anticoagulant replaces antiplatelets; after a brief TIA with no infarct or hemorrhage on imaging, it may start within the first 24 hours.

Tests: CT with CT angiography, 12-lead ECG, cardiac monitoring for 24 hours or more, and blood work. Check kidney function and contrast allergy history without delaying the scan.

A plain explanation: "A TIA is a warning stroke … The problem that made that clot is still there." The client does not drive until the health care provider says it is safe, and keeps the stroke prevention clinic appointment.

Then try chapter question 15.` });

  d.part("Acute ischemic stroke");
  S({ k: "31.3 Emergency department", t: "What the nurse does in the first minutes", split: .6, max: 21, left: [
    { steps: ["**Last known well** time, and **glucose**", "**CT and CT angiography at once**", "**Measured weight,** in kilograms", "**Two large-bore IV lines,** without delaying the scan", "**Anticoagulant?** Time of the last dose", "**Nothing by mouth**"] }], right: [
    { stat: "30 minutes", b: "or less: target **median** time from the door to the drug" },
    { box: "safety", b: "**Blood work and the ECG must not delay imaging** or the treatment decision." }], src: "Sources: Heart and Stroke Foundation of Canada (2022, 2025a).",
    n: `Ninety percent of treated clients should receive the drug within 60 minutes of arrival. The INR result should not delay thrombolysis unless a clotting problem is suspected, for example with warfarin [vitamin K antagonist anticoagulant]. Contrast allergy and kidney disease do not exclude a client from thrombectomy.

A standardized scale such as the NIHSS is part of the first assessment. It runs from 0 to 42. Give oxygen only if SpO₂ is low.

Priorities in order: airway and oxygen; restore and protect blood flow; detect deterioration early; prevent secondary injury from fever and abnormal glucose; prevent complications and begin recovery.` });
  S({ k: "31.3 Thrombolysis", t: "Two drugs, two doses, both high-alert", max: 21, body: [
    { table: [["", "tenecteplase [thrombolytic]", "alteplase [thrombolytic]"], ["**Stroke dose**", "**0.25 mg/kg,** maximum **25 mg**", "**0.9 mg/kg,** maximum **90 mg**"], ["**How**", "**One** IV bolus over **5 seconds**", "**10%** over 1 minute, **90%** over 60 minutes"], ["**Window**", "**4.5 hours** from last known well", "**4.5 hours** from last known well"]], w: [2.4, 5, 5], less: 0 },
    { box: "safety", h: "Before the dose", b: "**Measured weight. Independent double-check. BP below 185/110 mmHg:** if higher, **hold and notify**. These are **not** the cardiac doses." }], src: "Source: Heart and Stroke Foundation of Canada (2025a), for doses. From Table 31.10 and section 31.3.",
    n: `Both are thrombolytics (tissue plasminogen activators). For a client who weighs 80 kg, an estimated weight that is 20 kg too high means a 25% overdose of a drug that causes brain hemorrhage. Use a measured weight whenever possible. Some Canadian protocols give tenecteplase from a weight-band table, for example 22.5 mg for 80 to 89 kg (Alberta Health Services, 2024): follow the order and your site's protocol.

Thrombolytics are not routinely given to clients taking a direct oral anticoagulant. Any bleeding on brain imaging, or any active bleeding, excludes a thrombolytic. The nurse's history also covers a previous intracranial hemorrhage, a stroke or serious head or spinal injury in the past 3 months, major surgery in the past 14 days and anticoagulant use; the stroke physician weighs these (Alberta Health Services, 2024). Treatment beyond 4.5 hours may be considered with advanced imaging and a stroke physician.

Checks after tenecteplase, and the same for alteplase with close observation of the infusion (Alberta Health Services, 2024): neurologic checks and vital signs every 15 minutes for 2 hours, every 30 minutes for 6 hours, every hour for 16 hours, then every 4 hours for 48 hours. No anticoagulant or antithrombotic for 24 hours, until follow-up imaging excludes hemorrhage. Avoid unnecessary arterial punctures, IM injections and catheter insertion.

Labetalol [alpha- and beta-adrenergic blocker] is commonly used to lower BP: hold for a heart rate below 60 or symptomatic bradycardia, heart block or acute bronchospasm, and avoid overshooting. After each labetalol dose, check blood pressure and heart rate every few minutes until stable. Hydralazine [direct vasodilator] is an alternative: watch for reflex tachycardia, and reassess neurologic status after each dose.

Before this slide, ask chapter question 4 (RN). Then try question 5 (RN), a dose calculation.` });
  S({ k: "31.3 Clinical safety", t: "Stop, look, call", max: 21, body: [
    { box: "safety", h: "During or after thrombolysis", b: "**Sudden severe headache. Vomiting. Rising blood pressure. A worse neurologic exam.**" },
    { steps: ["**Stop** the infusion if it is running", "**Call the stroke physician at once**", "Prepare for an **emergent CT**"] },
    { box: "safety", h: "Watch the airway: tongue or lip swelling, a changing voice, stridor", b: "**Stop the infusion if running. Call the rapid response team.** More often in clients who take **ACE inhibitors**." }], src: "From the Clinical Safety box and Tables 31.10 and 31.11.",
    n: `These signs suggest bleeding into the brain. If CT shows hemorrhage, a complete blood count, INR and type and crossmatch are drawn. An increase in NIHSS of more than 4 points is a common protocol trigger (Alberta Health Services, 2023, 2024).

Orolingual angioedema is treated with diphenhydramine [first-generation antihistamine] and famotidine [H2 receptor antagonist] as ordered. A glucocorticoid may also be ordered. Epinephrine [alpha- and beta-adrenergic agonist] is reserved for life-threatening angioedema (Heart and Stroke Foundation of Canada, 2025a).

Before this slide, ask chapter questions 18 and 19 (RN).` });
  S({ k: "31.3 Blood pressure", t: "High can be helpful: know the client's number", max: 21, body: [
    { table: [["Situation", "Canadian recommendation"], ["**Thrombolysis candidate**", "**Below 185/110** before, during and for the **next 24 hours**. Some protocols: below 180/105"], ["**Not a candidate,** systolic up to 220", "**Do not treat routinely:** it may be supporting flow"], ["**Not a candidate,** systolic **above 220** or diastolic **above 120**", "May be lowered by **about 15%, no more than 25%,** over **24 hours**"]], w: [5, 7.4], less: 0 },
    { box: "safety", b: "**Avoid rapid drops.** Report a pressure above the target, **or below the client's prescribed lower limit**." }], src: "From Table 31.9. Source: Heart and Stroke Foundation of Canada (2022).",
    n: `Injured tissue has lost its ability to keep flow steady, so a sudden fall in pressure means less blood to the penumbra. The lower target of below 180/105 is from Alberta Health Services (2024), and it is the order in Case 1. Follow the written order.

Long-term blood pressure medication is started or adjusted before discharge.

Before this slide, ask chapter question 17 (RN): Mr. Fraser, 204/112, not eligible for treatment.` });
  S({ k: "31.3 Endovascular thrombectomy", t: "Pulling the clot out of a large artery", split: .6, max: 21, left: [
    { ul: ["For **disabling stroke** from a **large blocked artery**", "Screened up to **24 hours** from last known well", "Thrombolysis is given to eligible clients **while the team prepares**. Neither waits for the other"] },
    { box: "safety", h: "Swelling or hematoma at the site, or a cold, pulseless limb", b: "**Expanding hematoma: manual pressure above the puncture site.** Notify the **interventional team and most responsible provider immediately**." }], right: [{ fig: "f8" }], src: "Source: Heart and Stroke Foundation of Canada (2025a). Escalation from Table 31.11.",
    n: `In the picture, from top to bottom: the clot blocks the artery; the mesh opens inside the clot; the mesh and clot are pulled out together.

Those within 6 hours are screened for both treatments. Those 6 to 24 hours out are screened for urgent advanced imaging and treatment. Eligible clients were independent before the stroke. A small infarct core is usually an ASPECTS score of 6 or more; since the 2025 update, selected clients with a moderate core (ASPECTS 3 to 5) may also be offered thrombectomy. Age alone does not exclude a client.

After the procedure, monitor neurologic status, the access site and distal pulses.` });
  S({ dark: true, k: "Gilles Ouellet · acute stroke unit, 13:00", t: "“Can I just give them to him?”", max: 21, body: [
    { cards: [{ h: "This morning", c: "accent5", b: ["**Tenecteplase 08:52.** Artery reopened **10:05** through the right groin", "**NIHSS 16 to 7:** a few words; right arm lifts"] }, { h: "Now", c: "accent2", b: ["Restless. **BP 188/102;** order: below **180/105**", "Groin dressing dry, pulses present. **No swallowing screen yet**"] }], dot: true },
    { box: "ask", b: "Denise holds his missed morning pills and a glass of water. What do you say to her? What do you do about the pressure?" }],
    n: `Heart rate is 104 and irregular, SpO₂ 96%, NIHSS unchanged at 7. He had stopped his apixaban about three weeks ago, after two nosebleeds and because of the cost.

Answers (chapter questions 6 to 8): the fall in NIHSS shows that treatment helped. Treat the blood pressure as the protocol orders and notify the most responsible provider; do not wait an hour. Tell Denise that his swallow must be screened first: if it is weak, pills and water can go into his lungs.

Question 9 (RN) asks which findings at 15:30 would need immediate follow-up: a new headache of 8/10 with vomiting, NIHSS rising from 7 to 12, or a cool, pale right foot with no pulse.` });
  S({ k: "31.3 Red flags", t: "Notify now, or call the team", max: 20, big: true, body: [
    { table: [["Red flag", "Action"], ["**New stroke symptoms**", "**Code stroke, or 9-1-1.** Record last known well"], ["**NIHSS up more than 4. GCS down 2 or more. New headache or vomiting**", "**Stop** any thrombolytic. **Notify the stroke physician or most responsible provider immediately.** Emergent CT"], ["**BP** above target or below the prescribed limit", "**Notify promptly;** treat per protocol"], ["**Stridor, tongue swelling, SpO₂ below 92%,** cannot protect the airway", "**Rapid response or medical emergency team**"]], w: [5.4, 7], less: 0 },
    { box: "key", h: "Days 2 to 5 after a large stroke", b: "**Swelling peaks. A falling level of consciousness: escalate immediately.**" }], src: "From Table 31.11 and section 31.3 of the chapter.",
    n: `The second row applies especially within 24 hours of thrombolysis.

Malignant cerebral edema follows large middle cerebral artery or cerebellar infarcts and can cause herniation. Younger clients are at particular risk. Raise the head of the bed to 30 degrees, keep temperature and glucose normal, and anticipate a neurosurgical opinion; some clients benefit from removing part of the skull to relieve pressure.

Going Deeper, RN required and PN optional: fever, high glucose, low blood pressure and low oxygen all speed the injury. Drugs that block the cascade directly have not proven effective.` });

  d.part("Bleeding strokes");
  S({ k: "31.4 Intracerebral hemorrhage", t: "The bleed can keep growing", split: .6, max: 20, left: [
    { ul: ["**Hypertension** is by far the most important risk factor", "Deficit **worsens over minutes to hours;** **falling consciousness, vomiting, severe headache**", "**Systolic target 140 to 160 mmHg,** set for each client, for the first **24 to 48 hours**"] },
    { box: "key", h: "Nursing priorities", b: "**Airway. Stop the bleeding. GCS, pupils, NIHSS. Head of bed 30 degrees, midline.** Pneumatic compression to prevent clots." }], right: [{ fig: "f10" }], src: "Source: Heart and Stroke Foundation of Canada (2020a), for the target. Other points from section 31.4.",
    n: `Fresh blood is bright on CT. In the picture it fills the ventricles, where it can block the flow of cerebrospinal fluid and cause hydrocephalus. Report a falling level of consciousness at once.

Clinical assessment cannot reliably tell this from an ischemic stroke. Report readings outside the blood pressure target at once. Prepare for intubation if GCS falls. Treat pain and agitation, keep temperature and glucose normal, and avoid low oxygen and high carbon dioxide. Cushing's triad (widening pulse pressure, bradycardia, irregular respirations) is a late sign of herniation.

A cerebellar hemorrhage may present with vertigo, vomiting, headache and inability to walk, and can rapidly compress the brainstem.

Other risks: age, anticoagulants and antiplatelets, heavy alcohol use, stimulants, and brittle vessels in older adults (cerebral amyloid angiopathy). Take a non-judgmental history of substance use.` });
  S({ k: "31.4 Reversing the anticoagulant", t: "“This morning” is not precise enough", max: 19, big: true, body: [
    { table: [["The client was taking", "Recommended reversal"], ["**warfarin** [vitamin K antagonist anticoagulant]", "**Prothrombin complex concentrate** plus **vitamin K 10 mg IV**"], ["**apixaban, rivaroxaban, edoxaban** [factor Xa inhibitor]", "**Prothrombin complex concentrate** 50 units/kg, maximum 3,000 units"], ["**dabigatran** [direct thrombin inhibitor]", "**idarucizumab** 5 g IV, as two 2.5 g boluses"], ["**heparin** IV [anticoagulant]", "Stop now; consider **protamine sulfate**"], ["**ASA, clopidogrel, ticagrelor** [antiplatelet]", "Stop. **Platelets are not recommended** without significant thrombocytopenia"]], w: [5.6, 6.8], less: 0 },
    { box: "safety", b: "**Exact time of the last dose. Do not wait for blood results** when anticoagulant use is known. Then **watch for new clots**." }], src: "From Table 31.13. Source: Heart and Stroke Foundation of Canada (2020a).",
    n: `The drug is stopped immediately in every row. Prothrombin complex concentrate [coagulation factor replacement] for warfarin is dosed per local protocol; recheck the INR as ordered. Vitamin K (phytonadione) [vitamin K] gives lasting reversal once the concentrate wears off. Idarucizumab [monoclonal antibody reversal agent]: the two boluses are given no more than 15 minutes apart. If it is unavailable, the chapter lists alternatives. Protamine sulfate [heparin reversal agent] is given slowly; watch for hypotension and anaphylactoid reactions.

Clopidogrel and ticagrelor are P2Y12 inhibitor antiplatelets. Platelet transfusion may be harmful when the count is normal, so question the order.

After reversal, the reason for the anticoagulant is still there: watch for limb ischemia or a new stroke.

Before this slide, ask chapter questions 28 (RN) and 30.` });
  S({ k: "31.5 Subarachnoid hemorrhage", t: "“The worst headache of my life”", split: .58, max: 21, left: [
    { ul: ["**Thunderclap:** sudden, severe, peaks within **seconds to a minute**", "**Stiff neck, light hurts, vomiting,** brief loss of consciousness", "Often during **exertion or straining**"] },
    { box: "safety", h: "Until the aneurysm is secured, it can bleed again", b: "**Quiet, dim room. Treat pain and nausea. Prevent straining. BP within prescribed limits.**" }], right: [{ fig: "f11" }], src: "From section 31.5 of the chapter.",
    n: `On CT, bright blood fills the spaces around the brainstem; the arrow points to it.

The Ottawa SAH Rule applies to alert clients with a sudden, non-traumatic headache that peaks within an hour and no new neurologic deficit. Investigation is needed if any one is present: age 40 or older; neck pain or stiffness; witnessed loss of consciousness; onset during exertion; thunderclap headache; or limited neck flexion (Perry et al., 2013). If CT is negative but suspicion remains, a lumbar puncture may follow.

Prompt treatment is recommended, preferably within 24 hours (Hoh et al., 2023), by coiling through a catheter or clipping through a craniotomy. Give analgesia while monitoring neurologic status, and avoid heavy sedation. With acetaminophen, stay within the maximum daily dose. Polyethylene glycol 3350 [osmotic laxative] prevents straining; hold for diarrhea.

Before this slide, ask chapter questions 22 and 23.` });
  S({ k: "31.5 After the aneurysm is secured", t: "Watch days 4 to 14", max: 20, big: true, body: [
    { cards: [{ h: "Delayed cerebral ischemia", c: "accent2", b: ["About **30%** of clients", "**New confusion, falling consciousness or a new deficit:** notify neurosurgery **at once**", "Keep fluid volume **normal. Do not restrict fluids** for low sodium"] }, { h: "nimodipine [calcium channel blocker]", c: "accent3", b: ["**60 mg every 4 hours for 21 days**", "Tablets **swallowed whole,** not crushed. No grapefruit juice", "**BP before each dose. Low, for example systolic below 100? Notify before giving**"] }], dot: true },
    { box: "safety", h: "Never IV", b: "**nimodipine is given only by mouth or feeding tube.** IV administration **can be fatal**." }], src: "Sources: Hoh et al. (2023); Laboratoire X.O (2025).",
    n: `Nimodipine [dihydropyridine calcium channel blocker] is started as soon as possible and within 96 hours of the hemorrhage. Do not skip or change a dose on your own. Doses are not given less than 4 hours apart. If the client cannot swallow, do not crush the tablets or change the route on your own: the prescriber and pharmacist decide how the dose is given through a feeding tube.

For delayed cerebral ischemia, a decrease of 2 points or more in GCS is a warning sign. Hydrocephalus is also very common and causes a falling level of consciousness. Low sodium is common, from inappropriate antidiuretic hormone or salt loss through the kidneys. Keep strict intake and output and daily weights, and report a falling sodium or a rising output promptly. Fludrocortisone [mineralocorticoid] may be used; watch for hypokalemia and fluid overload.

Advanced, optional for PN students: for symptomatic delayed cerebral ischemia, raising blood pressure while keeping fluid volume normal can slow its progress. Raising blood pressure to prevent it is not recommended.

Before this slide, ask chapter question 24 (RN). Then try question 35, a tablet calculation.` });
  S({ dark: true, k: "Nadia Haddad · Case 2, day 6 after a ruptured aneurysm", t: "She was alert yesterday", max: 21, body: [
    { table: [["", "Day 4", "Day 5", "Day 6"], ["Serum sodium (135–145)", "136", "132", "**129**"], ["Intake, mL", "2,600", "2,300", "2,100"], ["Urine output, mL", "2,500", "2,900", "**3,200**"], ["Weight, kg", "64.0", "63.2", "**62.0**"]], w: [4.2, 2.8, 2.8, 2.8], less: 0 },
    { p: "**Now:** drowsy, oriented only to person, **cannot lift her right leg**. GCS **15 to 13**. BP 128/74." },
    { box: "ask", b: "What has happened? What does the chart show? What do you do first, and what would make it worse?" }],
    n: `Ms. Haddad is 49. Her headache "hit like a bat" while she lifted weights. The aneurysm was coiled on day 1.

Answers (chapter questions 25 to 27, RN): delayed cerebral ischemia is most likely. She is losing salt and water through her kidneys and is volume depleted: her balance went from +100 mL to −600 mL to −1,100 mL. First, stay with her and call for help. Complete a full neurologic assessment, compare it with the previous one, notify the neurosurgical team at once using SBAR, and prepare for urgent imaging. Check the fluid balance and that her nimodipine doses have been given, and avoid hypotension. Restricting fluids would make it worse; so would holding nimodipine on your own initiative or standing her up to test the leg.` });

  d.part("The stroke unit");
  S({ k: "31.6 Swallowing", t: "Nothing by mouth until the screen is passed", max: 22, body: [
    { box: "safety", h: "Nothing means nothing", b: "**No food, no water, no medications** until the client has **passed** a valid **swallowing screen** done by a trained professional." },
    { cards: [{ h: "Signs of trouble", c: "accent2", b: ["**Wet or gurgly voice,** coughing with drinks", "Food pocketed in the weak cheek", "**Aspiration can be silent**"] }, { h: "What you do", c: "accent5", b: ["Failed? **Speech-language pathology referral**", "**Upright** for all intake; suction available", "**Oral care** after meals and at bedtime"] }], dot: true }], src: "Source: Heart and Stroke Foundation of Canada (2022).",
    n: `The screen is ideally done on the day of admission. One validated tool is the Toronto Bedside Swallowing Screening Test (TOR-BSST); one abnormal item fails the screen. Being able to speak does not prove that the swallow is safe. Oral care prevents aspiration pneumonia; it is not only for comfort. A texture-modified diet is given only as prescribed.

An abnormal screen goes to a speech-language pathologist or other trained dysphagia clinician. ASA may be ordered rectally or by feeding tube if the client cannot swallow.` });
  S({ k: "31.6 Preventing complications", t: "Small routines that save lives", max: 20, big: true, body: [
    { table: [["Risk", "What the nurse does"], ["**Decline**", "**Compare with the last assessment.** Report with SBAR"], ["**Clots**", "**Thigh-high pneumatic compression** from day of admission. **Not** compression stockings"], ["**Fever above 37.5 °C**", "Monitor more, **cool, look for infection**"], ["**Mobility**", "**Short, frequent, supervised.** Avoid **prolonged** activity in the first 24 to 48 hours"], ["**Bladder, skin**", "**Avoid routine catheters.** Prompted toileting. Reposition **at least every 2 hours**"], ["**Shoulder**", "Support it. **Never pull on the weak arm**"], ["**Mood**", "**Screen every client for depression**"]], w: [2.8, 9.6], less: 0 }], src: "Sources: Heart and Stroke Foundation of Canada (2022, 2025c).",
    n: `In the first 24 to 72 hours, decline usually has one of a few causes: bleeding into the infarct, edema, re-occlusion, a new stroke, a seizure, low glucose, low oxygen or infection.

Clots: clients who cannot move one or both legs or cannot walk on their own are at high risk. Compression or drug prevention, with enoxaparin [low-molecular-weight heparin] or unfractionated heparin [anticoagulant], starts on the day of admission unless there is a reason not to, such as hemorrhage. If compression was not started within the first 24 hours, consider a Doppler first. New calf swelling or low oxygen: report immediately, and do not compress a leg with a suspected clot.

Temperature is checked ideally every 4 hours for the first 48 hours. Rehabilitation screening is ideally within 48 hours of admission.

A seizure that does not stop on its own is treated with a short-acting drug such as lorazepam [benzodiazepine] IV. Preventive antiseizure medication after ischemic stroke is not recommended.

Before this slide, ask chapter question 29.` });
  S({ dark: true, k: "Gilles Ouellet · day 3, 14:00", t: "His stroke score is better. Is he?", max: 21, body: [
    { table: [["", "Day 2, 18:00", "Day 3, 06:00", "Day 3, 10:00", "Day 3, 14:00"], ["Temperature", "37.1", "37.4", "37.9", "**38.3**"], ["Resp. rate", "18", "20", "22", "**24**"], ["SpO₂, room air", "95%", "94%", "92%", "**90%**"], ["NIHSS", "6", "5", "5", "4"]], w: [2.8, 2.4, 2.4, 2.4, 2.4], less: 0 },
    { p: "The RPN finds him more tired, with **coarse crackles at the right base**. White cells **14.2**. He is on minced and moist foods and mildly thick fluids." },
    { box: "ask", b: "What explains the trend? When would you have called?" }],
    n: `Answers (chapter question 10): aspiration pneumonia. The improving NIHSS argues against bleeding into the infarct. The temperature passed 37.5 °C at 10:00, which already called for more monitoring, cooling and a search for infection. Report now, reassess his swallow, obtain cultures and a chest X-ray as ordered, and give antipyretics and cooling measures. New crackles, fever and SpO₂ below the target range are RPN consultation triggers.

He is treated and improves over 48 hours.` });
  S({ k: "31.6 SBAR", t: "“Something is different this morning”", max: 19, big: true, body: [
    { table: [["", "What the RPN and RN said about Mr. T., day 3"], ["**Situation**", "“Mr. T., 72 … has a **decreased level of consciousness** and **new loss of movement in his right leg since 07:30**.”"], ["**Background**", "“He received **tenecteplase … and thrombectomy** on admission. His NIHSS was **6** yesterday evening.”"], ["**Assessment**", "“**GCS dropped from 14 to 12. NIHSS is now 11** … I'm concerned about **edema or bleeding into the stroke**.”"], ["**Recommendation**", "“**Please assess him now.** Would you like an urgent CT head? We're keeping him **NPO** …”"]], w: [2.8, 9.4], less: 0 }], src: "From the Practice Story in section 31.6.",
    n: `At 07:30 he was answering yes and no reliably and lifting his right leg. At 09:15 he was harder to rouse and the leg was not moving. The RPN did not give him the breakfast tray, and went straight to Priya, the RN.

Full assessment: BP 168/94, heart rate 88 and irregular, SpO₂ 95%, temperature 37.2, glucose 6.8. The plan until the physician came: head of bed at 30 degrees and neuro checks every 15 minutes.

CT showed swelling around the infarct. Ask the class: what baseline made the change recognizable? Why was holding the tray important?` });
  S({ k: "31.6 Scope in practice", t: "Settled on day 4, or still changing?", max: 20, big: true, body: [
    { cards: [{ h: "RPN", c: "accent5", b: ["**Day 4 or later, minor** ischemic stroke, **stable,** swallowing screen passed, care plan in place", "**Stable** client with a modified diet, bladder and mobility plan"] }, { h: "RN", c: "accent3", b: ["**First 24 hours** after thrombolysis or thrombectomy", "**Fluctuating consciousness,** risk of edema, BP infusion", "Subarachnoid hemorrhage in the **ischemia window;** external ventricular **drain**"] }], dot: true },
    { box: "scope", h: "RPN consultation triggers", b: "Any **decline in consciousness or GCS.** New or worse **deficit.** Severe **headache, vomiting. BP or heart rate** outside parameters. **Low SpO₂, crackles, fever. Failed or uncertain swallowing screen. Seizure. Calf swelling, chest pain. Less predictable than expected**." }], src: "From Table 31.17 and the Scope in Practice box. See also College of Nurses of Ontario (2025, 2026b).",
    n: `Before taking on any activity, each nurse confirms their authority, their competence and a practice context that supports it. The RPN cares for the first client independently with the RN available for consultation, and for the second in collaboration with speech-language pathology, occupational therapy and physiotherapy. Consulting does not hand off accountability: the RPN keeps assessing and documents the consultation and its outcome.

Unregulated care providers (UCPs): before assigning, the nurse confirms that the UCP is competent to do the task for this client and knows when, how and to whom to report. The nurse keeps responsibility for ongoing assessment.

Then try chapter question 34.` });

  d.part("Recovery and prevention");
  S({ k: "31.7 Living with stroke", t: "Match your approach to the deficit", split: .62, max: 19, big: true, left: [
    { table: [["Deficit", "Nursing approach"], ["**Expressive aphasia:** halting speech, understands more", "**Time, yes/no questions, picture board.** Do not finish sentences unless invited"], ["**Receptive aphasia:** fluent, little meaning", "Simple words, **gestures, demonstration**. Watch actions"], ["**Neglect**", "Safety first: **intact side** early on, then cue scanning"], ["**Hemianopia:** half the vision lost in both eyes", "**Turn the head** toward the lost side"], ["**Fatigue, low mood**", "Short sessions with rests. **Screen, refer**"]], w: [3.7, 4.6], less: 0 }], right: [{ fig: "f12" }], src: "From Table 31.18 of the chapter.",
    n: `In the picture, black marks the lost vision: the same right half in both eyes, as after a left posterior cerebral artery stroke.

The brain's ability to rewire itself is greatest in the first weeks and months, and repeated, task-specific practice drives it. A client who practises dressing the weak arm first with nursing support gets far more practice than in a therapy session alone.

Practise in pairs: one person asks for a blanket without speaking; the other uses only yes or no questions and pointing. Then ask what helped.

Dysarthria is slurred speech from weak muscles with language intact. For low mood, an antidepressant such as sertraline [SSRI antidepressant] may be prescribed.

Before this slide, ask chapter questions 31 and 32.` });
  S({ k: "31.7 Secondary prevention", t: "Know the target, and take every dose", max: 20, big: true, body: [
    { table: [["Risk factor", "Target after ischemic stroke or TIA"], ["**Blood pressure**", "**Below 140/90.** Diabetes: **below 130/80**. Hypertension Canada (2025): **systolic below 130**"], ["**Cholesterol**", "**LDL below 1.8 mmol/L,** with a statin, if not from the heart"], ["**Atrial fibrillation**", "**Direct oral anticoagulant** preferred over warfarin. The stroke team sets the **start day**"], ["**Lifestyle**", "**Stop smoking.** Activity, less sodium, less alcohol"]], w: [3.2, 9.2], less: 0 },
    { box: "safety", h: "Anticoagulants are high-alert", b: "**Missed doses leave the client unprotected. Hold and report: black stools, blood in the urine, a fall with a head strike.** Cost a problem? **Tell us**." }], src: "From Tables 31.19 and 31.20. Sources: Heart and Stroke Foundation of Canada (2020b); Goupil et al. (2025).",
    n: `After a small deep stroke, a systolic consistently below 130 is reasonable. Hypertension Canada now recommends a systolic target below 130 mmHg for adults treated for hypertension, if the treatment is well tolerated (Goupil et al., 2025), so a client's prescribed target may be lower than 140/90. Timing of an anticoagulant by severity in the 2020 recommendations: brief TIA without infarct, within 24 hours; minor stroke, about day 3; moderate, days 6 to 7; severe, days 12 to 14. A 2024 trial found no more recurrent strokes or brain bleeds with a start within 4 days than with waiting 7 to 14 days, so the stroke team may set an earlier start date. For any severity, repeat brain imaging before starting if the anticoagulant was delayed beyond 24 hours. The dose of a direct oral anticoagulant depends on kidney function.

Warfarin: INR 2.0 to 3.0; hold and notify for an INR above the prescribed range or bleeding. Statins, such as atorvastatin [HMG-CoA reductase inhibitor (statin)]: report unexplained muscle pain or weakness, or dark urine. ACE inhibitors: watch for angioedema. Diuretics: watch sodium and potassium. Hold blood pressure medication for symptomatic hypotension per parameters.

After an intracerebral hemorrhage, blood pressure control is the cornerstone, and restarting an antithrombotic is an individual decision.

Mr. Ouellet's stroke was moderate, so apixaban is planned for about day 6 or 7, after repeat brain imaging. His LDL is 3.6.

Before this slide, ask chapter questions 11 and 33.` });
  S({ k: "31.7 Equity and cultural safety", t: "Unequal risk, unequal treatment", max: 22, body: [
    { stat: "6.3% versus 11.0%", b: "received **thrombolysis** in Ontario: **First Nations people with diabetes** compared with **other people with diabetes,** once in hospital for stroke or TIA" },
    { cards: [{ h: "Why it matters", c: "accent2", b: ["In many remote communities, the **nursing station** is the only source of health care", "**Recognition there,** and the speed of medevac, can decide the outcome"] }, { h: "What you can do", c: "accent5", b: ["**Ask the client who to involve.** Do not assume", "**Professional interpreters,** not family, for clinical information", "Ask about traditional medicines **without judgment**"] }], dot: true }], src: "Source: Kapral et al. (2020), for thrombolysis. Other points from the Canadian Context box in section 31.7.",
    n: `First Nations people with diabetes were also admitted for stroke or TIA more often, and once admitted were as likely to receive brain imaging and rehabilitation. In Canada, Métis people were about 40% more likely than non-Indigenous people to have a stroke (Balabanski et al., 2024). In 2020, 34% more women than men died from stroke (Heart and Stroke Foundation of Canada, 2024).

People the client wants involved may include extended family or an Elder. Past experiences of racism in health care may shape trust. Include traditional medicines in the plan where safe.

Before this slide, ask chapter question 36.` });
  S({ k: "31.7 Going home after a stroke", t: "When to call 9-1-1, and when to call us", max: 21, body: [
    { box: "safety", h: "Call 9-1-1 immediately. Do not wait to see if it passes", b: "**Any FAST sign. Sudden severe headache. Sudden confusion. Loss of balance or vision. Seizure.**" },
    { box: "scope", h: "Call your health care provider the same day", b: "**Minor new bleeding, such as the gums. Fever or cough with trouble swallowing. New leg swelling.**" },
    { box: "teach", h: "Every day", b: "**All pills, even when you feel well.** Check blood pressure. Follow your **diet texture and drink thickness**. **Do not drive** until assessed. **Low mood is treatable: tell us.**" }], src: "From the Patient Education box and section 31.7.",
    n: `Do not stop or skip doses without talking to the health care provider. If cost is a problem, there may be coverage programs. With an anticoagulant: a soft toothbrush and an electric razor. Go to the emergency department for black stools, blood in the urine, or a fall with a blow to the head.

Sit upright to eat and for 30 minutes after. Driving rules differ by province or territory, so direct clients to their health care provider and licensing authority. Caregivers' own health and support belong in the plan.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: in pairs, explain to a family member why a TIA is an emergency even though the symptoms are gone.

For next time: Case 1 and Case 2 online, and the practice questions for sections 31.1 to 31.7.`);
  d.closing(["Alberta Health Services. (2023)", "Alberta Health Services. (2024)", "Balabanski", "Claassen", "College of Nurses of Ontario. (2026b)", "College of Nurses of Ontario. (2025)", "Goupil", "Heart and Stroke Foundation of Canada. (2020a)", "Heart and Stroke Foundation of Canada. (2020b)", "Heart and Stroke Foundation of Canada. (2022)", "Heart and Stroke Foundation of Canada. (2024)", "Heart and Stroke Foundation of Canada. (2025a)", "Heart and Stroke Foundation of Canada. (2025c)", "Hoh", "Kapral", "Laboratoire", "Perry, J. J., Stiell", "Perry, J. J., Yadav", "Public Health Agency", "Saver", "Shoamanesh"]);
};
