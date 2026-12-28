// Chapter 33. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch33_.*\.pptx$/.test(f));
exports.caps = {
  f1: "Ankle sprains of increasing severity.",
  f2: "Anterior shoulder dislocation.",
  f3: "Carpal tunnel syndrome.",
  f5: "Oblique, comminuted and spiral fractures.",
  f6: "Stages of fracture healing.",
  f7: "Fibreglass long leg cast.",
  f8: "Circular external fixator.",
  f9: "The four compartments of the lower leg.",
  f11: "Deep vein thrombosis of the right leg.",
  f13: "Fracture through the femoral neck.",
  f15: "Open book pelvic fracture.",
  f16: "Left total hip arthroplasty." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f1", topics: ["Soft-tissue injuries and fractures", "Casts, traction and fixation", "Compartment syndrome, clots, fat embolism and bleeding", "Hip fracture, joint replacement and amputation"],
    n: `Welcome to Chapter 33. It links each injury and treatment to what you check, report and do.

The picture shows ankle sprains of increasing severity, from the first panel to the last. As the grade rises, more ligament fibres tear and swelling increases.

We follow Lucie Gagnon, 82, who broke her hip on the way to the bathroom, and Daniel Kowalski, 23, who came off his motorcycle.

Timing for two hours: soft-tissue injuries and fractures, about 30 minutes; fracture management, about 30; complications, about 25; hip fracture, joint replacement and amputation, about 35.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Tell **soft-tissue injuries** apart and give first-line care", "**Describe a fracture** and link healing to weight bearing", "Do a **neurovascular check** and spot what needs escalation", "Care for **casts, traction and fixation** safely", "Set priorities after **hip fracture and joint replacement**", "Support a client after **amputation;** know when to consult"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things. The complications that need immediate escalation are acute compartment syndrome, hidden bleeding, venous thromboembolism and fat embolism.

Going Deeper content is required for RN students and optional for PN students.` });
  S({ dark: true, k: "Lucie Gagnon · Case 1, emergency department, 09:15", t: "Six hours on the bathroom floor", max: 21, body: [
    { cards: [{ h: "What you see", c: "accent2", b: ["**Right leg shortened and turned outward.** Pain 8 out of 10", "BP **108/62**; her usual is about **140/80**", "Heart rate **104.** Dry mouth. Reddened skin over the hip"] }, { h: "What the lab shows", c: "accent3", b: ["Hemoglobin **112** g/L (120–160)", "Sodium **147** mmol/L (135–145)", "Creatinine **128** µmol/L (50–110)", "Creatine kinase **1,850** U/L (20–160)"] }], dot: true },
    { box: "ask", b: "What do these results tell you about her night? What do you do with the leg?" }],
    n: `Mrs. Gagnon is 82 and lives alone. She fell at about 02:00 and was found at 08:00. She has hypertension, knee osteoarthritis and mild memory problems. She takes ramipril [ACE inhibitor], acetaminophen as needed, and lorazepam [benzodiazepine] at bedtime. The reddened area over the right greater trochanter does not blanch.

Answers (chapter questions 1 and 2): the high creatine kinase, high sodium and raised creatinine fit muscle breakdown and dehydration from the long lie. The low hemoglobin is treated as possible blood loss from the fracture and trended. Support the leg on pillows in the position of comfort, apply ice, give the prescribed analgesic and reassess neurovascular status. Do not straighten the leg or stand her up.` });

  d.part("Soft tissue and fractures");
  S({ k: "Introduction", t: "Four facts that explain this chapter", max: 22, body: [
    { cards: [{ h: "Bone bleeds", c: "accent2", b: ["A broken **femur or pelvis** can bleed enough to cause **shock**"] }, { h: "Bone thins", c: "accent4", b: ["**Osteoporosis:** hip, spine, wrist and shoulder can break in a **simple fall**"] }, { h: "Fascia does not stretch", c: "accent3", b: ["Swelling in a closed **compartment** can **cut off blood flow**"] }, { h: "Nerves and vessels run beside bone", c: "accent5", b: ["So **always check beyond the injury**"] }], cols: 2, dot: true },
    { box: "key", b: "**1 in 3** people with a hip fracture will break **another bone within one year**." }], src: "Source: Osteoporosis Canada (n.d.-a), for the statistic. Other points from the introduction to the chapter.",
    n: `A fracture is very painful because the periosteum, the thin membrane over the bone, is torn. Ligaments connect bone to bone; tendons connect muscle to bone. Both have a small blood supply, so they heal slowly, over weeks to months.

The lower leg has four compartments and the forearm has three.

From about the mid-30s, old bone is removed faster than new bone is made, and the drop in estrogen at menopause speeds this loss.` });
  S({ k: "33.1 Sprains and strains", t: "When a “simple sprain” is something more", max: 20, big: true, body: [
    { table: [["Grade", "What is torn", "What you see"], ["**I, mild**", "Fibres stretched", "Joint is **stable**"], ["**II, moderate**", "**Partial** tear", "Swelling, bruising, some loss of function"], ["**III, severe**", "**Complete** tear", "Marked swelling, **unstable joint, cannot bear weight** or use the limb"]], w: [2.4, 3.2, 6.8], less: 0 },
    { cards: [{ h: "RICE", c: "accent5", b: ["**Rest. Ice,** wrapped, **15 to 20 minutes.** Snug **compression. Elevate** above the heart"] }, { h: "Suspect a fracture", c: "accent2", b: ["Tender at the **back edge or tip of an ankle bone,** or at the **outer or inner midfoot,** or cannot take **four steps**"] }], dot: false }], src: "From section 33.1 of the chapter.",
    n: `A sprain is an injury to a ligament. A strain is an injury to a muscle or its tendon. Expect an X-ray for a suspected fracture. The signs on the slide are the Ottawa Ankle Rules. The midfoot points are the base of the fifth metatarsal (outer) and the navicular bone (inner). The four steps count both right after the injury and at the assessment.

Acetaminophen [non-opioid analgesic and antipyretic] or a short course of ibuprofen [NSAID] relieves pain. Teach the client to take ibuprofen with food, and not to use it if they have been told to avoid anti-inflammatories.

Loosen the bandage if the toes become cold, pale, numb or tingly. Get help right away for pain that becomes severe or keeps increasing, a numb, cold or blue foot, being unable to put any weight on the foot after two days, or a swollen, red, painful calf.

Knee: an anterior cruciate ligament tear causes a pop, swelling within hours and a knee that gives way. A torn meniscus causes joint-line pain and a knee that catches or locks. MRI confirms both.

Before this slide, ask chapter question 11.` });
  S({ k: "33.1 Dislocation", t: "Check before and after it goes back in", split: .58, max: 21, left: [
    { ul: ["The joint surfaces have **separated completely.** It is **urgent**", "The longer it stays out, the greater the risk that **bone dies**", "**Circulation, sensation, movement:** before **and** after reduction"] },
    { box: "safety", h: "Shoulder: check feeling over the outer upper arm", b: "**New numbness, weakness, or a cool or pale limb: report at once.**" }], right: [{ fig: "f2" }], src: "From section 33.1 of the chapter.",
    n: `In the X-ray, the red arrow points to the empty socket and the blue arrow points to the displaced head of the humerus. The shoulder is the large joint dislocated most often. The client holds the arm against the body, and the shoulder loses its rounded shape.

The outer upper arm is supplied by the axillary nerve. Avascular necrosis is bone death from lost blood supply.

Monitor the client during and after procedural sedation. Apply the sling or immobilizer, and make sure the post-reduction X-ray and repeat neurovascular check are done.

Before this slide, ask chapter question 13.` });
  S({ k: "33.1 Carpal tunnel syndrome", t: "Numb fingers that wake the client at night", split: .58, max: 21, left: [
    { ul: ["**Numbness, tingling, burning:** thumb, index, middle and **half of the ring finger**", "Tapping the wrist (**Tinel**) or holding the wrists bent (**Phalen**) brings it on", "**Night splint,** changes to hand use, sometimes surgery"] },
    { box: "teach", h: "After surgery", b: "**Keep the hand raised. Move the fingers often.** Care for the wound. Feeling returns **gradually**." }], right: [{ fig: "f3" }], src: "From section 33.1 of the chapter.",
    n: `The median nerve is squeezed where it passes under the ligament at the wrist. In the picture, the inset shows the crowded tunnel with the compressed nerve.

Causes of swelling in the tunnel: repetitive use, pregnancy, hypothyroidism, diabetes, rheumatoid arthritis or a wrist fracture. Later, the thumb becomes weak. Nerve conduction studies confirm the diagnosis.` });
  S({ k: "33.2 Describing a fracture", t: "Say what kind of break it is", split: .56, max: 20, left: [
    { table: [["Term", "Meaning"], ["**Closed or open**", "Skin intact, or a **wound that reaches the bone**"], ["**Displaced**", "Pieces out of line; usually need **reduction**"], ["**Comminuted**", "**Three or more** pieces"], ["**Greenstick**", "Bends and cracks on **one side;** common in children"], ["**Pathologic**", "Through bone **weakened by disease**"], ["**Fragility**", "From a fall at **standing height or less**"]], w: [2.6, 5], less: 0 }], right: [{ fig: "f5" }], src: "From section 33.2 of the chapter.",
    n: `The picture shows three patterns in the femur. An oblique fracture runs at an angle. A comminuted fracture has several pieces. A spiral fracture follows a twisting force. A transverse fracture runs straight across. A compression fracture crushes bone, usually a vertebra.

Every fragility fracture is a warning that another is likely, and should lead to an assessment for osteoporosis and fall risk (Morin et al., 2023).

Children: a fracture that does not fit the story, such as a spiral fracture in a child who is not yet walking, several fractures of different ages, or rib fractures in an infant, must raise concern for maltreatment and be reported as provincial child protection law requires.` });
  S({ k: "33.2 How bone heals", t: "Why weight bearing waits for the surgeon's order", max: 20, big: true, body: [
    { fig: "f6" },
    { table: [["Hematoma", "Soft callus", "Hard callus", "Remodelling"], ["**First days**", "About the first **2 to 3 weeks**", "About weeks **3 to 12**", "**Months to years**"], ["Clot starts the repair", "Pieces **can still move:** keep it still", "**Stable:** weight bearing can usually increase", "Reshaped until strong"]], w: [3, 3, 3.2, 3], less: 0 }], src: "From section 33.2 of the chapter.",
    n: `The four pictures, from left to right, match the four columns.

The timing of the hard callus depends on the bone and the client's age.

Healing needs a blood supply, stillness and good nutrition. It is slower with older age, smoking, diabetes, poor nutrition, corticosteroids, infection and movement at the fracture. In nonunion, the fracture does not heal: report pain or movement at the site that continues.

Teaching example (chapter question 24): Daniel says he is "smoking more than ever". Acknowledge the stress, explain that smoking slows bone and wound healing, and offer help to cut down or quit.` });
  S({ k: "33.2 The neurovascular check", t: "Seven checks, always against the other side", max: 19, big: true, body: [
    { table: [["Check, beyond the injury", "Expected", "Report"], ["**Colour**", "Pink, or the client's usual colour; same as the other side", "**Pale, mottled, blue;** grey or ashen on dark skin"], ["**Temperature**", "Warm", "**Cooler** than the other side"], ["**Capillary refill**", "Under about **3 seconds**", "**Slow**"], ["**Pulses**", "Present and equal", "**Weak or absent:** a **late** sign in compartment syndrome"], ["**Sensation**", "Normal and equal", "**Numbness, tingling, burning**"], ["**Movement**", "Full, without pain", "**Weak, cannot move, or severe pain on gentle stretch** of fingers or toes"], ["**Pain**", "Controlled and easing", "**Out of proportion, or rising despite analgesia**"]], w: [3.4, 3.6, 5.6], less: 0 }], src: "From Table 33.5 of the chapter.",
    n: `Repeat the check as often as ordered, and after every cast, splint or reduction. Use a Doppler if you cannot feel a pulse. On dark skin, redness may look purple, dark brown or grey, or may not show at all: compare the two sides, and rely on warmth, swelling, firmness and pain.

Practise in pairs: do all seven checks on a partner's forearm and hand, and say each finding out loud.

For an older adult who fell, ask what happened just before. Dizziness, palpitations, a blackout or new confusion point to a medical cause that must be treated too.` });
  S({ k: "33.2 Emergency care", t: "Splint it as you find it", max: 21, body: [
    { steps: ["**Airway, breathing, circulation.** Direct pressure on bleeding", "**Immobilize in the position found,** with the joints above and below", "**Rings, watches, tight clothing off** before swelling starts", "**Neurovascular check;** repeat after splinting"], cols: 2 },
    { box: "safety", h: "Open fracture", b: "**Sterile dressing. Never push the bone back in. IV antibiotics as early as possible, ideally within an hour of the injury.** Tetanus booster if the last dose was **five or more years ago**." },
    { box: "key", b: "**Do not straighten the limb. Never test for grating** on purpose." }], src: "Sources: Coombs et al. (2022), for antibiotics; Public Health Agency of Canada (2026), for tetanus.",
    n: `If the client's tetanus immunization history is unknown or incomplete (fewer than three doses), expect both the vaccine and tetanus immune globulin.

Cefazolin [first-generation cephalosporin] is the usual example. Clarify the order if the client reports a severe penicillin or cephalosporin allergy.

Pain: give prescribed analgesia and reassess within 30 to 60 minutes. Fast heart rate, low blood pressure and pallor: treat as possible shock from blood loss, notify the most responsible provider, establish IV access and monitor closely.

Expect X-rays including the joints above and below. Follow repeated hemoglobin values and report a drop.

Before this slide, ask chapter question 19: Daniel arrives with bone visible through a 3 cm wound.` });
  S({ k: "33.2 Red flags after a fracture", t: "Three levels of urgency", max: 20, big: true, body: [
    { box: "safety", h: "Call a rapid response", b: "**Systolic under 90. Heart rate over 120. SpO₂ under 90%,** or a rising need for oxygen. **New confusion with fast breathing. Chest pain with shortness of breath.**" },
    { box: "life", h: "Notify the most responsible provider immediately", b: "**Pain out of proportion, or on gentle stretch. Tense, hard limb. New numbness, tingling, weakness. Cool, pale limb or absent pulse. Cast that feels too tight.**" },
    { box: "scope", h: "Notify promptly", b: "**Drainage increasing or like pus. Fever over 38.0 °C** after the first days following surgery. **New calf pain or swelling. Dark urine or falling output.**" }], src: "From the Clinical Safety box in section 33.2.",
    n: `The first group suggests bleeding, pulmonary embolism or fat embolism. The second suggests compartment syndrome or damage to a nerve or vessel.

Thresholds for calling a rapid response vary by organization; always follow your facility's criteria.` });

  d.part("Fracture management");
  S({ k: "33.3 Casts", t: "A cast cannot expand", split: .6, max: 20, left: [
    { ul: ["**Raise above the heart** for the first **24 to 48 hours.** Move fingers or toes often", "**Neurovascular checks as ordered,** often **every hour for 24 hours**", "Wet plaster: **palms, not fingertips**", "**Nothing inside the cast.** Keep it dry"] },
    { box: "safety", h: "Report", b: "**Pain that keeps increasing. Numbness. A burning hot spot. Drainage or a musty smell. Foot drop.**" }], right: [{ fig: "f7" }], src: "From section 33.3 of the chapter.",
    n: `The toes are left exposed so that colour, temperature, sensation and movement can be checked.

Plaster takes 24 to 72 hours to dry fully. Apply ice to the sides of the cast as ordered. Pad rough edges and look at the skin there.

Pain that keeps increasing means pain despite elevation and analgesia. A hot spot can be a pressure injury forming; a musty smell suggests infection; foot drop or numbness over the top of the foot means the cast is pressing on the nerve at the outer side of the knee.

If compartment syndrome is suspected, the limb goes to heart level, not higher, and the cast and padding may need to be split along both sides urgently, on the prescriber's order.

Before this slide, ask chapter question 12.` });
  d.q("q14", { k: "Check your understanding", t: "Sliding down the bed in traction", why: [["A", "Weights **hang freely** and the **body lines up with the pull**"], ["Not B", "Lifting the weights **releases the pull:** the bone ends move"], ["Not C", "Resting them on the floor **releases the pull** too"], ["Not D", "So does taking the rope off the pulley"]],
    n: `Give students 30 seconds alone, then a show of hands.`,
    na: `Skeletal traction weights are never lifted or removed unless this is specifically ordered. Releasing the pull causes severe pain and loss of alignment.` });
  S({ k: "33.3 Traction and frames", t: "Protect the pull, protect the pins", split: .62, max: 19, big: true, left: [
    { cards: [{ h: "Traction", c: "accent3", b: ["Weights **hang freely;** ropes run straight", "**Never lift skeletal weights** unless ordered", "Heels, sacrum: **every shift.** Watch for **foot drop**"] }, { h: "Pin sites", c: "accent4", b: ["**Follow protocol:** commonly look **at least once a day**", "**Expected:** a little clear or straw-coloured fluid in the first days", "**Never use the frame as a handle** unless the surgeon says so"] }], cols: 1, dot: true },
    { box: "safety", h: "Report", b: "**Spreading redness, more pain, pus, a loose pin, fever.**" }], right: [{ fig: "f8" }], src: "From section 33.3 of the chapter.",
    n: `In the picture, pins and wires pass through the skin into the bone and attach to the rings. Every pin is an open path from skin to bone. Pin care commonly uses sterile technique, often with chlorhexidine [antiseptic]. Pin-site infection can progress to osteomyelitis, an infection of bone.

Traction today is mostly a short-term measure before surgery. Skin traction uses light weights through a foam boot. Skeletal traction pulls on a pin through the bone. Keep the feet clear of the end of the bed.

Internal fixation uses plates, screws, wires or a nail inside the bone. The client can move and go home sooner, but bleeding, infection and loosening can occur.

Before this slide, ask chapter question 15.` });
  S({ k: "33.3 Medications", t: "Know when to hold", max: 19, big: true, body: [
    { table: [["Medication", "Hold and notify"], ["**hydromorphone, morphine** [opioid agonist] · **high-alert**", "**Becoming more sedated,** hard to rouse, or respiratory rate **under 10**"], ["**ibuprofen, celecoxib, ketorolac** [NSAID]", "**Creatinine rising, urine output falling,** or suspected gut bleeding"], ["**enoxaparin** [low-molecular-weight heparin] · **high-alert**", "**Active bleeding,** or platelets down **more than 30%** from baseline"], ["**rivaroxaban** [direct oral anticoagulant (factor Xa inhibitor)] · **high-alert**", "**Bleeding.** Not recommended if creatinine clearance is **below 15 mL/min**"]], w: [6.4, 6], less: 0 },
    { box: "key", b: "**Combine** scheduled **acetaminophen,** often a **nerve block,** and a short-acting opioid for **severe** pain." }], src: "From Table 33.6 and section 33.3. Pain plan: Ontario Health (2024).",
    n: `Check sedation level and respiratory rate before and after each opioid dose. Naloxone [opioid antagonist] must be available. If the client is hard to rouse or breathing under 10 a minute: hold the opioid, stay, keep rousing them, notify the prescriber at once, have naloxone ready, give oxygen as ordered or as protocol allows, and call a rapid response if your criteria are met. Avoid giving an opioid with other sedating medications.

NSAIDs: use only when safe for the client, with caution in older adults and with anticoagulants. Acetaminophen: count all sources, including combination products, and do not exceed the prescribed maximum daily dose. The adult maximum from all sources is 4 g in 24 hours, and may be lower with liver disease or three or more alcoholic drinks a day; the risk to the liver is higher with heavy alcohol use or low body weight.

Enoxaparin 40 mg subcutaneously once daily is a usual preventive dose; it is lowered when creatinine clearance is under 30 mL/min. A platelet fall of more than 30% suggests heparin-induced thrombocytopenia. Timing around spinal or epidural anesthesia follows protocol. Rivaroxaban 10 mg once daily is a usual preventive dose after joint replacement. It is not adjusted for kidney function, but it is used with caution when creatinine clearance is 15 to 29 mL/min. ASA is used in some plans; clarify if the client takes another medication that affects clotting.

Opioids constipate: give sennosides [stimulant laxative] and polyethylene glycol 3350 [osmotic laxative] as ordered, and hold for diarrhea. No stool and a swollen abdomen: assess for obstruction.

Before this slide, ask chapter questions 17 and 33 (RN). Then try question 18, an enoxaparin calculation.` });
  S({ k: "33.3 Moving again", t: "The surgeon orders how much weight", max: 21, body: [
    { table: [["Order", "What the client does"], ["**Non-weight bearing**", "**No weight** at all on the limb"], ["**Toe-touch**", "Foot rests on the floor **for balance only**"], ["**Partial**", "A **set portion** of body weight"], ["**As tolerated**", "As much as is **comfortable**"]], w: [4, 8.4], less: 0 },
    { box: "teach", h: "Crutches", b: "Weight on the **hands, not the armpits**. Stairs: **up with the uninjured leg first; down with the crutches and injured leg first**." }], src: "From section 33.3 of the chapter.",
    n: `Pressure in the armpit can damage nerves.

Pain control comes before movement. Poorly controlled pain delays mobilization and raises the risk of delirium in older adults.

Have a student demonstrate going up and down one step while the class says the order out loud.` });
  S({ k: "33.3 Scope in practice", t: "Following the expected path, or not?", max: 20, big: true, body: [
    { cards: [{ h: "RPN can care for independently", c: "accent5", b: ["**One stable fracture** in a cast or after **uncomplicated** fixation", "Pain controlled on **oral** analgesics; **stable** checks"] }, { h: "RN consulted or providing care", c: "accent3", b: ["**Multiple injuries,** interacting conditions, new skeletal traction, **fresh external fixator,** epidural or patient-controlled analgesia", "**Changing neurovascular findings, unstable vital signs,** new delirium, unclear cause of a fall"] }], dot: true },
    { box: "scope", h: "RPN consults the RN for", b: "**Pain that keeps rising** or on gentle stretch. **New loss of feeling or movement;** pale or cool limb. **New or worse confusion. Falling SpO₂, rising need for oxygen. Systolic under 90, new heart rate over 100. Hemoglobin drop, visible bleeding. Signs of infection. Off the expected course.**" }], src: "From Table 33.7 and the Scope in Practice box. See also College of Nurses of Ontario (2026).",
    n: `Before taking on any activity, each nurse confirms their authority, their competence and a practice context that supports it. Three questions help the team decide: how complex is the client, how predictable is their course, and how high is the risk of a poor outcome?

RN care also fits a high risk of rapid deterioration, such as compartment syndrome, fat embolism, bleeding or pulmonary embolism.

Consulting does not end the RPN's accountability: the RPN keeps assessing, communicating and caring while the RN or prescriber responds.

Then try chapter question 16.` });

  d.part("Complications");
  S({ dark: true, k: "Daniel Kowalski · Case 2, six hours after surgery, 01:00", t: "“Like the leg is going to burst”", max: 21, body: [
    { cards: [{ h: "What he tells you", c: "accent2", b: ["Pain **9 out of 10** despite **two doses** of IV hydromorphone", "“**deep and burning**”", "**New numbness** on top of the foot"] }, { h: "What you find", c: "accent5", b: ["Front of the lower leg **firm and tense**", "Pain rises sharply when you **gently flex his toes**", "Foot **warm, pulse present,** refill 2 seconds"] }], dot: true },
    { box: "ask", b: "The pulse is there. Are you reassured? What do you do in the next five minutes?" }],
    n: `Daniel is 23, a carpentry apprentice. He had an open fracture of the left tibia, treated with a nail inside the bone, and came back with a snug dressing all the way around the lower leg. BP 128/70, heart rate 118. The numbness is between the first and second toes.

Answers (chapter questions 20 and 21, RN): no. This is suspected acute compartment syndrome, and the pulse usually stays until late. Loosen the dressing as ordered or as protocol allows, keep the leg at heart level and notify the surgeon immediately. Stay with him. Another opioid dose, ice, pillows and waiting are all wrong. At 01:30 his compartment pressure is 46: question 22 (RN) asks for the delta pressure.` });
  S({ k: "33.4 Acute compartment syndrome", t: "A pulse never rules it out", split: .58, max: 20, left: [
    { ul: ["**Pain out of proportion,** not relieved by elevation or the usual analgesia: the **earliest** symptom", "**Pain on gentle stretch** of toes or fingers", "A **tense, hard** compartment", "**Tingling or numbness**"] },
    { box: "safety", h: "Late signs: do not wait for these", b: "**Pale limb, no pulse, paralysis.** Permanent damage may already have happened." }], right: [{ fig: "f9" }], src: "Source: British Orthopaedic Association (n.d.), for the pulse. Other points from section 33.4.",
    n: `In the picture, look only at the four coloured compartments: anterior in red, lateral in blue, deep posterior in green, superficial posterior in purple.

Pressure rises because of more volume inside, such as bleeding or swelling, most often after a fracture of the tibia or forearm, or because of squeezing from outside, such as a tight cast or lying on a limb for hours. The veins are squeezed shut first. Blood keeps flowing in but cannot leave.

Clients who cannot report pain, for example sedated, intubated, delirious or with a nerve block, are at special risk of a late diagnosis. A need for more and more analgesia should lead to a focused check of the compartment. Young men with tibial fractures are a high-risk group (Pechar & Lyons, 2016).` });
  S({ k: "33.4 What to do first", t: "Loosen, level, call", max: 20, big: true, body: [
    { steps: ["**Loosen or remove anything tight,** as ordered or as protocol allows", "**Limb at heart level.** Not higher", "**Notify the surgeon urgently** with SBAR", "**Nothing by mouth.** Oxygen, BP support as ordered", "**Reassess at least every 15 to 30 minutes** until the surgeon comes"], cols: 2 },
    { box: "safety", b: "**Do not simply give more opioid:** it hides the warning sign. **Ice and waiting delay care.** Treatment is **emergency fasciotomy**." },
    { box: "deeper", b: "**Delta pressure = diastolic BP minus compartment pressure.** With 124/76 and 48: **76 − 48 = 28. A value of 30 or less** supports the diagnosis." }], src: "Sources: British Orthopaedic Association (n.d.); Campagne (2025a), for delta pressure.",
    n: `Raising the limb high lowers the blood pressure that reaches the compartment. Document the times and findings.

In a fasciotomy the surgeon cuts the fascia to release the pressure. The wound is left open and closed or skin-grafted days later. Late treatment can leave permanent nerve damage, contracture, kidney injury or amputation.

Going Deeper, RN required and PN optional: normal compartment pressure is about 0 to 8 mmHg. The diagnosis is made mainly at the bedside; pressure is measured when findings are unclear or the client cannot report pain. A falling blood pressure shrinks the delta pressure even when the compartment pressure has not changed, so treat low blood pressure quickly.` });
  S({ k: "33.4 Venous thromboembolism", t: "One swollen leg, or a sudden change in breathing", split: .62, max: 20, left: [
    { cards: [{ h: "Deep vein thrombosis", c: "accent4", b: ["**One leg swollen,** calf or thigh pain, warmth, redness", "**Notify.** **Do not massage.** Expect an ultrasound"] }, { h: "Pulmonary embolism: an emergency", c: "accent2", b: ["**Sudden breathlessness, chest pain on breathing in, fast heart rate, low SpO₂**", "**Rapid response. Sit up. Oxygen** as ordered"] }], cols: 1, dot: true },
    { box: "key", b: "**Prevent:** move early, ankle exercises, fluids, **anticoagulant on time,** compression sleeves." }], right: [{ fig: "f11" }], src: "From section 33.4. Prevention: Carrier et al. (2025).",
    n: `In the picture, the affected leg is larger and redder than the other. Many clots cause few signs.

Hip fracture surgery carries the highest risk, and the risk lasts for weeks after discharge. An anticoagulant is usually ordered for 14 to 35 days after hip or knee replacement and after hip fracture. After a hip fracture it should start as soon as possible after the diagnosis. Pneumatic compression sleeves do not increase bleeding.

Watch for bleeding: a swollen wound, blood in the urine, black stools, a falling hemoglobin. With heparins, watch the platelet count.

Before this slide, ask chapter question 35.` });
  S({ k: "33.4 Fat embolism syndrome", t: "Lungs, brain, skin: 24 to 72 hours later", max: 21, body: [
    { cards: [{ h: "Breathing trouble", c: "accent2", b: ["**Often first:** fast breathing, breathlessness, **low oxygen**"] }, { h: "A change in the brain", c: "accent3", b: ["**Confusion, restlessness or drowsiness**"] }, { h: "A petechial rash", c: "accent4", b: ["**Pinpoint red spots:** upper chest, armpits, neck, lining of the eyes"] }], dot: true },
    { box: "safety", h: "After a long-bone or pelvic fracture, in the first days", b: "**New fast breathing, falling SpO₂ or new confusion: oxygen as ordered, and escalate at once.**" }], src: "Source: Shaikh (2009). Escalation from section 33.4.",
    n: `Droplets of fat from the bone marrow enter the blood, block small vessels and inflame the lungs and brain. It affects a small number of people, usually 24 to 72 hours after the injury, most often after a fracture of the femur or pelvis or after an intramedullary nail.

The rash usually appears within 24 to 36 hours and fades within a week. It is seen in only about 20 to 50% of clients. Do not wait for it. Fever, a fast heart rate and a falling platelet count are common.

Care is supportive, with oxygen and, if needed, a ventilator. Fixing long-bone fractures early lowers the risk.

Before this slide, ask chapter question 25 (RN): Marc Tremblay, 35 hours after femoral nailing.` });
  S({ k: "33.4 Hidden bleeding, broken-down muscle", t: "Look for the shock you cannot see", max: 20, big: true, body: [
    { table: [["", "Bleeding from pelvis or femur", "Muscle breakdown (rhabdomyolysis)"], ["**Why**", "Large volume, **no blood to be seen**", "Muscle **crushed,** or hours **without blood flow**"], ["**Cues**", "**Fast heart rate, narrowing pulse pressure, cool skin, restlessness, falling urine**", "**Tea-coloured urine,** falling output, **very high creatine kinase,** rising **potassium** and creatinine"], ["**Do**", "Report early. IV access; fluids and blood as ordered", "Notify. Large IV fluid volumes **as ordered,** strict intake and output, **heart monitoring**"]], w: [1.4, 5.4, 5.8], less: 0 },
    { box: "safety", b: "The signs of hidden bleeding come **before the blood pressure falls**. **Call a rapid response** if your criteria are met." }], src: "From section 33.4 of the chapter.",
    n: `Daniel's next morning, after an emergency fasciotomy during the night (chapter question 23, RN): tea-coloured urine, 20 mL an hour for two hours, creatine kinase 9,400, potassium 5.6 and creatinine 132. This is rhabdomyolysis with developing acute kidney injury. Two days later his urine is 80 mL an hour and clear yellow.

Osteomyelitis is infection of bone after an open fracture, surgery or a pin site. Diabetes and smoking raise the risk. Report increasing pain, redness, swelling, drainage and fever, collect a culture as ordered, and give antibiotics on time.

Before this slide, ask chapter questions 23 (RN) and 34.` });

  d.part("Hip, pelvis and wrist");
  S({ k: "33.5 Hip fracture", t: "Shortened, turned out, cannot stand", split: .6, max: 21, left: [
    { ul: ["**Groin or hip pain** after a fall", "**Inside the capsule** (femoral neck): a displaced break can cut off the **blood supply** to the ball", "**Outside the capsule:** heals well but **bleeds more**"] },
    { box: "safety", b: "A fracture that has **not moved** may still allow **painful walking**. A normal-looking leg **does not rule it out**." },
    { box: "key", b: "Ask: **What happened just before? How long on the floor?**" }], right: [{ fig: "f13" }], src: "From section 33.5 of the chapter.",
    n: `In the X-ray, the arrow marks the break across the neck of the femur.

Most hip fractures in older adults are fragility fractures. A sideways fall lands on the hip with more force than thin bone can take, and strong muscles then pull the leg up and outward.

A long time on the floor raises the risk of muscle breakdown, pressure injury and dehydration. Check usual thinking, medications, especially anticoagulants, goals of care, vital signs, neurovascular status, the skin over pressure points, hydration and a delirium screen.` });
  S({ k: "33.5 Hip fracture care", t: "The clock starts at the first hospital", max: 20, big: true, body: [
    { cards: [{ h: "Within 48 hours", c: "accent2", b: ["**Surgery,** as soon as possible after **first arriving at any hospital**"] }, { h: "Within 24 hours after", c: "accent5", b: ["Help to **bear weight as tolerated;** then up at least **once a day**"] }, { h: "Every 12 hours", c: "accent3", b: ["**Delirium screen** at least this often"] }], dot: false },
    { p: "**Priorities:** 1. oxygen and circulation · 2. pain · 3. delirium · 4. up early · 5. clots, infection, pressure injury · 6. discharge and the next fracture" },
    { box: "safety", h: "Notify", b: "**Hemoglobin below 80,** or falling with dizziness, fast heart rate or chest pain. **Sudden severe hip pain** with a shortened leg. **Urine below 0.5 mL/kg/h** for several hours: bladder scan." }], src: "Source: Ontario Health (2024). Priorities and escalation from section 33.5.",
    n: `Surgery is the treatment unless the client and family choose comfort-focused care. Delay is linked to more complications and deaths.

Before surgery: support the leg in a position of comfort, do not let the client stand on it, manage pain, often with a nerve block, keep the client hydrated, start clot prevention as ordered and protect the skin.

Transfusion is expected only when the client has symptoms or a hemoglobin below 80 g/L.

Oxygen saturation below target, new fast breathing or chest pain: think of pulmonary embolism, fat embolism, pneumonia or fluid overload, and call a rapid response if your criteria are met. Sudden severe hip pain with a shortened leg, or a leg turned inward or outward, after an arthroplasty: suspect dislocation, keep the client still and notify the surgeon.` });
  S({ dark: true, k: "Lucie Gagnon · first night after surgery", t: "Picking at the sheets", max: 19, big: true, body: [
    { table: [["", "18:00", "23:00", "03:00", "04:00"], ["SpO₂, resp. rate", "95%, 16", "94%, 18", "93%, 20", "**91%, 22**"], ["Heart rate", "88", "94", "100", "**108**"], ["Behaviour", "Drowsy, calm", "Restless, grimacing", "Picking at sheets", "**Trying to climb out of bed, then drowsy**"], ["Urine", "Not yet voided", "50 mL", "None", "**None; scan 720 mL**"], ["Given", "None", "lorazepam, hydromorphone", "hydromorphone", "None"]], w: [2.4, 2.2, 2.8, 2.4, 3], less: 0 },
    { p: "At 04:30: hemoglobin **86** g/L, down from 104 before surgery." },
    { box: "ask", b: "What is wrong with her thinking? List the causes you can find. What do you treat first?" }],
    n: `She had a hemiarthroplasty about 25 hours after first arriving at hospital. She was already muddled the afternoon before, with a positive Confusion Assessment Method (CAM) screen. Lorazepam 0.5 mg was given at 22:00, and hydromorphone 1 mg at 23:00 and 03:00.

Answers (chapter questions 4 to 8; 5 and 6 are RN): an acute change in attention that comes and goes is most likely delirium with treatable causes: low oxygen, a full bladder, pain, and a benzodiazepine plus two opioid doses. Oxygen first, as ordered, and assess her breathing. Then an in-and-out catheter by protocol or order for the retention, and report the falling hemoglobin. Ask the prescriber to review the lorazepam and the hydromorphone dose, assess pain with a behaviour-based tool such as PAINAD, because she cannot rate it, reorient her, and involve her daughter. No restraints, no bed rest, and do not stop all analgesia.` });
  S({ k: "33.5 Delirium", t: "Quiet is not always tired", max: 21, body: [
    { cards: [{ h: "Look for the cause first", c: "accent2", b: ["**Oxygen saturation**", "**Pain**", "**The bladder**", "**The medication list**", "**Then report**"] }, { h: "Prevent it", c: "accent5", b: ["**Glasses and hearing aids** on; reorient often", "Protect **sleep;** fluids and food; bowels and bladder", "**Avoid restraints**"] }], dot: true },
    { box: "key", b: "**About one in four** older adults develops it after hip fracture surgery. **Ask the family:** they often notice first." }], src: "Source: Hu et al. (2026), for the rate. Other points from the Lifespan box in section 33.5.",
    n: `Delirium is a sudden change in attention and thinking that comes and goes over the day. In the hypoactive form the client becomes quiet and withdrawn. It can often be reversed when the cause is treated. Also question medications that cloud thinking, such as benzodiazepines.

Screen with a validated tool on the first assessment, at least every 12 hours, after any move between settings and after any change in condition (Ontario Health, 2024).

Consent: report delirium before consent is sought. Capacity is judged for each decision, and the surgeon who proposes the operation decides whether the client is capable of consenting to it. If not, consent comes from the highest-ranked available substitute decision-maker under Ontario's Health Care Consent Act (College of Nurses of Ontario, 2025).

Then try chapter question 3.` });
  S({ k: "33.5 Preventing the next fracture", t: "Treat the bones, not only the break", max: 19, big: true, body: [
    { table: [["Medication", "What to teach and watch"], ["**alendronate, risedronate** [bisphosphonates]", "Usually **once a week,** on waking, with a **full glass of plain water, at least 30 minutes before food,** drink or other medicines. **Stay upright 30 minutes**"], ["**zoledronic acid** [bisphosphonate]", "Yearly IV, **no less than 15 minutes**. Check hydration, **creatinine and calcium;** hold and notify if kidney function is impaired or calcium is low"], ["**denosumab** [RANKL inhibitor monoclonal antibody]", "Every **6 months**. Check **calcium. Never miss a dose** or stop without a plan"], ["**vitamin D, calcium**", "Calcium **from food first**"]], w: [4.8, 7.6], less: 0 },
    { box: "canada", b: "Ontario's standard: a **fracture-risk assessment and an offer of medication before discharge** after a hip fracture." }], src: "From Table 33.8. Standard: Ontario Health (2024).",
    n: `Many people are never assessed or treated for osteoporosis after a fracture (Public Health Agency of Canada, 2020). Osteoporosis Canada recommends treatment after a hip or spine fracture, with exercise, fall prevention and enough calcium and vitamin D (Morin et al., 2023).

Bisphosphonates by mouth are avoided in severe kidney impairment. Rare jaw bone damage can occur: a dental check before starting. Zoledronic acid is not given if creatinine clearance is below 35 mL/min (Sandoz Canada, 2022). When denosumab is stopped, bone is lost quickly and spine fractures can follow; the risk of low calcium is higher in kidney disease.

Mrs. Gagnon's daughter asks if this was just bad luck. It was a fragility fracture, so her bone health needs assessment.

Before this slide, ask chapter questions 10 and 30. Then try question 36 (RN), a pump rate.` });
  S({ k: "33.5 Pelvis, wrist and spine", t: "Blood at the urethra? No catheter", split: .6, max: 20, left: [
    { box: "safety", h: "Unstable pelvic fracture", b: "**Can bleed massively inside.** Watch for shock, a swelling abdomen, blood in the urine. **Turn only as ordered.** Blood at the urethra or cannot void: **no catheter. Notify.** Imaging must first show the urethra is intact." },
    { ul: ["**Wrist** (Colles): check **thumb and finger feeling,** movement, refill", "**Femur:** can bleed into the thigh. **Tibia:** compartment syndrome", "**Spine:** back pain with **leg weakness, numbness, or bowel or bladder change** is **urgent**"] }], right: [{ fig: "f15" }], src: "From section 33.5 of the chapter.",
    n: `In the X-ray, the arrow shows the two pubic bones abnormally far apart, an open book fracture. It can tear large pelvic vessels and injure the bladder and urethra. Also check for neurovascular changes in the legs. A stable pelvic fracture after a simple fall is treated with analgesia and walking as tolerated.

Going Deeper, RN required and PN optional: the team closes the ring with a pelvic binder at the level of the greater trochanters. Blood is transfused, and bleeding vessels may be blocked through a catheter in the artery.

A Colles fracture follows a fall on an outstretched hand and looks like a dinner fork from the side. In older women it is often the first sign of osteoporosis.

Before this slide, ask chapter question 29.` });

  d.part("Joint replacement and amputation");
  S({ k: "33.6 Hip and knee replacement", t: "Up on the day of surgery or the next morning", split: .6, max: 20, left: [
    { ul: ["**Check:** vital signs, wound, hemoglobin trend, neurovascular status", "**Pain control** so the client can move", "**Clot prevention** for **14 to 35 days,** as prescribed", "**Urinary retention** after spinal anesthesia; constipation from opioids"] },
    { box: "teach", h: "Common precautions after a posterior approach to the hip", b: "**Do not bend past 90 degrees, cross the legs, or turn the leg inward.** Always **check the surgeon's orders**." }], right: [{ fig: "f16" }], src: "From section 33.6. Clot prevention: Carrier et al. (2025).",
    n: `In the X-ray, the metal stem sits inside the femur and ends in a ball that sits in the cup.

The most common reason for joint replacement is severe osteoarthritis. Before surgery, anticoagulants and some anti-inflammatories are held as directed. A hemiarthroplasty replaces only the ball. A new knee is usually more painful in the first weeks than a new hip; ice and elevation help. Raise the whole leg, and do not leave a pillow or roll under the knee at rest: the knee can heal in a bent position.

Clients usually stand and walk with physiotherapy on the day of surgery or the next morning. Compression sleeves are worn in bed. Infection prevention: antibiotics around the time of surgery, sterile dressing technique, glucose control and hand hygiene.

Teach the precautions with equipment: a raised toilet seat, a pillow between the knees when lying on the side, a sock aid and a long-handled reacher.

Before this slide, ask chapter question 28.` });
  S({ k: "33.6 Complications", t: "A pop, a shorter leg, a foot that will not lift", max: 20, big: true, body: [
    { table: [["Complication", "Cues", "Action"], ["**Hip dislocation**", "**Sudden severe pain, a “pop”,** short leg, usually **turned inward**", "**Keep still,** support the leg, neurovascular check, **notify the surgeon**"], ["**Infected joint**", "More pain, **drainage, redness, fever**", "**Report early;** culture as ordered"], ["**Bleeding**", "Swollen wound, **falling hemoglobin,** dizziness, fast heart rate", "**Report;** transfuse only as ordered"], ["**Nerve injury**", "**Foot drop,** numb top of the foot", "Compare with before surgery; **notify;** protect the foot"]], w: [2.6, 5, 5], less: 0 },
    { box: "safety", b: "**Sudden breathlessness or chest pain:** suspect a pulmonary embolism. **Call a rapid response.**" }], src: "From Table 33.9 of the chapter.",
    n: `A new swollen, painful calf is also reported now.

Dislocation happens when the new ball is levered out of the cup before the soft tissue has healed. The usual dislocation is posterior: the leg is shortened and turned inward. An anterior dislocation turns it outward. After a hip fracture the leg is shortened and turned outward. After the hip is put back, repeat the neurovascular checks.

Before this slide, ask chapter questions 26 and 27. Question 27 is Mr. Reid, day 2 after a knee replacement: which findings are expected?` });
  S({ k: "33.6 SBAR", t: "Mr. Bernard, 03:00, day 2 after a knee replacement", max: 19, big: true, body: [
    { table: [["", "What the RN said to the provider"], ["**Situation**", "“… day 2 after a left TKA. He has **new shortness of breath, right-sided chest pain on breathing in and low oxygen saturation** … I'm concerned about a **pulmonary embolism**.”"], ["**Background**", "“He's 68 with hypertension and obesity. He's on **enoxaparin … 40 mg daily** for prevention; tonight's dose was given at **2100**.”"], ["**Assessment**", "“**Heart rate 118, respiratory rate 26,** blood pressure 132/84, **saturation 89% on room air** and 94% on 4 L. His **left calf is larger** than the right and tender. I've called the **rapid response team**.”"], ["**Recommendation**", "“I'd like you to **assess him now**. Do you want a **CT pulmonary angiogram,** an ECG and bloods …?”"]], w: [2.8, 9.4], less: 0 }], src: "From the Practice Story in section 33.6.",
    n: `TKA is total knee arthroplasty. The RPN sat him up, started oxygen as protocol allows, asked the RN to come right away, and stayed with him while the RN called.

His saturation had been 96% all evening and his heart rate in the 80s. The RN also asked whether to start treatment-dose anticoagulation now or after the scan. The CT confirmed a pulmonary embolism, and treatment was started within the hour.

Ask the class: which cues told the RPN that this client now needed the RN? What would have been lost by waiting to recheck in an hour? Listen for: how fast he changed from his own baseline, no longer predictable, and delay in treating an emergency.` });
  S({ k: "33.7 Amputation", t: "Shape the limb, keep the joint straight", max: 20, big: true, body: [
    { cards: [{ h: "Residual limb", c: "accent3", b: ["Watch for **bleeding;** tourniquet available, **by policy**", "**Figure-of-eight** wrap, **never in circles;** firmest at the end", "Report **dusky, cool edges** early"] }, { h: "Prevent contracture", c: "accent5", b: ["**Above the knee:** no pillow under the limb **once the first swelling has settled;** lie **face down** each day, if tolerated", "**Below the knee:** keep the **knee straight** at rest"] }], dot: true },
    { box: "canada", b: "Leg amputations linked to diabetes are **far more common in very remote communities and the lowest-income neighbourhoods**." }], src: "Source: Canadian Institute for Health Information (2024), for where amputations are most common. Other points from section 33.7.",
    n: `In Canada, most leg amputations are linked to peripheral arterial disease and diabetes. A below-knee amputation is preferred whenever blood flow allows, because keeping the knee makes walking with an artificial leg much easier.

An RPN consults the RN for sudden bleeding, dusky or cool wound edges, signs of infection, new confusion, or pain that keeps rising despite analgesia.

Circular turns act as a tourniquet. Avoid tight dressings and protect the limb from pressure. Low-molecular-weight heparin continues until discharge, including during inpatient rehabilitation (Carrier et al., 2025).

In many remote First Nations communities, limited access to foot care and vascular surgery, high food costs and colonial health policy all play a part. Prevention means regular foot checks and early wound care close to home. In a large Manitoba study, First Nations people had more than twice the rate of fractures overall compared with matched non-First Nations people (Leslie et al., 2004). These differences do not come from being Indigenous; they reflect the health effects of colonization, residential schools and ongoing systemic racism, including diabetes, food insecurity and long distances to care.

Before this slide, ask chapter question 31.` });
  S({ k: "33.7 Phantom limb pain", t: "The limb is gone, and the pain is real", max: 21, body: [
    { stat: "About 64%", b: "of people with amputations have **phantom limb pain.** **Believe it and treat it.**" },
    { cards: [{ h: "Phantom limb pain", c: "accent2", b: ["Felt in the part **that is gone:** burning, cramping, shooting", "**Nerve pain:** gabapentin, pregabalin or amitriptyline; **mirror therapy,** massage"] }, { h: "Residual limb pain", c: "accent4", b: ["Felt in the part **that remains**", "**Look for** infection, a tender nerve ending, a **poor socket fit**"] }], dot: true }], src: "Source: Limakatso et al. (2020), for the rate. Other points from section 33.7.",
    n: `Phantom limb sensation, such as tingling or itching, is common and is not painful.

Gabapentin and pregabalin [gabapentinoid anticonvulsant]: watch for dizziness, drowsiness and falls, especially in older adults and with reduced kidney function. Amitriptyline [tricyclic antidepressant]: watch for dry mouth, constipation, urinary retention, a drop in blood pressure on standing, and confusion. Opioids help less than they do for wound pain. Pain eases gradually over days to weeks.

Teaching: check the residual limb and the other foot every day with a mirror; wash and dry the limb and the liner daily; report broken skin or a socket that no longer fits.

Amputation is a loss. Offer time and presence, involve the client in caring for the limb when they are ready, connect them with peer support, and screen for depression.

Before this slide, ask chapter question 32.` });
  S({ k: "33.3 and 33.6 Going home", t: "Who to call, and how fast", max: 20, big: true, body: [
    { box: "safety", h: "Call 911", b: "**Sudden shortness of breath or chest pain.**" },
    { box: "life", h: "Go to the emergency department", b: "**Severe pain that keeps getting worse** even with the limb raised and medicine. **Numb, tingly, pale, blue or cold fingers or toes,** or cannot move them. **Sudden severe hip pain with a leg that looks shortened or turned.**" },
    { box: "scope", h: "Call the surgeon the same day", b: "**Cast too tight or rubbing, burning spot, bad smell. Pin site red, swollen or with pus. Incision red, swollen or draining. Fever over 38 °C. Calf swollen, red or painful.**" }], src: "From the Patient Education boxes in sections 33.3 and 33.6.",
    n: `Joint replacement: walk short distances several times a day, do the exercises exactly as taught, and take pain medicine about 30 to 60 minutes before exercising. If hip precautions were given, follow them until the surgeon says to stop. Take the blood thinner every day until the course is finished. Mrs. Gagnon thinks she can stop her injections at rehabilitation: that needs teaching (chapter question 9).

Prevent falls: remove loose rugs, use night lights and wear supportive shoes.

Cast: keep it dry, cover it with a sealed plastic bag for showers, and put nothing inside it. Clean pin sites exactly as shown.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: in pairs, one person is a client with a new leg cast and rising pain; the other says out loud what they check and whom they call.

For next time: Case 1 and Case 2 online, and the practice questions for sections 33.1 to 33.7.`);
  d.closing(["British Orthopaedic", "Campagne, D. (2025a)", "Canadian Institute", "Carrier", "College of Nurses of Ontario. (2025)", "College of Nurses of Ontario. (2026)", "Coombs", "Hu, Y.", "Leslie", "Limakatso", "Morin", "Ontario Health", "Osteoporosis Canada. (n.d.-a)", "Pechar", "Public Health Agency of Canada. (2020)", "Public Health Agency of Canada. (2026)", "Sandoz", "Shaikh"]);
};
