from common import ref, about, link

SUMMARY = '''<h2 id="takeaways">Key takeaways</h2>
<ol class="takeaways">
<li><strong>Label after you collect, at the bedside, in front of the client.</strong> Never carry an empty container that has a label, or a full one that does not.</li>
<li><strong>No label means a new specimen.</strong> Do not guess whose it is.</li>
<li><strong>Drawing blood for tests always needs an order or directive.</strong> The venipuncture that nurses may initiate in some settings is only for starting an IV line with saline.</li>
<li><strong>Glucose: wash the finger with soap and water, and dry it.</strong> Use the side of the pad, a new lancet, and no hard squeezing. Clean the meter after every client.</li>
<li><strong>If a result does not fit the client,</strong> look at the client first, and then repeat the test.</li>
<li><strong>No urine dipsticks to look for infection in older adults.</strong> Cloudy or smelly urine is not a reason to test.</li>
<li><strong>Midstream:</strong> skip the start, and catch the middle. Send it or refrigerate it. Over 4 hours in a warm room is too long.</li>
<li><strong>Catheter:</strong> use the port, never the bag. Change a catheter that has been in for more than 14 days first. Take the clamp off.</li>
<li><strong>24-hour urine:</strong> throw away the first, keep everything else, and keep the last.</li>
<li><strong><em>C. difficile</em>:</strong> loose stool only, in a dry sterile container. Precautions start before the result. No test of cure.</li>
<li><strong>Nasopharyngeal swab:</strong> straight back along the floor of the nose until a soft stop, never up and never forced. Never swab the throat of a client who is drooling with noisy breathing.</li>
<li><strong>Wound:</strong> clean it, pick the cleanest living tissue, press, and turn over 1 cm². Not pus, not slough, not eschar.</li>
</ol>
'''

CASE = '''
<p class="case-intro">This case follows one client through a week in an Ontario hospital. Work through the stages in order, and answer each stage's question using only what is known at that point.</p>
<h3 class="stage">Stage 1 · Day 1, 1145, before lunch</h3>
<p>Yusuf Rahmani, 71, has type 2 diabetes and takes insulin. He was admitted this morning with an infected ulcer on his left foot. No antibiotics have been given yet. At 0800 his glucose was 8.1 mmol/L. Gwen Talbot, RPN, checks it before lunch. The meter shows 24.9. He is alert, and says that he feels fine. There is a half-peeled orange on his table, and his fingers are sticky. The order set has a correction dose of insulin for results over 14.</p>
<div class="qslot" data-qids="q1"></div>
<h3 class="stage">Stage 2 · 1330, the wound</h3>
<p>The repeat result is 12.2, and no correction dose is needed. There is an order for a wound swab for culture before the first antibiotic. The ulcer is 2 by 3 cm. Most of the bed is red. There is yellow slough on one edge, a small black patch, and creamy pus on the surface. The redness around it has spread since the morning.</p>
<div class="qslot" data-qids="q2"></div>
<h3 class="stage">Stage 3 · Day 3, 1000, a worried daughter</h3>
<p>Mr. Rahmani is better. His temperature is 36.8 °C. His daughter Leila stops Gwen in the hall. "His urine smells terrible, and it's dark. My aunt died of a kidney infection. Can you dip it, please?" He has no catheter. He has no burning, urgency, frequency or pain. He is thinking clearly. He had only two glasses of water yesterday.</p>
<div class="qslot" data-qids="q3"></div>
<h3 class="stage">Stage 4 · Day 6, 1400, loose stool</h3>
<p>Mr. Rahmani has had four watery stools since midnight, and cramps. He has been on antibiotics for 6 days. He has had no laxatives. He shares a room. A unit directive lets nurses send a test for <em>C. difficile</em>.</p>
<div class="qslot" data-qids="q4"></div>
<h3 class="stage">Stage 5 · 1430, the dirty utility room</h3>
<p>A nursing student collected the stool, and was then called away to help with a fall. At 1430 Gwen finds two stool containers side by side on the counter in the dirty utility room. Neither has a label. The student says, "I'm almost sure that his is the one on the left." Two clients on the unit have had stool collected this afternoon.</p>
<div class="qslot" data-qids="q5"></div>
'''

