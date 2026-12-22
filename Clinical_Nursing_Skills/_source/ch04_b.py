from lib import steps, box, table, doc, sbar, skill_open

NPI = "NPIAP et al. (2026)"
HCA = "Christianson &amp; Morris (2024)"

BATH = skill_open(
 '<p>A bed bath cleans a client who cannot get to a tub or shower. It removes sweat, body fluids and microorganisms, comforts the person, and lets you assess the whole skin (see <a href="#fig-skin_layers">{{ref:skin_layers}}</a> for its layers). A <strong>complete bed bath</strong> means that you wash the whole body. In an <strong>assisted</strong> or <strong>partial</strong> bath the client does what they can, and you help with the rest, or you wash only the face, hands, underarms and perineal area.</p>',
 "Order, authority and assignment", '<p>Bathing is not a controlled act and needs no order. RNs and RPNs give this care, and can assign it to an unregulated care provider when the client\'s condition allows it. Check for activity limits, precautions, lines, drains, casts and dressings before you start. In Ontario long-term care homes, each resident must be bathed at least twice a week, by the method they choose, and more often if their hygiene needs require it. A full-body sponge bath counts (O. Reg. 246/22, s. 37).</p>',
 ["Basin of warm water and a bath thermometer, <strong>or</strong> a package of disposable bathing cloths", "pH-balanced, no-rinse or mild skin cleanser", "At least 4 washcloths (<a href=\"#fig-washcloth\">{{ref:washcloth}}</a>) and 3 towels", "Bath blanket or top sheet, and clean clothing or gown", "Moisturizer, deodorant and other products the client likes", "Clean gloves, and a gown if you may be splashed", "Linen bag or hamper, and clean linen if the bed will be changed"]) + '''
{{fig:washcloth}}
{{fig:wash_basin}}
<h2 id="{ID}-temperature">How warm should the water be?</h2>
<p>Measure the temperature. Do not guess. Alberta Health Services [AHS] (2025a) gives safe temperatures for assisted baths and showers, shown in Table 4.2. A British Columbia care text sets a lower limit, with no bath water above 40 °C (Christianson &amp; Morris, 2024). These numbers were written for tubs and showers, and we use them here for the basin as well. Follow your agency's policy. Then let the client feel the water, if they can, and adjust it for comfort. People with neuropathy, a spinal cord injury or a thin, fragile skin can be burned by water that does not feel hot to them.</p>
''' + table("Table 4.2 Safe water temperatures for bathing", ["Who, or what", "Temperature", "Source"], [
 ["Client 13 years or older", "38 to 43 °C", "AHS (2025a)"],
 ["Client 12 years or younger", "36.7 to 38 °C", "AHS (2025a)"],
 ["Upper limit at the tap in long-term care homes in Ontario", "Not above 49 °C. This is too hot to bathe in: it must be mixed with cold water.", "O. Reg. 246/22, s. 96"]]) + '''
<h2 id="{ID}-order">What to wash first</h2>
<p>Work from clean areas to less clean areas, and wash the perineal area last (Table 4.3).</p>
{{tab:bath_order}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 4.4 Giving a complete bed bath (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Check the care plan for activity limits, precautions, allergies to products, and lines or tubes. Offer pain medication first if moving hurts, and wait until it works.", "Turning a client the wrong way can cause harm. Care given without pain control is remembered.", "Standard nursing practice"),
 (False, "Ask about preferences: time, products, privacy, who helps, and what the client will do alone. Offer the toilet. Close windows and doors, and warm the room.", "The client keeps control, and does not have to stop partway through.", "Schachter et al. (2009); " + HCA),
 (True, "Fill the basin (<a href=\"#fig-wash_basin\">{{ref:wash_basin}}</a>). Check the water with a thermometer: 38 to 43 °C for anyone 13 or older, and 36.7 to 38 °C for a younger child, unless your agency sets a lower limit.", "Hot water burns, and clients with poor sensation may not feel it.", "O. Reg. 246/22, s. 96 (upper limit for hot water in long-term care homes); AHS (2025a)"),
 (False, "Let the client feel it. Keep the basin off the client's bed while you step away.", "The client can tell you if it is too hot. A basin on the bed can spill.", "AHS (2025a)"),
 (False, "Cover the client with a bath blanket, then remove the gown and top linen from underneath. If there is an intravenous line, take the gown off the free arm first. Do not disconnect the line to change a gown.", "Keeps the client warm and covered. An open line can let in air or microorganisms.", "Standard nursing practice"),
 (True, "Put on gloves for contact with body fluids, broken skin, mucous membranes or soiled linen. Gloves are not needed to wash healthy, intact skin. Change them, and clean your hands, when you move from a dirty area to a clean one.", "Gloves protect against body fluids. Worn for everything, they carry microorganisms from place to place.", "Provincial Infectious Diseases Advisory Committee [PIDAC] (2025b)"),
 (False, "Wash the eyes with water only, from the inner corner outward (Section 4.8). Then wash the face, ears and neck. Ask about soap on the face.", "Protects the eyes, and avoids drying the face.", HCA),
 (False, "Wash, rinse and pat dry one part at a time: arms, chest, abdomen, then legs. Use light pressure. Uncover only that part, and cover it again. Lift each skin fold and breast, look, clean and dry well.", "Rubbing damages fragile skin. Moisture left in folds causes skin breakdown. Covering keeps the client warm and private.", NPI + "; " + HCA),
 (False, "Place the hands, and the feet if the client does not have diabetes, in the basin for a few minutes if the client enjoys it. Dry between the fingers and toes.", "Cleans and comforts. People with diabetes should not soak their feet (Section 4.7).", HCA + "; Diabetes Canada (n.d.)"),
 (True, "Look at all of the skin as you go, above all at the sacrum, hips, elbows, heels, the back of the head, and under any device. Do not massage or rub over a bony area, or on skin that is red, dark, painful or a different temperature.", "The bath is the best time to find early damage. Vigorous rubbing can injure the tissue more.", NPI + "; National Institute for Health and Care Excellence [NICE] (2014)"),
 (False, "Change the water when it is cool, soapy or soiled, and always before perineal care.", "Used water spreads microorganisms. Cool water chills the client.", HCA),
 (True, "<strong>Never walk away from a raised bed.</strong> Before you leave the bedside, lower the bed, lock the brakes and give the client the call bell, or have someone stay. Set the rails as the care plan directs.", "Falls happen while the nurse is away, and a raised bed makes the fall worse.", "Accreditation Canada (2020)"),
 (False, "Turn the client on their side, and wash and dry the back. Then give perineal care last, with fresh water, cloths and gloves (Section 4.2).", "Works from clean to less clean.", HCA),
 (False, "Put moisturizer on dry skin. Keep it out of wet skin folds and from between the toes.", "Moisturizer protects dry skin. In a closed, damp place it adds to the moisture.", NPI + "; Diabetes Canada (n.d.)"),
 (False, "Help the client to dress, starting with the weaker arm. Change damp linen, and smooth out wrinkles.", "Dressing the weaker side first needs less movement of that arm.", "Standard nursing practice"),
 (False, "Clean and disinfect the basin, dry it, and store it by your agency's method. Use it only for bathing, and for one client only. Complete the after-care routine (Section 1.1).", "Bath basins often carry microorganisms, including resistant ones.", "Johnson et al. (2009); Marchaim et al. (2012)"),
]) + '''
<h2 id="{ID}-shower">Helping a client in the tub or shower</h2>
<p>Many clients would rather have a shower than a bed bath, and getting there is good exercise. The two dangers are burns and falls. The British safety regulator says that many scalds in health and social care have been fatal, and that they happened mainly in a bath or shower (Health and Safety Executive, n.d.).</p>
<ol>
<li><strong>Decide whether it is safe today.</strong> A client who is weak or frail never stands in a shower alone. Use a shower chair, or give a bed bath. Check whether a dressing, a cast or an intravenous site has to stay dry.</li>
<li><strong>Get the room ready first.</strong> Warm it. Take away loose rugs. Put in the shower chair or a rubber mat. Check that the grab bars are firm, and that you know how to call for help from that room.</li>
<li><strong>Run the water, and measure it before the client is in it</strong> (Table 4.2). Fill a tub before the client gets in. Then let the client feel the water. When two staff help, one of them runs the water, checks it, charts the temperature and does the washing (AHS, 2025a). That way, nobody assumes that the other person checked.</li>
<li><strong>Help the client to undress just before they get in</strong>, so that they do not get cold.</li>
<li><strong>Stay.</strong> If the client stands to shower, or is weak, stay in the room, and draw the curtain for privacy. A client who is independent may want to be alone. Show them the grab bars and the call bell, and check on them at least every 5 minutes.</li>
<li><strong>Watch for faintness.</strong> Warm water can make a person feel faint, sick or tired. Keep a bath to 20 minutes or less. Stop at the first sign of weakness.</li>
<li><strong>Turn the water off, and drain the tub, before the client gets out.</strong> Dry the client well, and look at the skin as you would in a bed bath.</li>
</ol>
<p>Source, unless another is named: Christianson and Morris (2024). A client who has seizures should have a shower and not a bath (Chapter 18).</p>
<h2 id="{ID}-basin">Basin, disposable cloths or chlorhexidine?</h2>
<ul>
<li><strong>Basins can hold microorganisms.</strong> In one study of 92 basins from 3 hospitals, 98% grew bacteria (Johnson et al., 2009). In a larger study of 1,103 basins from 88 hospitals in the United States and Canada, 62% were contaminated with common hospital organisms (Marchaim et al., 2012). These studies show contamination, not infection, but they are a good reason to clean, dry and not share a basin.</li>
<li><strong>Disposable, no-rinse cloths are a good option.</strong> A systematic review found that washing without water was at least as good as a traditional bed bath for skin problems and for how completely clients were washed (Groven et al., 2017). Warm the package only as the label directs, test a cloth on your inner forearm, and do not flush the cloths.</li>
<li><strong>Chlorhexidine bathing is for certain clients only.</strong> Infection control experts recommend a daily chlorhexidine bath for clients in intensive care who are older than 2 months, to help prevent bloodstream infection from central lines (Buetti et al., 2022). For general hospital units, a trial in 53 hospitals did not find a significant overall reduction in infections (Huang et al., 2019). A Cochrane review rated the evidence in intensive care as very uncertain (Lewis et al., 2019). Follow the order or policy. Keep chlorhexidine away from the eyes, ears and mouth, and do not use it on anyone with an allergy to it.</li>
</ul>
{{fig:skin_layers}}
''' + box("safety", "\"But I was taught to give a back massage\"", '''<p>You may still see nurses rub red areas to "bring the blood back". The evidence does not support it. The current guideline says to avoid vigorous massage or rubbing of skin at risk (NPIAP et al., 2026), and NICE (2014) says not to offer massage or rubbing to prevent a pressure injury. A gentle back rub for comfort, on healthy skin, with the client's consent and away from bony areas, is a different thing, and many clients welcome it.</p>''') + box("life", "Bathing at different ages", '''<ul>
<li><strong>Infants:</strong> use lukewarm water (36.7 to 38 °C). Support the head (<a href="#fig-infant_bath">{{ref:infant_bath}}</a>), keep one hand on the baby at all times, and never turn away, even for a second. Keep the baby warm, and wash the face first.</li>
<li><strong>Children:</strong> let the child wash first and hold a toy. Ask a parent how they do it at home. Older children and teenagers need real privacy.</li>
<li><strong>Older adults:</strong> skin is thinner, drier and tears easily. Use a gentle, pH-balanced cleanser, less often, and moisturize. Pat, do not rub.</li>
<li><strong>Clients with dementia:</strong> fighting a bath usually means fear, pain or cold. In a randomized trial, a person-centred shower or an in-bed towel bath (with warm, moist towels and no-rinse soap) reduced aggressive incidents by 53% to 60% (Sloane et al., 2004). Keep the client covered, leave the part that upsets them most until last, talk calmly, and stop and try later if the client is upset.</li>
<li><strong>Larger clients:</strong> get help to lift skin folds, look at the base of every fold, and dry it well.</li>
</ul>''') + '''
{{fig:infant_bath}}
<h2 id="{ID}-report">What to report</h2>
<p>Report new redness or darkening that does not fade, broken skin, a rash in a fold, bruises without a clear cause, swelling, a hot or painful calf, shortness of breath when lying flat, or new confusion. Unexplained injuries may be a sign of abuse: tell the nurse in charge the same day. Section 18.6 covers how to ask, and what you must report.</p>
''' + sbar("\"This is Devon, RPN on 3 East, about Iris Cardinal, date of birth June 3, 1948. I have just finished her bath and found a new dark area on her sacrum.\"",
 "\"She had a stroke 4 days ago and cannot turn by herself. Her skin was intact in yesterday's charting.\"",
 "\"The area is 4 by 3 cm, purple, warmer and firmer than the skin around it, and painful when touched. The skin is not broken. I think this may be a deep tissue pressure injury.\"",
 "\"I have turned her off it. Can you come and assess it with me now? I would like a wound care referral and a better mattress.\"") + '''
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-04-23 0930. Assisted bed bath with disposable cloths. Washed own face, hands and chest. Skin warm, dry and intact. Folds under breasts clean and dry. Skin over sacrum and both heels same colour, temperature and firmness as skin nearby. No pain on touch. Moisturizer to lower legs. Shortness of breath when flat for 2 min; settled with head of bed raised, SpO₂ 95% on room air. ——— D. Moreau, RPN")

PERI = skill_open(
 '<p>Perineal care is washing the genital and anal areas. It removes urine, stool and discharge, which break down the skin, and it reduces odour and discomfort. It is part of the daily bath, and is also given after each time a client is incontinent. Clients who can wash themselves should be offered the chance.</p>',
 "Order, authority and consent", '<p>Washing the outside of the genital area is not a controlled act and needs no order. RNs, RPNs and trained unregulated care providers give this care. Putting anything <em>into</em> the vagina, urethra or rectum is a controlled act, and is not part of perineal care. Ask for consent for this step on its own, even if the client has agreed to a bath. If the client says no, find out why, offer choices (a different caregiver, a later time, washing themselves), and respect the answer.</p>',
 ["Clean gloves, 2 pairs or more", "Basin of fresh warm water (38 to 43 °C for an adult) and a mild cleanser, <strong>or</strong> disposable perineal cloths", "4 or more washcloths, and towels", "Waterproof pad", "Skin protectant (barrier) product if the client is incontinent", "Clean brief or pad, if used", "Bath blanket for draping"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 4.5 Giving perineal care (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Explain this step in plain words, offer choices, agree on a stop signal, and ask for consent.", "Consent is needed for each part of care. Unwanted touch can bring back past trauma.", "CNO ({y:consent}); Schachter et al. (2009)"),
 (False, "Hand over a warm, soapy cloth if the client can wash alone. Give privacy, and check afterwards that the area is clean and dry.", "Independence protects dignity.", HCA),
 (False, "Place the waterproof pad. Drape the client with the bath blanket so that only the perineal area shows. Help them to lie on their back with knees bent, or on their side if that is easier.", "Keeps the bed dry and the client covered. Hip pain or contractures may make the back position impossible.", HCA),
 (False, "Clean your hands and put on clean gloves. If there is stool, wipe most of it away first with a disposable cloth, wiping toward the back. Then change gloves and clean your hands.", "Gloves are needed for contact with mucous membranes, urine and stool. Removing stool first keeps it away from the urethra.", "PIDAC (2025b)"),
 (True, "<strong>Client with a vulva:</strong> gently separate the labia. Wash from front to back, from the urethra toward the anus (<a href=\"#fig-perineum\">{{ref:perineum}}</a>), one stroke at a time. Use a clean section of cloth for every stroke.", "Wiping forward carries bowel bacteria to the urethra.", "Nurses Specialized in Wound, Ostomy and Continence Canada et al. (2020); AHS (2025b)"),
 (False, "Wash the folds on each side, then rinse and pat dry. Do not wash inside the vagina.", "Skin folds that stay damp break down more easily. The inside of the vagina does not need washing.", "Nurses Specialized in Wound, Ostomy and Continence Canada et al. (2020); AHS (2025b); standard nursing practice"),
 (False, "<strong>Client with a penis:</strong> hold it gently. If there is a foreskin and it moves easily, draw it back. Wash from the tip outward in a circle, with a clean section of cloth each time. Rinse and dry. Then wash the shaft toward the body, the scrotum, and the skin behind it.", "Secretions collect under the foreskin. Moving away from the urethra keeps bacteria away from it.", HCA),
 (True, "<strong>Slide the foreskin forward over the tip again at once.</strong> Never force a foreskin back. If it will not come forward, get help right away.", "A foreskin left back can tighten and cut off the blood supply (paraphimosis). This is an emergency.", "Dave et al. (2018); Nurses Specialized in Wound, Ostomy and Continence Canada et al. (2020); Shenot (2025)"),
 (False, "If there is a urinary catheter, hold it still where it leaves the body, and wash the catheter away from the body. Do not pull (Chapter 9).", "Pulling injures the urethra. Wiping toward the body carries bacteria in.", "Standard nursing practice"),
 (False, "Turn the client on their side. Wash the buttocks and the anal area last, from front to back. Never put a used cloth back in the clean water. Pat dry, and look at the skin between the buttocks.", "The anal area has the most bacteria. The skin here is at high risk from moisture and pressure.", HCA),
 (False, "Remove your gloves, clean your hands, and put on clean gloves to apply a thin layer of skin protectant if the client is incontinent. Put on a clean brief or pad only if needed.", "Skin that is often wet with urine or stool breaks down.", NPI + "; agency policy"),
 (True, "Remove the pad and gloves, clean your hands, cover the client and complete the after-care routine (Section 1.1). Thank the client, and ask how that was for them.", "Gloves that have touched this area contaminate everything they touch next.", "PIDAC (2025b)"),
]) + '''
{{tab:peri_direction}}
{{fig:perineum}}
''' + box("safety", "The foreskin: three rules", '''<ol>
<li><strong>Never force it.</strong> Forcing causes pain, bleeding and scarring.</li>
<li><strong>Do not draw back a young child's foreskin.</strong> It separates from the tip of the penis slowly, over years. It may not draw back fully until age 3 to 5, or even until after puberty. Wash the outside only (Canadian Paediatric Society, 2021).</li>
<li><strong>Always put it back.</strong> A foreskin left drawn back after a catheter is inserted or the client is examined is a known cause of paraphimosis (Shenot, 2025). Washing carries the same risk. Chart that you have returned it.</li>
</ol>''') + '''
<h2 id="{ID}-incontinence">After an episode of incontinence</h2>
<p>Change wet or soiled pads as soon as you can. Clean gently with a mild, pH-balanced cleanser, not with ordinary bar soap, pat dry, and use a skin protectant (NPIAP et al., 2026). Skin that stays wet can develop <strong>incontinence-associated dermatitis</strong>: sore, red or darker skin that is spread over the area that gets wet, often in the folds. A pressure injury is usually over a bone and has a clearer edge. The two can occur together. Check what is causing the incontinence. New incontinence in an adult is a symptom, not a normal part of aging.</p>
''' + box("life", "Perineal care at different ages", '''<ul>
<li><strong>Infants and toddlers:</strong> clean from front to back at each diaper change. Clean only what you can see. Do not open the labia widely or draw back the foreskin.</li>
<li><strong>Children:</strong> tell the child, in words the family uses, who may help them wash and why. Have a parent present if the child wants one.</li>
<li><strong>Teenagers:</strong> offer a same-gender caregiver, a door that closes, and the cloth.</li>
<li><strong>After birth:</strong> a squeeze bottle of warm water over the perineum is gentler than a cloth. Pat dry from front to back, and look at any stitches.</li>
<li><strong>Older adults:</strong> tissue is thin and dry after menopause and tears easily. Use no-rinse cleanser and very light pressure.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report unusual discharge or odour, bleeding, sores, swelling, broken skin, pain, or burning when passing urine. Call the prescriber or the nurse in charge <strong>at once</strong> for a foreskin that cannot be slid forward. Report any injury that could mean abuse, and any disclosure of abuse, right away (Section 18.6).</p>
''' + sbar("\"This is Lena Fiddler, RN, 5 South, about Mateo Reyes, date of birth February 9, 1957. His foreskin is stuck behind the tip of his penis and I cannot bring it forward.\"",
 "\"He had a catheter put in this morning. The foreskin was not returned, and I found this during his wash at 1400.\"",
 "\"The tip is swollen, dark and very painful, 8 out of 10. I think this is paraphimosis.\"",
 "\"I need you to come now. What can I give him for pain while we wait?\"") + '''
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-04-25 1015. Perineal care after incontinence of loose stool, with verbal consent and wife present at client's request. Foreskin drawn back easily, cleaned and returned to normal position. Skin between buttocks pink and moist, intact, 6 × 4 cm, blanches. Skin protectant applied. Client states \"a bit sore.\" RN informed of third loose stool this shift. ——— L. Adeyemi, PN student")

