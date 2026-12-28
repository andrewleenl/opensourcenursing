// Chapter 4. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = "Ch04_Inflammation_Infection_and_Sepsis_Lecture_Presentation.pptx";
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "gown_o2", topics: ["Inflammation, and what it looks like at the bedside", "Stopping infection, and treating it", "Recognizing sepsis early", "The first hour of sepsis care"],
    n: `Welcome to Chapter 4. Every day the body meets microorganisms, toxins and small injuries without us noticing. This class follows what happens when that defence works, when it is overwhelmed, and when it starts to harm the body it protects.

We follow one client, Mr. Lavoie, from admission with pneumonia into septic shock.

Timing for two hours: inflammation and its effects, about 25 minutes; infection and antimicrobials, about 35; sepsis and Mr. Lavoie, about 45; special populations, recovery and wrap-up, about 15.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Explain the **signs of inflammation**, local and body-wide", "Break the **chain of infection**", "Collect specimens, and support **antimicrobial stewardship**", "Recognize, prioritize and escalate **sepsis**", "Distinguish **RPN and RN roles**, and report with SBAR", "Adapt care for **clients at higher risk**"], cols: 2 }],
    n: `In full: explain redness, heat, swelling, pain and loss of function, and how fever, a raised CRP and a left shift reflect the body-wide response; apply routine practices and additional precautions; interpret microbiology and inflammatory laboratory data; describe sepsis as organ dysfunction and carry out time-critical collaborative care; match RPN and RN roles to the client's complexity, predictability and risk; and adapt assessment, teaching and follow-up for older adults, people with neutropenia or immunosuppression, pregnant and postpartum clients, and groups facing inequities.

Going Deeper content is required for RN students and optional for PN students. Advanced content goes beyond entry-level depth.` });
  S({ dark: true, k: "Mr. Lavoie · Case 1, stage 1", t: "Admitted with pneumonia, and alert", max: 24, body: [
    { vit: [["Temperature", "38.4 °C"], ["Heart rate", "96"], ["Resp. rate", "20"], ["Blood pressure", "132/76"], ["SpO₂, room air", "94%"], ["NEWS2", "3"]] },
    { p: "Raymond Lavoie, 74, lives with his wife. **Type 2 diabetes** and **heart failure**. He takes bisoprolol [beta-1 selective blocker]." },
    { box: "ask", b: "His white blood cells and CRP are high. His lactate is normal. What does each result tell you? How might bisoprolol hide a change?" }],
    n: `The full picture. Community-acquired pneumonia of the right middle lobe. He also takes metformin [biguanide] and furosemide [loop diuretic]. He weighs 82 kg. He is on ceftriaxone [third-generation cephalosporin] 1 g IV every 24 hours and azithromycin [macrolide antibiotic] 500 mg IV daily.

Laboratory results: WBC 15.2 (3.5 to 12.0, HIGH); CRP 148 mg/L (10 or less, HIGH); creatinine 88 µmol/L (50 to 110, NORMAL); lactate 1.6 mmol/L (0.5 to 2.5, NORMAL); random glucose 9.8 mmol/L (4.0 to 11.0, NORMAL).

Answers (chapter questions 1 and 2): the raised WBC and CRP reflect an active inflammatory response. CRP does not tell bacterial from viral. A normal lactate on admission does not rule out later deterioration. Bisoprolol blunts the heart rate response, so tachycardia may understate how ill he is.` });

  d.part("Inflammation");
  S({ k: "Introduction · Three terms", t: "Related, but not the same", max: 24, body: [
    { cards: [{ h: "Inflammation", c: "accent4", b: ["The response to **injury of any kind**"] }, { h: "Infection", c: "accent3", b: ["Microorganisms **invade and multiply** in tissue"] }, { h: "Sepsis", c: "accent2", b: ["**Life-threatening organ dysfunction** from a dysregulated response to infection"] }] },
    { box: "key", b: "Sepsis is defined by organ dysfunction, **not by bacteria in the blood**." }], src: "On the definition of sepsis: Singer et al. (2016).",
    n: `A sterile burn is inflamed but not infected. A client on chemotherapy may be infected with very little visible inflammation.

Host defence works in layers. First, barriers: skin, mucous membranes, cilia, stomach acid and the flushing action of urine. Most infections begin where a barrier fails, such as an incision, a pressure injury or a catheter. Second, innate immunity, which responds within minutes to hours. Third, adaptive immunity, which takes days and leaves memory.

Neutrophils are the first cells to reach a site of bacterial infection.

Ask: can you be infected and not inflamed? Think of a client whose neutrophils are almost gone.` });
  S({ k: "Introduction · Reference values", t: "Know these values, and the lactate trap", max: 22, body: [
    { table: [["Test", "Reference value", "Why it matters"], ["White blood cells", "3.5–12.0 × 10⁹/L", "High, or very low: both are danger"], ["Platelets", "150–400 × 10⁹/L", "Falling in sepsis"], ["CRP", "10 mg/L or less", "Rises within hours of inflammation"], ["Creatinine", "50–110 µmol/L", "Rises with kidney injury"], ["Lactate", "0.5–2.5 mmol/L", "Rises with poor perfusion"]], w: [2.6, 3, 4.6], less: 0, hot: [5] },
    { box: "safety", h: "The lactate trap", b: "A lactate of 2.3 mmol/L is flagged normal. The clinical threshold in septic shock is **above 2 mmol/L**." }], src: "From Table 4.2 of the chapter, which gives the source for each test.",
    n: `A lactate of 2.3 mmol/L may be flagged as normal and still matter in a client with suspected infection and hypotension.

Always interpret results against the range printed on your own laboratory report.

