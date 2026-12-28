from lib import steps, box, table, doc, sbar, skill_open

START = "Complete the before-care routine (Section 1.1)"
END = "Complete the after-care routine (Section 1.1)"
HCO = "Health Canada (2022)"
CH = "Statistics Canada (2016)"
RCP = "RCP (2017)"

SPO2 = skill_open(
 '<p>A pulse oximeter shines red and infrared light through a finger, toe or earlobe and estimates how much of the hemoglobin in the arteries is carrying oxygen. The result, <strong>SpO₂</strong>, is a percentage. It is quick and painless. It is also an estimate: it can be wrong, and it does not measure how well the client is breathing out carbon dioxide or how much hemoglobin they have.</p>{{fig:spo2_finger}}',
 "Who does this", '<p>Pulse oximetry is not a controlled act and needs no order. RNs, RPNs and students under supervision do it. Giving oxygen in response to the number is a different decision with its own rules: see Chapter 16.</p>',
 ["Pulse oximeter licensed as a medical device in Canada", "A sensor made for the site (finger, earlobe, forehead or toe)", "A watch, to count the pulse for comparison", "Nail polish remover, and a warm blanket", "Disinfectant wipes"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 5.20 Measuring oxygen saturation (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Look at the client first: colour, effort, alertness. If they are struggling to breathe, call for help before you measure.", "The number must never delay help. Seriously ill clients get oxygen right away.", "O'Driscoll et al. (2017)"),
 (False, "Note whether the client is on room air or oxygen, and how much.", "SpO₂ means little unless you know what the client is breathing.", "Standard nursing practice"),
 (False, "Choose a warm site with good blood flow. Use the hand on the side away from the blood pressure (BP) cuff. Warm a cold hand, or use an earlobe sensor (<a href=\"#fig-spo2_ear\">{{ref:spo2_ear}}</a>).", "The sensor needs a pulse to read. Cold, poor circulation and an inflated cuff all weaken the signal.", HCO + "; Lapum et al. (2021)"),
 (False, "Remove dark nail polish, or choose another finger. Artificial or very long nails may stop the sensor from fitting.", "These can block the light or hold the sensor away from the skin.", HCO + "; Aggarwal et al. (2023)"),
 (False, "Place the sensor with the light directly opposite the detector. Keep the hand still and at rest, out of bright light.", "Poor fit, movement and bright light cause false readings.", HCO),
 (False, "Wait for a steady signal. Check that the pulse rate on the screen matches the pulse you count (<a href=\"#fig-spo2_finger\">{{ref:spo2_finger}}</a>).", "If the two pulse rates do not match, do not trust the SpO₂.", "Lapum et al. (2021)"),
 (False, "Compare the number with the client's target and earlier readings, and with how they look and breathe.", "A trend is more reliable than a single number.", HCO),
 (True, "If the reading and the client do not match, try another site. If you are still in doubt, act as if the oxygen is low, and ask about an arterial blood gas.", "The oximeter may read higher than the true value, most often in clients with dark skin.", HCO),
 (False, "If the sensor stays on, move it and check the skin at least as often as the manufacturer directs.", "Pressure and warmth can injure the skin.", "Manufacturer's directions"),
 (False, END + ". Disinfect the sensor. Record SpO₂, the site, and \"RA\" (room air) or the oxygen device and flow.", "\"94%\" on room air and \"94%\" on 5 L are very different clients.", "PIDAC (2026); CNO ({y:documentation})"),
]) + '''
{{fig:spo2_ear}}
<h2 id="{ID}-skin">Skin tone and hidden low oxygen</h2>
<p>Pulse oximeters are less accurate in people with dark skin. The error usually goes in the dangerous direction: the screen shows a higher number than the blood gas. This is called <strong>occult</strong>, or hidden, <strong>hypoxemia</strong> (Table 5.21).</p>
{{tab:spo2_gap}}
<ul>
<li>In a large study of hospital clients in the United States, the oximeter read 92% to 96% while the true saturation was below 88%. This happened nearly three times as often in Black clients as in White clients (Sjoding et al., 2020).</li>
<li>A systematic review found that oximeters read about 1.1 percentage points too high, on average, in people with high levels of skin pigmentation (Shi et al., 2022). An average error this small can still hide a large error in one person.</li>
<li>Health Canada says that regulated oximeters are usually within 2% to 4% of the blood gas, and are less accurate as the true saturation falls (Health Canada, 2022).</li>
</ul>
<p>This is a fault in the device, not in the client. Do not wait for the number to fall before you act. A rising breathing rate, restlessness, new confusion or harder work to breathe counts as evidence, whatever the screen says.</p>
''' + box("deeper", "Does nail polish really matter?", '''<p>You may have been taught that nail polish always has to come off. A systematic review found that its effect on SpO₂ is small and not usually important to care. Black and brown polish were the most likely to stop the sensor from reading at all (Aggarwal et al., 2023). Health Canada still lists polish, artificial nails and very long nails among the causes of error (Health Canada, 2022). So remove it or change fingers when that is easy, and do not delay an urgent reading to look for polish remover.</p>''') + box("safety", "When 98% is not good news", '''<ul>
<li><strong>Carbon monoxide poisoning:</strong> most oximeters cannot tell carbon monoxide from oxygen. Ignore a normal or high reading, and ask for a blood test (O'Driscoll et al., 2017). The SpO₂ can look normal in a client who is dying. Think of it after a fire, or when several people in one home have headaches.</li>
<li><strong>Severe anemia or blood loss:</strong> the hemoglobin that remains may be full of oxygen, but there is not enough of it (Lapum et al., 2021).</li>
<li><strong>Opioids or sleepiness while on oxygen:</strong> SpO₂ can stay normal while the client breathes too slowly and carbon dioxide builds up. Count the respirations (Section 5.5).</li>
<li><strong>Shock and very cold hands:</strong> the device may show a number from a poor signal. Check the pulse.</li>
</ul>''') + box("life", "Oximetry across the lifespan", '''<ul>
<li><strong>Newborns and infants</strong> need a wrap-around sensor on the foot or hand. A finger clip does not fit. See Section 20.1.</li>
<li><strong>Older adults</strong> may have cold hands, tremor or poor circulation. An earlobe sensor may work better.</li>
<li><strong>Clients with chronic obstructive pulmonary disease (COPD)</strong> or another condition in which carbon dioxide builds up may have a target of 88% to 92%. The prescriber sets it. Do not assume it from the diagnosis (Section 16.2).</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report a SpO₂ below the client's target, a fall of 3% or more from the client's usual value (O'Driscoll et al., 2017), a new need for oxygen, and any reading that does not fit how the client looks. If the client is in distress, call your emergency number first.</p>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-07-07 1410. SpO₂ 94% RA, R index finger, good signal, P on oximeter 98 (radial 98). RR 24 (18 at 1000), restless, says \"I can't get enough air\". Repeated L earlobe: 93% RA. Reading may be falsely high in relation to presentation. HOB raised. K. Boateng, RN, at bedside 1412; ABG requested. ——— S. Whitford, RPN")

HWB = skill_open(
 '<p>Weight is used to calculate medication doses, plan nutrition and track fluid. Height is needed for body mass index (BMI) and for many doses. A wrong weight can lead to a wrong dose, so measure it. Do not estimate it or copy an old value (Institute for Safe Medication Practices Canada [ISMP Canada], 2016). For many people, being weighed is also stressful. How you do it decides whether they come back.</p>{{fig:scale}}',
 "Who does this", '<p>Measuring height, weight and waist is not a controlled act and needs no order. RNs, RPNs, students and, in many settings, unregulated care providers do it. The nurse interprets the result. Use a mechanical lift with a scale only if you have been trained on it (Section 3.7).</p>',
 ["Calibrated scale for this client: standing, chair, wheelchair (<a href=\"#fig-scale\">{{ref:scale}}</a>), bed or lift scale, with enough capacity", "Wall-mounted height measure (stadiometer)", "Flexible, non-stretch tape measure", "Clean paper or a wipe for the scale platform", "A private space"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 5.22 Measuring height, weight and waist (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Ask permission to measure, explain why it is needed, and do it in private. Do not say the number aloud where others can hear.", "Many people have felt shamed in health care because of their size. Asking first is a national recommendation.", "Wharton et al. (2020)"),
 (True, "Check the scale's weight limit. Use a chair, bed or lift scale if the client cannot stand steadily on their own.", "Scales are small, raised and easy to fall from.", "Seca (2024)"),
 (False, "Zero the scale. Ask the client to remove shoes, heavy clothing, and items in their pockets.", "Shoes and a coat can add more than a kilogram.", CH),
 (False, "Help the client onto the scale. Stay within reach until they have stepped off it.", "People can fall as they step on or off.", "Seca (2024)"),
 (True, "Ask the client to stand still in the centre of the scale, not holding on. Read the weight in <strong>kilograms</strong>. Check that the display is not in pounds.", "Holding on lowers the weight. In one Canadian case, a weight in pounds was charted as kilograms. The client got about double the dose of a blood thinner, which contributed to a bleed in the brain.", "ISMP Canada (2016); " + CH),
 (False, "For height: have the client stand with the feet together and the heels, buttocks, upper back and head against the measure, looking straight ahead (Table 5.23).", "Slouching or looking up changes the height.", CH),
 (False, "Ask for a deep breath in and hold. Lower the headpiece onto the top of the head, pressing the hair flat, and read at eye level (<a href=\"#fig-stadiometer\">{{ref:stadiometer}}</a>).", "A deep breath straightens the spine.", CH),
 (False, "For waist: stand beside the client. Find the lowest rib and the top of the hip bone. Put the tape level around the body halfway between them, on bare skin, snug but not pressing in. Read it at the end of a normal breath out.", "The usual trouser line is too low. Measuring in the same place every time makes the numbers comparable.", "Health Canada (2016); " + CH),
 (False, "Compare the weight with the last one. If it has changed by more than 2 kg and you cannot explain it, reweigh before you record it.", "A large sudden change is either an error or an important finding.", "Standard nursing practice"),
 (False, "Calculate BMI if it is needed: weight in kilograms divided by height in metres squared.", "BMI compares weight with height.", "Health Canada (2016)"),
 (False, END + ". Help with clothes and shoes. Clean the scale. Record the weight in kg, the type of scale and what the client wore.", "The next weight must be taken in the same way.", "PIDAC (2026); CNO ({y:documentation})"),
]) + '''<p class="small">Source note: No Ontario or Canadian source was found in December 2026 for step 3. The directions of a maker of medical scales (Seca, 2024) are cited instead.</p>
{{tab:height}}
{{fig:stadiometer}}
<h2 id="{ID}-daily">Daily weights</h2>
<p>A daily weight is the simplest way to follow fluid in clients with heart failure, kidney disease or swelling. One litre of fluid weighs about one kilogram. Weigh at the same time each day, before breakfast and after the client has passed urine, on the same scale and in similar clothes (Island Health, 2012; Royal Victoria Regional Health Centre, n.d.).</p>
<p>In heart failure, Canadian teaching sheets ask clients to call when they gain <strong>more than 2 kg in 2 days, or more than 2.5 kg in 1 week</strong> (Island Health, 2012; Royal Victoria Regional Health Centre, n.d.). The numbers differ a little. The Ontario clinic's own diary says to call sooner, for more than 1 kg in one day. Use the numbers on the client's own plan. A bed scale must be zeroed with the same linens and equipment each time.</p>
<h2 id="{ID}-bmi">Body mass index and its limits</h2>
<p>Example: a client weighs 69 kg and is 173 cm (1.73 m) tall. BMI = 69 ÷ (1.73 × 1.73) = 69 ÷ 2.99 = 23 kg/m².</p>
''' + table("Table 5.24 Canadian body weight classification for adults", ["BMI (kg/m²)", "Classification used by Health Canada", "Risk of health problems in a population"], [
 ["Below 18.5", "Underweight", "Increased"], ["18.5 to 24.9", "Normal weight", "Least"], ["25.0 to 29.9", "Overweight", "Increased"],
 ["30.0 to 34.9", "Obese class I", "High"], ["35.0 to 39.9", "Obese class II", "Very high"], ["40.0 and above", "Obese class III", "Extremely high"]],
 "Source: Health Canada (2016). Not for people under 18 or who are pregnant or breastfeeding. A waist of 102 cm or more in men, or 88 cm or more in women, adds to the risk when BMI is 18.5 to 34.9.") + box("deeper", "What BMI cannot tell you", '''<p>BMI was built from data on large groups. It is not a direct measure of body fat, and it does not tell you whether one person is healthy. Health Canada (2016) warns that it can mislead in people who are very muscular or naturally very lean, in young adults who are still growing, in adults over 65 and in some ethnic and racial groups. For people over 65, the healthiest range may begin a little higher and reach into the "overweight" range.</p>
<p>The Canadian obesity guideline defines obesity by the effect of body fat on health, not by size alone (Wharton et al., 2020). So use BMI as one screening number. Do not use it as a diagnosis, and never as a comment on the person.</p>''') + box("teach", "Words that keep people in care", '''<ul>
<li>Say, "I need your weight to work out your medication dose. Is it all right if we do that now? You do not have to look at the number."</li>
<li>Say "a person with obesity" or "a larger body" if the client prefers it. Do not say "morbidly obese".</li>
<li>If the client says no, ask what would help, explain why the weight is needed, and document the refusal.</li>
<li>Do not praise weight loss until you know why it happened. It can be a sign of cancer, depression, hunger or an eating disorder.</li>
</ul>''') + box("life", "Body measurements across the lifespan", '''<ul>
<li><strong>Infants and children:</strong> weigh to the nearest 10 g on an infant scale, measure length lying down under age 2, and plot on a growth chart. See Section 20.2. Adult BMI categories do not apply.</li>
<li><strong>Pregnancy:</strong> BMI is calculated from the weight before pregnancy.</li>
<li><strong>Older adults</strong> lose height as the spine changes. A loss of height can be a sign of spinal fractures from osteoporosis, so measure it. If the client cannot stand, your agency may use knee height or arm span.</li>
<li><strong>Unplanned weight loss</strong> in an older adult is a warning sign of malnutrition at any BMI (Chapter 8).</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report a weight gain of more than 2 kg in 2 days, or the amount on the client's plan, above all with swelling or shortness of breath. Report unplanned weight loss, a weight that differs from the one used to calculate a medication dose, and any concern about eating.</p>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-07-09 0700. Wt 74.6 kg, standing scale #2, hospital gown, no shoes, after voiding, before breakfast (72.1 kg on 2026-07-07, same scale). Reweighed: 74.6 kg. Gain 2.5 kg in 2 days. Edema 2+ both ankles, states \"puffing\" on stairs. RR 20, SpO₂ 95% RA. RN M. Sato informed 0710. ——— A. Student, PN student")

EWS = skill_open(
 '<p>Clients on a hospital unit rarely collapse without warning. Their vital signs often drift for hours first. An <strong>early warning score</strong> turns each vital sign into points. The further a sign is from normal, the more points it earns. The total tells the team how worried to be, how often to check and who should come. This section uses the <strong>National Early Warning Score 2 (NEWS2)</strong> from the Royal College of Physicians (RCP) in the United Kingdom, which some Ontario hospitals use.</p>',
 "Your part in the score", '''<p>Taking vital signs and adding up a score is not a controlled act. RNs and RPNs both do it, and both must act on the result. An RPN whose client's score starts to rise consults the RN, and together they decide whether some or all of the care should move to the RN (CNO, {y:rpn}, {y:scope}; Vandervliet et al., 2021).</p>
<p>The score is a tool, not an order, and your agency's policy decides which tool you use and whom you call. Canada has no single required score.</p>''',
 ["A complete, freshly measured set of vital signs", "Your agency's early warning chart or electronic tool", "Your agency's escalation policy and emergency number"]) + '''
<h2 id="{ID}-score">How NEWS2 works</h2>
<p>NEWS2 gives 0 to 3 points for each of six signs, and 2 more points if the client is on oxygen. On a phone, slide the table sideways to see the last column, 0 points.</p>
''' + table("Table 5.25 NEWS2 points for adults", ["Sign", "3 points", "2 points", "1 point", "0 points"], [
 ["Respirations per minute", "8 or fewer; 25 or more", "21 to 24", "9 to 11", "12 to 20"],
 ["SpO₂ scale 1 (most clients), %", "91 or less", "92 to 93", "94 to 95", "96 or more"],
 ["SpO₂ scale 2 (target 88% to 92% only), %", "83 or less; 97 or more on oxygen", "84 to 85; 95 to 96 on oxygen", "86 to 87; 93 to 94 on oxygen", "88 to 92; 93 or more on room air"],
 ["Air or oxygen", "", "On oxygen", "", "Room air"],
 ["Systolic blood pressure, mmHg", "90 or less; 220 or more", "91 to 100", "101 to 110", "111 to 219"],
 ["Pulse per minute", "40 or less; 131 or more", "111 to 130", "41 to 50; 91 to 110", "51 to 90"],
 ["Consciousness", "New confusion, or responds only to voice, only to pain, or not at all", "", "", "Alert"],
 ["Temperature, °C", "35.0 or less", "39.1 or more", "35.1 to 36.0; 38.1 to 39.0", "36.1 to 38.0"]],
 'The values in this table are reproduced from: Royal College of Physicians. <em>National Early Warning Score (NEWS) 2: Standardising the assessment of acute-illness severity in the NHS</em>. Updated report of a working party. London: RCP, 2017. This is a plain-text study table, not the official chart. In practice, use the official colour chart, which must not be changed: <a href="https://www.rcp.ac.uk/resources/national-early-warning-score-news-2/">rcp.ac.uk</a>.') + '''
<p><strong>Scale 2</strong> is only for clients with confirmed hypercapnic respiratory failure (too much carbon dioxide in the blood), and a qualified decision maker must order it. For everyone else, including most clients with chronic obstructive pulmonary disease (COPD), use scale 1 (RCP, 2017).</p>
<h2 id="{ID}-respond">From score to action</h2>
{{tab:ews_ladder}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 5.27 Scoring and escalating with an early warning score (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Measure every sign yourself, now. Count the respirations for 60 seconds.", "A score built on guessed or old numbers is false, and it looks official.", RCP + "; Drummond et al. (2020)"),
 (True, "Check alertness and confusion. Ask the client, or someone who knows them, \"Are you (or they) more confused than usual?\" If you do not know, assume that confusion is new.", "New confusion scores 3 on its own, and no later step finds it if you miss it. It can come from infection, low oxygen or low blood pressure.", "RCP (2017, 2020)"),
 (True, "Use SpO₂ scale 1 unless an order says scale 2.", "Using scale 2 by mistake can take up to 3 points off a client with low oxygen.", RCP),
 (False, "Add the points, including 2 for oxygen. Check the sum, or let the electronic record do it.", "Adding errors are common when scores are done by hand.", "Vandervliet et al. (2021)"),
 (False, "Compare the score with the last one. For a total of 1 to 4, the nurse responsible for the client assesses them and decides how often to check. An RPN consults the RN if the score is new or rising, or if the client is not stable. Follow your agency's policy.", "A climb from 1 to 4 matters, even though both are in the same band.", RCP + "; Vandervliet et al. (2021); agency policy"),
 (True, "Look at the client. If you are worried, escalate, even if the score is low.", "The score supports clinical judgment and does not replace it.", RCP),
 (True, "<strong>3 points in one sign:</strong> tell the RN and arrange an urgent review. Check at least every hour.", "One very abnormal sign can mean danger, even when the total is low.", RCP),
 (True, "<strong>Total 5 or 6:</strong> call for an urgent review now. Check at least every hour. Ask yourself, \"Could this be sepsis?\"", "Five points is the level at which the risk of serious illness rises and prompt treatment matters.", RCP),
 (True, "<strong>Total 7 or more:</strong> call the rapid response or critical care team. Stay with the client and monitor continuously.", "This is an emergency.", RCP),
 (False, "Report with SBAR. Give the score <em>and</em> the numbers behind it, and say what you need and how soon.", "\"NEWS is 7\" means little to someone who does not use the tool.", "Section 1.6"),
 (True, "If no one comes in time, or the plan does not fit the risk, call the next person up. Keep going until the client is safe.", "Delay is the danger that the score was built to prevent.", RCP + "; Section 1.6"),
 (False, END + ". Record the vital signs, the score, whom you called and when, what they said, and when you will check again.", "The record shows that the warning was heard.", "CNO ({y:documentation})"),
]) + '''
''' + box("deeper", "What the response times mean", '''<p>NEWS2 comes with a <em>minimum</em> rate of checking (RCP, 2017): every 12 hours for a score of 0, every 4 to 6 hours for 1 to 4, every hour for 5 or 6 or for a 3 in one sign, and continuous monitoring for 7 or more. Guidance added in 2020 suggests that a client who scores 5 or 6 be assessed within 60 minutes, and one who scores 7 or more within 30 minutes (RCP, 2020). Your agency may ask for a faster response. Some scores used in Canada add other signs or use other cut-offs, so do not carry numbers from one tool to another.</p>''') + box("rn", "When the client is unstable and the score does not tell you enough", '''<ul>
<li><strong>Decide who should have this client.</strong> A rising score means that the client is more complex and less predictable. With the RPN, decide whether to consult, to share the care or to take it over (CNO, {y:rn}, {y:scope}; Vandervliet et al., 2021). Say out loud who is responsible now. Then look at the whole assignment, so that someone can stay with this client.</li>
<li><strong>Look for what hides a high score.</strong> Read the trend and the medication list, not only the total. A client who takes a beta blocker can go from 156 to 112 systolic with a pulse of 80. The total is low, and the client may be bleeding.</li>
<li><strong>Know how often the score is wrong.</strong> A study in two Ottawa hospitals looked at 5491 clients seen by a rapid response team. A NEWS2 of 5 or more picked out about 85% of those who later died in hospital, so it missed about 15%. About half of those who survived also scored 5 or more (Fernando et al., 2019). A low score does not clear a client. A high score starts your assessment and does not finish it.</li>
<li><strong>Know the goals of care before the call.</strong> If the client's plan limits treatment, tell the team at the start, and ask what would help this client most.</li>
</ul>''') + box("safety", "When the score can mislead", '''<ul>
<li><strong>Dark skin:</strong> a falsely high SpO₂ can lower the score (Section 5.9).</li>
<li><strong>Beta blockers or a pacemaker</strong> can keep the pulse slow in a client who is bleeding or septic.</li>
<li><strong>Usually high blood pressure:</strong> 112 systolic scores 0, but it may be a fall of 50 for this client.</li>
<li><strong>Spinal cord injury:</strong> the usual pulse and blood pressure are different, so the score is not reliable (RCP, 2017).</li>
<li><strong>Urine output, pain and blood loss</strong> are not in NEWS2. Report them anyway.</li>
</ul>''') + box("life", "Who should not be scored with NEWS2", '''<ul>
<li><strong>Children under 16</strong> and <strong>pregnant clients:</strong> the body responds differently to illness, so NEWS2 is not used (RCP, 2017). Use a pediatric or maternity score. Chapter 20 covers children.</li>
<li><strong>Older adults</strong> may have infection without fever. Watch the breathing rate and look for new confusion.</li>
<li><strong>Clients at the end of life:</strong> the goals of care decide what is measured. Comfort comes first, and a high score may not call for a rapid response team.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report in plain words: what changed, how fast, and what you want (<a href="#fig-call">{{ref:call}}</a>). Section 19.1 covers the rapid response team and what happens when it arrives.</p>
{{fig:call}}
''' + sbar("\"Rapid response to 3 North, bed 8. Solange Dubois, born January 30, 1958, NEWS2 of 10, up from 2 at noon.\"",
 "\"She is day 1 after bowel surgery. She has type 2 diabetes. She was walking this morning.\"",
 "\"Respirations 26, SpO₂ 94% on 2 litres, blood pressure 98/54, pulse 114, temperature 38.0, alert. Her abdomen is hard and she is sweating. I am worried about sepsis or a leak.\"",
 "\"I need you here now. I am staying with her, and the RN is checking her IV line. What else do you want ready?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-07-10 1612. RR 26 (60 s), SpO₂ 94% on 2 L/min NP (scale 1), BP 98/54 manual, R arm, P 114 reg, T 38.0 °C oral, alert and oriented. NEWS2 = 10 (3+1+2+2+2+0+0); was 2 at 1200. Abdomen firm, diaphoretic. Rapid response team called 1612, arrived 1616. K. Boateng, RN, at bedside from 1610. Dr. P. Anand notified 1618. VS continuous. ——— A. Yusuf, RPN")
