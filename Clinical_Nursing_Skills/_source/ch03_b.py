from lib import steps, box, table, doc, sbar, skill_open

SCOPE_TAIL = "RNs, RPNs, students and trained care staff all do it."

MECH = skill_open(
 '<p>Body mechanics is the way you use your body when you move, push, pull or reach. Good body mechanics keeps your back in line and the load close (<a href="#fig-load">{{ref:load}}</a>). It makes work more comfortable, but it does not protect you from a load that is too heavy. Use this skill together with equipment, never in place of it.</p>',
 "Who does this", '<p>This is not a controlled act and needs no order. It is part of every worker\'s duty to work safely. ' + SCOPE_TAIL + ' A skill that is not a controlled act still needs the knowledge, skill and judgment to do it safely (College of Nurses of Ontario [CNO], {y:scope}). If a task is unsafe, stop and tell the nurse in charge. Reporting hazards is required by law (<em>Occupational Health and Safety Act</em>, s. 28).</p>',
 ["Closed, slip-resistant shoes, and clothing that lets you bend", "A bed, stretcher or chair whose height you can change", "The equipment named in the care plan: slider sheets, transfer belt or lift", "A second person, if the plan calls for one", "No necklaces or dangling jewellery that a client could grab"]) + '''
{{fig:load}}
<h2 id="{ID}-limit">When is a load too heavy?</h2>
<p>The 16 kg (35 lb) limit applies only when conditions are good (Waters, 2007). The client can follow directions and is not combative. You can estimate the weight that you will handle. The lift is slow and smooth, and your hands do not have to change position. When any condition in Table 3.3 is present, the limit is <em>lower</em>.</p>
''' + table("Table 3.3 Conditions that make even 16 kg too much", ["Condition", "Example"], [
 ["Arms stretched out", "Reaching across a wide bed"],
 ["Near the floor", "A client who has fallen"],
 ["Sitting or kneeling", "Helping with socks while you kneel"],
 ["Twisting, or a load at your side", "Turning from bed to chair with your feet planted"],
 ["One hand", "Holding up a leg while you wash it"],
 ["A tight space", "A small bathroom"],
 ["A shift longer than 8 hours", "Most hospital shifts"],
], "Source: Waters (2007). One leg is about 16% of body weight, so the leg of a 114 kg (250 lb) client weighs about 18 kg (39 lb), which is already over the limit. On a 12-hour shift, treat 16 kg as too much, not as a target.") + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 3.4 Using your body safely (★ critical step)", [
 (True, "Plan before you touch. Do the CARE check (Table 3.2), and decide what the client can do, what equipment is needed and who will help.", "The safest lift is the one you avoid. Most of the protection comes from this step.", "Public Services Health and Safety Association (PSHSA) (2008); Government of Ontario (2022)"),
 (True, "Estimate the weight that your own hands will take. If it could be more than 16 kg (35 lb), use equipment (<a href=\"#fig-corridor\">{{ref:corridor}}</a>). If any condition in Table 3.3 is present, the safe weight is less than 16 kg, so choose equipment sooner.", "An 82 kg (180 lb) client who can carry half of their own weight still leaves about 20 kg (45 lb) for each of two nurses. That is over the limit, so a second person does not always solve the problem.", "Waters (2007)"),
 (False, "Clear the path, and raise the bed to about the waist height of the shortest person helping.", "You do not have to bend. An obstacle is found before you move, not during.", "Doyle &amp; McCutcheon (2015); Winnipeg Regional Health Authority (WRHA) (2019)"),
 (False, "Stand with your feet apart, with one foot ahead or to the side in the direction of the move. Bend your hips and knees a little.", "A wide base keeps you balanced and lets your legs do the work.", "Health PEI (2026a); CCOHS (2025b)"),
 (False, "Keep your ears, shoulders and hips in line, and tighten your stomach muscles.", "The spine is strongest in its natural curve.", "Health PEI (2026a)"),
 (False, "Get close, and keep your elbows near your body.", "The farther away a load is, the more it strains your back.", "Waters (2007); Health PEI (2026a)"),
 (False, "Turn by moving your feet. Keep your face and feet pointed the same way.", "Twisting under a load is one of the conditions that lowers the safe limit.", "Waters (2007); Health PEI (2026a)"),
 (False, "Say the count aloud, \"One, two, three, slide,\" and move on the last word. Shift your weight from one foot to the other instead of pulling with your arms (<a href=\"#fig-shift\">{{ref:shift}}</a>).", "Everyone, including the client, moves together. Your body weight provides the force.", "Health PEI (2026a)"),
 (False, "Slide, push or roll. Do not lift. Push instead of pulling when you can (<a href=\"#fig-pushpull\">{{ref:pushpull}}</a>).", "Sliding on a slippery surface takes much less force than lifting.", "PSHSA (2008); CCOHS (2025a)"),
 (False, "Report pain, numbness or any near miss to your supervisor the same day.", "Early reporting leads to early treatment and to fixing the hazard.", "<em>Occupational Health and Safety Act</em>, s. 28; agency policy"),
]).replace('\"', '"') + '''
<p class="small">Source note: No Ontario or Canadian source was found in December 2026 for the 16 kg (35 lb) limit in step 2. It comes from a U.S. occupational health researcher (Waters, 2007).</p>
{{fig:shift}}
{{fig:pushpull}}
{{fig:corridor}}
''' + box("safety", "Holds and lifts that are no longer used", '''<p>You may still see clients lifted under the arms, held in a "bear hug", or carried by two people who link arms under the thighs. Do not join in. A Manitoba manual calls the underarm drag and the cradle lift "out of practice" and hazardous. It says the same of holding up a client who is falling, and of lifting from the floor with a transfer belt or a blanket (Provincial Workplace Safety and Health Working Group [PWSHWG], 2016). NHS Fife (n.d.), in Scotland, bans the underarm lift, the shoulder lift, the cradle lift, and any hold in which the client's arms are around your neck. Its reason is the high risk of injury to both staff and clients. Back belts for workers do not prevent injury either (Waters, 2007).</p>
<p>One method divides the experts. In a <strong>pivot transfer</strong>, the client is turned on the spot. Ontario guidance from 2008 still includes it, with one or two caregivers (PSHSA, 2008), and the Manitoba manual lists it as out of practice. When the client can take small steps to turn, the question does not come up (Section 3.6).</p>''') + box("life", "Adapting to the client", '''<ul>
<li><strong>Infants and children:</strong> small weights still count when you reach over a crib side or lift from the floor. Lower the side, get close, and let a child who can climb do the climbing.</li>
<li><strong>Older adults:</strong> allow time. A client who is given a minute to get ready often does half of the work.</li>
<li><strong>Clients with a larger body:</strong> plan ahead for equipment with the right weight limit and for extra staff. The chapter introduction has a list. Speak about it as your need for the right equipment, not as a problem with the person.</li>
<li><strong>Home and community:</strong> beds may be low and fixed. Ask for a hospital bed or a lift before you are hurt, not after.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Tell the nurse in charge when the care plan does not match what the client can do, when equipment is missing or broken, and when there are not enough people for the move.</p>
''' + sbar("\"Mr. Dube in room 12 could not hold his weight this morning. His plan says one-person transfer.\"",
 "\"He was walking with one person yesterday. He has had a fever since last night.\"",
 "\"His legs buckled when he tried to stand, so we sat him down and then helped him to lie down. His temperature is 38.6, heart rate 108, blood pressure 104 over 60, respirations 22, and oxygen saturation 93% on room air. His glucose is 7.4. He is alert, his speech is clear, and both legs are equally weak. I am worried that he is getting sicker.\"",
 "\"Please come and assess him now. He is resting in bed until you have seen him. I have changed him to the total lift for now. Could you update the plan, and ask physiotherapy to see him?\"") + '''
<h2 id="{ID}-doc">Documentation</h2>
''' + doc("2026-03-12 0810. Attempted one-person transfer bed to chair per care plan. Knees buckled on standing; guided back to sitting on bed with transfer belt. No injury, no pain. Helped to lie down. Temp 38.6, HR 108, BP 104/60, RR 22, SpO₂ 93% on room air, glucose 7.4 mmol/L. Alert, speech clear, both legs equally weak. RN P. Chen informed 0815 and assessed client. Resting in bed, call bell in reach. Not safe for manual transfer today. Transfer status on care plan and whiteboard changed to total lift x 2 staff pending reassessment. ——— A. Student, PN student")

POSITION = skill_open(
 '<p>Positioning means placing the client\'s body in a helpful, comfortable and well-supported way. Position affects breathing, swallowing, circulation, pain and pressure on the skin. A client who cannot move alone depends on you to change it.</p>{{fig:fowler}}',
 "Who does this", '<p>Positioning is not a controlled act and needs no order in most cases. ' + SCOPE_TAIL + ' Check the record first for limits that do need an order or a surgeon\'s instruction, such as "head of bed at 30 degrees", "flat for 4 hours", "no hip bending past 90 degrees" or spinal precautions. Prone positioning for a very ill client on a ventilator is done by a trained team (National Pressure Injury Advisory Panel [NPIAP] et al., 2026).</p>',
 ["Slider sheets (Section 3.3)", "Three to five pillows, and foam wedges if you have them", "Devices named in the care plan, such as heel protectors or a pressure-relief mattress", "Clean linen, if needed", "A second person, for a client who cannot help"]) + '''
<h2 id="{ID}-names">The common positions</h2>
''' + table("Table 3.5 Positions in bed", ["Position", "How the client lies", "Often used for", "Watch"], [
 ["Supine", "Flat on the back, small pillow under the head (<a href=\"#fig-supine\">{{ref:supine}}</a>)", "Sleep, many examinations, after some procedures", "Pressure on heels, sacrum, elbows and back of the head. Risk of aspiration if the client vomits"],
 ["Semi-Fowler's", "Head of bed about 30°, knees slightly bent", "Rest with easier breathing; tube feeding", "Sliding down, which rubs the skin of the sacrum"],
 ["Fowler's", "Head of bed about 45°", "Rest, easier breathing, visiting", "Most pressure is on the sacrum and sitting bones. Not upright enough for a meal"],
 ["High Fowler's", "Head of bed upright, up to 90°", "Eating, drinking and oral medication: as close to 90° as the client can manage. Severe shortness of breath", "Risk of aspiration if the client is not upright. Keep them up for at least 30 minutes after a meal, and then lower the bed to take pressure off the sacrum"],
 ["Tripod", "Sitting and leaning forward, elbows on the knees or on a table", "Shortness of breath. Clients often choose it themselves", "A sign of trouble with breathing: assess now"],
 ["Lateral (side-lying)", "On the side, upper leg forward on a pillow", "Taking pressure off the sacrum", "Do not leave the client flat on the hip bone. Tilt 30°"],
 ["Sims'", "Between side-lying and prone, upper leg bent well forward", "Enemas, some examinations", "The lower arm must not be trapped"],
 ["Prone", "On the stomach, head turned to one side (<a href=\"#fig-prone\">{{ref:prone}}</a>)", "Selected clients only", "Breathing, neck, face, knees and toes. Do not use without a plan"],
], "Sources: Doyle &amp; McCutcheon (2015) and Ernstmeyer &amp; Christman (2021); for meals, Heart and Stroke Foundation of Canada (2021). Textbooks give different angles for Fowler's position (for example, 45°, or 45 to 90°). Chart the number of degrees, not only the name.") + '''
{{fig:supine}}
{{fig:prone}}
<h2 id="{ID}-tilt">Side-lying: 30 degrees, not 90</h2>
<p>In the traditional side-lying position, the client lies squarely on one hip. All of the weight then presses on the trochanter, the bony point of the hip. The 2026 international guideline suggests a <strong>30-degree tilt</strong> instead (<a href="#fig-tilt">{{ref:tilt}}</a>), and advises against lying at 90 degrees (NPIAP et al., 2026). It also says that this is a conditional suggestion based on very low certainty evidence, and that some people, such as those with a larger body, may need about 40 degrees. A 2026 Cochrane review found the evidence too uncertain to say which angle prevents more injuries (Latimer et al., 2026). The tilt is the sensible default, but the client's own skin has the last word: check it each time you turn.</p>
{{tab:tilt30}}
{{fig:tilt}}
{{fig:sidelying}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 3.7 Turning a client to a supported 30-degree side-lying position (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Do the CARE check. Check the record for position limits, fractures, tubes and pain, and give pain medication in time to work.", "A position that is right for most clients may be wrong for this one.", "Public Services Health and Safety Association (PSHSA) (2008); agency policy"),
 (False, "Lower the head of the bed as far as the client can tolerate. If a tube feed is running, turn it off first (Section 8.6). Raise the bed to waist height, with the brakes on.", "It is easier to turn a client who is lying flat, and you do not have to bend.", "Winnipeg Regional Health Authority (WRHA) (2019); Section 8.6"),
 (True, "With a second person, use slider sheets (Section 3.3) to slide the client toward the edge that will be behind their back. For a turn onto the left side, slide them toward their right edge. The second person stays at that edge, or the rail there is up, until the turn is finished.", "The client ends up in the middle of the bed, and cannot roll off behind you. Do not drag: sliding reduces friction and shear, which damage skin.", "NPIAP et al. (2026), for the slider sheets; Section 1.1, for the rail"),
 (False, "Ask the client to bend the knee that will be on top, and to reach across. Place your hands on the far shoulder and hip, and roll the client toward you by shifting your weight back.", "The client's own effort does most of the work. You can see the client's face.", "WRHA (2019)"),
 (False, "One of you steadies the client on the side. The other looks at the skin that the client was lying on (<a href=\"#fig-pressure\">{{ref:pressure}}</a>). Look for a red, purple or darker area. Press lightly. If the colour does not fade, keep pressure off the area and report it. Feel for heat, swelling, or skin that is firmer or softer than the skin nearby.", "Colour that does not fade may be an early pressure injury, and more pressure makes it worse. On dark skin, redness may not show and you may not see it fade, so feel as well as look. You cannot see this skin until the client has rolled. Section 4.10 teaches staging.", "NPIAP et al. (2026)"),
 (True, "While the client is still on the side, fold the bottom slider sheet under itself and pull out both sheets, unless they are made to stay under the client. Smooth the linen, and check that no tube or cap is under the body.", "Leftover equipment adds pressure and lets the client slide out of bed. Take the sheets out now: later, the pull would move the wedge and the pillows, and raising the head on them would make the client slide.", "NPIAP et al. (2026); Provincial Workplace Safety and Health Working Group (2026c)"),
 (False, "Place a pillow or wedge behind the back from shoulders to hips, and let the client lean back on it so that the hips are tilted about 30 degrees.", "The sacrum is off the bed, and the weight is not on the hip bone.", "NPIAP et al. (2026)"),
 (False, "Slide your hand under the sacrum and under the lower hip to check that both are free. Ease the lower shoulder forward.", "You cannot judge pressure by looking. The client should not lie on their own arm.", "Standard nursing practice; Ernstmeyer &amp; Christman (2021)"),
 (True, "Put a pillow lengthwise under the upper leg, so that the knees and ankles do not touch. Support the lower legs so that the heels are off the bed.", "Bone on bone, and heels on a mattress, are common places for pressure injuries.", "NPIAP et al. (2026)"),
 (False, "Support the upper arm on a pillow (<a href=\"#fig-sidelying\">{{ref:sidelying}}</a>).", "Takes the pull off the shoulder and opens the chest.", "Ernstmeyer &amp; Christman (2021)"),
 (False, "If the head must be raised, check that the slider sheets are out. Bend the knees of the bed first, and then raise the head (<a href=\"#fig-fowler\">{{ref:fowler}}</a>). Keep it at 30 degrees or lower, unless the client needs it higher, for example to eat or breathe. For a tube feed, raise it to at least 30 degrees before you restart (Section 8.6).", "Raising the knees first stops the client from sliding. Sliding pulls on the skin over the sacrum.", "NPIAP et al. (2026); Health PEI (2026a)"),
 (False, "Complete the after-care routine, and note the time of the next turn.", "Turning works only if it continues on the next shift.", "NPIAP et al. (2026)"),
]) + '''
{{fig:pressure}}
<h2 id="{ID}-often">How often?</h2>
<p>You will hear "turn every 2 hours" as a fixed rule. The 2026 international guideline advises an individual plan. For most people at risk who are on a suitable mattress, it suggests every 2 <em>or</em> 3 hours, and it advises against routinely stretching the time to 4 hours or more (NPIAP et al., 2026). The evidence behind any one schedule is weak (Latimer et al., 2026). In an Ontario <strong>long-term care home</strong>, the law sets the longest gap: a resident who depends on staff is repositioned every 2 hours, or more often if needed (O. Reg. 246/22, s. 55). A sleeping resident is turned only if there is a clinical reason. Turn sooner if the skin is red or the client is uncomfortable. No mattress, however advanced, takes the place of turning (NPIAP et al., 2026).</p>
<p><strong>Sitting counts too.</strong> In a chair, the weight is on the sitting bones. For a client who cannot shift their own weight, limit chair time, at first to no more than 2 hours, and help them to change position often. Teach the others to lean from side to side (NPIAP et al., 2026).</p>
<h2 id="{ID}-hip">After a hip replacement: ask about precautions</h2>
<p>Some surgeons order hip precautions, so that the new joint does not come out of its socket. Others do not. In a review of 6,900 people who had surgery through the back of the hip, about 2% had a dislocation, with or without precautions (Crompton et al., 2020). So do not guess. <strong>Read the order before the first turn, and before the client sits up.</strong> If you cannot find one, ask the surgical team, and protect the hip until you know. The usual three rules (Alberta Health Services [AHS], 2020; London Health Sciences Centre [LHSC], n.d.):</p>
<ul>
<li><strong>Do not bend the hip past 90°.</strong> The knee stays lower than the hip. Use a high chair and a raised toilet seat. The client does not lean forward to reach the feet, the floor or the blankets.</li>
<li><strong>Do not cross the legs or the ankles.</strong> In bed, keep a pillow between the legs, also when you turn the client.</li>
<li><strong>Do not twist.</strong> The toes point forward. The client takes small steps to turn, and does not pivot on the leg. Put the call bell and the table where they can reach them without twisting.</li>
</ul>
<p>The rules last for at least 6 weeks in one Ontario hospital, and at least 3 months in Alberta. Surgery through the front of the hip can have different rules. <strong>Call the surgeon at once</strong> for sudden, severe hip pain, or a leg that is newly shorter or turned in or out. The hip may be dislocated. Do not move the leg, and do not stand the client.</p>
''' + box("life", "Adapting to the client", '''<ul>
<li><strong>Infants:</strong> healthy babies sleep on their backs, on a firm surface, with no pillows or positioning aids. Pillows in this section are for older children and adults.</li>
<li><strong>Pregnancy:</strong> in later pregnancy, avoid leaving a client flat on the back. A tilt to the side keeps the uterus off the large blood vessels.</li>
<li><strong>Older adults:</strong> skin is thin, and joints may be stiff. Use more pillows and less force.</li>
<li><strong>End of life:</strong> comfort comes first. Use small, gentle shifts if full turns cause distress.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report a red, purple or darker area that does not fade when pressed, an area that is warmer, cooler, firmer or softer than the skin nearby, broken skin, new pain with turning, shortness of breath in the new position, and numbness or weakness in a limb that the client was lying on.</p>
<h2 id="{ID}-doc">Documentation</h2>
''' + doc("2026-03-17 1400. Turned from back to L side, 30-degree tilt, with slider sheets x 2 staff. Wedge behind back, pillow between legs, heels floated. Sacrum: 2 x 2 cm red area, does not blanch, skin intact, client reports tenderness 2/10. Previously clear at 1130. RN P. Chen notified; plan is to keep off back. Head of bed 20 degrees. Next turn due 1600. Call bell in reach. ——— A. Student, PN student")

SLIDER = skill_open(
 '<p>Clients slide down in bed, especially when the head is raised. A pair of slider sheets lets two people move the client back up by sliding instead of lifting. The client does as much as they can.</p>{{fig:moveup}}',
 "Who does this", '<p>This is not a controlled act and needs no order. ' + SCOPE_TAIL + ' Two people do it, after training on the type of slider sheet used in your agency. Slider sheets that stay on the bed lose their effect for clients who weigh more than about 90 kg (200 lb) (Health PEI, 2026a). Above the same weight, a Manitoba procedure says that more than two people may be needed (Provincial Workplace Safety and Health Working Group [PWSHWG], 2026c). For a larger client who cannot help, use a ceiling or floor lift with a repositioning sling.</p>',
 ["Two slider sheets, or one tubular sheet, clean and not torn", "A pillow to protect the head from the headboard", "A second person, one on each side of the bed", "For a client who cannot help or is over the limit: a lift and a repositioning sling"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 3.8 Moving a client up in bed with slider sheets (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Ask first, \"Can you move yourself up?\" Many clients can, if they bend their knees and push with their feet, or if you use the bed controls.", "Moving without help keeps the client strong and protects you.", "Public Services Health and Safety Association (PSHSA) (2008)"),
 (True, "Do the CARE check. If the client is too heavy, cannot cooperate, or will need more than a small effort from each of you, get a lift.", "More than minimal effort is the sign that this method is not safe for this client.", "PSHSA (2008); Winnipeg Regional Health Authority (WRHA) (2019); Health PEI (2026a)"),
 (True, "If a tube feed is running, turn it off. Put the bed flat, if the client can tolerate it. Raise it to the waist or hip height of the shorter person, with the brakes on and both near rails down.", "Moving uphill takes much more force. A bed that rolls can throw you and the client off balance. Feed can come up and be aspirated when the client is flat.", "PWSHWG (2026c); Health PEI (2026a); Section 8.6"),
 (False, "Take the pillow from under the head, and stand it against the headboard.", "Protects the head if the client slides too far.", "WRHA (2019)"),
 (False, "Place both sheets under the client from the head to below the hips. Roll the client and tuck the sheets in, or unfold them from the head down. The slippery sides must face each other.", "The two slippery layers move over each other, so that the skin does not rub on the bed.", "WRHA (2019)"),
 (False, "Ask the client to cross their arms on the chest, bend the knees if they can, and tuck the chin down on the count (<a href=\"#fig-chin_tuck\">{{ref:chin_tuck}}</a>).", "Arms are protected, and the head does not drag.", "Health PEI (2026a)"),
 (False, "Stand facing each other across the bed, feet apart and knees bent. Hold the <strong>top</strong> sheet near the client's shoulder and hip (<a href=\"#fig-moveup\">{{ref:moveup}}</a> and <a href=\"#fig-slide\">{{ref:slide}}</a>). Keep your wrists straight and your elbows in.", "A grip close to the body is stronger. Health PEI teaches palms up, and Manitoba teaches thumbs up. Both keep the wrists straight.", "Health PEI (2026a); PWSHWG (2026c)"),
 (True, "The leader counts, \"One, two, three, slide.\" Both shift their weight sideways toward the head of the bed. Slide.", "The force comes from your legs and body weight.", "Health PEI (2026a); PWSHWG (2016); NHS Fife (n.d.)"),
 (True, "Do not lift, and do not pull on the client's arms or under the arms.", "Pulling under the arms has a high risk of injury for the client and for you.", "Health PEI (2026a); PWSHWG (2016); NHS Fife (n.d.)"),
 (False, "Use two or three short slides instead of one long one.", "Short moves keep your feet planted and your back in line.", "WRHA (2019)"),
 (True, "Remove the sheets. Fold the bottom one under itself and pull it out from the feet toward the head, then take out the top one.", "A slider sheet left under the client can send them onto the floor. Special sheets that are made to stay must be tucked in.", "PWSHWG (2026c); WRHA (2019); Health PEI (2026a)"),
 (False, "Check that the hips are at the bend of the bed. Raise the knees a little, and then the head. For a tube feed, raise the head to at least 30 degrees before you restart.", "The client is less likely to slide down again.", "Health PEI (2026a); Section 8.6"),
 (False, "Complete the after-care routine (Section 1.1).", "Leaves the client safe.", "Standard nursing practice"),
]) + '''
{{fig:chin_tuck}}
''' + box("safety", "A soaker pad is not a slider sheet", '''<p>In many units, staff still pull clients up with a soaker pad or a cotton drawsheet. These are made to absorb fluid and to protect the bed. They grip the mattress instead of sliding over it, and they can tear. They are not intended for repositioning (Health PEI, 2026a). If there are no slider sheets on your unit, say so: missing equipment is a hazard to report.</p>''') + '''
<h2 id="{ID}-stretcher">From bed to stretcher</h2>
<p>A client who goes for a test or an operation often moves lying down, from the bed to a stretcher and back. The method is the same: slide, do not lift. The danger is the gap. If either surface rolls, the client can fall between the two. Manitoba has one procedure for slider sheets and one for a roller board (Provincial Workplace Safety and Health Working Group, 2026j, 2026k). Their main points are below. A star (★) marks a critical step, as in the tables.</p>
{{fig:slide}}
<ol>
<li><strong>★ Check first.</strong> Do the CARE check (Table 3.2). If the client may have a spinal injury, or has an unstable fracture of a long bone or the pelvis, stop and ask the team how to move them. A roller board may be the wrong choice (Provincial Workplace Safety and Health Working Group, 2026k).</li>
<li><strong>★ Get enough people.</strong> Manitoba asks for two or more, with extra help for a client who weighs more than 90 kg (200 lb), is very tall, has a cast or many lines, or has had recent surgery. A New Brunswick guide asks for three or more (WorkSafeNB, n.d.), and a British Columbia text for three to four (Doyle &amp; McCutcheon, 2015). Follow your policy. If you have none, plan for three.</li>
<li><strong>Set the height.</strong> Both surfaces are flat, at the waist height of the shortest person. The one that the client is going to can be slightly lower.</li>
<li><strong>Place the aid</strong> under the client: two slider sheets, with a third on the stretcher, or a roller board with a sheet over it. Use a hard board to bridge a gap.</li>
<li><strong>★ Close the gap, and lock the brakes</strong> of the bed and of the stretcher (Provincial Workplace Safety and Health Working Group, 2026j). Push each one to check that it does not roll.</li>
<li><strong>Move the lines first.</strong> Pumps, tubes and drains go to the stretcher side before the client does.</li>
<li><strong>Slide on the count.</strong> The client crosses their arms on the chest. One person pushes at the shoulder and hip. The other pulls the top slider or the sheet (<a href="#fig-slide">{{ref:slide}}</a>). The third guides the head, or the legs and lines. All shift their weight together, and nobody lifts.</li>
<li><strong>★ Take out the sliders or the board</strong> before anyone leaves the bedside (Provincial Workplace Safety and Health Working Group, 2026j), and raise the stretcher rails. Check the lines and the client.</li>
</ol>
''' + box("teach", "What to tell the client", '''<p>"We are going to slide you up the bed. Cross your arms and tuck in your chin when I say three. We will do the work with the sheet. Please don't grab the rails or us." Tell the client that the sheet is slippery and that they should not sit up until it is out.</p>''') + box("life", "Adapting to the client", '''<ul>
<li><strong>Children:</strong> a small child can often wriggle up in a game. Use the same sheets for a child who cannot help.</li>
<li><strong>Older adults:</strong> check elbows, heels and sacrum after the move. Skin tears happen at these points.</li>
<li><strong>Breathing problems:</strong> a client may tolerate lying flat for only a few seconds. Have everything ready first, or use a lift with the head raised.</li>
<li><strong>One-sided weakness:</strong> support the weak arm on the chest so that it is not left behind.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report shortness of breath when lying flat, skin tears, a tube that was pulled, and a client who now needs more help than the care plan says.</p>
<h2 id="{ID}-doc">Documentation</h2>
''' + doc("2026-03-22 1130. Slid down in bed. Repositioned up with 2 slider sheets x 2 staff; client bent knees and assisted. Tolerated lying flat < 1 min, no shortness of breath. Sheets removed. Skin on sacrum and heels intact. Head of bed 30 degrees, knees raised. ——— A. Student, PN student")

LOGROLL = skill_open(
 '<p>A logroll turns the client\'s body as one unit, like a log, so that the spine does not bend or twist. It is used to check the back, change linen, give hygiene care or place a sling when the spine may be injured or has just been operated on.</p>{{fig:logroll}}',
 "Who does this", '<p>Logrolling is not a controlled act, but the precautions come from an order. Check which part of the spine is protected, whether a collar must be worn, and whether turning is allowed at all. Very unstable fractures may need a different method, and the team should discuss the risk first (Royal Children\'s Hospital Melbourne, 2024). An experienced nurse or other trained clinician leads from the head. Students take the other positions until they are trained to lead.</p>',
 ["At least three trained people to roll and hold the client, and one more to check the skin, change the linen or place a sling. Add more for a larger client, a leg cast, drains, a central line or a client who cannot stay still", "Collar or brace, if ordered", "Pillow or rolled towel to go between the legs", "Clean linen, a sling or a spine board, ready to use", "Gloves, if you may touch body fluids (Chapter 2)"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 3.9 Logrolling with spinal precautions (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Read the order for spinal precautions, and check that the collar or brace is on and fits (<a href=\"#fig-collar\">{{ref:collar}}</a>).", "The order tells you what may move and what may not.", "KITE Research Institute (2021); Royal Children's Hospital Melbourne (2024)"),
 (True, "Check movement, sensation and strength in all four limbs, and ask about pain and tingling. Give pain medication in time to work.", "You need a starting point. A change after the roll is an emergency.", "NHS Greater Glasgow and Clyde (2019)"),
 (True, "Gather at least three people to roll and hold the client, and one more for the work behind the back. Agree on who leads, which way the client will roll, and the exact words, such as \"roll on the word <em>roll</em>\".", "Uneven movement twists the spine. Where you can, avoid rolling onto an injured side.", "Provincial Workplace Safety and Health Working Group [PWSHWG] (2026e); Royal Children's Hospital Melbourne (2024)"),
 (False, "Pull the bed away from the wall, and take off the headboard if it comes off, so that Person 1 can stand behind the client's head. Leave room on both sides. Put the bed flat at waist height, with the brakes on. Make sure that every line and tube is long enough to reach.", "Person 1 cannot hold the head and neck in line from the side of the bed. A tube that catches will stop the roll halfway.", "PWSHWG (2026e), for the space; Royal Children's Hospital Melbourne (2024)"),
 (True, "Person 1 stands at the head. Use both hands and forearms to hold the head and neck in line with the body. This person gives every command.", "One person must control the neck and the timing.", "PWSHWG (2026e); Royal Children's Hospital Melbourne (2024)"),
 (False, "Persons 2 and 3 stand on the side the client will roll toward. Person 2 holds the far shoulder and hip. Person 3 holds the far waist and knee. Their arms cross.", "Crossed arms keep the chest and hips moving together.", "PWSHWG (2026e)"),
 (False, "Ask the client to stay still, with arms crossed on the chest. Place a pillow between the legs.", "The client's own muscles can twist the spine. The pillow keeps the hips level.", "PWSHWG (2026e); Royal Children's Hospital Melbourne (2024)"),
 (True, "Person 1 counts. Everyone rolls the client together (<a href=\"#fig-logroll\">{{ref:logroll}}</a>). Nose, breastbone and toes stay in one line.", "Head, chest and hips turn as one.", "PWSHWG (2026e); Royal Children's Hospital Melbourne (2024)"),
 (False, "Persons 1, 2 and 3 hold the position, and none of them lets go. A fourth person checks the skin from head to heels, including under the back edge of the collar, and changes the linen.", "If someone who is holding lets go, the spine can twist. Clients who are kept flat are at high risk of pressure injury.", "PWSHWG (2026e); Royal Children's Hospital Melbourne (2024)"),
 (True, "On Person 1's count, everyone rolls the client back together. Nose, breastbone and toes stay in one line. Let go from the legs up, with the head last.", "Rolling back can twist the spine as easily as rolling over. The neck is protected until everything else is still.", "PWSHWG (2026e); Royal Children's Hospital Melbourne (2024)"),
 (True, "Check movement, sensation, strength and pain again. Report any change at once.", "New weakness or numbness may mean that the spinal cord is under pressure.", "NHS Greater Glasgow and Clyde (2019)"),
 (False, "Complete the after-care routine (Section 1.1).", "Leaves the client safe.", "Standard nursing practice"),
]) + '''{{fig:collar}}
<p class="small">Source note: No Ontario or Canadian source was found in December 2026 for checking movement and sensation just before and after the roll (steps 3 and 12). A Scottish children's hospital procedure is cited instead.</p>
''' + box("deeper", "Does a logroll really keep the spine still?", '''<p>Not completely. In a laboratory study, a logroll let an unstable neck move more than a lift-and-slide did (Horodyski et al., 2011). In another, transfers between beds that avoided the logroll reduced some movement of the spine (Hu et al., 2013). These studies used cadavers, not living clients, and they measured movement, not harm. The logroll is still used because the back has to be seen and cleaned. The lesson for practice: roll only when there is a reason, do several tasks in one roll, and ask the team each day whether the precautions are still needed.</p>
<p>Agencies also differ on numbers. A Manitoba procedure calls for three people to roll and hold the client, and others for the work behind the back (PWSHWG, 2026e), and an Australian children's hospital uses four or five (Royal Children's Hospital Melbourne, 2024). Follow your agency's policy, and treat three as the minimum to roll and hold, with a fourth for the work behind the back.</p>''') + box("life", "Adapting to the client", '''<ul>
<li><strong>Young children:</strong> the head is large for the body, and on a flat bed it tips the neck forward. Children under 8 years need a special pad under the chest (Royal Children's Hospital Melbourne, 2024).</li>
<li><strong>Older adults:</strong> a curved spine may not lie flat. Support it as you find it, and do not force the neck straight.</li>
<li><strong>Frightened or confused clients:</strong> explain each step, and have the leader keep eye contact. If the client cannot stay still, stop and get more help.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report these at once: new numbness, tingling or weakness, worse neck or back pain, trouble breathing, loss of bladder or bowel control, or a collar that slipped during the roll.</p>
''' + sbar("\"This is Amina, RPN on 5 South. Mr. Sinclair in bed 8 has new weakness in his right leg after a logroll.\"",
 "\"He fell from a ladder yesterday and is on full spinal precautions for a fracture at T12.\"",
 "\"Before the roll, both legs were strong. Now he cannot lift his right heel, and the top of his foot is numb. His breathing is normal and his collar is on. I am worried about his spinal cord.\"",
 "\"Please come now. We have left him flat and will not move him. Do you want us to call the spine team?\"") + '''
<h2 id="{ID}-doc">Documentation</h2>
''' + doc("2026-03-26 1015. Logrolled to R x 4 staff, RN P. Chen at head, collar on throughout. Linen changed. Skin intact on back, sacrum, heels and under collar. Moves all limbs, strength equal, sensation intact, no tingling before and after. Pain 3/10 before, 3/10 after. Returned to supine in alignment. ——— A. Student, PN student")