Also in the chapter table: absolute neutrophils 3.0 to 5.8, with below 0.5 defining severe neutropenia; total bilirubin 3 to 22 µmol/L; INR 0.9 to 1.1; random glucose 4.0 to 11.0 mmol/L; arterial pH 7.35 to 7.45 and bicarbonate 22 to 26 mmol/L.` });
  S({ k: "4.1 The vascular and cellular phases", t: "Vessels open, vessels leak, white cells arrive", split: .5, max: 22, left: [{ fig: "f2" }], right: [
    { steps: ["**Vessels widen:** redness and heat", "**Vessels leak:** swelling", "**Nerves are sensitized:** pain", "**Neutrophils** arrive first, then macrophages"] },
    { box: "key", b: "Sterile injury can look **just like infection**." }],
    n: `Resident macrophages and mast cells detect danger signals. Mast cells release stored histamine within seconds. Histamine, prostaglandins and nitric oxide widen the arterioles. Cells lining the small veins pull apart and protein-rich fluid, an exudate, leaks out. Bradykinin and prostaglandins sensitize nerve endings.

White cells roll, stick, squeeze through and crawl toward the signals. Neutrophils dominate the first 6 to 24 hours; macrophages take over after 24 to 48 hours.

Burns, major surgery and pancreatitis can produce inflammation that looks just like infection.

Link to drugs you give: diphenhydramine [first-generation antihistamine] blocks histamine. Ibuprofen [NSAID] reduces prostaglandins. Bradykinin build-up contributes to angioedema with ramipril [ACE inhibitor].` });
  S({ k: "4.1 From mechanism to bedside", t: "Five signs, and what you do about each", max: 20, big: true, body: [
    { table: [["Sign", "Why", "What you do"], ["Redness", "More blood flow", "Compare sides. **Mark the border,** with date and time"], ["Heat", "More warm core blood", "Feel with the back of the hand; compare sides"], ["Swelling", "Protein-rich fluid leaks", "Measure; elevate unless contraindicated; check pulses"], ["Pain", "Sensitized nerves, pressure", "Use a pain scale. **Out of proportion? Red flag**"], ["Loss of function", "Pain, swelling, damage", "Assess mobility and falls risk, or the organ"]], w: [2.2, 3.4, 6], less: 0 },
    { box: "safety", h: "Darker skin tones", b: "Redness may look **purple, grey or darker brown**. Feel for warmth and firmness." }], src: "From Table 4.4 of the chapter.",
    n: `Every classic sign is a direct readout of the mechanism.

Elevate the limb above heart level unless contraindicated, and check distal pulses, colour and sensation. When an organ is inflamed, assess that organ: SpO₂ and work of breathing in pneumonia, for example.

Purulent drainage: describe the colour, odour and amount, and collect a wound culture as ordered, before antibiotics if possible.

Pain out of proportion to visible findings is a red flag for deep infection such as necrotizing fasciitis.

Infants: serious infection may show only as poor feeding, temperature instability or lethargy.` });
  S({ k: "4.2 Fever", t: "In fever, the set point goes up", split: .5, max: 22, left: [{ fig: "f3" }], right: [
    { cards: [{ h: "Fever", c: "accent4", b: ["Set point **raised**: chills, then sweating. Antipyretics work"] }, { h: "Hyperthermia", c: "accent2", b: ["Set point **unchanged**: heat stroke. Needs external cooling"] }], cols: 1 },
    { box: "safety", b: "Treat the client, not the number. Never let acetaminophen **hide a rising temperature** from the team." }],
    n: `Cytokines act as pyrogens and raise the set point in the hypothalamus. A normal temperature now feels too cold, so skin vessels constrict and the client shivers. When the drive falls, or an antipyretic is given, the body sheds heat by sweating.

For adults with sepsis, the 2026 Surviving Sepsis Campaign guidelines suggest against giving antipyretics only to lower the temperature, and support them for comfort or another specific reason (Prescott et al., 2026).

Medication points. Acetaminophen [non-opioid analgesic and antipyretic]: no more than 4,000 mg in 24 hours from all sources for adults (Health Canada, n.d.); check combination products, and expect lower limits with liver disease, heavy alcohol use or low body weight. NSAIDs such as ibuprofen and naproxen: avoid them in a client who is hypotensive, volume depleted or developing acute kidney injury. Corticosteroids such as prednisone can mask infection and raise glucose.

Older adults often have a blunted fever. A temperature below 36 °C can be a sign of severe infection.` });
  S({ k: "4.2 The body-wide response", t: "CRP and the left shift", split: .44, max: 22, left: [{ fig: "f4" }], right: [
    { cards: [{ h: "CRP", c: "accent3", b: ["Shows inflammation, **not where or why**"] }, { h: "Left shift", c: "accent3", b: ["More **bands** (immature neutrophils): marrow working hard"] }], cols: 1 },
    { box: "safety", b: "A **falling** white count in a client who is getting sicker is a red flag, not reassurance." }],
    n: `CRP is made by the liver. It rises within hours and falls quickly, so serial values help you track the response to treatment. It does not separate infection from surgery or autoimmune disease.

A left shift suggests an acute bacterial infection.

Overwhelming sepsis can use up neutrophils faster than the marrow can replace them. Clients receiving chemotherapy may have almost none to begin with.

When the cause cannot be removed, inflammation becomes chronic, with low-grade fever, fatigue, weight loss and anemia. Healing slows with poor perfusion, high glucose, malnutrition, corticosteroids, older age, pressure and infection. Chapter 35 covers wounds.` });

  d.part("Infection and antimicrobials");
  S({ k: "4.3 Infection and the host", t: "A positive culture alone does not prove infection", split: .5, max: 22, left: [{ fig: "f6" }], right: [
    { cards: [{ h: "Colonization", c: "accent5", b: ["Organisms present, **no response**"] }, { h: "Infection", c: "accent2", b: ["Organisms **invade** and provoke a response"] }], cols: 1 },
    { box: "key", b: "Treating colonization causes side effects and resistance **without benefit**." }],
    n: `Many people carry Staphylococcus aureus in the nose. Urine from older adults with catheters and swabs from chronic ulcers often grow colonizing organisms. Always interpret a culture alongside the clinical picture.

