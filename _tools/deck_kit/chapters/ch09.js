// Chapter 9. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = "Ch09_Cancer_Care_Lecture_Presentation.pptx";
exports.caps = {};
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "reading", topics: ["How a normal cell becomes a cancer, and spreads", "Finding it early, and reading a stage", "How treatments work, and what they harm", "Five emergencies every nurse must recognize"],
    n: `Welcome to Chapter 9. Cancer begins when one cell picks up damage to the genes that govern its growth, survives when it should die, and passes the damage on. The lump a client finds, the fever ten days after chemotherapy and the back pain of a compressed spinal cord all follow from that event, or from its treatment.

Cancer is the leading cause of death in Canada (Canadian Cancer Statistics Advisory Committee, 2025). About 42% of people in Canada are expected to be diagnosed in their lifetime. You will care for people with cancer on every medical and surgical unit.

We follow Marguerite Tremblay, 58, from her pathology report to a fever nine days after chemotherapy. We also meet Daniel Okafor, 34, on the hematology unit.

Timing for two hours: biology, staging and screening, about 35 minutes; treatment, about 30; emergencies, about 45; teaching and wrap-up, about 10.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Explain how a normal cell becomes **cancer**, and spreads", "Read **grade and stage** in plain language", "Teach **risk factors** and Ontario **screening**", "Predict **adverse effects** from how a treatment works", "Recognize and escalate **five emergencies**", "Plan **culturally safe** care and teaching"], cols: 2 }],
    n: `In full, the chapter asks you to: explain how the loss of growth controls turns a normal cell malignant, and how invasion and metastasis cause local and systemic signs; interpret grade, TNM category and stage group and relate them to the goal of treatment; identify modifiable, non-modifiable and social risk factors and apply Ontario's screening criteria; explain how treatments work and apply safe-handling and radiation protection; recognize febrile neutropenia, tumour lysis syndrome, hypercalcemia of malignancy, spinal cord compression and superior vena cava syndrome, and escalate within scope; and plan supportive care and self-management teaching.

Going Deeper boxes are required for RN students and optional for PN students.` });
  S({ dark: true, k: "Mrs. Tremblay · Case 1, after surgery", t: "“pT2 N1 M0”: what does it say?", max: 22, body: [
    { vit: [["Tumour", "2.4 cm", "left breast"], ["Grade", "3"], ["TNM", "pT2 N1 M0"], ["Stage", "IIB"], ["Margins", "Clear"]] },
    { p: "Marguerite Tremblay, 58, had a lumpectomy and a sentinel node biopsy. Her surgeon says the margins are clear. Her oncologist recommends **chemotherapy**." },
    { box: "ask", b: "She asks what N1 means, and why she needs chemotherapy if the margins were clear. What would you say?" }],
    n: `Marguerite Tremblay is a retired teacher from Napanee, Ontario. A screening mammogram through the Ontario Breast Screening Program found the mass. A core biopsy confirmed invasive ductal carcinoma, estrogen receptor positive and HER2 negative.

Plan: four cycles of doxorubicin [anthracycline] and cyclophosphamide [alkylating agent] every three weeks, then paclitaxel [taxane], radiation to the breast, and then letrozole [aromatase inhibitor]. She has an implanted port in her right upper chest. She lives with her husband, Luc, 40 minutes from the regional cancer centre.

Take ideas now. We come back to the answer on the staging slide.

Answers (chapter questions 1 and 2). N1: cancer was found in nearby lymph nodes, and no distant spread was detected. Chemotherapy: "A positive node means some cells may have travelled further. Chemotherapy treats cells too few to see on scans."` });

  d.part("How cancer starts and spreads");
  S({ k: "9.1 From normal cell to cancer", t: "The accelerator sticks, and the brakes fail", split: .54, max: 22, left: [
    { cards: [{ h: "Normal cells", c: "accent5", b: ["Divide only when needed", "Stop when they touch others", "**Die** when damaged"] }, { h: "Cancer cells", c: "accent2", b: ["Keep dividing", "Hide from the immune system", "Grow their own **blood supply**"] }], cols: 1, dot: true }], right: [{ fig: "f2" }], src: "From the introduction and section 9.1 of the chapter.",
    n: `Proto-oncogenes are the accelerator. Tumour suppressor genes are the brakes. At checkpoints, proteins such as p53 stop a damaged cell until it is repaired, or it removes itself (apoptosis).

The sequence. Initiation: DNA is damaged and the damage escapes repair. Promotion: repeated stimulation, such as hormones, chronic inflammation or continued tobacco use, makes the cell multiply; this may still be reversible. Progression: more mutations, and growth becomes irreversible. Then a mass forms, new vessels grow (angiogenesis), and some cells invade and travel.

A cell needs several mutations, gathered over years. This is the main reason cancer is much more common in older adults.

Why this matters at the bedside: bone marrow, the lining of the mouth and gut, and hair follicles divide constantly. Chemotherapy and radiation cannot tell them from cancer cells.

Going Deeper, RN required and PN optional: a proto-oncogene needs only one altered copy. A tumour suppressor gene usually has to lose both. People who inherit one faulty copy, such as BRCA1 or BRCA2, need only one more hit, so they tend to develop cancer younger. Take a three-generation family history and refer for genetic counselling.` });
  S({ k: "9.1 Risk factors", t: "About 4 in 10 cancers can be prevented", max: 22, body: [
    { cards: [{ h: "Cannot change", c: "accent3", b: ["Age", "Inherited genes, family history"] }, { h: "Can change", c: "accent5", b: ["**Commercial tobacco,** alcohol", "Inactivity, weight, sun", "**Radon,** HPV infection"] }, { h: "Social", c: "accent4", b: ["Low income, rural home", "No regular provider", "Racism in care"] }], dot: true },
    { box: "canada", h: "Ask every client", b: "Has your home been tested for **radon**? It is the leading cause of lung cancer in people who do not smoke." }], src: "Sources: Canadian Cancer Society (2019); Health Canada (2018).",
    n: `Also non-modifiable: sex, and previous cancer or precancerous change. Also modifiable: a diet low in fruit and vegetables, and other cancer-causing viruses. Also social: recent immigration and occupational exposures. These bring higher exposure, less access to vaccination and screening, and later diagnosis.

Smoking tobacco is the leading preventable cause.

Radon is a radioactive gas released from soil and rock that collects in basements. The Canadian guideline is 200 Bq/m³. At that level the lifetime risk of lung cancer is about 2% for a person who has never smoked and about 17% for a person who smokes.

