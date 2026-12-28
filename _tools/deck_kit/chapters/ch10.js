// Chapter 10. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch10_.*\.pptx$/.test(f));
exports.caps = {};
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "team_bedside", topics: ["Who needs a palliative approach, and when", "Consent, wishes and MAID in Ontario", "Relieving pain, breathlessness and other symptoms", "The last days of life, and grief"],
    n: `Welcome to Chapter 10. Most chapters describe a body that is expected to recover. This one is about people whose bodies are not. Their goals have shifted toward comfort, function, meaning and time with the people they love. The question changes from "How do I reverse this?" to "How do I relieve this, and what matters most to this person now?"

Some students will have lost someone recently. Say so at the start, and let people step out if they need to.

We follow Thomas Beaulieu, 68, through one admission. Evelyn Hart, 88, lives in a long-term care home.

Timing for two hours: foundations and decisions, about 35 minutes; pain and opioids, about 35; other symptoms, about 25; the last days and grief, about 20; wrap-up, about 5.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Identify **palliative needs** early", "Apply **Ontario consent law,** and know nursing roles in MAID", "Match treatment to the **cause of a symptom**", "Recognize **approaching death,** and prepare families", "Tell **RPN and RN** accountabilities apart", "Give **culturally safe** care, and support grief"], cols: 2 }],
    n: `In full, the chapter asks you to: explain how loss of physiological reserve and the three illness trajectories shape the timing of a palliative approach, and use the Surprise Question, PPS and ESAS-r; apply Ontario consent law to advance care planning and goals of care, and describe RN and RPN roles in medical assistance in dying; match interventions to the mechanisms of pain, dyspnea, nausea, constipation, bowel obstruction, effusions and delirium, and give palliative medications safely, including opioid titration, breakthrough doses and diluted naloxone; recognize the signs that death is approaching, prepare families and give comfort-focused care; differentiate RN and RPN accountabilities, including pronouncing and certifying death; and give culturally safe care and support grief, caregiver strain and moral distress while keeping professional boundaries.

Going Deeper boxes are required for RN students and optional for PN students.` });
  S({ dark: true, k: "Mr. Beaulieu · Case 1, on admission", t: "“I don't want to get hooked”", max: 22, body: [
    { vit: [["Pain", "8 / 10", "back", "bad"], ["Breathlessness", "7 / 10", "", "bad"], ["Anxiety", "7 / 10", "", "bad"], ["SpO₂", "93%", "room air"], ["Last bowel movement", "4 days", "ago", "bad"]] },
    { p: "Thomas Beaulieu, 68, is Métis. He has lung cancer that has spread to his spine and ribs. He **holds off** on his oxycodone as long as he can, and takes nothing for his bowels." },
    { box: "ask", b: "What is wrong with the way he takes his oxycodone? What else would you act on today?" }],
    n: `Mr. Beaulieu lives with his wife, Louise, whom he appointed as his attorney for personal care two years ago. He has metastatic non-small cell lung cancer, bone metastases to the thoracic spine and ribs, and a right pleural effusion. He takes oxycodone [opioid agonist] 5 mg by mouth every 4 hours as needed, about six doses a day. He says, "I hold off on the pills as long as I can, because I don't want to get hooked."

T 37.1 °C, HR 102, RR 24, BP 128/76. PPS 50%. Decreased breath sounds and dullness at the right base. Calcium 2.20 mmol/L (NORMAL), creatinine 96 µmol/L (NORMAL), albumin 29 g/L (LOW), hemoglobin 112 g/L (LOW).

Take ideas now. Answers (chapter questions 1 and 2): his pain is poorly controlled because the opioid is taken as needed rather than by the clock, and he is at high risk of opioid-induced constipation. Ask about new leg weakness, numbness, or changes in bladder or bowel control: his cancer is in his spine, and spinal cord compression is an emergency. Report the 4 days without a bowel movement and the need for a scheduled bowel regimen. Sit him upright with his arms supported and direct a fan toward his face. Teach that addiction is very rare when opioids are taken as prescribed for palliative care. The question set has the full list.` });

  d.part("The palliative approach");
  S({ k: "Introduction", t: "Serious illness uses up the body's reserve", max: 22, body: [
    { cards: [{ h: "Cancer", c: "accent2", b: ["Function often **fairly well kept** for a long time", "Then a steady decline over weeks to months"] }, { h: "Organ failure", c: "accent3", b: ["Gradual decline, with **flare-ups**", "Any flare-up may end in death or partial recovery"] }, { h: "Frailty, dementia", c: "accent4", b: ["Low function, slow decline **over years**", "Death often follows a minor event"] }], dot: true },
    { box: "key", b: "Let **needs** guide you, not a prognosis that may never become clear." }], src: "Source: Murray et al. (2005).",
    n: `Physiological reserve is the difference between the work an organ does at rest and the most it can do when stressed. As it shrinks, small stressors push the person past their limits: a urinary tract infection triggers delirium, a few days of poor intake cause acute kidney injury, a small effusion causes breathlessness at rest. Dying is the final loss of reserve.

Organ failure includes heart failure and COPD. The timing of death is hard to predict. In frailty and dementia, the minor event may be pneumonia or a hip fracture.

Why it matters: people with cancer are identified as palliative far more often than people with dementia (CIHI, 2023). Waiting for a clear prognosis leaves people with organ failure and frailty without support.

In cachexia, creatinine may look "normal" because muscle is lost. Low albumin contributes to edema.` });
  S({ k: "10.1 Foundations", t: "Palliative care does not mean giving up", max: 22, body: [
    { cards: [{ h: "It is", c: "accent5", b: ["Relief of **physical, psychological, social and spiritual** suffering", "For the client **and the family**", "Possible **alongside treatment**"] }, { h: "It is not", c: "accent2", b: ["Only for cancer", "Only for the last days", "The same as stopping treatment"] }], dot: true },
    { box: "teach", h: "Say it plainly", b: "“Palliative care is extra support for people living with a serious illness.”" }], src: "Sources: World Health Organization (2020); Health Canada (2018).",
    n: `Continue the explanation in the chapter's words: "It focuses on easing symptoms like pain and breathlessness, and on what matters most to you." "You can have palliative care at the same time as treatment for your illness. It isn't only for the last days of life." "It also supports your family and the people who care for you."

Terms. A palliative approach is used early, by every nurse in every setting. Specialist palliative care is for complex or hard-to-control needs. Hospice palliative care is the Canadian umbrella term. End-of-life care is usually the last weeks to days. Bereavement care supports family and friends after the death.

The Square of Care: eight domains (disease management, physical, psychological, social, spiritual, practical, end-of-life care and death management, loss and grief) crossed with six steps (assessment, information-sharing, decision-making, care planning, care delivery, confirmation).

Care happens in hospitals, at home, in residential hospices and in long-term care. In Ontario, Ontario Health atHome coordinates home and community care.