The chain has six links. Every infection prevention measure breaks at least one. The hands of health care workers are the most common vehicle between clients.

Biofilms coat catheters, lines and prosthetic joints and protect bacteria, which is why a device infection is hard to cure without removing the device.

Ask: pick one link, and name something you did on your last shift that broke it.` });
  S({ k: "4.3 Additional precautions", t: "Start on symptoms. Do not wait for the lab", max: 20, big: true, body: [
    { table: [["Precaution", "Examples", "What you add"], ["Contact", "MRSA, VRE, draining wounds, scabies", "Gown and gloves; dedicated or disinfected equipment"], ["Contact plus", "**C. difficile,** norovirus", "Also **soap and water**, and sporicidal cleaning"], ["Droplet", "Influenza (add contact), pertussis", "Mask and eye protection within 2 metres"], ["Airborne", "Tuberculosis, measles, varicella (add contact)", "Fit-tested N95; negative pressure, door closed"]], w: [1.9, 4.2, 5.4], less: 0 },
    { box: "safety", h: "Taking PPE off is the higher-risk step", b: "Gloves, gown, **hand hygiene**, eye protection, mask, **hand hygiene**." }], src: "From Table 4.5 of the chapter. On the PPE sequence: Provincial Infectious Diseases Advisory Committee (PIDAC, 2012).",
    n: `These are added to routine practices, which are used with every client, every time, and begin with a point-of-care risk assessment.

Contact also covers carbapenemase-producing Enterobacterales (CPE), and needs a single room or cohort. Droplet also covers invasive meningococcal or group A streptococcal disease. Some organisms, such as SARS-CoV-2, may need a combination.

Putting PPE on: hand hygiene, gown, mask or respirator, eye protection, then gloves. Follow the sequence posted in your organization.

Quick check (chapter question 20): name the precaution for suspected tuberculosis, a draining MRSA wound, invasive meningococcal disease, measles, pertussis and scabies. Airborne, contact, droplet, airborne, droplet, contact. Some infections need two types: influenza needs droplet and contact precautions, and varicella needs airborne and contact precautions.` });
  S({ k: "4.3 Clinical safety: C. difficile", t: "The organism alcohol cannot kill", split: .44, max: 22, left: [{ fig: "f7" }], right: [
    { steps: ["New, unexplained diarrhea? **Contact precautions now**", "**Wash, don't just rub**", "**Clean with a sporicide**", "**Question the antibiotics**"] },
    { box: "key", b: "Infection is strongly linked to **previous antibiotic use**." }], src: "Source: Public Health Agency of Canada (2013).",
    n: `Start contact precautions as soon as a client has new, unexplained diarrhea. Do not wait for the test result.

Clostridioides difficile causes diarrhea ranging from mild to life-threatening colitis. Its spores survive for months on surfaces.

If no sink is at the point of care, use alcohol-based hand rub and then wash at the first opportunity. Rooms and shared equipment need chlorine-based or other sporicidal cleaning. Report diarrhea in any client on or recently off antibiotics.

Preventing other health care–associated infections: scrub the hub before every line access; avoid urinary catheters unless clearly indicated, and review the need daily; give oral care, elevate the head of the bed and mobilize early.` });
  S({ k: "4.4 Local infection", t: "Cellulitis spreads. An abscess is walled off", max: 20, split: .5, left: [{ fig: "f8" }, { p: "**Cellulitis:** usually one leg. Antibiotics, elevation, and a marked border." }], right: [{ fig: "f9" }, { p: "**Abscess:** the wall keeps antibiotics out, so **drainage** is the main treatment." }], src: "On treatment: Stevens et al. (2014).",
    n: `Cellulitis is most often caused by beta-hemolytic streptococci; Staphylococcus aureus, including MRSA, is also common, especially when there is pus. Bacteria enter through a break in the skin, such as cracked skin between the toes. Redness on both legs is more often venous stasis dermatitis, which is not an infection.

Mild cellulitis without pus or systemic signs is treated with an oral antibiotic such as cephalexin [first-generation cephalosporin]; systemic signs call for IV therapy, such as cefazolin [first-generation cephalosporin]. With penetrating trauma, known MRSA, injection drug use or a severe systemic response, the guideline recommends an agent active against both MRSA and streptococci, such as vancomycin [glycopeptide antibiotic].

An abscess feels fluid-filled. Send the pus for culture. Antibiotics are added according to systemic signs and other risk factors.

Teach clients going home: take the antibiotic exactly as prescribed; keep the leg above the level of your heart; the redness should be clearly improving by two to three days. Get help right away for redness spreading quickly past the line, severe pain, new blisters or dark skin, high fever or shaking chills, confusion, fainting or fast breathing. Call your health care provider if the area is not improving after two to three days, or if you develop a rash or diarrhea on the antibiotic.

Second case in the chapter: Mr. Kowalczyk, who is staying at a shelter, has an MRSA abscess. His plan has to cover the cost of tablets, dressings and where he will get wound care.` });
  S({ k: "4.4 Clinical safety", t: "When “just cellulitis” is not", max: 24, body: [
    { cards: [{ h: "What you see and feel", c: "accent2", b: ["**Pain out of proportion**", "Spread over an hour or two", "Dusky, blistered, “woody” or numb skin", "Crackling under the skin"] }, { h: "The whole client", c: "accent2", b: ["Confusion", "Hypotension", "Rapid breathing", "Rising heart rate or lactate"] }], dot: true },
    { box: "safety", h: "Any one of these", b: "Escalate immediately. Necrotizing infection can **kill within hours**." }],
    n: `Necrotizing soft tissue infection spreads along the deep tissue layers. Escalate to the most responsible provider (MRP), and call the rapid response team if the client is unstable. The treatment is urgent surgery to remove dead tissue, plus broad-spectrum antibiotics. Delay worsens outcomes.

Recheck the marked border.

