from lib import steps, box, table, doc, sbar, skill_open

DANGLE = skill_open(
 '<p>Dangling means sitting on the side of the bed with the feet down, before standing. It gives the body time to adjust to being upright, and gives you a safe moment to judge whether the client is ready for more.</p>',
 "Who does this", '<p>Dangling is not a controlled act. Check for an activity order first, especially after surgery, with a fracture, or when the client is on bed rest. RNs, RPNs, students and trained care staff help clients to dangle. If the client is unstable, or this is the first time up after a serious illness or operation, plan it with the RN or physiotherapist, and have a second person with you.</p>',
 ["Transfer belt", "Shoes or non-slip footwear", "Blood pressure monitor and pulse oximeter (a fingertip sensor that measures oxygen saturation)", "Sit-to-stand or total lift nearby, if readiness is in doubt", "A second person, whenever possible"]) + '''
<h2 id="{ID}-why">Why get up early?</h2>
<p>In the MOVE ON project in 14 Ontario academic hospitals, staff were coached to get older clients moving early. More clients got out of bed each day, and the median hospital stay was shorter (Liu et al., 2018). A review of 13 studies of hospital walking and mobility programs found that clients moved more, with no rise in harmful events (Reynolds et al., 2021). The evidence is not all positive: a Cochrane review found that structured exercise in hospital may make little difference to self-care at discharge, and that it did not change the rate of falls (Hartley et al., 2022).</p>
<h3>Not in the first day after a stroke</h3>
<p>A new stroke is the exception. The Canadian stroke guideline advises against very early, intensive mobilization in the first 24 hours. In a trial of 2,104 people, fewer of those who got up sooner, and for more minutes each day, had a good recovery at 3 months (46% instead of 50%). Do not start long sessions out of bed on that first day. Start when the client is medically stable, ideally 24 to 48 hours after the stroke, as the stroke team directs (Heart and Stroke Foundation of Canada, 2025).</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 3.10 Sitting on the side of the bed (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Check the activity order, the last vital signs, and what has changed (Table 3.2). Give pain medication in time to work.", "Pain, bleeding, new confusion or unstable vital signs are reasons to wait and ask.", "SAFEMOB Task Force (2012); Public Services Health and Safety Association (PSHSA) (2008)"),
 (False, "Measure heart rate, blood pressure and oxygen saturation while the client is lying down.", "You need a starting point. Chapter 5 teaches the lying and standing method.", "SAFEMOB Task Force (2012)"),
 (False, "Ask the client to pump both ankles up and down and to bend and straighten the knees a few times.", "Muscles wake up, and blood moves back toward the heart.", "SAFEMOB Task Force (2012)"),
 (True, "Set the bed brakes. Lower the bed so that the client's feet will rest flat on the floor. Remove loose slider sheets, or tuck them in.", "Feet that hang in the air give no support. A slippery sheet can send the client to the floor.", "Provincial Workplace Safety and Health Working Group [PWSHWG] (2026c, 2026f)"),
 (False, "<strong>Hip precautions, or a client who may not roll:</strong> do this in place of steps 7 and 8. Raise the head of the bed only as far as the hip limit allows. The client pushes up on the arms and moves the legs over the edge, while you support the operated leg. No rolling, no crossing the legs, and no bending the hip past 90° (Section 3.2).", "Legs that cross in a roll, a bed that is too upright, or leaning forward can push a new hip joint out of its socket.", "PWSHWG (2026f), for sitting up without a roll; Section 3.2"),
 (False, "Raise the head of the bed as far as the client can tolerate, and have the client roll to face you. Leave enough mattress in front of them to roll on safely. A client with a new abdominal incision holds a pillow firmly against it.", "The bed does most of the lifting. Hips that are too near the edge may slide off. The pillow supports the incision, as it does for a cough (Section 16.1).", "PWSHWG (2026f); Section 16.1"),
 (False, "Ask the client to push up with their hands while the legs go over the side. Put one hand on the shoulder and one on the hip, and shift your weight. Do not pull on the arms or neck.", "The weight of the legs going down helps the trunk to come up. Pulling can injure a weak shoulder, and a client who hangs on your neck can injure you.", "PWSHWG (2026f); NHS Fife (n.d.); Salbach et al. (2025)"),
 (False, "Stay in front of the client, close enough to support them, the whole time (<a href=\"#fig-dangle\">{{ref:dangle}}</a>).", "A client who becomes faint can fall forward without warning.", "PWSHWG (2026f); SAFEMOB Task Force (2012)"),
 (True, "Ask, \"Do you feel dizzy or light-headed?\" Look at colour, breathing, sweating and balance.", "Blood pressure can fall when the client sits up.", "SAFEMOB Task Force (2012); Boynton et al. (2020)"),
 (False, "On a first time up, or if a fall in blood pressure is likely, measure blood pressure, heart rate and SpO₂ after 1 minute of sitting. Compare them with step 3 and Table 3.11. Measure again after the client stands (Section 5.8).", "Some clients have a large fall in blood pressure and feel nothing. Only the numbers show it.", "SAFEMOB Task Force (2012); Section 5.8"),
 (True, "Wait until the client feels steady before going on. Repeat these checks at each stage: sitting, standing, first steps.", "Blood pressure can fall at each stage. On standing, most falls show in the first minute.", "SAFEMOB Task Force (2012); Boynton et al. (2020)"),
 (True, "If any sign in Table 3.11 appears, stop. Lay the client down, stay, call for help and check the vital signs.", "Going on can lead to a faint, a fall or a cardiac event.", "SAFEMOB Task Force (2012)"),
 (True, "If the client is steady, put on their shoes before any task that involves standing. Put on the transfer belt, unless the client is on the do-not-use list (Section 3.6).", "The client may be weaker than they look. Bare feet and socks slip, and a belt gives you something safe to hold. A client on the list, such as one with a new abdominal incision, needs another plan first.", "PWSHWG (2026a); Winnipeg Regional Health Authority (2009), for the belt; Hamilton Health Sciences (2018), for the shoes"),
 (False, "Go through the four readiness tasks below.", "Looks and past notes do not show what the client can do now.", "Boynton et al. (2020)"),
 (False, "Return the client to bed, or go on to a transfer. Check that the vital signs return to where they started, and complete the after-care routine.", "Recovery time shows how hard the activity was.", "SAFEMOB Task Force (2012)"),
]) + '''
<h2 id="{ID}-stop">When to stop</h2>
''' + table("Table 3.11 Reasons to stop, and to ask before starting", ["What you find", "Examples"], [
 ["How the client feels", "Dizzy or light-headed, very short of breath, nauseated, new or worse pain, especially in the chest, \"I can't do this\""],
 ["How the client looks", "Pale, grey or blue, sweating, confused, cannot sit without falling to one side. On dark skin, look for grey at the lips and inside the mouth, and for paleness inside the lower eyelids (Table 6.3)"],
 ["Blood pressure", "Systolic pressure falls by more than 20 mmHg, or rises above 200 mmHg. Diastolic pressure rises above 110 mmHg"],
 ["Heart rate", "Below 40 or above 130 beats per minute"],
 ["Breathing", "Oxygen saturation (SpO₂) below the client's target (Section 5.9). Respiratory rate of 8 or fewer, or 30 or more, per minute"],
 ["Condition", "Active bleeding, a new heart attack, an unstable fracture or spine, severe agitation"],
], "Adapted from a Canadian physiotherapy guide for hospital clients (SAFEMOB Task Force, 2012), except for the breathing row. The guide's own breathing limits are an SpO₂ below 88%, and a rate below 5 or above 40. That is too late to call. The rates in the row are those that call the rapid response team in Table 19.5. In a client who takes an opioid, fewer than 10 breaths a minute already means stop and call (Section 7.5). The numbers in this table are limits for \"stop and talk to the team\", not targets. The authors say they are not absolute. Many clients have their own ordered limits, which come first, and most clients should be assessed well before they reach these values.") + box("rn", "Read the pattern, then plan the next try", '''<p>Returning the client to bed is only the first half. Now find out why the pressure fell. <strong>Orthostatic hypotension</strong> is a lasting fall of at least 20 mmHg systolic or 10 mmHg diastolic within 3 minutes of standing (Arnold &amp; Raj, 2017). Section 5.8 teaches the measurement. Look at the heart rate beside it:</p>
<ul>
<li><strong>Pressure falls and the heart rate climbs.</strong> The reflex is working, and something is overloading it. Think first of lost volume: bleeding, dehydration, vomiting or diarrhea. Look at the dressing and drains, the fluid balance and the last hemoglobin.</li>
<li><strong>Pressure falls and the heart rate hardly moves</strong> (a rise of less than 15 beats per minute). The nerves that should speed the heart may be failing, as in Lewy body dementia or multiple system atrophy (Arnold &amp; Raj, 2017). A beta blocker can also hold the rate down.</li>
<li><strong>Check the medication list.</strong> Nitrates, diuretics, antihypertensives, tricyclic antidepressants and alpha blockers such as tamsulosin can all add to the fall (Arnold &amp; Raj, 2017). Speak to the prescriber before the next dose. Do not stop a medication on your own.</li>
<li><strong>Days in bed</strong> and a simple infection, such as a urinary tract infection, can be enough in an older client.</li>
</ul>
<p>Then write the plan that the next nurse will follow: who helps, when to try again, what to measure at each stage, and which numbers mean stop.</p>''') + '''
<h2 id="{ID}-ready">Is the client ready to stand?</h2>
<p>The Bedside Mobility Assessment Tool is a short check that nurses can do in about 2 minutes: sit, stretch, stand, step. Do it on admission, at least once each shift, and whenever the client changes (Boynton et al., 2020). Follow the form used in your agency.</p>
{{tab:ready}}
{{fig:dangle}}
''' + box("judge", "The client wants to go, but the signs say no", '''<p>Mr. Tran, 70, had bowel surgery yesterday. He wants to walk to the bathroom "like the surgeon said." Sitting on the side of the bed, he says he feels fine, but he is pale and sweating, and he keeps putting a hand down to stop himself from tipping. What do you trust?</p>
<p>Trust what you see. He has failed the first task, sitting without support, and he shows two reasons to stop. Lay him down, stay with him, check his vital signs and his incision for bleeding, and call the RN. Then offer the urinal or a bedpan, and tell him the plan for trying again.</p>''') + box("life", "Adapting to the client", '''<ul>
<li><strong>Children:</strong> a child's feet may not reach the floor. Use a footstool, or seat the child on a low, stable surface with an adult beside them.</li>
<li><strong>Older adults:</strong> many take medications that lower blood pressure. Allow several minutes at each stage.</li>
<li><strong>Pregnancy and after birth:</strong> blood loss and a spinal or epidural anesthetic can make the first time up risky. Check leg strength and bleeding first.</li>
<li><strong>Stroke:</strong> if the stroke is new, ask the stroke team when to start (see "Why get up early?"). Sit on the weaker side, and support the arm. Balance may be poor even when strength looks good.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report any reason to stop, how far the client got, and how long recovery took.</p>
''' + sbar("\"This is Amina, RPN, about Mr. Tran in bed 4. He became pale and sweaty when he sat on the side of the bed.\"",
 "\"He is 1 day after bowel surgery, and this was his first time up.\"",
 "\"Lying, his blood pressure was 124 over 76 and his heart rate 84. Sitting, it was 96 over 58 with a heart rate of 112. He is back in bed, and now it is 118 over 72. His dressing is dry. He may be short of fluid or bleeding.\"",
 "\"Could you come and assess him? I will keep him in bed and repeat his vital signs in 15 minutes.\"") + '''
