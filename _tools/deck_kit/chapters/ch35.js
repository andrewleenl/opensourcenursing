// Chapter 35. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch35_.*\.pptx$/.test(f));
exports.caps = {
  f1: "The three layers of the skin.",
  f3: "Negative pressure wound therapy in place.",
  f4: "Pressure injury sites over bone.",
  f6: "Venous leg ulcer.",
  f8: "Diabetic foot ulcer on the sole.",
  f9: "Cellulitis with the edge marked.",
  f10: "Shingles on the side of the chest.",
  f11: "A plaque of psoriasis.",
  f12: "Ulcerated basal cell carcinoma.",
  f13: "Melanomas (left) and benign moles (right).",
  f14: "Burn depth by skin layer.",
  f15: "Superficial partial-thickness burn.",
  f16: "The rule of nines for adults.",
  f17: "Meshed skin graft on the lower leg." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f15", topics: ["Skin assessment and wound care", "Pressure injuries, leg ulcers and foot ulcers", "Skin infections, psoriasis and skin cancer", "Burns, from first aid to skin grafts"],
    n: `Welcome to Chapter 35. The skin is the largest organ in the body and the one you look at most often. Every bath, turn, dressing change and medication pass is also a skin assessment.

The picture shows a scald on the back of a hand two days after the injury, with a thin-walled blister.

We follow Lucas Bergeron, 46, who was burned in his garage, and Rose Bellefeuille, 84, who has a wound over her sacrum.

Timing for two hours: skin and wounds, about 25 minutes; pressure injuries, about 25; leg and foot ulcers, about 15; infections, psoriasis and skin cancer, about 20; burns, about 35.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["**Assess skin and wounds** accurately in every skin tone", "Link **healing** to what delays it, and choose wound care", "Tell **pressure, venous, arterial and diabetic** wounds apart", "Spot skin problems that need **urgent escalation**", "Set priorities in **burns:** airway, fluids, pain, wound", "Work within **scope,** report with SBAR, teach safely"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things.

Going Deeper content is required for RN students and optional for PN students. Content marked Advanced goes beyond entry-level depth and is optional for PN students.` });
  S({ dark: true, k: "Lucas Bergeron · Case 1, emergency department, 10:00", t: "Pulled from a burning garage", max: 21, body: [
    { cards: [{ h: "What you see", c: "accent2", b: ["Burns to the **front of the trunk, right arm, left forearm and hand**", "**Singed nasal hair,** soot around the mouth", "**Hoarse voice;** grey-black sputum"] }, { h: "What you measure", c: "accent3", b: ["Heart rate **118,** BP **128/80,** RR **24**", "Pain **9 out of 10**", "SpO₂ **99%** on a non-rebreather mask", "Carboxyhemoglobin **18%** (up to 5.0% in smokers)"] }], dot: true },
    { box: "ask", b: "Which finding worries you most? What do you do first? Do you trust the SpO₂?" }],
    n: `Lucas is a 46-year-old roofer, 80 kg, with no known allergies. A can of fuel ignited in his closed garage at about 09:00. Paramedics gave 500 mL of lactated Ringer's and oxygen on the way. He is alert but restless.

Answers (chapter questions 1 and 2, RN): the hoarse voice and grey-black sputum after a fire in a closed space point to inhalation injury. Swelling can block the airway within hours. First, prepare equipment and people for early intubation while continuing 100% oxygen. The SpO₂ is falsely reassuring, because the oximeter cannot tell carboxyhemoglobin from oxyhemoglobin. Fluids, morphine and burn size follow.` });

  d.part("Skin and wounds");
  S({ k: "Introduction", t: "Three layers that work as a unit", split: .58, max: 21, left: [
    { cards: [{ h: "Epidermis", c: "accent4", b: ["The **barrier.** No blood vessels of its own"] }, { h: "Dermis", c: "accent2", b: ["**Blood vessels, nerves, hair follicles, glands**"] }, { h: "Hypodermis", c: "accent3", b: ["**Fat:** cushions bone, stores energy, insulates"] }], cols: 1, dot: false },
    { box: "key", b: "If the **deep dermis survives,** skin can **regrow** from follicles and glands. If it is **all destroyed,** the wound closes only from its **edges or with a graft**." }], right: [{ fig: "f1" }], src: "From the introduction to the chapter.",
    n: `In the picture, notice how deep the hair follicles and sweat glands sit. Cells that line them move up to resurface a partial-thickness wound.

Intact skin keeps water and protein in and microbes out, holds temperature steady, and senses touch and pain. Losing it leaves the client prone to fluid loss, infection and hypothermia.

Older adults: the epidermis thins, the layers separate more easily under shear, and healing is slower. Corticosteroids and anticoagulants add to this. Lift rather than drag, and use silicone or low-adhesion dressings. Infants lose heat and absorb skin products more readily, and hot liquids burn a young child quickly.` });
  S({ k: "35.1 Assessing every skin tone", t: "Redness may not look red", max: 21, body: [
    { cards: [{ h: "Look", c: "accent3", b: ["**Good light;** the whole skin, and **under every device**", "Compare with the **client's own skin**", "On darker skin: **purple, brown, grey, or no colour change**"] }, { h: "Feel", c: "accent4", b: ["**Warmth or coolness**", "**Firm or boggy**", "**Tenderness.** Does redness **blanch**?"] }, { h: "Ask", c: "accent5", b: ["**What feels different?**", "**Pain or burning** often comes **before** any colour change"] }], dot: true },
    { box: "safety", b: "**Looking alone often misses pressure injury in darkly pigmented skin.** A missed early injury becomes a **deeper wound**." }], src: "Source: Norton et al. (2025), for assessment in darkly pigmented skin. Other points from section 35.1.",
    n: `Canadian wound guidance recommends documenting the client's skin tone at the first assessment, and adding skin temperature and subepidermal moisture measurement, especially for clients with darker skin.

Moisture damage or pressure damage? Moisture-associated damage is diffuse, shiny and irregular, often in skin folds, and starts at the surface. It needs moisture control and a barrier product. Pressure injury starts from the inside, over bone, has a more defined shape, and needs offloading. Moisture damage, adhesive injuries and skin tears are not staged as pressure injuries.

Skin tears: type 1, no skin lost; type 2, part of the flap lost; type 3, the whole flap lost. Rinse gently, ease a viable flap back, and cover with a non-adherent or silicone foam dressing for about five days. No adhesive strips, sutures or staples (Varga et al., 2025).

Before this slide, ask chapter question 10.` });
  S({ k: "35.1 Naming what you see", t: "One word that tells the next nurse a lot", max: 21, body: [
    { table: [["Term", "What it means", "Example"], ["**Macule, patch**", "**Flat** change in colour", "Freckle; vitiligo"], ["**Papule, plaque**", "**Raised, solid**", "Mole; psoriasis plaque"], ["**Vesicle, bulla**", "Raised, **clear fluid**", "Shingles; burn blister"], ["**Erosion**", "Part of the epidermis lost; **no scar**", "Ruptured vesicle"], ["**Ulcer**", "Epidermis and at least part of the dermis lost; **scars**", "Venous ulcer; pressure injury"]], w: [3, 5.4, 4], less: 0 },
    { box: "key", b: "In each pair, the first is **under 1 cm** and the second is **1 cm or larger**." }], src: "From Table 35.3 of the chapter.",
    n: `Primary lesions arise directly from the disease; secondary lesions, such as an erosion, ulcer, scale, crust, fissure or scar, develop later. Petechiae and purpura do not blanch: think of low platelets or meningococcal infection.

A nodule is a raised, solid lesion that extends deeper. Scale is flakes of dead keratin; crust is dried serum, blood or pus. A keloid is a scar that extends beyond the original wound.

For every lesion, document its type, size, shape, colour compared with the client's own skin, distribution, surface features, and warmth or swelling.

Ask in the history: has it changed? Does it itch, burn or hurt? Pain before a rash suggests shingles. Pain far greater than what you can see suggests a deep infection. Ask about any drug started in the past few weeks.

Activity: describe a lesion from a later slide to a partner who cannot see it.` });
  S({ k: "35.2 How wounds heal", t: "Four phases that overlap", max: 21, body: [
    { table: [["Phase", "Timing", "What you see"], ["**Hemostasis**", "Minutes to hours", "Bleeding stops; a **clot** forms"], ["**Inflammation**", "About days **1 to 4** (acute wound)", "**Redness or darkening,** warmth, swelling, tenderness"], ["**Proliferation**", "About day **3 to 3 weeks**", "**Beefy red, moist, granular** bed; the wound gets smaller"], ["**Maturation**", "About **3 weeks to 1 to 2 years**", "Scar turns pale and flat; **never full strength**"]], w: [2.8, 3.9, 5.8], less: 0 },
    { box: "deeper", b: "**Chronic wounds** often stall in **inflammation:** the cause keeps injuring the tissue, and **biofilm** protects the bacteria." }], src: "From Table 35.4 and section 35.2. Biofilm: Evans et al. (2025).",
    n: `Going Deeper, RN required and PN optional: biofilm is a community of bacteria in a slimy matrix that resists antibiotics, antiseptics and immune cells. It has been found in about 60% of non-healing wounds and 6% of wounds healing at a normal rate. Cleansing and debridement disrupt it.

What delays healing: pressure or shear, poor blood flow, edema, infection, dead tissue, a bed that is too dry or too wet, older age, high glucose, poor nutrition, anemia, smoking, corticosteroids, chemotherapy, low income and distance from care.

A partial-thickness wound resurfaces. A full-thickness wound fills with granulation tissue, contracts and closes from the edges, or needs surgical closure.` });
  S({ k: "35.2 Wound bed preparation", t: "No dressing can overcome an untreated cause", max: 21, body: [
    { steps: ["**Treat the cause:** pressure, blood flow, edema, glucose", "**Ask what matters:** pain, odour, cost, goals", "**Can it heal?** Healable, maintenance or non-healable", "**Then the wound:** cleanse, debride, control infection, balance moisture"], cols: 2 },
    { cards: [{ h: "Healable", c: "accent5", b: ["**Moist, clean** bed. Aim for **20% to 40% smaller by week 4**"] }, { h: "Maintenance or non-healable", c: "accent4", b: ["**Comfort,** odour and drainage control, **fewer bacteria**"] }], dot: false },
    { box: "safety", b: "**Dry, stable eschar** on a heel or limb with **poor blood flow** is usually **left in place**." }], src: "Source: Sibbald et al. (2021). Eschar from section 35.2.",
    n: `A maintenance wound could heal, but the client cannot or will not follow the full plan, or the health system does not provide what is needed. A non-healable wound lacks blood supply or has a cause that cannot be corrected.

A healable chronic wound that is not 20% to 40% smaller by week 4 is considered stalled and is reassessed. Biopsy is recommended when a wound has atypical features or fails to improve after four to six weeks of appropriate care (Evans et al., 2025).

Assess at the first visit, at every dressing change, and in full at least weekly. Measure length head to toe, width at right angles and depth with a sterile swab. Use the clock method for tunnels and undermining. Describe the tissue, exudate, odour after cleansing, edges and pain.

Cleanse with sterile saline, sterile water or potable tap water; do not scrub. Antiseptics can damage healthy tissue, so in a healable wound use them short term and with caution (Orsted et al., 2025).

Check perfusion before any sharp debridement on a leg or foot.` });
  S({ k: "35.2 Wound infection", t: "Three or more signs: surface, or deep?", max: 20, body: [
    { cards: [{ h: "NERDS: surface", c: "accent4", b: ["**N**on-healing", "**E**xudate increase", "**R**ed, easily bleeding tissue", "**D**ebris", "**S**mell"] }, { h: "STONEES: deep and surrounding", c: "accent2", b: ["**S**ize increasing. **T**emperature up around the wound", "Bone (**o**s) felt or seen. **N**ew breakdown", "**E**xudate. **E**rythema or edema. **S**mell"] }], dot: true },
    { cards: [{ h: "Usually", c: "accent4", b: ["**Topical** antimicrobial"] }, { h: "May need", c: "accent2", b: ["**Systemic** antibiotics"] }], dot: false }], src: "Source: Sibbald et al. (2021).",
    n: `All chronic wounds carry bacteria. The question is whether there is infection on the surface or in the deeper and surrounding tissue.

Collect a swab only when infection is suspected clinically, using the Levine technique after cleansing. Swabbing every wound finds colonizers, not answers.

Bone felt with a probe raises concern for osteomyelitis, which is confirmed by further tests (Norton et al., 2025).` });
  S({ k: "35.2 Dressings", t: "Moist enough to heal, not so wet that skin macerates", max: 20, big: true, body: [
    { table: [["Dressing", "Best for", "Avoid or use with caution"], ["**Transparent film**", "Intact skin, IV sites, little drainage", "**Fragile skin;** heavier drainage"], ["**Hydrocolloid**", "Shallow, light drainage", "**Infected wounds**"], ["**Hydrogel**", "**Dry** wounds, slough", "Heavy drainage"], ["**Foam**", "**Moderate** drainage; protects sacrum, heels", "Dry wounds"], ["**Alginate, gelling fibre**", "**Moderate to heavy** drainage; cavities", "Dry wounds: sticks"], ["**Antimicrobial**", "Too many surface bacteria", "**Iodine:** thyroid disease, large wounds"]], w: [3.2, 4.8, 4.4], less: 0 }], src: "From Table 35.6 of the chapter.",
    n: `Choose the dressing for the wound bed in front of you, and change the choice as the wound changes.

Hydrocolloid also supports autolytic debridement; avoid it with heavy exudate and in wounds that need frequent inspection. Antimicrobials include silver, cadexomer iodine [topical antiseptic], polyhexamethylene biguanide [topical antiseptic] and honey; avoid prolonged use without reassessment.

Gauze is for packing or covering when other products are unavailable. Do not use it wet-to-dry, where moist gauze dries in the wound and is pulled off: it removes healthy tissue and causes pain.

Quick quiz: heavy drainage from a cavity? Alginate or gelling fibre. Dry wound with slough? Hydrogel.` });
  S({ k: "35.2 Negative pressure therapy", t: "Collapsed foam means it is working", split: .64, max: 20, left: [
    { ul: ["**Hissing, raised foam or a leak alarm:** the **seal has failed**", "Check the **prescribed pressure and mode every shift;** protect the skin around the wound", "**No suction for 2 hours in a day?** Remove the foam; moist dressing"] },
    { box: "safety", h: "Bright red drainage or a sudden large volume", b: "**Stop the therapy. Apply pressure. Notify the prescriber immediately.** Caution with **anticoagulants**." }], right: [{ fig: "f3" }], src: "Source: 3M (2023), for the 2-hour limit. Other points from section 35.2.",
    n: `In the picture, a strip of black foam lies along a midline incision under a clear drape. The pouch beside it is a colostomy.

Suction removes exudate, reduces edema and stimulates granulation tissue. Measure and describe canister drainage. Foam left without suction traps exudate and bacteria; follow the manufacturer's guidance when removing it. Two hours in a day is one major manufacturer's limit.

Not used over untreated osteomyelitis, cancer in the wound, exposed blood vessels or organs, or wounds full of dead tissue.

Before this slide, ask chapter question 17.` });
  S({ k: "35.2 Red flags in wound care", t: "When a wound becomes an emergency", max: 21, body: [
    { box: "safety", h: "An incision opens, or organs protrude", b: "**Cover with sterile saline-moistened dressings. Low Fowler's, knees bent, for an abdominal wound. Stay with the client. Call immediately.**" },
    { box: "life", h: "Notify the most responsible provider promptly; rapid response if unstable", b: ["**Spreading redness, warmth or hardness; crackling** under the skin", "**Pain far out of proportion** to the wound", "**New confusion, fever or low temperature,** fast heart rate and breathing, falling BP", "**Bleeding that pressure does not stop**", "A **cold, pale, pulseless limb;** a wound that turns **black**"], dot: true }], src: "From section 35.2 of the chapter.",
    n: `Dehiscence is the separation of an incision. Evisceration is organs protruding. Notify promptly for these too, and call the rapid response team if the client is unstable.

A rising lactate is another sign of sepsis. Bleeding is a special concern in clients taking anticoagulants.

Practise: one student finds an opened abdominal incision, and the other says the first four actions out loud.` });

  d.part("Pressure injuries");
  S({ k: "35.3 Pressure injuries", t: "The damage can start deep, at the bone", split: .58, max: 21, left: [
    { ul: ["**Pressure** closes capillaries; **shear** stretches and kinks deep vessels", "A **small skin finding** can sit on **extensive deep damage**", "**On the back:** sacrum, heels, back of the head, elbows", "**On the side:** ear, shoulder, hip, knees, ankles. **Sitting:** ischial bones"] },
    { box: "key", b: "About **70%** are considered **preventable**." }], right: [{ fig: "f4" }], src: "Source: Norton et al. (2025), for the percentage. Other points from section 35.3.",
    n: `On the drawing, red marks show points at risk when lying on the back; blue marks show points at risk when lying on the side.

Risk factors: older age, loss of sensation or mobility, a previous pressure injury, diabetes and arterial disease, sedation, moisture, friction and shear, poor nutrition, low blood pressure, and devices left in place without checks. Darker skin tone is a risk factor through delayed recognition, not biology.

In acute care, devices account for more than 30% of hospital-acquired pressure injuries.` });
  S({ k: "35.3 Stages", t: "Stage by the deepest tissue you see or feel", max: 20, big: true, body: [
    { table: [["Stage", "What you find"], ["**1**", "**Intact** skin, redness that **does not blanch;** may look different on darker skin"], ["**2**", "Dermis exposed: **pink or red, moist,** or a serum-filled blister. **No fat, slough or eschar**"], ["**3**", "**Fat visible.** No muscle, tendon or bone exposed"], ["**4**", "**Muscle, tendon, ligament, cartilage, fascia or bone** exposed or felt"], ["**Unstageable**", "Full-thickness loss **hidden by slough or eschar**"], ["**Deep tissue injury**", "**Deep red, maroon or purple** that does not blanch, or a **blood-filled blister;** pain or temperature change often comes first"]], w: [2.8, 9.6], less: 0 },
    { box: "key", b: "**Never reverse the stage.** A healing stage 4 is documented as a **healing stage 4**." }], src: "Source: National Pressure Injury Advisory Panel (2016).",
    n: `A deep tissue injury may evolve rapidly to show the true extent of damage, or resolve without tissue loss. Slough or eschar may be present in stage 3 or 4 as long as it does not hide the depth. Stable, dry eschar on the heel or an ischemic limb is not removed.

Medical device-related describes the cause, not a stage: it is staged with the same system (National Pressure Injury Advisory Panel et al., 2026). Mucosal injuries are not staged.

The lost muscle and fat are replaced with scar, not the original tissue. That is why the stage is never reversed.` });
  S({ k: "35.3 Prevention", t: "Turn, float, check under every device", max: 20, big: true, body: [
    { cards: [{ h: "Move", c: "accent3", b: ["In bed: turn **every 2 to 4 hours;** **30-degree** side tilt", "In a chair: shift weight **every 15 minutes**", "Head of bed **below 30 to 35 degrees** unless needed", "**Float the heels**"] }, { h: "Check and protect", c: "accent5", b: ["Head to toe **on admission, then at least daily** if at risk", "**Braden Scale:** lower means **higher risk;** act on **low subscores** too", "Foam on sacrum and heels; barrier product; **dietitian**"] }], dot: true },
    { box: "safety", h: "Do not", b: "**Massage over bone. Position on a reddened area. Use ring-shaped (donut) cushions.**" }], src: "Sources: Norton et al. (2025); National Pressure Injury Advisory Panel et al. (2026); Nova Scotia Health (2026).",
    n: `Braden totals run from 6 to 23: 15 to 18 at risk, 13 to 14 moderate, 10 to 12 high, 9 or below very high. A client with a total of 17 but a mobility score of 1 still needs a repositioning plan. Always add clinical judgment.

The SSKIN bundle: skin assessment, surface, keep moving, incontinence, nutrition. Float heels with a wedge-shaped cushion or heel device, which works better than a standard pillow. Check the skin under foam dressings every shift.

Existing injuries: offload completely, control pain before turns and dressing changes, debride dead tissue in healable wounds, and support nutrition and glucose control.

Before this slide, ask chapter question 11.` });
  S({ k: "35.3 SBAR", t: "A purple heel after hip surgery", max: 20, big: true, body: [
    { table: [["", "What the RPN said to the team lead"], ["**Situation**", "“… She has a **new dark purple, boggy area about 4 by 3 centimetres** on her left heel that she says **burns**.”"], ["**Background**", "“She's **post-op day 2** from a left hip repair. She spent about **14 hours on a stretcher** before surgery. Her **Braden score is 13,** with a **mobility subscore of 2**. She has type 2 diabetes.”"], ["**Assessment**", "“The skin is **intact but non-blanchable, cooler** than the other heel, and painful. I think it is a **deep tissue pressure injury** …”"], ["**Recommendation**", "“I've **floated both heels** with a suspension boot. Could you **assess her with me this morning,** and can we request a **wound care consult** and an upgraded support surface?”"]], w: [2.8, 9.4], less: 0 }], src: "From the Practice Story in section 35.3.",
    n: `Mrs. Okafor is 81. The RPN also reported that her pedal pulses were present and her vital signs were stable.

The RN came within 20 minutes, agreed and placed the referral. The area became a small unstageable injury but did not progress further.

Ask: which cues pointed to a deep tissue injury rather than a stage 1 injury? Listen for the purple colour, the boggy, cooler feel, the burning pain, and the 14 hours on a stretcher.` });
  S({ k: "35.3 Scope in practice", t: "An established plan, or a changing wound?", max: 20, big: true, body: [
    { cards: [{ h: "Usually within RPN practice", c: "accent5", b: ["**Healing stage 2** injury", "Stage 3 or 4 with an **established plan,** predictable response, **no infection**"] }, { h: "Usually RN care, or close RN collaboration", c: "accent3", b: ["**Spreading cellulitis with signs of sepsis**", "**Deep tissue injury evolving** after surgery; critically ill with many devices"] }], dot: true },
    { box: "scope", h: "RPN consults for", b: "**New deep tissue injury, or a wound rapidly worse. New redness, warmth or crackling beyond the edge. Change in temperature, heart rate or mental status. New pain out of proportion. Bone felt. Purulent or bloody drainage. Too unstable to turn safely.**" }], src: "From the Scope in Practice box. See also College of Nurses of Ontario (2025, 2026).",
    n: `RNs and RPNs both assess skin, stage pressure injuries, carry out prevention bundles and perform wound care. Before taking on any activity, each nurse confirms their authority, their competence and a practice context that supports it.

Procedures below the dermis are a controlled act authorized to RNs and RPNs. In a hospital an order is needed, and employer policies may also require one.

Unregulated care providers: turning a stable client on a set schedule and reporting skin changes can be assigned. Before assigning, the nurse confirms that the provider is competent to do it safely for this client, knows when to ask for help, and knows when and to whom to report. Assessment, teaching and decisions about care stay with the nurse.

Before this slide, ask chapter question 12. Then try question 16.` });
  S({ dark: true, k: "Rose Bellefeuille · Case 2, admission", t: "An open area over the sacrum", max: 21, body: [
    { cards: [{ h: "The wound", c: "accent2", b: ["**4 cm by 3 cm,** 1.2 cm deep", "**Yellow fat** visible; **30% slough,** the rest red", "**No bone** seen or felt; no tunnelling"] }, { h: "Rose", c: "accent3", b: ["84, pneumonia, diabetes, moderate **dementia**", "**Braden 11;** two people to turn her; incontinent", "Albumin **28,** hemoglobin **104,** A1C **8.9%**"] }], dot: true },
    { box: "ask", b: "What does she need today to heal? Name three things that are not a dressing." }],
    n: `Rose lives in a long-term care home. T 37.4 °C, heart rate 88, BP 128/72, RR 20, white cells 8.2, CRP 18. Reference ranges: albumin 35 to 50 g/L, hemoglobin 120 to 160 g/L, A1C 4.8 to 6.0%. There is moderate serous exudate, and she grimaces when touched near the wound.

Listen for: offloading with a turning schedule and support surface; a dietitian referral and protein supplements between meals (chapter question 19), because every client with a pressure injury needs nutrition support; her low albumin mainly reflects inflammation and illness, not diet; prompt continence care and a barrier product; glucose control; pain relief before turns.

The next slide asks students to stage the wound.` });
  d.q("q17", { k: "Check your understanding", t: "Stage Rose's wound", why: [["C", "**Fat is visible,** and no muscle, tendon or bone is exposed or felt"], ["Not A", "Stage 2 has **no visible fat or slough**"], ["Not B", "Stage 4 needs **exposed or palpable** deeper structures"], ["Not D", "**70% of the base is visible,** so its depth can be seen"]],
    n: `Give students 30 seconds alone, then a show of hands.`,
    na: `Slough on part of the base does not make a wound unstageable. It is unstageable only when slough or eschar obscures the base.` });
  S({ dark: true, k: "Rose Bellefeuille · day 4", t: "“Mom's dementia seems much worse today”", max: 21, body: [
    { cards: [{ h: "The wound", c: "accent2", b: ["Now **5 cm by 4 cm**", "Redness and warmth **3 cm beyond the edge**", "**Thick, tan, foul-smelling** drainage"] }, { h: "Rose", c: "accent4", b: ["**More confused;** pulls at her gown", "**T 38.6 °C,** heart rate **112,** BP **98/56,** RR **24**", "WBC **15.8,** lactate **2.8,** CRP **112,** glucose **16.4**"] }], dot: true },
    { box: "ask", b: "What do you say to her daughter? Finish your SBAR: what exactly do you ask for?" }],
    n: `Answers (chapter questions 20 to 22; 20 is RN): this is a deep wound infection with a systemic response consistent with sepsis.

To her daughter: this sudden change may not be her dementia. It can signal a new illness, and it has been reported. Then ask how Rose usually is.

A strong recommendation: "I think she may be septic. Can you assess her now, and should we call the rapid response team?"

What happened next: IV fluids and antibiotics, surgical debridement on day 5 and negative pressure therapy on day 7. Then try question 23, on day 10: compared with day 6, after debridement, the wound is smaller and shallower, with about 70% granulation.` });

  d.part("Leg and foot ulcers");
  S({ k: "35.4 Three kinds of ulcer", t: "Find the cause before you treat", max: 19, big: true, body: [
    { table: [["", "Venous", "Arterial", "Diabetic (neuropathic)"], ["**Where**", "**Above the inner ankle**", "**Toes,** pressure points below the ankle", "**Sole,** toes, heel"], ["**Look**", "**Shallow,** irregular, **wet**", "**Deep, punched-out,** pale or black, **dry**", "Punched-out with a **callus rim**"], ["**Pain**", "Aching; **eases when raised**", "Severe; **eases when hung down**", "**Often painless**"], ["**Leg**", "Edema, **brown staining**", "**Hairless,** shiny, pale when raised", "Dry, cracked; **loss of sensation**"], ["**Pulses**", "Present", "**Weak or absent**", "Often present"], ["**Treat**", "**Compression,** after arterial assessment", "**Restore blood flow. No compression**", "**Offload;** treat infection; control glucose"]], w: [1.6, 3.6, 3.8, 3.6], less: 0 }], src: "From Table 35.9. Sources: Evans et al. (2025); Embil et al. (2018).",
    n: `Diabetic foot pulses are often present unless arterial disease coexists.

Arterial ulcers: refer for vascular assessment. Until blood flow is restored, keep dry, stable eschar dry and intact, avoid aggressive debridement, protect the foot, and keep the legs level or slightly lowered. Smoking is the strongest risk factor. Acetylsalicylic acid [antiplatelet] and atorvastatin [HMG-CoA reductase inhibitor (statin)] treat the underlying disease.

Brown staining comes from iron left by red cells; it can look almost black on darker skin.

Before this slide, ask chapter question 13.` });
  S({ k: "35.4 Clinical safety", t: "Assess the leg before you compress it", split: .62, max: 20, left: [
    { table: [["Ankle–brachial index", "What it means"], ["**Above 0.9 to 1.4**", "High compression may be used **if other findings agree**"], ["**0.6 to 0.9**", "**No high compression.** Vascular assessment first. Report"], ["**Below 0.6**", "**Compression contraindicated: hold, notify.** Below 0.5: also expedite vascular referral"], ["**Above 1.4**", "**Falsely high:** stiff vessels. Report"]], w: [2.8, 5], less: 0 },
    { box: "safety", h: "Remove compression if the toes become", b: "**Pale, blue, cold, numb or more painful.**" }], right: [{ fig: "f6" }], src: "Source: Evans et al. (2025).",
    n: `In the picture, a shallow ulcer sits above the ankle, with dark brown to black staining around it.

The index divides the ankle systolic pressure by the brachial systolic pressure. When it is unreliable, as in diabetes with stiff vessels, a toe pressure is used: below 30 mmHg means severe disease. From 0.6 to 0.9, arterial disease is likely: any compression, usually inelastic, comes only after a full vascular assessment.

Compression is the first-line treatment for a venous ulcer, and it continues for life, with garments once the edema is controlled. Recurrence is between two and 30 times more likely in people who do not consistently wear it. Raise the legs above the heart several times a day and exercise the calves.

Emergency: sudden pain, pallor, no pulse, tingling, paralysis and coldness is acute limb ischemia. Notify the most responsible provider immediately and keep the limb level.

Before this slide, ask chapter question 14.` });
  S({ k: "35.4 Diabetic foot ulcers", t: "A foot that cannot feel a pebble", split: .62, max: 20, left: [
    { ul: ["**Nerve damage** hides injury; **deformity** adds pressure; **poor flow** slows healing", "**10 g monofilament** not felt on the sole: **high-risk foot**", "**Offload** the ulcer: cast or walker boot"] },
    { box: "safety", h: "Emergency", b: "**Spreading redness, swelling, pus, crackling, fever, or an ill client:** a **limb- or life-threatening** infection. **Hospital care now.**" },
    { box: "teach", b: "**Look at both feet daily.** Test water with the **elbow**. **No lotion between the toes**. **Never cut corns** yourself." }], right: [{ fig: "f8" }], src: "Source: Embil et al. (2018). Foot care from section 35.4.",
    n: `In the picture, a thick rim of callus surrounds a round ulcer on the sole.

Every person with diabetes has a foot examination at least once a year, and more often at high risk. A wound that probes to bone suggests osteomyelitis. Warmth, redness and swelling in a numb foot may be cellulitis or acute Charcot neuroarthropathy: notify promptly.

More teaching: dry well between the toes; wear socks and well-fitting shoes indoors and out; feel inside shoes first. Get help the same day for a blister, cut or sore that is red, warm, swollen, draining or smells, or a toe that changes colour. With fever or feeling unwell, go to the emergency department.

Equity: most diabetes-related amputations are preventable, and people in lower-income neighbourhoods and rural and remote communities are disproportionately affected (Canadian Institute for Health Information, 2024). In many First Nations communities, higher rates of diabetes meet the effects of colonization, limited access to fresh food, and long distances to care. Ask about the client's goals, and work with Indigenous patient navigators and, where the client wishes, traditional healers.

Before this slide, ask chapter question 15.` });

  d.part("Infection, psoriasis, cancer");
  S({ k: "35.5 Cellulitis", t: "Mark the edge, with the date and time", split: .6, max: 21, left: [
    { ul: ["**Spreading redness,** warmth, swelling. On darker skin, **feel for warmth and firmness**", "Enters through a **break in the skin,** often tiny", "**Red streaks** toward the groin or armpit: lymph spread", "**Antibiotic** after an **allergy check;** raise the limb"] },
    { box: "key", b: "Redness may look **slightly worse at first** after antibiotics start. Judge the whole picture: **pain, temperature, heart rate, the marked edge**." }], right: [{ fig: "f9" }], src: "Sources: Stevens et al. (2014); Alberta Health Services (2026a).",
    n: `In the picture, a black line drawn on the skin follows the edge of the redness, which is poorly defined in cellulitis. When redness is hard to see, mark the edge of the warmth and swelling.

Mild non-purulent cellulitis: an oral antibiotic such as cephalexin [first-generation cephalosporin]. Moderate to severe: IV cefazolin [first-generation cephalosporin]. A severe penicillin allergy needs assessment first. An abscess starts with drainage. If there are risk factors for resistant Staphylococcus, sulfamethoxazole-trimethoprim [sulfonamide antibiotic combination] may be used: watch potassium and creatinine, hold and notify at once for rash or mucosal blistering, and watch for interactions with warfarin and methotrexate.

Painful, blistering or peeling skin with sores in the mouth, eyes or genitals, usually three to four weeks after a new drug, suggests Stevens–Johnson syndrome or toxic epidermal necrolysis. Hold the drug and notify the prescriber at once (Yeung et al., 2026).

Blood cultures are not needed in mild cases. They are recommended with systemic toxicity, immunosuppression, extensive disease, immersion injuries or animal bites, and when the client appears septic or has a temperature of 38.5 °C or higher, chills, red streaks, a raised lactate or a WBC above 15 × 10⁹/L. Treating edema, athlete's foot and eczema reduces recurrence.` });
  S({ k: "35.5 Necrotizing soft tissue infection", t: "Pain that does not match the skin", max: 21, body: [
    { cards: [{ h: "Cues", c: "accent2", b: ["**Pain out of proportion**", "**Rapid spread;** tense swelling **beyond the redness**", "**Dusky skin, dark blisters, crackling**", "**Signs of shock**"] }, { h: "Act at once", c: "accent3", b: ["**Rapid response team** and most responsible provider", "**Surgery:** prompt debridement. **Keep fasting**", "IV fluids and **broad-spectrum antibiotics** as ordered; cultures, lactate", "Reassess **at least every 15 minutes**"] }], dot: true },
    { box: "safety", b: "It spreads along the fascia **faster than it shows on the skin**. **Do not wait** to see whether the antibiotic works." }], src: "Source: Stevens et al. (2014). Nursing actions from section 35.5.",
    n: `The chapter's example: a 54-year-old with diabetes, four hours after the first IV antibiotic. Pain 10 out of 10, dusky tense skin, a new dark blister and crepitus. Heart rate 96 to 124, BP 132/78 to 96/58.

Uncomplicated cellulitis improves or at least stabilizes on antibiotics. Crackling does not always develop, so its absence does not rule this infection out. Reassess vital signs, mental status, urine output and the limb until the client is in the operating room.

Before this slide, ask chapter question 24 (RN), a bow-tie.` });
  S({ k: "35.5 Herpes zoster (shingles)", t: "Pain first, then a band on one side", split: .6, max: 20, left: [
    { ul: ["**Burning or stabbing pain,** then **grouped blisters** in one dermatome", "**Antiviral within 72 hours** of the rash; started later if the **eye** is involved", "**Cover the lesions.** Non-immune staff should **not** care for these clients"] },
    { box: "safety", b: "**Forehead, eyelid or tip of the nose:** vision is at risk. **Urgent eye assessment**." },
    { box: "canada", b: "**Recombinant vaccine, 2 doses: age 50 and older,** or **18 and older** if they are or will be immunocompromised." }], right: [{ fig: "f10" }], src: "Sources: MacFadden & Gold (2012); Alberta Health Services (2026b); Public Health Agency of Canada (2025a).",
    n: `In the picture, small red bumps and blisters form a band on one side of the trunk.

Valacyclovir [antiviral; nucleoside analogue]: encourage fluids, reduce the dose in kidney impairment, and watch for confusion and kidney injury, especially in older adults. It is also started after 72 hours in an immunocompromised client while new vesicles are forming. Gabapentin [gabapentinoid anticonvulsant] for nerve pain: sedation, dizziness and falls; check respiratory status if combined with opioids; reduce the dose in kidney impairment; do not stop abruptly.

People who have never had chickenpox or the vaccine can catch chickenpox from the lesions. Localized: cover and use contact precautions by agency policy. Disseminated zoster, or any zoster in an immunocompromised client: airborne and contact precautions until all lesions have crusted and dried (Provincial Infectious Diseases Advisory Committee, 2025).

Postherpetic neuralgia, the most frequent complication, is pain that persists for months after the rash heals. In Ontario the vaccine is publicly funded for people aged 65 to 70 (City of Toronto, 2025).

Before this slide, ask chapter question 27. Then try question 28.` });
  S({ k: "35.5 Psoriasis", t: "Skin cells that arrive too soon", split: .6, max: 20, left: [
    { ul: ["**Sharply defined plaque, silvery scale:** elbows, knees, scalp, lower back", "On darker skin: **violet, dark brown or grey**", "**Pitted nails, sore joints?** Ask about psoriatic arthritis", "**Creams first;** then light therapy, **methotrexate,** biologics"] },
    { box: "safety", h: "Methotrexate: once a week, never daily", b: "Daily use by mistake has caused **deaths**. Report **mouth sores, fever, infection**. **No alcohol.** Regular blood tests." }], right: [{ fig: "f11" }], src: "Sources: Institute for Safe Medication Practices Canada (2015); Eugia Pharma Inc. (2026).",
    n: `In the picture, thick layered scale covers the centre, with a red border.

Psoriasis is a chronic, immune-mediated disease. Skin cells reach the surface in days rather than weeks. The inflammation is systemic, with links to arthritis, cardiovascular disease and depression.

Clobetasol [very potent topical corticosteroid]: limit duration and area; avoid the face and skin folds unless directed; watch for skin thinning. Calcipotriol [topical vitamin D analogue]: do not exceed the weekly amount.

Methotrexate [conventional synthetic DMARD] is high-alert and teratogenic. Hold and notify for infection, mouth ulcers or low counts. Question an order for sulfamethoxazole-trimethoprim, and check with the prescriber or pharmacist before NSAIDs are taken. Pregnancy is ruled out first, and women and men both use effective birth control during treatment and for a time afterward that the prescriber sets. Folic acid only if prescribed. Adalimumab [TNF inhibitor biologic]: screen for tuberculosis and hepatitis B first, no live vaccines, hold and notify with active infection or fever.

Before this slide, ask chapter question 29.` });
  S({ k: "35.6 Melanoma", t: "The mole that is changing", split: .62, max: 21, left: [
    { ul: ["**A**symmetry: the halves do not match", "**B**order: ragged, notched, blurred", "**C**olour: uneven, more than one shade", "**D**iameter: over about **6 mm,** but can be smaller", "**E**volving: **any change,** itching or bleeding"] },
    { box: "safety", b: "**New or changing pigmented lesion: report promptly.** Check **soles, palms and nails** in every client." }], right: [{ fig: "f13" }], src: "From section 35.6 of the chapter.",
    n: `In the picture, melanomas are on the left and benign moles on the right. The rows show asymmetry, border, colour and diameter.

Melanoma is the least common type of skin cancer but the most serious (Public Health Agency of Canada, 2025b). How deeply it has invaded matters most for prognosis, so early detection saves lives. Melanoma on the palms, soles and under the nails is not linked to sun and is a larger share of the melanomas seen in people with darker skin.

A mole that looks different from the client's other moles, the ugly duckling sign, also deserves assessment. A new dark streak in a nail is a red flag.

Document size, colour and location, with the client's consent to photography if your agency uses it. A suspected melanoma is usually removed whole.

Before this slide, ask chapter question 31.` });
  S({ k: "35.6 Other skin cancers and sun safety", t: "A sore that does not heal", split: .6, max: 20, left: [
    { cards: [{ h: "Refer for assessment", c: "accent2", b: ["**Basal cell:** pearly bump, often **brown or black on darker skin**; may ulcerate, bleed", "**Squamous cell:** firm, scaly or crusted; can spread to nodes", "**Old scar or chronic wound** that changes"] }, { h: "Teach", c: "accent5", b: ["**UV Index 3 or higher:** protect, even when cloudy", "**SPF 30 or more,** broad spectrum, water resistant; again **at least every 2 hours**", "Hat, shade, sunglasses. **No tanning beds**"] }], cols: 1, dot: true }], right: [{ fig: "f12" }], src: "Sources: Government of Canada (2026); Health Canada (2026); Canadian Cancer Society (n.d.-a), for sun safety. Other points from section 35.6.",
    n: `The picture shows an ulcerated basal cell carcinoma on the face.

Basal cell carcinoma is the most common skin cancer. It grows slowly and very rarely spreads, but if neglected it can invade cartilage and bone. Squamous cell carcinoma often develops from rough, scaly patches called actinic keratoses. A chronic ulcer that changes character should be biopsied. Squamous cell carcinoma is the most common skin cancer in Black people, more often on skin that gets little sun (Hermann, 2026). Pigmented basal cell carcinoma: Ramji (2017).

Reapply sunscreen at least every 2 hours, and more often after swimming, sweating or towelling off. Check your skin once a month, including scalp, soles, between the toes and nails.

Expected redness and crusting come with creams such as imiquimod [topical immune response modifier] or fluorouracil [topical antimetabolite].

Before this slide, ask chapter question 30.` });

  d.part("Burns");
  S({ k: "35.7 Burn depth", t: "How much dermis is left?", split: .7, max: 19, big: true, left: [
    { table: [["Depth", "Looks like", "Feels like", "Heals"], ["**Superficial**", "Red, dry, **no blisters**", "Painful", "In days. **Not counted** in burn size"], ["**Superficial partial**", "Red, **moist, thin blisters;** blanches", "**Very painful**", "About **2 to 3 weeks**"], ["**Deep partial**", "**Mottled** red and white; thick blisters", "Pinprick **reduced or absent;** pressure felt", "Slow; **scars;** may need surgery"], ["**Full**", "**White, leathery, brown or charred;** dry", "**No pain at the site**", "Needs **excision and grafting**"]], w: [2, 3.4, 2, 2.8], less: 0 },
    { box: "key", b: "Burns can **deepen over the first few days. Reassess**." }], right: [{ fig: "f14" }], src: "From Table 35.12 of the chapter.",
    n: `The picture uses the older terms: first degree is superficial, second degree is partial-thickness, and third degree is full-thickness.

On darker skin a superficial burn may look purple, brown or simply darker: judge by dryness, pain and the absence of blisters.

A full-thickness burn does not hurt at the site because its nerve endings are destroyed. A deeper injury goes through the skin into fascia, muscle or bone.

The burn has three zones. In the centre the cells are dead. Around it, injured cells can still be saved by keeping up perfusion with adequate fluids. The outer zone usually recovers.

Electrical burns: damage inside can be far greater than the small contact wounds suggest. Alkalis penetrate deeper than acids.

Before this slide, ask chapter question 26, a matrix.` });
  S({ k: "35.7 Burn size", t: "Count only partial- and full-thickness burns", split: .62, max: 20, left: [
    { ul: ["**Rule of nines** (adults): head 9, each arm 9, front of trunk 18, back 18, each leg 18, perineum 1", "**Palm with fingers:** about **1%**", "**Lund and Browder chart:** most accurate, especially for **children**"] },
    { box: "canada", h: "Consult a burn centre immediately", b: "**Any full-thickness burn. Partial-thickness 10% or more. Deep burns** of face, hands, feet, genitals, perineum or a joint. **All suspected inhalation injuries; all chemical injuries. High voltage, lightning. Other serious illness or trauma. Pain hard to control.**" }], right: [{ fig: "f16" }], src: "Sources: Hettiaratchy & Papini (2004); Wallace et al. (2025), for burn centre criteria.",
    n: `In the picture, each coloured area shows its share of the adult body. The rule of nines is quick but less accurate in children, whose heads are larger and legs smaller.

TBSA means total body surface area. High voltage is 1,000 volts or more. Children aged 14 or younger or under 30 kg may also benefit from burn centre care.

Scalds cause about half of Canadian emergency visits for burns. Fire death rates are about five times as high among First Nations people as among non-Indigenous people, and highest among Inuit. The causes lie in living conditions: inadequate housing, homes without smoke detectors, underfunded fire services and poverty (Kumar, 2021). Prevention: working smoke alarms, water heaters not set too high, and no smoking near home oxygen.

If the story does not match the burn, consider abuse or neglect, and know your duty to report.

Before this slide, ask chapter questions 33 and 34.` });
  S({ k: "35.7 First aid and primary survey", t: "Stop the burning, then A to E", max: 20, big: true, body: [
    { cards: [{ h: "First aid", c: "accent4", b: ["**Heat off. Power off before you touch.** Brush off dry chemicals", "**Clothing and jewellery off;** soak what is stuck", "**Thermal: tepid** running water, **about 20 minutes. No ice**", "**Chemical:** rinse, often **15 to 120 minutes. Electrical:** do not rinse"] }, { h: "Primary survey, in order", c: "accent3", b: ["**Airway:** early intubation is often safer than waiting", "**Breathing: 100% oxygen** after any fire", "**Circulation:** two large IVs; pulses in burned limbs", "**Disability:** confusion?", "**Exposure:** look everywhere, then **cover and keep warm**"] }], dot: true },
    { box: "key", b: "**IV opioids** in small, frequent doses. **Tetanus** up to date. Electrical injury: **12-lead ECG and cardiac monitoring**." }], src: "Source: Wallace et al. (2025). Opioids: Sandoz Canada Inc. (2012). Tetanus: Jeschke et al. (2020).",
    n: `Cooling is for thermal burns. Ice or very cold water worsens tissue damage and causes hypothermia. Chemical burns are rinsed until pain resolves and tissue pH normalizes. IV lines go through unburned skin if possible.

Opioids go IV because poor perfusion can prevent complete absorption from muscle or under the skin (Sandoz Canada Inc., 2012). Morphine and hydromorphone [opioid agonist] are high-alert: check sedation and respiratory rate before and after doses, hold and notify by agency protocol for excessive sedation or respiratory depression, and keep naloxone [opioid antagonist] available.

Large burns: a nasogastric tube, because the gut often slows, and early tube feeding.

Before this slide, ask chapter question 25, an ordering question.` });
  S({ k: "35.7 Smoke and carbon monoxide", t: "The pulse oximeter is lying", max: 21, body: [
    { cards: [{ h: "Suspect inhalation injury", c: "accent2", b: ["**Enclosed space;** facial burns; singed facial or nasal hair", "**Soot** in the mouth or nose; carbon-stained sputum", "**Hoarse voice, stridor, wheeze**"] }, { h: "Suspect carbon monoxide", c: "accent4", b: ["**Headache, nausea, confusion,** seizures", "**SpO₂ can read 98% to 100%** while tissues are starved", "Request a **carboxyhemoglobin** level"] }], dot: true },
    { box: "safety", b: "Rescued from a fire or enclosed space: **100% oxygen by non-rebreather mask now**. Continue until the **level is normal and symptoms have resolved**." }], src: "Source: MSD Manual Professional Version (2025), for carbon monoxide. Other points from section 35.7.",
    n: `Carbon monoxide binds to hemoglobin far more tightly than oxygen, and a standard oximeter cannot tell the two apart. The half-life falls from about 4.5 hours on room air to about 1.5 hours on 100% oxygen. Hyperbaric oxygen may be considered for severe poisoning and in pregnancy. Suspect cyanide poisoning when shock and acidosis persist despite fluids and oxygen, with a lactate above 8 mmol/L (Trauma New Brunswick, 2025).

Heat swells the upper airway and can block it within hours. A normal early chest X-ray does not rule out inhalation injury. Hoarseness, stridor, drooling, trouble swallowing or harder breathing: call the rapid response team or anesthesia immediately.

Before this slide, ask chapter question 32 (RN).` });
  S({ k: "35.7 Burn shock and fluids", t: "Urine output is your guide, every hour", max: 20, big: true, body: [
    { cards: [{ h: "Why", c: "accent2", b: ["**Capillaries leak everywhere** in the first hours", "May look **stable on arrival,** then deteriorate"] }, { h: "Who", c: "accent4", b: ["Adults: **over 20%** TBSA", "Under 10 or over 50 years: **over 10%**"] }, { h: "Target", c: "accent5", b: ["Adults **0.5 mL/kg/h**", "Children **1 mL/kg/h**"] }], dot: true },
    { box: "safety", b: "**Below target for 2 hours in a row, or well above it: report.** Too little fluid deepens the burn and harms the kidneys. Too much causes **pulmonary edema and compartment syndrome**." },
    { box: "deeper", h: "Advanced · optional for PN students", b: "**Parkland: 4 mL × kg × % TBSA** over 24 hours, **half in the first 8 hours from the injury**. Newer adult start: **2 mL**." }], src: "Sources: Wallace et al. (2025); Hettiaratchy & Papini (2004), for Parkland; Cartotto et al. (2024), for 2 mL.",
    n: `Fluid: lactated Ringer's [isotonic crystalloid] or another balanced salt solution, started as soon as possible. A formula is only a starting point; adjust to the response. The American Burn Association now recommends starting adults at 2 mL × kg × % TBSA, half the Parkland amount. Use the formula your burn protocol names. One Canadian protocol aims for 30 to 50 mL an hour in adults (Trauma New Brunswick, 2025). Also watch mental status, vital signs, pulses, capillary refill and blood gases.

Worked example, Advanced: 70 kg, 30%, injured at 1400, arriving at 1600. 4 × 70 × 30 = 8,400 mL. Half, 4,200 mL, is due by 2200. If no fluid was given before arrival, that is 700 mL an hour for 6 hours. Then about 263 mL an hour for 16 hours. Urine target 35 mL an hour. Children also receive maintenance fluid.

Going Deeper, RN required and PN optional: dark red or brown urine suggests myoglobin or hemoglobin and calls for a higher urine target, by order, for example 75 to 100 mL an hour in an adult with an electrical injury.

Then try chapter question 6 (RN).` });
  S({ dark: true, k: "Lucas Bergeron · Case 1, noon", t: "What is he telling you, hour by hour?", max: 21, body: [
    { table: [["", "10:00", "11:00", "12:00"], ["**Heart rate**", "118", "126", "132"], ["**BP**", "128/80", "116/72", "104/66"], ["**Urine, past hour**", "Not yet measured", "20 mL", "20 mL, dark amber"], ["**Pain**", "9", "6", "5"]], w: [3.4, 3, 3, 3], less: 0 },
    { p: "At 12:00: hematocrit **0.56,** lactate **3.4,** potassium **5.6.** Carboxyhemoglobin **6%.** His unburned left leg is swollen." },
    { box: "ask", b: "He weighs 80 kg. What should his urine output be? What do you do now?" }],
    n: `His burns are 30% TBSA. He is intubated on 100% oxygen with two large IVs, a urinary catheter and lactated Ringer's running. Reference ranges: hematocrit 0.40 to 0.54, lactate 0.5 to 2.5 mmol/L, potassium 3.5 to 5.1 mmol/L.

Answers (chapter questions 3 to 5 and 7, RN): his target is 40 mL an hour. Two hours at 20, with a rising heart rate, falling pressure and high lactate, mean burn shock. Notify the burn team and increase the lactated Ringer's by the burn protocol. Swelling in unburned tissue is expected from the leak; it does not mean he has had enough fluid. Furosemide would make things worse. The potassium of 5.6 needs cardiac monitoring.

Later: on day 3 his perfusion is restored, but he has new crackles and SpO₂ 90%, which suggest fluid overload and need reporting (question 8). On day 7, a temperature of 39.0 °C, heart rate 128 and new confusion suggest sepsis: escalate at once (question 9).` });
  S({ k: "35.7 Red flags in burn care", t: "Airway, circulation, limb, infection, heart", max: 20, big: true, body: [
    { box: "safety", h: "Rapid response team or anesthesia, immediately", b: "**Hoarse voice, stridor, drooling, trouble swallowing, harder breathing, carbon-stained sputum.**" },
    { box: "life", h: "Notify urgently: a burn that goes all the way around", b: "**Limb:** more pain, tightness, cool skin, slow refill, numbness, lost pulse. **Chest:** shallow breathing, rising airway pressures. May need **escharotomy**." },
    { box: "scope", h: "Notify the most responsible provider", b: "**Urine below target for 2 hours, or well above it; dark red or brown urine. Rising heart rate, falling BP, new confusion.** **Fever or low temperature,** sudden high glucose, change in wound colour, **graft loss. Any dysrhythmia** after an electrical injury." }], src: "From section 35.7 of the chapter.",
    n: `Full-thickness eschar cannot stretch. As swelling builds beneath it, pressure can cut off circulation in a limb or restrict breathing. An escharotomy is a surgical incision through the eschar that releases it.

Infections cause most burn deaths; sepsis and multiple organ failure are the main causes of death (Jeschke et al., 2020). Feeding intolerance and rising heart and respiratory rates are other cues.

Before this slide, ask chapter question 35 (RN): the arm that was fine on arrival.` });
  S({ k: "35.7 Healing and going home", t: "New skin is fragile, and so is the person", split: .62, max: 20, left: [
    { cards: [{ h: "In hospital", c: "accent3", b: ["**New graft:** protect from **shear and pressure;** report **fluid or blood under it**", "**Cannot eat enough?** Tube feeding, ideally within 24 hours. **Splint and move**"] }, { h: "At home", c: "accent5", b: ["**Pressure garments,** daily stretching, **sun protection for at least a year**", "**Call:** opens, blisters, red, warm, swollen, painful, draining, or fever"] }], cols: 1, dot: true },
    { box: "life", h: "Emotional recovery", b: "**Reliving the fire is common.** “Tell me more about it.” Then **connect them with support**." }], right: [{ fig: "f17" }], src: "Sources: Jeschke et al. (2020); Wallace et al. (2025), for nutrition. Teaching from section 35.7.",
    n: `In the picture, the diamond pattern shows that the graft was meshed to cover a larger area and let fluid drain. The donor site heals like a superficial partial-thickness burn and is painful and itchy.

Deep burned tissue is removed early by surgery and covered with grafts, which shortens hospital stays and lowers the risk of infection. Pre-medicate before dressing changes. Position and splint to prevent contractures, with range of motion from the first day. Silver sulfadiazine [topical sulfonamide antimicrobial]: ask about sulfonamide allergy and use with caution after a previous reaction; watch for a temporary low white cell count; not used at term in pregnancy or in newborns; keep out of the eyes. Enoxaparin [low-molecular-weight heparin] prevents clots and is high-alert: hold and notify for active bleeding or a large platelet fall, and hold before surgery as instructed.

At home, wash gently with mild soap and lukewarm water, pat dry and moisturize several times a day. Protect healed skin with clothing and sunscreen of SPF 30 or higher.

Before this slide, ask chapter question 36.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: in pairs, each person names one skin finding they will never again walk past, and says whom they would tell.

For next time: Case 1 and Case 2 online, and the practice questions for sections 35.1 to 35.7.`);
  d.closing(["3M", "Alberta Health Services. (2026a)", "Alberta Health Services. (2026b)", "Canadian Cancer Society. (n.d.-a)", "Canadian Institute", "Cartotto", "City of Toronto", "College of Nurses of Ontario. (2026)", "College of Nurses of Ontario. (2025)", "Embil", "Eugia", "Evans", "Government of Canada", "Health Canada", "Hermann", "Hettiaratchy", "Institute for Safe", "Jeschke", "Kumar", "MacFadden", "MSD Manual Professional Version. (2025)", "National Pressure Injury Advisory Panel. (2016)", "National Pressure Injury Advisory Panel, European", "Norton", "Nova Scotia", "Orsted", "Provincial Infectious", "Public Health Agency of Canada. (2025a)", "Public Health Agency of Canada. (2025b)", "Ramji", "Sandoz", "Sibbald", "Stevens", "Trauma New Brunswick", "Varga", "Wallace", "Yeung"]);
};
