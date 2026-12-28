from lib import steps, box, table, doc, sbar, skill_open

WALK = skill_open(
 '<p>Assisting with walking (ambulation) means going with a client at their pace, close enough to steady them. It keeps muscles, lungs and bowels working, and it rebuilds confidence after illness.</p>{{fig:walking}}',
 "Who does this", '<p>This is not a controlled act. Check the activity and weight-bearing orders, and the care plan for the aid, the distance and the number of staff. RNs, RPNs, students and trained care staff all help clients to walk. Ask a physiotherapist to see a client who is unsteady, who has new weakness, or who needs a new aid.</p>',
 ["Transfer belt", "Shoes that enclose the foot, or non-slip footwear", "The client's own walking aid, checked (Section 3.10)", "A chair along the route, or a second person who follows with a wheelchair", "A second gown or a housecoat, for dignity", "A pole with wheels for an intravenous bag, if there is one"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 3.19 Helping a client to walk (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Do the CARE check (Table 3.2). Dangle the client, and put on their shoes and the transfer belt, unless the client is on the do-not-use list (Section 3.6; in <a href=\"#fig-barefoot\">{{ref:barefoot}}</a>, the client's feet are still bare). Then check readiness to stand (Section 3.5).", "A client who cannot stand steadily or step on the spot is not ready to walk. The check includes standing, so the belt and shoes go on first.", "Public Services Health and Safety Association (PSHSA) (2008); Boynton et al. (2020); Provincial Workplace Safety and Health Working Group [PWSHWG] (2026a)"),
 (False, "Agree on a goal, such as \"to the window and back\". Plan where the client can sit.", "A short walk done three times is safer than one long walk.", "Standard nursing practice"),
 (False, "Clear the path. Secure tubes, drains and the urinary drainage bag below the bladder.", "Tubes trip people, and a dropped bag can pull or let urine flow back.", "Standard nursing practice"),
 (False, "Help the client to stand (Section 3.6). Pause for a minute, and ask about dizziness.", "Most falls in blood pressure on standing show within the first minute.", "Boynton et al. (2020)"),
 (False, "Stand beside the client and slightly behind. Hold the back of the belt with one hand (<a href=\"#fig-walking\">{{ref:walking}}</a>). Do not put your hand through a loop, and do not hold the client's arm or clothing.", "You can steer the hips, where the body's weight is centred. A sleeve or an arm gives no control. A hand caught in a loop is injured if the client falls.", "PWSHWG (2026a); Reuter-Sandquist (2022); Wintersgill (2019)"),
 (False, "Walk on the client's weaker side, unless the physiotherapist tells you otherwise.", "Clients are more likely to tip toward the weaker side. (See the note below: textbooks disagree.)", "Reuter-Sandquist (2022)"),
 (False, "Match the client's pace. Remind them to look ahead, not down, and to stand tall. Say \"left\" and \"right\" only if it helps.", "Looking down bends the body forward.", "HealthLink BC (2023a)"),
 (True, "Watch the client's face, breathing and steps. Stop if you see any reason in Table 3.11. Bring the chair to the client, not the client to the chair.", "Fatigue shows in the steps before the client says so.", "SAFEMOB Task Force (2012)"),
 (False, "Turn back before the client is tired. Turn in a wide half-circle with small steps.", "The walk back is as long as the walk out. Tight turns cause falls.", "Standard nursing practice"),
 (True, "Have the client feel the chair or bed against both legs and reach back before sitting. Lock the brakes first.", "A chair that rolls away, or a seat that is not there, means a fall.", "PWSHWG (2026a); Hamilton Health Sciences (2018); Nova Scotia Health (2024)"),
 (False, "Remove the belt, check vital signs if needed, and complete the after-care routine. Chart the distance, the help and how the client coped.", "The next person needs to know what is possible.", "SAFEMOB Task Force (2012)"),
]) + '''
{{fig:barefoot}}
<p><strong>Which side should you stand on?</strong> Textbooks disagree. One open nursing text tells the nurse to move to the client's <em>stronger</em> side (Doyle &amp; McCutcheon, 2015), and another says the <em>weaker</em> side (Reuter-Sandquist, 2022). We found no study that settles it. What both agree on matters more: stay close, stay slightly behind, and keep a hand on the belt.</p>
<h2 id="{ID}-fall">If the client starts to fall</h2>
<p>Your first instinct will be to hold the client up. <strong>Do not try to catch a falling adult or stop the fall.</strong> You cannot hold that weight, and you are both likely to be hurt. WorkSafeBC (2012) describes a care worker who tried to keep a resident up when her knees buckled. The worker injured their lower back. Guide the client down instead.</p>
{{fig:fall}}
''' + steps("Table 3.20 When a client starts to fall (★ critical step)", [
 (False, "If a bed or chair is right behind the client, use the belt to guide them to sit on it.", "This is the shortest and softest way down.", "Health PEI (2026b)"),
 (True, "If not, step in close behind the client, with your feet apart and one foot back. Hold the belt or the hips. Do not grab an arm, and do not hold them up.", "A wide stance keeps you from falling as well. Trying to hold the client up can injure you both.", "PWSHWG (2026b); Health PEI (2026b)"),
 (True, "Bend your hips and knees, and let the client slide down your front leg to the floor (<a href=\"#fig-fall\">{{ref:fall}}</a>). Protect the head before anything else.", "The fall becomes slower and lower. A head injury is the greatest danger.", "PWSHWG (2026b); Health PEI (2026b)"),
 (True, "Stay with the client, and call for help. Check for injury before anyone moves them: alertness, head, neck, hips, pain and vital signs.", "Moving a person with a broken hip or neck can make the injury worse.", "O. Reg. 246/22, s. 54(2); Fraser Health (2021)"),
 (True, "Do not lift the client by hand.", "Lifting from the floor is one of the conditions that makes even 16 kg too much.", "Health PEI (2026b); PWSHWG (2026d); Waters (2007)"),
 (False, "If the nurse finds no serious injury and they can get up alone, give them a chair to lean on. If not, use a mechanical lift with at least two staff.", "The way up depends on what the nurse finds.", "Health PEI (2026b); PWSHWG (2026d)"),
 (True, "If the hip, thigh, pelvis, spine, shoulder blade, collarbone or upper arm may be broken, or the spinal cord may be injured, do not use a sling lift. Wait for the team.", "A sling bends the hips and the spine, loads the thighs, and presses on the shoulders.", "PWSHWG (2026d)"),
 (False, "Report to the RN and the physician or nurse practitioner, tell the family as policy directs, and complete an incident report. Chapter 18 covers care after a fall.", "The cause must be found, and the plan must change.", "O. Reg. 246/22, ss. 54(2), 115(6); Fraser Health (2021); agency policy"),
]) + '''
''' + box("canada", "Policies differ on guiding a fall", '''<p>All of our sources agree that you must not catch or hold up a falling client. Health PEI (2026b), a British Columbia text (Doyle &amp; McCutcheon, 2015) and Manitoba's April 2026 procedure (PWSHWG, 2026b) all teach you to guide the client down, if you are close enough. This was not always so. Manitoba's 2016 manual allowed it only in rare cases that met set criteria (PWSHWG, 2016), and some agencies may still have a rule like that. Learn your agency's rule <em>before</em> your first walk. If the client is much larger than you, or you are too far away, clear hazards and protect the head if you can do it safely.</p>''') + box("life", "Adapting to the client", '''<ul>
<li><strong>Children:</strong> make the walk a game. Stay within arm's reach. Attached equipment often needs a second adult.</li>
<li><strong>Older adults:</strong> glasses and hearing aids go on first. Plan the walk for when the client is rested.</li>
<li><strong>Dementia:</strong> walk toward something the client wants, such as a window or a cup of tea.</li>
<li><strong>Low vision:</strong> offer your arm, walk half a step ahead, and describe turns and doorways. Use the belt and a second person if balance is also poor.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report new unsteadiness, a shorter distance than yesterday, any reason to stop from Table 3.11, and every fall or near fall, including one that you guided.</p>
<h2 id="{ID}-doc">Documentation</h2>
''' + doc("2026-04-09 1500. Walked 20 m in hallway with 2-wheeled walker, transfer belt, x 1 staff; second staff followed with wheelchair. Steps even. At 15 m: mild shortness of breath, SpO₂ 92% on room air, rested sitting 2 min, recovered to 95%. Returned to chair. No dizziness or pain. Goal for evening: 20 m. ——— A. Student, PN student")

AIDS = skill_open(
 '<p>Canes, walkers and crutches move some of the body\'s weight from a leg to the arms, and widen the base of support. An aid that is the wrong size, or used on the wrong side, can cause the fall it was meant to prevent.</p>{{fig:canetypes}}',
 "Who does this", '<p>This is not a controlled act. A physiotherapist usually chooses and fits the aid and sets the walking pattern. Nurses check the fit, repeat the teaching, and watch how the client really uses it. In places without a physiotherapist, such as some emergency departments and clinics, trained nurses fit crutches and teach them. The physician or nurse practitioner orders how much weight the leg may carry. If there is no weight-bearing order after a leg injury or surgery, ask before the client stands.</p>',
 ["The aid, with clean rubber tips that are not worn smooth, and tight screws and buttons", "Transfer belt", "The shoes that the client will wear", "A chair with arms, and no wheels", "For stair teaching: stairs with a solid rail, and a second trained person"]) + '''
<h2 id="{ID}-weight">Weight-bearing words</h2>
''' + table("Table 3.21 What the weight-bearing order means", ["Order", "Meaning", "Aid that is often used"], [
 ["Non-weight-bearing", "The foot stays off the floor the whole time", "Crutches, or a walker without four wheels"],
 ["Toe-touch (touch-down) weight-bearing", "The toes or foot may rest on the floor for balance. Little or no weight goes through the leg. Teams use this term in different ways, so ask how much weight is allowed", "Crutches, or a walker without four wheels"],
 ["Partial weight-bearing", "A set share of body weight, such as 25% or 50%. The client can practise on a scale", "Crutches or a walker"],
 ["Weight-bearing as tolerated", "As much as is comfortable, increasing over time", "Walker, crutches or a cane"],
 ["Full weight-bearing", "No limit", "Cane for balance, or none"],
], "Sources: Nova Scotia Health (2024) for non-weight-bearing, partial and as tolerated; Thompson et al. (2018) for toe-touch. A four-wheeled walker (rollator), shown in <a href=\"#fig-rollator\">{{ref:rollator}}</a>, is not safe for a client who cannot put weight on both legs, because it rolls away (Nova Scotia Health, 2024).") + '''
{{tab:fit}}
<h2 id="{ID}-steps">Steps: checking the fit</h2>
''' + steps("Table 3.23 Fitting an aid and starting to walk (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Check the weight-bearing order. Check that the client has the strength, balance and understanding to use this aid.", "Crutches need strong arms and good balance. Many older adults are safer with a walker.", "Nova Scotia Health (2024); McCue (2026)"),
 (False, "Inspect the aid: tips, screws, brakes and handgrips.", "A worn tip slides on a wet floor.", "HealthLink BC (2023a)"),
 (False, "Put on the client's usual shoes, and the transfer belt, unless the client is on the do-not-use list (Section 3.6). Have the client stand tall, with arms relaxed. Set the handgrip level with the <strong>wrist crease</strong>.", "The elbow then bends slightly (about 15 to 30° for crutches), which gives the arm power to push. The belt gives you a safe hold the first time that the client stands.", "Nova Scotia Health (2024); McCue (2026); Provincial Workplace Safety and Health Working Group (2026a)"),
 (False, "For crutches, leave a gap of about 5 cm (2 to 3 finger widths) between the top pad and the armpit.", "Weight on the armpits can injure the nerves and cause weakness of the wrist and hand.", "Nova Scotia Health (2024); McCue (2026)"),
 (True, "Teach the client to carry weight on their <strong>hands</strong>, never on the armpits. Ask them to report tingling or numbness.", "Tingling or numbness means the wrong size or the wrong use. Weight on the armpit can press on a nerve.", "London Health Sciences Centre (2014); CHEO (2021); Nova Scotia Health (2024); McCue (2026)"),
 (False, "For a cane (<a href=\"#fig-canetypes\">{{ref:canetypes}}</a>), put it in the hand <strong>opposite</strong> the weak or painful leg. The cane and that leg move forward together (<a href=\"#fig-caneflat\">{{ref:caneflat}}</a>).", "The cane takes load off the painful leg, just as the arm swings in normal walking.", "HealthLink BC (2023a); Chan et al. (2005)"),
 (False, "For a walker (<a href=\"#fig-walker\">{{ref:walker}}</a>), have the client stand inside the frame, move it a short step ahead, step in with the weaker leg, and then bring the stronger leg to meet it. <strong>Non-weight-bearing:</strong> keep that leg off the floor, and take a small hop into the frame with the good leg.", "A walker pushed too far ahead pulls the client forward.", "Nova Scotia Health (2024); HealthLink BC (2023b)"),
 (False, "For crutches, the crutches and the affected leg go forward. Then the client pushes on their hands, and steps through with the good leg. In non-weight-bearing, the affected foot stays off the floor (<a href=\"#fig-crutchwalk\">{{ref:crutchwalk}}</a>).", "The two crutches and the good leg always form a triangle of support.", "Nova Scotia Health (2024)"),
 (False, "Teach standing up and sitting down: push on the <strong>chair</strong>, not on the aid. To sit with crutches, the client backs up until the chair touches the legs, and holds both crutches in the hand on the side of the weak or injured leg. The other hand reaches back for the arm of the chair. That leg slides forward, and the client sits down slowly. To stand, do the same in reverse.", "A cane, walker or crutch can tip when it is pulled.", "HealthLink BC (2023a); Nova Scotia Health (2024); London Health Sciences Centre (2014)"),
 (False, "Walk with the client, using the belt, until they can show you that they are safe. Then complete the after-care routine, and leave the aid within reach.", "A demonstration shows more than a nod.", "Standard nursing practice"),
]) + '''
<p>Where should the crutch tips rest while you measure? Sources differ. McCue (2026) puts them about 5 cm out from the side of the shoe and 15 cm ahead of the toes, as in Table 3.22. Nova Scotia Health (2024) puts them 16 cm out from the sides of the feet. Whichever you use, check the gap at the armpit and the bend at the elbow. Forearm crutches (<a href="#fig-forearm">{{ref:forearm}}</a>) have a cuff and no armpit pad, so there is no armpit gap to check.</p>
<p><strong>Names for crutch walking.</strong> In the <strong>three-point gait</strong> (step 9), both crutches move with the weak leg. In the <strong>two-point</strong> and <strong>four-point</strong> gaits, the crutches move one at a time and both legs carry weight, which is steadier. In the <strong>swing-through</strong> gait, the client swings past both crutches. It is the fastest, and needs the most arm strength and balance (Narvaez Dorado et al., 2024).</p>
{{fig:caneflat}}
{{fig:rollator}}
{{fig:walker}}
{{fig:crutchwalk}}
{{fig:forearm}}
''' + box("deeper", "How sure are we about the side of the cane?", '''<p>In a study of 14 women with knee arthritis, the load on the sore knee was lowest with the cane in the opposite hand and highest with it on the same side (Chan et al., 2005). A later study of people with the same condition found no difference between the two sides in the peak force through the leg (Fang et al., 2015). The studies are small and measured different things. Patient guides still teach the opposite hand, and so does this book. If a long-time user does well with the cane on the "wrong" side, ask the physiotherapist before you change it.</p>''') + '''
<h2 id="{ID}-stairs">Stairs</h2>
<p>The memory aid is <strong>"up with the good, down with the bad."</strong> Going up, the stronger leg goes first. Going down, the aid goes first, then the weaker leg. The weaker leg never has to lift or lower the body alone (HealthLink BC, 2023a; Nova Scotia Health, 2024).</p>
''' + steps("Table 3.24 Stairs with crutches or a cane (★ critical step)", [
 (True, "Check that the client is ready: they walk safely on the flat, and the physiotherapist or order allows stairs. Put on the transfer belt, unless the client is on the do-not-use list (Section 3.6). Most clients should not take a walker on stairs.", "Crutches on stairs need strength and good balance.", "University Health Network (2015); McCue (2026); HealthLink BC (2023b)"),
 (False, "Have the client hold the rail with one hand, and both crutches (or the cane) in the other.", "A solid rail is steadier than a crutch.", "Nova Scotia Health (2024)"),
 (True, "Stand below the client: behind when they go up, and in front when they go down. Keep one hand on the belt. While the client is learning, have a second trained person with you.", "People tend to fall down the stairs, not up. A Scottish training program says that staff should never take a client onto the stairs alone.", "University Health Network (2015); MedlinePlus (2024); NHS Education for Scotland (2012)"),
 (False, "<strong>Up,</strong> if the weaker leg may carry weight: stronger leg, then weaker leg, then aid (<a href=\"#fig-crutchstairs\">{{ref:crutchstairs}}</a>, 1).", "The strong leg lifts the body.", "Nova Scotia Health (2024)"),
 (False, "<strong>Down,</strong> if the weaker leg may carry weight: aid, then weaker leg, then stronger leg (<a href=\"#fig-crutchstairs\">{{ref:crutchstairs}}</a>, 2).", "The strong leg lowers the body, and the aid is ready below.", "Nova Scotia Health (2024)"),
 (False, "One step at a time. Stop on each step until the client is steady. If it is too hard, the client can go up or down sitting on the stairs.", "Sitting is slow but safe.", "McCue (2026)"),
]) + '''
<h3>Stairs when no weight is allowed on the leg</h3>
<p>Steps 4 and 5 do not fit a client who is non-weight-bearing. The injured leg never touches a step. In both directions, the client holds the rail with one hand and both crutches in the other (Nova Scotia Health, 2024):</p>
<ul>
<li><strong>Up:</strong> push down on the rail and the crutches, and hop up onto the step with the good leg. Then bring the crutches up.</li>
<li><strong>Down:</strong> put the crutches on the lower step first. Then hop down to that step with the good leg.</li>
</ul>
<p>This is hard, and a missed hop can cause a fall. Ask a physiotherapist to assess the client before the first try. If it is too hard, the client can go up and down sitting on the stairs (step 6).</p>
{{fig:crutchstairs}}
''' + box("teach", "Before the client goes home", '''<ul>
<li>Remove loose rugs and cords, and watch for pets underfoot.</li>
<li>Check the rubber tips every week. Use ice tips outdoors in winter, and remove them indoors.</li>
<li>Wear the same kind of shoes that the aid was fitted with.</li>
<li>Carry things in a small backpack, not in your hands.</li>
<li>Call if you have numb hands, sore armpits, a fall, or new pain or swelling in the leg.</li>
</ul>
<p>Ask the client to show you, not tell you: sit, stand, walk and manage the stairs they have at home.</p>''') + box("life", "Adapting to the client", '''<ul>
<li><strong>Children:</strong> they outgrow aids quickly. Recheck the fit at each visit. Young children usually manage a walker before crutches.</li>
<li><strong>Older adults:</strong> many use an aid borrowed from a friend, and never fitted. Check it against the wrist crease.</li>
<li><strong>Weak grip or arthritis:</strong> a wider handgrip or a forearm support may help. Refer to occupational therapy or physiotherapy.</li>
<li><strong>Pregnancy:</strong> balance shifts forward. Crutches may be unsafe late in pregnancy.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report numbness or weakness of the hand or wrist, a client who puts more weight on the leg than ordered, an aid that is broken or the wrong size, and a client who cannot manage the stairs at home.</p>
<h2 id="{ID}-doc">Documentation</h2>
''' + doc("2026-04-14 1620. Underarm crutches fitted: pads 5 cm below axillae, grips at wrist crease, elbows slightly bent, tips intact. Order: non-weight-bearing L leg x 6 weeks. Taught flat walking, sit to stand, and stairs with rail. Client returned demonstration on 4 stairs up and down with belt x 2 staff; kept L foot off floor, weight on hands. Wife present. Written guide given. Knows to report numb hands. ——— A. Student, PN student")

ROM = skill_open(
 '<p>Range of motion (ROM) is the full movement that a joint can make. ROM exercises move joints that the client is not using enough. They are <strong>active</strong> when the client does the movement alone, <strong>active-assisted</strong> when you help, and <strong>passive</strong> when you do all of the movement.</p>{{fig:rom}}',
 "Who does this", '<p>This is not a controlled act when you move a joint gently within its <em>usual</em> range. A physiotherapist usually writes the plan. Check it, or ask, before you move a joint that is fractured, newly operated on, dislocated, hot and swollen, or near a blood clot.</p>',
 ["The exercise plan: which joints, how far, how many times", "Pillow or rolled towel for support", "Sheet or blanket to keep the client covered", "Pain medication, given early enough to work"]) + '''
<h2 id="{ID}-why">What ROM exercises can and cannot do</h2>
<p>Joints that are not used become stiff. In time, the muscles and tendons shorten, and the joint can no longer straighten. This is a <strong>contracture</strong>. You may still read that a few minutes of passive exercise each day prevents it. The evidence does not support so strong a claim. A Cochrane review found only two small studies of passive movement, and could not tell whether it works (Prabhu et al., 2013). Another, with 49 studies, found that stretching for less than 7 months had no important effect on joint movement, for people with or without neurological conditions (Harvey et al., 2017).</p>
<p>So why do we do them? Because the best exercise is the client's own movement. Washing their own face, reaching for a cup and walking to the bathroom all move joints through their range, and they also build strength. Offer passive exercise to those who cannot do this, as their plan directs. Use the time to check skin, swelling and pain, and make it comfortable.</p>
<h2 id="{ID}-joints">The movements</h2>
''' + table("Table 3.25 Main joints and their movements", ["Joint", "Movements"], [
 ["Neck", "Chin to chest and back to level; ear to shoulder; look left and right. <strong>Active only</strong>, unless a therapist directs you"],
 ["Shoulder", "Arm forward and up (flexion), back down (extension; <a href=\"#fig-flexext\">{{ref:flexext}}</a>), out to the side (abduction), back in (adduction; <a href=\"#fig-abad\">{{ref:abad}}</a>), turn in and out (rotation)"],
 ["Elbow and forearm", "Bend and straighten; palm up (supination) and palm down (pronation; <a href=\"#fig-hand_moves\">{{ref:hand_moves}}</a>)"],
 ["Wrist and fingers", "Bend and straighten; side to side; make a fist; spread the fingers; thumb to each fingertip (opposition)"],
 ["Hip", "Knee toward chest (flexion), leg down (extension), out to the side and back (abduction and adduction), roll in and out (rotation; <a href=\"#fig-rotation\">{{ref:rotation}}</a>)"],
 ["Knee", "Bend and straighten"],
 ["Ankle and foot", "Toes up (dorsiflexion), toes down (plantar flexion), sole in (inversion), sole out (eversion; <a href=\"#fig-special\">{{ref:special}}</a>)"],
], "The typical number of degrees for each joint is not listed, because the client's own comfortable range is your limit, not a textbook number.") + '''
{{fig:flexext}}
{{fig:abad}}
{{fig:rotation}}
{{fig:special}}
{{fig:hand_moves}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 3.26 Passive and active-assisted range of motion (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Read the plan, and check for joints that must not be moved. Ask about pain.", "Moving a fresh fracture or a new hip replacement the wrong way can cause serious harm.", "SAFEMOB Task Force (2012); Salbach et al. (2025)"),
 (False, "Raise the bed to waist height. Position the client on their back, if they can tolerate it, and uncover one limb at a time.", "Protects your back and the client's privacy.", "Standard nursing practice"),
 (False, "Ask the client to do as much of each movement as they can. Help only with the rest.", "Active movement builds strength. Passive movement does not.", "Standard nursing practice"),
 (False, "Support the limb with two open hands at the joints (<a href=\"#fig-rom\">{{ref:rom}}</a>): for example, under the knee and under the heel. Do not squeeze the muscle.", "An unsupported joint can be strained by the weight of the limb.", "Reuter-Sandquist (2022)"),
 (True, "Move slowly and smoothly, only to the point of slight resistance. <strong>Never force a joint.</strong> After a stroke, do not raise the weak arm above shoulder height (see below).", "Force can tear soft tissue or break a fragile bone.", "Wrightington, Wigan and Leigh Teaching Hospitals NHS Foundation Trust (2024); Salbach et al. (2025); Reuter-Sandquist (2022)"),
 (False, "Watch the client's face for pain: grimacing, clenched teeth, groaning, fast breathing. Stop at pain.", "Some clients cannot say that it hurts.", "Reuter-Sandquist (2022)"),
 (False, "If a muscle jerks or tightens (spasticity), stop, hold the limb still, and wait for it to relax. Then go on more slowly.", "Fast movement makes spasticity worse.", "Standard nursing practice"),
 (False, "Return the limb to a natural, supported position between movements. Repeat as many times as the plan says.", "No single number of repetitions is proven to be best.", "Agency policy or physiotherapy plan"),
 (False, "Work in order, for example from shoulder to fingers and from hip to toes, and then the other side.", "A routine means that no joint is missed.", "Standard nursing practice"),
 (False, "Complete the after-care routine. Report and chart what you found.", "A change from yesterday is the useful part.", "Standard nursing practice"),
]) + '''
''' + box("safety", "Stop and report", '''<p>Do not exercise a calf or arm that is newly swollen, warm and painful. This may be a blood clot (deep vein thrombosis). Report it, and wait for direction. Stop if the client has new chest pain or shortness of breath, or if a joint is suddenly more painful, hot or out of shape.</p>''') + box("life", "Adapting to the client", '''<ul>
<li><strong>Infants and children:</strong> use songs and play, and teach the parents. Never swing or pull a young child by the hands or forearms, because the elbow can slip out of joint.</li>
<li><strong>Older adults:</strong> a joint may have been stiff for years. Keep the range it has, and do not try to regain the rest.</li>
<li><strong>Osteoporosis:</strong> bones can break with little force. Use the lightest touch and the slowest pace.</li>
<li><strong>After a stroke:</strong> support the weak shoulder, and never pull on the arm or lift it by the hand. The Canadian stroke guideline says not to move the arm passively past 90 degrees, forward or to the side, unless the shoulder blade is turned up and the upper arm is turned out. Ask the physiotherapist to show you how. Overhead pulleys should not be used (Salbach et al., 2025).</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report less movement than before, new pain, swelling, heat, a grating or popping feeling, and skin changes that you find in the folds of a stiff joint.</p>
<h2 id="{ID}-doc">Documentation</h2>
''' + doc("2026-04-18 1030. Passive ROM to L arm and leg per PT plan, 5 repetitions each movement, during bath. R side active, full. L shoulder flexion stops at about 70 degrees with grimace, less than yesterday (about 90, the limit in the plan). L ankle reaches neutral only. No swelling, heat or redness. Skin in L palm intact and dry. RN P. Chen notified of change in shoulder; PT referral sent. ——— A. Student, PN student")
