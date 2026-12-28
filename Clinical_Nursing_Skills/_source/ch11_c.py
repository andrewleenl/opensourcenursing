from lib import steps, box, table, doc, sbar, skill_open

STD = "Standard nursing practice"
EH = "Eastern Health (2023)"
LAR = "LaRocco et al. (2016)"
CWL = "Choosing Wisely Canada (n.d.)"
PHOS = "PHO (2026e)"
EAUN = "Geng et al. (2024)"
PIP = "PIDAC (2025b)"
APL = "Alberta Precision Laboratories (2025)"
SIN = "Sinai Health (n.d.)"
HGH = "Hawkesbury and District General Hospital (2021)"

MIDSTREAM = skill_open('''<p>Urine in the bladder is usually close to free of germs. The skin and the end of the urethra are not. A <strong>midstream</strong> specimen lets the first part of the urine wash the urethra, and then catches the middle part. The laboratory grows what is in it (a <strong>culture</strong>; see <a href="#fig-urine_culture">{{ref:urine_culture}}</a>), and tests which antibiotics work (<strong>sensitivity</strong>). The order often says "C&amp;S".</p>
<p>The quality of this specimen depends on the client, who does most of it. So this is mainly a teaching skill.</p>{{fig:cup}}''',
 "midstream urine", '''<p>This is not a controlled act. RNs and RPNs collect urine, and teach clients to collect their own. Care providers who have been taught may help. The <strong>test</strong> still needs an order or a directive. If your unit has a directive that lets nurses send a culture, it will list the symptoms that the client must have. Follow that list.</p>''',
 ["Sterile, leak-proof container with a lid", "Cleansing wipes from the kit, or soap, water and a clean cloth", "Gloves, if you are helping", "Label and requisition", "Biohazard bag", "Bedpan, commode or urinal, clean, for a client who cannot use the toilet", "A written or picture guide in the client's language"]) + '''
<h2 id="{ID}-should">Should this be sent?</h2>
<p>Send a culture because of symptoms, not because of how the urine looks or smells. For a long-term care resident without a catheter, the minimum is <strong>new burning or pain when passing urine</strong>, or <strong>two or more</strong> of these (Choosing Wisely Canada, n.d.):</p>
<ul>
<li>fever</li>
<li>new or worse urgency or frequency</li>
<li>new incontinence</li>
<li>pain above the pubic bone</li>
<li>pain in the side</li>
<li>blood that can be seen.</li>
</ul>
<p>Pregnant clients, and clients about to have certain urinary tract procedures, are tested even without symptoms (Choosing Wisely Canada, 2021).</p>
<p><strong>First-void urine is a different specimen.</strong> The urine test for chlamydia and gonorrhea needs the <strong>first</strong> part of the stream, with no cleaning of the labia, at least 1 hour after the client last passed urine. Catch the first 10 to 50 mL in a sterile container, and follow the kit (PHO, 2026f).</p>
<h2 id="{ID}-clean">Does cleaning first make a difference?</h2>
<p>Less than tradition says. In women, studies show about the same contamination with or without cleaning first (LaRocco et al., 2016; Llor et al., 2023). The review by LaRocco and colleagues still recommends midstream collection <strong>with</strong> cleaning for women, men and children, because the evidence is not strong enough to support leaving it out. So teach it. If an adult cannot manage the wipes, a good midstream specimen is still worth sending. In children, the review advises against skipping the cleaning. What clearly matters is <strong>midstream, not the first part</strong>, and <strong>getting it cold</strong>.</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 11.10 Collecting a midstream urine specimen (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (True, "<strong>Check the reason for the culture:</strong> symptoms, pregnancy, or a planned urinary procedure. Ask whether an antibiotic has been started. If it has, tell the prescriber, and write the drug and the time of the first dose on the requisition.", "In most other clients, germs in the urine without symptoms are left alone. One dose of antibiotic can stop the growth.", CWL + "; Choosing Wisely Canada (2021); " + STD),
  (False, "Explain the whole process before they go into the bathroom. Use a picture if your agency has one. Ask them to tell you the steps in their own words.", "You cannot coach through a closed door.", STD),
  (False, "The client washes their hands, and opens the container without touching the inside. The lid goes down with its inside facing up.", "Germs from the fingers or the counter will grow too.", STD),
  (False, "<strong>Clean.</strong> With a vulva: hold the labia apart, and wipe front to back, with a new wipe each time. With a penis: pull back the foreskin, if there is one, and wipe the tip.", "Recommended, although the evidence in women shows little difference. See above.", LAR),
  (False, "<strong>Start passing urine into the toilet.</strong> Do not collect the first part. Keep the labia apart, or the foreskin back, until the container has been taken away.", "The first part carries germs from the urethra. In men this made a large difference.", LAR + "; " + STD),
  (False, "<strong>Without stopping, move the container into the stream.</strong> Fill it about half, and take it away while urine is still flowing. Finish in the toilet.", "The middle part comes closest to what is in the bladder.", LAR),
  (True, "<strong>Bring the foreskin forward again,</strong> if there is one. If you did the cleaning, check this yourself.", "A foreskin left back can swell and become trapped. This is an emergency (Section 4.2).", EAUN),
  (False, "The lid goes on tightly (<a href=\"#fig-cup\">{{ref:cup}}</a>). Then ask the client to wash their hands, or help them to.", "The laboratory may reject a container that leaks. Hands that have held the cup and wiped the skin go on to touch the door and the call bell.", PHOS + "; " + STD),
  (False, "Put on gloves to take the container. Wipe the outside.", "The outside is often wet.", PIP),
  (True, "<strong>Label the container now, in front of the client:</strong> full name, second identifier, date, time, and \"midstream urine\".", "A specimen without a name, or with the wrong one, can put a result in the wrong chart. The laboratory also reads midstream and catheter urine differently.", EH + "; " + PHOS),
  (True, "<strong>Send it right away, or put it in the specimen fridge.</strong> It must not sit at room temperature for more than 4 hours. Use a preservative tube if your laboratory supplies one.", "Bacteria multiply in warm urine, and a few from the skin begin to look like an infection. Cold or preservative holds it for up to 24 hours. These limits come from a few fair-quality studies, so your laboratory's limit comes first.", LAR),
  (False, "Complete your after-care routine (Section 1.1). Chart the symptoms, the method, the time and how the urine looked.", "Without the symptoms, nobody can judge the result.", "CNO ({y:documentation})"),
 ]) + '''<p class="small">CNO = College of Nurses of Ontario; PHO = Public Health Ontario; PIDAC = Provincial Infectious Diseases Advisory Committee.</p>