Q = [
 dict(id="q1", n=1, tag="Core", level="Analyzing", multi=False, skill=["11.1"],
  stem="What should Gwen do first?",
  opts=["Give the correction dose of insulin that the order set allows for this result",
        "Wipe the same finger with gauze, and test the next drop of blood from it",
        "Have him wash and dry his hands, and repeat the test on a clean finger",
        "Phone the prescriber with this result, and ask for more insulin"],
  ans=["c"],
  rat="<strong>C is correct.</strong> The number does not fit the client, and there is fruit on his fingers. In one study, the first drop after handling fruit was off by 10% or more in 88% of people (Hortensius et al., 2011). <strong>A</strong> is incorrect: insulin given for a false high could cause dangerous hypoglycemia. <strong>B</strong> is incorrect: wiping is not washing. Even the second drop was wrong in 11% of people with fruit on their hands. <strong>D</strong> is incorrect: a call is right if 24.9 is real, but the prescriber needs a number that can be trusted. The repeat test takes a minute."),
 dict(id="q2", n=2, tag="Core", level="Applying", multi=False, skill=["11.8"],
  stem="How should the swab be taken?",
  opts=["Clean with saline, then press and turn the swab on clean red tissue",
        "Roll the swab in the creamy pus before the wound has been cleaned",
        "Clean with an antiseptic, then press the swab into the black patch",
        "Clean with saline, then sweep the swab across the whole wound bed"],
  ans=["a"],
  rat="<strong>A is correct.</strong> This is the Levine technique: clean, choose the cleanest part of the wound bed, and press and turn over 1 cm² to bring up fluid (International Wound Infection Institute [IWII], 2022). <strong>B</strong> is incorrect: pus on the surface holds germs that may not be causing the infection. <strong>C</strong> is incorrect: an antiseptic can kill the germs that should grow, and dead tissue is not sampled. <strong>D</strong> is incorrect: a sweep picks up slough and surface germs. The Levine technique was more accurate than other swab methods (Gardner et al., 2006)."),
 dict(id="q3", n=3, tag="Core", level="Evaluating", multi=False, skill=["11.2"],
  stem="What is Gwen's best response?",
  opts=["“I'm sorry about your aunt. I'll dip it now, and we will all know for sure.”",
        "“That must be a worry. A strong smell is common at his age, though.”",
        "“I understand. I'll send a culture, which is more exact than a dipstick.”",
        "“I can see why you ask. First I want to look at him, and at how he drinks.”"],
  ans=["d"],
  rat="<strong>D is correct.</strong> All four answers are kind, but only this one leads to an assessment. He has none of the signs that count, and he is drinking very little, which explains dark, strong urine. Gwen offers fluids, watches him, and tells Leila what she found (Choosing Wisely Canada, n.d.). <strong>A</strong> is incorrect: a dipstick is not reliable for infection in adults over 65, and a positive result could lead to an antibiotic that he does not need. <strong>B</strong> is incorrect: it misses that he is not drinking. <strong>C</strong> is incorrect: smell and colour without symptoms are not reasons for a culture (Choosing Wisely Canada, 2021)."),
 dict(id="q4", n=4, tag="Core", level="Applying", multi=True, skill=["11.6"],
  stem="Which actions are right? Select all that apply.",
  opts=["Start contact precautions now, before the result",
        "Put the stool into a vial that contains transport liquid",
        "Send three specimens from today in separate containers",
        "Collect at least 10 mL of loose stool in a dry, sterile container",
        "Give him a commode that nobody else uses",
        "Plan a repeat test after treatment to prove that he is cured"],
  ans=["a", "d", "e"],
  rat="<strong>A, D and E are correct.</strong> <strong>A:</strong> precautions start when the diarrhea starts (Provincial Infectious Diseases Advisory Committee [PIDAC], 2013b). <strong>D:</strong> the laboratory needs at least 10 mL of unformed stool with nothing added (Public Health Ontario [PHO], 2026a). <strong>E:</strong> he shares a room, and the germ spreads through a shared toilet. <strong>B</strong> is incorrect: transport liquid makes the specimen useless for this test. <strong>C</strong> is incorrect: one specimen is enough. <strong>F</strong> is incorrect: people can test positive for weeks after they are well, so there is no test of cure."),
 dict(id="q5", n=5, tag="Core", level="Evaluating", multi=False, skill=["11.6"],
  stem="What should happen to the two containers?",
  opts=["Label the left one for Mr. Rahmani, and collect a new one for the other client",
        "Discard both, collect new specimens from both clients, and report the event",
        "Send both to the laboratory, with a note that explains what happened",
        "Match each one to its client by comparing it with the charted stools"],
  ans=["b"],
  rat="<strong>B is correct.</strong> Nobody can know whose they are. Loose stool can be collected again, so there is no reason to guess. A mix-up could leave one client untreated, and treat another for nothing. The event is reported so that the unit can learn from it, and the student is supported, not shamed. <strong>A</strong> is incorrect: “almost sure” is how results reach the wrong chart. <strong>C</strong> is incorrect: the laboratory rejects specimens that have no label (PHO, 2026e). <strong>D</strong> is incorrect: colour is not an identifier. The fix is simple: label it beside the client, before answering the next call. In an emergency, take the container with you or discard it."),
 dict(id="p1", n=6, tag="Core", level="Applying", multi=False, skill=["11.7"],
  stem="A nurse has an order for a nasopharyngeal swab. How should the swab be inserted?",
  opts=["Up along the bridge of the nose, until the client's eyes begin to water",
        "Straight back along the floor of the nose, until there is a soft stop",
        "Just inside the nostril, turned in a circle against the front of the nose",
        "Straight back along the floor of the nose, with a firm push past a block"],
  ans=["b"],
  rat="<strong>B is correct.</strong> The swab runs parallel to the palate until it meets resistance (PHO, 2026b). In adults this is about 9 to 10 cm (Callesen et al., 2021). <strong>A</strong> is incorrect: upward causes pain and bleeding, and misses the nasopharynx. Eyes water long before the swab is deep enough. <strong>C</strong> is incorrect: this describes a swab for MRSA screening. <strong>D</strong> is incorrect: the direction is right, but never force it. Take it out, and try the other side."),
 dict(id="n1", n=7, tag="Core", level="Applying", type="order", skill=["11.3"],
  stem="A nurse is teaching a client to collect a midstream urine specimen. Put the client's steps in order, from first to last.",
  opts=["Wash the hands, and open the container",
        "Wipe from front to back, with a new wipe each time",
        "Close the lid, and hand the container to the nurse for a label",
        "Move the container into the stream",
        "Begin to pass urine into the toilet",
        "Take the container away while urine is still flowing"],
  ans=["a", "b", "e", "d", "f", "c"],
  rat="<strong>The order is A, B, E, D, F, C.</strong> Clean hands and an open container come first (<strong>A</strong>), so that nothing has to be opened later. Then the client cleans (<strong>B</strong>), and lets the first part of the urine wash the urethra (<strong>E</strong>). The container goes in (<strong>D</strong>) and comes out (<strong>F</strong>) while urine is flowing, so it holds only the middle part, which has fewer germs from the skin and the urethra (LaRocco et al., 2016). The label goes on in front of the client (<strong>C</strong>)."),
 dict(id="p2", n=8, tag="Core", level="Analyzing", multi=False, skill=["11.5"],
  stem="A 24-hour urine collection began at 0700. At 0500 the next morning, the client says, “I forgot at 3 o'clock, and went in the toilet.” What should the nurse do?",
  opts=["Carry on until 0900, and write the new end time on the label",
        "Estimate the amount from the other voids, and write it on the label",
        "Finish at 0700, and write on the label that one void was missed",
        "Call the laboratory, and expect to start again with a new container"],
  ans=["d"],
  rat="<strong>D is correct.</strong> If any part is missed, the whole collection is usually done again (Alberta Precision Laboratories, 2025; Sinai Health, n.d.). Thank the client for telling you, and look at what would make the next night easier. <strong>A</strong> is incorrect: extra time does not replace lost urine. <strong>B</strong> is incorrect: the test measures what is in the urine, and not only how much there is. <strong>C</strong> is incorrect: an honest note is good, but the result would still be falsely low."),
 dict(id="n2", n=9, tag="Core", level="Applying", type="calc", skill=["11.5"],
  data="<table><thead><tr><th scope=\"col\">Time</th><th scope=\"col\">Urine passed (mL)</th></tr></thead><tbody><tr><th scope=\"row\">Day 1, 0700</th><td>240</td></tr><tr><th scope=\"row\">1015</th><td>310</td></tr><tr><th scope=\"row\">1400</th><td>275</td></tr><tr><th scope=\"row\">1830</th><td>400</td></tr><tr><th scope=\"row\">2300</th><td>350</td></tr><tr><th scope=\"row\">Day 2, 0700</th><td>290</td></tr></tbody></table>",
  stem="A 24-hour urine collection started at 0700 on day 1 and ended at 0700 on day 2. Nothing was lost. How many millilitres should be in the container?",
  ans=["1625"], unit="mL", tol=0,
  rat="<strong>1625 mL.</strong> The urine passed at the start was made before the test began, so the 240 mL goes into the toilet. Everything after that is saved, and this includes the last void at 24 hours: 310 + 275 + 400 + 350 + 290 = <strong>1625 mL</strong> (Alberta Precision Laboratories, 2025; Hawkesbury and District General Hospital, 2021). An answer of 1865 mL keeps the first void, and 1335 mL leaves out the last one."),
 dict(id="p3", n=10, tag="Core", level="Applying", multi=True, skill=["11.4"],
  stem="A client has had a catheter for 6 days, and now has a fever and shaking chills. A urine culture is ordered. Which actions are right? Select all that apply.",
  opts=["Scrub the sampling port with alcohol, and let it dry",
        "Clamp the tubing above the port, close to the client",
        "Draw the urine from the port with a sterile syringe",
        "Take the clamp off after the urine has been drawn",
        "Replace the catheter before taking the specimen",
        "Write “catheter urine” on the label, beside the client"],
  ans=["a", "c", "d", "f"],
  rat="<strong>A, C, D and F are correct.</strong> The port is cleaned, urine is drawn with a sterile syringe, and the clamp comes off again (Geng et al., 2024). The label names the source, because the laboratory reads catheter urine differently. <strong>B</strong> is incorrect: the clamp goes below the port. Above it, no urine can reach the port. <strong>E</strong> is incorrect: at 6 days, the catheter does not need to be changed first. The limit is more than 14 days (Choosing Wisely Canada, n.d.)."),
 dict(id="n3", n=11, tag="RN", level="Creating", type="bowtie", skill=["11.4"],
  data="<p>A resident of 86 has had an indwelling catheter for 23 days. Since this morning she has been confused, which is new, and she has had shaking chills. T 38.9 °C, pulse 114, respirations 26, BP 92/50 (usual 136/78), SpO₂ 94% on room air. The urine is cloudy. Capillary glucose 7.1 mmol/L. No antibiotics have been given.</p>",
  stem="Complete the diagram: choose one condition, two actions to take now, and two things to monitor.",
  groups=[dict(label="Actions to take now", opts=["Get urgent medical help, and say “possible sepsis”", "Dip urine from the bag to confirm the infection", "Ask for orders to replace the catheter and culture the new urine", "Encourage fluids, and reassess her at supper", "Clamp the catheter until enough urine collects"], ans=["a", "c"]),
          dict(label="Condition", opts=["Bacteria in the urine without infection", "Low blood glucose", "Catheter-associated infection, possible sepsis", "Delirium from dehydration alone"], ans=["c"]),
          dict(label="Monitor", opts=["Blood pressure, breathing and alertness", "Colour and smell of the urine", "Urine output every hour", "A second culture after treatment", "Capillary glucose before meals"], ans=["a", "c"])],
  rat="<strong>Condition: catheter-associated infection, possible sepsis.</strong> Any one of fever, shaking chills or new delirium is enough to send a culture in a resident with a catheter, once other causes are ruled out (Choosing Wisely Canada, n.d.). The low blood pressure and fast breathing make it an emergency. Her glucose is normal. <strong>Actions:</strong> call for help now. A catheter in place for more than 14 days is replaced, and the culture comes from the new one before the first antibiotic (Geng et al., 2024). If she is unstable, treatment does not wait for this. A dipstick adds nothing, because almost every long-term catheter has bacteria. Fluids by mouth until supper is far too slow, and a closed clamp holds infected urine in the bladder. <strong>Monitor:</strong> blood pressure, breathing, alertness and urine output show whether her organs are getting enough blood. The look of the urine does not, and no culture is sent to prove a cure."),
 dict(id="p4", n=12, tag="Core", level="Analyzing", multi=False, skill=["11.1"],
  stem="In a long-term care home, a nurse has 12 residents who need a glucose test before supper. Which practice puts residents at the greatest risk?",
  opts=["Using one lancing pen for all of them, with a new lancet for each",
        "Using the same finger as this morning for a resident who asks for it",
        "Using the first drop of blood after the resident's hands are washed",
        "Using one meter for all of them, and wiping it with the approved product"],
  ans=["a"],
  rat="<strong>A is correct.</strong> Lancing pens are for one person only, even when the lancet is changed (PIDAC, 2026). Shared devices have caused outbreaks. Use single-use lancets. <strong>B</strong> is a smaller problem: changing fingers protects the skin, but nobody else is at risk. <strong>C</strong> is supported by evidence (Hortensius et al., 2011). If the home's policy says to wipe away the first drop, follow it. <strong>D</strong> is allowed, if the maker says how to disinfect the meter and it is done after every resident."),
 dict(id="n4", n=13, tag="Core", level="Analyzing", type="matrix", skill=["11.6"],
  stem="Choose the container that a Public Health Ontario laboratory needs for each test.",
  rows=["Worms", "<em>C. difficile</em>", "Pinworm", "<em>Salmonella</em>"],
  cols=["Empty, dry, sterile container", "Vial with transport liquid (Cary-Blair)", "Vial with fixative (SAF)", "Its own separate kit"],
  ans=[2, 0, 3, 1],
  rat="<strong>Worms:</strong> the vial with fixative keeps the parasites in shape, so that they can be seen under a microscope (PHO, 2026d). <strong><em>C. difficile</em>:</strong> an empty, dry, sterile container, because liquid spoils the test (PHO, 2026a). <strong>Pinworm:</strong> it has its own kit, and the stool vial for parasites is not meant to find it (PHO, 2026d). <strong><em>Salmonella</em>:</strong> transport liquid protects the bacteria on the way (PHO, 2026c). Other laboratories use other kits, so check the test directory first."),
 dict(id="n5", n=14, tag="RN", level="Evaluating", multi=False, skill=["11.3", "11.4"],
  stem="An RN in long-term care receives a urine culture report for a resident of 84 who has no catheter: more than 100 million <em>E. coli</em> per litre. An agency nurse sent the urine when it looked cloudy. The resident is eating, walking and talking as usual. What should the RN do?",
  opts=["Assess her for symptoms, and report the findings together with the result",
        "Call the prescriber today, and ask for an antibiotic that the report marks “S”",
        "Send a second midstream specimen, and compare the two results next week",
        "File the report, and tell the family that most people of her age have bacteria"],
  ans=["a"],
  rat="<strong>A is correct.</strong> The report names a germ, and the client decides what it means. If she has no symptoms, this is asymptomatic bacteriuria, and in a long-term care resident it is not treated (Nicolle et al., 2019). The prescriber needs both facts to make that decision. <strong>B</strong> is incorrect: an antibiotic brings risks, and no benefit, without an infection. <strong>C</strong> is incorrect: the second result would not change anything. <strong>D</strong> is incorrect: bacteria are common at her age, but nobody has assessed her, and the prescriber does not know. The RN also speaks with the team about why cloudy urine is not a reason to test."),
 dict(id="n6", n=15, tag="Core", level="Analyzing", multi=False, skill=["11.7"],
  stem="A 4-year-old has an order for a throat swab. She is leaning forward, drooling, and makes a harsh sound when she breathes in. What should the nurse do?",
  opts=["Have her parent hold her firmly, and take the swab as fast as possible",
        "Lay her down, and look in the throat with a penlight before deciding",
        "Keep her upright with her parent, leave the throat alone, and get help",
        "Put a mask on her, and take a nasopharyngeal swab from one side instead"],
  ans=["c"],
  rat="<strong>C is correct.</strong> Drooling, leaning forward and stridor point to epiglottitis. Looking in the throat can close a child's airway completely, so only a specially trained team examines it (Cheng, 2026). Upsetting her can do the same, so she stays in her parent's arms. <strong>A</strong> is incorrect: a struggle and a swab could both block the airway. <strong>B</strong> is incorrect: lying flat makes breathing harder, and the look itself is the danger. <strong>D</strong> is incorrect: any upsetting procedure is a risk, and no specimen matters until the airway is safe."),
 dict(id="n7", n=16, tag="Core", level="Analyzing", multi=True, skill=["11.8"],
  stem="A nurse has five clients with open wounds. For which ones should the nurse ask about a culture? Select all that apply.",
  opts=["A shallow, pink ulcer that is 1 cm smaller than last week",
        "An ulcer with redness that has grown by 3 cm since yesterday, and a temperature of 38.2 °C",
        "A wound with yellow slough and some smell, no new pain, and healing edges",
        "An infected wound that is worse after 4 days of antibiotics",
        "A clean surgical wound in a client who asks for “a swab, just to be safe”"],
  ans=["b", "d"],
  rat="<strong>B and D are correct</strong> (IWII, 2022). <strong>B:</strong> redness that grows, with a fever, means that infection is spreading. <strong>D:</strong> an infection that does not respond may need another antibiotic, and the culture helps to choose it. <strong>A</strong> and <strong>E</strong> are incorrect: every open wound has bacteria, so a swab of a wound that is healing can only lead to treatment that is not needed (Choosing Wisely Canada, 2021). <strong>C</strong> is incorrect: slough or smell alone is not an infection. Clean the wound, and look at it again."),
 dict(id="n8", n=17, tag="Core", level="Applying", type="cloze", skill=["11.1"],
  stem="A client who takes insulin is shaky but awake, and swallows well. The meter reads 3.4 mmol/L. Choose the words that complete the plan.",
  text="Give [[1]] of fast sugar, and test again in [[2]]. If the result is still below [[3]], repeat the treatment.",
  drops=[["15 g", "40 g", "5 g"], ["5 minutes", "1 hour", "15 minutes"], ["3.0 mmol/L", "3.9 mmol/L", "6.0 mmol/L"]],
  ans=[0, 2, 1],
  rat="<strong>15 g, 15 minutes, 3.9 mmol/L.</strong> This is the Diabetes Canada plan for a person who is awake and can swallow (Lega et al., 2023). Five grams is too little to raise the glucose enough, and 40 g is far more than is needed. Testing at 5 minutes is too early to see the effect, and an hour is too long to leave a client with low glucose. A client who is confused but can swallow gets 20 g, and a client who cannot swallow safely gets nothing by mouth."),
 dict(id="p5", n=18, tag="RN", level="Evaluating", multi=False, skill=["11.1"],
  stem="An RN in a community clinic, where there is no directive for blood work, sees a client who looks pale and tired. The RN wants a complete blood count (CBC). A colleague says, “You can start a venipuncture on your own now.” What should the RN conclude?",
  opts=["The colleague is right, as the list covers venipuncture outside hospitals",
        "An RN may draw the blood without an order, although an RPN may not",
        "An order is needed, as that authority covers only starting an IV line",
        "The RN may draw it today, and have the requisition signed at the next visit"],
  ans=["c"],
  rat="<strong>C is correct.</strong> The regulation allows venipuncture to be initiated only to establish a peripheral IV line and keep it open with 0.9% saline, when waiting is likely to harm the person (O. Reg. 275/94, s. 15). The laboratory also needs a requisition from someone who is authorized, and a general class RN is not on that list (O. Reg. 45/22, s. 18). <strong>A</strong> is incorrect: the purpose is missing. <strong>B</strong> is incorrect: the list is the same for RNs and RPNs. <strong>D</strong> is incorrect: the order comes before the procedure. The RN assesses the client, and calls the physician or nurse practitioner today."),
]
PRACTICE_QIDS = ["p1", "n1", "p2", "n2", "p3", "n3", "p4", "n4", "n5", "n6", "n7", "n8", "p5"]