ORAL = skill_open(
 '<p>Mouth care keeps the mouth comfortable and the teeth healthy, and it removes the film of bacteria called <strong>plaque</strong>. Bacteria from the mouth can be breathed into the lungs, above all in clients who are ill, weak or lying down. Help with mouth care is often missed in busy hospitals, so plan it as you would any other treatment.</p>',
 "Order, authority and assignment", '<p>Routine mouth care is not a controlled act and needs no order. RNs, RPNs and trained unregulated care providers give it. Medicated rinses are medications, and need an order (Chapter 12). In Ontario long-term care homes, every resident must be offered mouth care in the morning and in the evening, and an annual dental assessment (O. Reg. 246/22, s. 38).</p>',
 ["Soft toothbrush, for this client only", "Fluoride toothpaste", "Cup of water, and a straw if the client can use one safely", "Emesis basin and towel", "Floss or small brushes for between the teeth (<a href=\"#fig-oral_tools\">{{ref:oral_tools}}</a>)", "Alcohol-free rinse, if the client likes it", "Water-based lip moisturizer", "Clean gloves, and a mask and eye protection if you may be splashed", "Penlight"]) + '''
{{fig:oral_tools}}
<h2 id="{ID}-evidence">Does mouth care prevent pneumonia?</h2>
<ul>
<li><strong>Clients on a ventilator:</strong> in a review of 15 trials, daily toothbrushing was linked to about a third fewer cases of hospital-acquired pneumonia, and to fewer deaths in intensive care (Ehrenzeller &amp; Klompas, 2024).</li>
<li><strong>Hospital clients not on a ventilator:</strong> the evidence used to be weak. A 2026 trial of 8,870 clients in 3 Australian hospitals found less pneumonia when units improved mouth care: 1.0% of clients had pneumonia without the program, and 0.7% with it (White et al., 2026).</li>
<li><strong>Long-term care:</strong> a Cochrane review found too little good evidence to say that professional mouth care prevents pneumonia better than usual care (Cao et al., 2022). Mouth care is still needed for comfort, eating and dental health.</li>
<li><strong>Chlorhexidine rinse:</strong> current guidance says it is generally not recommended for preventing pneumonia in ventilated clients, because the benefit is doubtful, and some studies (not all) linked it to more deaths (Klompas et al., 2022). Studies in Toronto intensive care units found that replacing it with a mouth care bundle did not change deaths, and mouths were healthier (Dale et al., 2021). A dentist or prescriber may still order it for a short time, for example for gum disease.</li>
</ul>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 4.7 Mouth care for a conscious client (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Check for swallowing problems, loose teeth, mouth sores, recent mouth surgery, oxygen, and bleeding risk (low platelets or an anticoagulant).", "Each of these changes how you give the care.", "Standard nursing practice"),
 (True, "Sit the client upright with the chin level. If they must stay in bed, raise the head of the bed as far as is allowed, or turn them on their side. Do not tip the head back.", "Fluid runs forward and out, not into the airway.", "Fraser Health (2017); Wener &amp; Yakiwchuk (2018); NHS Scotland (n.d.)"),
 (False, "Place a towel under the chin. Put everything in reach, and let the client do as much as they can. A thick or padded handle helps a weak grip.", "Independence keeps skills. A thin handle is hard to hold with arthritis or after a stroke.", "Wener &amp; Yakiwchuk (2018)"),
 (False, "Clean your hands and put on gloves. Remove any dentures or partial dentures (Section 4.5). Look at the lips, gums, tongue, cheeks and the roof of the mouth with a penlight (<a href=\"#fig-mouth\">{{ref:mouth}}</a>).", "Gloves are needed for contact with mucous membranes. Sores and white patches hide under dentures.", "PIDAC (2025b)"),
 (False, "Wet the soft brush and add a small amount of fluoride toothpaste.", "Too much foam is hard to manage and makes some clients gag.", "First Nations Health Authority (n.d.); Wener &amp; Yakiwchuk (2018)"),
 (False, "Hold the bristles at about 45 degrees to the gum line. Brush the outside, inside and chewing surfaces of all the teeth with small, gentle strokes (see <a href=\"#fig-brush_model\">{{ref:brush_model}}</a>, on a model).", "Plaque builds up where the tooth meets the gum.", HCA),
 (False, "Brush the tongue gently from back to front. Stop if the client gags.", "Bacteria on the tongue cause bad breath.", "Bertone et al. (2010)"),
 (True, "Let the client spit into the basin as often as they need to. Give only small sips to rinse. If they cough, choke or sound wet, stop, keep them upright, and use suction to clear the mouth.", "These are signs that fluid is going toward the airway.", "Fraser Health (2017); Wener &amp; Yakiwchuk (2018)"),
 (False, "Clean between the teeth once a day, if the client agrees and it is safe.", "The brush does not reach between the teeth.", "First Nations Health Authority (n.d.)"),
 (True, "If platelets are very low, do not brush or floss until you have checked the order or policy. Clean with moist gauze instead. A client who takes an anticoagulant can brush, with a soft brush and gentle strokes.", "Bleeding from the gums can be hard to stop.", "Wener &amp; Yakiwchuk (2018); Hamilton Health Sciences (2014)"),
 (False, "Wipe the face and put on a water-based lip moisturizer. Near oxygen, do not use petroleum jelly.", "Petroleum products can burn near oxygen, and can harm the lungs if they are breathed in.", "NHS Scotland (n.d.)"),
 (False, "Rinse the brush and stand it up to dry, away from other clients' brushes. Keep the client upright for a while, complete the after-care routine (Section 1.1), and repeat the care at least morning and evening.", "Plaque grows back quickly. Twice a day is the minimum for clients in hospital and long-term care.", "U.S. Department of Veterans Affairs (2021); O. Reg. 246/22"),
]) + '''
{{fig:brush_model}}
{{fig:mouth}}
''' + table("Table 4.8 What you may see in the mouth, and what to do", ["Finding", "It may be", "What to do"], [
 ["White patches that wipe off and leave a sore base", "Thrush (candidiasis)", "Report it. It needs medication, and a new toothbrush when treatment starts and ends."],
 ["Dry, cracked lips; thick, sticky saliva", "Dry mouth, often from medication, oxygen or breathing through the mouth", "Offer water if allowed, saliva substitute and lip moisturizer. Avoid rinses with alcohol."],
 ["Red, puffy gums that bleed with brushing", "Gum disease (gingivitis)", "Keep brushing gently. Suggest a dental visit."],
 ["Food held in one cheek", "Weakness on that side, for example after a stroke", "Clear it. Report it, because the client may not be swallowing safely."],
 ["A sore or lump that lasts more than 2 weeks", "Could be mouth cancer", "Report it for an urgent dental or medical assessment."],
 ["A loose or broken tooth", "Choking risk", "Report it at once, and before any surgery or intubation."]],
 "Sources: Wener &amp; Yakiwchuk (2018) for thrush, dry mouth and pocketed food; the other rows are standard nursing practice.") + box("teach", "When a client refuses mouth care", '''<p>Find out why. The mouth may hurt, the toothpaste may taste wrong, or the client may not understand what you want. Try a different flavour or just water, use an electric toothbrush, or try again later. For a client with dementia, show the action on yourself, place your hand over theirs to guide the brush, and start with the front teeth. Never force a brush into a closed mouth.</p>''') + box("life", "Mouth care at different ages", '''<ul>
