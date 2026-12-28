from common import ref, about, link

SUMMARY = '''<h2 id="takeaways">Key takeaways</h2>
<ol class="takeaways">
<li><strong>Four moments, every time:</strong> before the client or their environment, before an aseptic procedure, after a body fluid exposure risk, and after the client or their environment.</li>
<li><strong>Hand rub is the first choice</strong> when your hands look clean. Use 1 to 2 full pumps, cover the fingertips, thumbs, backs and between the fingers, and rub until dry, for at least 15 seconds.</li>
<li><strong>Soap and water when hands are soiled.</strong> Lather for at least 15 seconds. For <em>C. difficile</em>, wash if a staff sink is right there. If not, use hand rub. Never use the client's sink.</li>
<li><strong>Assess the risk before every contact.</strong> Hands exposed: gloves. Face exposed: mask and eye protection. Clothing exposed: gown. Symptoms: additional precautions.</li>
<li><strong>Putting on:</strong> hand hygiene, gown, mask or N95, eye protection, gloves.</li>
<li><strong>Taking off:</strong> gloves, gown, <em>clean hands</em>, eye protection, mask or N95, <em>clean hands</em>. The N95 comes off after you leave the airborne isolation room, close the door and clean your hands.</li>
<li><strong>Seal check every time, fit test at least every 2 years.</strong> One does not replace the other. No seal means that you do not go in.</li>
<li><strong>Start precautions at the first symptom.</strong> Do not wait for the laboratory. Consult infection prevention and control before you stop them.</li>
<li><strong>Measles:</strong> only immune staff go in, and they all wear an N95.</li>
<li><strong>Needlestick:</strong> encourage bleeding, wash, report, and go for assessment at once. HIV medication is best within 1 to 2 hours and is not started after 72 hours. Hepatitis B immune globulin, if needed, is given within 48 hours.</li>
</ol>
'''

CASE = '''
<p class="case-intro">This case follows one student through two shifts on a medical unit in an Ontario hospital. Work through the stages in order, and answer each stage's questions using only what is known at that point.</p>
<h3 class="stage">Stage 1 · Monday 0730, a change overnight</h3>
<p>Mateo Villanueva is a practical nursing student. His client, Dao Nguyen, 74, was admitted 5 days ago with pneumonia and is taking antibiotics. Mr. Nguyen has had four loose, watery stools since midnight. No one has put up a sign. He shares a room and a toilet with Mr. Earl Whitefeather, 80. Mateo's nurse is Ingrid Solheim, RPN.</p>
<div class="qslot" data-qids="q1"></div>
<h3 class="stage">Stage 2 · Monday 1100, the result</h3>
<p>Mr. Nguyen is now in a single room on contact precautions. The laboratory confirms <em>C. difficile</em>. Mateo helps him onto the commode, and then takes off his gloves and gown at the door. His hands look clean. There is a staff hand washing sink just outside the door, and a sink in Mr. Nguyen's bathroom. There is a hand rub dispenser on the wall.</p>
<div class="qslot" data-qids="q2"></div>
<h3 class="stage">Stage 3 · Monday 1430, the roommate</h3>
<p>Mr. Whitefeather now has a fever of 38.4 °C, a new cough and muscle aches. Ingrid starts droplet and contact precautions, and a swab is sent. Mateo is going in to help him to wash and change. He has clean hands and has put on a gown.</p>
<div class="qslot" data-qids="q3"></div>
<h3 class="stage">Stage 4 · Tuesday 0815, a sharp pain</h3>
<p>Mateo gives Mr. Nguyen a subcutaneous injection, with Ingrid watching. As he reaches to activate the safety shield, Mr. Nguyen moves his arm, and the used needle goes through Mateo's glove into his thumb. A drop of blood appears.</p>
<div class="qslot" data-qids="q4"></div>
<h3 class="stage">Stage 5 · Tuesday 0825, the next hours</h3>
<p>Mateo has finished first aid. Ingrid has taken over care. Mr. Nguyen's hepatitis B, hepatitis C and HIV status are not known. Mateo remembers having hepatitis B vaccine in school, but he does not know whether he ever had an antibody test.</p>
<div class="qslot" data-qids="q5"></div>
'''