Try chapter question 18, the bow-tie: pain 9 out of 10, redness 4 cm past the border in 2 hours, dusky skin, a blister and crackling. The two actions are to notify the MRP and call rapid response, and to prepare for urgent surgical assessment and broad-spectrum antibiotics as ordered.` });
  S({ k: "4.4 Microbiology", t: "Results arrive in stages", split: .4, max: 20, left: [{ fig: "f10" }], right: [
    { table: [["Result", "When"], ["Gram stain", "Within hours"], ["Culture", "Usually 24 to 72 hours"], ["Susceptibility", "A further 24 to 48 hours"]], w: [2.6, 3.6], less: 0 },
    { ul: ["Collect **before antimicrobials** when possible", "Clean first; sample **pus or viable tissue**, not crust", "Catheter urine: the **port**, never the bag"] },
    { box: "safety", b: "Never delay the first dose in suspected sepsis." }], src: "From section 4.4 and Table 4.6 of the chapter.",
    n: `"Gram-positive cocci in clusters" suggests staphylococci. You will often receive the first critical call. A positive blood culture is reported now, not at morning rounds.

Blood cultures: disinfect the skin and bottle tops and let them dry, avoid drawing through existing lines unless ordered, and fill each bottle to the recommended volume, because volume is the most important factor in finding the organism. Label at the bedside with two identifiers and send immediately.

Ask (chapter question 14): a client with known MRSA colonization is on cefazolin, and the lab calls with Gram-positive cocci in clusters. Why does that worry you? Cefazolin does not treat MRSA.` });
  S({ k: "4.4 Antimicrobials and stewardship", t: "Know what to watch, and when to call", max: 20, big: true, body: [
    { table: [["Drug [class]", "Watch", "Hold or notify"], ["Cefazolin, cephalexin [cephalosporins]", "Allergy history, rash, diarrhea", "Hives, wheeze or hypotension"], ["Vancomycin [glycopeptide]", "Levels, creatinine, urine output", "Rising creatinine, falling urine. **Infuse slowly**"], ["Sulfamethoxazole-trimethoprim [sulfonamide combination]", "Potassium, creatinine, skin", "**Any rash,** or rising potassium"], ["Piperacillin-tazobactam [extended-spectrum penicillin]", "Kidney function, diarrhea", "**Confirm allergy status first**"]], w: [4.6, 3.6, 4], less: 0 },
    { box: "key", b: "Start broad if the client is very ill, then **narrow** once the culture is back." }], src: "From Table 4.7 of the chapter.",
    n: `Many "penicillin allergy" labels describe side effects such as nausea. Ask what happened. A wrong label pushes prescribers toward broader, less effective drugs.

Vancomycin: infuse over at least 60 minutes and no faster than 10 mg/min (Hikma Canada Ltd., 2023). Rapid infusion can cause flushing, itch and hypotension. Calculation (chapter question 15): 1 g in 200 mL over 2 hours is 100 mL/h.

Ceftriaxone [third-generation cephalosporin]: do not give it at the same time as, or through the same line as, calcium-containing solutions such as Ringer's lactate. In adults the two may follow each other if the line is flushed well between them. Meropenem [carbapenem]: notify for new confusion or seizure activity. In piperacillin-tazobactam, tazobactam is the beta-lactamase inhibitor.

Your stewardship role: first dose on time, good specimens, flag results, prompt a review of IV-to-oral switches and stop dates, and watch for C. difficile diarrhea.` });

  d.part("Recognizing sepsis");
  S({ k: "4.5 Sepsis-3 definitions", t: "Sepsis, and septic shock", max: 24, body: [
    { cards: [{ h: "Sepsis", c: "accent4", b: ["Infection **plus new organ dysfunction**", "SOFA score up by 2 points or more"] }, { h: "Septic shock", c: "accent2", b: ["Needs a **vasopressor** to keep MAP at 65 mmHg or higher", "**Lactate above 2 mmol/L** despite adequate fluid"] }] },
    { box: "key", b: "Hospital mortality in septic shock is **more than 40%**. Start treatment immediately." }], src: "Sources: Singer et al. (2016); Prescott et al. (2026).",
    n: `SOFA grades six systems: respiratory, coagulation, liver, cardiovascular, central nervous system and renal. The team calculates it, usually in critical care. A rise of 2 points or more is linked to an in-hospital death rate greater than 10%.

The older model, SIRS, defined sepsis as infection plus two or more of: temperature above 38 or below 36 °C, heart rate above 90, respiratory rate above 20, and WBC above 12, below 4 or more than 10% bands. It proved too broad. "Severe sepsis" is no longer used, but you will still meet SIRS in screening tools and order sets.` });
  S({ k: "4.5 Pathogenesis", t: "From infection to organ failure", split: .6, max: 22, left: [
    { steps: ["**The alarm spreads** through the body", "**Cytokines** flood the circulation", "**Vessels dilate and leak:** blood pressure falls", "**Tiny clots** block small vessels", "**Cells cannot use oxygen:** lactate rises"] },
    { box: "key", b: "A rising **respiratory rate** is often the earliest vital sign to change." }], right: [{ fig: "f13" }], src: "Source: Angus and van der Poll (2013).",
    n: `Each step explains something you can see at the bedside. Excess nitric oxide dilates the vessels. When platelets and clotting factors are used up, disseminated intravascular coagulation (DIC) causes both clotting and bleeding.

Lactic acid uses up bicarbonate. The respiratory centre speeds up breathing to blow off carbon dioxide. That is why the respiratory rate should never be guessed or skipped.

Organs: the lungs leak, the kidneys lose perfusion, the brain shows confusion or delirium, and the skin mottles. Mottled, dusky or cool skin is a late sign.