<li><strong>Before teeth:</strong> wipe the gums with a clean, damp cloth.</li>
<li><strong>Young children:</strong> an adult brushes for them. Under age 3, a health professional decides whether the child needs fluoride toothpaste. If so, use an amount the size of a grain of rice. From 3 to 6, use an amount the size of a pea (Canadian Dental Association, n.d.).</li>
<li><strong>Older adults:</strong> many now keep their own teeth, with crowns, bridges and implants that need careful cleaning. Dry mouth from medications raises the risk of decay.</li>
<li><strong>Cancer treatment:</strong> a sore, inflamed mouth (mucositis) needs very gentle, frequent care and pain control. Follow the cancer program's mouth care plan.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report pain, sores, bleeding that does not stop in a few minutes, white patches, a loose tooth, trouble swallowing, or coughing during mouth care. Ask for a swallowing assessment if the client coughs or sounds wet when rinsing.</p>
''' + sbar("\"This is Kofi, RPN, about Anna Petrov, date of birth October 12, 1950. She coughed and had a wet voice each time she rinsed her mouth this morning.\"",
 "\"She came in yesterday with weakness on her left side. She is on a regular diet.\"",
 "\"There was breakfast still in her left cheek. Her SpO₂ is 93%, down from 96%. I am worried that she is not swallowing safely.\"",
 "\"I have kept her upright and stopped food and drink. Can you order a swallowing assessment, and tell me what to do about her noon medications?\"") + '''
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-04-27 0815. Mouth care with client sitting at bedside. Brushed own teeth with built-up handle; help needed for back teeth. Gums pink, small amount of bleeding at lower front teeth, stopped in 1 min. Tongue moist. No sores. No coughing with rinsing. Asked for mint-free toothpaste; added to care plan. ——— K. Boateng, RPN")
