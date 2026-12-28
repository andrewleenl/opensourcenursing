from lib import steps, box, table, doc, sbar, skill_open

ORN = "Ernstmeyer &amp; Christman (2023)"
BB = "B. Braun (2016)"
AORN = "AORN (2025)"
RP = "PIDAC (2025)"
SNP = "Standard nursing practice"
TRU = "Thompson Rivers University [TRU] (2018)"
TR = "TRU (2018)"
PIP = "PIDAC (2014)"
WC4 = "Orsted et al. (2025)"
IW25 = "IWII (2025)"
BC = "BCPNSWC (2015)"

FIELD = skill_open('''<p>A <strong>sterile field</strong> is a small area, usually a drape or the inside of an opened kit, that has no living germs on it (<a href="#fig-field">{{ref:field}}</a>). You work from it so that nothing that enters the client's body has touched anything else. You need one for urinary catheters (Chapter 9), central line dressings (Section 14.11), and wound care that calls for sterile technique.</p>
<p>Nobody can see a germ land. So a sterile field works only if everyone follows the same rules, and says so out loud when a rule is broken.</p>{{fig:field}}''',
 "sterile fields", '''<p>Setting up a sterile field is not a controlled act. What you do with it often is, such as inserting a catheter or packing a deep wound, and then you need an order, a directive or the authority to initiate (CNO, {y:scope}).</p>
<p>RPNs and RNs both do this skill. Anyone in the room, including a student, should speak up when they see contamination.</p>''',
 ["Wrapped sterile kit or sterile drape, checked", "Extra sterile supplies in peel pouches, checked", "Sterile solution, unopened and in date, if you need it", "Sterile forceps", "A clean, dry, flat surface at waist height or higher, such as an overbed table", "Disinfectant wipe for the surface", "Alcohol-based hand rub", "Sterile gloves in your size (Section 15.2)", "Garbage bag, placed so that you never reach over the field to use it"]) + '''
<h2 id="{ID}-evidence">Rules, and what stands behind them</h2>
<p>Textbooks list the rules of a sterile field as if they were all proven. They are not. Some have been tested. Others are sensible habits that experts agree on. Follow all of them, and know which is which.</p>
''' + table("Table 15.4 Sterile field rules and the evidence for them", ["Rule", "Why", "What supports it"], [
  ("Open it just before you need it", "Germs settle out of the air onto an open tray", "<strong>Tested.</strong> Uncovered operating room trays: of 27 that were clean at the start, 4% were contaminated at 30 minutes, 15% at 1 hour and 30% at 4 hours. Trays under a sterile towel: none (Dalstrom et al., 2008)"),
  ("The outer 2.5 cm (1 inch) is not sterile", "Edges hang, curl and get touched", "Expert consensus. We found no study of the number"),
  ("Below the waist or the table top is not sterile", "You cannot see it", "Expert consensus"),
  ("Never turn your back on it", "You cannot vouch for what you did not see", "Expert consensus"),
  ("Wet means contaminated", "Fluid carries germs through cloth or paper. This is called <strong>strike-through</strong>", "Expert consensus, and a known route"),
  ("Do not reach, talk, cough or sneeze over it", "Skin scales and droplets fall", "Expert consensus"),
 ], "Sources: Dalstrom et al. (2008), a study of 45 trays opened in empty operating rooms or rooms with light traffic, not at bedsides; Ernstmeyer and Christman (2023). The operating room nurses' association (AORN) also says to set up as close as possible to the time of use (Association of periOperative Registered Nurses [AORN], 2025).") + '''
<p>There is no safe number of minutes in the study above. The risk simply grows. If you are called away, cover the field only if your policy describes how. If it was out of your sight, throw it out and start again.</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 15.5 Setting up a sterile field (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "Help the client to the toilet, give pain relief, and ask them not to touch or reach over the field.", "Once you open the field, you cannot leave it.", SNP),
  (False, "Close the window or door, turn off the fan, and move the curtain away.", "Moving air carries dust and germs.", IW25),
  (False, "Wipe the table and let it dry. Raise it to waist height or higher.", "A wet surface soaks through the wrapper.", ORN),
  (True, "<strong>Check every package:</strong> sealed, dry, no tears, in date, and the sterilization indicator has changed colour. If anything is wrong, do not use it.", "A torn, wet or opened package is not sterile, whatever the date says.", "PIDAC (2013); " + AORN),
  (False, "Clean your hands.", "Your hands are the most likely source of germs.", PIP),
  (False, "<strong>Open the first flap away from you,</strong> with your arm around the side and not over the top (<a href=\"#fig-openkit\">{{ref:openkit}}</a>). Touch only the outside corner.", "If you opened it toward you first, you would have to reach over the open kit later.", ORN + "; " + TRU),
  (False, "Open the side flaps one at a time, each with the hand on that side. Hold them so that they do not spring back.", "Your arm stays off the field.", ORN),
  (False, "Open the last flap toward you. Step back if your clothes are close.", "Your uniform is not sterile.", ORN),
  (False, "<strong>Treat the outer 2.5 cm as not sterile.</strong> Keep every item inside it.", "It is the only part that bare hands may touch.", ORN),
  (False, "Peel open pouches with both thumbs, and let each item <strong>drop onto the field from about 15 cm</strong> (6 inches). Do not let it touch the outside of the pouch. Do not toss it.", "From higher, it may roll off. From lower, your hands come too close.", ORN),
  (False, "Pour solution last. Check the label first (<a href=\"#fig-saline_bottle\">{{ref:saline_bottle}}</a>). Drop the sterile cup near the edge with your supplies, or move it there with sterile forceps, <strong>never with bare hands</strong>. Hold the bottle at the side of the field, and <strong>pour slowly, without splashing or touching the cup</strong>.", "You are not gloved yet. A wet field is contaminated.", ORN + "; " + TR),
  (False, "<strong>Keep it in sight, and at waist height or higher.</strong> Put on sterile gloves beside it, not over it.", "You can only vouch for what you watched.", ORN),
  (True, "<strong>If something touches it or soaks it, if it was out of your sight, or if you are not sure, say so and start again.</strong>", "Doubt means not sterile. Extra supplies cost less than an infection.", AORN),
  (False, "Do the procedure. Throw out what is left. Complete your after-care routine (Section 1.1).", "Opened supplies cannot be saved for another client.", SNP),
 ]) + '''
{{fig:openkit}}
{{fig:saline_bottle}}
<p>Sources disagree on how high to hold the bottle. One says about 15 cm (Ernstmeyer &amp; Christman, 2023), and another says about 5 cm above the cup (TRU, 2018). They agree on the rest: do not touch, do not splash. Single-use containers of saline are simplest. Never save an open bottle for another client. If your policy lets you keep one for the same client, write the date and time on it, and throw it out within 24 hours (BCPNSWC, 2015).</p>
''' + box("life", "sterile fields at every age", '''<ul>
<li><strong>Children:</strong> a second person holds and distracts the child, and a caregiver stays close. Open the field out of reach, at the last minute.</li>
<li><strong>Confusion or dementia:</strong> explain one step at a time. Give the client something to hold. Ask for help, rather than hoping that they will not reach out.</li>
<li><strong>Home:</strong> choose a clean, dry, hard surface. Ask for pets to be in another room, and for fans to be off.</li>
<li><strong>Latex allergy:</strong> ask every client. Check the kit as well as the gloves.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>During the procedure:</strong> any contamination, out loud, at once, even if a senior colleague caused it.</li>
<li><strong>After:</strong> a break in technique that reached the client, so that they can be watched for infection, and packages that were wet, torn or expired when you found them.</li></ul>
''' + sbar("\"Dr. Sandhu, please stop for a moment. Your sleeve touched the sterile tray.\"", "\"It brushed the gauze on the left side, just now.\"", "\"The tray is contaminated.\"", "\"I'll open a new one. It will take two minutes. Please change your gloves.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1015 Sterile field set up at bedside for abdominal wound irrigation. First tray discarded before use, outer wrap wet on underside. New tray opened, intact and in date. Sterile technique maintained throughout. ——— T. Okonkwo, RPN")

GLOVES = skill_open('''<p>Sterile gloves let you touch something sterile with your hands and keep it sterile. <strong>Open gloving</strong> is the bedside method: you put the gloves on with bare hands, so the trick is in what your bare skin touches.</p>
<p>One idea covers every step: <strong>skin touches only the inside of a glove. Glove touches only the outside of a glove.</strong></p>''',
 "sterile gloving", '''<p>Putting on sterile gloves is not a controlled act, and needs no order. RPNs and RNs both do it.</p>