<h2 id="{ID}-doc">Documentation</h2>
''' + doc("2026-03-28 0930. Dangled at bedside x 2 staff, first time since surgery. Supine BP 124/76, HR 84, SpO₂ 96% on room air. Sitting 1 min: pale, diaphoretic, \"light-headed\", BP 96/58, HR 112, SpO₂ 95% on room air. Returned to supine at once. 0940: BP 118/72, HR 88, colour normal, denies dizziness. Abdominal dressing dry and intact. RN P. Chen notified 0935 and assessed. Bed rest until reviewed. Call bell in reach. ——— A. Student, PN student")

TRANSFER = skill_open(
 '<p>A transfer moves the client from the bed to a chair, commode or wheelchair while the client bears weight. The transfer belt, also called a gait belt (<a href="#fig-belt">{{ref:belt}}</a>), gives you a secure place to hold. It is for steadying and guiding. It is not a handle for lifting.</p>{{fig:stand_belt}}',
 "Who does this", '<p>This is not a controlled act and needs no order, but the transfer method must be in the care plan (see <a href="#fig-scoot">{{ref:scoot}}</a> for a different method, the scoot transfer). RNs, RPNs, students and trained care staff do it. If the client cannot bear weight, cannot follow directions, or is unpredictable, this is not the right method: use a lift (Public Services Health and Safety Association [PSHSA], 2008).</p>',
 ["Transfer belt, clean, with a working buckle", "Wheelchair or sturdy chair with arms", "Shoes or non-slip footwear", "Walker, if the client uses one", "A second person, if the care plan says so or if you are unsure"]) + '''
