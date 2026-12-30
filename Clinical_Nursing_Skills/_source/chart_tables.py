"""Tables that replaced the charts, flow charts and timelines once drawn for this book (December 21, 2026).

Andrew: "I do not want ANY images to be made by you. Tables are ok." A chapter places one with {{tab:slug}}, and build.py fills it in.
Layout of TEXT: "## chapter slug Table N.M" / "= title" / "^ head | head" / "row | cell" / "* note under the table".
"""
import re
from lib import table

TEXT = r"""
## 01 teachback Table 1.8
= Teach-back: check your explanation, not the client's memory
^ Step | What to do
1. Explain | Give one to three points in plain language
2. Ask | "Tell me in your own words what I am going to do."
3. Listen: clear and complete | Go on to the next point, or begin
3. Listen: not clear yet | Explain again in a different way, then ask again. The explanation needs work, not the client
## 01 scope_decision Table 1.11
= Can I do this activity for this client, here and now? One "no" means stop and consult
^ Question | Ask yourself
1. Authority | Is it a controlled act? If so, do I have an order or directive, was it delegated to me, or may I initiate it in this setting? If not, does an exception in the law apply, such as an emergency?
2. Context | Does my employer's policy allow it here? Are the equipment, the time and the help I may need available?
3. Competence | Do I have the knowledge, skill and judgment, including for what could go wrong?
4. Client | Does the client's condition call for it now, and have I obtained informed consent?
Yes to all four | Go ahead. Monitor the client, manage the outcome and document
Any "no" | <strong>Stop.</strong> Do not do it yet. Consult the RN, the prescriber, the charge nurse or your instructor. Get the order, the help or the learning you need, or have care transferred
## 02 moments Table 2.2
= The 4 Moments for Hand Hygiene
^ Moment | Clean your hands | Who it protects
1. Before | you touch the client or anything around them | The client
2. Before | an aseptic procedure, and before you put on gloves | The client
3. After | a body fluid exposure risk, and after you take off gloves | You and everyone else
4. After | you touch the client or anything around them | You and everyone else
* The client's environment is the bed, rails, table, call bell, pump, curtain and belongings.
## 02 missed Table 2.5
= Areas most often missed in hand hygiene
^ Area | How to reach it
Fingertips and nails | Rub them in the palm of the other hand
Between the fingers | Lace the fingers and rub back and forth
The thumbs, from base to tip | Close the other hand around each thumb and turn
The backs of the hands | Rub each one with the other palm
* Give these areas extra attention, on both hands, every time.
## 02 pcra Table 2.8
= Point-of-care risk assessment: your answers, not the diagnosis, decide what you wear
^ Question | If yes
Will my hands touch blood, body fluids, secretions, excretions, mucous membranes, broken skin or soiled items? | Gloves
Could my eyes, nose or mouth be splashed or sprayed, or is a coughing client within 2 metres? | Mask and eye protection
Could my skin or clothing be splashed or soiled? | Gown
Is there a known infection, or a symptom that could mean one (new cough, fever, diarrhea, rash, draining wound)? | Additional precautions (Section 2.7)
All four "no" | Clean hands only
* Ask again before every contact, and whenever something changes. Ask too about recent travel, contact with someone who is sick, and any outbreak.
## 02 precautions Table 2.15
= Contact, droplet and airborne precautions compared
^ Type | How it spreads | What you wear | The room
Contact | By touch: the client, or surfaces and equipment | Gloves. Gown if skin or clothing will touch the client or room | Single room and toilet if possible. The door may be open
Droplet | In coughs and sneezes, over a short distance | Mask and eye protection within 2 metres | Single room, or 2 metres and a drawn curtain. The door may be open
Airborne | Stays in the air, and can be breathed in at a distance | Fit-tested N95 with a seal check, before you go in | Airborne infection isolation room. Door and windows closed
* Always added to routine practices. Many infections need two or three kinds at once.
## 02 needlestick Table 2.20
= After a needlestick or splash: the clock starts now
^ When | What happens
Now | Encourage bleeding, then wash with soap and water. Flush eyes and mouth with water
Within minutes | Make the client and the sharp safe. Report. Go for assessment right away
As soon as possible | HIV medicine, if needed: best within 1 to 2 hours, never started after 72 hours
Within 48 hours | Hepatitis B immune globulin, if needed (at the latest, 7 days). Vaccine if not immune
Weeks to months | Follow-up blood tests for HIV, hepatitis B and C. Support. Review of the cause
* The first two rows are yours to do. The rest depends on how quickly you report.
## 03 tilt30 Table 3.6
= Where the weight goes: flat, tilted and on the side
^ Position | What takes the weight
Flat on the back | The tailbone (sacrum)
Tilted about 30 degrees | The buttock, held by a pillow or wedge. It is off the tailbone, and off the hip bone
Flat on the side | One hip bone (trochanter)
## 03 ready Table 3.12
= Is the client ready to stand and walk? Four tasks, in order
^ Task | Ask the client to | If not, stop here and use
1. Sit | Sit on the side of the bed without support for up to 1 minute, and reach across to shake your hand | Total lift
2. Stretch | Straighten one knee and move the foot up and down 3 times, on each side that will bear weight | Total lift
3. Stand | Stand up and stay balanced for up to 1 minute | Sit-to-stand lift, or another standing aid
4. Step | March on the spot, then step forward and back with each foot | Standing aid, or hands-on help with a belt
All four done | Walk, with the aid the care plan names | 
* Simplified from the Bedside Mobility Assessment Tool 2.0 (Boynton et al., 2020). In doubt? Use the safer choice.
## 03 chair Table 3.13
= Setting up the wheelchair
^ Check | How it should be
Side | The client moves toward the <strong>stronger</strong> side
Bed | As low as lets the feet rest flat. Brakes on
Feet | Both flat, with shoes on
Chair | About 45 degrees to the bed, both brakes on
Footrests and armrest | Footrests out of the way. Take off the near armrest if that helps
Belt and path | Belt snug, path clear
## 03 controls Table 3.16
= The parts of a floor lift: know them before anyone is in the sling
^ Part | What it does
Hanger bar | The sling loops hook here
Boom | Goes up and down
Hand control | Moves the boom up and down
Base legs | Open wide before you lift, with a lever or pedal
Control box | Shows the battery level
Emergency stop | Usually the red button
Emergency lowering control | Find it before you need it
* Models differ. Find the emergency stop and the lowering control on yours, and try both, before you lift anyone.
## 03 fit Table 3.22
= Fitting crutches and a cane, with the client standing tall in their usual shoes
^ Point | Underarm crutches | Cane
Top | 2 to 3 finger widths (about 5 cm) below the armpit | Not applicable
Handgrip | At the wrist crease | At the wrist crease
Elbow | Slightly bent, 15 to 30 degrees | Slightly bent, 15 to 30 degrees
Where it goes | Tips 5 cm out from the shoes and 15 cm ahead | In the hand opposite the weak leg
* Weight goes through the hands, never through the armpits.
## 04 bath_order Table 4.3
= Bed bath: wash from clean to less clean
^ Order | Area
1 | Eyes (water only), face, ears and neck
2 | Arms, underarms and hands
3 | Chest, and under the breasts
4 | Abdomen, and any skin folds
5 | Legs and feet, and between the toes
6 | Back, with the client on their side
7, last | Genital area, then buttocks and anal area
* Change to fresh water, cloth and towel before step 7, and any time the water is cool, soapy or soiled.
## 04 peri_direction Table 4.6
= Perineal care: one stroke, one clean section of cloth
^ Point | What to do
Direction | Front (urethra, cleanest), then the middle (skin and skin folds), then back (anal area, last). Never wipe back toward the urethra
Cloth | Fold it to make 4 clean sections. Use a section that has not touched the skin for each stroke. When all are used, take a new cloth
Water | Never put a used cloth back in the clean water
Foreskin | If it moves back easily, draw it back, wash, rinse and dry, then <strong>always</strong> slide it forward again. Never force it. Do not retract a young child's foreskin
## 04 braden Table 4.20
= Braden Scale: the lower the score, the higher the risk
^ Total | Risk
19 to 23 | Usually low
15 to 18 | At risk
13 to 14 | Moderate
10 to 12 | High
6 to 9 | Very high
* Add the six parts: sensory perception, moisture, activity, mobility and nutrition (1 to 4 each), and friction and shear (1 to 3). Then act on each low part, whatever the total: low mobility means turn, high moisture means protect the skin, poor nutrition means refer.
## 05 temp_route Table 5.3
= Which temperature route for this adult?
^ Question | Yes | No
1. Does the client have a tube in the mouth, a face mask, or mouth surgery or injury? | Go to question 3 | Go to question 2
2. Is the client awake, able to follow directions, and able to keep the lips closed around a probe? | <strong>Oral.</strong> Hot or cold drink, gum or smoking? Wait, or change route | Go to question 3
3. Is one ear clear: no infection, drainage, surgery or heavy wax? | <strong>Tympanic</strong> | <strong>Axillary</strong>, on dry, bare skin, high in the armpit
4. Does the reading not fit how the client looks, or does treatment depend on an exact temperature? | Repeat it with another route, then ask about a core method | Record the reading and the route
* A rectal temperature is the closest at the bedside. It is a controlled act: you need an order or the authority to initiate it.
## 05 deficit Table 5.9
= Why a pulse deficit happens: the same heartbeats, counted in two places for the same 60 seconds
^ Where | What is counted | Example
Apex, by stethoscope | Every beat, including those that come too early | 104 a minute
Wrist, by touch | Only the beats that push out enough blood to make a wave | 88 a minute
Pulse deficit | Apical rate − radial rate | 104 − 88 = 16 a minute
* A beat that comes too early reaches the wrist as no wave, because the heart had not refilled.
## 05 breaths Table 5.12
= Breathing patterns: one rise and one fall of the chest make one breath
^ Pattern | What you see in an adult
Normal (eupnea) | Even and quiet, 12 to 20 a minute
Fast (tachypnea) | More than 20 a minute
Slow (bradypnea) | Fewer than 12 a minute
Cheyne–Stokes | Grows, fades, then stops, in cycles
Kussmaul | Deep and regular, and often fast, as in diabetic ketoacidosis
Biot | Groups of deep breaths with sudden stops, as in injury to the brainstem
No breathing (apnea) | Call for help at once
## 05 two_step Table 5.15
= The two-step method, with example numbers
^ Step | What you do | Example
1. Feel | Pump until the pulse is gone | Gone at 146
 | Add 30 to find the peak. Let the cuff down, and wait at least 1 minute | Peak 176
2. Listen | Pump to the peak, and let down 2 mmHg for each beat | From 176
 | First tapping sound: systolic | 148
 | Silence in the middle: the auscultatory gap | From 130 to 110
 | Last sound: diastolic | 84
* Without step 1, a nurse who pumped only to 125 would start in the gap. The first sound would come at 110, and the nurse would report 110 instead of 148.
## 05 ortho Table 5.18
= Orthostatic vital signs: when to measure, with the cuff on the same arm
^ When | What to do
Lying flat for 5 minutes | Measure blood pressure and pulse
Stand up, then after 1 minute | Measure blood pressure and pulse
After 3 minutes standing | Measure blood pressure and pulse
Within 3 minutes, systolic falls 20 mmHg or more, or diastolic falls 10 mmHg or more | This is orthostatic hypotension
Faint, grey, confused or unsteady at any time | Sit or lay the client down now. The test is over, and it counts as a finding
## 05 spo2_gap Table 5.21
= Occult (hidden) hypoxemia: the screen can look acceptable while the blood does not
^ What to do | Details
Know the gap | Example: the oximeter reads 94%, and an arterial blood gas from the same client in the same minute reads 88%. It happens more often in clients with dark skin
1. Look | Breathing hard, confused, restless? Believe the client
2. Check the signal | Warm, still finger. Does the pulse match your count?
3. Try again | Another finger or site. Compare with earlier readings
4. Still in doubt? | Act as if oxygen is low. Ask about a blood gas
## 05 height Table 5.23
= Measuring height, and finding the waist
^ Measure | How
Height: feet | Shoes off, feet together, heels on the floor
Height: body | Head, upper back, buttocks and heels touch the rod
Height: head | Looking straight ahead, ears and eyes level
Height: reading | Headpiece level, pressing the hair flat. The client breathes in and holds while you read
Waist | Halfway between the lowest rib and the top of the hip bone, at the end of a normal breath out
## 05 ews_ladder Table 5.26
= The higher the NEWS2 score, the faster the response
^ Score | How often to monitor | Who responds
0 | Vital signs at least every 12 hours | Routine monitoring
1 to 4 | At least every 4 to 6 hours | The nurse responsible for the client assesses, and decides how often to check. An RPN consults the RN if the score is new or rising, or if the client is not stable
3 in one sign | At least every hour | Urgent review by the medical team
5 or 6 | At least every hour | <strong>Urgent:</strong> review by a clinician skilled in acute illness
7 or more | Continuous monitoring | <strong>Emergency:</strong> critical care or rapid response team, now
* Your agency's own plan may use other names and times. Worried about the client? Go up a level at any score. A low score never rules out a sick client.
## 06 head_to_toe Table 6.7
= Head to toe: one order, every time, so that a missed step is easy to notice
^ Order | Area | What to check
1 | First look | Breathing, colour, distress, safety
2 | Brain and mood | Alertness, orientation, speech, pain
3 | Head and neck | Eyes, mouth, neck veins
4 | Chest | Breathing, lungs, heart
5 | Abdomen | Look, listen, feel; last stool; urine
6 | Arms and hands | Strength, pulses, capillary refill
7 | Legs and feet | Colour, warmth, pulses, swelling
8 | Back and skin | Lungs at the back, sacrum, heels
9 | Lines, tubes, devices | Site, flow, date, security
10 | Room | Bed low, call bell, path clear
## 06 gcs Table 6.15
= Glasgow Coma Scale (GCS): chart each part, and then the total
^ Score | Eyes (E) | Verbal (V) | Motor (M), best arm
6 | – | – | Obeys commands
5 | – | Orientated | Localizes
4 | Open on their own | Confused | Normal flexion
3 | Open to sound | Words only | Abnormal flexion
2 | Open to pressure | Sounds only | Extension
1 | Do not open | No sound | No movement
* Example: E3 V4 M6 = 13 out of 15. The lowest total is 3 and the highest is 15. Cannot be tested? Write NT and the reason (swollen eyes, breathing tube, paralysis). Never write 1, and do not add up a total.
## 06 motor Table 6.17
= Telling the motor responses to pressure apart
^ Score | Response | What the arm does
5 | Localizes | The hand comes up above the clavicle, to the place where you press
4 | Normal flexion | The arm bends quickly, and the elbow moves away from the body
3 | Abnormal flexion | The arm bends slowly across the chest, with the thumb tucked in. The leg straightens
2 | Extension | The elbow straightens, and the arm turns inward beside the body
* The difference between 4 and 3 is hard to see, so check it with a colleague. Scores 3 and 2 are signs of serious brain injury. Report either one at once.
## 06 cam Table 6.25
= How the Confusion Assessment Method (CAM) puts four features together
^ Feature | What you notice | Needed for a positive screen
1. Sudden or changing | Started over hours or days, or comes and goes | Yes
2. Poor attention | Loses track, cannot do a focus task | Yes
3. Muddled thinking | Rambling, not logical | Either 3 or 4
4. Changed alertness | Drowsy, or very restless | Either 3 or 4
* In our own words, from Inouye et al. (1990). Positive? Tell the physician or nurse practitioner now. A positive screen is not a diagnosis. A quiet, sleepy client can have delirium too.
## 06 swallow Table 6.27
= Before anything goes in the mouth after a stroke: no food, fluid or pills until the screen is passed
^ What you find | What you do
Not awake, not upright, or cannot follow the screen | Wait. Stay nothing by mouth. Try again later
Awake, sitting upright and able to follow the screen | Trained staff use the agency's validated screening tool
Passes the screen | Tell the provider. Diet as ordered. Watch the first meal, and screen again if the client changes
Any sign of trouble | Stop. Stay nothing by mouth. Tell the provider. Refer to speech-language pathology. Ask about other routes for pills
## 07 which_scale Table 7.2
= Which pain scale? Start with the client's own report
^ Can the client tell you about their pain? | Scale | Who it suits
Yes: self-report | Numbers, 0 to 10 | Most adults and older children
Yes: self-report | Words: none, mild, moderate, severe | When numbers are hard
Yes: self-report | Faces scale | From about 4 or 5 years of age
No: observe behaviour | FLACC | Children 2 months to 7 years
No: observe behaviour | PAINAD | Adults with advanced dementia
No: observe behaviour | The tool your unit uses | For example, the Critical-Care Pain Observation Tool (CPOT) for a critically ill adult
* If the client cannot report: look for a cause, ask family what is usual, treat, and watch. Never use pulse, blood pressure or breathing rate alone to decide whether pain is real.
## 07 numeric_line Table 7.5
= Ask for a number at rest, and again with movement: an example
^ When | Score, 0 to 10 | What it tells you
At rest | 2 | The pain looks controlled
Coughing | 7 | It is above the client's goal
The client's goal | 4 or less | At 4 or less, this client can cough and walk
* 0 is no pain at all, and 10 is the worst pain you can imagine.
## 07 heat Table 7.8
= Heat: cover it, time it, look under it
^ Time | What to do
Before | Check that the skin is intact. Put a dry cover or towel between the pack and the skin, every time
0 minutes | Pack on, on top of the client. Never lie on it. Never pin it in place
By 5 minutes | First look at the skin
20 minutes | Pack off. Look again
40 minutes | Still red? Report it, and keep checking the skin
* Heat feels painful just above 43 °C, and burns start at 44 °C in the deep layer of the outer skin. A burn depends on how hot the skin gets and for how long. A client who cannot feel or report heat gets no warning.
## 07 cold Table 7.12
= Cold: short time on, longer time off
^ Point | Details
Preferred pattern | 20 minutes on at most, 2 hours off, so that the skin can warm up
Shortest rest | At least twice as long as the treatment: 20 minutes on, 40 minutes off
Adjust the time | Hand or finger, about 5 minutes. Little fat or a nerve close to the skin (ankle, elbow, side of the knee), 10 to 15 minutes. Thick muscle, up to 20 minutes
Every time | A dry cloth between the pack and the skin. No tight elastic wrap over the pack
Take it off now | Skin very pale, grey, blue-black, hard, waxy or blistered. Raised, itchy welts. Shivering or goose bumps. New burning pain or lasting numbness
## 07 sedation Table 7.15
= Sedation: act before breathing fails
^ What you find | What it looks like | What you do
Awake | Alert, or sleeping normally and easy to wake | Safe to continue. Keep monitoring
A little sleepy | Wakes easily and stays awake to talk | Usually safe. Recheck soon
Too sleepy | Keeps drifting off while you talk | <strong>Stop:</strong> no more opioid. Stay, rouse, count breaths, call
Hard to wake | Little or no response to voice and touch | <strong>Emergency:</strong> stop the opioid, open the airway, call the team
* Sleepiness usually comes before slow breathing, so a normal rate does not prove safety. Use the sedation scale and the limits in your agency's policy.
## 07 oxygen_hides Table 7.17
= Why a good SpO₂ on oxygen can fool you, after breathing becomes too shallow
^ Breathing | Carbon dioxide | SpO₂ | Warning?
On room air | Rises | Falls | Yes: the oximeter warns you
On extra oxygen | Rises | Looks normal | No
* A pulse oximeter measures oxygen, not breathing. Count the breaths and check sedation. Capnography measures exhaled carbon dioxide, so it can warn you earlier.
## 07 pca_loop Table 7.18
= The built-in brake of PCA: a sleepy client stops pressing
^ Who presses | What happens
Only the client | The client feels pain and presses. The pump gives one small dose, and during the lockout extra presses give nothing. If it is too much, the client gets sleepy and does not press. The drug level falls, and the client wakes up
Someone else, while the client sleeps | The safety step is gone. Doses keep coming, sedation deepens, and breathing can stop
* Only the client presses. Not family, not friends, not staff.
## 08 feeding_position Table 8.3
= Sit up to eat, and sit down to help
^ Point | Position
Hips and back | Upright, as close to 90° as is safe. Hips and knees bent, back supported
Head | In the middle, tipped slightly forward
Feet | Flat on the floor or a footrest
Helper | Sitting, at the same eye level, so that the client does not have to look up
Spoon | Comes from below the mouth
After eating | Stay upright for at least 30 minutes
## 08 meal_stop Table 8.7
= Check before, watch during, and stop at the first warning sign
^ Before | During | Stop
Awake and alert | One small mouthful | Coughing or choking
Upright, head forward | Wait for the swallow | Wet, gurgling voice
Mouth clean and moist. Dentures in, if worn | Mouth clear before the next mouthful | Short of breath, or a drop in oxygen level
Right texture and right thickness | No talking with food in the mouth | Change of colour
Suction working, if the plan calls for it | Their pace, not yours | Food held in the cheeks
 | Voice still clear? | Too sleepy to eat
* When you stop, stay with the client and call for help.
## 08 io_balance Table 8.10
= Intake and output for one 8-hour shift: a worked example
^ Intake | mL | Output | mL
Tea | 180 | Urine, 325 + 250 + 275 | 850
Juice | 120 | Emesis | 120
Ice chips, 200 mL cup | 100 | Wound drain | 45
Gelatin | 120 | | 
Water with pills | 60 | | 
IV fluid, 75 mL/h for 8 h | 600 | | 
IV antibiotic | 100 | | 
<strong>Total intake</strong> | <strong>1280</strong> | <strong>Total output</strong> | <strong>1015</strong>
* Balance = intake − output = 1280 − 1015 = +265 mL. The 200 mL cup of ice chips counts as 100 mL.
## 08 placement_path Table 8.13
= Is this tube safe to use?
^ Situation | What must be true | Then
New tube, placed blindly | An X-ray shows the whole tube, a qualified person has read it, and the result is in the record | Mark the tube at the nostril. Record the cm. Safe to use
Tube already confirmed by X-ray | Check every time before use, every 4 hours during a continuous feed, and after vomiting, retching, hard coughing or trouble breathing, after the client is repositioned or moved to another unit, and whenever the tape is loose: mark still at the nostril, same length; tube not coiled in the mouth; client breathing as usual; pH 5.5 or lower, if policy says so | All as expected: safe to use
Anything different, or any doubt | – | Do not use. Ask for an X-ray
* Never use air and a stethoscope, or bubbles in water, to check a tube.
## 08 tube_out Table 8.24
= The gastrostomy tube has come out: the age of the tract decides what happens next
^ When was it first inserted? | What it means | What to do
Any time | Time matters | Stop the feed. Cover the opening with a clean dressing. Find out when the tube was first inserted. Call for help now
Less than 4 weeks ago, or not known | <strong>Emergency.</strong> The stomach may not be sealed to the abdominal wall, so formula can leak inside | Put <strong>nothing</strong> in the opening. The physician replaces the tube
More than 4 weeks ago | <strong>Urgent.</strong> The opening starts to close very soon | A trained person replaces the tube, or holds the tract open, by order and policy. If nobody can do this, send to emergency
* Do not use the new tube until its position has been confirmed. Some services use a longer limit than 4 weeks, such as 12 weeks for children. Know yours.
## 09 bedpan_place Table 9.3
= Which end of the pan goes under the buttocks?
^ Pan | Under the buttocks | Toward the feet
Regular bedpan | The wide, rounded shelf | The narrow, open end
Fracture (slipper) pan | The thin, flat end | The deep end, with the handle
* Use a fracture pan when the client cannot lift the hips, or after back or hip surgery. Never push a pan under the client. Roll the client onto it, or have them lift.
## 09 scan_probe Table 9.9
= Bladder scan: where to put the probe, and what to look for
^ Point | What to do
Client | On their back
Probe | Gel, then the probe in the midline, about 3 cm above the pubic bone, angled down toward the bladder
Dark bladder in the middle, for example "412 mL" | Good. Hold the probe still while it scans. Take 2 or 3 readings, and aim for the largest dark area
Bladder cut off, for example ">412 mL" | Part of the bladder was missed, and the true volume is larger. Aim again and rescan
## 09 scan_decide Table 9.11
= One way to act on the bladder scan volume, for an adult inpatient unless ordered otherwise
^ Situation | Volume | What to do
Symptoms: pain, fullness, urge but cannot void, leaking, small voids. Scan now | 300 mL or more | Intermittent catheterization, as ordered
 | Under 300 mL | Look for another cause of the symptoms. Scan again
No symptoms. Scan from 3 hours after the last void | 500 mL or more | Intermittent catheterization, as ordered
 | 300 to 499 mL | Help the client to void. Scan again soon
 | Under 300 mL | Keep watching. Is the client drinking enough?
* Based on the panel findings of Chrouser et al. (2024). Follow the order or directive when it gives different volumes. Urine output under 0.5 mL/kg/h (35 mL/h at 70 kg), with little urine on the scan: call the prescriber. This is not retention.
## 09 male_balloon Table 9.16
= Why a catheter in a penis goes in to the Y before the balloon is filled
^ Way | Catheter | Balloon | Result
Wrong | Stopped when urine was seen. Part of it is still outside | Filled in the prostate or urethra | Pain, tearing, bleeding
Right | Advanced until the Y (bifurcation) is at the tip of the penis | Filled inside the bladder | Pull back gently until it stops
* Urine can flow while the balloon is still in the urethra. The first urine does not mean that the balloon is in.
## 09 dysreflexia Table 9.19
= Autonomic dysreflexia: spinal cord injury at T6 or above
^ Order | What to do | Details
Suspect it | Pounding headache, flushing or sweating above the injury, blurred vision, stuffy nose, slow pulse. Systolic pressure more than 20 mmHg above the adult's usual | There may be no symptoms at all
1 | Sit the client up. Lower the legs | Call for help. Stay with them
2 | Loosen everything tight | Clothing, stockings, straps, leg bag, binder
3 | Check blood pressure and pulse every 1 to 2 minutes | Keep going until the client is stable
4 | Find the cause: check the bladder <strong>first</strong> | Kink? Full bag? Blocked? No catheter: full bladder?
5 | Still 150 mmHg or more after the bladder is checked | Get fast-acting medication ordered and given <strong>now</strong>, before the client is laid flat or the rectum is examined. The prescriber may also want it before a catheter is put in or changed
6 | Then the bowel, then the skin | Constipation (lidocaine jelly first), pressure injury, ingrown nail, tight shoe
7 | No cause found, or the pressure does not settle | Emergency care
* Based on the 2020 clinical practice guideline (Krassioukov et al., 2021). Do not press on the bladder. It can push the blood pressure higher.
## 09 void_trial Table 9.21
= After the catheter is out: an example of a voiding plan for an adult medical unit
^ What happens within 4 hours | Scan | What to do
The client voids: measure, then scan | Under 100 mL | After 2 voids in a row, stop scanning
 | 300 to 400 mL, with pain or fullness | This may be retention. Help the client to void again, and call the prescriber about catheterizing now
 | 100 to 299 mL, or up to 400 mL with no symptoms | Scan again after the next void. If there are symptoms, look for another cause
 | Over 400 mL | Treat constipation, get moving, catheterize once*
The client cannot void: scan | 300 to 400 mL, with pain or fullness | This may be retention. Help the client to void, and call the prescriber about catheterizing now
 | Under 300 mL, or up to 400 mL with no symptoms | Help the client to void, and scan again soon. If there is little urine, why is output low? Offer fluids if allowed. Tell the prescriber
 | Over 400 mL | Treat constipation, get moving, catheterize once*
* *Intermittent catheterization, under the order or directive. Do not put the indwelling catheter back. Reassess sooner than 4 hours if there is pain. Adapted from the Sunnybrook directive in the Choosing Wisely Canada toolkit (2019). That directive scans a client who can void only if there is discomfort, urgency or incontinence. This plan scans every client, because retention can be painless. The rows for pain or fullness follow Table 9.11. Use the volumes and times in your client's own order.
## 10 causes Table 10.3
= Why is this client constipated? Start with the medication list
^ Look at | Examples
1. Medications | <strong>Opioids:</strong> very common, and the effect does not wear off. Iron tablets, anticholinergic drugs, some antidepressants
2. The rest | Too little fluid, too little fibre, less movement, no privacy or time, poor position on the toilet, pregnancy
* Most clients have more than one cause. On a regular opioid? Start a bowel plan on day 1.
## 10 footstool Table 10.6
= A small footstool makes it easier to pass stool
^ Point | Sitting upright, no stool | Feet on a low stool
Knees | Level with the hips | Higher than the hips
Back | Straight up | Lean forward, back straight, feet flat on the stool
Straining | More | Less
* Use a stool only if the client can sit steadily and has no hip precautions. Stay within reach of anyone who could fall.
## 10 enema_bag Table 10.10
= The parts of a large-volume enema set
^ Part | What to know
Bag, with a scale in mL | Holds the ordered amount of warm solution. Used once and thrown out
Tubing | Run fluid through first, to clear the air
Clamp | Closed until the tip is in place. Then open it slowly
Tip | Lubricate its whole length
Height of the bag | Height is pressure. Start at hip level. Go no higher than 30 cm above the hip, unless a high enema is ordered
## 10 lax_caution Table 10.11
= Read the active ingredient, not the front of the box
^ Part of the box | Example | What it tells you
Front | "Laxative enema. Ready to use. Single dose" | Not which kind of laxative it is
Active ingredients | Sodium phosphate, monobasic. Sodium phosphate, dibasic | It is a phosphate enema. Check the kidneys, the heart and the last enema given
Warnings | Kidney disease, heart problems or dehydration; children under 2 years | Do not use
Warnings | More than one enema in 24 hours; no fluid out after 30 minutes | Can be harmful. Get medical help
* Example only: real labels differ.
## 10 ad Table 10.14
= Spinal cord injury at T6 or above: the first five actions for autonomic dysreflexia
^ Order | What to do
What you may see | Sudden, pounding headache. Sweating or flushing above the injury. Goose bumps, stuffy nose, blurred vision, anxiety. A slow or fast pulse. Systolic pressure more than 20 mmHg above the client's usual. It can also be silent, so check the pressure
1 | Stop. Take your finger out
2 | Sit them up, legs down
3 | Loosen clothing, binders and straps
4 | Call for help. Take the blood pressure every 1 to 2 minutes
5 | Find the cause: bladder first (full, or a blocked catheter). If the systolic pressure is still 150 mmHg or more, get it treated before anyone examines the rectum. Then check the bowel (Section 9.7)
* Missed bowel care is itself a common cause. Keep the client's usual routine going, in hospital too.
## 10 output Table 10.17
= Ileostomy output in 24 hours: how much is too much?
^ Output | What it means
600 to 800 mL | Usual, once healed
1000 to 1200 mL | Usual early on
Over 1200 mL | Call
Over 1500 mL | High output
Little or none, with cramps | Think blockage
* Agencies use different limits for "high output", from 1200 to 1500 mL or more. Know yours. Look for dehydration: thirst, dry mouth, dizziness, headache, nausea, muscle cramps, tiredness, confusion, little or dark urine. Large amounts of water, tea or juice can make high output worse. Ask about an oral rehydration solution.
## 11 label Table 11.3
= One client, one specimen, one label, at the bedside
^ Step | What to do
1. Check | Order, requisition, right container, expiry date
2. Identify | Two identifiers: ask the client, and compare with the band
3. Collect | Put the specimen in the container. Close the lid
4. Label now | In front of the client, before you step away. Date, time, your ID
5. Match | Label, requisition and band all say the same person
6. Bag and send | Specimen inside, paper in the outside pocket. Right temperature
* Never carry empty containers that already have a label, or full containers that do not. The one exception is a 24-hour urine container, labelled at the start (Section 11.5). If the label is missing or wrong, do not guess. Collect a new specimen.
## 11 tubes Table 11.5
= Order of draw for blood tubes
^ Order | Container | Additive | Used for
1 | Blood culture bottles | Broth | Always first
2 | Light blue | Citrate | Clotting tests
3 | Red or gold | Plain or activator | Serum tests
4 | Green | Heparin | Plasma tests
5 | Lavender or pink | EDTA | Blood count
6 | Grey | Fluoride | Glucose
* Butterfly set, and the blue tube is first? Fill a discard tube before it, because air in the tubing would leave the blue tube short of blood. Turn each tube over gently, right away. Do not shake. Cap colours differ between makers, so read the label and follow your laboratory's chart.
## 11 day Table 11.12
= A 24-hour urine collection starts and ends with an empty bladder
^ When | What to do
0700, day 1 | Empty the bladder. <strong>Throw this one away.</strong> Label the jug, with the start time
Day and night | Save every drop in the container. Keep it cold
0700, day 2 | Empty the bladder. <strong>Save this one.</strong> Write the end time
Missed one, or spilled one | Tell the lab. Most often, start again with a new container
Liquid or powder in the jug | Leave it there. It may burn. Never void straight into the jug
## 12 threechecks Table 12.4
= Three checks: compare the label with the MAR each time, word by word
^ Check | When
1 | When you take the medication out of the drawer, cart or dispensing cabinet
2 | Before you open the package or pour the liquid
3 | After you prepare it, before the client takes it
* At every check, confirm the first five of the 10 rights: client, medication, dose, route and time.
## 12 label Table 12.5
= What to read on a label, with a made-up example
^ Part | Example | Why it matters
Name | Acetaminophen | Generic name first. Match every letter
Form and route | Oral suspension | For the mouth, not a vein
Strength | 160 mg / 5 mL (32 mg/mL) | How much is in each mL. The total in the bottle is not the dose
Total volume | 100 mL | How much the bottle holds
Directions and storage | Shake well before use. Store at 15 °C to 30 °C | How to prepare and keep it
Drug Identification Number | DIN 00000000 | 8 digits, on every medication approved for sale in Canada
Lot number and expiry date | LOT A1234, EXP 2027-08 | Do not use it after this date. A month alone means its last day (ISMP Canada, 2019)
* Order: 480 mg. 480 mg ÷ 32 mg/mL = 15 mL. Does it make sense?
## 12 idc Table 12.9
= Independent means two people and two separate answers
^ Step | First nurse | Second nurse, with no hints
1 | Reads the order | Reads the order
2 | Works out the dose alone | Works out the dose alone
3 | Checks the label and the dose | Checks the label and the dose
4 | Compares answers. Same answer? Signs | Compares answers. Same answer? Signs
* The second person works from the order, not from the first person's answer. Not independent: "I drew up 4 units. Can you sign for me?"
## 12 measure Table 12.14
= Measuring liquids exactly, in millilitres
^ Tool | Best for | How to read it
Medicine cup | Larger volumes | On a flat surface, at eye level, at the lowest part of the curve
Oral syringe, marked in mL | Small doses | At the edge of the plunger that touches the liquid
* Never use a syringe made for a needle or an intravenous line.
## 14 pump_check Table 14.8
= From the order to the pump, and back again: an example
^ Field | The order | The pump screen
Care area | – | Medicine
Fluid or drug | 0.9% sodium chloride IV | 0.9% sodium chloride
Rate | 125 mL/h | 125 mL/h
Volume to be infused (VTBI) | 125 mL/h × 8 h = 1,000 mL | 950 mL
Time | 8 hours | 7 h 36 min
* The bag holds 1,000 mL. The VTBI is set a little lower, so that the pump warns you before the bag is empty. Before you press Start: right care area and drug, rate matches the order, volume is less than the bag holds, and the time makes sense. 1,000 typed for 100.0, or mL/h typed as mg/h, can be fatal. Read the screen aloud, one field at a time, against the order and the bag label. A drug library warning means stop and check, not press again. Then trace the line, open the clamps and watch the drip chamber for the first drops.
## 14 gravity Table 14.11
= One order, two sets: 125 mL/h by gravity
^ Point | Macrodrip, 20 drops make 1 mL | Microdrip, 60 drops make 1 mL
mL per hour × drop factor ÷ 60 | 125 × 20 ÷ 60 = 41.7 | 125 × 60 ÷ 60 = 125
Drops a minute | 42 | 125
Count for 15 seconds | 10 to 11 drops | About 31 drops
* Check again for a full minute before you leave. The drop factor is printed on the tubing package. Never guess it from the look of the set.
## 14 flush Table 14.16
= Flush, drug, flush, and lock
^ Step | What to do
1. Saline | Look for a blood return. Flush. No pain, swelling or resistance
2. Drug | Give it at its own rate. Watch the client and the site
3. Saline | First part: same rate as the drug, because the tubing still holds drug
4. Lock | Finish with push-pause: 1 mL at a time, with a short stop between. Clamp and disconnect in the cap's order
* When no drug is due, do only steps 1 and 4. If it will not flush, never force it (Table 14.17, steps 10 and 11).
## 14 push_time Table 14.19
= Timing an IV push: an example of 4 mL over 2 minutes
^ Clock | Give
0:00 to 0:30 | 1 mL of drug
0:30 to 1:00 | 1 mL of drug
1:00 to 1:30 | 1 mL of drug
1:30 to 2:00 | 1 mL of drug
2:00 to 2:30 | 1 mL of flush, at the same rate as the drug
After 2:30 | The rest of the flush, push-pause
* 4 mL ÷ 2 min = 2 mL a minute, so 1 mL every 30 seconds. About 1 mL of drug is still in the extension tubing, and a fast flush would push it in all at once. Watch the second hand. Do not count in your head. The rate for a real drug comes from your agency's IV drug manual.
## 14 air Table 14.26
= Air embolism: first actions
^ Order | What to do
Suspect it | A line came apart, or was just removed, and the client has sudden shortness of breath or cough, chest, neck or shoulder pain, dizziness, confusion, fear, a fast heart rate or low blood pressure
1. Seal it | Clamp the line or cover the hole
2. Call | Emergency team now
3. Position | Left side, head lower than the heart
4. Oxygen | 100%, by order or directive
5. Stay | Vital signs, report, document
* Sealing the opening and getting help come first. Never sit the client up.
## 14 transfusion_time Table 14.28
= One unit of red cells: the 4-hour clock
^ When | What to do
Before pickup | Order, consent, an IV that works, and baseline vital signs 30 minutes or less before the start
0 h: blood issued | The clock starts when the blood leaves the blood bank, not when you start the drip
Start | Bedside check first. 50 mL/h. Stay with the client
15 minutes after the start | Vital signs. If the client is well, go up to the ordered rate
About 2 hours | Usual end. Vital signs. Flush with saline
4 h | Must be finished. Stop if any is left
After the unit | Keep watching for at least 30 minutes. Reactions can start up to 4 hours later, and breathing problems up to 24 hours later
* Use a new blood set after 4 units or 4 hours.
## 14 reaction Table 14.30
= Suspected transfusion reaction: do these in order
^ Order | What to do
1. Stop | Stop the transfusion. If breathing, blood pressure or the airway is in danger, call the emergency team now, and have a second person do rows 4 and 5
2. Keep the IV open | 0.9% sodium chloride and new tubing. Do not flush the blood in the line into the client
3. Vital signs | And oxygen saturation. Stay with the client
4. Check the name | Armband against the blood label and the papers
5. Check the unit | Unit number and blood group against the papers
6. Call | The prescriber. Stay with the client
7. Blood bank | Report every reaction. Keep the bag and tubing
8. Document | Signs, times, volume given, who you called
* Fever, chills, hives, itching, breathing trouble, low or high blood pressure, back or chest pain, red urine, or "I feel that something is wrong": think reaction, and stop first.
## 15 clock Table 15.8
= Use a clock face to say where, so that the next nurse can find it
^ Term | What it is | How to write it
12 o'clock | Toward the client's head. On a foot, write down where you put 12 | –
Undermining | A shelf of space under the edge | "2 cm deep, from 2 to 5 o'clock"
Tunnel (sinus) | A narrow path in one direction | "3 cm long, at 9 o'clock"
* Probe gently. Stop when you meet resistance, or if you can't feel the end.
## 15 irrigate Table 15.14
= Irrigating a wound: what to set up
^ Point | Details
Syringe | 30 to 35 mL, with a blunt 18 or 19 gauge tip
Distance | 10 to 15 cm from the wound
Direction | From the clean side, through the wound, and into a basin. Let it run away from healthy skin
Amount | About 100 to 150 mL, or until the fluid runs clear
Temperature | Room or body temperature. Cold fluid hurts
Protection | Gloves, gown and face shield. Expect splashes
Getting it out | All the fluid must come out. No known end to the wound? Do not irrigate
* The amount is from Tecson et al. (2025) and the Winnipeg Regional Health Authority [WRHA] (2026).
## 15 moisture Table 15.16
= Match the dressing to the moisture
^ Drainage | Dressing | What it does
Dry | Hydrogel | Adds water
None, in a shallow wound | Clear film | Keeps moisture in, but holds no fluid
A little | Hydrocolloid | Keeps moisture in, and holds a little fluid
Moderate | Foam | Soaks up and cushions
A lot | Alginate or gelling fibre, plus a cover | Holds a lot of fluid
Too wet: white, soggy skin around the wound, or leaks | One that holds more, or change it sooner | –
Too dry: the dressing sticks, and it hurts to remove | Soak it off. One that holds moisture, or leave it on longer | –
* As the wound changes, the dressing changes too. One kind of wound should stay dry: see the safety box in this section.
## 16 cough Table 16.4
= Breathe, hold, support, then cough or huff
^ Step | How
1. Breathe in slowly | Sit up, shoulders loose. Fill from the bottom of the ribs
2. Hold and support | Hold for about 3 seconds. Press a pillow firmly on the incision
3. Cough | Lean forward a little. Two or three firm coughs in a row
4. Or huff | Mouth open, a long, strong "haaa", like fogging a mirror. It hurts less and tires the client less
## 16 zones Table 16.9
= Peak flow zones from the client's own best: an example with a best of 400 L/min
^ Zone | Share of personal best | Example | What it means
Green | 80 to 100% | 320 to 400 L/min | Keep to the plan
Yellow | 60 to 79% | 240 to 319 L/min | Asthma is getting worse. Follow the yellow steps
Red | Below 60% | Below 240 L/min | Danger. Follow the red steps and get help now
* 400 × 0.80 = 320 L/min, and 400 × 0.60 = 240 L/min. Some plans start the red zone below 50%. Use the numbers on the client's own plan.
## 16 trach_emerg Table 16.14
= Trouble breathing with a tracheostomy: first steps, for a client whose upper airway is open
^ Step | What to do
1. Call for help now | Rapid response or code, and say "airway, tracheostomy"
2. Look, listen and feel | At the mouth and at the tracheostomy. Not breathing? Call a code and start resuscitation
3. Give high-flow oxygen | To the face <strong>and</strong> to the tracheostomy
4. Take off and take out | Remove any speaking valve or cap. Take out the inner cannula
5. Pass a suction catheter | It passes: the tube is open. Suction. It does not pass: the tube is blocked or out of place
6. Still blocked: deflate the cuff | Air may now pass around the tube to the mouth
7. Not better: the tube comes out | A trained person removes it. Give oxygen to the face and the stoma
* Drawn from the National Tracheostomy Safety Project algorithm (McGrath et al., 2012). After removal of the voice box (laryngectomy), the neck stoma is the <strong>only</strong> airway. Give oxygen and rescue breaths at the stoma. A mask on the face does nothing. <strong>If you are not sure which kind of stoma it is, give oxygen to the face and to the stoma</strong> (NTSP, 2013).
## 16 depth Table 16.16
= Depth and size: the two choices that prevent most harm from suction
^ Choice | What to do
Shallow: use this first | To the measured length of the tracheostomy tube, no further
Deep: only if shallow fails | Until it touches, then back. It can injure the airway
Size: half or less | Half the inside diameter of the tube, or less, so that air gets past
Worked example | Inside diameter 8 mm. Half is 4 mm. 1 Fr is about 0.33 mm, so 4 mm is 12 Fr: use 12 Fr or less
* The size printed on a tube is not always its inside diameter, and an inner cannula narrows it (Gould, 2021). Check the package or the maker's chart.
## 16 seal Table 16.18
= What the water seal tells you (turn suction off briefly if the order allows)
^ What you see | What it means
Rises and falls with each breath | Normal. It is called tidaling. The tube is open and in the pleural space
Bubbles now and then, on a cough or breath out | Expected while a pneumothorax is leaving. Note it at each check
Bubbles all the time | An air leak: in the system, at the site or in the lung. Check each connection. Report a new leak
Does not move | A kink, a clot, a clamp, or a lung that is full again. Look at the client first, then at the tubing
* Trouble breathing with any of these? Help first, then find the cause.
## 16 ct_emerg Table 16.20
= Two chest tube emergencies: know the first move
^ Order | The tube comes off the drainage unit | The tube comes out of the chest
1 | Put the open end in sterile water, 2 to 5 cm under the surface | Cover the hole with a gloved hand
2 | Call for help. Watch the breathing | Call for help now
3 | Clean the ends. Connect a new unit | Dressing taped on three sides, or per policy
* Do not clamp the tube and walk away: trapped air can stop the heart. Keep the supplies at the bedside.
## 17 fasting Table 17.4
= When to stop eating and drinking before anesthesia: the shortest times for a planned procedure
^ What | Stop
Solid food, infant formula, other milk, or breast milk with anything added to it (fortified) | 6 hours before
Breast milk with nothing added | 4 hours before
Clear fluids, adults | 2 hours before
Clear fluids, infants and children | 1 hour before
* Source: Dobson et al. (2026). These are not targets: going without fluids for much longer does no good. The order for this client decides. Clear fluids are water, juice without pulp, black tea or coffee, and clear carbohydrate drinks. Slow stomach emptying, trouble swallowing, bowel blockage or a GLP-1 drug may need a different plan: tell the anesthesia team.
## 17 last Table 17.6
= What comes off, and when
^ When | What
Before leaving the unit | Rings, watches, chains and all body piercings (ring stuck? report it early). Own clothes, with underwear as policy says. Make-up, lotion, hairpins and contact lenses. Nail polish and artificial nails, as policy says; at least one finger must be bare for the oximeter
At the last moment | Glasses, hearing aids and dentures, because the client needs to see, hear and speak during the safety checks. Send the case with the client. Give them back as soon as the client wakes
Never | Identification band and allergy band
Tell the operating room about | Loose teeth, caps, bridges. Pacemaker or defibrillator. Joint or other metal implants. Insulin pump, glucose sensor. Medication patches
## 17 checklist Table 17.7
= The surgical safety checklist: three stops in the operating room
^ Stop | When | What the team checks
1. Briefing | Before anesthesia starts | Two identifiers. Which operation, which side? Consent signed and correct? Allergies? Latex? Last food and drink? Test results and images here? Hard airway, blood loss risk? Blood typed, crossmatched and ready, if it may be needed?
2. Time out | Before the incision | Everyone stops. Names and roles. Client, operation and side agreed. Antibiotic given in time? Clot prevention in place? Expected problems?
3. Debriefing | Before the client leaves | What was done. Sponges, needles and instruments counted. Specimens labelled. Equipment problems. Plan for recovery: pain, bleeding, drains, orders
* Sources: Alberta Health Services (2009); Canadian Patient Safety Institute (2009). Your preoperative checklist gives the team the facts for the first stop. If one item is missing or does not match, the client waits until it is settled.
## 17 schedule Table 17.9
= One example of a monitoring schedule after surgery
^ When | How often
Recovery room | Oxygen level: all the time. Breathing, pulse and pressure: every 5 to 15 minutes
Back on the unit | On arrival, then every hour for 4 hours
After that | Every 4 hours while recovering. At least every 12 hours in any acute care hospital stay
More often, and call, when | A result is outside the limits or is getting worse, the client is hard to wake, bleeding increases, an opioid, sedative or epidural dose was just given or changed, or you are worried
* Put together from a survey of hospital policies and from guidelines (Clark &amp; Bailey, 2023; NICE, 2007; Zeitz &amp; McCutcheon, 2002). Your agency's policy and the surgeon's order come first. No study has shown that one fixed schedule finds problems best.
## 17 first Table 17.11
= The first look, in order
^ Order | Check | What to ask
1 | Airway | Talking? Snoring or noisy? Suction and oxygen ready?
2 | Breathing | Count for a full minute. Oxygen saturation. Effort
3 | Circulation | Pulse, blood pressure, colour, warmth
4 | Awake? | Sedation, orientation. Check before any opioid
5 | Dressing, and under the client | Mark the edge of any drainage. Feel the sheet
6 | Lines, drains, catheter | Trace each one. Is it open? Is it draining?
7 | Legs and feet | Can they move and feel? Warm?
* Stop and call for help if 1, 2, 3 or 4 is not right. Then: pain, nausea, temperature, urine, and the orders.
## 17 bleeding Table 17.12
= A clean dressing does not rule out bleeding
^ Where to look | What you may find
From the door | A dry dressing. It looks fine
Under the client, with a gloved hand | Blood pools here, because it follows gravity
Bleeding you cannot see | Fast pulse, fast breathing, pale or grey, cold, restless, less urine, a hard or growing belly, a drain that fills fast. Blood pressure can stay normal until late
* Call now. Do not wait for the next set of vital signs.
## 17 fit Table 17.16
= How tight should the compression sleeve be?
^ Fit | What you find | What happens
Too tight | No finger fits | Pressure, numbness, skin damage
Right | Two fingers slide in between the sleeve and the leg | It squeezes well and does not hurt
Too loose | The whole hand fits | It slips down and does not squeeze well
* Source: Moore et al. (2013). Check at the top and the bottom of each sleeve. Use the size that the maker's chart gives for this leg.
## 17 walkscd Table 17.17
= Every trip to the toilet or down the hall has four steps
^ Step | What to do
1. The client calls | Call bell in reach. The client does not take the sleeves off alone
2. Pump off | Stop the pump. Undo both sleeves. Hang up the tubing
3. Walk | Shoes or non-slip socks. Path clear. Someone beside them
4. Back on | Look at the skin. Sleeves on, pump on. Wait for one full cycle
* Step 4 is the one that gets missed. In one hospital study, devices ran for only about 13 hours a day.
## 17 ladder Table 17.19
= Getting up after surgery: one step at a time, with a check at each step
^ Step | What to check or do
1. Lying | Pain, sedation, blood pressure and pulse, leg strength
2. Edge of the bed | 1 to 2 minutes or more. Dizzy? Colour? Blood pressure?
3. Stand | Beside the bed for 1 to 3 minutes the first time, walker in reach. Blood pressure again
4. Chair | A short time, a few times a day
5. Walk | A few steps, then farther each time
Do not start, or stop, if | Hard to wake, or confused in a new way. Severe pain, nausea or vomiting. Very fast pulse, low blood pressure, short of breath, low oxygen. A leg is weak or numb after a nerve block
Dizzy or grey, sitting or standing | Lie the client back down, legs up. Check blood pressure, pulse and the incision. Think of bleeding, fluids, pain and drugs. Report it, and try again later
## 17 days Table 17.21
= When to expect trouble at the incision
^ Days after surgery | What tends to happen
First 48 hours | The first dressing stays on
First days | Slight swelling and colour near the edges, then less
5 to 9 | A firm healing ridge can be felt under the closed incision
4 to 10 | If the edges come apart: half of cases were on these days, with day 7 in the middle
After day 4 | If infection starts: often now, with day 9 or 10 in the middle. It can start up to 30 days after surgery, or later with an implant
* The days come from studies of abdominal surgery (Kristensen et al., 2026; Martin et al., 2018) and from Canadian wound guidance (Tecson et al., 2025). Every client and every operation differs. Most clients are at home by then, so teach them what to look for.
## 18 afterfall Table 18.6
= After a fall: assess before you move
^ What you find | What you do
First, always | Stay. Call for help. Say, "Keep still." Check airway, breathing, circulation, alertness and bleeding, then neck and spine, head, hips and limbs
Not stable | Call the code team, or 911
Neck or spine | Hold the head still. Wait for a trained team
Hip, pelvis or leg | Do not stand or sit them up. Use a flat lift
No sign of injury | A chair to lean on, or a mechanical lift
Hit the head, or nobody saw | Start neurological checks
## 18 breathe Table 18.14
= Can this person breathe? Watch the face and the chest, not the straps
^ Position | Why
Yes: on the back, head up | Face in view. A pillow under the head. Nothing on the chest
Yes: on the side | If the client may vomit or is drowsy. The mouth points down
Never face down | The weight of the body and the belly press on the lungs
Never weight on the body | No hands, knees or straps on the chest, back or belly
Never across the neck | A belt rides up when a client slides down
Never over the face | No towel, pillow or hand on the mouth or nose
## 18 seizurecare Table 18.17
= During a seizure: do four things, and avoid two
^ Do or not | Action | Details
Do | Time it | Note the start and the end. Stay with the client
Do | Protect the head | Something soft and flat. Clear the space. Glasses off
Do | Turn to the side | As soon as you can without force. Loosen the collar
Do | Watch | Breathing, colour, which side started, how long
Do not | Put anything in the mouth | No airway, spoon, fingers, pills or drink
Do not | Hold the client down | It can injure the client, and you
## 18 clock Table 18.18
= The seizure clock: act by the minute
^ Time | What to do
First 5 minutes | Time it. Protect. Side-lying. Call for help. Suction and oxygen ready. Check glucose as soon as you safely can. Get the ordered rescue medication to the bedside
At 5 minutes: emergency | Call the code or rapid response team, or 911, if you have not called yet. Give the ordered benzodiazepine. Then watch the breathing: it can slow down
Still going | If the first dose has not worked in 5 to 10 minutes, a second dose is usual, if it is ordered. Next: medication by vein, and a search for the cause
* Do not wait for 5 minutes to <strong>call</strong> the rapid response team, or 911, if it is a first seizure, the client is pregnant or injured, breathing is in trouble, or a second seizure starts before full recovery. Give the <strong>drug</strong> when the order says. If the client is getting worse, ask for an order now.
## 18 stance Table 18.21
= Where to stand: your body talks first
^ Point | What to do
Distance | At least 2 arm's lengths away
Way out | Both of you can reach the door. Never block it
Angle | Stand at an angle, knees a little bent
Hands | Open and in view. Do not point or fold your arms
Eyes | Normal eye contact. Do not stare. Some cultures look away in respect
Touch | Do not touch without asking
Team | One person talks. Others stay back, stay calm and are ready to help
## 19 chain Table 19.2
= One chain of survival, for every age and every setting (new in 2025)
^ Link | What it is | Who
Before the chain | Prevention and preparedness: see the decline, call early, know where the cart is | Everyone
1 | Recognize and call | You
2 | High-quality CPR | You
3 | Defibrillation (AED) | You
4 | Advanced resuscitation | The team
5 | Care after the arrest | The team
6 | Recovery and survivorship | The team
* Links 1, 2 and 3 belong to whoever is there first. On a ward, that is you.
## 19 ladder Table 19.4
= How fast, and who? Four levels of calling for help, with NEWS2 as the example
^ Level | When | What to do
Something is changing | NEWS2 of 1 to 4, or a small worry | The nurse responsible assesses, and decides how often to check. An RPN consults the RN if the score is new or rising, or if the client is not stable
Urgent review now | NEWS2 of 5 or 6, or 3 points in one sign | Call the prescriber. Check at least every hour. Ask: sepsis?
Rapid response team | NEWS2 of 7 or more, or any team criterion, or you are very worried | Call the team number. Stay. Monitor without a break
Code blue | Unresponsive and not breathing normally | Call the code. Start CPR. Get the AED
* Use your agency's numbers. You may skip a level at any time. Nobody needs permission to call the team or the code.
## 19 roles Table 19.7
= At a code: one job each, said out loud
^ Role | What they do
Airway and breaths | At the head of the bed
Compressor | Changes every 2 minutes
AED or defibrillator | Also the next compressor
Medications, IV | Reads every order back
Recorder | Says the time out loud
Team leader | Stands back, sees everything
Family support | One person, beside them
Door and other clients | Clears space, guides the team
* If you have no job, ask for one or leave the room.
## 19 bls Table 19.8
= Adult basic life support for nurses: the whole sequence
^ Step | What to do
1. Safe? | Look around. Gloves, if they are within reach
2. Unresponsive? | Tap the shoulders. Shout, "Are you OK?"
3. Call | Code button, or 911. Send for the AED. Protective equipment on. Client flat, CPR release pressed
4. Breath and pulse | Both, 10 seconds at most. Gasping is not breathing
Breathing normally, with a pulse | Recovery position if it is safe. Watch the breathing
Pulse, not breathing normally | 1 breath every 6 seconds. Check the pulse every 2 minutes. Opioid possible? Naloxone
No pulse, or not sure | Start CPR now. Use the AED as soon as it comes. Opioid possible? Naloxone too
* CPR is 30 compressions, then 2 breaths: 100 to 120 a minute, at least 5 cm and not more than 6 cm deep, with full recoil. Keep pauses under 10 seconds, and change the compressor every 2 minutes. Each breath takes 1 second, and the chest just rises.
## 19 pads Table 19.12
= Where the AED pads go, on bare, dry skin
^ Client | Pad 1 | Pad 2
Adult, and child over 8 years or 25 kg | The client's right side, under the collarbone | The client's left side, below the armpit. Not on the front of the chest
Small child | Front of the chest | Back
* For a small child, use child pads or the child switch. If there are none, use adult pads. They must not touch. Look first: wet skin, a patch, a pacemaker lump, oxygen close by, thick hair? Press each whole pad flat, edges too. An air gap can stop the AED from reading the heart.
## 19 choke Table 19.14
= Choking: can they cough, speak or breathe?
^ What you find | What to do
Yes: mild | "Keep coughing." Stay close
No: severe | Call for help and act now, as below
Adult, or child over 1 year | 5 back blows, then 5 abdominal thrusts
Late pregnancy, or your arms do not reach around | 5 back blows, then 5 chest thrusts
Baby under 1 year | 5 back blows, then 5 chest thrusts. Never abdominal thrusts
Goes limp | Start CPR with 30 compressions. Look in the mouth before the breaths
* Repeat 5 and 5 until the object comes out. Back blows first is new in the Heart &amp; Stroke guidelines of October 2025.
## 19 position Table 19.18
= Position in anaphylaxis: lie down, and stay down
^ Client | Position | Why
Most people | Flat, legs raised | Blood goes back to the heart
Hard to breathe | Sitting up, legs straight out. Not on a chair | Breathing comes first
Vomiting, or limp but breathing | On the side | Keeps the airway clear. Check the breathing
Pregnant | On the <strong>left</strong> side | Takes the womb off the large blood vessels
* Do not let the person stand, walk or sit up suddenly, even if they feel better. The blood pressure can crash and the heart can stop. Move them lying down, on a stretcher.
## 19 epitime Table 19.19
= After the first dose of epinephrine: the next hours
^ When | What to do
0 minutes: dose 1 | Outer thigh, IM. Lie down. Call. Write the time. Oxygen if blue or short of breath
5 minutes: dose 2 | If signs stay or come back. Other thigh if you can. Oxygen for everyone now. Still in shock: expect IV fluid
10 minutes: dose 3 | Still not better: critical care now
Hours | Go to hospital, even when feeling well. Watch for hours
Up to 48 hours | A second wave can come without a new trigger. Keep 2 devices close
* Epinephrine first. Antihistamines and steroids never replace it, and never delay it.
## 19 opioid Table 19.21
= Suspected opioid toxicity: breathing first
^ Order | Definite pulse, not breathing normally | No pulse, or you are not sure
1 | 1 breath every 6 seconds, with oxygen | CPR 30:2, with breaths
2 | Naloxone, while the breaths go on | AED as soon as it arrives
3 | Check the pulse every 2 minutes | Naloxone, only if CPR does not stop for it
4 | Breathe for them until they breathe well | Go on until help takes over
* Signs: will not wake, slow or no breathing, snoring or gurgling, blue or grey lips. Shout their name, shake the shoulders, squeeze the trapezius muscle, call the code or 911, stop any opioid pump, and open the airway. No better in 2 to 3 minutes? Another dose, and keep breathing for them. The goal is good breathing, not a wide-awake person. Naloxone wears off before many opioids do.
## 19 hypo Table 19.24
= Low blood sugar: can they swallow safely?
^ Client | What to give | Level
Awake, can treat themselves | 15 g of fast sugar by mouth | Level 1: below 3.9, down to 3.0 mmol/L. Level 2: below 3.0 mmol/L
Needs help, can swallow | 20 g of fast sugar by mouth. Call for help | Level 3: confused or drowsy, at any number
Awake, but NPO | <strong>Nothing by mouth on your own decision.</strong> Follow the directive for NPO clients: usually IV glucose, or glucagon if no IV can be started. Call the prescriber now | Any level
Awake, on thickened fluids | No juice, pop or sugar in water. The form of sugar that the care plan or directive names: 15 g, or 20 g if they need help | Any level
Cannot swallow, or will not wake | <strong>Nothing by mouth.</strong> IV glucose if there is a working IV, or glucagon if there is not. Call the team or 911. On the side, airway open. Awake again? Sugar by mouth | Level 3
* Low is below 3.9 mmol/L, or signs with no meter. Test again in 15 minutes. Still below 3.9? Give 15 g more, and repeat until it is 3.9 mmol/L or higher. Then have the next meal if it is due. If the meal is more than 1 hour away, have a snack with 15 g of carbohydrate and some protein. Ask why it happened.
## 20 nbranges Table 20.2
= A healthy full-term newborn at rest in the first day, and when to call
^ Check | Expected | Call now if it stays, or the baby looks ill
Breathing | 30 to 60 a minute, uneven, pauses of a few seconds | Over 60. Grunting, flaring nostrils, skin pulling in, or a long pause
Heart rate | 100 to 160 a minute, higher when crying | Over 180 at rest. Under 100 and it does not rise when you touch the baby
Temperature | 36.5 to 37.5 °C in the armpit | Under 36.5 or over 37.5 °C after you have warmed or cooled the baby
Colour | Pink lips, tongue and gums. Hands and feet may be blue | Blue or grey lips, tongue or gums. Pale or blotchy skin. SpO₂ under 92%
Tone | Limbs bent, moves all four, wakes to feed | Floppy, very stiff, jerking, or too sleepy to feed
* Sources: Alberta Health Services (2023); Child Health BC (2025); Manitoba Health (2019a). If the baby looks ill, call first and finish the list later.
## 20 prepost Table 20.5
= Pulse oximetry screening for serious heart disease, 24 to 36 hours after birth
^ Result, right hand and either foot | Reading | What to do
Pass | 95% or more in the hand and the foot, and a difference of 3% or less | A pass does not rule out every heart problem
Repeat | 90% to 94%, or a difference of more than 3% | Repeat in 1 hour. The third time, it is a fail
Fail | Under 90% in the hand or the foot | Call now
* Source: Narvey et al. (2017). The baby is warm, awake and calm. Do not use the left hand. Use a soft wrap-around sensor made for newborns, never a finger clip. These numbers are only for this screen. Otherwise, or if the baby looks ill, use Table 20.2: under 92%, call now.
## 20 growth Table 20.8
= Reading a growth chart: one dot is a number, and several dots show growth
^ Pattern | What it means
The dots follow their own line | Good growth, even near the top or the bottom
They shift by one or two lines in the first 2 to 3 years | Common in many healthy babies
They cross lines sharply or steadily | Measure again, then tell the provider
* Source: Dietitians of Canada &amp; CPS (2014). Plot real children on the WHO Growth Charts for Canada.
## 20 lochia Table 20.9
= How much lochia is on the pad in 1 hour, and what colour is it?
^ Amount or colour | What you see
Scant | Stain under 2.5 cm
Light | Stain under 10 cm
Moderate | Stain under 15 cm
Heavy | Pad full in 1 hour. <strong>Emergency</strong>
Rubra | Red, days 1 to 3
Serosa | Pink or brown, from day 3 to 5
Alba | Cream, from about day 10
* Use the same words for the amount as your team (Manitoba Health, 2019b). To know the real loss, weigh the pads: 1 gram of blood is about 1 mL.
## 20 diapers Table 20.13
= Is the baby getting enough milk? Diapers in a 24-hour day in the first week
^ Age | Wet diapers | Stools
Day 1 | 1 or more | 1 or more, black and sticky
Days 2 to 3 | 2 to 3 | 1 or more, black to green-brown
Day 4 | 3 to 5 | 3 to 4, changing to yellow
Days 5 to 7 | 4 to 6 | 3 to 6, yellow, soft, seedy
* Source: PHAC (2019), where the rows overlap on days 3 and 5. Fewer than this, or orange or brick-red stains after day 3: watch a full feed now, and tell the provider the same day. Call right away if the baby is also too sleepy to feed, or is yellow.
## 20 pedranges Table 20.15
= Resting heart rate and breathing rate by age
^ Age | Heartbeats a minute | Breaths a minute
1 month | 110 to 180 | 25 to 60
1 year | 100 to 170 | 20 to 50
2 years | 90 to 160 | 18 to 40
5 years | 70 to 140 | 17 to 30
10 years | 60 to 120 | 14 to 25
18 years | 60 to 100 | 12 to 20
* Values from Resuscitation Council UK (2025). Both rates fall as a child grows.
## 20 order Table 20.17
= Babies and young children: start with what the child will not notice
^ Order | Check | How
1 | Look | Colour, alertness, effort of breathing
2 | Count breaths | For 60 seconds, before touching
3 | Listen | Apical rate, 60 seconds
4 | Sensor | SpO₂ on a toe or finger
5 | Blood pressure | Right cuff, calm arm
6 | Temperature | Last. Rectal only with an order
* Crying raises every number, so do the quiet checks first. Child looks very ill? Do not wait for the full list. Call for help.
## 20 dosecheck Table 20.20
= Four checks before any dose for a child: Hibo, 16 kg, acetaminophen 240 mg by mouth every 6 hours if needed
^ Question | Work | Answer
1. Is the dose safe? | 15 mg/kg × 16 kg | 240 mg: the order fits
2. Is the day safe? | 4 × 240 mg = 960 mg. The limit for this child is 75 × 16 = 1200 mg | Under the limit
3. How many mL? | Bottle: 160 mg in 5 mL. 240 ÷ 160 × 5 mL | 7.5 mL
4. Does it make sense? | One and a half times 160 mg is 240 mg, so 1.5 × 5 mL is 7.5 mL | Yes
* The dose limits are from Trottier et al. (2022). Any answer looks wrong? Stop, and call the pharmacist or prescriber. Weigh the child in kilograms. Do not convert from pounds at the bedside.
## 20 strength Table 20.22
= Same 7.5 mL, very different dose
^ Product | Strength | Dose in 7.5 mL | For a 16 kg child
Children's liquid | 160 mg in 5 mL | 240 mg | Right
Infant drops | 80 mg in 1 mL | 600 mg | Two and a half times too much
* Infant drops are stronger than children's liquid (ISMP Canada, 2022b). Read the strength on the bottle every time. Teach families the dose in mg and in mL.
## 20 cheek Table 20.24
= Giving liquid medicine with an oral syringe
^ Do | Never
Sit the child up, on a parent's lap | Give it lying flat, crying or asleep
Put the tip between the gum and the cheek | Aim at the back of the throat
Give small squirts, 0.5 to 1 mL. Wait for a swallow | Mix it into a full bottle or a full meal
Use a syringe marked in mL, made for the mouth | Hold the nose or force the mouth
Take the cap off the syringe first | Leave a small cap where a child can choke on it
## 20 cbicolour Table 20.26
= Let the colour set the irrigation rate, inside the limits of the order
^ Colour of the drainage | What to do
Clear or straw | Slow down as the order allows
Light pink | This is the goal. Keep the rate
Darker red | Speed up, check again soon
Red with clots | Speed up, report. Watch for a block
Bright red, thick | Speed up, vital signs, call now
Nothing coming out | Do <strong>not</strong> speed up. Close the irrigation first. More saline into a blocked bladder causes pain, and can tear it
* Source: WA Country Health Service (2026). Hold the tubing against something white to judge the colour.
## 20 trueoutput Table 20.27
= How much of it is urine? An example over 4 hours
^ Part | Amount
Out: everything emptied from the bag | 2850 mL
In: saline that ran in during the same hours | − 2400 mL
True urine output | = 450 mL
* True urine output = total emptied − saline that ran in (Agency for Clinical Innovation, 2026c). Zero or less than zero means that fluid is staying in the bladder. Stop the irrigation, and look for a blocked catheter.
## 20 afterdeath Table 20.28
= After a death: who does what in Ontario
^ Step | What it means | Who
1. Pronounce | Say that death has occurred | Expected death: an RN or RPN who is competent, if the employer's policy allows it
2. Certify | Sign the medical certificate of death | Physician or NP. An RN only in set cases, never in a hospital. Never an RPN
3. Care for the body | Only when you know who is in charge. Is it a coroner's case? Ask before you move, wash or remove anything | The nurse
Stop: tell the coroner | Violence, accident, fall, overdose or suicide. Sudden and unexpected. Possible negligence or malpractice. During or after pregnancy, and linked to it | The coroner decides
In a long-term care home | The home reports every death to the coroner, also an expected one. Follow the home's policy on when care of the body may start. If you are not sure, wait and ask | The person in charge of the home reports it
Also call, within 1 hour | Trillium Gift of Life Network, 1-877-363-8456, if the person was 79 or younger, in a designated hospital | You do not raise donation with the family
* Sources: CNO (n.d.); <em>Coroners Act</em>, s. 10; Trillium Gift of Life Network (2026b). These are common examples, not the whole list in the law.
## 20 twopaths Table 20.30
= Two paths for care of the body: decide which one before you touch anything
^ Expected death, no coroner | Coroner's case, or not sure
Family may help, and may take time | Do not wash or change clothes
Any defibrillator off first. Lay flat, one pillow under the head | Do not remove tubes, lines or drains
Close the eyes. Dentures in | Do not empty or throw out anything
Remove or clamp tubes and lines, as policy says | Do not tidy the room or the bed
Wash, dress, clean pads | Stop the pumps, and leave them connected
Follow the family's faith and customs | Cover with a clean sheet
ID band on wrist or ankle | Wait for the coroner's instructions
* On both paths: privacy, gentle hands, the person's name, and time for the family.
"""

