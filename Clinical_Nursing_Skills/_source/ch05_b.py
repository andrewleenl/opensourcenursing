from lib import steps, box, table, doc, sbar, skill_open
from common import INITIATE

START = "Complete the before-care routine (Section 1.1)"
END = "Complete the after-care routine (Section 1.1)"
CLEAN = "PIDAC (2026)"

TEMP = skill_open(
 '<p>Body temperature shows the balance between the heat the body makes and the heat it loses. Nurses measure it to find fever, an early sign of infection, and hypothermia, which can also be a sign of severe infection. What we want to know is the <strong>core temperature</strong>, deep in the body. Every bedside route is an estimate of it, and some estimate it better than others.</p>',
 "Four routes are open to you; the rectal route is a controlled act", '''<p>Oral, axillary (armpit), tympanic (ear) and temporal (forehead) temperatures are not controlled acts. RNs and RPNs take them without an order.</p>
<p>A <strong>rectal temperature</strong> means putting an instrument beyond the anal verge, which is a controlled act (O. Reg. 275/94). ''' + INITIATE + ''' If you have no order, use another route.</p>''',
 ["Electronic thermometer with the probe for the route: by convention, blue for oral and axillary, red for rectal (<a href=\"#fig-temp_probes\">{{ref:temp_probes}}</a>)", "Or a tympanic or temporal artery thermometer", "Single-use probe covers made for the device", "For a rectal temperature: gloves, water-based lubricant, tissues and a pad", "Disinfectant wipes"]) + '''
{{fig:temp_probes}}
<h2 id="{ID}-route">Choosing the route</h2>
<p>Pick the most accurate route that is safe for this client (Table 5.3). Then keep to it, because a change of route can look like a change in the client.</p>
{{tab:temp_route}}
''' + table("Table 5.4 Comparing temperature routes", ["Route", "Usual range", "Good for", "Do not use, or be careful, when"], [
 ["Oral", "35.7 to 37.4 °C", "Clients who are awake and can follow directions", "The client is unconscious, confused, has a tube in the mouth or an oxygen face mask, or has had mouth surgery"],
 ["Tympanic", "35.8 to 37.5 °C", "Quick checks; clients who cannot hold an oral probe", "The ear is infected, draining or blocked with wax. Poor aim reads low."],
 ["Axillary", "35.0 to 36.9 °C", "When the mouth and ears cannot be used", "The reading must be exact. It averages about 0.6 °C below an oral reading, and can be 1 °C below. Check a reading above 36.9 °C by another route. It is not the best route for an early warning score."],
 ["Temporal", "No agreed range; often 0.3 to 0.6 °C below oral", "A quick screen that does not disturb the client", "A fever must not be missed. Sweat, hair and drafts change the reading."],
 ["Rectal", "36.3 to 37.8 °C", "When an exact temperature changes treatment", "The client has had rectal surgery, or has rectal disease, bleeding, a bleeding disorder, severe diarrhea, or a very low platelet or white cell count, unless the prescriber agrees"]],
 "The oral, tympanic, axillary and rectal ranges all come from one systematic review of 36 studies of healthy adults (Geneva et al., 2019). Each is the average plus or minus two standard deviations, rounded to one decimal place. Adults aged 60 and over averaged about 0.2 °C lower. Children have their own ranges (Section 20.5). The temporal difference and the 1 °C axillary caution are from Ernstmeyer and Christman (2023). The other cautions are from Lapum et al. (2021), Ernstmeyer and Christman (2023) and, for low white cells, Olchowski et al. (2023). Published ranges differ, so follow your agency's.") + '''
{{fig:temp_digital}}
<p id="{ID}-fever"><strong>Above usual is not always a fever.</strong> Every usual range in Table 5.4 ends below 38.0 °C, and <strong>in this book a fever is 38.0 °C or higher</strong>. Some situations add their own rule. During a transfusion, a fever must also be at least 1 °C above the baseline (Section 14.12). In babies and children, 38.0 °C means a rectal reading (Chapter 20). In frail residents of long-term care homes, a single oral reading above 37.8 °C already counts (High et al., 2009). NEWS2, an early warning score (Section 5.11), starts to add points at 38.1 °C (Table 5.25), so a reading of exactly 38.0 °C scores 0, but you still report it.</p>
<p>A reading between the top of the usual range and 37.9 °C is a warning. Check your technique, compare the reading with the client's baseline, look for other signs of infection, and measure again soon.</p>
''' + box("deeper", "A normal reading does not rule out fever", '''<p>A systematic review of 75 studies compared the mouth, ear, armpit and forehead with core temperature. The readings were often off by more than 0.5 °C in either direction. When a peripheral thermometer showed a fever, it was nearly always right (specificity 96%). But it missed about one fever in three (sensitivity 64%) (Niven et al., 2015).</p>
<p>Another review found that temporal artery thermometers should not replace other methods in adults, because they miss too many fevers (Kiekkas et al., 2016). You may still see forehead scans used to decide whether a sick client has a fever. If the client is flushed, shivering or newly confused, repeat the temperature by a better route and tell someone, whatever the first number says.</p>''') + '''
<h2 id="{ID}-steps">Steps: oral temperature</h2>
''' + steps("Table 5.5 Measuring an oral temperature (★ critical step)", [
 (False, START + ".", "Sets up safe care.", "Section 1.1"),
 (False, "Check that the oral route is safe: the client is awake, follows directions, breathes through the nose and can close the lips around the probe.", "A client who bites, chokes or cannot seal the lips may be hurt, and the reading will be wrong.", "Lapum et al. (2021)"),
 (True, "Ask about hot or cold food or drink, gum and smoking. Use another route, or wait at least 30 minutes after a hot or cold drink, and about 5 minutes after gum or smoking.", "Each of these warms or cools the mouth. A cold drink can hide a fever.", "Quatrara et al. (2007); Lapum et al. (2021)"),
 (False, "Take out the oral (blue) probe and push it into a new probe cover without touching the cover.", "A clean cover prevents spread of infection.", "Lapum et al. (2021)"),
 (False, "Place the tip far back under the tongue, to one side of the midline, in the heat pocket beside the base of the tongue (<a href=\"#fig-temp_oral\">{{ref:temp_oral}}</a>).", "Arteries close to the surface warm this pocket. The front of the mouth is cooler.", "Erickson (1980); Lapum et al. (2021)"),
 (False, "Ask the client to close the lips, not the teeth, around the probe (<a href=\"#fig-temp_oral\">{{ref:temp_oral}}</a>). Hold the probe if the client cannot.", "Open lips let cool air in.", "Lapum et al. (2021)"),
 (False, "Leave the probe in place until the device signals, then read the number (see <a href=\"#fig-temp_digital\">{{ref:temp_digital}}</a> for a digital stick thermometer).", "The device needs steady contact to calculate the temperature.", "Lapum et al. (2021)"),
 (False, "Eject the cover into the waste without touching it. Disinfect the device.", "The cover carries saliva. Shared equipment spreads infection.", CLEAN),
 (True, "Compare the reading with the client's baseline and how they look. Repeat by another route if it does not fit.", "Peripheral readings miss about one fever in three.", "Niven et al. (2015)"),
 (False, END + ". Record the temperature <em>and the route</em>.", "A number without a route cannot be compared with the next one.", "Ernstmeyer &amp; Christman (2023); CNO ({y:documentation})"),
]) + '''
{{fig:temp_oral}}
<h2 id="{ID}-other">Tympanic, axillary and temporal technique</h2>
<p>The opening and closing steps are the same as for the oral route. Only the technique changes.</p>
<ul>
<li><strong>Tympanic.</strong> Look at the ear first. Use a new probe cover. For an adult or older child, pull the top of the ear gently up and back (<a href="#fig-temp_tympanic">{{ref:temp_tympanic}}</a>) to straighten the canal. For a child under 3, pull the lobe down. Place the tip just inside the canal, aimed at the eardrum, and never push (<a href="#fig-temp_ear">{{ref:temp_ear}}</a>). Press the button and hold still until it signals (Lapum et al., 2021).</li>
<li><strong>Axillary.</strong> Dry the armpit if it is damp. Place the covered tip high in the armpit, against bare skin (<a href="#fig-temp_axillary">{{ref:temp_axillary}}</a>), and bring the arm down across it until the device signals (Lapum et al., 2021). Clothing caught in the fold gives a false reading.</li>
<li><strong>Temporal.</strong> Uncover and dry the forehead. Put the sensor flat in the centre of the forehead, press and hold the button, and slide it slowly to the hairline without lifting it. Some devices also need a touch behind the ear: follow the instructions for yours (Ernstmeyer &amp; Christman, 2023).</li>
</ul>
{{fig:temp_ear}}
{{fig:temp_tympanic}}
{{fig:temp_axillary}}
<h2 id="{ID}-rectal">Steps: rectal temperature (controlled act)</h2>
''' + steps("Table 5.6 Measuring a rectal temperature in an adult (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Confirm the order, or your authority to initiate.", "Putting a probe past the anal verge is a controlled act. Without an order or the authority to initiate it, you may not go ahead.", "CNO ({y:scope}); O. Reg. 275/94"),
 (True, "Check for a reason not to go ahead: rectal surgery or disease, bleeding, a bleeding disorder, severe diarrhea, or very low platelets or white cells. If there is one, stop and ask.", "The probe could cause bleeding or damage. A client with a bleeding disorder, such as hemophilia, can have a normal platelet count. Guidelines advise against a rectal thermometer or exam when white cells are very low, to prevent infection. The evidence is thin, and one small study found no more infections, but the caution still stands.", "Alberta Health Services (2014); Olchowski et al. (2023); Lapum et al. (2021); standard nursing practice"),
 (False, "Help the client onto their side with the upper knee bent. Uncover only the area you need. Put on gloves.", "The position shows the anus clearly and protects dignity.", "Lapum et al. (2021)"),
 (True, "Use the red rectal probe with a new cover. Coat the tip with water-based lubricant.", "Keeping probes separate stops bowel microorganisms from reaching another client. Rectal probe handles have spread resistant bacteria between clients. Lubricant prevents injury.", "Livornese et al. (1992); Lapum et al. (2021)"),
 (True, "Lift the upper buttock to see the anus. Ask the client to take a slow breath out, and insert the probe gently 2 to 3 cm. Never force it.", "Breathing out helps the client to relax. A thermometer can tear the rectum.", "Chiu et al. (2007); Lapum et al. (2021)"),
 (True, "Hold the probe in place until the device signals. Do not let go of it or turn away while it is in the client.", "If the client moves, a loose probe can go deeper or fall out. A thermometer can tear the rectum.", "Chiu et al. (2007); standard nursing practice"),
 (False, "Remove the probe, discard the cover and wipe the client. Remove your gloves and clean your hands. Then cover the client.", "Used gloves would carry bowel microorganisms to the bedding.", CLEAN),
 (False, "Put on new gloves. Disinfect the probe, its handle and the device.", "The handle can carry resistant bacteria to the next client.", "Livornese et al. (1992); " + CLEAN),
 (False, END + ". Record the temperature with \"rectal\".", "A rectal reading is usually higher than an oral one.", "Lapum et al. (2021)"),
]) + '''
''' + box("life", "Temperature across the lifespan", '''<ul>
<li><strong>Babies and young children:</strong> the Canadian Paediatric Society calls the rectal route the most accurate from birth to 5 years. The armpit is the alternative up to age 2, and the ear or armpit from 2 to 5. Over age 5, the mouth is the most accurate (Canadian Paediatric Society, 2022). Newborn technique is in Section 20.1.</li>
<li><strong>Older adults</strong> often have a lower normal temperature, so a small rise can matter (Lapum et al., 2021). Some have no fever with a serious infection. New confusion, a fall or poor appetite may come first.</li>
<li><strong>Glass mercury thermometers and fever strips</strong> should not be used: the first can break and release a poison, and the second are not accurate (Canadian Paediatric Society, 2022).</li>
</ul>''') + box("rn", "Temperature in critical illness and in long-term care", '''<p><strong>The unstable client.</strong> For adults in intensive care, the North American guideline on new fever prefers a central thermometer. This is one in the bladder, the esophagus or the pulmonary artery. It is used when it is already in place, or when an exact temperature will decide the treatment. Without one, it prefers the mouth or the rectum to the ear, armpit or forehead (O'Grady et al., 2023). If a client on your unit becomes unstable, ask whether the route that suited a routine check is still good enough. When you plan care with the team, weigh a rectal reading against its risks.</p>
<p><strong>The frail older client.</strong> More than half of long-term care residents with a serious infection do not have a typical fever. The infectious diseases guideline for these homes counts any of the following as a fever: one oral reading above 37.8 °C, repeated oral readings above 37.2 °C (rectal above 37.5 °C), or a rise of more than 1.1 °C above the resident's baseline (High et al., 2009). This is lower than the 38.0 °C used in the rest of this book. It works only if the team knows the baseline, so make sure that a healthy-day temperature is in the record and that the staff who take the readings know which change to bring to you. Look at the breathing rate, alertness and intake at the same time.</p>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report a temperature of 38.0 °C or higher by any route, a repeated reading that is above or below the usual range for the route, and shivering. A temperature of 35.0 °C or lower scores the full 3 points on NEWS2 and needs an urgent review. The armpit reads low, so a usual armpit reading can score points. If an armpit reading is 36.0 °C or lower, measure again right away in the mouth or ear, and use that reading for the score. If you cannot, or if the client looks unwell, act on the low reading. Any change together with a fast pulse, fast breathing, low blood pressure or new confusion can be a sign of sepsis, and minutes matter (Section 5.11).</p>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-06-03 0805. T 38.4 °C tympanic, R ear (37.1 °C tympanic at 2000). Skin warm and flushed, shivering. Alert, oriented. P 104 reg, RR 20, BP 118/70, SpO₂ 96% RA. RN M. Sato informed at 0808. Will repeat T in 1 hour. ——— A. Student, PN student")

RADIAL = skill_open(
 '<p>Each time the left side of the heart contracts, a wave of pressure travels down the arteries. You can feel it where an artery lies close to the skin over something firm (<a href="#fig-pulse_sites">{{ref:pulse_sites}}</a>). The radial pulse, at the wrist, is the easiest to reach. It tells you the rate, the rhythm, the force, and whether blood is reaching the hand.</p>{{fig:pulse_sites}}',
 "Who does this", '<p>Taking a pulse is not a controlled act and needs no order. RNs, RPNs and students under supervision do it. If the radial pulse is irregular, weak or hard to count, take the apical pulse (Section 5.3).</p>',
 ["A watch or clock that shows seconds", "Stethoscope, in case you need to listen to the apical pulse"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 5.7 Measuring the radial pulse (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Ask about activity, pain, caffeine, smoking and heart medications.", "All of these change the rate.", "Section 1.1; Lapum et al. (2021)"),
 (False, "Have the client sit or lie at rest, with the forearm supported and the wrist relaxed.", "Tension makes the pulse harder to feel.", "Standard nursing practice"),
 (False, "Put the pads of your first two or three fingers in the groove on the thumb side of the wrist, just below the base of the thumb (<a href=\"#fig-radial\">{{ref:radial}}</a>). Do not use your own thumb.", "Fingertips are sensitive. The thumb has a pulse of its own, and you may count it by mistake.", "Lapum et al. (2021)"),
 (False, "Press down until you feel the pulse clearly, then ease off a little.", "Too much pressure closes the artery. Too little misses weak beats.", "Lapum et al. (2021)"),
 (True, "Feel the rhythm before you count. Is the space between beats even?", "The rhythm decides how you count. An irregular pulse may be atrial fibrillation that nobody has found yet, and it raises the risk of stroke.", "BC Guidelines (2023); Lapum et al. (2021)"),
 (False, "Count for a full 60 seconds. If the pulse is regular and your agency allows it, you may count for 30 seconds and multiply by 2.", "Counting longer gives a truer rate, above all when the beats are uneven.", "Ernstmeyer &amp; Christman (2023); Lapum et al. (2021); Sneed &amp; Hollerbach (1992)"),
 (False, "Judge the force: 0 absent, 1+ weak, 2+ normal, 3+ bounding.", "Force reflects how much blood each beat sends out.", "Lapum et al. (2021)"),
 (False, "Feel both wrists at the same time, on a first assessment or when the hands look or feel different.", "Unequal pulses can mean a narrowed or blocked artery.", "Lapum et al. (2021)"),
 (True, "If the pulse is irregular, weak, below 60 or above 100, or does not match the monitor, count the apical pulse for 60 seconds.", "Some beats may not reach the wrist.", "Sneed &amp; Hollerbach (1992); Lapum et al. (2021)"),
 (False, END + ". Record the rate, site, rhythm and force.", "\"88\" alone does not tell the next nurse that the pulse was irregular.", "CNO ({y:documentation})"),
]) + '''
{{fig:radial}}
''' + box("deeper", "15, 30 or 60 seconds?", '''<p>You may still see nurses count for 15 seconds and multiply by 4. One missed beat then becomes an error of 4. In one study, 94 nurses and students counted the pulse of a man with atrial fibrillation. Counting at the apex and counting for 60 seconds were the most accurate, yet the average error was still 8 to 20 beats per minute (Sneed &amp; Hollerbach, 1992). It was a small study with one client, and the gain from counting longer was modest. It is a good reason to count for longer, and to ask for an electrocardiogram (ECG) when the rhythm is new.</p>''') + box("safety", "A new irregular pulse matters", '''<p>An \"irregularly irregular\" pulse, with no pattern at all, suggests <strong>atrial fibrillation (AF)</strong>. People with AF have 3 to 5 times the usual risk of ischemic stroke (Heart and Stroke Foundation of Canada, n.d.). Canadian guidance recommends a pulse check in people 65 and older when they come for care, and an ECG or a Holter monitor to confirm (BC Guidelines, 2023). Your fingers may be the first to find it.</p>
<p>When you check the carotid pulse, press gently and on one side only. Pressing both at once can cut blood flow to the brain (Lapum et al., 2021).</p>''') + box("life", "Pulse across the lifespan", '''<ul>
<li><strong>Infants and children under 5:</strong> the radial pulse is hard to feel. Use the apical or brachial pulse and count for a full minute (Lapum et al., 2021). Normal rates are in Section 20.5.</li>
<li><strong>Children, teenagers and young adults</strong> often have a pulse that speeds up as they breathe in and slows as they breathe out (sinus arrhythmia). This is normal (Lapum et al., 2021).</li>
<li><strong>Older adults:</strong> AF becomes more common with age, so feel the rhythm every time.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report a new irregular pulse, a rate below 60 or above 100 that is not usual for the client, a pulse that is weak or missing on one side, and any change in pulse with dizziness, chest pain, shortness of breath or fainting. Chest pain or fainting is an emergency: call for help first.</p>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-06-08 0910. Radial P 92, irregular, 2+, equal bilaterally. No previous record of irregular rhythm. Apical P 96, irregular, counted over 60 s. Denies chest pain, dizziness or palpitations. BP 134/78 manual, L arm, sitting. RN M. Sato informed at 0915; 12-lead ECG ordered by J. Roy, NP. ——— A. Student, PN student")

APICAL = skill_open(
 '<p>The <strong>apical pulse</strong> is the heartbeat heard through a stethoscope at the apex, the lower tip of the heart. It is the most reliable pulse at the bedside, because you are listening to the heart itself and not to a wave that has to travel to the wrist. Use it when the radial pulse is irregular, weak or hard to count, in children under 5, and before some heart medications, such as digoxin (Lapum et al., 2021).</p>{{fig:apical_landmarks}}',
 "Who does this", '<p>Listening to the apical pulse is not a controlled act and needs no order. RNs, RPNs and students under supervision do it. Chapter 6 (Section 6.4) teaches a full cardiac assessment and the heart sounds.</p>',
 ["Stethoscope with a diaphragm and a bell", "A watch or clock that shows seconds", "Disinfectant wipes for the earpieces and chest piece"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 5.8 Measuring the apical pulse (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Close the curtain, and explain that you need to listen on the skin of the left chest.", "This is a private area. An explanation prevents distress.", "Section 1.1"),
 (False, "Disinfect the stethoscope. Have the client sit, or lie with the head raised. Uncover only the left side of the chest.", "Stethoscopes carry microorganisms. Sitting up brings the heart closer to the chest wall.", "PIDAC (2026)"),
 (False, "Find the site: feel the sternal angle, the ridge below the notch of the neck. Slide to the client's left into the second space, and count down to the fifth (<a href=\"#fig-apical_landmarks\">{{ref:apical_landmarks}}</a>). Move out to the midclavicular line.", "The fifth intercostal space at the left midclavicular line is where an adult's apical beat is heard best.", "Lapum et al. (2021)"),
 (False, "If breast tissue covers the site, ask the client to move it, or lift it with the side of your hand after asking.", "You need the chest wall, and the client's permission.", "Lapum et al. (2021)"),
 (False, "Warm the diaphragm in your hand, and place it firmly on bare skin (<a href=\"#fig-apical_listen\">{{ref:apical_listen}}</a>).", "Clothing rubs and hides the sounds.", "Lapum et al. (2021)"),
 (False, "Listen for \"lub-dub\". Each pair is one beat. Decide whether the rhythm is regular before you start to count.", "Counting both sounds doubles the rate.", "Lapum et al. (2021)"),
 (True, "Count for a full 60 seconds.", "A shorter count can miss pauses and extra beats.", "Sneed &amp; Hollerbach (1992); Lapum et al. (2021)"),
 (True, "Before a medication that slows the heart, compare the rate with the limits in the order. If it is outside them, or below 60 in an adult whose order gives no limit, do not give the dose. Call the prescriber.", "Digoxin and beta blockers can slow the heart to a dangerous rate. A very slow pulse is a sign of too much digoxin. An order with no limit does not mean that any rate is safe. The limit of 60 is for adults: for a child, ask the prescriber for one.", "Pharmascience Inc. (2022); Chippewa Valley Technical College et al. (2023); the order"),
 (False, "If the rhythm is irregular, ask a second nurse to help you check for a pulse deficit (Section 5.4).", "Beats may be heard but not reach the arteries.", "Standard nursing practice"),
 (False, END + ". Disinfect the stethoscope. Record the rate as \"apical\", with the rhythm.", "The next count needs to be done the same way to be compared.", "PIDAC (2026); CNO ({y:documentation})"),
]) + '''
''' + box("teach", "If you cannot hear it", '''<p>Turn off the television and ask visitors to pause. Check that the chest piece is turned to the side you are using, and that the earpieces point forward. Ask the client to lean forward or roll a little to the left, which brings the apex closer to the chest wall. Then move the diaphragm a finger's width at a time around the site.</p>''') + '''{{fig:apical_listen}}''' + box("life", "Apical pulse across the lifespan", '''<ul>
<li><strong>Infants and young children:</strong> the site is higher, at the fourth intercostal space at the midclavicular line (Lapum et al., 2021). Use a pediatric chest piece, and listen while the child is calm. Section 20.5 gives the details.</li>
<li><strong>Pregnancy:</strong> the uterus pushes the heart upward and to the left late in pregnancy, so the apex may be higher and farther out.</li>
<li><strong>Clients with a large body, a barrel chest or an enlarged heart:</strong> the sounds may be faint or farther to the left. Find the place where they are loudest, and write it down.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report an apical rate below 60 or above 100 that is new for the client, a new irregular rhythm, long pauses, and a rate outside the limits in a medication order. Include the blood pressure and how the client feels.</p>
<p>In a client with atrial fibrillation (AF) who takes digoxin, report at once a slow pulse that has become <strong>regular</strong>. The pulse in AF is usually irregular. A slow, regular one can mean heart block, which too much digoxin can cause (Balta et al., 2022; Pharmascience Inc., 2022).</p>
''' + sbar("\"This is Amina Yusuf, RPN on 3 North, calling about Henrik Larsen, born May 9, 1944. His apical pulse is 48, and his digoxin is due now.\"",
 "\"He takes digoxin every morning for atrial fibrillation. His apical rate was 66 yesterday and 70 the day before, and irregular both times.\"",
 "\"Today his pulse is slow and regular, and that is new. I am worried about too much digoxin. His blood pressure is 112/64. He says he feels queasy and has not eaten breakfast. I have not given the dose, because the order says to hold it and call if the rate is below 60.\"",
 "\"Could you see him now? Do you want an ECG, a digoxin level and electrolytes? I will check his pulse again in 15 minutes.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-06-12 0830. Apical P 48, regular (66, irregular, on 2026-06-11), counted over 60 s at 5th ICS L MCL. BP 112/64 R arm, sitting. Reports nausea, ate no breakfast. Digoxin 0.125 mg PO due 0830 held as per order (hold if AP below 60). J. Roy, NP, notified at 0835. ——— A. Yusuf, RPN")

DEFICIT = skill_open(
 '<p>A <strong>pulse deficit</strong> is the difference between the apical rate and the radial rate, counted over the same minute. In a healthy person the two are equal. When the heart beats too early or too weakly, there is a sound at the apex but no wave at the wrist (Table 5.9 and <a href="#fig-af_pulse">{{ref:af_pulse}}</a>). A deficit shows that some heartbeats are not moving enough blood. It is most often seen in atrial fibrillation (AF).</p>{{fig:af_pulse}}',
 "Who does this", '<p>This is not a controlled act and needs no order. It takes two people who can count a pulse, usually two nurses. Interpreting a new deficit and deciding what to do may be complex, so an RPN consults the RN or the prescriber when the finding is new or the client is not stable (CNO, {y:rpn}, {y:scope}).</p>',
 ["Stethoscope, disinfected", "<strong>One</strong> watch or clock that both nurses can see", "A second nurse"]) + '''
{{tab:deficit}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 5.10 Measuring an apical–radial pulse deficit with two nurses (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Explain why there are two of you.", "Two nurses and a stethoscope can be alarming.", "Section 1.1"),
 (False, "Have the client rest, sitting or lying. Agree on who listens and who feels.", "A clear plan avoids a second try.", "Standard nursing practice"),
 (False, "Nurse A finds the apical site (Section 5.3). Nurse B finds the radial pulse (Section 5.2).", "Both need a steady signal before counting starts.", "Standard nursing practice"),
 (False, "Use one watch, placed where both can see it. Nurse A says \"start\" and \"stop\".", "Two watches, or two start times, can create a deficit that is not there.", "Standard nursing practice"),
 (True, "Both nurses count at the same time, silently, for a full 60 seconds.", "The rate in AF changes from moment to moment. Counts that are not taken together cannot be compared.", "Sneed &amp; Hollerbach (1992)"),
 (False, "Each nurse says their number only after both have finished. Subtract the radial rate from the apical rate.", "Hearing the other number first can change what you report.", "Standard nursing practice"),
 (False, "If the radial rate comes out higher than the apical rate, count again.", "That is not possible. One of you miscounted.", "Standard nursing practice"),
 (True, "If there is a new deficit, take the blood pressure and SpO₂. Ask about dizziness, chest pain, shortness of breath and palpitations.", "You are looking for signs that the heart is not pumping enough blood.", "BC Guidelines (2023)"),
 (False, END + ". Record both rates, the deficit and who counted.", "The trend shows whether treatment is working.", "CNO ({y:documentation})"),
]) + '''<p class="small">Source note: No Ontario or Canadian source was found in December 2026 for two nurses counting together for 60 seconds (step 6). A U.S. study of counting in atrial fibrillation (Sneed &amp; Hollerbach, 1992) is cited instead.</p>
''' + box("judge", "Alone? Be honest about it", '''<p>If no second person is free, you can count the apical pulse for 60 seconds, then the radial pulse for the next 60. The two minutes are different, so the result is only a rough check. Write that the counts were one after the other. Two other clues also point to a deficit: the pulse rate on the oximeter is much lower than the rate on the heart monitor, or you feel fewer beats at the wrist than you hear while your hand and stethoscope are both in place.</p>''') + box("life", "Who may have a deficit", '''<ul>
<li><strong>Older adults</strong> have AF more often, and may feel only tired or dizzy. Check for a deficit whenever the pulse is irregular.</li>
<li><strong>Clients with extra (premature) beats</strong> can have a deficit that comes and goes.</li>
<li><strong>Children</strong> rarely need this skill. Use the apical pulse alone.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report any new deficit, a deficit that is getting larger, and any deficit in a client who is dizzy, short of breath, has chest pain or has low blood pressure. In a client with known AF, compare it with the last recorded value.</p>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-06-17 1420. Apical P 104, radial P 88, counted together over 60 s with L. Haddad, RN. Pulse deficit 16. Both irregular; radial force varies 1+ to 2+. BP 126/74 manual, R arm, sitting. SpO₂ 95% RA. Reports fatigue, denies chest pain or dizziness. J. Roy, NP, notified at 1425. ——— A. Yusuf, RPN")

RESP = skill_open(
 '<p>A change in breathing rate can be an early sign that a client is getting worse. It is also the vital sign that is easiest to guess instead of count. One respiration is one breath in and one breath out: one rise and one fall of the chest. You are looking at the rate, the depth, the rhythm and how hard the client is working. Trouble breathing is called <strong>dyspnea</strong>, a word that you will often see in charts.</p>',
 "Who does this", '<p>Counting respirations is not a controlled act and needs no order. RNs, RPNs and students under supervision do it. Section 6.3 covers listening to the lungs.</p>',
 ["A watch or clock that shows seconds", "Good light, and a clear view of the chest or abdomen"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 5.11 Counting respirations (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Include respirations when you explain that you are taking a set of vital signs.", "The client has agreed to the assessment. You do not need to announce the moment you start to count.", "Section 1.1"),
 (False, "Wait until the client is at rest and is not talking, eating or just back from walking.", "Activity and talking change the rate.", "Lapum et al. (2021)"),
 (False, "When you finish counting the pulse, keep your fingers on the wrist and begin to count breaths without saying so.", "People who know they are being watched breathe more slowly, by about 2 breaths a minute in one study.", "Hill et al. (2018)"),
 (False, "Watch the chest or upper abdomen rise and fall. If you cannot see it, rest the client's arm across their chest, with your hand still on the wrist.", "Thick clothing and blankets hide shallow breaths.", "Lapum et al. (2021)"),
 (True, "Count for a full 60 seconds. One rise and one fall is one breath.", "Counts of 15 or 30 seconds come out too low, and the error is multiplied. With 30 seconds, up to 40% of early warning scores could be wrong.", "Hill et al. (2018); Drummond et al. (2020)"),
 (False, "Note the rhythm, depth and effort (see <a href=\"#fig-breaths\">{{ref:breaths}}</a> for patterns): use of neck muscles, skin pulling in between the ribs, flared nostrils, noisy breathing, or leaning forward to breathe.", "A client who is working hard can be in danger even when the rate looks normal.", "Lapum et al. (2021)"),
 (False, "Look at the lips, inside of the mouth, palms and nail beds for a blue or grey colour, in good light.", "In dark skin, the colour change is easiest to see in the mouth, palms and nail beds.", "Standard nursing practice"),
 (True, "If the rate is below 12 or above 20, or breathing looks difficult, check SpO₂ and the other vital signs now. Stay with the client.", "The rate alone does not tell you how much oxygen is in the blood.", "RCP (2017)"),
 (False, END + ". Record the number you counted, not an estimate.", "A chart full of \"16\" or \"18\" hides the change that matters.", "CNO ({y:documentation})"),
]) + '''
{{fig:breaths}}
{{tab:breaths}}
''' + box("safety", "Count it every time", '''<p>You may still see respirations written as 16 or 18 for every client on a unit. That hides change. In the NEWS2 early warning score, breathing rate can earn as many points as blood pressure: a rate of 21 to 24 scores 2 points, and 25 or more scores 3 (RCP, 2017). A guess can cancel a call for help that the client needed.</p>''') + box("life", "Respirations across the lifespan", '''<ul>
<li><strong>Newborns and infants</strong> breathe with the abdomen, and the rhythm is uneven with short pauses. Watch the abdomen and always count for a full minute (Lapum et al., 2021). Section 20.1 covers newborns.</li>
<li><strong>Older adults:</strong> a rise in the breathing rate can be the first sign of pneumonia, often before fever or cough.</li>
<li><strong>Clients who take opioids:</strong> count the rate before and after each dose, and check how easily the client wakes. Slow, shallow breathing in a client who is hard to wake is an emergency (Chapter 19).</li>
<li><strong>Near the end of life,</strong> breathing may become irregular with pauses. Tell the family that this is expected.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report a rate below 12 or above 20 that is new for the client, hard work to breathe, pauses in breathing, or any rise in rate with fever or confusion. Call your agency's emergency number at once if the client is not breathing, is gasping or cannot speak in full sentences.</p>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-06-22 1605. RR 24, counted over 60 s at rest (18 at 1200). Regular, shallow, using neck muscles. Speaks in short phrases. Alert, oriented. SpO₂ 92% RA, P 108 reg, BP 138/82, T 38.2 °C oral. NEWS2 = 6. Emergency number called 1606. HOB raised to 45 degrees. RN M. Sato at bedside 1607. Rapid response team arrived 1610. ——— A. Student, PN student")