Q = [
 dict(id="q1", n=1, tag="Core", level="Applying", skill=["2.7"], multi=False,
  stem="What should Mateo and Ingrid do first about the diarrhea?",
  opts=["Send a stool specimen, and start precautions if the result is positive",
        "Wait until tomorrow, and see whether the loose stools settle",
        "Start contact precautions now, and tell infection control",
        "Call the physician to order precautions, and use only gloves until then"],
  ans=["c"],
  rat="<strong>C is correct.</strong> New diarrhea that may be infectious calls for contact precautions as soon as it is noticed. Regulated health professionals should be authorized to start them at the onset of symptoms, and infection control is told (PIDAC, 2025b). A dedicated commode for Mr. Nguyen protects the roommate (PIDAC, 2013). <strong>A</strong> is incorrect: a specimen is useful, but waiting for the result exposes others. <strong>B</strong> is incorrect: antibiotics can cause simple loose stools, but they are also the main setting for <em>C. difficile</em>, so it cannot be assumed to be harmless. <strong>D</strong> is incorrect: precautions do not need a physician's order, and gloves alone do not protect clothing or separate the toilet."),
 dict(id="q2", n=2, tag="Core", level="Applying", skill=["2.2"], multi=False,
  stem="How should Mateo clean his hands now?",
  opts=["Wash at the staff sink just outside the door",
        "Wash at the sink in Mr. Nguyen's bathroom",
        "Use hand rub from the wall, twice in a row",
        "Do nothing more once the gloves are in the garbage"],
  ans=["a"],
  rat="<strong>A is correct.</strong> For <em>C. difficile</em>, soap and water is preferred when a dedicated staff sink is immediately available, as it is here (PIDAC, 2013, 2014). <strong>B</strong> is incorrect: washing at the client's sink recontaminates the hands. <strong>C</strong> is incorrect: alcohol does not kill spores, however often it is used. One proper application of hand rub would be right if there were no staff sink nearby. <strong>D</strong> is incorrect: hands are always cleaned after gloves come off, because gloves can leak and hands can be contaminated during removal."),
 dict(id="q3", n=3, tag="Core", level="Applying", skill=["2.4"], multi=False,
  stem="Mateo has clean hands and has tied his gown. What does he put on next, and in what order?",
  opts=["Gloves, then mask, then eye protection",
        "Eye protection, then gloves, then mask",
        "Mask, then gloves, with his own prescription glasses for his eyes",
        "Mask, then eye protection, then gloves"],
  ans=["d"],
  rat="<strong>D is correct.</strong> The order is hand hygiene, gown, mask, eye protection, gloves (Public Health Ontario, 2024). Gloves go last so that they cover the gown cuffs and are still clean when he reaches the client. <strong>A</strong> and <strong>B</strong> are incorrect: with gloves on first, he would touch his face and equipment with the gloves that he is about to use for care, and the cuffs may not be covered properly. <strong>C</strong> is incorrect: prescription glasses leave gaps at the top and sides and are not eye protection (PIDAC, 2026)."),
 dict(id="q4", n=4, tag="Core", level="Applying", skill=["2.8"], multi=False,
  stem="What should Mateo do first for his thumb, once the needle is in the sharps container?",
  opts=["Squeeze the thumb hard for 10 minutes, and then wash it",
        "Encourage it to bleed, and wash it with soap and running water",
        "Soak it in diluted bleach or a strong antiseptic",
        "Cover it, and report it at the end of the shift"],
  ans=["b"],
  rat="<strong>B is correct.</strong> He takes off his gloves, encourages bleeding, and then washes the wound right away, well but gently, with soap and water (PIDAC, 2026; PHAC, 2013). <strong>A</strong> is incorrect: encouraging bleeding takes only a moment, and washing must not wait. <strong>C</strong> is incorrect: bleach is not recommended, and antiseptics have not been shown to lower the risk (Simcoe Muskoka District Health Unit, 2014). <strong>D</strong> is incorrect: he must report at once, because treatment to prevent HIV works best in the first hours."),
 dict(id="q5", n=5, tag="Core", level="Analyzing", skill=["2.8"], multi=True,
  stem="Which actions are right for the next few hours? <strong>Select all that apply.</strong>",
  opts=["Tell the charge nurse and his clinical instructor now",
        "Open Mr. Nguyen's record himself to look for hepatitis and HIV results",
        "Go for medical assessment right away",
        "Tell the assessor that he may not be protected against hepatitis B",
        "Have someone else ask Mr. Nguyen for consent to testing",
        "Complete an incident report before the end of the day"],
  ans=["a", "c", "d", "e", "f"],
  rat="<strong>A, C, D, E and F are correct.</strong> Reporting and medical assessment are immediate (PHAC, 2013). He does not wait for Mr. Nguyen's test results, because waiting uses up the hours when treatment works best. If HIV medication is needed, it should start as soon as possible, best within 1 to 2 hours (PIDAC, 2026) and never after 72 hours (Tan et al., 2025). Hepatitis B immune globulin for a person who is not protected should be given within 48 hours (PHAC, 2022). Testing needs the source client's consent, and another person should ask, so that Mr. Nguyen feels free to decide. The incident report is done the same day, because it protects his right to care and benefits. <strong>B</strong> is incorrect: Mateo would be using the record for himself, and not to give care."),
 dict(id="q6", n=6, tag="Core", level="Applying", skill=["2.1"], multi=False,
  stem="On leaving a room, a student puts two full pumps of hand rub on clean-looking hands. The student covers every surface, and rubs for about 20 seconds, until both hands are dry. A poster from another country says 30 seconds. What should the student do next?",
  opts=["Apply more product, and rub for the full 30 seconds",
        "Wash with soap and water before the next client",
        "Put on clean gloves before touching anything else",
        "Go straight to the next client, with no more cleaning"],
  ans=["d"],
  rat="<strong>D is correct.</strong> The student used enough product, covered every surface, and rubbed for more than 15 seconds, until both hands were dry. This meets Ontario's guidance (PIDAC, 2014). The hands need cleaning again only if the student touches something on the way. <strong>A</strong> is incorrect: 15 seconds is the minimum in Ontario, and dry hands are the end point. If the hands had dried in 6 seconds, too little product was used, and the student would clean them again. <strong>B</strong> is incorrect: soap and water is for hands that are visibly soiled. Washing as well as using hand rub irritates the skin. <strong>C</strong> is incorrect: gloves are for an expected contact with body fluids, broken skin or soiled items. They do not replace clean hands."),
 dict(id="q7", n=7, tag="Core", level="Applying", skill=["2.6"], multi=False,
  stem="A nurse is outside an airborne isolation room. During the seal check, air leaks at the lower edge of the N95. The nurse repositions the straps twice, and it still leaks. What should the nurse do?",
  opts=["Go in, keep the visit short, and stay 2 metres from the client",
        "Stay out, and try a new respirator of the same model and size",
        "Go in, and hold the respirator to the face with one gloved hand",
        "Tape the lower edge, and wear a medical mask over the top"],
  ans=["b"],
  rat="<strong>B is correct.</strong> If a seal cannot be achieved, the nurse does not go in (CCOHS, 2017). The respirator may be damaged, so the nurse tries a new one. It must be the model and size that the nurse was fit-tested for (PIDAC, 2025b). If that one also leaks, a fit-tested colleague goes in instead, and the nurse in charge is told. <strong>A</strong> is incorrect: airborne particles spread through the whole room, so neither distance nor speed is protection. <strong>C</strong> is incorrect: this contaminates the respirator and the face and does not give a reliable seal. <strong>D</strong> is incorrect: tape and a second mask are not approved ways to make a respirator fit."),
 dict(id="q8", n=8, tag="Core", level="Applying", skill=["2.5"], multi=False,
  stem="After caring for a client on droplet and contact precautions, a nurse has taken off their gloves and gown. Following the Ontario order, what comes next?",
  opts=["Clean hands, and then take the eye protection off by its arms",
        "Take the mask off by its loops, and then the eye protection",
        "Take the eye protection off by its front, and then the mask",
        "Leave the room, and take the rest off in the hall"],
  ans=["a"],
  rat="<strong>A is correct.</strong> Hands are cleaned after the gown and before anything near the face is touched. Then the eye protection comes off, then the mask, and hands are cleaned again (PIDAC, 2025b; Public Health Ontario, 2024). <strong>B</strong> is incorrect: the mask comes off last, and hands have not been cleaned. <strong>C</strong> is incorrect: the front of the eye protection is contaminated. <strong>D</strong> is incorrect: only an N95 worn in an airborne isolation room comes off outside, and hand hygiene should not wait."),
 dict(id="q9", n=9, tag="RN", level="Analyzing", skill=["2.7"], multi=False,
  stem="A client is being admitted with suspected measles. Four nurses are available. All are fit-tested. Which nurse should be assigned?",
  opts=["Two documented vaccine doses; will wear a medical mask, gown and gloves",
        "No vaccine or immunity; will wear an N95, eye protection, gown and gloves",
        "Two documented vaccine doses; will wear an N95, eye protection, gown and gloves",
        "Remembers having measles as a child; will wear an N95, eye protection, gown and gloves"],
  ans=["c"],
  rat="<strong>C is correct.</strong> Only staff with presumptive immunity should care for this client, and they wear a fit-tested, seal-checked N95 whatever their immunity (PHAC, 2025). Ontario adds gloves, a gown and eye protection (PIDAC, 2025b, Appendix N). <strong>A</strong> is incorrect: this is the older advice. It changed because vaccinated health care workers have been infected at work. <strong>B</strong> is incorrect: equipment does not replace immunity when immune staff are available. <strong>D</strong> is incorrect: a memory is not proof. A health care worker needs two documented doses or a blood test, whatever their age (Public Health Ontario, 2026)."),
 dict(id="q10", n=10, tag="Core", level="Analyzing", skill=["2.3"], multi=True,
  stem="A nurse does a point-of-care risk assessment before each task. None of the clients has signs of infection. For which tasks are gloves needed? <strong>Select all that apply.</strong>",
  opts=["Emptying a urinary drainage bag",
        "Taking a blood pressure on healthy skin",
        "Cleaning a client after a bowel movement",
        "Helping a client with intact skin to put on a sweater",
        "Changing a dressing on an open wound"],
  ans=["a", "c", "e"],
  rat="<strong>A, C and E are correct.</strong> Gloves are needed for contact with blood, body fluids, secretions, excretions, mucous membranes, broken skin and items contaminated with them (PIDAC, 2025b). <strong>B</strong> and <strong>D</strong> are incorrect: gloves are not needed for contact with healthy, intact skin. Clean hands before and after are enough."),
 dict(id="n1", type="matrix", tag="Core", level="Analyzing", skill=["2.1", "2.2"],
  stem="How should the nurse clean their hands in each situation? Choose one for each row.",
  rows=["There is a smear of blood on the fingers after a dressing change",
        "Hands look clean, after silencing a pump at the bedside without touching the client",
        "Hands look clean, after care for a client with <em>C. difficile</em>. The nearest staff sink is far down the hall",
        "Hands have just been washed and dried at the staff sink, and nothing has been touched since"],
  cols=["Soap and water", "Hand rub", "Nothing more"],
  ans=[0, 1, 1, 2],
  rat="<strong>Row 1:</strong> alcohol does not clean off blood, so soap and water is needed. <strong>Row 2:</strong> the pump is part of the client's environment, so this is Moment 4, and hand rub is the first choice. <strong>Row 3:</strong> soap and water is preferred only if a staff sink is immediately available. Walking down the hall with unclean hands is worse (PIDAC, 2013, 2014). <strong>Row 4:</strong> the hands are clean. Hand rub straight after washing only irritates the skin (PIDAC, 2014)."),
 dict(id="n2", type="order", tag="Core", level="Applying", skill=["2.5", "2.6"],
  stem="A nurse has finished caring for a client with tuberculosis in an airborne isolation room that has no anteroom. The nurse is wearing gloves, a gown, eye protection and an N95. Put the steps in order.",
  opts=["Clean hands, and take off the eye protection",
        "Take off the gloves",
        "Leave the room, close the door, clean hands, and take off the N95",
        "Take off the gown",
        "Clean hands again"],
  ans=["b", "d", "a", "c", "e"],
  rat="Gloves (<strong>B</strong>) and gown (<strong>D</strong>) are the most contaminated, so they come off first. Hands are cleaned before anything near the face is touched (<strong>A</strong>) (PIDAC, 2025b; Public Health Ontario, 2024). The air in the room may still be infectious, so the N95 stays on until the nurse is out and the door is closed. The nurse has just touched the door, so hands are cleaned before the straps are touched (<strong>C</strong>) (Interior Health, 2024). Hands are cleaned again after the respirator (<strong>E</strong>)."),
 dict(id="n3", type="cloze", tag="Core", level="Applying", skill=["2.8"],
  stem="A nurse had a deep needlestick at 2100 on Monday. Work out the time limits.",
  text="HIV medication, if it is needed, is best started by [[1]], and is not started after [[2]]. Hepatitis B immune globulin, if it is needed, should be given by [[3]].",
  drops=[["Monday 2300", "Tuesday 0900", "Tuesday 2100"],
         ["Wednesday 2100", "Thursday 2100", "Friday 2100"],
         ["Tuesday 0900", "Wednesday 2100", "Friday 2100"]],
  ans=[0, 1, 1],
  rat="<strong>Blank 1:</strong> best within 1 to 2 hours (PIDAC, 2026). <strong>Blank 2:</strong> never after 72 hours, which is 3 days (Tan et al., 2025). <strong>Blank 3:</strong> within 48 hours, which is 2 days. It works much less well after that (PHAC, 2022). The outer limits are not targets. This nurse should be on the way to be assessed within minutes."),
 dict(id="n4", type="bowtie", tag="RN", level="Analyzing", skill=["2.7"],
  stem="You are the RN in charge of a walk-in clinic. Read the notes, and complete the bow-tie.",
  data="<p>Client, 27. Fever, cough, runny nose and red, watery eyes for 4 days. This morning a rash began at the hairline. It has now spread to the neck and chest. Temperature 39.1 °C. Came back 12 days ago from an area with an outbreak. Does not know which vaccines they have had. Sat in the full waiting room for 25 minutes. The clinic has one airborne isolation room.</p>",
  groups=[dict(label="Actions to take", opts=["Wait for the blood test before telling public health", "Put a mask on the client, and move them to the isolation room", "Assign whichever nurse has an N95 that fits", "Call public health now"], ans=["b", "d"]),
          dict(label="Most likely problem", opts=["Measles", "Scabies", "Shingles", "Influenza"], ans=["a"]),
          dict(label="What to monitor", opts=["Stool pattern and fluid loss", "The room's pressure monitor", "The list of people who shared the air", "Wound drainage"], ans=["b", "c"])],
  rat="<strong>Problem:</strong> fever, cough, runny nose and red eyes, and then a rash that starts at the hairline and moves down, fit measles (Public Health Ontario, 2026). Scabies and shingles do not begin this way, and influenza does not cause this rash. <strong>Actions:</strong> source control, the right room, and a call to public health without waiting for the laboratory. An N95 that fits is not enough for the assigned nurse, who also needs proof of immunity. <strong>Monitor:</strong> the room protects others only while the pressure is negative. The contact list is urgent, because vaccine can protect contacts only within 72 hours (Public Health Ontario, 2025b)."),
 dict(id="w1", tag="Core", level="Applying", multi=False, skill=["2.7"],
  stem="A client had chemotherapy yesterday morning. A nurse is about to empty the client's urinal. What should the nurse wear?",
  opts=["One pair of clean gloves, as for any other client's urine",
        "An N95 respirator, and one pair of clean gloves",
        "Two pairs of chemotherapy-tested gloves, and a protective gown",
        "One pair of vinyl gloves, and a thin isolation gown"],
  ans=["c"],
  rat="<strong>C is correct.</strong> Small amounts of the drug leave the body in urine, usually for 48 hours after the last dose (BC Cancer, 2026). The Ontario guideline asks for two pairs of gloves that are tested for these drugs and a protective gown, with face protection if anything could splash (Kennedy et al., 2023). <strong>A</strong> is incorrect: this is enough for germs, and not for this drug. <strong>B</strong> is incorrect: the main risk here is contact with the skin, and the arms and clothes are not covered. <strong>D</strong> is incorrect: fluid can go through a thin gown, vinyl gloves are not to be used with these drugs, and one pair is not enough."),
]

