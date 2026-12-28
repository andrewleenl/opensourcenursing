// Chapter 28. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch28_.*\.pptx$/.test(f));
exports.caps = {
  f1: "The normal urinary tract.",
  f4: "Where stones lodge.",
  f5: "Hydronephrosis and hydroureter.",
  f6: "Weak and strong pelvic floor muscles.",
  f7: "A normal prostate (left) and benign prostatic hyperplasia (right).",
  f9: "Transurethral resection of the prostate (TURP).",
  f10: "Cystoscopy." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f7", topics: ["Urinary infection, catheters and stones", "Retention and the kidney behind it", "Incontinence", "Prostate disorders and urologic cancers"],
    n: `Welcome to Chapter 28. Almost everything that goes wrong in this chapter is a failure of one of two normal jobs: moving urine in one direction without interruption, and emptying the bladder completely.

We follow Walter Desjardins, 74, who cannot void, and Amara Osei, 29, who has a stone and a fever.

Timing for two hours: baseline, infection and catheters, about 40 minutes; stones and retention, about 40; incontinence, prostate and cancer, about 40.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Tell **cystitis, pyelonephritis and asymptomatic bacteriuria** apart", "Explain how **a blockage harms the kidney,** and what to escalate", "Match **incontinence care** to its cause", "Care for clients with **stones, prostate disorders and cancer**", "**Prevent catheter infection;** test urine wisely", "Know when an **RPN consults the RN,** and report with SBAR"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things.

Pyelonephritis is infection of the kidney; cystitis is infection of the bladder; asymptomatic bacteriuria is bacteria in the urine without urinary symptoms.

Going Deeper content is required for RN students and optional for PN students. Questions tagged RN describe unstable, complex or unpredictable clients.` });
  S({ dark: true, k: "Walter Desjardins · Case 1, emergency department, 0200", t: "Severe pain, and no urine for about 12 hours", max: 22, body: [
    { vit: [["Blood pressure", "162/88", "", "bad"], ["Heart rate", "98", ""], ["Resp. rate", "20", ""], ["Temperature", "36.8 °C", ""], ["SpO₂", "96%", "room air"]] },
    { p: "Walter, 74, is restless. His lower abdomen is **firm, rounded and tender**. He has had a weak stream for about five years. Three days ago he started **diphenhydramine** for sleep, and he has been taking **pseudoephedrine** for a cold." },
    { box: "ask", b: "What do you think is wrong? What will you do first? Which medication worries you?" }],
    n: `He also has type 2 diabetes and hypertension, and takes ramipril [ACE inhibitor] and metformin [biguanide]. No costovertebral angle tenderness. No bowel movement in four days. His abdomen is dull to percussion above the pubis.

Answers (chapter questions 1 and 2): acute urinary retention. The firm, dull, tender swelling is a full bladder. Do a bladder scan. Diphenhydramine [first-generation antihistamine] weakens the bladder muscle, and pseudoephedrine [sympathomimetic decongestant] tightens the bladder neck.` });

  d.part("Baseline");
  S({ k: "Introduction", t: "One-way flow, and an empty bladder", split: .56, max: 21, left: [
    { ul: ["**Ureters** squeeze urine down; each has **three narrow points** where stones stick", "The **bladder** stores 400 to 500 mL at **low pressure**", "In males, the **prostate** wraps around the urethra"] },
    { box: "key", h: "The best defence against infection", b: "**Complete emptying.** Urine left behind lets bacteria multiply." }], right: [{ fig: "f1" }], src: "From the introduction to the chapter.",
    n: `Each ureter passes through the bladder wall at an angle, which works as a one-way valve. A bladder that has worked against a blockage for a long time loses its stretch and passes high pressure back to the kidneys.

Numbers for this chapter: urine output 0.5 to 1 mL/kg/h. Post-void residual less than 50 to 100 mL after a void of 100 mL or more; more than 200 to 300 mL is a large residual. Creatinine 50 to 110 µmol/L. Potassium 3.5 to 5.1 mmol/L. Specific gravity 1.003 to 1.030.

Most people first feel the bladder at about 150 to 250 mL. In older adults the bladder holds less and some nocturia is normal.

Privacy and dignity: ask permission before an examination, offer a same-gender nurse where possible, and accept a client's "no" without argument (chapter question 11).

Chronic kidney disease and diabetes affect Indigenous people in Canada at roughly two to five times the rates in the general population (Frejuk et al., 2021). The reasons are structural, and a blockage leaves less margin.` });
  S({ k: "Introduction", t: "Three receptors explain most of the medications", max: 21, body: [
    { table: [["Receptor", "What it does", "Medication"], ["**Muscarinic,** bladder muscle", "Makes the bladder **contract**", "**Antimuscarinics** calm an overactive bladder"], ["**Beta-3,** bladder muscle", "**Relaxes** the bladder so it can store", "**Mirabegron** stimulates it"], ["**Alpha-1,** bladder neck, prostate, blood vessels", "**Tightens** the outlet", "**Tamsulosin** relaxes the outlet, and can **lower blood pressure**"]], w: [3.6, 3.6, 5], less: 0 },
    { box: "ask", b: "An older man already has trouble emptying his bladder. Which of these three medications worries you most?" }], src: "From Table 28.2 of the chapter.",
    n: `Points to listen for: an antimuscarinic. It can stop a bladder from emptying, because it weakens the bladder muscle further and can cause acute retention. Do a bladder scan first. Tamsulosin can also cause a fall when he stands up.

To empty, nerves from S2 to S4 release acetylcholine, the bladder muscle contracts and both sphincters relax. A spinal cord injury, a stroke, nerve damage from diabetes or a medication can interrupt this and cause retention or incontinence.

Mirabegron [beta-3 adrenergic agonist]; tamsulosin [alpha-1 adrenergic antagonist].` });

  d.part("Urinary tract infection");
  S({ k: "28.1 Urinary tract infection", t: "Where is the infection?", max: 21, body: [
    { table: [["Level", "What you will see", "Unwell in the whole body?"], ["**Cystitis:** bladder", "**Burning, frequency, urgency,** suprapubic discomfort, sometimes visible blood", "Usually not"], ["**Pyelonephritis:** kidney", "**Fever, rigors, flank pain** or costovertebral angle tenderness, nausea and vomiting", "**Yes**"], ["**Urosepsis:** whole body", "Fever or **low** temperature, fast heart rate and breathing, low BP, **change in mental state**", "**Yes: a medical emergency**"]], w: [3.2, 6, 3], less: 0 },
    { box: "key", h: "Not a symptom of infection", b: "**Cloudy or strong-smelling urine.** It usually means the urine is concentrated." }], src: "From Table 28.4 of the chapter. On cloudy urine: Public Health Agency of Canada (2018).",
    n: `Rising lactate also fits urosepsis. Fever suggests the infection is no longer confined to the bladder.

Bowel bacteria, usually Escherichia coli, climb the urethra. The female urethra is short and opens close to the vagina and anus. In males, risk is low until an enlarged prostate stops the bladder from emptying. Other risks: catheters, sexual activity, constipation, poorly controlled diabetes, low fluid intake, pregnancy, and age, especially after menopause.

A complicated infection has something that predicts a harder course: obstruction, a stone, a catheter, urine left in the bladder, pregnancy, a weakened immune system, poorly controlled diabetes, reduced kidney function, a recent urological procedure, or male sex.

In a frail older adult, delirium or a decline in function is a reason to assess thoroughly, not proof that the urine is the cause.` });
  S({ k: "28.1 What to do first", t: "Cultures before the first dose, then no delay", max: 21, body: [
    { steps: ["**Airway, breathing, circulation, alertness.** Count the respiratory rate", "**Escalate** deterioration", "**Cultures first;** blood cultures from **two separate sites** if febrile or unwell", "**Antimicrobials on time,** dose right for kidney function", "**Bladder scan:** is urine left behind?", "**Relieve symptoms,** hydrate, prevent falls"], cols: 2 },
    { box: "safety", h: "No catheter for convenience", b: "And do not wait for a culture result to escalate: it takes **24 to 48 hours**." }], src: "From section 28.1 of the chapter.",
    n: `Collect a midstream urine specimen before the first antimicrobial dose, because a single dose can make a culture useless. In a client with signs of sepsis, draw cultures first only when this does not delay treatment: the first dose is given without delay. Send it promptly or refrigerate it. Two sites help tell skin bacteria from a true bloodstream infection. A normal white cell count does not rule out serious infection in an older adult.

Give analgesia, acetaminophen [non-opioid analgesic and antipyretic] and antiemetics as ordered. Monitor blood glucose in diabetes.

Uncomplicated cystitis: a short oral course. Pyelonephritis: a medication that reaches kidney tissue, and a longer course. A client with pyelonephritis who is vomiting, hypotensive, pregnant or immunocompromised needs IV therapy and admission. If the tract is also blocked, drainage comes first.

Who does what: the RN leads the assessment and escalation; the RPN monitors, collects specimens and consults the RN as the client becomes less predictable. A UCP confirmed as competent may help with toileting and report changes.

Before this slide, ask chapter question 24.` });
  S({ k: "28.1 When to escalate", t: "Notify the most responsible provider urgently", max: 21, big: true, body: [
    { table: [["Look at", "Notify urgently, any one of"], ["**Blood pressure**", "Systolic **below 90,** or down **more than 40** from baseline"], ["**Heart rate, breathing**", "Above **100 with fever;** any new respiratory rate of **22 or higher**"], ["**Mental state**", "New **confusion, drowsiness or agitation**"], ["**Temperature**", "Above **38.0 °C with rigors,** or below **36.0 °C**"], ["**Kidney, blood flow**", "Lactate above **2.0;** urine below **0.5 mL/kg/h** or none; rising creatinine"], ["**Site**", "**Fever with known or suspected obstruction;** new flank pain during cystitis treatment"]], w: [3, 9.2], less: 0 },
    { box: "safety", h: "Rapid response or code team, by your organization's criteria", b: "Low BP that does not respond to a **first fluid bolus,** a **marked change in alertness,** or **difficulty breathing**" }], src: "From the Clinical Safety box in section 28.1.",
    n: `These apply to any client with a suspected or confirmed urinary tract infection. The rapid response criteria are typical ones: know your own organization's.

Lactate is in mmol/L. Above 2.0 is an escalation trigger in infection, even though the laboratory's upper limit is 2.5.

A blocked, infected urinary tract needs drainage. Antimicrobials alone will not treat it.

Then try chapter question 16: which of four clients do you assess first?` });
  S({ k: "28.1 SBAR", t: "“I'm concerned she's septic from a urinary source”", max: 20, big: true, body: [
    { table: [["", "Mrs. R., 81, admitted three days ago after a fall"], ["**Situation**", "“I'm concerned she's septic from a urinary source and **needs to be seen now**.”"], ["**Background**", "“She has type 2 diabetes and takes ramipril. **No catheter.** Until today … her blood pressure ran around **130/70**.”"], ["**Assessment**", "“She's **38.4 °C,** heart rate 104, respiratory rate **24,** blood pressure **98/56,** and **newly drowsy,** with right flank tenderness and dysuria. Bladder scan 40 mL. Urine and blood cultures … are sent.”"], ["**Recommendation**", "“I think she needs intravenous access, fluids, a lactate, creatinine and blood count, and **intravenous antimicrobials now**. Can you come and assess her?”"]], w: [2.8, 9.4], less: 0 }], src: "From the Clinical Judgment box in section 28.1.",
    n: `Read the call aloud, then have pairs practise it. The nurse ends: "If she drops further I'll call the rapid response team."

Why it is infection and not only confusion: she has dysuria, fever and flank tenderness. Fast breathing, a blood pressure below her baseline and new drowsiness show a whole-body response. The bladder scan matters because obstruction would change the plan.

If she worsens despite fluids and antimicrobials, think obstruction or abscess. Escalate before you finish the documentation, and stay with her.` });
  S({ k: "28.1 Medications", t: "Check kidneys, allergies and the culture result", max: 20, big: true, body: [
    { table: [["Medication", "Know"], ["**nitrofurantoin** [nitrofuran antimicrobial]", "**Cystitis only, not the kidney.** With food; brown urine is harmless. Question it if creatinine clearance is under 60 mL/min"], ["**trimethoprim–sulfamethoxazole** [sulfonamide antibiotic combination]", "**Sulfonamide allergy; rash.** Raises **potassium** and, with warfarin, the **INR**. Contraindicated in pregnancy and breastfeeding"], ["**ceftriaxone** [third-generation cephalosporin]", "IV, once daily, for pyelonephritis"], ["**gentamicin** [aminoglycoside antibiotic]", "Can damage **kidneys and inner ear;** needs drug levels"], ["**ciprofloxacin** [fluoroquinolone antibiotic]", "Kept in reserve: **tendon rupture**. Separate from calcium, iron, antacids"]], w: [4.8, 7.4], less: 0 },
    { box: "safety", h: "Hold or question the dose", b: "**Kidney function worse. New rash or breathing change. Rising potassium** on trimethoprim–sulfamethoxazole. **Organism resistant**." }], src: "From the Medications box in section 28.1. On trimethoprim–sulfamethoxazole: AA Pharma Inc. (2026).",
    n: `Ask about allergies before any antimicrobial. Nitrofurantoin is not given during labour and delivery; with long-term use, report a new cough, breathlessness, numbness or tingling. Ceftriaxone as an intermittent infusion runs over 20 to 30 minutes in adults (Fresenius Kabi Canada Ltd., 2023). Potassium matters most in a client on ramipril or spironolactone. Cephalexin [first-generation cephalosporin] and amoxicillin–clavulanate [beta-lactam with beta-lactamase inhibitor] are alternatives, including in pregnancy.

Teach: finish the full course; drink enough that urine stays pale; empty the bladder completely; pass urine after sexual activity; wipe front to back. Seek care the same day for fever or shaking chills; pain in the back or side; vomiting so fluids or tablets will not stay down; feeling confused or unusually sleepy; little or no urine; or symptoms no better after two to three days of the antibiotic. If you cannot reach a provider quickly, go to the emergency department.

Before this slide, ask chapter question 12. Then try question 13, a calculation.` });
  S({ k: "28.2 Should you send urine?", t: "Test for symptoms, not for colour or smell", max: 21, body: [
    { table: [["Send a culture", "Do not send"], ["**Dysuria, urgency, frequency** or suprapubic pain", "**Cloudy or strong-smelling** urine, no symptoms"], ["**Fever with flank pain** (with blood cultures)", "**New confusion** in an older adult, no urinary symptoms or fever: **look for other causes first**"], ["**Pregnancy** screening visit; before an **invasive urological procedure**", "**Catheter,** no symptoms"]], w: [6, 6.2], less: 0 },
    { box: "key", h: "Asymptomatic bacteriuria is colonization", b: "**Up to half** of older adults in long-term care have bacteria in the urine without an infection. In most people, treating it **does not help and causes harm**." }], src: "From Table 28.6. Sources: Choosing Wisely Canada (n.d.), for the rate; Public Health Ontario (2019b), for treatment.",
    n: `Harms of treating it: adverse drug effects, Clostridioides difficile infection, resistant bacteria, and a stopped search for the real cause of the confusion.

Other causes of new confusion to check: dehydration, a new medication or interaction, poor sleep, an injury, low oxygen, low blood glucose, pain, constipation, retention, and infection somewhere else (Public Health Ontario, 2019a).

Nurses are told not to dipstick or culture urine unless urinary symptoms are present (Canadian Nurses Association & Infection Prevention and Control Canada, 2024). Deciding not to dipstick is a nursing decision.

Before this slide, ask chapter questions 14 and 15.` });
  S({ k: "28.2 Catheter infection", t: "Every catheter needs a reason every day", max: 21, body: [
    { cards: [{ h: "Before you insert", c: "accent3", b: ["**Bladder scan,** toileting, commode or external device first", "Never for **convenience,** or a specimen the client can void", "**Aseptic,** sterile closed system, smallest effective size"] }, { h: "While it is in", c: "accent5", b: ["**Closed system;** specimens from the **sampling port**", "Bag **below the bladder, off the floor**", "**Daily meatal care, soap and water;** no routine irrigation or scheduled changes"] }], dot: true },
    { box: "key", h: "The biggest risk factor", b: "**How long it stays in.** Ask for removal as soon as the reason is gone." }], src: "From section 28.2 of the chapter.",
    n: `Good reasons are few: acute retention or obstruction that cannot be relieved another way; exact urine output in a critically ill client; selected surgical reasons; healing of an open sacral wound in an incontinent client; and comfort at the end of life. Get the client's informed agreement.

Bacteria form biofilm on the catheter within hours, and antimicrobials cannot clear bacteria inside it. Fever, rigors, new flank or suprapubic pain, new delirium, or a change in blood pressure and heart rate may be the only cues. If the urinary tract is the likely source, remove or replace the catheter before or at the start of treatment. Take the specimen from the new catheter or sampling port, never the drainage bag.

Practice story: Mr. Okonkwo was walking by day four, but his catheter was still in. Priya, an RPN, raised it at handover with the facts checked. It had stayed in because reviewing it was nobody's job. Ask: on your last placement, who reviewed whether each catheter was still needed?

Before this slide, ask chapter question 17.` });

  d.part("Stones");
  S({ k: "28.3 Urolithiasis", t: "A stone is a crystal that stopped moving", split: .62, max: 21, left: [
    { ul: ["**Severe flank pain in waves.** The client cannot keep still", "Pain moves **toward the groin,** labia or testicle", "**Nausea, vomiting;** blood, usually found only on testing"] },
    { box: "safety", h: "Fever does not belong", b: "**Fever suggests infection.** Behind a blockage, it is an emergency." },
    { box: "teach", b: "**Pale urine. Less salt.** Keep eating **calcium with meals. Strain** all urine and keep what you catch." }], right: [{ fig: "f4" }], src: "From section 28.3 of the chapter.",
    n: `A client with peritonitis lies rigid and still; this client paces or writhes. No urine suggests both sides are blocked, or the client's only working kidney.

A stone in the renal pelvis may cause no symptoms for years. A stone in the bladder causes frequency, urgency and pain on passing urine. Most stones are calcium oxalate. Low fluid intake is the main risk. The Canadian target after a stone is at least 2.5 L of urine a day (Bhojani et al., 2022).

Cutting out calcium can make calcium oxalate stones more likely: calcium with meals binds oxalate in the bowel.

Seek care the same day for: fever or shaking chills with the pain; pain not controlled with the prescribed medication; persistent vomiting; little or no urine; or feeling faint. Fever with stone pain is an emergency.

Prevention medications, such as potassium citrate, hydrochlorothiazide or allopurinol, work only while they are taken.

Before this slide, ask chapter question 19.` });
  S({ k: "28.3 Care", t: "Relieve pain, and check the kidney before an NSAID", max: 21, body: [
    { cards: [{ h: "What to do first", c: "accent3", b: ["Check for **fever and sepsis** with the pain", "**Relieve pain promptly,** then reassess", "Watch **urine output and creatinine;** control vomiting"] }, { h: "Procedures", c: "accent4", b: ["Many stones **under 10 mm** pass", "**Lithotripsy:** blood in urine and colic expected", "**Stent:** urgency, frequency, blood-tinged urine expected"] }], dot: true },
    { box: "meds", h: "ketorolac, ibuprofen [NSAID]", b: "Work very well in colic, but can cause **acute kidney injury** if the client is **dehydrated, obstructed or has a reduced eGFR**. **Rising creatinine? Question the order.**" }], src: "Sources: Lee et al. (2021), for stones; Fresenius Kabi Canada Ltd. (2026), for ketorolac.",
    n: `Pain that is not relieved is also a cue that the blockage is not clearing. Ketorolac: rehydrate a client who is low in fluid volume before it is started.

Tamsulosin may be prescribed to relax the ureter, although the evidence is mixed. Teach the client to rise slowly.

A procedure is needed when the stone is unlikely to pass, pain cannot be controlled, infection or kidney injury is present, or the client has only one kidney. Before shock wave lithotripsy, anticoagulants and bleeding disorders must be dealt with, because it can cause bleeding around the kidney. Stent symptoms settle after it is removed.` });
  S({ dark: true, k: "Amara Osei · Case 2, on arrival, 0640", t: "“Just needs something stronger for the pain”", max: 21, body: [
    { vit: [["Temperature", "39.2 °C", "", "bad"], ["Heart rate", "118", "", "bad"], ["Resp. rate", "26", "", "bad"], ["Blood pressure", "86/48", "", "bad"], ["Lactate", "3.8", "0.5–2.5", "bad"], ["Creatinine", "148", "50–110", "bad"]] },
    { p: "Amara, 29, has a **7 mm stone** blocking her right ureter. She has shaking chills and has been vomiting since midnight. She is drowsy and **not oriented to time**." },
    { box: "ask", b: "Which findings do you escalate? Will antibiotics alone fix this? Is ketorolac a good choice?" }],
    n: `White cells 18.4, SpO₂ 95% on room air, right costovertebral angle tenderness. CT shows moderate right hydronephrosis. She is not pregnant.

Answers (chapter questions 20 to 23): escalate the blood pressure, respiratory rate, lactate, new disorientation, and fever with a known obstruction. The priority is sepsis from a blocked, infected kidney with poor blood flow to her tissues. Antibiotics alone will not work because the space cannot drain. Expect an IV crystalloid bolus, blood cultures then ceftriaxone, urgent urology consultation, and urine output of at least 0.5 mL/kg/h. No ketorolac: she is hypotensive and her creatinine is high. Do not withhold all analgesia.

RN calculation: chapter question 27.` });
  S({ k: "28.3 Clinical safety", t: "Blocked and infected: drain it", max: 22, body: [
    { steps: ["Antimicrobials **cannot clear urine that cannot drain**", "Rising pressure **pushes bacteria into the blood**", "Drain with a **ureteric stent,** or a **nephrostomy** through the flank", "Treat the stone **later,** once the infection is controlled"], cols: 2 },
    { box: "safety", h: "Escalate immediately", b: "**Fever above 38.0 °C with known or suspected obstruction. Low BP or fast heart rate with flank pain. No urine,** or below 0.5 mL/kg/h. **Rising creatinine. Pain not controlled** by ordered analgesia. **Persistent vomiting** that prevents oral intake." }], src: "From the Clinical Safety box in section 28.3. On drainage: Lee et al. (2021).",
    n: `Draining the kidney reduces deaths. A stent is a thin tube placed from below; a nephrostomy is a tube through the skin of the flank into the kidney.

What happened to Amara: she went to the operating room at 0915. Twelve hours after the procedure her lactate was 1.4, down from 3.8; urine output averaged 1.1 mL/kg/h; creatinine was 118; temperature 37.4 °C; and she was fully oriented. Her urine was blood-tinged, with urgency and burning, and she asked whether the infection had come back.

Ask the class what best shows that treatment worked (chapter question 25, RN): the lactate and the urine output. Blood-tinged urine, urgency and burning are expected with a stent. The antimicrobial course continues.` });

  d.part("Retention");
  S({ k: "28.4 Obstruction", t: "Pressure backs up to the kidney", split: .56, max: 21, left: [
    { steps: ["The **outlet narrows;** the bladder pushes harder", "The muscle **thickens, then tires**", "Urine is left behind and **pressure backs up**", "The **kidneys swell:** hydronephrosis", "**Creatinine and potassium rise**"] },
    { box: "key", b: "**Chronic** retention is more dangerous for the kidneys: **it does not hurt enough** to bring the client in." }], right: [{ fig: "f5" }], src: "From section 28.4 of the chapter.",
    n: `Early relief reverses much of this. If relief comes late, the damage may be permanent. In the drawing, compare the swollen kidney and wide, twisted ureter on the right with the normal side.

Acute retention: a sudden inability to void, with a tight, painful bladder. The pain alone makes this an emergency. In an older adult, agitation or new delirium may be the main sign.

Chronic retention: hesitancy, a weak stream, dribbling, nocturia, overflow leaking, repeated infections, and a bladder that can be felt but is not tender. The bladder may hold a litre or more. Some clients report nothing, and the first sign is a raised creatinine.` });
  S({ k: "28.4 Causes", t: "Review the medication list first", max: 21, body: [
    { cards: [{ h: "Blockage", c: "accent2", b: ["**Enlarged prostate**", "Stricture, stone, clot, tumour", "**Constipation**", "Kinked or blocked catheter"] }, { h: "Nerve or muscle", c: "accent4", b: ["**Spinal cord injury,** multiple sclerosis, stroke", "Diabetes nerve damage", "After **surgery and anesthesia**"] }, { h: "Medications", c: "accent3", b: ["**Anticholinergics,** many antihistamines", "**Decongestants**", "**Opioids**", "Amlodipine"] }], dot: true },
    { box: "safety", h: "Overflow leaking is a sign of retention", b: "**Not an overactive bladder.** An anticholinergic makes it **much worse**." }], src: "From section 28.4 of the chapter.",
    n: `Benign prostatic hyperplasia is by far the most common cause in older males. Cauda equina syndrome, pressure on the nerves at the base of the spine, is another nerve cause. In any new retention, ask about back pain, leg weakness and numbness of the buttocks and inner thighs. In a spinal cord injury at or above T6, a full bladder or blocked catheter can trigger autonomic dysreflexia, a dangerous rise in blood pressure: check the bladder first.

Medications: oxybutynin [antimuscarinic], many antihistamines, amitriptyline [tricyclic antidepressant] and antipsychotics weaken bladder contraction. Pseudoephedrine tightens the bladder neck. Hydromorphone [opioid agonist] weakens the bladder and dulls the urge to void. Calcium channel blockers such as amlodipine can weaken contraction.` });
  S({ k: "28.4 What to check and do", t: "Scan first, then act on the cue", max: 20, big: true, body: [
    { table: [["Cue", "Do"], ["**No void for 8 hours;** firm, tender swelling", "**Bladder scan now.** Notify; prepare for a catheter. **No fluids to “encourage” voiding**"], ["**Constant dribbling,** feels full", "**Scan** before you call it incontinence"], ["**High potassium** with retention", "**Report urgently.** Expect ECG monitoring. **Question ramipril and metformin** before giving them"], ["**Catheter drains nothing,** pain", "Check for **kinks and loops,** reposition, look for clots. **Escalate**"], ["**Fever,** known obstruction", "**Escalate immediately**"]], w: [4.4, 7.8], less: 0 },
    { box: "key", h: "Residual after a void of 100 mL or more", b: "**Under 50 to 100 mL** is generally normal. **More than 200 to 300 mL** is large. Follow your agency's protocol." }], src: "From Table 28.7. On residuals: Registered Nurses' Association of Ontario (2020); Asimakopoulos et al. (2016).",
    n: `Before this slide, ask chapter question 4. The answer is reviewed on the next slide.

A bladder scan is non-invasive, can be repeated, and is within both RPN and RN practice. Between 100 and 200 mL, read the number with the client's symptoms and repeat the scan.

Escalate a catheter that drains nothing for irrigation or replacement. Do not assume the client is making no urine until the catheter is proven clear.

The blockage is relieved with a catheter through the urethra if possible, or through the lower abdomen. Intermittent catheterization is preferred where the client can manage it. A blocked ureter needs a stent or a nephrostomy. Then treat the cause.

If you meet resistance with a catheter: stop, do not persist, remove it, consult the RN and make sure the provider is notified (chapter question 18).` });
  S({ dark: true, k: "Walter Desjardins · bladder scan 920 mL", t: "His morning ramipril and metformin are due", max: 22, body: [
    { vit: [["Creatinine", "212", "was 104", "bad"], ["Urea", "14.2", "2.9–8.2", "bad"], ["Potassium", "5.6", "3.5–5.1", "bad"], ["eGFR", "28", "60 or more", "bad"], ["Bicarbonate", "19", "23–29", "bad"], ["Sodium", "138", "135–145"]] },
    { p: "Ultrasound shows **hydronephrosis on both sides,** a thick bladder wall and an enlarged prostate. The urine shows no sign of infection." },
    { box: "ask", b: "What has the blockage done to his kidneys? Do you give the two medications?" }],
    n: `His creatinine of 104 was six months ago. He is afebrile, with white cells of 8.2.

Review the answers (chapter question 4, and question 3 for RN): the obstruction has reached the upper tract and harmed kidney function: creatinine has doubled, both kidneys are swollen, potassium is high and bicarbonate is low. Report the results now, and question ramipril and metformin with the prescriber before giving either.

Next: a 16 Fr catheter is inserted with sterile technique and 980 mL drains almost immediately. The pain is "completely gone." Diphenhydramine and pseudoephedrine are stopped and tamsulosin is started at bedtime. Before he first gets up after that dose, check blood pressure sitting and then standing (chapter question 6).` });
  S({ k: "28.4 After the bladder is drained", t: "He feels better. Your monitoring goes up", max: 21, body: [
    { cards: [{ h: "Post-obstructive diuresis", c: "accent2", b: ["**More than 200 mL/h for two hours in a row,** or **more than 3 L in 24 hours**", "**Low volume, low BP,** low potassium and magnesium"] }, { h: "Watch", c: "accent3", b: ["**Hourly** intake and output", "BP **lying, then sitting or standing**", "**Daily weight;** blood in the urine"] }], dot: true },
    { box: "safety", h: "Report", b: "**Output above 200 mL/h for two hours, a drop in BP, or a falling potassium.** Sooner if output is much higher, or the client is **dizzy or weak**." }], src: "Source: Halbgewachs and Domes (2015).",
    n: `Expect fluid and electrolyte replacement guided by repeated blood work. Keep a client whose postural drop causes symptoms in bed, change position in stages, and use fall precautions.

A physiological diuresis usually settles within about 24 hours. More than 48 hours is pathological and needs continued replacement and monitoring. Practice has moved away from routinely clamping the catheter to drain in stages; follow your organization's policy.

Going Deeper, RN required and PN optional: built-up urea pulls water into the urine; back pressure has injured the part of the kidney that concentrates urine; and injured tubules lose sodium, potassium and magnesium.

Before this slide, ask chapter question 5.` });
  S({ dark: true, k: "Walter Desjardins · 0830, six hours after the catheter", t: "He felt “swimmy” when he sat up for breakfast", max: 21, body: [
    { table: [["", "Before", "Now"], ["Blood pressure", "138/76", "**96/54 lying, 82/48 sitting**"], ["Heart rate", "84", "**94 lying, 112 sitting**"], ["Urine", "980 mL at first", "**2850 mL** in six hours"], ["Potassium", "5.6", "**3.2**"], ["Magnesium", "Not known", "**0.58** (0.65–1.05)"], ["Creatinine", "212", "168"]], w: [3.4, 3.8, 5], less: 0 },
    { box: "ask", b: "His creatinine is better. Is he? What do you do in the next five minutes?" }],
    n: `"Before" means just after the catheter for the vital signs, and the first blood work for the results. He is drowsier, though rousable and oriented. Weight is down 2.4 kg, sodium 132, specific gravity 1.002. He has had only two cups of tea. He is afebrile and the catheter is draining freely.

Answers (chapter question 7, RN, with question 9): post-obstructive diuresis with low fluid volume. Help him lie back down, keep him in bed with fall precautions, and report the output, postural drop and potassium now; question the bedtime tamsulosin. Then monitor hourly urine output against intake, and blood pressure lying and then sitting with the heart rate. Do not clamp the catheter or limit fluids.

Then try chapter question 8, putting the postural blood pressure steps in order, and question 10.` });
  S({ k: "28.4 Scope in practice", t: "Same word on the whiteboard, different client", max: 20, big: true, body: [
    { cards: [{ h: "Client A, 68: RPN, independently", c: "accent5", b: ["450 mL after hernia repair, **relieved once**", "**Voids normally,** residuals under 50 mL, **normal creatinine**"] }, { h: "Client B, 79: RN provides or directs", c: "accent3", b: ["**1400 mL,** chronic; creatinine 96 to **214**", "Potassium **5.8;** 2800 mL of urine in six hours"] }], dot: true },
    { box: "scope", h: "RPNs consult the RN, and make sure the provider is notified, for", b: "**Acute retention with pain,** or cannot void and scan above protocol. **Urine below 0.5 mL/kg/h, or above 200 mL/h** after relief. **Creatinine, potassium or urea high or rising. Catheter** still not draining after checks. **Fever or sepsis** with known or suspected obstruction. **Frank blood or clots. Resistance: stop. Bladder irrigation,** or a return from transurethral resection. With any of these: **new confusion, low BP or a big change in vital signs**." }], src: "From the Scope in Practice box in section 28.4. See also College of Nurses of Ontario (2026b).",
    n: `Client B's risks are shock, a dysrhythmia and permanent kidney damage. An RPN may deliver parts of this care in close consultation with the RN.

Full wording of some triggers: the client cannot void and the scan is above the volume in your organization's protocol; the catheter stops draining and does not restart after you check the whole system for kinks, loops and position; catheterization is difficult, or the client has a urethral stricture, a prostate history or previous urological surgery; continuous bladder irrigation is running or being considered; new confusion, hypotension or a significant change in vital signs with any of these. New retention or overflow with back pain, leg weakness, saddle numbness or new loss of bowel control may be cauda equina syndrome or spinal cord compression: escalate immediately.

The trigger is not the task. It is the change in how predictable the client is.

UCPs: a UCP whose competence has been confirmed may help with toileting and record urine output for a stable client (chapter question 26; College of Nurses of Ontario, 2025).` });

  d.part("Incontinence");
  S({ k: "28.5 Urinary incontinence", t: "What has failed? The treatments are opposites", max: 20, body: [
    { table: [["Type", "What you will see", "Treatment aims to"], ["**Stress**", "Small leaks with **coughing, lifting,** laughing; no urge", "**Strengthen closure:** pelvic floor training"], ["**Urge**", "**Sudden strong urge,** then often a large leak", "**Calm the bladder:** bladder training, less caffeine"], ["**Overflow**", "**Dribbling,** bladder can be felt, **high residual**", "**Relieve the blockage** or support emptying"], ["**Functional**", "**Cannot reach the toilet** in time", "**Improve access:** mobility aids, prompted toileting, quick call bell"]], w: [2, 5, 5.2], less: 0 },
    { box: "ask", h: "Ask everyone", b: "“Many people leak urine sometimes. **Does that happen to you?**”" }], src: "From Table 28.8 and section 28.5 of the chapter.",
    n: `Mixed incontinence is both stress and urge, common in older women: treat the more bothersome part first, starting with pelvic floor training. Constant leakage with no pattern suggests an abnormal opening such as a fistula and needs surgical assessment.

Incontinence is a leading reason older adults move into long-term care, and clients rarely raise it (National Institute on Ageing, 2023).

Check: a bladder diary for two to three days, a post-void residual before treating anything as urge incontinence, urinalysis when leakage is new or comes with urinary symptoms, medications, function and environment, skin, and bowels.

Rule out reversible causes: infection, constipation, medications, retention and delirium. Protect the skin and prevent falls. Do not use a catheter to manage incontinence. Reduce evening fluids for nocturia, but do not restrict fluids overall.

Report pain, blood in the urine, fever, new difficulty passing urine, a high residual or a bladder that can be felt.

Before this slide, ask chapter question 28.` });
  S({ k: "28.5 Pelvic floor training", t: "Squeeze, hold, then let go completely", split: .5, max: 21, left: [
    { steps: ["Squeeze as if stopping **wind and urine** at once", "Hold about **three seconds,** then **relax fully**", "Build to **10 to 15** repetitions, **three times a day**", "Supervised training for **at least three months**"] },
    { box: "teach", b: "Keep the **abdomen, buttocks and thighs relaxed,** and keep breathing. **Do not practise while urinating.**" }], right: [{ fig: "f6" }], src: "From the Patient Education box in section 28.5: Registered Nurses' Association of Ontario (2020).",
    n: `You should feel a lift and a tightening inside, not a push down. Tightening the abdomen pushes down on the bladder and makes leaking more likely. Stopping the stream once helps to find the muscles, but doing it regularly interferes with normal emptying. Practise lying, sitting and standing. If the client cannot find the right muscles, ask for a referral to a pelvic floor physiotherapist.

It is also used for men after prostate surgery. Tell the provider about pain, blood in the urine, fever, or new difficulty passing urine.

Medications for urge incontinence are added to conservative measures, not used instead of them. Antimuscarinics such as oxybutynin, tolterodine and solifenacin: dry mouth, constipation, blurred vision, retention and, in older adults, confusion; contraindicated in narrow-angle glaucoma and avoided where retention is possible. Check the anticholinergic load of the whole medication list. Mirabegron is often preferred in older adults; monitor blood pressure, because it can raise it.

Before this slide, ask chapter question 29.` });
  d.q("q25", { k: "Check your understanding", t: "Which finding means you question oxybutynin?", why: [["A", "A **large residual:** this is **overflow,** not urge. Oxybutynin could cause **complete retention**"], ["Not B", "Nocturia happens in **both** urge incontinence and blockage"], ["Not C", "This argues against infection, but **does not show why** he leaks"], ["Not D", "Amlodipine can weaken the bladder a little: **far weaker evidence**"]],
    n: `Give students 30 seconds alone, then ask for a show of hands before anyone explains.`,
    na: `The bladder scan is the assessment that tells overflow from urge incontinence. That is why it comes before any antimuscarinic. Oxybutynin [antimuscarinic] weakens bladder contraction by blocking muscarinic receptors.

Key point from the chapter: do a bladder scan before a catheter, before calling leakage incontinence and before any antimuscarinic.` });

  d.part("Prostate");
  S({ k: "28.6 Benign prostatic hyperplasia", t: "The gland squeezes the urethra", split: .5, max: 21, left: [
    { cards: [{ h: "Voiding symptoms", c: "accent3", b: ["Hesitancy, **weak stream,** straining, dribbling"] }, { h: "Storage symptoms", c: "accent4", b: ["Frequency, urgency, **nocturia**"] }], cols: 1, dot: true },
    { box: "key", b: "Treat by **how bothersome** the symptoms are, **not prostate size alone**. Mild symptoms need no medication." },
    { box: "teach", b: "**Cold remedies and antihistamines** can trigger retention. **Cannot pass urine? Emergency department.**" }], right: [{ fig: "f7" }], src: "From section 28.6 of the chapter. On treatment: Elterman et al. (2022).",
    n: `BPH is a non-cancerous growth. A hormone, DHT, drives growth, and tight smooth muscle adds to the squeeze. Storage symptoms come from the thickened, irritable bladder.

Complications: retention, repeated infections, bladder stones, blood in the urine, hydronephrosis and chronic kidney disease. Worsening symptoms, retention, infection or a rising PSA need specialist assessment. Assessment covers symptoms, a digital rectal examination, urinalysis, post-void residual and creatinine. BPH feels smooth, firm, rubbery and evenly enlarged; a hard or lumpy area raises the question of cancer. Your part: explain, drape, confirm that he agrees, and give him privacy.

Teach: drink less in the evening, limit caffeine and alcohol, void again after a short wait, treat constipation, and check with a pharmacist before cold remedies. Seek care the same day for fever, flank pain or visible blood in the urine.` });
  S({ k: "28.6 Medications", t: "Days for one class, months for the other", max: 20, big: true, body: [
    { table: [["Medication", "Watch, hold or question"], ["**tamsulosin** [alpha-1 adrenergic antagonist]: works in **days to two weeks**", "BP **lying, then sitting or standing**. **Hold and consult:** symptomatic drop on standing, systolic below the stated limit, fainting. Tell the **cataract** surgeon"], ["**finasteride** [5-alpha-reductase inhibitor]: works in **3 to 6 months**", "**Roughly halves PSA**. Anyone who is or may become pregnant must **not handle crushed or broken tablets**. Libido, erection problems"], ["**tadalafil** [phosphodiesterase-5 inhibitor]", "**Never with nitrates,** including a spray. Not recommended with an alpha-blocker for BPH"], ["**oxybutynin** [antimuscarinic]", "**Not without a documented residual.** Hold and consult: residual rising, new difficulty voiding"]], w: [5, 7.4], less: 0 }], src: "From Table 28.9: Elterman et al. (2022); Organon Canada Inc. (2023); Eli Lilly Canada Inc. (2016).",
    n: `Tamsulosin is given at the same time each day. Teach the client to rise in stages, and to sit or lie down if dizzy or weak. Caution with sildenafil and similar medications. Doxazosin and terazosin need the dose increased in steps, with blood pressure monitoring, and carry a higher risk of low blood pressure after the first dose. Alpha-blockers cause floppy iris syndrome during cataract surgery.

Finasteride and dutasteride shrink the gland; a trial of at least 6 months is usually needed. A PSA that does not fall, or that rises on treatment, needs urology review. Men should not donate blood during treatment; after dutasteride, not until at least 6 months after the last dose (GlaxoSmithKline Inc., 2026). The client tells anyone who orders a PSA test.

Use oxybutynin with great caution in this population: monitor for confusion in older adults.

Before this slide, ask chapter question 31.` });
  S({ k: "28.6 After TURP", t: "Subtract the irrigation from the output", split: .56, max: 21, left: [
    { ul: ["Irrigate **faster** for bright red drainage or clots, **slower** as it clears", "**Drainage out − irrigation in = true urine**"] },
    { box: "safety", h: "A blocked catheter is an emergency", b: "**Suprapubic pain, spasm, sudden fall in outflow, thicker or darker outflow.** Check for kinks and **escalate promptly**." },
    { box: "ask", b: "In 4 hours, 4000 mL ran in and 4130 mL drained out. He weighs 80 kg. Is his urine output safe?" }], right: [{ fig: "f9" }], src: "From the Clinical Safety box in section 28.6.",
    n: `Answer (chapter question 34): 4130 minus 4000 is 130 mL in 4 hours, or 32.5 mL/h. That is 0.41 mL/kg/h, below 0.5, so report it. Charting irrigation fluid as urine hides a low output completely.

Continuous bladder irrigation runs through a three-way catheter so that clots do not block it. Manual irrigation after TURP is done according to your organization's policy, usually by the RN or a specifically authorized nurse. Do not simply run the fluid faster into a bladder that is not draining (chapter question 33). Traction on the catheter is a medical decision.

Other red flags: frank blood in the urine that gets worse instead of clearing; being unable to void after the catheter is removed; fever; and calf pain or shortness of breath. At home: avoid straining, heavy lifting and constipation for as long as the surgeon advises.` });
  S({ k: "28.6 TUR syndrome", t: "New confusion after TURP: ask for a sodium", max: 22, body: [
    { cards: [{ h: "What happens", c: "accent4", b: ["**Sodium-free irrigation fluid** can be absorbed into the blood", "It **dilutes sodium** and overloads the circulation"] }, { h: "What you will see", c: "accent2", b: ["**Confusion, restlessness,** nausea, vomiting, headache", "**Visual disturbance**", "**Slow heart rate with high BP;** seizures if severe"] }], dot: true },
    { box: "safety", b: "**Report any new confusion immediately** and ask for a **serum sodium**. Do not blame the anesthetic or the client's age." }], src: "From the Clinical Safety box in section 28.6.",
    n: `In severe cases there may also be fluid in the lungs. It usually appears during surgery or in the first hours afterwards. The risk is lower with modern equipment that uses saline irrigation, but it is not zero.

Before this slide, ask chapter question 32 (RN): a client four hours after TURP is confused and sees "halos," with a heart rate of 52 and a sodium of 118.

Prostatitis, also in this section. Acute bacterial prostatitis: fever, rigors, perineal pain, dysuria and sometimes acute retention. Treat the client as at risk of sepsis. Treatment is a long course of an antimicrobial that reaches prostate tissue. Vigorous prostatic massage is avoided. Acute retention here needs urology advice before a urethral catheter is passed. Chronic prostatitis, or chronic pelvic pain syndrome, is the most common form, with no infection found: repeated courses of antimicrobials do not help and cause harm. Acknowledge that the pain is real.` });

  d.part("Cancer");
  S({ k: "28.7 Bladder cancer", t: "Painless visible blood in the urine, even once", split: .58, max: 21, left: [
    { box: "safety", b: "**Investigate every time,** even if it happens once and clears: **cystoscopy, and imaging** of the kidneys and ureters." },
    { ul: ["**Smoking** is the most common risk factor", "**Work:** metal, paint, diesel exhaust, aluminium, rubber, plastics. Ask about **every job**", "It often **comes back:** follow-up is lifelong"] },
    { box: "meds", h: "BCG in the bladder [intravesical immunotherapy]", b: "**Fever, rigors or feeling unwell** afterwards: report **urgently**" }], right: [{ fig: "f10" }], src: "Sources: Kassouf et al. (2016), for investigation; Bhindi et al. (2021) and Occupational Cancer Research Centre (n.d.), for risks.",
    n: `The bleeding often comes and goes, so people are reassured when the urine clears. Do not put it down to infection, an anticoagulant or exercise without ruling out cancer.

BCG or chemotherapy is placed in the bladder for non-muscle-invasive disease. The client holds it for the prescribed time, sits to void, and follows your protocol for handling urine. Irritation and a little blood in the urine are expected.

Muscle-invasive disease: removal of the bladder, usually with chemotherapy first. In an ileal conduit, a short piece of bowel carries urine to a stoma. A healthy stoma is pink or red and moist, and mucus in the urine is normal. Report a dusky or retracted stoma, no urine output, flank pain, fever or leakage that persists. Address body image, and refer to a nurse specialized in wound, ostomy and continence care.

Access: ask what will make the appointment possible. Do not assume that attendance is a matter of motivation. Involve an Indigenous patient navigator early where one exists.

Before this slide, ask chapter question 35.` });
  S({ k: "28.7 Prostate cancer · practise in pairs", t: "“Should I get my PSA tested?”", max: 20, big: true, body: [
    { table: [["Diagnosed", "Die of it", "Alive five years after diagnosis"], ["About **1 in 9** men", "About **1 in 34** men", "**91%**"]], w: [4, 4, 4.2], less: 0 },
    { cards: [{ h: "Canadian Task Force on Preventive Health Care", c: "accent4", b: ["Recommends **against** PSA screening: judges that **harms outweigh benefits**"] }, { h: "Canadian Urological Association", c: "accent3", b: ["Suggests **offering** it to men expected to live more than **10 years,** after a **shared decision**"] }], dot: false },
    { box: "ask", h: "Role play", b: "A client, 58, has no urinary symptoms and no family history. He asks you the question above. What do you say?" }], src: "Sources: Canadian Cancer Society (2023, 2026), for rates; Bell et al. (2014); Mason et al. (2022).",
    n: `Before this slide, ask chapter question 36. Points to listen for: Canadian experts disagree; weigh the benefits and harms so that he can decide with his provider. Presenting either position as settled fact misrepresents the evidence.

Explain that PSA also rises with BPH and prostatitis, and that finding a cancer is not the same as benefiting from finding it. Harms: false alarms, biopsies with a risk of bleeding and infection, finding cancers that would never have caused harm, and incontinence and erectile dysfunction after treatment. The Association suggests usually from age 50, or 45 for men at higher risk. Ask whether he takes a 5-alpha-reductase inhibitor, which roughly halves the result.

Risk factors: age, family history, and Black or African ancestry. Prostate cancer is usually silent early.

Treatment: active surveillance for low-risk disease is treatment, not neglect. Radical prostatectomy: catheter care, early pelvic floor training, and honest preparation for erectile dysfunction. Androgen deprivation therapy: hot flashes, raised glucose and lipids, higher cardiovascular risk, and bone loss. In the first weeks, leuprolide can raise testosterone for a time: report new back pain or leg weakness at once.` });
  S({ k: "28.7 Clinical safety", t: "Emergencies in urologic cancer", max: 23, body: [
    { box: "safety", h: "Spinal cord compression: escalate immediately", b: "**New or worsening back pain, leg weakness, a change in sensation,** or **new bladder or bowel problems**" },
    { cards: [{ h: "Clot retention", c: "accent2", b: ["Clots block the **bladder or a catheter**"] }, { h: "Kidney injury", c: "accent4", b: ["**Falling urine output** or rising creatinine"] }, { h: "Sepsis", c: "accent6", b: ["After a **biopsy,** a urological procedure, or **BCG**"] }], dot: true }], src: "From the Clinical Safety box in section 28.7.",
    n: `Prostate cancer spreads most often to bone, including the spine, so take new back pain seriously.

After a prostate biopsy, blood in the urine, stool and semen is expected. Fever or being unable to void needs urgent review.

Close by linking the sections: an enlarged prostate narrows the outlet, urine is left behind, infection follows, and a blocked tract injures the kidney.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: in pairs, name the one assessment from today that you would do before a catheter, before calling leakage incontinence, and before an antimuscarinic. It is the bladder scan.

For next time: Case 1 and Case 2 online, and the practice questions for sections 28.1 to 28.7.`);
  d.closing(["AA Pharma", "Asimakopoulos", "Bell", "Bhindi", "Bhojani", "Canadian Cancer Society. (2023)", "Canadian Cancer Society. (2026)", "Canadian Nurses Association & Infection", "Choosing Wisely", "College of Nurses of Ontario. (2026b)", "College of Nurses of Ontario. (2025)", "Eli Lilly", "Elterman", "Frejuk", "Fresenius Kabi Canada Ltd. (2023)", "Fresenius Kabi Canada Ltd. (2026)", "GlaxoSmithKline", "Halbgewachs", "Kassouf", "Lee, J. Y.", "Mason", "National Institute on Ageing", "Occupational Cancer", "Organon", "Public Health Agency", "Public Health Ontario. (2019a)", "Public Health Ontario. (2019b)", "Registered Nurses"]);
};
