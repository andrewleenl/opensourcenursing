from lib import steps, box, table, doc, sbar, skill_open

STD = "Standard nursing practice"
EH = "Eastern Health (2023)"
PHOV = "PHO (2025b)"
PHOA = "PHO (2026a)"
PHOP = "PHO (2026d)"
PHON = "PHO (2026b)"
PHOT = "PHO (2025a)"
PHOS = "PHO (2026e)"
MER = "Mehta (2025)"
HIE = "Hiebert et al. (2021)"
PIP = "PIDAC (2025b)"
IW = "IWII (2022)"

STOOL = skill_open('''<p>A stool specimen can find an infection, parasites or hidden blood. Each test needs a different container. The wrong one is thrown away, and the client has to start again. The other common problem is urine or toilet water mixed in with the stool.</p>{{fig:stool}}''',
 "stool specimens", '''<p>Collecting stool that has been passed is not a controlled act. RNs and RPNs do it, and teach clients to collect their own. Taking a specimen from inside the rectum with a finger or swab is a controlled act, because it goes beyond the anal verge (Section 10.4).</p>
<p>Many hospitals have a directive that lets nurses send a <em>Clostridioides difficile</em> (<em>C. difficile</em>) test when a client has new diarrhea. <strong>Starting contact precautions does not need to wait for an order or a result</strong> (PIDAC, 2013b).</p>''',
 ["The right container for the test (Table 11.14), in date", "Clean, dry pan, commode insert or \"hat\"", "Wooden stick, or the spoon in the lid (<a href=\"#fig-stool\">{{ref:stool}}</a>)", "Gloves, and a gown if the client has diarrhea", "Label, requisition and biohazard bag", "What the client needs to wash, and a clean brief or pad"]) + '''
''' + table("Table 11.14 Which stool test needs which container", ["Test", "Container and amount", "Know this"], [
  ("<em>C. difficile</em>", "Empty, sterile, dry. <strong>No transport liquid.</strong> At least 10 mL.", "Loose stool only. One specimen. Keep it at 2 to 8 °C."),
  ("Bacteria and protozoa (such as <em>Salmonella</em>, <em>E. coli</em>, <em>Giardia</em>)", "Vial with Cary-Blair transport liquid, to the fill line", "Refrigerate. Cannot be used for <em>C. difficile</em>."),
  ("Worms and some other parasites", "Vial with SAF fixative, to the fill line", "Antacids, antibiotics, laxatives, enemas or barium in the last 5 days can hide parasites. Note them on the requisition. One or two more specimens over the next week or two may be needed."),
  ("Pinworm", "A separate pinworm kit, not a stool vial", "The stool kit for parasites is not meant to find it. First thing in the morning, before washing or using the toilet, press the sticky paddle on the skin around the anus (PHO, 2026g)."),
  ("Colon cancer screening (fecal immunochemical test, FIT)", "The tube in the mailed kit. Enough to cover the grooves of the stick", "For people with <strong>no symptoms</strong>. See below."),
 ], "Sources: PHO (2026a, 2026c, 2026d, 2026g); Government of Ontario (2026). Other laboratories use other kits. Check your test directory.") + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 11.15 Collecting a stool specimen (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (True, "<strong>If the client has new diarrhea, start contact precautions now</strong> (Section 2.7).", "Waiting for the result gives the infection time to spread.", "PIDAC (2013b)"),
  (False, "<strong>For <em>C. difficile</em>, check that the stool is loose</strong> (it takes the shape of the container), that the client has had three or more in 24 hours, and has not just had a laxative.", "The test finds the germ in people who only carry it. Formed stool is rejected.", PHOA + "; Choosing Wisely Canada (2021)"),
  (False, "<strong>Check the container against the test.</strong> Look at the expiry date.", "Transport liquid makes the specimen useless for <em>C. difficile</em>.", PHOA),
  (False, "Clean your hands. Put on gloves, and a gown if the client is on contact precautions. If you leave, take them off and clean your hands. Use new ones when you return.", "Spores spread on hands and clothes.", "PIDAC (2013b)"),
  (False, "Ask the client to pass urine first. Then place a clean, dry pan or hat under the seat.", "Urine and toilet water damage the specimen.", PHOP),
  (False, "Ask the client not to put toilet paper in the pan. Give privacy and the call bell.", "Paper spoils some tests.", STD),
  (False, "Change your gloves if they are soiled. With the stick, take pieces from different parts, above all any with blood, mucus or pus.", "Germs and parasites are not spread evenly.", PHOP),
  (False, "Fill to the line, or to at least 10 mL for <em>C. difficile</em>. Do not overfill. Close the lid tightly. If there is liquid in the vial, shake it.", "Too little is rejected. Too much can leak.", PHOA + "; " + PHOP),
  (True, "<strong>Label it now, in front of the client.</strong> Write the date. Bag it.", "Two containers of stool look the same. Without a label, one client may go untreated, and another be treated for nothing. The laboratory also rejects a container that has no date, or a leak.", EH + "; " + PHOA),
  (False, "Help the client to clean up. Look at the skin. Discard or clean the pan as your policy says.", "Diarrhea damages skin within hours (Section 4.10).", STD),
  (False, "Take off your gloves, clean your hands and put on a new pair. <strong>Then help the client to clean their own hands.</strong>", "Germs on the client's hands reach the call bell, the bed rail and the meal tray. The provincial committee says to help clients who cannot do this alone.", "PIDAC (2013b); " + STD),
  (True, "Remove your gown and gloves. <strong>Wash your hands with soap and water</strong> if a dedicated staff sink is right there. If not, use alcohol rub (Section 2.2).", "Washing is thought to remove more <em>C. difficile</em> spores than alcohol rub does. Never use the client's own sink, because it puts germs back on your hands.", "PIDAC (2013b)"),
  (False, "Send it right away, at the right temperature. Complete your after-care routine (Section 1.1), and chart the stool.", "For <em>C. difficile</em>, keep it at 2 to 8 °C on the way.", PHOA),
 ]) + '''<p class="small">PHO = Public Health Ontario; PIDAC = Provincial Infectious Diseases Advisory Committee.</p>
''' + box("safety", "No test of cure", '''<p>Do not send another <em>C. difficile</em> test to check that treatment has worked. People can test positive for weeks after they are well. Public Health Ontario (PHO) rejects the request (PHO, 2026a). Do not repeat a test within 7 days either (Choosing Wisely Canada, 2021). What counts is the client: precautions end after at least 48 hours without diarrhea, by your infection control team's decision (PIDAC, 2013b).</p>
<p>Babies under 12 months are not tested, because many healthy babies carry the germ (PHO, 2026a).</p>''') + '''
<h2 id="{ID}-fit">Teaching a client to do the FIT</h2>
<p>The FIT looks for blood that is too little to see. In Ontario, the screening program is for people aged <strong>45 to 74 at average risk</strong>, every 2 years. A physician or nurse practitioner orders it, or the client can call Health811. The kit comes by mail. A client with one parent, sibling or child who had colon cancer before age 60, or two or more at any age, should ask about a colonoscopy instead, from age 40 or earlier (Government of Ontario, 2026).</p>
{{fig:fit}}
<ol>
<li>Check that the name and date of birth on the tube are yours. Write today's date on it.</li>
<li>Pass urine first, and flush. Put the collection paper in the toilet.</li>
<li>After the bowel movement, open the tube, and drag the stick across the stool until the <strong>grooves are covered, and no more</strong> (<a href="#fig-fit">{{ref:fit}}</a>).</li>
<li>Put the stick back, twist the tube closed, and shake it. Wash your hands.</li>
<li>Mail it or drop it off as soon as you can, <strong>ideally within 2 days</strong>.</li></ol>
<p>The client needs only one sample, and does not need to change food or medications (Government of Ontario, 2026). If you were taught three samples and no red meat, that was an older test.</p>
<p><strong>Make sure that the kit can reach the client.</strong> People who live in a First Nation community can ask the health centre or nursing station (Government of Ontario, 2026). For a client with no fixed address, or no safe place for mail, plan where the kit and the result can go. Use an interpreter if needed, and go through the pictures in the kit together.</p>
<p><strong>An abnormal FIT is not a cancer diagnosis, but it must be followed up.</strong> The program recommends a colonoscopy within 8 weeks. A second FIT is not the next step. <strong>The FIT is for people without symptoms.</strong> Someone with blood in the stool, new diarrhea or constipation that does not go away, or new stomach discomfort that does not go away needs to see a physician or nurse practitioner (Government of Ontario, 2026).</p>
''' + box("life", "stool specimens at every age", '''<ul>
<li><strong>Infants and toddlers:</strong> take stool straight from the diaper, if it is not mixed with urine (PHO, 2026d). For watery stool, line the diaper with plastic wrap.</li>
<li><strong>Children:</strong> a potty works well. Make sure that the child is not blamed or teased.</li>
<li><strong>Older adults:</strong> loose stool may be overflow around an impaction (Section 10.4). Check before you send a test.</li>
<li><strong>Clients with an ostomy:</strong> use a clean, new pouch and take fresh output.</li>
<li><strong>Cultural and personal comfort:</strong> handling stool is upsetting for many people. Offer gloves and a disposable stick, and explain without jokes.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> black or bloody stool; a swollen, painful abdomen; signs of dehydration; fever with diarrhea after antibiotics.</li>
<li><strong>The same shift:</strong> three or more loose stools in 24 hours. Two or more clients on the unit with new diarrhea may be an outbreak. Tell infection prevention and control.</li>
<li><strong>At once when it arrives:</strong> a positive result.</li></ul>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1330 Third watery, green-brown stool since 0700, approx. 200 mL, no blood. No laxatives x 5 days. On ceftriaxone day 6. Contact precautions started, sign posted, dedicated commode in room. 15 mL sent in sterile dry container for C. difficile per directive, labelled at bedside, to lab 1340. Abdomen soft, mildly tender. Perianal skin intact, barrier cream applied. IPAC and Dr. P. Lindqvist informed. ——— G. Talbot, RPN")

SWABS = skill_open('''<p>The <strong>nasopharynx</strong> is the space behind the nose, above the soft palate. Many respiratory viruses are easiest to find there. A <strong>throat swab</strong> samples the tonsils and the back of the throat, most often for group A streptococcus ("strep throat"). Both take seconds. Both fail if the swab does not reach the right place.</p>''',
 "nose and throat swabs", '''<p><strong>Nasopharyngeal swab: a controlled act.</strong> The swab goes beyond the point where the nasal passages normally narrow. You need an order or a directive. The regulation lets nurses in some settings initiate this kind of act to <em>assist</em> a client with health management activities, but it does not mention <em>assessing</em> (O. Reg. 275/94, ss. 15, 15.1). Most hospitals, long-term care homes and public health units have a directive for respiratory symptoms and outbreaks. Both RNs and RPNs may then do the swab.</p>
<p><strong>Throat swab, and a swab of the front of the nose: not controlled acts.</strong> The laboratory test still needs an order or a directive.</p>''',
 ["The right kit, in date. A nasopharyngeal swab is thin and flexible. A throat swab is thicker", "Transport medium that matches the test", "Gown, gloves, mask, and eye protection or a face shield", "Tongue depressor and penlight, for the throat", "Tissues, and a mask for the client", "Label, requisition and biohazard bag"]) + box("safety", "Check before you swab", '''<p><strong>Stop, do not look in the throat, and call for help now</strong> if the client is drooling, cannot swallow their own saliva, is leaning forward to breathe, or has a harsh sound when breathing in (stridor). This may be epiglottitis, a swelling above the voice box. Examining the throat can close the airway completely, above all in a child (Cheng, 2026). Keep the client sitting up and calm.</p>
<p><strong>Ask the prescriber first</strong> if the client has had recent surgery or injury to the nose, face or base of the skull, has a blocked nose on both sides, bleeds easily, or is at risk of choking. Public Health Ontario advises caution after a recent injury to the face, with severe nosebleeds, with a risk of choking, or when the inside of the nose has an unusual shape (PHO, 2025a, 2025b). A bleeding disorder calls for care in the throat too (Mehta, 2025). A leak of brain fluid has been reported after a nasal swab (Sullivan et al., 2020). Another type of specimen may do.</p>''') + '''
<h2 id="{ID}-ppe">What to wear</h2>
<p>The client is likely to cough, sneeze or gag on you. Wear a gown, a mask, eye protection and gloves (PHO, 2026b). Ontario's provincial committee does not count a nasopharyngeal or throat swab as a procedure that raises the risk of spread through the air, so the swab alone does not call for an N95 respirator (PIDAC, 2025a). The client's illness may call for one, for example if measles or tuberculosis is possible. Do a point-of-care risk assessment every time (Section 2.3), and follow your agency.</p>
{{fig:np}}
''' + box("judge", "How deep? When the sources disagree", '''<ul>
<li>The Public Health Ontario kit sheet says to insert until you feel resistance, <strong>or</strong> until the depth equals <strong>half</strong> the distance from the ear to the nostril (PHO, 2026b).</li>
<li>Canadian ear, nose and throat researchers say that half only reaches the middle of the nose. They recommend at least <strong>two-thirds to the full</strong> distance, stopping at resistance (Hiebert et al., 2021).</li>
<li>When it was measured with a scope in adults, the back wall was <strong>9.4 cm</strong> from the nostril on average (Callesen et al., 2021).</li></ul>
<p>Follow your kit and your agency. Both give the same main sign: <strong>a soft stop, along the floor of the nose</strong>. If you stop at half and feel nothing, you are probably still in the nose. And if you meet firm resistance early, do not push. The nose may be crooked or blocked. Try the other side.</p>''') + '''
<h2 id="{ID}-np">Steps: nasopharyngeal swab</h2>
''' + steps("Table 11.16 Collecting a nasopharyngeal swab (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (True, "Check the order and the kit. <strong>Ask about nose or face surgery, injury, nosebleeds and blood thinners.</strong>", "After an injury or surgery, or in a nose that bleeds easily, the swab can do harm. Call the prescriber first.", PHOV + "; Sullivan et al. (2020)"),
  (True, "Clean your hands. <strong>Put on your gown, mask, eye protection and then gloves,</strong> in that order (Section 2.4).", "You will be directly in front of a cough or a sneeze.", PHON),
  (False, "Explain: \"This goes to the back of your nose. It feels strange and may make your eyes water. It takes about 10 seconds. Raise your hand if you need me to stop.\"", "People cope better when they know how long it lasts.", STD),
  (False, "Ask the client to blow their nose gently, if they can. Seat them with the head supported, and tilt it back slightly.", "Mucus blocks the way. Kit sheets say \"70 degrees\". That is measured from lying flat, so it is only a slight tilt. The support stops the head from jerking.", HIE + "; " + PHON),
  (False, "Open the swab without touching the tip. Estimate the distance from the nostril to the front of the ear.", "Gives you a target before you start.", HIE),
  (False, "<strong>Insert the swab straight back, along the floor of the nose, parallel to the palate (<a href=\"#fig-np\">{{ref:np}}</a>). Aim for the ear, not upward.</strong>", "Upward is painful, causes bleeding and misses the nasopharynx.", PHON + "; " + HIE),
  (True, "<strong>Go on until you feel a soft stop. Never force it.</strong> If it is blocked early, take it out and try the other side.", "Force causes nosebleeds and injury. Stopping too early gives a false negative.", PHON + "; " + HIE),
  (False, "Gently rub and roll the swab. Leave it in place for several seconds.", "The tip needs time to take up cells and fluid.", PHON),
  (False, "Turn it as you slowly take it out. Put it straight into the transport medium (<a href=\"#fig-vtm\">{{ref:vtm}}</a>). Break the shaft at the line, and close the lid tightly.", "A shaft that is bent and not broken can push the lid off.", PHON + "; " + PHOT),
  (True, "<strong>Label the tube now, in front of the client:</strong> full name, second identifier, date and time. Check the label against the client and the requisition. Bag the specimen.", "In an outbreak you may collect 30 of these in a morning. A swap sends the wrong client into isolation.", EH + "; " + PHON),
  (False, "Offer a tissue and a new mask. Watch for bleeding. Remove your PPE in order, and clean your hands (Sections 2.4 and 2.5).", "A small nosebleed is the most common problem.", "Callesen et al. (2021)"),
  (False, "Keep it at 2 to 8 °C. Complete your after-care routine (Section 1.1). Chart, and keep the client on precautions.", "The client is treated as infectious until the laboratory result is known.", PHON + "; PIDAC (2025a)"),
 ]) + '''<p class="small">PHO = Public Health Ontario.</p>
''' + '''
{{fig:vtm}}
<p><strong>Rapid antigen tests are not a substitute.</strong> They miss many infections. Ontario's provincial committee says not to use them for patients, residents or clients in health care. Whatever a rapid test shows, positive or negative, keep a client with symptoms on precautions until the laboratory's molecular (PCR) result is known (PIDAC, 2025a).</p>
<h2 id="{ID}-throat">Steps: throat swab</h2>
''' + box("judge", "Should this throat be swabbed?", '''<p>Some healthy people carry group A streptococcus in the throat. A swab cannot tell a person who is ill from it from a person who only carries it, so look for the signs first.</p>
<ul>
<li><strong>Strep is more likely</strong> with a sudden, severe sore throat, fever, red and swollen or coated tonsils, tender nodes at the front of the neck, and <strong>no</strong> cough or runny nose (Indigenous Services Canada, 2017; Sauve et al., 2021).</li>
<li><strong>A cough or a runny nose points to a virus.</strong> In a child with these signs, a positive swab often means only that the child carries the germ (Sauve et al., 2021). The antibiotic that follows is then not needed.</li>
<li><strong>Children aged 3 to 14:</strong> give one point each for swollen or coated tonsils, tender or swollen nodes at the front of the neck, fever, and no cough. The Canadian Paediatric Society advises a swab at 3 points or more. Under 3 years, test only in an outbreak, or if scarlet fever is suspected (Sauve et al., 2021).</li>
<li><strong>Where rheumatic fever is more common,</strong> as in some northern and Indigenous communities, a swab is considered for any child of 3 or older with a sore throat (Sauve et al., 2021). Crowded housing and poor access to health care raise this risk. Rheumatic fever can damage the heart valves for life.</li></ul>
<p>The order or directive decides. If the signs do not fit, ask before you swab.</p>''') + '''
<p>Do not eat, drink, chew gum, smoke or vape for 30 minutes before either swab (PHO, 2025a, 2026b). If the test is urgent, ask before you delay it for this.</p>
{{fig:throat}}
''' + steps("Table 11.17 Collecting a throat swab (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (True, "<strong>Look for drooling, stridor, or a client who cannot swallow their own saliva</strong> or leans forward to breathe. If you see any, stop, keep them upright, and get help.", "The airway comes before the swab. Pain on swallowing is expected, and is not a reason to stop.", "Indigenous Services Canada (2017); Cheng (2026)"),
  (False, "Clean your hands. Put on a gown if your risk assessment calls for it, then a mask, eye protection and gloves.", "Gagging and coughing are common.", MER + "; " + PHOT),
  (False, "Seat the client with the head tilted back a little. Use a good light. Ask them to say \"aaah\", with the tongue <strong>in</strong>.", "Sticking the tongue out makes it stiff and blocks the view.", MER),
  (False, "Press the front half of the tongue down with the depressor.", "Pressing further back sets off the gag reflex.", MER + "; " + STD),
  (False, "<strong>Rub the swab over one tonsil, the back wall and the other tonsil (<a href=\"#fig-throat\">{{ref:throat}}</a>),</strong> and over any white or red patches.", "Missing one of the three sites is a common error.", "Indigenous Services Canada (2017); " + MER),
  (False, "<strong>Do not touch the tongue, cheeks, teeth or uvula.</strong> If you do, use a new swab.", "Mouth germs hide the one you are looking for.", "Indigenous Services Canada (2017); " + MER),
  (False, "Put the swab into the medium. Close the lid.", "Keeps the specimen usable.", EH + "; " + PHOS),
 (True, "<strong>Label it now, in front of the client.</strong>", "Once it leaves the bedside, nobody can tell whose swab it is.", EH + "; " + PHOS),
 (False, "Bag and send it.", "The specimen is ready for the laboratory.", EH + "; " + PHOS),
  (False, "Remove your PPE, clean your hands, and complete your after-care routine (Section 1.1).", "Protects the next person.", PIP),
 ]) + '''<p class="small">PHO = Public Health Ontario; PIDAC = Provincial Infectious Diseases Advisory Committee.</p>
''' + '''
<h2 id="{ID}-mrsa">Screening swabs for resistant germs</h2>
<p>Hospitals screen some clients on admission for methicillin-resistant <em>Staphylococcus aureus</em> (MRSA). This looks for people who <em>carry</em> the germ, not for infection. Many also screen for vancomycin-resistant enterococci (VRE), carbapenemase-producing bacteria (CPE) and <em>Candida auris</em>, a drug-resistant yeast.</p>
<p><strong>Who is screened for MRSA, VRE and CPE?</strong> Ontario's checklist asks about these (PHO, 2024):</p>
<ul>
<li>a stay in a health care facility outside Canada in the past 12 months</li>
<li>an admission, or more than 12 hours, in any health care facility in the past 12 months</li>
<li>a direct transfer from another facility, or from a unit with an outbreak</li>
<li>a past positive result, or contact with a person who had one of these germs.</li></ul>
<p>Your agency may add other groups. Some answers also mean contact precautions while you wait for the result, so follow the checklist.</p>
<p><strong>Where to swab for MRSA</strong> (PHO, 2024; PIDAC, 2013a):</p>
<ul>
<li><strong>The front of the nose:</strong> one swab for both nostrils, turned in a circle to touch as much of the lining as possible. Just inside, not deep.</li>
<li><strong>The skin around the anus, the perineum or the groin,</strong> with a new swab. Around the anus is preferred.</li>
<li><strong>Any open wounds, and the sites where devices leave the skin,</strong> with a separate swab for each. In newborns, the umbilicus too.</li>
<li><strong>Moisten</strong> each swab first with sterile saline or transport medium. Write the site on every label.</li>
<li><strong>Recent antibiotics or an antimicrobial bath</strong> can hide MRSA.</li>
</ul>
<p><strong>Where to swab for the others</strong> (PHO, 2024):</p>
<ul>
<li><strong>VRE and CPE:</strong> stool, or a rectal swab. Stool is preferred, because it finds more. For CPE, also send urine and swabs of open wounds when they are indicated.</li>
<li><strong><em>Candida auris</em>:</strong> one swab for both armpits and both sides of the groin, and a swab of the front of the nose. This is for clients who were admitted to a facility outside Canada in the past 12 months, who come from a Canadian facility with an outbreak, or who have had it or been exposed to it. Start contact precautions in a private room while you wait.</li></ul>
<p>Explain why you are asking, above all for the swab near the anus. Offer to let the client take it, if your policy allows.</p>
''' + box("life", "nose and throat swabs at every age", '''<ul>
<li><strong>Infants and children:</strong> use a child-sized swab, and a much shorter depth. Have the child sit on the parent's lap, hugged chest to chest or back to chest, with a second person to steady the head. Never swab a drooling child with noisy breathing.</li>
<li><strong>Pregnancy:</strong> the lining of the nose swells and bleeds easily. Be gentle.</li>
<li><strong>Older adults:</strong> they may have no fever. A new cough, confusion or not eating can be the only sign of influenza or COVID-19, so swab early.</li>
<li><strong>Clients with dementia:</strong> explain in short sentences, show the swab, and have someone they trust close by. Do not hold a client down for a swab. Ask about a combined mouth and front-of-nose swab, which can be used instead (PIDAC, 2025a).</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> stridor, drooling or trouble breathing; a nosebleed that has not stopped after 10 minutes of firm pressure; a swab that broke in the nose.</li>
<li><strong>The same shift:</strong> new respiratory symptoms in two or more clients on the unit. Tell infection prevention and control.</li></ul>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("0940 New cough and runny nose since last night, T 37.9 °C, SpO₂ 95% RA. On droplet and contact precautions. Nasopharyngeal swab, R nostril, per respiratory directive. Soft resistance felt, swab rolled and held. Tolerated with watering eyes, no bleeding. Tube labelled and checked with resident, placed in specimen fridge 0950. Roommate has no symptoms. IPAC lead informed. ——— M. Quigley, RPN")

WOUND = skill_open('''<p>Every open wound has bacteria on it. A swab cannot tell you <em>whether</em> a wound is infected. You decide that by looking at the wound and the client. A swab helps the prescriber to choose the right antibiotic <em>after</em> that decision (International Wound Infection Institute [IWII], 2022).</p>''',
 "wound swabs", '''<p>Wiping the surface of an open wound is part of wound care. If the swab goes below the dermis, it is a controlled act, and you need an order, a directive or the authority to initiate wound care. In some settings outside hospitals, competent RNs and RPNs may initiate cleansing, irrigating, probing, debriding, packing and dressing (O. Reg. 275/94, ss. 15, 15.1). Taking a specimen is not named on that list, so check your agency's policy.</p>
<p>The <strong>culture</strong> needs an order or a directive. In hospital, nurses always need an order or directive for controlled acts (CNO, {y:scope}).</p>''',
 ["Swab kit with transport medium, in date (<a href=\"#fig-transport_swab\">{{ref:transport_swab}}</a>). Some laboratories ask for two swabs", "Sterile normal saline (0.9%), at room or body temperature, and what you need to irrigate (Section 15.5)", "Sterile gauze and a new dressing", "Clean gloves, sterile gloves if your policy asks for them, and eye protection for irrigation", "Pain relief, given early enough to work", "Ruler or measuring guide", "Label, requisition and biohazard bag"]) + '''
{{fig:transport_swab}}
<h2 id="{ID}-should">Should this wound be swabbed?</h2>
''' + table("Table 11.18 When to swab a wound, and when not to", ["Swab", "Do not swab"], [
  ("Signs that infection is <strong>spreading</strong>: redness that grows, red streaks, swollen nodes, fever, the client feels ill", "A wound that looks clean and is healing, \"just to check\""),
  ("An infected wound that is <strong>not getting better</strong> with antibiotics", "A shallow ulcer with no signs of infection"),
  ("Signs of <strong>local</strong> infection, or a wound that has stalled, in a client with weak defences, diabetes or poor circulation", "Because there is yellow slough, smell or drainage alone"),
  ("Screening for MRSA, by policy", "Pus that can be drawn up. Ask the prescriber to collect the fluid in a syringe."),
 ], "Sources: IWII (2022); Choosing Wisely Canada (2021). A piece of tissue is better than a swab. Ask about one if the infection is deep, or if bone may be involved.") + '''
<h2 id="{ID}-evidence">Why clean first?</h2>
<p>Many nurses were taught to swab the pus, or to zigzag across the whole wound. Both collect what lives on the surface. Current guidance is to clean first, pick the cleanest living tissue, and press (IWII, 2022). Pressing brings up fluid from below the surface. This is the <strong>Levine technique</strong>.</p>
<p>In a study of 83 chronic wounds, the Levine technique was the most accurate of three swab methods. It scored 0.80 on a scale where 1.0 is perfect (Gardner et al., 2006). In a later study, swabs found everything that the tissue sample found in 73% of wounds (Haalboom et al., 2018). The sources disagree on what this means. The Haalboom study concluded that a biopsy is not usually needed. International consensus still prefers a biopsy, and warns that a swab mostly shows the surface (IWII, 2022). Either way, a swab is useful but not perfect. If the client gets worse while the swab says "no growth", believe the client.</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 11.19 Collecting a wound swab with the Levine technique (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (True, "<strong>Check that there are signs of infection,</strong> and whether antibiotics have started.", "All wounds grow something. Without signs of infection, the result leads to treatment that is not needed.", IW + "; Choosing Wisely Canada (2021)"),
  (False, "Give pain relief, and wait for it to work. Tell the client that you will press, and that it may hurt.", "Pressing is what makes the test work.", IW),
  (False, "Clean your hands, put on clean gloves, and take off the old dressing. Assess and measure the wound (Section 15.3). Take off the gloves and clean your hands. <strong>If you will irrigate, put on a mask and eye protection,</strong> and a gown if splashing is likely. Put on new gloves.", "The old dressing is soiled. Irrigation can splash.", PIP),
  (False, "<strong>Clean the wound with sterile normal saline.</strong> Do not use an antiseptic.", "This washes away surface germs, pus and old drainage. An antiseptic could kill the germs that you want to find.", IW),
  (False, "If there is loose dead tissue, it is removed first by someone who is competent and authorized. Clean again.", "Dead tissue is full of germs that are not causing the infection.", IW),
  (False, "Open the swab. Moisten the tip with sterile saline.", "A wet tip picks up more, and hurts less.", IW),
  (True, "<strong>Choose the cleanest part of the wound bed, where the tissue is red. Not pus, not yellow slough, not black eschar, and not the skin around the wound.</strong>", "The antibiotic is chosen from what grows. Pus and dead tissue can point to the wrong germ.", IW),
  (False, "<strong>Press firmly, and turn the swab over an area of 1 cm² (<a href=\"#fig-levine\">{{ref:levine}}</a>),</strong> hard enough to bring up a little fluid.", "The fluid comes from below the surface, where the infection is.", IW + "; Gardner et al. (2006)"),
  (False, "Put the swab straight into the transport medium without touching anything else. Repeat with a second swab if your laboratory asks for two.", "One is for the Gram stain, and one for the culture.", IW),
  (True, "<strong>Label it now, in front of the client, with the exact site:</strong> \"left heel, outer edge\", not \"foot\".", "A client may have four wounds. The antibiotic depends on which one this is.", IW),
  (False, "Complete the requisition: how long the wound has been there, how deep it is, signs of infection, antibiotics, and diabetes or steroid use.", "The laboratory decides what to look for from what you write.", IW),
  (False, "Put on the new dressing. Send the swab right away. Complete your after-care routine (Section 1.1), and chart.", "Some germs do not survive the trip if it is slow.", IW),
 ]) + '''<p class="small">PIDAC = Provincial Infectious Diseases Advisory Committee.</p>
''' + '''
{{fig:levine}}
<p>Some texts give a set number of seconds for turning the swab. The consensus document that this section follows does not. It goes by the fluid that you bring up.</p>
''' + box("life", "wound swabs at every age", '''<ul>
<li><strong>Children:</strong> give pain relief early, use a distraction, and let a parent hold them. For burns and bites, ask the prescriber first.</li>
<li><strong>Older adults and clients on steroids or chemotherapy:</strong> infection can be quiet. More pain, a wound that has stopped healing, new confusion or high glucose may be the only signs.</li>
<li><strong>Diabetes:</strong> a foot ulcer that you can probe to bone, or that smells and drains, needs urgent review, not only a swab. For an infected foot ulcer, an international guideline prefers a small piece of tissue to a swab (Senneville et al., 2024). Ask the prescriber which one they want. Loss of feeling means that pain is not a reliable sign.</li>
<li><strong>Dark skin:</strong> redness may look purple or darker than the skin around it, or be hard to see. Compare with the other side. Feel for heat, swelling and firmness.</li>
<li><strong>Home and community:</strong> ask when the laboratory picks up, and take the swab as close to that time as you can.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> fever or chills, fast pulse, low blood pressure, new confusion; redness that is spreading quickly; severe pain that does not match how the wound looks; a crackling feel under the skin; black or grey skin.</li>
<li><strong>The same shift:</strong> more drainage, new smell, more pain, or a wound that has grown.</li>
<li><strong>When it arrives:</strong> the culture result, read together with how the wound looks today.</li></ul>
''' + sbar("\"This is Luc Fontaine, RPN with Lakeshore Home Care, about Petronella Vance, date of birth January 11, 1948. The ulcer on her left lower leg is infected, and the redness is spreading.\"",
 "\"She has had the ulcer for 4 months. She has diabetes. She is not on antibiotics, and has no drug allergies.\"",
 "\"The redness reached 2 cm from the edge on Monday and 5 cm today. The wound is hotter and more painful, with new yellow-green drainage. Her temperature is 38.1, pulse 96 and blood pressure 134 over 78.\"",
 "\"I cleaned the wound and took a Levine swab under our directive. She needs to be seen today. Can you see her this afternoon, or should I send her to the emergency department?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1110 L lateral lower leg ulcer 3.2 x 2.5 x 0.3 cm, 80% red tissue, 20% yellow slough, moderate yellow-green exudate. Redness 5 cm from edge, marked with pen; warm, firm. Pain 6/10. Irrigated with 100 mL sterile NS. Swab for C&S from clean red tissue, medial side of wound bed, Levine technique, x 2. Labelled \"L lateral lower leg ulcer\" in front of client. Foam dressing applied. T 38.1 °C. No antibiotics taken. Dr. H. Asante notified 1120, to see client at 1400. Swab to lab 1200. ——— L. Fontaine, RPN")