The lungs, abdomen and urinary tract are the most common sources, followed by skin and infected devices.` });
  S({ k: "4.5 Screening", t: "Screen with an early warning score", max: 24, body: [
    { cards: [{ h: "NEWS2 of 5 or more", c: "accent4", b: ["**Urgent** review. So does **3 in any one** sign"] }, { h: "NEWS2 of 7 or more", c: "accent2", b: ["**Emergency** response"] }] },
    { ul: ["Is there a suspected or known infection?", "Is there **new organ dysfunction**?"] },
    { box: "judgment", b: "No tool replaces you. If a client “just doesn't look right”, **act on it**." }], src: "Sources: Royal College of Physicians (2017); Prescott et al. (2026).",
    n: `The 2026 guidelines recommend an early warning score such as NEWS2, MEWS or SIRS criteria rather than qSOFA as a single screening tool, because qSOFA misses too many cases.

You will still hear about qSOFA: two or more of respiratory rate 22 or more, altered mentation, or systolic pressure 100 or less. It identifies risk. A negative qSOFA does not rule sepsis out.

Your organization may use a different score or thresholds. Learn them before your first shift.` });
  S({ dark: true, k: "Mr. Lavoie · Day 2, 0400", t: "“Shaking chills”, and he feels “awful”", max: 22, body: [
    { table: [["Time", "Temp", "HR", "RR", "BP", "SpO₂, air", "Urine, 4 h", "NEWS2"], ["1600", "38.4", "96", "20", "132/76", "94%", "—", "3"], ["2000", "38.2", "98", "20", "126/72", "94%", "200 mL", "3"], ["0000", "38.6", "104", "20", "118/68", "94%", "140 mL", "3"], ["0400", "38.9", "108", "24", "108/64", "94%", "120 mL", "**9**"]], w: [1.2, 1.2, 1, 1, 1.5, 1.5, 1.6, 1.3], less: 0 },
    { p: "He is restless, and asks **twice** what time it is. He weighs 82 kg." },
    { box: "ask", b: "What trend was there before the score changed? What worries you most, and who do you call?" }],
    n: `Give pairs three minutes with the flow sheet.

Trend (chapter question 4): over 12 hours his heart rate rose from 96 to 108 and his systolic pressure fell from 132 to 108. Urine fell from 50 to 35 and then 30 mL/h, below 0.5 mL/kg/h, which is 41 mL/h for 82 kg. Urine output is not part of NEWS2.

New cues that sepsis may be affecting his organs (chapter question 3): restlessness and disorientation, low urine output, and a respiratory rate that has risen from 20 to 24. Fever, rust-coloured sputum and crackles over the right middle lobe describe the infection, not new organ dysfunction.

Most likely and most dangerous (chapter question 5): sepsis with early organ hypoperfusion arising from his pneumonia. The RPN consults the RN and the most responsible provider now.` });
  S({ k: "4.6 Red flags", t: "What you find, and who you call", max: 20, big: true, body: [
    { table: [["What you find", "What you do"], ["Respiratory rate 21–24, or new oxygen need", "Full vital signs and score; notify MRP; sepsis screen"], ["**Rate 25 or more, or SpO₂ 91% or less**", "**Rapid response** and MRP; oxygen as ordered or per protocol"], ["**Systolic 90 or less, or MAP below 65 mmHg**", "**Rapid response;** IV access; prepare for fluid and lactate"], ["New confusion or drowsiness", "Urgent review; glucose and SpO₂; protect from falls"], ["Urine below 0.5 mL/kg/h for several hours", "Notify MRP; check the catheter; hourly output"], ["Mottled, cold skin; slow capillary refill", "Urgent review"], ["Temperature 35.0 °C or less, or falling WBC", "Escalate. **Do not be reassured**"]], w: [5, 6.4], less: 0, hot: [2, 3] }], src: "From Table 4.11 of the chapter. For a client with a prescribed SpO₂ target of 88% to 92%, the value is 83% or less. MRP: most responsible provider.",
    n: `Also in the table: fever in a client who has had chemotherapy in recent weeks. Treat it as an emergency, and notify the MRP immediately.

Position a hypotensive client supine.

Trends matter more than single values. A heart rate that crept from 82 to 108 over 8 hours, a respiratory rate rising from 16 to 26, and a client who is now "a bit muddled" add up to a deteriorating client.

Look, measure, listen, feel: mottling is often first seen over the knees; count the respiratory rate over a full minute; listen for new crackles during fluid resuscitation; feel skin temperature and capillary refill. On darker skin, mottling is harder to see: check the palms, soles, nail beds, conjunctivae and inside of the mouth, and rely more on skin temperature and capillary refill.

In the history, ask about rigors, a possible source, when they last passed urine, recent surgery, devices, chemotherapy, corticosteroids, and drugs that mask signs, such as beta-blockers or regular acetaminophen.` });
  S({ k: "4.6 Scope in practice", t: "RPN and RN roles as risk rises", max: 22, body: [
    { table: [["Client", "RPN", "RN"], ["Stable local infection", "May provide **full care**", "Available to consult"], ["Rising score, or positive sepsis screen", "**Recognizes, repeats, escalates;** stays involved", "Assesses and **leads** the response with the MRP"], ["Septic shock on vasopressors", "Contributes under RN leadership", "**Primary nurse** until critical care"]], w: [3.4, 4, 4], less: 0 },
    { box: "scope", h: "RPNs consult the RN and notify the MRP", b: "Red-flag vital sign, positive screen, new confusion, or **lactate above 2 mmol/L**." }], src: "From Table 4.14 of the chapter. On scope: College of Nurses of Ontario (2026b).",
    n: `RNs and RPNs in Ontario are authorized to perform the same five controlled acts. RNs who complete CNO's approved education may also prescribe certain medications and communicate a diagnosis for that purpose. Each nurse must have the authority, a supportive practice context and the competence.

Other consultation triggers: an early warning score at or above the urgent response threshold, urine output below 0.5 mL/kg/h, fever after recent chemotherapy, a client not responding as expected to antimicrobials, or any time you feel uncertain.