PRACTICE_QIDS = ["q6", "q7", "q8", "q9", "q10", "n1", "n2", "n3", "n4", "w1"]

TERMS = [
 ("additional precautions", "Measures added to routine practices for certain infections or symptoms: contact, droplet and airborne precautions."),
 ("airborne infection isolation room", "A single room with negative pressure and enough fresh or filtered air to keep airborne particles from reaching the hall."),
 ("alcohol-based hand rub", "A product with 70% to 90% alcohol, used to clean hands that are not visibly soiled."),
 ("anti-HBs", "Antibody that shows protection against hepatitis B. A level of at least 10 IU/L after a full vaccine series is protective."),
 ("aseptic procedure", "A procedure done in a way that keeps microorganisms out of a vulnerable part of the body."),
 ("blood-borne pathogen", "A microorganism spread by blood and some body fluids, such as hepatitis B, hepatitis C and HIV."),
 ("chain of infection", "The links that must connect for an infection to spread: a microorganism, a source, a way out, a route, a way in and a person at risk."),
 ("cohorting", "Placing clients who have the same infection together."),
 ("doffing", "Taking off personal protective equipment."),
 ("donning", "Putting on personal protective equipment."),
 ("environment (client's)", "The space around the client and everything in it that the client or staff touch."),
 ("facial protection", "A mask together with eye protection."),
 ("fit test", "A formal test of whether a certain respirator model and size seals to your face."),
 ("hepatitis B immune globulin", "Ready-made antibodies that give short-term protection after exposure to hepatitis B."),
 ("N95 respirator", "A close-fitting respirator that filters at least 95% of very small particles."),
 ("negative pressure", "Lower air pressure inside a room than outside it, so that air flows in and not out."),
 ("percutaneous", "Through the skin, as in a needlestick or a cut."),
 ("personal protective equipment (PPE)", "Gloves, gowns, masks, respirators and eye protection worn as a barrier."),
 ("point-of-care risk assessment", "Deciding, before each contact, what you may be exposed to and how to protect yourself and the client."),
 ("post-exposure prophylaxis (PEP)", "Treatment given after an exposure to prevent infection."),
 ("routine practices", "Infection prevention measures used with every client, all the time."),
 ("safety-engineered device", "A sharp with a built-in feature, such as a shield, that covers the point after use."),
 ("seal check", "A quick check, done every time you put on an N95, that no air leaks around its edge."),
 ("source client", "The person whose blood or body fluid someone else was exposed to."),
 ("spore", "A tough, resting form of some bacteria, such as <em>C. difficile</em>, that survives alcohol and many disinfectants."),
 ("sporicide", "A disinfectant that kills spores."),
]