TERMS = list({
 "Additive": "A chemical in a blood tube that stops clotting, speeds clotting or protects what is being measured.",
 "Asymptomatic bacteriuria": "Bacteria in the urine of a person who has no symptoms of infection. It is common in older adults, and is usually not treated.",
 "Biofilm": "A slimy layer in which bacteria live and protect themselves, for example inside a catheter or on a wound.",
 "Capillary blood": "Blood from the smallest vessels, collected by puncturing a finger or an infant's heel.",
 "Culture and sensitivity (C&amp;S)": "A test that grows germs from a specimen, and then shows which drugs work against them.",
 "Eschar": "Black or brown, dry, dead tissue on a wound.",
 "Fecal immunochemical test (FIT)": "A home stool test that looks for blood that is too little to see. Used to screen for colon cancer.",
 "Hematocrit": "The share of the blood that is made up of red blood cells.",
 "Levine technique": "Pressing and turning a swab over 1 cm² of clean, living wound tissue, to bring up fluid from below the surface.",
 "Midstream urine": "Urine caught from the middle of the stream, after the first part has gone into the toilet.",
 "MRSA": "Methicillin-resistant <em>Staphylococcus aureus</em>, a germ that many common antibiotics do not kill.",
 "Nasopharynx": "The space behind the nose, above the soft palate.",
 "Order of draw": "The order in which blood tubes are filled, so that the additive from one tube does not change the results of the next.",
 "Point-of-care test": "A test done beside the client, with a device authorized for that use.",
 "Quality control": "A test with a solution of known value, to show that a meter and its strips are working.",
 "Requisition": "The form, paper or electronic, that asks the laboratory to do a test.",
 "Slough": "Soft, yellow or grey dead tissue on a wound.",
 "Stridor": "A harsh, high sound when breathing in. It means that the upper airway is narrow.",
 "Test of cure": "A test repeated after treatment to prove that an infection is gone. Not done for <em>C. difficile</em>.",
 "Transport medium": "Liquid or gel that keeps germs alive, or keeps them from overgrowing, on the way to the laboratory.",
}.items())

