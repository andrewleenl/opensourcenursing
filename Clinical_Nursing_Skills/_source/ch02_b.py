from lib import steps, box, table, doc, sbar, skill_open

RUB = skill_open(
 '<p>Alcohol-based hand rub (ABHR) kills most microorganisms on your hands in seconds. When your hands are not visibly soiled, it is the first choice in health care: it works better than washing, even with antibacterial soap, and it is easier on the skin (Provincial Infectious Diseases Advisory Committee [PIDAC], 2014). The skill is in two things: doing it at the right moments, and covering every part of both hands.</p>',
 "Who does this", '<p>Hand hygiene is not a controlled act and needs no order. Everyone does it: RNs, RPNs, students, physicians, visitors and clients. If you see a colleague miss a moment, a quiet reminder protects the client. Accept the same reminder with thanks.</p>',
 ["Hand rub with 70% to 90% alcohol, in a dispenser at the point of care or a bottle you carry", "Clean, dry hands with short natural nails", "Hand moisturizer supplied or approved by your agency"]) + '''
<h2 id="{ID}-moments">When: the 4 Moments</h2>
{{tab:moments}}
<p>Clean your hands before you touch the client or their environment, before an aseptic procedure, after a risk of exposure to body fluid, and after you touch the client or their environment (PIDAC, 2014). Also clean them when you move from a contaminated part of the body to a clean one, before you prepare or give medication or food, and after personal activities such as using the toilet.</p>
<p>The client's environment counts even if you did not touch the client. Silencing a pump or moving a table needs Moments 1 and 4. In home care, the whole home is the client's environment (PIDAC, 2014).</p>
<h2 id="{ID}-prepare">Prepare your hands before your shift</h2>
''' + table("Table 2.3 Hands that can be cleaned well", ["Item", "What to do", "Why"], [
 ["Nails", "Natural, clean and short. They should not show past the end of the finger", "Long nails hold more microorganisms and can pierce gloves"],
 ["Nail polish", "Best without. If worn, it must be fresh, with no chips", "Chipped polish, or polish worn longer than 4 days, can hold microorganisms that washing does not remove"],
 ["Artificial or gel nails, extensions, nail art", "Do not wear them to give care", "They are harder to clean and have been linked to outbreaks"],
 ["Rings and bracelets", "Take them off. If your agency allows a ring, wear one smooth band only", "Jewellery hides microorganisms and can tear gloves"],
 ["Watch and long sleeves", "Push them up above the wrist, or take the watch off", "Your wrists need to be cleaned too"]],
 "Sources: PIDAC (2014, 2026). Agency rules may be stricter.") + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 2.4 Hand hygiene with alcohol-based hand rub (★ critical step)", [
 (True, "Look at both hands. Use hand rub only if you see no dirt, blood or body fluid, and your hands are dry. If they are soiled, wash them (Section 2.2).", "Alcohol does not clean off soil. Water left on your hands dilutes the alcohol.", "PIDAC (2014)"),
 (False, "Remove hand and arm jewellery, and push your sleeves and watch above your wrists.", "The rub must reach all the skin.", "PIDAC (2014)"),
 (False, "Put one to two full pumps into one palm (<a href=\"#fig-pump\">{{ref:pump}}</a>). Use enough to keep your hands wet for at least 15 seconds of rubbing.", "If your hands dry sooner, you did not use enough.", "PIDAC (2014)"),
 (False, "Rub your palms together, then spread the product over both hands (<a href=\"#fig-rubsteps\">{{ref:rubsteps}}</a>).", "Covers the largest surfaces first.", "PIDAC (2014)"),
 (False, "Rub the fingertips and nails of each hand in the other palm.", "Fingertips touch the most, and are among the areas most often missed.", "PIDAC (2014)"),
 (False, "Rub the base of each thumb, and the whole thumb, with the other hand.", "Thumbs are often missed.", "PIDAC (2014)"),
 (False, "Rub the back of each hand, and between the fingers.", "These are also often missed.", "PIDAC (2014)"),
 (True, "Keep rubbing until your hands are completely dry. This takes at least 15 seconds.", "The alcohol needs contact time to work.", "PIDAC (2014)"),
 (False, "Wait until your hands are fully dry before you touch the client, equipment or gloves.", "Wet product has not finished working. Alcohol can also burn, a rare but real danger near oxygen.", "PIDAC (2014)"),
 (False, "Go straight to the client or the task. If you touch something else on the way, such as a phone, a curtain or your own face, clean your hands again.", "Anything you touch can contaminate clean hands.", "Standard nursing practice"),
 (True, "Clean your hands again at the next moment, and every time you take off gloves.", "Gloves can leak, and hands are easily contaminated as gloves come off.", "PIDAC (2014, 2025b)"),
]) + '''
{{fig:pump}}
{{tab:missed}}
{{fig:rubsteps}}
<p>You will see different times on different posters. Some charts from other countries ask for 30 seconds or more. Ontario's number is a <em>minimum</em> of 15 seconds, and the real end point is dry hands (PIDAC, 2014). Nobody needs a stopwatch. Use enough product, cover everything, and rub until dry. <a href="#fig-agar">{{ref:agar}}</a> shows why the method matters: an unwashed, a washed and a disinfected hand touched the same plate.</p>
{{fig:agar}}
''' + box("safety", "Gloves do not replace clean hands", '''<p>Clean your hands <strong>before</strong> you put gloves on for an aseptic task, and <strong>every time</strong> you take gloves off. Never wash gloves or use them again (PIDAC, 2014, 2025b). Wearing the same gloves from one task to the next spreads microorganisms just as bare hands do, and it feels safe, which makes it worse.</p>''') + box("deeper", "Three common worries about hand rub", '''<ul>
<li><strong>"It stings, so I must be allergic."</strong> Stinging usually means that the skin is already damaged, often by too much soap and water. Hand rub is less irritating than washing. Moisturize, and see occupational health if it goes on (PIDAC, 2014).</li>
<li><strong>"It will get into my blood."</strong> Frequent use in health care does not raise blood alcohol (PIDAC, 2014).</li>
<li><strong>"My faith does not allow alcohol."</strong> The PIDAC document reports that a board of Muslim scholars accepted hand rub for this use (PIDAC, 2014). A person's own beliefs still matter. Ask, offer soap and water to a client who prefers it, and speak with your instructor if it affects your own practice.</li>
</ul>''') + box("life", "Helping clients clean their hands", '''<ul>
<li><strong>Every client:</strong> clients' own hand hygiene is important and often forgotten (PIDAC, 2014). Offer it before meals, after the toilet and before they leave the room. Bring the product to people who cannot get to it.</li>
<li><strong>Children:</strong> make it a game, rub together, and supervise. Keep hand rub where young children cannot drink it.</li>
<li><strong>Older adults:</strong> stiff hands may not open or reach every surface. Help gently, finger by finger, and look at the skin as you go. Thin, dry skin needs moisturizer.</li>
<li><strong>Clients who are confused or who misuse alcohol:</strong> a bottle left at the bedside may be swallowed. Assess the risk and follow agency policy.</li>
<li><strong>Home and community:</strong> carry your own hand rub, and use it at the door and at each moment.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul>
<li>Cracked, bleeding, weeping or very sore skin on your own hands. About 3 in 10 health care providers report hand dermatitis. Broken skin hurts, is harder to clean, and lets microorganisms in. See occupational health early (PIDAC, 2014).</li>
<li>An empty or broken dispenser. Report it and use another one now.</li>
</ul>
<h2 id="{ID}-document">Documentation</h2>
<p>You do not chart your own hand hygiene. Chart teaching that you gave to a client or family.</p>
''' + doc("2026-02-04 1140. Taught client and daughter to use hand rub before meals and after toilet: 2 pumps, cover fingertips and thumbs, rub until dry. Both showed correct technique. Daughter reports client cannot reach dispenser from chair; small bottle placed on overbed table. ——— A. Student, PN student")

WASH = skill_open(
 '<p>Washing with soap and running water lifts soil and microorganisms off the skin so that they can be rinsed away. You need it when your hands are visibly soiled, because hand rub cannot remove dirt, blood or body fluid (Provincial Infectious Diseases Advisory Committee [PIDAC], 2014). The time you spend lathering and the way you dry your hands matter as much as the soap.</p>{{fig:sink}}',
 "Who does this", '<p>Hand washing is not a controlled act and needs no order. The decision between soap and hand rub is yours, every time. Follow your agency\'s policy for clients with <em>Clostridioides difficile</em> (<em>C. difficile</em>), because policies differ.</p>',
 ["A sink used only for hand washing, with warm running water", "Liquid or foam soap in a dispenser. Plain soap is enough for routine care", "Paper towels", "A waste container you can use without touching it", "Hand moisturizer supplied or approved by your agency"]) + '''
<h2 id="{ID}-which">Choosing the right method</h2>
''' + table("Table 2.6 Soap and water, or hand rub?", ["Situation", "Use", "Notes"], [
 ["Hands visibly soiled", "Soap and water", "If there is no running water, wipe off the soil with a moist towelette, then use hand rub"],
 ["Hands look clean, any of the 4 Moments", "Hand rub", "Not both. Hand rub straight after washing irritates the skin"],
 ["Care of a client with <em>C. difficile</em>", "Soap and water <strong>if a staff hand washing sink is immediately available</strong>. If not, hand rub", "Never use the client's own sink, because it will recontaminate your hands"],
 ["Norovirus, hands not visibly soiled", "Hand rub with at least 70% alcohol, or soap and water, as your agency directs", "Alcohol of 70% to 90% inactivates norovirus"]],
 "Sources: PIDAC (2013, 2014, 2026).") + box("safety", "What about C. difficile?", '''<p>You may have been taught, "Never use hand rub for <em>C. difficile</em>." The Ontario guidance is more careful than that. <em>C. difficile</em> forms tough spores, and in theory soap and water is better at removing them. But washing helps only if a proper staff sink is right there. Walking down a hall with unclean hands to find one is worse. So: use the staff sink if it is immediately available, and hand rub if it is not (PIDAC, 2013, 2014). Either way, <strong>wear gloves</strong>. Gloves keep your hands cleaner, and have been shown to reduce the spread of <em>C. difficile</em> (PIDAC, 2013).</p>
<p>Your agency may tell you to wash every time. If so, follow its policy.</p>''') + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 2.7 Hand washing with soap and water (★ critical step)", [
 (True, "Decide that washing is needed, and go to a staff hand washing sink (<a href=\"#fig-sink\">{{ref:sink}}</a>). Do not use the client's sink or a sink where equipment or fluids are emptied.", "A contaminated sink puts microorganisms back on your hands.", "PIDAC (2013, 2026)"),
 (False, "Remove hand and arm jewellery, and push your sleeves and watch above your wrists. Keep your uniform away from the sink.", "Wet sleeves and uniforms carry microorganisms.", "PIDAC (2014); Standard nursing practice"),
 (False, "Wet your hands with warm water, not hot or cold.", "Hot and cold water dry the skin.", "PIDAC (2014)"),
 (False, "Apply liquid or foam soap. Do not use bar soap, except a bar that belongs to one client for their own use.", "Shared, wet bar soap can carry microorganisms.", "PIDAC (2014)"),
 (True, "Lather all surfaces vigorously for at least 15 seconds.", "It takes at least 15 seconds of friction to remove the bacteria you have picked up.", "PIDAC (2014)"),
 (False, "Give extra attention to fingertips, between the fingers, the backs of the hands and the base of the thumbs.", "These are the areas most often missed.", "PIDAC (2014)"),
 (False, "Rinse well with a rubbing motion until no soap is left.", "Soap left on the skin dries and cracks it.", "PIDAC (2014)"),
 (False, "Blot your hands completely dry with paper towel. Pat, do not scrub.", "Hard rubbing damages skin. Gloves go on badly over damp hands, and damp skin gets sore under them.", "PIDAC (2014); Standard nursing practice"),
 (True, "Use a paper towel to turn off the tap, unless it is hands-free.", "You turned the tap on with dirty hands.", "PIDAC (2014)"),
 (False, "Drop the towel in the waste without touching the container.", "Keeps your clean hands clean.", "Standard nursing practice"),
 (False, "Do not add hand rub straight after washing.", "It adds irritation.", "PIDAC (2014)"),
 (False, "Use moisturizer regularly, such as at breaks and after your shift.", "Healthy skin is easier to clean.", "PIDAC (2014)"),
]) + '''
{{fig:washsteps}}
<p>Some public posters say 20 seconds, and <a href="#fig-washsteps">{{ref:washsteps}}</a> says 15 to 20. Ontario's health care guidance is <em>at least</em> 15 seconds of lathering, not counting wetting and rinsing (PIDAC, 2014). Longer is fine. Shorter is not.</p>
''' + box("life", "Adapting hand washing", '''<ul>
<li><strong>Children:</strong> test the water first, use a step stool, and stay with the child. A short song helps them to keep lathering.</li>
<li><strong>Older adults and people with less feeling in their hands:</strong> check the water temperature for them, because they may not feel a burn.</li>
<li><strong>Clients on contact precautions:</strong> offer soap and water after the toilet and before meals, especially with diarrhea.</li>
<li><strong>Home and community:</strong> carry hand rub and moist towelettes. Public Health Ontario (2025a) tells home care staff not to use the client's sink, soap or other hand products. If your hands are soiled and you have no other place to wash, wipe the soil off with a towelette, and then use hand rub.</li>
<li><strong>Where tap water is not safe:</strong> in December 2026, 37 First Nations communities still had a long-term drinking water advisory (Indigenous Services Canada, 2026). Ask what the advisory covers before you plan a wash, mouth care or hand washing with the client. Bring towelettes, hand rub and safe water.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul>
<li>A hand washing sink with no soap or towels, or one that is being used to empty fluids or store supplies.</li>
<li>Broken or irritated skin on your hands. See occupational health before it gets worse.</li>
<li>Two or more clients, or staff, with new vomiting or diarrhea. This may be the start of an outbreak. Tell the nurse in charge and infection prevention and control right away.</li>
</ul>
<h2 id="{ID}-document">Documentation example</h2>
''' + doc("2026-02-08 1310. New loose stool x1 (brown, watery, about 200 mL). Contact precautions started 1300: sign posted, gown and gloves at door, dedicated commode. Assisted client to sink in room to wash hands with soap and running water. Client understands to ask for help to wash hands after each use of commode. Charge nurse N. Haddad, RN, and infection prevention and control (IPAC) informed 1305. ——— A. Student, PN student")

PCRA = skill_open(
 '<p>A point-of-care risk assessment (PCRA) is a quick set of questions you ask yourself before every contact with a client or their environment: What am I about to do? What could I be exposed to? What do I need to stop it? It takes a few seconds. It is how routine practices, the basic precautions used with every client, become the right precautions for <em>this</em> task with <em>this</em> person (Provincial Infectious Diseases Advisory Committee [PIDAC], 2025b).</p>',
 "Who does this", '<p>The risk assessment is not a controlled act and needs no order. It is your own professional judgment, and no one can do it for you. You may always choose more protection than a sign requires if your assessment supports it. You may not choose less than the sign requires.</p>',
 ["Hand rub at the point of care", "Gloves in your size, gowns, medical masks and eye protection, close by", "A sharps container, if you will use a sharp", "A waste container and a laundry hamper", "Tissues, masks and hand rub for the client"]) + '''
<h2 id="{ID}-questions">The questions</h2>
{{tab:pcra}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 2.9 Point-of-care risk assessment and routine practices (★ critical step)", [
 (False, "Read the health record, the handover and any sign on the door.", "Known infections and test results tell you part of the risk, but not all of it.", "PIDAC (2025b)"),
 (False, "Before each contact, think through the task. How much contact will there be with blood, body fluids, secretions, excretions, mucous membranes or broken skin?", "The task decides the exposure. The same client may need nothing for one task and a full set for the next.", "PIDAC (2025b)"),
 (False, "From the doorway, look at and listen to the client. Is there a new cough, fever, diarrhea, vomiting, rash or draining wound? Can the client follow directions and cover a cough? Ask about recent travel, contact with someone who is sick, and any outbreak.", "Symptoms are your warning when there is no diagnosis yet. Travel or contact may point to measles, tuberculosis or a new virus.", "PIDAC (2025a, 2025b)"),
 (True, "Hands at risk? Plan for gloves (<a href=\"#fig-glovetypes\">{{ref:glovetypes}}</a>).", "Gloves are for contact with blood, body fluids, secretions, excretions, mucous membranes, broken skin and contaminated items.", "PIDAC (2025b)"),
 (True, "Eyes, nose or mouth at risk, or within 2 metres of a coughing client? Plan for a mask <strong>and</strong> eye protection (together, facial protection).", "The mucous membranes of the face are a way in. Your own glasses do not count as eye protection.", "PIDAC (2025b)"),
 (False, "Skin or clothing at risk? Plan for a long-sleeved gown.", "Keeps your arms and uniform clean.", "PIDAC (2025b)"),
 (True, "Symptoms that could mean an infection? Start additional precautions now (Section 2.7).", "Waiting for a laboratory result gives the infection time to spread.", "PIDAC (2025b)"),
 (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care. You have done its risk assessment. Clean your hands and put on what you chose (Section 2.4) when the routine says so.", "Section 1.1"),
 (False, "Set up the space before you start, with the sharps container and waste within reach.", "You cannot fetch something with contaminated gloves on.", "PIDAC (2025b); Standard nursing practice"),
 (False, "Offer a coughing client tissues, a way to clean their hands, and a mask if they can tolerate it. Never put a mask on a child under 2, or on anyone who cannot take it off without help.", "Stopping droplets at the source protects everyone in the room.", "PIDAC (2025b); Public Health Ontario (2026)"),
 (True, "Reassess as you work. Change gloves and clean your hands when you move from a dirty site to a clean one, and take gloves off as soon as the task is done.", "Contaminated gloves spread microorganisms to the client, the equipment and you.", "PIDAC (2025b)"),
 (False, "Clean and disinfect shared equipment, such as a blood pressure cuff or glucose meter, before the next client.", "Equipment carries microorganisms between clients just as hands do.", "PIDAC (2025b)"),
 (False, "Complete the after-care routine (Section 1.1). Report new symptoms, and document.", "The next person needs to know what you found.", "PIDAC (2025b)"),
]) + '''
<h2 id="{ID}-shared">Cleaning a shared item between clients</h2>
<p>A quick swipe is not enough. A disinfectant works only on a clean surface, and only if it has time to act. These steps are for items that touch intact skin, such as a blood pressure cuff, stethoscope, oximeter probe, skin or ear thermometer with a new cover, scale, wheelchair or walker, and for pumps and poles (PIDAC, 2026):</p>
<ol>
<li><strong>Do it right after use</strong>, before the item goes back on the shelf or to the next client. Put on gloves if the item is soiled or the product label says so.</li>
<li><strong>Clean first.</strong> Wipe off anything that you can see. Some products clean and disinfect in one step. The label tells you.</li>
<li><strong>Disinfect, and keep the surface wet for the contact time on the label.</strong> A wipe can dry too soon. If it does, use another one.</li>
<li><strong>Finish as the label says.</strong> Some products must be rinsed or wiped off with water. Let the item dry before you use it.</li>
<li>Take off your gloves, and clean your hands.</li>
</ol>
<p>Use a product that your agency supplies and that the maker of the item allows. Hand rub is for skin, and is not a surface disinfectant (PIDAC, 2026). After a client with <em>C. difficile</em>, use a sporicide (Section 2.7). Items that touch mucous membranes or broken skin need more than this. Send them for reprocessing, or throw them out if they are for single use.</p>
<p><strong>A glucose meter</strong> may carry blood that you cannot see. Give each client their own if you can. Share only a meter that its maker allows to be used for more than one client. If the label says that it is for one person, or the maker does not say how to disinfect it between clients, <strong>do not share it</strong>. If you do share one, wear gloves, and clean and disinfect it after every use, as the maker directs. Never share a lancing device (PHAC, 2013; PIDAC, 2026).</p>
<p><strong>Clean up a spill of blood or body fluid</strong> right away, and keep people off the area until it is dry. Put on gloves, and add a gown, a mask and eye protection if it could splash. Wipe up the spill with disposable towels. Disinfect the whole area for the time on the label, and wipe it again. Take off your gloves, and clean your hands (PIDAC, 2026).</p>
<h2 id="{ID}-examples">What would you wear?</h2>
''' + table("Table 2.10 Matching protection to the task, for a client with no signs of infection", ["Task", "Gloves", "Mask and eye protection", "Gown"], [
 ["Taking blood pressure on healthy skin", "No", "No", "No"],
 ["Helping with a wash, skin intact", "No, except for genital area and broken skin", "No", "No"],
 ["Emptying a urinary drainage bag", "Yes", "If splashing is likely", "If splashing is likely"],
 ["Cleaning up stool", "Yes", "If splashing is likely", "If clothing may be soiled"],
 ["Suctioning the mouth", "Yes", "Yes", "If spraying or soiling is likely"],
 ["Open deep suctioning of the airway", "Yes", "Yes. An N95 in place of the mask if your risk assessment or your agency says so", "Yes"],
 ["Mouth care for a client who may cough or spit", "Yes", "Yes", "If clothing may be soiled"]],
 "These are examples that apply the questions from PIDAC (2025b). The row on deep suctioning is from PIDAC (2025a): do it in a single room with the door closed whenever you can (Section 2.7). Your own assessment at the bedside comes first. New diarrhea or a new cough also means additional precautions.") + '''
{{fig:glovetypes}}
''' + box("judge", "More gloves are not more safety", '''<p>It is tempting to put on gloves for everything. Gloves are not needed for contact with healthy, intact skin, such as taking a blood pressure, bathing or dressing a client (PIDAC, 2025b). Gloves worn "just in case" are often worn too long, and they travel from the client to the curtain, the keyboard and the next task. They can also make a person feel untouchable. Use them when the assessment says so, and take them off as soon as the need ends.</p>''') + box("life", "The same questions, different answers", '''<ul>
<li><strong>Infants and toddlers:</strong> expect splashes. Diapers, spit-up, drool and sudden movement all raise the risk. Coughs are harder to contain, so plan for face protection sooner.</li>
<li><strong>Older adults:</strong> infection may show as new confusion, a fall or poor appetite, with no fever. Do not wait for a fever to think about precautions.</li>
<li><strong>Clients who are confused, frightened or in withdrawal:</strong> sudden movement makes sharps and splashes more dangerous. Get help, and protect your face.</li>
<li><strong>Home and community:</strong> bring your supplies with you and ask about symptoms by phone before you visit.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report new symptoms that may mean an infection as soon as you see them, along with the precautions you have already started.</p>
''' + sbar("\"This is Amara Boateng, RPN, on 3 East, about Mr. Viktor Petrenko in room 12. He has a new cough and a temperature of 38.6 °C.\"",
 "\"He is 77 and was admitted 4 days ago with heart failure. He shares the room with one other client. His wife visited on Tuesday with a cold.\"",
 "\"He is short of breath when he talks. His heart rate is 102, and his respirations are 24. Oxygen saturation is 92% on room air. I am worried about a respiratory infection.\"",
 "\"I have started droplet and contact precautions and given him a mask. Would you come and assess him, and tell me whether to collect a swab? I will call infection control about his roommate.\"") + '''
<h2 id="{ID}-document">Documentation example</h2>
''' + doc("2026-02-13 1425. New productive cough since 1200. Short of breath when speaking. T 38.6 °C, HR 102, RR 24, SpO₂ 92% RA. Droplet and contact precautions started at 1415; mask, tissues and hand rub given. Client understands reason for precautions. Dr. L. Osman and infection prevention and control (IPAC) notified at 1420. Dr. Osman to assess by 1445; swab ordered. IPAC to follow up exposed contacts. ——— A. Boateng, RPN") + '''
<p>The roommate's exposure and move are charted in his own record, and not here. One client's health information never goes in another client's record.</p>'''
