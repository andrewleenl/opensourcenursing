from lib import steps, box, table, doc, sbar, skill_open

NPI = "NPIAP et al. (2026)"
HCA = "Christianson &amp; Morris (2024)"
UMB = "Wener &amp; Yakiwchuk (2018)"

UNCON = skill_open(
 '<p>An unconscious client cannot swallow saliva, clear food or tell you that their mouth hurts. The mouth dries out quickly, because it is often open and nothing is taken by mouth. Bacteria multiply, and saliva that carries them can run into the lungs and cause <strong>aspiration pneumonia</strong>. Careful mouth care keeps the tissue moist and clean, and protects the airway. The same method is used for any client who cannot protect their airway, for example someone who is very drowsy or has severe trouble swallowing.</p>',
 "Order, authority and who should do this", '<p>Cleaning and suctioning the front of the mouth with a rigid suction tip is not a controlled act, because the tip stays in the mouth. Putting an instrument beyond the larynx, or beyond the point where the nasal passages narrow, is a controlled act (CNO, {y:scope}; see Chapter 16). Because the airway is at risk, a nurse gives this care, or supervises it closely, unless the client is stable and the caregiver has been trained. Clients with a breathing tube need a second person and the unit\'s own procedure, so that the tube is not moved.</p>',
 ["Working suction unit, tubing and a rigid (Yankauer) suction tip (<a href=\"#fig-yankauer\">{{ref:yankauer}}</a>), or a suction toothbrush (<a href=\"#fig-suction_brush\">{{ref:suction_brush}}</a>)", "Soft toothbrush, child size if the mouth is hard to open", "Non-foaming fluoride toothpaste, a smear only, if your agency's policy allows it for this client", "Small cup of water, and gauze or a soft cloth", "Mouth prop or a padded bite block", "Emesis basin, towel and waterproof pad", "Mouth moisturizer and water-based lip moisturizer", "Gloves, mask and eye protection", "Penlight and pulse oximeter"]) + '''
{{fig:yankauer}}
{{fig:suction_brush}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 4.9 Mouth care for an unconscious client (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Identify the client by the band. Speak to them, and explain each step, even if they do not respond. Note the respiratory rate and oxygen saturation.", "Clients who seem unconscious may hear. You need a baseline to notice a change.", "Standard nursing practice"),
 (False, "If a tube feed is running, follow your agency's policy on pausing it. Turn it off before you lay the bed flat (Section 8.6).", "Feed can come up into the throat and be breathed in.", "Section 8.6; agency policy"),
 (True, "Turn on the suction, and test it by drawing up a little water. Keep it within reach of your hand.", "Suction clears fluid and bacteria before the client breathes them in. Once fluid is moving toward the airway, there is no time to set up.", "Fraser Health (2017); " + UMB + "; NHS Scotland (n.d.)"),
 (True, "Guard the side that the client will roll toward: stand there yourself, have a partner there, or raise the rail. Check the lines and tubes.", "A client can fall when they are rolled on a raised bed.", "WorkSafeNB (n.d.); Vancouver Island Health Authority (n.d.)"),
 (True, "Position the client on their side with the face turned toward the mattress. Raise the head of the bed if their condition allows. Never do this with the client flat on their back.", "Fluid pools in the lower cheek and runs out of the mouth, not into the lungs.", "Fraser Health (2017); " + UMB),
 (False, "Place the waterproof pad, towel and basin under the cheek and chin.", "Catches fluid and keeps the client dry.", UMB),
 (False, "Clean your hands. Put on gloves, a mask and eye protection.", "Suction and brushing cause splashes.", "PIDAC (2025b)"),
 (False, "Open the lips gently, and look for dentures and loose teeth with the penlight. Take dentures out now, before the prop goes in (Section 4.5).", "A prop that rests on a denture or a loose tooth can knock it free, and it could block the airway. A drowsy client should not have dentures in.", "Standard nursing practice"),
 (True, "Open the mouth gently with light pressure on the chin. Place the prop between the back teeth on the side nearest the pillow. Never put your fingers between the teeth, and do not force the jaw.", "A reflex bite can injure you badly. Force can break teeth.", UMB + "; Bertone et al. (2010)"),
 (False, "Look at the whole mouth with the penlight.", "Finds sores, pooled fluid, loose teeth and dried secretions.", "NHS Scotland (n.d.)"),
 (True, "Brush all tooth surfaces, the gums and the tongue with a soft, damp brush. Use very little water. Suction as you go, keeping the tip in the lower cheek and off the back of the throat.", "Brushing removes plaque. Extra water can be breathed in. Touching the back of the throat can cause gagging and vomiting. Sources differ on toothpaste: see below the table.", UMB + "; Fraser Health (2017); Klompas et al. (2022)"),
 (False, "Move the prop, and clean the other side.", "Each side needs to be reached.", UMB),
 (False, "Wipe the gums, cheeks and roof of the mouth with moist gauze around a brush handle or clamp, or use a soft cloth. Do not leave loose gauze in the mouth.", "Removes dried secretions and adds moisture.", UMB),
 (True, "Suction until no fluid is left. Watch the breathing, colour and oxygen saturation. If the client coughs, gurgles or their saturation drops, stop, suction, and call for help if it does not settle at once.", "These are signs of aspiration.", "Fraser Health (2017); " + UMB + "; NHS Scotland (n.d.)"),
 (False, "Take out the prop. Check that nothing is left in the mouth: no gauze, no foam and no prop.", "Anything left in the mouth can block the airway or press on the tissue.", "Standard nursing practice"),
 (False, "Put moisturizer on the mouth and lips. Do not use petroleum jelly or a rinse with alcohol.", "Petroleum can catch fire, and harms the lungs if it is breathed in. Alcohol dries the mouth.", "NHS Scotland (n.d.); " + UMB),
 (False, "Return the client to a safe position, with the head of the bed raised as ordered, and complete the after-care routine (Section 1.1).", "Keeps the airway clear.", "Standard nursing practice"),
 (False, "Repeat brushing at least every 12 hours, and moisten the mouth much more often, as the care plan directs.", "An open mouth dries within hours.", "U.S. Department of Veterans Affairs (2021); " + UMB),
]) + '''
<h3>Toothpaste, or none?</h3>
<p>Two Canadian sources disagree. University of Manitoba dental educators allow a smear of non-foaming fluoride toothpaste for a client who may breathe in fluid (Wener &amp; Yakiwchuk, 2018). Fraser Health (2017) says to use no toothpaste for a client who is unresponsive or has a reduced level of consciousness. Follow your agency's policy. If it says nothing, use a damp brush only, and ask. Never use ordinary foaming toothpaste for this client.</p>
<h2 id="{ID}-howoften">How often?</h2>
<p>Sources differ. A national program for hospital clients in the United States sets a minimum of every 12 hours for brushing (U.S. Department of Veterans Affairs, 2021). University of Manitoba dental educators advise cleaning the soft tissue 3 to 4 times a day (Wener &amp; Yakiwchuk, 2018). A British Columbia care text teaches mouth care every 2 hours (Christianson &amp; Morris, 2024). A practical plan is to brush twice a day and to check and moisten the mouth each time you turn the client. Follow your agency's policy.</p>
''' + box("safety", "Foam swabs: check the policy", '''<p>Foam swabs on a stick do not remove plaque as a toothbrush does. The foam head can also come off and block the airway. Scottish guidance says that they should not be used at all, after reports of heads coming off (NHS Scotland, n.d.). Many Canadian agencies still supply them to moisten the mouth. If your agency allows them, use a new one each time, check that the head is firmly attached before and after, never leave one soaking in water, and never let the client bite on it. They do not replace the brush.</p>''') + box("rn", "Mouth care for a client on a ventilator", '''<p>The RN usually leads this care in intensive care, with a respiratory therapist or a second nurse who holds the tube.</p><ul>
<li><strong>Know which parts of the bundle matter.</strong> The 2022 guideline for North American hospitals lists daily toothbrushing <strong>without</strong> chlorhexidine as an essential practice (Klompas et al., 2022).</li>
<li><strong>Question an old order set.</strong> You may still see chlorhexidine listed. Brushing needs no order, so start it. Then ask the prescriber whether the rinse is still wanted, and why, and chart the answer. Do not simply leave out an ordered medication.</li>
<li><strong>Check before and after:</strong> the depth of the tube at the teeth or lips, oxygen saturation, and the skin and lips under the tube and its holder.</li>
<li><strong>Change the system.</strong> If the order set is out of date, take it to the unit\'s practice lead. One corrected order set helps every client. In the Toronto trial, units changed the rinse and the mouth care bundle together (Dale et al., 2021).</li></ul>''') + box("life", "Adapting the skill", '''<ul>
<li><strong>Infants and children:</strong> use a small soft brush or a damp cloth, very little fluid, and suction at the lower pressure set for children by your agency.</li>
<li><strong>Older adults:</strong> fragile teeth and dry tissue bleed easily. Moisten crusts first, and wait a few minutes before you wipe them away.</li>
<li><strong>End of life:</strong> the goal is comfort. A moist mouth matters more than a spotless one. Show the family how to moisten the lips and mouth. It is something that they can do for the person.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report at once a drop in oxygen saturation, noisy breathing, fever, new coughing, vomiting, a missing tooth, or bleeding that does not stop. Report white patches, sores and crusts the same shift.</p>
''' + sbar("\"This is Amara, RN, 2 North, about George Whitfield, date of birth May 21, 1944. His SpO₂ fell from 95% to 88% during mouth care and has only come up to 90%.\"",
 "\"He is unresponsive after a brain bleed, is tube fed, and is breathing on his own with 2 litres of oxygen.\"",
 "\"I suctioned thin, cloudy fluid. His respiratory rate is 30 and I hear gurgling on the right side. I think he has aspirated.\"",
 "\"The feed is stopped and he is on his side with the head up. I need you here now. Should I increase his oxygen and order a chest X-ray?\"") + '''
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-05-02 2000. Mouth care in L side-lying position, head of bed 30°, with suction. Teeth and tongue brushed, small amount of clear secretions suctioned. Lips dry, small crack at R corner, no bleeding. Moisturizer applied. SpO₂ 95 to 96% throughout, respirations 16 and quiet. ——— A. Nwosu, RN")

DENT = skill_open(
 '<p>Dentures replace some or all of the natural teeth (<a href="#fig-dentures">{{ref:dentures}}</a>). Clean, well-fitting dentures let a client eat, speak clearly and feel like themselves. Dirty dentures carry the same plaque as teeth, and can cause thrush and sore gums. Dentures are costly, easily broken and often lost in hospital, so handling and labelling are part of the skill.</p>{{fig:dentures}}',
 "Order, authority and responsibility", '<p>Denture care is not a controlled act and needs no order. Clients who can look after their own dentures should do so. In Ontario long-term care homes, dentures must be labelled within 48 hours of admission, and staff must help residents who cannot put their dentures in before meals (O. Reg. 246/22, ss. 38, 41).</p>',
 ["Labelled denture cup with a lid", "Denture brush or a soft toothbrush kept for dentures", "Mild liquid soap or denture cleanser, <strong>not</strong> regular toothpaste", "Towel or washcloth to line the sink", "Cool or lukewarm water", "Gauze for grip", "Soft toothbrush for the gums and tongue", "Clean gloves"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 4.10 Removing, cleaning and replacing dentures (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Ask how the client usually does this. Check for swallowing problems, drowsiness and an order for nothing by mouth. Sit the client upright.", "Most people have their own method. The checks tell you whether a sip of water is safe. Upright, a loose denture cannot fall back.", "Standard nursing practice"),
 (False, "Clean your hands and put on gloves. Give the client a towel. If they can swallow safely and may drink, offer a sip of water. If not, moisten the mouth with damp gauze.", "Protects you both. Moisture helps to loosen the denture. A sip is not safe for every client.", "Ontario Dental Association (n.d.); Bertone et al. (2010); standard nursing practice"),
 (False, "Take out the lower denture first. Hold the front teeth with gauze and lift. For the upper denture, rock it gently to break the seal. Ease a partial denture out by its clasps. If a denture will not come out, stop: it may be fixed to implants.", "Pulling can hurt the client and break the denture or its clasps.", "Ontario Dental Association (n.d.); Bertone et al. (2010)"),
 (False, "Put the dentures straight into the labelled cup. Never put them in a tissue, on a meal tray or in the bed.", "Wrapped dentures are thrown out with the garbage, or sent to the laundry.", "Standard nursing practice"),
 (False, "Line the sink with a towel and add a little water. Hold the dentures low, over the towel.", "Dentures break when they are dropped on a hard sink.", "Bertone et al. (2010); NHS Scotland (n.d.)"),
 (False, "Rinse with cool or lukewarm water, never hot.", "Hot water can warp dentures.", "Bertone et al. (2010)"),
 (False, "Brush every surface, inside and out, with liquid soap or denture cleanser (<a href=\"#fig-denture_clean\">{{ref:denture_clean}}</a>). Do not use regular toothpaste. Remove all old adhesive. Check for cracks, sharp edges and missing teeth.", "Toothpaste scratches dentures, and bacteria settle in the scratches. Soaking without brushing leaves plaque behind.", "Ontario Dental Association (n.d.); Bertone et al. (2010)"),
 (False, "Rinse very well under running water: for a full minute after a cleansing tablet (<a href=\"#fig-denture_tablet\">{{ref:denture_tablet}}</a>) or solution.", "Denture tablets have caused allergic and toxic reactions. Keep them out of reach.", "Bertone et al. (2010)"),
 (False, "Brush the gums, tongue, roof of the mouth and any natural teeth with a soft brush. Look for red or white areas where the denture sat.", "The mouth needs cleaning, not only the denture.", "Ontario Dental Association (n.d.)"),
 (False, "Wet the dentures. Insert the upper one first, then the lower, and press gently into place. Ask whether they feel comfortable.", "A moist denture grips better.", "Bertone et al. (2010)"),
 (False, "Offer to leave dentures out overnight. Clean them, and store them in the closed, labelled cup, wet or dry as your agency directs.", "The gums need rest. Sleeping with dentures in has been linked to pneumonia in very old people.", "Ontario Dental Association (n.d.); Iinuma et al. (2015)"),
 (False, "Complete the after-care routine (Section 1.1). Chart where the dentures are.", "The next nurse can find them.", "Standard nursing practice"),
]) + '''
{{fig:denture_clean}}
{{fig:denture_tablet}}
<h2 id="{ID}-store">Overnight: wet or dry?</h2>
<p>Canadian sources do not agree, so read your agency's policy and the instructions of the person who made the denture.</p>
''' + table("Table 4.11 What different sources say about dentures at night", ["Source", "Advice"], [
 ["Ontario Dental Association (n.d.)", "Clean twice a day. Store <strong>dry</strong> overnight in a denture cup."],
 ["First Nations Health Authority (n.d.)", "Clean, then store <strong>dry</strong> overnight in an open container."],
 ["University of Manitoba (Bertone et al., 2010)", "<strong>Soak</strong> in a denture disinfectant every day. Cool water or air drying is a second choice after thorough cleaning."],
 ["NHS Scotland (n.d.)", "<strong>Soak</strong> in a cleansing solution for 20 minutes, then in plain water overnight."]]) + '''
<p>All of them agree on the points that matter most: take the dentures out for part of each day, and <strong>brush</strong> them with soap or a denture product, not with regular toothpaste. A Cochrane review found too little evidence to say that one cleaning method is better than another (de Souza et al., 2009). In a study of 524 people aged 85 and older in Japan, those who slept with their dentures in had about twice the risk of pneumonia (Iinuma et al., 2015). An observational study like this one shows a link, not proof of cause, but leaving dentures out at night is simple and has other benefits.</p>
''' + box("safety", "When dentures must come out", '''<ul>
<li><strong>Before surgery, sedation or any procedure on the airway:</strong> follow the checklist, label the cup, and record who has it.</li>
<li><strong>When the client becomes drowsy,</strong> has a seizure, or is at risk of vomiting or choking.</li>
<li><strong>When the denture is loose, cracked or causes a sore.</strong> Arrange a dental visit. Do not file or bend it.</li>
</ul>
<p>If a client refuses, for example because their partner has never seen them without teeth, offer privacy, and take the dentures out as late as is safe. If they still refuse before surgery, sedation or a procedure on the airway, explain the choking risk, and tell the anesthesiologist or the nurse in charge <strong>before</strong> the client goes. Chart it. When none of these risks is present, for example overnight, the choice is theirs.</p>''') + box("life", "Adapting the skill", '''<ul>
<li><strong>Older adults:</strong> weight loss and shrinking gums loosen dentures. Poor eating may be a denture problem. Ask.</li>
<li><strong>Dementia:</strong> dentures may be hidden, wrapped or thrown away. Check the bed, pockets and tray before linen and garbage leave the room. A client who will not open their mouth may have pain.</li>
<li><strong>One hand:</strong> a brush fixed to the sink with suction cups lets a client clean a denture with one hand.</li>
<li><strong>Younger clients</strong> may wear a partial denture, a retainer or a sports guard. Ask every client about anything removable in the mouth.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report a lost or broken denture at once, so that a search can start before garbage and linen are removed. Report red or white areas, sores that do not heal, pain with eating, and dentures that no longer fit.</p>
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-05-06 2130. Full upper and lower dentures removed by client, brushed with liquid soap, rinsed and placed in labelled cup on bedside table. Red, sore area 0.5 cm on lower L gum under denture edge. Client states it hurts to chew meat. Dentures left out overnight. Soft diet requested. RN M. Costa informed; dental referral to be arranged. ——— J. Okafor, RPN")

HAIR = skill_open(
 '<p>Clean, cared-for hair and a shaved or trimmed face are part of how people see themselves. For many clients, hair also carries family, faith and culture. Good care starts with a question, "How do you look after your hair at home?", and lets you check the scalp for pressure injury, wounds, lice and dryness.</p>{{fig:comb_straight}}',
 "Order, authority and consent", '<p>Washing, combing and shaving are not controlled acts and need no order. Check the care plan first for neck or head injury, recent surgery, and bleeding risk. <strong>Never cut, shave off or remove braids, locs, a beard or any hair without clear consent</strong> from the client or their substitute decision-maker, except in an emergency. For some First Nations, Inuit and Métis people, and for many Sikh, Muslim, Jewish and Rastafari clients, hair and beards have deep spiritual meaning. Cutting them without permission can cause lasting harm.</p>',
 ["The client's own comb, brush and products, if possible", "Wide-tooth comb for curly, coiled or tangled hair", "Shampoo and conditioner, or a no-rinse shampoo cap", "Wash tray or basin, jug, waterproof pad and towels", "Moisturizer, leave-in conditioner or hair oil that the client uses", "Satin or silk bonnet, scarf or pillowcase, if the client uses one", "Electric shaver, or a new disposable razor with shaving cream", "Clean gloves", "Sharps container, for blades"]) + '''
<h2 id="{ID}-steps">Steps: hair</h2>
''' + steps("Table 4.12 Caring for hair of any texture (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Ask how the client cares for their hair, which products they use, how often they wash it, and whether anything must not be done.", "The client, or their family, is the expert on their hair.", "Welch &amp; Roberts-Turner (2026)"),
 (True, "Check for a neck or spine injury, head wound, drain or raised pressure in the brain before you move the head.", "With an injured spine, the head must stay in line with the body. Bending or turning the neck can cause serious harm.", "KITE Research Institute (2021); Royal Children's Hospital Melbourne (2024)"),
 (False, "Put on gloves first if you see or expect open skin, drainage or lice. Part the hair and look at the scalp, above all at the back of the head. Feel for firm, boggy or warm areas.", "Pressure injuries on the back of the head are hidden by hair. Gloves keep drainage and lice off your hands.", NPI + "; PIDAC (2025b), for gloves"),
 (False, "<strong>Straight or wavy hair:</strong> brush or comb from the ends up to the roots, holding the hair above the tangle (<a href=\"#fig-comb_straight\">{{ref:comb_straight}}</a>).", "Holding the hair stops it from pulling on the scalp.", "Standard nursing practice"),
 (False, "<strong>Curly, coiled or textured hair:</strong> dampen it, and work in conditioner or hair oil. Divide it into sections. Use your fingers or a wide-tooth comb (<a href=\"#fig-coiled_comb\">{{ref:coiled_comb}}</a>), from the ends up. Do not use a fine comb, and do not comb it dry.", "Curly and coiled hair is drier, and breaks if it is brushed dry.", "American Academy of Dermatology [AAD] (2022a); " + NPI),
 (False, "To wash: use a tray or a shampoo cap, water at 38 to 43 °C for an adult, a towel under the neck, and a cloth over the eyes. Massage with your fingertips, not your nails. Rinse and towel dry.", "Protects the eyes, neck and scalp, and keeps the client warm.", "AHS (2025a); " + HCA),
 (False, "Wash as often as suits the hair, not by a unit schedule. Thick, curly hair does not need washing daily or even weekly, but should be washed at least every 2 to 3 weeks. Moisturize as the client does.", "Washing too often dries the hair and scalp.", "AAD (2022a)"),
 (True, "Look at braids, beads, clips, hair extensions and wigs. If the client must lie on them, ask about moving or removing them. If they are to stay, keep pressure off that part of the head.", "Hard or thick hairstyles can cause pressure injuries on the back of the head.", NPI),
 (False, "If you wore gloves, take them off and clean your hands. Style the hair as the client likes, cover it at night if they do so at home, and complete the after-care routine (Section 1.1).", "Restores identity and protects the hair.", "Standard nursing practice"),
]) + '''
{{fig:coiled_comb}}
{{fig:follicle}}
<h2 id="{ID}-shave">Steps: shaving the face</h2>
''' + steps("Table 4.13 Shaving a client's face (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Ask whether the client wants to be shaved, and how. Check for an anticoagulant, low platelets, a bleeding disorder, or clopidogrel or similar medication.", "A nick can bleed for a long time.", HCA),
 (True, "Use an <strong>electric shaver</strong> if the client has any bleeding risk. Do not use a blade.", "It is much less likely to cut the skin.", "Hamilton Health Sciences (2014); Heart and Stroke Foundation of Canada (n.d.)"),
 (True, "Use a shaver or razor for this client only (<a href=\"#fig-razors\">{{ref:razors}}</a>). <strong>Do not use an electric shaver near oxygen.</strong> Ask the nurse in charge or the respiratory therapist whether the oxygen can safely be stopped first.", "Shared razors pass microorganisms, and traces of blood, from one person to another. A spark can start a fire in oxygen.", "PIDAC (2026); Ontario Office of the Fire Marshal (2026)"),
 (False, "If the oxygen cannot be stopped, do not use the electric shaver. If the client also has a bleeding risk, do not use a blade either: wait, and ask the team.", "Neither tool is safe for that client now. A shave can wait.", "Hamilton Health Sciences (2014); Ontario Office of the Fire Marshal (2026)"),
 (False, "Sit the client up and drape a towel. Put on gloves.", "Shaving can draw blood.", HCA),
 (False, "Look at the skin for moles, sores, rashes and ingrown hairs. Shave around them.", "Cutting a raised spot causes bleeding and infection.", "Standard nursing practice"),
 (False, "<strong>Blade:</strong> soften the hair with a warm, wet cloth for a few minutes. Put on shaving cream. Hold the skin taut and shave with short, light strokes in the direction of hair growth (<a href=\"#fig-shave_close\">{{ref:shave_close}}</a>). Rinse the blade often.", "Soft hair and a wet, taut skin mean fewer cuts.", HCA),
 (False, "<strong>Electric:</strong> start with clean, <em>dry</em> skin. Hold it taut. Use short straight strokes with a foil shaver, or small circles with a rotary shaver.", "Electric shavers slide and cut better on dry skin.", HCA),
 (False, "If you cut the skin, press with gauze until it stops. Report bleeding that lasts more than 5 to 10 minutes.", "It may show that the client's blood is not clotting normally.", "Standard nursing practice"),
 (True, "Put a used disposable razor straight into the sharps container. Do not put the cap back on.", "A razor is a sharp, and can be contaminated with blood.", "PIDAC (2025a)"),
 (False, "Rinse, pat dry, and put on moisturizer or aftershave if the client wants it. Near oxygen, do not use aftershave with alcohol, petroleum jelly, or an oily lotion or cream. Hold up a mirror. Complete the after-care routine (Section 1.1).", "Alcohol, oil and grease catch fire easily near oxygen. A mirror lets the client judge the result.", HCA + "; Ontario Office of the Fire Marshal (2026), for oily products; standard nursing practice"),
]) + '''
{{fig:razors}}
{{fig:shave_close}}
''' + box("judge", "Razor bumps", '''<p>Tightly curled beard hair can grow back into the skin (<a href="#fig-follicle">{{ref:follicle}}</a> shows a hair follicle) after a close shave and cause painful bumps, called <strong>pseudofolliculitis barbae</strong>. It is most common in Black men. Growing a beard clears them, so offer that first. If the client wants to shave, hold a warm, wet cloth on the beard for 5 minutes, and use shaving cream and a sharp single-blade or electric razor. For this client, do <strong>not</strong> pull the skin tight (AAD, 2022b). Report bumps that look infected.</p>''') + box("canada", "Equitable hair care", '''<p>Canadian hospitals have begun to stock wide-tooth combs, moisturizing shampoo and conditioner, after staff saw that the standard products did not suit many Black and biracial clients. The Hospital for Sick Children [SickKids] (2025) in Toronto describes children who had hidden under hats, or felt too self-conscious to join group therapy, until they were offered products that suited their hair. If your unit has only a fine-tooth comb and one kind of shampoo, raise it. That is advocacy, and it costs very little.</p>''') + box("life", "Hair care at different ages", '''<ul>
<li><strong>Infants:</strong> wash the scalp gently, including over the soft spot. Soften cradle cap with baby oil, then use a soft brush.</li>
<li><strong>Children:</strong> detangle at the ends first, with conditioner. Check for lice if the scalp itches. Lice are not a sign of poor hygiene.</li>
<li><strong>Older adults:</strong> hair and scalp are drier. Some women have facial hair that bothers them. Ask privately whether they would like help.</li>
<li><strong>Cancer treatment:</strong> use a soft brush and mild shampoo. Losing hair can be very upsetting. Offer information about scarves, hats and wigs before it begins.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report sores or a soft, boggy or painful area on the scalp, lice or nits, sudden hair loss, a bad smell under a wig or braids, bleeding that does not stop, and any hair or beard that was cut without consent.</p>
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-05-11 1330. Hair washed with shampoo tray. Client directed care: conditioner, finger detangling in 6 sections, leave-in cream, re-braided by sister at bedside. Back of scalp checked: skin intact, same warmth and firmness as side of head, no pain. Satin bonnet on. Face shaved with own electric shaver (on apixaban); no cuts. ——— S. Baptiste, PN student")

FOOT = skill_open(
 '<p>Foot and nail care keeps the skin whole, prevents ingrown nails and infection, and lets a person walk without pain. For a client with diabetes or poor circulation, a small cut or blister can lead to an ulcer, infection and even amputation. For these clients, <strong>looking</strong> at the feet is the most important part of the skill.</p>',
 "Who may cut toenails?", '<p>Washing feet and filing nails are not controlled acts and need no order. Cutting nails is not listed as a controlled act either, but it can break the skin, so the question is competence, assessment and policy. Many agencies do not let general staff cut toenails at all. For a client with <strong>diabetes, poor circulation, loss of feeling, an anticoagulant, or thick, ingrown or infected nails</strong>, do not cut the toenails as part of routine hygiene. Arrange for a nurse with foot care training, a chiropodist or a podiatrist to do it. Corns, calluses and ingrown nails in a person with diabetes should be treated by a physician or a foot care specialist (Embil et al., 2018). In Ontario long-term care homes, preventive and basic foot care, including toenail cutting, must be provided to residents (O. Reg. 246/22, s. 39).</p>',
 ["Basin of warm water, or a warm wet cloth, and a bath thermometer", "Mild cleanser", "Washcloth and two towels (a white towel shows blood and drainage)", "Nail file (emery board)", "Soft stick for cleaning under nails", "Nail clippers for this client only (<a href=\"#fig-clippers\">{{ref:clippers}}</a>), if the client is low risk and policy allows", "Moisturizer", "Mirror and good light", "Clean gloves", "Clean socks"]) + '''
{{fig:clippers}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 4.14 Foot and nail care (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Ask about diabetes, circulation, numbness, anticoagulants, past foot ulcers and who usually cuts the nails.", "Sorts low-risk clients from those who need a foot care professional.", HCA + "; Embil et al. (2018)"),
 (False, "Clean your hands. Put on gloves if your risk assessment or policy calls for them: for broken or draining skin, for a rash or fungal infection, and before you clean under or cut the nails.", "Gloves protect you from blood and drainage. Clean hands protect the client.", "PIDAC (2025b); standard nursing practice"),
 (True, "Take off shoes and socks. Look at all of each foot: top, sole, heel, sides, between the toes, and the nails (see <a href=\"#fig-foot_ulcer\">{{ref:foot_ulcer}}</a> for ulcers on the sole). Use a mirror for the sole (<a href=\"#fig-foot_inspect\">{{ref:foot_inspect}}</a>).", "Cuts, blisters and colour changes are often not felt.", "Diabetes Canada (n.d.); Bus et al. (2024)"),
 (False, "Feel for warmth, coolness and swelling, and compare both feet. Ask about pain, tingling or numbness. Check the pedal pulses (Chapter 6).", "A hot, swollen foot or a cold, pale foot needs help today.", "Diabetes Canada (n.d.); Bus et al. (2024)"),
 (True, "Wash the feet in lukewarm water that you have checked with a thermometer: <strong>below 37 °C</strong> for a client with diabetes, poor circulation or loss of feeling in the feet, and 38 to 43 °C for other adults, or lower if policy says so. <strong>Do not soak the feet of a client with diabetes, poor circulation or loss of feeling in the feet.</strong>", "Numb feet burn easily. Soaking softens the skin, so that it breaks down.", "Schaper et al. (2023), for the limit of 37 °C; AHS (2025a), for other adults; Diabetes Canada (n.d.); Bus et al. (2024)"),
 (False, "Dry well, above all between the toes. Pat, do not rub.", "Damp skin between the toes breaks down and grows fungus.", "Diabetes Canada (n.d.); Bus et al. (2024)"),
 (False, "Clean gently under the nails with a soft stick. Leave the cuticles alone.", "Cutting or pushing the cuticle opens a way in for infection.", HCA + "; AHS (2026)"),
 (True, "Cut toenails only if the client is low risk, you are competent and policy allows it. Cut straight across, level with the end of the toe (<a href=\"#fig-nails\">{{ref:nails}}</a>). Do not cut down into the corners.", "Short, rounded corners let the nail grow into the skin. A small cut on a foot with poor blood flow can become an ulcer.", "Embil et al. (2018); Diabetes Canada (n.d.); AHS (2026)"),
 (False, "Smooth the edges with a file. File fingernails to a gentle curve.", "Sharp edges scratch the client and catch on socks.", "AHS (2026); " + HCA),
 (True, "Put moisturizer on the tops, soles and heels, and <strong>not between the toes</strong>. Never use corn removers, razors or a heating pad.", "Moisturizer prevents cracks. Between the toes it keeps the skin wet. Corn removers and heat can burn.", "Diabetes Canada (n.d.); Bus et al. (2024)"),
 (False, "Take off your gloves, if you wore them, and clean your hands.", "Used gloves carry microorganisms to the socks, the shoes and everything else that you touch.", "PIDAC (2025b)"),
 (False, "Check inside the shoes for stones, seams and worn areas. Put on clean socks without tight bands, and shoes that fit (<a href=\"#fig-shoes\">{{ref:shoes}}</a>). Wipe any lotion off the soles before the client stands.", "Shoes cause many ulcers. Lotion is slippery.", "Diabetes Canada (n.d.); standard nursing practice"),
 (False, "Clean and disinfect clippers as policy directs, or leave them with the client. Never share them. Complete the after-care routine (Section 1.1).", "Nail tools can carry blood and fungus from one client to another.", "PIDAC (2026)"),
]) + '''
{{fig:foot_inspect}}
{{fig:nails}}
{{fig:shoes}}
{{fig:foot_ulcer}}
''' + box("deeper", "\"Straight across\" or \"follow the curve\"?", '''<p>Some texts teach cutting toenails in a gentle curve (Christianson &amp; Morris, 2024). Diabetes Canada (n.d.) and the international guideline on preventing foot ulcers (Bus et al., 2024) both say straight across. Alberta Health Services adds a useful detail: leave the corners a little longer, and smooth them with a file (AHS, 2026). This book teaches straight across for toenails. Fingernails can be shaped to the fingertip.</p>''') + box("teach", "Feet and diabetes: what to teach", '''<ul>
<li>Look at your feet every day, top and bottom. Use a mirror or ask someone to look.</li>
<li>Wash every day in lukewarm water, below 37 °C, and dry between the toes. Do not soak.</li>
<li>Use moisturizer on heels and soles, not between the toes.</li>
<li>Never walk barefoot, indoors or out. Check inside your shoes before you put them on.</li>
<li>Do not cut corns or calluses, and do not use corn medicine from the drugstore.</li>
<li>For a cut, blister, colour change, swelling or new warmth, get help the same day.</li>
</ul>
<p>Sources: Diabetes Canada (n.d.); Schaper et al. (2023), for the water temperature.</p>''') + box("life", "Feet and nails at different ages", '''<ul>
<li><strong>Infants:</strong> file soft nails while the baby sleeps, or use baby nail scissors with rounded tips. Press the fingertip away from the nail.</li>
<li><strong>Children:</strong> check that shoes still fit.</li>
<li><strong>Older adults:</strong> nails thicken, and reaching the feet gets hard. Long, thick nails cause pain and falls. Refer early.</li>
<li><strong>People without stable housing:</strong> wet socks and long hours on their feet cause serious foot problems. Clean, dry socks are a real treatment.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report an open area, blister, drainage, or a hot, red (or darker), swollen foot <strong>the same day</strong>. Call now for a foot that has suddenly become cold, pale or grey, and painful, or for black tissue.</p>
''' + sbar("\"This is Nadia, RPN with home care, about Robert Beaulieu, date of birth November 30, 1953. I have found an open sore on the bottom of his left foot.\"",
 "\"He has had type 2 diabetes for 20 years and has no feeling below the ankles. He did not know that it was there.\"",
 "\"The sore is 1.5 cm across, under the big toe joint, with yellow drainage. The foot is swollen and warmer than the right. His temperature is 37.9 °C.\"",
 "\"I think it is infected, and that he needs to be seen today. Can you see him this afternoon, or should he go to the emergency department? I have told him to stay off that foot.\"") + '''
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-05-16 1100. Feet washed and dried, not soaked (type 2 diabetes). Skin intact, including between toes. Both feet warm, pedal pulses present, no swelling. Feels light touch on R foot; cannot feel it on L great toe, reported to RN. Toenails thick and 4 mm past toe ends: not cut. Referral to foot care nurse sent. Moisturizer to heels. Client showed how to check soles with mirror. ——— P. Singh, PN student")
