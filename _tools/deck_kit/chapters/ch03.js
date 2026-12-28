// Chapter 3. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch03_.*_Lecture_Presentation\.pptx$/.test(f));
exports.caps = { f8: "Severe hypokalemia, potassium 1.1 mmol/L: ST depression, flattened or inverted T waves and prominent U waves.", f9: "Hyperkalemia, leads V1 to V6: tall, peaked T waves and small or absent P waves.", f12: "Hypocalcemia: a lengthened ST segment and a prolonged QT interval (QT/QTc 470/584 ms)." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "walk", topics: ["How the body keeps its water, salts and acid steady", "Fluid volume problems, and IV fluids as medications", "Sodium, potassium, calcium, phosphate and magnesium", "Blood gases, one step at a time"],
    n: `Welcome to Chapter 3. Fluid, electrolyte and acid-base problems turn up on every kind of unit: gastroenteritis in long-term care, heart failure on a medical floor, kidney disease, and recovery after surgery.

The aim is to recognize an imbalance early, explain it by its mechanism, and respond safely within your scope.

Two clients run through the class: Mrs. Dorothy Kowalski, 81, with gastroenteritis, and Mr. Harjit Sandhu, 67, with kidney disease and a dangerous potassium.

Timing for two hours: normal balance, about 15 minutes; fluid volume and IV therapy, about 35; sodium, about 20; potassium, about 20; calcium, phosphate and magnesium, about 10; blood gases, about 20.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Explain how **water and solutes** stay in balance", "Tell **deficit, dehydration and excess** apart", "Give and monitor **IV solutions** safely", "Link **electrolytes and ECG changes** to nursing actions", "Interpret **arterial blood gases**", "Recognize red flags, and **escalate with SBAR**"], cols: 2 }],
    n: `Going Deeper content is required for RN students and optional for PN students. Advanced content goes beyond entry-level depth; PN students are not expected to learn it.

These labels describe depth of study, not scope of practice. RNs and RPNs share the same controlled acts, and what a nurse may do depends on authority, context and competence.

ADH is antidiuretic hormone. RAAS is the renin-angiotensin-aldosterone system. We define both in a few minutes.

The outcomes in full include how thirst, ADH, the RAAS and natriuretic peptides keep volume and osmolality stable; safe potassium infusions; sodium, potassium, calcium, magnesium and phosphate; compensation in blood gases; RPN and RN responsibilities; and culturally safe teaching.` });
  S({ dark: true, k: "Mrs. Kowalski · Case 1, stage 1", t: "Three days of vomiting and watery stools", max: 22, body: [
    { vit: [["Temperature", "37.9 °C"], ["Heart rate", "114"], ["BP lying", "102/60"], ["BP sitting", "82/50", "dizzy", "bad"], ["Weight", "52.0 kg", "was 55.0", "bad"], ["SpO₂, room air", "95%"]] },
    { p: "Dorothy Kowalski, 81, lives in long-term care. Flat neck veins, dark urine. **More confused than usual.** She needed help to reach her drinks." },
    { box: "ask", b: "Which findings worry you most? She asks to use the bathroom: what do you do?" }],
    n: `Give pairs two minutes. Mrs. Kowalski comes back after we have covered fluids and sodium.

Points to draw out (chapter questions 1 and 2). Signs of a fluid volume deficit: the 3 kg loss, the flat neck veins, the small volume of dark urine, and the drop in blood pressure with dizziness on sitting. The temperature of 37.9 °C helps explain her losses, but it is not itself a sign of volume depletion.

The bathroom: have her sit on the edge of the stretcher first, then help her to a bedside commode, and stay with her. She has an orthostatic drop, dizziness and new confusion.

More about her: there is a norovirus outbreak in the home. She has hypertension and mild cognitive impairment, and takes hydrochlorothiazide [thiazide diuretic] and ramipril [ACE inhibitor]. She has eaten and drunk very little. Respiratory rate 22. Capillary refill 3 seconds, flat neck veins at 30 degrees, no edema, lungs clear. Her last void was a small amount of dark amber urine about 9 hours ago. She is oriented to person only; her baseline is person and place.

The earlier weight, 55.0 kg, was four days ago, before she became ill.` });

  d.part("How the body keeps its balance");
  S({ k: "Introduction · Tonicity", t: "Water follows solute", split: .52, max: 22, left: [{ fig: "f2" }], right: [
    { table: [["Solution", "What the cells do"], ["Isotonic", "No net movement"], ["Hypotonic", "Cells **swell**"], ["Hypertonic", "Cells **shrink**"]], w: [2, 3], less: 0 },
    { box: "safety", h: "Why it matters", b: "**Brain cells follow the same rules.** Rapid changes in serum sodium are dangerous." }], src: "On normal osmolality: Royal College of Physicians and Surgeons of Canada (2018).",
    n: `Osmosis is the movement of water across a semipermeable membrane toward the side with more dissolved particles.

Active transport moves a solute against its gradient, using ATP. The sodium-potassium pump moves sodium out of cells and potassium in. Insulin and beta-2 agonists speed potassium entry; acidosis tends to shift potassium out. Remember this for the potassium section.

Ask: a client gets a large volume of a hypotonic fluid. What happens to the brain cells?

Where the water is: two thirds is inside the cells, where the main electrolytes are potassium, magnesium and phosphate. One third is outside, as interstitial fluid and plasma, where the main ones are sodium and chloride. Plasma is the only compartment you can sample with a blood test or reach with an IV, so a serum value is a window into one small compartment. Total body water falls with age and with more body fat, so an older adult with low muscle mass becomes dehydrated after a smaller loss.

Osmolality is the concentration of dissolved particles in water. Normal serum osmolality is 285 to 295 mmol/kg, and sodium accounts for most of it.` });
  S({ k: "Introduction · Capillary exchange", t: "Pressure pushes fluid out, albumin pulls it back", split: .56, max: 20, left: [{ fig: "f3" }], right: [
    { table: [["Edema when", "For example"], ["Capillary pressure rises", "Heart failure"], ["Oncotic pressure falls", "Low albumin"], ["Capillaries leak", "Sepsis, burns"], ["Lymph is blocked", "Fluid is not returned"]], w: [3, 2.6], less: 0 },
    { box: "key", b: "**Third spacing:** fluid collects where it cannot support the circulation." }],
    n: `Hydrostatic pressure, generated by the heart, pushes fluid out of the capillary. Colloid osmotic, or oncotic, pressure, generated mainly by albumin, pulls it back in. Fluid filters out at the arterial end and most of it returns at the venous end. The lymphatics return the rest. This balance is called the Starling forces.

Ask (chapter question 11): a client with cirrhosis has an albumin of 22 g/L (35 to 50, LOW), ascites and pitting edema. Which force has changed? Oncotic pressure has fallen, so fluid filters into the interstitial space.

Low albumin is seen in liver disease and malnutrition.` });
  S({ k: "Introduction · Regulation", t: "Four systems guard volume and concentration", split: .54, max: 20, left: [{ fig: "f4" }], right: [
    { table: [["System", "What it does"], ["Thirst", "Works only if the person can **ask for a drink and reach one**"], ["ADH", "Keeps **water**"], ["RAAS", "Keeps **sodium and water**, excretes **potassium**"], ["BNP", "Helps the kidney **excrete** both"]], w: [1.5, 4], less: 0 },
    { box: "key", b: "Drugs that block the RAAS **raise serum potassium**." }],
    n: `The body defends two separate targets: concentration (osmolality) and circulating volume. When they conflict, as in severe hypovolemia, the body protects volume, even at the cost of a falling sodium.

ADH: too little effect causes large volumes of dilute urine, as in arginine vasopressin deficiency or resistance, which were called diabetes insipidus until 2022. Too much, as in SIADH, the syndrome of inappropriate antidiuretic hormone secretion, retains water and dilutes the serum sodium.

RAAS and drugs: ramipril [ACE inhibitor] and spironolactone [mineralocorticoid receptor antagonist, potassium-sparing diuretic] block this system and raise serum potassium. Vomiting and diuretics drive it and lower serum potassium.

A high BNP supports a diagnosis of heart failure. The Medical Council of Canada (2020) lists a normal BNP of 50 ng/L or less.

The kidney is the final regulator. A client with advanced chronic kidney disease cannot excrete a potassium load, a phosphate load or a fluid bolus the way a healthy adult can.

Thirst also depends on being able to sense it. ADH is antidiuretic hormone; the urine becomes concentrated. The RAAS also excretes hydrogen ions. BNP, a natriuretic peptide, is released by a heart stretched by extra volume, and helps the kidney excrete sodium and water.` });
  S({ k: "Introduction · Reference intervals", t: "Know these ranges before you read a report", max: 20, big: true, body: [
    { table: [["Serum", "Adult range", "Kidney and blood", "Adult range", "Arterial blood", "Adult range"],
      ["Sodium", "135–145 mmol/L", "**Urea**", "2.9–8.2 mmol/L", "**pH**", "7.35–7.45"], ["Potassium", "3.5–5.1 mmol/L", "**Creatinine**", "50–110 µmol/L", "**PaCO₂**", "35–45 mmHg"], ["Calcium, total", "2.10–2.50 mmol/L", "**Osmolality**", "285–295 mmol/kg", "**HCO₃⁻**", "22–26 mmol/L"], ["Magnesium", "0.65–1.05 mmol/L", "**Glucose, random**", "4.0–11.0 mmol/L", "**PaO₂**", "80–100 mmHg"], ["Phosphate", "1.0–1.5 mmol/L", "**Albumin**", "35–50 g/L", "", ""]], w: [1.7, 2.2, 2, 2.2, 1.7, 1.9], less: 1 },
    { box: "key", b: "**Always check the range printed on your own report.**" }], src: "From Table 3.2 of the chapter, which gives the source for each test.",
    n: `Do not read the table aloud. Have students cover the ranges and quiz each other on sodium, potassium, pH and PaCO₂ for one minute.

Guideline definitions do not always match a laboratory's flags. Guidelines define hyperkalemia as a potassium of 5.5 mmol/L or more, so 5.3 mmol/L is flagged high on the report but is below that threshold.

Serum bicarbonate on a chemistry panel is 23 to 29 mmol/L. The arterial value on a blood gas is 22 to 26 mmol/L.

Also in the chapter table: chloride 96 to 106 mmol/L; ionized calcium 1.15 to 1.35 mmol/L; lactate 0.5 to 2.5 mmol/L; urine specific gravity 1.003 to 1.030; anion gap, calculated from serum values, 5 to 12 mmol/L.` });

  d.part("Fluid volume and IV therapy");
  S({ k: "3.1 Definitions", t: "Three words that are not the same", max: 22, body: [
    { cards: [{ h: "Hypovolemia", c: "accent4", b: ["Loss of **water and sodium together**"] }, { h: "Dehydration", c: "accent2", b: ["Loss of **more water than sodium**"] }, { h: "Hypervolemia", c: "accent3", b: ["**Too much** isotonic fluid outside the cells"] }] },
    { table: [["Severity of loss", "What you see"], ["Mild", "Thirst, concentrated urine"], ["Moderate", "Fast heart rate; blood pressure drops on sitting or standing"], ["Severe", "Hypotension, oliguria and shock"]], w: [2.4, 7], less: 0 }],
    n: `People often say "dehydration" when they mean hypovolemia, so clarify what a colleague means.

You judge severity by the effect on perfusion.

Ask: which one does Mrs. Kowalski have? She has features of both. She has lost volume, and she has not been able to drink enough water. We will see her sodium shortly.

Hypovolemia: circulating volume falls. Causes include vomiting, diarrhea, bleeding, burns, diuretics and third spacing. Sodium may be normal, low or high. Dehydration: osmolality and sodium rise, and water leaves the cells; the classic example is an older adult who drinks too little. Hypervolemia: usually because sodium and water are retained, with edema, weight gain, raised venous pressure and lung congestion.` });
  S({ k: "3.1 Fluid volume deficit", t: "Every sign is a compensation or a consequence", split: .4, max: 22, left: [{ fig: "f6" }], right: [
    { steps: ["**Loss exceeds intake**", "**The body compensates:** faster heart, cool skin, less urine", "**Compensation fails:** blood pressure falls, organs are injured"] },
    { box: "key", h: "Weigh the loss", b: "**1 litre of fluid weighs about 1 kilogram.**" },
    { box: "life", b: "New confusion may be the **first or only sign**." }], src: "On bedside signs in older adults: Volkert et al. (2022).",
    n: `The sympathetic nervous system raises the heart rate and narrows arterioles. RAAS and ADH make the kidney keep sodium and water.

Orthostatic hypotension, a drop in blood pressure on sitting or standing, shows that the reduced volume cannot fill the vessels against gravity.

ESPEN recommends measuring serum osmolality directly in older adults, with dehydration defined as more than 300 mmol/kg. It advises treating all older people as at risk, with drinks always available and offered often: at least 1.6 L a day for older women and 2.0 L for older men, unless a condition requires restriction.

Complications: acute kidney injury, falls, delirium and hypovolemic shock. Metformin [biguanide], lithium [mood stabilizer] and digoxin [cardiac glycoside] can build up to toxic levels as kidney perfusion falls.

Infants and young children dehydrate quickly. Weight, wet diapers, tears and alertness are key cues.

Who is at risk of a deficit: older adults (less body water, blunted thirst, weaker urine concentration); clients with cognitive impairment, dysphagia or drinks out of reach; and those with diuretics, laxatives, fever, vomiting, diarrhea, uncontrolled hyperglycemia, or nothing by mouth without replacement.

Canadian context. In British Columbia in 2021, 98% of the 619 heat-related deaths happened indoors, and two thirds of those who died were 70 or older (BC Coroners Service, 2022). Ask about cooling at home. In June 2026, 38 long-term drinking water advisories were in effect in 36 First Nations communities, the result of long-standing underfunding, not individual choices (Indigenous Services Canada, 2026). Before discharge, ask how the client will manage boiled or bottled water.

Losses are through the gut, kidneys, skin or blood, or into a third space. A loss of 2 kg over two days is about 2 litres of fluid, not fat. ESPEN notes that skin turgor, urine colour and dry mouth are unreliable in older adults.` });
  S({ k: "3.1 Fluid volume excess", t: "Weight goes up before the lungs fill", split: .42, max: 22, left: [{ fig: "f7" }], right: [
    { steps: ["**Sodium and water are retained**", "**Edema:** ankles, or sacrum in bed", "**The lungs congest:** dyspnea, orthopnea, crackles, falling SpO₂"] },
    { box: "key", b: "**Weight gain over days is the earliest objective sign.**" }],
    n: `In pitting edema, firm pressure leaves a dent because fluid is pushed out of the tissue. Grade the depth and the rebound time of the pit, and read it together with daily weight, intake and output, and lung sounds.

Ask: where would you press on a client who has been in bed for three days? Over the sacrum.

Who is at risk of excess: clients with heart failure, chronic kidney disease or cirrhosis, and older adults. Excess IV fluid or sodium, missed diuretic doses, high dietary sodium, NSAIDs and some calcium channel blockers add to the risk.

Causes: heart failure, cirrhosis, kidney failure and IV fluids. Look also for distended neck veins and a bounding pulse. Laboratory values are diluted: hematocrit and urea may fall, and sodium may fall if more water than sodium is retained.` });
  S({ k: "3.1 From pathophysiology to the bedside", t: "What the cue means, and what you do", max: 20, min: 14, big: true, body: [
    { table: [["What you find", "Why", "What you do"],
      ["Blood pressure drops 20 mmHg on sitting", "Low preload", "**Assist with all transfers;** report; expect IV isotonic fluid"],
      ["Weight down 3 kg in 3 days", "About 3 L lost", "Weigh daily, same scale; strict intake and output"],
      ["New confusion, older adult", "Brain cells shrink; less perfusion", "Delirium screen; **sodium and glucose**; fall precautions"],
      ["Crackles, falling SpO₂, orthopnea", "Fluid in the alveoli", "**Sit upright;** oxygen per order; slow or pause IV fluid per policy; **notify urgently**"],
      ["Weight up 2 kg in 2 days, heart failure", "Sodium and water retention", "Report; review sodium, fluids and diuretic"]], w: [4, 3, 5.4], less: 0 }], src: "From Table 3.5 of the chapter.",
    n: `Activity: cover the right column. Give each table one cue and thirty seconds to say what they would do.

Laboratory clues. In deficit: urea rises more than creatinine, hematocrit rises, and urine specific gravity is high unless the kidney is the cause. In excess: hematocrit falls, sodium is normal or low, and BNP is raised in heart failure.

Compare today's weight with a known baseline. Check lying and sitting or standing blood pressure.

Two more cues from the chapter table. A small volume of dark amber urine: ADH and aldosterone are conserving water and sodium. Measure hourly output if the client is unstable, and report output below the ordered threshold. Pitting edema over the sacrum: reposition at least every 2 hours, protect the skin and elevate edematous limbs. Keep a client with a postural drop seated or lying.` });
  S({ k: "3.1 Treatment", t: "Replace what is lost, remove what is extra", max: 20, min: 14, big: true, body: [
    { cards: [{ h: "Deficit", c: "accent4", b: ["**Oral rehydration** if the client can drink", "Resuscitation: crystalloid **500 mL over less than 15 minutes**, then reassess"] }, { h: "Excess", c: "accent3", b: ["Restrict sodium, and fluid when ordered", "Loop diuretic; oxygen for hypoxemia"] }] },
    { table: [["Medication", "Clarify or be careful"], ["Furosemide [loop diuretic]", "Hypotensive, dehydrated or **low potassium**"], ["Hydrochlorothiazide [thiazide diuretic]", "**Hyponatremia;** vomiting or diarrhea"], ["Spironolactone [potassium-sparing diuretic]", "**Hyperkalemia;** no salt substitutes unless ordered"]], w: [5, 6], less: 0 }], src: "On IV fluid resuscitation: National Institute for Health and Care Excellence (2017). Medications are from Table 3.6 of the chapter.",
    n: `An antiemetic such as ondansetron [5-HT3 receptor antagonist antiemetic] may allow oral intake. Diuretics and other drugs that worsen losses are usually held until the client is rehydrated.

Thiazides are the most common drug cause of hyponatremia. Spironolactone is a mineralocorticoid receptor antagonist; the risk of a high potassium is greater with ACE inhibitors or chronic kidney disease.

Practice calculation (chapter question 10): furosemide 40 mg IV is ordered. The vials hold 20 mg in 2 mL. How many mL? 40 mg divided by 10 mg/mL is 4 mL, or two vials.

The resuscitation crystalloid contains 130 to 154 mmol/L of sodium. Reassess after each bolus. For excess, also sit the client upright; in kidney failure, dialysis.

What to watch. Furosemide: weight, intake and output, blood pressure, potassium, sodium, magnesium and creatinine; rapid IV doses can harm hearing. Hydrochlorothiazide: sodium, potassium, blood pressure and falls; hold during vomiting or diarrhea per the prescriber. Spironolactone: potassium and creatinine; no potassium supplements unless ordered.` });
  S({ k: "3.1 Red flags and teaching", t: "When to call, and what the client should know", max: 22, body: [
    { cards: [{ h: "You call for help", c: "accent2", b: ["Falling blood pressure, or dizziness on sitting up", "Low urine output", "New confusion or seizure", "New crackles or falling SpO₂"] },
      { h: "The client weighs every morning", c: "accent5", b: ["**Call the clinic:** 2 kg (4 lb) in 2 days, or 2.5 kg (5 lb) in a week", "**Call 9-1-1:** struggling to breathe, chest pain"] }], dot: true }], src: "On when to report a weight change: Heart and Stroke Foundation of Canada (n.d.).",
    n: `Notify the most responsible provider promptly, and call a rapid response team according to your agency's criteria.

Nursing priorities in order: support perfusion and oxygenation; prevent injury, with help for every transfer and dangling before standing; measure accurately; give and monitor therapy; protect skin and comfort; teach self-management.

Also teach: follow the salt and fluid limits your team has given you. If you have vomiting or diarrhea and cannot keep fluids down, ask your team whether to hold your water pill, and any other pills on your sick-day list, for that day.

Try it: one student teaches daily weights in one minute. The other listens for the same time, the same scale and the numbers.

Your full list. Systolic blood pressure falls, or a postural drop causes dizziness or syncope. Urine output is below 0.5 mL/kg/h (about 30 mL/h in an adult) or below the threshold in the order or care plan, or there is no urine for several hours despite fluids. New or worse confusion, reduced level of consciousness, or seizure. New crackles, harder breathing or a falling SpO₂ during IV therapy. Shock: cool mottled skin, rapid weak pulse, hypotension.

The client's full plan. Weigh after you urinate and before breakfast, on the same scale, in similar clothing, and write it down. Call the clinic or family doctor if you gain or lose 2 kg (4 lb) or more in 2 days, or 2.5 kg (5 lb) or more in a week. Call 9-1-1 if you are struggling to breathe, have chest pain, or cannot lie down because of breathlessness.` });
  S({ k: "3.2 IV solutions", t: "Tonicity decides where the fluid goes", max: 20, min: 14, big: true, body: [
    { table: [["Solution", "Used for", "Be careful"],
      ["0.9% sodium chloride [isotonic]", "Resuscitation, replacement, blood transfusion line", "Fluid overload"],
      ["Lactated Ringer's [balanced isotonic]", "Resuscitation, surgery, burns", "Check compatibility: potassium, calcium"],
      ["0.45% sodium chloride [hypotonic]", "Hypernatremia", "Lowers sodium. **Not in raised intracranial pressure**"],
      ["Dextrose 5% in water", "Water deficit; drug diluent", "**Not a resuscitation fluid**"],
      ["3% sodium chloride [hypertonic]", "Severe symptomatic hyponatremia", "**High-alert.** Monitored setting only"]], w: [4.2, 4, 4.4], less: 0 }], src: "From Table 3.7 of the chapter.",
    n: `IV fluids are medications. They have indications, doses, adverse effects and interactions.

They are given for resuscitation, for maintenance in a client who cannot drink, and to replace ongoing losses. They are given only when needs cannot be met by mouth or by tube feeding, and stopped as soon as possible (NICE, 2017).

Routine maintenance in adults starts at about 25 to 30 mL/kg/day of water. A lower volume, for example 20 to 25 mL/kg/day, suits clients who are older or frail, or who have kidney impairment or heart failure.

Isotonic crystalloids stay in the extracellular compartment. They are the fluids of choice for resuscitation and replacement.

Saline is used for blood transfusion lines because the calcium in balanced solutions can make stored blood clot.

More on each. Large volumes of 0.9% sodium chloride can cause acidosis from chloride. Lactated Ringer's: check compatibility with blood products and some drugs. 0.45% sodium chloride gives free water, and is used for maintenance when combined with dextrose. Dextrose 5% in water gives free water once the glucose is used; it can cause hyponatremia and hyperglycemia. 3% sodium chloride draws water out of cells, and sodium can rise too fast. Albumin 5% [colloid] expands plasma volume in selected cases; it is a blood product and can cause circulatory overload.` });
  S({ k: "3.2 Safe infusion", t: "Before, during and after every bag", max: 22, body: [
    { cards: [{ h: "Before", c: "accent3", b: ["Baseline weight and lungs", "Bag **against the order**"] }, { h: "During", c: "accent3", b: ["Pump and IV site", "**Reassess after every bolus**"] }, { h: "Every day", c: "accent3", b: ["Weight and balance", "Still needed?"] }], dot: true },
    { box: "safety", b: "**Bags look alike.** Read the label at the bedside each time." },
    { p: "**Try it:** 1000 mL over 8 hours by pump is how many mL/h?" }],
    n: `Answers: 1000 mL divided by 8 h is 125 mL/h. By gravity: 1000 mL times 15 drops/mL, divided by 480 minutes, is about 31 drops/min. Have a second check when your agency requires one.

Older adults and clients with heart failure or kidney disease can develop pulmonary edema from volumes a healthy adult would tolerate.

Potassium is never added to a bag on the unit or given by IV push.

Hypertonic or vein-irritating solutions and long-term therapy may need a central venous access device. Follow agency policy for its care.

The unregulated care provider can measure and record intake and output and report the totals. The nurse interprets them (chapter question 19).

Before: also vital signs, edema, urine output, latest electrolytes and creatinine. Check the solution, volume, rate, additives and expiry, and inspect the bag for leaks, cloudiness or particles. During: use a pump for all medicated, electrolyte-containing or rate-critical infusions; look at the site for redness or darkening, warmth, swelling, coolness and pain; check vital signs and lung sounds after every bolus.

Wrong fluid? Do not hang it, and report the near miss. Never bypass the pump's dose-error-reduction software. Pain, nausea, surgery and many drugs raise ADH, so question a hypotonic maintenance order when sodium is falling.

By gravity, the same bag at 15 drops/mL is the second calculation below.

Chapter question 12 is good practice here: a hypotonic bag arrives in place of the isotonic fluid that was ordered. Do not hang it, get the right fluid, and report the near miss so the cause can be fixed.

Free flow: close the roller clamp before you take tubing out of a pump.` });
  S({ k: "3.2 Scope in practice", t: "Which nurse is the best match for this client?", max: 20, body: [
    { cards: [{ h: "RPN, with an RN available", c: "accent5", b: ["**Stable,** predictable, recent results in range"] }, { h: "RN involvement or RN care", c: "accent1", b: ["**Unpredictable,** or active resuscitation or emergency treatment"] }] },
    { box: "scope", h: "The RPN consults the RN", dot: true, b: ["Sodium or potassium newly out of range", "ECG change or irregular pulse", "Postural drop with dizziness, or low urine output", "New confusion, crackles or falling SpO₂"] }], src: "On scope of practice: College of Nurses of Ontario (2026). On matching nurse and client: Cancer Care Ontario (n.d.).",
    n: `In Ontario, RNs and RPNs share the same controlled acts. Before an activity, every nurse confirms three things: the authority to do it, the competence to do it safely, and a context that supports it, including employer policies and resources. Employers can limit, but not expand, a nurse's scope.

The match depends on the client's complexity, predictability and risk of negative outcomes.

High-alert electrolytes here are IV potassium, hypertonic saline, and IV magnesium or calcium.

RPN examples: maintenance IV fluids, oral potassium or a planned diuretic dose. RN examples: subtle, changing signs, hypertonic saline, IV potassium for severe hypokalemia, emergency treatment of hyperkalemia, a mixed acid-base disorder.

The consultation triggers in full, after which RPN and RN escalate together: sodium or potassium newly outside its range, or changing rapidly; a new ECG change, irregular pulse or symptomatic bradycardia; a postural drop with dizziness, systolic hypotension, or urine output below the ordered threshold; new confusion, seizure or reduced level of consciousness; new crackles or falling SpO₂ during IV therapy; an order for a high-alert electrolyte outside the RPN's demonstrated competence or agency policy.` });

  d.part("Sodium");
  S({ k: "3.3 Hyponatremia: below 135 mmol/L", t: "A low sodium usually means too much water", max: 20, body: [
    { cards: [{ h: "Hypovolemic", c: "accent4", b: ["Sodium and water lost, **more sodium**"] }, { h: "Euvolemic", c: "accent3", b: ["Water retained, as in **SIADH**"] }, { h: "Hypervolemic", c: "accent1", b: ["Both retained, **more water**"] }] },
    { table: [["Sort it by", "Groups"], ["Level", "Mild 130–135 · moderate 125–129 · profound below 125 mmol/L"], ["Time", "Chronic: 48 hours or longer, or unknown, **which is usual**"], ["Symptoms", "**Severe:** vomiting, deep somnolence, seizures, coma"]], w: [1.6, 8.6], less: 0 }], src: "On classification: Spasovski et al. (2014).",
    n: `Hyponatremia is the most common electrolyte disorder in clinical practice. Sort it by volume status, because the cause and the treatment follow from it.

Common contributors: thiazide diuretics such as hydrochlorothiazide, which are the most common cause of drug-induced hyponatremia, with the highest risk in the first weeks; SSRIs such as sertraline [SSRI antidepressant]; carbamazepine [anticonvulsant]; desmopressin [vasopressin analogue]; large volumes of hypotonic IV fluid; and vomiting and diarrhea replaced with water alone.

Low-protein, low-solute "tea and toast" diets in older adults living with food insecurity also contribute.

A client with small cell lung cancer, a sodium of 124 mmol/L, no edema and no postural change most likely has SIADH (chapter question 14).

Hypervolemic causes: heart failure, cirrhosis, kidney failure. Acute means less than 48 hours. Moderately severe symptoms: nausea without vomiting, confusion, headache. Cardiorespiratory distress is also a severe symptom.

In older adults, mild chronic hyponatremia may seem silent, but it is linked with unsteadiness, attention problems, falls and fractures.` });
  S({ k: "3.3 Hyponatremia", t: "The brain swells, then adapts", max: 24, body: [
    { steps: ["**Water is gained** relative to sodium", "**Water moves into cells,** and brain cells swell", "**Over about 48 hours the brain adapts**", "**Symptoms appear** when it cannot keep up: headache, confusion, then vomiting, seizures, coma"] },
    { box: "safety", h: "Emergency", b: "Severe symptoms are an emergency **whatever the cause**. Call for urgent help." }],
    n: `Any seizure, vomiting, new confusion or falling level of consciousness in a client with a sodium disorder: call for urgent help.

Tests: serum sodium, serum osmolality (low in true, hypotonic hyponatremia), urine osmolality and urine sodium. Collect the spot urine sample before treatment changes the result.

Nursing priorities: protect the brain and airway, with seizure precautions and neurological checks; correct safely; prevent falls; follow fluid orders exactly; review medications.

The steps in full. Water is gained through ADH-driven retention, failure to excrete water, or sodium loss replaced with water. Serum osmolality falls, and brain cells swell inside the rigid skull. Brain cells then push out solutes, so chronic hyponatremia often causes milder symptoms than acute, at the same sodium value. Early symptoms also include nausea and falls. Brain herniation can follow if the fall is rapid or profound.` });
  S({ k: "3.3 Treating hyponatremia", t: "The brain sets the speed limit", split: .4, max: 20, left: [
    { stat: "10 mmol/L", b: "is the most that sodium should rise in the first 24 hours in chronic hyponatremia. Then **8 mmol/L in each 24 hours**." }], right: [
    { table: [["Volume", "Treatment"], ["Low", "0.9% sodium chloride or balanced crystalloid"], ["Normal (SIADH)", "Fluid restriction; treat the cause"], ["High", "Restrict fluid and sodium; treat the cause"]], w: [2, 4.6], less: 0 },
    { box: "safety", h: "Stop and notify", b: "Sodium rising toward the 24-hour limit, or sudden large volumes of **dilute urine**." }], src: "On correction limits: Society for Endocrinology (2022); Spasovski et al. (2014).",
    n: `Hypovolemic hyponatremia has a trap. As volume returns, ADH switches off, and the kidneys may suddenly excrete dilute urine. Sodium can then rise faster than expected.

If the limits are exceeded, active management to stop further rises is recommended. This may mean stopping the current treatment and giving electrolyte-free water or desmopressin under specialist guidance.

In SIADH, 0.9% sodium chloride can worsen hyponatremia, because the kidney excretes the sodium and keeps the water. Tolvaptan [vasopressin receptor antagonist] is sometimes used under specialist direction.

Teaching: sugar-free hard candy or chilled fruit can ease thirst. Call the care team about a new headache, nausea or vomiting, confusion, unsteadiness, muscle cramps or a fall.

New dysarthria, dysphagia or limb weakness several days after correction may be osmotic demyelination.

In low volume, watch hourly urine output and sodium closely. In SIADH, stop drugs that cause it. In high volume, treat the heart, liver or kidney disease, often with a loop diuretic.

Teach a client on a fluid restriction: count everything that is liquid at room temperature, such as soup, jelly, ice cream, ice chips, and the water you take pills with. Spread it over the day.` });
  S({ k: "Going deeper · RN required, PN optional", t: "Why fast correction injures the brain", max: 22, body: [
    { steps: ["**Brain cells lose solutes** to protect themselves", "**Sodium rises quickly,** and depleted cells shrink", "**Osmotic demyelination,** typically 2 to 6 days later: dysarthria, dysphagia, limb weakness"] },
    { box: "deeper", h: "Work it out", b: "08:00: sodium 116 mmol/L. 20:00: 124 mmol/L, with large volumes of dilute urine. What do you do now?" }], src: "On hypertonic saline: Spasovski et al. (2014).",
    n: `RN content. The hypertonic saline regimen is an Advanced box in the chapter: PN students are not expected to learn it, and it is beyond entry-level depth.

Pump calculation (chapter question 16): 150 mL over 20 minutes is 7.5 mL/min, which is 450 mL/h.

Calculate the change in sodium since treatment began, not just since the last result. After the initial rise, the European guideline recommends checking sodium at 6 and 12 hours and then daily until stable.

Chapter question 15 is good practice here: sodium 118 at 06:00, 127 at 18:00, with urine output up from 40 to 300 mL/h. The rise is 9 mmol/L in 12 hours. The danger is the rate of rise, not the absolute value. Notify the prescriber now.

Answer: a rise of 8 in 12 hours. Only 2 mmol/L more is acceptable before 08:00 tomorrow. Notify the provider now, not at the next routine blood draw.

More on the mechanism: cells lose solutes within about two days, and the solutes come back slowly. Myelin-making cells are injured, especially in the pons. Behaviour changes and, at worst, a "locked-in" state can follow.

3% sodium chloride for severe symptoms (advanced): 150 mL IV over 20 minutes, then a sodium check, repeated twice if needed until sodium has risen by 5 mmol/L. High-alert: pump only, a closely monitored setting, independent double-checks and hourly urine output. Stop the 3% saline and notify if sodium rises toward the 24-hour limit.` });
  S({ k: "3.3 Hypernatremia: above 145 mmol/L", t: "Someone could not get to water", max: 22, body: [
    { cards: [{ h: "Why it happens", c: "accent4", b: ["Could not **sense thirst, ask or reach**"] }, { h: "What you see", c: "accent2", b: ["Confusion, twitching, seizures, coma"] }, { h: "What helps", c: "accent5", b: ["**Oral water** if conscious and able; IV free water"] }] },
    { box: "safety", h: "Correct it gradually", b: "Chronic, or unknown duration: over **48 hours**, falling no more than **0.5 mmol/L per hour** and about **10 mmol/L in 24 hours**." }], src: "Sources: Lewis (2025b); Braun et al. (2015).",
    n: `Older adults who depend on others for drinks are at particular risk.

Hypernatremia that has developed within the last 24 hours can be corrected over the next 24 hours. For chronic or unknown duration, it is corrected over 48 hours, to avoid cerebral edema. The serum sodium should fall by no more than 0.5 mmol/L per hour, and by no more than about 10 mmol/L in 24 hours.

IV fluids are used for severe hypernatremia or when the client is vomiting or confused.

Rapid shrinkage can tear small brain vessels.

Ask: name three things you can do on an ordinary shift to prevent this. Drinks within reach, drinks offered often, help with drinking.

Other causes: burns, sweating, vomiting, loop diuretics, arginine vasopressin deficiency or resistance (formerly called diabetes insipidus), and concentrated tube feeds without enough free water. Other signs: irritability and brisk reflexes as brain cells shrink, and signs of hypovolemia when water and sodium have both been lost. IV free water is dextrose 5% in water or 0.45% sodium chloride. Volume is restored too, if the client is hypovolemic.

Fever, diarrhea and hyperglycemia are causes too. A client who can sense thirst will be thirsty. Gradual correction avoids cerebral edema.` });
  S({ dark: true, k: "Mrs. Kowalski · Case 1, stage 2", t: "Her results are back. What do you see?", max: 20, body: [
    { table: [["Test", "Result", "Range", "Flag"],
      ["Sodium", "152 mmol/L", "135–145", "HIGH"],
      ["Potassium", "3.0 mmol/L", "3.5–5.1", "LOW"],
      ["Urea", "18.4 mmol/L", "2.9–8.2", "HIGH"],
      ["Creatinine", "148 µmol/L, was 70", "50–110", "HIGH"],
      ["Serum osmolality", "326 mmol/kg", "285–295", "HIGH"]], w: [3, 3.4, 2, 1.6], less: 0 },
    { p: "**ECG:** flattened T waves and small U waves." },
    { box: "ask", b: "Why is her sodium high? What does the urea tell you? Which result could stop her heart?" }],
    n: `Ask each table to take one question.

Why the sodium is high (chapter question 4): diarrhea and fever caused water losses greater than her sodium losses, and she could not drink enough to replace them. It is not her hydrochlorothiazide; thiazides cause hyponatremia.

Urea and creatinine: her kidneys are under-perfused, and her creatinine is more than double her baseline.

Potassium 3.0 with flattened T waves and U waves: hypokalemia, which raises the risk of dysrhythmia.

We interpret her blood gas in the last part of the class.

Her other results: chloride 127 mmol/L (96 to 106, HIGH); serum bicarbonate 15 mmol/L (23 to 29, LOW); glucose 5.8 mmol/L (normal); urine specific gravity 1.032 (1.003 to 1.030, HIGH). The ECG shows sinus tachycardia at 112. Arterial blood gas, for later: pH 7.29 (LOW), PaCO₂ 31 mmHg (LOW), HCO₃⁻ 15 mmol/L (LOW), PaO₂ 82 mmHg (NORMAL). Creatinine was 70 two months ago.` });
  S({ dark: true, k: "Mrs. Kowalski · Case 1, stage 3", t: "The RPN calls the RN over", max: 20, big: true, body: [
    { table: [["SBAR", "What the RPN says"], ["Situation", "“Mrs. Kowalski in room 8 is hypotensive at 84/52 sitting, heart rate 112, and she hasn't voided since she arrived three hours ago.”"], ["Background", "“… Sodium 152, potassium 3.0, creatinine more than double her baseline.”"], ["Assessment", "“I think she's still volume depleted and her kidneys are under-perfused. …”"], ["Recommendation", "“Can you assess her with me now? …”"]], w: [2.2, 9], less: 0 },
    { box: "ask", b: "The orders include a saline bolus and a potassium infusion. In what order do you give them, and why?" }],
    n: `Read the SBAR aloud in two voices.

Answer (chapter question 5): give the saline bolus and reassess blood pressure, heart rate and urine output, and start the potassium once she is passing urine. Hypotension and no urine show that circulating volume and kidney perfusion are the priority. The kidney is the route of excretion for potassium. A hypotonic fluid will not restore circulating volume, and her sodium is to be lowered gradually once she is perfused.

The other orders: oral rehydration solution as tolerated, sodium and potassium every 6 hours, hourly urine output, daily weight, fall precautions, delirium screening and a stool specimen. She is on contact precautions.

The full call. S: "Mrs. Kowalski in room 8 is hypotensive at 84/52 sitting, heart rate 112, and she hasn't voided since she arrived three hours ago." B: "She's 81, admitted with norovirus gastroenteritis, on hydrochlorothiazide and ramipril. Sodium 152, potassium 3.0, creatinine more than double her baseline." A: "I think she's still volume depleted and her kidneys are under-perfused. She's more confused than her baseline." R: "Can you assess her with me now? The orders include a fluid bolus and a potassium infusion."

The main orders: a second bolus of 0.9% sodium chloride, 500 mL IV over 15 minutes, then reassess (she had her first 500 mL in the emergency department); premixed potassium chloride 20 mmol in 1000 mL 0.9% sodium chloride at 75 mL/h once urine output is confirmed; then dextrose 5% in 0.45% sodium chloride, at a rate set after the next sodium; hold hydrochlorothiazide and ramipril.` });

  d.part("Potassium");
  S({ k: "3.4 Hypokalemia: below 3.5 mmol/L", t: "Muscles weaken and the heart becomes irritable", split: .5, max: 20, left: [{ fig: "f8" }], right: [
    { table: [["Look at", "Low potassium"], ["Causes", "**Diuretics,** diarrhea, vomiting, low magnesium"], ["Muscle", "Weakness, cramps, constipation"], ["Heart", "Dysrhythmias, especially with **digoxin**"], ["Treatment", "**Oral** when possible; IV if severe"]], w: [1.7, 4.6], less: 0 },
    { box: "key", b: "**Hard to correct while magnesium stays low.**" }], src: "On causes and treatment: Lewis (2025d).",
    n: `Almost all of the body's potassium is inside cells. Small changes in serum potassium have large effects on the heart.

Mild hypokalemia, 3.0 to 3.4 mmol/L, rarely causes symptoms. Moderate hypokalemia, 2.5 to 2.9 mmol/L, generally causes muscle weakness. Severe hypokalemia, below 2.5 mmol/L, causes ECG changes or severe symptoms.

Digoxin [cardiac glycoside] and potassium compete for the same site on the sodium-potassium pump, so hypokalemia raises the risk of digoxin toxicity. A client taking digoxin with a falling potassium needs prompt attention. Hold digoxin and clarify when potassium is abnormal.

Escalate a potassium below 3.0 mmol/L in a client taking digoxin or with heart disease, or below 2.8 mmol/L in anyone.

Oral potassium: give with food and a full glass of water. Clarify if potassium is above range or urine output is low.

More detail. Causes: also laxatives, ileostomy and nasogastric suction; insulin, salbutamol and alkalosis move potassium into cells. Muscle: fatigue; when severe, paralytic ileus and weak breathing muscles. Heart: premature beats, ventricular tachycardia and fibrillation, especially with digoxin, heart disease or low magnesium. Treatment: oral potassium chloride whenever the client can take it and it is not severe; IV for severe hypokalemia, dysrhythmias, or clients who cannot take or absorb oral doses. Check and correct magnesium too.` });
  S({ k: "3.4 Clinical safety", t: "IV potassium: never by push, never mixed on the unit", max: 24, body: [
    { steps: ["**Premixed bag, infusion pump.** Never IV push", "**Peripheral line:** a common limit is **10 mmol/h**. Faster needs **cardiac monitoring**", "**Urine first:** confirm adequate output", "**Watch the IV site,** and never “catch up”", "**Recheck** serum potassium as ordered"] }], src: "Sources: Institute for Safe Medication Practices Canada (n.d.; 2005). On rate and concentration: NSW Clinical Excellence Commission (n.d.).",
    n: `ISMP Canada recommends removing concentrated potassium chloride from client care areas and using standardized premixed solutions instead.

Protocols for severe deficits, such as those in diabetic ketoacidosis, allow up to 40 mmol/h with continuous cardiac monitoring. See Chapter 22.

Mrs. Kowalski (chapter question 6): 20 mmol in 1000 mL at 75 mL/h, by pump. How many mmol does she receive each hour? 1.5 mmol. Her blood pressure is now 108/64 and she has voided 180 mL, so it can start.

Ask: a colleague offers to "just give 10 slowly by push". What do you say?

Why this slide exists: accidental IV administration of concentrated potassium chloride has caused several deaths in Canadian hospitals. Potassium is never added to a bag on the unit. The widely used standard for a peripheral line in adults is 10 mmol/h and 40 mmol/L; follow your agency's own limits. Confirm recent kidney function as well as urine output. Potassium irritates veins and burns. Recheck after each replacement dose.` });
  S({ k: "3.4 Hyperkalemia: 5.5 mmol/L or more", t: "The first sign can be a dysrhythmia", split: .34, max: 20, left: [{ fig: "f9" }], right: [
    { table: [["Look at", "High potassium"], ["Severe", "**6.5 mmol/L or more**"], ["Causes", "Kidney disease, **ACE inhibitors, spironolactone**, salt substitutes, acidosis"], ["What you see", "Often little. Leg weakness, nausea, palpitations"], ["On the ECG", "Peaked T waves, flat P waves, then a **wide QRS**"]], w: [1.8, 6], less: 0 },
    { box: "safety", b: "**Never dismiss a high value without an ECG.**" }], src: "On definition, grades and risk factors: UK Kidney Association (2026).",
    n: `ECG changes do not match the potassium value reliably.

Values between the laboratory's upper limit, 5.1 mmol/L, and 5.5 mmol/L still deserve attention in a client at risk.

Red flags: any ECG change attributed to potassium, a new dysrhythmia, or a heart rate below the parameter in the order; a potassium of 6.0 mmol/L or more, which needs urgent notification and a 12-lead ECG; 6.5 mmol/L or more, or any symptoms or ECG change, which is treated as an emergency; ascending weakness or breathing muscle weakness. Urgent provider notification or rapid response.

Compare with the low-potassium ECG we just saw: U waves and ST depression in low potassium; peaked T waves, flat P waves and a wide QRS in high potassium.

Count the apical pulse for a full minute.

Grades: mild 5.5 to 5.9, moderate 6.0 to 6.4, severe 6.5 mmol/L or more. Causes: acute kidney injury, chronic kidney disease and heart failure. It is worse with trimethoprim–sulfamethoxazole, NSAIDs, non-selective beta-blockers, potassium supplements, salt substitutes or digoxin toxicity. Potassium shifts out of cells in acidosis, poorly controlled diabetes, crush injury, burns and tumour lysis. Weakness rises from the legs, and tingling can occur. The wide QRS can lead to bradycardia, heart block, ventricular fibrillation or asystole.

Is the result real? A difficult or delayed blood draw can give a falsely high value. If the client is at risk or has ECG changes, treat first and repeat the sample.` });
  S({ k: "3.4 Hyperkalemia with ECG changes", t: "Protect, shift, remove, then watch for rebound", max: 20, body: [
    { cards: [{ h: "1. Protect the heart", c: "accent2", b: ["**IV calcium gluconate first**", "Does not lower potassium"] }, { h: "2. Shift it into cells", c: "accent4", b: ["**Insulin regular 10 units IV with 25 g of glucose**"] }, { h: "3. Remove it", c: "accent5", b: ["Binder, loop diuretic or **dialysis**"] }] },
    { box: "safety", h: "4. Watch for 6 hours or more", b: "**Glucose** can fall late, and **potassium** can rebound. Follow the scheduled checks." }], src: "Source: UK Kidney Association (2026).",
    n: `Every student should be able to say the order: protect, shift, remove, watch.

In cardiac arrest or peri-arrest, the drug is 10 mL of 10% calcium chloride over 5 minutes. Use caution with calcium in a client taking digoxin.

Salbutamol is used for severe hyperkalemia. Patiromer [potassium binder] is an option at 6.0 mmol/L or more.

Insulin is high-alert. Hypoglycemia can occur hours later, so scheduled glucose checks run for 6 hours. Do not wait for symptoms.

Follow the timing of monitoring in your agency's protocol. Have emergency equipment and calcium available when potassium is high.

Emergency treatment of hyperkalemia needs RN involvement or RN care. If the RN is not immediately available, the RPN calls the provider or the rapid response team directly.

Doses and details. Calcium: 30 mL of 10% calcium gluconate over 10 minutes; some order sets start with 10 mL of 10% (1 g) and repeat it if the ECG has not improved, so follow your agency's order set. It works within minutes, but its effect lasts only 30 to 60 minutes, so further doses may be needed. Use a large vein, because leakage harms tissue. If glucose is below 7.0 mmol/L before treatment, follow the insulin with 10% dextrose at 50 mL/h for 5 hours. Salbutamol 10 to 20 mg by nebulizer is an add-on, never given on its own. Remove: a potassium binder such as sodium zirconium cyclosilicate (sodium polystyrene sulfonate, an older binder, takes hours to days and is never the only treatment in an emergency); a loop diuretic if the client is overloaded and the kidneys respond; dialysis for severe hyperkalemia in kidney failure.

Checks in moderate or severe hyperkalemia: potassium at least 1, 2, 4, 6 and 24 hours after treatment begins. Glucose at 0, 30, 60, 90, 120, 180, 240, 300 and 360 minutes. Escalate at once if blood glucose falls below range after insulin and dextrose.

Sodium zirconium cyclosilicate can cause edema from its sodium content, and is given separately from some oral drugs.` });
  S({ dark: true, k: "Mr. Sandhu · Case 2", t: "“This is Priya, RN on 4 West”", max: 20, big: true, body: [
    { vit: [["Potassium", "6.9", "", "bad"], ["Heart rate", "48", "", "bad"], ["Blood pressure", "104/62"], ["Creatinine", "268"], ["Weight, five days", "+3 kg"]] },
    { table: [["SBAR", "What Priya says to the nurse practitioner"], ["Situation", "“… His potassium is 6.9 mmol/L and his ECG shows peaked T waves. His heart rate is 48.”"], ["Background", "“He is 67 with stage 4 chronic kidney disease and heart failure. He takes ramipril and spironolactone …”"], ["Assessment", "“I think this is severe hyperkalemia with cardiac effects. …”"], ["Recommendation", "“I recommend you come now. …”"]], w: [2.2, 9], less: 0 },
    { box: "ask", b: "He also uses a salt substitute. Why does that matter?" }],
    n: `For two days Mr. Sandhu has felt weak, his legs "feel heavy" and he has been nauseated. He has used a salt substitute since his family doctor told him to cut down on salt.

Reasons (chapter question 20): reduced kidney excretion, ramipril, spironolactone, the trimethoprim, and the salt substitute.

First drug (chapter question 21): calcium gluconate.

Ranges: potassium 3.5 to 5.1 mmol/L, creatinine 50 to 110 µmol/L. The SBAR is Table 3.12 of the chapter.

His glucose was 6.2 mmol/L. That is below 7.0, so he also gets the 10% dextrose infusion and scheduled checks (chapter question 22).

The practice story in this section makes the same point. A client on spironolactone and ramipril said his legs "just felt heavy", and his pulse was 52 and irregular. The RPN gave the RN an SBAR before the laboratory result was back. The lab confirms, but the client's story and a pulse you feel for a full minute often come first.

The full call. S: "This is Priya, RN on 4 West, calling about Mr. Sandhu in bed 12. His potassium is 6.9 mmol/L and his ECG shows peaked T waves. His heart rate is 48." B: "He is 67 with stage 4 chronic kidney disease and heart failure. He takes ramipril and spironolactone, and he finished trimethoprim–sulfamethoxazole for a urinary infection two days ago." A: "I think this is severe hyperkalemia with cardiac effects. He is alert but weak, and his blood pressure is 104/62." R: "I recommend you come now. Can I have orders for IV calcium gluconate, insulin regular with dextrose and continuous monitoring? Should I hold his ramipril and spironolactone?"

His SpO₂ is 93% on room air. Ask: where would you add the salt substitute to Priya's Background? Why does Priya ask for calcium?` });
  d.q("q22", { k: "3.4 Check your understanding", t: "What must the next nurse know?", why: [["C", "Insulin regular shifts potassium into cells only for a time, so it can rebound. The next nurse needs to know which potassium and glucose checks are due"], ["Not A", "His potassium is still above range and may rebound"], ["Not B", "Calcium stabilizes the heart cell membrane but does not lower potassium"], ["Not D", "Monitoring continues while potassium remains high and rebound is possible"]],
    n: "One minute alone, then a show of hands.", na: `Discharge teaching for Mr. Sandhu: do not use salt substitutes; avoid over-the-counter anti-inflammatories such as ibuprofen unless your kidney team approves them; tell every prescriber and pharmacist that you take ramipril and spironolactone before you start a new medication, including antibiotics; follow the dietitian's plan and do not cut out fruits and vegetables without advice; keep your blood test appointments; and go to the emergency department with new weakness, heavy legs, a slow or irregular heartbeat, or if you feel faint.

The dietitian met with him and his daughter, who does most of the cooking, to fit the targets to his family's Punjabi cuisine.` });

  d.part("Calcium, phosphate and magnesium");
  S({ k: "3.5 Hypocalcemia", t: "Nerves fire on their own", split: .42, max: 20, left: [{ fig: "f11" }], right: [
    { table: [["Look at", "Low calcium"], ["Causes", "Thyroid or parathyroid **surgery**, kidney disease, low magnesium"], ["Early", "**Tingling** around the mouth, fingers and toes"], ["Signs", "**Trousseau's** and **Chvostek's**"], ["Severe", "**Laryngospasm,** seizures, long QT"]], w: [1.5, 5], less: 0 },
    { box: "meds", b: "Life-threatening: **IV calcium gluconate, slowly,** with cardiac monitoring." }], src: "On causes and treatment: Fong and Khan (2012). On the bedside signs: Lewis (2025e).",
    n: `Low ionized calcium lowers the threshold at which nerve and muscle membranes fire. Severe, sustained contraction is called tetany.

Both bedside signs can also be positive in hypomagnesemia. Replace magnesium if it is also low.

Leaking calcium damages tissue, so the IV must be secure. IV calcium gluconate is incompatible with bicarbonate and phosphate in the same line. Use caution with digoxin.

How calcium is kept in range. Parathyroid hormone is released when calcium falls: it frees calcium from bone, makes the kidney keep calcium and excrete phosphate, and activates vitamin D. Active vitamin D increases calcium and phosphate absorption from the gut. Only ionized calcium is active, so read total calcium with the albumin level.

More detail. Other causes: vitamin D deficiency, pancreatitis, and rapid transfusion of citrated blood. Muscle cramps come early too. Trousseau's sign: with a cuff above systolic pressure for about three minutes, the hand goes into spasm. Chvostek's sign: a tap in front of the ear makes the face twitch. Severe: also bronchospasm, hypotension and heart failure. Chronic low calcium is treated with oral calcium and vitamin D.

Clinical judgment practice: a client is 18 hours past a total thyroidectomy, and her lips and fingertips are tingling. What do you do first? Assess airway, voice and breathing, because laryngospasm is the airway threat. Check both signs, request an urgent ionized calcium, notify the surgical team, and have IV access and calcium gluconate available per orders. Stridor, a voice change or laryngospasm: escalate immediately.` });
  S({ k: "3.5 At a glance", t: "Low is twitchy, high is slow", max: 20, min: 14, big: true, body: [
    { table: [["Imbalance", "Think of", "What you find", "What you do first"],
      ["Low calcium", "Thyroidectomy", "Tingling, laryngospasm, seizures", "Airway; seizure precautions; IV calcium per order"],
      ["High calcium", "**Cancer,** hyperparathyroidism", "Fatigue, constipation, confusion", "IV fluids per order"],
      ["Low magnesium", "Alcohol use disorder, diuretics", "Tremor, seizures, torsades", "**Replace magnesium first**"],
      ["High magnesium", "Kidney disease; IV magnesium", "**Loss of reflexes,** slow breathing", "**Stop magnesium;** IV calcium per order"],
      ["Low phosphate", "**Refeeding**", "Weak breathing muscles", "Assess breathing; monitor daily as ordered"]], w: [2, 3.2, 3.6, 4], less: 0 }], src: "From Table 3.13 of the chapter. The title describes calcium and magnesium.",
    n: `The title is a memory aid for calcium and magnesium. Low levels increase nerve and muscle irritability; high levels depress it. It does not apply to phosphate or potassium.

Hypercalcemia of malignancy is the most common metabolic complication of cancer. It is treated with IV isotonic fluid, by stopping calcium-raising drugs such as thiazides and calcium supplements, and with an IV bisphosphonate such as zoledronic acid [bisphosphonate] or with denosumab [RANKL inhibitor monoclonal antibody].

Try chapter question 29. A client with stage 4 kidney disease is on a magnesium sulfate infusion. His reflexes fade, his respiratory rate falls from 16 to 9, and he is difficult to rouse. Stop the infusion, call for urgent help and anticipate IV calcium gluconate.

Clients on IV magnesium sulfate have their reflexes, respiratory rate and urine output monitored.

The cut-offs. Low calcium: corrected total below 2.10 or ionized below 1.15 mmol/L. High calcium: total above 2.50 mmol/L. Magnesium: below 0.65 or above 1.05 mmol/L. Low phosphate: below 1.0 mmol/L.

Escalate: a prolonged QT or new ventricular dysrhythmia with low calcium or magnesium; confusion, severe dehydration or stupor with high calcium; lost reflexes, or a respiratory rate below the order parameter, during IV magnesium; weak breathing muscles during refeeding. Give IV calcium and magnesium by pump through a secure line.

Zoledronic acid: check creatinine before each dose because of kidney toxicity, and watch for low calcium afterward, especially with low vitamin D.

Two traps. First, potassium and calcium are hard to correct until magnesium is replaced, and a serum magnesium can be normal even when stores are low. Suspect it with alcohol use disorder, diarrhea, diuretics or long-term proton pump inhibitors. IV magnesium sulfate is high-alert: watch reflexes, breathing, blood pressure and urine output.

Second, refeeding syndrome (da Silva et al., 2020): when a starved client is fed, insulin drives phosphate, potassium and magnesium into cells, and serum levels fall abruptly. Identify clients at risk, start nutrition cautiously, give thiamine [vitamin B1], and monitor electrolytes closely in the first days.

Teach clients with kidney disease: take your phosphate binder with your meals and snacks, and do not take magnesium-containing antacids or laxatives unless your kidney team approves them.` });

  d.part("Blood gases and acid-base balance");
  S({ k: "Introduction and 3.6 Acid-base balance", t: "Lungs handle CO₂, kidneys handle bicarbonate", split: .5, max: 20, left: [{ fig: "f5" }], right: [
    { table: [["Who", "How fast", "What they do"], ["Buffers", "Seconds", "Absorb acid or base"], ["Lungs", "Minutes", "Remove or retain CO₂"], ["Kidneys", "Hours to days", "Make bicarbonate"]], w: [1.5, 2, 3.4], less: 0 },
    { cards: [{ h: "Respiratory", c: "accent3", b: ["**PaCO₂** changes first"] }, { h: "Metabolic", c: "accent4", b: ["**HCO₃⁻** changes first"] }] }],
    n: `Normal metabolism produces acid all the time. Even so, arterial pH stays between 7.35 and 7.45.

When one system disturbs pH, the other tries to restore it. In metabolic acidosis, the client breathes faster and deeper to blow off CO₂. In metabolic alkalosis, breathing becomes shallower. Kidney compensation develops over several days.

Compensation moves the pH toward normal but, as a rule, does not overshoot it.

A venous blood gas is easier to obtain and gives a pH and bicarbonate close to arterial values, but it cannot be used to judge oxygenation.

Faster, deeper breathing removes CO₂, the acid side; slower breathing retains it. The kidneys reclaim and make bicarbonate and excrete hydrogen ions. In a respiratory disorder the kidneys compensate, slowly. In a metabolic disorder the lungs compensate, within minutes.` });
  S({ k: "3.6 A stepwise method", t: "Six questions, always in the same order", max: 20, body: [
    { steps: ["**pH:** acidemic or alkalemic?", "**PaCO₂:** high, low or normal?", "**HCO₃⁻:** high, low or normal?", "**Which one matches the pH?**", "**Has the other one moved?** Compensation", "**Is oxygenation adequate?**"], cols: 2 },
    { cards: [{ h: "ROME helps with step 4", c: "accent5", b: ["**R**espiratory: **O**pposite", "**M**etabolic: **E**qual (same)"] }, { h: "Compensation", c: "accent3", b: ["**Partial:** pH still abnormal", "**Full:** pH normal"] }] }], src: "From Table 3.15 of the chapter.",
    n: `In full compensation, judge which disorder is primary by which side of 7.40 the pH sits on, and by the history.

Do one together on the board: pH 7.28, PaCO₂ 58, HCO₃⁻ 25. Acidemic. PaCO₂ high. HCO₃⁻ normal. The PaCO₂ matches: respiratory acidosis. The other value has not moved: uncompensated. For example, acute opioid oversedation.

The numbers and rules. pH below 7.35 is acidemic, above 7.45 is alkalemic. PaCO₂ 35 to 45 mmHg; high is respiratory acid. HCO₃⁻ 22 to 26 mmol/L; low is metabolic acid. ROME: in respiratory disorders pH and PaCO₂ move in opposite directions; in metabolic disorders pH and HCO₃⁻ move in the same direction. No compensation: pH abnormal, other value still normal. Partial: pH abnormal, other value has moved outside its range in the same direction as the primary value (both low or both high). If PaCO₂ and HCO₃⁻ have moved in opposite ways, suspect a mixed disorder. Full: pH normal, both values abnormal. Compare PaO₂ and SaO₂ with the client's target.` });
  S({ k: "3.6 Try it", t: "Name the disorder and the compensation", max: 24, body: [
    { table: [["Client", "pH", "PaCO₂ (mmHg)", "HCO₃⁻ (mmol/L)", "Your answer"], ["A", "7.33", "62", "32", ""], ["B", "7.25", "28", "12", ""], ["C", "7.52", "47", "36", ""], ["D", "7.50", "29", "23", ""], ["E", "7.37", "55", "31", ""]], w: [1.3, 1.5, 2.2, 2.4, 5], less: 0 },
    { box: "ask", h: "In pairs, five minutes", b: "Use steps 1 to 5, in order, and say them aloud." }],
    n: `Ranges, if students need them: pH 7.35 to 7.45, PaCO₂ 35 to 45 mmHg, HCO₃⁻ 22 to 26 mmol/L. Oxygen values are left out to keep the focus on steps 1 to 5.

Walk around. The most common place to get stuck is client E, where the pH is normal. The answers are on the next slide.

Then ask them to suggest a client who might have each result.` });
  S({ k: "3.6 Answers", t: "Check your reasoning, not only your answer", max: 20, body: [
    { table: [["Client", "Interpretation", "For example"], ["A", "**Partially compensated respiratory acidosis**", "Chronic lung disease"], ["B", "**Partially compensated metabolic acidosis**", "Diabetic ketoacidosis"], ["C", "**Partially compensated metabolic alkalosis**", "Prolonged vomiting"], ["D", "**Uncompensated respiratory alkalosis**", "Anxiety or pain"], ["E", "**Fully compensated respiratory acidosis**", "pH below 7.40"]], w: [1.2, 6, 3.6], less: 0 },
    { box: "ask", h: "Back to Mrs. Kowalski", b: "pH 7.29, PaCO₂ 31, HCO₃⁻ 15. What is her disorder, and is she compensating?" }], src: "From Table 3.16 of the chapter.",
    n: `Mrs. Kowalski (chapter question 3): the pH and the HCO₃⁻ are both low, so the primary disorder is metabolic acidosis. The PaCO₂ has fallen in compensation, but the pH is still abnormal, so compensation is partial. She lost bicarbonate in diarrhea. The next slide shows how we know.

The values: A 7.33 / 62 / 32. B 7.25 / 28 / 12. C 7.52 / 47 / 36. D 7.50 / 29 / 23, with hyperventilation. E 7.37 / 55 / 31, on the acid side of 7.40.` });
  S({ k: "3.6 The anion gap", t: "Why has the bicarbonate fallen?", max: 22, body: [
    { quote: "Anion gap = Na⁺ − (Cl⁻ + HCO₃⁻)          Normal: 5–12 mmol/L" },
    { cards: [{ h: "Raised: an acid was added", c: "accent2", b: ["Lactic acidosis, ketoacidosis, kidney failure, toxins"] }, { h: "Normal: bicarbonate was lost", c: "accent5", b: ["Diarrhea, ileostomy", "**Mrs. Kowalski:** 152 − (127 + 15) = **10**"] }] },
    { box: "deeper", b: "If PaCO₂ is higher than expected, there is a **second problem**: the client may be tiring." }], src: "On the normal anion gap: Medical Council of Canada (2020). On expected compensation: Berend et al. (2014).",
    n: `A low albumin lowers the anion gap and can hide a raised one, because albumin is the main unmeasured anion.

The diabetes example is chapter question 34: ketoacid anions replace the bicarbonate they consumed, and the deep rapid breathing is Kussmaul respiratory compensation.

RN content, Winter's formula for Mrs. Kowalski: 1.5 times 15, plus 8, plus or minus 2: 28.5 to 32.5 mmHg is expected. Her PaCO₂ of 31 is appropriate.

Other rules for RN students. Metabolic alkalosis: PaCO₂ rises about 0.7 mmHg for every 1 mmol/L rise in HCO₃⁻. Acute respiratory acidosis: HCO₃⁻ rises about 1 mmol/L for every 10 mmHg rise in PaCO₂; chronic, about 3.5. Acute respiratory alkalosis: HCO₃⁻ falls about 2 mmol/L for every 10 mmHg fall in PaCO₂; chronic, about 4.

A raised example: type 1 diabetes with deep rapid breathing, 138 − (100 + 10) = 28. Large volumes of saline can also cause a normal-gap acidosis.

RN content, in metabolic acidosis: expected PaCO₂ = (1.5 × HCO₃⁻) + 8, plus or minus 2 mmHg. With HCO₃⁻ 12, expect 24 to 28 mmHg. A PaCO₂ of 38 looks "normal" but is far too high: this client is developing respiratory failure.` });
  S({ k: "3.7 The four primary disorders", t: "Find the cause and treat the cause", max: 20, min: 14, big: true, body: [
    { table: [["Disorder", "Change", "Common causes", "What helps"],
      ["Respiratory acidosis", "PaCO₂ above 45", "**Slow breathing:** opioids, COPD", "Airway; rouse and coach; naloxone [opioid antagonist] as ordered"],
      ["Respiratory alkalosis", "PaCO₂ below 35", "**Fast breathing:** anxiety, pain, hypoxemia, embolism, sepsis", "Treat the cause; oxygen if hypoxemic"],
      ["Metabolic acidosis", "HCO₃⁻ below 22", "Lactic acidosis, ketoacidosis, kidney failure, diarrhea", "Restore perfusion; **watch potassium**"],
      ["Metabolic alkalosis", "HCO₃⁻ above 26", "Vomiting, suction, **diuretics**", "Saline and potassium chloride, most cases"]], w: [2.4, 2.1, 4, 4], less: 0 },
    { box: "safety", b: "**Never assume “just anxiety”** before hypoxemia, embolism and sepsis are considered." }], src: "From Table 3.17 and section 3.7 of the chapter.",
    n: `Units: PaCO₂ in mmHg, HCO₃⁻ in mmol/L.

Respiratory acidosis is often a breathing problem you can see and act on before the blood gas returns. Naloxone can wear off before the opioid does, so repeat dosing may be needed. It can also cause abrupt withdrawal and severe pain in opioid-dependent clients; titrate as ordered.

Clients with chronic respiratory acidosis from COPD have a high baseline PaCO₂ with a compensated pH, so the prescriber and team set their oxygen targets, usually an SpO₂ of 88 to 92%. Pulse oximeters can read falsely high in people with darker skin, so read the SpO₂ together with the client's breathing and level of consciousness.

Potassium: acidosis raises it, and correcting acidosis lowers it.

Sodium bicarbonate may be ordered in selected cases. It treats the number, not the cause. Metformin [biguanide] is held when perfusion or kidney function is poor.

More detail. Respiratory acidosis: hypoventilation, also from sedatives, neuromuscular weakness and chest trauma; ventilation when needed. Respiratory alkalosis: also early sepsis and fever; coach slow breathing for anxiety once serious causes are ruled out; salicylate toxicity must also be considered. Metabolic acidosis: also toxins; insulin and fluids in ketoacidosis, dialysis in kidney failure, replace losses. Metabolic alkalosis: also volume depletion and low potassium; 0.9% sodium chloride IV; antiemetics; review diuretics.

Practice (chapter question 32): a postoperative client using a hydromorphone pump is difficult to rouse. pH 7.27, PaCO₂ 60 mmHg, HCO₃⁻ 25 mmol/L, PaO₂ 66 mmHg: uncompensated respiratory acidosis with hypoxemia. First stimulate the client, open the airway, coach breathing and call for help. Naloxone and ventilation support treat the cause; bicarbonate treats only the number.` });
  S({ k: "3.7 What you see", t: "Acidosis slows the brain, alkalosis excites nerves", split: .52, max: 20, left: [{ fig: "f13" }], right: [
    { p: "**Deep, sighing breaths:** the lungs compensate for metabolic acidosis." },
    { box: "safety", h: "Escalate", dot: true, b: ["pH on the critical value list", "Rising PaCO₂ in a drowsy client", "Slow breathing on opioids", "Deep breathing with hypotension or confusion", "Dysrhythmia with abnormal potassium"] }],
    n: `Acidosis generally depresses the central nervous system: headache, sleepiness, confusion, coma. Alkalosis increases neuromuscular excitability: tingling, twitching, prolonged spasms.

One more red flag: a PaCO₂ higher than expected for a metabolic acidosis. The client may be tiring and heading for respiratory failure.

Nursing priorities: airway and breathing first; find and treat the cause; watch potassium closely; protect safety, because confusion, weakness and tetany increase fall and aspiration risk; and reassess after each intervention.

Teaching for vomiting or diarrhea that won't stop: sip an oral rehydration solution often in small amounts, because plain water alone does not replace the salts you lose. Ask your pharmacist or care team about pausing water pills or blood pressure pills while you are sick. Some diabetes pills and anti-inflammatory pain relievers are paused too. Get help the same day if you cannot keep fluids down for more than a day, pass very little urine, feel dizzy when you stand, have muscle cramps or weakness, notice your heart racing or skipping, or become confused.

The breathing pattern is called Kussmaul respirations. In alkalosis more calcium binds to albumin, so ionized calcium falls, which causes tingling and spasm.

The escalation list in full: a pH on your agency's critical value list, or a rising PaCO₂ in a drowsy client; a respiratory rate below the order parameter, or a falling level of consciousness, with opioids or sedatives; Kussmaul breathing with hypotension or confusion; a dysrhythmia with an acid-base disorder and abnormal potassium.` });
  d.part("Wrap-up");
  S({ dark: true, k: "Mrs. Kowalski · Case 1, stage 4", t: "Better at 24 hours. Then, at 60 hours…", max: 20, body: [
    { cards: [{ h: "At 24 hours", c: "accent5", b: ["Blood pressure 118/68, oriented to person and place", "Sodium 152, now **147 mmol/L**"] }, { h: "At 60 hours", c: "accent2", b: ["**Short of breath,** fine crackles at both bases", "IV still at 75 mL/h, and drinking 1.5 L a day"] }] },
    { vit: [["Resp. rate", "26", "was 22", "bad"], ["SpO₂, room air", "90%", "was 95%", "bad"], ["Weight", "55.8 kg", "admission 52.0"]] },
    { box: "ask", b: "Was her sodium corrected at a safe speed? What are your first three actions now?" }],
    n: `Sodium (chapter question 7): it fell 5 mmol/L in 24 hours, about 0.2 mmol/L per hour. That is within the limits of 0.5 mmol/L per hour and about 10 mmol/L in 24 hours.

At 60 hours (chapter question 8): fluid volume excess with pulmonary congestion. Raise the head of the bed to high Fowler's position. Apply oxygen according to the order or protocol. Slow the IV to the minimum rate allowed by policy, and notify the prescriber using SBAR. Furosemide needs an order.

Outcome: her breathing settled and her crackles cleared within two hours. She went home to long-term care on day 5 with a hydration plan, her ramipril restarted, and her hydrochlorothiazide stopped pending review by her primary care provider.

The lesson: IV fluid that helped on day one can cause harm by day three, especially once the client is drinking well. Ask every day whether the IV is still needed.

At 24 hours: 114/66 sitting, heart rate 86, urine 35 to 45 mL/h. Sodium 152, 151, 149, 148, 147 mmol/L. Potassium 3.8 mmol/L, creatinine 92 µmol/L, weight 53.4 kg. Her IV was then changed to dextrose 5% in 0.45% sodium chloride at 75 mL/h, about 35 mL/kg/day. At 60 hours: heart rate 98, blood pressure 132/74.` });
  d.takeaways(`These seven points are word for word from the chapter summary.

Closing activity, two minutes: each student writes one value they will always check before giving one of today's drugs. Potassium before furosemide or digoxin. Urine output before IV potassium. Glucose with insulin for hyperkalemia. Hear three or four.

For next time: Case 1, Case 2 and the practice questions online. The bow-tie, ordering and matching questions are good practice for the exam formats.`);
  d.closing(["BC Coroners", "Berend", "Braun", "Cancer Care Ontario", "College of Nurses of Ontario. (2026)", "da Silva", "Fong", "Heart and Stroke", "Indigenous Services Canada", "Institute for Safe Medication Practices Canada. (n.d.)", "Institute for Safe Medication Practices Canada. (2005)", "Lewis, J. L., III. (2025b)", "Lewis, J. L., III. (2025d)", "Lewis, J. L., III. (2025e)", "Medical Council", "National Institute for Health", "NSW", "Royal College", "Society for Endocrinology", "Spasovski", "UK Kidney", "Volkert"]);
};