<h2 id="{ID}-check">The check just before you stand the client</h2>
<p>Ask the client to do these things. One "no" means that you use a mechanical lift (Vancouver Island Health Authority [VIHA], 2008). If the client is upset or resists, do not start any move yet: see the note under Table 3.17.</p>
<ul>
<li><strong>Strength:</strong> sitting, hold up each foot with the knee straight for 5 seconds.</li>
<li><strong>Balance:</strong> sit upright on the side of the bed without help.</li>
<li><strong>Thinking:</strong> understand and follow directions, calmly, as they usually do.</li>
</ul>
<p>Manitoba's 2026 screen adds one more. With the belt on, the client puts both hands on the bed, leans forward, and raises their buttocks off it. If this takes more than a little help, sit them back down and do not go on (Provincial Workplace Safety and Health Working Group [PWSHWG], 2026g).</p>
<h2 id="{ID}-belt">When not to use a belt</h2>
<p>The belt presses on the abdomen and lower ribs. One Canadian health authority advises against it for the clients below, unless a physiotherapist or occupational therapist recommends it (Winnipeg Regional Health Authority [WRHA], 2009):</p>
<ul>
<li>a spine, rib or pelvic fracture, also with a brace, a collar or a halo, or severe osteoporosis</li>
<li>a recent incision or an open wound on the chest, abdomen or back, or a negative-pressure dressing</li>
<li>a skin graft or flap where the belt would sit, or an injury to an internal organ</li>
<li>a feeding tube in the abdomen, a colostomy, a chest tube, or peritoneal dialysis</li>
<li>serious breathing problems</li>
<li>advanced pregnancy.</li>
</ul>
<p>This is the <strong>do-not-use list</strong> that other sections point to. Others place the belt higher for some of these clients (Wintersgill, 2019), so check your agency's policy. For a larger client, the belt must fit. The same authority leaves belts for clients of 113 kg (250 lb) or more to physiotherapy (WRHA, 2009).</p>
<p><strong>No belt: then what?</strong> Do not stand the client without a plan. Ask the physiotherapist or occupational therapist for a safe method. If nobody is available, use a method that gives more help (WRHA, 2009), such as a total lift. A sit-to-stand lift presses on the same area (Section 3.8). For a client who passes the check above, Manitoba teaches a hold without a belt: one open hand along the low back and pelvis, and the other at the front of the shoulder (PWSHWG, 2026a). Use it only if you have been trained in it.</p>
{{tab:chair}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 3.14 Bed to chair with a transfer belt, one person assisting (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Place the chair at about 45° to the bed, on the client's <strong>stronger</strong> side. Lock both brakes. Swing the footrests out of the way.", "The stronger leg leads. A chair that rolls, or a footrest that catches a foot, causes falls.", "PWSHWG (2026a); Hamilton Health Sciences (2018); Doyle &amp; McCutcheon (2015)"),
 (False, "Lower the bed so that the client's feet will rest flat on the floor. Dangle the client (Section 3.5), and put on their shoes.", "The chair is ready, so you can stay with the client. Bare feet and socks slip.", "VIHA (2008); PWSHWG (2026a)"),
 (False, "Check the do-not-use list above. Then buckle the belt over clothing, snugly around the waist. You should just be able to slide your fingers under it (<a href=\"#fig-belt_apply\">{{ref:belt_apply}}</a>).", "A loose belt rides up under the arms and ribs.", "Doyle &amp; McCutcheon (2015); Wintersgill (2019)"),
 (True, "With the belt on, do the check above. If the answer to any part is \"no\", stop.", "Most injuries happen when a transfer suddenly becomes a lift.", "VIHA (2008); PWSHWG (2026a, 2026g); Canadian Centre for Occupational Health and Safety (CCOHS) (2025b)"),
 (False, "Have the client move to the edge of the bed, lean forward, and place their feet under their knees with one foot slightly back.", "This is how everyone stands up. The weight comes over the feet.", "VIHA (2008)"),
 (False, "Stand close in front, feet apart, knees bent (<a href=\"#fig-pivot\">{{ref:pivot}}</a>), with your knees outside the client's. Reach around the outside of the client's arms, and hold the belt with both hands, wrists straight (<a href=\"#fig-stand_belt\">{{ref:stand_belt}}</a>). Hold the loops from the outside. Do not put your hand through them.", "You are balanced, and you can steady a knee that buckles. A hand that is caught in a loop is injured if the client falls.", "VIHA (2008); PWSHWG (2026a)"),
 (True, "Ask the client to push up from the bed, or to rest their hands on your hips. Never let them hold you around the neck, and never lift them under the arms.", "A client who pulls on your neck can injure your spine. Lifting under the arms has a high risk of injury for both of you.", "VIHA (2008); PWSHWG (2016); NHS Fife (n.d.)"),
 (False, "Rock gently together and count, \"One, two, three, stand.\" Shift your weight to your back foot as the client stands.", "Momentum and the client's legs do the work.", "VIHA (2008)"),
 (True, "Pause. Ask about dizziness. If the knees buckle or the client feels faint, guide them back down to the bed.", "The bed is right behind the client. This is the safest moment to stop.", "VIHA (2008); PWSHWG (2026a); Health PEI (2026b)"),
 (False, "Take small steps together to turn, until the client feels the chair against the back of both legs. Move your feet. Do not twist.", "The client knows where the seat is. Planted feet twist your back and the client's knees.", "Doyle &amp; McCutcheon (2015); VIHA (2008)"),
 (False, "Ask the client to reach back for the arms of the chair, and to sit down slowly. Bend your hips and knees as they go.", "A controlled sit protects the spine and hips.", "PWSHWG (2026a); VIHA (2008)"),
 (False, "Move the hips to the back of the seat. Take the belt off or loosen it. Replace the footrests, and complete the after-care routine.", "Good posture prevents sliding and pressure.", "Standard nursing practice"),
]) + '''
{{fig:belt}}
{{fig:belt_apply}}
{{fig:pivot}}
{{fig:scoot}}
''' + box("safety", "One person or two?", '''<p>One person may assist only if the client is cooperative and predictable, can bear weight on both legs, and can take small steps. If not, use two people or a mechanical lift (Doyle &amp; McCutcheon, 2015). With two people, the client must still sit without support, bear weight reliably, and stand with only a little help from each of you (PWSHWG, 2026a). Two people do not double the weight that can be lifted safely. If either of you finds that you are <em>lifting</em>, sit the client down and change the plan.</p>''') + box("rn", "When the plan is wrong, fix the plan", '''<p>Any caregiver may give <em>more</em> help than the plan says, and must then ask for a new assessment. Giving <em>less</em> help needs a formal mobility assessment first (PSHSA, 2008). The RN who takes that call has more to do than change a word on the whiteboard:</p>
<ul>
<li><strong>Find the cause.</strong> Legs that held yesterday and buckle today may mean infection, bleeding, a stroke, a new medication or low blood sugar. Assess the client, not only the transfer.</li>
<li><strong>Correct every copy on the same shift:</strong> the care plan, the whiteboard and the handover. Refer to physiotherapy.</li>
<li><strong>If someone is hurt, ask why more than once.</strong> WorkSafeBC (2012) describes a resident whose knees buckled and a worker with a back injury. On an earlier shift, a colleague had seen that the resident could not lift one leg. Nobody changed the plan or told the next worker. The useful fix was the system, not a warning to the worker.</li>
</ul>''') + box("life", "Adapting to the client", '''<ul>
<li><strong>Children:</strong> adult belts are too wide. Physiotherapy can supply a smaller one. Carrying is only for a child whose weight is well under the limit.</li>
<li><strong>Older adults:</strong> check that the chair is high enough. A low, soft seat is hard to leave.</li>
<li><strong>One-sided weakness:</strong> never pull on the weak arm. Support it during the transfer, and again once the client is seated (Salbach et al., 2025). As the client stands, keep your knees on either side of the weak knee, ready to steady it. If the knee cannot hold, use a lift.</li>
<li><strong>Dementia:</strong> use one short direction at a time, show what you mean, and allow time. If the client resists, stop and try again later.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report a client who needed more help than planned, new weakness or dizziness, pain with standing, and any slip, even if no one was hurt.</p>
<h2 id="{ID}-doc">Documentation</h2>
''' + doc("2026-03-31 1200. Bed to wheelchair on L (stronger) side with transfer belt x 1 staff. Passed pre-transfer check: holds both legs up 5 s, sits unsupported, follows directions. Stood on first try, no dizziness, 3 small steps. Up in chair x 45 min for lunch, belt removed, footrests on, call bell in reach. Skin intact under belt. ——— A. Student, PN student")

LIFT = skill_open(
 '<p>A total lift (also called a full-body lift or hoist) carries the client\'s whole weight in a sling. It is the method for anyone who cannot bear weight, cannot follow directions, or has fallen. It may run on a floor base with wheels or on a track in the ceiling (<a href="#fig-ceiling">{{ref:ceiling}}</a>).</p>{{fig:sling}}',
 "Who does this", '<p>This is not a controlled act and needs no order. In Ontario hospitals and long-term care homes, only workers trained on the equipment may operate it (O. Reg. 67/93, s. 44). Students may operate a lift only after training, and with the supervision that the agency requires. The care plan names the type of lift, the sling size, the loops to use and the number of staff.</p>',
 ["Total lift, charged, with its emergency stop and lowering control", "The sling named in the care plan, approved for this lift", "The client's current weight", "Receiving chair or bed, ready, with its wheels locked", "At least two trained people. Plan for three for a client with bariatric needs (Health PEI, 2026c)"]) + '''
<h2 id="{ID}-risk">Why the checks matter</h2>
<p>Serious injuries from lifts are rare, but they include head injury, fractures and death. The risk rises when the sling is the wrong size or past its lifespan, when the client moves during the lift, when furniture is in the way, and when the manufacturer's instructions are not followed (Health Canada, 2023).</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 3.15 Moving a client with a total lift (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Do the CARE check (Table 3.2). Have at least two trained people in the room before you start. Never leave the client alone in the lift.", "One person runs the lift, and the other watches and steadies the client.", "Health PEI (2026c); Provincial Workplace Safety and Health Working Group [PWSHWG] (2026h); Public Services Health and Safety Association (PSHSA) (2008)"),
 (True, "Compare the client's weight with the limit printed on the lift <strong>and</strong> the limit on the sling label. The lower number is your limit.", "A strong lift with a weak sling is still unsafe.", "Health Canada (2023); Health PEI (2026c)"),
 (True, "Check the sling: right type and size, approved for this lift, label readable, no holes, fraying, loose stitching or discoloured areas. If anything is wrong, remove it from use and label it.", "A worn sling can tear under load. Slings and lifts of different makes may not fit together safely.", "Health Canada (2023); Health PEI (2026c)"),
 (False, "Check the lift: battery, up and down controls, wheels, and emergency controls.", "The law requires inspection right before use. You do not want to find a flat battery with a client in the air.", "O. Reg. 67/93, s. 44; PSHSA (2008)"),
 (False, "Clear the path, and place the receiving chair close by. Lock its wheels, and swing the footrests out of the way.", "The lift is for short distances on level floors.", "Health PEI (2026c); Health Canada (2023)"),
 (False, "Roll the client and place the sling. The centre follows the spine, and the lower edge sits at the tailbone. Bring the leg straps under the thighs and cross them (<a href=\"#fig-sling\">{{ref:sling}}</a>), unless the maker says otherwise.", "A sling that sits too high lets the hips slide through.", "Health PEI (2026c)"),
 (True, "Open the base of the floor lift to its widest (<a href=\"#fig-floorlift\">{{ref:floorlift}}</a>). Lower the bar with a hand on it, so that it cannot strike the client. Attach the loops named in the care plan: the two shoulder loops match, and the two leg loops match.", "A wide base does not tip. Uneven loops tilt the client. For sitting, the shoulder loops are usually shorter than the leg loops.", "Health Canada (2023); Health PEI (2026c); PWSHWG (2026h)"),
 (False, "Ask the client to keep their arms inside the sling, crossed on the chest.", "An arm outside the sling can be caught or can tip the client.", "Health Canada (2023)"),
 (True, "Move the urinary drainage bag, IV pole, oxygen tubing and drains so that they travel with the client, with slack. Keep the drainage bag below the bladder.", "A bag or tube that stays on the bed is pulled out as the client goes up.", "PWSHWG (2026h), for moving the equipment; standard nursing practice"),
 (True, "Raise the client just until the straps are tight. Stop. Check every loop, the position of the sling, and how the client feels.", "This is the last safe moment to find a loop that is not hooked.", "Health PEI (2026c); PWSHWG (2026h)"),
 (False, "Then raise only enough to clear the surface.", "The move does not need more height than that.", "Health PEI (2026c); PWSHWG (2026h)"),
 (False, "Leave the brakes of a floor lift off while raising and lowering, unless the manual says otherwise.", "The lift moves slightly to centre itself over the weight.", "Health PEI (2026c)"),
 (False, "Move slowly. Push the base of the lift, not the client. The second person faces the client and talks to them.", "Swinging is frightening and can tip the lift.", "Health PEI (2026c); Health Canada (2023)"),
 (False, "Lower the client with the hips at the back of the seat (<a href=\"#fig-seated\">{{ref:seated}}</a>). Keep a hand on the bar as you unhook the loops.", "A slumped client will slide out of the chair.", "Vancouver Island Health Authority [VIHA] (2012)"),
 (False, "Remove the sling, unless it is made to stay and the care plan says to leave it. Put the footrests back. Complete the after-care routine, and plug in the lift.", "Seams and folds press on the skin.", "National Pressure Injury Advisory Panel (NPIAP) et al. (2026); Health PEI (2026c)"),
]) + '''
{{fig:floorlift}}
{{tab:controls}}
{{fig:seated}}
{{fig:ceiling}}
''' + box("safety", "Brakes: which ones are on?", '''<p>This confuses many students. The <strong>receiving</strong> chair or bed has its brakes <strong>on</strong> (Health Canada, 2023). The <strong>floor lift</strong> usually has its brakes <strong>off</strong> while the client is going up or down (Health PEI, 2026c). Put them on when you park it. Some models differ, so read the manual for yours.</p>''') + box("teach", "What to tell the client", '''<p>Being lifted can feel undignified and frightening, and many people worry that they are "too heavy." Explain that the lift is for everyone's safety. Say what will happen before each movement: "You will feel the sling get tight around your legs. Then you will swing a little. I am right here." Cover the client's lap with a blanket.</p>''') + box("canada", "Equipment for every body size", '''<p>Weight bias can lower the quality of care for people who live with obesity (Wharton et al., 2020). Equipment is part of it. Nurses who counted the equipment for larger clients in one Atlantic Canadian hospital found more in 2021 than in 2018, and still not enough (Waugh et al., 2026). This changes what you do:</p>
<ul>
<li>Find the lift, sling, chair, commode and stretcher with the right limits <em>before</em> the first transfer, not while the client waits.</li>
<li>Use the weight in the chart. If you must weigh the client, ask permission first (Wharton et al., 2020), and do it in private.</li>
<li>Talk about the equipment, not the person: "We are getting the chair that fits," and not "He needs the big one."</li>
<li>If the unit does not have it, report that as a hazard. It is not a reason to keep the client in bed.</li>
</ul>''') + box("life", "Adapting to the client", '''<ul>
<li><strong>Children:</strong> use child-sized slings. Bring the parent into the child's view.</li>
<li><strong>Older adults:</strong> thin skin tears easily on sling edges. Check the backs of the thighs and arms.</li>
<li><strong>Amputation:</strong> a client without one or both legs can fall forward out of an ordinary sling. An occupational therapist or physiotherapist should choose the sling.</li>
<li><strong>Home care:</strong> carpet and narrow doors make a floor lift harder to push. Ask the employer about a ceiling or frame-mounted lift.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report a damaged sling or lift the same shift, and take it out of use. Report a client who slipped in the sling, became very distressed, or has a new red mark.</p>
<h2 id="{ID}-doc">Documentation</h2>
''' + doc("2026-04-04 1030. Bed to wheelchair with ceiling lift and size M full-body sling, yellow loops at shoulders and blue at legs, x 2 staff. Client weight 78 kg; lift and sling limits checked. Sling intact, label legible. Calm, arms crossed. Sling removed. Skin intact on backs of thighs. ——— A. Student, PN student")

SITSTAND = skill_open(
 '<p>A sit-to-stand lift helps a client who can bear some weight to rise to their feet. A belt-like sling goes around the trunk, the knees rest against a pad, and the client holds on and pushes up. It keeps the legs working, so it is also a form of exercise.</p>{{fig:sitstand}}',
 "Who does this", '<p>This is not a controlled act and needs no order, but the client must be assessed for it. The same training rules apply as for the total lift. Ontario guidance calls for two caregivers (Public Services Health and Safety Association [PSHSA], 2008). Some home care programs allow one trained worker for selected clients (Winnipeg Regional Health Authority [WRHA], 2026). Follow your agency\'s policy and the manual for the lift.</p>',
 ["Sit-to-stand lift, charged, with its own sling", "The client's current weight", "Shoes or non-slip footwear", "Receiving chair, commode or bed, ready, with its wheels locked", "Two trained people"]) + '''
<h2 id="{ID}-choose">Right client, right lift</h2>
''' + table("Table 3.17 Choosing between belt, sit-to-stand lift and total lift", ["Question", "Transfer belt", "Sit-to-stand lift", "Total lift"], [
 ["Can the client bear weight?", "Yes, on both legs, reliably", "Partly, on at least one leg", "No, or not reliably"],
 ["Can they sit on the side of the bed?", "Yes, alone", "Yes, alone or with a little help", "Not needed"],
 ["Can they follow directions and stay calm?", "Yes", "Yes", "Following directions is not needed. The client must be calm enough to stay still in the sling"],
 ["Can they hold on?", "Helpful", "Yes, with at least one hand", "Not needed"],
 ["Do they step?", "Yes, small steps", "Not needed", "Not needed"],
], "Based on PSHSA (2008), Doyle &amp; McCutcheon (2015) and Health PEI (2026c, 2026d). If you are between two columns, choose the one on the right.") + '''
<p><strong>If the client is pushing, hitting or trying to climb out, do not start a lift.</strong> A client who moves in the lift can fall (Health Canada, 2023). Stop, keep the client safe, look for the cause, and get help.</p>
<p><strong>One leg that may not carry weight:</strong> a client who is strong and steady on the other leg may stand and turn with a belt and a walker or crutches (Section 3.10), but only if a physiotherapist has assessed this and it is in the care plan. Place the chair on the side of the strong leg.</p>
<p>Do not use a sit-to-stand lift for a client with severe shoulder problems, a back injury or severe osteoporosis unless the therapist has approved it (Vancouver Island Health Authority [VIHA], 2009). The sling pulls upward under the arms and around the back. It also presses on the same area as a transfer belt. If the client is on the "do not use a belt" list in Section 3.6, ask the physiotherapist or RN before you use this lift.</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 3.18 Using a sit-to-stand lift (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Do the CARE check (Table 3.2). Ask the client to sit up, squeeze your hand, and press each foot down. If they cannot, use the total lift.", "Ability can change within a day. The lift depends on the client holding on and bearing weight.", "PSHSA (2008); Provincial Workplace Safety and Health Working Group [PWSHWG] (2026i); Health PEI (2026d)"),
 (True, "Check the client's weight against the limits on both the lift and the sling. Check the sling, buckle and label for damage.", "The same failures that happen with a total lift can happen here.", "Health PEI (2026d); Health Canada (2023)"),
 (False, "Put on the client's shoes. Clear the path, and lock the wheels of the receiving seat. Give every tube and the drainage bag enough slack to move with the client.", "The client's feet must not slide on the platform. A tube that catches is pulled out.", "Health Canada (2023); WRHA (2026); standard nursing practice"),
 (False, "Place the sling around the client's lower back and waist, and fasten the buckle snugly. Keep both arms <strong>outside</strong> the sling.", "This is the opposite of the total lift. An arm trapped inside cannot hold the handle, and the sling will slide up.", "Health PEI (2026d)"),
 (False, "Open the base. Bring the lift close, until the client's feet are flat on the platform and the knee pad sits just below the kneecaps.", "The pad keeps the knees from buckling forward. Pressure on the kneecap hurts.", "Health PEI (2026d)"),
 (False, "Attach the loops evenly on both sides. Have the client hold the handles with one or both hands.", "An even pull keeps the client upright.", "Health PEI (2026d)"),
 (True, "Say, \"Lean back a little, and push up with your legs.\" Raise slowly. As soon as the straps are tight, stop and check the loops and the sling.", "Pushing uses the client's own muscles. The pause finds a loose loop in time.", "WRHA (2026); Health PEI (2026d)"),
 (False, "Leave the lift's brakes off while raising and lowering, if the manual says so.", "The lift settles into balance. Models differ.", "Health PEI (2026d)"),
 (True, "Raise only as high as needed, and watch the client's face and grip (<a href=\"#fig-sitstand\">{{ref:sitstand}}</a>). If they let go, slump, or feel faint or pain, lower them at once. Never leave them alone in the lift.", "The client must stay balanced and upright. One who hangs in the sling by the armpits can be injured or can slip out.", "PWSHWG (2026i); Health PEI (2026d)"),
 (False, "Roll the short distance, centre the client over the seat, and lower slowly.", "This lift is not for moving people down the hall.", "Health PEI (2026d)"),
 (False, "Unhook the loops, remove the sling, and move the lift away. Complete the after-care routine.", "Leaves the client safe.", "Health PEI (2026d)"),
]) + '''
''' + box("judge", "Good in the morning, weak by evening", '''<p>Mrs. Okafor, 84, uses the sit-to-stand lift well at 0800. At 2000 she is tired, her left hand keeps slipping off the handle, and she bends at the knees. The care plan says "sit-to-stand". What do you do?</p>
<p>Use the total lift. You may always move up to a safer method (PSHSA, 2008). Then tell the nurse in charge, and ask for the plan to say what she needs <em>in the evening</em>. Many clients need two entries: one for their best time of day and one for their worst.</p>''') + box("life", "Adapting to the client", '''<ul>
<li><strong>Adolescents and small adults:</strong> check the lowest height and weight that the lift is made for, as well as the highest.</li>
<li><strong>Older adults:</strong> sore shoulders are common. Ask about pain before you raise.</li>
<li><strong>Dementia:</strong> the client has to understand "hold on and push". If that changes from day to day, plan for the total lift.</li>
<li><strong>After a stroke:</strong> one strong hand may be enough. Support the weak arm so that it does not hang.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report a client who cannot hold on, bends at the knees, has shoulder or back pain, or slides in the sling. Each one means a new assessment.</p>
<h2 id="{ID}-doc">Documentation</h2>
''' + doc("2026-04-06 2010. Care plan: sit-to-stand lift. Before transfer, unable to keep L hand on handle and L knee bending when asked to press down; states \"I'm worn out.\" Changed to total lift, size M full-body sling, x 2 staff, chair to bed. Tolerated well, no pain. Charge nurse R. Malik informed; request for reassessment of evening transfers added to care plan. ——— A. Student, PN student")