<p>First decide whether you need sterile gloves at all. If you can do the job without touching the sterile part, clean gloves and no-touch technique may be enough. See "Clean or sterile technique?" in the introduction.</p>''',
 ["Sterile gloves in your size, package checked", "Spare pair, in case the first is contaminated", "Alcohol-based hand rub", "Clean, dry surface at waist height", "Non-latex gloves if you or the client has a latex allergy"]) + '''
<h2 id="{ID}-evidence">What the evidence says</h2>
<ul>
<li><strong>Gloves do not replace clean hands.</strong> Gloves can have tiny holes, and hands get contaminated when gloves come off. Clean your hands before and after (PIDAC, 2014).</li>
<li><strong>Sterile gloves are not better for everything.</strong> For stitching simple cuts in people with healthy immune systems, clean gloves led to no more infections (Perelman et al., 2004; Zwaans et al., 2022).</li>
<li><strong>A sterile glove that has touched the bed rail is a clean glove.</strong> The name on the package does not protect the client. What you touch does.</li></ul>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 15.6 Putting on sterile gloves by the open method, and taking them off (★ critical step)", [
  (False, "Take off rings, bracelets and your watch. Nails short, with no artificial nails. Set up your field first, so that it is ready.", "Jewellery tears gloves and holds germs.", PIP),
  (True, "Check the package: sealed, dry, in date, and the right size. <strong>Ask about latex allergy, and change to a non-latex pair if anyone has one.</strong>", "Wet or torn means not sterile. Latex can cause a severe reaction in the client, or in you.", "PIDAC (2013); " + RP),
  (True, "<strong>Clean your hands, and let them dry completely.</strong>", "Damp skin sticks to the glove, and gloves are not a perfect barrier.", PIP + "; " + BB),
  (False, "Peel open the outer pouch (<a href=\"#fig-gloving\">{{ref:gloving}}</a>, 1). Put the inner wrap on the clean surface, with the cuffs toward you.", "The outside of the inner wrap is not sterile.", BB),
  (False, "Open the inner wrap by its outer edges, and fold them down so that it stays flat (<a href=\"#fig-gloving\">{{ref:gloving}}</a>, 2).", "If it springs shut, it touches the gloves.", BB),
  (False, "<strong>First glove:</strong> with your non-dominant hand, pick up the glove for your dominant hand <strong>by the folded cuff only</strong> (<a href=\"#fig-gloving\">{{ref:gloving}}</a>, 3). You are touching the inside of the glove.", "The folded-back cuff is the side that will lie against your skin.", BB),
  (False, "Step back, lift it clear, and slide your hand in. <strong>Leave the cuff folded.</strong> Do not fix twisted fingers yet.", "Unrolling the cuff now puts bare fingers on the sterile side.", BB),
  (False, "<strong>Second glove:</strong> slide your gloved fingers <strong>under the cuff</strong>, so that they touch only the outside of the second glove (<a href=\"#fig-gloving\">{{ref:gloving}}</a>, 4). Hold your gloved thumb back, away from your skin.", "Sterile touches sterile. The thumb is the part that most often slips.", BB),
  (False, "Slide your other hand in (<a href=\"#fig-gloving\">{{ref:gloving}}</a>, 5), and pull the cuff up over your wrist.", "The cuff protects your gloved fingers from your bare wrist.", BB),
  (False, "Now straighten the fingers and cuffs, glove to glove. Check for tears.", "Both outsides are sterile, so they may touch.", BB + "; " + AORN),
  (False, "<strong>Hold your hands in front of you, above your waist and below your shoulders.</strong> Touch only sterile things.", "Outside that area, you can brush against something without noticing.", BB + "; " + ORN),
  (True, "<strong>If you touch something that is not sterile, stop.</strong> Say so, take the gloves off, clean your hands, and put on a new pair.", "You cannot clean a glove back to sterile.", AORN),
  (False, "To remove: pinch the outside of one glove near the wrist, and peel it off inside out. Hold it in the other hand.", "Dirty touches only dirty.", BB),
  (True, "Slide a bare finger <strong>under</strong> the second cuff, and peel it off over the first. <strong>Clean your hands right away.</strong> Complete your after-care routine (Section 1.1).", "Clean skin touches only the inside. Hands are often contaminated while gloves come off.", PIP + "; " + BB),
 ]) + '''
<p>These photographs show one person putting on gloves in order. They are working from the top of each picture. In practice, use a hard, clean surface and not a cushion.</p>
{{fig:gloving}}
''' + box("judge", "What am I allowed to touch now?", '''<p>Your gloves are on, and the client's dressing is still taped down. What do you do? This is the most common trap. Take the old dressing off with <strong>clean</strong> gloves first, clean your hands, and then put on sterile gloves. If you have already gloved, ask a helper to remove the dressing. Do not "just lift the corner".</p>''') + box("life", "sterile gloves in special situations", '''<ul>
<li><strong>Children and restless clients:</strong> have a second person hold the child and hand you supplies. Keep a spare pair open within reach of your helper.</li>
<li><strong>Left-handed nurses:</strong> the rule is the same. Start with the left glove. It is easier to pick up with the right hand.</li>
<li><strong>Skin problems on your hands:</strong> cover cuts, and talk to occupational health about rashes. Broken skin holds more germs, and lets more in.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li>A glove that tore during a procedure, when blood or body fluid reached your skin. Follow Section 2.8.</li>
<li>Any reaction to gloves, in you or in the client: itching, hives, swelling or wheezing. Wheezing or swelling of the face is an emergency.</li></ul>
<h2 id="{ID}-doc">Documentation example</h2>
<p>Gloving is not charted by itself. It is part of the procedure note.</p>
''' + doc("1100 Dressing changed with sterile technique (client on chemotherapy). R glove touched bed rail during set-up, both gloves changed before contact with wound. No latex allergy. See wound flow sheet. ——— T. Okonkwo, RPN")

ASSESS = skill_open('''<p>Wound assessment answers three questions. <strong>What is there? Is it better or worse than last time? Is anything dangerous happening?</strong> Every other decision, from the dressing to the antibiotic, depends on the answers.</p>
<p>Measuring matters more than describing. "Healing well" is an opinion. "4.0 x 2.5 cm, was 5.2 x 3.0 cm last week" is a fact. Chronic wounds are expected to shrink by 20% to 40% in the first 4 weeks. If a wound has not, the plan needs a second look (Sault College, n.d.).</p>''',
 "wound assessment", '''<p>Looking at and measuring a wound is not a controlled act. <strong>Probing</strong> a wound below the dermis is (O. Reg. 275/94, ss. 14, 15.1). You need an order or directive in a hospital. In some settings outside hospitals, competent RNs and RPNs may initiate it. Staging a pressure injury is in Section 4.10.</p>
<p>RPNs and RNs both assess wounds. An RPN consults the RN or wound care nurse when the wound is getting worse, the cause is not clear, or the client is unstable (CNO, {y:rpn}, {y:scope}).</p>''',
 ["Clean gloves, three pairs, or sterile gloves for the last pair", "Disposable paper ruler, one for each client", "Sterile cotton-tipped swabs or a blunt probe", "Sterile saline", "Good light", "Your agency's wound assessment form", "Camera or phone, only if it is owned by your agency and the client has agreed", "Pain relief, given early enough to work"]) + '''
<h2 id="{ID}-what">What to look at</h2>
''' + table("Table 15.7 A complete wound assessment", ["Look at", "What to record", "What it can mean"], [
  ("Where, what and how long", "Exact place and side. Cause, if known. Date it began", "Decides the whole plan"),
  ("Size", "Length x width x depth, in centimetres (<a href=\"#fig-measure\">{{ref:measure}}</a>)", "The best sign of healing over time"),
  ("Undermining and tunnels", "How deep, and where on the clock", "Hidden spaces hold fluid and infection"),
  ("Wound bed", "Tissue types, in percentages", "Red and moist: healing. Yellow or black: dead tissue"),
  ("Edges", "Attached (level with the wound bed), not attached (the wound has walls, or a space under the edge), or rolled under", "Rolled edges stop new skin from crossing"),
  ("Drainage (exudate)", "Amount, colour and thickness", "More drainage can be the first sign of infection"),
  ("Smell", "Only after cleaning. Present or not, strong or faint", "Old dressings smell. A clean wound that smells may be infected"),
  ("Skin around it", "At least 4 cm out: colour, heat, swelling, firmness (<strong>induration</strong>), soggy skin (<strong>maceration</strong>)", "Infection, pressure, or a dressing that is too wet"),
  ("Pain", "Score at rest, and with care", "New or worse pain is a warning"),
 ], "Sources: BCPNSWC (2015); Orsted et al. (2025); Sault College (n.d.).") + '''
<p><strong>Words for drainage.</strong> Serous: clear or pale yellow, and watery. Serosanguineous: thin and pink. Sanguineous: red blood. Purulent: thick, and yellow, green or tan. For the amount, use your form's words. Say also what it did: "soaked through two 10 x 10 cm gauze in 4 hours" is clearer than "moderate".</p>
{{fig:tissue}}
{{fig:measure}}
{{fig:wound_ruler}}
{{tab:clock}}
<h2 id="{ID}-infection">Is it infected?</h2>
<p>All open wounds have bacteria. Infection means that the bacteria are winning. It moves in stages, from quiet to spreading to the whole body. The quiet, early signs are easy to miss, and they matter most in older adults, in people with diabetes, and in people who take steroids (IWII, 2022; Orsted et al., 2025).</p>
''' + table("Table 15.9 Stages of wound infection", ["Stage", "Signs", "What to do"], [
  ("Local, early (covert)", "Healing has stalled. More drainage. Red tissue that bleeds easily or heaps up above the skin. Pockets in the new tissue", "Report the same shift. Clean well. Review the plan"),
  ("Local, clear (overt)", "New or more pain, colour change <strong>within 2 cm</strong> of the edge, warmth, swelling, pus, new smell, wound getting bigger", "Report the same shift. Ask about an antimicrobial dressing and a swab (Section 11.8)"),
  ("Spreading", "Colour change <strong>more than 2 cm</strong> from the edge, firm swollen skin, red streaks, crackling under the skin, wound breaking down", "Report now. Antibiotics are likely. Mark the edge with a pen, and write the time (<a href=\"#fig-infection\">{{ref:infection}}</a>)"),
  ("Whole body (systemic)", "Feels unwell, no appetite, fever, fast pulse, low blood pressure, new confusion", "Emergency. Think of sepsis (Chapter 19)"),
 ], "Adapted in plain language from the IWII wound infection continuum (IWII, 2022), as used by Orsted et al. (2025). You may also meet the memory aids NERDS (surface infection) and STONEES or STONES (deep infection).") + '''
{{fig:infection}}
<p><strong>Dark skin.</strong> Do not look for "redness". Look for <strong>change</strong>. On brown and black skin, inflamed skin may be purple, grey or just darker than the skin around it, or the colour may hardly change. Compare with the other side of the body. Then use your hands: heat, swelling, firmness and pain are signs on every skin colour (Dhoonmoon et al., 2023). Write down the client's usual skin colour, so that the next nurse can see a change. Most teaching photographs show light skin, and the Ontario Black Nurses' Network and Trent University nursing students have built a free toolbox of pictures and tools for Black and brown skin: <a href="https://ontarioblacknursesnetwork.ca/skin-resource-toolbox">Skin and Wound Resource Toolbox</a> (Papadopoulos, 2026).</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 15.10 Assessing and measuring a wound (★ critical step)", [
  (False, "If the wound goes below the dermis, check the order, or your authority to initiate.", "Cleansing and probing it are controlled acts.", "CNO ({y:scope})"),
  (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (True, "Read the last wound note: size, depth, and <strong>how many pieces of packing are inside</strong>.", "You cannot see change, or a lost piece of gauze, without the last record.", BC),
  (False, "Ask about pain. <strong>Give pain relief, and wait until it works.</strong> Agree on a signal that means \"stop\".", "Pain makes the next dressing change harder for the client.", WC4 + "; " + IW25),
  (False, "Put on clean gloves. Take off the old dressing, and look at it: amount, colour and smell. Remove packing, and count the pieces.", "The dressing is part of the evidence.", BC + "; " + IW25),
  (True, "Take off the gloves, <strong>clean your hands</strong>, and put on new gloves. <strong>Clean the wound before you assess it</strong> (Section 15.5).", "You want to assess the wound, and not dressing debris. Some gels look like pus.", WC4 + "; " + IW25),
  (False, "Put the client in the same position as last time. Write the position down.", "A wound changes shape when the client moves.", "Standard nursing practice"),
  (False, "Measure length and width in centimetres, <strong>using the same method as last time</strong>. If there is no policy, use the longest line, and then the widest line at a right angle to it.", "Two methods are in use, and they give different numbers. Mixing them can hide a change.", "Sault College (n.d.)"),
  (False, "Depth: put a moistened sterile swab straight down into the deepest point. Pinch or mark it level with the skin. Measure it on the ruler (<a href=\"#fig-wound_ruler\">{{ref:wound_ruler}}</a>).", "A dry swab sticks and leaves fibres.", "Sault College (n.d.); standard nursing practice"),
  (False, "Undermining and tunnels: probe <strong>gently</strong> around the edge. Record how deep, and where on the clock, with 12 toward the head. <strong>Stop if you meet resistance, or cannot feel an end.</strong>", "Forcing can tear tissue, or open a path to a deeper space.", "Sault College (n.d.); standard nursing practice"),
  (True, "<strong>If you touch something hard, like bone, stop and report it the same day.</strong> If the client has diabetes or signs of infection, report it right away.", "A wound that probes to bone may mean that the bone is infected. In a diabetic foot, it can cost the client a limb.", BC),
  (False, "Estimate the tissue types as percentages that add up to 100 (<a href=\"#fig-tissue\">{{ref:tissue}}</a>).", "Less yellow and more red means progress.", WC4),
  (True, "Check the edges and the skin at least 4 cm around. <strong>Look for a change in colour, and feel for heat, swelling and firmness.</strong> Compare with the other side.", "Colour change or firmness past 2 cm means that infection is spreading. On dark skin, touch finds what the eye misses.", WC4 + "; Dhoonmoon et al. (2023)"),
  (False, "Lay the ruler beside the wound for the photo. Take off your gloves, and clean your hands.", "The gloves are soiled. The camera and the chart are shared.", PIP),
  (False, "Photograph only with consent, on the agency's device, with a ruler and the date in the picture, and no face.", "A photo is a health record. Your own phone is never allowed.", "Agency policy"),
  (False, "<strong>Compare with the last measurement.</strong> Smaller, the same, or bigger?", "The number means nothing alone.", BC),
  (False, "Clean your hands, and put on new gloves (sterile, if you chose sterile technique). Dress the wound.", "The camera is not clean. A new dressing needs clean gloves.", PIP + "; standard nursing practice"),
  (False, "Throw out the ruler. Take off your gloves, and clean your hands. Complete your after-care routine (Section 1.1), and chart the numbers.", "A shared ruler carries germs from client to client.", "Standard nursing practice"),
 ]) + '''<p class="small">Measure on the first visit, at least once a week, and whenever the wound changes (Orsted et al., 2025; Sault College, n.d.).</p>
''' + box("deeper", "Scoring tools", '''<p>Scoring tools turn a wound into a number that can be followed. Wounds Canada lists several, including the Bates-Jensen Wound Assessment Tool (BWAT), the Pressure Ulcer Scale for Healing (PUSH) and the Leg Ulcer Measurement Tool (LUMT) (Orsted et al., 2025). These tools belong to their authors, so this book does not copy them. Use the form that your agency provides, all of it, and the same one each time.</p>
<p><strong>Do not "reverse stage".</strong> A stage 4 pressure injury that is filling in is a <em>healing stage 4</em>. It never becomes a stage 3.</p>''') + box("rn", "The wound that is not healing", '''<p>An RN who leads the plan of care does more than record a stalled wound. Work out why it has stalled, in this order.</p>
<ol>
<li><strong>Can it heal at all?</strong> The British Columbia guideline sorts wounds by this question. A <strong>healable</strong> wound has a cause that can be treated and enough blood flow. A <strong>maintenance</strong> wound could heal, but something about the client, the wound or the health system stands in the way. A <strong>non-healable</strong> wound has too little blood flow, or a cause that cannot be treated, such as a cancer in the wound. Agree on the goal with the client and the team, because moist healing is not for a wound that cannot heal (BCPNSWC, 2015).</li>
<li><strong>Has the cause been treated?</strong> Look for pressure, swelling, blocked arteries, high blood glucose and a shoe that rubs. For a leg or foot wound, ask whether blood flow has been tested, for example with an ankle-brachial index (BCPNSWC, 2015).</li>
<li><strong>Is it infected, quietly?</strong> Stalled healing, more drainage and fragile red tissue are the covert signs (IWII, 2022).</li>
<li><strong>What is the client's body short of?</strong> Review food intake, steroids and other medications, smoking and anemia.</li>
<li><strong>Does the plan fit the client's life?</strong> Cost of dressings, distance to the clinic, who can help at home, and pain that makes the client put off changes.</li></ol>
<p>Then change the plan, and set a date to check it. If the wound has not started to improve after 3 weeks of proper treatment, bring in the wound care nurse or the prescriber (BCPNSWC, 2015). In a hospital, changing the treatment needs an order. In settings where you may order wound care below the dermis for another nurse to do, you stay accountable for having assessed the client yourself (O. Reg. 275/94, s. 15).</p>''') + box("life", "wounds at every age", '''<ul>
<li><strong>Children:</strong> skin is thin, and tears with tape. Measure while a caregiver distracts the child.</li>
<li><strong>Older adults:</strong> healing is slower. Signs of infection can be quiet. New confusion or a fall may come before fever.</li>
<li><strong>Diabetes:</strong> loss of feeling hides pain. Report any new foot wound the same day, and not at the next routine visit.</li>
<li><strong>Pregnancy and after birth:</strong> check the Caesarean incision under the fold of the abdomen, where it stays damp.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> signs of spreading or whole-body infection; severe pain that does not match how the wound looks; crackling under the skin; heavy bleeding; bowel, bone or a surgical implant that you can see for the first time.</li>
<li><strong>The same shift:</strong> a wound that is bigger or deeper, a new tunnel, local signs of infection, or packing that you cannot account for.</li></ul>
<p>Severe pain that does not match the wound can mean <strong>necrotizing fasciitis</strong>, a life-threatening infection of the deep tissue. It is an emergency. Do not wait for crackling, which comes late (Deb et al., 2024).</p>
''' + sbar("\"This is Tobe Okonkwo, RPN on 3 East, about Iman Bouchard in bed 12. The colour change around her leg wound is spreading.\"",
 "\"She has diabetes and a wound on her left shin from a fall 9 days ago. She has brown skin, so the redness is hard to see.\"",
 "\"The skin is purple and hot for 4 cm around the wound. It was 1 cm yesterday. It feels firm. Pain is 7 out of 10, up from 3. Temperature 38.2, pulse 104, breathing 22, blood pressure 118 over 70, oxygen saturation 96% on room air. She is alert.\"",
 "\"I have marked the edge, and the RN is with her. The infection is spreading, and with a fever and a fast pulse I am worried about sepsis. Please come and see her now. Do you want a lactate, blood cultures and a swab before antibiotics?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("0930 Pressure injury, sacrum, stage 4 (healing). Client on L side. After cleansing: 4.0 x 2.5 x 1.5 cm (last week 5.2 x 3.0 x 2.0), longest x widest method. Undermining 1 cm from 2 to 4 o'clock. No tunnel. Bed 80% granulation, 20% yellow slough. Edges not attached, not rolled. Moderate serosanguineous exudate, no odour. Periwound intact, no warmth, no firmness, no colour change compared with adjacent skin. Pain 2/10 at rest, 4/10 during care. 1 piece of packing removed (1 recorded in). 1 new piece in, tail visible. Foam cover. ——— T. Okonkwo, RPN")