HPV vaccination prevents the infection that causes almost all cervical cancer. Ask about it and encourage catch-up.

Discuss chapter question 12: a 61-year-old man smokes, was treated for Hodgkin lymphoma at 28 and has never tested his home of 30 years for radon. His father had colon cancer at 58. What can he change?` });
  S({ k: "9.2 Invasion", t: "Breaking through is what makes it malignant", split: .54, max: 22, left: [
    { cards: [{ h: "Benign", c: "accent5", b: ["Smooth, often in a capsule", "Does **not** spread", "Can still press or block"] }, { h: "Malignant", c: "accent2", b: ["Irregular; **invades** nearby tissue", "Spreads to distant sites", "Feels **hard and fixed**"] }], cols: 1, dot: true }], right: [{ fig: "f3" }], src: "From Table 9.2 and section 9.2 of the chapter.",
    n: `What makes a tumour malignant is its capacity to invade and spread, not its size. Benign tumours usually grow slowly. A benign growth inside the skull can still raise intracranial pressure.

Carcinoma in situ looks fully malignant but has not yet crossed the basement membrane. Invasion is the moment it does. From then on it can reach lymph and blood vessels.

It can ulcerate and bleed, or grow around the bowel, a bronchus or a ureter and block it.

Names: benign tumours usually end in -oma (lipoma), though melanoma and lymphoma are malignant. Carcinomas come from epithelial tissue, sarcomas from connective tissue; leukemias, lymphomas and myeloma from blood-forming tissues.` });
  S({ k: "9.2 Metastasis", t: "Bowel cancer in the liver is still bowel cancer", split: .58, max: 20, left: [
    { table: [["Primary", "Often spreads to", "Listen for"], ["Breast", "Bone, lung, liver, brain", "Bone or **back pain**, dyspnea"], ["Lung", "Brain, bone, liver", "Headache, seizures"], ["Colorectal", "Liver, lung", "Jaundice, ascites"], ["Prostate", "**Bone:** spine, pelvis", "**Back pain, leg weakness**"]], w: [2, 3, 3.2], less: 0 },
    { box: "key", b: "The **tissue it came from** decides the treatment." }], right: [{ fig: "f5" }], src: "From Table 9.4 of the chapter.",
    n: `Cancer spreads by direct extension, through lymph, through blood, and by seeding across a body cavity. The first node that drains a tumour is the sentinel node. If it is free of cancer, the nodes beyond it usually are too.

Venous blood from the bowel drains through the portal vein to the liver, so the liver is the usual first site for colorectal metastases.

More from the table. Breast: right upper quadrant discomfort, headache or confusion. Lung also spreads to the adrenal glands: personality change, bone pain. Colorectal also spreads to the peritoneum. Prostate: pathological fracture, urinary retention. Melanoma: skin, lung, liver and brain; new skin nodules or neurological change.

Practise the words (chapter question 10). A daughter asks, "So does Dad have liver cancer now as well?" Explain it in one or two plain sentences.` });
  S({ k: "9.2 Grade and stage", t: "Grade is how it looks; stage is how far it went", max: 20, body: [
    { fig: "f6" },
    { cards: [{ h: "T: tumour", c: "accent3", b: ["Size and nearby growth"] }, { h: "N: nodes", c: "accent4", b: ["Nearby **lymph nodes**"] }, { h: "M: metastasis", c: "accent2", b: ["**Distant** spread"] }, { h: "Grade", c: "accent6", b: ["High: very abnormal, fast"] }] }], src: "On staging: Canadian Cancer Society (n.d.-e).",
    n: `Stage 0 is carcinoma in situ. Stage I is usually a small tumour confined to its organ. Stages II and III are larger tumours or growth into nearby tissue and nodes. Stage IV has spread to a distant site.

In broad terms, stages I to III are treated with the intent to cure. Stage IV is usually treated to control the cancer and relieve symptoms.

The stage given at diagnosis does not change. If stage II cancer returns in a distant organ years later, it is stage II cancer with metastatic recurrence.

Low-grade tumours look much like normal tissue and tend to grow slowly. High-grade tumours divide quickly and tend to spread early.

Back to Mrs. Tremblay: p means the stage comes from pathology after surgery. T2 is a mid-sized tumour, N1 means nearby nodes, M0 means no distant spread was found, and grade 3 means the cells look very abnormal. Node involvement and high grade both raise the chance that unseen cells have escaped.

Explain each term in plain language, confirm what the oncologist has said, and help her write down questions. Do not offer a prognosis. That conversation belongs to the oncology team.` });

  d.part("Finding it early");
  S({ k: "9.3 How cancer presents", t: "Early cancers often do not hurt", split: .5, max: 22, left: [{ fig: "f7" }], right: [
    { ul: ["Lasts **more than a few weeks,** keeps coming back, or gets worse", "**Weight loss** without trying", "Night sweats, fever without infection", "Bone pain that wakes you at night"] },
    { box: "key", b: "Most people with one of these do **not** have cancer. **Persistence** is what matters." }], src: "From section 9.3 of the chapter.",
    n: `The picture lists seven warning signs with the mnemonic CAUTION. None is specific to cancer. A change that persists needs diagnostic assessment.

Other general signs: fatigue that rest does not relieve, and new lumps or enlarged lymph nodes.

How tumours cause trouble. Blocking: a change in stool, pneumonia that keeps returning in the same lobe, painless jaundice. Pressing: nerve pain, swelling. Bleeding: iron deficiency anemia may be the only clue. Leaking: effusions and ascites.

Tumours also release substances. Fatigue is the symptom reported most often. In cachexia, eating more cannot fully reverse the muscle loss, so do not press a client to "just eat more." Refer early to a dietitian and offer small, frequent, energy-dense meals. Blood clots more easily: assess for one-sided leg swelling, calf pain and sudden dyspnea. SIADH lowers sodium: watch for confusion and nausea. A very low sodium brings a risk of seizures.

Older adults: fatigue, weight loss, anemia and confusion may be put down to aging. Children: pallor, bruising, bone pain, persistent fever or a change in behaviour.

