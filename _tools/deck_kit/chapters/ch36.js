// Chapter 36. Every statement comes from the live chapter; the section is named in the kicker.
exports.file = require("fs").readdirSync(require("path").join(__dirname, "../../../Medical-Surgical_Nursing")).find(f => /^Ch36_.*\.pptx$/.test(f));
exports.caps = {
  f2: "How aqueous humour drains from the eye.",
  f3: "The outer, middle and inner ear.",
  f5: "Snellen chart for distance vision.",
  f6: "Conjunctivitis with pus.",
  f7: "Instilling eye drops.",
  f9: "Simulated view through a cataract.",
  f10: "Simulated view with advanced glaucoma.",
  f12: "Simulated view with macular degeneration.",
  f13: "Looking into the ear with an otoscope.",
  f14: "Normal left eardrum.",
  f15: "Instilling ear drops in an adult.",
  f16: "Acute otitis media.",
  f17: "Hearing aids and their batteries.",
  f18: "Cochlear implant." };
exports.build = d => {
  const S = o => d.slide(o);
  d.part("Start");
  d.opening({ fig: "f13", topics: ["Eye assessment, the red eye and eye drops", "Cataract, glaucoma and retinal disorders", "Hearing, vertigo and drugs that harm the ear", "Communication and safety in hospital"],
    n: `Welcome to Chapter 36. Most of what a client learns in hospital arrives through the eyes and ears: a medication label, a discharge sheet, the words "press the call bell if you feel dizzy."

Eye and ear disorders are rarely the reason a person is admitted to a medical-surgical unit, yet they shape almost every admission.

We follow Leah Arnatsiaq, 66, whose eye becomes painful the night after knee surgery, and Rajinder Gill, 74, who is receiving gentamicin.

Timing for two hours: the eye, about 65 minutes; the ear and balance, about 35; living with vision and hearing loss, about 20.` });
  S({ k: "Learning outcomes", t: "By the end of this chapter you will be able to", max: 24, body: [{ steps: ["Do a **focused eye and ear assessment**", "Explain **cataract, glaucoma and retinal** disease", "Act without delay in **eye and ear emergencies**", "Give **eye and ear medications** safely", "Provide **communication access;** prevent falls and delirium", "Work within **scope** and report with SBAR"], cols: 2 }],
    n: `In brief, the chapter asks you to do these six things.

Boxes marked Going Deeper are required for RN students and optional for PN students.` });
  S({ dark: true, k: "Leah Arnatsiaq · Case 1, 23:00", t: "Severe pain in one eye, in a dim room", max: 21, body: [
    { cards: [{ h: "Her story", c: "accent3", b: ["66, from Nunavut; day 1 after a **knee replacement**", "Prefers **Inuktitut** for health discussions", "Glasses for **far-sightedness** since her 40s", "**Dimenhydrinate 50 mg IV at 20:00** for nausea"] }, { h: "Now", c: "accent2", b: ["**Severe pain in and around the right eye**", "**Headache; vomited once**", "HR **98,** BP **162/90,** pain **9 out of 10**"] }], dot: true },
    { box: "ask", b: "What could this be? What will you assess next?" }],
    n: `Mrs. Arnatsiaq is an Inuk woman from the Qikiqtani region. Her daughter Mary is with her as medical escort. She has hypertension treated with ramipril [ACE inhibitor]. Her last eye examination was six years ago. T 37.1 °C, RR 20, SpO₂ 96% on room air. This morning: potassium 4.1 mmol/L (3.5 to 5.1), creatinine 72 µmol/L (50 to 110), hemoglobin 112 g/L (120 to 160, low).

Answer (chapter question 1): inspect both eyes, compare the pupils and check visual acuity in each eye. She places severe pain in one eye. A glucose check and a stroke screen are part of the assessment, but they do not explain eye pain, and a stroke is usually painless.` });

  d.part("The eye");
  S({ k: "Introduction", t: "Eye pressure: fluid made, fluid drained", max: 21, body: [
    { fig: "f2" },
    { cards: [{ h: "Usual pressure", c: "accent5", b: ["About **10 to 21 mmHg** in most adults"] }, { h: "Drainage slows or the angle closes", c: "accent2", b: ["Pressure rises and **compresses the optic nerve**"] }], dot: false }], src: "Source: Canadian Ophthalmological Society Glaucoma Clinical Practice Guideline Expert Committee (2009), for the range.",
    n: `Follow the arrow in the drawing. The ciliary body makes aqueous humour behind the iris. It flows through the pupil and drains at the angle between the iris and the cornea, through the trabecular meshwork and Schlemm's canal.

A reading in the usual range does not rule out glaucoma, and a higher reading does not prove it. Every glaucoma medication in this chapter either reduces production or improves drainage.

Drugs that block acetylcholine or stimulate sympathetic receptors widen the pupil. That matters later.

The macula, at the centre of the retina, gives sharp central and colour vision. The central retinal artery feeds the inner retina.` });
  S({ k: "36.1 Eye history", t: "How fast did it happen, and does it hurt?", max: 21, body: [
    { table: [["What the client tells you", "What it suggests"], ["Vision fading **over months**", "Cataract, macular degeneration, open-angle glaucoma"], ["**Sudden loss in one eye**", "Vascular, retinal or acute pressure **emergency**"], ["**Deep, aching pain,** headache, vomiting", "**Acute angle closure**"], ["**Gritty or scratchy** pain", "Corneal problem"], ["**Flashes, new floaters, shadow or curtain**", "Retinal tear or detachment: **same day**"], ["**Chemical splash**", "**Irrigate before anything else**"]], w: [5.6, 6.6], less: 0 }], src: "From Table 36.1 of the chapter.",
    n: `Timing is the most useful single detail. Also ask about medications, including eye drops and corticosteroids, and about drugs with anticholinergic effects. Halos with pain suggest corneal swelling from high pressure. Glare and faded colours without pain suggest cataract.

Ask about glasses and the last eye examination. Make sure aids are present and used in hospital.

Canadian context: routine eye examinations are covered differently in each province and territory. After Ontario removed coverage for most adults aged 20 to 64, use of eye care fell among socially disadvantaged adults (Jin et al., 2012). OHIP still covers a yearly eye examination for adults with certain conditions, including diabetes (Government of Ontario, 2026b). Missing glasses may reflect cost rather than choice, so ask.` });
  S({ k: "36.1 Visual acuity", t: "The vital sign of the eye", split: .64, max: 21, left: [
    { ul: ["**Check it first** in any eye complaint, **except a chemical splash**", "**One eye at a time,** at 6 m, wearing distance glasses", "**6/6 (20/20)** is normal", "Cannot read the top letter? **Count fingers, hand movement, light**", "**Pinhole helps?** Likely a refractive error, not eye disease"] },
    { box: "safety", h: "Report", b: "**New drop of two or more lines. Hazy cornea. Fixed mid-dilated pupil.** Dull red reflex. Pupil that **widens** when the light swings to it." }], right: [{ fig: "f5" }], src: "From section 36.1 and Table 36.2 of the chapter.",
    n: `The top number is the testing distance. The bottom number is the distance at which a person with normal vision could read the same line. So 6/60 means the client reads at 6 m what a typical eye reads at 60 m.

A simple bedside test of near vision: ask the client to read the label on their medication cup.

Inspect lids, conjunctiva, cornea and pupils in good light. Redness concentrated around the edge of the cornea suggests deeper inflammation. A pupil that dilates when the light moves to it is a relative afferent pupillary defect: the retina or optic nerve on that side is not passing the signal along.

After contact tonometry, teach the client not to rub the eye until sensation returns.

Before this slide, ask chapter question 10.` });
  S({ k: "36.2 The red eye", t: "Surface problem, or something deeper?", split: .64, max: 20, left: [
    { cards: [{ h: "Usually conjunctivitis", c: "accent5", b: ["**Normal vision, normal pupil,** mild discomfort", "**Watery:** viral. **Yellow-green:** bacterial. **Itchy:** allergic"] }, { h: "Urgent assessment", c: "accent2", b: ["**Reduced vision, real pain, light sensitivity**", "**Abnormal pupil,** or redness in a **ring around the cornea**"] }], cols: 1, dot: true },
    { box: "teach", b: "**Viral is highly contagious:** hand hygiene, separate towels. **Bacterial:** hand hygiene." }], right: [{ fig: "f6" }], src: "Source: Azari & Barney (2013). Red flags from section 36.2.",
    n: `In the picture, thick yellow-green discharge mats the lashes, which suggests a bacterial cause.

Viral conjunctivitis, the most common type in adults, is highly contagious and resolves without antibiotics; use contact precautions as policy directs. Most mild bacterial cases resolve on their own, and topical antibiotics shorten the illness. Clean the lids from inner to outer canthus with a fresh cloth for each wipe. Allergic conjunctivitis is not contagious.

Very heavy, rapidly returning pus in a sexually active adult raises concern for gonococcal infection, which needs urgent treatment.

On darker skin, redness may look purple, grey or darker brown, so feel for swelling, warmth and tenderness.

A stye usually heals in one to two weeks with warm compresses; do not squeeze it. Pain on eye movement, a bulging eye or reduced vision suggests orbital cellulitis, an emergency.

Before this slide, ask chapter question 12.` });
  S({ k: "36.2 The cornea", t: "Contact lens, painful red eye, white spot", max: 21, body: [
    { cards: [{ h: "Bacterial keratitis: an emergency", c: "accent2", b: ["Pain, redness, light sensitivity, **reduced vision**", "**Remove the lens;** keep it and its case", "**Do not patch the eye**", "**Same-day ophthalmology** assessment"] }, { h: "Corneal abrasion", c: "accent4", b: ["Sharp pain, tearing, feeling of something in the eye", "Usually heals in **1 to 3 days**", "**Topical antibiotic** and pain control"] }], dot: true },
    { box: "safety", b: "**Never send anesthetic eye drops home.** Repeated use delays healing and can damage the cornea." }], src: "From section 36.2 of the chapter.",
    n: `The biggest risk factor for bacterial keratitis is contact lens wear, especially sleeping or swimming in lenses or cleaning them with tap water. Bacteria such as Pseudomonas aeruginosa can erode through the cornea within a day or two.

Shingles on the forehead, eyelid or tip of the nose needs urgent eye assessment and antivirals.

Fluorescein [ophthalmic diagnostic dye] shows a corneal defect glowing green under blue light. Remove contact lenses first.

Clients who are sedated, ventilated or unable to blink fully are at risk of a drying injury of the cornea. Regular lubricating drops or ointment and, when needed, lid closure by the method the agency approves are part of basic care.

Before this slide, ask chapter question 11.` });
  S({ k: "36.2 Giving eye drops", t: "Keep the drug in the eye, out of the blood", split: .62, max: 20, left: [
    { steps: ["**Check the drug and which eye.** Clean your hands", "Head back, eyes up. **Pull down the lower lid**", "**One drop into the pocket.** Touch nothing with the bottle", "Close gently. **Press the inner corner 1 to 2 minutes**", "**Wait several minutes** between drugs; **ointment last**"] },
    { box: "safety", b: "**Each infected eye has its own labelled bottle.** Never use it for the other eye or another client." }], right: [{ fig: "f7" }], src: "From section 36.2 of the chapter.",
    n: `A drop that drains through the tear duct is absorbed from the lining of the nose straight into the bloodstream, without passing through the liver first. That is why a beta-blocker eye drop can slow the heart or tighten the airways. Pressing over the inner corner is called punctal occlusion.

Do not drop onto the sensitive cornea. The client does not squeeze the eye. Ointment goes along the lower sac from inner to outer corner and blurs vision for a while. Write the opening date on each bottle and follow the label and agency policy for discard dates.

Prednisolone acetate [corticosteroid]: shake well and taper exactly as prescribed; long-term use raises eye pressure. Corticosteroid drops are contraindicated while the corneal surface is infected, so teach clients not to use leftover drops on a red eye.

Before this slide, ask chapter question 14.` });
  S({ k: "36.3 Cataract", t: "A cloudy lens, a hazy world", split: .58, max: 21, left: [
    { ul: ["**Slow and painless;** often both eyes, unevenly", "**Glare** at night is often the first complaint", "**Faded colours;** dull red reflex", "**No drop or medication reverses it**", "**Surgery** when it interferes with what the client values"] },
    { box: "safety", b: "**Falls and medication errors.** Brighter light, clear path, night light, large-print labels." }], right: [{ fig: "f9" }], src: "Source: Canadian Ophthalmological Society Cataract Surgery Clinical Practice Guideline Expert Committee (2008), for surgery.",
    n: `In the simulated view, the whole scene is hazy, as if seen through a frosted window. No single area is missing.

Damaged lens proteins clump and scatter light. Causes and risks: age, ultraviolet light, smoking, diabetes, long-term corticosteroids, eye injury. An older adult who suddenly reads without glasses may have a nuclear cataract, in the centre of the lens.

Surgery is a day procedure. The surgeon breaks up the lens with ultrasound, suctions it out and places an artificial lens. Ask about alpha-1 blockers such as tamsulosin [alpha-1 adrenergic antagonist] and tell the surgical team. The surgeon decides about anticoagulants and antiplatelets, so clients should not stop them on their own.

Before this slide, ask chapter question 17.` });
  S({ k: "36.3 After cataract surgery", t: "Scratchy is expected. Worse pain is not", max: 21, body: [
    { cards: [{ h: "Expected", c: "accent5", b: ["**Scratchy or blurry** for a day or two", "**Home the same day** with a responsible adult"] }, { h: "Call the clinic or go to emergency right away", c: "accent2", b: ["**Pain or vision getting worse**", "More redness, **discharge,** nausea or vomiting", "**Flashes, many new floaters, a curtain**"] }], dot: true },
    { box: "teach", b: "**Drops exactly as scheduled.** Shield at night. **Do not rub or press.** Keep water and soap out. **No driving until your surgeon says so.**" }], src: "From section 36.3 of the chapter.",
    n: `The most feared complication is endophthalmitis, an infection inside the eye. It usually appears within the first week and can destroy vision within hours to days. Increasing pain and worsening vision need same-day assessment.

Usual drops: an antibiotic such as moxifloxacin [fluoroquinolone antibiotic] and an anti-inflammatory such as prednisolone acetate [corticosteroid], tapered over several weeks. Wash hands first and wait a few minutes between drops.

For about two weeks, or as long as the surgeon advises: no heavy lifting, sports, swimming or eye makeup.

Weeks, months or years later, the capsule that holds the new lens can turn cloudy. Laser treatment clears it (National Eye Institute, 2024).

Before surgery, confirm the operative eye and review medications and allergies.

Before this slide, ask chapter question 13. Then use teach-back: ask a partner to say when they would call.` });
  S({ k: "36.4 Two kinds of glaucoma", t: "One is silent, one is an emergency", max: 20, big: true, body: [
    { table: [["", "Primary open-angle", "Acute angle-closure"], ["**What happens**", "Drainage slowly **resists**", "The iris suddenly **blocks the angle**"], ["**Onset**", "**Over years,** both eyes", "**Over hours,** usually one eye"], ["**Symptoms**", "**None until late;** then side vision goes", "**Severe eye pain, headache, halos, vomiting**"], ["**Signs**", "Optic disc cupping; pressure often raised", "**Red eye, hazy cornea, fixed mid-dilated pupil**"], ["**Treatment**", "**Laser or lifelong drops;** surgery if these do not control it", "**Lower the pressure fast,** then **laser iridotomy;** the other eye too if its angle is narrow"]], w: [2.2, 4.6, 5.6], less: 0 },
    { box: "safety", b: "**Vision lost to glaucoma does not come back.** Never press on an eye to feel its pressure." }], src: "From Table 36.6. Sources: Canadian Ophthalmological Society (2009); Gedde et al. (2021).",
    n: `Glaucoma is progressive damage to the optic nerve. Raised pressure is the main risk factor and the only one treatment can change, but some people develop glaucoma with a pressure in the normal range.

Open-angle risks: older age, family history, African ancestry, high pressure, thin cornea, high myopia. Angle-closure risks: older age, female sex, far-sightedness, Inuit or East Asian ancestry, family history. Triggers: dim light and drugs that dilate the pupil. Long-term corticosteroids raise the risk of glaucoma.

In angle closure, about half of fellow eyes can have an acute attack within five years, so the other eye is treated if its angle is narrow.` });
  S({ k: "36.4 Open-angle glaucoma", t: "Use the drops even when your eyes feel fine", split: .62, max: 20, left: [
    { table: [["Drop", "Know this"], ["**Latanoprost** [prostaglandin analogue]", "**Once daily.** A light-coloured iris may **darken permanently;** darker eyelid skin, longer lashes"], ["**Timolol** [beta-adrenergic blocker]", "**Slow heart, wheeze.** Check apical pulse and breathing. **Hold and consult** for symptomatic bradycardia, heart block, new wheeze"]], w: [3, 5], less: 0 },
    { box: "safety", h: "Timolol: check the history before giving", b: "**Bronchospasm, asthma now or in the past, COPD, sinus bradycardia, second- or third-degree heart block, overt heart failure:** contraindications." },
    { box: "teach", b: "**Every day, for life.** Keep the drops going **in hospital**." }], right: [{ fig: "f10" }], src: "Sources: Harasymowycz et al. (2016); Sandoz Canada (2024).",
    n: `In the simulated view, the centre is clear and the edges are gone. Because the loss is gradual and painless, as many as half of people with glaucoma in high-income countries do not know they have it (MacIver et al., 2019).

Treatment can also begin with selective laser trabeculoplasty. In a large trial, about three-quarters of the laser group needed no drops at three years (Gazzard et al., 2019).

The monograph also lists sick sinus syndrome and cardiogenic shock as contraindications to timolol. A history of asthma counts too. Timolol can also mask hypoglycemia. Report eye pain or inflammation with latanoprost.

Missing doses for several days can raise the pressure. Ask clients to bring their own drops or make sure they are ordered. Teach: link the drops to a daily habit; press on the inside corner for one to two minutes; tell every provider and pharmacist. Clients with field loss need fall prevention.

Before this slide, ask chapter questions 15 (RN) and 16.` });
  S({ k: "36.4 Drugs that can close the angle", t: "Ask before you give, ask before you dilate", max: 21, body: [
    { cards: [{ h: "Anticholinergic effects", c: "accent2", b: ["**Dimenhydrinate, diphenhydramine**", "**Ipratropium** by nebulizer, atropine, scopolamine, amitriptyline"] }, { h: "Adrenergic", c: "accent4", b: ["**Phenylephrine** drops or nasal spray", "Epinephrine, **nebulized salbutamol**"] }, { h: "Sulfonamide-related", c: "accent6", b: ["**Topiramate, hydrochlorothiazide**", "Can close **both eyes**"] }], dot: true },
    { box: "ask", h: "Ask first", b: "**Have you ever been told you have narrow angles? Had angle closure, or laser treatment to the iris?**" },
    { box: "safety", b: "Not contraindicated for everyone. **New eye pain or halos afterward is an emergency.**" }], src: "Sources: Ah-kee et al. (2015); Lai & Gangwani (2012).",
    n: `Most people who have an acute attack did not know their angles were narrow, so a "no" does not rule out risk. Think of clients who are older, female or far-sighted, are of Inuit or East Asian ancestry, or have a family history. Give nebulized ipratropium by mouthpiece or with a mask that fits well (AA Pharma, 2023).

Classes: dimenhydrinate [antihistamine antiemetic], diphenhydramine [first-generation antihistamine], ipratropium [short-acting muscarinic antagonist], atropine and scopolamine [anticholinergic], amitriptyline [tricyclic antidepressant], phenylephrine [alpha-1 adrenergic agonist], epinephrine [alpha- and beta-adrenergic agonist], salbutamol [short-acting beta-2 agonist], topiramate [anticonvulsant], hydrochlorothiazide [thiazide diuretic].

The first two groups dilate the pupil. Sulfonamide-related drugs work differently. Treat a new red eye in a client who recently received one of these drugs as a possible emergency too. A laser iridotomy protects only against pupillary-block closure in that eye.

Dilating drops for an eye examination: warn about blurred near vision and glare for several hours, and no driving until it clears. Report eye pain, headache, halos or nausea right away. Phenylephrine drops can raise blood pressure in susceptible clients.` });
  S({ dark: true, k: "Leah Arnatsiaq · 23:05", t: "Compare the two eyes", max: 21, body: [
    { table: [["", "Right eye", "Left eye"], ["**Look**", "Red, most around the cornea; **cornea hazy**", "Not affected"], ["**Pupil**", "**5 mm, does not react**", "3 mm, brisk"], ["**Vision with glasses**", "**Counts fingers at 1 metre**", "6/9 on a near card"], ["**Pressure at 23:10**", "**56 mmHg**", "16 mmHg"]], w: [3.6, 5, 3.6], less: 0 },
    { p: "**Rainbow rings** around the lights. Face symmetric, strength equal, speech clear. Glucose 6.4 mmol/L." },
    { box: "ask", b: "Which findings come from the eye itself, not from migraine or stroke? Give your SBAR in 30 seconds." }],
    n: `Answers (chapter questions 2 to 4). The fixed pupil, hazy cornea with redness around it, and halos point inside the eye. Headache and vomiting do not separate this from migraine. The most likely explanation is acute angle closure, brought on by dimenhydrinate in an eye with a narrow angle: far-sightedness, dim light and an anticholinergic effect.

Expect: drugs to lower the pressure quickly, ondansetron [5-HT3 receptor antagonist antiemetic], analgesia, and no more dimenhydrinate. Turn the lights up, because dim light dilates the pupil.

Listen in the SBAR for: the time, one red painful eye, the pupil, the cornea, the vision, the drug at 20:00, and a request for urgent ophthalmology.` });
  S({ k: "36.4 Treating acute angle closure", t: "Lower the pressure now; laser comes after", max: 20, big: true, body: [
    { steps: ["**Notify the most responsible provider immediately**", "**Pressure-lowering drugs as ordered,** without delay", "**Analgesic, and ondansetron** for vomiting", "**Laser iridotomy** is the definitive treatment"], cols: 2 },
    { table: [["Drug", "Watch for"], ["**Acetazolamide** [carbonic anhydrase inhibitor]", "**Low potassium, falling bicarbonate:** report before repeat doses. **Do not give** with low sodium or potassium, kidney or adrenal failure, or metabolic acidosis"], ["**Pilocarpine** [cholinergic agonist, miotic]", "Given **once pressure starts to fall**. Poor night vision: falls"], ["**Mannitol IV** [osmotic diuretic]", "**High-alert** in heart and kidney failure. **Hold and notify:** signs of fluid overload, very low urine output, significant electrolyte imbalance"]], w: [4.2, 8], less: 0 }], src: "From Table 36.7. Sources: Gedde et al. (2021); AA Pharma (2025).",
    n: `Timolol and brimonidine [alpha-2 adrenergic agonist] drops are given with acetazolamide. Check for asthma, COPD, bradycardia, heart block and heart failure before timolol. In a client with COPD, remind the provider before orders are written: acetazolamide can also worsen acidosis in chronic lung disease. Brimonidine: dry mouth, drowsiness; not with MAO inhibitors.

Acetazolamide: tingling of the fingers and lips is expected; cirrhosis can also be a contraindication, so confirm the order for a client with liver disease; caution in sulfonamide allergy and in emphysema. Monitor creatinine too. Mannitol: check for crystals and use an in-line filter; monitor intake and output, electrolytes, lung sounds and blood pressure. Pilocarpine: report flashes or floaters.

Going Deeper, RN required and PN optional: acetazolamide makes the kidney lose bicarbonate and keep chloride, which causes a non-anion-gap metabolic acidosis, and it increases potassium loss. Mannitol expands circulating volume first, which can bring on pulmonary edema in heart failure.

Before this slide, ask chapter question 5 (RN).` });
  S({ dark: true, k: "Leah Arnatsiaq · 03:00 to 07:00", t: "Is it working, and who will interpret?", max: 21, body: [
    { table: [["", "23:10", "00:40", "03:00"], ["**Right eye pressure**", "56", "41", "**19 mmHg**"], ["**Pain**", "9", "7", "**2**"], ["**Right pupil**", "5 mm, fixed", "5 mm, fixed", "**4 mm, sluggish**"], ["**Cornea**", "Hazy", "Hazy", "**Clearing**"]], w: [3.4, 2.8, 2.8, 3.2], less: 0 },
    { p: "She has new **tingling** in her fingers and lips. Later that morning, the laser is planned. Mary says, “I usually translate for my mom, so I can do it.”" },
    { box: "ask", b: "What shows the eye is recovering? What does the tingling mean? What do you say to Mary?" }],
    n: `Answers (chapter questions 6 to 8; 8 is RN): the falling pressure, the reacting pupil and the clearing cornea show recovery. Tingling is an expected adverse effect of acetazolamide. At 07:00 her potassium was 3.3 mmol/L and bicarbonate 19 mmol/L, both low, and chloride 110 mmol/L, high. Acetazolamide made her kidneys lose bicarbonate and potassium but keep chloride. Report the results before any repeat dose.

To Mary: "Thank you. I will book a qualified Inuktitut medical interpreter, and you are welcome to stay with her for support."

Mary's help was needed at 23:00, in the first minutes. Consent needs the interpreter.

Canadian context: Inuit have the highest reported rates of angle-closure glaucoma in the world, linked to shallower front chambers of the eye (Wojciechowski et al., 2003). In Greenland, screening and preventive iridotomy helped cut the share of blindness it caused from 64% to 9% over 37 years (Johnson & Foster, 2005). Explain why you are checking a pupil, ask what matters to the client, and arrange follow-up eye care close to home.

Then try question 9, on her discharge teaching.` });
  S({ k: "36.5 Macular degeneration", t: "The centre goes, the edges stay", split: .6, max: 20, left: [
    { ul: ["**Straight lines look wavy;** reading and faces get hard", "**Dry:** most common. **Wet:** leaking vessels, **sudden** loss, treatable", "**Amsler grid daily,** each eye. **New distortion: report the same day**", "**Smoking** is the strongest risk you can change"] },
    { box: "safety", h: "After an injection into the eye, report immediately", b: "**More pain, worse vision, redness, discharge, light sensitivity, flashes or a curtain.**" }], right: [{ fig: "f12" }], src: "From section 36.5 of the chapter.",
    n: `In the simulated view, a grey patch hides both faces while the edges stay visible.

Wet macular degeneration is treated with repeated anti-VEGF injections such as ranibizumab or aflibercept [anti-VEGF agent]. Missed appointments can cost vision permanently, so help hospitalized clients reschedule. Mild discomfort, a red patch and a few floaters for a day or two are expected.

For intermediate disease, a high-dose supplement slowed progression. The current formula replaces beta-carotene with lutein and zeaxanthin, because beta-carotene was linked to lung cancer in former smokers (Age-Related Eye Disease Study 2 Research Group, 2013).

Some people with significant vision loss see silent images they know are not real: Charles Bonnet syndrome. Reassure them that the eye disease causes this, not a mental illness. Images with confusion, voices or smells do not fit and are reported promptly (Canadian Association of Optometrists, 2023b).

Then try chapter question 28.` });
  S({ k: "36.5 Diabetic retinopathy", t: "No symptoms until it is advanced", max: 21, body: [
    { cards: [{ h: "What happens", c: "accent2", b: ["High glucose **damages retinal vessels:** they leak and close", "**Fragile new vessels** bleed or pull the retina away", "**Macular edema** can occur at **any stage**"] }, { h: "Screening", c: "accent3", b: ["**Type 2:** at diagnosis, then every **1 to 2 years** if there is no retinopathy", "**Type 1:** yearly, starting **5 years after onset,** at age 15 or older"] }, { h: "Treatment", c: "accent5", b: ["Control **glucose, BP and lipids**", "**Anti-VEGF** injections; **laser**"] }], dot: true },
    { box: "canada", b: "**Retinal cameras can go to the community,** so only people who need treatment travel. **Ask: when was your last eye screening?**" }], src: "Source: Altomare et al. (2018).",
    n: `Clients with diabetes who are planning a pregnancy are screened before conception, in the first trimester, as needed during pregnancy and in the first year after birth (Feig et al., 2018).

Rates of diabetes are higher in many Indigenous communities because of the lasting effects of colonization (Crowshoe et al., 2018). People in rural and remote areas, those without eye care coverage and those facing food insecurity face more barriers. Programs developed in partnership with First Nations communities have been well received (Kim & Driver, 2015).

Ask the class: your client with diabetes says, "My eyes are fine." What do you say?` });
  S({ k: "36.5 Retinal detachment", t: "Flashes, floaters, then a curtain", max: 21, body: [
    { steps: ["**Flashes:** the gel inside the eye pulls on the retina", "**Sudden shower of floaters:** blood or pigment is released", "**Shadow or curtain:** the retina lifts. **There is no pain**"] },
    { box: "safety", b: "**Same-day assessment.** Report any spread toward **central vision** as **urgent**." },
    { box: "teach", h: "After a gas bubble repair", b: "**Hold the head position** you were given. **Do not fly** until the surgeon confirms the gas is gone. **Tell any anesthesia provider:** no nitrous oxide." }], src: "From section 36.5 of the chapter.",
    n: `Risk factors: high myopia, previous cataract surgery and eye trauma. Scar tissue in proliferative diabetic retinopathy can also pull the retina away. Limit activity as advised. If the macula detaches, central vision is lost, and the longer it stays detached, the less returns.

A tear is sealed with laser or freezing; a detachment is repaired surgically. Gas expands at altitude, and nitrous oxide [inhaled anesthetic] can expand the bubble and raise the pressure dangerously. Many agencies use an alert wristband; keep it on until the surgeon says the gas has been absorbed.

Before this slide, ask chapter questions 27 and 31.` });
  S({ k: "36.5 A stroke of the eye", t: "Sudden, painless loss of vision in one eye", max: 21, body: [
    { box: "life", h: "Central retinal artery occlusion", b: "A clot blocks the artery to the inner retina. **Fewer than 20%** regain functional vision in that eye." },
    { steps: ["**Activate the stroke pathway or rapid response** per policy", "Note the time the client was **last seen well**", "Check **glucose and neurologic status**", "**Notify the most responsible provider immediately**"], cols: 2 },
    { box: "safety", b: "**It came back after a few minutes?** A brief, curtain-like loss needs the **same urgent stroke assessment**." }], src: "Source: Mac Grory et al. (2021).",
    n: `The clot often comes from the carotid artery or the heart. The client needs rapid transfer to an emergency department, ideally a stroke centre, where thrombolysis may be considered for eligible clients.

A brief loss that resolves is called amaurosis fugax. Retinal ischemia counts as a transient ischemic attack (Heart and Stroke Foundation of Canada, 2022). Either event signals a high risk of further stroke.

Over 50? Also ask about a new headache, scalp tenderness and jaw pain on chewing. These suggest giant cell arteritis: report immediately and expect corticosteroids to start right away (Chapter 34).

Compare with retinal detachment, which is also painless but brings flashes, floaters and a spreading shadow.

Before this slide, ask chapter question 29 (RN).` });
  S({ k: "36.5 Eye injuries", t: "Chemical or penetrating: opposite rules", max: 20, big: true, body: [
    { cards: [{ h: "Chemical splash: flush first", c: "accent4", b: ["**Irrigate immediately** with any clean water; call for help while you flush", "**Contact lenses out** without delaying flushing", "Lids open; continue until pH is **about 7.5** or matches the other eye", "**Recheck pH** 10 minutes after you stop, and 30 minutes after it returns to normal"] }, { h: "Object in the eye or torn globe", c: "accent2", b: ["**Do not irrigate. Do not press. Do not remove it**", "**Rigid shield** on the bone around the eye", "**Head up, fasting, treat nausea** promptly", "**Urgent ophthalmology**"] }], dot: true },
    { box: "safety", b: "**Never neutralize a chemical** with an acid or alkali. Check vision **after** irrigation." }], src: "Sources: Royal Victorian Eye and Ear Hospital (2021); Canadian Centre for Occupational Health and Safety (2024).",
    n: `Alkalis such as lye, oven cleaner, lime and cement are especially destructive because they penetrate deep into the eye.

In hospital, use at least 1 litre of normal saline or lactated Ringer's solution. Anesthetic drops make irrigation tolerable but must not delay it. Turn out the lids and sweep under them for particles. Notify ophthalmology.

An irregular pupil or leaking clear fluid after trauma suggests a ruptured globe. Vomiting raises the pressure in the eye. Blood in the front chamber after blunt trauma also needs ophthalmology.

Before this slide, ask chapter question 30: oven cleaner in the eye.` });

  d.part("The ear");
  S({ k: "Introduction · 36.6", t: "Is sound blocked, or is the nerve damaged?", split: .6, max: 20, left: [
    { table: [["", "Conductive", "Sensorineural"], ["**Problem**", "Wax, fluid, hole in the drum", "**Hair cells or nerve:** age, noise, drugs"], ["**Weber**", "Louder in the **affected** ear", "Louder in the **better** ear"], ["**Rinne**", "Bone **equal to or longer than** air", "**Air longer** than bone"]], w: [1.6, 3, 3.4], less: 0 },
    { box: "key", b: "**Age-related loss:** high pitches go first. The client hears that **someone is talking** but cannot **make out the words**." }], right: [{ fig: "f3" }], src: "From Table 36.10. Rinne is in the affected ear.",
    n: `In the drawing, sound travels from the outer ear to the eardrum, through three tiny bones, to the snail-shaped cochlea. Anything that blocks sound before the cochlea is conductive.

Weber: the fork goes on the middle of the forehead. Rinne: on the mastoid bone until the client can no longer hear it, then beside the ear canal. Use a 512 Hz fork.

In age-related loss, consonants such as s, f, sh and th fade. About 47% of Canadian adults aged 60 to 79 had at least mild loss on testing (Statistics Canada, 2015), and many adults with a loss do not report it. Watch for leaning in, asking for repetition, or answering a different question.

One-sided tinnitus or hearing loss needs investigation; MRI looks for a tumour of the hearing nerve.

Whispered voice test: stand behind the client at arm's length and mask the other ear.

Before this slide, ask chapter question 33.` });
  S({ k: "36.6 and 36.7 The eardrum", t: "Pearly grey, or red and bulging?", max: 20, left: [{ fig: "f14" }, { ul: ["**Normal:** pearly grey, translucent"] }], right: [{ fig: "f16" }, { ul: ["**Infected:** red, **bulging,** landmarks hidden"] }], split: .5, src: "Source: Le Saux & Robinson (2016), for the bulging eardrum.",
    n: `To see the canal, pull the ear up and back in adults, and down and back in young children. Brace your hand against the client's head.

Acute otitis media often follows a cold. The Eustachian tube blocks, fluid collects and bacteria multiply. The client has ear pain, fever and muffled hearing. If pain eases suddenly and pus drains, the drum has probably perforated.

Adults usually receive pain relief and an antibiotic such as amoxicillin [aminopenicillin antibiotic]: check for penicillin allergy first; hold and report rash, hives or breathing difficulty. Pain and fever should improve within 48 to 72 hours. Healthy children six months and older without severe symptoms may be watched, with good pain control and a plan to start antibiotics if the child does not improve within 48 hours.

Urgent: swelling, redness and tenderness behind the ear with the ear pushed forward suggests mastoiditis. Infection can also spread into the skull, causing meningitis or brain abscess. Fluid without infection usually clears over weeks. Chronic foul-smelling discharge may be a cholesteatoma, which needs surgery. After ear surgery: no nose blowing, cough and sneeze with the mouth open, keep water out, no flying until the surgeon agrees (Nova Scotia Health, 2024).` });
  S({ k: "36.7 The outer ear", t: "Swimmer's ear, wax and ear drops", split: .62, max: 20, left: [
    { ul: ["**Otitis externa:** pain when the **ear or tragus is moved.** Antibiotic **drops;** keep the ear dry", "**Wax:** soften, then remove. **No cotton swabs**", "**Ear drops:** **warm the bottle** in your hand; affected ear up; stay down a few minutes"] },
    { box: "safety", b: "**No irrigation** if the drum may be perforated, or with ear tubes or past ear surgery." },
    { box: "life", b: "**Diabetes or weak immunity, with severe, lasting ear pain and discharge:** urgent specialist care." }], right: [{ fig: "f15" }], src: "Sources: Rosenfeld et al. (2014); Schwartz et al. (2017).",
    n: `In the picture, the nurse pulls an adult's ear up and back. In a young child, pull down and back. Let the drops run down the wall of the canal without touching the ear, then press the tragus a few times. Cold drops can cause dizziness and nausea.

The older adult with diabetes and severe pain may have necrotizing otitis externa, an infection spreading into the skull base that needs IV antibiotics.

If the eardrum is perforated or has a tube, avoid drops that can harm the inner ear, such as those with an aminoglycoside.

Carbamide peroxide [cerumenolytic] softens wax. Do not use it if the eardrum may be perforated or the ear is painful or draining. Follow the prescriber's order and agency policy for irrigation, and use water at body temperature.

Removing impacted wax can noticeably improve hearing. In an older adult with delirium, it removes one source of sensory deprivation.` });
  d.q("q16", { k: "Rajinder Gill · Case 2, admission", t: "Answers that do not fit the questions", why: [["C", "He has **known hearing loss.** Restore his aids, then assess"], ["Not A", "It labels him before a **reversible barrier** is removed"], ["Not B", "Shouting **distorts** speech. **Rephrase,** do not repeat"], ["Not D", "It **bypasses a capable adult**"]],
    n: `Mr. Gill, 74, is a retired truck driver with acute pyelonephritis, type 2 diabetes and age-related hearing loss. He owns two behind-the-ear hearing aids. He is starting gentamicin [aminoglycoside antibiotic] every 24 hours.

Give students 30 seconds alone, then a show of hands.`,
    na: `Answers that do not match the questions, in a person with known hearing loss, most often reflect misheard words, not confusion. Delirium screening is repeated with hearing support.` });
  S({ k: "36.6 Drugs that harm the ear", t: "Ask about the ears every shift", max: 20, big: true, body: [
    { table: [["Drug", "Harm", "Nursing care"], ["**Gentamicin, tobramycin** [aminoglycoside]", "Usually **permanent** hearing and balance loss; **kidneys**", "**Trough and creatinine before the next dose**"], ["**Furosemide** [loop diuretic]", "Usually temporary; **adds to gentamicin**", "**High IV doses slowly,** at the specified rate"], ["**Cisplatin** [platinum antineoplastic]", "**Permanent** high-pitched loss", "**New tinnitus or hearing change:** report **before the next cycle**"], ["**ASA, high dose** [salicylate]", "Tinnitus, **reversible** loss", "**New tinnitus:** report **before the next dose**"]], w: [4, 4.2, 4.2], less: 0 },
    { box: "safety", h: "Aminoglycoside: hold the next dose and notify for", b: "**Trough above target. Rising creatinine. New tinnitus, hearing loss, unsteadiness, or a bouncing room.**" }], src: "From Table 36.11. Sources: Garraghan & Fallon (2015); Selimoglu (2007).",
    n: `Ask about ringing, fullness, muffled hearing, dizziness, unsteadiness and whether the room bounces when walking. Balance damage may cause no vertigo. An older client who becomes unsteady on gentamicin may be labelled deconditioned.

The trough target is commonly below 1 mg/L for extended-interval dosing; targets vary between hospitals. If ototoxicity occurs, the usual step is to stop the drug and change to one that does not harm the ear. Draw levels at the right time and watch urine output. The Canadian monograph calls for hearing tests at baseline and weekly during longer courses, and advises avoiding IV loop diuretics with gentamicin (Sandoz Canada, 2026). If both are ordered, confirm with the prescriber that this is intended before giving the furosemide. Furosemide: hearing damage is more likely above 4 mg/min with large doses in clients with low blood protein, severe kidney impairment or other ototoxic drugs (Marcan Pharmaceuticals, 2024).

Going Deeper, RN required and PN optional: hair cells take up the drug and do not regenerate. Risk rises with total dose, duration and kidney impairment.

Before this slide, ask chapter question 23 (RN). Then try question 24.` });
  S({ dark: true, k: "Rajinder Gill · day 3, 10:00", t: "“The hallway bounces up and down when I walk”", max: 21, body: [
    { table: [["", "Day 1", "Day 2", "Day 3"], ["**Pre-dose level** (target under 1.0)", "Not yet due", "0.6", "**2.1 mg/L**"], ["**Creatinine** (50 to 110)", "98", "116", "**141 µmol/L**"], ["**Urine output**", "1.1", "0.8", "**0.4 mL/kg/h**"], ["**Temperature**", "38.9", "38.1", "37.6 °C"]], w: [4.2, 2.6, 2.6, 3], less: 0 },
    { p: "He also hears **ringing in both ears.**" },
    { box: "ask", b: "The next gentamicin dose is due now. What do you do? How do you keep him safe?" }],
    n: `Answer (chapter question 20, RN, a bow-tie): this is gentamicin toxicity affecting the inner ears and kidneys. Hold the gentamicin and notify the prescriber of the level, creatinine and symptoms. Stay with him whenever he walks and put falls precautions in place. Keep his hearing aids in. Monitor hearing, tinnitus and balance every shift, and the level, creatinine and urine output.

The rising creatinine on day 2 was an earlier warning: hold and notify, even with the level in target.

His fever is falling, so the infection is responding, but that does not make the next dose safe.

The day 3 urine output is over the past 8 hours.

Then try questions 19 (RN), 21, 22, 25 and 26. Question 26: changes can still appear after the course ends, so he reports any new hearing loss, ringing or unsteadiness.` });
  S({ k: "36.7 Vertigo", t: "Timing and triggers name the cause", max: 20, big: true, body: [
    { table: [["Condition", "How long", "Trigger", "Hearing and other signs"], ["**BPPV**", "**Seconds,** usually under 1 minute", "**Change in head position**", "Normal"], ["**Ménière's disease**", "**20 minutes to 12 hours**", "Spontaneous", "**Comes and goes in one ear;** ringing, fullness"], ["**Vestibular neuritis**", "**Days,** continuous", "Often after a viral illness", "Normal"], ["**Stroke**", "**Continuous**", "Spontaneous", "Usually normal; **neurologic signs**"]], w: [2.8, 3.6, 3.2, 3.6], less: 0 },
    { box: "safety", b: "**Prevent falls:** help with all walking, rise slowly, call bell and urinal in reach." }], src: "From Table 36.12. Sources: Basura et al. (2020); Bhattacharyya et al. (2017).",
    n: `BPPV means benign paroxysmal positional vertigo. Loose crystals move in a semicircular canal. Treatment is a repositioning procedure such as the Epley manoeuvre, not routine suppressant drugs.

Ménière's disease: the hearing loss is low- to mid-frequency. Keep a diary of triggers, such as salty food, caffeine and alcohol. In an attack, sit or lie down and fix the eyes on a point. No driving, ladders or machinery if an attack is coming or medicine causes drowsiness. Betahistine [histamine analogue]: not with active or past peptic ulcer disease or with pheochromocytoma; caution in asthma.

Dimenhydrinate: short-term only; risk of delirium and urinary retention in older adults; not with narrow-angle glaucoma (Sandoz Canada, 2025).

Vestibular neuritis with hearing loss is called labyrinthitis.

Before this slide, ask chapter question 34.` });
  S({ k: "36.7 Inner ear or stroke?", t: "Vertigo with any neurologic sign", max: 21, body: [
    { cards: [{ h: "Look for", c: "accent2", b: ["**Double vision, slurred speech, trouble swallowing**", "**Facial droop, numbness, weakness**", "**Sudden severe headache**", "**Cannot sit or walk, even with support**"] }, { h: "Act", c: "accent3", b: ["**Stroke pathway or rapid response;** time **last known well**", "Check **blood glucose**", "**In bed, nothing by mouth** until swallowing is screened", "**Notify** the most responsible provider immediately"] }], dot: true },
    { box: "key", b: "Risk factors raise suspicion: **atrial fibrillation, hypertension, diabetes**." }], src: "From the Clinical Judgment box in section 36.7.",
    n: `Most acute vertigo comes from the inner ear, but a stroke in the brainstem or cerebellum can look like an inner ear problem at first. Brief vertigo triggered by rolling over, with no other neurologic findings, fits BPPV. Continuous vertigo with any neurologic sign, or severe imbalance out of proportion to the vertigo, is treated as an emergency.

Teach clients with Ménière's disease to go to the emergency department if dizziness comes with double vision, slurred speech, weakness, numbness or a severe headache, if they cannot walk, or if it is different from their usual attacks.

Before this slide, ask chapter question 35 (RN).` });
  S({ k: "36.7 Sudden hearing loss", t: "A blocked ear on waking: is it really wax?", max: 21, body: [
    { cards: [{ h: "What it is", c: "accent2", b: ["Rapid loss, **usually one ear,** over **up to 72 hours**", "Often **mistaken for wax or a cold**", "Weber louder in the **better** ear: points to the **cochlea or nerve,** not wax"] }, { h: "What happens next", c: "accent3", b: ["**Hearing test as soon as possible,** within **14 days**", "Corticosteroid considered **within 2 weeks** of onset"] }], dot: true },
    { box: "safety", b: "**New one-sided hearing loss without an obvious cause: urgent. Report it the same day.**" }], src: "Source: Chandrasekhar et al. (2019).",
    n: `This is sudden sensorineural hearing loss. More than 90% of cases have no identifiable cause. It may become permanent within days, which is why delay matters.

Prednisone [corticosteroid]: monitor blood glucose in diabetes, blood pressure, sleep and mood. Report glucose above the client's target range. Take with food and follow the taper.

Role play: a client says, "It's just wax." Listen for: when it started, one ear or both, ringing or vertigo, a look in the canal, a Weber test, and a same-day report.` });

  d.part("Living with loss");
  S({ k: "36.8 Communication", t: "Remove the barrier before you teach", max: 21, body: [
    { cards: [{ h: "Hard of hearing", c: "accent3", b: ["**Aids in and working. Face them,** at eye level", "**Turn off noise.** Speak clearly; **do not shout**", "Not understood? **Rephrase.** Write numbers down"] }, { h: "Deaf", c: "accent6", b: ["First language may be **ASL, LSQ or an Indigenous sign language**", "**Qualified interpreter,** in person or by video", "**Not family. Not a note pad** in its place"] }], dot: true },
    { box: "canada", b: "**Eldridge v. British Columbia (1997):** failing to provide sign language interpreters where needed in hospital care **violated the Charter**." }], src: "Sources: Accessible Canada Act (2019); Eldridge v. British Columbia (Attorney General) (1997).",
    n: `Offer the interpreter for admission, consent, teaching, changes in condition and discharge. Family may not know medical words, may filter bad news, and put privacy at risk. For a client whose first language is ASL, written English may be a second language.

In 2022, 64.7% of Canadians with a hearing disability reported a communication barrier (Statistics Canada, 2026). Cost is another barrier: 23% needed a hearing aid but did not have one, most often because of cost (Statistics Canada, 2025). Ontario's Assistive Devices Program pays 75%, up to $500 for each side, for people who qualify (Government of Ontario, 2026a).

Use teach-back: ask the client to explain in their own words. "Do you understand?" almost always gets a yes. Document communication needs and devices on the care plan and at handover.

Practise: one student gives discharge advice with a hand over the mouth, then again facing the partner.` });
  S({ k: "36.8 Hearing aids and implants", t: "In the ear, not in a tissue on the tray", split: .62, max: 20, left: [
    { ul: ["**On admission:** list the devices, **label the case**", "**Daily:** clean, battery working. **Whistling?** Reseat it, check for wax, lower the volume", "**Out** for showers and **before MRI;** back **as soon as the client is awake**"] },
    { box: "safety", h: "Cochlear implant", b: "**Tell imaging and the surgical team before any procedure** and share the **implant card.** Some need the magnet removed for MRI. Processor off for bathing." }], right: [{ fig: "f17" }], src: "From section 36.8 of the chapter.",
    n: `The picture shows behind-the-ear and in-the-ear styles with their button batteries.

Remove aids as directed before surgery. If the client is drowsy, confused or unable to insert the aid, insert it for them. A client recovering from surgery or at risk of delirium needs their hearing aids more, not less.

A cochlear implant bypasses damaged hair cells and stimulates the hearing nerve directly. Many implants can be scanned only under specific MRI conditions, and some need the magnet removed or the head bandaged. Keep the processor with the client, charged and labelled. After implant surgery, watch for wound infection, dizziness and facial weakness, and report any facial asymmetry promptly.

Before this slide, ask chapter question 36.` });
  S({ k: "36.8 Low vision, falls and delirium", t: "Confused, or cannot see and hear?", max: 21, body: [
    { cards: [{ h: "Every time you enter", c: "accent3", b: ["**Say your name and role,** and when you leave", "**Say what you will do** before you touch", "**Orient** to the room, bathroom, call bell"] }, { h: "Every day", c: "accent5", b: ["**Meal tray by the clock:** “your coffee is at two o'clock”", "**Move nothing** without telling them", "**Offer your arm;** the client holds above your elbow"] }], dot: true },
    { box: "safety", h: "Before you decide a client is confused", b: "**Hearing aids in and working? Glasses on and clean? Interpreter for a Deaf client?** Then repeat the screen." }], src: "From section 36.8 of the chapter.",
    n: `The client walks half a step behind you. Offer large print with high contrast, audio, Braille or electronic documents. Guide dogs are working animals: do not pet or distract them.

Vision and hearing loss are well-recognized risk factors for delirium and falls in hospitalized older adults. Clean glasses, working hearing aids, good lighting, a night light and a call bell within reach are among the simplest and most effective prevention measures. At night, keep the path clear and the bed in the low position. Check for ear wax too, and screen for delirium.

Untreated hearing and vision loss are also modifiable risk factors for dementia (Livingston et al., 2024), so referrals at discharge have lasting value.` });
  S({ k: "36.8 Scope in practice", t: "How stable, and how predictable?", max: 20, big: true, body: [
    { cards: [{ h: "Well suited to RPN care", c: "accent5", b: ["**Stable chronic glaucoma** on established drops", "**On schedule** after day cataract surgery", "Older adult who needs **hearing aid care**"] }, { h: "RN care, or close RPN and RN collaboration", c: "accent3", b: ["**New eye or ear emergency;** gas in the eye", "**IV acetazolamide or mannitol**", "**Aminoglycoside** with changing levels or kidneys", "**Vertigo,** stroke not ruled out"] }], dot: true },
    { box: "scope", h: "RPN consults for", b: "**Sudden loss of vision or hearing. Painful red eye, halos, abnormal pupil. Flashes, floaters, curtain. Splash or injury** (flush a splash first). **Vertigo with any neurologic sign. New tinnitus, hearing change or unsteadiness on an ototoxic drug. More pain or worse vision after eye surgery. Any change that makes care less predictable.**" }], src: "From the Scope in Practice box. See also College of Nurses of Ontario (2025, 2026).",
    n: `Before taking on any activity, each nurse confirms their authority, their competence and a practice context that supports it. Consultation is not a hand-off: the RPN continues to care for the client while the RN or provider is engaged.

Unregulated care providers: routine hearing aid care for a stable client can be assigned. Before assigning, the nurse confirms that the provider is competent to do it safely for this client, knows when to ask for help, and knows when and to whom to report whistling, a sore ear or an aid that does not work. Assessment, planning and evaluation stay with the nurse.

Then try chapter question 32.` });
  S({ k: "36.8 SBAR", t: "“Communicating well with family”", max: 21, big: true, body: [
    { table: [["", "What the RPN said to the RN team lead"], ["**Situation**", "“Ms. Gagnon in 14 is **Deaf and uses LSQ**.”"], ["**Background**", "“Her **son has been interpreting** since admission, **including her consent**.”"], ["**Assessment**", "“This morning I **could not assess her pain or bowel function** in writing. She's stable, but she has discharge teaching today and I'm worried she **won't understand her wound care or warning signs**.”"], ["**Recommendation**", "“I'd like to book a **video interpreter for this morning** and an **in-person interpreter for discharge teaching,** and **flag her language** on the care plan.”"]], w: [2.8, 9.4], less: 0 }], src: "From the Practice Story in section 36.8.",
    n: `Léa Gagnon, 52, is the day after a laparoscopic cholecystectomy. Her teenage son had been interpreting, and the night note said "communicating well with family."

With the video interpreter, she said her pain was worse when she moved and that she had been nauseated all night but had not wanted her son to know. With an in-person interpreter that afternoon, she did teach-back on her incision care perfectly.

Ask: why might she have shared less with her son interpreting? Which parts of her stay carried the most risk? Listen for consent, pain assessment and discharge teaching.` });
  d.part("Wrap-up");
  d.takeaways(`These points are word for word from the chapter summary.

Closing activity, two minutes: in pairs, each person names one eye or ear finding they will act on the same hour, and says whom they would call.

For next time: Case 1 and Case 2 online, and the practice questions for sections 36.1 to 36.8.`);
  d.closing(["AA Pharma. (2023)", "AA Pharma. (2025)", "Accessible Canada", "Age-Related Eye Disease Study 2", "Ah-kee", "Altomare", "Azari", "Basura", "Bhattacharyya", "Canadian Association of Optometrists. (2023b)", "Canadian Centre for Occ", "Canadian Ophthalmological Society Cataract", "Canadian Ophthalmological Society Glaucoma", "Chandrasekhar", "College of Nurses of Ontario. (2026)", "College of Nurses of Ontario. (2025)", "Crowshoe", "Eldridge", "Feig", "Garraghan", "Gazzard", "Gedde", "Government of Ontario. (2026a)", "Government of Ontario. (2026b)", "Harasymowycz", "Heart and Stroke", "Jin", "Johnson", "Kim", "Lai", "Le Saux", "Livingston", "Mac Grory", "MacIver", "Marcan", "National Eye Institute", "Nova Scotia Health", "Rosenfeld", "Royal Victorian", "Sandoz Canada. (2024)", "Sandoz Canada. (2025)", "Sandoz Canada. (2026)", "Schwartz", "Selimoglu", "Statistics Canada. (2015", "Statistics Canada. (2025)", "Statistics Canada. (2026", "Wojciechowski"]);
};
