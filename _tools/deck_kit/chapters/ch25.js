// Chapter 25. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch25_.*\.pptx$/.test(f));
exports.caps = {
  f1: "Normal anatomy of the large intestine.",
  f2: "The Bristol Stool Chart.",
  f3: "Acute appendicitis.",
  f4: "Where the inflammation is in Crohn's disease and in ulcerative colitis.",
  f5: "Diverticulosis seen during colonoscopy.",
  f7: "Inguinal hernia.",
  f8: "Colonoscopy.",
  f9: "Colostomy types by location.",
  f11: "Internal and external hemorrhoids." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f3", topics: ["Diarrhea, C. difficile and constipation", "The acute abdomen", "Inflammatory bowel disease and obstruction", "Colorectal cancer and ostomies"],
    n: `Welcome to Chapter 25. The lower gastrointestinal tract finishes digestion, absorbs nutrients, takes back most of the water and electrolytes the gut secretes, and stores and passes stool. Every disorder in this chapter is a failure of one of these jobs.

We follow Priya Nair, 34, who has Crohn's disease, and Harold Bergeron, 68, who has a new ileostomy.

Timing for two hours: bowel elimination, about 25 minutes; the acute abdomen, about 25; inflammatory bowel disease and obstruction, about 35; cancer, ostomies and anorectal disorders, about 35.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Link **diarrhea, C. difficile and constipation** to nursing care", "Compare **Crohn's disease** and **ulcerative colitis**", "Recognize the **red flags of an acute abdomen**", "Describe **colorectal cancer** warning signs and Ontario screening", "**Assess a stoma** and prevent dehydration", "Tell apart **RPN and RN** accountabilities"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things. You will also escalate with SBAR, explain how the bowel handles fluid, care safely for a client on corticosteroids, immunosuppressants or biologics, and support fair access to screening.

Going Deeper boxes are required for RN students and optional for PN students. Safety cautions inside them apply to everyone.` });
  S({ dark: true, k: "Priya Nair · Case 1, emergency department", t: "Three weeks of diarrhea after stopping her biologic", max: 21, body: [
    { vit: [["Heart rate", "108", "", "bad"], ["Blood pressure", "112/70"], ["Temperature", "37.9 °C"], ["Potassium", "3.1", "3.5–5.1", "bad"], ["Hemoglobin", "104", "120–160 g/L", "bad"], ["CRP", "86", "10 or less", "bad"]] },
    { p: "Priya, 34, has **Crohn's disease**. Four months ago she lost her job and her drug coverage, and **stopped adalimumab because she could not afford it**. Now: 6 to 8 loose stools a day, crampy right lower quadrant pain, **5 kg lost**." },
    { box: "ask", b: "Which problem would you address first? Which stool test would show that the bowel itself is inflamed?" }],
    n: `Her pain worsens after meals. She had an ileocecal resection at 28. RR 18, SpO₂ 98%. White cells 13.8, albumin 29, sodium 134, creatinine 74, normal. Fecal calprotectin 1,240 (less than 50). Stool for C. difficile is pending.

Answers (chapter questions 1 and 3): fecal calprotectin shows inflammation; irritable bowel syndrome would not raise it. First, fluid and potassium loss, shown by the heart rate and the potassium.

Until C. difficile is ruled out she stays on Contact Precautions, and loperamide is not given (chapter question 4).` });

  d.part("Bowel elimination");
  S({ k: "Introduction", t: "What is lost depends on where it is lost", split: .6, max: 20, left: [
    { table: [["Loss", "Expect in the blood work"], ["**Vomiting,** nasogastric suction", "**Low potassium,** low chloride, high bicarbonate"], ["**Small bowel:** watery diarrhea, ileostomy", "**Low sodium,** low bicarbonate, **rising creatinine**"], ["**Colon:** large-volume diarrhea", "**Low potassium**"]], w: [4.4, 5.6], less: 0 },
    { box: "key", b: "**9 to 10 L** enter the small bowel each day. About **100 mL** of water leaves in stool. A small drop in absorption sends a **large extra load to the colon**." }], right: [{ fig: "f1" }], src: "From Table 25.2 of the chapter. On fluid volumes: Becirevic (2025).",
    n: `The small bowel absorbs most of it. Only about 1 to 1.5 litres reach the colon, and the colon absorbs nearly all of that. If small-bowel absorption falls by only 10%, almost a litre of extra fluid reaches the colon. When the load is more than the colon can absorb, or the colon is inflamed or has been removed, the client has diarrhea. An ileostomy removes the colon's reserve.

The terminal ileum absorbs vitamin B12 and takes back bile salts: disease or removal can cause B12 deficiency and diarrhea.

Stool starts as liquid on the right and is formed by the sigmoid colon on the left.

Going Deeper, RN required and PN optional: diarrhea and ileostomy losses cause a non-anion-gap metabolic acidosis. A raised anion gap with abdominal pain: think of lactic acidosis from bowel ischemia or sepsis, a surgical emergency.` });
  S({ k: "25.1 Diarrhea", t: "Measure it, replace it, find the cause", split: .56, max: 20, left: [
    { steps: ["**Measure:** number, volume, **Bristol type;** weigh daily", "**Watch** heart rate, standing BP, urine, creatinine, **potassium**", "**Replace** fluid; **protect the skin**", "**Think infection first**"] },
    { box: "safety", h: "Hold loperamide and question the order", b: "New diarrhea with **fever, blood in the stool or recent antibiotics,** until C. difficile and other infections are ruled out" }], right: [{ fig: "f2" }], src: "From section 25.1 of the chapter.",
    n: `Diarrhea is three or more loose or liquid stools in 24 hours. Types 1 and 2 suggest constipation, 3 and 4 are normal, 6 and 7 suggest diarrhea. Chart any blood or mucus.

Loperamide [antidiarrheal] slows the bowel. In infectious or inflammatory colitis, toxin stays against the lining longer and can cause toxic megacolon. Also question a scheduled laxative when a client develops diarrhea.

In older adults skin turgor is unreliable, so trend the other signs. Children become dehydrated quickly. Offer oral rehydration solution, and IV fluids as prescribed. Cleanse gently after each stool and apply a barrier product.` });
  d.q("q9", { k: "Check your understanding", t: "Day 5 of clindamycin, five watery stools", why: [["C", "New diarrhea on antibiotics with a fever: **C. difficile has not been ruled out**"], ["Not A", "Slowing the bowel keeps **toxin against the lining**"], ["Not B", "A **smaller dose** carries the same danger"], ["Not D", "Send the stool **now,** not after another dose"]],
    n: `Give students 30 seconds alone, then ask for a show of hands before anyone explains.`,
    na: `Ask: what else would you start right now, before any result? Contact Precautions in a single room, soap and water, a stool sample, and fluids. The next slide shows the steps.` });
  S({ k: "25.1 Clostridioides difficile", t: "Act when the diarrhea starts, not when the result comes", max: 21, body: [
    { cards: [{ h: "Right away", c: "accent2", b: ["**Contact Precautions:** gown and gloves", "**Single room,** dedicated toilet or commode", "**Soap and water:** alcohol does not kill spores", "**Hold loperamide**"] }, { h: "Treatment", c: "accent3", b: ["Prescriber stops the causing antibiotic **if possible**", "**Oral** vancomycin or fidaxomicin", "**IV vancomycin does not treat it**", "It often **comes back:** report diarrhea"] }], dot: true },
    { box: "safety", h: "Fewer stools can be a bad sign", b: "With **more distension, more pain, a faster heart rate:** ileus or **toxic megacolon**. Notify the provider immediately." }], src: "Sources: Provincial Infectious Diseases Advisory Committee (2013), for precautions; Loo et al. (2018) and Johnson et al. (2021), for treatment.",
    n: `Vancomycin [glycopeptide antibiotic]; fidaxomicin [macrocyclic antibiotic]. Wash at a staff hand-washing sink, not the client's sink, which contaminates your hands again. No staff sink close by? Use alcohol-based hand rub, then wash at the first staff sink you reach. Keep equipment in the room and clean with a product that kills spores.

Continue Contact Precautions until the client has had no diarrhea for at least 48 hours, and stop them only in consultation with infection prevention and control.

Test only new, unexplained unformed stool. Do not retest to check for cure: the test can stay positive.

Risk: recent antibiotics, older age, a long stay, weakened immunity, a previous episode, proton pump inhibitors.

Going Deeper, RN required and PN optional: fulminant infection means hypotension, shock, ileus or megacolon. Expect high-dose oral vancomycin, rectal as well if ileus is present, IV metronidazole [nitroimidazole antibiotic] and an urgent surgical consult.

Then put the steps in order: chapter question 14.` });
  S({ k: "25.1 Constipation", t: "The bowel routine starts with the first opioid dose", max: 20, body: [
    { table: [["Agent", "Know this"], ["**senna** [stimulant laxative]", "Usual start with an opioid. Usually works overnight; cramping"], ["**polyethylene glycol 3350** [osmotic laxative]", "Added if needed. Works in 1–3 days"], ["**docusate** [stool softener]", "**Not enough alone**"], ["**magnesium hydroxide, sodium phosphate enema**", "**Avoid in kidney impairment.** Enema: also heart failure, frail older adults"]], w: [5, 7], less: 0 },
    { box: "safety", h: "Hold all laxatives and notify", b: "Signs of **bowel obstruction,** new **severe abdominal pain,** or diarrhea" },
    { box: "key", h: "Liquid stool leaking around hard stool", b: "That is **impaction**, not diarrhea. In older adults: **agitation, new confusion, urinary retention**." }], src: "From Table 25.4 of the chapter. On opioids: Crockett et al. (2019).",
    n: `The routine is scheduled and continues for as long as the opioid does. The body does not get used to this opioid effect. Psyllium [bulk-forming laxative]: a full glass of water; avoid in suspected obstruction, fluid restriction or immobile clients who drink little.

A digital rectal examination confirms impaction, only where policy and your competence allow. Watch a client with heart disease for a slow heart rate during removal. Offer fluids, fibre, movement, privacy and a regular time after meals.

Irritable bowel syndrome: repeated pain linked to passing stool, with no visible damage. Report alarm features: new symptoms after age 50, rectal bleeding, weight loss without trying, waking at night, iron-deficiency anemia, fever, or a family history of colorectal cancer or inflammatory bowel disease.

Before this slide, ask chapter question 17.` });

  d.part("The acute abdomen");
  S({ k: "25.2 Assessment", t: "Ask, look, listen, then feel", max: 21, body: [
    { steps: ["**Ask:** where, has it moved, worse with movement? **Last stool and gas?**", "**Ask:** surgery, hernias, **steroids, immunosuppressants,** possible pregnancy", "**Look:** swelling, scars. **Lying very still** suggests peritonitis", "**Listen** in all four quadrants, **before you touch**", "**Feel** lightly, painful area **last:** guarding, rigidity", "**Whole client:** vital signs, alertness, urine output"], cols: 2 },
    { box: "safety", b: "**Corticosteroids and immunosuppressants hide** pain and fever." }], src: "From Table 25.5 of the chapter.",
    n: `Cramps that come in waves suggest obstruction. No stool or gas with a swollen abdomen suggests obstruction. Bloody diarrhea suggests colitis. High-pitched, rushing sounds occur in early obstruction; no sounds in ileus, late obstruction or peritonitis.

Check rebound tenderness only within your competence and agency policy.

Activity, two minutes: in pairs, one student names the step, the other says why it comes in that order.` });
  S({ k: "25.2 Appendicitis", t: "Pain moves from the umbilicus to the right side", max: 21, body: [
    { cards: [{ h: "What you will see", c: "accent4", b: ["**Vague pain at the umbilicus,** then sharp in the **right lower quadrant**", "No appetite, nausea, vomiting **after** the pain", "Low-grade fever, high white cells", "**Older adults:** signs may be few"] }, { h: "What to do", c: "accent5", b: ["**NPO,** IV fluids", "Analgesia, antiemetics, antibiotics **as prescribed**", "**No heat, no laxatives, no enemas**"] }], dot: true },
    { box: "safety", h: "Sudden relief, then worse pain all over", b: "Suggests **perforation**. **Notify urgently.** Vital signs every 15 minutes." }], src: "From section 25.2 of the chapter. On older adults: Di Saverio et al. (2020).",
    n: `The opening is blocked, pressure builds, the blood supply is cut off and the wall can die, usually within 24 to 72 hours. High fever and a fast heart rate go with perforation.

In older adults it may show only as poor appetite, low-grade fever and mild right-sided tenderness, and perforation is more common.

Expect CBC, CRP, urinalysis, a pregnancy test for anyone who could be pregnant, and usually ultrasound first, then CT if unclear. Before contrast, check kidney function, contrast allergy and metformin.

Laparoscopic appendectomy is standard; some adults with uncomplicated disease are treated with antibiotics alone.

Before this slide, ask chapter question 18.` });
  S({ k: "25.2 Red flags", t: "When the abdomen says call now", max: 20, big: true, body: [
    { table: [["You find", "Think", "Do"], ["**Rigid abdomen,** rebound, pain with any movement", "Peritonitis, perforation", "**Notify immediately. NPO**"], ["**HR above 100 with systolic 100 or less;** new confusion; or RR 22 or more", "Sepsis or shock", "**Rapid response** per agency criteria"], ["**Lactate above 2.0** with pain far worse than the exam", "Bowel ischemia, sepsis", "**Notify urgently**"], ["**Swollen, vomiting, no gas**", "Obstruction", "**NPO,** notify"], ["**Tender, firm hernia** that will not go back", "Trapped or strangulated", "**Do not push it back.** Notify urgently"], ["**Urine below 0.5 mL/kg/h** for 2 hours or more", "Low volume, kidney injury", "Notify"]], w: [5.4, 3, 3.6], less: 0 }], src: "From Table 25.6 of the chapter.",
    n: `Peritonitis: fluid shifts out of the blood into the abdomen, so the client becomes hypovolemic without visible loss. The client lies very still. Older adults and clients on corticosteroids or immunosuppressants may have very few signs.

Expect IV fluids, prompt broad-spectrum antibiotics, analgesia, oxygen, a nasogastric tube, and surgery or drainage. For suspected sepsis, start the sepsis pathway, establish IV access, and obtain cultures and lactate as ordered. Any one of the three findings in the sepsis row is enough. The hernia row also applies when there is redness (or skin that is darker, purple or grey compared with the skin nearby) or vomiting. High-pitched or absent bowel sounds go with obstruction.

Antibiotics: confirm allergies, draw ordered cultures before the first dose without delaying it, give the first dose promptly, and watch for new diarrhea, which could be C. difficile.

Opioids: hold and notify for a POSS score of 3 or 4 (drifting off to sleep during conversation, or hard to rouse) or a respiratory rate below 10. Keep naloxone available. Ondansetron can lengthen the QT interval: check potassium and magnesium.

RN level: chapter question 19, which client first?` });

  d.part("Inflammatory bowel disease");
  S({ k: "25.3 Crohn's disease and ulcerative colitis", t: "Patchy and deep, or continuous and shallow", split: .56, max: 20, left: [
    { table: [["", "Crohn's disease", "Ulcerative colitis"], ["Where", "**Mouth to anus,** patchy", "**Colon and rectum,** continuous"], ["Depth", "**Full thickness**", "Inner lining"], ["Stool", "Often **without** blood", "**Bloody,** mucus, urgency"], ["Danger", "Narrowing, **obstruction,** fistulas", "Bleeding, **toxic megacolon**"], ["Surgery", "Often returns", "Cures the bowel disease"]], w: [1.7, 4, 4.2], less: 0 }], right: [{ fig: "f4" }], src: "From Table 25.8 of the chapter.",
    n: `Pain: right lower quadrant cramps, often after meals, in Crohn's disease; left lower quadrant cramps in ulcerative colitis. Surgery that removes the colon and rectum cures the bowel disease in ulcerative colitis.

This is not irritable bowel syndrome, which has no visible damage. Fecal calprotectin is above 50 µg/g, often far above, in active disease.

A family history is the strongest risk factor. Smoking raises the risk of Crohn's disease; frequent NSAID use can trigger flares. Also expect sore joints, inflamed eyes, skin lesions and a raised risk of blood clots.

People with low income, in rural and remote communities, and Indigenous peoples face extra barriers to specialist care (Crohn's and Colitis Canada, 2023).

Before this slide, ask chapter question 15.` });
  S({ k: "25.3 Care during a flare", t: "Fluids first, then hunt for complications", max: 21, body: [
    { steps: ["**Circulation:** stool and blood, standing BP, urine, weight, hemoglobin, potassium", "**Complications:** distension, tenderness, temperature **at least every shift**", "**Infection and clots:** Contact Precautions until C. difficile is ruled out; anticoagulant as ordered", "**Pain:** **no NSAIDs,** opioids with caution", "**Nutrition,** skin, emotional support"] },
    { box: "safety", h: "Medical emergency", b: "**Six or more bloody stools a day** with a fast heart rate, fever, anemia or raised CRP: acute severe ulcerative colitis" }], src: "From section 25.3 of the chapter. On severe colitis: Bitton et al. (2012).",
    n: `Bleeding from colitis is not, on its own, a reason to leave out anticoagulant prophylaxis: confirm with the prescriber.

Acute severe ulcerative colitis needs hospital admission. Expect IV corticosteroids, clot prevention, stool testing for C. difficile, fluids and electrolytes, and early involvement of a surgeon.

Toxic megacolon: fewer stools with more distension, tenderness, fever, a fast heart rate and low blood pressure. Notify the provider immediately and anticipate an urgent abdominal X-ray. Avoid high-dose opioids, anticholinergics and antidiarrheals in severe colitis. Correct low potassium promptly.

Going Deeper, RN required and PN optional: after about 72 hours of IV corticosteroids without response, rescue therapy is infliximab or cyclosporine [calcineurin inhibitor]. Removal of the colon follows if rescue fails.

RN level: chapter question 13.` });
  S({ k: "25.3 Medications", t: "Four rules that prevent harm", max: 21, body: [
    { table: [["Drug", "The rule"], ["**prednisone** [corticosteroid]", "**Never stop suddenly** after prolonged use. Hides fever and peritonitis"], ["**infliximab, adalimumab** [TNF inhibitor biologic]", "**Fever or active infection: hold, notify.** Tuberculosis and hepatitis B screening first. No live vaccines"], ["**methotrexate** [antimetabolite]", "**Once a week.** Daily doses by mistake have caused deaths. Not in pregnancy"], ["**IV potassium chloride** [electrolyte replacement]", "**Never by push**"]], w: [4.8, 7.2], less: 0 },
    { box: "teach", h: "Teach", b: "Take maintenance medicine **even when well**. Avoid ibuprofen and naproxen. Say you take a biologic **before any vaccine**." }], src: "From Table 25.9 and the rules in section 25.3.",
    n: `Azathioprine and methotrexate: regular complete blood count and liver enzymes. Azathioprine [antimetabolite immunosuppressant]: hold and notify for fever, sore throat or a very low white cell count. Mesalamine [5-aminosalicylate]: monitor creatinine from time to time; report worsening bloody diarrhea; not recommended for Crohn's disease. Table 25.9 also lists vedolizumab and ustekinumab, and the tablets tofacitinib and upadacitinib [Janus kinase inhibitors], which raise the risk of infections such as shingles, and of blood clots. Monitor glucose, blood pressure, mood and infection on prednisone. Watch for infusion reactions with infliximab.

Same day help: six or more bloody stools a day, fever, fast heartbeat, dizziness, or not passing urine. Emergency: severe or constant belly pain, a swollen hard belly, vomiting with no stool or gas, heavy bleeding, or fever with chills on a biologic.

Going Deeper, RN required and PN optional: a biologic can let latent tuberculosis wake up, often with few symptoms. Report night sweats, cough or weight loss too.

Then try the RN calculation, chapter question 16.` });
  S({ k: "25.4 Diverticular disease", t: "Left-sided pain and fever", split: .58, max: 20, left: [
    { ul: ["Pouches in the colon wall, **usually no symptoms**", "**Diverticulitis:** constant **left lower quadrant** pain, fever, nausea", "Mild attack: often home, clear fluids, **antibiotics used selectively**", "Complicated: NPO or clear fluids, IV antibiotics"] },
    { box: "safety", h: "Report", b: "**Fever that keeps spiking** (abscess). **Air or stool in the urine** (fistula). **Sudden pain all over, rigid abdomen:** emergency, NPO." }], right: [{ fig: "f5" }], src: "From section 25.4 of the chapter. On antibiotics: Peery et al. (2021).",
    n: `Selective use of antibiotics is for a mild attack in a client with a healthy immune system. Clients who are frail, immunocompromised or more unwell still receive them.

CT confirms it. Colonoscopy is avoided during an attack because air could perforate the colon; it is often booked 6 to 8 weeks after recovery.

Diverticular bleeding is sudden, usually painless, bright red or maroon.

Confirm penicillin allergy history before amoxicillin–clavulanate, and report watery diarrhea three or more times a day. Metronidazole: no alcohol. Acetaminophen can hide a developing abscess, so check the temperature before each dose, and add up acetaminophen from all sources, because too much damages the liver. Psyllium only after the attack has resolved.

Return to emergency for fever above 38 °C, pain getting worse, not keeping fluids down, or air or stool in the urine. High fibre comes later, slowly. Clients do not need to avoid nuts, corn, popcorn or berries with small seeds.

RN level, before this slide: chapter question 20.` });

  d.part("Obstruction and hernias");
  S({ k: "25.5 Intestinal obstruction", t: "High blockage vomits early, low blockage swells", max: 21, body: [
    { table: [["", "Small bowel", "Large bowel"], ["Pain", "**Waves** of cramps near the umbilicus", "Lower cramps, less intense"], ["Vomiting", "**Early and large,** green", "Late or absent"], ["Stool and gas", "May pass at first, then stop", "**None at all**"], ["Common causes", "**Scar tissue** from surgery, hernias", "**Cancer,** twisted bowel, impaction"]], w: [2.4, 5, 4.6], less: 0 },
    { box: "key", h: "Ileus", b: "The bowel is **open but not moving:** after surgery, sepsis, **low potassium,** opioids. Treat the cause; walk early." }], src: "From Tables 25.12 and 25.13 of the chapter.",
    n: `Low small bowel blockage: vomit may smell of stool. Sounds are high-pitched and rushing early, absent late.

Other causes: Crohn's strictures and tumours in the small bowel; diverticular narrowing in the large bowel.

The danger is what follows: fluid builds up above the blockage, moves into the bowel wall and is vomited, so the client becomes hypovolemic. Rising pressure cuts off the blood supply, then the bowel dies and perforates.

Expect electrolytes, creatinine, CBC, lactate and CT.

Volvulus is a twisted loop with sudden massive distension. Intussusception, one segment sliding into the next, is most common in young children, who may pass "currant jelly" stool.` });
  S({ k: "25.5 First treatment", t: "Nothing down, tube to empty, fluids in", max: 21, body: [
    { cards: [{ h: "Give", c: "accent5", b: ["**NPO**", "**Nasogastric tube** to suction as ordered", "**IV fluid and electrolytes** as prescribed", "**Strict intake and output**"] }, { h: "Do not give", c: "accent2", b: ["**Laxatives**", "**Enemas**", "**Metoclopramide**"] }, { h: "Drainage stops?", c: "accent3", b: ["**Check the tube first**", "Working, but client worse: **escalate**"] }], dot: true },
    { box: "safety", h: "Strangulation needs surgery, not more time", b: "Waves become **constant, severe pain. Fever, fast heart rate, guarding.** Rising white cells or lactate. **Report at once.**" }], src: "From section 25.5 of the chapter. On first treatment: ten Broek et al. (2018).",
    n: `This is for a small bowel obstruction from scar tissue with no sign of strangulation. It can be continued safely for up to about 72 hours. "Do not give" applies to a suspected mechanical obstruction. Metoclopramide [dopamine antagonist prokinetic]: question the order. Pain far worse than the examination, new rigidity or rebound tenderness and metabolic acidosis are also signs of strangulation.

The tube: X-ray for first placement, then aspirate pH and external length. Keep the blue air vent open and above the stomach. Brown drainage that smells of stool suggests a low obstruction. Mouth and nostril care.

IV potassium: high-alert, never by push, premixed bag on a pump at a rate within agency limits, confirm urine output first. With IV fluids, listen for crackles and check for edema. No oral bowel preparation unless a surgeon has reviewed the client and specifically ordered it.

Going Deeper, RN required and PN optional: contrast that reaches the colon at about 24 hours predicts the blockage will resolve without surgery. Check for iodine contrast allergy first. Aspirated contrast causes severe lung inflammation, so it is given through the nasogastric tube when the client is vomiting.

Before this slide, ask chapter question 30.` });
  S({ dark: true, k: "Priya Nair · day 4, nasogastric tube in place", t: "What changed at 20:00?", max: 21, body: [
    { table: [["", "08:00", "14:00", "20:00"], ["Pain", "Waves, 5/10", "Waves, 4/10", "**Constant, 8/10**"], ["Abdomen", "Distended, soft, no guarding", "Distended, soft", "**New guarding,** right lower"], ["Heart rate", "104", "100", "**124**"], ["Blood pressure", "110/68", "112/70", "102/64"], ["Temperature", "37.6 °C", "37.7 °C", "**38.2 °C**"], ["Lactate", "", "", "**2.6**"]], w: [2.6, 3, 3, 3.6], less: 0 },
    { box: "ask", b: "What worries you most? Give the SBAR to the surgical resident." }],
    n: `Since the first slide: on day 3 she vomited green fluid, her abdomen swelled and she passed no stool or gas for 18 hours. CT showed a stricture with a partial small bowel obstruction. C. difficile was negative. She is on IV methylprednisolone. This morning's X-ray showed contrast still in the small bowel, none in the colon: not resolved (chapter question 6, RN).

Answer (chapter question 7, RN): constant pain with new guarding suggests strangulation. Remember that steroids can hide the signs.

Points to listen for in the SBAR (chapter question 8). S: name, room, bowel obstruction, the change at 20:00. B: Crohn's disease, previous resection, on methylprednisolone. A: constant pain 8/10, guarding, vital signs, lactate; worried about strangulation. R: "Please assess her within the next 30 minutes. Should I prepare her for the operating room?"

That night she had urgent surgery: the narrowed segment of ileum was removed and the ends were joined. Five days after surgery she was walking, eating a light diet and passing gas. The social worker helped her apply for provincial drug coverage.` });
  S({ k: "25.5 Practice story · SBAR", t: "“It's not draining anymore, and she looks worse”", max: 21, big: true, body: [
    { table: [["SBAR", "What the nurses said to the surgical resident"], ["Situation", "“Mrs. D. in room 412, day 2 of a small bowel obstruction, has new guarding, more distension and a heart rate of 112.”"], ["Background", "“Two previous abdominal operations. Her drainage has almost stopped since 0300, and the tube is patent.”"], ["Assessment", "“Temperature 38.1 °C, BP 104/62, urine output 20 mL/h. I'm worried about strangulation.”"], ["Recommendation", "“Please assess her now. Would you like an urgent lactate? We are keeping her NPO.”"]], w: [2.6, 9.2], less: 0 },
    { box: "ask", b: "Less drainage could have looked like good news. What would you have done first if the tube had not been patent?" }], src: "From the Practice Story in section 25.5.",
    n: `The RPN noticed that the drainage had almost stopped, but the cramps were worse, the abdomen was rounder, and the heart rate had climbed from 88 to 112. The tube was working. The RPN got the RN, who found new guarding, and they called.

Points to listen for: less drainage is good news only if the client also looks better.

Her lactate was 3.4, and ischemic bowel was removed that morning.` });
  S({ k: "25.5 Hernias", t: "Tender and stuck: do not push it back", split: .58, max: 21, left: [
    { table: [["Hernia", "What you find"], ["**Reducible**", "Goes back when the client lies down"], ["**Incarcerated**", "Trapped, **still has a blood supply**"], ["**Strangulated**", "**Tense, tender, discoloured;** may vomit, fever. **Surgical emergency**"]], w: [3.4, 6.6], less: 0 },
    { box: "teach", h: "After repair", b: "**Pillow against the incision to cough.** Follow lifting limits. Avoid straining. **Cannot pass urine? Report.**" }], right: [{ fig: "f7" }], src: "From section 25.5 of the chapter.",
    n: `A hernia is a bulge of bowel or fat through a weak point. Inguinal hernias are the most common. Obstruction can follow incarceration. A strangulated hernia also brings a fast heart rate.

Hernias with symptoms are repaired, usually as day surgery; a hernia with few or no symptoms may be watched (HerniaSurge Group, 2018).

After repair also report fever, increasing redness or swelling, and new vomiting. Being unable to pass urine is common after groin surgery.

Before this slide, ask chapter questions 31 and 32.` });
  S({ k: "25.5 Scope in practice", t: "Decide by the client, not the task", max: 20, body: [
    { table: [["RPN may care for independently", "RN care, or RPN and RN together"], ["Established colostomy, formed output; stable inflammatory bowel disease", "**New ileostomy, rising output;** acute severe colitis"], ["Expected recovery after laparoscopic appendectomy, stable vital signs", "Small bowel obstruction **managed without surgery**"], ["Stable client: routine bowel care, scheduled pouch change", "Client on **IV potassium,** reacting to a biologic infusion, or with **fulminant C. difficile**"]], w: [6, 6], less: 0 },
    { box: "scope", h: "RPNs consult for", b: "**Distension, rigidity;** tube drainage that stops or turns brown; ileostomy **above 1.5 L a day or rising;** **dusky stoma;** HR above 100, falling BP, low urine; potassium out of range; **fever on a biologic;** six or more bloody stools a day" }], src: "From Table 25.15 and the Scope in Practice box. See also College of Nurses of Ontario (2026b).",
    n: `Consult the RN or the most responsible provider promptly. In full: new or worsening distension, rigidity or rebound tenderness; drainage that stops suddenly or turns brown and smells of stool; ileostomy output of more than 1.5 L in 24 hours or rising day over day; a stoma that is dusky, black or sinks below the skin; urine below 0.5 mL/kg/h; new fever on a biologic or immunosuppressant; six or more bloody stools a day.

Inserting a nasogastric tube, giving an enema, a digital rectal examination and irrigating a stoma are controlled acts. RNs and RPNs perform them with an order or as regulation allows, when competent and when policy supports it.

A UCP may empty a pouch and report the measured output once the nurse confirms competence (College of Nurses of Ontario, 2025): chapter question 28.` });

  d.part("Cancer and ostomies");
  S({ k: "25.6 Colorectal cancer", t: "Do not blame hemorrhoids", max: 21, body: [
    { table: [["Where", "What you may find"], ["**Right colon**", "**Iron-deficiency anemia,** fatigue, hidden blood"], ["**Left colon**", "**Change in bowel habit,** narrow stools, visible blood, obstruction"], ["**Rectum**", "Bright red bleeding, feeling of **incomplete emptying**"], ["**Advanced**", "Weight loss, no appetite, jaundice"]], w: [3, 9], less: 0 },
    { box: "safety", h: "Report for investigation", b: "**Rectal bleeding, iron-deficiency anemia, a change in bowel habit or unexplained weight loss.** Any one needs investigation, **not a screening FIT**." }], src: "From Table 25.16 and section 25.6 of the chapter.",
    n: `Most of these cancers grow slowly from polyps called adenomas. Removing a polyp stops the cancer before it starts. Early cancer usually causes no symptoms.

The stool is liquid on the right, so a tumour there blocks late.

Risk: older age; a parent, sibling or child with colorectal cancer; inherited syndromes; previous adenomas; long-standing inflammatory bowel disease in the colon. Diet, alcohol, smoking, obesity and inactivity can change.

A family history of colorectal cancer changes how the client is screened: see the next slide.` });
  S({ k: "25.6 Screening in Ontario", t: "Average risk: a home test every 2 years from 45", split: .6, max: 20, left: [
    { cards: [{ h: "Average risk", c: "accent5", b: ["**FIT every 2 years, age 45 to 74**", "No diet or medication changes"] }, { h: "Increased risk", c: "accent4", b: ["**Colonoscopy every 5 years,** from **age 40** or **10 years before** the youngest relative's diagnosis, whichever is first"] }], cols: 1, dot: true },
    { box: "key", h: "Abnormal FIT", b: "**Colonoscopy within 8 weeks.** It does not mean cancer." }], right: [{ fig: "f8" }], src: "Source: Government of Ontario (2026a).",
    n: `FIT means fecal immunochemical test. It is for people with no symptoms. The starting age changed from 50 to 45 on July 1, 2026. Each province sets its own ages. The national recommendation, made in 2016, is to screen from age 50 to 74.

Average risk: no parent, sibling or child with colon cancer, or only one, diagnosed at 60 or older; and no personal history of colon cancer, polyps that need follow-up by colonoscopy, ulcerative colitis or Crohn's disease of the colon. Increased risk: one diagnosed before 60, or two or more at any age.

Colonoscopy teaching: clear fluids, the preparation in two doses, no iron tablets, an escort home. Afterwards watch for bleeding and perforation: severe abdominal pain, distension, fever.

Before this slide, ask chapter question 33.` });
  S({ k: "25.6 Equity and cultural safety", t: "She threw the kit away", max: 22, body: [
    { cards: [{ h: "What we know", c: "accent4", b: ["First Nations people in Ontario have a **higher rate** of colorectal cancer", "**Barriers to screening** contributed", "Kits given through **community channels:** participation **rose**"] }, { h: "What nurses can do", c: "accent5", b: ["Offer screening at **every suitable visit**", "Plain language, an **interpreter** when needed", "Support **community-led** programs"] }], dot: true },
    { box: "ask", b: "A First Nations woman, 55: “The last time I was in the hospital, the staff treated me like I didn't matter.” What do you say?" }], src: "Sources: Jamal et al. (2021), for rates; Ontario Health (n.d.), for community kits.",
    n: `The community project was run by Ontario Health with the Sioux Lookout First Nations Health Authority.

Points to listen for (chapter question 34): say you are sorry it happened, ask if she would like to tell you more, and ask what would help her feel safe here. Avoid mailing another kit without listening, defending the clinic, or charting a refusal.

Cultural safety is defined by whether the client feels safe. Experiences of racism in health care shape trust (College of Nurses of Ontario, 2026a).` });
  S({ k: "25.6 After bowel resection", t: "Watch the join, the fluids and the legs", max: 21, body: [
    { steps: ["**Leak and bleeding.** A leak usually appears **several days** after surgery", "**Fluids and kidneys,** above all with a new ileostomy", "**Pain control that spares opioids**", "**Walk early,** deep breathing, clot prevention as ordered", "**Eat and drink early** as tolerated; stoma teaching, support"] },
    { box: "safety", h: "A leak: escalate immediately", b: "**Fever, fast heart rate, worsening pain,** a bowel that stops again, **new confusion,** drain output like pus or stool" }], src: "From section 25.6 of the chapter.",
    n: `Surgery is the main treatment that can cure. A low anterior resection keeps the anus, often with a temporary ileostomy to protect the join. If the sphincter is involved, the rectum and anus are removed (an abdominoperineal resection) and the colostomy is permanent.

Fluorouracil and capecitabine [antimetabolites]: high-alert, hazardous drugs: independent double-checks, safe handling and disposal. Monitor for diarrhea, mucositis, neutropenia and hand–foot syndrome; doses are held per oncology protocol. Four or more stools a day above the client's usual, or any bloody diarrhea: report the same day.

Going Deeper, RN required and PN optional: oxaliplatin causes cold-triggered nerve pain: no cold drinks or cold air for several days. Bevacizumab slows wound healing and raises the risk of bleeding, bowel perforation, high blood pressure and protein in the urine; it is held around surgery.

Staging is by CT of the chest, abdomen and pelvis: check contrast allergy and kidney function first.

Before this slide, ask chapter question 29.` });
  S({ k: "25.7 Types of ostomy", t: "The further along, the thicker the output", split: .56, max: 21, left: [
    { ul: ["**Ileostomy:** liquid to paste-like, flows **most of the time;** enzymes burn skin", "**Ascending colostomy:** liquid", "**Descending or sigmoid:** formed"] },
    { box: "teach", h: "Pouching", b: "Barrier **close to the stoma,** not touching. Empty at **one-third to one-half full**. **Change at once** if it leaks, burns or itches; do not tape over a leak." }], right: [{ fig: "f9" }], src: "From section 25.7 of the chapter.",
    n: `A transverse colostomy gives semi-formed output. An end stoma has one opening; a loop stoma is usually temporary. An internal pouch (ileoanal pouch, or J-pouch) is not a stoma: the surgeon makes a pouch from the end of the ileum and joins it to the anus, so the client passes stool through the anus.

Everyone who is going to have an ostomy, or lives with one, should have access to a nurse specialized in wound, ostomy and continence, NSWOC (Registered Nurses' Association of Ontario, 2019). The site is marked before planned surgery where the client can see it, away from folds and scars.

Measure the stoma at each change in the early weeks. Clean with warm water and dry well; avoid oily soaps and lotions.

With an ileostomy: chew well, add high-fibre foods slowly, no laxatives. Enteric-coated and extended-release tablets may pass through undissolved.` });
  S({ k: "25.7 Stoma assessment", t: "Red and moist is healthy", max: 21, body: [
    { table: [["Look at", "Expected", "Act on"], ["**Colour**", "**Beefy red** or deep pink", "**Dusky, purple, black: notify the surgeon immediately.** Pale: possible anemia"], ["**Size**", "Swollen, then shrinks over weeks", "Suddenly larger, or **sinking below skin**"], ["**Edge**", "Stitches intact", "Pulling away from the skin: report"], ["**Skin**", "Intact", "Wet, painful, red or darker than nearby skin: leaking; refit"], ["**Output**", "Colostomy: often none for a few days. Ileostomy: within 24–48 h", "**None, with cramps and vomiting. Ileostomy above 1.5 L in 24 h**"]], w: [1.8, 4.6, 5.6], less: 0 }], src: "From Table 25.18 of the chapter.",
    n: `Assess the stoma and the skin around it every shift. A little bleeding from the surface during cleaning is normal; bleeding that continues is not. Prolapse and retraction both need NSWOC assessment. No output with distension, cramps and vomiting suggests obstruction. An established ileostomy puts out about 600 to 1,200 mL in 24 hours.

Colour change is harder to see on darker skin, so also ask about pain, burning and itch, and feel for warmth and firmness. Damaged skin may look darker than the skin nearby, purple or grey.

Teach the client with an ileostomy to go to emergency if: the stoma turns dark purple or black, no output for 6 hours with cramps or vomiting, cannot keep fluids down, or feeling faint.

Before this slide, ask chapter question 35.` });
  S({ dark: true, k: "Harold Bergeron · Case 2, day 5 after rectal cancer surgery", t: "“So thirsty,” and drinking jugs of water", max: 21, body: [
    { table: [["", "Day 3", "Day 4", "Day 5"], ["Ileostomy output", "650 mL", "1,100 mL", "**1,900 mL**"], ["Urine", "1,450 mL", "950 mL", "**25 mL/h** for 4 h"], ["Weight", "84.0 kg", "83.2 kg", "**82.0 kg**"], ["Creatinine (50–110)", "86", "104", "**148**"]], w: [3.6, 2.6, 2.6, 3.2], less: 0 },
    { p: "BP 98/58 lying, **84/50 standing**. Sodium 132, potassium 3.2. He takes **metformin, ramipril and hydrochlorothiazide**." },
    { box: "ask", b: "What is happening? Is water helping him? Which medications would you question?" }],
    n: `HR 104, magnesium 0.62, bicarbonate 19, urea 12.4, glucose 11.8. The stoma is beefy red. Loperamide before meals started this morning. He drank 3,200 mL today, mostly water. He is light-headed when he stands. He also receives enoxaparin: monitor platelets, bleeding and kidney function; the dose is adjusted in kidney impairment.

Answers (chapter questions 21 to 24): prerenal acute kidney injury from ileostomy losses. The creatinine rose while urine output fell. Large amounts of plain water can make the losses greater: switch most of it to an oral rehydration drink and report the output. Question ramipril, hydrochlorothiazide and metformin with the prescriber (question 23, RN). The RPN consults the RN and notifies the surgeon now with SBAR. His heart rate above 100 with a lying systolic of 98 also fits the shock row of Table 25.6: call the rapid response team as well if your agency's criteria are met.` });
  S({ k: "25.7 High ileostomy output", t: "Less plain water, more rehydration solution", max: 21, body: [
    { stat: "1.5 L", b: "More than this in **24 hours** is high output: **report it**" },
    { cards: [{ h: "Do first", c: "accent5", b: ["**Measure** every shift, total every 24 hours", "**IV fluids** as prescribed", "**Oral rehydration solution;** limit plain water, tea, coffee, juice"] }, { h: "Then", c: "accent3", b: ["**Loperamide** before meals as prescribed", "**Review medications** with the prescriber", "Look for **C. difficile** or a laxative"] }], dot: true }], src: "Sources: Vogel et al. (2022), for high output; Alberta Health Services Nutrition Services (2025), for fluids.",
    n: `Dehydration is the leading cause of readmission after a new ileostomy. Monitor heart rate, lying and standing blood pressure, urine output, daily weight, sodium, potassium, magnesium, bicarbonate and creatinine.

Loperamide: usually 15 to 30 minutes before meals. Hold and notify for distension, no output or suspected C. difficile. ACE inhibitors, diuretics and metformin are commonly held when a client is dehydrated and creatinine is rising. Oral magnesium can itself increase output.

Going Deeper, RN required and PN optional: sodium moves into the bowel to meet low-sodium drinks, and water follows it out. Glucose and sodium together are absorbed, and water follows them in.

Teach the signs of getting dry: thirst, dry mouth, dark or little urine, dizziness on standing, cramps, feeling very tired.

Then try the calculation, chapter question 27.` });
  S({ dark: true, k: "Harold Bergeron · learning to empty the pouch", t: "“I can't even look at it”", max: 22, body: [
    { quote: "I can't even look at it. My wife won't want to come near me now.", by: "Harold, 68. He turns his head away while the nurse empties the pouch." },
    { box: "ask", h: "Role play in pairs", b: "What do you say first? Try it, then swap. What would you ask about next?" }],
    n: `Points to listen for (chapter question 25): acknowledge the feeling and invite him to say more, before teaching or reassuring. Avoid "it's temporary," "most people get used to it," or changing the subject.

Next: anxiety and depression, body image, intimacy, work, travel, and religious or cultural practices around toileting and prayer. Offer Ostomy Canada Society peer support and community NSWOC follow-up. Teach safe lifting to help prevent a hernia beside the stoma.` });
  S({ k: "25.8 Anorectal disorders", t: "Common, painful and hard to talk about", split: .6, max: 20, left: [
    { table: [["Condition", "Clue", "Care"], ["**Hemorrhoids**", "Internal: **painless** bright red blood", "Fibre, fluids, sitz baths"], ["**Fissure**", "**Tearing pain** with stool; can last hours", "Fibre, softeners, sitz baths"], ["**Abscess**", "**Constant throbbing,** worse sitting", "**Must be drained:** notify"]], w: [2.6, 4, 3.4], less: 0 },
    { box: "safety", h: "Urgent with an abscess", b: "**Weak immunity or diabetes, spreading redness or darkening, crackling skin** or signs of sepsis" }], right: [{ fig: "f11" }], src: "From section 25.8 of the chapter.",
    n: `A clot in an external hemorrhoid is a sudden, very painful bluish lump: analgesia, sitz baths, prompt referral. Do not put bleeding down to hemorrhoids when alarm features are present, no source is seen, or bleeding continues after treatment. Alarm features: weight loss, a change in bowel habit, anemia, abdominal pain, new bleeding after age 50, and a family history of colorectal cancer.

The urgent box is about possible necrotizing soft tissue infection. Each of these in a client with an anorectal abscess calls for urgent assessment. Antibiotics alone do not cure an abscess. A fissure off to the side, one of several, or not healing: report it.

Nitroglycerin rectal ointment [nitrate vasodilator]: headache is common, check blood pressure, never with sildenafil or similar drugs, apply with a glove or finger cot. Topical diltiazem has fewer side effects. Neither ointment is marketed ready-made in Canada, so a pharmacy compounds it: check the strength on the label.

After surgery: heavy bleeding, fever or chills, severe pain not controlled, or unable to pass urine: call the surgeon or go to emergency. Ask matter-of-fact questions and give privacy.

Then try chapter question 36, RN level.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: in pairs, one student says "the drainage has slowed down"; the other names three things to check before calling it good news.

For next time: Case 1 and Case 2 online, and the practice questions for sections 25.1 to 25.8.`);
  d.closing(["Alberta Health", "Becirevic", "Bitton", "College of Nurses of Ontario. (2026b)", "College of Nurses of Ontario. (2025)", "College of Nurses of Ontario. (2026a)", "Crockett", "Crohn's and Colitis Canada. (2023)", "Di Saverio", "Government of Ontario. (2026a)", "HerniaSurge", "Jamal", "Johnson", "Loo", "Ontario Health", "Peery", "Provincial Infectious", "Registered Nurses", "ten Broek", "Vogel"]);
};