def doi(d): return link("https://doi.org/" + d)
PH = "https://www.publichealthontario.ca/"
def pho(y, t, u, note=""): return f'Public Health Ontario. ({y}). <em>{t}</em>{note}. ' + ("Retrieved December 19, 2026, from " if y == "n.d." else "") + link(PH + u)
def pidac(y, t, u, ed=""): return f'Provincial Infectious Diseases Advisory Committee. ({y}). <em>{t}</em>{ed}. Public Health Ontario. ' + link(u)
REFS = [
 'Alberta Health Services. (2017). <em>Specimen collection for pre-transfusion type and screen or compatibility testing</em>. ' + link("https://www.albertahealthservices.ca/assets/wf/lab/ul/wf-lab-specimen-collection-for-pre-transfusion-type-and-screen-or-compatibility.pdf"),
 'Alberta Precision Laboratories. (2025). <em>Patient collection instructions: 24 hour urine</em> (PX26-01.100). Alberta Health Services. ' + link("https://www.albertahealthservices.ca/assets/wf/lab/if-lab-px-26-01-100-patient-instructions-24-hour-urine.pdf"),
 'Berard, L. D., Siemens, R., &amp; Woo, V. (2018). Monitoring glycemic control. <em>Canadian Journal of Diabetes, 42</em>(Suppl. 1), S47–S53. ' + doi("10.1016/j.jcjd.2017.10.007"),
 'Callesen, R. E., Kiel, C. M., Hovgaard, L. H., Jakobsen, K. K., Papesch, M., von Buchwald, C., &amp; Todsen, T. (2021). Optimal insertion depth for nasal mid-turbinate and nasopharyngeal swabs. <em>Diagnostics, 11</em>(7), Article 1257. ' + doi("10.3390/diagnostics11071257"),
 'Cheng, A. G. (2026). Epiglottitis. In <em>Merck manual professional version</em>. ' + link("https://www.merckmanuals.com/en-ca/professional/ear-nose-and-throat-disorders/oral-and-pharyngeal-disorders/epiglottitis"),
 'Choosing Wisely Canada. (n.d.). <em>Using antibiotics wisely in long-term care</em>. Retrieved December 19, 2026, from ' + link("https://choosingwiselycanada.org/long-term-care/antibiotics/"),
 'Choosing Wisely Canada. (2021). <em>Medical microbiology: Recommendations</em>. ' + link("https://choosingwiselycanada.org/recommendation/medical-microbiology/"),
 ref("rn"), ref("scope"), ref("rpn"), ref("documentation"),
 'Eastern Health. (2023). <em>Laboratory medicine specimen acceptance and rejection criteria</em> (Policy LAB-040). ' + link("https://lab.easternhealth.ca/wp-content/plugins/download-attachments/includes/download.php?id=974"),
 'Exemptions, O. Reg. 107/96. (1996). Under <em>Regulated Health Professions Act, 1991</em>, S.O. 1991, c. 18. ' + link("https://www.ontario.ca/laws/regulation/960107"),
 'Fraser Health. (2021). <em>Blood glucose monitoring: Quick sheet</em>. ' + link("https://www.fraserhealth.ca/-/media/Project/FraserHealth/FraserHealth/Health-Professionals/Student-Practice-Education/Blood-Glucose-Monitoring-Nova-Biomedical-StatStrip-Meter-quick-sheet.pdf"),
 'Gardner, S. E., Frantz, R. A., Saltzman, C. L., Hillis, S. L., Park, H., &amp; Scherubel, M. (2006). Diagnostic validity of three swab techniques for identifying chronic wound infection. <em>Wound Repair and Regeneration, 14</em>(5), 548–557. ' + doi("10.1111/j.1743-6109.2006.00162.x"),
 ref("reg275"),
 'General, O. Reg. 45/22. (2022). Under <em>Laboratory and Specimen Collection Centre Licensing Act</em>, R.S.O. 1990, c. L.1. ' + link("https://www.ontario.ca/laws/regulation/220045"),
 'Geng, V., Lurvink, H., Pearce, I., &amp; Vahr Lauridsen, S. (2024). <em>Indwelling catheterisation in adults: Urethral and suprapubic</em>. European Association of Urology Nurses. ' + link("https://nurses.uroweb.org/guidelines/indwelling-catheterisation-in-adults-urethral-and-suprapubic"),
 'Government of Ontario. (2026). <em>Colon cancer testing and prevention</em>. ' + link("https://www.ontario.ca/page/colon-cancer-testing-and-prevention"),
 'Haalboom, M., Blokhuis-Arkes, M. H. E., Beuk, R. J., Klont, R., Guebitz, G., Heinzle, A., &amp; van der Palen, J. (2018). Wound swab and wound biopsy yield similar culture results. <em>Wound Repair and Regeneration, 26</em>(2), 192–199. ' + doi("10.1111/wrr.12629"),
 'Hawkesbury and District General Hospital. (2021). <em>24 hour urine sample: Home collection instructions for patients</em>. ' + link("https://hgh.ca/wp-content/uploads/2021/10/24-hour-Urine-Sample-Instructions-for-Patients-7-oct-2021.pdf"),
 'Health Canada. (2025). <em>Blood glucose meters</em>. Government of Canada. ' + link("https://www.canada.ca/en/health-canada/services/drugs-health-products/medical-devices/blood-glucose-meters.html"),
 'Henry Schein. (2018). <em>Urispec 900-4994 (urine): Package insert</em>. ' + link("https://henryschein.com/assets/Medical/9004994_IFU.pdf"),
 'Hiebert, N. M., Chen, B. A., &amp; Sowerby, L. J. (2021). Variability in instructions for performance of nasopharyngeal swabs across Canada in the era of COVID-19: What type of swab is actually being performed? <em>Journal of Otolaryngology - Head &amp; Neck Surgery, 50</em>(1), Article 5. ' + doi("10.1186/s40463-020-00490-x"),
 'Hortensius, J., Slingerland, R. J., Kleefstra, N., Logtenberg, S. J. J., Groenier, K. H., Houweling, S. T., &amp; Bilo, H. J. G. (2011). Self-monitoring of blood glucose: The use of the first or the second drop of blood. <em>Diabetes Care, 34</em>(3), 556–560. ' + doi("10.2337/dc10-1694"),
 'Indigenous Services Canada. (2017). <em>Clinical practice guidelines for nurses in primary care: Adult care, chapter 2, ears, nose, throat and mouth</em> (reviewed 2011; section on bacterial pharyngotonsillitis updated December 2017). ' + link("https://www.canada.ca/content/dam/isc-sac/documents/services/fnih/health-care-services/chap-2-ent-orl-eng.pdf"),
 'International Wound Infection Institute. (2022). <em>Wound infection in clinical practice: Principles of best practice</em>. Wounds International. ' + link("https://woundsinternational.com/wp-content/uploads/2023/05/IWII-CD-2022-web.pdf"),
 'LaRocco, M. T., Franek, J., Leibach, E. K., Weissfeld, A. S., Kraft, C. S., Sautter, R. L., Baselski, V., Rodahl, D., Peterson, E. J., &amp; Cornish, N. E. (2016). Effectiveness of preanalytic practices on contamination and diagnostic accuracy of urine cultures: A laboratory medicine best practices systematic review and meta-analysis. <em>Clinical Microbiology Reviews, 29</em>(1), 105–147. ' + doi("10.1128/CMR.00030-15"),
 'Lega, I. C., Yale, J.-F., Chadha, A., Paty, B., Roscoe, R., Snider, M., Steier, J., Bajaj, H. S., Barnes, T., Gilbert, J., Honshorst, K., Kim, J., Lewis, J., MacDonald, B., MacKay, D., Mansell, K., Senior, P., Rabi, D., &amp; Sherifali, D. (2023). Hypoglycemia in adults. <em>Canadian Journal of Diabetes, 47</em>(7), 548–559. ' + doi("10.1016/j.jcjd.2023.08.003"),
 'Leung, F., Arnoldo, S. K., Beriault, D. R., Brinc, D., &amp; Yip, P. (2022). <em>Biochemistry and haematology critical values policies across the GTA</em>. LMP Quality Council, University of Toronto. ' + link("https://lmp.utoronto.ca/db-resource/biochemistry-and-haematology-critical-values-policies-across-gta"),
 'Llor, C., Moragas, A., Aguilar-Sánchez, M., García-Sangenís, A., Monfà, R., &amp; Morros, R. (2023). Best methods for urine sample collection for diagnostic accuracy in women with urinary tract infection symptoms: A systematic review. <em>Family Practice, 40</em>(1), 176–182. ' + doi("10.1093/fampra/cmac058"),
 'Malcolm, J., Halperin, I., Miller, D. B., Moore, S., Nerenberg, K. A., Woo, V., &amp; Yu, C. H. (2018). In-hospital management of diabetes. <em>Canadian Journal of Diabetes, 42</em>(Suppl. 1), S115–S123. ' + doi("10.1016/j.jcjd.2017.10.014"),
 'Mehta, V. (2025). How to swab a throat for testing. In <em>Merck manual professional version</em>. ' + link("https://www.merckmanuals.com/en-ca/professional/ear-nose-and-throat-disorders/how-to-do-throat-procedures/how-to-swab-a-throat-for-testing"),
 'MyHealth.Alberta.ca. (2026, July 23). <em>Checking your blood glucose (sugar) level while you\'re in the hospital</em>. ' + link("https://myhealth.alberta.ca/alberta/Pages/blood-glucose-hospital.aspx"),
 'Nicolle, L. E., Gupta, K., Bradley, S. F., Colgan, R., DeMuri, G. P., Drekonja, D., Eckert, L. O., Geerlings, S. E., Köves, B., Hooton, T. M., Juthani-Mehta, M., Knight, S. L., Saint, S., Schaeffer, A. J., Trautner, B., Wullt, B., &amp; Siemieniuk, R. (2019). Clinical practice guideline for the management of asymptomatic bacteriuria: 2019 update by the Infectious Diseases Society of America. <em>Clinical Infectious Diseases, 68</em>(10), e83–e110. ' + doi("10.1093/cid/ciy1121"),
 pidac("2013a", "Annex A: Screening, testing and surveillance for antibiotic-resistant organisms (AROs) in all health care settings", PH + "-/media/documents/A/2013/aros-screening-testing-surveillance.pdf"),
 pidac("2013b", "Annex C: Testing, surveillance and management of</em> Clostridium difficile <em>in all health care settings", PH + "-/media/documents/C/2013/cdiff-testing-surveillance-management.pdf"),
 pidac("2025a", "Best practices for the prevention of acute respiratory infection transmission in all health care settings", PH + "-/media/Documents/A/24/acute-respiratory-infection-transmission.pdf", " (2nd rev.)"),
 pidac("2025b", "Routine practices and additional precautions in all health care settings", PH + "-/media/Documents/B/2012/bp-rpap-healthcare-settings.pdf", " (3rd ed., revised June 2025)"),
 pidac("2026", "Infection prevention and control for clinical office practice", PH + "-/media/documents/B/2013/bp-clinical-office-practice.pdf", " (2nd rev.; content current to June 2013)"),
 pho("2025a, June 19", "Large swab throat collection for viral PCR", "en/Laboratory-Services/Kit-Test-Ordering-Instructions/Large-Swab-Throat-Viral-PCR"),
 pho("2025b, June 19", "Nasopharyngeal collection for viral PCR", "en/Laboratory-Services/Kit-Test-Ordering-Instructions/Nasopharyngeal-Viral-PCR"),
 pho("2026a, December 18", "</em>Clostridioides difficile<em>: Antigen, PCR, susceptibility, and typing", "en/Laboratory-Services/Test-Information-Index/Clostridium-difficile"),
 pho("2026b", "Collection instructions: Nasopharyngeal kit", "-/media/documents/lab/respiratory-nasopharyngeal-collection-instructions.pdf"),
 pho("2026c", "Enteric bacteriology / protozoa PCR", "en/Laboratory-Services/Kit-Test-Ordering-Instructions/Faeces-Enteric-Bacteriology-Kit"),
 pho("2026d", "Enteric parasite microscopy", "fr/Laboratory-Services/Kit-Test-Ordering-Instructions/Parasitology-Kit"),
 pho("2026e", "Specimen acceptance and submission requirements", "en/Laboratory-Services/Specimen-Acceptance-Criteria"),
 'Sagkal Midilli, T., Ergın, E., Baysal, E., &amp; Arı, Z. (2019). Comparison of glucose values of blood samples taken in three different ways. <em>Clinical Nursing Research, 28</em>(4), 436–455. ' + doi("10.1177/1054773817719379"),
 'Simundic, A.-M., Bölenius, K., Cadamuro, J., Church, S., Cornes, M. P., van Dongen-Lases, E. C., Eker, P., Erdeljanovic, T., Grankvist, K., Guimaraes, J. T., Hoke, R., Ibarz, M., Ivanov, H., Kovalevskaya, S., Kristensen, G. B. B., Lima-Oliveira, G., Lippi, G., von Meyer, A., Nybo, M., . . . Vermeersch, P. (2018). Joint EFLM-COLABIOCLI recommendation for venous blood sampling. <em>Clinical Chemistry and Laboratory Medicine, 56</em>(12), 2015–2038. ' + doi("10.1515/cclm-2018-0602"),
 'Sinai Health. (n.d.). <em>24 hour urine collection instructions</em>. Retrieved December 19, 2026, from ' + link("https://sinaihealth.ca/media/21181/download"),
 'Sullivan, C. B., Schwalje, A. T., Jensen, M., Li, L., Dlouhy, B. J., Greenlee, J. D., &amp; Walsh, J. E. (2020). Cerebrospinal fluid leak after nasal swab testing for coronavirus disease 2019. <em>JAMA Otolaryngology–Head &amp; Neck Surgery, 146</em>(12), 1179–1181. ' + doi("10.1001/jamaoto.2020.3579"),
 'Varey, A., Tinegate, H., Robertson, J., Watson, D., &amp; Iqbal, A. (2013). Factors predisposing to wrong blood in tube incidents: A year\'s experience in the North East of England. <em>Transfusion Medicine, 23</em>(5), 321–325. ' + doi("10.1111/tme.12050"),
 'World Health Organization. (n.d.). <em>Practical guidance on capillary sampling (finger and heel-prick)</em>. Retrieved December 19, 2026, from ' + link("https://cdn.who.int/media/docs/default-source/integrated-health-services-(ihs)/injection-safety/job-aids/5card_capillary_web.pdf"),
]

ABOUT = about(11, "Specimen collection and point-of-care testing", 11)
