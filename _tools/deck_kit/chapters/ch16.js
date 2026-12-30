// Chapter 16. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch16_.*\.pptx$/.test(f));
exports.caps = {
  f1: "The cardiac conduction system.",
  f3: "Markedly elevated jugular venous pressure in a person with heart failure.",
  f6: "Landmarks for auscultation, seen from the front: the client’s left is on your right. Erb’s point (3rd space, left sternal border) is not marked.",
  f7: "Placement of the six precordial (chest) leads, V1 to V6.",
  f8: "Components of a normal ECG complex.",
  f9: "Normal sinus rhythm, lead II, 6-second strip.",
  f10: "Sinus bradycardia, lead II, 6-second strip.",
  f11: "Sinus tachycardia, lead II, 6-second strip.",
  f13: "Supraventricular tachycardia (SVT).",
  f14: "Atrial flutter.",
  f15: "Atrial fibrillation.",
  f16: "Premature ventricular complex (PVC).",
  f17: "Monomorphic ventricular tachycardia (VT).",
  f18: "Ventricular fibrillation (VF).",
  f19: "Torsades de pointes.",
  f20: "Asystole. A loose lead can look the same.",
  f21: "AED pads in the anterolateral position.",
  f22: "First-degree AV block.",
  f23: "Second-degree AV block, Mobitz type I (Wenckebach).",
  f24: "Second-degree AV block, Mobitz type II.",
  f25: "Third-degree (complete) AV block.",
  f26: "Permanent pacemaker placement." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "phone", topics: ["Assessing the heart and its rhythm", "Reading a rhythm strip in eight steps", "Atrial fibrillation, ventricular rhythms and arrest", "Heart blocks, pacing and devices"],
    n: `Welcome to Chapter 16. Every heartbeat begins as an electrical event. When the electrical system misfires, slows, races or becomes chaotic, the pump follows.

This chapter brings two skills together. The first is cardiovascular assessment: how well is the heart perfusing the body? The second is dysrhythmia recognition and management: reading the rhythm, deciding whether the client is stable, and acting in the right order.

We follow Walter Sinclair, 74, whose heart is racing and skipping, and Ruth Meekis, 68, who has fainted twice in one day.

Coronary artery disease is in Chapter 17. Heart failure and valve disease are in Chapter 18.

Timing for two hours: assessment and diagnostics, about 25 minutes; reading strips and atrial rhythms, about 40; ventricular rhythms and arrest, about 25; heart blocks and devices, about 30.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["**Assess** the heart; link findings to output", "Prepare clients for **tests;** act on results", "Read **common rhythms** on a strip", "Tell **stable from unstable;** give drugs safely", "Care for clients with **shocks, pacing and devices**", "Use **SBAR** and culturally safe care; clarify roles"], cols: 2 }],
    n: `The chapter's outcomes also ask you to escalate in time; give antiarrhythmic, rate-controlling and anticoagulant medications with their hold parameters and teaching; teach about driving and self-management; and assign and supervise care safely.

Every nurse on a telemetry or medical-surgical unit needs to recognize a life-threatening rhythm, start the emergency response and begin CPR. Interpreting rhythms in depth, titrating intravenous antiarrhythmics and caring for unstable or unpredictable clients sit at the RN level of complexity.

Going Deeper boxes are required for RN students and optional for PN students. Advanced boxes are optional for PN students.` });
  S({ dark: true, k: "Mr. Sinclair · Case 1, emergency department", t: "“Racing and skipping for two days”", max: 22, body: [
    { vit: [["Apical", "138", "irregular", "bad"], ["Radial", "104", "", "bad"], ["Blood pressure", "106/70"], ["Resp. rate", "22", "", "bad"], ["SpO₂", "94%", "room air"]] },
    { p: "Walter Sinclair, 74, has hypertension and type 2 diabetes. He is tired, and **breathless on the stairs**. He snores loudly and drinks **four beers** most evenings. He is alert and has no chest pain." },
    { box: "ask", b: "Why are the apical and radial rates different? Which one do you record as his heart rate?" }],
    n: `A retired school bus driver who lives with his wife in a small town. Hypertension for 15 years, diabetes for 8. Ramipril [ACE inhibitor] 10 mg daily, metformin [biguanide] 1000 mg twice daily. Temperature 36.9 °C, glucose 8.4 mmol/L.

Answer (chapter question 1): some ventricular contractions are too weak to produce a pulse at the wrist. The pulse deficit is 138 − 104 = 34. The apical rate is his heart rate.

Then ask chapter question 2. When asked about alcohol he says, "Four beers a night is nothing. I'm not an alcoholic, if that's what you're getting at." Which response keeps the conversation open? Ask in a specific, non-judgmental way: alcohol is a common, modifiable trigger, and the amount tells you whether withdrawal is a risk in hospital.` });

  d.part("Normal baseline and assessment");
  S({ k: "Introduction", t: "One path, one order, every beat", split: .48, max: 22, left: [
    { steps: ["**SA node:** the natural pacemaker", "**Atria** contract: the P wave", "**AV node:** a short pause, so the ventricles fill", "**His bundle, branches, Purkinje fibres:** a fast, narrow QRS"] },
    { box: "key", h: "Backup pacemakers are slower", b: "AV node **40–60**, bundle of His **30–40**, branches and Purkinje fibres only **15–30**" }], right: [{ fig: "f1" }], src: "Source: Betts et al. (2022).",
    n: `Every dysrhythmia in this chapter can be traced to a problem with impulse formation or conduction somewhere along this pathway.

The pause at the AV node also protects the ventricles when the atria fire hundreds of times a minute, as in atrial flutter and fibrillation.

Escape rhythms are life-saving backups. The lower the escape focus, the slower and less reliable it is.

Sympathetic nerves speed the heart: pain, fear, fever, hypovolemia, hypoxia and stimulants. The vagus nerve slows it: bearing down, vomiting, suctioning. That is why a client may become bradycardic while straining at stool, and why a vagal manoeuvre can end supraventricular tachycardia.` });
  S({ k: "Introduction", t: "Four ways a rhythm lowers cardiac output", max: 22, body: [
    { cards: [{ h: "Too slow", c: "accent3", b: ["Each beat can grow only so far", "Dizzy, hypotensive, confused"] }, { h: "Too fast", c: "accent4", b: ["Less time to **fill**", "Less **coronary** flow, more oxygen demand"] }, { h: "No atrial kick", c: "accent5", b: ["Atria supply the last **20–30%** of filling"] }, { h: "Chaos", c: "accent2", b: ["Quivering ventricles: **no output at all**"] }], dot: true },
    { box: "key", h: "Two values to check first", b: "**Potassium 3.5–5.1** and **magnesium 0.65–1.05 mmol/L**. Low or high potassium, or low magnesium, provokes dysrhythmias." }], src: "Sources: Betts et al. (2022); Royal College of Physicians and Surgeons of Canada (2018), for the laboratory ranges.",
    n: `Cardiac output is heart rate multiplied by stroke volume (CO = HR × SV): about 4 to 8 litres a minute at rest. Stroke volume depends on preload (stretch before contraction), contractility (force) and afterload (resistance).

A stiff or failing heart may decompensate when atrial kick is lost, as in atrial fibrillation.

Low potassium makes cells more excitable and promotes dysrhythmias. High potassium weakens contraction and slows conduction. Magnesium stabilizes the membrane and helps keep potassium inside the cell. Ionized calcium matters too: low or high levels change the QT interval. Reference ranges vary: use the range on your own facility's report.` });
  S({ k: "16.1 Health history and assessment", t: "Ask, look, then count for a full minute", split: .66, max: 22, left: [
    { cards: [{ h: "Ask", c: "accent3", b: ["**Fainted** with no warning, on exertion or lying down? **Red flag**", "Palpitations: sudden start and stop?"] }, { h: "Look", c: "accent5", b: ["Alert or confused? Pale, sweating?", "Neck veins at **45°:** more than **3 cm** above the sternal angle"] }], dot: true },
    { box: "key", h: "Irregular pulse?", b: "Count **apically for 60 seconds** while a colleague counts the radial pulse. Apical minus radial is the **pulse deficit**." }], right: [{ fig: "f3" }], src: "Source: Doyle & McCutcheon (2015), for neck veins.",
    n: `Altered mentation is one of the earliest signs that a rhythm is reducing brain perfusion. In darker skin, look for pallor and cyanosis in the conjunctivae, inside the lips and mouth, the nail beds and the palms; the skin may look grey or ashen. Rely as much on skin temperature, moisture and capillary refill as on colour.

Other history: dyspnea, number of pillows, swelling; stroke or TIA symptoms; all medications and substances, including alcohol, caffeine, cannabis and stimulants. Sudden start and stop suggests SVT, irregular fluttering suggests AF, and a skip then a thump suggests premature beats. Red flag fainting may mean a dangerous bradycardia or ventricular tachycardia.

The jugular pulsation cannot be felt and disappears with light pressure above the clavicle. The carotid is a single brisk beat you can feel.

Also check: pitting edema over the shin, and over the sacrum for a client on bed rest; capillary refill, less than 3 seconds when brisk; cool, clammy hands and feet. Take the blood pressure in both arms at a first assessment, and lying and standing after 1 and 3 minutes when a client is dizzy or has fainted. Pair every monitor reading with your own manual check.

Older adults may show a rhythm problem as confusion, falls or fatigue. The Canadian Cardiovascular Society recommends opportunistic screening for AF at age 65 and older (Andrade et al., 2020).` });
  S({ k: "16.1 Auscultation", t: "Lub, dub, and what the extra sounds mean", split: .6, max: 22, left: [
    { table: [["Sound", "What it is"], ["**S1** “lub”", "Mitral and tricuspid valves close. Loudest at the **apex**"], ["**S2** “dub”", "Aortic and pulmonic valves close. Loudest at the **base**"], ["**S3**", "Early diastole, bell at the apex. In older adults, usually a **failing ventricle**"], ["**S4**", "Just before S1: a **stiff ventricle**. Gone in AF"], ["**Murmur**", "Turbulent flow. Report any **new** murmur"]], w: [1.7, 5.4], less: 0 }], right: [{ fig: "f6" }], src: "From section 16.1 of the chapter.",
    n: `The picture shows the four valve areas. Erb’s point is not marked: it is in the third intercostal space at the left sternal border, between the pulmonic and tricuspid dots.

Landmarks: aortic, second intercostal space, right sternal border. Pulmonic, second space, left border. Erb's point, third space, left border. Tricuspid, fourth to fifth space, left border. Mitral or apex, fifth space, left midclavicular line. They show where each valve is heard best, not where it sits.

Listen with the diaphragm, then the bell, in a quiet room. S1 varies in loudness from beat to beat in AF and complete heart block. A soft S3 can be normal in children and young adults.

Try chapter question 12.` });
  S({ k: "16.1 Clinical judgment", t: "Treat the client, not the monitor", max: 22, body: [
    { p: "Two clients have a heart rate of 150. One is alert, warm and talking. The other is grey, confused and hypotensive." },
    { cards: [{ h: "Signs of instability", c: "accent2", b: ["**Hypotension**", "Acutely altered **mental status**", "Signs of **shock**", "Ischemic **chest discomfort**", "Acute **heart failure**"] }, { h: "Any one present?", c: "accent4", b: ["**Call for help at once**", "Same rate, **different** response"] }], dot: true }], src: "Source: American Heart Association (2025c), for the signs of instability.",
    n: `This list returns with every fast and slow rhythm in the chapter. Have students learn it by heart.

The most important analysis is whether the client is stable or unstable. For any rhythm change, look at the client first.` });

  d.part("Diagnostics and reading a strip");
  S({ k: "16.2 Laboratory tests", t: "Blood tests that explain a new rhythm", max: 20, big: true, body: [
    { table: [["Test", "Why it matters", "What you do"], ["**Potassium, magnesium**", "Low: extra beats, AF, torsades. High potassium: heart block, asystole", "Check **together**. Report. Replace as prescribed, **then recheck**"], ["**TSH**", "Low: overactive thyroid, a reversible cause of AF", "Send it for any **first** AF"], ["**Troponin**", "Rise and fall: heart muscle injury; with chest discomfort, possible MI", "Serial samples; report a rise or **chest discomfort**"], ["**BNP, NT-proBNP**", "Released by stretched ventricles", "Compare with signs of fluid overload"], ["**Creatinine, hemoglobin**", "Needed before an anticoagulant", "Recent creatinine **before the first DOAC dose**; report falling hemoglobin"]], w: [2.7, 4.7, 4.8], less: 0 }], src: "From Table 16.5 of the chapter.",
    n: `Reference values: TSH 0.4 to 4.8 mIU/L. High-sensitivity troponin I 45 ng/L or less, and cut-offs vary by assay. BNP 50 ng/L or less; NT-proBNP 125 ng/L or less (Medical Council of Canada, 2020). Creatinine 50 to 110 µmol/L. Hemoglobin: female 120 to 160, male 140 to 180 g/L. A rapid rate alone can cause a modest troponin rise. With chest discomfort, a rise or fall can mean a myocardial infarction, MI (Chapter 17).

Monitor the rhythm continuously when potassium is markedly abnormal.

Digoxin [cardiac glycoside]: draw a trough before the dose; hold the dose and report if toxicity is suspected. INR: hold and report values above the prescriber's target range. Low calcium prolongs the QT interval; high calcium shortens it.

Every client with new AF should have an echocardiogram, because a reduced ejection fraction or valve disease changes the choice of drugs. A transesophageal echocardiogram, TEE, looks for clot in the left atrium. Before it, the client fasts. Afterward, nothing by mouth until the gag reflex returns.` });
  S({ k: "16.2 The 12-lead ECG", t: "One rib space off can mimic a heart attack", split: .66, max: 22, left: [
    { ul: ["Find the **sternal angle,** then count spaces with your fingers", "**V1** and **V2:** 4th space, right and left of the sternum", "**V4:** 5th space, midclavicular line. **V3** is between V2 and V4", "**V5, V6:** level with V4, moving to the side", "Place electrodes **beneath breast tissue**", "Label with **date, time and symptoms**"] }], right: [{ fig: "f7" }], src: "From section 16.2 of the chapter.",
    n: `Electrodes placed one space too high or too low change the shape of the tracing and can mimic or hide a heart attack.

V5 lies in the anterior axillary line and V6 in the midaxillary line. Ten electrodes give 12 views. Lead II runs in the same direction as normal depolarization, which is why it is the default for rhythm monitoring.

Home monitors: a Holter records for 24 to 48 hours. Patch, event and implantable recorders run for days, weeks or years. Ask the client to keep a diary and to do the things that usually bring on symptoms, unless told to avoid them. A smartwatch recording that suggests AF should be confirmed on a medical ECG before treatment decisions. "If you faint, have chest pain that does not go away, or have trouble breathing, call 911. Do not wait for the monitor results."` });
  S({ k: "16.2 Telemetry", t: "Artifact or arrest? Look at the client", max: 22, body: [
    { cards: [{ h: "It may be artifact", c: "accent3", b: ["Shivering, seizure, **brushing teeth**", "Loose electrode, lead off", "A client who is **talking to you** is not in VF"] }, { h: "Never assume it is", c: "accent2", b: ["Check the client at **every alarm**", "Unresponsive with **no pulse:** start CPR and **call for help**"] }, { h: "Fewer false alarms", c: "accent5", b: ["Prepare the skin; place electrodes well", "Alarm limits **suited to the client,** within policy", "Is monitoring **still needed?**"] }], dot: true }], src: "Source: Sandau et al. (2017), for alarm fatigue and false alarms.",
    n: `Alarm fatigue is the loss of response that follows when staff hear many false or non-actionable alarms.

Assuming that an alarm is false is the more dangerous error. If the client is unresponsive and has no pulse, start CPR and call for help immediately, whatever the cause of the tracing.

Monitoring is meant for clients at risk of a life-threatening dysrhythmia, such as recent cardiac arrest, new AF with a rapid rate or high-grade AV block. Document a labelled strip as often as your facility requires and whenever the rhythm changes.

Five-electrode placement: white and black just below each clavicle near the shoulder, green and red below the rib cage on each side of the abdomen, brown at the V1 position, on clean, dry skin (WisTech Open, 2023b).

Try chapter question 16.` });
  S({ k: "16.3 Waves and intervals", t: "Five large boxes make one second", split: .5, max: 22, left: [
    { table: [["Look for", "Normal"], ["Small box, large box", "**0.04 s** and **0.20 s**"], ["**P wave:** atria", "Small, rounded, upright in lead II"], ["**PR interval**", "**0.12–0.20 s** (3–5 small boxes)"], ["**QRS:** ventricles", "**Less than 0.12 s**"], ["**ST segment**", "Level with the baseline"], ["**T wave:** recovery", "Peaked: high potassium"]], w: [2.7, 3.4], less: 0 }], right: [{ fig: "f8" }, { box: "safety", b: "Electrical activity **never proves** that the heart is pumping. **Feel for a pulse.**" }], src: "Sources: Queen's University (n.d.); WisTech Open (2023a).",
    n: `ECG paper moves at 25 mm per second. A QRS of 0.12 seconds or wider suggests a ventricular origin or abnormal conduction through the ventricles (American Heart Association, 2025c).

ST elevation or depression may indicate ischemia or injury. Flattened T waves and prominent U waves suggest low potassium.

The QT interval runs from the start of the QRS complex to the end of the T wave. It shortens as the heart rate rises, so it is corrected for rate: QTc.

Confirm perfusion with a pulse, a blood pressure and the client's appearance.` });
  S({ k: "16.3 A systematic approach", t: "Read every strip the same way", max: 22, body: [
    { steps: ["**Rate:** QRS in 6 seconds × 10", "**Regular?** Compare the R-to-R intervals", "**P waves:** one before every QRS? A QRS after each?", "**PR interval:** constant, longer, or random?", "**QRS width:** narrow or wide?", "**QT/QTc:** any QT-prolonging drugs?", "**ST and T:** compare with earlier tracings", "**Name it, then assess the client**"], cols: 2 },
    { fig: "f9" }], src: "Source: WisTech Open (2023a), for the 6-second method.",
    n: `Measure; do not estimate.

The strip shows eight complexes in 6 seconds: 80 per minute. Normal sinus rhythm: 60 to 100 per minute, regular, an upright P wave before every QRS, PR interval 0.12 to 0.20 seconds and a narrow QRS.

The 6-second method works for regular and irregular rhythms. For a regular rhythm you can also divide 300 by the number of large boxes between two R waves.

Irregular rhythms are regularly irregular (a repeating pattern) or irregularly irregular (no pattern).

Quick practice, chapter question 18: 7 complexes in 6 seconds, irregular. Answer: 70 per minute.` });

  d.part("Sinus and atrial rhythms");
  S({ k: "16.4 Sinus rhythms", t: "Too slow or too fast: ask why", max: 21, left: [{ fig: "f10" }, { ul: ["Below **60**. Normal in athletes and in sleep", "Drugs, vagal tone, low thyroid, inferior MI", "Matters when it **reduces perfusion**"] }], right: [{ fig: "f11" }, { ul: ["Above **100**. Pain, fever, bleeding, sepsis, hypoxia", "**Find and treat the cause**", "Unexplained and lasting? **Report it**"] }], src: "From section 16.4 of the chapter.",
    n: `Bradycardia: a comfortable, alert client with a rate of 52 needs observation and a medication review. A client with a rate of 38 who is pale and confused needs the bradycardia algorithm. Before giving a drug that slows the heart, check the apical rate, and hold the dose and report according to the prescribed hold parameters. Other causes: hypothermia and raised intracranial pressure.

Tachycardia: in a client who is bleeding or septic, the fast rate is maintaining cardiac output. Slowing it with a beta-blocker could cause collapse. A persistent, unexplained sinus tachycardia is a warning sign, such as early sepsis or a pulmonary embolism.

Sinus arrhythmia: faster on breathing in, slower on breathing out. Normal, especially in children and young adults.

Premature atrial complexes: an early beat, usually with a different P wave, and a short pause. Common, and provoked by caffeine, alcohol, nicotine, stress, fatigue and electrolyte imbalance. Frequent ones can trigger AF or SVT.` });
  d.q("q15", { k: "16.4 Check your understanding", t: "Six hours after a bowel resection", why: [["C", "Falling BP, low urine and restlessness suggest hypovolemia, possibly bleeding: find and report the cause"], ["Not A", "Slowing a fast rate that is keeping output up could cause collapse"], ["Not B", "This cluster is not normal. Reassurance delays treatment"], ["Not D", "The rhythm is already known"]],
    na: `The fast rate is compensatory. The number that looks most abnormal is not always the problem to treat.` });
  S({ k: "16.4 Supraventricular tachycardia", t: "Regular, narrow, 150 to 250, sudden start", split: .52, max: 21, left: [{ fig: "f13" }, { table: [["Client is", "Management"], ["**Stable**", "Vagal manoeuvre, then adenosine, then beta-blocker or calcium channel blocker"], ["**Unstable**", "**Immediate synchronized cardioversion,** sedation whenever feasible"]], w: [1.4, 5], less: 0 }], right: [
    { box: "safety", h: "Giving adenosine", b: "**Large IV, elbow or higher.** Rapid push, then rapid flush. **Record the strip.** A pause of seconds is expected. Resuscitation equipment at the bedside" },
    { box: "teach", h: "Warn the client", b: "Flushing, chest pressure, breathlessness, or a sense of doom, for **a few seconds**" }], src: "Source: American Heart Association (2025c).",
    n: `Adenosine [antiarrhythmic (adenosine receptor agonist)]: 6 mg by rapid IV push followed by a normal saline flush, then 12 mg if required. Use caution in reactive airway disease. A reduced first dose is used in heart transplant recipients and through a central line. The pause may even be brief asystole.

Expert consultation as needed. Initial energy for a narrow-complex tachycardia is 100 J (American Heart Association, 2025e).

Modified Valsalva: semi-reclined, strain for 15 seconds, for example by blowing into a 10-mL syringe hard enough to move the plunger. Then lay the client flat at once while a helper raises both legs to 45 degrees for 15 seconds. It works much better than the standard Valsalva (Appelboam et al., 2015). Chapter question 14 puts the steps in order; ask it before you explain them.` });
  S({ k: "16.4 Flutter and fibrillation", t: "Sawtooth and regular, or no pattern at all", max: 21, left: [{ fig: "f14" }, { ul: ["Atria fire at **about 300** a minute", "Conducts in a ratio: 2:1 or 4:1", "Regular, narrow, **about 150?** Look for hidden flutter waves"] }], right: [{ fig: "f15" }, { ul: ["**No P waves;** a wavy baseline", "**Irregularly irregular**", "Ventricles **over 100:** rapid ventricular response (RVR)"] }], src: "From section 16.4 of the chapter.",
    n: `Atrial fibrillation, AF, is the most common sustained dysrhythmia. Stroke prevention in flutter follows the same rules as for AF.

Why AF happens: hypertension, valve disease, heart failure, obesity and sleep apnea stretch the atria. Stretched atria scar and conduct slowly. Rapid triggers, often near the pulmonary veins, start chaotic wavelets, and the atria quiver at 400 or more a minute. Each episode causes more remodelling, which is why AF tends to become persistent.

Patterns: paroxysmal, longer than 30 seconds and ending within 7 days; persistent, more than 7 days but less than 1 year; long-standing persistent, 1 year or longer with rhythm control still being pursued; permanent, continuous AF in which the client and team have decided not to pursue sinus rhythm (Andrade et al., 2020).

Before the next slide, ask chapter question 4: name Mr. Sinclair's rhythm.` });
  S({ dark: true, k: "Mr. Sinclair · his results", t: "Irregularly irregular, 140, no P waves", max: 22, body: [
    { vit: [["Potassium", "3.2", "3.5–5.1", "bad"], ["Magnesium", "0.58", "0.65–1.05", "bad"], ["NT-proBNP", "1,620", "125 or less", "bad"], ["Troponin I", "28, then 30", "45 or less"], ["TSH", "2.1", "0.4–4.8"]] },
    { p: "Fine crackles at both bases. Neck veins 4 cm above the sternal angle. Ankle edema, cool feet. He **cannot say when it began**." },
    { box: "ask", b: "What is the rhythm? Which findings show that his heart is not keeping up? What do you address first?" }],
    n: `Potassium and magnesium in mmol/L, NT-proBNP and troponin in ng/L, TSH in mIU/L. Capillary refill 5 seconds. Creatinine 96, hemoglobin 141.

Answers. Rhythm, question 4: atrial fibrillation with rapid ventricular response. Congestion or low output, question 3: crackles, raised neck veins, high NT-proBNP and slow refill with cool feet. First problem, question 5, RN level: low cardiac output with lung congestion caused by the rapid rate. Stroke risk and electrolytes come next, and both are treated the same day.` });
  S({ k: "16.4 Treating atrial fibrillation", t: "Prevent stroke, control symptoms, treat risks", max: 22, body: [
    { cards: [{ h: "1. Prevent stroke", c: "accent2", b: ["Anticoagulant if **65 or older,** or with a CHADS₂ risk factor", "**DOAC** for most; warfarin for a **mechanical valve** or moderate to severe mitral stenosis", "**ASA has no role**"] }, { h: "2. Rate or rhythm", c: "accent3", b: ["Resting rate **below 100**", "Rhythm control suggested for most **stable, recent-onset** AF"] }, { h: "3. Risk factors", c: "accent5", b: ["BP, diabetes, weight", "**Alcohol,** smoking, activity", "**Sleep apnea**"] }], dot: true },
    { box: "key", h: "CHADS₂ risk factors", b: "**C**ongestive heart failure, **h**ypertension, **d**iabetes, prior **s**troke or TIA" }], src: "Sources: Andrade et al. (2020); Canadian Cardiovascular Society (n.d.), for risk factors.",
    n: `Blood pools in the quivering left atrium and clots. A clot that breaks off usually lodges in a brain artery. AF-related strokes tend to be large and disabling. The other main complication is heart failure.

DOAC is a direct oral anticoagulant, such as apixaban [direct oral anticoagulant (factor Xa inhibitor)]. ASA is acetylsalicylic acid, or Aspirin [antiplatelet]. Clients younger than 65 with none of the risk factors do not need anticoagulation for stroke prevention. Bleeding risk and adherence are reassessed regularly.

With rate control the rhythm stays irregular; only the rate slows. When AF is caused by an acute illness such as sepsis, there is no fixed target: treat the illness and individualize.

When recent-onset AF is directly causing instability, immediate electrical cardioversion is recommended.

Apply it: Mr. Sinclair is 74 with hypertension and diabetes. He needs an anticoagulant.` });
  S({ k: "16.4 Medications for AF", t: "Know what to check before you give it", max: 19, big: true, body: [
    { table: [["Medication", "Check, and when to hold", "Remember"], ["**Metoprolol, bisoprolol**", "Apical rate and BP before **each dose**; hold and report per parameters", "IV is **high-alert**. **Never stop abruptly**. May mask low glucose"], ["**Diltiazem**", "Apical rate, BP, edema", "Avoid in **reduced ejection fraction**"], ["**Digoxin**", "Apical pulse for a **full minute**; trough level, potassium, creatinine", "**Hold and report** if toxic (nausea, visual halos) or if the pulse is below the prescribed parameter"], ["**Amiodarone**", "**Continuous** monitoring during IV loading; BP, heart rate, QTc", "IV is **high-alert**. Long term: **thyroid, liver, lungs**"], ["**Apixaban**", "Kidney function, hemoglobin, bleeding", "**High-alert**. Missed doses lose protection. No routine INR"], ["**Warfarin**", "**INR,** hemoglobin, bleeding", "Keep vitamin K intake **consistent**"]], w: [2.6, 4.7, 4.9], less: 0 }], src: "From Table 16.7 of the chapter. High-alert list: Institute for Safe Medication Practices (2024).",
    n: `Classes: metoprolol, bisoprolol [beta-1 selective blocker]; diltiazem [non-dihydropyridine calcium channel blocker]; digoxin [cardiac glycoside]; amiodarone [class III antiarrhythmic]; apixaban [direct oral anticoagulant (factor Xa inhibitor)]; warfarin [vitamin K antagonist anticoagulant].

Hold parameters are commonly an apical rate below 60 per minute or a low systolic BP. If there are none, clarify with the prescriber; until then, a common rule is to hold a beta-blocker or digoxin and call when the apical rate is below 60 (WisTech Open, 2020). Watch for heart failure and bronchospasm with beta-blockers. Digoxin toxicity is more likely with low potassium, reduced kidney function and older age; it can also cause new dysrhythmias. Amiodarone causes phlebitis in a peripheral vein and has many interactions, including with warfarin and digoxin. Long term, teach sun protection (photosensitivity, blue-grey skin) and regular eye examinations, and report vision changes (JAMP Pharma Corporation, 2022). Diltiazem has many drug interactions, and warfarin has many drug and food interactions. Anticoagulants: tell all providers and dentists before procedures.

Ejection fraction above 40%: a beta-blocker or diltiazem first. 40% or lower: a beta-blocker.

RN level: flecainide [class IC antiarrhythmic] must not be used in structural or ischemic heart disease, and needs an AV nodal blocker with it. Watch the QRS width.

RN practice: chapter question 13, the bow-tie on Mr. Kowalski, who has nausea and yellow halos.` });
  S({ dark: true, k: "Mr. Sinclair · admitted to telemetry", t: "Five orders. Which one do you question?", max: 21, body: [
    { steps: ["Continuous cardiac monitoring", "**Metoprolol** 2.5 mg IV, may repeat to 3 doses; hold for systolic below 95 or rate below 60. Then 25 mg PO twice daily", "**Potassium** 40 mmol PO, repeat in 4 hours. **Magnesium** 2 g IV over 1 hour", "**Apixaban** 5 mg PO twice daily, first dose now", "**Synchronized cardioversion** at 1100 today"] },
    { box: "ask", b: "Look back at what he could not tell you. What must be clarified before anyone carries it out?" }],
    n: `Metoprolol is given over 2 minutes and may repeat every 5 minutes. An echocardiogram is booked for the next morning.

Answer (chapter question 7, RN level): the cardioversion. Its onset is uncertain, and he has had no anticoagulation. A shock could dislodge a clot from the atrium. The next slide gives the rule.` });
  S({ k: "16.4 Cardioversion safety", t: "Not sure when it began? Not yet", max: 22, body: [
    { cards: [{ h: "Before", c: "accent4", b: ["At least **3 weeks** of therapeutic anticoagulation", "**or** a **TEE** that shows no clot"] }, { h: "After", c: "accent5", b: ["Anticoagulant for **at least 4 weeks**", "Then according to **CHADS-65**"] }], dot: true },
    { box: "safety", h: "Shock or drug: ask when it began", b: "Either kind of cardioversion can **dislodge a clot** from the atrium. **Ask when the symptoms began.**" },
    { box: "meds", h: "Mr. Sinclair, 22 hours later", b: "Resting heart rate **84 to 96**, BP 118/72, SpO₂ 96%, potassium 4.3. The team chose rate control first." }], src: "Source: Andrade et al. (2020).",
    n: `TEE is a transesophageal echocardiogram.

His flow sheet: day 1, 1000, rate 138, BP 106/70. 1400, rate 116, BP 110/70. 2200, rate 102, BP 114/72. Day 2, 0800, 84 to 96 at rest, crackles almost cleared. Magnesium 0.88. Before showing the last box, ask chapter question 8: which trend best shows that rate control is working? The resting rate falls below 100 while his blood pressure holds and then rises.

His ejection fraction is 45%, with an enlarged left atrium and no significant valve disease. Next: the arrhythmia clinic and a sleep study.

Early cardioversion without three weeks of anticoagulation or a TEE is reserved for nonvalvular AF with a clear onset within 12 hours and no recent stroke or TIA, or onset 12 to 48 hours earlier with a CHADS₂ score of 0 or 1. Treat an uncertain onset as longer than 48 hours. Mr. Sinclair's score is at least 2.

Going Deeper, RN required and PN optional: catheter ablation is recommended when symptoms continue despite drugs.` });
  S({ k: "16.4 Practice story and SBAR", t: "“Her pulse didn't match the monitor”", max: 20, big: true, body: [
    { p: "The machine said 88. The RPN counted **132 at the apex** and **96 at the wrist**, and asked the RN to see Mrs. D. with them." },
    { table: [["SBAR", "What was said"], ["Situation", "“… She has new-onset atrial fibrillation with a ventricular rate of about 130.”"], ["Background", "“She's 81, admitted yesterday with left lower lobe pneumonia … She's not anticoagulated.”"], ["Assessment", "“BP 102/64, apical 132 and irregular, radial 96 … She's stable for now, but her pressure is soft. Her potassium this morning was 3.4 …”"], ["Recommendation", "“Could you assess her within 30 minutes? … Should we discuss anticoagulation, since she's over 65?”"]], w: [2.6, 9.2], less: 0 },
    { box: "ask", b: "The RPN counted the pulse by hand. How did that change this client's care?" }], src: "From the Practice Story in section 16.4 of the chapter.",
    n: `The RPN: "A new irregular rhythm with that big a pulse deficit was beyond what I should manage alone." The RN's 12-lead ECG showed new atrial fibrillation, and they called the hospitalist together. The RN took over the IV medications and monitoring; the RPN continued personal care, oral medications and teaching.

More of the call: SpO₂ 93% on 2 L, temperature 38.2 °C, alert with no chest pain. "I think the AF is from her infection and fever." "Would you like potassium and magnesium replacement, a TSH, and continuous monitoring?"

Points to listen for: new AF and its rapid rate would have been missed, and so would the need for anticoagulation. Consultation was needed because the rhythm was new, the deficit was large and the blood pressure was borderline.` });
  S({ k: "16.4 Client teaching and red flags", t: "Living with atrial fibrillation", max: 22, body: [
    { cards: [{ h: "Every day", c: "accent5", b: ["Blood thinner at the **same times**", "**Never two doses** to catch up, unless told to", "**Check your pulse;** know your target", "Cut down on **alcohol;** treat sleep apnea"] }, { h: "Emergency department", c: "accent4", b: ["**Vomiting or coughing blood**", "**Black** or bloody stools, blood in urine", "Bleeding that **will not stop**", "Head injury or another serious injury"] }, { h: "Call 911", c: "accent2", b: ["**Sudden face, arm or speech** changes", "Sudden **severe headache**", "Chest pain, severe shortness of breath", "**Fainting**"] }], dot: true }], src: "From the Patient Education box in section 16.4 of the chapter; Thrombosis Canada (2024), for bleeding.",
    n: `"Your heart's upper chambers are quivering instead of squeezing. That can let small clots form, which is why the blood thinner matters even on days you feel well."

If you miss a dose, follow your medication sheet or ask your pharmacist.

Call the health care provider the same day for nosebleeds or bleeding gums that keep coming back, unusual bruising, or a heart rate that stays fast or becomes very slow.

In hospital, the nurse's red flags are: any sign of instability caused by the rhythm, call the rapid response team and prepare for synchronized cardioversion. New facial droop, arm weakness or speech change, activate the stroke protocol immediately. A wide-complex, very fast irregular rhythm, notify the provider urgently, because AV nodal blocking drugs can be dangerous. Bleeding on an anticoagulant, including a falling hemoglobin or severe headache, hold the next dose and notify the provider.

Before this slide, ask chapter questions 9 and 10.` });

  d.part("Ventricular rhythms and arrest");
  S({ k: "16.5 Wide beats", t: "One early beat, or three in a row?", max: 21, left: [{ fig: "f16" }, { ul: ["Early, **wide,** no P wave, then a pause", "Causes: **low potassium or magnesium,** hypoxia, ischemia, digoxin toxicity", "**Report** more frequent, multifocal, couplets, runs"] }], right: [{ fig: "f17" }, { ul: ["**Three or more** in a row, over **100** a minute", "**First: responsive? Breathing? Pulse?**", "**No pulse: cardiac arrest**"] }], src: "From section 16.5 of the chapter.",
    n: `Rhythms that start in the ventricles spread slowly from cell to cell, so the QRS is 0.12 seconds or more.

PVCs: occasional ones are common in healthy people. New or increasing PVCs in hospital are a cue to look for a cause. Bigeminy is every second beat. A PVC that lands on the T wave before it can trigger VT or VF. Assess the client, check electrolytes and review drugs.

Monomorphic VT with a pulse, unstable: synchronized cardioversion, initial energy 100 J (American Heart Association, 2025e). Polymorphic VT cannot be synchronized: give an unsynchronized shock. VT with a pulse, stable: 12-lead ECG and expert consultation. Stay with the client on continuous monitoring, and call for help at once if signs of instability appear or the pulse is lost.

Advanced, optional for PN students: amiodarone 150 mg IV over 10 minutes, then 1 mg/min for 6 hours may be considered for stable VT. Watch for hypotension, bradycardia and QT prolongation. Procainamide [class IA antiarrhythmic] is avoided when the QT is prolonged or in heart failure.

Before this slide, ask chapter question 31 (RN level): an unresponsive client with a wide, regular rhythm at 180 and no pulse.` });
  S({ k: "16.5 Cardiac arrest rhythms", t: "No pulse: which ones do you shock?", max: 20, big: true, left: [{ fig: "f18" }, { box: "safety", h: "Shock: VF and pulseless VT", b: "**Defibrillate as soon as possible,** then CPR for 2 minutes. Epinephrine 1 mg **after the first shocks fail,** every 3–5 minutes. Then amiodarone or lidocaine" }], right: [{ fig: "f20" }, { box: "scope", h: "Do not shock: asystole and PEA", b: "CPR and epinephrine 1 mg **as soon as possible,** every 3–5 minutes. Find the cause. Flat line? **Check the client, leads, gain and a second lead**" }], src: "Source: American Heart Association (2025b).",
    n: `Pulseless electrical activity, PEA, is any organized rhythm on the monitor, even sinus rhythm, in a client with no pulse.

Epinephrine [alpha- and beta-adrenergic agonist] is a high-alert IV drug: for IV or IO use, take the 0.1 mg/mL prefilled syringe (1 mg in 10 mL), not the undiluted 1 mg/mL ampoule meant for intramuscular use. Flush after each push. For VF or pulseless VT that continues after shocks: amiodarone 300 mg IV or IO, then 150 mg, or lidocaine [class IB antiarrhythmic] 1 to 1.5 mg/kg, then 0.5 to 0.75 mg/kg. Lidocaine toxicity causes confusion, tinnitus, numbness around the mouth and seizures, especially in older adults and liver disease. Try IV access first; intraosseous, IO, is reasonable if IV fails.

Reversible causes, the H's and T's: hypovolemia, hypoxia, hydrogen ion (acidosis), low or high potassium, hypothermia; tension pneumothorax, tamponade, toxins, and pulmonary or coronary thrombosis.

Before this slide, ask chapter question 34: the monitor shows a flat line during a code.

Going Deeper, RN required and PN optional: after return of circulation, keep the mean arterial pressure at 65 mmHg or higher, control temperature for at least 36 hours in adults who remain unresponsive to verbal commands, and avoid glucose below 3.9 or above 10.0 mmol/L (Heart and Stroke Foundation of Canada, 2025).` });
  S({ k: "16.5 High-quality CPR", t: "You are usually the first to arrive", split: .56, max: 22, left: [
    { table: [["Skill", "Target"], ["**Depth and rate**", "At least **5 cm,** **100–120** a minute, full recoil"], ["**Swap**", "Every **2 minutes,** or sooner if tired"], ["**Breaths**", "**30:2.** With an advanced airway: 1 every **6 seconds,** compressions continuous"], ["**AED**", "Dry, bare skin; away from an implanted device. **No one touching** during analysis or shock"]], w: [2, 4.9], less: 0 },
    { box: "key", h: "In order", b: "Call for help. Start CPR. Defibrillate if shockable. Compressions **straight after** the shock" }], right: [{ fig: "f21" }], src: "Sources: American Heart Association (2025b); Heart and Stroke Foundation of Canada (2025), for team roles.",
    n: `Minimize interruptions and avoid excessive ventilation. Use waveform capnography where available. One pad goes below the right clavicle and the other on the left lateral chest below the armpit. It may be reasonable to adjust rather than remove a bra.

Roles: first responder, compressors, defibrillator operator, medication nurse, recorder, and a team leader who is a physician or nurse practitioner. The recorder writes down the time of each shock and the time and dose of each medication, and keeps the leader informed. The first responder later gives a brief SBAR summary. Use closed-loop communication.

Canadian context: bystander CPR rates range from 42% to 72% across Canada, and bystanders use a public AED in only about 13% of cases. Women and people in rural and remote communities are less likely to receive help (Heart and Stroke Foundation of Canada, 2024). Encourage families of clients at risk to learn CPR.

Practise it: assign the six roles and run a two-minute mock code.` });
  S({ k: "16.5 Torsades de pointes", t: "A long QT can twist into arrest", split: .52, max: 21, left: [{ fig: "f19" }, { box: "safety", h: "Treatment", b: "**IV magnesium sulfate** first, even when magnesium is normal. **Stop all QT-prolonging drugs.** Pulseless or unstable: **unsynchronized shock**" }], right: [
    { cards: [{ h: "Who is at risk?", c: "accent4", b: ["**QTc above 500 ms**", "Haloperidol, ondansetron, azithromycin, sotalol, amiodarone: worst when **combined** or by **rapid IV**", "**Low** potassium or magnesium", "Older, female, heart disease"] }], dot: true }], src: "Sources: Drew et al. (2010); American Heart Association (2025e), for the shock.",
    n: `Magnesium sulfate [electrolyte replacement]: 2 g IV, repeated if needed. A QTc above 500 ms, or a rise of 60 ms or more from baseline, calls for prompt action. Watch for flushing and hypotension with rapid infusion; monitor deep tendon reflexes and breathing with repeated doses. Correct potassium too.

Classes: haloperidol [first-generation antipsychotic], ondansetron [5-HT3 receptor antagonist antiemetic], azithromycin [macrolide antibiotic], sotalol [class III antiarrhythmic (beta-blocker)], amiodarone [class III antiarrhythmic].

Going Deeper, RN required and PN optional. Bazett's formula: QTc = QT ÷ √RR. A client on IV haloperidol has a rate of 75 and a QT of 0.44 seconds. RR is 60 ÷ 75 = 0.80; its square root is about 0.894; QTc is about 0.492 seconds, or 492 ms. Check potassium and magnesium, review the medication list, and report before the next dose.

RN practice: chapter question 33. Ask it before this slide.` });

  d.part("Heart blocks and slow rhythms");
  S({ dark: true, k: "Mrs. Meekis · Case 2", t: "Fainted twice in one day", max: 22, body: [
    { table: [["Time", "Heart rate", "BP", "How she is"], ["2000", "46", "98/58", "Alert; dizzy when sitting up"], ["2200", "44", "94/56", "Alert; resting in bed"], ["0100", "40", "90/54", "Drowsy; answers correctly"], ["0300", "**36**", "**84/50**", "**Pale, clammy, slow to answer**"]], w: [1.4, 1.8, 1.8, 6], less: 0 },
    { p: "Ruth Meekis, 68, was flown in from a **fly-in First Nations community**. Her metoprolol is on hold. “I feel like I'm going to pass out.”" },
    { box: "ask", b: "What is the trend? When would you have called?" }],
    n: `Mrs. Meekis speaks Anishininiimowin (Oji-Cree) and English. Her daughter Sharon travelled with her. On arrival the nurse asked how she would like to be addressed, whether she wanted Sharon at the bedside, and offered the Indigenous patient navigator and an interpreter. She accepted both. Hypertension and type 2 diabetes; ramipril [ACE inhibitor] 5 mg daily and metoprolol [beta-1 selective blocker] 25 mg twice daily. SpO₂ 95%, potassium 4.6.

Answer (chapter question 22, RN level): her slow heart rate is now lowering her perfusion. Points to listen for: heart rate and pressure fall at every reading, and by 0100 she is drowsy. Her arrival strip showed Mobitz II, which is reported immediately. In the case, monitoring is started and pacing pads are at the bedside from admission, and the nurse reports the trend at 0100, when hypotension and new drowsiness first appear.

The blocks that match her strips are on the next two slides. On arrival: P waves regular at 84, PR interval constant at 0.18 seconds in conducted beats, some P waves suddenly not followed by a QRS, QRS 0.14 seconds. At 0300: P waves regular at 88, wide QRS regular at 36, PR intervals that vary randomly.` });
  S({ k: "16.6 The lower-risk blocks", t: "Late, or later and later until one drops", max: 21, left: [{ fig: "f22" }, { ul: ["PR **longer than 0.20 s,** always the same", "Every P is conducted", "No symptoms: **monitor,** review drugs"] }], right: [{ fig: "f23" }, { ul: ["PR **lengthens,** then a QRS is dropped", "Beats come in **groups**", "Often short-lived. **Observe;** treat if symptoms"] }], src: "From section 16.6 of the chapter.",
    n: `Classify AV blocks by the relationship between the P waves and the QRS complexes.

Both are usually in the AV node, so the QRS is narrow. Document the PR interval and watch for progression, especially when a new AV nodal blocking drug is started. Mobitz I commonly accompanies inferior infarction or AV nodal blocking drugs.

Common causes of AV block: beta-blockers, diltiazem, digoxin and amiodarone; ischemia and infarction; age-related fibrosis; high potassium, hypothyroidism and hypothermia; increased vagal tone and heart procedures.` });
  S({ k: "16.6 The dangerous blocks", t: "Dropped without warning, or not connected at all", max: 21, left: [{ fig: "f24" }, { ul: ["PR **constant,** then a QRS **suddenly** drops", "QRS often **wide**", "Can suddenly become **complete block** or standstill"] }], right: [{ fig: "f25" }, { ul: ["P waves and QRS **march separately**", "PR varies **randomly**", "Slow escape rhythm **can fail**"] }], src: "From section 16.6 of the chapter.",
    n: `Before this slide, ask chapter questions 21 and 23 (RN level). Which strip matches Mrs. Meekis on arrival, and which at 0300? Mobitz type II on arrival, then third-degree block with a ventricular escape rhythm.

Report a new Mobitz II or third-degree block immediately. Mobitz II: continuous monitoring, pacing pads applied or at the bedside, referral for a permanent pacemaker. The block lies below the AV node, so atropine is often ineffective.

Complete heart block is a medical emergency when it causes symptoms. Most clients will need a permanent pacemaker.

A client with a new high-grade block should not leave the unit for a test without a monitor and a nurse who can respond.` });
  S({ k: "16.6 Symptomatic bradycardia", t: "Slow and poorly perfused: support, atropine, pace", split: .54, max: 21, left: [
    { steps: ["**Support:** airway, oxygen as needed, monitor, IV", "Signs of compromise: **atropine 1 mg IV,** every 3–5 minutes, **maximum 3 mg**", "No effect: **pacing through the skin,** and/or dopamine or epinephrine infusion", "**Reassess.** Report any further fall"] }], right: [
    { cards: [{ h: "Is the pacing working?", c: "accent5", b: ["**On the monitor:** a wide QRS after every spike", "**In the client:** a **femoral** pulse at the paced rate, BP and alertness improve", "It **hurts:** analgesia and sedation as prescribed, when the client's condition allows"] }], dot: true },
    { box: "safety", h: "Before any drug that slows the heart", b: "Check apical rate, BP and rhythm against the **hold parameters**. None written? **Clarify**." }], src: "Source: American Heart Association (2025a).",
    n: `Slow rhythms that need treatment typically involve rates below 50 per minute (American Red Cross, 2025). Obtain a 12-lead ECG if it will not delay treatment. Look for causes: drugs, hyperkalemia, ischemia, hypoxia.

Atropine [anticholinergic] is often ineffective in Mobitz II and third-degree block below the AV node. It is not first-line in heart transplant recipients (American Heart Association, 2025d). It causes dry mouth, urinary retention and confusion.

For unstable bradycardia that does not respond, consider expert consultation and transvenous pacing (Heart and Stroke Foundation of Canada, 2025).

Do not use the carotid pulse during pacing: muscle twitching makes it unreliable. Set the rate as prescribed and increase the current until capture. Inspect the skin under the pads for burns.

Mrs. Meekis: atropine 1 mg from a 0.6 mg/mL vial is 1.7 mL (chapter question 24, RN level). It had no effect, and pacing was started.

Advanced, optional for PN students: dopamine [adrenergic agonist] 5 to 20 mcg/kg/min, or epinephrine 2 to 10 mcg/min, on a pump. Each is a high-alert infusion with continuous monitoring; extravasation causes tissue injury.

Older adults: look for duplicate rate-slowing drugs, including beta-blocker eye drops.` });

  d.part("Electrical therapies and devices");
  S({ k: "16.7 Two kinds of shock", t: "A pulse and an organized QRS? Synchronize", max: 21, body: [
    { table: [["", "Defibrillation", "Synchronized cardioversion"], ["**Timing**", "The moment you press", "On the **R wave,** to avoid the T wave"], ["**For**", "**VF, pulseless VT, polymorphic VT**", "Unstable tachycardia **with a pulse** and organized QRS; planned for AF or flutter"]], w: [1.6, 4.4, 6.2], less: 0 },
    { cards: [{ h: "Before", c: "accent3", b: ["Consent and fasting, if planned", "Anticoagulation or TEE", "Potassium, IV, suction, oxygen, airway"] }, { h: "During", c: "accent2", b: ["**Sync on;** a marker on **each R wave**", "“**All clear**”; hold the button", "**Re-check sync** after every shock"] }, { h: "After", c: "accent5", b: ["Rhythm, airway, SpO₂, BP, alertness", "Skin under the pads", "Anticoagulant, **at least 4 weeks**"] }], dot: true }], src: "Sources: American Heart Association (2025e); Andrade et al. (2020), for anticoagulation.",
    n: `A shock on the T wave could trigger VF. Many defibrillators return to unsynchronized mode after each shock.

Recommended initial synchronized energies: 200 J for AF and atrial flutter; 100 J for narrow-complex tachycardia and monomorphic VT. The Canadian Cardiovascular Society recommends at least 150 J for AF.

Anticoagulation: for AF or flutter, three weeks of documented therapeutic anticoagulation or a TEE excluding clot, unless the client meets the criteria for early cardioversion in section 16.4; the four weeks afterward are for AF. Check the digoxin level if relevant. Keep the pads off any implanted device. Sedation, for example with midazolam [benzodiazepine] and fentanyl [opioid agonist], is given by an authorized provider whenever feasible. If markers are missing or fall on T waves, choose a lead with a tall R wave. Check that no one is touching the client or the bed.

Before this slide, ask chapter question 35 (RN level).` });
  S({ k: "16.7 Permanent pacemakers", t: "A spike should be followed by a beat", split: .6, max: 21, left: [
    { table: [["On the monitor", "Problem"], ["Spike, but **no beat** after it", "**Failure to capture**"], ["Spikes at the **wrong times**", "**Failure to sense**"], ["**Pauses:** pacing withheld", "**Oversensing**"], ["**No spikes** when the rate is too low", "**Failure to pace**"]], w: [4.2, 3], less: 0 },
    { box: "safety", h: "Report any of these immediately", b: "**Assess perfusion.** Pacing through the skin ready if the client depends on the device." }], right: [{ fig: "f26" }], src: "From section 16.7 of the chapter.",
    n: `An atrial spike is followed by a P wave, a ventricular spike by a wide QRS complex. Know the client's mode and lower rate. VVI paces the ventricle only when the client's own rate falls below the lower rate. DDD paces and senses both chambers.

After insertion: a chest X-ray confirms lead position and rules out pneumothorax. Monitor the rhythm and the site for bleeding and hematoma, and later infection. Limit raising the elbow above the shoulder on that side for the period the cardiology team specifies, but keep the hand, wrist and elbow moving. Report chest pain or dyspnea.

When you assign a UCP to help with washing or dressing, explain the arm restriction and which changes to report at once: lightheadedness, chest pain, shortness of breath or bleeding at the site (College of Nurses of Ontario, 2025).

Mrs. Meekis had a DDD pacemaker inserted. On day 2 some ventricular spikes were not followed by a QRS, and she felt lightheaded again. Before this slide, ask chapter question 27 (RN level).` });
  S({ k: "16.7 Going home with a device", t: "Cards, magnets, driving and shocks", max: 21, body: [
    { cards: [{ h: "Pacemaker or ICD", c: "accent5", b: ["**Carry the device card**", "Phones and magnets **away** from it", "Wound swollen, warm, changing colour or draining, or **fever:** call the clinic"] }, { h: "Private driving", c: "accent3", b: ["New pacemaker, or ICD for primary prevention: **1 week**", "ICD, secondary prevention: **3 months**", "After an appropriate shock: **3 months**"] }, { h: "If the ICD shocks", c: "accent2", b: ["**One shock,** feel well: rest, call the clinic", "**More than one in 24 hours,** unwell, chest pain or faint: **911**"] }], dot: true },
    { box: "teach", b: "The device clinic sets the shock plan. The cardiology team confirms the exact driving period." }], src: "Source: Canadian Cardiovascular Society (2023), for driving.",
    n: `An ICD is an implantable cardioverter-defibrillator. It treats VT and VF automatically: rapid pacing first, then a shock if needed. Secondary prevention means after cardiac arrest or sustained VT. Primary prevention is for clients at high risk of sudden death. A shock feels like a sudden, hard kick in the chest. Anxiety and depression are common afterward: offer support. Someone touching the client may feel a tingle but will not be harmed.

Near the end of life, discuss turning off the shock function as part of goals-of-care planning.

Call the device clinic right away for dizziness or light-headedness, a very slow, very fast or fluttering heartbeat, new shortness of breath, or hiccups that will not stop (HealthLink BC, 2022). Keep the home monitor plugged in near the bed. Avoid lifting the arm on the device side above the shoulder, and heavy lifting with it, for the time the team specifies.

Commercial drivers face stricter rules (Elsevier, 2024). In Ontario, physicians, nurse practitioners and optometrists must report certain high-risk conditions to the Ministry of Transportation (Ministry of Transportation, 2019). Tell staff about the device before MRI or surgery. Call 911 for fainting, chest pain, severe shortness of breath, new weakness or trouble speaking.

After catheter ablation: check the access site and distal pulses. Watch for bleeding, stroke and tamponade (falling BP, rising heart rate, distended neck veins).

Going Deeper, RN required and PN optional: over most pacemakers a magnet causes fixed-rate pacing; over most ICDs it suspends shocks. Use one only by policy, with cardiology or device clinic input. Monitor the client continuously, with external defibrillation immediately available while shocks are suspended.` });
  S({ k: "16.4 Scope in practice", t: "How predictable is this client?", max: 21, body: [
    { cards: [{ h: "RPN often cares for", c: "accent5", b: ["**Known, rate-controlled** permanent AF", "**Oral** metoprolol and apixaban", "Stable, with a clear care plan"] }, { h: "Needs RN care", c: "accent3", b: ["**New** AF with a rapid rate", "Borderline BP, **IV drugs being titrated**", "Cardioversion decision pending"] }], dot: true },
    { box: "scope", h: "RPNs consult promptly for", b: "**New or changed rhythm**, rate outside the plan, instability, **stroke signs, bleeding**, long QTc, markedly abnormal potassium or magnesium, or a new order for **IV antiarrhythmic, cardioversion or pacing**" }], src: "From the Scope in Practice box in section 16.4. See also College of Nurses of Ontario (2026).",
    n: `Recognizing that a rhythm has changed, assessing the client and escalating is every nurse's responsibility. Whether an RPN interprets rhythms on a telemetry unit depends on authority, the practice context (including employer policies) and the nurse's own competence, and on how complex, predictable and risky the client's condition is. It does not depend on the designation alone.

Consult the RN or the most responsible provider. Rate means persistently above or below the care plan parameters. Also consult for any situation outside your competence.

Before this slide, ask chapter question 17: which of four clients needs a consult?` });
  S({ dark: true, k: "Mrs. Meekis · the day before she flies home", t: "“She almost didn't come this time”", max: 21, body: [
    { quote: "The last time Mom was in a hospital down south, a nurse wrote that her dizziness was probably from drinking. She doesn't drink.", by: "Sharon, her daughter" },
    { box: "ask", b: "What do you say to Sharon? What must be ready at home before the plane leaves?" },
    { box: "canada", b: "**Never** blame symptoms such as confusion or dizziness on **stereotypes**. Examine your own assumptions." }],
    n: `Chapter question 29. Points to listen for: believe her, acknowledge the harm, apologize, and ask what would help. Do not defend the other nurse.

Offer Indigenous patient navigators and interpreters, and plan follow-up that works in the client's home community. Discharge planning includes Sharon, the Indigenous patient navigator, the device clinic and the nurse at the community nursing station, who will help with remote monitoring.

Her pacemaker problem was corrected, and the metoprolol was stopped.

The In Plain Sight review documented widespread stereotyping and discrimination against Indigenous people in B.C. health care, with harms up to and including death (Turpel-Lafond, 2020). Inuit women are over 40% less likely than non-Indigenous women to have a regular health care provider (Heart and Stroke Foundation of Canada, n.d.). In an Ontario study, AF was more common among Métis citizens, 2.1%, than in the general population, 1.4% (Atzema et al., 2015). Specialist rhythm care is concentrated in cities.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: from memory, write the five signs of instability. Then check them against the first takeaway.

For next time: Case 1 and Case 2 online, and the practice questions for sections 16.1 to 16.7.`);
  d.closing(["American Heart Association. (2025a)", "American Heart Association. (2025b)", "American Heart Association. (2025c)", "American Heart Association. (2025d)", "American Heart Association. (2025e)", "American Red Cross", "Andrade", "Appelboam", "Atzema", "Betts", "Canadian Cardiovascular Society. (n.d.)", "Canadian Cardiovascular Society. (2023)", "College of Nurses of Ontario. (2026)", "College of Nurses of Ontario. (2025)", "Doyle", "Drew", "Elsevier", "Heart and Stroke Foundation of Canada. (n.d.)", "Heart and Stroke Foundation of Canada. (2024)", "Heart and Stroke Foundation of Canada. (2025)", "Institute for Safe Medication Practices. (2024)", "Medical Council", "Queen", "Royal College", "Sandau", "Thrombosis Canada", "Turpel", "WisTech Open. (2023a)"]);
};
