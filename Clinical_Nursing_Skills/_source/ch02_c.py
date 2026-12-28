from lib import steps, box, table, doc, sbar, skill_open

DON = skill_open(
 '<p>Personal protective equipment (PPE) puts a barrier between you and blood, body fluids and microorganisms. Putting it on is also called donning. PPE works only if it covers you fully and stays in place. The order matters: each piece goes on so that the next one seals over it, and gloves go on last, over the cuffs of the gown. This is the order in the Public Health Ontario (2024) steps and in the routine practices document of the Provincial Infectious Diseases Advisory Committee (PIDAC, 2025b).</p>',
 "Who does this", '<p>Putting on PPE is not a controlled act and needs no order. You choose it with a point-of-care risk assessment (Section 2.3) or because the sign for additional precautions requires it. Under Ontario law, workers must use the protective equipment their employer requires, and employers must provide it and train them to use it (<em>Occupational Health and Safety Act</em>). If the equipment you need is missing or does not fit, say so before you go in.</p>',
 ["Hand rub", "Isolation gown: long sleeves with cuffs, long enough to cover from neck to mid-thigh, with ties at the neck and waist", "Medical mask, or the N95 respirator you were fit-tested for (Section 2.6)", "Eye protection: goggles, safety glasses with side protection, or a face shield", "Examination gloves in your size, long enough to cover the gown cuff", "Everything you need for the care, so that you do not have to come out for it"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 2.11 Putting on PPE (★ critical step)", [
 (False, "Read the sign, do your risk assessment, and decide which pieces you need. For contact precautions only: gloves, and a gown if your skin or clothes will touch the client or anything around them.", "Too little leaves you exposed. Too much wastes supplies and makes mistakes more likely.", "Public Health Ontario (2024); PIDAC (2025b)"),
 (False, "Outside the room or bed space, take off jewellery, tie back long hair, secure your badge and stethoscope, and gather your supplies.", "Once you are in, you should not adjust, reach or go back out.", "Standard nursing practice"),
 (True, "Clean your hands (Section 2.1).", "Dirty hands contaminate the equipment, your face and the client.", "Public Health Ontario (2024)"),
 (False, "Put on the gown with the opening at the back. Tie it at the neck <strong>and</strong> the waist (<a href=\"#fig-ppe_order\">{{ref:ppe_order}}</a>, 1). It should cover you from neck to mid-thigh, and to the wrists.", "An untied gown slips, gapes and touches surfaces.", "Public Health Ontario (2024); PIDAC (2025b)"),
 (True, "Put on the mask (<a href=\"#fig-ppe_order\">{{ref:ppe_order}}</a>, 2) or N95 respirator. Cover your nose, mouth and chin. Secure the ties, loops or straps, and mould the metal piece to your nose.", "Gaps let in droplets and particles.", "Public Health Ontario (2024); PIDAC (2025b)"),
 (True, "If it is an N95, do a seal check now (Section 2.6).", "You cannot adjust it safely once you are in the room.", "Public Health Ontario (2024); PIDAC (2025b)"),
 (True, "Put on eye protection and adjust it (<a href=\"#fig-ppe_order\">{{ref:ppe_order}}</a>, 3). A face shield should fit over your brow. Put it on over your glasses, if you wear them.", "Splashes reach the eyes from above and from the sides, around ordinary glasses.", "Public Health Ontario (2024); PIDAC (2025b, 2026)"),
 (False, "Put on gloves last (<a href=\"#fig-ppe_order\">{{ref:ppe_order}}</a>, 4). Pull them over the cuffs of the gown.", "No skin shows at the wrist, and your gloves are clean when you reach the client.", "Public Health Ontario (2024)"),
 (False, "Check yourself in a mirror, or ask a colleague to look at you (<a href=\"#fig-ppe_buddy\">{{ref:ppe_buddy}}</a>): ties done, wrists covered, no gaps at the face.", "It is hard to see your own gaps.", "Standard nursing practice"),
 (False, "Go in. Keep your hands away from your face and your equipment. Work from clean to dirty.", "The outside of everything you wear is now treated as contaminated.", "PIDAC (2025b)"),
 (False, "If the mask gets wet or soiled, or a glove tears, stop when it is safe, take the item off correctly, clean your hands and replace it.", "Wet or torn equipment no longer protects you.", "PIDAC (2025b)"),
]) + '''
{{fig:ppe_order}}
{{fig:ppe_buddy}}
''' + box("judge", "You went in with gloves only, and now you need a gown", '''<p>In acute care, you may enter a contact precautions room with gloves and no gown if your skin and clothing will not touch the client or anything around them, for example to set down a meal tray. If plans change and the client needs to be lifted, do not pull a gown on over dirty gloves. Take the gloves off, clean your hands, put on the gown, and then put on fresh gloves (PIDAC, 2025b). In long-term care, community and clinic settings, gloves and a gown are for direct care (PIDAC, 2025b).</p>''') + box("safety", "PPE is for one person and one use", '''<ul>
<li>Do not hang a gown on a hook to wear again. Do not wear it from one client to the next (PIDAC, 2025b).</li>
<li>Do not let a mask hang around your neck, or put it in your pocket (PIDAC, 2026).</li>
<li>Never wear gloves or a gown in the hall, at the desk or on the phone.</li>
</ul>''') + box("life", "How it looks from the bed", '''<ul>
<li><strong>Children:</strong> a person with no face is frightening. Wave through the window or show your face at the door first. Let the child hold a clean mask, and bring only toys that can be cleaned.</li>
<li><strong>Older adults and people with hearing loss:</strong> a mask hides your lips and muffles your voice. Face the client, speak slowly and not louder, check the hearing aid, and write key words down.</li>
<li><strong>People living with dementia:</strong> say who you are each time, and wear a large, clear name tag if your agency has them.</li>
<li><strong>Staff and clients with a latex allergy:</strong> use latex-free gloves, such as nitrile.</li>
<li><strong>Head coverings, beards and hearing aids:</strong> ask occupational health for mask and respirator options that fit you and respect your needs. Tell them early, not at the door of the room.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul>
<li>Equipment that is missing, the wrong size or damaged. Tell the nurse in charge before you go in.</li>
<li>A moment when you were exposed, such as a splash to the eye or a torn glove with blood on your skin (Section 2.8).</li>
</ul>
<h2 id="{ID}-document">Documentation example</h2>
''' + doc("2026-02-17 1030. Morning care given with droplet and contact precautions in place (gown, mask, face shield, gloves). Client states mask makes it hard to hear staff. Hearing aid battery changed; whiteboard used for key points; client repeated plan correctly. ——— A. Student, PN student")

DOFF = skill_open(
 '<p>Taking off personal protective equipment (PPE), also called doffing, is the riskiest part of wearing it. By now the outside is contaminated, you may be tired or in a hurry, and the next thing you touch may be your own face. In one study of medical students who took off PPE marked with a fluorescent lotion, 12 of 27 got the lotion on their skin (John et al., 2017). A fixed order, slow hands and hand hygiene at two points lower the risk. The order below is the one used by Public Health Ontario (2024) and the Provincial Infectious Diseases Advisory Committee (PIDAC, 2025b).</p>',
 "Who does this", '<p>Taking off PPE is not a controlled act and needs no order. If your agency uses a trained observer to read the steps aloud, for example for Ebola or another high-risk infection, follow that person\'s directions and not this table.</p>',
 ["A waste container you can use without touching it, close to the exit (<a href=\"#fig-hamper\">{{ref:hamper}}</a>)", "A laundry hamper, if gowns are reusable", "Hand rub, right where you take the equipment off", "A container for eye protection that will be cleaned and used again"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 2.12 Taking off PPE (★ critical step)", [
 (False, "Finish care, make the client safe, and move to the exit of the room or to the anteroom. Take off everything here, except an N95 respirator.", "Contaminated equipment stays out of the hall. The N95 still protects you from the air in the room.", "PIDAC (2025b); Interior Health (2024)"),
 (False, "<strong>Gloves.</strong> With one gloved hand, grasp the outside of the other glove near the wrist. Peel it off inside out, and hold it.", "Glove to glove: dirty touches dirty.", "PIDAC (2025b)"),
 (False, "Slide your bare fingers <em>inside</em> the cuff of the second glove, and peel it off over the first one (<a href=\"#fig-doff\">{{ref:doff}}</a>). Discard both.", "Skin to skin: clean touches clean.", "PIDAC (2025b); Public Health Ontario (2024)"),
 (False, "<strong>Gown.</strong> Undo the ties.", "Frees the gown.", "PIDAC (2025b); Public Health Ontario (2024)"),
 (True, "Touch only the inside, pull the gown away from your body, and roll it inside out into a bundle. Discard it gently.", "The front and sleeves are contaminated. Shaking the gown spreads what is on it.", "PIDAC (2025b); Public Health Ontario (2024)"),
 (True, "<strong>Clean your hands.</strong>", "You are about to touch things next to your eyes, nose and mouth.", "PIDAC (2025b); Public Health Ontario (2024)"),
 (False, "<strong>Eye protection.</strong> Hold the arms or the headband only. Lift it up and away from your face. Discard it, or place it in the container for cleaning.", "The front is contaminated. The arms and band are treated as clean.", "PIDAC (2025b); Public Health Ontario (2024)"),
 (True, "If you are wearing an N95 in an airborne isolation room, leave the room and close the door <strong>before</strong> you take the respirator off. Use the anteroom if there is one. Clean your hands once the door is closed, before you touch the straps.", "The air in the room may still be infectious. The door handle may be contaminated, and the straps are next to your face.", "Centers for Disease Control and Prevention (n.d.); Interior Health (2024)"),
 (False, "<strong>Mask or N95.</strong> Touch only the ties, loops or straps. Undo the bottom tie first, then the top. Lean forward and let it fall away from your face. Discard it.", "The front is contaminated. The bottom tie goes first so that the mask does not flop down onto your chest.", "PIDAC (2025b); Public Health Ontario (2024)"),
 (True, "<strong>Clean your hands again.</strong>", "The mask has been next to your mouth, and your hands have just touched it.", "PIDAC (2025b); Public Health Ontario (2024)"),
 (False, "Any time you think that your hands touched something contaminated, stop and clean them before the next piece.", "Two points for hand hygiene are the minimum.", "Interior Health (2024)"),
 (False, "Put on fresh equipment for the next client. Report any break in technique.", "Equipment is for one client. A near miss can be fixed.", "PIDAC (2025b); Agency policy"),
]) + '''<p class="small">Source note: No Ontario source was found in December 2026 that says to take the N95 off only after you leave the room and close the door (step 8). A U.S. national poster and a British Columbia health authority sheet are cited instead.</p>
{{fig:doff}}
{{fig:hamper}}
<p>For contact precautions only, the order is gloves, gown, then clean hands (Public Health Ontario, 2024).</p>
''' + box("canada", "Why a poster from another country may look different", '''<p>In the Ontario order, the gown comes off <strong>second</strong>, right after the gloves, and you clean your hands before you touch your eye protection. A widely used American poster gives two other sequences. In the first, the order is gloves, <strong>goggles, gown</strong>, mask, with one hand hygiene step at the end and more if your hands become contaminated (Centers for Disease Control and Prevention [CDC], n.d.). Videos and question banks often use that version.</p>
<p>A Cochrane review found mostly very low certainty evidence on the best way to take PPE off (Verbeek et al., 2020), so this is a matter of agreed practice and not of proof. On an Ontario unit, use the Ontario order, so that your whole team does the same thing.</p>''') + box("deeper", "Practise with something you can see", '''<p>Put a fluorescent lotion or washable paint on your gloves and gown, take everything off, and look for colour on your skin and clothes. In one small study, teaching with fluorescent lotion cut contamination of skin or clothing from 9 of 30 simulations to 1 of 30 (Alhmidi et al., 2016). Ask for this in your skills lab.</p>''') + box("life", "Before you step back", '''<ul>
<li><strong>Children:</strong> settle the child and check the crib or bed rails first. Once your gloves are off, you cannot go back without starting again.</li>
<li><strong>Older adults:</strong> check the call bell, the bed height, water and the toilet <em>before</em> you begin to take off PPE.</li>
<li><strong>Family members and caregivers:</strong> teach them the same order, watch them do it, and remind them to clean their hands.</li>
<li><strong>Home and community:</strong> take off gloves and gown before you leave the client's space, bag them, and clean your hands at the door.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report it at once if blood or body fluid reached your eyes, nose, mouth or broken skin (Section 2.8), if your gown soaked through, or if your respirator slipped while you were in an airborne isolation room. Occupational health decides what follow-up you need.</p>
<h2 id="{ID}-document">Documentation</h2>
<p>Taking off PPE is not charted. If you were exposed, complete an incident report. In the client's health record, chart only facts about the client's care.</p>
''' + doc("Incident report, 2026-02-22 1610. At 1550, while removing face shield after suctioning client in rm 9, front of shield touched my L cheek. Skin intact, no visible fluid. Washed face with soap and water at 1551. Charge nurse N. Haddad, RN, and occupational health informed at 1600. ——— A. Student, PN student")

SEAL = skill_open(
 '<p>An N95 respirator filters at least 95% of very small particles, but only from air that goes <em>through</em> it. Air that leaks around the edge is not filtered. A <strong>fit test</strong> finds the model and size that can seal to your face. A <strong>seal check</strong> is the quick check you do yourself, every single time you put one on, to make sure that it is sealed now. The steps below draw on guidance from Ontario, the Public Health Agency of Canada (PHAC, 2013) and the Canadian Centre for Occupational Health and Safety (CCOHS, 2017).</p>',
 "Who does this", '<p>A seal check is not a controlled act and needs no order. You must be fit-tested and trained first. Fit testing is repeated at least every 2 years, and whenever the respirator model or your physical condition changes in a way that could affect the fit (Provincial Infectious Diseases Advisory Committee [PIDAC], 2025b). Ontario guidance follows the national respirator standard, Canadian Standards Association (CSA) Z94.4-18. Students: carry proof of your fit test. If you have not been fit-tested, do not enter an airborne isolation room.</p>',
 ["The same brand, model and size of N95 that you were fit-tested for", "The manufacturer's instructions for that model", "Hand rub", "A mirror or a colleague", "Eye protection and other equipment, as the precautions require"]) + table("Table 2.13 Fit test and seal check are not the same", ["", "Fit test", "Seal check"], [
 ["Question", "Can this model seal to my face?", "Is it sealed right now?"],
 ["Who does it", "A trained tester, with special equipment or a taste or smell test", "You"],
 ["When", "Before you first use that model, at least every 2 years, and after changes to the model or your body", "Every time you put it on"],
 ["If it fails", "Try another model or size", "Adjust and repeat. If it still leaks, do not go in. Try a new one of the same model and size"]],
 "Sources: PIDAC (2025b); U.S. Occupational Safety and Health Administration (1998).") + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 2.14 Putting on and seal-checking an N95 respirator (★ critical step)", [
 (True, "Check the brand, model and size against your fit-test record (<a href=\"#fig-n95\">{{ref:n95}}</a>, 3). Was your last test within 2 years? Has your weight, your teeth or your face changed?", "A different model, or a changed face, may not seal.", "PIDAC (2025b); CCOHS (2017)"),
 (True, "Be clean-shaven wherever the respirator touches your face.", "Even short hair lets air leak under the edge.", "PHAC (2013); CCOHS (2017)"),
 (False, "Outside the room, clean your hands. If you need a gown, put it on now (Table 2.11).", "You are about to touch the inside of the respirator, and then your face.", "PHAC (2013); Public Health Ontario (2024)"),
 (False, "Inspect the respirator: shell, straps, staples, nose clip and foam (<a href=\"#fig-n95\">{{ref:n95}}</a>, 2). Discard it if it is damaged, wet or dirty.", "A damaged respirator cannot seal.", "CCOHS (2017)"),
 (False, "Place it over your nose and under your chin (<a href=\"#fig-seal\">{{ref:seal}}</a>). Put one strap at the crown of your head and the other at the neck (<a href=\"#fig-n95\">{{ref:n95}}</a>, 1), as the manufacturer shows. Do not cross the straps, and keep hair, earrings and glasses out of the seal.", "Each strap pulls on a different part of the seal.", "PIDAC (2025b); Manufacturer's instructions"),
 (False, "Use both hands to mould the nose piece to the shape of your nose.", "The nose is a common place for leaks.", "Public Health Ontario (2024); Standard nursing practice"),
 (True, "<strong>Do the seal check.</strong> Cover the respirator with both hands, without pushing on it. Breathe out, then breathe in, and feel for air at the nose and edges each time.", "As you breathe out, slight pressure should build up inside. As you breathe in, the respirator should pull in slightly toward your face. Moving air at the edge is a leak, and no later step would find it.", "CCOHS (2017); U.S. Occupational Safety and Health Administration (1998)"),
 (False, "If air leaks at the nose, mould the nose piece again. If it leaks at the edges (<a href=\"#fig-badseal\">{{ref:badseal}}</a>), reposition the respirator and straps. Repeat the check.", "Air takes the easiest way in: through the gap, and not through the filter.", "CCOHS (2017)"),
 (True, "<strong>If you cannot get a seal, do not go in.</strong>", "Without a seal, air comes in through the gap.", "CCOHS (2017)"),
 (False, "Try a new respirator of the same model and size. If that leaks too, ask a fit-tested colleague to go in, and tell the nurse in charge.", "The first one may be damaged. If a second one leaks, your fit may have changed, and you need a new fit test.", "PIDAC (2025b); Standard nursing practice"),
 (False, "Put on eye protection and gloves as required, and then enter.", "Eye protection must not break the seal. Check again if you move the respirator.", "Public Health Ontario (2024)"),
 (True, "In the room, do not touch or adjust the front. If it slips, gets wet or soiled, or becomes hard to breathe through, leave and replace it.", "A broken seal or a wet filter does not protect you.", "PHAC (2013); Interior Health (2024)"),
 (True, "Leave the room, close the door and clean your hands <strong>before</strong> you take it off (Section 2.5). Discard it, and clean your hands again.", "The air in the room may still be infectious.", "Interior Health (2024); PHAC (2013)"),
]) + '''
{{fig:seal}}
{{fig:n95}}
''' + box("deeper", "A seal check does not replace a fit test", '''<p>It is easy to believe that if it feels sealed, it fits. In a small laboratory study, seven people judged the fit of several respirators by checking them, and then had a machine measure the fit. Their own checks matched the measurements poorly, and most of the N95 models did not fit them well enough (O'Kelly et al., 2021). The check catches a respirator that is on badly. It cannot tell you that you are wearing the right model. You need both.</p>''') + '''
{{fig:badseal}}
''' + box("safety", "Never put an N95 on a client", '''<p>An N95 makes breathing harder, and a person who is already short of breath may not cope. Clients on airborne or droplet precautions wear a <strong>medical mask</strong> when they leave the room, if they can tolerate it (PIDAC, 2025b). Never put a mask on a child under 2, or on anyone who cannot take it off without help (Public Health Ontario, 2026).</p>''') + box("life", "When your body or your client changes the plan", '''<ul>
<li><strong>Pregnancy, weight change, dental work, new dentures or facial surgery:</strong> ask for a new fit test.</li>
<li><strong>Asthma, heart disease, anxiety or a fear of closed spaces:</strong> tell occupational health before your fit test. There are other kinds of respirators.</li>
<li><strong>Beards kept for religious or cultural reasons, and head coverings:</strong> ask about a powered air-purifying respirator with a loose hood, which does not need a seal to the face.</li>
<li><strong>Children and family members of clients in airborne isolation:</strong> visiting is usually limited to essential people. Follow your agency's rules on what they wear.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul>
<li>Your model is not in stock. Do not use a different one. Ask for another nurse who is fit-tested for what is available.</li>
<li>Your respirator slipped, or you were in the room without one. Leave, then tell the nurse in charge and occupational health the same day.</li>
</ul>
<h2 id="{ID}-document">Documentation</h2>
<p>Your fit test is recorded by your employer or school, not in a client's record. The seal check is not charted. If you could not enter a room, chart who gave the care.</p>
''' + doc("2026-02-27 0740. Assigned to client on airborne precautions. My fit-tested respirator model not available on unit. Charge nurse N. Haddad, RN, informed; client care reassigned to P. Lindqvist, RPN, fit-tested for model in stock. ——— A. Student, PN student")
