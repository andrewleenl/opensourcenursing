from lib import steps, box, table, doc, sbar, skill_open

START = "Complete the before-care routine (Section 1.1)"
END = "Complete the after-care routine (Section 1.1)"
HC = "Rabi et al. (2020)"
G = "Goupil et al. (2025)"

MANUAL = skill_open(
 '<p>Blood pressure (BP) is the force of blood against the artery walls. The <strong>systolic</strong> pressure is the peak, when the heart contracts. The <strong>diastolic</strong> pressure is the lowest point, when the heart rests. In a manual BP, you hear these two points yourself through a stethoscope. The sounds are called <strong>Korotkoff sounds</strong>. The <strong>two-step method</strong> in this section first finds out how high to pump the cuff, so that you do not miss the true systolic pressure.</p>',
 "Who does this", '''<p>Measuring BP is not a controlled act and needs no order. RNs, RPNs and students under supervision do it.</p>
<p>For most adults, a validated automated device is now the first choice (Section 5.7). The manual method is preferred when the client has a lasting irregular rhythm such as atrial fibrillation (AF), and in children and pregnancy, because many automated devices have not been proven accurate for them (Goupil et al., 2025). It is also how you check an automated reading that does not fit.</p>''',
 ["Aneroid sphygmomanometer (cuff, bulb and round gauge; <a href=\"#fig-bp_cuff\">{{ref:bp_cuff}}</a>) that has been calibrated recently", "Cuffs in several sizes, and a tape measure", "Stethoscope", "Chair with a back, and a table or pillow to support the arm", "Disinfectant wipes"]) + '''
{{fig:bp_cuff}}
<h2 id="{ID}-cuff">Choose the cuff and the arm</h2>
<p>The wrong cuff is one of the most common errors, and one of the largest. The inflatable part of the cuff is called the <strong>bladder</strong>. Its width should be close to 40% of the arm's circumference, and its length should cover 80% to 100% of it (Rabi et al., 2020). In practice, measure the arm halfway between the shoulder and the elbow, and pick the cuff whose printed range includes that number (<a href="#fig-cuff_fit">{{ref:cuff_fit}}</a>).</p>
<p>In a randomized trial, a regular cuff on an arm that needed a large one read 4.8 mmHg too high. On an arm that needed an extra-large cuff, it read 19.5 mmHg too high. On an arm that needed a small cuff, it read 3.6 mmHg too low (Ishigami et al., 2023). An error of 19.5 mmHg is enough to put a person on medication that they do not need.</p>
{{fig:cuff_fit}}
''' + table("Table 5.13 Which arm?", ["Situation", "What to do", "Source"], [
 ["First visit or admission", "Measure both arms. Use the arm with the higher reading from then on.", "Rabi et al. (2020)"],
 ["Systolic pressures differ by more than 10 mmHg", "Repeat to confirm, then report it. It can mean artery disease.", "Lapum et al. (2021)"],
 ["Arteriovenous (AV) fistula or graft for dialysis", "<strong>Never</strong> use that arm. Pressure can clot the access that keeps the client alive.", "Kidney Foundation of Canada (2020); London Health Sciences Centre (n.d.)"],
 ["Peripherally inserted central catheter (PICC) in the arm", "<strong>Do not</strong> use that arm (Section 14.11).", "Lakeridge Health (2026)"],
 ["Arm that is being saved for a future fistula", "Do not use that arm (Section 14.1).", "Canadian Association of Nephrology Nurses and Technologists (2023)"],
 ["Lymphedema (swelling from poor lymph drainage)", "Use the other arm.", "Standard nursing practice"],
 ["Past breast surgery or lymph node removal, no swelling", "Use the other arm if you can, and respect the client's wishes. If only that arm is available, follow agency policy.", "Ferguson et al. (2016); see \"Going Deeper\" below"],
 ["Short intravenous (IV) line (not a PICC), injury, cast, or weakness after a stroke", "Use the other arm if you can. A cuff stops an infusion and can damage the site.", "Standard nursing practice"],
 ["Neither arm can be used", "Ask the RN or prescriber. If no arm cuff fits, a wrist reading may be used. A wrist, forearm or thigh reading needs its own cuff and technique, and the site must be recorded. For a thigh reading, the client lies face down, the cuff goes around the lower third of the thigh, and you listen behind the knee. The systolic is usually 10 to 40 mmHg higher than in the arm.", "Muntner et al. (2019); Lapum et al. (2021); agency policy"]]) + '''
<h2 id="{ID}-position">Position the client</h2>
<p>The client's position changes the reading. Before you put on the cuff, set the client up as in <a href="#fig-bp_position">{{ref:bp_position}}</a>.</p>
{{fig:bp_position}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 5.14 Measuring blood pressure by hand with the two-step method (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Ask about a fistula, a PICC, lymphedema, breast surgery and which arm is usually used. Ask about caffeine, tobacco and exercise in the last 30 minutes, and offer the toilet.", "Pressure on a fistula arm can clot the access, and a cuff does not go on an arm with a PICC. Caffeine, nicotine, exercise and a full bladder all raise the reading.", "London Health Sciences Centre (n.d.); Kidney Foundation of Canada (2020); Lakeridge Health (2026); " + G + "; Kallioinen et al. (2017)"),
 (False, "Seat the client with the back supported, legs uncrossed and feet flat. Let them rest for 5 minutes in a quiet room (at least 1 minute if time is short). Ask them not to talk. You stay quiet too.", "Skipping the rest, crossing the legs and talking each raise the systolic pressure.", G + "; " + HC + "; Kallioinen et al. (2017)"),
 (True, "Choose a cuff that fits the measured arm.", "A cuff that is too small reads too high. One that is too large reads too low.", "Ishigami et al. (2023); " + HC),
 (True, "Bare the arm and rest it on a support, so that the middle of the cuff is level with the heart.", "An arm hanging at the side read 6.5 mmHg too high, and an arm in the lap 3.9 mmHg too high (systolic).", "Liu et al. (2024); " + G),
 (False, "Feel the brachial pulse on the inner side of the elbow crease. Wrap the empty cuff snugly, with the centre of the bladder over the artery and the lower edge 3 cm above the crease.", "The bladder must press evenly on the artery. The gap leaves room for the stethoscope.", HC),
 (False, "Place the gauge at your eye level.", "Reading from an angle gives a false number.", HC),
 (False, "<strong>Step 1: feel.</strong> Find the radial pulse. Inflate quickly until the pulse disappears, and note the number.", "This shows roughly where the systolic pressure is.", HC),
 (True, "Add 30 mmHg: this is your <strong>peak</strong>.", "Pumping 30 mmHg higher takes you above any silent gap (Table 5.15). It also avoids pumping painfully high.", HC),
 (False, "Let the cuff down completely and wait at least 1 minute.", "The trapped blood needs to leave the arm before you measure. Hypertension Canada asks for at least 1 minute between readings.", "Standard nursing practice; " + HC),
 (False, "Put the bell or diaphragm lightly on the skin over the brachial artery, not under the cuff.", "Heavy pressure, or a stethoscope pushed under the cuff, makes the diastolic reading too low.", HC + "; Kallioinen et al. (2017)"),
 (False, "<strong>Step 2: listen.</strong> Inflate quickly to the peak. Open the valve and let the pressure fall by about 2 mmHg per heartbeat.", "Letting it down fast makes the systolic reading too low and the diastolic too high.", HC + "; Kallioinen et al. (2017)"),
 (False, "Note the <strong>systolic</strong> pressure at the first clear tapping sound. Note the <strong>diastolic</strong> when the sounds disappear. Keep listening for at least 10 mmHg below that point, then let the cuff down fully.", "These are Korotkoff phases I and V. Listening on confirms that the sounds have really stopped.", HC + "; Guidelines and Protocols Advisory Committee (2007)"),
 (False, "Read to the nearest 2 mmHg. Do not round to 0 or 5.", "Rounding hides change and can move a client across a treatment line.", HC),
 (True, "If the reading is new, unexpected or high, wait 1 minute and repeat. Take 3 readings when the result will be used to diagnose or treat hypertension, and record them all.", "One reading is not reliable. Readings vary from minute to minute.", G + "; Kallioinen et al. (2017)"),
 (False, END + ". Disinfect the cuff. Record the BP, arm, position, cuff size and pulse. Tell the client the result.", "The next reading can only be compared if it is taken the same way.", HC + "; PIDAC (2026)"),
]) + '''
{{tab:two_step}}
<h2 id="{ID}-sounds">What you hear</h2>
<p>As the cuff pressure falls, the sounds change: clear tapping (phase I), softer swishing (II), crisper sounds (III), muffling (IV) and silence (V). Systolic is phase I. Diastolic is phase V. In a few people, sounds go on almost to 0. Then use the point where they muffle (phase IV) as the diastolic (Rabi et al., 2020), and write down that you did.</p>
<p>The <strong>pulse pressure</strong> is the systolic minus the diastolic: 120/80 gives 40. When it gets narrower, the heart may be pumping out less blood (Lapum et al., 2021). When it gets wider in a client with a head injury, pressure may be rising inside the skull (Section 6.6). Report either change. Many monitors also show the <strong>mean arterial pressure (MAP)</strong>, the average pressure over one heartbeat. A low MAP is a warning that the organs may not be getting enough blood. In septic shock, the first target is about 65 mmHg (Section 19.1).</p>
<p>In some people, the sounds stop for a while and then come back. This silence is an <strong>auscultatory gap</strong>. It is more common with stiff arteries and long-standing hypertension (Lapum et al., 2021). If you start inside the gap, you will report a systolic pressure that is far too low. Step 1 protects you from that error.</p>
<p><strong>When the pulse is irregular</strong>, as in AF, no two heartbeats push out the same amount of blood, so the pressure changes from beat to beat. One reading may not be typical. Take more readings by ear to estimate the average systolic and diastolic. If you hear only a single extra beat now and then, ignore it. Record the rhythm and the pulse rate with the BP (Rabi et al., 2020).</p>
''' + box("deeper", "\"No blood pressures on that arm, ever\"?", '''<p>Many people have been told, after breast surgery, never to have a BP, an injection or a blood sample on that side. The evidence for a lifelong ban is weak. A study with 3041 arm measurements in people treated for breast cancer did not link blood draws, injections or BP readings on the treated side with more swelling. Skin infection (cellulitis), removal of the lymph nodes in the armpit and radiation to the lymph nodes did raise the risk (Ferguson et al., 2016). This was one observational study, so it does not prove that a BP is free of risk.</p>
<p>Use the other arm when you can. It costs nothing, and it respects what the client has been told. But do not delay an urgent reading, or leave BP unmeasured, for this reason alone. Follow your agency's policy. A fistula, a graft or a PICC is different: that arm is never used.</p>''') + table("Table 5.16 Common errors and what they do to the reading", ["Error", "Systolic reading", "Size of the effect in studies"], [
 ["Arm hanging at the side", "Too high", "6.5 mmHg (Liu et al., 2024)"],
 ["Arm resting in the lap", "Too high", "3.9 mmHg (Liu et al., 2024)"],
 ["Regular cuff on an arm that needs extra-large", "Too high", "19.5 mmHg (Ishigami et al., 2023)"],
 ["Talking", "Too high", "4 to 19 mmHg (Kallioinen et al., 2017)"],
 ["Legs crossed at the knee", "Too high", "2.5 to 15 mmHg (Kallioinen et al., 2017)"],
 ["Full bladder", "Too high", "4 to 33 mmHg (Kallioinen et al., 2017)"],
 ["No rest before measuring", "Too high", "4 to 12 mmHg (Kallioinen et al., 2017)"],
 ["Cuff too large", "Too low", "1.5 to 4 mmHg (Kallioinen et al., 2017)"],
 ["Letting the cuff down too fast", "Too low", "3 to 9 mmHg (Kallioinen et al., 2017)"]],
 "Ranges come from a systematic review and are rounded. They include only the studies that found a significant effect. The same review found no significant effect from measuring over clothing, but Canadian guidelines still call for a bare arm, and a rolled, tight sleeve can act like a second cuff.") + box("life", "Blood pressure across the lifespan", '''<ul>
<li><strong>Children:</strong> cuff size follows the arm, not the age, and normal values change with age, sex and height. See Section 20.5.</li>
<li><strong>Pregnancy:</strong> report 140/90 mmHg or higher the same day. A systolic of 160 or higher, or a diastolic of 110 or higher, is severe and needs urgent treatment (Butalia et al., 2018). So does a raised BP with headache, vision changes or pain under the right ribs.</li>
<li><strong>Older adults</strong> are more likely to have an auscultatory gap, AF, and a drop in BP on standing (Section 5.8).</li>
<li><strong>Clients with large or cone-shaped arms:</strong> if no upper-arm cuff fits, ask about a wrist device (Muntner et al., 2019). Do not squeeze a regular cuff on.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>For an adult, hypertension is a BP of 130/80 mmHg or higher, confirmed with good technique and usually with readings outside the office (Goupil et al., 2025). One high reading is a reason to repeat, not a diagnosis. Follow the limits in the order. If there are none, these are common reasons to report:</p>
<ul>
<li>a systolic pressure of 90 or lower, or a drop of 20 mmHg or more from the client's usual level</li>
<li>a systolic pressure of 180 or higher or a diastolic of 110 or higher, and any high BP with chest pain, severe headache, confusion, weakness or shortness of breath: these need help now</li>
<li>a difference of more than 10 mmHg between the arms</li>
<li>a reading outside the limits in the order.</li>
</ul>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-06-26 1030. BP 148/84 manual, R arm, sitting, large adult cuff (arm 37 cm). Auscultatory gap 130 to 110 noted; palpated systolic 146, peak 176. Repeated 1035: 146/84. P 76, regular. Rested 5 min, no caffeine today. Denies headache or chest pain. RN M. Sato informed. ——— A. Student, PN student")

AUTO = skill_open(
 '<p>An automated device inflates the cuff and senses the small vibrations (<strong>oscillations</strong>) that the pulse makes in the cuff as the pressure falls. It then calculates the systolic and diastolic pressures. It does not hear Korotkoff sounds. Used well, it removes many human errors, such as rounding and letting the cuff down too fast. It does not remove errors of position, cuff size or preparation. Those are still yours.</p>{{fig:bp_auto_seated}}',
 "Who does this", '''<p>Measuring blood pressure (BP) with an automated device is not a controlled act and needs no order. Hypertension Canada prefers a <strong>validated</strong> automated upper-arm device for adults (Goupil et al., 2025). "Validated" means that the model has been tested against a standard method and shown to be accurate. Only about 10% of devices on the world market have been (Goupil et al., 2025).</p>
<p>The nurse who uses the device is responsible for checking that the result makes sense.</p>''',
 ["Validated automated BP device, with a current maintenance sticker", "Cuffs made for that device, in several sizes", "Chair with a back, and a support for the arm", "Aneroid device and stethoscope, for a manual check", "Disinfectant wipes"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 5.17 Measuring blood pressure with an automated device (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Choose the arm: never an arm with a fistula, a graft or a peripherally inserted central catheter (PICC). Table 5.13 lists the other limits.", "The cuff can clot the access. It does not go on an arm with a PICC.", "Canadian Association of Nephrology Nurses and Technologists (2023); London Health Sciences Centre (n.d.); Kidney Foundation of Canada (2020); Lakeridge Health (2026)"),
 (True, "Feel the radial pulse. If it is irregular or very fast, or the client is shaking or shivering, plan a manual BP.", "Automated devices need a steady pulse and a still arm. They can be wrong with irregular rhythms.", G + "; Lapum et al. (2021)"),
 (False, "Prepare and position the client as for a manual BP: rest, back supported, feet flat, legs uncrossed, bare arm supported with the cuff at heart level (<a href=\"#fig-bp_position\">{{ref:bp_position}}</a>).", "The device cannot correct for a poor position.", G),
 (True, "Choose the cuff size by measuring the arm and following the manufacturer's range. Use only cuffs made for the device.", "A regular cuff on a large arm can read almost 20 mmHg too high.", "Ishigami et al. (2023); " + HC),
 (False, "Put the artery mark over the brachial artery, with the lower edge 3 cm above the elbow crease. Check that the tube is not bent (<a href=\"#fig-bp_auto_seated\">{{ref:bp_auto_seated}}</a>).", "Poor placement gives error messages and false readings.", HC),
 (False, "Ask the client to stay still and quiet. Press start, and do not talk to the client.", "Movement and talking disturb the signal and raise the pressure.", G),
 (True, "Read the result. If the systolic is 90 or lower, or the reading is unexpected or an error appears, look at the client first. Then repeat it, or take it by hand.", "A device that struggles to read may be telling you that the pressure is very low. A systolic of 90 or lower scores the full 3 points on NEWS2.", "Royal College of Physicians [RCP] (2017); Lapum et al. (2021)"),
 (False, "To diagnose or monitor hypertension, take 3 readings, 1 minute apart. Average and record all three.", "The average of several readings is closer to the true pressure.", G),
 (False, "If the device cycles on its own, set the interval in the order. Move or loosen the cuff and check the skin and hand regularly.", "Repeated squeezing can bruise the skin and press on nerves.", "Manufacturer's directions; agency policy"),
 (False, END + ". Disinfect the cuff. Record the BP, arm, position, cuff size, pulse and \"automated\".", "A change of method can look like a change in the client.", HC + "; PIDAC (2026)"),
]) + '''
''' + box("canada", "Keep the first reading or throw it away?", '''<p>You may still be taught to discard the first reading and average the next two. That was the Canadian advice in 2020 (Rabi et al., 2020). The 2025 guideline for primary care asks for 3 readings at 1-minute intervals, with <strong>all values averaged and recorded</strong> (Goupil et al., 2025). Clinics may follow either one while practice changes. Write down every reading, so that others can do the average their own way.</p>
<p>On a hospital unit, a single automated reading is common for routine checks. Repeat it whenever it would change what you do.</p>''') + box("judge", "When the machine and the client disagree", '''<p>The screen says 84/50 and the client is pink, talking and eating lunch. Or it says 124/78 and the client is grey and sweating. In both cases, stay, look and repeat the BP by hand. If the client looks unwell, call for help before you go to find another machine.</p>''') + box("teach", "Measuring blood pressure at home", '''<ul>
<li>Choose an upper-arm device from Hypertension Canada's list of validated devices. Most devices sold in Canadian pharmacies (90%) are validated, but fewer than half of those sold by online stores are (45%) (Goupil et al., 2025).</li>
<li>Have the arm measured for the right cuff.</li>
<li>Avoid caffeine, tobacco and exercise for 30 minutes before. Sit with the back supported, feet flat, arm bare and resting at heart level. Rest, and do not talk.</li>
<li>To check for hypertension, take 2 readings in the morning and 2 in the evening for a week, and bring the list or the device to the appointment.</li>
<li>Call 911 for chest pain, trouble breathing, trouble speaking or weakness on one side, whatever the reading says (HealthLink BC, 2023). Do not stop to measure.</li>
<li>If the top number is 180 or higher, or the bottom number is 110 or higher, and you have no symptoms, rest for 5 minutes and measure again. If it is still that high, call your health care provider or Health811 right away.</li>
</ul>''') + box("life", "Automated blood pressure across the lifespan", '''<ul>
<li><strong>Children and pregnant clients:</strong> use a device only if it has been validated for that group. Otherwise, use the manual method (Goupil et al., 2025).</li>
<li><strong>Older adults:</strong> feel the pulse first. AF is common and makes automated readings less reliable.</li>
<li><strong>Thin, fragile skin:</strong> repeated cuff pressure can tear or bruise. Check the skin, and ask whether the interval can be longer.</li>
<li><strong>Clients with dementia:</strong> the squeeze can be frightening. Tell them just before it starts, and do not repeat it more than you need to.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report the same values as for a manual BP (Section 5.6). Also report a device that gives errors or odd readings: take it out of use, label it, and tell the person your agency names.</p>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-07-01 0915. Automated BP, L arm, sitting, adult cuff (arm 30 cm), rested 5 min. Readings at 1-min intervals: 138/84, 134/82, 133/80. Average 135/82. P 72, regular. Denies symptoms. States takes BP at home but has not had the device checked. Teaching on home BP given with teach-back. NP clinic informed. ——— S. Whitford, RPN")

ORTHO = skill_open(
 '<p>When a person stands up, gravity pulls blood into the legs. The body responds in seconds: the vessels tighten and the heart speeds up. If that does not work well enough, blood pressure (BP) falls and the brain gets less blood. A lasting fall of <strong>20 mmHg or more systolic, or 10 mmHg or more diastolic, within 3 minutes of standing</strong> is <strong>orthostatic hypotension</strong> (Freeman et al., 2011). It is linked to dizziness, falls, fractures and fainting (Juraschek et al., 2017). Common causes are fluid loss, bleeding, bed rest, diabetes, Parkinson disease and many medications.</p>',
 "Who does this", '<p>Measuring orthostatic vital signs is not a controlled act and does not usually need an order. Use judgment about who should stand. Do not start, and ask the RN or the prescriber, if the client has a very low BP lying down, is actively bleeding, has new chest pain, has an order for bed rest, or has not been cleared to bear weight.</p>',
 ["BP device and a cuff that fits, left on the same arm throughout", "A watch or clock that shows seconds", "A chair or bed right behind the client, with the brakes on", "Non-slip footwear, and the client's walking aid", "A second person, if the client is weak or has fallen before"]) + '''
{{fig:bp_supine}}
{{tab:ortho}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 5.19 Measuring orthostatic vital signs (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Check that it is safe for the client to stand (Section 3.5). Decide whether you need a second person.", "You are testing for something that makes people fall.", "Royal College of Physicians [RCP] (2025)"),
 (False, "Tell the client what you will do. Ask them to say at once if they feel dizzy, faint, sick or unwell, or see spots.", "Symptoms matter as much as the numbers, and early warning gives you time.", "Standard nursing practice"),
 (False, "Have the client lie flat for at least 5 minutes.", "Blood pressure needs time to settle. Measuring from sitting finds fewer cases.", "Juraschek et al. (2024); Montero-Odasso et al. (2022)"),
 (False, "Measure BP and pulse lying down (<a href=\"#fig-bp_supine\">{{ref:bp_supine}}</a>). Leave the cuff on.", "This is the baseline that everything else is compared with.", "Juraschek et al. (2024)"),
 (True, "Help the client to stand. Stay within reach, with the bed or chair directly behind them.", "A fall in blood pressure can bring dizziness and a fall within seconds.", "RCP (2025); Juraschek et al. (2017)"),
 (True, "Measure BP and pulse after <strong>1 minute</strong> of standing, with the arm supported at heart level. Ask about symptoms.", "A fall within the first minute is the one most closely linked with dizziness, falls and fractures.", "Juraschek et al. (2017); Montero-Odasso et al. (2022)"),
 (False, "Keep the client standing and measure again at <strong>3 minutes</strong>.", "In some people the fall is delayed. The definition covers the first 3 minutes.", "Freeman et al. (2011); RCP (2025)"),
 (True, "If the client becomes faint, grey, confused or unsteady, sit or lay them down at once. Do not finish the reading.", "A safe position comes first. Lying down brings blood back to the brain, and a fall causes more harm than a missing number.", "Charlton et al. (2019)"),
 (False, "Subtract the standing pressures from the lying pressures. Work out how much the pulse has risen.", "A fall of 20 systolic or 10 diastolic is positive. So is a standing systolic below 90. Symptoms without that fall still need to be reported. A pulse that rises by 30 a minute or more can mean a large loss of blood.", "Freeman et al. (2011); RCP (2025); McGee et al. (1999)"),
 (False, END + ". Help the client back to bed or the chair. Record every set with its position and time, and the symptoms.", "The pattern shows the cause and whether treatment helps.", "CNO ({y:documentation})"),
]) + '''
''' + box("deeper", "One minute, two minutes or three?", '''<p>You will see different instructions. Some ask for lying, sitting and standing. Some measure only once, after 2 minutes of standing (Rabi et al., 2020). The definition covers any lasting fall within 3 minutes (Freeman et al., 2011), and the American Heart Association recommends 5 to 10 minutes lying down first (Juraschek et al., 2024). In a study of more than 11 000 adults, measurements in the first minute had the strongest links with dizziness and later falls (Juraschek et al., 2017). Measuring at both 1 and 3 minutes covers the early and the later fall. The world falls guideline (Montero-Odasso et al., 2022) and the Royal College of Physicians (RCP, 2025) procedure for hospitals use the same times.</p>
<p>If the client cannot stand, measure lying and then sitting with the legs over the side of the bed. Write that you did so. A normal result from sitting does not rule the problem out.</p>''') + box("judge", "What the pulse tells you", '''<p>Normally the pulse rises a little on standing. In an adult, a rise of <strong>30 beats a minute or more</strong> is large. Report it, even if the BP does not fall. In someone who may be bleeding, it points to a large loss of blood, but a smaller rise does not rule out bleeding (McGee et al., 1999).</p>
<p>If BP falls and the pulse rises a lot, think of lost volume, such as dehydration or bleeding, or of a medication. If BP falls and the pulse hardly moves, the nerves that control the heart and vessels may not be working (Juraschek et al., 2024), or a medication such as a beta blocker may be holding the rate down. You do not diagnose the cause, but reporting both numbers helps the team to find it.</p>''') + box("teach", "Standing up safely", '''<ul>
<li>Sit on the edge of the bed for a minute or two before you stand. Pump your ankles.</li>
<li>Stand up slowly, and hold on to something firm. Wait before you walk.</li>
<li>If you feel faint, sit down right away, even on the floor.</li>
<li>Take extra care at night, after a hot bath, after a large meal and after alcohol.</li>
<li>Do not stop a medication on your own. Tell us about the dizziness, so that we can review it.</li>
</ul>''') + box("life", "Orthostatic vital signs across the lifespan", '''<ul>
<li><strong>Older adults</strong> are at the highest risk. Some have a large fall with no symptoms at all, so measure if there has been a fall, even when the client denies dizziness.</li>
<li><strong>Pregnancy:</strong> in later pregnancy, lying flat on the back can itself lower the BP. Use a left tilt, and follow agency policy.</li>
<li><strong>Teenagers and young adults</strong> may feel faint with a fast pulse and no fall in BP. Record it and report it.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report a positive result, a standing systolic below 90, a pulse that rises by 30 a minute or more, any symptoms on standing, and a low BP lying down. Put fall precautions in place right away (Chapter 18). Tell the next nurse, the client and anyone who helps the client to walk.</p>
''' + sbar("\"Kwame, it's Amina. Mr. Robichaud in 14, Luc Robichaud, born July 2, 1949, has a positive orthostatic BP. He nearly fainted.\"",
 "\"He is day 2 with gastroenteritis. He takes a diuretic and a blood pressure pill every morning, and he had both at 0800.\"",
 "\"Lying, he was 128/74 with a pulse of 78. At 1 minute standing he was 98/62 with a pulse of 106, and he was grey and dizzy, so I laid him down. He is 122/72 now and feels better. I think he is dry.\"",
 "\"Can you come and see him, and can we call the doctor about fluids and the two pills? I have put him on bed-to-chair with two people and a call bell in his hand.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-07-05 1045. Orthostatic VS, L arm, adult cuff, automated. Supine 5 min: BP 128/74, P 78 reg. Standing 1 min: BP 98/62, P 106 reg; c/o dizziness, pale. Assisted to supine, 3-min reading not done. 1050 supine: BP 122/72, P 84, colour improved, oriented. Fall precautions started; call bell in hand; instructed not to get up alone, repeated back. K. Boateng, RN, notified 1052. ——— A. Yusuf, RPN")