PHO = "https://www.publichealthontario.ca/-/media/"
REFS = [
 ref("rn"), ref("rpn"),
 ref("hh"), ref("needle"),
 'BC Cancer. (2026). <em>Handling cancer drugs and body fluids in the home</em>. ' + link("https://www.bccancer.bc.ca/drug-database-site/Documents/Handling%20Cancer%20Drugs%20and%20Body%20Fluids.pdf"),
 'Health Products Stewardship Association. (n.d.). <em>Returning medical sharps</em>. Retrieved December 22, 2026, from ' + link("https://healthsteward.ca/consumers/returning-medical-sharps/"),
 '<em>Health Protection and Promotion Act</em>, R.S.O. 1990, c. H.7. ' + link("https://www.ontario.ca/laws/statute/90h07"),
 'Kennedy, K., Vu, K., Coakley, N., Daley-Morris, J., Forbes, L., Hartzell, R., &amp; Lessels, D. (2023). Safe handling of hazardous drugs. <em>Journal of Oncology Pharmacy Practice, 29</em>(2), 401–412. ' + link("https://doi.org/10.1177/10781552221135121"),
 'Provincial Infectious Diseases Advisory Committee. (2013). <em>Annex C: Testing, surveillance and management of</em> Clostridium difficile <em>in all health care settings</em>. Public Health Ontario. ' + link("https://www.publichealthontario.ca/-/media/documents/C/2013/cdiff-testing-surveillance-management.pdf"),
 'Provincial Infectious Diseases Advisory Committee. (2025a). <em>Best practices for the prevention of acute respiratory infection transmission in all health care settings</em> (2nd rev.). Public Health Ontario. ' + link(PHO + "Documents/A/24/acute-respiratory-infection-transmission.pdf"),
 'Provincial Infectious Diseases Advisory Committee. (2025b). <em>Routine practices and additional precautions in all health care settings</em> (3rd ed., revised June 2025). Public Health Ontario. ' + link(PHO + "Documents/B/2012/bp-rpap-healthcare-settings.pdf"),
 'Provincial Infectious Diseases Advisory Committee. (2026). <em>Infection prevention and control for clinical office practice</em> (2nd rev.; content current to June 2013). Public Health Ontario. ' + link("https://www.publichealthontario.ca/-/media/documents/B/2013/bp-clinical-office-practice.pdf"),
 'Public Health Ontario. (2024). <em>How to: Put on and take off personal protective equipment (PPE)</em> [Updated July 2024]. ' + link(PHO + "Documents/nCoV/ipac/ppe-recommended-steps.pdf"),
 'Public Health Ontario. (2025a). <em>Infection prevention and control for home and community care</em> (1st rev.). ' + link(PHO + "Documents/I/25/ipac-home-community-care.pdf"),
 'Public Health Ontario. (2025b). <em>Measles: Post-exposure prophylaxis for contacts</em> (1st rev.). ' + link(PHO + "Documents/M/24/measles-post-exposure-prophylaxis-contacts.pdf"),
 'Public Health Ontario. (2026). <em>Measles: Information for health care providers</em> (4th ed.). ' + link(PHO + "Documents/M/24/measles-information-health-care-providers.pdf"),
 'Public Health Agency of Canada. (2013). <em>Routine practices and additional precautions for preventing the transmission of infection in healthcare settings</em>. ' + link("https://www.canada.ca/en/public-health/services/publications/diseases-conditions/routine-practices-precautions-healthcare-associated-infections/part-b.html"),
 'Public Health Agency of Canada. (2022). Hepatitis B vaccines. In <em>Canadian immunization guide</em> (Part 4). ' + link("https://www.canada.ca/en/public-health/services/publications/healthy-living/canadian-immunization-guide-part-4-active-vaccines/page-7-hepatitis-b-vaccine.html"),
 'Public Health Agency of Canada. (2025). <em>Notice: Updated infection prevention and control recommendations for measles in healthcare settings</em>. ' + link("https://www.canada.ca/en/public-health/services/diseases/measles/health-professionals-measles/updated-infection-prevention-control-recommendations-healthcare-settings.html"),
 'Alhmidi, H., Koganti, S., Tomas, M. E., Cadnum, J. L., Jencson, A., &amp; Donskey, C. J. (2016). A pilot study to assess use of fluorescent lotion in patient care simulations to illustrate pathogen dissemination and train personnel in correct use of personal protective equipment. <em>Antimicrobial Resistance &amp; Infection Control, 5</em>, Article 40. ' + link("https://doi.org/10.1186/s13756-016-0141-4"),
 'Canadian Centre for Occupational Health and Safety. (2017). <em>Respirators: Wearing a respirator</em>. ' + link("https://www.ccohs.ca/oshanswers/prevention/ppe/wearing.html"),
 'Canadian Centre for Occupational Health and Safety. (2024). <em>Needlestick and sharps injuries</em>. ' + link("https://www.ccohs.ca/oshanswers/diseases/needlestick_injuries.html"),
 'Centers for Disease Control and Prevention. (n.d.). <em>Sequence for putting on personal protective equipment (PPE)</em> (CS250672-E) [Poster; copy hosted by Cleveland Clinic]. ' + link("https://my.clevelandclinic.org/-/scassets/files/org/landing/preparing-for-coronavirus/cdc-ppe-sequence.pdf"),
 'Egro, F. M., Nwaiwu, C. A., Smith, S., Harper, J. D., &amp; Spiess, A. M. (2017). Seroconversion rates among health care workers exposed to hepatitis C virus–contaminated body fluids: The University of Pittsburgh 13-year experience. <em>American Journal of Infection Control, 45</em>(9), 1001–1005. ' + link("https://doi.org/10.1016/j.ajic.2017.03.011"),
 'Health Care and Residential Facilities, O. Reg. 67/93. (1993). Under <em>Occupational Health and Safety Act</em>, R.S.O. 1990, c. O.1. ' + link("https://www.ontario.ca/laws/regulation/930067"),
 'Indigenous Services Canada. (2026). <em>Ending long-term drinking water advisories in First Nations communities</em>. ' + link("https://www.sac-isc.gc.ca/eng/1506514143353/1533317130660"),
 'Interior Health. (2024). <em>Airborne precautions</em> [Acute care resource]. ' + link("https://www.interiorhealth.ca/sites/default/files/PDFS/ap-ipac-airborne-precautions-resource.pdf"),
 'John, A., Tomas, M. E., Hari, A., Wilson, B. M., &amp; Donskey, C. J. (2017). Do medical students receive training in correct use of personal protective equipment? <em>Medical Education Online, 22</em>(1), Article 1264125. ' + link("https://doi.org/10.1080/10872981.2017.1264125"),
 '<em>Mandatory Blood Testing Act, 2006</em>, S.O. 2006, c. 26. ' + link("https://www.ontario.ca/laws/statute/06m26"),
 'Ministry of Colleges, Universities, Research Excellence and Security. (2026). <em>Workplace insurance for postsecondary students on unpaid work placements</em>. Government of Ontario. ' + link("https://www.ontario.ca/page/workplace-insurance-postsecondary-students-unpaid-work-placements"),
 'NHS England. (2022). Appendix 10: Management of occupational exposure incidents (Version 1.1). In <em>National infection prevention and control manual for England</em>. ' + link("https://www.england.nhs.uk/wp-content/uploads/2022/09/nipc-manual-appendix-10-management-of-occupational-exposure-incidents-v1.1.pdf"),
 '<em>Occupational Health and Safety Act</em>, R.S.O. 1990, c. O.1. ' + link("https://www.ontario.ca/laws/statute/90o01"),
 'O\'Kelly, E., Arora, A., Pirog, S., Ward, J., &amp; Clarkson, P. J. (2021). Comparing the fit of N95, KN95, surgical, and cloth face masks and assessing the accuracy of fit checking. <em>PLOS ONE, 16</em>(1), Article e0245688. ' + link("https://doi.org/10.1371/journal.pone.0245688"),
 'Reddy, V. K., Lavoie, M.-C., Verbeek, J. H., &amp; Pahwa, M. (2017). Devices for preventing percutaneous exposure injuries caused by needles in healthcare personnel. <em>Cochrane Database of Systematic Reviews, 2017</em>(11), Article CD009740. ' + link("https://doi.org/10.1002/14651858.CD009740.pub3"),
 'Simcoe Muskoka District Health Unit. (2014). <em>Post exposure management: Hepatitis B, hepatitis C and HIV</em>. ' + link("https://www.simcoemuskokahealth.org/docs/default-source/jfy-health-care-professionals/Post_Exposure_Management2013_08_09_Final"),
 'Tan, D. H. S., Hull, M. W., Onyegbule, S. O., Ajiboye, W., Arkell, C., Baril, J.-G., Cox, J., Harris, M., Kelly, D., Kwag, M., Lambert, G., O\'Byrne, P., O\'Donnell, S., Shukalek, C. B., Singh, A., Sotindjo, T., Swidrovich, J., Tremblay, C., &amp; Yoong, D. (2025). Canadian guideline on HIV pre- and postexposure prophylaxis: 2025 update. <em>Canadian Medical Association Journal, 197</em>(41), E1374–E1391. ' + link("https://doi.org/10.1503/cmaj.250511"),
 'U.S. Occupational Safety and Health Administration. (1998). <em>User seal check procedures (mandatory)</em> (Standard 1910.134, App. B-1). ' + link("https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.134AppB1"),
 'Verbeek, J. H., Rajamaki, B., Ijaz, S., Sauni, R., Toomey, E., Blackwood, B., Tikka, C., Ruotsalainen, J. H., &amp; Kilinc Balci, F. S. (2020). Personal protective equipment for preventing highly infectious diseases due to exposure to contaminated body fluids in healthcare staff. <em>Cochrane Database of Systematic Reviews, 2020</em>(5), Article CD011621. ' + link("https://doi.org/10.1002/14651858.CD011621.pub5"),
]

ABOUT = about(2, "Infection prevention and control", 9)
