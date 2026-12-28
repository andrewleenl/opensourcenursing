// Chapter 2. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = "Ch02_Equity_Cultural_Safety_Indigenous_Health_Lecture_Presentation.pptx";
exports.caps = { f2: "One way of picturing the determinants of health: individual behaviour 38%, social circumstances 23%, genetics and biology 21%, medical care 11%, physical environment 7%." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f7", topics: ["How social conditions become disease", "First Nations, Inuit and Métis peoples: identity, rights and coverage", "How bias turns into a missed diagnosis, and how to interrupt it", "Cultural safety at the bedside, for every client"],
    n: `Welcome to Chapter 2. It treats equity, racism and colonialism as clinical subjects, because they change what you assess, what you suspect and what you do.

Content note. We will talk about residential schools, the deaths of children, racism in hospitals and violence against Indigenous women. Some students will meet this history for the first time; others carry it in their own families. Anyone may step out at any time.

Support: the Hope for Wellness Help Line, 24 hours, 1-855-242-3310. The National Indian Residential School Crisis Line, for survivors and their families, 1-866-925-4419.

Two clients run through the class: Daniel, in the emergency department, and Leah, who has been flown south for tuberculosis care.

Timing for two hours: equity and biology, about 25 minutes; peoples, rights and history, about 30; racism in health care and Daniel's case, about 35; cultural safety and care across populations, about 30.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Tell **equality from equity**", "Describe the rights and coverage of **First Nations, Inuit and Métis**", "Explain how **colonial history** shapes care today", "Recognize **racism** and biased shortcuts", "Apply **cultural safety**", "Plan **equity-oriented care**"], cols: 2 },
    { box: "life", h: "Content note", b: "**Hope for Wellness Help Line, 24 hours: 1-855-242-3310**" }],
    n: `Give the content note aloud and pause.

The National Indian Residential School Crisis Line for survivors and their families is 1-866-925-4419.

Going Deeper content is required for RN students and optional for PN students.

We will discuss residential schools, the deaths of children, racism in hospitals and violence against Indigenous women. Take breaks when you need them.

The outcomes in full include how chronic stress, including racism, can lead to disease; how bias turns into missed diagnoses; cultural humility and trauma- and violence-informed care; and interpreters, social needs, escalation, and work divided between RPN and RN.` });
  S({ dark: true, k: "Daniel · 1500, emergency department", t: "“Probably intoxicated. He smells of alcohol.”", max: 22, body: [
    { vit: [["Temperature", "36.1 °C"], ["Heart rate", "114"], ["Blood pressure", "148/86"], ["Resp. rate", "18"], ["SpO₂, room air", "97%"], ["Glasgow Coma Scale", "13"]] },
    { p: "Cree man, 56, with **type 2 diabetes**. Drowsy, slurred speech. Skin **cool and wet**, lips and nail beds pale, hands **tremulous**. Nothing to eat since 0600." },
    { box: "ask", b: "A staff member says, “Another one from up north who's had a few.” What does that do to his care? What do you check first?" }],
    n: `Give pairs two minutes. Do not confirm the answer yet; Daniel returns in section 2.5.

Points to draw out (chapter questions 1, 2 and 5): the comment anchors the team on intoxication, prompted by a stereotype. Cool, wet skin, tremor and a heart rate of 114 are adrenergic signs that are not typical of uncomplicated alcohol intoxication. A capillary glucose comes first, because hypoglycemia is dangerous, quick to confirm and quick to treat.

His Glasgow Coma Scale is E3, V4, M6. Pupils are 3 mm, equal and reactive.

More about Daniel: he is from a fly-in First Nation in northern Ontario and flew south for an eye appointment. He has had diabetes for 14 years, and has chronic kidney disease. He takes gliclazide [sulfonylurea], metformin [biguanide] and insulin glargine [long-acting insulin analogue]. He has a small abrasion on his forehead. He had "a couple of beers" at noon, and no money for lunch.` });

  d.part("Why equity is clinical");
  S({ k: "Introduction", t: "Same diagnosis, different outcome", max: 22, body: [
    { table: [["Life expectancy at birth, 2016 to 2021", "Years"], ["Non-Indigenous people", "85.0"], ["Métis", "80.5"], ["First Nations, registered or treaty status", "74.0"], ["Inuit", "71.9"]], w: [6, 2], less: 0 },
    { box: "key", b: "None of these gaps is explained by genetics, **so they can be changed**." }], src: "Source: Statistics Canada (2025).",
    n: `Two clients can share the same diagnosis, laboratory values and prescription. One recovers at home; the other is readmitted within the month. The difference often lies in income, housing, access to a regular provider, discrimination and the history a family carries.

The numbers carry a history too, because research has often been done on communities rather than with them. The First Nations principles of OCAP (ownership, control, access and possession) assert that First Nations own and control data about their communities.

Words: "Indigenous peoples" is the collective term for First Nations, Inuit and Métis. Use the specific name, such as Cree or Atikamekw, when you know it. Inuit is already plural; one person is an Inuk.

The gaps come from living conditions and from the way health systems treat people. In 2024, about 1 in 4 First Nations people living off reserve and Inuit reported unfair treatment, racism or discrimination from a health care professional in the previous 12 months.` });
  S({ k: "2.1 Equity and equality", t: "Equal care is not always safe care", split: .5, max: 22, left: [{ fig: "f1" }], right: [
    { cards: [{ h: "Equality", c: "accent3", b: ["Everyone gets the **same resource**"] }, { h: "Equity", c: "accent5", b: ["People get **what they need** to reach the same outcome"] }], cols: 1 },
    { box: "key", b: "A **health inequity** is a difference that is avoidable and unfair." }],
    n: `A health inequality is any measurable difference in health between groups. An inequity is one that is avoidable and unfair.

Canadian courts use the term substantive equality for equality of outcome. It is the legal principle behind Jordan's Principle, which we reach shortly.

Ask: what would the third box look like on your unit? Get concrete examples: a longer visit, a phone interpreter, a ride home.

Example of equality: the same 10-minute discharge talk for everyone. Example of equity: a client who speaks Inuktitut, lives 1,500 km away and has no drug coverage needs an interpreter, longer teaching, a confirmed medication supply and a call to the home community's health centre.` });
  S({ k: "2.1 Social determinants of health", t: "The hospital is a late stop on a long road", split: .5, max: 22, left: [{ fig: "f2" }], right: [
    { steps: ["**Structures** set the rules", "**Social position** gives power", "**Exposures** differ", "**Biology** changes", "**Consequences** differ"] },
    { box: "safety", h: "The trap", b: "Before you say “eat better,” ask whether the client can afford food." }], src: "The percentages are estimates from one model.",
    n: `Medical care is 11 percent of this model. The hospital is a late stop.

Asking a client to "eat better" without asking whether they can afford food treats a structural problem as a personal failing.

Reading and Wien (2009) describe Indigenous health determinants at three levels: distal (colonialism, racism, self-determination), intermediate (health and education systems) and proximal (income, food, housing).

The Public Health Agency of Canada lists twelve determinants, including income, education, childhood experiences, access to health services, gender, culture, and race and racism.

The social gradient: health improves step by step with each increase in income or education, not only at the bottom. So inequity touches most of the clients you will see.

For Indigenous peoples, language, connection to land, traditional foods and medicines, and community control over services are health determinants, not lifestyle extras.

Intersectionality (Crenshaw, 1989): social positions overlap and interact rather than simply add up.

The road in more detail. Structures: colonial laws, economic policy. Social position gives groups more or less power. Exposures: housing, water, food, discrimination. Biology: chronic stress and inflammation. Consequences: later diagnosis, longer waits, harder recovery. Individual behaviour is the largest slice of the model, but circumstances shape behaviour.` });
  S({ k: "2.2 Biological embedding", t: "How chronic stress becomes disease", max: 24, body: [
    { steps: ["**Constant threat:** poverty, violence, discrimination", "**Stress hormones stay high,** and blood pressure rises", "**Cortisol** reduces insulin sensitivity", "**Low-grade inflammation** speeds up atherosclerosis", "**Disease comes earlier**"] },
    { box: "key", h: "Allostatic load", b: "The wear and tear of an over-used stress response" }], src: "On allostatic load: McEwen (1998).",
    n: `Normal first: the brain judges a threat, the sympathetic-adrenal-medullary response raises heart rate, blood pressure and glucose within seconds, and the hypothalamic-pituitary-adrenal response releases cortisol over minutes. When the threat passes, negative feedback switches it off.

Cortisol also promotes glucose production and fat storage around the organs. Adrenaline and noradrenaline raise heart rate, vascular resistance and renin release.

Weathering (Geronimus, 1992): repeated adversity and discrimination speed up biological aging, so chronic diseases can appear a decade or more earlier in some groups.

Adverse childhood experiences: the more categories a person lived through, the higher their later risk of heart, lung and liver disease and cancer (Felitti et al., 1998).

Diseases that come earlier: hypertension, type 2 diabetes, coronary artery disease, depression. At the bedside you see blood pressure that is hard to control, rising HbA1c, slow wound healing, frequent infections and fatigue. Unsafe housing is another constant threat. C-reactive protein rises with inflammation.

What this changes in your assessment. High blood pressure at 34 is not too young to worry about. Type 2 diabetes in Indigenous youth is not rare: screen earlier and more often, with the same treatment targets as for everyone (Crowshoe et al., 2018). In children, stomach aches, poor sleep or behaviour changes may point to food insecurity or unstable housing. For Elders who attended residential schools or Indian hospitals, locked doors, set schedules or being washed by strangers can trigger fear, which staff may misread as confusion.` });

  d.part("Peoples, rights and history");
  S({ k: "2.3 First Nations, Inuit and Métis", t: "Three distinct peoples. Ask, do not assume", max: 20, body: [
    { table: [["Topic", "First Nations", "Inuit", "Métis"], ["Homelands", "South of the Arctic; more than 600 First Nations", "Inuit Nunangat, four regions", "Historic Northwest"], ["Federal benefits (NIHB)", "If registered", "If recognized", "**Not eligible**"], ["Children", "Jordan's Principle", "Inuit Child First Initiative", "Provincial or territorial programs"], ["Ask about", "Home community and Nation", "Interpreter, escort, country food", "Identity; provincial benefits"]], w: [2, 3.4, 3.2, 3.2], less: 0 },
    { box: "canada", b: "You may not know that a client is Métis **unless you ask respectfully**." }], src: "This is Table 2.2 of the chapter.",
    n: `"Indigenous" is not one ethnicity or one culture. Canada has more than 600 First Nations, more than 70 Indigenous languages and four regions of Inuit Nunangat (Statistics Canada, 2022).

The Indian Act, first passed in 1876, still defines who the government recognizes as status Indians. Many First Nations people do not have status, and many live off reserve, often in cities.

Do not read the whole table aloud. Ask one group per column to find the one thing they would do on admission.

Table 2.2 of the chapter has more. Legal relationships: Indian Act status and historic and modern Treaties for First Nations; a land claim agreement for each Inuit region; for Métis, recognition in the Constitution, with self-government agreements emerging. For Inuit clients, ask which Inuit language or dialect the client speaks and book a trained interpreter for it, and confirm the escort and return travel. For First Nations clients, check NIHB and medical travel early. The client chooses whether to say.` });
  S({ k: "2.3 Treaties and homelands", t: "Whose land, and how far from home?", split: .5, max: 20, left: [{ fig: "f3" }, { p: "**Treaty 6 (1876)** has the “medicine chest” clause." }], right: [{ fig: "f4" }, { p: "In 2024, **40%** of Inuit had travelled outside their community for health care." }], src: "Source: Statistics Canada (2025).",
    n: `The eleven Numbered Treaties were signed between 1871 and 1921. First Nations understand Treaties as sacred, ongoing relationships of sharing, not one-time land sales.

Inuit Nunangat has four regions: the Inuvialuit Settlement Region, Nunavut, Nunavik and Nunatsiavut. Many Inuit clients in southern hospitals have been flown in alone or with one escort.

Ask: which Treaty covers the place where you are sitting? Not every part of Ontario is covered by a Numbered Treaty. Have students look it up.

Many First Nations read the medicine chest clause as a Treaty right to health care. The 40% is for the previous year, and more than half of those Inuit travelled over 1,500 km.` });
  S({ k: "2.3 Who provides and pays for care", t: "Clients fall into the gaps between governments", max: 24, body: [
    { cards: [{ h: "Provinces, territories", c: "accent3", b: ["Hospital and physician services for **all**"] }, { h: "Federal government", c: "accent3", b: ["**NIHB** for registered First Nations and recognized Inuit"] }, { h: "Indigenous governments", c: "accent3", b: ["More services run by communities"] }] },
    { box: "canada", h: "Jordan's Principle", b: "First Nations children get the services they need **when they need them**. The payment dispute is settled afterward." }], src: "Sources: Indigenous Services Canada (2019, n.d.).",
    n: `For you, this means that a First Nations child's discharge should never be delayed because no one knows who will pay for a wheelchair, a therapist or a home nursing visit. Help the family submit a request under Jordan's Principle. Start it as soon as the need is known: since February 2025, every request needs a letter of support that shows how the item meets the child's unmet need (Indigenous Services Canada, 2025).

Requests for Inuit children go through the Inuit Child First Initiative.

NIHB medical transportation can include an escort. First Nations clients without registered status, and Métis clients, are not eligible for NIHB. Recognized Inuit are eligible.

UNDRIP affirms Indigenous peoples' rights to self-determination, to their traditional medicines and to the highest attainable standard of health.

NIHB covers needed drugs, dental, vision, supplies, counselling and medical travel that other plans do not cover. The federal government also provides primary care and public health in many First Nations communities.

Jordan River Anderson, of Norway House Cree Nation, died in hospital without ever living at home, because two governments disputed who should pay for his home care. Jordan's Principle now requires that First Nations children, on and off reserve, get the products, services and supports they need when they need them.` });
  S({ k: "2.4 Colonial history · Content note", t: "This history is not over", split: .5, max: 20, left: [{ fig: "f5" }], right: [
    { cards: [{ h: "Residential schools", c: "accent2", b: ["Over 150,000 children. Thousands died."] },
      { h: "Indian hospitals, 1936 to 1981", c: "accent2", b: ["33 segregated hospitals. Nurses worked in them."] },
      { h: "Child welfare", c: "accent2", b: ["**53.8%** of children in foster care are Indigenous (2021)."] }], cols: 1 }], src: "Sources: Truth and Reconciliation Commission of Canada (2015a); Passafiume (2025); Statistics Canada (2022).",
    n: `Repeat the content note and slow down. Give the class a moment with the photograph before you speak.

Residential schools ran from the late 19th century until the last federally supported schools closed in the late 1990s. The stated purpose was assimilation. In May 2021, Tk'emlúps te Secwépemc announced that ground-penetrating radar had found what are believed to be the unmarked graves of children at the former Kamloops school. The first figure given was 215. The report released that July described about 200 places in the ground that strongly suggest burials, which further investigation is needed to confirm.

In the Sixties Scoop, which began in the 1950s and lasted for decades, thousands of Indigenous children were adopted into non-Indigenous homes.

Poverty, poor housing and intergenerational trauma, not a lack of love, drive many removals today. This is why a parent may fear that any contact with the health system will lead to losing a child.

In the schools, children were forbidden to speak their languages, poorly fed and exposed to tuberculosis; many were abused. Because nurses worked in the hospitals, the profession shares in this history. In 2021, Indigenous children were 7.7% of children aged 14 and under, but 53.8% of children in foster care.` });
  S({ k: "2.4 Intergenerational trauma", t: "Distrust can be a rational response", max: 22, body: [
    { steps: ["**Removal and harm**", "**Disrupted parenting models**", "**Coping under strain**", "**Adversity** in the next generation", "**Distrust** of institutions", "**Healing:** language, land, ceremony"], cols: 2 },
    { box: "safety", h: "Consent that affects fertility", b: "Voluntary, informed, in the client's language. **Never during labour or under duress.**" }], src: "Source: Senate of Canada (2022).",
    n: `A client who refuses admission, leaves before treatment ends or becomes frightened when a door is locked may be reacting to what happened to them or their parents in an institution that called itself a school or a hospital.

If you witness consent for a tubal ligation, a hysterectomy or any procedure affecting fertility, you help make sure that the consent is valid. If the discussion starts in labour, advocate for delaying it (chapter question 32).

End on step 6. The cycle can be broken.

The steps in full: loss of family, language and identity; survivors grew up without family life; higher risk of depression, substance use and family violence; adversity has biological effects; families learn, accurately, that institutions have caused harm, so they avoid or delay care. Healing: communities reclaim language, ceremony, land and control of services, and cultural continuity protects health. Coerced sterilization of Indigenous women continues in Canada.` });
  S({ k: "2.4 Truth and Reconciliation Commission", t: "Seven health Calls to Action, and your part in them", max: 20, min: 14, big: true, body: [
    { table: [["Call", "What it asks", "Your part"], ["18", "Acknowledge the effect of past policy", "See gaps as results of policy, not biology"], ["19", "Set goals and report every year", "Support quality work"], ["20", "Meet Métis, Inuit and off-reserve needs", "Do not assume federal coverage"], ["21", "Fund healing centres", "Know them, and refer"], ["22", "Use Indigenous healing practices on request", "Support ceremony and Elders"], ["23", "More Indigenous professionals; training for all", "Take part in training"], ["24", "A required course for nursing and medical students", "Learn this history, and apply it"]], w: [.8, 5.6, 5], less: 0 }], src: "Source: Truth and Reconciliation Commission of Canada (2015b).",
    n: `The Commission issued 94 Calls to Action in 2015. Calls 18 to 24 address health.

Call 24 asks that medical and nursing students take a course on Indigenous health, history and rights.

September 30 is the National Day for Truth and Reconciliation, also called Orange Shirt Day. Indigenous leaders are clear that remembrance does not replace changing how care is delivered.

Ask: choose one call. What could you do about it on your next clinical shift?

Call 24 asks for a course on Indigenous health, history and rights.` });

  d.part("Racism and missed diagnoses");
  S({ k: "2.5 Racism in health care", t: "Racism works at several levels at once", max: 22, split: .4, left: [{ stat: "84%", b: "of Indigenous respondents in British Columbia had experienced discrimination in health care." }], right: [
    { cards: [{ h: "Interpersonal", c: "accent2", b: ["A slur, a joke, one client's pain believed less"] }, { h: "Institutional", c: "accent2", b: ["A rule that limits escorts"] }, { h: "Internalized", c: "accent2", b: ["“People like me” expect less from care"] }], cols: 1 }], src: "Source: Turpel-Lafond (2020).",
    n: `Try chapter question 31 aloud. Which level is each one? A nurse makes a joke about a First Nations client (interpersonal). A travel rule means Elders often fly to hospital alone (institutional). A client says "People like me are always a bother" (internalized). Every discharge plan assumes a car and a phone (institutional).

The level guides the response: speak up about a comment, change a policy, and build trust with a client who expects little.

No single person has to intend harm for a policy to cause it.

The 84% comes from the In Plain Sight review. Indigenous-specific racism often assumes that a client is intoxicated, drug-seeking, a poor parent or non-compliant. Institutional, or systemic, racism is built into policies that look neutral, such as discharge plans that assume a car and a phone. Internalized racism: a person absorbs negative stereotypes about their own group.` });
  S({ k: "2.5 Content note: deaths in hospital", t: "Two preventable deaths", max: 22, body: [
    { cards: [{ h: "Brian Sinclair, Winnipeg, 2008", b: ["A blocked urinary catheter. He waited **34 hours**. No nurse or physician assessed him."] },
      { h: "Joyce Echaquan, Joliette, 2020", b: ["She filmed staff making **racist remarks**. She reported palpitations, and was given sedatives."] }] },
    { box: "canada", h: "Joyce's Principle", b: "Fair access, without discrimination, to health and social services." }], src: "Sources: Provincial Court of Manitoba (2014); CBC News (2021); Council of the Atikamekw of Manawan and Council of the Atikamekw Nation (2020).",
    n: `Say their names. Pause.

Then ask the clinical question: which nursing assessment, done on time, could have changed each outcome?

Brian Sinclair's death shows how a person can become invisible when assumptions replace assessment. For Joyce Echaquan, palpitations were a warning sign, and being restrained may have worsened her condition.

Brian Sinclair was 45. He spoke to a triage aide when he arrived, but he was never triaged. No nurse or physician assessed him, even after he vomited and other people in the waiting room raised concerns with staff. He died of a treatable bladder infection, and the inquest judge wrote that he did not have to die.

Joyce Echaquan was an Atikamekw mother of seven. Staff wrongly assumed drug withdrawal, and gave sedatives instead of further tests. The coroner found that racism contributed, and that her death could have been prevented.

Joyce's Principle seeks to guarantee every Indigenous person fair access, without discrimination, to health and social services, and to the best possible health.` });
  S({ k: "2.5 How bias becomes a missed diagnosis", t: "Six steps from a stereotype to harm", max: 24, body: [
    { steps: ["**A stereotype** is activated", "**Anchoring** on the first explanation", "**Confirmation bias**", "**Overshadowing** by a label", "**Premature closure:** checks are skipped", "**Harm** from the real problem"], cols: 2 },
    { box: "judgment", h: "The answer is structure, not guilt", b: "Assess everyone systematically, and ask: **“What else could this be?”**" }],
    n: `Very few health professionals mean to give worse care to Indigenous clients. Bias works below intention, through the same shortcuts that make busy clinicians efficient.

The clinical judgment model interrupts it. Recognize cues: list the findings that do not fit the first impression. Prioritize hypotheses: rank by danger, not by familiarity.

Ask: go back to Daniel's triage. Which steps have already happened?

The steps in full. A stereotype is activated by an appearance, an address, a smell of alcohol or a label in the chart. The first explanation that fits becomes the working diagnosis. New findings are bent to fit. A known label hides a new problem. Vital signs, glucose and neurological checks are skipped. The real problem may be hypoglycemia, sepsis, a head injury or a stroke. Repeated vital signs and routine point-of-care testing protect every client.` });
  S({ k: "2.5 Often mislabelled as intoxication", t: "What it could be, and what you do", max: 20, min: 14, big: true, body: [
    { table: [["What you see", "It could be", "What you do"], ["Confused, sweaty, unsteady; diabetes", "Hypoglycemia", "Glucose **immediately**"], ["Drowsy, vomiting, unequal pupils after a fall", "Bleeding in the head", "Glasgow Coma Scale, pupils; notify the MRP **urgently**"], ["Facial droop, arm weakness, speech difficulty", "Stroke", "Stroke screen; time last seen well; stroke protocol"], ["Confusion with fever or hypothermia", "Sepsis", "Full vital signs, sepsis screen; escalate"], ["Deep, rapid breathing, fruity breath", "Diabetic ketoacidosis", "Glucose and ketones; report immediately"], ["Restless, confused, low SpO₂", "Low blood oxygen", "Assess; oxygen per order and protocol; report"]], w: [4.4, 2.8, 5], less: 0 }], src: "MRP: most responsible provider. This is Table 2.4 of the chapter.",
    n: `This is the most useful table in the chapter. Suggest that students keep a photo of it. Table 2.4 in the chapter has two more rows. Opioid toxicity: slow or shallow breathing and pinpoint pupils; give naloxone [opioid antagonist] per order or directive and stay with the client. Alcohol withdrawal and thiamine deficiency: use a withdrawal scale as ordered, and expect a benzodiazepine and thiamine [vitamin B1].

Try chapter question 29. A 48-year-old man is brought in after an assault and smells of alcohol. At 2100 his Glasgow Coma Scale is 14, pupils equal, glucose 6.2 mmol/L. At 2300 it is 12, he has vomited twice, and the right pupil is 5 mm and sluggish, the left 3 mm and brisk. What is it? (Rising intracranial pressure from bleeding.) What do you do? (Notify the MRP urgently with SBAR, and prepare him for the CT scan. Keep checking the Glasgow Coma Scale and pupils.)

The missing details. Hypoglycemia: below 3.9 mmol/L, treat per protocol and recheck in 15 minutes. After a fall or assault, notify the MRP urgently for any decrease in the Glasgow Coma Scale. FAST is one stroke screen. Sepsis: look for a fast heart rate and breathing, and send a lactate if ordered. Ketoacidosis may bring abdominal pain; expect a blood gas and electrolytes.` });
  S({ k: "2.5 Clinical safety", t: "Intoxication is a diagnosis of exclusion", max: 24, body: [
    { cards: [{ h: "Alcohol raises the risk of", c: "accent2", b: ["Hypoglycemia", "Head injury", "Aspiration", "Hypothermia"] }, { h: "So check, and repeat", c: "accent1", b: ["Full vital signs", "Glucose", "Glasgow Coma Scale and pupils", "A look for injury"] }], dot: true },
    { box: "safety", b: "Hear “just drunk”? Ask: **“Has anyone checked a glucose?”**" }],
    n: `Alcohol suppresses hepatic gluconeogenesis, the liver's glucose production. That is why drinking without eating is dangerous for anyone who takes insulin or a sulfonylurea.

Have the class say the question together: "Has anyone checked a glucose?" It is short, factual and blames nobody.

Alcohol on the breath tells you that a client has been drinking. It does not tell you that alcohol explains their condition. A client who has been drinking needs more assessment, not less. Vital signs include temperature and SpO₂. Document what you find.` });
  S({ dark: true, k: "Daniel · Recognize and analyze", t: "His glucose is 2.3 mmol/L", max: 22, body: [
    { vit: [["Capillary glucose", "2.3", "4.0–11.0, LOW", "bad"], ["Glasgow Coma Scale", "9", "was 13", "bad"], ["Creatinine", "156", "50–110, HIGH", "bad"], ["eGFR", "41", "60 or more, LOW", "bad"], ["Potassium", "4.1", "3.5–5.1, NORMAL"]] },
    { p: "**Why:** gliclazide, no food, alcohol and reduced kidney function." },
    { box: "ask", b: "He no longer responds to voice, and he cannot swallow. An IV is in place. What do you expect to give?" }],
    n: `Answer on the next slide: IV dextrose 50%. Nothing by mouth.

He has gone from E3 V4 M6 to E2 V2 M5. This is Level 3 hypoglycemia: he needs someone else's help to treat it.

Scope: this fall in consciousness means he is no longer stable or predictable. The RPN keeps giving care within competence while consulting the RN (chapter question 10).

Metformin rarely causes hypoglycemia on its own. eGFR is in mL/min/1.73 m2.

Glucose is in mmol/L and creatinine in µmol/L. Gliclazide makes the pancreas release insulin whatever the glucose level. With reduced kidney function, a low is more likely to last and to come back.

Rank by danger. Hypoglycemia comes first: confirmed, dangerous and quickly reversed. Head injury stays on the list until the MRP has ruled it out.` });
  S({ k: "2.5 Medications · Reversing hypoglycemia", t: "Glucose below 3.9 mmol/L: what to give", max: 20, big: true, body: [
    { table: [["The client", "Give", "Then"], ["**Can treat it themselves**", "**15 g** of fast-acting carbohydrate", "Recheck in 15 minutes; repeat if still below 3.9 mmol/L"], ["**Needs help,** can swallow", "**20 g** of oral carbohydrate", "Recheck in 15 minutes; 15 g more if still below 3.9 mmol/L"], ["**Unconscious, with IV access**", "**10–25 g** of glucose IV over 1 to 3 minutes", "Recheck in 15 minutes, then per protocol"], ["**Cannot swallow, no IV access**", "**Glucagon** 1 mg subcutaneous or IM, or 3 mg intranasal", "On the side; watch the airway; recheck glucose"]], w: [3.6, 4.4, 4.6], plain: true, less: 0 },
    { box: "safety", b: "A client who cannot swallow safely gets **nothing by mouth**." }], src: "Sources: Lega et al. (2023); Novo Nordisk Canada (2022). For anyone who takes insulin or a sulfonylurea.",
    n: `Once the client is alert, give the usual meal, or a snack with 15 g of carbohydrate and a protein source if the next meal is more than 1 hour away. Then find the cause.

Level 1: glucose often 3.0 to 3.9 mmol/L, with sweating, shaking and a fast heart rate, and no change in thinking. Level 2: often below 3.0 mmol/L, with symptoms such as poor concentration, but the person can still treat it. Level 3: any value, when the person needs someone else's help.

Dextrose 50% is hypertonic and irritating: give it through a patent, large vein and watch for infiltration, because extravasation injures tissue.

Glucose tablets are preferred. The IV dose is 20 to 50 mL of dextrose 50% [concentrated carbohydrate]. After glucagon [antihypoglycemic hormone], vomiting is common; give carbohydrate once the client is able to take it. Glucagon is of little help after prolonged fasting or with alcohol use, because the liver has no glycogen left to release.` });
  S({ dark: true, k: "Daniel · Evaluate", t: "Better at 1530. Safe to go?", max: 22, body: [
    { vit: [["1530", "6.8", "mmol/L, eating a sandwich"], ["1630", "5.2", "mmol/L"], ["1730", "3.6", "LOW, slightly sweaty", "bad"]] },
    { p: "He was embarrassed to say he had no money for food. Last time, **“they treated me like a drunk.”** He wants to leave so he does not miss his flight." },
    { box: "ask", b: "Is it safe for him to go? What will you do about the medicines, the money, the flight and the trust?" }],
    n: `Answers (chapter questions 7 and 9). The low at 1730 is treated with 15 g of glucose tablets and rechecked in 15 minutes (4.4 mmol/L at 1745). Hold the gliclazide, and clarify tonight's insulin glargine with the prescriber. Tell the prescriber that he could not afford food, so that the regimen can be reviewed. With his consent, contact the Indigenous patient navigator. Ask the navigator or the medical travel office about rebooking the flight and meal support. Teach him to recognize and treat a low, with teach-back.

Do not write that he is non-compliant, and do not reassure him that he can leave now.

Calculation (chapter question 8): dextrose 10% is 10 g in 100 mL, so 75 mL/h gives 7.5 g each hour.

Medication safety. Gliclazide: hold and clarify if the client is fasting, vomiting, or after a hypoglycemic event. Lows can be prolonged and recurrent, especially in older adults and with kidney impairment. A low can return after it first responds to treatment, and a continuous dextrose infusion may be needed for hours or days (Servier Canada, 2019).

Insulin glargine: clarify when the client is not eating or has had a recent low. Do not stop basal insulin in type 1 diabetes without an order. Independent double check per policy; never mix with other insulins.

What the trend shows: gliclazide hypoglycemia is recurring. The MRP orders dextrose 10% at 75 mL/h and overnight observation. A CT scan of his head shows no injury.

What to teach Daniel before he travels, with teach-back: carry your insulin, meter, strips and fast-acting sugar in your hand luggage; check more often if you cannot eat on time; know a low (shaky, sweaty, hungry, confused) and treat it with 15 g of fast-acting sugar, then recheck in 15 minutes; wear or carry identification that says you have diabetes; tell the medical travel office if you have no money for food. The people with you should call 911 if you cannot swallow safely or are getting more confused.` });
  S({ k: "2.5 Warning signs and escalation", t: "When bias changes care, it is a safety event", max: 24, body: [
    { steps: ["**Treat** the immediate clinical risk", "**Speak up** to the charge nurse or MRP", "**Document facts,** not labels", "**File** an incident or safety report", "**Involve** the Indigenous patient navigator"] },
    { box: "safety", h: "A warning sign", b: "Symptoms are put down to intoxication before a basic assessment." }], src: "On speaking up: College of Nurses of Ontario (2026a).",
    n: `Speaking up is part of CNO's Code of Conduct.

Practise one sentence out loud: "I'm concerned that we've stopped assessing. Can we do a full set of vitals, a glucose and a neuro check before we decide?"

Violence: Indigenous women who come in with injuries, pregnancy complications or mental health crises may be experiencing violence. Offer private space for disclosure, know Indigenous-led shelters and services, and document carefully. Do not assume that an injured Indigenous woman was intoxicated or at fault.

Escalate when: symptoms are put down to intoxication, drug-seeking or "behaviour" before a basic assessment; assessment or pain care is delayed compared with others of similar acuity; staff use derogatory language, or copy a label forward; an interpreter, escort, visitor or cultural practice that policy allows is denied; or a client or family member says they are treated unfairly.

Treat the risk first: assess, treat, and call the MRP or rapid response team for physiological criteria.` });
  d.q("q30", { k: "2.5 Check your understanding", t: "Which action should the nurse take first?", why: [["D", "The immediate clinical risk comes first. Then escalate the pattern, which is a warning sign of bias"], ["Not A or C", "Reporting and team discussion come later. Waiting leaves the client in pain now"], ["Not B", "It shifts responsibility to the client before the nurse has acted"]],
    n: "Ask students to choose, then to say what words they would use with the charge nurse.", na: "The order matters: assess and treat, then speak up. Ask: what would you chart? (Pain score, time, medication given, response. Facts, not labels.)" });

  d.part("Cultural safety in practice");
  S({ k: "2.6 Cultural safety and cultural humility", t: "The client decides whether care was safe", max: 22, body: [
    { table: [["Term", "What it means"], ["Awareness", "Differences exist, including in your own culture"], ["Sensitivity", "Other ways of living are legitimate"], ["Competence", "Knowledge and skill; can become stereotype"], ["Safety", "Looks at power. **Judged by the person receiving care**"]], w: [2.7, 8.6], less: 0 },
    { box: "key", h: "Cultural humility", b: "Lifelong reflection on your own biases, and willingness to learn from the client" }], src: "Sources: Papps and Ramsden (1996); Curtis et al. (2019); College of Nurses of Ontario (2026a).",
    n: `Cultural safety was developed by Māori nurse educator Irihapeti Ramsden and colleagues in Aotearoa New Zealand. It is a nursing idea.

A widely cited review concluded that health systems should move from cultural competency to cultural safety, because competency approaches alone have not reduced inequities.

Principle 2 of CNO's Code of Conduct makes cultural humility an expectation of every Ontario nurse.

The weakness of cultural competence: a list of traits can swap one stereotype for another. Cultural safety looks at the nurse's power and the system's structures. Anti-racist practice means actively naming and challenging racism in your own actions, your colleagues' and your organization's policies.` });
  S({ k: "2.6 A stepwise practice model", t: "Seven steps for every encounter", max: 22, body: [
    { steps: ["**Prepare yourself**", "**Introduce and explain**", "**Ask, do not assume**", "**Assess fully**", "**Share power** in planning", "**Connect,** with consent", "**Reflect and repair**"], cols: 2 },
    { box: "teach", h: "Trauma- and violence-informed care", b: "Explain before you touch. Offer real choices." }], src: "On trauma- and violence-informed care: Public Health Agency of Canada (2018).",
    n: `Accept "I'd rather not say" at step 3.

The four principles of trauma- and violence-informed care: understand trauma and violence and their effects; create emotionally and physically safe settings; offer choice, collaboration and connection; use a strengths-based approach.

Role-play steps 1 to 3 in pairs, two minutes each way.

The steps in full. 1: What do you believe about this client before you meet them? 2: Name, role, why you are there; ask how they would like to be addressed. 3: Identity, language, home community, who to involve, practices that matter. 4: No shortcuts triggered by labels. 5: Choices, plain language, an interpreter, teach-back. 6: The navigator, social work, family, the home health centre. 7: Did the client experience it as safe? If harm occurred, acknowledge it and apologize.

Keep routines predictable. You do not need to know a client's history to avoid causing more harm.` });
  S({ k: "2.6 Indigenous understandings of health", t: "Make room for more than one way of healing", split: .34, max: 22, left: [{ fig: "f6" }], right: [
    { cards: [{ h: "Two-Eyed Seeing", c: "accent5", b: ["Indigenous and Western knowledges, used together"] }, { h: "Balance", c: "accent5", b: ["**Teachings differ.** Ask what healing means to this client"] }] },
    { box: "safety", h: "Smudging and oxygen", b: "Nothing is lit where oxygen flows. **Turn off and remove oxygen** only if the client can safely be without it. Follow the hospital's policy." }], src: "Source for Two-Eyed Seeing: Bartlett et al. (2012).",
    n: `Two-Eyed Seeing (Etuaptmumk in Mi'kmaw) is a guiding principle shared by Mi'kmaw Elders Albert and Murdena Marshall. It does not ask you to practise Indigenous medicine; it asks you to make room for it.

The figure is one version of a Cree medicine wheel. Many Nations do not use it at all. Inuit understandings of wellness are grounded in Inuit values and connection to family, land and country food. Métis teachings draw on both First Nations and European roots.

Sacred medicines include sweetgrass, sage, cedar and tobacco. The braid on the title slide is sweetgrass.

Before removing oxygen, check that the client can safely be without it for the smudge, and check SpO₂ before and after. If the client depends on oxygen, do not remove it. Ask the client, the Elder and the Indigenous patient navigator about another way, such as holding the medicine unlit.

A client can receive antibiotics and an Elder's visit or a smudge. Many First Nations describe health as balance among physical, mental, emotional and spiritual dimensions. Work with facilities staff about smoke detectors. Never move or open a medicine bundle or ceremonial item without permission.` });
  S({ k: "2.6 Cultural safety at the bedside", t: "What you see is not always what it means", max: 20, min: 14, body: [
    { table: [["What you see", "It may mean", "What you do"], ["Says “yes” to everything", "Fear, respect, language", "Interpreter, teach-back"], ["“Drug-seeking” in the chart", "A label that anchors", "Assess independently"], ["Wants to leave", "Distrust, cost, duties", "Ask what would help"], ["A large family stays", "Healing, and a duty", "Make room within policy"], ["Distress at a closed door", "Re-traumatization", "Explain; offer choices"]], w: [3.6, 3.6, 4], less: 0 },
    { box: "ask", b: "Which of these have you met in clinical practice?" }], src: "This is part of Table 2.6 of the chapter.",
    n: `Leah nods and says "yes" to every question, but cannot say why she needs isolation (chapter question 20): she may not understand the teaching, and a professional Inuktitut interpreter is needed.

For an older client who becomes agitated when restraints are mentioned (chapter question 26), explain, offer choices and use the least restrictive option. You still assess for delirium.

What did the team assume at the time?

A "yes" is not reliable agreement: slow down, and use open questions and a support person. For a label, document objective findings and raise it with the team. A client who wants to leave may feel disrespected: involve the navigator, and make sure they know they can return. If they still choose to go, check that they understand the risks, through an interpreter if needed, and tell the MRP, at once if capacity is in doubt. Explain any limits on visitors respectfully. For distress, use the least restrictive option and involve family.` });
  S({ k: "2.6 Scope in practice", t: "Every nurse, and when an RPN consults", max: 22, body: [
    { cards: [{ h: "RPN consultation triggers", c: "accent4", b: ["Confused, drowsy or glucose below 3.9 mmol/L, cause not clear", "Changes blamed on intoxication before assessment", "Violence disclosed, or risk to a child", "Wants to leave and may lack capacity", "Complex discharge", "Any complaint of racism"] }], dot: true },
    { box: "scope", b: "Cultural safety is expected of **every** nurse." }], src: "Sources: College of Nurses of Ontario (2026a, 2026b); Child, Youth and Family Services Act, 2017.",
    n: `Cultural safety, humility and anti-racist practice are expected of every nurse. What differs is how complex a client each nurse cares for on their own: complexity, predictability and the risk of negative outcomes.

In each case, the RPN keeps giving care within competence, consults the RN or MRP, and documents the consultation. Consultation is a sign of accountability, not of failure.

RPNs care for stable, predictable clients with a low risk of negative outcomes. RNs care for clients who are less stable, less predictable or at higher risk, and coordinate care when several services, jurisdictions or safety risks are involved.

The triggers in full: diaphoretic counts too; a safety risk to a child brings a duty to report, which the nurse makes directly to a children's aid society and cannot hand on; complex discharge includes medical travel, NIHB coverage disputes and Jordan's Principle; discrimination of any kind counts.` });

  d.part("Care across populations");
  S({ dark: true, k: "2.7 Leah · Travelling south for tuberculosis care", t: "“I want to go home.”", max: 22, body: [
    { cards: [{ h: "Leah", b: ["Inuk woman, 67. Speaks Inuktitut and some English. **Flown south alone.**"] }, { h: "Tuberculosis", b: ["Cough, night sweats, **blood-streaked sputum**, weight loss. In airborne isolation."] }] },
    { p: "On the second evening she is tearful and keeps her coat on." },
    { box: "ask", b: "What might isolation mean to Leah? What is the first thing you say, and who helps you say it?" }],
    n: `A strong answer (chapter question 25): "This sounds hard. What makes you want to go home? I'll get an interpreter so we can talk properly."

Not: "You can't leave, public health will bring you back." That leads with a threat, and it is likely to re-traumatize her, given her family's history. Not her 14-year-old granddaughter as interpreter.

In 2024 the reported tuberculosis rate among Inuit was 186.9 per 100,000, compared with 0.4 per 100,000 among non-Indigenous people born in Canada (Public Health Agency of Canada, n.d.-b).

More about Leah: she is from the Qikiqtani region of Nunavut. Her daughter was not approved as an escort before the flight. As a child, her brother was sent south for tuberculosis treatment and was away for two years. Six weeks of cough and night sweats, and weight down from 51 kg to 45 kg. Smear positive, with a cavity on X-ray. T 38.1 °C, HR 98, RR 22, SpO₂ 93% on room air. Albumin 31 g/L (35 to 50, LOW).` });
  S({ k: "2.7 Tuberculosis and medical travel", t: "Isolate safely, and explain why first", max: 22, body: [
    { cards: [{ h: "Precautions", c: "accent4", b: ["Door kept closed", "Fit-tested N95", "Explain **before** closing the door"] }, { h: "Medicines", c: "accent5", b: ["Take every dose", "Orange-red urine from rifampin is **expected**"] }, { h: "Report at once", c: "accent2", b: ["Tingling or numbness", "Dark urine, yellow skin or eyes", "Nausea, no appetite", "Blurred vision"] }], dot: true },
    { box: "canada", h: "Medical travel", b: "An escort often depends on **what you document**." }], src: "Sources: B. L. Johnston et al. (2022); J. C. Johnston et al. (2022); sanofi-aventis Canada (2020); Indigenous Services Canada (2019).",
    n: `Drug classes: rifampin [rifamycin antimycobacterial], isoniazid [antimycobacterial], pyridoxine [vitamin B6]. Leah also takes pyrazinamide and ethambutol [antimycobacterials].

Yellow skin or eyes, dark urine, nausea and loss of appetite can mean liver injury. Blurred vision, or trouble telling red from green, can mean injury to the optic nerve from ethambutol; vision and colour vision are tested before treatment starts and every month.

For Leah's escort request, the strongest sentence is that she speaks mainly Inuktitut and faces weeks of complex treatment decisions (chapter question 22).

Other actions: video calls with family, and country food brought in within hospital policy. The door stays closed.

Plan discharge early enough to book return travel and, with consent, send clear written instructions to the home nursing station.

Use an airborne infection isolation room, and explain through a professional interpreter. Take every dose even after feeling better. Rifampin also turns sweat and tears orange-red. Pyridoxine every day helps prevent nerve injury from isoniazid. For an escort, document medical need, age and language. Ask when the client last ate and took their medications, and confirm where they are staying.` });
  S({ k: "2.7 Language and interpretation", t: "Language barriers are a safety issue", split: .54, max: 22, left: [
    { cards: [{ h: "Use a professional interpreter", c: "accent5", b: ["Consent, assessment, medication teaching, discharge", "In person, by phone or by video", "Speak **directly to the client**"] }], dot: true },
    { box: "safety", b: "Never use family members, especially children, to discuss traumatic experiences." }], right: [{ fig: "teach" }], src: "On professional interpreters: Karliner et al. (2007).",
    n: `A systematic review found that professional interpreters were linked to better clinical care than ad hoc interpreters such as family, friends or untrained staff, with fewer errors, better understanding and better outcomes.

When a client chooses to have a family member help, document that choice, and still use a professional interpreter for consent and complex information.

Ontario's Health Care Consent Act, 1996 requires consent to be informed and voluntary, which requires interpretation when needed.

Speak in short segments, and use teach-back through the interpreter. For Cree, Oji-Cree, Ojibwe or Inuktitut, ask the Indigenous patient navigator.` });
  d.q("q27", { k: "2.7 Check your understanding", t: "Which action should the nurse take?", why: [["B", "Consent needs accurate, complete information, and professional interpreters are linked to better care"], ["Not A or D", "These are ad hoc interpreters, in a high-stakes conversation"], ["Not C", "Gestures and simple English do not ensure informed consent"]],
    n: "Ask what is different if the client says, \"I want my son to do it.\"", na: "The son can stay for support if the client wishes. Document the client's choice, and still use a professional interpreter for consent." });
  S({ k: "2.7 Care across populations", t: "The same principles protect other clients too", max: 20, body: [
    { cards: [{ h: "Newcomers, refugees", b: ["Coverage may be limited"] }, { h: "2SLGBTQI+ clients", b: ["Ask name and pronouns"] }, { h: "Disability", b: ["Speak to the client"] }, { h: "Homelessness", b: ["Where will insulin be stored?"] }, { h: "Food insecurity", b: ["**24.0%** of people in the ten provinces, 2025"] }, { h: "Rural and northern", b: ["Distance is a determinant"] }], cols: 3 },
    { box: "safety", b: "Do not discharge a client into cold weather without a plan." }], src: "Sources: Immigration, Refugees and Citizenship Canada (n.d.); PROOF (2026).",
    n: `Two-Spirit is a term some Indigenous people choose for a gender or spiritual identity within their Nation's teachings. It is used only by Indigenous people who choose it.

Food insecurity raises the risk of hypoglycemia when clients take insulin or a sulfonylurea but cannot afford regular meals. It also leads clients to ration medications.

Ontario's Human Rights Code prohibits discrimination in services, including health care. The Accessibility for Ontarians with Disabilities Act, 2005 requires organizations to identify and remove barriers.

Activity: give each table one card. What is the first question you would ask that client?

Details for each card. The Interim Federal Health Program gives limited, temporary coverage to some groups. Since May 1, 2026, its clients pay $4 for each prescription and 30% of the cost of other supplemental benefits, so ask whether the client can afford to fill the prescription. Clients without coverage may delay care, so ask without judgment. Ask every client the name and pronouns they use, and record them; ask only clinically relevant questions. With disability, ask "What do you need so I can care for you well?", and remember that new symptoms are not "just the disability". Harm reduction means that care does not depend on abstinence. Of Indigenous people living off reserve, 34.7% were in food-insecure households in 2025. Many First Nations in northern Ontario can be reached only by air or winter road.` });
  S({ k: "2.7 Assessment", t: "Social risks stay hidden unless you ask", max: 20, min: 14, big: true, body: [
    { table: [["Domain", "Ask", "If it is a concern"], ["Income", "“Do you ever have difficulty making ends meet at the end of the month?”", "Social work; benefits"], ["Food", "Hunger Vital Sign, two questions", "Dietitian; adjust the diabetes plan"], ["Housing", "“Where will you be staying after you leave the hospital? …”", "Social work; referral"], ["Safety", "“Has anyone hurt you or made you afraid?” **In private**", "Safety planning"], ["Language", "“What language do you prefer for talking about your health?”", "Professional interpreter"], ["Identity", "“Do you identify as First Nations, Inuit or Métis?” **Voluntary**", "Offer the navigator"]], w: [1.6, 6.4, 3.8], less: 0 }], src: "Sources: Brcic et al. (2011); Hager et al. (2010).",
    n: `Ask in private, and explain why: "We ask everyone these questions because they affect health and help us plan care."

The Hunger Vital Sign asks whether food ran out, or the family worried it would, before there was money to buy more.

Escalate to the charge nurse, MRP, social work or Indigenous patient navigator when a client is not eating, cannot afford medications or has no safe place to go; needs an interpreter but is being taught or is consenting without one; is from a remote community and has no escort, confirmed travel or contact with the home nursing station; says they want to leave because they feel disrespected, unsafe or unheard; discloses violence, or a child may be in need of protection (the nurse also reports this directly to a children's aid society); or has asked for an Elder, ceremony or traditional medicine and nothing has been done.

A full sentence to practise: "I ask everyone this, because it affects health and we can sometimes help: do you ever have difficulty making ends meet at the end of the month?" In a Canadian primary care study, this single question identified people living below the low-income cut-off with a sensitivity of 98% and a specificity of 60% (Brcic et al., 2011), so a yes is a reason to ask more, not proof of poverty. If the answer is yes, explain what happens next, and get the client's agreement before you share the information.

The rest of the table. Income: review medication costs. Food: the Hunger Vital Sign has 97% sensitivity and 83% specificity. Housing: also ask "Is it safe and stable?" Safety: report only where the law requires it. Identity: say why you ask, and involve who the client wishes. Coverage: ask "Do you have a health card or other coverage?" and "How will you get home?", then use NIHB (Non-Insured Health Benefits), IFHP (Interim Federal Health Program) or provincial programs, or the medical travel office.` });
  S({ k: "Going deeper · RN required, PN optional", t: "Plenty of cortisol, but cells stop listening", max: 24, body: [
    { steps: ["**Normally,** cortisol blocks NF-κB, a switch for inflammation", "**Under chronic stress,** cells have fewer, less sensitive receptors", "**NF-κB is no longer restrained,** and cytokines rise", "**In the brain:** fatigue, low mood and poor sleep"] },
    { box: "deeper", b: "Depression, chronic pain, heart disease and diabetes often appear together." }],
    n: `RN content. PN classes may skip this slide.

Question for RN students (chapter question 13): which set of findings fits high allostatic load? Blood pressure 152/94, A1C 6.3% (4.8 to 6.0, HIGH) and C-reactive protein 12 mg/L (10 or less, HIGH). It shows sustained hypertension, insulin resistance and low-grade inflammation.

Cortisol binds the glucocorticoid receptor inside immune cells, and the complex blocks NF-κB, which switches on the genes that make inflammatory cytokines. The liver makes more C-reactive protein. Fatigue, low mood and poor sleep add further stress. This is one reason these conditions cluster in people with a heavy allostatic load.` });
  d.part("Wrap-up");
  d.takeaways(`These seven points are word for word from the chapter summary.

Closing activity, two minutes: write down one sentence you will use on your next shift. It could be "Has anyone checked a glucose?" or "What would help you feel safe here?" Hear three or four.

Remind students of the support lines: Hope for Wellness, 1-855-242-3310, and the National Indian Residential School Crisis Line, 1-866-925-4419.

For next time: Case 1, Case 2 and the practice questions online. Chapter 3 is on fluids, electrolytes and acid-base balance.`);
  d.closing(["Bartlett", "Brcic", "CBC News", "College of Nurses of Ontario. (2026b)", "College of Nurses of Ontario. (2026a)", "Council of the Atikamekw", "Crowshoe", "Curtis", "Hager", "Immigration, Refugees and Citizenship Canada. (2026", "Immigration, Refugees and Citizenship Canada. (n.d.)", "Indigenous Services Canada. (2019)", "Indigenous Services Canada. (2025", "Indigenous Services Canada. (n.d.)", "Johnston, B. L.", "Johnston, J. C.", "Karliner", "Lega", "McEwen", "Novo Nordisk", "Papps", "Passafiume", "PROOF", "Provincial Court of Manitoba", "Public Health Agency of Canada. (2018)", "sanofi", "Senate of Canada", "Servier", "Statistics Canada. (2022", "Statistics Canada. (2025", "Truth and Reconciliation Commission of Canada. (2015a)", "Truth and Reconciliation Commission of Canada. (2015b)", "Turpel-Lafond", "Child, Youth and Family"]);
};