Discuss chapter question 15: who should be seen first? A 59-year-old who smokes, with six weeks of hoarseness and blood-streaked sputum.` });
  S({ k: "9.4 Screening in Ontario", t: "Screening is for people without symptoms", max: 20, big: true, body: [
    { table: [["Cancer", "Who", "Test"], ["Breast", "Women, Two-Spirit, trans and nonbinary people **40 to 74**", "Mammogram, at regular intervals"], ["Cervical", "Anyone with a cervix, **25 or older**, who has ever had sexual contact", "**HPV test,** every 5 years for most"], ["Colorectal", "**45 to 74,** average risk", "**FIT** at home, every 2 years"], ["Lung", "**55 to 80,** smoked tobacco daily for at least 20 years", "Low-dose CT, if a risk assessment confirms"]], w: [2, 6, 4], less: 0 },
    { box: "safety", b: "A lump, or blood in the stool, is a **symptom**. It needs diagnosis, not screening." }], src: "Sources: Ontario Health (n.d., 2024a, 2026); Government of Ontario (2026); Ontario Health (Cancer Care Ontario, n.d.-a, n.d.-b).",
    n: `Other provinces and territories have similar programs with different ages and intervals, so check local criteria.

Breast: people aged 40 to 49 have been able to self-refer since October 8, 2024. No referral is needed. A new lump needs assessment even if a recent screen was normal.

Cervical: most people can stop between ages 65 and 69. The HPV test has replaced the Pap test. Include transmasculine and nonbinary clients who have a cervix. Vaccinated people still need screening.

Colorectal: the starting age was lowered from 50 to 45 on July 1, 2026. Average risk means no first-degree relative with colorectal cancer and no personal history of precancerous polyps or inflammatory bowel disease. People at increased risk are screened with colonoscopy instead. An abnormal FIT should be followed by colonoscopy within eight weeks.

Lung: the 20 years need not be in a row. Combine every referral with an offer of smoking cessation support.

Screening has harms: false positives, false reassurance and finding slow cancers that would never have caused harm. Support informed choice, not pressure.

Try chapter question 11: a 47-year-old with no symptoms and no family history. Which test?` });
  S({ k: "9.4 Canadian context", t: "Screening does not reach everyone equally", max: 22, body: [
    { cards: [{ h: "What gets in the way", c: "accent4", b: ["Distance and travel costs", "No regular provider", "Colonial policy, and **racism in care**"] }, { h: "What you can do", c: "accent5", b: ["Ask; offer an **Indigenous Navigator**", "Make room for **traditional healing**", "Respect **sacred tobacco**"] }], dot: true },
    { box: "canada", h: "Not biology", b: "First Nations people in Ontario have, on average, a **lower chance of surviving** breast, cervical, colorectal and lung cancer." }], src: "Source: Ontario Health (2024b).",
    n: `The comparison is with other Ontarians. First Nations people are also diagnosed younger and at later stages for colorectal and lung cancer. First Nations, Inuit and Métis people take part in screening at lower rates than the general population.

Ask every client whether they identify as First Nations, Inuit or Métis and whether they would like to be connected with an Indigenous Navigator. Navigators work within Ontario's Regional Cancer Programs and help with transportation, accommodation and communication with the care team.

Sacred tobacco is used in ceremony and is not the target of cessation teaching. Ask before assuming what is wanted.

Newcomers, people in rural and remote communities, and trans and nonbinary people also face screening gaps.

Role play chapter question 16: a First Nations woman waited months to come in because of how she was treated at a hospital years ago, and the cancer centre is a three-hour drive away. What do you offer?` });
  S({ k: "9.4 Diagnosis", t: "Only tissue can prove it is cancer", split: .52, max: 22, left: [
    { ul: ["Imaging shows a mass. A **biopsy** names it", "Before: check **platelets, coagulation** and anticoagulants", "After: **firm pressure;** check for bleeding"] },
    { box: "key", b: "Clients remember little of what they are told. Small amounts, **written down,** with a number to call." }], right: [{ fig: "f8" }], src: "From section 9.4 and Table 9.8 of the chapter.",
    n: `The picture shows a bone marrow biopsy. Position the client on their side or prone, and give prescribed analgesia.

The pathologist reports type, grade, margins and markers that guide therapy.

Tumour markers such as PSA, CEA and CA-125 also rise in benign conditions. They mainly follow response to treatment and are not a diagnosis on their own.

Before contrast imaging, check for contrast allergy and creatinine. Before MRI, screen for metal and implants. Before PET/CT, follow fasting instructions and check blood glucose. A normal chest film does not rule out cancer.

In the history, ask for the date of the last treatment. It tells you whether the client is near the low point of their blood counts.

In Ontario's cancer centres, clients rate nine symptoms from 0 to 10 with Your Symptoms Matter. Review the trend.

