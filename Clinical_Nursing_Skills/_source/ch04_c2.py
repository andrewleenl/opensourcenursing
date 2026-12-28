from lib import steps, box, table, doc, sbar, skill_open

NPI = "NPIAP et al. (2026)"
HCA = "Christianson &amp; Morris (2024)"
WC = "Norton et al. (2025)"

EYES = skill_open(
 '<p>A client who cannot see or hear well can become isolated, confused and unsafe. Two minutes spent cleaning glasses and checking a hearing aid battery can do more for a client\'s safety than many other tasks. This skill covers cleaning the eyes and outer ears, and caring for glasses, an artificial eye and hearing aids.</p>{{fig:glasses}}',
 "Order, authority and limits", '<p>Cleaning the eyes and the <em>outer</em> ear is not a controlled act and needs no order. Putting an instrument, hand or finger beyond the external ear canal <strong>is</strong> a controlled act (CNO, {y:scope}). Softening wax with drops, and irrigating the ear, are separate skills that need an assessment and, where it applies, an order. In Ontario long-term care homes, staff must help residents to use glasses, hearing aids and other personal aids, and must label them within 48 hours of admission (O. Reg. 246/22, s. 41).</p>',
 ["Two or more clean washcloths or soft pads", "Warm water, with no soap for the eyes", "Towel", "Clean gloves, for drainage or an artificial eye", "Lens cleaner or mild soap, and a soft lens cloth", "Labelled glasses case", "For contact lenses: lens case marked left and right, and lens solution", "For hearing aids: soft dry cloth, the small brush and wax loop that came with them, spare batteries or charger, labelled case", "For an artificial eye: mild soap or baby shampoo, small bowl, towel, suction cup if the client uses one"]) + '''
{{fig:eye_prosthesis}}
<h2 id="{ID}-steps">Steps: eyes, glasses and an artificial eye</h2>
''' + steps("Table 4.15 Caring for the eyes (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Ask about contact lenses, glasses, an artificial eye, eye drops and recent eye surgery.", "After eye surgery, follow the surgeon's instructions. Pressure can cause harm.", "Standard nursing practice"),
 (False, "<strong>Contact lenses:</strong> help the client to take them out before eye care, and whenever the client becomes drowsy. Store them in lens solution, never in water, in a case marked left and right. If a lens will not come out, leave it in place, and report it.", "A client who is drowsy cannot care for a lens or tell you that it hurts. Tap water must not touch a lens.", "VISION Research Unit (n.d.); Health Canada (2004)"),
 (False, "Look at the lids, lashes and eyes for redness, swelling and drainage. Put on gloves if there is drainage.", "Some eye infections spread easily on hands and cloths.", "PIDAC (2025b)"),
 (False, "Wet a cloth with warm water only. Wipe once from the inner corner to the outer corner with light pressure.", "Soap stings. This direction carries drainage away from the tear duct and the other eye.", "AHS (2024c)"),
 (False, "Use a clean part of the cloth for each stroke, and a separate part for the other eye. If one eye looks infected, clean it last, with its own cloth.", "Stops spread from one eye to the other.", "AHS (2024c); Canadian Paediatric Society (2019)"),
 (False, "Soften dried crusts with a warm, wet cloth over the closed eye for a few minutes. Do not scrub or pick. Take off your gloves, if you wore them, and clean your hands.", "Pulling crusts off removes lashes and damages skin. Clean hands keep drainage off the glasses.", HCA + "; PIDAC (2025b)"),
 (False, "<strong>Glasses:</strong> rinse the lenses, clean them with lens cleaner or mild soap, and dry with a soft cloth (<a href=\"#fig-glasses\">{{ref:glasses}}</a>). Do not use paper towel. Put them on the client, or in the labelled case within reach.", "Grit and paper scratch lenses. A client in bed cannot use glasses that are in a drawer.", "Standard nursing practice"),
 (False, "<strong>Artificial eye (<a href=\"#fig-eye_prosthesis\">{{ref:eye_prosthesis}}</a>), only if it needs cleaning:</strong> clean your hands and put on clean gloves. Ask how the client does it. Work over a towel or bowl. Pull the lower lid down, and lift out the lower edge, or use a suction cup.", "The eye can break or chip if it falls. It is not taken out every day unless the client does so. The socket is a mucous membrane.", "Memorial Sloan Kettering Cancer Center (2025); PIDAC (2025b)"),
 (False, "Wash it with mild soap or baby shampoo, and rinse it well. <strong>Never use alcohol.</strong> Slide the top under the upper lid, and then pull the lower lid down and over the edge.", "Alcohol damages the surface. Soap left on it irritates the socket.", "Memorial Sloan Kettering Cancer Center (2025)"),
 (False, "Complete the after-care routine (Section 1.1), with glasses and call bell within reach.", "Prevents falls.", "Standard nursing practice"),
]) + '''
<h2 id="{ID}-ears">Steps: ears and hearing aids</h2>
''' + steps("Table 4.16 Caring for the ears and hearing aids (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Ask which ear the client hears best with, and whether they wear hearing aids. Speak facing them, in good light. If hearing aids are missing, look for them now.", "Lip-reading and face-to-face speech help. A lost hearing aid can take weeks to replace.", "Standard nursing practice"),
 (False, "Clean and dry your hands. Say that you will take the hearing aids out, because the client will hear less without them. Ask the client to take each one out, or help: turn it off, and ease it out by the mould or body, never by the tubing or wire. Put it in the labelled case.", "Water ruins the electronics, so the aid comes out before you wash. Pulling on the tubing or wire can break it.", "AHS (2024b), for clean hands, water and the case; standard nursing practice"),
 (False, "Wash the outer ear and the skin behind it with a damp cloth over your finger. Dry it. Look behind the ear for sores from tubing, masks or glasses.", "Skin behind the ear often breaks down under medical devices.", HCA + "; " + NPI),
 (True, "<strong>Put nothing into the ear canal (<a href=\"#fig-ear_anatomy\">{{ref:ear_anatomy}}</a>):</strong> no cotton swab, hairpin or corner of a cloth. Wipe away only the wax that you can see outside the opening.", "Swabs push wax deeper, and can injure the canal or eardrum.", "Schwartz et al. (2017); AHS (2024a)"),
 (False, "Wash and dry your hands. Check that the hearing aid is off, and hold it over a soft towel.", "Moisture harms it. A dropped aid lands safely.", "AHS (2024b)"),
 (False, "Wipe it with a soft <strong>dry</strong> cloth. Clear wax from the opening with the brush or wax loop. Never use water, alcohol or a pin on the aid.", "Water ruins the electronics.", "AHS (2024b); standard nursing practice"),
 (False, "Check the battery or charge (<a href=\"#fig-hearing_aid\">{{ref:hearing_aid}}</a>): turn the aid on and cup your hand around it. It should whistle.", "A weak or silent aid may only need a battery, a charge or cleaning.", "AHS (2024b)"),
 (False, "Turn the volume down, and check left from right (often blue for left, red for right). Put it in gently, turn it on, and adjust the sound with the client.", "Putting in a loud aid hurts. An aid in the wrong ear does not fit.", "Standard nursing practice"),
 (False, "Keep hearing aids out of water, hair spray and perfume. Take them out before a bath. When they are out, put them in the labelled case or charger (<a href=\"#fig-hearing_charger\">{{ref:hearing_charger}}</a>), never in a tissue or a pocket.", "Prevents damage and loss.", "AHS (2024b)"),
 (True, "Store and throw out batteries where no child or confused client can reach them. If one may have been swallowed, send the person to the nearest emergency department <strong>at once</strong>.", "A button battery can burn through tissue in as little as 2 hours.", "Health Canada (2024)"),
 (False, "Complete the after-care routine (Section 1.1). Chart which aids the client has.", "Proves what was there if one goes missing.", "Standard nursing practice"),
]) + '''
{{fig:ear_anatomy}}
{{fig:hearing_aid}}
{{fig:hearing_charger}}
{{fig:ear_wax}}
''' + box("judge", "Is it confusion, or can't they hear you?", '''<p>A client who answers the wrong question, nods at everything or seems withdrawn may simply not hear you. Before you chart confusion, check that the hearing aids are in, switched on and charged, and that the glasses are on and clean. Reduce background noise. If hearing has become worse, ask for someone trained to look in the ears for wax (<a href="#fig-ear_wax">{{ref:ear_wax}}</a>).</p>''') + box("life", "Adapting the skill", '''<ul>
<li><strong>Infants:</strong> clean the eyes with plain warm water. Report sticky or swollen eyes in a newborn the same day. Never put a swab in the ear.</li>
<li><strong>Children:</strong> hearing aids have small parts and batteries. Check that the battery door locks.</li>
<li><strong>Older adults:</strong> drier, harder wax and hearing aids both make blocked ears more likely.</li>
<li><strong>Clients who cannot close their eyes</strong> (deep sedation, facial paralysis) need eye protection, such as ordered drops, ointment or lid closure, to stop the surface from drying out.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report at once sudden loss of vision or hearing, severe eye pain, an eye injury, or a swallowed battery. Report the same shift drainage, redness, swelling, ear pain, and lost or broken glasses, hearing aids or an artificial eye.</p>
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-05-20 0840. Dry yellow crusts on lashes of both eyes softened and wiped away; eyes clear, no redness. Glasses cleaned and on. L hearing aid not working; battery replaced, whistles when cupped. Both aids in. Client now answers questions clearly in a quiet room. No sores behind ears. ——— L. Haddad, PN student")

BED = skill_open(
 '<p>A clean, dry, smooth bed protects the skin, prevents infection and helps a client to rest. You make an <strong>unoccupied</strong> bed when the client can get up, which is better for them and easier for you. You make an <strong>occupied</strong> bed only when the client cannot get up.</p>{{fig:made_bed}}',
 "Order, authority and safety", '<p>Bedmaking is not a controlled act and needs no order. Check the care plan for limits on turning, such as a spine, hip or skull injury, traction, or a recent operation. Those limits may need an order to change. Use two people and a slider sheet for an occupied bed whenever the client cannot help. Chapter 3 teaches turning, slider sheets and body mechanics.</p>',
 ["Clean linen, stacked in the order of use: bottom sheet, slider sheet, absorbent pad if needed, top sheet, blanket, pillowcases", "Linen hamper or bag, brought to the bedside", "Clean gloves, and a gown if the linen is wet or soiled", "Agency disinfectant, if the mattress needs cleaning", "Chair or clean surface for the linen", "Bath blanket, for an occupied bed"]) + '''
<h2 id="{ID}-linen">Handling linen</h2>
<p>The same rules apply to all used linen, whatever the client's diagnosis. No special bag is needed for a client on Additional Precautions (PIDAC, 2025a).</p>
<ul>
<li><strong>Do not shake.</strong> Roll used linen up, with the soiled side in. Shaking spreads microorganisms.</li>
<li><strong>Bag it where you take it off.</strong> Do not carry loose linen down the hall, and never put it on the floor, a chair or the table.</li>
<li><strong>Remove stool with a gloved hand</strong> into the toilet. Do not rinse or spray linen.</li>
<li><strong>Wrap wet linen</strong> in a dry sheet or towel before you bag it. Double bags are not needed.</li>
<li><strong>Do not overfill the bag.</strong> Tie it, and carry it away from your body. Needles and other sharps are sometimes left in linen.</li>
</ul>
<h2 id="{ID}-steps">Steps: unoccupied bed</h2>
''' + steps("Table 4.17 Making an unoccupied bed (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Lock the brakes, and lower the bed. Help the client to a chair, and give them the call bell.", "A bed that rolls as the client stands up can cause a fall.", "Standard nursing practice"),
 (False, "Clean your hands. Stack clean linen on a clean surface. Hold it away from your uniform. Take only what you need.", "Linen brought into a room and not used has to be washed again.", HCA),
 (False, "Check the brakes. Raise the bed to waist height. Lower the rail on your side.", "Prevents back injury and a rolling bed.", HCA),
 (True, "Put on gloves, and a gown if linen is wet or soiled. Check for glasses, hearing aids, dentures, phones and sharps.", "Personal items are often lost in the laundry. Sharps can injure you and laundry staff.", "PIDAC (2025a, 2025b)"),
 (False, "Loosen the linen and roll it up, soiled side in. Put it straight into the bag.", "Keeps microorganisms off you, the room and the clean linen.", "PIDAC (2025a); " + HCA),
 (False, "Look at the mattress. Still wearing gloves, wipe off any soil with disinfectant, and let it dry. Take a mattress with a tear, crack or stain out of use. Then take off your gloves, and clean your hands.", "Gloves protect you from body fluids and the disinfectant. Fluid that gets inside a mattress cannot be cleaned out.", "PIDAC (2025a, 2025b)"),
 (False, "Working on one side first, centre the bottom sheet and tuck it in. Use mitred corners (<a href=\"#fig-mitred_corner\">{{ref:mitred_corner}}</a>) if it is flat. Add a slider sheet and one pad if needed.", "Saves steps. A sheet that stays in place does not wrinkle.", HCA),
 (False, "Pull every layer smooth (<a href=\"#fig-made_bed\">{{ref:made_bed}}</a>). Use as few layers as possible on a pressure-redistribution mattress.", "Wrinkles irritate the skin. Extra layers can stop the mattress from working.", NPI),
 (False, "Place the top sheet and blanket. Make a toe pleat, or loosen the foot end.", "Tight covers push the feet down and press on the toes.", HCA),
 (False, "Put on the pillowcases without holding the pillow under your chin. Fold back the top covers.", "Your face and uniform are not clean.", "Standard nursing practice"),
 (True, "Return the bed to a low height that suits the client (Table 1.3), check the brakes, and put the call bell in reach. Complete the after-care routine (Section 1.1).", "A low, locked bed with the bell in reach is a basic fall precaution for every client.", "Accreditation Canada (2020)"),
]) + '''
{{fig:mitred_corner}}
<h2 id="{ID}-occupied">Steps: occupied bed</h2>
''' + steps("Table 4.18 Making an occupied bed (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Check the care plan for limits on turning and lying flat. Decide how many people you need.", "With an injured spine or a new hip, turning the wrong way can cause serious harm. Lying flat can make it hard to breathe.", "KITE Research Institute (2021); Royal Children's Hospital Melbourne (2024); standard nursing practice"),
 (False, "Give pain medication in time for it to work.", "Turning can hurt.", "Standard nursing practice"),
 (False, "Lock the brakes and raise the bed to waist height. Lower the head as far as the client can stand. Cover the client with a bath blanket, and take the top linen out from under it.", "Protects your back, and the client's privacy and warmth.", HCA),
 (True, "Raise the rail on the far side, or have a partner stand there. Help the client to roll toward it, with a pillow under the head. Check tubes and lines first.", "A client can fall when they are rolled on a raised bed.", "WorkSafeNB (n.d.); Vancouver Island Health Authority (n.d.)"),
 (False, "Wearing gloves, roll the used linen toward the client with the soiled side in, and tuck it against their back (see <a href=\"#fig-occupied_roll\">{{ref:occupied_roll}}</a>). Cover it with a dry pad if it is wet.", "Keeps soil inside the roll and off the skin.", HCA),
 (False, "Now look at the skin on the back, the buttocks and the heels. Clean and dry the skin if needed.", "This is your best view of the areas at risk.", NPI),
 (False, "Take off your gloves and clean your hands before you touch clean linen. Put on new gloves if needed.", "Moving from used to clean linen with the same gloves spreads microorganisms.", "PIDAC (2025b)"),
 (False, "Lay the clean bottom sheet and pad on your side, with the far half rolled up beside the used linen. Tuck in your side, and smooth it.", "The clean roll will be pulled through from the other side.", HCA),
 (True, "Tell the client that there will be a bump. Raise your rail <em>before</em> they roll back toward it, over the linen.", "Warns the client, and prevents a fall.", "WorkSafeNB (n.d.); Vancouver Island Health Authority (n.d.)"),
 (False, "Go to the other side, lower that rail and put on clean gloves. Pull out the used linen, and bag it. Look at the skin on this side, and clean and dry it if needed.", "The client has just rolled over the used linen.", HCA + "; PIDAC (2025b)"),
 (False, "Take off your gloves, and clean your hands. Then pull the clean linen through, smooth it and tuck it in.", "Finishes the bed without crossing clean and used linen.", HCA + "; PIDAC (2025b)"),
 (False, "Help the client into a tilted or other comfortable position. Put on a clean top sheet, and pull the bath blanket out from under it. Make a toe pleat. Change the pillowcase.", "Keeps the client covered all the way through.", HCA),
 (True, "Lower the bed, set the rails as the care plan directs, and put the call bell in reach. Check tubes and lines. Complete the after-care routine (Section 1.1).", "Prevents falls and pulled lines.", "Accreditation Canada (2020)"),
]) + '''
{{fig:occupied_roll}}
''' + box("safety", "Bed rails are not always safer", '''<p>You raise the rail on the far side <em>while you turn</em> the client. Leaving all rails up afterwards can be a restraint, and confused clients have been trapped in rails, or have fallen while climbing over them. Follow the care plan (Chapter 3).</p>''') + box("life", "Adapting the skill", '''<ul>
<li><strong>Infants:</strong> use one fitted sheet on a firm, flat mattress. Nothing else goes in the crib: no pillow, loose blanket, bumper or toy. Keep one hand on the baby whenever a side is down.</li>
<li><strong>Older adults:</strong> ask about extra blankets. Getting up while you make the bed is good exercise, if it is safe.</li>
<li><strong>At home:</strong> beds are low and often against a wall. Kneel on one knee, or ask for a hospital bed. Teach the family how to roll linen.</li>
<li><strong>Dementia:</strong> a familiar quilt or pillow from home can help the client to find their own bed. Label it.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report new skin changes, pain or breathlessness with turning, blood or unexpected drainage on the sheets, a damaged mattress, and any sharp found in the linen. Report a sharp found in linen as a near miss, even if no one was hurt.</p>
<h2 id="{ID}-document">Documentation</h2>
<p>Routine linen changes are often recorded on a flow sheet. Write a note when you learn something about the client.</p>
''' + doc("2026-05-25 0930. Occupied bed made with 2 staff and slider sheet. Client helped by holding rail; needed 1 rest for shortness of breath when flat, settled in 1 minute with head of bed at 30°. SpO₂ 93% on room air. RN informed of both. Sacrum and heels intact. Positioned on L side, tilted 30°. Bed low, call bell in hand. ——— R. Fontaine, RPN")

SKIN = skill_open(
 '<p>A <strong>pressure injury</strong> is damage to skin and the tissue beneath it, caused by pressure, or by pressure with shear. It usually forms over a bone or under a medical device. Many pressure injuries can be prevented. Prevention has three parts: find out who is at risk, look at and feel the skin, and act on what you find.</p>',
 "Order, authority and accountability", '<p>Skin assessment, the Braden Scale and a turning plan are not controlled acts and need no order. Both RNs and RPNs do them. Unregulated care providers can turn clients and report what they see, but the nurse remains accountable for the assessment and the plan. Staging a complex wound, choosing a special mattress, or treating an open wound may need the wound care nurse (Chapter 15). In Ontario long-term care homes, a regulated health professional, usually a nurse, must assess the skin of residents at risk within 24 hours of admission, on return from hospital, and after any absence of more than 24 hours (O. Reg. 246/22, s. 55).</p>',
 ["Agency risk form (Braden Scale or other)", "Good light: daylight or a halogen lamp, and a penlight or flashlight", "Hand mirror, for heels", "Clean gloves, if skin is open or moist", "Measuring guide and, if policy and consent allow, a camera", "Pillows or wedges, slider sheet", "pH-balanced cleanser, moisturizer and barrier product", "Pressure-redistribution mattress or cushion, if at risk"]) + '''
{{fig:pressure_points}}
<h2 id="{ID}-braden">The Braden Scale</h2>
<p>The Braden Scale (Bergstrom et al., 1987) looks at six parts of a client's risk. Five are scored from 1 to 4, and friction and shear is scored from 1 to 3. The total runs from 6 to 23. <strong>A lower score means a higher risk.</strong> The scale is protected by copyright, so this page describes how it works but does not print the wording that goes with each score. To score a client, use the licensed form in your agency's chart. Agencies get the licence from Health Sense Ai (n.d.), which also offers an updated version, the Braden Scale II. Check which version your agency uses.</p>
''' + table("Table 4.19 What the Braden Scale asks, and where each answer leads", ["Part", "The question, in plain words", "Points", "When this part is low, think about"], [
 ["<strong>Sensory perception</strong>", "Can the client feel that a spot hurts from pressure, and move or tell you?", "1 to 4", "Checking the skin more often, above all the heels and under devices"],
 ["<strong>Moisture</strong>", "How much of the time is the skin damp, from sweat, urine or other fluid?", "1 to 4", "Finding the cause, changing products promptly, a barrier product"],
 ["<strong>Activity</strong>", "How much does the client get out of bed and walk?", "1 to 4", "A plan to get up, a chair cushion, a physiotherapist"],
 ["<strong>Mobility</strong>", "Can the client change position in the bed or chair without help?", "1 to 4", "A turning plan, floated heels, a pressure-redistribution mattress"],
 ["<strong>Nutrition</strong>", "What does the client usually eat and drink, compared with what they need?", "1 to 4", "Help with meals, a dietitian"],
 ["<strong>Friction and shear</strong>", "Does the client slide down, or drag on the sheets, when they move or are moved?", "1 to 3", "A slider sheet, enough staff, the head of the bed at 30° or lower"]],
 "The questions are in our own words. They are not the scoring form. The actions are based on NPIAP et al. (2026).") + '''
{{tab:braden}}
<p>Nova Scotia Health (2026) uses these levels: 15 to 18 at risk, 13 to 14 moderate, 10 to 12 high, and 9 or less very high. It moves a client who is "at risk" or "moderate" up one level for another major risk. Examples are age 75 or older, fever, too little protein, a diastolic pressure below 60, unstable circulation, or a pressure injury that is already there. Your agency may draw the lines in other places. <strong>The number is a guide. It does not replace your judgment.</strong> The international guideline says not to plan care from a total score alone. Look at each part, and treat any client who has trouble moving as at risk, even when the total says "not at risk" (NPIAP et al., 2026).</p>
<p>This section describes the original scale. An updated version, the Braden Scale II, is now licensed too (Health Sense Ai, n.d.), and agencies may be moving to it. Check which one your chart uses.</p>
<h2 id="{ID}-tone">Looking at skin of every tone</h2>
<p>Redness that does not fade when pressed is the classic first sign of a pressure injury. In medium and dark skin it may be hard or impossible to see. The area may look darker, purple, blue-grey or shiny, or no different at all. If you rely on redness, you will find the injury late. Assess skin tone, not race. Most teaching photographs show light skin. The Ontario Black Nurses' Network and Trent University nursing students have built a free <a href="https://ontarioblacknursesnetwork.ca/skin-resource-toolbox">Skin and Wound Resource Toolbox</a> for Black and brown skin (Papadopoulos, 2026).</p>
''' + table("Table 4.21 Early signs of pressure damage, and how to check for them", ["Check", "How", "What you may find"], [
 ["<strong>Colour</strong>", "Compare with the client's usual tone (inner upper arm), and with skin beside the area. Use daylight or halogen light. Shine a penlight from the side.", "Light skin: pink or red. Dark skin: darker, purple, blue-grey, or a change in shine."],
 ["<strong>Blanching</strong>", "Press for 3 seconds, and let go. Look for the colour to fade and return.", "If it stays the same, this is early damage (stage 1). It is hard to see in dark skin, so do not rely on it."],
 ["<strong>Temperature</strong>", "Feel with the back of your hand, and compare with nearby skin.", "Warmer (inflammation) or cooler (poor blood flow)."],
 ["<strong>Firmness</strong>", "Press gently, and compare.", "Hard, boggy or swollen."],
 ["<strong>Feeling</strong>", "Ask: \"Does this spot hurt, itch, burn or feel numb?\"", "Pain often comes before a colour change."]],
 "Based on NPIAP et al. (2026).") + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 4.22 Skin assessment and pressure injury prevention (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Assess risk and skin as soon as possible after admission, then on the schedule in your policy, and again with any change in condition, transfer, or after a long procedure.", "Finds risk before damage starts.", NPI),
 (False, "Get consent, close the door, and uncover one area at a time.", "Protects dignity and warmth.", "Schachter et al. (2009)"),
 (True, "Look at and feel all the pressure points from head to toe (<a href=\"#fig-pressure_points\">{{ref:pressure_points}}</a>): back of the head, ears, shoulders, elbows, spine, sacrum, sitting bones, hips, knees, ankles and heels. Check the skin folds. Use Table 4.21.", "The heel is one of the most common sites.", NPI),
 (True, "Check under and around every device: oxygen tubing, masks, catheters, splints, stockings, and the collar.", "Devices cause pressure injuries that have the shape of the device.", NPI),
 (False, "Score each part of the risk scale. Ask what each low part means for <em>this</em> client.", "The parts tell you what to do. The total does not.", NPI),
 (True, "Set a turning plan for the person. For most clients at risk, on a good pressure-redistribution mattress (<a href=\"#fig-air_mattress\">{{ref:air_mattress}}</a>), turn every <strong>2 to 3 hours</strong>. Do not routinely stretch it to 4 hours or more.", "Trials found no clear difference between 2 and 3 hours. Longer gaps may mean more injuries.", NPI),
 (True, "<strong>In an Ontario long-term care home, the law sets 2 hours as the longest gap</strong> for a resident who depends on staff to turn.", "A resident who cannot turn depends on staff.", "O. Reg. 246/22, s. 55"),
 (False, "Use a tilt of about <strong>30°</strong> to the side, supported by a wedge or pillow. Slide your hand under the client to check that the sacrum is clear.", "Keeps weight off the sacrum and the hip bone.", NPI),
 (False, "Keep the head of the bed at <strong>30° or lower</strong>, unless the client needs it higher, for example to breathe, eat or prevent aspiration. Raise the knees first.", "Sitting up in bed makes the client slide, which shears the tissue (<a href=\"#fig-shear\">{{ref:shear}}</a> and <a href=\"#fig-shear_close\">{{ref:shear_close}}</a>).", NPI + "; " + WC),
 (True, "<strong>Float the heels:</strong> put a pillow lengthwise under the calf, with the knee slightly bent and the heel touching nothing (see <a href=\"#fig-float_heels\">{{ref:float_heels}}</a> for a heel boot).", "The heel has little padding. Pressure on the Achilles tendon also causes injury.", NPI),
 (False, "Do not drag the client, and do not lift by hand. Slide on a slider sheet with enough people, or use a mechanical lift (Chapter 3).", "Dragging causes friction and shear.", NPI),
 (True, "<strong>Do not massage or rub over bony areas. Do not use donut cushions, or gloves or bags filled with fluid.</strong>", "Rubbing may damage tissue that is already injured. Rings and bags put new pressure on the skin.", "NICE (2014); " + WC + "; " + NPI),
 (False, "Protect the skin: change wet products promptly, clean with a product close to the skin's own pH (4.5 to 5.5), and use moisturizer and a barrier product.", "Wet or very dry skin breaks down more easily.", NPI),
 (False, "In a chair, support the feet, use a cushion (<a href=\"#fig-chair_cushion\">{{ref:chair_cushion}}</a>), and teach the client to shift their weight every 15 minutes. Help those who cannot.", "Sitting puts high pressure on the sitting bones.", WC),
 (True, "If you find damage, take all pressure off it (<strong>offloading</strong>). Measure, stage and chart it, and tell the team the same shift. Plan when you will look again.", "More pressure on damaged skin makes the injury worse.", NPI + "; " + WC),
 (False, "Ask for a dietitian, physiotherapist, occupational therapist or wound care nurse as the risks suggest. Complete the after-care routine (Section 1.1).", "Nutrition, seating and surfaces need a team.", WC),
]) + '''
{{fig:float_heels}}
{{fig:air_mattress}}
{{fig:chair_cushion}}
{{fig:shear}}
{{fig:shear_close}}
<h2 id="{ID}-schedule">A sample turning schedule</h2>
''' + table("Table 4.23 Sample plan for a client who cannot turn alone, in hospital, on a pressure-redistribution mattress, with a 3-hourly plan", ["Time", "Position", "Check and do"], [
 ["0600", "Left side, 30° tilt", "Look at the right hip, sacrum and heels"],
 ["0830", "Sitting in a chair for breakfast, up to 1 hour", "Look at the left hip and heels. Cushion, feet supported, shift weight every 15 minutes"],
 ["0930", "Right side, 30° tilt", "Look at the sitting bones and sacrum. Bathe, moisturize"],
 ["1230", "On the back, head of bed up for the meal, then 30° or lower within an hour", "Look at the right hip. Heels floated. Prompt fluids"],
 ["1530", "Left side, 30° tilt", "Look at the sacrum. Change the product if wet"],
 ["1830", "Right side, 30° tilt, after supper in the chair", "Look at the left hip and heels"],
 ["2130 onward", "Alternate left, back, right, every 3 hours", "Group care to protect sleep. Use the light you need"]],
 "An example only. In an Ontario long-term care home the interval is 2 hours or less. If the skin is still discoloured when you return, the interval is too long for that client: shorten it. Each time, look at the skin that the client was just lying or sitting on. Note the time you <em>actually</em> turned the client.") + '''
''' + box("canada", "Two hours, three hours or four?", '''<p>Guidelines differ. The Registered Nurses' Association of Ontario [RNAO] (2024) suggests every 2 to 4 hours for people at risk, and rates the evidence as low. Wounds Canada's 2025 recommendations say the same (Norton et al., 2025). The 2026 international guideline suggests every 2 or 3 hours with a suitable mattress, and suggests <em>not</em> routinely stretching to 4, 5 or 6 hours. It rates the certainty of the evidence as very low (NPIAP et al., 2026). Start at 2 to 3 hours, and let the skin tell you whether that is right.</p><p><strong>In Ontario long-term care homes the law decides.</strong> A resident who depends on staff for repositioning must be repositioned every 2 hours, or more often if needed. A sleeping resident is repositioned only if it is clinically indicated (O. Reg. 246/22, s. 55). In other settings, follow your agency's policy.</p>''') + '''
<h2 id="{ID}-stages">Stages of pressure injury</h2>
<p>The stage says how deep the damage goes (<a href="#fig-stages">{{ref:stages}}</a>). Table 4.24 describes what you see at each stage.</p>
{{fig:stages}}
''' + table("Table 4.24 Staging a pressure injury", ["Stage", "What you see"], [
 ["<strong>Stage 1</strong>", "Skin is whole, with colour that does not fade when pressed. In dark skin, look for a different colour, warmth, firmness or pain. Purple or maroon is <em>not</em> stage 1."],
 ["<strong>Stage 2</strong>", "Part of the skin is lost. A shallow, moist, pink or red open area, or a blister with clear fluid."],
 ["<strong>Stage 3</strong>", "The full thickness of skin is lost. Fat can be seen."],
 ["<strong>Stage 4</strong>", "Full thickness is lost, and muscle, tendon or bone can be seen or felt."],
 ["<strong>Unstageable</strong>", "The depth cannot be seen, because slough or eschar (dead tissue) covers the wound. Do not remove dry, firmly attached eschar on a heel."],
 ["<strong>Deep tissue pressure injury</strong>", "Deep red, maroon or purple skin, or a blood-filled blister. It can open quickly. Report it at once."]],
 "Based on the NPIAP classification, in NPIAP et al. (2026). Wound care is in Chapter 15. Skin damage from moisture is not staged.") + box("deeper", "What works, besides turning", '''<ul>
<li><strong>A soft silicone foam dressing</strong> on the sacrum and heels is suggested for clients at high risk. In a pooled analysis of 18 trials, the rate of pressure injury was less than half the rate without one. Lift it and look underneath at least once a day.</li>
<li><strong>A pressure-redistribution mattress</strong> lowers pressure but does not replace turning.</li>
<li><strong>Not every body fits a 30° tilt.</strong> Clients with a larger body may need about 40° to clear the sacrum.</li>
</ul><p>Source: NPIAP et al. (2026).</p>''') + box("rn", "When the usual plan is not enough", '''<ul>
<li><strong>Look for risks that the Braden Scale does not ask about.</strong> Poor blood flow, low oxygen, medications that tighten the blood vessels (vasopressors) and a past pressure injury all raise the risk. Plan for them, whatever the total.</li>
<li><strong>The client who is too unstable to turn.</strong> Turn slowly, and give at least 10 minutes for blood pressure and oxygen to settle before you decide that the client cannot tolerate it. If they cannot, make small shifts often: tilt a little, move the arms and legs, turn the head, float the heels. Try a full turn again at least every 8 hours, unless there is a reason not to, such as an unstable spine. Small shifts do not replace turning. Go back to full turns as soon as you can.</li>
<li><strong>Change the surface when the plan fails.</strong> A pressure-redistribution foam mattress is the first choice for clients at risk. Think about another surface, such as alternating air, for a higher risk or for a new injury on foam. Check that layers of linen and pads are not cancelling it.</li>
<li><strong>Look at the unit, not only the client.</strong> Regular audits with feedback, skin champions and support from leaders are parts of programs that work (Norton et al., 2025). Ask for your unit\'s numbers. Look for a pattern, such as heels, masks or the night shift, and change one thing at a time.</li>
</ul><p>Source, unless another is named: NPIAP et al. (2026).</p>''') + box("life", "Skin at different ages", '''<ul>
<li><strong>Newborns:</strong> premature skin is thin and tears easily. In children, more than half of pressure injuries come from medical devices, such as breathing masks and probes (NPIAP et al., 2026). Move probes often.</li>
<li><strong>Children:</strong> the back of the head is a common site, because a child's head is heavy for its size. Use a scale made for children.</li>
<li><strong>Older adults:</strong> thin, dry skin tears easily. Use two hands, slider sheets and silicone tape. If the skin does tear, keep the flap (Section 15.6).</li>
<li><strong>End of life:</strong> comfort comes first. Turn for comfort, and give pain medication before turning. Some skin damage cannot be prevented at this time. Explain this to the family with kindness.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report any new damage the same shift. Report at once purple or maroon skin, a wound with black tissue, bone or a bad smell, spreading redness or warmth, or fever.</p>
''' + sbar("\"This is Deshawn, RPN, 4 East, about Esther Appiah, date of birth August 2, 1951. I found a new area over her sacrum.\"",
 "\"She had a hip repair 2 days ago and lay on her back for most of last night. Her Braden score today is 13. She has dark brown skin.\"",
 "\"The skin is whole. There is a 4 by 3 cm area that is darker than the skin around it, purple in good light, warm and boggy. She says that it hurts. I think it is a deep tissue pressure injury.\"",
 "\"She is off her back, on a 30-degree tilt, with her heels floated. Can you come and see it now, and can we ask for a wound care referral and a better mattress?\"") + '''
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-05-30 1015. Braden 15: sensory 4, moisture 3, activity 2, mobility 2, nutrition 2, friction/shear 2. Head-to-toe skin check in daylight with penlight. Skin tone dark brown. Sacrum: no change in colour, warmth or firmness compared with nearby skin, no pain. Heels intact. Skin under oxygen tubing intact behind both ears. Plan: turn every 2 h in bed with 30° tilt, heels floated, cushion in chair, dietitian referral. Client and daughter taught to shift weight. ——— M. Chen, PN student")