def parse():
    out = {}
    for block in re.split(r"^## ", TEXT, flags=re.M)[1:]:
        first, *lines = block.rstrip("\n").split("\n")
        ch, slug, *num = first.split(maxsplit=2)
        title = head = note = None; rows = []
        cells = lambda s, n=None: (lambda c: c + [""] * ((n or 0) - len(c)))([x.strip() for x in s.split("|")])
        for l in lines:
            if l.startswith("= "): title = l[2:]
            elif l.startswith("^ "): head = [x or "Point" for x in cells(l[2:])]
            elif l.startswith("* "): note = l[2:]
            elif l.strip(): rows.append(cells(l, len(head)))
        assert title and head and rows and all(len(r) == len(head) for r in rows), (ch, slug, [r for r in rows if len(r) != len(head)])
        # a blank first cell repeats the one above for screen readers
        for a, b in zip(rows, rows[1:]):
            if not b[0]: b[0] = f'<span class="vh">{re.sub("<[^>]+>", "", a[0]) if "vh" not in a[0] else re.sub("<[^>]+>", "", a[0])}</span>'
        out[ch, slug] = table(f'{num[0] if num else "Table @" + slug} {title}', head, rows, note)
    return out

TABLES = parse()

def fill(ch, text):
    return re.sub(r"\{\{tab:(\w+)\}\}", lambda m: TABLES[ch, m.group(1)], text)