Discuss chapter question 14: a client's platelets are 62 after a marrow biopsy. What do you do? Keep firm pressure on the site and check the dressing often.` });

  d.part("Treatment");
  S({ k: "9.5 How treatments work", t: "What does it attack, and what else shares that?", max: 20, big: true, body: [
    { table: [["Treatment", "Attacks", "So watch for"], ["Radiation", "DNA, **only where the beam passes**", "Skin changes there; fatigue"], ["Chemotherapy", "**All dividing cells**", "Low counts, sore mouth, diarrhea, hair loss"], ["Hormonal: tamoxifen, letrozole", "Estrogen's signal", "Hot flashes; **clots** (tamoxifen); bone loss (letrozole)"], ["Targeted: trastuzumab", "HER2 receptor", "**Heart** problems: dyspnea, edema"], ["Checkpoint inhibitors: pembrolizumab", "The brake on T cells", "**Inflammation** of skin, bowel, lung, liver, glands"]], w: [3.6, 3.6, 5], less: 0 }], src: "From section 9.5 and Table 9.9 of the chapter.",
    n: `Goals: cure, control or palliation. Know which one applies to each client. Neoadjuvant therapy comes before surgery to shrink a tumour. Adjuvant therapy comes after surgery to destroy cells that may have escaped.

Surgery is the treatment most likely to cure a solid tumour that has not spread. Removing lymph nodes creates a lifelong risk of lymphedema.

Tamoxifen [selective estrogen receptor modulator] also raises the risk of stroke and uterine cancer: report abnormal vaginal bleeding. Hormonal pills are taken for 5 to 10 years, so ask about side effects at every contact. Trastuzumab [HER2-targeted monoclonal antibody]: heart function is tested before and during treatment. Pembrolizumab [PD-1 inhibitor], ipilimumab [CTLA-4 inhibitor].

Chemotherapy to know. Doxorubicin [anthracycline]: heart problems; report dyspnea or edema. Cyclophosphamide [alkylating agent]: bleeding from the bladder lining (hemorrhagic cystitis), so encourage plenty of fluids and frequent voiding. Paclitaxel [taxane]: nerve damage and infusion reactions. For a reaction, stop the infusion, keep the vein open with 0.9% sodium chloride, stay and call for help. Vincristine [vinca alkaloid]: neuropathy, constipation and ileus; little myelosuppression. Fluorouracil and capecitabine [antimetabolites]: diarrhea, mouth sores, hand-foot syndrome. Check the CBC before each cycle; treatment is held when counts are below the protocol threshold.

Going Deeper, RN required and PN optional: CAR T-cell therapy can cause cytokine release syndrome, which begins with fever and can progress to low blood pressure and hypoxia. Confusion, word-finding difficulty, tremor or seizures may follow (Santomasso et al., 2021). Fever after CAR T-cell therapy can be infection or cytokine release, so both are treated until infection is excluded. These clients may come to any emergency department in the weeks afterward.` });
  S({ k: "9.5 Radiation safety", t: "Time, distance, shielding", max: 22, body: [
    { cards: [{ h: "Time", c: "accent3", b: ["Only as long as each task needs"] }, { h: "Distance", c: "accent4", b: ["Stand back; talk from the **doorway**"] }, { h: "Shielding", c: "accent6", b: ["Keep the **lead shield** between you"] }] },
    { box: "safety", h: "A source falls out?", b: "**Never touch it.** Long-handled forceps, lead container, call radiation safety." },
    { box: "teach", h: "External beam clients are not radioactive", b: "Wash gently, use the **approved** moisturizer, and do not wash off skin markings." }], src: "Sources: Centers for Disease Control and Prevention (2026); Canadian Cancer Society (n.d.-d).",
    n: `These rules apply when a client has a radioactive source in place. Wear your dosimeter, follow the posted time limits, and follow agency policy for staff who are pregnant. Children and people who are pregnant usually do not visit while the source is in place.

Brachytherapy uses a sealed source: the client emits radiation while it is in place, but body fluids are not radioactive. Unsealed sources, such as radioactive iodine for thyroid cancer, make urine, saliva and sweat radioactive for a period. The radiation safety officer sets the precautions.

Skin in the treatment field reacts first. On white skin it reddens. On brown or black skin it may darken or look purple. It can become dry and peel, and in skin folds it may break down and weep, with a risk of infection. Wear loose clothing. Protect the area from sun, wind and extreme temperatures. Fatigue builds over the course.

Discuss chapter question 26: a client on brachytherapy is anxious about being alone. How do you support her and stay safe?` });
  S({ k: "9.5 Handling chemotherapy", t: "The drug is in the urine too", max: 22, split: .5, left: [
    { cards: [{ h: "For at least 48 hours after a dose", c: "accent2", b: ["**Two pairs** of chemotherapy-tested gloves", "A **gown**", "Face protection if it may splash"] }], dot: true },
    { box: "key", b: "This is for **everyone** who handles body fluids, linen or equipment." }], right: [
    { cards: [{ h: "Never", c: "accent4", b: ["**Crush or split** oral chemotherapy on the unit", "Disconnect tubing from the bag, unless it is a closed system"] }], dot: true },
    { box: "safety", h: "Vincristine: IV only", b: "**Lethal** if given into the spinal fluid." }], src: "Sources: Kennedy et al. (2022); Cancer Care Ontario (2017).",
    n: `Urine, stool, vomit and sweat contain active drug after treatment. Some drugs, including cyclophosphamide, persist in body fluids for several days.

If a client cannot swallow oral chemotherapy, ask pharmacy for another form. Use gloves to handle solid oral doses.

Know where the spill kit is. A spill needs two pairs of gloves, a gown and face protection, plus respiratory protection if powder or aerosol is present.

Staff who are pregnant, breastfeeding or trying to conceive should be informed of the reproductive risks and offered alternative duties.

Vincristine [vinca alkaloid] is a high-alert drug. Question any single dose above the protocol maximum. It is dispensed in a small-volume infusion bag, not a syringe, to make a wrong-route error harder.

Discuss chapter question 24: he had cyclophosphamide 12 hours ago at the cancer centre, and his urinal needs emptying. What do you put on?` });
  S({ k: "9.5 Vascular access", t: "Blood return first, and stay with the client", split: .54, max: 22, left: [
    { p: "A **vesicant** can blister and kill tissue if it leaks out of the vein." },
    { ul: ["**Confirm blood return** before any chemotherapy", "Aseptic technique, every time", "**Stay** during the infusion"] },
    { box: "safety", h: "Watch for", b: "Burning, stinging, swelling, or loss of blood return" }], right: [{ fig: "f9" }], src: "Sources: Pérez Fidalgo et al. (2012); Cancer Care Ontario (2017).",
    n: `The leak is called extravasation. With vincristine, tissue necrosis can appear days to weeks later.

A central device puts the catheter tip in a large vein, where blood flow dilutes the drug at once. Common devices: a PICC, a tunnelled central venous catheter, and an implanted port like the one in the picture, accessed with a non-coring needle.

Assess the site and limb for redness, swelling, pain or discharge.

Vincristine through a peripheral vein is infused by gravity, not by pump, because a pump keeps infusing after the vein has failed.

The next slide asks what to do first when it leaks.` });
  d.q("q25", { k: "9.5 Check your understanding", t: "What should the nurse do first?", why: [["B", "Stop at once; leave the cannula in for the protocol"], ["Not A", "More vesicant would reach the tissue"], ["Not C", "The protocol needs the cannula; pressure spreads the drug"], ["Not D", "Flushing pushes more drug into the tissue"]],
    na: `Then follow the agency's extravasation protocol and notify the most responsible provider immediately, once the infusion has been stopped.

The site needs follow-up after the event, because tissue death can appear days to weeks later.` });
  S({ k: "9.5 Scope in practice", t: "Who does what in cancer care?", max: 22, body: [
    { cards: [{ h: "RPN", c: "accent3", b: ["**Predictable** clients, such as between cycles with controlled symptoms", "Counts, symptom scores, reinforcing teaching"] }, { h: "RN", c: "accent4", b: ["Gives **systemic treatment,** after a course", "New symptoms at the low point; emergencies"] }], dot: true },
    { box: "scope", h: "RPNs consult immediately for", b: "**38.0 °C or higher,** chills, new confusion, new back pain or leg weakness, bleeding, swelling of the face or arms, or a painful line site." }], src: "Sources: College of Nurses of Ontario (2026); Ontario Health (Cancer Care Ontario, n.d.-d).",
    n: `Consult the RN or most responsible provider.

In Ontario, the provincial standards identify the RN as the appropriate nurse to administer systemic cancer treatment. The RN completes a standardized chemotherapy and biotherapy course, and a competency maintenance course every 24 months. Until the first course is complete, the RN may give systemic treatment only under supervision.

RNs also care for the client receiving a first cycle or a vesicant, and the client on immunotherapy with new diarrhea or breathlessness.

RPNs also give prescribed supportive medications and use hazardous-drug precautions with body fluids.

All the consultation triggers: a temperature of 38.0 °C or higher, chills or rigors, especially within about two weeks of chemotherapy; new confusion, drowsiness or a change in behaviour; new back pain, leg weakness, numbness, or a change in bladder or bowel control; pain, redness or swelling at an infusion or central line site; bleeding, new bruising or petechiae; new swelling of the face, neck or arms, or new shortness of breath; vomiting or diarrhea that is not controlled, or a critical laboratory result.

Consultation changes who directs the care. It does not end the RPN's role.

Discuss chapter question 23: which of four clients is the right assignment for the RPN?` });

  d.part("Complications");
  S({ k: "9.6 Myelosuppression", t: "Ask: when was your last treatment?", max: 20, big: true, body: [
    { table: [["Low", "You see", "You do"], ["**Neutrophils**", "Often **only a fever**: little pus, redness or swelling", "Hand hygiene; check mouth, skin, line; **nothing rectal**"], ["**Platelets**", "Petechiae, bruises, nosebleeds, black stools", "Soft brush; **no IM injections**; long pressure; prevent falls"], ["**Red cells**", "Fatigue, pallor, fast heart, dyspnea", "Pace activity; watch SpO₂; expect transfusion orders"]], w: [2.2, 4.8, 5.4], less: 0 },
    { box: "key", h: "The nadir", b: "Counts are usually lowest **7 to 14 days** after chemotherapy." }], src: "From Table 9.10 of the chapter. On timing: Canadian Cancer Society (n.d.-c).",
    n: `White cells and platelets usually begin to fall 7 to 10 days after treatment and begin to recover on their own 2 to 4 weeks after treatment.

Chemotherapy stops new cells being made in the marrow. Neutrophils and platelets live the shortest time, so they fall first. Red cells live about four months.

Nothing rectal means no rectal temperatures, suppositories or enemas.

With low platelets, use an electric razor, and report a headache or a change in level of consciousness. No ASA or NSAIDs unless the prescriber orders them. Also watch for bleeding gums and blood in the urine.

Teach the client to report fever at once.

Try chapter question 28: platelets are 18. Which findings suggest bleeding? Pinpoint red spots, a black stool, bleeding gums, pink urine, and a new headache with drowsiness.` });
  S({ dark: true, k: "Mrs. Tremblay · Nine days after her second cycle", t: "She “feels off,” and she was shivering", max: 22, body: [
    { vit: [["Temperature", "38.6 °C", "", "bad"], ["Heart rate", "114", "", "bad"], ["Blood pressure", "104/62"], ["Neutrophils", "0.3", "3.0–5.8", "bad"], ["Lactate", "2.9", "0.5–2.5", "bad"]] },
    { p: "She is alert and tired, with **mouth ulcers**. Her chest is clear. Her port site is clean and not red." },
    { box: "ask", b: "She has no cough and her port looks fine. Does that reassure you? What happens next, and how fast?" }],
    n: `Luc brought her to the emergency department. Respiratory rate 22, SpO₂ 95% on room air. Platelets 84. Creatinine 70 (NORMAL).

Answers (chapter questions 3 to 5). No, it does not reassure you. With so few neutrophils she cannot make the usual signs of infection. The fever, the neutrophil count, the fast heart rate and the raised lactate point to febrile neutropenia with early sepsis. The likely source is bacteria from her own mouth, gut or port.

What happened: antibiotics were started, her blood cultures grew a gram-negative bacillus sensitive to the antibiotic, and within 48 hours her heart rate fell from 114 to 84 and her lactate from 2.9 to 1.2. Those two trends are the best evidence that treatment is working (question 8).` });
  S({ k: "9.6 Febrile neutropenia", t: "First antibiotic within one hour of triage", max: 22, split: .5, left: [
    { cards: [{ h: "Febrile neutropenia: temperature", c: "accent2", b: ["Above **38.3 °C** once, by mouth", "Above **38.0 °C** for more than an hour"] }, { h: "And neutrophils are", c: "accent3", b: ["Below **0.5**, or below 1.0 and expected to fall below 0.5 within 48 hours"] }], cols: 1, dot: true }], right: [
    { steps: ["**Call at 38.0 °C,** before the blood count", "**Cultures** first, if quick", "**Antibiotic.** No test delays it", "Fluids; frequent vital signs", "Watch for **shock**"] },
    { box: "safety", b: "Do not give an antipyretic and recheck later." }], src: "Sources: Alberta Health Services (2014); Taplitz et al. (2018).",
    n: `The full definition: a single oral temperature above 38.3 °C, or above 38.0 °C sustained for more than one hour, with an absolute neutrophil count below 0.5, or below 1.0 and expected to fall below 0.5 within 48 hours. Units: × 10⁹/L.

It is the most common oncologic emergency. Notify at 38.0 °C or higher, or for chills or feeling unwell without fever, within about two weeks of chemotherapy; do not wait an hour to see whether the fever lasts. Older adults and clients taking corticosteroids may not mount a fever. Untreated, bacteremia progresses to septic shock within hours.

Blood cultures come from a peripheral vein and from every lumen of any central line. Also expect a CBC with differential, electrolytes, creatinine, a urine culture and a chest radiograph. A rectal examination is avoided.

A common first choice is piperacillin-tazobactam [extended-spectrum penicillin with beta-lactamase inhibitor] with IV fluids.

Call a rapid response for a systolic pressure below 90, new confusion, a respiratory rate above your agency's threshold, mottled skin or falling urine output.

Discuss chapter question 7: triaged at 13:35, orders at 14:10, and the porter arrives to take her for a chest radiograph. What goes first? Cultures and the antibiotic, then the radiograph.` });
  S({ k: "9.6 SBAR", t: "Priya, the RN, calls the hospitalist", max: 20, big: true, body: [
    { table: [["SBAR", "What Priya says"], ["Situation", "“… She has a temperature of 38.6 °C and I am concerned about febrile neutropenia.”"], ["Background", "“… She received her second cycle of doxorubicin … and cyclophosphamide … nine days ago. She has an implanted port and mouth ulcers.”"], ["Assessment", "“Heart rate is 114, up from 88 this morning. … I am concerned she is developing sepsis.”"], ["Recommendation", "“I would like to start the febrile neutropenia order set now … Can you enter the orders and see her in the next 30 minutes? …”"]], w: [2.6, 9.2], less: 0 },
    { box: "ask", h: "Your turn", b: "An RPN took the temperature. Who does what so that the antibiotic is not late?" }], src: "From section 9.6 of the chapter.",
    n: `The rest of the call. Situation: "This is Priya, RN on 4 West, calling about Marguerite Tremblay in room 12." Background: "She is 58, with stage II breast cancer." Assessment: "Blood pressure is 104 over 62, respiratory rate 22, oxygen saturation 95% on room air. She is alert. Her chest is clear and the port site is not red." Recommendation: "cultures from the port and a peripheral site, CBC, lactate and the first antibiotic dose within the hour. ... I will repeat vital signs every 15 minutes and call you sooner if her pressure falls."

Who does what: the RPN stays with the client, repeats vital signs and gathers supplies. The RN completes the assessment, calls the prescriber, accesses the port, draws cultures and gives the antibiotic. The charge nurse adjusts assignments.

Activity: in threes, make the call. The listener says what was missing.` });
  S({ k: "9.6 Nausea, mouth and bowels", t: "Prevent vomiting; do not chase it", max: 22, body: [
    { cards: [{ h: "Nausea", c: "accent3", b: ["Give antiemetics **before** chemotherapy and **on schedule**", "Olanzapine: drowsy, **falls**"] }, { h: "Mouth", c: "accent5", b: ["Look **every day**", "Soft brush, bland rinses"] }, { h: "Bowels", c: "accent4", b: ["Diarrhea: watch fluid and **potassium**", "Vincristine: laxative **from the start**"] }], dot: true },
    { box: "meds", h: "High risk of vomiting? Four drugs", b: "Ondansetron, aprepitant, dexamethasone and olanzapine, together" }], src: "Source: Herrstedt et al. (2024).",
    n: `Ondansetron [5-HT3 receptor antagonist antiemetic]: constipation, headache and a longer QT interval, so low potassium and magnesium are corrected first. Aprepitant [NK1 receptor antagonist] helps most with delayed vomiting. Dexamethasone [corticosteroid]: raised glucose, insomnia, mood change. Olanzapine [atypical antipsychotic]: drowsiness, which raises the risk of falls in older adults.

Vomiting may be acute (within 24 hours), delayed (days 2 to 5) or anticipatory. If a client vomits despite prevention, report it before the next cycle so the regimen can be changed.

Mucositis appears about a week after treatment and, at the nadir, gives bacteria a way in.

Vincristine damages the nerves to the bowel and can cause paralytic ileus.

Hair loss often starts two to three weeks after the first dose and is temporary. Prepare the client in advance.

Peripheral neuropathy: numbness, tingling or burning in a stocking-and-glove pattern. Assess sensation, gait and fall risk before each dose.` });
  S({ k: "9.6 Hand-foot syndrome", t: "Sore, red palms may mean a dose change", split: .5, max: 22, left: [
    { ul: ["Burning, redness, swelling, **peeling** of palms and soles", "Seen with **capecitabine** and fluorouracil", "The dose may be reduced or paused"] },
    { box: "teach", b: "Avoid hot water. Wear soft footwear. Moisturize generously. **Report it early.**" }], right: [{ fig: "f11" }], src: "Source: Canadian Cancer Society (n.d.-d).",
    n: `The picture shows palms after about 10 days of capecitabine [antimetabolite]. On brown or black skin, the palms and soles may darken instead of looking red. It can progress to blistering and limit daily activities.

Inspect palms and soles. Capecitabine is an oral hazardous drug: do not crush it, and handle it with gloves.

Discuss chapter question 29: a client in her second cycle has red, tingling, peeling palms and soles, and walking hurts. What do you do? Report it, because her dose may need to be changed.` });
  S({ k: "9.6 Immunotherapy", t: "New diarrhea? Report it before you treat it", max: 22, body: [
    { cards: [{ h: "Bowel", c: "accent2", b: ["**Diarrhea,** pain, blood in stool"] }, { h: "Lungs", c: "accent3", b: ["Dry cough, breathlessness"] }, { h: "Skin", c: "accent4", b: ["Rash, itch"] }, { h: "Glands", c: "accent6", b: ["Profound fatigue, headache, dizziness"] }], cols: 2 },
    { box: "safety", b: "Diarrhea on a checkpoint inhibitor may be **immune-related colitis**. An antidiarrheal can hide it." }], src: "Source: Schneider et al. (2021).",
    n: `Checkpoint inhibitors such as pembrolizumab release T cells, which can also attack normal organs. The liver can be affected too.

Events may appear weeks or months into treatment, or after it has stopped.

Mild events are monitored. For moderate or severe events, treatment is held and corticosteroids are started. The drug is stopped for good for the most serious.

Ask every client with cancer which type of treatment they are receiving.

Discuss chapter question 31: a man on pembrolizumab has six watery stools a day, and there is a standing order for loperamide. His neutrophils are normal and his potassium is 3.3. What do you do? Report it before an antidiarrheal is given, and report the potassium.` });

  d.part("Metabolic and structural emergencies");
  S({ k: "9.6 Red flags", t: "Know each emergency by its first cue", max: 20, big: true, body: [
    { table: [["First cue", "Think", "Rapid response if"], ["**New back pain**", "Spinal cord compression", "**Sudden inability** to move the legs"], ["**Facial swelling**", "Superior vena cava syndrome", "Stridor, severe dyspnea, confusion, fainting"], ["**Confusion with thirst**", "Hypercalcemia", "Reduced consciousness or dysrhythmia"], ["**Rising potassium,** falling urine output", "Tumour lysis syndrome", "**Potassium 6.0 or more,** ECG changes, tetany, seizure"], ["**Fever** after chemotherapy", "Febrile neutropenia", "Systolic below 90, new confusion, mottled skin"]], w: [3.2, 3.6, 5.2], less: 0 },
    { box: "safety", b: "Any of these first cues in a client with cancer: **notify the provider immediately**." }], src: "From Table 9.11 of the chapter.",
    n: `Rapid response for sepsis also includes a respiratory rate above your agency's threshold and falling urine output. For tumour lysis it also includes any dysrhythmia.

Notify the most responsible provider immediately when: temperature is 38.0 °C or higher, or there are chills or the client feels unwell without fever, within about two weeks of chemotherapy; potassium, phosphate, uric acid or creatinine is rising, or urine output is falling despite fluids; total calcium is above 2.50 mmol/L after correction for albumin, or ionized calcium is high, with symptoms, or there is any new confusion; there is any new back pain, leg weakness, numbness or change in bladder or bowel function; there is new facial swelling, or dyspnea when lying flat; or extravasation is suspected, once the infusion has been stopped.

Who is most at risk. Tumour lysis: leukemia or high-grade lymphoma in the first week. Hypercalcemia: breast, lung, kidney cancer, myeloma, bone metastases. Cord compression: prostate, breast, lung cancer, myeloma. Superior vena cava: lung cancer, lymphoma, central venous catheter.

Drill: call out a cue. Students answer with the emergency and who they call.` });
  S({ dark: true, k: "Mr. Okafor · Case 2, 18 hours into chemotherapy", t: "Cramps, tingling, and tall T waves", max: 22, body: [
    { vit: [["Potassium", "6.4", "was 4.6", "bad"], ["Phosphate", "2.60", "was 1.40", "bad"], ["Calcium", "1.71", "was 2.30", "bad"], ["Creatinine", "212", "was 118", "bad"], ["Urine", "20 mL/h", "for 3 hours", "bad"]] },
    { p: "Daniel Okafor, 34, has **Burkitt lymphoma**, a very fast-growing cancer. He feels sick, his muscles cramp, and his mouth tingles." },
    { box: "ask", b: "One event explains all of these numbers. What is it? Which number is the most dangerous right now?" }],
    n: `Mr. Okafor is an electrician who came in with two weeks of abdominal swelling, night sweats and a 6 kg weight loss. Before treatment his lactate dehydrogenase was 1,850 (HIGH) and his uric acid 610 (HIGH). He has IV fluids at 200 mL/h, allopurinol and continuous cardiac monitoring. Uric acid now 520. The monitor shows tall, peaked T waves.

Answers (chapter questions 17, 20 and 21): tumour lysis syndrome. The potassium is the most dangerous. It climbed from 4.6 to 5.0, 5.6 and 6.4 as his urine output fell from 180 to 20 mL/h, and the peaked T waves mean it needs treatment now. Call the rapid response team.

What happened: six hours after the treatment that the rapid response team ordered, his potassium was 4.9, his T waves were normal and his urine output was 110 mL/h. Emergency treatment may only shift potassium into cells for a while, so continue cardiac monitoring and repeat electrolytes.

The evening before, he told the nurse, "My daughter is three. I keep thinking I might not see her grow up." How would you answer? Name the fear and invite him to say more (question 19).` });
  S({ k: "9.6 Tumour lysis syndrome", t: "Too many cells die at once", max: 22, split: .5, left: [
    { steps: ["Dying cells spill **potassium, phosphate** and nucleic acids", "Nucleic acids become **uric acid**", "Crystals injure the **kidneys**", "All three rise further; **calcium falls**"] }], right: [
    { cards: [{ h: "Prevent it", c: "accent5", b: ["**Fluids before** chemotherapy", "Allopurinol, or rasburicase"] }, { h: "Watch", c: "accent3", b: ["Strict intake and output, daily weight", "**Cardiac monitor,** frequent electrolytes"] }], cols: 1, dot: true },
    { box: "safety", b: "**G6PD deficiency?** No rasburicase." }], src: "Source: Wilson and Berns (2014).",
    n: `High potassium causes dysrhythmias. Low calcium causes tetany and seizures. Hyperkalemia is treated urgently: IV calcium to protect the heart when the ECG has changed, regular insulin [short-acting insulin] with dextrose to move potassium into cells for a time, and dialysis if the kidneys cannot clear it.

It usually develops in the first week after chemotherapy begins, and in very fast-growing cancers it can start before any treatment is given.

Fluids: at least 3 L per day unless contraindicated. Allopurinol [xanthine oxidase inhibitor] blocks new uric acid. Rasburicase [recombinant urate oxidase] breaks down uric acid that has already formed and is used for high-risk clients. In glucose-6-phosphate dehydrogenase (G6PD) deficiency it can cause hemolysis and methemoglobinemia.

Discuss chapter question 18: rasburicase has arrived, but Mr. Okafor's G6PD screen is still "in process." What do you do? Hold the dose and contact the prescriber and the laboratory.

Going Deeper, RN required and PN optional: laboratory tumour lysis syndrome is two or more abnormal values within the same 24 hours, from 3 days before to 7 days after chemotherapy begins, such as potassium 6.0 or higher. It becomes clinical when kidney injury, a dysrhythmia or a seizure is added. IV calcium is reserved for symptomatic hypocalcemia and for hyperkalemia with ECG changes. Dialysis is used when the abnormalities cannot be controlled (Baralo et al., 2023).` });
  S({ k: "9.6 Spinal cord compression", t: "“Like sandbags”: the legs he may not get back", max: 22, split: .46, left: [
    { steps: ["**Back pain:** worse lying down, or band-like", "Legs **weak and heavy**", "**Numbness**", "Bladder and bowel control lost"] }], right: [
    { box: "safety", b: "What clients can do **when treatment starts** is, as a rule, what they keep. Report new back pain **immediately**." },
    { cards: [{ h: "Do now", c: "accent3", b: ["Until the spine is stable: **flat,** aligned, **log-roll**", "Leg strength, sensation, **bladder scan**", "Expect dexamethasone and an urgent MRI"] }], dot: true }], src: "Source: Baralo et al. (2023).",
    n: `Keep the client flat until the spine is known to be stable. Definitive treatment is radiation, surgery or both. Dexamethasone [corticosteroid] is given at once to reduce cord edema. Start a bowel routine, protect the skin and manage pain.

Notify immediately for any new back pain in a client with cancer, and for any leg weakness, numbness or bladder or bowel change.

Practice story, told by Dayo, an RPN. Mr. Petrov, 71, had prostate cancer that had spread to his bones. He asked for something for his back, which felt like a belt pulled tight around his ribs, and said his legs felt "like sandbags." He could not remember when he had last passed urine. Dayo told Karen, the RN. The bladder scan showed 600 mL. Karen called the physician while Dayo kept him flat. He had dexamethasone within half an hour, an MRI that afternoon and radiation the next morning. He walked out with a walker two weeks later.

Ask: which two cues turned a routine request for pain medicine into an emergency? What did Dayo keep contributing?` });
  S({ k: "9.6 Two more emergencies", t: "High calcium, and a blocked great vein", max: 22, body: [
    { cards: [{ h: "Hypercalcemia", c: "accent4", b: ["Thirst, passing a lot of urine, constipation, **confusion**", "Easily blamed on opioids or decline: **measure the calcium**", "IV **isotonic saline**, then drugs that lower calcium"] }, { h: "Superior vena cava syndrome", c: "accent2", b: ["Swollen face and arms, **worse in the morning** or lying flat", "**Raise the head of the bed;** oxygen as prescribed", "Where possible, no BP, needles or IVs **in the arms**"] }], dot: true }], src: "Source: Baralo et al. (2023).",
    n: `Hypercalcemia. Many tumours release a hormone-like protein (PTHrP) that pulls calcium from bone. The kidney cannot concentrate urine, so the client dries out and the calcium rises further. Total calcium reads falsely low when albumin is low, so ask for an ionized or corrected calcium. Also nausea, muscle weakness, dysrhythmias and coma. Calcitonin acts within 4 to 6 hours but lasts only two to three days. A bisphosphonate such as zoledronic acid takes 2 to 4 days and is avoided when kidney function is severely reduced. Furosemide is used only after volume has been restored.

Discuss chapter question 13: lung cancer, two days of confusion, constipation and thirst, calcium 3.42.

Superior vena cava syndrome. Usually caused by lung cancer or lymphoma, but about 40% of cases have a non-malignant cause, including clotting around a central venous catheter. Also distended neck and chest wall veins, headache, cough and dyspnea. Stridor, confusion and fainting are life-threatening. Keep the client calm. Avoid using the arms where possible. Treatment: a stent, radiation or chemotherapy, or anticoagulation or catheter removal for a clot.

Try chapter question 34: a puffy face each morning and a tight shirt collar.` });

  d.part("Living with cancer");
  S({ k: "9.7 Client teaching", t: "Going home after chemotherapy", max: 22, body: [
    { cards: [{ h: "Fever is an emergency", c: "accent2", b: ["**Above 38.3 °C,** or above 38.0 °C for over an hour", "Call, or go to emergency. **Say you are on chemotherapy**", "**No acetaminophen or ibuprofen** before you are seen, unless your team says so"] }, { h: "Same day", c: "accent4", b: ["Back pain. **Weak legs, or cannot pass urine: emergency**", "Swollen face, sore line, **breathlessness**"] }, { h: "At home", c: "accent5", b: ["Soft toothbrush", "Flush **twice**, lid down, **at least 2 days**"] }], dot: true }], src: "From the Patient Education box in section 9.7 of the chapter.",
    n: `Call the number on the fever card or go to the emergency department. Do not take acetaminophen or ibuprofen for the fever before being seen, unless the cancer team has said to.

Also the same day: a swollen arm, redness at the line or port, and diarrhea if receiving immunotherapy. If the legs become weak or numb, or the client cannot pass urine, they do not wait: they go to the emergency department.

Call for a nosebleed that will not stop, blood in urine or stool, black stools, or new bruises, or tiny red, purple or dark spots on the skin or inside the mouth. Call if mouth sores stop you eating or drinking, if you vomit more than once, or cannot keep fluids down for a day.

Counts are lowest about one to two weeks after each treatment. Wash hands often, stay away from people who are ill, and follow the food safety advice given. Take anti-nausea medicine as scheduled, even if you feel well.

For at least two days, close the lid and flush twice, and have caregivers wear gloves for soiled laundry, washed separately.

Teaching is complete when the client can say, without prompting, what temperature counts as a fever, what they will do, and which number they will call. Role play it with Mrs. Tremblay and Luc.` });
  S({ k: "9.7 Whole-person care", t: "A palliative approach starts at diagnosis", max: 22, split: .5, left: [
    { cards: [{ h: "It means", c: "accent5", b: ["Symptoms, function and **what matters**", "**Alongside** cancer treatment"] }, { h: "It does not mean", c: "accent2", b: ["Treatment has stopped", "Only end-of-life care"] }], cols: 1, dot: true }], right: [
    { box: "judgment", h: "When a client voices fear", b: "**Invite them to say more,** and listen. “Stay positive” closes the conversation." },
    { box: "key", h: "Years later", b: "Ask **what treatment** they had, and when. Late effects can explain a new finding." }], src: "From section 9.7 of the chapter.",
    n: `Starting early gives the client time to consider what they would want if the cancer progresses, to name a substitute decision-maker and to take part in advance care planning. Chapter 10 covers this in detail.

Late effects: lymphedema, neuropathy, heart or lung damage, early menopause and infertility, bone loss, cognitive changes and second cancers. Discuss fertility preservation before treatment begins.

Nursing priorities in order: detect and escalate life-threatening change; prevent infection; prevent injury from bleeding and falls; keep treatment safe; control the symptoms the client finds most troublesome; maintain nutrition, hydration and function; support coping, relationships, sexuality and body image; teach self-management; clarify goals of care.

Prognosis is discussed by the oncology team. Use a 0-to-10 symptom score at least daily and review the trend.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: cover the slide. In pairs, name the first cue of each emergency, and who you would call.

For next time: Case 1 and Case 2 online, and the practice questions.`);
  d.closing(["Alberta Health", "Baralo", "Canadian Cancer Society. (2019", "Canadian Cancer Society. (n.d.-c)", "Canadian Cancer Society. (n.d.-d)", "Canadian Cancer Society. (n.d.-e)", "Canadian Cancer Statistics", "Cancer Care Ontario", "Centers for Disease", "College of Nurses", "Government of Ontario", "Health Canada", "Herrstedt", "Kennedy", "Ontario Health. (2024a", "Ontario Health. (2024b)", "Ontario Health. (2026)", "Ontario Health. (n.d.)", "Ontario Health (Cancer Care Ontario). (n.d.-a)", "Ontario Health (Cancer Care Ontario). (n.d.-b)", "Ontario Health (Cancer Care Ontario). (n.d.-d)", "Pérez", "Santomasso", "Schneider", "Taplitz", "Wilson"]);
};