''' + '''
{{fig:urine_culture}}
<h2 id="{ID}-cannot">When the client cannot do it alone</h2>
<ul>
<li><strong>In bed:</strong> sit the client up on a clean bedpan, or use a clean urinal, and catch the middle of the stream in the sterile container. Do not pour from a bedpan, a urinal or a collection "hat" into the container for a culture (Choosing Wisely Canada, n.d.).</li>
<li><strong>Cannot hold or aim:</strong> offer to hold the container, with consent and gloves.</li>
<li><strong>Incontinent, or cannot follow directions:</strong> if a culture is truly needed, the prescriber may order an in-and-out catheter (Section 9.4). Do not squeeze out a pad or take urine from an external catheter bag.</li>
<li><strong>Having a period:</strong> put in a tampon or cover the opening with clean gauze, if the client wishes. Write "menstruating" on the requisition.</li></ul>
''' + box("teach", "Say it in four lines", '''<p>"Wash your hands, and open the cup without touching the inside."<br>"Wipe once with each wipe, front to back."<br>"Keep the skin held apart. Start to pee in the toilet. Then move the cup in, and take it out before you finish."<br>"Lid on tight, hand it to me, and wash your hands. I will put your name on it here with you."</p>
<p>Offer a picture sheet, and use an interpreter if needed. Some clients have faced violence, or have pain or shame about this area. Ask, "Would you like to do this on your own, or would you like help?"</p>''') + box("life", "urine specimens at every age", '''<ul>
<li><strong>Infants and toddlers:</strong> a <strong>clean-catch</strong> specimen, caught in the air when the baby passes urine, is better than a bag. Do not use a stick-on bag for a culture to diagnose infection, because skin germs give false positives (Choosing Wisely Canada, 2021). A bag is acceptable for tests that are not cultures. If a culture is urgent, the prescriber may order a catheter specimen.</li>
<li><strong>Children:</strong> let the parent help. Sitting backward on the toilet spreads the knees and helps to keep the labia apart.</li>
<li><strong>Pregnancy:</strong> a culture is sent even without symptoms, because untreated bacteria can lead to a kidney infection.</li>
<li><strong>Older adults:</strong> check for symptoms first. Help with balance. Many falls happen in the bathroom.</li>
<li><strong>Trans and gender-diverse clients:</strong> ask what words they use, and adapt the steps to the body that they have.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> fever with shaking chills, pain in the side, vomiting, low blood pressure or new confusion. A kidney infection or sepsis may be starting. Do not wait for the culture.</li>
<li><strong>The same shift:</strong> blood that can be seen, or no urine for 6 to 8 hours (Section 9.3).</li>
<li><strong>When the result comes:</strong> reassess the symptoms before you call. A positive culture in a client with no symptoms is usually not treated.</li></ul>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1015 C/o burning and frequency since last night. T 37.4 °C, no flank pain. Midstream urine for C&S collected by client after teaching; steps repeated back correctly. 60 mL cloudy yellow. Labelled at bedside, in specimen fridge 1022, to lab with 1100 pick-up. No antibiotics taken. ——— D. Whitecloud, PN student, Practical Nursing Program")

