// Chapter 34. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch34_.*\.pptx$/.test(f));
exports.caps = {
  f2: "Normal joint, osteoarthritis and rheumatoid arthritis.",
  f4: "Heberden nodes in hand osteoarthritis.",
  f5: "Total knee replacement.",
  f6: "Synovial inflammation in a finger joint.",
  f7: "Rheumatoid arthritis in the hand.",
  f9: "Lumbar spine in ankylosing spondylitis.",
  f10: "Severe psoriatic arthritis of the feet.",
  f11: "Acute gout at the base of the big toe.",
  f12: "Chronic tophaceous gout of both feet.",
  f13: "Erythema migrans on the upper arm.",
  f14: "Signs and symptoms of lupus.",
  f15: "Raynaud phenomenon.",
  f16: "Hands in systemic sclerosis.",
  f17: "Gottron papules in dermatomyositis." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f6", topics: ["Osteoarthritis and rheumatoid arthritis", "Spondyloarthritis and gout", "The hot joint: septic arthritis, and Lyme arthritis", "Lupus, systemic sclerosis, myositis and giant cell arteritis"],
    n: `Welcome to Chapter 34. It covers arthritis, which is inflammation or degeneration of a joint, and connective tissue disorders, which are systemic autoimmune diseases that target collagen-rich tissues such as skin, blood vessels, muscle and the linings of organs.

The picture shows a finger joint in rheumatoid arthritis: thickened, inflamed synovium around the joint, and damaged cartilage.

We follow Darlene M., 52, who has a hot knee, and Robert T., 68, who has a painful big toe.

Timing for two hours: osteoarthritis and rheumatoid arthritis, about 40 minutes; spondyloarthritis and gout, about 25; the hot joint, about 25; the connective tissue disorders and widespread aching, about 30.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Tell **osteoarthritis from rheumatoid arthritis,** at the joint and in the lab", "Say what makes a **hot joint an emergency**", "Give **DMARDs, biologics, steroids and allopurinol** safely", "Set priorities in **lupus, scleroderma, myositis and giant cell arteritis**", "**Report with SBAR,** know when to consult, assign safely", "Give **culturally safe,** equity-informed teaching"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things. DMARD stands for disease-modifying antirheumatic drug.

Going Deeper content is required for RN students and optional for PN students.` });
  S({ dark: true, k: "Darlene M. · Case 1, Friday afternoon", t: "“The same as always,” except for the knee", max: 21, body: [
    { cards: [{ h: "What she tells you", c: "accent2", b: ["**Two days** of growing pain in the right knee; cannot bear weight; **chills last night**", "Hands stiff for about an hour each morning, “**the same as always**”"] }, { h: "What you find", c: "accent5", b: ["Knee **hot, red, large effusion;** cries out with slight movement", "**T 37.9 °C. Heart rate 112. BP 104/62** (usual about 128/76). RR 22"] }], dot: true },
    { box: "ask", b: "Is this a flare of her arthritis? Her temperature is only 37.9 °C. Does that reassure you?" }],
    n: `Darlene is 52, a First Nations woman who lives about three hours by road from the regional hospital. She was diagnosed with seropositive rheumatoid arthritis eight months ago and also has type 2 diabetes. She takes methotrexate [conventional synthetic DMARD] 20 mg once a week on Fridays, folic acid [B vitamin] 1 mg daily, hydroxychloroquine [antimalarial DMARD] 300 mg daily and prednisone [corticosteroid] 7.5 mg daily, which is being tapered. She has not yet taken this week's methotrexate. SpO₂ is 96% on room air and her glucose is 13.8 mmol/L.

Answers (chapter questions 1 and 2; 2 is RN): one large joint that is much hotter and more painful than the rest, with a fast heart rate, is the red flag for septic arthritis. Prednisone may be blunting a fever, so serious infection is possible despite a mild rise.` });
  S({ k: "Introduction", t: "Two different paths to joint damage", max: 21, body: [
    { fig: "f2" },
    { cards: [{ h: "Degenerative: osteoarthritis", c: "accent4", b: ["Starts in the **cartilage and bone.** Inflammation is **mild**"] }, { h: "Inflammatory: rheumatoid, gout, infection, lupus", c: "accent2", b: ["Starts in the **synovium or immune system.** Inflammation **destroys** cartilage and bone"] }], dot: false }], src: "From the introduction to the chapter.",
    n: `In the picture, the osteoarthritis joint has thin, uneven cartilage. The rheumatoid joint has a thick, inflamed lining. The inflammatory path also includes spondyloarthritis.

Cartilage has no blood vessels or nerves. Synovial fluid, pumped in and out as the joint moves, feeds it. That is one reason exercise is a core treatment for osteoarthritis.

Autoimmunity develops when tolerance of the body's own tissues fails. Immune cells release cytokines such as tumour necrosis factor (TNF), interleukin-1 and interleukin-6. These cause fever and fatigue and tell the liver to make C-reactive protein (CRP). Biologic drugs work by blocking these cytokines.

Normal synovial fluid is clear and thick, with typically fewer than 0.2 × 10⁹/L white cells. Reference ranges differ slightly between laboratories: use the range on your own facility's report.` });

  d.part("Osteoarthritis");
  S({ k: "34.1 Osteoarthritis", t: "Worse with use, better with rest", split: .58, max: 21, left: [
    { ul: ["**Pain with use,** eases with rest", "**Brief** morning stiffness, usually **under 30 minutes**", "**Crepitus;** hard, bony swelling; less movement", "**No fever, no weight loss, no raised CRP.** If present, look for another cause"] },
    { box: "key", b: "**X-ray severity often does not match pain.** Plan care around **function**." }], right: [{ fig: "f4" }], src: "From section 34.1 of the chapter.",
    n: `In the picture, the joints nearest the fingertips are enlarged by bone: Heberden nodes. The same change at the middle joints is called Bouchard nodes.

Osteoarthritis is the most common type of arthritis. It is a failed repair process: cartilage is lost, the bone underneath thickens and grows spurs, and the synovium becomes mildly inflamed.

Risk rises with age, female sex, family history, excess body weight, previous joint injury, work with kneeling or heavy lifting, and inactivity.

Ask which joints hurt, whether pain came suddenly or gradually, how long stiffness lasts, and what has been tried, including over-the-counter products. Sudden pain in one joint suggests crystals or infection.

Before this slide, ask chapter question 13.` });
  S({ k: "34.1 Treatment", t: "Moving the joint feeds the cartilage", max: 21, body: [
    { cards: [{ h: "Core: for everyone", c: "accent5", b: ["**Education** and **structured exercise**", "**Weight management** for knee osteoarthritis"] }, { h: "Add", c: "accent3", b: ["**Topical NSAID** for the knee: little reaches the blood", "**Cane** in the hand **opposite** the sore joint"] }, { h: "Not recommended", c: "accent2", b: ["**Acetaminophen, opioids:** small benefit compared with the harm", "**Oral NSAIDs** with **heart disease or frailty**"] }], dot: true },
    { box: "safety", b: "**A joint that is suddenly hot, red and swollen,** especially with fever: **notify urgently**." }], src: "Sources: Bannuru et al. (2019); HealthLink BC (2023), for the cane.",
    n: `The recommendations come from the Osteoarthritis Research Society International guideline. Oral NSAIDs are an option for people without significant other illnesses. The guideline did not recommend them for people with cardiovascular disease or frailty.

Other medications: diclofenac gel [topical NSAID], not on broken skin and not with an oral NSAID unless the prescriber has reviewed it. Triamcinolone [corticosteroid] into the joint: check glucose for 1 to 3 days in clients with diabetes, and watch the site for infection. Duloxetine [SNRI antidepressant]: watch blood pressure, mood and suicidal thoughts, and taper it. Acetaminophen [non-opioid analgesic and antipyretic], if taken: count the total daily dose from all sources.

Joint replacement is offered when pain and loss of function continue.

Older adults: encourage topical options, activity and assistive devices, review the full medication list at each visit, and screen for falls and mood.

Before this slide, ask chapter question 12.` });
  S({ k: "34.1 Clinical safety", t: "NSAIDs, ACE inhibitors and diuretics: a kidney trap", max: 21, body: [
    { cards: [{ h: "ACE inhibitor or ARB", c: "accent3", b: ["**Lowers the pressure** in the glomerulus"] }, { h: "Diuretic", c: "accent4", b: ["**Lowers** blood volume"] }, { h: "NSAID", c: "accent2", b: ["Blocks the **prostaglandins** that protect kidney blood flow"] }], dot: false },
    { box: "safety", h: "Before a scheduled NSAID", b: ["Look for **ramipril, losartan, hydrochlorothiazide**", "Check the **latest creatinine.** Ask about **vomiting or poor intake**", "**Hold and report:** rising creatinine, falling urine output, **black stools,** vomiting blood"], dot: true }], src: "From the Clinical Safety box and Table 34.4 in section 34.1.",
    n: `When all three are combined, filtration can collapse and acute kidney injury follows.

Classes: ramipril [ACE inhibitor], losartan [angiotensin II receptor blocker], hydrochlorothiazide [thiazide diuretic].

Naproxen [NSAID] and celecoxib [COX-2 selective NSAID] are avoided in chronic kidney disease, heart failure and active ulcer. In pregnancy they are avoided from about 20 weeks unless the health care provider advises it, and never used from 28 weeks (Health Canada, 2021). Naproxen is also avoided with anticoagulants. Monitor creatinine, blood pressure, edema and stool colour.

Teaching: "Check with your pharmacist before taking anti-inflammatory pills, especially if you take blood pressure pills or water pills or have kidney or stomach problems."` });
  S({ k: "34.1 After joint replacement", t: "Often home within a day or two: teach early", split: .6, max: 20, left: [
    { ul: ["**Clot prevention** on time; ankle pumps; **walk early**", "**Neurovascular checks** against the other limb", "**Analgesia before physiotherapy**", "**Hip precautions** as the surgeon orders; screen older adults for **delirium**"] },
    { box: "safety", h: "Call the most responsible provider immediately", b: "**Calf pain or swelling on one side. Sudden chest pain or breathlessness. New confusion. Cold, pale, numb limb.** Unstable: **rapid response**." }], right: [{ fig: "f5" }], src: "From section 34.1 of the chapter.",
    n: `In the picture, a metal piece caps the end of the femur, and a tray with a plastic insert sits on the tibia.

Clients often go home within a day or two. Teach them to continue the prescribed clot prevention after discharge, and to report fever, increasing pain, or drainage from the incision.

Usual hip precautions after a posterior approach: no bending past 90 degrees, no crossing the legs, no turning the leg inward. Sudden severe hip pain with a shortened, rotated leg suggests dislocation: notify the surgeon immediately. Chapter 33, section 33.6 has more.

Unstable means falling SpO₂, a systolic pressure below 90 mmHg, or a change in level of consciousness.

Before this slide, ask chapter question 14 (RN): four clients on day 2 after knee replacement. Whom do you assess first?` });

  d.part("Rheumatoid arthritis");
  S({ k: "34.2 Rheumatoid arthritis", t: "The immune system attacks the joint lining", split: .56, max: 21, left: [
    { ul: ["**Both sides,** small joints: knuckles, middle finger joints, wrists, feet", "Inflamed lining becomes **pannus,** which **digests cartilage;** erosions can appear **within months**", "**Whole body:** fatigue, weight loss, anemia, lungs, eyes, heart"] },
    { box: "key", b: "The **first months** are when treatment works best. **Smoking** is the strongest risk factor you can change." }], right: [{ fig: "f7" }], src: "From section 34.2 of the chapter.",
    n: `In the picture, red marks the inflamed joints: wrist, knuckles and middle finger joints. Long-standing disease bends the fingers toward the little-finger side, called ulnar deviation. This degree of deformity is less common with modern treatment.

Cardiovascular disease is the leading cause of excess death in rheumatoid arthritis. Other complications are serious infection, osteoporosis, lymphoma and depression.

Tests: rheumatoid factor and anti-CCP antibodies are positive in many clients. A positive rheumatoid factor alone does not make the diagnosis; anti-CCP is highly specific and supports urgent rheumatology referral. CRP and ESR rise with active disease; a sudden rise with fever suggests infection.

Going Deeper, RN required and PN optional: a positive anti-CCP in early inflammatory arthritis predicts erosive disease and supports starting a DMARD promptly.` });
  S({ k: "34.1 and 34.2 Compared", t: "Osteoarthritis or rheumatoid arthritis?", max: 21, body: [
    { table: [["", "Osteoarthritis", "Rheumatoid arthritis"], ["**Morning stiffness**", "Usually **under 30 minutes**", "**An hour or more**"], ["**Swelling**", "**Hard,** bony", "**Warm, soft, “boggy”**"], ["**Finger joints**", "Includes the joints **nearest the fingertips**", "Fingertip joints **usually spared**"], ["**Pain**", "**Worse with use**", "Stiffness clears **once moving**"], ["**CRP**", "**Usually normal**", "**Raised** with active disease"], ["**Whole-body signs**", "**None**", "**Fatigue, weight loss, low fever**"]], w: [3, 4.4, 4.8], less: 0 }], src: "From sections 34.1 and 34.2 of the chapter.",
    n: `Inflammatory fluid builds up overnight, which is why stiffness lasts longer in rheumatoid arthritis.

Practice in pairs: one student describes a client's hands and mornings; the other says which path fits and names two cues.

A client on tocilizumab [IL-6 receptor inhibitor] can have a normal CRP even during infection. More on this in two slides.` });
  S({ k: "34.2 When to escalate", t: "The medicine can hide the infection", max: 20, big: true, body: [
    { box: "safety", h: "Notify urgently and assess for sepsis", b: "**Fever, rigors, or one joint much hotter than the rest** in a client on DMARDs, biologics or prednisone. **Steroids blunt fever.**" },
    { box: "life", h: "Neck pain with tingling or weakness in an arm or leg", b: "**Immobilize the neck. Notify the most responsible provider immediately.** The first neck vertebra can slip on the second." },
    { box: "meds", h: "On methotrexate: hold the next dose and report", b: "**Mouth ulcers, bruising, bleeding, sore throat, new cough or shortness of breath.**" },
    { box: "key", h: "Same-day eye assessment", b: "**Sudden painful red eye** or a change in vision." }], src: "From section 34.2 of the chapter.",
    n: `The methotrexate signs suggest bone marrow toxicity or lung inflammation, called pneumonitis. The painful red eye may be scleritis.

Anesthesia teams need to know about neck involvement before intubation.

Report a new hot joint, a mild temperature rise or a rising heart rate promptly in anyone taking corticosteroids, DMARDs or biologics.` });
  S({ k: "34.2 Medications", t: "What to check, and when to hold", max: 19, big: true, body: [
    { table: [["Medication", "Watch", "Hold and report"], ["**methotrexate** [conventional synthetic DMARD]", "**CBC, ALT, creatinine;** breathing", "**Active infection, fever, mouth ulcers,** low WBC or platelets, rising ALT, falling eGFR, **new cough or breathlessness**"], ["**hydroxychloroquine** [antimalarial DMARD]", "**Eye exam** at the start; yearly after 5 years", "**New visual changes**"], ["**adalimumab, etanercept** [TNF inhibitor biologic]; **tocilizumab** [IL-6 receptor inhibitor]", "**TB screen before the first dose.** **No live vaccines**", "**Active infection, fever**"], ["**prednisone** [corticosteroid]", "**Glucose, BP,** mood, bones", "**Never stop abruptly**"]], w: [4.6, 3.8, 4.2], less: 0 },
    { box: "safety", b: "**Tocilizumab can keep CRP normal** and suppress fever **even during infection**. Assess the **client, not only the number**." }], src: "From Table 34.6 and section 34.2. Eye screening: Marmor et al. (2016).",
    n: `Conventional DMARDs start at diagnosis; expect improvement over 6 to 12 weeks. Short-term prednisone can bridge symptoms. Biologics are added if the target, remission or low disease activity, is not reached (Hazlewood et al., 2022).

Hydroxychloroquine: at or below 5.0 mg/kg of real body weight a day; the risk to the eyes rises with kidney disease and tamoxifen [selective estrogen receptor modulator]. Leflunomide [conventional synthetic DMARD]: teratogenic with a very long half-life, so a washout is needed before conception; watch ALT, CBC and blood pressure; report rising ALT or infection. Tofacitinib [Janus kinase inhibitor]: watch CBC, lipids and ALT, clot and cardiovascular risk, and shingles; report infection or signs of a clot. Tocilizumab: also ALT and lipids. Planned surgery is another reason a biologic may be held, per the prescriber.

Prednisone for 3 to 4 weeks or more, above about 4 to 6 mg daily: the adrenal glands may not make enough cortisol. Doses must not be missed, and stress doses may be needed in serious illness or surgery (Beuschlein et al., 2024). Notify the most responsible provider right away if the client cannot take prednisone by mouth. Low BP with vomiting, severe fatigue or new confusion suggests adrenal crisis, an emergency.

Sulfasalazine [conventional synthetic DMARD]: CBC and ALT every 2 weeks for the first 3 months; not for clients allergic to sulfonamides or salicylates. Adalimumab can reactivate hepatitis B.

Prednisone for more than 3 months in the past year at more than 5 mg daily calls for a bone health assessment (Morin et al., 2023). Recombinant zoster vaccine [recombinant subunit vaccine] is strongly recommended for adults 18 and older who are or will be immunocompromised (National Advisory Committee on Immunization, 2025).

Before this slide, ask chapter question 16 (RN).` });
  d.q("q6", { k: "Check your understanding", t: "An order for Darlene", why: [["C", "A **daily order for a weekly drug** is unclear and inappropriate: **do not give it; call the prescriber; report the near miss**"], ["Not A", "A signature and a pharmacy check **do not make it safe**"], ["Not B", "A nurse **does not change an order** on their own; it also ignores her **possible infection**"], ["Not D", "Giving it first **repeats the risk** the order created"]],
    n: `Give students 30 seconds alone, then a show of hands.`,
    na: `The prescriber can also decide whether to hold this week's dose while infection is being ruled out. The error was caught before it reached Darlene, so it is a near miss and is reported through the organization's reporting system.` });
  S({ k: "34.2 Clinical safety", t: "Methotrexate is once a week", max: 21, body: [
    { box: "safety", b: "Daily dosing errors have caused **deaths**. If a client has been taking it daily: **immediate medical attention**." },
    { cards: [{ h: "You", c: "accent3", b: ["**Confirm the dose day** with the client and the record", "The order should **name the day,** but not Monday: it can be misread as “morning”", "Tablets are **2.5 mg or 10 mg: read the strength** every time"] }, { h: "The client", c: "accent5", b: ["**Same day each week;** on the calendar", "Blood tests; **little alcohol; reliable birth control**", "**Ask before any new medicine,** including antibiotics"] }], dot: true }], src: "Sources: Eugia Pharma Inc. (2026); Health Canada (2026); Institute for Safe Medication Practices Canada (2015).",
    n: `The weekly dose for rheumatoid arthritis is not ordinarily more than 20 mg, taken together on the one day. That is 8 tablets of 2.5 mg but only 2 tablets of 10 mg. Eight of the 10 mg tablets would be 80 mg, four times the dose. Work out the number of tablets from the strength on the label; never assume it. Methotrexate is a hazardous drug: wear gloves and follow the facility handling policy.

An order that is unclear or inappropriate must be followed up with the prescriber (College of Nurses of Ontario, 2026b).

Folic acid reduces mouth ulcers and nausea. Avoid trimethoprim-sulfamethoxazole [sulfonamide antibiotic combination], which raises methotrexate toxicity. Methotrexate can harm a developing baby.

Teach the client to call the same day for fever, chills, a sore throat, mouth sores, unusual bruising or bleeding, a new cough or shortness of breath, and to skip the next dose until they have spoken with their team.

Before this slide, ask chapter questions 15 and 20.` });
  S({ k: "34.2 Canadian context", t: "Three times as common, and less often seen", max: 21, body: [
    { stat: "About 3 times", b: "as common: rheumatoid arthritis among **First Nations residents of Alberta,** compared with other residents. Yet they were **less likely to see a specialist** for arthritis." },
    { cards: [{ h: "Why", c: "accent2", b: ["**Colonialism, distance and system design,** not individual choices"] }, { h: "What you can do", c: "accent5", b: ["Ask **how they want information** and **who to involve**", "Ask **openly** about traditional medicines", "Arrange **blood tests close to home;** help with **drug coverage**"] }], dot: true }], src: "Source for the figures: Barnabe et al. (2017). Other points from section 34.2.",
    n: `The figure is for rheumatoid arthritis. Ankylosing spondylitis and psoriatic disease were also more common among First Nations residents.

Drug coverage includes Non-Insured Health Benefits for eligible First Nations and Inuit clients. Teach every client to recognize flares and drug toxicity and whom to call. The College of Nurses of Ontario (2026a) expects culturally safe care through cultural humility.

Before this slide, ask chapter question 11: Darlene drinks a tea prepared by an Elder. The best reply thanks her and offers to have the pharmacist check the tea with her medicines.` });

  d.part("Spine and gout");
  S({ k: "34.3 Spondyloarthritis", t: "Back pain that gets better with exercise", split: .6, max: 20, left: [
    { ul: ["**Inflammatory back pain:** starts gradually **before 45,** lasts **over 3 months,** wakes the client late in the night, eases with **movement, not rest**", "**Psoriatic arthritis:** a whole finger or toe swollen **like a sausage;** pitted nails", "**Reactive arthritis:** **1 to 4 weeks** after a bowel or genitourinary infection"] },
    { box: "safety", b: "**Painful red eye,** light sensitivity, blurred vision: **same-day eye assessment**." }], right: [{ fig: "f10" }], src: "From section 34.3 of the chapter.",
    n: `In the picture, several toes are swollen and misshapen and the nails are thick and crumbling.

This family of diseases inflames the places where tendons and ligaments attach to bone. Rheumatoid factor is negative. The gene HLA-B27 raises risk but does not confirm disease.

The painful red eye is anterior uveitis.

Treatment for the spine: education, regular exercise and an NSAID first. TNF inhibitors or IL-17 inhibitors, such as secukinumab [IL-17 inhibitor], follow when disease stays active despite at least two NSAIDs. Long-term systemic glucocorticoids should not be used for axial disease (Ramiro et al., 2023). Secukinumab: hold and report active infection or new or worsening diarrhea.

Reactive arthritis: test for chlamydia and gonorrhea, give confidential sexual health teaching; partners are treated too.` });
  S({ k: "34.3 Ankylosing spondylitis", t: "A fused spine breaks easily", split: .62, max: 21, left: [
    { box: "safety", h: "New neck or back pain after even a minor fall", b: ["Treat it as a **possible fracture**", "**Immobilize the spine** in the client's **usual, often flexed, posture**", "**Neurological check.** Notify the most responsible provider **immediately**"], dot: true },
    { box: "key", b: "**Never force the neck or back into a neutral position**." },
    { p: "**Call immediately:** saddle numbness, urinary retention, leg weakness." }], right: [{ fig: "f9" }], src: "From section 34.3 of the chapter.",
    n: `In the X-ray, thin bony bridges join the vertebrae along their front edges, so the spine moves as one piece. This is often called a bamboo spine. Chest expansion is reduced too.

A fused spine behaves like a long, brittle bone. The break is often where the neck meets the chest, and it can injure the cord. The client may say it is "my usual back pain". Use extra pillows or a wedge to hold the usual position.

Saddle numbness, retention or leg weakness suggests spinal cord or cauda equina compression.

Teaching: exercise every day, with stretches that straighten the back and deep breathing. Stopping smoking helps slow the stiffening. Get emergency care for new neck or back pain after a fall or bump, or for numbness or weakness in the arms or legs.

Before this slide, ask chapter question 17.` });
  S({ k: "34.4 Gout", t: "Even a bedsheet is too heavy", split: .6, max: 21, left: [
    { ul: ["**Sudden, severe pain,** often at night, peaking **within 24 hours**", "One joint **red, hot, swollen:** most often the **base of the big toe**", "**Tophi:** chalky lumps after years of high urate"] },
    { box: "key", b: "Crystals form in **cooler joints** when **urate stays high,** most often because the **kidneys clear too little**." },
    { box: "safety", b: "**Hot joint with fever:** infection must be **ruled out**." }], right: [{ fig: "f11" }], src: "From section 34.4 of the chapter.",
    n: `In the picture, the arrow points to the red, swollen joint at the base of the big toe. Gout at this joint is called podagra.

Triggers: a sudden rise or fall in urate, dehydration, alcohol, a large meal, surgery or acute illness. Hydrochlorothiazide, furosemide [loop diuretic], low-dose ASA [antiplatelet] and cyclosporine [calcineurin inhibitor] reduce urate excretion.

On darker skin, redness may be hard to see: feel for warmth and swelling, and compare with the other side.

Joint fluid shows needle-shaped, negatively birefringent crystals. Gram stain and culture are always sent, because crystals and infection can coexist. Serum urate may be normal during a flare.

Gout is often seen as self-inflicted, and embarrassment can keep people from care (Liddle et al., 2015). Genes and kidney function play a large part.

Calcium pyrophosphate disease, or pseudogout, causes similar attacks, usually in the knee or wrist of older adults.` });
  S({ dark: true, k: "Robert T. · Case 2, the morning after a party", t: "“I almost didn't come in”", max: 21, body: [
    { cards: [{ h: "His story", c: "accent2", b: ["Woke at **03:00** with severe pain in the **left big toe**", "Hypertension, type 2 diabetes, **stage 3b kidney disease**", "Takes **hydrochlorothiazide,** amlodipine, linagliptin"] }, { h: "His results", c: "accent3", b: ["Urate **512** µmol/L (120–420)", "Creatinine **156** µmol/L; eGFR **38**", "Fluid: **needle-shaped crystals,** Gram stain negative, **culture pending**"] }], dot: true },
    { box: "ask", b: "The prescriber orders naproxen 500 mg twice daily. What do you do? What do you say about his shame?" }],
    n: `Robert is 68, a retired truck driver. He had several beers and a large seafood dinner. T 37.6 °C, heart rate 92, BP 148/86, CRP 64.

His words: "My buddies say this is what I get for drinking and eating too much. I almost didn't come in."

Answers (chapter questions 21 to 23; 22 and 23 are RN): acknowledge how hard that is to hear, and say that gout has many causes, including how the kidneys clear uric acid, and is very treatable. The crystals confirm gout and the negative Gram stain makes infection less likely, but the culture is still needed. Hold the naproxen and ask the prescriber about another option, because of his eGFR of 38 and his diuretic. A short course of prednisone or adjusted low-dose colchicine is often safer here.

Classes: amlodipine [dihydropyridine calcium channel blocker], linagliptin [DPP-4 inhibitor].` });
  S({ k: "34.4 Treating gout", t: "End the flare, then prevent the next one", max: 19, big: true, body: [
    { cards: [{ h: "Goal 1: end the flare", c: "accent2", b: ["Start **early:** low-dose **colchicine,** an **NSAID** or a **corticosteroid,** chosen by kidney function and other illnesses", "Ice, rest, elevation, **bed cradle**"] }, { h: "Goal 2: lower the urate", c: "accent5", b: ["**Allopurinol,** low and slow, to **below about 360 µmol/L**", "**Keep taking it during a flare**", "**Flare prevention** for at least 3 to 6 months"] }], dot: true },
    { box: "safety", h: "Stop allopurinol and report immediately", b: "**New rash, fever or mouth sores:** the reaction can be **life-threatening**." },
    { box: "meds", h: "Hold colchicine and report", b: "**Diarrhea or vomiting.** Dangerous with some drugs, **such as clarithromycin;** overdose **can be fatal**." }], src: "Sources: FitzGerald et al. (2020); JAMP Pharma Corporation (2024); Odan Laboratories Ltd. (2016).",
    n: `Colchicine [antigout anti-inflammatory] works best in the first hours. Low dose means 1.2 mg at the first sign, then 0.6 mg one hour later, not repeated for at least 3 days; it is unsafe to keep taking doses until diarrhea starts. Use a lower dose in kidney and liver disease. Clarithromycin [macrolide antibiotic] is one of the strong CYP3A4 or P-glycoprotein inhibitors that are dangerous with colchicine.

Allopurinol [xanthine oxidase inhibitor] is the preferred first drug, even in moderate to severe kidney disease. It starts at 100 mg daily or less, lower in kidney disease. Long-term therapy is for clients with tophi, X-ray damage, or two or more flares a year. It is also considered after a first flare with kidney disease of stage 3 or higher, a serum urate above about 535 µmol/L or kidney stones. High urate without symptoms is not treated. Test for HLA-B*58:01 first in people of Han Chinese, Korean, Thai or other Southeast Asian ancestry and in Black people. There is a dangerous interaction with azathioprine [antimetabolite immunosuppressant].

Febuxostat [xanthine oxidase inhibitor] is the second choice, when allopurinol does not work well enough, is not tolerated or is not suitable. It is not recommended with ischemic heart disease or heart failure, because the risk of cardiovascular death is higher (Health Canada, 2019). Never with azathioprine.

Early flares mean the crystals are dissolving, not that the drug is failing. Teach plenty of water, and less beer, spirits and sweet drinks. Flank pain with blood in the urine: possible urate stone.

Before this slide, ask chapter questions 19 (RN), 24 and 26. Then try question 25 (RN): Robert's urate at six weeks is 398.` });

  d.part("The hot joint");
  S({ k: "34.5 Septic arthritis", t: "Permanent damage can start within 24 to 48 hours", max: 21, body: [
    { cards: [{ h: "What you see", c: "accent2", b: ["**One joint** suddenly painful, swollen, warm, red; **most often the knee**", "**Severe pain on slight movement**", "**More than half** have a fever; **many do not**"] }, { h: "Who is at risk", c: "accent4", b: ["**Over 80,** diabetes, **rheumatoid arthritis**", "**Immunosuppressants;** prosthetic joint; recent surgery or **injection**", "Skin infection; injection drug use"] }], dot: true },
    { box: "safety", h: "Signs of sepsis: rapid response or most responsible provider, immediately, by facility criteria", b: "**RR 22 or more. Systolic 100 or less. New confusion. Heart rate over 100. Lactate over 2.0.**" }], src: "Sources: Earwood et al. (2021); Singer et al. (2016), for sepsis criteria.",
    n: `The damage occurs if appropriate antibiotics are not started within 24 to 48 hours of onset. Staphylococcus aureus is the most common cause. Bacteria arrive through the blood or by direct entry.

Older adults and clients taking corticosteroids or biologics may have little or no fever.

On darker skin, redness may not show: look for warmth, swelling, tight skin and pain on movement, and compare with the other side.

Any suddenly hot, swollen joint with fever or inability to move it: notify the most responsible provider urgently. Fever or wound drainage at a prosthetic joint: notify the surgeon promptly.

Singer and colleagues are the source for the respiratory rate, systolic pressure, confusion and lactate criteria; the chapter adds the heart rate.

Gonococcal infection occurs in sexually active adults, often with pain that moves from joint to joint and small skin pustules.` });
  S({ k: "34.5 What to do first", t: "Joint fluid before antibiotics, when possible", max: 21, body: [
    { steps: ["**Notify urgently** with SBAR; full vital signs", "**Joint aspiration:** cell count, **Gram stain, culture,** crystals", "**Two sets of blood cultures**", "**Antibiotics** straight after; do not wait for the culture", "**Drain the joint:** needle or surgical washout", "Brief splint, then **early movement**"], cols: 2 },
    { box: "safety", b: "In sepsis, **cultures must not delay antibiotics. IV access, lactate, fluids as ordered.**" }], src: "Source: Earwood et al. (2021). Nursing steps from section 34.5.",
    n: `Synovial white cells are usually above 50 × 10⁹/L, mostly neutrophils.

Gram-positive cocci: vancomycin [glycopeptide antibiotic] plus a cephalosporin, narrowed when cultures return. Gonococcal infection: IV ceftriaxone [third-generation cephalosporin], with partner testing and treatment. Before cefazolin [first-generation cephalosporin], confirm any penicillin or cephalosporin allergy; hold and report rash, wheeze or swelling after a dose. Vancomycin: infuse over the ordered time and watch creatinine and levels; report rising creatinine, or flushing with rapid infusion. Ceftriaxone: report rash or severe diarrhea.

Prescribers usually hold methotrexate and biologics during active infection.

Hydromorphone [opioid agonist] is high-alert: regular strength is 1 mg/mL or 2 mg/mL, and high-potency products, 10 mg/mL and stronger, are only for opioid-tolerant clients. Confusing them can cause overdose and death. Give IV doses very slowly, and hold for increasing sedation or slowed breathing.

Teach the client to finish the antibiotics and to report signs that infection is returning.

Before this slide, ask chapter question 32. Then try question 28 (RN), a hydromorphone volume.` });
  S({ dark: true, k: "Darlene M. · first results and new orders", t: "What do you do first?", max: 20, big: true, body: [
    { cards: [{ h: "Results", c: "accent3", b: ["WBC **15.8** (3.5–12.0). CRP **186** mg/L (10 or less)", "Lactate **2.6** mmol/L (0.5–2.5)", "Joint fluid: WBC **85** × 10⁹/L, **gram-positive cocci in clusters,** no crystals"] }, { h: "Orders", c: "accent4", b: ["**Two sets of blood cultures**", "**Cefazolin** 2 g IV and **vancomycin** IV", "**Sodium chloride** 0.9%, 1,000 mL IV bolus", "**Hydromorphone** 0.5 mg IV as needed", "Urgent **orthopedic** consult"] }], dot: true },
    { box: "ask", b: "Which problem comes first? Which order do you carry out first, and why?" }],
    n: `Her knee gave 60 mL of cloudy fluid. Creatinine 92, hemoglobin 112. Cefazolin is every 8 hours, vancomycin is dosed by pharmacy, and hydromorphone is every 2 hours as needed. Prednisone continues, with stress dosing to be decided by internal medicine. The RPN assigned to Darlene works with the RN team leader.

Answers (chapter questions 5 to 9; 6 to 9 are RN): infection of the knee with sepsis comes first. The cocci are most likely Staphylococcus aureus, so the joint will likely need drainage as well as antibiotics. Joint fluid has already been collected, so draw the blood cultures, then start antibiotics immediately. Fluids can run at the same time. Give analgesia promptly, but not ahead of sepsis treatment. Do not wait for the orthopedic consultation.` });
  S({ k: "34.5 SBAR", t: "“His steroids may be hiding a fever”", max: 20, big: true, body: [
    { table: [["", "What the nurse says"], ["**Situation**", "“Mr. K. in room 412 has a **new hot, swollen left knee** and his heart rate is up.”"], ["**Background**", "“He has RA on **methotrexate and prednisone 10 mg daily,** admitted yesterday with a UTI.”"], ["**Assessment**", "“**T 37.7, HR 108, BP 112/68.** I'm concerned about **septic arthritis and early sepsis,** and his steroids may be hiding a fever.”"], ["**Recommendation**", "“Can you **assess him within 30 minutes** and decide about **aspirating the knee before any new antibiotic?** Would you like a **lactate, blood cultures and CBC** now? His **weekly methotrexate is due today;** should we **hold it?**”"]], w: [2.8, 9.4], less: 0 }], src: "From the Clinical Judgment box in section 34.5.",
    n: `Mr. K. is 64 and takes methotrexate 20 mg weekly. The RPN noticed the knee on day two and reported to the RN, and together they called the provider.

RA is rheumatoid arthritis; UTI is urinary tract infection.

Ask: where could the bacteria have come from? Listen for the blood, from the urinary infection. How will we know he is better? Listen for a falling temperature and heart rate, a normal lactate, and a falling CRP over 48 to 72 hours.

Then try chapter question 4: which facts belong in Background?` });
  S({ k: "34.5 Scope in practice", t: "Stable pathway, or subtle signs?", max: 20, big: true, body: [
    { cards: [{ h: "RPN practises autonomously", c: "accent5", b: ["**Stable** osteoarthritis or rheumatoid arthritis", "Routine care after joint replacement **on a pathway**"] }, { h: "RN involvement increases", c: "accent3", b: ["**Multisystem disease;** several high-alert drugs", "**Fever on immunosuppression;** signs that are subtle"] }], dot: true },
    { box: "scope", h: "RPN consults for", b: "**New hot joint.** On DMARDs, biologics or steroids: **38.0 °C or higher, or any rise in heart or breathing rate. Rash on allopurinol.** Older adult with **new jaw pain, headache, visual change.** Lupus or systemic sclerosis: **rising BP or falling urine output.** Myositis: **new weakness or trouble swallowing.** After joint replacement: **calf swelling, chest pain, breathlessness.**" }], src: "From Table 34.12 and the Scope in Practice box. See also College of Nurses of Ontario (2025, 2026c).",
    n: `Before taking on any activity, each nurse confirms their authority, their competence and a practice context that supports it. Consultation does not end the RPN's accountability: the RPN continues to assess, document and act within their competence.

RN involvement also increases with a new hot joint, rising creatinine, or a change in vision or breathing.

Unregulated care providers: before assigning a task, such as elevating and icing a gouty foot or placing a bed cradle, the nurse confirms that the provider is competent to do it safely for this client and knows when to ask for help and when, how and to whom to report. The nurse keeps the assessment, the teaching and the decisions about care.

Then try chapter question 18.` });
  S({ dark: true, k: "Darlene M. · forty-eight hours later", t: "Is the sepsis resolving?", max: 21, body: [
    { table: [["", "Arrival", "24 hours", "48 hours"], ["**Temperature**", "37.9 °C", "38.3 °C", "37.2 °C"], ["**Heart rate**", "112", "98", "84"], ["**BP**", "104/62", "116/70", "124/74"], ["**Lactate** (mmol/L)", "2.6", "1.8", "1.3"], ["**WBC** (× 10⁹/L)", "15.8", "13.9", "10.2"], ["**CRP** (mg/L)", "186", "214", "92"]], w: [3.6, 2.8, 2.8, 2.8], less: 0 },
    { box: "ask", b: "Which numbers best show that she is recovering? What does she need before she goes home, three hours away?" }],
    n: `Cultures have identified the organism and vancomycin has been stopped. The knee is less swollen, and she is walking with a walker. She asks when she can restart her arthritis medicines.

Answers (chapter questions 10 and 11): a normal heart rate, a BP near her usual 128/76 and a normal lactate best show that perfusion is restored. CRP lags behind; it even rose at 24 hours.

Before home, listen for: antibiotics arranged close to home and finishing the course; signs that infection is returning; blood monitoring near home; when to restart her arthritis medicines, which is the prescriber's decision; and an open, respectful conversation about the tea her Elder prepares, so a pharmacist can check it with her consent.` });
  S({ k: "34.5 Lyme disease", t: "An expanding red rash after time outdoors", split: .6, max: 20, left: [
    { ul: ["**3 to 30 days:** erythema migrans in about **70%,** often with fever, fatigue, aches", "**Weeks:** several rashes, facial palsy, meningitis, **heart block**", "**Months:** one or a few **large joints,** often the knee, sometimes surprisingly painless"] },
    { box: "teach", h: "Prevent", b: "**Light, long clothing. DEET or icaridin. Full-body tick check.** Remove ticks promptly: **fine-point tweezers,** close to the skin, **slowly straight out**. **Expanding rash: be seen early.**" }], right: [{ fig: "f13" }], src: "Sources: Region of Peel Public Health (2024); Public Health Agency of Canada (2025, 2026a).",
    n: `In the picture, a darker red centre has a paler ring and an outer red ring: the bull's-eye pattern. Not every rash looks like this. On darker skin it may look like a bruise, so look for any expanding patch.

A typical rash after possible tick exposure is a clinical diagnosis: blood tests are not needed. Lyme arthritis is different: it is confirmed with a two-step antibody blood test, which is positive by that stage. Doxycycline [tetracycline antibiotic] is the preferred antibiotic for adults and children. A single dose can be considered after a bite if the tick was attached for more than 24 hours, was removed within the past 72 hours and came from an area where more than 20% of ticks are infected, and if doxycycline is not contraindicated (Ontario Health, 2023). Take it upright with a full glass of water and avoid sun. It is not used in pregnancy or breastfeeding. Lyme arthritis needs a longer course.

Reported cases almost doubled between 2022 and 2023 (Public Health Agency of Canada, n.d.). Areas of highest risk include southern Manitoba, Ontario, Quebec, New Brunswick, Nova Scotia and parts of southern British Columbia (Public Health Agency of Canada, 2026b).

Before this slide, ask chapter question 27.` });

  d.part("Connective tissue disorders");
  S({ k: "34.6 Lupus", t: "It can affect almost any organ", split: .6, max: 21, left: [
    { ul: ["**Immune complexes** lodge in kidneys, skin, joints and linings", "**Fatigue, butterfly rash, sun sensitivity,** mouth ulcers, painful joints", "**Chest pain on breathing;** seizures or psychosis; clots", "**About 90%** are women; **flares** and quieter periods"] },
    { box: "key", b: "**CRP is often normal** in active lupus. **Fever with a high CRP: look for infection first**." }], right: [{ fig: "f14" }], src: "Source: Arthritis Society Canada (n.d.-c), for the percentage. Other points from section 34.6.",
    n: `The picture gathers the common signs; do not read every label. Ask the class to find three that a nurse could notice without a lab test.

A positive antinuclear antibody (ANA) alone does not mean lupus: many people without it test positive. Anti-dsDNA and anti-Sm are highly specific. Complement C3 and C4 fall when disease is active.

Triggers: ultraviolet light, smoking, some medications and infections. Some drugs, such as hydralazine [direct vasodilator], can cause a lupus that usually resolves when the drug is stopped.

Infection and cardiovascular disease are leading causes of death. Invisible symptoms such as fatigue are often dismissed. On darker skin the butterfly rash may look violet or be hard to see.` });
  S({ k: "34.6 Lupus nephritis", t: "“My shoes don't fit” is data", max: 20, big: true, body: [
    { cards: [{ h: "Amira, 26, over two days", c: "accent4", b: ["Ankles: **new pitting edema.** Weight **up 2 kg**", "BP **118/72 to 148/94.** Urine **foamy**", "Creatinine **68 to 104 µmol/L**"] }, { h: "Report the same day", c: "accent2", b: ["**New edema**", "**Foamy urine**", "**Rising BP**", "**Falling urine output**"] }], dot: true },
    { box: "safety", h: "Rapid response or most responsible provider, immediately", b: "**Seizure, new confusion, psychosis, focal neurological signs.**" },
    { box: "life", h: "Report urgently", b: "**Chest pain on breathing with breathlessness,** or **swelling of one leg.** Fever on immunosuppression: **notify promptly**." }], src: "From the Practice Story and section 34.6 of the chapter.",
    n: `Told by an RPN on a medical unit. Amira laughed that her running shoes didn't fit anymore. The RPN told the RN; they reviewed the labs together, and the RN called the internist with SBAR while the RPN started strict intake and output. The biopsy showed active lupus nephritis.

Nephritis is often silent at first. That is why urine and blood pressure are checked at every visit.

Ask: how do immune complexes in the glomeruli lead to each of these cues? Listen for protein leaking into urine, which makes it foamy, and salt and water being kept, which causes edema, weight gain and hypertension.

Before this slide, ask chapter question 29.` });
  S({ k: "34.6 Lupus care", t: "Hydroxychloroquine, even when you feel well", max: 19, big: true, body: [
    { table: [["Medication", "Watch, and hold or report"], ["**hydroxychloroquine** [antimalarial DMARD]", "**Eye check** at the start, then yearly after 5 years. Report **visual changes.** Usually **continued in pregnancy**"], ["**prednisone** [corticosteroid]", "Lowest dose, short term. **Never stop abruptly**"], ["**mycophenolate** [antimetabolite immunosuppressant]", "**Low WBC, infection.** Harms a fetus: **effective contraception**"], ["**cyclophosphamide** [alkylating agent]", "**Hazardous drug.** Hold: **low WBC, blood in the urine**"], ["**ramipril** [ACE inhibitor]", "**Potassium, creatinine, BP.** Harms a fetus"]], w: [5, 7.4], less: 0 },
    { box: "teach", b: "**Sunscreen every day. Vaccinations, but ask before a live one. Plan pregnancy with the team.** Call **911** for a **seizure, sudden weakness or trouble speaking**." }], src: "From Table 34.14 and section 34.6. Guideline: Fanouriakis et al. (2024).",
    n: `Hydroxychloroquine is advised for all people with lupus unless contraindicated, at a target of 5 mg/kg of real body weight a day. Stopping it triggers flares. Ramipril reduces protein loss in the urine; report rising potassium or a systolic pressure below the ordered parameter, and watch for angioedema.

Cyclophosphamide: watch CBC, urine for blood, and fluid balance; it can damage the bladder, cause infertility and lead to infection. Azathioprine [antimetabolite immunosuppressant]: watch CBC and ALT; dangerous interaction with allopurinol. Mycophenolate and azathioprine are hazardous drugs too: follow the facility handling policy. IV methylprednisolone [corticosteroid] may be given in pulses.

Pregnancy: higher rates of pre-eclampsia, pregnancy loss and preterm birth. Disease is controlled first; mycophenolate and ramipril are changed in advance. Adolescents face body image changes from steroids and the move to adult care.

Call the team the same day for swelling, foamy urine, fever, chest pain when breathing, severe headache or new confusion.

Before this slide, ask chapter question 30.` });
  S({ k: "34.7 Systemic sclerosis", t: "Scarring of the skin, and of the organs", split: .6, max: 20, left: [
    { ul: ["**Raynaud phenomenon** is often **first**", "**Tight, shiny fingers;** fingertip ulcers", "**Heartburn** and trouble swallowing", "**Breathlessness:** lung fibrosis or **pulmonary hypertension,** leading causes of death"] },
    { box: "teach", b: "**Warm the whole body. Mittens, not gloves. Stop smoking.** Check fingertips **daily**. Small meals; **stay upright** after eating." }], right: [{ fig: "f16" }], src: "From section 34.7 of the chapter. Leading causes of death: Denton & Khanna (2017).",
    n: `In the picture, the skin over the fingers is tight, shiny and darkened on both hands.

The limited type affects the fingers, hands, forearms and face; pulmonary hypertension may come years later. The diffuse type spreads to the upper arms, thighs and trunk, with earlier organ disease.

Screening includes lung function tests, echocardiography, and regular blood pressure and creatinine checks.

Nifedipine [dihydropyridine calcium channel blocker] for Raynaud phenomenon: extended-release as ordered, do not crush, hold for a systolic pressure below the ordered parameter. Sildenafil [phosphodiesterase-5 inhibitor]: never with nitrates. Pantoprazole [proton pump inhibitor] eases reflux. Mycophenolate treats progressive skin or lung fibrosis.` });
  S({ k: "34.7 Scleroderma renal crisis", t: "A blood pressure far above the client's baseline", max: 21, body: [
    { box: "safety", h: "Notify the most responsible provider immediately", b: "**New BP well above baseline. Headache. Vision change. Falling urine output.**" },
    { cards: [{ h: "Who", c: "accent4", b: ["About **5%,** mainly **early diffuse** disease", "**Corticosteroids raise the risk;** it grows with the dose"] }, { h: "What", c: "accent3", b: ["**ACE inhibitor** such as **captopril,** urgently", "On steroids: **BP at least daily,** creatinine as ordered"] }], dot: true },
    { box: "key", b: "In renal crisis, **do not hold the ACE inhibitor** for falling BP or rising creatinine **without discussing it with the prescriber**." }], src: "Source: Mouthon et al. (2014). BP checks and the ACE inhibitor caution from the Clinical Safety box in section 34.7.",
    n: `The ACE inhibitor is the treatment that preserves kidney function. Other antihypertensives are added if needed. High-dose corticosteroids are avoided where possible. Captopril [ACE inhibitor]: monitor blood pressure often, creatinine and potassium; watch for angioedema and high potassium; it is teratogenic.

Some clients also have damage to small vessels that breaks down red cells and lowers the platelet count.

Teach home blood pressure monitoring, and to report a sustained rise from baseline, a new headache or less urine immediately.

Before this slide, ask chapter question 31 (RN), a bow-tie: Nadia Haddad, one week after starting prednisone, 118/70 to 178/104.` });
  S({ k: "34.7 Myositis", t: "Weak muscles, and a weak swallow", split: .6, max: 21, left: [
    { ul: ["**Hips and shoulders** weak on both sides: rising from a chair, combing hair", "**Creatine kinase raised**", "Dermatomyositis: **violet eyelids,** red patches **over the knuckles**"] },
    { box: "safety", h: "Report urgently", b: "**Choking, a wet voice after swallowing, worsening breathlessness.** **Screen swallowing** before any oral intake." }], right: [{ fig: "f17" }], src: "From section 34.7 of the chapter.",
    n: `In the picture, raised, scaly, red-to-violet patches lie over the knuckles and finger joints. These are Gottron papules.

If a client coughs with a wet voice while drinking: stop oral intake, sit them upright and arrange a swallowing assessment before they eat or drink again. No thin liquids through a straw.

Priorities: aspiration precautions, breathing effort and SpO₂, fall prevention, sun protection, and glucose and mood on high-dose steroids. In adults, dermatomyositis is linked with cancer. Biopsy confirms the diagnosis.

Treatment: high-dose corticosteroids, often with methotrexate, azathioprine or mycophenolate. Intravenous immune globulin [immune globulin] for severe disease: start slowly; watch for fever, chills and chest tightness; there is a risk of clots and kidney injury.

Before this slide, ask chapter question 34.` });
  S({ k: "34.7 Sjögren syndrome and Raynaud", t: "Dry eyes, dry mouth, white fingers", split: .6, max: 20, left: [
    { cards: [{ h: "Sjögren syndrome", c: "accent3", b: ["**Gritty eyes; dry mouth,** tooth decay, thrush", "Artificial tears, sips of water, **fluoride,** pilocarpine", "**Report firm swelling of the parotid gland that persists:** possible **lymphoma**"] }, { h: "Raynaud phenomenon", c: "accent2", b: ["Fingers turn **white, then blue, then red**", "**Call right away:** a sore that is not healing, or a finger that **stays white or blue and painful**"] }], cols: 1, dot: true }], right: [{ fig: "f15" }], src: "From section 34.7. Sjögren syndrome: Mariette & Criswell (2018).",
    n: `In the picture, the fingertips are pale in the top panels and dusky purple and red in the bottom panels, in a man with lupus.

Sjögren syndrome may occur alone or with rheumatoid arthritis or lupus. Review medications that worsen dryness, such as anticholinergics. Pilocarpine [cholinergic agonist, miotic]: watch for sweating, flushing, a slow heart rate or wheeze; use caution in asthma and heart disease.

On darker skin, look for the pale and dusky phases of Raynaud phenomenon at the fingertips, nail beds and palms.

During a Raynaud attack: move somewhere warm and run the hands under warm, not hot, water.` });

  d.part("Widespread aching");
  S({ k: "34.8 Aching all over", t: "Three conditions, three levels of urgency", max: 20, big: true, body: [
    { table: [["", "Fibromyalgia", "Polymyalgia rheumatica, giant cell arteritis", "Inflammatory myopathy"], ["**Age**", "Any adult age", "**Over 50**", "Any adult age"], ["**Main symptom**", "Widespread pain, fatigue, poor sleep", "**Shoulder and hip stiffness;** headache, jaw pain, visual change in giant cell arteritis", "**Weak** hips and shoulders"], ["**Strength**", "Normal", "Normal (limited by pain)", "**Reduced**"], ["**ESR, CRP**", "Normal", "**Markedly raised**", "Variable"], ["**CK**", "Normal", "Normal", "**Raised**"], ["**Urgency**", "Long-term self-management", "**Same day** for any giant cell symptom", "**Urgent** if swallowing or breathing is affected"]], w: [2, 3.2, 4.2, 3.2], less: 0 }], src: "From Table 34.17 of the chapter.",
    n: `ESR is the erythrocyte sedimentation rate; CK is creatine kinase.

Polymyalgia rheumatica: morning stiffness lasting more than an hour. It usually improves dramatically within days on a lower dose of prednisone, which is then tapered over many months. It often occurs together with giant cell arteritis.

Before this slide, ask chapter question 33, a matrix: match each finding to a condition.` });
  S({ k: "34.8 Giant cell arteritis", t: "A headache that can take away sight", max: 21, body: [
    { cards: [{ h: "In an older adult", c: "accent2", b: ["**New headache,** often at the temple", "**Jaw pain on chewing**", "**Scalp tender** when brushing hair", "**Vision:** brief loss, blurring, double"] }, { h: "What happens", c: "accent5", b: ["**Same-day assessment.** Report immediately", "**ESR and CRP** as ordered", "**High-dose corticosteroids right away;** the **biopsy can follow**"] }], dot: true },
    { box: "safety", b: "Vision loss can be **sudden and permanent**. Do not say it is “just a tension headache”. **Never stop prednisone suddenly**." }], src: "Source: Maz et al. (2021), for treatment. Other points from section 34.8.",
    n: `Inflamed, narrowed arteries starve the optic nerve of blood. The loss of vision is painless. Narrowing elsewhere can cause a stroke.

The biopsy is best done within two weeks of starting glucocorticoids. They are given IV when vision loss is threatened, often with tocilizumab.

Long-term high-dose steroids: monitor glucose, blood pressure, mood, sleep and infection, and support bone health (Morin et al., 2023).

Before this slide, ask chapter question 35: a 74-year-old with polymyalgia rheumatica calls about a headache.` });
  S({ k: "34.8 Fibromyalgia", t: "Normal tests, real pain", max: 21, body: [
    { cards: [{ h: "What it is", c: "accent3", b: ["The nervous system **amplifies pain signals**", "Pain, exhaustion, poor sleep, “**fibro fog**”", "**No joint destruction or organ damage**"] }, { h: "What helps", c: "accent5", b: ["**Graded exercise:** start low, increase slowly", "**Sleep habits, pacing,** cognitive behavioural strategies", "Medications: **modest** benefit"] }], dot: true },
    { box: "life", h: "Say it out loud", b: "Clients often feel **disbelieved**. **Say that the pain is real,** and explain its cause in plain language." }], src: "Sources: Fitzcharles et al. (2013a), for treatment. Other points from section 34.8.",
    n: `Fibromyalgia affects more than 2% of the population. It is a positive clinical diagnosis and does not need specialist confirmation (Fitzcharles et al., 2013b). A basic set of tests rules out hypothyroidism, polymyalgia rheumatica and inflammatory arthritis.

Medications may include amitriptyline [tricyclic antidepressant] at bedtime, duloxetine or pregabalin [gabapentinoid anticonvulsant]. Each causes sedation, dizziness and fall risk. Pregabalin is dosed by kidney function and can slow breathing with opioids or other sedatives. Duloxetine is tapered; report suicidal thoughts or signs of serotonin syndrome. Amitriptyline has anticholinergic effects in older adults and is dangerous in overdose; report confusion, falls or palpitations.

Role play, two minutes: the client says, "No one believes me." Listen for acknowledgement first, then a plain explanation, then one small shared goal.

Before this slide, ask chapter question 36.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: in pairs, one person describes a hot joint, foamy urine or a new headache in one sentence; the other says how fast to report it and to whom.

For next time: Case 1 and Case 2 online, and the practice questions for sections 34.1 to 34.8.`);
  d.closing(["Arthritis Society Canada. (n.d.-c)", "Bannuru", "Barnabe, C., Jones", "Beuschlein", "College of Nurses of Ontario. (2026b)", "College of Nurses of Ontario. (2026c)", "College of Nurses of Ontario. (2025)", "College of Nurses of Ontario. (2026a)", "Denton", "Earwood", "Eugia", "Fanouriakis", ...d.book.refs.filter(r => /^Fitzcharles/.test(r)), "FitzGerald", "Hazlewood", "Health Canada. (2019", "Health Canada. (2021", "Health Canada. (2026", "HealthLink", "Institute for Safe", "JAMP", "Liddle", "Mariette", "Marmor", "Maz", "Morin", "Mouthon", "National Advisory", "Odan", "Ontario Health", "Public Health Agency of Canada. (2025)", "Public Health Agency of Canada. (2026a)", "Public Health Agency of Canada. (2026b)", "Public Health Agency of Canada. (n.d.)", "Ramiro", "Region of Peel", "Singer"]);
};
