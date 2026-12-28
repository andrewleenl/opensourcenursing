// Chapter 21. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch21_.*\.pptx$/.test(f));
exports.caps = {
  f2: "Time course of the immune response.",
  f3: "The four types of hypersensitivity.",
  f4: "Urticaria (hives).",
  f5: "Signs and symptoms of anaphylaxis by body system.",
  f6: "Holding an epinephrine auto-injector.",
  f7: "Placing a tuberculin skin test.",
  f8: "Structure of HIV.",
  f9: "Natural history of untreated HIV infection.",
  f10: "Main symptoms of acute HIV infection." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f7", topics: ["When the immune system is too weak", "Anaphylaxis: recognize it, treat it first", "Is it really an allergy?", "HIV: test, treat, prevent, respect"],
    n: `Welcome to Chapter 21. This chapter is about what happens when the immune system goes wrong. The response can be too weak, as in immunodeficiency; aimed at a harmless target, as in allergy; excessive and body-wide, as in anaphylaxis; or slowly destroyed by a virus, as in HIV.

We follow Rose Martel, 68, who is about to receive a new IV antibiotic, and Lena Petrov, 39, who has had a cough for three weeks.

Timing for two hours: immunity and immunodeficiency, about 25 minutes; hypersensitivity, anaphylaxis and allergy, about 45; HIV, about 50.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Plan care when **immunity is weak**", "Compare **four types** of hypersensitivity", "Recognize and treat **anaphylaxis**", "Tell a **true allergy** from intolerance", "Explain **HIV,** its tests, treatment and prevention", "Give **stigma-free,** confidential care"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things. You will also evaluate the response to epinephrine, support penicillin de-labelling, teach adherence, respond therapeutically to fear and shame, and match clients to an RPN or RN.

Going Deeper boxes are required for RN students and optional for PN students. Advanced boxes are optional for PN students.` });
  S({ dark: true, k: "Mrs. Martel · Case 1, medical unit, 13:30", t: "“So I just avoid penicillin”", max: 22, body: [
    { vit: [["Temperature", "38.1 °C", "", "bad"], ["Heart rate", "82"], ["Blood pressure", "142/84"], ["Resp. rate", "18"], ["SpO₂", "96%", "room air"], ["Weight", "72 kg"]] },
    { p: "Rose Martel, 68, has **cellulitis**. She takes **metoprolol** and **ramipril** and has mild asthma. “I broke out in **hives all over after amoxicillin** when I was a teenager.” Her record says “**no known drug allergies**.” **Cefazolin** 2 g IV is ordered for 14:00." },
    { box: "ask", b: "What must be sorted out before 14:00, and with whom?" }],
    n: `She also has type 2 diabetes. WBC 13.2, high; random glucose 12.4, high; creatinine 82, normal.

Answer (chapter question 1): the generalized hives after amoxicillin. That is a possible IgE-mediated reaction, her record wrongly says she has no allergies, and cefazolin [first-generation cephalosporin] is a related beta-lactam. Clarify it with the prescriber and pharmacist and document the reaction before the first dose.

Do not reveal what happens next.` });

  d.part("The immune response");
  S({ k: "Introduction", t: "Two arms that work together", max: 22, body: [
    { cards: [{ h: "Innate: fast, not specific", c: "accent3", b: ["Skin and mucous membranes", "**Neutrophils,** macrophages, mast cells", "Acts within **minutes to hours**"] }, { h: "Adaptive: slower, specific, remembers", c: "accent5", b: ["**B cells** make antibodies", "**CD4 helper T cells** coordinate it all", "**CD8 T cells** kill infected cells"] }], dot: true },
    { table: [["Test", "Typical adult range"], ["Absolute neutrophil count (ANC)", "3.0–5.8 × 10⁹/L"], ["CD4 count", "500–2,000 × 10⁶/L"]], w: [6, 6], less: 0 }], src: "Sources: Royal College of Physicians and Surgeons of Canada (2018), for the ANC; Medical Council of Canada (2020), for the CD4 count.",
    n: `Infection risk climbs once the neutrophil count is below 1.5 and becomes likely below 0.5 (Canadian Cancer Society, n.d.). A CD4 count below 200 defines AIDS. Ranges vary between laboratories.

Lymph nodes enlarge when they respond to infection or cancer, so palpate the cervical, axillary and inguinal nodes. The spleen defends against blood-borne bacteria, especially encapsulated organisms.

Each disease in this chapter is a failure of control: a failure to respond, a misdirected response, or loss of the CD4 cells at the centre.` });
  S({ k: "21.1 Memory", t: "The second meeting is faster and stronger", split: .42, max: 21, left: [
    { ul: ["**First exposure:** days to weeks to peak", "**Next time:** sooner, higher, longer", "This is how **vaccines** protect", "It is also why an **allergic reaction** needs an earlier exposure"] },
    { box: "meds", h: "Live vaccines", b: "Generally **withheld** in severe immunosuppression. **Check first.**" }], right: [{ fig: "f2" }], src: "From section 21.1 of the chapter.",
    n: `Memory B and T cells are already waiting at the second exposure. Without enough helper cells, B cells make weaker antibody responses and cytotoxic T cells are poorly activated. This is the core of HIV infection.

Active immunity comes from the person's own response: infection or vaccination, slow to start, long-lasting. Passive immunity uses ready-made antibodies: across the placenta, in breast milk, or by injection such as rabies immune globulin; immediate, but it wanes.

Live vaccines include measles–mumps–rubella, varicella, rotavirus, live attenuated influenza, yellow fever, oral typhoid and BCG; the recombinant zoster vaccine is not live. The severity of the next allergic reaction cannot be predicted from the last one.

Live vaccines are withheld or timed carefully in advanced HIV, high-intensity immunosuppression and transplant recipients. Inactivated vaccines are safe but may produce weaker responses. Check the immunization guidance and the client's treatment with the prescriber or pharmacist.` });

  d.part("When immunity is weak");
  S({ k: "21.2 Immunodeficiency", t: "Most weak immune systems are acquired", max: 21, body: [
    { table: [["Cause", "Watch for"], ["**Chemotherapy,** radiation to marrow", "Bacterial **sepsis,** fungal infection"], ["**Prednisone** and other corticosteroids", "**Masked fever;** opportunistic infection with prolonged high doses"], ["**Transplant and autoimmune** drugs", "Shingles, cytomegalovirus, Pneumocystis"], ["**Biologic** agents", "**Tuberculosis or hepatitis B** waking up"], ["**HIV**", "Opportunistic infections and cancers"], ["**No working spleen**", "**Overwhelming sepsis**"], ["Malnutrition, **diabetes,** kidney disease, cirrhosis", "Lung, urine, skin and foot infections"]], w: [6, 6], less: 0 }], src: "From Table 21.5 of the chapter.",
    n: `Primary immunodeficiency is genetic and usually shows in childhood: infections that are recurrent, unusually severe, slow to clear, or caused by unusual organisms.

Drug examples: tacrolimus [calcineurin inhibitor immunosuppressant], methotrexate [antimetabolite], infliximab [TNF inhibitor biologic], rituximab [anti-CD20 monoclonal antibody].

No working spleen: a lifelong risk of sudden, overwhelming bloodstream infection. These clients need pneumococcal, meningococcal and Haemophilus influenzae type b vaccines, at least two weeks before a planned splenectomy.

Older adults: immune function declines with age. Pneumonia or a urinary infection may show only as new confusion, falls or reduced intake. Up-to-date immunization and a low threshold for assessment protect them.` });
  S({ k: "21.2 Recognizing infection", t: "The usual signs may be missing", split: .5, max: 21, left: [
    { ul: ["No pus, little redness, **maybe no fever**", "**Small changes matter:** a modest temperature rise, new fatigue, cough, mild confusion, a slight drop in BP", "Check mouth, skin folds, perineum, lines, wounds, lungs, urine", "**Trend,** and escalate early"] }], right: [
    { box: "safety", h: "Febrile neutropenia is an emergency", b: ["**Notify immediately**", "**Blood cultures,** without delaying antibiotics", "**IV antibiotics** as fast as possible, within **1 hour** of triage", "**No rectal** temperatures or medications"], dot: true },
    { box: "scope", h: "UCP, stable client", b: "Report **38.0 °C or higher** right away. **You** assess." }], src: "Sources: Alberta Health Services (2014), for febrile neutropenia; Taplitz et al. (2018), for the 1-hour target; College of Nurses of Ontario (2025), for unregulated care providers.",
    n: `Fever, redness and pus are made by the immune response itself. A client on high-dose prednisone may have a perforated bowel with only mild tenderness.

Definition in adults receiving cancer treatment: a temperature higher than 38.3 °C, or higher than 38.0 °C for more than one hour, with chemotherapy in the past month and a neutrophil count below 0.5, or below 1.0 and expected to fall below 0.5 within 48 hours. It needs an immediate complete blood count. Monitor for sepsis.

Priorities in order: recognize infection early; prevent it, with hand hygiene, standard precautions, aseptic line care and removing devices as soon as they are not needed; protect nutrition and skin; give growth factors and antimicrobials on time; teach. Tell the UCP exactly which findings to report.

Then try chapter questions 9, 10 and 14.` });

  d.part("Hypersensitivity and anaphylaxis");
  S({ k: "21.3 Hypersensitivity", t: "Four types, sorted by what does the damage", split: .4, max: 21, left: [
    { ul: ["**Type I:** IgE, **minutes.** Anaphylaxis", "**Type II:** antibodies on cells. **Wrong blood type**", "**Type III:** immune complexes, **hours to days.** Joints, kidneys, skin", "**Type IV:** T cells, **1 to 3 days or longer.** Contact rash, TB skin test"] }], right: [{ fig: "f3" }], src: "From section 21.3 of the chapter.",
    n: `Type I onset is seconds to minutes, usually within a few hours. It needs prior sensitization: the first exposure makes IgE, which coats mast cells; the next exposure releases histamine and other mediators.

Type II onset is minutes to hours: stop the transfusion; monitor for hemolysis, kidney injury and shock. Type III: monitor urine, creatinine, joints and skin; serum sickness can take days to weeks. Type IV: identify and avoid the trigger, and recognize severe skin reactions.

Not every reaction is allergy. A rapid vancomycin infusion can cause flushing, itching and hypotension by direct histamine release. It is usually managed by slowing the infusion. Whatever the mechanism, treat a severe reaction with airway, breathing and circulation support, and epinephrine when anaphylaxis criteria are met.

Going Deeper, RN required and PN optional: Th2 cells signal B cells to make IgE.

Then try chapter questions 11 and 18.` });
  S({ k: "21.4 Hives and angioedema", t: "Swelling of the tongue is an airway emergency", split: .55, max: 21, left: [
    { cards: [{ h: "Hives", c: "accent3", b: ["Raised, **itchy** wheals", "Each wheal usually fades within **24 hours**"] }, { h: "Angioedema", c: "accent2", b: ["Deeper: lips, tongue, eyelids", "**Tight or painful,** less itch"] }], dot: true },
    { box: "meds", h: "New lip or tongue swelling on an ACE inhibitor", b: "**Hold the dose. Urgent airway assessment.** Report to the prescriber **at once,** even after years on the drug." }], right: [{ fig: "f4" }], src: "Sources: Cardona et al. (2020); Bausch Health, Canada Inc. (2021).",
    n: `On darker skin the redness of hives may not show: look in good light, feel for raised areas and ask about itch.

ACE inhibitor angioedema comes from bradykinin, not histamine. It usually has no hives and does not respond to antihistamines, corticosteroids or epinephrine in the usual way. It needs airway protection and specialist therapies. The product monograph directs that the drug be stopped immediately.

Allergic rhinitis: avoid the allergen; intranasal corticosteroid; a less sedating antihistamine such as cetirizine. Diphenhydramine [first-generation antihistamine] raises the risk of confusion, urinary retention and falls in older adults, so question its routine use.

Then try chapter question 16, RN: Mr. Dupuis.` });
  S({ dark: true, k: "Mrs. Martel · 14:12, twelve minutes into the cefazolin", t: "“My skin is so itchy and my throat feels tight”", max: 22, body: [
    { vit: [["Heart rate", "104", "was 82", "bad"], ["Blood pressure", "92/58", "was 142/84", "bad"], ["Resp. rate", "26", "was 18", "bad"], ["SpO₂", "91%", "room air", "bad"]] },
    { p: "Her voice is **hoarse**. Raised red wheals cover her chest and arms. **Expiratory wheeze** in both lungs." },
    { box: "ask", b: "What is happening? What could kill her first? What are your first three actions?" }],
    n: `Give pairs one minute, then take answers. Before the dose, the nurse recorded the amoxicillin reaction and reviewed it with the prescriber and pharmacist, who judged the risk of a cross-reaction to be low and continued the order.

Answers (chapter questions 2 and 3): anaphylaxis to cefazolin: skin signs with breathing problems and a fall in systolic pressure of about 35% from admission. The most immediate threat is swelling of her larynx. This may be a separate allergy to cefazolin, not a result of her penicillin history.

First actions: stop the infusion, call for help, give IM epinephrine under the medical directive. The next slides show the criteria and the sequence.` });
  S({ k: "21.4 Recognize anaphylaxis", t: "Anaphylaxis can come without hives", split: .5, max: 20, left: [
    { cards: [{ h: "Skin or mucosal signs, plus one", c: "accent4", b: ["**Breathing** difficulty", "**Low BP** or organ dysfunction", "**Severe gut** symptoms"] }] },
    { cards: [{ h: "Or: after a likely allergen", c: "accent2", b: ["Sudden **low BP, wheeze or throat** involvement, **even with no skin signs**"] }] },
    { box: "key", h: "Common triggers", b: "**Foods, medications, insect stings.** Also latex, exercise, unknown" }], right: [{ fig: "f5" }], src: "Source: Cardona et al. (2020), for the criteria.",
    n: `The symptoms come on suddenly. Low blood pressure in adults is a systolic below 90 mmHg, or a fall of more than 30% from baseline.

Why: mast cells in many tissues release mediators at once. Vessels widen and leak, which is distributive shock, and airway muscle tightens.

Higher risk of a severe reaction: previous anaphylaxis, poorly controlled asthma, delayed epinephrine, exercise, alcohol, NSAIDs, infection, beta-blockers or ACE inhibitors, standing up during a reaction, older age with heart disease. Cost and distance from care matter too.

A sense of impending doom, anxiety or confusion is an early warning of shock. Vomiting with other organ signs is not "just gastroenteritis." It is a clinical diagnosis: never delay treatment for tests such as tryptase.` });
  S({ k: "21.4 What to do first", t: "Epinephrine first, at the same time as ABC", max: 21, body: [
    { steps: ["**Stop the trigger.** New line of normal saline", "**Call** the rapid response team", "**Epinephrine 1 mg/mL IM,** outer thigh: **0.01 mg/kg,** maximum **single** dose **0.5 mg** in adults", "**Lie flat, legs raised** if BP is low. Upright **only if** breathing is the main problem and BP is maintained", "**High-flow oxygen,** large-bore IV, fluid boluses as ordered", "**Repeat every 5 to 15 minutes** as needed"], cols: 2 },
    { box: "safety", b: "**Antihistamines never replace or delay epinephrine.** Never stand the client up." },
    { box: "key", h: "Then watch", b: "Symptoms can return **1 to 78 hours** later: a **biphasic** reaction" }], src: "Sources: Cardona et al. (2020); Li et al. (2021); Shaker et al. (2020), for biphasic reactions.",
    n: `Use the 1 mg/mL solution. Give it without waiting for a prescriber when a medical directive or order allows it. Upright only if blood pressure is maintained; left lateral if pregnant. Remove a stinger by scraping.

Adjuncts after epinephrine: salbutamol for wheeze, antihistamines for itch and hives, sometimes corticosteroids. None reverses airway obstruction or shock.

Expect brief tremor, pallor, anxiety, palpitations and headache. Act on chest pain, ventricular dysrhythmias or severe hypertension. Reassess vital signs every 5 minutes. Watch for fluid overload in heart or kidney failure.

Escalate if there is no improvement within 5 to 15 minutes of the first dose, or if symptoms recur. Observe at least six hours if the first reaction was severe or needed more than one dose. Older age is not a reason to withhold it.

Document times, update the allergy record and report the drug reaction.

No response to repeated IM doses: escalate to the critical care team at once and keep reassessing.

Advanced, optional for PN students: an epinephrine infusion titrated by critical care. For a client on a beta-blocker who does not respond well to epinephrine, the team may also give glucagon, although the evidence is very limited.` });
  S({ k: "21.4 Clinical safety", t: "Five epinephrine traps", max: 21, body: [
    { table: [["Trap", "Do this instead"], ["**Wrong route:** pushed IV", "**IM,** anterolateral thigh"], ["**Wrong strength:** 0.1 mg/mL is for cardiac arrest", "**1 mg/mL** for IM. Read the label aloud, **confirm with a colleague**"], ["**Delay:** waiting for an antihistamine to work", "Give it **now** under the order or directive"], ["**Posture:** sitting or standing them up", "Keep a hypotensive client **lying down**"], ["**Going home too soon**", "Follow observation orders, teach **return precautions**"]], w: [5.4, 6.6], less: 0 }], src: "From the Clinical Safety box in section 21.4.",
    n: `Epinephrine [alpha- and beta-adrenergic agonist] is a high-alert medication. An undiluted 1 mg/mL dose pushed IV can cause severe hypertension, ventricular dysrhythmias and myocardial infarction. IV epinephrine is used only by critical care teams on continuous cardiac monitoring.

Emergency carts hold both strengths. Delay is the most common fatal error. Sitting or standing a hypotensive client can cause sudden cardiac arrest from an empty ventricle.

Why epinephrine comes first: alpha-1 effects constrict vessels and reduce airway edema, beta-1 effects strengthen the heart, and beta-2 effects open the airways and reduce further mediator release. No other drug does all of this.` });
  d.q("q5", { k: "Mrs. Martel · the first dose · RN", t: "How much, and by what route?", why: [["A", "72 kg × 0.01 mg/kg = 0.72 mg, **above the 0.5 mg maximum.** 0.5 mg ÷ 1 mg/mL = **0.5 mL IM**"], ["Not B", "Correct calculation, but over the **maximum adult dose**"], ["Not C", "That is the **cardiac arrest** strength, given IV"], ["Not D", "Not the route for anaphylaxis: **IM into the anterolateral thigh**"]],
    n: `Have students work it out alone, then compare with a partner. Ask them to say the strength and the route out loud.`,
    na: `She takes metoprolol, a beta-blocker, which can blunt the response to epinephrine. The team should expect that she may need more than one dose and call for advanced help early (chapter question 4). There is no absolute contraindication to IM epinephrine in anaphylaxis.` });
  S({ dark: true, k: "Mrs. Martel · epinephrine given at 14:15", t: "What would you do at 14:20?", max: 20, body: [
    { table: [["", "14:12", "14:20", "14:35"], ["BP", "92/58", "**84/50**", "118/70"], ["Heart rate", "104", "110", "112"], ["Resp. rate", "26", "28", "20"], ["SpO₂", "91% room air", "92% on 10 L/min", "96% on 4 L/min"], ["Voice, chest", "Hoarse, wheeze", "**Hoarse, wheeze**", "Normal, clear"], ["Skin", "Chest and arms", "Chest, arms, back", "Faint, on back"]], w: [2.4, 3.1, 3.3, 3.2], less: 0 },
    { box: "ask", b: "Name three actions at 14:20. Which 14:35 finding tells you most?" }],
    n: `Answers (chapter questions 6 and 7, RN). At 14:20: lay her supine with legs raised; prepare and give a second IM dose of epinephrine; give rapid crystalloid boluses as ordered. Do not sit her up while she is hypotensive.

At 14:35 the normal voice, clear chest and BP of 118/70 show that airway, breathing and circulation have recovered. A fast heart rate is an expected effect of epinephrine.

A tryptase drawn at 15:10 is 24.6 (3.8 to 11.4, high), which supports the diagnosis. She goes to a monitored bed for extended observation and her antibiotic is changed.` });
  S({ k: "21.4 Clinical judgment · SBAR", t: "“I believe he is having anaphylaxis”", max: 20, big: true, body: [
    { table: [["SBAR", "To the rapid response team"], ["Situation", "“I am calling about Mr. K. in bed 12. I believe he is having anaphylaxis to IV piperacillin-tazobactam … started at 14:05.”"], ["Background", "“He is 64, admitted with pneumonia, takes metoprolol …, and has no documented allergies.”"], ["Assessment", "“… hives, a hoarse voice and wheeze. BP is 84/50, HR 122, RR 28, SpO₂ 89% on room air. I stopped the infusion, gave epinephrine 0.5 mg IM at 14:17, and started oxygen …”"], ["Recommendation", "“Please come now. He may need a second epinephrine dose and airway support. His beta-blocker may blunt his response. …”"]], w: [2.6, 9.2], less: 0 },
    { box: "ask", h: "In pairs", b: "Now give this report for Mrs. Martel, at 14:17." }], src: "From the Clinical Judgment box in section 21.4.",
    n: `Points to listen for in Mrs. Martel's report. Situation: anaphylaxis to cefazolin started at 14:00. Background: 68, cellulitis, hives after amoxicillin as a teenager, takes metoprolol and ramipril, mild asthma. Assessment: hives, hoarse voice, wheeze, BP 92/58, heart rate 104, respiratory rate 26, SpO₂ 91% on room air at 14:12; infusion stopped, epinephrine 0.5 mg IM given at 14:15, oxygen started. Recommendation: come now; she may need a second dose and airway support; the beta-blocker may blunt her response.` });
  S({ k: "21.4 Scope in practice", t: "Every nurse acts. Then match the client", max: 21, body: [
    { cards: [{ h: "RPN: stable, predictable", c: "accent5", b: ["**Well-documented** allergy, routine medications", "**Auto-injector** teaching", "**Any nurse:** stop, call, give IM epinephrine when authorized and competent"] }, { h: "RN, or RPN consulting closely with an RN", c: "accent3", b: ["Anaphylaxis **in the past 24 hours**", "**More than one** epinephrine dose", "**Airway** involvement or low BP"] }], dot: true },
    { box: "scope", h: "RPNs consult for", b: "Any **breathing or circulation** sign; a **second dose** or no improvement; **recurrence;** a beta-blocker or ACE inhibitor; **new angioedema on an ACE inhibitor;** or when **unsure**" }], src: "From the Scope in Practice box in section 21.4. See also College of Nurses of Ontario (2026c).",
    n: `"Authorized" means an order or medical directive. The clients in the RN column, and those on beta-blockers with a refractory reaction, are more appropriately assigned to an RN, or to an RPN working in close consultation with an RN.

Before you perform an activity, check your authority, your competence and the context of your practice, and consult or transfer care when that is needed for safe care.` });
  S({ k: "21.4 Teaching", t: "Inject first, then call 9-1-1", split: .62, max: 21, left: [
    { steps: ["Grip it in your **fist, needle end down**", "Remove the **safety cap**", "Press firmly into the **outer thigh;** clothing is fine", "**Hold** for the time in the instructions", "**Call 9-1-1,** even if you feel better. Lie down, **legs raised;** sit up if breathing is hard"] },
    { box: "teach", b: "**Carry it always;** many people carry two. Symptoms come back? **Use your second one,** call 9-1-1." }], right: [{ fig: "f6" }], src: "From the Patient Education box in section 21.4.",
    n: `If breathing is the trouble, sit up instead of lying down. Teach when to inject: hives or flushing plus trouble breathing, throat tightness, a hoarse voice, repeated vomiting, dizziness or fainting. Breathing or heart symptoms on their own can also be anaphylaxis.

Check the expiry date and keep it at room temperature, not in the car. Read food labels every time, wear medical identification, and tell every provider and pharmacist.

Every client discharged after anaphylaxis should receive a prescription for an auto-injector and a referral to an allergist or immunologist. In Canada auto-injectors are now marketed in 0.15 mg and 0.3 mg doses; the 0.5 mg device was recalled and is no longer marketed. A 2 mg epinephrine nasal spray is authorized for people who weigh 30 kg or more. Teach the device the client actually has.

Children: 0.01 mg/kg. The 0.15 mg device is suggested for a child under 15 kg when no lower dose is available. Infants may have no hives: watch for irritability, drowsiness and vomiting after a new food.

Before this slide, ask chapter question 17. Then try question 8.` });

  d.part("Is it really an allergy?");
  S({ k: "21.5 Penicillin allergy", t: "Most penicillin “allergies” are not", split: .42, max: 21, left: [
    { stat: "90–95%", b: "of people who report a penicillin allergy are **not truly allergic**" },
    { box: "key", b: "A false label brings **less effective antibiotics** and more **MRSA** and **C. difficile**." }], right: [
    { table: [["Risk", "History"], ["**Low**", "Nausea or diarrhea; family history only; **taken since without trouble**"], ["**Intermediate**", "Rapid **hives,** angioedema or anaphylaxis"], ["**High**", "**Blistering, peeling** skin, or DRESS: **never again**"]], w: [2.6, 6.6], less: 0 }], src: "Source: McCullagh and Chu (2019).",
    n: `About 10% of people report a penicillin allergy. Either an intolerance was mislabelled, or IgE-mediated allergy faded over time.

Low risk: the label can usually be corrected or removed. Intermediate: referral for allergy assessment, skin testing and supervised challenge. High: Stevens-Johnson syndrome, toxic epidermal necrolysis or DRESS (drug reaction with eosinophilia and systemic symptoms) needs strict avoidance of beta-lactams, and skin testing is contraindicated.

Cross-reactivity between penicillins and cephalosporins is low and depends mainly on a shared side chain; cefazolin has a unique side chain (Jeimy et al., 2020). Do not assume that every cephalosporin is unsafe: clarify, document, and let the prescriber and pharmacist choose.

MRSA is methicillin-resistant Staphylococcus aureus.

Before this slide, ask chapter question 13.` });
  S({ k: "21.5 Taking the history", t: "Write down what happened, not just the drug", max: 21, body: [
    { cards: [{ h: "Ask", c: "accent3", b: ["**What exactly** happened?", "**How soon** after the dose? How long did it last?", "**How long ago?** How old were you?", "Taken it, or a **related drug, since?**", "**Blistering,** peeling, mouth sores, fever or organ problems?"] }, { h: "Role play", c: "accent5", b: ["Admitted with cellulitis: “I'm allergic to **amoxicillin**.”", "Ten years ago it gave him **diarrhea**", "He has since taken **cephalexin** without problems", "**What do you write? Whom do you tell?**"] }], dot: true }], src: "From Table 21.12 and the Clinical Judgment box in section 21.5.",
    n: `Points to listen for: diarrhea is a known side effect, not an immune reaction, and he has since tolerated a related beta-lactam: a low-risk history. Document the actual reaction ("diarrhea, 10 years ago, not allergic") and share it with the prescriber and pharmacist, who can consider correcting the label.

Timing points to the mechanism. Immediate reactions, usually within an hour, are typically IgE-mediated. Delayed reactions, hours to weeks, are usually T-cell-mediated; most are harmless rashes. A small minority are emergencies, with skin detachment, mucosal ulcers, or rash with fever and organ involvement: the drug class must be avoided for life.` });
  S({ k: "21.5 Latex and contact allergy", t: "Two kinds of latex reaction", max: 21, body: [
    { cards: [{ h: "Type I latex", c: "accent2", b: ["Hives up to **anaphylaxis**", "Worst when latex touches **mucous membranes or surgical sites**"] }, { h: "Type IV: contact dermatitis", c: "accent3", b: ["Itchy, eczema-like rash **1 to 3 days** later", "Latex additives, **nickel,** fragrance, hair dye"] }], dot: true },
    { box: "safety", h: "Client with latex allergy", b: "**Allergy band and chart alert, latex-safe** room and supplies. **Tell every department,** including the operating room." },
    { box: "key", h: "Higher risk", b: "Health care workers, many surgeries, allergy to **banana, avocado or kiwi**" }], src: "From section 21.5 of the chapter.",
    n: `Latex is found in some gloves, catheters, tourniquets, blood-pressure cuffs and balloons. Schedule the client as the first case in the operating room where policy requires.

Contact dermatitis: avoid the allergen and use a short course of a topical corticosteroid. Patch testing: allergens are taped to the upper back for 48 hours and the sites are read over the following days.

Then try chapter question 15.` });
  S({ k: "21.5 Tuberculin skin test", t: "Measure the firm part, not the redness", split: .48, max: 21, left: [
    { ul: ["**Intradermal,** inner forearm: a pale wheal **6 to 10 mm**", "Read at **48 to 72 hours**", "**Palpate** and record **millimetres,** even 0"] },
    { box: "key", h: "Positive", b: "**5 mm** or more: HIV, recent close contact, some X-ray changes. **10 mm** or more: most others" }], right: [{ fig: "f7" }], src: "Source: Campbell et al. (2022).",
    n: `The test uses a delayed, type IV reaction on purpose. Dose: 0.1 mL, 5 tuberculin units. The X-ray change is fibronodular disease. Recent close contact means contact with a person who has infectious TB. The 5 mm threshold also applies before an organ transplant or treatment with a TNF inhibitor or other immunosuppressive drug, and in stage 4 or 5 chronic kidney disease.

A positive test shows infection, not active disease, so further evaluation is always needed. Severe immunosuppression can cause a false-negative.

Before this slide, ask chapter question 12: 7 mm of induration and 15 mm of redness in a client living with HIV. Answer: positive; 5 mm or more is positive in people living with HIV, and redness is not measured.` });

  d.part("HIV");
  S({ dark: true, k: "Ms. Petrov · Case 2, emergency department", t: "Three weeks of dry cough, two clinic visits", max: 22, body: [
    { vit: [["Temperature", "38.3 °C", "", "bad"], ["Heart rate", "108", "", "bad"], ["Resp. rate", "26", "", "bad"], ["SpO₂ at rest", "91%", "room air", "bad"], ["After 20 metres", "83%", "", "bad"]] },
    { p: "Lena Petrov, 39, has night sweats and has **lost 6 kg** in two months. **White plaques** coat her tongue. X-ray: **diffuse infiltrates in both lungs**. An antibiotic did not help. She has **never had an HIV test**." },
    { box: "ask", b: "Which findings do not fit an ordinary pneumonia? What will you offer her?" }],
    n: `She finished a course of azithromycin without improvement. WBC 3.2 and lymphocytes 0.5, both low; LDH 480, high. Blood gas: pH 7.47, PaCO₂ 31, bicarbonate 23, PaO₂ 62: uncompensated respiratory alkalosis with hypoxemia (chapter question 20, RN).

Points to listen for: the marked drop in SpO₂ with exertion, diffuse infiltrates and thrush. Offer an HIV test as part of the workup. Chapter question 19. She agrees to the test; results come later.` });
  S({ k: "21.6 Pathophysiology", t: "HIV enters the CD4 cell and stays", split: .5, max: 21, left: [
    { steps: ["**Attaches** to the CD4 receptor and enters", "**Reverse transcriptase** copies RNA into DNA", "**Integrase** puts it into the cell's own DNA: **permanent**", "**Protease** finishes new virus", "Result: **CD4 cells are lost**"] },
    { box: "meds", b: "Each **enzyme** is a drug target." }], right: [{ fig: "f8" }], src: "From section 21.6 of the chapter.",
    n: `Reverse transcriptase makes frequent errors, producing many slightly different viruses. This is the root of drug resistance.

Going Deeper, RN required and PN optional: some infected CD4 cells rest with the virus silently built into their DNA. Neither the immune system nor antiretroviral therapy can reach them. If therapy stops, viral load rebounds within weeks. That is why treatment is lifelong and why adherence matters every day.

HIV is carried in blood, semen, pre-seminal fluid, rectal fluid, vaginal fluid and breast milk. It is not transmitted by saliva, sweat, tears, casual contact, dishes, toilets or insects.` });
  S({ k: "21.6 Natural history", t: "Viral load is the speed, CD4 is the damage", split: .4, max: 21, left: [
    { ul: ["**Acute:** viral load surges; most infectious", "**Latency:** years of few symptoms, **CD4 slowly falls**", "**AIDS:** CD4 **below 200,** or a defining infection or cancer"] },
    { box: "key", h: "With treatment", b: "Viral load falls below detection. CD4 recovers. Life expectancy is **near normal**." }], right: [{ fig: "f9" }], src: "From section 21.6 of the chapter. On the AIDS definition: Centers for Disease Control and Prevention (1992).",
    n: `The graph shows untreated infection: the red line is viral load, the blue line the CD4 count. CD4 is in × 10⁶/L, the same number as cells per cubic millimetre. Without treatment, death usually follows within a few years of reaching AIDS.

With effective therapy started early, most people never reach the AIDS stage. Recovery is slower and may be incomplete when treatment starts at a very low count.

Then try chapter question 21: which findings meet the definition of AIDS?` });
  S({ k: "21.7 Testing", t: "Make the offer part of routine care", split: .52, max: 21, left: [
    { ul: ["**Voluntary.** Verbal consent is enough", "Laboratory test window: about **6 weeks**", "**Rapid and self-tests: 3 months.** A reactive result **must be confirmed**", "About **11%** of people living with HIV in Canada **did not know** they had it (2022)"] },
    { box: "key", h: "Looks like mono?", b: "**2 to 4 weeks** after exposure: fever, sore throat, **rash,** swollen nodes. Offer a test." }], right: [{ fig: "f10" }], src: "Sources: Public Health Agency of Canada (2013); Ontario HIV Treatment Network (2023); CATIE (2025).",
    n: `Acute HIV settles on its own, so it is easily mistaken for another viral infection, at its most transmissible stage. Include a viral load when acute infection is suspected.

Ask about exposures privately, without judgment, and only as much as you need: detailed risk assessments can deter people from care. Self-tests help where standard testing is hard to reach.

Offer testing to older adults too, and consider HIV with unexplained weight loss, cognitive change or recurrent infection. HIV testing is offered in every pregnancy.

Then try chapter questions 30 and 32.` });
  S({ k: "21.7 Prevention", t: "PrEP before, PEP within 72 hours, U=U when suppressed", max: 21, body: [
    { cards: [{ h: "PrEP", c: "accent3", b: ["Daily tablet **before** exposure", "HIV, kidney and STI checks"] }, { h: "PEP", c: "accent2", b: ["**Within 72 hours;** sooner is better", "**28 days,** after a moderate- or high-risk exposure"] }, { h: "U=U", c: "accent5", b: ["On treatment, viral load **stays suppressed**", "**No sexual transmission**"] }], dot: true },
    { box: "safety", h: "Needlestick", b: "**Rinse under running water, wash gently** with soap and water. **Report immediately,** following the employer's protocol." }], src: "Sources: Tan et al. (2025), for PrEP and PEP; Public Health Agency of Canada (2021), for U=U; Canadian Centre for Occupational Health and Safety (2024).",
    n: `PrEP is pre-exposure prophylaxis: daily tenofovir disoproxil fumarate/emtricitabine 300/200 mg is one highly effective option for people at increased risk. Other options are on-demand dosing, daily tenofovir alafenamide/emtricitabine and long-acting injectable cabotegravir. HIV testing is needed before starting and regularly while taking it.

U=U: undetectable equals untransmittable. Treatment is prevention. Condoms still protect against other sexually transmitted infections. Prenatal testing and treatment in pregnancy prevent most transmission to the infant.

Do not squeeze a needlestick wound or use bleach.

Then try chapter questions 31 and 35. RN level: question 34.` });
  S({ k: "21.7 Opportunistic conditions", t: "Look in the mouth, walk the client", max: 19, big: true, body: [
    { table: [["Condition", "Cues", "What you do"], ["**Pneumocystis pneumonia**", "Slow dry cough, fever, **SpO₂ drops with exertion**", "**SpO₂ at rest and walking.** Standard precautions"], ["**Candidiasis**", "White plaques that scrape off; painful swallowing", "Mouth check **every assessment;** intake, weight"], ["**Tuberculosis**", "At **any** CD4 count, often atypical", "**Airborne** precautions if pulmonary TB suspected"], ["**Brain infection**", "Headache, fever, confusion, seizure", "Neurologic checks; **report** worsening"], ["**CMV retinitis**", "Floaters, blurred vision", "**Urgent eye** referral: can blind"], ["**Kaposi sarcoma**", "Purple lesions on skin or in the mouth", "Inspect skin and mouth"]], w: [3, 4.6, 4.6], less: 0 }], src: "From Table 21.14 of the chapter.",
    n: `Escalate: SpO₂ falling at rest or dropping markedly with minimal exertion, rising respiratory rate or new oxygen need: suspect Pneumocystis, notify the most responsible provider, and call a rapid response if work of breathing increases. Severe headache, fever, confusion, seizure, new weakness or falling consciousness. Sudden visual changes. Sepsis criteria.

Brain infections include cryptococcal meningitis and cerebral toxoplasmosis; neck stiffness may be absent. Use seizure precautions. On darker skin, Kaposi sarcoma may look dark brown, purple or black.

Prophylaxis against Pneumocystis starts when CD4 is below 200: sulfamethoxazole-trimethoprim, one double-strength tablet daily. Treatment of the pneumonia itself lasts 21 days, with a corticosteroid added when the PaO₂ on room air is below 70 mmHg. Check which strength is ordered and supplied. Chapter question 28.

RN level: question 36, which client to assess first.` });
  S({ dark: true, k: "Ms. Petrov · results", t: "“No one can ever find out.”", max: 22, body: [
    { vit: [["HIV test", "Confirmed", "", "bad"], ["CD4 count", "90", "500–2,000", "bad"], ["Viral load", "410,000", "copies/mL", "bad"], ["Sputum", "PJP", "Pneumocystis", "bad"]] },
    { quote: "I'm so ashamed. No one can ever find out.", by: "Ms. Petrov, looking away" },
    { box: "ask", h: "Role play in pairs", b: "What do you say first? On day 2 a caller says she is Ms. Petrov's sister and asks what the tests have shown." }],
    n: `Points to listen for: acknowledge the feeling and invite Ms. Petrov to say more before you teach or plan. False reassurance ("There is nothing to be ashamed of") or a quick change of subject can leave her feeling unheard.

The caller: Ms. Petrov has not named anyone who may receive information. Say you cannot share health information, and offer to pass on a message. HIV is reportable to public health; that does not give family a right to results.

Compare your answers with chapter questions 22 and 24.

At 22:00 her SpO₂ is 88% at rest: apply oxygen first, to her prescribed target (question 23, RN).` });
  S({ k: "21.7 Antiretroviral therapy", t: "Start early, take it every day", max: 20, body: [
    { table: [["Medicine", "What you watch"], ["**Bictegravir, dolutegravir**", "**Antacids, calcium, iron** block absorption: pharmacist plans timing"], ["**Tenofovir,** emtricitabine, lamivudine", "Kidneys. **Hepatitis B:** stopping can cause a **severe flare**"], ["**Abacavir**", "**Only if HLA-B*57:01 is negative.** Reaction: stop, **never again**"], ["**Darunavir** with a booster", "**Many interactions:** statins, inhaled fluticasone, sedatives"]], w: [4.4, 7.6], less: 0 },
    { box: "teach", b: "“Many people find it hard to take medicine every day; **how many doses have you missed** in the past week?”" }], src: "From Table 21.16 and section 21.8. See also Panel on Antiretroviral Guidelines for Adults and Adolescents (n.d.).",
    n: `Start as soon as possible after diagnosis, whatever the CD4 count. Most first regimens pair an integrase inhibitor with two nucleoside reverse transcriptase inhibitors, often as one daily tablet. Check the viral load about 4 weeks after starting, then regularly: a rising load suggests missed doses or resistance.

Bictegravir: take antacids and calcium, iron or magnesium supplements at least 2 hours apart, or together with food (Gilead Sciences Canada, Inc., 2025). Dolutegravir: take it 2 hours before or 6 hours after them; with food, it can be taken at the same time as calcium or iron (ViiV Healthcare ULC, 2024). Never stop or omit hepatitis B-active drugs without the prescriber. Abacavir hypersensitivity: fever, rash, gut or respiratory symptoms in the first weeks. Rilpivirine needs a meal and no proton-pump inhibitor. Boosters also affect anticoagulants.

For candidiasis: fluconazole [azole antifungal] has many drug interactions; monitor liver enzymes and the QT interval. Nystatin suspension: swish and hold in the mouth before swallowing.

Adherence: link doses to routines, phone reminders, blister packs, peer navigator, supply arranged at discharge. Do not double up a missed dose unless told to.

Then try chapter questions 26 and 33.` });
  S({ dark: true, k: "Ms. Petrov · day 4, next IV dose due in one hour", t: "Breathing better, but look at the trend", max: 21, body: [
    { table: [["", "Day 1", "Day 2", "Day 3", "Day 4"], ["Potassium (3.5–5.1)", "4.3", "4.8", "**5.3 high**", "**5.9 high**"], ["Creatinine (50–110)", "76", "84", "97", "**118 high**"], ["Sodium (135–145)", "138", "137", "137", "136"]], w: [4, 2, 2, 2, 2], less: 0 },
    { p: "SpO₂ is 94% on 2 L/min. She is receiving IV **sulfamethoxazole-trimethoprim**." },
    { box: "ask", b: "Do you give the next dose? What do you do, and what do you ask for?" }],
    n: `Answer (chapter question 25, RN): trimethoprim reduces potassium excretion by the kidney. Potassium has risen each day and creatinine has climbed. Do not simply give it as scheduled, and do not stop the drug permanently or label her allergic. Notify the prescriber before the dose is due, with the potassium and creatinine trends, so the order is reviewed before the next dose, and obtain an ECG per protocol.

Also report rash with fever or mucosal lesions, which can mean Stevens-Johnson syndrome, or falling neutrophils and platelets.

On day 10 she starts a one-tablet regimen. She also takes calcium carbonate and ferrous sulfate: which slide told you what to teach?` });
  S({ k: "21.7 After starting treatment", t: "Feeling worse is not a reason to stop", max: 22, body: [
    { p: "Three weeks after starting treatment, Ms. Petrov has a **new fever,** swollen neck nodes and her **cough is back**. She has taken every dose. Viral load is **down** to 1,800; CD4 is **up** to 160." },
    { box: "key", h: "Immune reconstitution inflammatory syndrome (IRIS)", b: "The recovering immune system **attacks organisms already in the body**. Usually the **first weeks to months**." },
    { box: "safety", h: "Teach", b: "**Report promptly:** new fever, swollen nodes, breathing changes or headache. **Do not stop** the medicine." }], src: "From section 21.7 of the chapter.",
    n: `Before this slide, ask chapter question 29, RN. Answer: she needs prompt assessment to exclude a new infection, and treatment is usually continued. The falling viral load shows it is working; stopping risks resistance.

Also teach: call the HIV team or go to emergency for vision changes, confusion, a rash with fever or mouth sores, or feeling much worse in the first weeks. Ask the pharmacist before any new medicine, vitamin, antacid, herbal product or recreational drug.

It is more likely when treatment starts at a very low CD4 count. Most IRIS is managed by continuing antiretroviral therapy while treating the infection.

Going Deeper, RN required and PN optional: for most opportunistic infections, therapy starts within about two weeks of starting treatment for the infection. Cryptococcal meningitis is the exception: waiting until about five weeks after diagnosis improved survival (Boulware et al., 2014).` });
  S({ k: "21.8 Stigma and equity", t: "Stigma keeps people from care", max: 21, body: [
    { cards: [{ h: "What you do", c: "accent5", b: ["Say “**person living with HIV**”", "**Same precautions** as for every client. No extra gowns or signs just for HIV", "**Protect confidentiality** in talk, records, handover", "**Correct** colleagues' outdated fears"] }, { h: "Culturally safe care", c: "accent3", b: ["The client defines **what is safe**", "**Indigenous-led** programs, Elders if wished", "**Low-barrier and self-testing** in remote areas"] }], dot: true },
    { box: "canada", b: "New diagnoses in 2023 with race or ethnicity reported: **27.6% Black** people, **19.6% Indigenous** Peoples, far above their share of the population. The causes are **colonization, racism and unequal access,** not individual failings." }], src: "Source: Public Health Agency of Canada (2024b), for 2023.",
    n: `The percentages are of diagnoses for which race or ethnicity was reported; the Agency cautions that the data are incomplete.

HIV is reportable in every province and territory. Beyond that, the client controls who learns their status. Share health information only for therapeutic reasons and only as privacy law and standards allow (College of Nurses of Ontario, 2026a). Partner notification can be done by the client, by public health or jointly.

Canada's targets: 95% diagnosed, 95% of those on treatment, 95% of those suppressed (CATIE, 2024). People who fall out of care are rarely failed by the drugs. They are failed by stigma, poverty, distance, racism and fragmented care.` });
  S({ k: "21.8 Practice story · SBAR", t: "“I didn't think it could be HIV”", max: 20, big: true, body: [
    { table: [["SBAR", "What the RN said"], ["Situation", "“Mr. T. in room 408 has worsening hypoxemia on exertion: SpO₂ drops from 93% to 84% walking to the bathroom.”"], ["Background", "“He was admitted three days ago with community-acquired pneumonia and has not improved on ceftriaxone … 9 kg weight loss …”"], ["Assessment", "“He has oral thrush and a dry cough. I'm concerned this may be an opportunistic infection, and we don't know his HIV status.”"], ["Recommendation", "“Could you assess him this morning and consider an HIV test, an induced sputum for Pneumocystis, and oxygen titration orders? …”"]], w: [2.6, 9.2], less: 0 },
    { box: "ask", b: "What assumptions might have delayed the test? How would routine offers help? Why was the RN needed?" }], src: "From the Practice Story in section 21.8.",
    n: `Mr. T., 58, is a retired truck driver. The RPN walked him to the bathroom, saw the drop, noticed white patches during mouth care, and asked the RN, Danielle, to assess him together. His HIV test was reactive and he had Pneumocystis pneumonia.

Points to listen for: exertional desaturation, thrush, weight loss and no response to the antibiotic. He later said no one had ever offered him a test because "guys like me don't get it." Routine offers prevent this. His condition was becoming more complex and less predictable, with a high risk of a poor outcome.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary. Epinephrine's class is written in brackets as it is in the chapter.

Closing activity, two minutes: in pairs, one student describes a client with anaphylaxis and the other states the first three actions. Then swap.

For next time: Case 1 and Case 2 online, and the practice questions for sections 21.1 to 21.8.`);
  d.closing(["Alberta", "Bausch", "Boulware", "Campbell", "Canadian Cancer", "Canadian Centre", "Cardona", "CATIE. (2024", "CATIE. (2025)", "Centers for Disease", "College of Nurses of Ontario. (2026c)", "College of Nurses of Ontario. (2025)", "College of Nurses of Ontario. (2026a)", "Gilead", "Jeimy, S., Ben", "Li, L", "McCullagh", "Medical Council", "Ontario HIV", "Panel on Antiretroviral", "Public Health Agency of Canada. (2013)", "Public Health Agency of Canada. (2021", "Public Health Agency of Canada. (2024b)", "Royal College", "Shaker", "Tan", "Taplitz", "ViiV"]);
};