Teach clients to call right away for pain or breathlessness not eased by the prescribed medicines, new confusion or agitation, vomiting that prevents taking medicines, a fall, or any symptom that frightens them. Keep the after-hours number by the phone.` });
  S({ k: "10.1 Canadian context", t: "Ask what a good death means to them", max: 22, body: [
    { cards: [{ h: "Less likely to get timely care", c: "accent4", b: ["People with **dementia**", "Rural and remote communities", "People facing racism or language barriers"] }, { h: "Culturally safe care", c: "accent5", b: ["**Ask,** do not assume", "Make space for **ceremony, smudging, song** and family", "Offer Indigenous navigators and interpreters **early**"] }], dot: true },
    { box: "canada", b: "For many First Nations, Inuit and Métis people, dying **at home and in community** is deeply important." }], src: "Sources: Health Canada (2018); Canadian Institute for Health Information (2023); Nadin et al. (2018).",
    n: `Also less likely to receive timely care: people who are unhoused, people living with mental illness or substance use, and newcomers.

First Nations communities have had limited access to culturally relevant programs, and gaps between federal and provincial services can leave people without care. Community-led programs, such as Wiisokotaatiwin in Naotkamegwanning First Nation in northwestern Ontario, help community members receive care and die at home if they wish.

Make space also for traditional medicines, prayer and large family gatherings, and work with your organization to accommodate them. Offer spiritual care early.

Past and ongoing harms, including residential schools and racism in health care, can shape mistrust of hospitals and of end-of-life decisions.

Ask the class: what would your unit need to have in place so that a family could smudge?` });
  S({ k: "10.2 Finding palliative needs", t: "Three tools start the conversation", max: 22, body: [
    { cards: [{ h: "Surprise Question", c: "accent3", b: ["“Would I be **surprised** if this person died in the next 12 months?”"] }, { h: "PPS", c: "accent4", b: ["Function, **100% to 0%**", "A falling score suggests progression"] }, { h: "ESAS-r", c: "accent5", b: ["The client rates **nine symptoms,** 0 to 10"] }], dot: false },
    { box: "key", b: "If the answer is no, that is a **prompt to talk**. It is not a prediction." }], src: "Sources: Downar et al. (2017); Anderson et al. (1996); Watanabe et al. (2011).",
    n: `The Surprise Question: in a Canadian review its positive predictive value was only 37.1%, and it performed worse in non-cancer illness than in cancer.

The Palliative Performance Scale was developed at Victoria Hospice. It uses ambulation, activity and evidence of disease, self-care, intake and level of consciousness. At 40% the person is mainly in bed and needs help with most care. At 30% they are totally bedbound and need total care, but intake may still be normal or reduced. At 20% intake is minimal sips. At 10% only mouth care is possible and the person is drowsy or in a coma.

ESAS-r symptoms: pain, tiredness, drowsiness, nausea, lack of appetite, shortness of breath, depression, anxiety and wellbeing. Explore any moderate or severe score with a structured assessment such as OPQRSTUV.

Cues to raise a palliative approach: a third admission in a year for heart failure or COPD; a client who says, "I just don't want to end up on machines again"; an older adult with advanced dementia, weight loss and repeated aspiration.

Discuss chapter question 13: three admissions in 9 months, and a PPS that fell from 60% to 40%. What should happen now?` });

  d.part("Wishes, consent and MAID");
  S({ k: "10.2 Decisions in Ontario", t: "An advance care plan is not consent", max: 22, body: [
    { cards: [{ h: "1. Advance care planning", c: "accent5", b: ["**While capable**", "Shares values; confirms who will decide"] }, { h: "2. Goals of care", c: "accent3", b: ["In **serious illness**", "What the person understands, values and fears"] }, { h: "3. Consent", c: "accent2", b: ["**One treatment, one time**", "From the capable client, or the substitute decision-maker (SDM)"] }], dot: true },
    { box: "key", b: "A plan **guides** the substitute decision-maker. Someone must still consent." }], src: "Sources: Health Care Consent Act (1996); Health Quality Ontario (2018).",
    n: `Three processes are often blurred together, but they are separate.

In advance care planning, the person confirms who their substitute decision-maker (SDM) will be: the automatic SDM from the Health Care Consent Act list, or someone named in a Power of Attorney for Personal Care.

The SDM acts only when the client is incapable of that decision.