CATHURINE = skill_open('''<p>A client with an indwelling catheter cannot give a midstream specimen. The right place to take urine is the <strong>sampling port</strong> on the drainage tubing (<a href="#fig-port">{{ref:port}}</a>). It gives fresh urine, and the system stays closed.</p>
<p>The wrong place is the drainage bag. Urine in the bag may be hours old, and bacteria have been growing in it all that time.</p>''',
 "urine from a catheter port", '''<p>Taking urine from the port is not a controlled act, because nothing is put into the body. RNs and RPNs both do it. The <strong>test</strong> needs an order or a directive.</p>
<p><strong>Changing</strong> a catheter is a controlled act (Sections 9.5 and 9.6). If the catheter has been in for more than 14 days and a culture is needed, the nurse asks for an order to change it first. Never put in a catheter only to get a specimen from a client who can pass urine.</p>''',
 ["Sterile syringe, 10 mL or the size that your laboratory needs, with a needle-free tip that fits the port", "Alcohol swabs, at least two", "Sterile container with a lid, or the laboratory's transport tube", "Clean gloves", "Clamp, or the clamp on the tubing", "Label, requisition and biohazard bag"]) + '''
{{fig:port}}
<h2 id="{ID}-should">First: is this specimen needed?</h2>
<p>Almost everyone who has had a catheter for a long time has bacteria in their urine. That is expected, and it is not an infection. Do not test because the urine is cloudy or smells, or because the catheter is being changed.</p>
<p>In a resident with a catheter, <strong>one</strong> of these, once other causes have been ruled out, is enough to send a culture: fever, pain in the side, shaking chills, or new delirium (Choosing Wisely Canada, n.d.). This differs from clients without a catheter, for whom confusion alone does not count.</p>
''' + box("safety", "More than 14 days? Change the catheter first", '''<p>Germs coat the inside of a catheter in a slimy layer called <strong>biofilm</strong>. After about 2 weeks, urine drawn through an old catheter tells you what lives on the plastic, not what is in the bladder. If the catheter has been in for <strong>more than 14 days</strong>, ask for an order to replace it, and take the specimen from the new one, before the first antibiotic (Choosing Wisely Canada, n.d.; Geng et al., 2024). If the client is very unwell, do not let this delay treatment. Ask the prescriber which comes first.</p>''') + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 11.11 Taking urine from a catheter sampling port (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "Check the reason, <strong>and how long the catheter has been in.</strong>", "Over 14 days, the specimen should come from a new catheter.", CWL + "; " + EAUN),
  (False, "Clean your hands and put on clean gloves.", "The outside of the tubing carries germs.", PIP),
  (False, "Look at the tubing. If there is no urine near the port, clamp the tubing a few centimetres <strong>below</strong> the port. Set a timer, and look again in a few minutes. If you leave, take off your gloves and clean your hands. Use new gloves when you return.", "Urine collects above the clamp. Never clamp for long, or after bladder surgery without an order.", EAUN + "; " + PIP + "; " + STD),
  (True, "<strong>Scrub the port with an alcohol swab, and let it dry.</strong>", "Germs on the port end up in the specimen, and can travel to the bladder.", EAUN),
  (True, "Attach the sterile syringe to the <strong>sampling port</strong>, and draw back slowly. <strong>Never disconnect the catheter from the tubing. Never take urine from the bag.</strong>", "Opening the system lets germs in. Urine in the bag is old.", EAUN + "; " + CWL),
  (False, "Remove the syringe. Empty it into the sterile container without touching the rim. Close the lid.", "Keeps other germs out.", EAUN),
  (False, "Scrub the port again, and let it dry.", "Urine left on the port feeds bacteria.", EAUN),
  (True, "<strong>Take the clamp off. Watch urine flow into the bag.</strong>", "A forgotten clamp fills the bladder. This causes pain and back-flow to the kidneys, and autonomic dysreflexia in some clients with a spinal cord injury.", EAUN + "; " + STD),
  (True, "<strong>Label it now, in front of the client.</strong> Write \"catheter urine\", and the date the catheter was put in.", "A mix-up can treat the wrong client. The laboratory also sets different limits for catheter urine.", EH + "; " + PHOS),
  (False, "Send it right away, or refrigerate it. Discard the syringe. Remove gloves and clean your hands.", "Urine at room temperature for over 4 hours is not reliable.", LAR),
  (False, "Complete your after-care routine (Section 1.1). Chart it, and add the volume to the output record.", "Keeps fluid balance correct.", "CNO ({y:documentation})"),
 ]) + '''<p class="small">CNO = College of Nurses of Ontario; PHO = Public Health Ontario; PIDAC = Provincial Infectious Diseases Advisory Committee.</p>
''' + '''
<p><strong>Large volumes.</strong> Some tests need more urine than a syringe can hold, but are not cultures. For those, urine can be taken from the drainage bag with clean technique, if the laboratory agrees (Geng et al., 2024). For a 24-hour collection, see Section 11.5.</p>
''' + box("judge", "No urine above the clamp", '''<p>Do not just clamp for longer. Look for the reason. Is the tubing kinked, or is the client lying on it? Is the catheter blocked? Is the bladder full? Use the bladder scanner (Section 9.3). Has the client had very little to drink, or is the blood pressure low? Output under about 0.5 mL/kg an hour needs a call, whatever the specimen was for (Section 8.3).</p>''') + box("life", "catheter specimens at every age", '''<ul>
<li><strong>Infants and children:</strong> use a small syringe, and draw slowly. Take only what the laboratory needs. Small catheters clog, and small bladders empty quickly.</li>
<li><strong>Older adults:</strong> new delirium in a client <em>with</em> a catheter can be a sign of infection. Look for other causes at the same time.</li>
<li><strong>Spinal cord injury:</strong> at T6 or above, a full bladder can cause a dangerous rise in blood pressure. Clamp only briefly, stay with the client, and stop at the first sign of a headache, sweating or flushing (Section 10.4).</li>
<li><strong>Suprapubic catheter:</strong> the same steps and the same port.</li>
<li><strong>Ileal conduit (urostomy):</strong> never take a specimen for culture from the pouch. A catheter specimen from the stoma needs an order and added training.</li></ul>''') + box("rn", "When the culture result comes back", '''<p>A culture report names a germ. It does not say that the client is sick. The RN reads it beside the client, and leads the next step.</p>
<ol>
<li><strong>Go back to the reason.</strong> What were the symptoms when the urine was sent? How was it collected, and how long did it wait? A positive result in a client who never had symptoms is usually bacteria that live there, and not an infection. In most people, treating it brings no benefit, and it can cause <em>C. difficile</em> and resistance (Nicolle et al., 2019).</li>
<li><strong>Match the drug to the germ.</strong> "S" means that the drug should work, and "R" means that the germ resists it. If the client is taking a drug marked "R", call the prescriber the same day. Do not wait for rounds.</li>
<li><strong>Look again within 3 days of the first dose.</strong> Is the client better? Does the drug need to change? If the urine was collected before the antibiotic and nothing grew, ask about stopping it. If the client is not better, ask what else this could be (Choosing Wisely Canada, n.d.).</li>
<li><strong>Do not send another culture to prove a cure</strong> in a client who has improved (Choosing Wisely Canada, n.d.).</li></ol>
<p><strong>Example.</strong> A man of 79 with a catheter started ciprofloxacin on Monday for fever and shaking chills. On Wednesday the report says <em>E. coli</em>, ciprofloxacin "R". His temperature is still 38.4 °C, and he is sleepier than yesterday. This is not a result to file. The RN takes a full set of vital signs, screens for sepsis (Section 19.1), and calls now with three facts: the germ, the "R", and how he looks.</p>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> fever, shaking chills, pain in the side, new delirium or low blood pressure.</li>
<li><strong>The same shift:</strong> a catheter that will not drain, blood clots, or a port that leaks. A system that has come apart is replaced (Section 9.7).</li>
<li><strong>Every time:</strong> ask whether the client still needs the catheter.</li></ul>
''' + sbar("\"This is Gwen Talbot, RPN on 5 East, about Ottoline Baird, date of birth June 30, 1941. She has a fever and shaking chills, and she has a urinary catheter.\"",
 "\"The catheter went in 19 days ago, for urinary retention. She is not on antibiotics.\"",
 "\"Temperature 38.7, pulse 108, blood pressure 118 over 64, breathing 22. Her right side is tender. Her lungs are clear. I am worried about an infection from the catheter.\"",
 "\"Please see her now. May I have an order to change the catheter, and to send urine from the new one before the first antibiotic? Do you want blood cultures as well?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1430 New 14 Fr catheter inserted as ordered (see procedure note); previous catheter in place 19 days. 1440 Port cleaned with alcohol, 10 mL clear amber urine drawn with sterile syringe for C&S, for fever and shaking chills. System kept closed, tubing not clamped. Labelled at bedside \"catheter urine, catheter inserted 2026-11-09\". Sent to lab 1445. First antibiotic dose given 1500. ——— G. Talbot, RPN")

DAY24 = skill_open('''<p>The kidneys let out different amounts of protein, hormones and salts at different times of day. One sample shows one moment. Collecting all of the urine for 24 hours shows the true total. This helps with questions about kidney function, protein loss, stone disease and some tumours that make hormones.</p>
<p>One missed void can make the whole test wrong. The result will look normal, and nobody will know.</p>''',
 "24-hour urine", '''<p>This is not a controlled act. It needs an order, because the laboratory needs a requisition. RNs and RPNs plan it, teach it and check it. Everyone who may help the client to the toilet, on every shift, has to know about it. So do the family, the porter and the physiotherapist.</p>''',
 ["Container from the laboratory, the right one for this test. It may already hold a preservative", "A clean pan (\"hat\"), urinal or jug to pass urine into", "Gloves, and eye protection if you pour", "A basin of ice, or a place in a specimen fridge (never a food or medication fridge)", "Signs for the door, the bathroom and over the bed", "Label and requisition, with height and weight if the test needs them"]) + '''
{{tab:day}}
<h2 id="{ID}-before">Before you start</h2>
{{fig:jug24}}
<ul>
<li><strong>Call the laboratory or read the test directory.</strong> Ask about the container (<a href="#fig-jug24">{{ref:jug24}}</a>), the preservative, cold or not, light or not, and any food or drug limits.</li>
<li><strong>Preservative.</strong> Some containers hold a liquid, powder or pouch that can burn skin and eyes. Leave it in. Warn the client. If it splashes, rinse with water for 15 minutes and get help (Alberta Precision Laboratories, 2025).</li>
<li><strong>Food and drugs.</strong> Most tests have no limits. Some hormone tests do. One Toronto laboratory asks clients to avoid caffeine, nicotine and alcohol for 24 hours before a metanephrine test, and some foods for 4 days before a 5-HIAA test (Sinai Health, n.d.). Never stop a medication without the prescriber's order.</li>
<li><strong>Timing.</strong> Wait until a menstrual period has finished. Wait at least 2 days after an X-ray dye injection or a nuclear medicine scan (Sinai Health, n.d.). If creatinine clearance is being measured, a blood sample is needed within 48 hours of the start or the end (Alberta Precision Laboratories, 2025).</li></ul>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 11.13 Collecting a 24-hour urine (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "<strong>Check the container, the preservative and the instructions for this exact test.</strong>", "The wrong container or preservative ruins 24 hours of work.", APL + "; " + SIN),
  (False, "Teach the client and family. Put up signs. Tell the whole team at handover, every shift.", "Most collections fail because somebody who did not know flushed one.", STD),
  (False, "<strong>At the start time, the client empties their bladder. Throw this urine away.</strong> Label the container now, in front of the client: full name, second identifier, start date and exact time. Label any extra container the same way before you use it.", "This urine was made before the test began. A shared fridge may hold more than one container.", HGH + "; " + SIN + "; " + STD),
  (False, "<strong>Save every drop after that, day and night.</strong> Ask the client to pass urine before a bowel movement, and to keep paper and stool out.", "A missed void gives a false low result.", HGH + "; " + APL + "; " + STD),
  (True, "Pass urine into the pan or urinal, and then pour it into the container. <strong>Wear gloves and eye protection. Do not pass urine straight into the container,</strong> unless the laboratory says to.", "The preservative may be an acid. It can splash, and burn skin and eyes.", HGH + "; " + APL),
  (False, "Close the lid, and swirl gently to mix. Keep the container upright and cold, in the specimen fridge or on ice, unless the laboratory says otherwise.", "Warmth can break down what is being measured.", APL + "; " + SIN),
  (False, "Encourage usual fluids. Do not push extra.", "Extra water only dilutes the sample. Some containers will overflow.", SIN),
  (False, "<strong>If any urine is lost, stop and call the laboratory.</strong> In most cases, start again with a new container.", "A part collection still gives a number, and the number is wrong.", APL + "; " + SIN),
  (False, "<strong>Exactly 24 hours after the start, ask the client to empty their bladder. Save this urine.</strong> Write the end date and time.", "It was made inside the 24 hours. If it is a little early or late, the laboratory can correct for it, but only if the true time is written down.", HGH + "; " + SIN),
  (False, "<strong>Check every label with the client:</strong> name, second identifier, and the start and end dates and times. Number the containers if there is more than one. Add height and weight if asked.", "The laboratory calculates the result from the times, and from all of the containers. Nobody can see later that a time or a name is wrong.", SIN + "; " + APL),
  (False, "Send it right away, all containers together, kept cold.", "The test still depends on fresh urine.", HGH),
  (False, "Take down the signs. Complete your after-care routine (Section 1.1). Chart the times and total volume, and add it to the intake and output record.", "Closes the loop for the next shift.", "CNO ({y:documentation})"),
 ]) + '''<p class="small">CNO = College of Nurses of Ontario.</p>
''' + box("teach", "The trick that helps people remember", '''<p>"The first one at 7 goes <strong>down the toilet</strong>. Everything after that goes <strong>in the jug</strong>. At 7 tomorrow, go one more time, even if you don't feel like it, and that one goes <strong>in the jug</strong>. If you miss one, don't worry and don't hide it. Tell us, and we will start again."</p>
<p>At home, suggest starting on a day when they will not be out. A bag over the tap or a note on the toilet lid is a good reminder at 3 a.m.</p>''') + box("life", "24-hour collections at every age", '''<ul>
<li><strong>Infants and children:</strong> hard to do well. A single "spot" sample, compared with creatinine, is often used in place of it. Ask the prescriber.</li>
<li><strong>Pregnancy:</strong> used at times to measure protein. Do not let it delay care if blood pressure is high or the client has warning signs.</li>
<li><strong>Older adults:</strong> plan for night-time, when falls and missed voids happen. Offer the commode on a schedule.</li>
<li><strong>Clients with an indwelling catheter:</strong> at the start time, empty the drainage bag fully, and throw that urine away. Change the bag only if the laboratory or your agency says to, because this opens the closed system (Section 9.7). Keep the bag on ice if the test needs it, and empty it into the container often.</li>
<li><strong>Incontinence or delirium:</strong> tell the prescriber early. A test that cannot be completed should not be started.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> a preservative burn or splash to the eye, or preservative that was swallowed.</li>
<li><strong>The same shift:</strong> lost urine; a total that seems far too small for the client, such as 300 mL in a client who drinks and voids normally.</li>
<li><strong>At every handover:</strong> "24-hour urine in progress. Started at 0700. Ends at 0700 tomorrow. Jug is in the specimen fridge."</li></ul>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("Day 1, 0700 Voided 240 mL, discarded. 24 h urine for protein and creatinine started. Teaching done with client and daughter, signs posted, container labelled with client and placed in specimen fridge. ——— R. Castellano, RN. Day 2, 0700 Voided 310 mL, added. Collection complete, total 1820 mL, 1 container, no urine lost per client and night staff. End time added and label checked with client, Ht 162 cm, Wt 70.4 kg. To lab 0715 on ice. Blood for creatinine drawn 0640. ——— G. Talbot, RPN")
