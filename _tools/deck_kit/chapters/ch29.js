// Chapter 29. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch29_.*\.pptx$/.test(f));
exports.caps = {
  f2: "The menstrual cycle.",
  f6: "Endometriosis.",
  f7: "Uterine fibroids.",
  f8: "Types of hysterectomy.",
  f9: "Sites of pelvic inflammatory disease.",
  f11: "An assortment of vaginal pessaries.",
  f12: "Collecting a cervical sample.",
  f14: "Stages of arm lymphedema.",
  f15: "Testicular self-examination." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "teach", topics: ["Bleeding, menopause and pelvic pain", "Pelvic infection and prolapse", "Gynecologic and breast cancer", "Testicular emergencies and sexual health"],
    n: `Welcome to Chapter 29. Reproductive and breast conditions are not confined to gynecology units. You will meet them on medical, surgical and emergency units.

We follow Adaeze Okafor, 58, from a breast lump to care after surgery, and Maya Bergeron, 23, with pelvic pain.

A note on language: anatomy, not gender identity, decides which conditions and screening tests apply. A trans man who has a cervix needs cervical screening. Ask each client what terms they use for their body, and use those terms.

Timing for two hours: bleeding, menopause and pelvic pain, about 40 minutes; infection, prolapse and gynecologic cancer, about 30; breast, about 30; male reproductive health, about 20.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Link **normal anatomy and hormones** to the cues you see", "Recognize **abnormal bleeding, pelvic pain, infection and prolapse**", "Teach **HPV vaccination and screening;** know cancer warning signs", "**Detect bleeding early** after hysterectomy and breast surgery", "Treat **sudden scrotal pain** as an emergency", "Give **inclusive, culturally safe** care; consult early"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things. HPV is human papillomavirus.

You will also report a change in status using SBAR, and give safe care related to epididymitis, testicular cancer and medications for erectile dysfunction.

Going Deeper content is required for RN students and optional for PN students. Pregnancy and birth are outside this chapter, and prostate conditions are in Chapter 28.` });
  S({ dark: true, k: "Adaeze Okafor · Case 1, walk-in clinic", t: "She waited three weeks to see if the lump would go away", max: 22, body: [
    { cards: [{ h: "What the nurse practitioner finds", c: "accent2", b: ["A **2.5 cm hard, irregular mass** that does not move freely", "The skin **dimples** when she raises her arms", "One firm, **mobile** node in the left axilla"] }, { h: "Her history", c: "accent4", b: ["58; menopause at 52; **combined hormone therapy** for six years", "Mother died of **ovarian cancer** at 52", "One to two glasses of wine most evenings"] }], dot: true },
    { box: "ask", b: "Which finding worries you most? Which parts of her history raise her risk?" }],
    n: `She lives two hours from the regional cancer centre and has no primary care provider. Her body mass index is 31, and her first child was born when she was 36. In her thirties both breasts were tender and lumpy before periods.

Answers (chapter questions 1 and 2): the hard, irregular, fixed mass with skin dimpling is the most suggestive finding. Her risk is raised by age, her mother's ovarian cancer at a young age, alcohol, long-term combined hormone therapy, and excess weight after menopause. A first birth after age 35 is also a risk factor in the chapter. Cyclic tenderness is a benign change, not a risk factor.

Biopsy shows invasive ductal carcinoma, estrogen and progesterone receptor–positive and HER2-negative. We return to her after surgery.` });

  d.part("Bleeding and menopause");
  S({ k: "Introduction", t: "One cycle explains much of the chapter", split: .56, max: 21, left: [
    { ul: ["**Progesterone makes shedding orderly.** No ovulation, no progesterone: irregular bleeding", "**Endometrial tissue responds wherever it is:** monthly pain in endometriosis", "**Estrogen without progesterone** keeps the lining growing: it can lead to **endometrial cancer**"] },
    { box: "key", h: "Every client of reproductive age", b: "**Pelvic pain or abnormal bleeding? Check a pregnancy test.**" }], right: [{ fig: "f2" }], src: "From the introduction to the chapter.",
    n: `In the picture, focus on the hormone curves and on the uterine cycle at the bottom. Estrogen builds the lining up; a surge of LH releases the egg at about mid-cycle; progesterone then steadies the lining. If there is no pregnancy, both hormones fall after about 14 days and the lining is shed.

Normal baseline: a cycle of 24 to 38 days and bleeding of up to 8 days (Singh et al., 2018). Hemoglobin 120 to 160 g/L (female), 140 to 180 g/L (male). Ferritin 20 to 200 µg/L; a value below 30 µg/L shows iron deficiency.

Menopause is confirmed after 12 months without a period and without another cause, at a mean age of 51 years. Any bleeding after menopause is abnormal.` });
  S({ k: "29.1 Abnormal uterine bleeding", t: "Iron stores empty before the hemoglobin falls", max: 21, body: [
    { steps: ["Periods remove **more iron than the diet replaces**", "**Ferritin falls,** hemoglobin still normal", "**Hemoglobin falls**", "**The heart works harder** to make up for it"], cols: 2 },
    { cards: [{ h: "What you will see", c: "accent2", b: ["Flooding, clots, **periods longer than 8 days**", "Fatigue, breathless on exertion, pallor"] }, { h: "What to check", c: "accent3", b: ["**Heart rate, blood pressure,** dizziness on standing", "**Pregnancy test,** blood count, **ferritin**"] }], dot: true },
    { box: "ask", h: "The best single question", b: "“How does your bleeding affect your daily life?”" }], src: "From section 29.1 of the chapter. On definition: Singh et al. (2018).",
    n: `Heavy menstrual bleeding is defined by its effect, not by a measured amount: blood loss that interferes with physical, social or emotional quality of life.

Causes include polyps, fibroids, overgrowth or cancer of the endometrium, clotting problems such as von Willebrand disease, cycles without ovulation, and medications such as anticoagulants. Heavy bleeding from the very first period raises suspicion of an inherited bleeding disorder.

Because the loss is slow, the body adapts. A client may have a very low hemoglobin and few complaints until surgery or infection adds stress.

Before this slide, ask chapter question 11.` });
  S({ k: "29.1 Clinical safety", t: "Bleeding that cannot wait", max: 23, body: [
    { box: "safety", h: "Notify the most responsible provider immediately, and establish IV access", b: "Soaking through protection **every hour,** large clots, and a **fast heart rate, dizziness on standing** or a **falling blood pressure**" },
    { box: "safety", h: "Report for investigation", b: "**Any bleeding after menopause.** Even one episode of spotting. Even on hormone therapy. It can be the first sign of **endometrial cancer**." },
    { box: "key", b: "In a young adult, the **heart rate rises before the blood pressure falls**." }], src: "From the Clinical Safety box in section 29.1.",
    n: `Anticipate a complete blood count, a group and screen, and a pregnancy test.

Do not put bleeding after menopause down to fragile or dry tissue without investigation.

Before this slide, ask chapter question 14, and question 16 (RN): which of four clients does the RN assess first?` });
  S({ k: "29.1 Medications", t: "Reduce the bleeding, replace the iron", max: 20, big: true, body: [
    { table: [["Medication", "Check, hold or report"], ["**tranexamic acid** [antifibrinolytic]", "**Past clot in a vein? Report before the first dose.** Heavy days only"], ["**ibuprofen, naproxen** [NSAID]", "With food. **Hold and consult:** kidney impairment, past GI bleeding, anticoagulant"], ["**ethinyl estradiol–levonorgestrel** [combined hormonal contraceptive]", "**Report before giving:** smoker over 35, **migraine with aura,** hypertension, past clot in a vein"], ["**ferrous fumarate** [oral iron supplement]", "Away from calcium, tea, antacids. Dark stools expected"], ["**iron sucrose** [intravenous iron]", "**Infusion reactions. Stop and notify:** low BP, wheeze, rash"]], w: [5, 7.4], less: 0 }], src: "From Table 29.3 of the chapter. On tranexamic acid: Pfizer Canada ULC (2026).",
    n: `Also report the use of a hormonal contraceptive: with tranexamic acid, the two together may raise the risk of a clot further. Teach the signs of a clot: swelling in one leg, chest pain, sudden shortness of breath. Seek urgent care for soaking a pad every hour, passing large clots or feeling faint.

The levonorgestrel-releasing intrauterine system [progestin intrauterine system] thins the lining: pregnancy is excluded before insertion, irregular spotting is expected at first, and pelvic pain with fever or foul discharge is reported.

Iron can also cause constipation. Recheck hemoglobin and ferritin as ordered. Monitor iron sucrose during and after the infusion according to agency policy.

If medication fails: endometrial ablation destroys the lining of the uterus, and hysterectomy removes the uterus.

Before this slide, ask chapter question 12.` });
  S({ k: "29.1 Menopause", t: "A thermostat that estrogen used to keep steady", max: 21, body: [
    { cards: [{ h: "What you will see", c: "accent4", b: ["**Hot flashes, night sweats:** a median of **7.4 years**", "**Vaginal dryness,** painful intercourse, urgency, repeated urinary infections", "Changes in sleep, mood, concentration"] }, { h: "Hormone therapy", c: "accent3", b: ["**Most effective** for hot flashes", "Has a **uterus? Estrogen needs a progestogen**", "Can be started safely **under 60** or within **10 years** of menopause, if no contraindications"] }], dot: true },
    { box: "safety", h: "Report to the prescriber", b: "**One swollen or painful leg, chest pain, sudden shortness of breath, sudden severe headache, weakness or a change in speech, new breast lump, unexpected bleeding**" }], src: "Sources: Jina et al. (2022); Yuksel et al. (2021), for when to start.",
    n: `Estrogen alone makes the endometrium overgrow. After a hysterectomy, estrogen alone can be used. Estradiol [estrogen]; micronized progesterone [progestogen].

Systemic estrogen is contraindicated with undiagnosed abnormal vaginal bleeding; known, suspected or past breast cancer or another estrogen-dependent cancer; coronary heart disease; active or past venous thromboembolism or stroke; a known clotting disorder; active liver disease; and pregnancy. Therapy is reviewed regularly, with no fixed stop date.

Non-hormonal options: venlafaxine [SNRI antidepressant], gabapentin [gabapentinoid anticonvulsant] and cognitive behavioural therapy. Vaginal symptoms respond to moisturizers and low-dose vaginal estradiol. Dress in layers, keep the bedroom cool and notice triggers such as alcohol.

Low estrogen also speeds up bone loss. Removal of both ovaries causes sudden surgical menopause.

Before this slide, ask chapter question 13.` });

  d.part("Pelvic pain and surgery");
  S({ k: "29.2 Endometriosis", t: "Believe the pain, and measure it", split: .56, max: 21, left: [
    { ul: ["Tissue **like the endometrium** grows outside the uterus and **bleeds with each period**", "Blood has no way out: **inflammation, then scar**", "Pain **worse over the years;** with intercourse, bowel movements or urination"] },
    { box: "meds", h: "naproxen [NSAID], as ordered", b: "**On schedule, starting before** the expected period" },
    { box: "safety", b: "**Sudden, severe, one-sided pain:** notify the provider urgently, keep the client fasting." }], right: [{ fig: "f6" }], src: "From section 29.2 of the chapter. On treatment: Allaire et al. (2023).",
    n: `Sudden, severe, one-sided pelvic pain with nausea may be a ruptured or twisted endometrioma, a cyst filled with old blood. Assess vital signs and the abdomen for guarding, and confirm the pregnancy test result.

Diagnosis is often delayed by years. Pain reported by young, racialized or gender-diverse clients is more often disbelieved. A normal scan does not rule it out (Singh et al., 2024). Ask whether pain limits school or work, and whether the client wants to conceive, because that changes treatment.

Hormonal treatment quiets the monthly signal: combined hormonal contraceptives, dienogest [progestin] or the levonorgestrel intrauterine system. If that fails, leuprolide [GnRH agonist], usually with low-dose hormones added back to protect bone.

Going Deeper, RN required and PN optional: patches grow their own nerve fibres, and years of pain make the spinal cord more excitable, so pain can continue after every visible patch is removed.

Before this slide, ask chapter question 15.` });
  S({ k: "29.2 Uterine fibroids", t: "Position decides the symptoms", split: .56, max: 21, left: [
    { ul: ["**Benign** muscle tumours; **most people have no symptoms**", "Near the cavity: **flooding, clots,** long periods", "Large: press on the **bladder and rectum**", "Usually **shrink after menopause**"] },
    { box: "safety", h: "Report", b: "**Severe anemia. Sudden severe pain. Cannot pass urine.** After menopause: **new growth, pain or bleeding**." }], right: [{ fig: "f7" }], src: "From section 29.2 of the chapter. Chen et al. (2025), for how common they are.",
    n: `Submucosal fibroids push into the cavity, intramural fibroids lie within the wall, and subserosal fibroids bulge from the outer surface.

Check hemoglobin and ferritin, and look for a fast heart rate and dizziness on standing. Give tranexamic acid and iron as ordered. If retention is suspected, measure the post-void residual.

Procedures: uterine artery embolization, which blocks the arteries that feed the fibroids; myomectomy, which removes the fibroids and keeps the uterus; and hysterectomy.` });
  S({ k: "29.2 After hysterectomy", t: "The pad can stay dry while the client bleeds", split: .58, max: 21, left: [
    { steps: ["**Bleeding:** vital signs, incision, abdomen, pad", "**Urinary tract:** voiding, output, flank pain", "**Clots:** walk early, compression, enoxaparin", "**Pain** and bowel function", "**Infection:** foul discharge, fever, pelvic pain"] },
    { box: "key", h: "Two facts for teaching", b: "**Cervix left? Keep screening. Both ovaries removed** before menopause? **Menopause starts now**." }], right: [{ fig: "f8" }], src: "From section 29.2 of the chapter.",
    n: `Bleeding may be hidden inside the pelvis. A small amount of dark vaginal drainage is expected. Bright red bleeding that soaks a pad, a swelling or rigid abdomen, or a rising heart rate with a falling blood pressure suggests hemorrhage.

Report inability to void, low output, flank pain, or urine leaking from the vagina: the bladder and ureters can be injured. Ongoing distension and vomiting suggest ileus.

Pain: acetaminophen with an NSAID as ordered; hydromorphone [opioid agonist] for breakthrough pain. In the picture, partial means the cervix stays; total removes uterus and cervix; radical also removes nearby tissue and the upper vagina.

Ask what the surgery means to the client. Loss of fertility, relief, fear about cancer and questions about sexuality can all be present.` });
  S({ k: "29.2 When to escalate", t: "After a hysterectomy: notify, or call the team", max: 20, big: true, body: [
    { table: [["Notify the most responsible provider promptly", "Call the rapid response team"], ["Bleeding that **soaks a pad in an hour**", "**Heart rate rising with blood pressure falling,** even if still above the ordered parameter"], ["**No void within 6 to 8 hours** of catheter removal, or per the surgeon's orders", "**Rigid, swelling abdomen**"], ["**Above 38.0 °C** with pelvic pain or foul discharge", "**Sudden shortness of breath or chest pain**"], ["**Swelling in one leg;** pain not controlled by ordered analgesia", "**New confusion** or a drop in level of consciousness"]], w: [6.2, 6], less: 0 },
    { box: "meds", h: "enoxaparin [low-molecular-weight heparin] and hydromorphone [opioid agonist]: high-alert", b: "**Double-check** where policy requires. Before enoxaparin: **kidney function and platelets reviewed?** After each opioid dose: **sedation and respiratory rate**." }], src: "From the Clinical Safety box in section 29.2.",
    n: `Going home: light spotting or brownish discharge for a few weeks and tiredness are expected. Walk every day. Avoid heavy lifting and place nothing in the vagina until the surgeon confirms healing, commonly about six weeks. If the ovaries were removed, hot flashes can start within days.

Go to the emergency department for: soaking a pad in an hour or passing large clots; fever with worsening pelvic pain or foul discharge; being unable to pass urine; one leg swollen or painful; chest pain or sudden shortness of breath.` });
  d.q("q31", { k: "Check your understanding", t: "The pad is dry. What does the RPN do?", why: [["C", "The **trend** suggests **bleeding hidden in the pelvis**. She is no longer predictable"], ["Not A", "**A dry pad does not rule it out.** This delays action"], ["Not B", "Pain usually **raises** blood pressure; an opioid may lower it further"], ["Not D", "With a falling pressure she **stays in bed**"]],
    n: `Give students 30 seconds alone, then ask for a show of hands before anyone explains.`,
    na: `The RPN reports the trend, not only the latest numbers: heart rate 84 to 108, blood pressure 124/78 to 106/64, and a firmer abdomen. Walking risks fainting and injury.` });

  d.part("Infection and prolapse");
  S({ k: "29.3 Pelvic inflammatory disease", t: "A treatable infection that can scar the tubes", split: .56, max: 21, left: [
    { steps: ["Often **chlamydia or gonorrhea** infects the cervix", "Bacteria **move up;** the tubes fill with pus", "Healing leaves **scar**"] },
    { box: "key", h: "Three minimum criteria on examination", b: "**Lower abdominal, adnexal and cervical motion tenderness**" },
    { box: "safety", b: "**Pregnancy test first. Start antibiotics on suspicion:** do not wait for the swab result." }], right: [{ fig: "f9" }], src: "Source: Public Health Agency of Canada (2026b), for the criteria. Other points from section 29.3.",
    n: `Adnexal tenderness is beside the uterus over the tubes and ovaries. Cervical motion tenderness is pain when the cervix is moved. Scar causes infertility, ectopic pregnancy and chronic pelvic pain, and the risk rises with every episode.

Clients report lower abdominal pain, often on both sides, new discharge, bleeding between periods or after intercourse, deep pain with intercourse, pain on urination, or fever. They may lie still and walk bent forward. Symptoms are often mild.

Collect swabs before the first dose where possible, without delaying treatment. A negative result does not rule out PID. Offer testing for syphilis and HIV. Position the client semi-upright. A positive pregnancy test is reported immediately, because of possible ectopic pregnancy. Screen for sepsis at first contact and at each reassessment. Ectopic pregnancy and a ruptured abscess kill; PID alone rarely does. For pelvic ultrasound, go with the client if they are unstable.

Risks: younger age, a previous episode, untreated or repeated chlamydia or gonorrhea, condomless sex with new or several partners, and an untreated partner.

Before this slide, ask chapter questions 19 and 20.` });
  S({ k: "29.3 Medications", t: "Three antibiotics, because each covers different bacteria", max: 21, body: [
    { table: [["Medication", "Treats", "Teach, hold or report"], ["**ceftriaxone** [third-generation cephalosporin], IM, one dose", "Gonorrhea", "**Penicillin or cephalosporin allergy? Hold and notify** if past anaphylaxis. Observe after"], ["**doxycycline** [tetracycline antibiotic], 14 days", "Chlamydia", "**Pregnancy test negative.** Full glass of water, upright. **Away from iron, calcium, antacids.** Sun protection"], ["**metronidazole** [nitroimidazole antibiotic], 14 days", "Anaerobes", "**No alcohol. Report numbness or tingling**"]], w: [4.4, 1.9, 6.2], less: 0 },
    { box: "teach", b: "**Finish all 14 days. Partners tested and treated,** even without symptoms. **Return in 2 to 3 days,** sooner if worse." }], src: "From Table 29.6. Source: Public Health Agency of Canada (2026b).",
    n: `For treatment at home: ceftriaxone 500 mg IM once, plus doxycycline 100 mg by mouth twice daily and metronidazole 500 mg by mouth twice daily, both for 14 days. If lidocaine is the diluent, also ask about allergy to local anesthetics; a solution mixed with lidocaine is never given intravenously. After the injection, observe for rash, wheeze or hypotension. Avoid alcohol during metronidazole and afterward, as the pharmacist directs.

Avoid sex until everyone has finished treatment. Condoms lower the chance of another infection. An intrauterine device is not removed only because of PID; if it is to be removed, wait until at least two antibiotic doses have been given.

For pain: ketorolac [NSAID] or ibuprofen [NSAID]; hold and consult for reduced urine output, rising creatinine or signs of bleeding.

Go to the emergency department for: sudden severe pain or pain that spreads across the abdomen; fever with shaking chills; vomiting and unable to keep the pills down; feeling faint; a missed period or a positive pregnancy test.

Before this slide, ask chapter questions 24 and 27. Question 21 is a dose calculation.` });
  S({ dark: true, k: "Maya Bergeron · Case 2, 72 hours after starting treatment", t: "She has kept down “maybe two” doses", max: 21, body: [
    { vit: [["Temperature", "39.2 °C", "", "bad"], ["Heart rate", "124", "", "bad"], ["Blood pressure", "92/56", "", "bad"], ["Resp. rate", "24", "", "bad"], ["Lactate, mmol/L", "3.4", "0.5–2.5", "bad"], ["White cells, × 10⁹/L", "19.8", "3.5–12.0", "bad"]] },
    { p: "Maya, 23, has been vomiting since yesterday. She is flushed and drowsy, with **guarding that is worse on the right**. Ultrasound shows a **6 cm mass** beside the uterus. Her pregnancy test is negative." },
    { box: "ask", b: "What has happened? Name two things to do now and two things to watch." }],
    n: `Creatinine 118 (50 to 110), C-reactive protein 186. She is oriented; SpO₂ is 96% on room air.

Answers (chapter question 22, RN): tubo-ovarian abscess with sepsis. Draw the ordered blood cultures before the first IV antibiotic dose, and start the antibiotics without waiting for the results. Watch hourly urine output and a repeat lactate after the fluid. Question 25 (RN) is the fluid rate calculation. Reassess heart rate, blood pressure, urine output and lung sounds after each bolus of lactated Ringer's solution.

Later, on day 3, she improves and says, "I feel so stupid. Does this mean I can't have kids?" Ask the class how they would answer (chapter question 26). Points to listen for: respond to the feeling, avoid false reassurance, explain that finishing treatment and preventing another infection protect fertility, and arrange for the provider to discuss her questions.` });
  S({ k: "29.3 When to escalate", t: "No better in 2 to 3 days? Think abscess", max: 22, body: [
    { box: "scope", h: "Notify the most responsible provider promptly", b: ["**Positive pregnancy test**", "**Above 38.3 °C,** or pain worse, **after 48 to 72 hours** of antibiotics", "**Vomiting** that stops oral antibiotics; a **new pelvic mass**"] },
    { box: "safety", h: "Call the rapid response team", b: ["**Sudden, severe pain** across the whole abdomen, with a **rigid abdomen**", "Heart rate **above 120 with systolic below 90; new confusion**", "**Lactate above 2.0** with any of these findings"] }], src: "From section 29.3 of the chapter.",
    n: `Sudden pain with a rigid abdomen suggests a ruptured abscess. These clients need blood cultures, IV antibiotics, IV fluids and urgent surgical assessment. Report a lactate above 2.0 mmol/L in any client with infection.

Compare temperature, heart rate, pain and abdominal findings every shift. A white cell count that rises despite treatment suggests an abscess.

Admission is considered when a surgical emergency cannot be ruled out; in pregnancy; with severe pain, illness, vomiting or high fever; with no response after 2 to 3 days of treatment at home; when oral treatment is not tolerated; or when the client is immunocompromised.` });
  S({ k: "29.4 Pelvic organ prolapse", t: "The forgotten pessary", split: .56, max: 21, left: [
    { ul: ["“Something coming down”: a **bulge,** heaviness worse at day's end", "**Measure the post-void residual:** frequency, overflow leaking, repeated infection", "**Ask on admission:** a pessary? Last changed?"] },
    { box: "safety", h: "Report to the provider", b: "**New vaginal bleeding, foul or heavy discharge, pelvic pain, difficulty passing urine or stool,** or a pessary that **can no longer be removed**" }], right: [{ fig: "f11" }], src: "From the Clinical Safety box and section 29.4.",
    n: `Cystocele: the bladder bulges into the front wall of the vagina. Rectocele: the rectum bulges into the back wall. In uterine prolapse the uterus drops into the vagina. Causes: vaginal birth, falling estrogen, aging, obesity, straining, chronic cough and heavy lifting.

A pessary is a removable silicone device that holds the organs up. Left in place for a long time without removal and cleaning, it can wear through the vaginal wall. Highest risk: older adults with cognitive impairment, clients who have moved between care settings, and clients who have lost their regular provider. Put it on the care plan with the date it is next due to be changed.

Other care: pelvic floor muscle training, preventing constipation, managing cough, weight management, low-dose vaginal estradiol, and surgery. In a frail older adult, urinary retention from prolapse can show up as delirium or repeated infection. Raise the topic in a matter-of-fact way; many clients have never been asked.

Before this slide, ask chapter question 17.` });

  d.part("Gynecologic cancer");
  S({ k: "29.5 Cervical cancer", t: "A cause, a vaccine and a screening test", split: .58, max: 21, left: [
    { ul: ["**High-risk HPV that stays** causes precancer over **years**", "**Vaccine:** everyone **9 to 26.** One dose at 9–20, two doses at 21–26", "**Screening in Ontario:** HPV test **from age 25, every 5 years** after a normal result"] },
    { box: "safety", h: "Symptoms need an examination, not screening", b: "**Bleeding after intercourse,** between periods or after menopause. **Watery or foul discharge** that lasts." }], right: [{ fig: "f12" }], src: "Sources: National Advisory Committee on Immunization (2024); Government of Ontario (2026).",
    n: `Adults 27 and older may receive two doses after discussion with a provider. People who are immunocompromised receive three doses. Screening is for anyone with a cervix who has ever been sexually active; most people can stop between ages 65 and 69. Programs differ by province and territory, so check the local program. Clients who have been vaccinated, feel well or are past menopause still need screening.

Late signs also include pelvic or back pain and leg swelling. Risks: not being vaccinated, not being screened or not completing follow-up, smoking or second-hand smoke, and being immunocompromised.

A positive result leads to colposcopy. Severe precancer is removed, most often with LEEP. Teach: use pads, not tampons, and avoid intercourse until the provider says healing is complete. Seek help for bleeding heavier than a period or soaking a pad in an hour, fever, increasing pelvic pain or foul discharge. Go for follow-up tests.

Before this slide, ask chapter questions 28 and 29. Then try question 30.` });
  S({ k: "29.5 Equity and cultural safety", t: "Make a pelvic examination feel safe", max: 22, body: [
    { cards: [{ h: "What gets in the way", c: "accent4", b: ["**Distance;** no primary care provider", "A history of **forced and racist treatment** in health care", "Reminder letters that assume **everyone with a cervix is a woman**"] }, { h: "Culturally safe screening", c: "accent5", b: ["The client chooses **who is in the room**", "Explain **before and during**", "The client can **stop at any point**", "Offer **self-collection** where available"] }], dot: true },
    { box: "ask", b: "A trans man has not been screened for years. In your own words, how would you invite him to book?" }], src: "Source: Canadian Partnership Against Cancer (n.d.).",
    n: `Points to listen for: ask what terms he uses for his body and use them; explain that screening depends on having a cervix, not on gender; offer the choices on the slide; and do not make him justify the gap.

Canada has committed to eliminating cervical cancer as a public health problem by 2040. Barriers fall most heavily on First Nations, Inuit and Métis people, people in rural and remote areas, people with low income, 2SLGBTQIA+ people and racialized people.` });
  S({ k: "29.5 Endometrial and ovarian cancer", t: "One bleeds early, the other stays quiet", max: 21, body: [
    { table: [["", "Endometrial (uterine)", "Ovarian"], ["**Main cause**", "**Estrogen without progesterone**", "Largely unknown; **BRCA** changes in some"], ["**Usual first sign**", "**Bleeding after menopause**", "**Lasting bloating, early fullness,** pelvic discomfort"], ["**Screening**", "None: **investigate bleeding**", "None for clients at average risk"], ["**Usually found**", "**Early**", "**Late**"]], w: [2.4, 4.8, 5], less: 0 },
    { box: "safety", b: "**New, lasting bloating or early fullness** in a client past midlife: ask about **family history,** and **report it**." }], src: "From Table 29.7 and section 29.5 of the chapter.",
    n: `Endometrial cancer risk is raised by obesity, years of cycles without ovulation, estrogen-only therapy in a client who has a uterus, and tamoxifen. Before menopause, the warning sign is bleeding that becomes heavier or more irregular.

Other ovarian symptoms: urinary urgency or frequency, constipation and fatigue. Ovarian cancer is less common but far more often fatal. BRCA1 and BRCA2 changes raise the risk of both ovarian and breast cancer.

Before this slide, ask chapter question 31.` });

  d.part("Breast");
  S({ k: "29.6 Breast lumps", t: "No new lump is assumed to be benign", max: 21, body: [
    { cards: [{ h: "Most lumps are not cancer", c: "accent5", b: ["**Fibrocystic changes:** tender before a period", "**Fibroadenoma:** smooth, firm, moves freely"] }, { h: "Suspicious", c: "accent2", b: ["**Painless, hard, irregular,** does not move freely", "**Dimpling,** nipple pulled in, **pitted skin**", "**Bloody discharge** from one nipple; axillary lump"] }], dot: true },
    { box: "key", h: "Screening in Ontario: ages 40 to 74, for people without symptoms", b: "**A client with a lump needs diagnostic assessment,** not a screening appointment." }], src: "From section 29.6 of the chapter. On screening: Ontario Health (2024).",
    n: `Pain does not rule out cancer. Mastitis is infection: a hot, red, painful area with fever. On darker skin it may look darker, purple or grey-brown. Inflammatory breast cancer can look the same, usually without a lump: report promptly if the signs do not clear with antibiotics.

In Ontario, women, Two-Spirit, trans and non-binary people aged 40 to 74 can book a screening mammogram without a referral; those aged 40 to 49 are encouraged to decide with a provider first. Routine, structured breast self-examination is not taught as a screening test (Klarenbach et al., 2018). Clients are encouraged to know how their breasts normally look and feel, and to report any change promptly.

Tests: diagnostic mammogram and ultrasound; core needle biopsy (check for anticoagulants first; afterward apply pressure and a cold pack, and teach the client to report growing swelling or bleeding); and sentinel lymph node biopsy. If blue dye is used, urine may be blue-green for a day.

About 1 in 10 breast cancers are triple-negative, but about 1 in 5 in women diagnosed under 40 and in Black women (Statistics Canada, 2025). Men can have breast cancer: report any firm lump beneath the nipple in a man.` });
  S({ dark: true, k: "Adaeze Okafor · after a left modified radical mastectomy", t: "The dressing is dry. Is she all right?", max: 20, big: true, body: [
    { table: [["", "2 hours", "4 hours"], ["Heart rate", "84", "**112**"], ["Blood pressure", "128/76", "**104/62**"], ["Respiratory rate", "16", "**22**"], ["Pain", "3", "**6, “tight”**"], ["Drain", "30 mL over 2 hours, serosanguineous", "**140 mL in the past hour, bright red**"], ["Site", "Flat, soft; dressing dry", "**Firm swelling** under the flap; dressing dry"], ["Appearance", "Drowsy; warm hands; lips and nail beds their usual colour", "**Restless; cool hands; nail beds and conjunctivae paler**"]], w: [2.8, 4.6, 5], less: 0 },
    { box: "ask", b: "The order says to call the surgeon if systolic falls below 90. Hers is 104. Do you wait?" }],
    n: `SpO₂ 97%, then 96%. She had her first dose of enoxaparin two hours after arrival.

Answers (chapter questions 3 to 5): no. The rising heart rate is holding the pressure up, so a reading above the parameter does not mean she is stable. The changes that matter are the heart rate, the drain and the firm swelling. Most likely she is bleeding into the surgical site faster than the drain removes the blood. The dressing stays dry because the blood collects under intact skin.

Five minutes after the first report: heart rate 118, blood pressure 98/58, and the resident has not arrived. Stay with her and have a colleague call the rapid response team and the surgeon now (chapter question 7).` });
  S({ k: "29.6 After breast surgery", t: "Look, feel, read the drain, trend the numbers", max: 20, big: true, body: [
    { cards: [{ h: "Notify the surgeon promptly", c: "accent4", b: ["**Swelling, firmness or bruising** spreading", "Drain **suddenly more, bright red, or clots;** or **stopped** with new swelling", "**Above 38.0 °C** with redness or pus", "**Any change in the flap:** colour, warmth, refill"] }, { h: "Call the rapid response team", c: "accent2", b: ["**Hematoma growing quickly,** heart rate rising and blood pressure falling, **even if still above the ordered parameter**", "**Tense swelling, dusky skin flaps**", "**Sudden shortness of breath or chest pain**"] }], dot: true },
    { box: "safety", h: "While help is coming", b: "**Stay. Mark the edge** of the swelling. Vital signs **every five minutes. Hold the next anticoagulant** until there are orders. **Keep fasting. Low blood pressure? Keep in bed. No heat. No pressure bandage** unless the surgeon directs it." }], src: "From section 29.6 of the chapter.",
    n: `Expect orders for a group and screen and a second large-bore IV. Pressure does not control a bleeding vessel under the flaps, and heat widens blood vessels.

Priorities in order: bleeding and hematoma; a working drain, with the bulb compressed, emptied and recorded each shift; the flap after reconstruction; pain, nausea and breathing; arm and shoulder movement; infection and adjustment.

Flap: pale and cool suggests too little arterial blood; dusky and swollen with fast refill suggests blocked venous drainage. Either can destroy the flap within hours. On darker skin, colour change is harder to see: rely more on temperature, firmness, capillary refill and the Doppler signal. For infection on darker skin, look for an area that is darker, purple or grey-brown, and feel for warmth, firmness and tenderness.

Going home: empty the bulb at the same times each day, squeeze it flat before closing the plug, and write down amount and colour. Go to the emergency department if the area swells quickly or becomes tense; the drain suddenly fills with bright red blood; fever with a red, hot wound; one leg swollen and painful; chest pain or sudden shortness of breath.

Before this slide, ask chapter question 6 (RN).` });
  S({ k: "29.6 SBAR", t: "Report the trend, not only the number", max: 20, big: true, body: [
    { table: [["", "What the nurse says about Ms. Okafor"], ["**Situation**", "“… four hours after a left modified radical mastectomy. Her left chest wall is **swelling** and her **drain output has changed**.”"], ["**Background**", "“She is 58, no anticoagulants at home, received her **first dose of enoxaparin … two hours ago**. One closed-suction drain.”"], ["**Assessment**", "“… **140 mL of bright red blood in the last hour** … Heart rate is **112, up from 84;** blood pressure **104/62, down from 128/76** … **I think she is bleeding into the surgical site.**”"], ["**Recommendation**", "“**I need you to assess her now.** … the next enoxaparin dose is on hold pending orders …”"]], w: [2.8, 9.4], less: 0 }], src: "From section 29.6 of the chapter.",
    n: `Full assessment: "The drain put out 30 mL of serosanguineous fluid in the first two hours and 140 mL of bright red blood in the last hour. The area under the lateral flap is firm and larger than an hour ago." Her nail beds and conjunctivae are pale and her hands are cool.

Full recommendation: "I have marked the edge of the swelling, the next enoxaparin dose is on hold pending orders, and I'm repeating vital signs every five minutes. Should we notify the surgeon and draw a complete blood count and group and screen?"

An RPN reports to the charge RN, who then calls the surgical resident.

Outcome: she returned to the operating room that evening, where the bleeding vessel was tied off and the hematoma was removed, and she received one unit of red blood cells. The next morning her heart rate was 82, her chest wall was flat and soft, the drain had produced 40 mL in 8 hours, and her hemoglobin was 104, unchanged on two samples. Ask what best shows the bleeding is controlled (chapter question 8).` });
  S({ k: "29.6 Scope in practice", t: "Stable first day, or not yet predictable?", max: 20, big: true, body: [
    { cards: [{ h: "RPN practice fits", c: "accent5", b: ["**First day after** mastectomy or hysterectomy: **stable, expected drainage, pain controlled**", "PID: **no fever, improving** on oral antibiotics", "**Pessary care,** stable resident"] }, { h: "RN care", c: "accent3", b: ["**First hours** after flap reconstruction", "Suspected **hematoma, sepsis, abscess**", "**Sudden scrotal pain**"] }], dot: true },
    { box: "scope", h: "RPNs consult the RN now for", b: "**Drain** change in volume or colour. **New swelling** at a site. **Vital signs outside** ordered parameters. **Pain increasing. Flap** colour or temperature change. **Positive pregnancy test** with pelvic pain. **New confusion.** Distress about a new diagnosis that needs **more than reinforcement**." }], src: "From the Scope in Practice box in section 29.6. See also College of Nurses of Ontario (2026b).",
    n: `Before taking on any activity, each nurse confirms their authority, their competence and a practice context that supports it.

RPNs also reinforce teaching that has already been started. RN care fits any client whose outcome is not yet predictable. When a client becomes less predictable, the RPN consults and the RN may take over care. Each nurse remains accountable for their own actions.

Before this slide, ask chapter question 9: who is assigned to Ms. Okafor on the second day after surgery, after more than 24 hours of stable findings?` });
  S({ k: "29.6 Endocrine therapy", t: "Five to ten years of endocrine therapy", max: 21, body: [
    { table: [["Medication", "Watch, hold or report"], ["**tamoxifen** [selective estrogen receptor modulator]", "**Hold and notify:** one swollen leg, chest pain, sudden shortness of breath, new neurological signs. **Report abnormal vaginal bleeding**"], ["**anastrozole, letrozole, exemestane** [aromatase inhibitor]", "**Bone loss,** aches: fall and fracture risk. Works only if the **ovaries are not making estrogen**"], ["**goserelin, leuprolide** [GnRH agonist]", "**Injections on schedule:** a late dose lets the ovaries restart. **Confirm contraception**"]], w: [4.6, 7.8], less: 0 },
    { box: "ask", h: "Ask at every visit", b: "“**How many doses did you miss last month,** and what got in the way?”" }], src: "From Table 29.9. Source: Canadian Cancer Society (2024a).",
    n: `Endocrine therapy is for hormone receptor–positive cancer. Expected effects: hot flashes, vaginal dryness, joint aches, and changes in mood and sleep. Systemic menopausal hormone therapy is contraindicated after breast cancer, so hot flashes are treated with non-hormonal options.

Tamoxifen slightly raises the risk of venous thromboembolism, stroke and uterine cancer. Ask the pharmacist to review for interacting medications. Oral anticancer medications are hazardous drugs: follow agency policy for handling.

Other treatment: lumpectomy, usually followed by radiation; mastectomy; chemotherapy; and targeted therapy. Younger adults are referred for fertility preservation before chemotherapy or ovarian suppression begins.

Before this slide, ask chapter question 33.` });
  S({ k: "29.6 Lymphedema", t: "Swelling that can appear years later", max: 20, body: [
    { fig: "f14" },
    { cards: [{ h: "Strongest risks", c: "accent4", b: ["**Axillary dissection, nodal radiation,** BMI 25 or more, **cellulitis**"] }, { h: "Report early", c: "accent2", b: ["**Heaviness, tightness,** tight rings. **Same day: redness, warmth, fever**"] }, { h: "The at-risk arm", c: "accent3", b: ["Follow **policy and preference**. **Never withhold urgent IV access or BP**"] }], dot: false }], src: "Source: Ferguson et al. (2016), for risks. Other points from section 29.6.",
    n: `The photographs run from stage 1 on the left to stage 4 on the right. Early swelling is soft, pits when pressed and goes down when the arm is raised. Later swelling is firm and the skin thickens.

In one large study, blood draws, injections and blood pressure measurements in the at-risk arm, and air travel, were not linked to increased arm volume. Many agencies still direct staff to use the opposite arm when one is available. Never withhold urgent IV access or blood pressure monitoring when the at-risk arm is the only option.

Teach: light activities from the first day, and shoulder exercises daily once the team says to start.

Before this slide, ask chapter question 32.` });
  S({ dark: true, k: "Adaeze Okafor · the morning she goes home · practise in pairs", t: "“I can't look at it yet”", max: 23, body: [
    { quote: "I can't look at it yet. Do I have to see it before I go home?", by: "Ms. Okafor says this quietly while the nurse empties her drain." },
    { box: "ask", h: "Role play", b: "What do you say? Swap roles, then compare. Which words gave her a choice?" }],
    n: `Points to listen for (chapter question 10): she decides when to look, and the nurse offers to be with her. Do not press her, do not promise that it looks better than she expects, and do not pass the decision to her daughter.

The chapter's priority: let the client choose when to look at the surgical site, and be present when they do.` });

  d.part("Male reproductive health");
  S({ k: "29.7 Sudden scrotal pain", t: "Torsion or epididymitis? Think torsion first", max: 21, body: [
    { table: [["", "Testicular torsion", "Epididymitis"], ["**Onset**", "**Sudden,** often waking the client", "**Gradual,** hours to days"], ["**Nausea, vomiting**", "**Common**", "Uncommon"], ["**Fever, pain on urination, discharge**", "Absent", "**Often present**"], ["**Testis**", "**High or sideways**", "Normal position; tender behind"], ["**Cremasteric reflex**", "**Usually absent**", "Usually present"], ["**Treatment**", "**Operating room within hours**", "**Antibiotics**"]], w: [3.8, 4.4, 4.2], less: 0 },
    { box: "key", b: "The features **overlap**. If torsion **cannot be ruled out,** manage as torsion." }], src: "From Table 29.10 and section 29.7 of the chapter.",
    n: `In torsion the spermatic cord twists: the veins block first, then the artery. The cremasteric reflex is the normal rise of the testis when the inner thigh on the same side is stroked. A reflex that is present does not rule out torsion. Torsion pain may be felt in the lower abdomen.

Torsion is more common under age 20 but also occurs in adults. Epididymitis is the most common cause of scrotal pain in adults; chlamydia and gonorrhea are the usual causes in sexually active clients. For an STI cause: ceftriaxone 500 mg IM once plus doxycycline 100 mg twice daily for 10 to 14 days; when bowel bacteria are also likely, levofloxacin is used in place of doxycycline. Reassess after 48 hours. Partners are notified, tested and treated. Supportive care: scrotal support, cold packs and ibuprofen.

Before this slide, ask chapter question 34 (RN).` });
  S({ k: "29.7 Clinical safety", t: "Time is testis: escalate immediately", max: 21, body: [
    { table: [["Cord untwisted", "Within 6 hours", "After 12 hours", "After 24 hours"], ["Testes saved", "**About 90%**", "**About 50%**", "**Fewer than 10%**"]], w: [3, 3, 3, 3.2], less: 0 },
    { steps: ["**Note the exact time** the pain began", "Keep the client **fasting**", "Establish **IV access**", "Give **ordered analgesia** and antiemetic", "Prepare for the **operating room**"], cols: 2 },
    { box: "safety", b: "**Do not wait** for a urinalysis, an ultrasound appointment or the end of triage. **Analgesia does not hide the diagnosis.**" }], src: "Source: Ringdahl and Teague (2006), for the testes saved. Steps from the Clinical Safety box in section 29.7.",
    n: `Escalate for sudden, severe scrotal pain, with or without vomiting, in any client. The times count from the start of the pain.

Practice story: at four in the morning a 19-year-old came from triage with "abdominal pain and vomiting, likely gastroenteritis." He was grey, could not sit still, and walked with his legs apart. The RPN closed the curtain and asked, "Is any of the pain in your testicles?" He nodded. The RPN went straight to the charge RN with an SBAR. The testis was untwisted a little under four hours after the pain began, and he kept it.

Ask the class: which observations made the RPN doubt the triage impression?

Before this slide, ask chapter question 36.` });
  S({ k: "29.7 Testicular cancer", t: "A painless, firm lump, mostly ages 15 to 35", split: .56, max: 21, left: [
    { ul: ["One of the **most curable** cancers", "**Risks:** undescended testis, parent or sibling with it, previous cancer in the other testis", "Ultrasound and blood tumour markers, then **removal through the groin**"] },
    { box: "key", h: "Nursing priorities", b: "**Offer sperm banking** before chemotherapy, radiation or further surgery. **Body image. Years of follow-up.**" }], right: [{ fig: "f15" }], src: "From section 29.7. Sources: Canadian Cancer Society (2021, 2026b, 2026e).",
    n: `The lump is within the testis, or the testis has become larger, harder or heavier. The epididymis, felt as a soft, cord-like structure along the back of each testis, is normal; it is spelled "Epididymus" on the figure.

The testis is not removed through a cut in the scrotum when cancer is suspected, because that may let cancer cells spread into the lymph vessels. One healthy testis normally keeps up testosterone and fertility, and a prosthesis can be placed.

There is no organized screening program. Clients are encouraged to know how their testes normally feel and to report any change promptly. Young adults who feel well, move often or have no primary care provider are at high risk of being lost to follow-up.` });
  S({ k: "29.7 Erectile dysfunction", t: "Ask every client before giving nitroglycerin", max: 22, body: [
    { box: "ask", h: "Ask any client, of any gender", b: "Have you taken a medication for **erections or pulmonary hypertension** in the **past 48 hours**?" },
    { box: "safety", h: "If yes: hold the dose and report it to the prescriber", b: "**sildenafil** or **tadalafil** [phosphodiesterase-5 inhibitor] with **nitroglycerin** [nitrate vasodilator]: **severe, long-lasting hypotension**" },
    { box: "key", h: "An early warning", b: "Penile arteries are small, so erectile dysfunction can appear **before angina**. **Assess cardiovascular risk.**" }], src: "From the Medications box and section 29.7 of the chapter.",
    n: `Tadalafil is long-acting, so ask about the past 48 hours, not only today. Expected effects of these medications: headache, flushing, nasal congestion, indigestion. Report urgently: chest pain during sexual activity; sudden loss of vision or hearing; and priapism, a painful erection lasting more than 4 hours.

Causes of erectile dysfunction: blood vessel disease from atherosclerosis, hypertension, diabetes or smoking; nerve damage; low testosterone; some antihypertensives, antidepressants and opioids; and depression or anxiety. Treatment starts with a sexual history and what can be changed (Domes et al., 2021).

An opening that gives permission: "Many people with this condition notice changes in sexual function. Is that something you would like to talk about?"

Before this slide, ask chapter question 35.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: in pairs, name two situations from today in which a dry dressing or pad would have misled you, and what you would check instead.

For next time: Case 1 and Case 2 online, and the practice questions for sections 29.1 to 29.7.`);
  d.closing(["Allaire", "Canadian Cancer Society. (2021)", "Canadian Cancer Society. (2024a)", "Canadian Cancer Society. (2026b)", "Canadian Cancer Society. (2026e)", "Canadian Partnership Against Cancer. (n.d.)", "Chen", "College of Nurses of Ontario. (2026b)", "Domes", "Ferguson", "Government of Ontario", "Jina", "Klarenbach", "National Advisory", "Ontario Health. (2024", "Pfizer", "Public Health Agency of Canada. (2026b)", "Ringdahl", "Singh, S., Best", "Singh, S. S.", "Statistics Canada", "Yuksel"]);
};