Full care for a stable local infection includes assessment, marking borders, IV antibiotics, specimens, teaching and discharge planning. In septic shock, the RPN contributes as competence and policy allow, for example monitoring, documentation and family support.` });
  S({ k: "4.6 SBAR", t: "Daniela, the RN, calls about Mr. Karimi", max: 20, big: true, body: [
    { table: [["SBAR", "What Daniela says"], ["Situation", "“… I'm concerned he's developing septic shock.”"], ["Background", "“He's 69, admitted yesterday with left lower lobe pneumonia …”"], ["Assessment", "“NEWS2 is now 17. RR 26, SpO₂ 90% on 2 L nasal prongs, HR 118, BP 88/52 with a MAP of 64, temperature 38.9, new confusion. …”"], ["Recommendation", "“I'd like you to see him now. I've called the rapid response team. …”"]], w: [2.2, 9], less: 0 },
    { box: "ask", h: "Your turn", b: "It is 0420. In pairs, give the RPN's SBAR for Mr. Lavoie." }],
    n: `Mr. Karimi is a different client from Mr. Lavoie. Read the full call aloud.

S: "Dr. Singh, this is Daniela Ferreira, RN, on 4 West, calling about Ahmad Karimi in bed 12. I'm concerned he's developing septic shock."

B: "He's 69, admitted yesterday with left lower lobe pneumonia, on ceftriaxone and azithromycin. He has type 2 diabetes and heart failure."

A: "NEWS2 is now 17. RR 26, SpO₂ 90% on 2 L nasal prongs, HR 118, BP 88/52 with a MAP of 64, temperature 38.9, new confusion. Urine output 40 mL over the last 3 hours. His knees are mottled."

R: "I'd like you to see him now. I've called the rapid response team. Can I draw a lactate and repeat blood cultures, and do you want to start a fluid bolus? I'll increase his oxygen to keep his saturation in target while we wait."