Discuss chapter question 15: a son is his capable mother's attorney for personal care. He says, "Her advance care plan counts as her consent, so the team can follow it without asking anyone." What would you teach him?` });
  S({ k: "10.2 Decisions in Ontario", t: "Who decides when the client cannot?", max: 20, body: [
    { steps: ["**Guardian** with health authority", "**Attorney for personal care** with health authority", "Representative named by the **Board**", "**Spouse** or partner", "**Child** or parent", "Parent with access only", "Brother or sister", "Any other relative"], cols: 2 },
    { box: "key", b: "The **highest** person who is capable, available and willing" },
    { box: "safety", h: "They must follow", b: "The client's **known wishes** from when they were capable. If there are none, their **best interests**." }], src: "Sources: Health Care Consent Act (1996); Health Quality Ontario (2018).",
    n: `Every person in Ontario has a substitute decision-maker (SDM). "The Board" is the Consent and Capacity Board. Number 5 also includes a children's aid society or other person lawfully entitled to give consent in place of the parent.

The wishes that count are those the person expressed while capable and that apply to the situation. If no one on the list is available or willing, or people of equal rank cannot agree, the Office of the Public Guardian and Trustee decides.

Discuss chapter question 14: an 84-year-old client is now incapable of making treatment decisions. He has no guardian, no power of attorney for personal care and no Board representative. His wife and two adult daughters are at the bedside. Who gives consent? Work down the list. (Answer: his wife. A spouse ranks above adult children.)` });
  S({ k: "10.2 Goals of care", t: "Start with what matters, not with code status", max: 22, body: [
    { steps: ["**Ask permission.** Find a private space", "**“What is your understanding** of your illness right now?”", "**Be honest,** in plain words. Pause", "**“What are you most afraid of?”**", "**Record** the person's own words"] },
    { box: "judgment", h: "Avoid", b: "“Do you want everything done?” It invites a yes." }], src: "From section 10.2 of the chapter.",
    n: `More words to borrow. Set up: "Would it be okay if we talked about where things are with your illness?" Share information: "I'm worried that time may be short" allows honesty without removing hope. Explore: "If your health worsens, what is most important to you?" Close: summarize, and plan next steps with the team.

Code status is one result of the conversation. Asking what matters most shows whether CPR would serve the person's goals.

For people dying at home in Ontario, an expected-death-in-the-home plan records the DNR status, the funeral home and who will pronounce the death (Ontario Health atHome, 2025). It includes a Do Not Resuscitate Confirmation Form, which directs paramedics and firefighters not to start CPR. The family should know where the form is kept and whom to call when death occurs, which is not 911.

Activity, four minutes: in pairs, practise steps 1 to 4. The "client" says, "I just don't want to end up on machines again." Reply with, "Can you tell me more about what happened last time?"` });
  S({ k: "10.2 Medical assistance in dying (MAID)", t: "RNs and RPNs may aid with MAID, not provide it", max: 20, big: true, body: [
    { cards: [{ h: "The person must", c: "accent3", b: ["Be **18 or older, capable,** with public health coverage", "Have a **grievous and irremediable** condition", "**Ask voluntarily** and give informed consent"] }, { h: "RNs and RPNs", c: "accent5", b: ["**May aid** a physician or nurse practitioner (NP)", "May **not** give the substance, assess eligibility or obtain consent"] }], dot: true },
    { box: "scope", h: "Not MAID", b: "Refusing or stopping a treatment. Opioids titrated to relieve pain or breathlessness." }], src: "Sources: Government of Canada (2026); College of Nurses of Ontario (2025, 2026a).",
    n: `Two independent assessors, physicians or NPs, confirm eligibility. The written request is signed before one independent witness. Track 1: natural death is reasonably foreseeable, and an approved person at risk of losing capacity may arrange in writing to waive final consent. Track 2: death is not reasonably foreseeable, with extra safeguards, including an assessment period of at least 90 days.

A person whose only underlying condition is a mental illness is not eligible. An expansion to that group had been delayed until March 17, 2027. In October 2026 the federal government introduced Bill C-41, which proposes not to proceed with that expansion and to allow advance requests in some circumstances. It was before Parliament at the time of writing, so check the current law.

In Ontario, NPs may assess for and provide MAID. Nurses may give information about MAID but must not encourage or pressure a client to choose it. Before aiding, confirm that the NP or physician has affirmed that all criteria and safeguards are met. An RN or RPN may be an independent witness only if providing care is their primary paid occupation and they are not involved in the person's MAID assessment or provision.

Conscientious objection: do not share your disagreement with the client, work with your employer to transfer care, and continue all other care until a replacement is in place.

Role play chapter question 10. Later, Mr. Beaulieu has lost capacity. Louise tells the RPN, "He told me last month he'd thought about MAID. As his power of attorney, I want to request it for him." The best answer is honest and keeps the conversation open: MAID needs his own request and consent, so a substitute decision-maker cannot request it. Then ask what he said and what she is seeing now, which may reveal distress or symptoms to address.` });
  S({ k: "10.2 Scope in practice", t: "When does the RPN call the RN?", max: 22, body: [
    { cards: [{ h: "RPN on their own", c: "accent3", b: ["**Stable symptoms,** established plan", "Expected, gradual decline"] }, { h: "RN involved", c: "accent4", b: ["Rapid or **unexpected change**", "New opioid titration in renal failure"] }], dot: true },
    { box: "scope", h: "RPNs consult for", b: "Pain or dyspnea **not relieved after two breakthrough doses**; new confusion or myoclonus; new drowsiness or hard to rouse; RR falling or **below 8**; new back pain with weak legs or bladder changes; a MAID request" }], src: "From Table 10.5 and the Scope in Practice box in the chapter.",
    n: `Consult an RN and notify the most responsible provider. The complete list: pain or dyspnea not relieved after two breakthrough doses; new or worsening confusion, agitation or myoclonus; new drowsiness or difficulty rousing; a respiratory rate that is falling, below the limit in the order or below 8/min; new back pain with leg weakness or bladder changes; a request to hasten death or for MAID; disagreement about goals of care; or signs that death is approaching in a client who has no documented goals of care.

RPN on their own also means that goals of care are documented and agreed, the response to scheduled and PRN medications is predictable, and risk is low. RN involvement also covers multiple interacting symptoms, family conflict, an unclear SDM, suspected spinal cord compression and terminal agitation.

Pronouncing death: any nurse with the knowledge, skill and judgment may pronounce an expected death if organizational policy allows. RPNs may not certify death. More on this near the end.` });

  d.part("Pain and opioids");
  S({ k: "10.3 Pain in serious illness", t: "Total pain has four parts", max: 20, big: true, body: [
    { p: "**Physical, psychological, social and spiritual** pain make one another worse." },
    { table: [["Type", "Feels", "Often helped by"], ["**Somatic:** bone metastases", "Aching, well localized, worse with movement", "Opioids, anti-inflammatories, corticosteroids, **radiation**"], ["**Visceral:** liver, bowel", "Deep, cramping, hard to locate; often felt elsewhere", "–"], ["**Neuropathic:** nerve pressed", "**Burning, shooting,** electric", "An adjuvant, such as **gabapentin,** is usually needed"]], w: [3.4, 4, 4.8], less: 0 },
    { box: "safety", b: "Cancer and **new back pain?** Think spinal cord compression. Notify at once." }], src: "Source: Ontario Health (Cancer Care Ontario, n.d.-a).",
    n: `Fear and isolation lower pain tolerance, and uncontrolled pain deepens depression.

OPQRSTUV: onset, provoking factors, quality, region, severity, treatment, the client's understanding, and their values.

Visceral pain comes from stretch of the liver capsule or bowel distension, and is often referred. Neuropathic pain also follows chemotherapy. It responds less completely to opioids.

Gabapentin [gabapentinoid anticonvulsant]: watch sedation, dizziness and falls. The dose is adjusted in renal impairment, and it adds to the sedation and respiratory depression of opioids. Dexamethasone [corticosteroid] is given in the morning; check blood glucose, mood, sleep, thrush and edema.

Cord compression: worry most when pain is worse lying down or comes with leg weakness, numbness or bladder or bowel changes. It needs immediate treatment to preserve function.

Try chapter question 22: match each description to a type of pain.` });
  S({ k: "10.3 Opioid therapy", t: "By mouth, by the clock, with a dose in reserve", max: 22, split: .52, left: [
    { steps: ["**By mouth** when possible", "**By the clock** for continuous pain", "A **breakthrough dose** always available", "**Start low,** titrate, reassess", "A **laxative** with every regular opioid"] }], right: [
    { stat: "10%", b: "of the total 24-hour dose is the usual **breakthrough dose**" },
    { box: "ask", h: "Work it out", b: "Morphine 30 mg every 12 hours. What is the breakthrough dose?" }], src: "Source: Cancer Care Ontario (n.d.-b).",
    n: `Answer: 30 mg twice is 60 mg in 24 hours, and 10% is 6 mg. With a 5 mg/mL oral solution that is 1.2 mL (chapter question 19).

Breakthrough doses are given every 1 to 2 hours as needed by mouth, or every 30 minutes as needed subcutaneously.

Usual start for an opioid-naïve adult with moderate to severe pain: morphine [opioid agonist] 5 mg by mouth every 4 hours, with 2.5 to 5 mg every hour as needed. For older or frail clients, 2.5 mg every 4 hours is considered.

There is no ceiling dose for pure opioid agonists in palliative care. The right dose relieves pain with tolerable effects. If pain is not controlled, the prescriber raises the regular dose by about 25%, or bases the new dose on all the opioid used in the last 24 hours, and sets the breakthrough dose at 10% of the new daily total. Once pain is well controlled, the prescriber can convert to a sustained-release form.

Oxycodone: check whether a combination product contains acetaminophen, and count the total daily acetaminophen dose.

Safety: independent double check per policy. Never confuse mg and mL of a concentrated solution. Hydromorphone is about five times as potent milligram for milligram, so confirm the drug and the concentration.` });
  S({ k: "10.3 Choosing a route", t: "Cannot swallow? Go under the skin", split: .5, max: 22, left: [
    { ul: ["For a client who **cannot swallow,** is vomiting, or is in the last days", "**45 degrees** suits a very thin client", "An indwelling catheter avoids repeated needles"] },
    { box: "meds", h: "The dose changes too", b: "Morphine **10 mg by mouth** is roughly **5 mg subcutaneous**." }], right: [{ fig: "f1" }], src: "Source: Alberta Health Services (2020).",
    n: `The subcutaneous (SC) route is preferred to repeated IV access or intramuscular injection. Doses are lower because they bypass first-pass metabolism in the liver. In the same way, hydromorphone [opioid agonist] 10 mg by mouth is roughly 5 mg SC.

A 90-degree angle suits most adults when a fold of tissue can be pinched up. A 45-degree angle is often needed in cachexia.

Take particular care after a route change: check sedation and breathing more closely.

Calculation (chapter question 9): hydromorphone 1 mg SC every 4 hours, with a breakthrough of 10% of the 24-hour dose. The stock is 2 mg/mL. That is 6 mg in 24 hours, so 0.6 mg, which is 0.3 mL.` });
  S({ k: "10.3 Fentanyl patch", t: "Heat makes a patch give more drug", split: .54, max: 22, left: [
    { ul: ["Only for **stable** pain in clients **already used to opioids**", "Old patch off, new patch on, **new site**", "Write **date, time and initials**", "Fold used patches, sticky sides in"] },
    { box: "safety", b: "**No heating pads or hot baths.** Fever also raises absorption." }], right: [{ fig: "f2" }], src: "From section 10.3 and Table 10.6 of the chapter.",
    n: `Fentanyl [opioid agonist]. Not for opioid-naïve clients or unstable pain. Treat breakthrough pain with a short-acting opioid. Wear one patch only. Assess sedation after application. A new patch takes about 12 hours to reach its full effect, so the previous opioid is continued for the first 12 hours. Effects persist many hours after the patch is removed. In hospital, dispose of used patches by policy. At home in Ontario, used patches go back to the pharmacy in exchange for new ones.

Recap with chapter question 17: a client going home with a patch lives with two young grandchildren. He says, "I'll put a heating pad over the patch when my back aches at night." What will you teach?

Order the steps (chapter question 21): how do you change a patch safely?` });
  S({ k: "10.3 Constipation", t: "Tolerance never fixes constipation", split: .46, max: 22, left: [
    { ul: ["Laxative **every day** with a regular opioid", "Chart the **last bowel movement** and stool form **every shift**", "Usual choices: sennosides, polyethylene glycol 3350"] },
    { box: "safety", b: "Colic, vomiting, no gas? **Hold the stimulant** and notify." }], right: [{ fig: "f3" }], src: "Source: Island Health (2017).",
    n: `Opioids slow peristalsis, draw more fluid out of the stool and tighten the anal sphincter. Sedation and nausea settle with tolerance. Constipation does not.

Sennosides [stimulant laxative] and polyethylene glycol 3350 [osmotic laxative]. Colicky pain, vomiting and no flatus suggest bowel obstruction, which must be ruled out before a stimulant laxative is given.

Constipation is also a common and overlooked cause of nausea, delirium and restlessness.

Teach: call if there has been no bowel movement in three days.` });
  S({ k: "10.3 Client teaching", t: "Taking opioids at home", max: 22, body: [
    { cards: [{ h: "Do", c: "accent5", b: ["Take the regular dose **on time, even if you feel well**", "Write down every breakthrough dose", "Store **out of reach** of children and visitors; return what is left"] }, { h: "Call us if", c: "accent2", b: ["More than **3 or 4** breakthrough doses in a day", "**Very hard to wake,** new jerking or confusion", "No bowel movement in **3 days**"] }], dot: true },
    { box: "teach", h: "“I don't want to get hooked”", b: "“Addiction is extremely rare when opioids are taken as prescribed for palliative care.”" }], src: "Source: Island Health (2017).",
    n: `Call your nurse or the after-hours line.

More teaching in the chapter's words: "Needing a higher dose usually happens because the illness has changed." "Drowsiness is common for a few days after a dose increase and usually improves." Take laxatives every day while taking an opioid. Store opioids out of reach of children and visitors, and return unused opioids to the pharmacy. Families of clients taking opioids at home should know where to find naloxone.

Role play: one student is Mr. Beaulieu on admission. The other answers his fear.` });
  S({ dark: true, k: "Mr. Beaulieu · Day 5", t: "“It hurts everywhere now, even my skin”", max: 22, body: [
    { vit: [["Creatinine", "168", "was 96", "bad"], ["Urine", "300 mL", "in 12 hours", "bad"], ["Extra doses", "6", "in 24 hours", "bad"], ["Resp. rate", "18"], ["Calcium", "2.18", "NORMAL"]] },
    { p: "He takes regular morphine. He has been drinking very little. Overnight he became confused and saw insects on the wall. **His arms jerk.** The sheet hurts his legs." },
    { box: "ask", b: "He asks for another breakthrough dose. What do you think is happening?" }],
    n: `A thoracentesis drained 1.2 L and his breathlessness improved. He takes morphine [opioid agonist] 10 mg by mouth every 4 hours, with 5 mg every hour as needed, plus laxatives. No bowel movement for 2 days. Urea 14.2 mmol/L (HIGH), sodium 139 mmol/L (NORMAL). T 36.9 °C, HR 108, BP 112/68, SpO₂ 94% on room air. He is rousable to voice.

Let the class list the cues before you go on. Which are new today? (Chapter question 3: the hallucinations and jerking, the pain to light touch, and the low urine output with poor intake.)

The next slide asks what the nurse should do first, and the one after explains the mechanism.` });
  d.q("q4", { k: "10.3 Check your understanding", t: "Which action should the nurse take first?", why: [["D", "Too much opioid effect: reduce, rotate and hydrate"], ["Not A", "More of the same opioid deepens the toxicity"], ["Not B", "He is rousable and breathing well; it would cause a pain crisis"], ["Not C", "It sedates without treating the cause"]],
    na: `This is opioid-induced neurotoxicity. The "pain" is largely hyperalgesia. Treating the cause is what will settle the delirium. Hydration is used if it fits his goals of care. Improvement usually follows within 24 to 48 hours.

An RPN who finds new myoclonus or confusion consults the RN and notifies the prescriber.

What happened: he was rotated from morphine to hydromorphone at a reduced dose and given SC fluids. By day 7 the myoclonus had gone, he was oriented, and his kidney function was improving (chapter question 8).` });
  S({ k: "10.3 Going deeper · RN required, PN optional", t: "When more opioid makes the pain worse", max: 22, split: .5, left: [
    { steps: ["Dehydration or renal failure", "Opioid **breakdown products** build up", "They **excite the nervous system**", "**Jerking, hallucinations, pain to light touch**"] }], right: [
    { box: "deeper", h: "The trap", b: "It looks like uncontrolled pain, so someone gives **more of the same opioid**." },
    { box: "key", h: "What helps", b: "**Reduce the dose, rotate** the opioid, and hydrate if it fits the goals of care." }], src: "Sources: Alberta Health Services (2020); Lim et al. (2018).",
    n: `The takeaway is for everyone: new myoclonus, hallucinations or pain to light touch in a client taking opioids may signal opioid-induced neurotoxicity (OIN), so report it instead of giving more of the same opioid.

The detail for RN students. The liver breaks morphine down to M3G and M6G, and hydromorphone to H3G. M3G and H3G do not relieve pain. The kidneys clear them, so they build up when renal function falls or the client is dehydrated.

OIN is caused by an opioid dose too high for the client, dehydration, renal failure, or a combination. Older age and infection raise the risk. An antipsychotic may be considered for severe agitation. Improvement is usually seen within 24 to 48 hours.

Fentanyl and methadone have no active metabolites, so OIN is less likely with them. Methadone [opioid agonist] has a long and variable half-life, so toxicity can come late. Specialist prescribing.` });
  S({ k: "10.3 Opioid toxicity", t: "Check sedation every time you count breaths", max: 20, big: true, body: [
    { cards: [{ h: "Rousable, breathing well", c: "accent4", b: ["**Omit** the next regular dose", "Review with the prescriber; watch closely"] }, { h: "Hard to rouse, and RR below 8, SpO₂ below 85% or blue lips", c: "accent2", b: ["**Stop the opioid. Call for help.** Support the airway", "**Diluted naloxone,** small doses, as ordered"] }], dot: true },
    { box: "safety", h: "Why dilute it?", b: "A full dose can cause withdrawal and a **severe pain crisis**. The goal is **to restore breathing,** not to reverse pain relief." }], src: "Source: Healthcare Improvement Scotland (n.d.).",
    n: `Sedation develops before respiratory depression. Take particular care after a dose increase, a route change, or when renal function is falling. Life-threatening depression is rare when opioids are titrated to symptoms.

"Blue lips" means cyanosis. Look inside the lips and mouth, on the conjunctivae and in the nail beds, where it shows in every skin tone.

Naloxone [opioid antagonist]: one 0.4 mg ampoule is diluted to 10 mL with 0.9% sodium chloride and given in small boluses every 2 minutes until breathing is satisfactory. It is given IV, or SC or IM if there is no IV access. An Ontario guide gives 0.04 mg (1 mL of this dilution) every 5 to 10 minutes (Queen's University Department of Medicine, n.d.). Follow your organization's protocol for the exact dose and interval. It wears off sooner than most opioids, so watch for recurrence.

Naloxone is not used to "wake up" a client who is dying. Decreased consciousness in the last days is usually caused by the dying process, not by opioids.

Try chapter question 20: a man not expected to be dying received two extra doses in error. At 1115 his respiratory rate is 6, SpO₂ is 82%, and he cannot be roused.` });

  d.part("Other symptoms");
  S({ k: "10.4 Dyspnea", t: "Breathlessness is what the client says it is", max: 22, body: [
    { cards: [{ h: "For everyone", c: "accent5", b: ["**A fan** or open window", "**Upright,** arms supported", "A calm person who stays"] }, { h: "Opioid", c: "accent3", b: ["The **most effective drug** when other measures are not enough", "Low dose, titrated"] }, { h: "Oxygen", c: "accent4", b: ["For clients who are **hypoxemic**", "If not, no better than air"] }], dot: true },
    { box: "key", b: "A client at **97%** can feel severely breathless. Another looks comfortable at 86%." }], src: "Sources: Ontario Health (Cancer Care Ontario, n.d.-b); Abernethy et al. (2010).",
    n: `Breathlessness arises when the brain's command to breathe is not matched by the feedback of air moving. That is why a fan and an opioid help even when the saturation does not change. Fear speeds breathing and makes the mismatch worse.

Also use pursed-lip breathing and pacing. Teach a plan for breathless episodes. Listen, percuss, and consider reversible causes: effusion, pneumonia, heart failure, anemia, bronchospasm, pulmonary embolism. Decide with the client and team whether treating them fits the goals.

Opioids titrated to relieve breathlessness do not hasten death when doses are reassessed as the client's condition changes. Nebulized morphine is not recommended. Lorazepam [benzodiazepine] may be added when anxiety is a large part.

An Ontario guide treats a saturation below 90% as hypoxic. Pulse oximeters can read falsely high in people with darker skin. Oxygen tubing tethers the client, and high flows dry the mouth.

Clinical judgment, 0300. Ms. Ahmadi, 74, has a pleural effusion and comfort-focused goals. RR 30, two- to three-word phrases, SpO₂ 91%, dyspnea 9/10, no breakthrough dose for 6 hours. What do you do first? Sit her up, fan, stay and coach slow breathing, give the ordered SC opioid, reassess in 15 to 30 minutes. Notify the physician or NP if two breakthrough doses do not help. Thirty minutes later: RR 22, full sentences, dyspnea 4/10.` });
  S({ k: "10.4 Pleural effusion", t: "Draining the fluid often brings quick relief", split: .52, max: 22, left: [
    { ul: ["Fluid **compresses the lung**", "**Dull** to percussion, breath sounds absent"] },
    { cards: [{ h: "After drainage, watch for", c: "accent2", b: ["Pain or a **persistent cough**", "**Hypotension**", "**New breathlessness**"] }], dot: true },
    { box: "key", b: "Malignant effusions often come back." }], right: [{ fig: "f5" }], src: "From section 10.4 of the chapter.",
    n: `The procedure is a thoracentesis. Monitor vital signs, oxygen saturation and breathlessness, and check the puncture or catheter site.

Tumour cells on the pleura make capillaries leaky and block lymphatic drainage.

Because the fluid returns, clients may be offered an indwelling tunnelled pleural catheter that can be drained at home, or pleurodesis to seal the space.

Mr. Beaulieu's thoracentesis drained 1.2 L and his breathlessness improved.

The same thinking applies to malignant ascites and paracentesis. Monitor blood pressure and heart rate during and after, record the volume and appearance, and report hypotension, a rising heart rate or light-headedness at once. Discuss chapter question 33: 30 minutes after 4 L were drained, BP is 86/50 and HR 124.` });
  S({ k: "10.5 Nausea and vomiting", t: "Find the trigger, then choose the drug", max: 20, big: true, body: [
    { table: [["Trigger", "Think of", "Watch for"], ["**Drugs,** calcium, uremia", "Haloperidol, metoclopramide, ondansetron", "Restlessness, rigidity; constipation (ondansetron)"], ["**Slow stomach,** irritated gut", "Metoclopramide, domperidone", "**Not in complete bowel obstruction**"], ["**Movement**", "Dimenhydrinate, scopolamine", "Sedation, dry mouth, retention, **delirium**"], ["**Raised pressure** in the skull", "Dexamethasone", "High glucose, insomnia, thrush"]], w: [3.6, 4.4, 4.6], less: 0 },
    { box: "key", b: "Constipation is a common, **overlooked** cause of nausea." }], src: "From Table 10.7 of the chapter. On constipation: Cancer Care Ontario (2010b).",
    n: `Classes: haloperidol [first-generation antipsychotic]; metoclopramide [dopamine antagonist prokinetic]; ondansetron [5-HT3 receptor antagonist antiemetic]; domperidone [peripheral dopamine antagonist]; dimenhydrinate [antihistamine antiemetic]; scopolamine hydrobromide [anticholinergic]; dexamethasone [corticosteroid], also used in bowel obstruction. Restlessness and rigidity are extrapyramidal effects of the dopamine antagonists. Methotrimeprazine and olanzapine act on several receptors and cause sedation and hypotension. Haloperidol, metoclopramide, domperidone and ondansetron can prolong the QT interval. Domperidone: no more than 30 mg a day. Avoid haloperidol in Parkinson disease.

Anxiety, anticipation and smells also trigger nausea. Rule out bowel obstruction before a prokinetic is given.

For chronic nausea in advanced cancer, metoclopramide is recommended first, titrated to benefit. If it does not work, another dopamine antagonist such as haloperidol can be added or substituted.

Discuss chapter question 30: constant nausea 2 days after starting morphine, with normal calcium, bowel sounds and a soft stool today. Which pathway, and which drug?` });
  S({ k: "10.5 Bowel obstruction", t: "Complete obstruction: no prokinetic drugs", split: .56, max: 22, left: [
    { ul: ["**Colic,** distended abdomen", "**Large-volume vomiting**", "Little or **no stool or gas**"] },
    { cards: [{ h: "Comfort treatment", c: "accent5", b: ["**Octreotide:** fewer secretions, less colic", "Opioids under or through the skin", "Venting gastrostomy if it persists"] }], dot: true }], right: [{ fig: "f6" }], src: "Sources: Davis et al. (2021); Gonzalez-Ochoa et al. (2022).",
    n: `Malignant bowel obstruction is a complication of advanced abdominal and pelvic cancers, especially ovarian and colorectal. It is often partial and intermittent at first. The radiograph shows dilated loops with air-fluid levels.

Most of these clients are not candidates for surgery. Octreotide [somatostatin analogue]. Dexamethasone is also used, although the evidence is weaker. A nasogastric tube may relieve vomiting for a short time. A venting gastrostomy is more comfortable and may let the client taste food. A stent may be considered.

Discuss chapter question 31: colicky pain, large-volume vomiting and no flatus for 2 days. The orders include octreotide, hydromorphone, metoclopramide and haloperidol. Which one do you clarify before giving it?` });
  S({ k: "10.5 Eating, drinking and the mouth", t: "Cachexia cannot simply be “fed away”", split: .54, max: 22, left: [
    { cards: [{ h: "Help the family", c: "accent4", b: ["Favourite foods, **no pressure to finish**", "Near the end, **less appetite is expected**"] }, { h: "Mouth care", c: "accent5", b: ["Look **at least daily,** with a light", "Soft brush or swab; moisten the lips", "Report **white patches**"] }], cols: 1, dot: true }], right: [{ fig: "f8" }], src: "From section 10.5 of the chapter. On cachexia: Fearon et al. (2011).",
    n: `The picture shows thrush (oral candidiasis): creamy white plaques on a red lining that can be wiped off to leave a raw surface. Corticosteroids, antibiotics and dentures raise the risk. Report it so that an antifungal such as nystatin or fluconazole can be prescribed.

Offer frequent sips or ice chips if the client can swallow. In the last days, regular mouth care relieves the feeling of thirst better than fluids, and it is something families can do.

Cachexia combines low intake with abnormal metabolism. Treat what can be reversed: nausea, constipation, pain, thrush, depression. Explain that the body can no longer use food and fluid in the same way, and that reduced appetite and thirst are expected rather than a cause of suffering. Help families show care in other ways: mouth care, massage, or being present.

Fluids: in a trial of hospice clients with advanced cancer, 1 L of normal saline per day did not improve symptoms, quality of life or survival compared with placebo (Bruera et al., 2013). Decide by the client's goals and the burden.` });
  S({ k: "10.6 Skin", t: "Not every pressure injury can be prevented", split: .46, max: 22, left: [
    { ul: ["Special mattress, **heels floated,** clean dry skin", "If turning hurts: **analgesia first,** or small shifts", "A wound that will not heal: aim for **comfort**"] },
    { box: "key", b: "Still try, and **document** the care you offered." }], right: [{ fig: "f9" }], src: "Source: SCALE Expert Panel (2009).",
    n: `Red dots are pressure points when lying on the back. Blue dots are pressure points when lying on the side.

Reposition regularly. As death approaches, turning that causes pain or distress may be reduced, timed with analgesia, or replaced by small shifts, according to the client's wishes.

The skin can fail at the end of life. The Kennedy terminal ulcer is often pear- or butterfly-shaped, usually over the sacrum or coccyx, and appears suddenly in some people as they are dying (Beldon, 2010).

Wound comfort: give a breakthrough dose before dressing changes, manage exudate and odour, and choose dressings that need changing less often.

Edema usually has several causes. Elevate the limbs, moisturize gently, protect the skin. Compression bandaging is used only after assessment for arterial disease and with specialist advice. Diuretics may help in heart failure but do little for edema from low albumin or blocked lymphatics, and can worsen dehydration.` });
  S({ dark: true, k: "Mrs. Hart · Case 2, long-term care", t: "She has stopped humming", max: 22, body: [
    { vit: [["Temperature", "37.9 °C"], ["Resp. rate", "24", "", "bad"], ["SpO₂", "90%", "room air", "bad"], ["Sodium", "151", "135–145", "bad"], ["White cells", "13.8", "3.5–12.0", "bad"]] },
    { p: "Evelyn Hart, 88, has advanced Alzheimer's disease. For two days staff say she is “just tired.” She stares, stops mid-sentence and hardly eats. She guards her right side." },
    { box: "ask", b: "Is this her dementia, or something new? Her goals are comfort, in the home. What do you do first?" }],
    n: `At baseline Mrs. Hart walks with help, feeds herself finger foods, smiles at staff and hums along to music. Her son, Paul, is her substitute decision-maker. Her goals: keep her comfortable in the home, and avoid hospital transfer unless it would improve her comfort. HR 104, BP 108/62, crackles at the right base. Urea 15.8 mmol/L (HIGH), creatinine 132 µmol/L (HIGH).

Answers (chapter questions 23 to 26): something new. She shows signs of hypoactive delirium with an acute precipitant. Dehydration and probable infection are likely causes. The RPN consults the RN, notifies the NP promptly with an SBAR report, and informs her son Paul; the visit cannot wait until later in the week, and a transfer does not fit her goals unless it would improve her comfort. She cannot reliably report pain, so assess with an observational pain tool, give the ordered analgesic before care, and reassess with the same tool.` });
  S({ k: "10.6 Delirium", t: "The quiet kind is the one we miss", max: 22, body: [
    { cards: [{ h: "Recognize", c: "accent3", b: ["Sudden change in **attention,** up and down over the day", "**Hypoactive:** drowsy, withdrawn"] }, { h: "Look for a cause", c: "accent4", b: ["**Drugs, bladder, bowel, pain**", "Infection, low oxygen, high calcium"] }, { h: "Calm the room", c: "accent5", b: ["Day bright, night dark", "Glasses, hearing aids, family"] }], dot: true },
    { box: "meds", h: "Antipsychotics", b: "In a trial they made **mild to moderate** delirium worse. Keep them for severe distress or safety." }], src: "Sources: Watt et al. (2019); Agar et al. (2017).",
    n: `Hypoactive delirium is often mistaken for depression, fatigue or "just dying." Screen at least once per shift for clients at risk. Ask families whether the client "seems like themselves."

Also consider dehydration, organ failure, brain metastases and opioid-induced neurotoxicity. Many causes are reversible. Whether to investigate depends on the client's goals and the burden of the tests.

Use a consistent nurse and gentle reorientation without arguing.

The trial used oral risperidone [atypical antipsychotic] and haloperidol [first-generation antipsychotic]. If an antipsychotic is used for severe agitation, distressing hallucinations or safety concerns, give the lowest effective dose with close monitoring.

Terminal delirium, in the last days, usually cannot be reversed. The focus is comfort, safety and supporting the family. Benzodiazepines can worsen delirium; in the last days, midazolam may be added when an antipsychotic does not control the agitation.

Role play chapter question 28: Paul asks for haloperidol "on a schedule, so she stays calm."

Depression is not a normal part of dying, and it can be treated. Ask, "What has been the hardest part of this for you?" Palliative sedation is rare: for intolerable suffering that nothing else relieves, when death is expected soon. It is a team decision, with consent, and it is not MAID.` });

  d.part("The last days of life");
  S({ dark: true, k: "Mr. Beaulieu · Day 14", t: "“He's drowning. Please do something.”", max: 22, body: [
    { vit: [["Heart rate", "124"], ["Blood pressure", "84/50"], ["Breathing", "20-s pauses"], ["Knees", "Mottled"], ["Feet", "Cool"]] },
    { p: "He is unresponsive, and each breath gurgles loudly. Louise, the children and a **Métis Elder** are with him. The Elder asks whether the family may smudge and sing." },
    { box: "ask", b: "What is happening? What will you do, and what will you say to Louise and to the Elder?" }],
    n: `By day 12 Mr. Beaulieu was bedbound, taking only sips and drowsy most of the time (PPS 20%). While he was still capable, he said he wanted comfort care, no CPR, and to have Louise, their two children and a Métis Elder with him.

His breaths deepen, then become shallower, then pause for 20 seconds: Cheyne–Stokes breathing. These are expected signs that death is near.

Answers (chapter question 11): turn him onto his side with the head of the bed slightly raised. Explain that the sound comes from secretions he can no longer clear and that he is usually not aware of it. Support the smudging and singing. Do not suction deeply, and do not lay him flat on his back. Glycopyrrolate may reduce new secretions, but it cannot dry those already there. Oxygen does not correct this breathing.` });
  S({ k: "10.7 Signs of approaching death", t: "These signs are expected. Say so before they come", max: 20, big: true, body: [
    { table: [["You see", "It means", "You do"], ["Sleeping, **not eating or drinking**", "Falling brain perfusion", "Mouth care. Sips only if able to swallow"], ["**Cool, mottled** knees and feet", "Circulation is failing", "Light blankets, **no heating pads**"], ["**Pauses** in breathing", "Failing brainstem control", "Explain it. No oxygen for this alone"], ["**Gurgling**", "Pooled secretions", "**Turn to the side.** No deep suction"], ["**Restless,** moaning", "Pain, full bladder, constipation or delirium?", "Check bladder and position; breakthrough dose if pain is suspected"]], w: [3.6, 3.7, 4.8], less: 0 }], src: "From Table 10.8 of the chapter.",
    n: `The physiology in order, though it varies: intake stops and reserve is used up; cardiac output falls and vessels in the skin, limbs and kidneys constrict; the skin mottles; the brain loses perfusion; brainstem control of breathing fails; the swallow and cough reflexes are lost. Urine output falls, the pulse is weak and rapid.

Sleeping: reassure the family and switch essential medications to the SC route. Mottling: stop routine vital signs if they no longer guide care, and prepare the family that death may be hours to days away. On dark skin, mottling may show as darker or grey patches, so also feel for cool skin. Cheyne–Stokes breathing is not usually distressing to the client. For gurgling, raise the head slightly and give an ordered anticholinergic if needed. For restlessness, give an ordered sedative for agitation, and notify the prescriber if distress persists.

A Cochrane review found no measure for noisy breathing better than placebo once it is established (Wee & Hillier, 2008). In a later trial, an anticholinergic started when the dying phase was recognized made noisy breathing less common (van Esch et al., 2021). Turning the person and explaining the sound to the family matter most.

Try chapter question 34: which findings suggest death within hours to days?` });
  S({ k: "10.7 Comfort-focused care", t: "Stop what no longer helps; keep what does", max: 22, body: [
    { cards: [{ h: "Stop", c: "accent2", b: ["Routine blood work", "Frequent vital signs", "Non-essential drugs"] }, { h: "Have ready", c: "accent3", b: ["**Subcutaneous** drugs, before swallowing is lost", "PRN orders: pain, nausea, agitation, secretions"] }, { h: "Keep", c: "accent5", b: ["Mouth, eye and skin care", "**Talk and touch:** hearing may persist"] }], dot: true },
    { box: "safety", b: "Do not stop opioids **abruptly** in a client who is used to them." }], src: "From section 10.7 and Table 10.9 of the chapter.",
    n: `The essential medications. Pain or dyspnea: morphine or hydromorphone [opioid agonists], SC, with a breakthrough dose of about 10% of the 24-hour total; reduce or change the opioid if kidneys are failing and myoclonus appears. Nausea, or delirium with agitation: haloperidol, or methotrimeprazine for refractory agitation; check for urinary retention and pain first. Anxiety, severe agitation or seizures: midazolam [benzodiazepine], with sedation and respiratory depression that add to the opioid. Secretions: glycopyrrolate [anticholinergic], for example 0.4 mg SC every 4 hours as needed; start early; dry mouth and urinary retention.

Also continue gentle repositioning, continence care and a peaceful room. Offer privacy, invite the family to help with care, and respect rituals.

Fluids in the last days may worsen secretions, edema and breathlessness.

A family member asks, "Is the morphine what's making him die?" What would you say? Use this: opioids titrated to relieve pain or breathlessness aim at symptom relief. In the last days, falling consciousness is usually caused by the dying process, not by opioids.` });
  S({ k: "10.7 When to escalate", t: "Comfort care still means close watching", max: 22, body: [
    { cards: [{ h: "Not settling", c: "accent4", b: ["Pain, dyspnea, nausea or agitation after **two PRN doses**", "New **jerking,** hallucinations, confusion on opioids"] }, { h: "Sudden", c: "accent2", b: ["**Seizure, major bleed,** severe pain, breathlessness", "New **back pain with weak legs**"] }], dot: true },
    { box: "safety", h: "Rapid response", b: "A sudden change when goals of care are **not documented**, or the client **wants full treatment**" }], src: "From section 10.7 of the chapter.",
    n: `Notify the most responsible provider promptly, and an RN if you are an RPN. For a major bleed, stay and call for help, apply pressure with dark towels if the site can be reached, turn the client onto the side and give the sedation ordered in advance. For a seizure, stay, protect the client from injury and give the ordered midazolam. Full list: pain, dyspnea, nausea or agitation not relieved after two PRN doses; new myoclonus, hallucinations or confusion in a client on opioids; a respiratory rate below 8/min with difficulty rousing, or oxygen saturation below 85% with cyanosis, in a client who is not expected to be dying; new back pain with leg weakness, numbness or loss of bladder or bowel control; a seizure, a major bleed, sudden severe pain or sudden breathlessness; a sudden change in a client whose goals are not documented or who wishes full treatment, which is a medical emergency; a family member's concern about the care; or a death that was not expected, which may require coroner notification.` });
  S({ k: "10.7 SBAR", t: "Daniel and Priya call at night", max: 20, big: true, body: [
    { table: [["SBAR", "What Daniel says"], ["Situation", "“… He is comfort care only, and we believe he is actively dying with restlessness that isn't settling.”"], ["Background", "“He's 81 with end-stage heart failure. He's on hydromorphone 1 mg SC every hour PRN; a dose at 0100 had minimal effect. …”"], ["Assessment", "“… Bladder isn't distended. We think he has pain or terminal delirium and may die within hours. …”"], ["Recommendation", "“We'd like an order to increase his breakthrough dose and add midazolam SC PRN for agitation. …”"]], w: [2.6, 9.2], less: 0 },
    { box: "ask", b: "Priya worried that calling was “bothering” people. Which cues told Priya to involve the RN?" }], src: "From the Practice Story in section 10.7 of the chapter.",
    n: `Mr. Kowalski, 81, had been on comfort care for two days. Around 0200 his breathing changed, his knees were mottled, and he was moaning and pulling at his sheets. Priya, the RPN, checked his bladder, turned him onto his side and gave his ordered glycopyrrolate. He was changing quickly, so Priya asked Daniel, the charge RN, to see him.

The rest of the call. Situation: "This is Daniel, the charge RN, with Priya, the RPN caring for Mr. Kowalski in room 412." Background: "Glycopyrrolate was given at 0200." Assessment: "Cheyne–Stokes breathing, noisy secretions, mottled knees, heart rate 118, unresponsive to voice, moaning and agitated. ... His daughter is distressed." Recommendation: "Could you also call his daughter, Maria?"

He settled within half an hour of the new orders and died at 0540 with Maria holding his hand.

Activity: in threes, make the call. The listener says what was missing.` });
  S({ k: "10.7 After death", t: "Pronouncing is not the same as certifying", max: 22, body: [
    { cards: [{ h: "Pronounce", c: "accent3", b: ["An opinion that life has ended", "An **expected** death: any nurse with the knowledge, skill and judgment, **if policy allows**"] }, { h: "Certify", c: "accent2", b: ["The legal **certificate**", "**Never RPNs.** RNs in few cases, and **not in a public hospital**"] }, { h: "Care", c: "accent5", b: ["Time with family **first**", "**Ask** about washing, prayer and touch"] }], dot: true },
    { box: "safety", b: "Coroner's case? **Leave tubes and devices in place.**" }], src: "Source: College of Nurses of Ontario (n.d.-a, n.d.-b).",
    n: `To pronounce, follow your organization's policy for the steps and for how long to look and listen: no response to voice or pain, no breathing and no breath sounds, no central pulse and no heart sounds, and pupils fixed and dilated. Note the time and who was present.

Since July 1, 2025, Ontario RNs in the General Class may complete the Medical Certificate of Death only when all of these apply: an established nurse–patient relationship during the last illness; an expected death with a terminal diagnosis documented by a physician or NP; a predictable decline with no unexpected events; and a death that did not result from MAID. Not in public hospitals, and not if the coroner may be involved or a family member raises concerns. When in doubt, do not complete it.

For expected deaths at home, an Expected Death in the Home protocol lets the nurse, the physician or NP and the funeral home work together without an emergency response.

Care of the body: follow policy for tubes, close the eyes and mouth if possible, lay the body flat with a pillow under the head, wash and dress the person. Document the time, who pronounced, who was notified and what happened to belongings.

Discuss chapter question 12: Mr. Beaulieu died in an Ontario public hospital. Can the RN certify?` });

  d.part("Grief, and wrap-up");
  S({ k: "10.8 Grief", t: "Grief has no fixed stages", split: .5, max: 22, left: [
    { cards: [{ h: "People move between", c: "accent5", b: ["**The loss:** yearning, remembering", "**Daily life:** tasks, new roles, laughing"] }], dot: true },
    { box: "teach", h: "What to say", b: "Use the person's **name**, and the words **“died”** and **“death.”**" },
    { box: "key", h: "Refer", b: "Intense, disabling grief **12 months** or more after the death" }], right: [{ fig: "f15" }], src: "Sources: Stroebe and Schut (1999); Prigerson et al. (2021).",
    n: `The picture is one version of the Kübler-Ross stages. The words are useful, but grief is not linear. People move back and forth, skip some and may never reach "acceptance." Assess the person, not the stage.

The dual process model describes moving between loss-oriented and restoration-oriented stressors. Returning to work or laughing does not mean a person did not care. Relief after a long illness is common and normal.

Prolonged grief disorder is diagnosed in adults at 12 months or later, with intense yearning or preoccupation, identity disruption, a sense that life is meaningless and major impairment. Nurses do not diagnose it. They recognize warning signs and refer.

Support families: offer time, privacy and presence; say what happens next, who to call and where to find bereavement support. Silence is often more helpful than reassurance. Higher risk: long-term primary caregivers, people with little support, and sudden or traumatic deaths. Ask caregivers directly, "How are you managing?"

Discuss chapter question 35: which of four bereaved people should be referred?` });
  S({ k: "10.8 Caring for the carer", t: "Nurses grieve too", max: 22, body: [
    { cards: [{ h: "Moral distress", c: "accent4", b: ["You know the **right action** but feel **unable to take it**"] }, { h: "What protects you", c: "accent5", b: ["**Debriefing** and peer support", "An **ethics** consultation", "A moment of silence"] }, { h: "Boundaries", c: "accent3", b: ["Close bonds are part of the work, **within limits**", "The same limits apply to **families**"] }], dot: false },
    { box: "ask", b: "A week after Mr. Lindqvist died, his daughter sends the nurse a friend request and a $150 gift card. What would you say to her?" }], src: "Sources: College of Nurses of Ontario (2021, 2026b).",
    n: `Moral distress can arise when treatment you believe is burdensome continues, when symptoms are not controlled, or when your beliefs about MAID differ from a client's choice. Employee assistance programs also help. Recognizing your limits and seeking support is part of professional practice, not a sign of weakness.

CNO expects nurses not to enter friendships or personal relationships with clients, not to connect with them on personal social media, and not to accept gifts of more than token value. Families are part of the unit of care, so the same boundaries apply to them.

Answer to the discussion (chapter question 32): Ms. Okafor, the RPN, thanks the daughter and kindly declines both the friend request and the gift card. Talk it through with a colleague or manager.` });
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: write down one sentence you would say to a family member at the bedside of someone who is dying. Share it with a partner.

For next time: Case 1 and Case 2 online, and the practice questions for sections 10.1 to 10.8. If today was hard, please talk to someone.`);
  d.closing(["Abernethy", "Agar", "Alberta Health", "Anderson", "Beldon", "Bruera", "Canadian Institute for Health Information. (2023)", "Cancer Care Ontario. (2010b)", "Cancer Care Ontario. (n.d.-b)", "College of Nurses of Ontario. (2021)", "College of Nurses of Ontario. (2025)", "College of Nurses of Ontario. (2026a)", "College of Nurses of Ontario. (2026b)", "College of Nurses of Ontario. (n.d.-a)", "College of Nurses of Ontario. (n.d.-b)", "Davis", "Downar", "Fearon", "Gonzalez", "Government of Canada", "Health Canada", "Health Care Consent", "Health Quality", "Healthcare Improvement Scotland. (n.d.)", "Island Health", "Lim", "Murray", "Nadin", "Ontario Health atHome", "Ontario Health (Cancer Care Ontario). (n.d.-a)", "Ontario Health (Cancer Care Ontario). (n.d.-b)", "Prigerson", "Queen's", "SCALE", "Stroebe", "Watanabe", "Watt", "Wee", "World Health"]);
};