Listen for a clear request at the end of each pair's SBAR.` });

  d.part("The first hour");
  S({ k: "4.6 Collaborative management", t: "Treat the infection, restore perfusion", max: 22, body: [
    { cards: [{ h: "Treat the infection", c: "accent2", b: ["Possible shock or probable sepsis: antimicrobials now, ideally **within 1 hour**", "Cultures first **only if no delay**", "Control the source"] }, { h: "Restore perfusion", c: "accent3", b: ["Hypoperfusion or shock: at least **30 mL/kg** crystalloid in 3 hours, tailored", "**MAP 65 mmHg**", "Still low? **Vasopressor**"] }], dot: true },
    { box: "safety", b: "**Reassess after every bolus.** New crackles or falling SpO₂? Pause and notify." }], src: "Source: Prescott et al. (2026), Surviving Sepsis Campaign.",
    n: `Timing: give antimicrobials immediately, ideally within 1 hour of recognition, for possible septic shock or probable sepsis. For possible sepsis without shock, a brief, rapid assessment is suggested; if concern persists, give them within 3 hours of the time sepsis was first suspected.

Source control, ideally within 6 hours of diagnosis: drain abscesses, remove infected devices, remove dead tissue, repair a perforation.

Fluids: balanced crystalloids such as Ringer's lactate are suggested over 0.9% sodium chloride, except in traumatic brain injury. Use adjusted or ideal body weight when the body mass index is above 30. The suggested MAP range for adults aged 65 or older is 60 to 65 mmHg. That range is a treatment target, not an escalation threshold: a MAP below 65 mmHg in a client with suspected infection is a red flag at every age.

Fluid volume: the guideline suggests at least 30 mL/kg for sepsis-induced hypoperfusion or septic shock. Many order sets still follow the Hour-1 bundle, which starts this volume for hypotension or a lactate of 4 mmol/L or more.

After each bolus check blood pressure, heart rate, mental status, capillary refill, urine output, breath sounds and SpO₂. Also notify for rising work of breathing or distended neck veins.

Organ support: insulin at a glucose of 10 mmol/L or higher (IV insulin is a high-alert medication: check capillary glucose as ordered, monitor potassium, and hold and notify for hypoglycemia per protocol); low-molecular-weight heparin such as enoxaparin to prevent clots, held for a falling platelet count, active bleeding or signs of DIC; early goals-of-care talks, within 72 hours. ICU admission within 6 hours when needed.

Calculation (chapter question 32): 30 mL/kg for a 70-kg client is 2,100 mL.` });
  S({ dark: true, k: "Mr. Lavoie · 0430", t: "The RN arrives. What comes first?", max: 22, body: [
    { vit: [["Blood pressure", "86/50", "MAP 62", "bad"], ["Heart rate", "116"], ["Resp. rate", "28", "", "bad"], ["SpO₂ on 2 L/min", "91%", "target 92–96%", "bad"], ["Lactate", "3.8", "HIGH", "bad"], ["Platelets", "118", "LOW", "bad"]] },
    { p: "Oriented to person only. **Knees mottled,** capillary refill slow. Rapid response has been called." },
    { box: "ask", b: "You have orders for oxygen, two sets of blood cultures, an antibiotic, a fluid bolus and a urinary catheter. Put them in order." }],
    n: `Other results: WBC 19.6 (HIGH) with 16% bands; creatinine 141 µmol/L (50 to 110, HIGH), up from 88. Temperature 38.9 °C.

Orders: blood cultures twice; piperacillin-tazobactam 4.5 g IV now; continue azithromycin; Ringer's lactate 30 mL/kg (2,460 mL) in 500 mL boluses with reassessment after each; repeat lactate after initial resuscitation; insert a urinary catheter; titrate oxygen to 92 to 96%; hold metformin, furosemide and bisoprolol until the prescriber reassesses him.

Answer (chapter question 7): increase the oxygen first, while a second nurse sets up the first fluid bolus. It takes seconds and does not delay the rest. Then circulation: the first 500 mL bolus, with reassessment because of his heart failure. Cultures are drawn only if they do not delay the antibiotic, which is due within 1 hour. The catheter supports monitoring but is not a first priority.

Ranked priorities (Table 4.13): airway and breathing; circulation and perfusion; time-critical infection treatment; ongoing surveillance; safety and prevention of complications; communication and family support.` });
  S({ dark: true, k: "Mr. Lavoie · 0600", t: "After 2,000 mL of fluid. Is it working?", max: 22, body: [
    { vit: [["Blood pressure", "78/45", "MAP 56", "bad"], ["Resp. rate", "30", "was 28", "bad"], ["SpO₂ on 6 L/min", "92%", "was 91% on 2 L/min"], ["Lactate", "4.4", "was 3.8", "bad"], ["Urine", "15 mL", "past hour", "bad"]] },
    { p: "He is drowsy but rousable. **New fine crackles at both lung bases.**" },
    { box: "ask", b: "What does each finding tell you? Should he get the remaining 460 mL quickly? What do you expect next?" }],
    n: `Answer (chapter question 8): fluids have not restored perfusion. MAP has fallen, lactate is rising and urine output is very low after 2 L. New crackles with a rising oxygen need suggest fluid accumulating in the lungs. He needs vasopressor support, and more fluid may worsen his breathing. A MAP of 56 is below the target for his age.

What happened next: norepinephrine was started at 0615 through an 18-gauge IV in the right antecubital vein while the ICU team prepared for a central line. By 0700 the MAP was 66 mmHg. Then the skin around the IV site turned pale, cool and slightly swollen. That leads into the next slide.` });
  S({ k: "4.6 Clinical safety: vasopressors", t: "High-alert drugs: small volumes, big effects", split: .42, max: 22, left: [{ fig: "f14" }], right: [
    { steps: ["**Never** flush or give drugs through the vasopressor line", "**Tell the RN at once:** pale, swollen or cool IV site, or a change in BP or rhythm", "**Never stop it abruptly**"] },
    { box: "deeper", h: "Advanced · optional for PN students", b: "**Extravasation:** stop at that site and restart through another line, leave the cannula in, notify, prepare the antidote." }], src: "Sources: Institute for Safe Medication Practices (2024); Pfizer Canada ULC. (2018).",
    n: `Vasopressors are high-alert medications. Report blanching, swelling or coolness at the IV site, or a change in blood pressure or heart rhythm, to the RN at once. On darker skin, blanching may show only as a lighter or greyer patch, so also feel for coolness and firmness.

Every nurse recognizes a MAP that stays below target after fluids, reports it at once, and keeps monitoring.

Drug trapped in the line is pushed in as a bolus if you flush it.

Mr. Lavoie's IV site (chapter question 9): pale, cool and swollen skin suggests norepinephrine is leaking into the tissue, which can cause necrosis. The antidote named in the product monograph is phentolamine [alpha-adrenergic antagonist].

Advanced content, optional for PN students: norepinephrine [alpha- and beta-1-adrenergic agonist vasopressor] is first-line. Starting it through a peripheral IV is suggested rather than waiting for central access. Use the pump's drug library and an independent double check per policy, and confirm that the order, the bag and the pump match.

RN content: vasopressin is suggested as an addition when norepinephrine doses are rising, then epinephrine if the MAP is still too low. IV corticosteroids are suggested for adults with septic shock.

If you find a mismatch before it reaches the client, correct it with a second nurse and report the near miss.` });
  S({ k: "Going deeper · RN required, PN optional", t: "What lactate is really telling you", max: 24, body: [
    { table: [["Time", "Lactate", "What else you see"], ["0600", "4.6 mmol/L", "Norepinephrine running"], ["0900", "2.9 mmol/L", "Falling"], ["1300", "**1.8 mmol/L**", "MAP 67 on a **decreasing** dose; urine 45 mL/h"]], w: [1.6, 2.6, 6], c: "accent6", less: 0 },
    { box: "deeper", b: "**The trend matters most.** Stress hormones, a slow liver and some drugs raise lactate too." }], src: "The values are from chapter question 36. On serial lactate: Prescott et al. (2026).",
    n: `This is a different client, who weighs 75 kg. Ask: is perfusion improving? Yes. The lactate is falling, the MAP is at target on a reducing vasopressor dose, and urine output is above 0.5 mL/kg/h (37.5 mL/h).

It does not mean the infection is cured, and vasopressors are weaned gradually as ordered.

Lactate is a warning that something is wrong, not a precise measure of poor perfusion. The septic liver clears it more slowly. Epinephrine and salbutamol raise it on their own.

The guidelines also suggest capillary refill time as an extra perfusion check. Cold surroundings and peripheral vascular disease slow refill too.` });
  d.q("q15", { k: "4.6 Check your understanding", t: "Which client should the nurse see first?", order: "BADC", why: [["B", "New confusion and a systolic pressure of 90 mmHg or less, with an infection, are red flags for sepsis. Call the rapid response team"], ["Not A", "A stable client with a planned procedure and moderate pain"], ["Not C", "The redness is receding, so this client is improving"], ["Not D", "A routine care need"]],
    n: "One minute alone, then vote by hand.", na: "Ask: what would you do in the first two minutes in that room? Which numbers would you give in your SBAR?" });

  d.part("Special populations and recovery");
  S({ k: "4.7 Older adults", t: "Infection without a fever", max: 24, body: [
    { cards: [{ h: "What you may see instead", c: "accent4", b: ["**New confusion**", "A fall, or reduced mobility", "Poor appetite, new incontinence", "“Not herself today”"] }, { h: "What hides it", c: "accent3", b: ["Fever absent or blunted in **20% to 30%**", "Beta-blockers mask a fast heart rate", "110/70 may be **low** if the usual systolic is 160"] }], dot: true },
    { box: "safety", b: "Do not blame confusion on dementia without an assessment." }], src: "On fever in older adults: Norman (2000).",
    n: `The figure is roughly 20% to 30% of older adults with infection.

Know each client's baseline cognition, blood pressure and temperature. For new delirium: check oxygenation, glucose and vital signs, screen for infection and sepsis, and escalate.

Avoid sending urine for culture just because it is cloudy or smells. Bacteria in the urine without symptoms are common, and treating them causes harm.

Practice story: Mrs. Theriault, 86, had a temperature of 36.4. She was picking at her blanket, ate little, and did not greet the RPN by name. Her heart rate was 104, up from the 70s, and her breathing was 24. Her early warning score had gone from 1 to 6. The RPN used SBAR with Priya, the RN. Her lactate was 3.1 mmol/L, and cultures grew E. coli from urine and blood. "What stays with me is how easy it would have been to chart 'confused, settled with reassurance' and move on."

Ask: which cue would have been easiest to dismiss?` });
  S({ k: "4.7 Febrile neutropenia", t: "Fever may be the only warning", max: 24, body: [
    { cards: [{ h: "Fever", c: "accent2", b: ["**38.3 °C once,** or **38.0 °C** sustained over an hour"] }, { h: "Neutrophils", c: "accent2", b: ["Below **0.5 × 10⁹/L**, or expected to fall below"] }] },
    { steps: ["**Antibacterials within 1 hour of triage**", "**Do not wait for the CBC** after recent chemotherapy", "**No rectal temperatures** or procedures"] }], src: "Sources: Freifeld et al. (2011); Taplitz et al. (2018).",
    n: `Without neutrophils a client cannot form pus or much local inflammation. Inspect the mouth, skin, perianal area and every line site, because these may show only subtle redness. Protect with meticulous hand hygiene, oral care and no unnecessary invasive procedures. Chapter 9 covers oncologic emergencies.

Temperatures are oral.

Other immunocompromised clients, including people taking long-term corticosteroids, biologic drugs or anti-rejection drugs, and people with no spleen, may have serious infection with few signs. Escalate earlier.

Pregnancy and after birth: a higher heart rate, lower blood pressure and higher WBC can hide early signs, and NEWS2 was not designed for pregnancy. Teach postpartum clients to seek help immediately for fever, foul-smelling vaginal discharge, worsening abdominal or incision pain, or feeling very unwell after discharge. Children compensate for a long time, then deteriorate suddenly.` });
  d.q("q28", { k: "4.7 Check your understanding", t: "Which action is the priority?", why: [["B", "Fever after recent chemotherapy is possible febrile neutropenia, an emergency"], ["Not A", "Waiting for the count delays life-saving treatment"], ["Not C", "Rectal temperatures can introduce bacteria"], ["Not D", "An antipyretic would mask the fever and delay treatment"]],
    n: "Have students cover the options and say what they would do before they read them.", na: "Cultures are drawn without delaying the dose. Ask: what would you say at triage to get this client seen now?" });
  S({ k: "4.5 Canadian context", t: "Sepsis does not fall evenly", split: .5, max: 24, left: [
    { p: "Indigenous identity, lower income and lower education are linked to **higher odds** of hospitalization with sepsis." },
    { box: "canada", h: "Not caused by identity", b: "Crowded housing, unsafe water, distance from care, colonization and **racism in health care**." }], right: [
    { steps: ["**Believe** the client's account", "**Examine** your own assumptions", "**Offer** family, an Elder or a navigator", "**Plan** for the client's community"] }], src: "Source: Hennessy et al. (2020).",
    n: `The cohort linked 2006 Census data to hospital records for 2006 to 2009. Membership in a racialized group (reported as "visible minority") and functional limitations were also linked to higher odds.

Invasive group A streptococcal disease reached a rate about six times higher among First Nations people in Alberta than in other Albertans by 2017 (Tyrrell et al., 2021).

Racism within health care leads some people to delay seeking help, or to have their symptoms dismissed.

Planning for the client's community includes pharmacy access, refrigeration, transport for follow-up, the cost of medications, and links with community health nurses.

Chapter question 22: a client says the first thing the nurse asked last time was whether he injects drugs, and he almost didn't come back. What would you say?` });
  S({ k: "4.7 Recovery", t: "Going home after sepsis", split: .56, max: 22, left: [
    { ul: ["Tired and weak for **weeks to months**", "Poor sleep, memory or mood: **common, and treatable**", "Finish antibiotics exactly as prescribed", "Clean your hands; ask about vaccines"] },
    { box: "teach", h: "Call 911 or go to emergency: “I am worried about sepsis”", b: "Confusion, shaking chills, fast breathing, very little urine, mottled or bluish skin." }], right: [{ fig: "walk" }], src: "On recovery after sepsis: Prescott and Angus (2018).",
    n: `Post-sepsis syndrome is the cluster of new physical, cognitive and psychological problems after sepsis. Of people who survive to discharge, about half recover, about one-third die during the following year, and about one-sixth are left with severe, lasting impairments. Readmission is common, often for new infections.

The full 911 list: confusion or slurred speech, shaking chills or a very high or very low temperature, fast breathing or breathlessness, a fast heartbeat, very little urine, mottled or bluish skin, or a feeling that you might die.

Also teach: increase activity a little each day, use your physiotherapist's exercises, bring all your medications to follow-up, and tell any health care provider you see in the next year that you had sepsis.

Vaccination: one dose of a 20- or 21-valent pneumococcal conjugate vaccine is recommended for all adults aged 65 and older, and for younger adults at increased risk (National Advisory Committee on Immunization, 2024).` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: each student writes the one finding they will never again put down to "just tired" or "just dementia". Hear three or four.

For next time: Case 1 and Case 2 online, and practice questions 4.1 to 4.7.`);
  d.closing(["Angus", "College of Nurses of Ontario. (2026b)", "Freifeld", "Health Canada", "Hennessy", "Hikma", "Institute for Safe Medication Practices", "National Advisory", "Norman", "Pfizer", "Prescott, H. C., & Angus", "Prescott, H. C., Antonelli", "Provincial Infectious Diseases Advisory Committee. (2012)", "Public Health Agency of Canada. (2013)", "Royal College of Physicians. (2017)", "Singer", "Stevens", "Taplitz", "Tyrrell"]);
};
