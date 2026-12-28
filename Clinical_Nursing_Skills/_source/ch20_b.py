from lib import steps, box, table, doc, sbar, skill_open

STD = "Standard nursing practice"
POL = "Agency policy"
MBN = "Manitoba Health (2019a)"
AHS = "Alberta Health Services (2023)"
SSC = "Altit et al. (2024)"
DC = "Dietitians of Canada &amp; CPS (2014)"
LAP = "Lapum et al. (2021)"

NEWBORN = skill_open('''<p>In the first hours after birth, a baby has to start breathing air, change the path of the blood through the heart, keep warm and begin to feed. Most babies do all of this well with skin-to-skin contact and little else. Your assessment finds the few who need help, and shows parents what is normal.</p>
<p>The baby is checked at birth, at set times over the first day, before going home, and at each visit after that. One Canadian schedule for a healthy full-term baby is: within 15 minutes in the first hour, at 1 hour, at 2 hours, at 6 hours, then once a shift (Manitoba Health, 2019a). <strong>Your unit's schedule comes first.</strong> A baby with a risk factor or an unusual finding is checked more often.</p>{{fig:newborncheck}}''',
 "newborn assessment", '''<p>Looking, listening, weighing and taking an armpit temperature are not controlled acts. RNs and RPNs both assess newborns when they have the knowledge, skill and judgment. A baby who is premature, ill or changing needs an RN, and the RPN consults (CNO, {y:rpn}, {y:scope}).</p>
<p><strong>Some parts do need an order or a directive:</strong> a heel prick for glucose or bilirubin, vitamin K and nirsevimab by injection, and a temperature taken in the rectum. Follow the orders and medical directives of your unit.</p>''',
 ["Newborn stethoscope with a small chest piece", "Watch or timer that shows seconds", "Digital thermometer for the armpit", "Pulse oximeter with a soft wrap-around newborn sensor", "Gloves: the skin has blood and fluid on it until the first bath", "Warm, dry blankets and a hat", "Diapers", "Infant scale and tape (Section 20.2)", "The records: birth, feeding and diapers, parent's blood type and risk factors"]) + '''
<h2 id="{ID}-normal">What to expect</h2>
{{tab:nbranges}}
<p><strong>Books and units do not agree on one normal heart rate.</strong> Canadian nursing guides use 100 to 160 beats a minute (Manitoba Health, 2019a) or 104 to 162 (Child Health BC, 2025). Others start at 110. A healthy baby in deep sleep can sit between 80 and 100, as long as the rate rises when you touch the baby (Alberta Health Services, 2023). Crying can push it well over 160. Count when the baby is calm, and count again before you report.</p>
<h3>The Apgar score</h3>
<p>The birth team scores five signs at 1 minute and 5 minutes: heart rate, breathing, muscle tone, response to touch and colour. Each gets 0, 1 or 2, so the most is 10 (MSD Manual, n.d.):</p>
<ul>
<li><strong>Heart rate:</strong> 0 if there is none, 1 if under 100, 2 if over 100.</li>
<li><strong>Breathing:</strong> 0 if there is none, 1 if slow or irregular, 2 if good, with crying.</li>
<li><strong>Tone:</strong> 0 if limp, 1 if the arms and legs bend a little, 2 if they move actively.</li>
<li><strong>Response to touch:</strong> 0 if there is none, 1 for a grimace, 2 for a sneeze or a cough.</li>
<li><strong>Colour:</strong> 0 if blue or pale all over, 1 if the body is pink and the hands and feet are blue, 2 if pink all over. In darker skin, judge by the lips, tongue and gums.</li>
</ul>
<p>A score of 7 to 10 at 5 minutes is expected (Manitoba Health, 2019a). If the score is under 7, the team usually scores again every 5 minutes. The score describes how the baby is doing right now. It does not tell you when to start helping a baby to breathe, because that cannot wait for a score. It also does not predict the future of one child (American College of Obstetricians and Gynecologists [ACOG], 2015).</p>
<h3>Skin-to-skin contact comes first</h3>
<p>A dry baby on a parent's bare chest (<a href="#fig-skin2skin">{{ref:skin2skin}}</a>) stays warmer, has a steadier heart rate and breathing, and feeds better. Start right after birth, and keep it going without a break for at least an hour, or until the first feed is done (Altit et al., 2024; Moore et al., 2025). Weighing, vitamin K and other routine care can wait until then (Public Health Agency of Canada [PHAC], 2024).</p>
{{fig:skin2skin}}
''' + box("safety", "Sudden collapse in the first hours", '''<p>Very rarely, a healthy newborn stops breathing during skin-to-skin contact or a first feed. It happens most when the face is covered, the neck is bent, or the parent is exhausted and alone (Altit et al., 2024).</p>
<p><strong>Right after birth, a member of the health care team watches the parent and baby without a break,</strong> at least through the first hour. After that, check them regularly (Altit et al., 2024): often in the first 2 hours, and then at every visit to the room. Do not leave a sleepy or sedated parent alone with a baby skin to skin. Look at:</p>
<ul>
<li><strong>Face:</strong> turned to one side and in view, with the nose and mouth clear.</li>
<li><strong>Neck:</strong> straight, with the chin up a little and not on the chest. The back is round, with the arms and legs bent.</li>
<li><strong>Cover:</strong> a dry baby, with a warm blanket up to the shoulders and never over the head.</li>
<li><strong>Parent:</strong> awake, half sitting, with no phone in hand and a calm helper near. If the parent is sleepy or unwell, move the baby to the partner or the cot.</li>
<li><strong>Baby:</strong> colour, breathing and tone.</li>
</ul>
<p>If the baby is limp, blue or not breathing, call a newborn emergency, dry and rub the baby, and start help with breathing as you are trained.</p>''') + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 20.3 Steps for newborn assessment and vital signs (★ critical step)", [
 (False, "Do the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "<strong>Check the baby's ID bands against the parent's bands.</strong> If they do not match, or one is missing, stop and tell the nurse in charge.", "A baby cannot say a name. Matching bands stops a mix-up, and no later step would catch it.", "Interior Health (2025); " + STD),
 (False, "Warm your hands and the stethoscope. Put on gloves if the baby has not been bathed.", "Cold hands cause heat loss and crying.", STD),
 (True, "<strong>Look before you touch.</strong> With the baby on the parent's chest, look at colour, effort of breathing and tone.", "A calm baby gives true findings. Grey lips, hard breathing or a limp body need help now, before any count.", SSC + "; " + AHS),
 (False, "<strong>Count breaths for a full 60 seconds.</strong> Watch the belly. Expect 30 to 60, uneven, with pauses of a few seconds.", "Newborns breathe with the belly, and in bursts. A short count can be far too high or too low.", LAP + "; " + MBN + "; Simoes et al. (1991)"),
 (True, "Listen and look for hard work: grunting, flaring nostrils, skin pulling in between or under the ribs.", "These signs matter more than the rate. They can mean infection, wet lungs or a heart problem.", AHS),
 (False, "<strong>Listen to the apical heart rate for 60 seconds</strong> (<a href=\"#fig-newborncheck\">{{ref:newborncheck}}</a>), at the fourth intercostal space in line with the middle of the left collarbone.", "The wrist pulse is too hard to feel. The rate changes with every movement, so a full minute is needed.", LAP),
 (False, "Take the temperature <strong>in the armpit</strong>. Dry the skin, put the tip high in the fold, and hold the arm down until it beeps. Expect 36.5 to 37.5 °C.", "It is safe and good enough for routine checks. Do not use the rectal route for routine checks. It can injure the bowel.", "Child Health BC (2025); " + MBN + "; " + LAP),
 (True, "If it is under 36.5 °C: skin-to-skin, dry hat, warm blankets over both. Take it again in 30 minutes, or sooner by policy. If it stays low, or is over 37.5 °C with light covers, call.", "Cold uses up sugar and oxygen. A baby with a serious infection may be cold, not hot.", AHS + "; timing is agency policy"),
 (False, "Look at the inside of the lips, the tongue and the gums for colour. Look at the whole skin in good light.", "On every skin tone, the mouth shows true blueness. Blue hands and feet alone are common on the first day.", MBN),
 (False, "Feel the head: shape, seams and soft spots (<a href=\"#fig-fontanelles\">{{ref:fontanelles}}</a>). Look at eyes, ears, mouth, neck and collarbones.", "Moulding and some swelling are common after birth. A tight or sunken soft spot, or a soft swelling that moves and grows, is not.", MBN + "; " + AHS),
 (False, "Check the cord clamp, belly, back, hips, genitals and limbs. Is the bottom open? Are there extra or missing fingers or toes? Do both arms and legs move?", "Problems found on the first day are easier to treat. A baby who moves one arm less may have a nerve or bone injury.", MBN),
 (True, "Ask and chart: first urine, first stool, feeds, vomiting. <strong>Green vomit is an emergency.</strong>", "About 95% of healthy full-term babies pass stool by 24 hours. Green means bile, and a bowel that may be blocked.", "Lemyre et al. (2018); " + AHS),
 (True, "Look for jaundice at each check in daylight: skin, whites of the eyes, gums. <strong>Any yellow colour in the first 24 hours, call now.</strong> Do not guess the level by eye.", "Looking is unreliable, above all in darker skin. Only a skin meter or a blood test gives the level.", "Ng et al. (2025)"),
 (False, "Dress the baby or return to skin-to-skin. Show the parent what you found, and what is normal.", "Parents who know normal will notice a change early.", "PHAC (2024)"),
 (False, "Do the after-care routine (Section 1.1). Put the baby on the back in a flat, empty cot, or in safe skin-to-skin contact. Chart and report.", "Sleeping on the back, on a firm flat surface, lowers the risk of sudden infant death.", "Canadian Paediatric Society [CPS] (2021)"),
]) + '''
{{fig:fontanelles}}
<h2 id="{ID}-screens">Checks and treatments in the first days</h2>
''' + table("Table 20.4 Routine care in the first days, and the nurse's part", ["Care", "What and when", "What to know"], [
 ("Vitamin K", "One injection into the thigh muscle within 6 hours of birth, after time skin to skin: 1 mg if the baby weighs more than 1500 g, 0.5 mg if 1500 g or less (Ng &amp; Loewy, 2018)", "Newborns have little vitamin K, and can bleed into the brain. Drops by mouth work less well. They are only for parents who refuse the injection, and the baby needs 3 doses of 2 mg over 6 to 8 weeks. Technique: Section 13.8"),
 ("RSV antibody (nirsevimab)", "In Ontario, from October to March: one injection into the thigh muscle before the baby goes home. 50 mg (0.5 mL) if the baby weighs less than 5 kg, 100 mg (1 mL) if 5 kg or more (Ontario Ministry of Health, 2026)", "Respiratory syncytial virus (RSV) infects the lungs, and young babies are at the greatest risk of severe illness. Nirsevimab is a ready-made antibody, not a vaccine, so it works right away, for up to 6 months. Ask if the parent had the RSV vaccine in pregnancy. If so, most babies do not need it. They still do if they were born less than 14 days after the vaccine, were born before 37 weeks, or are at high risk. Watch the baby for at least 15 minutes afterwards. Babies born from April to September are offered it from October 1. Technique: Section 13.8"),
 ("Glucose", "Only babies at risk, or with signs", "See the box below"),
 ("Heart screen", "Pulse oximetry, 24 to 36 hours", "Table 20.5. Right hand and either foot"),
 ("Hearing screen", "Offered free to every baby in Ontario, usually before the baby leaves the hospital, and by 2 months of age (corrected age, if born early) (AboutKidsHealth, 2022)", "It is quick, and the result comes right away. It does not diagnose hearing loss. It finds the babies who need a full test. If the baby goes home without it, or needs a follow-up test, make sure that the family has a visit booked and the number of the local Infant Hearing Program"),
 ("Newborn screening", "A few drops of heel blood on a card (<a href=\"#fig-heelcard\">{{ref:heelcard}}</a>). In Ontario, between 24 and 48 hours of age (Newborn Screening Ontario, n.d.)", "Finds rare diseases that can be treated. A sample taken before 24 hours must be repeated, so book it before the baby goes home. Breastfeeding or skin-to-skin contact during the prick eases the pain (PHAC, 2024; Trottier et al., 2019)"),
 ("Bilirubin", "A skin meter or blood test for every baby", "The peak is at 3 to 5 days, often at home, so the follow-up visit matters (Ng et al., 2025)"),
 ("First bath", "Wait, at least 24 hours when you can", "Later bathing is linked with less cold stress and low sugar, and with more breastfeeding. The evidence is weak (Priyadarshi et al., 2022). Dry the baby, but leave the white vernix on (PHAC, 2024)"),
 ("Eye ointment", "The CPS no longer recommends it for every baby, but Ontario law still requires it. A parent may opt out in writing if the provider finds no serious risk to the baby (Association of Ontario Midwives, n.d.)", "Testing in pregnancy works better (PHAC, 2024). Chart the request. Follow your unit's policy"),
 ("Cord care", "Keep it clean and dry. Put nothing on it. Fold the diaper below it (PHAC, 2024)", "Report redness, swelling, pus, a bad smell, or more than a few spots of blood"),
], "Times differ by province. Follow your unit's directive.") + '''
{{fig:heelcard}}
{{tab:prepost}}
''' + box("judge", "Low blood sugar: who to test, and when", '''<p>A newborn's blood sugar falls in the first hours and then rises. This is normal, so healthy babies are not tested. Test these babies, even if they look well (Narvey &amp; Marks, 2019):</p>
<ul><li>small or large for their age at birth</li><li>parent has diabetes</li><li>born before 37 weeks</li><li>short of oxygen at birth</li><li>parent took labetalol, or had steroids late in pregnancy</li></ul>
<p><strong>When:</strong> feed early, then test at 2 hours of age, and before feeds after that, every 3 to 6 hours. <strong>Act if it is under 2.6 mmol/L</strong> in the first 72 hours. For a well baby, that means sugar gel inside the cheek if ordered, a feed, and another test in 30 minutes. <strong>Under 1.8 mmol/L, call the provider now</strong>, even if the baby looks well. The baby needs sugar by IV, and gel only helps while the IV is being started.</p>
<p><strong>Test any baby at once</strong> who is jittery, limp, blue, hard to wake, breathing with pauses, feeding poorly, or crying in a weak or very high voice. A seizure is an emergency. A baby with signs needs the provider now, not only gel.</p>''') + '''
{{fig:bililights}}
{{fig:slatespots}}
''' + box("life", "early babies, skin tones and families", '''<ul>
<li><strong>Born at 34 to 36 weeks:</strong> they can look like full-term babies, but they get cold, tired and yellow more easily. Check them more often, and wake them to feed.</li>
<li><strong>Slate-grey spots</strong> on the lower back or buttocks (<a href="#fig-slatespots">{{ref:slatespots}}</a>) are birthmarks. They are common in babies with darker skin (Manitoba Health, 2019a). Chart the place, size and colour on the first day, so that nobody mistakes them later for bruises.</li>
<li><strong>Jaundice in darker skin:</strong> check the gums and the whites of the eyes, and use the meter or the lab. Jaundice is treated under a blue light (<a href="#fig-bililights">{{ref:bililights}}</a>), and not with sunlight at home.</li>
<li><strong>Fever under 3 months:</strong> a rectal temperature of 38.0 °C or higher needs a doctor now, even if the baby looks well. So does one under 36.0 °C (Burstein et al., 2023). In the armpit, a fever is anything over 37.5 °C (CPS, 2022), and it needs a doctor now too.</li>
<li><strong>Family and culture:</strong> ask about naming, prayer or smudging, who may hold the baby, and whether the family wants the placenta.</li></ul>''') + box("teach", "Before the baby goes home", '''<p>Teach parents to call or come in right away if the baby:</p>
<ul><li>breathes fast or hard, has long pauses, or is blue or grey</li><li>is hard to wake, limp, or does not want to feed twice in a row</li><li>has a fever: over 37.5 °C in the armpit, or 38.0 °C or higher in the rectum</li><li>is under 36.5 °C in the armpit, or feels cold, and does not warm up with skin-to-skin contact</li><li>is yellow, vomits green, or has fewer wet diapers than expected (Table 20.13)</li><li>has a cord that is red, swollen, bleeding, smelly or leaking pus</li></ul>
<p>Breastfed babies need vitamin D drops every day (Section 20.4).</p>
<p>The baby should be seen 24 to 72 hours after going home (Lemyre et al., 2018). For every sleep: on the back, in an empty cot, in the parent's room for the first 6 months (CPS, 2021).</p>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> any finding in the last column of Table 20.2, green vomit, a seizure, jaundice in the first 24 hours, glucose under 2.6 mmol/L (under 1.8 is an emergency), a failed heart screen, or a soft swelling of the scalp that grows.</li>
<li><strong>The same shift:</strong> no urine or stool by 24 hours, two poor feeds, a murmur, or a parent who is worried.</li></ul>
''' + sbar("\"This is Elise, the nurse in Room 12. Baby girl Petit is breathing fast and grunting. Please come now.\"",
 "\"She is 3 hours old, born at 38 weeks. The waters broke 26 hours before birth. Her breathing rate was 52 an hour ago.\"",
 "\"It is 74 now over a full minute, with grunting and skin pulling in under the ribs. Heart rate 172 at rest, temperature 36.2 °C in the armpit after 30 minutes of skin-to-skin contact. Saturation on the right hand is 90%.\"",
 "\"I have called the newborn team and moved her to the warmer. Do you want me to test her glucose while you are on the way?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-11-03 0915 Newborn, 2 h old, ID bands match parent. Skin-to-skin on parent's chest, partner present. RR 46 (60 s), no grunting or indrawing. Apical HR 138 (60 s), regular. T 36.8 °C axilla. Lips, tongue and gums pink; hands and feet slightly blue. Anterior fontanelle flat, soft. Moves all limbs. Slate-grey spot 3 x 2 cm over sacrum, shown to parents. Latched at 0840 for 20 min. Passed meconium x 1, no urine yet. Parents shown how to keep face in view. Next check 1315. ——— R. Iyer, BScN student")

MEASURE = skill_open('''<p>Growth is one of the best signs of a child's health. Poor feeding, illness, stress at home and some hormone problems show up as a change in growth before anything else. Weight also decides almost every medicine dose that a child will get (Section 20.6).</p>
<p>The numbers must be exact. An error of 1 cm in length, or a wet diaper on the scale, can look like a health problem or hide one. The method below is from the guide to the <em>WHO Growth Charts for Canada</em> (Dietitians of Canada &amp; CPS, 2014).</p>{{fig:scale}}''',
 "measuring a child", '''<p>Measuring is not a controlled act. RNs, RPNs and trained care staff can do it. <strong>The nurse reads the pattern</strong>, and decides what to repeat, report or discuss. The diagnosis belongs to the provider.</p>
<p>Ask a parent before you undress a child, and ask the child too. Measure older children and teenagers in private. Do not say the number out loud.</p>''',
 ["Infant scale that reads to 10 g or less, or a standing scale that reads to 0.1 kg", "Length board with a fixed headboard and a sliding footboard", "Wall-mounted height measure (stadiometer)", "Tape that cannot stretch, marked in mm, single-use or cleaned", "Paper or cloth cover for the scale", "Growth chart for the age and sex", "A second person for length", "Cleaning wipes"]) + '''
''' + table("Table 20.6 What to measure at each age", ["Age", "Measure", "Plot"], [
 ("Birth to 2 years", "Weight with no clothes or diaper. Length, lying down. Head circumference", "Each one for age, and weight-for-length"),
 ("2 to 3 years", "Weight in light clothes. Height, standing. Keep lying-down length if the child cannot stand well. Head circumference", "Each one for age, and body mass index (BMI) for age when you use height"),
 ("3 to 19 years", "Weight and height", "Each one for age, and BMI-for-age. Never use the adult BMI groups from Section 5.10"),
], "Sources: Casey and Fenton (2023); Dietitians of Canada and CPS (2014).") + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 20.7 Steps for measuring weight, length or height, and head circumference (★ critical step)", [
 (False, "Do the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Find the last measurements. Clean the scale and board. Make sure that the room is warm.", "You need the old numbers to see an error while the child is still there.", STD),
 (True, "<strong>Cover the scale and set it to zero</strong> with the cover on. Check that it is set to kilograms.", "Pounds written down as kilograms more than double a drug dose.", DC + "; ISMP Canada (2017)"),
 (False, "<strong>Infant:</strong> take off all clothes and the diaper. Lay the baby in the middle of the tray (<a href=\"#fig-scale\">{{ref:scale}}</a>).", "A wet diaper can weigh more than a day's growth.", DC),
 (True, "<strong>Keep one hand just above, never out of reach.</strong>", "Babies roll without warning.", DC + "; hand above is standard nursing practice"),
 (False, "Read to 10 g when the number is steady.", "A baby who is moving gives a false number.", DC),
 (False, "<strong>Child who can stand:</strong> light clothes, no shoes, pockets empty, both feet in the middle. Read to 0.1 kg.", "Coats and boots can add a kilogram or more.", DC),
 (False, "Child who will not stand alone: weigh a parent alone, then with the child, and subtract. Chart how you did it.", "It is less exact, but better than a guess.", DC),
 (False, "<strong>Length, under 2 years.</strong> Two people. One holds the head so that the crown touches the headboard and the eyes look straight up.", "One person cannot hold both ends of a moving baby. A tilted head changes the length.", DC),
 (False, "The other person straightens <strong>both</strong> legs, holds the knees down gently, and slides the board flat against the soles, with the toes up (<a href=\"#fig-length\">{{ref:length}}</a>). Read to 0.1 cm.", "One bent leg makes the child look shorter. Never mark a paper or bed sheet and measure that.", DC),
 (False, "<strong>Height, from 2 years.</strong> No shoes, hair flat. Heels together, back to the wall, eyes straight ahead. Lower the headpiece to the crown. Read with your eyes level, to 0.1 cm.", "Shoes, hair and a raised chin add height. Reading from above or below changes the number.", DC),
 (False, "<strong>Head circumference.</strong> Tape just above the eyebrows, above the ears, and around the biggest part at the back (<a href=\"#fig-headtape\">{{ref:headtape}}</a>). Snug. Read to 0.1 cm. Move it and do it again. Keep the largest.", "You want the widest circle. A tape that is too low or over the ears gives a false change.", DC + "; repeat is standard practice"),
 (True, "Compare with the last numbers. <strong>If one looks wrong, measure again now.</strong>", "Children do not lose 2 cm of height. A surprise is an error until you have checked it.", "Casey &amp; Fenton (2023)"),
 (False, "Work out the age on the day. For a baby born early, use the <strong>corrected age</strong> until 2 to 3 years. Plot each point on the right chart.", "Plotted by birth date, a premature baby looks too small.", DC),
 (False, "Dress the child. Share the result with the parent in kind words, and ask what they have noticed. Do the after-care routine (Section 1.1). Chart the method, the numbers and the percentiles.", "Parents often hear “your child is small” as blame. A pattern is easier to accept than one number.", "Casey &amp; Fenton (2023)"),
]) + '''
{{fig:length}}
{{fig:headtape}}
<h2 id="{ID}-chart">Reading the growth chart</h2>
<p>A <strong>percentile</strong> compares a child with other children of the same age and sex. At the 15th percentile for length, about 15 of 100 healthy children are shorter. It is not a mark out of 100, and the 50th is not a goal.</p>
<p><strong>Corrected age</strong> = age in weeks since birth − (40 − weeks of pregnancy at birth). Example: a baby born at 32 weeks is now 14 weeks old. 40 − 32 = 8 weeks early. 14 − 8 = <strong>6 weeks</strong>. Plot at 6 weeks.</p>
{{tab:growth}}
<p><strong>After birth</strong>, weight follows its own path. Babies lose weight for 3 or 4 days, and most are back at birth weight by 10 to 14 days. After that, they gain about 20 to 30 g a day in the first month (PHAC, 2024). The loss is a percentage:</p>
<p>(birth weight − weight today) ÷ birth weight × 100. Birth 3400 g, today 3130 g: 270 ÷ 3400 × 100 = <strong>7.9%</strong></p>
''' + box("deeper", "Is the limit 7% or 10%?", '''<p>You will hear both. The PHAC (2019) says that a loss of more than 7% to 10% in the first 4 days calls for a close look at feeding. The CPS wants a careful assessment, and a plan, when the loss comes near 10% or passes it (Lemyre et al., 2018). In a study of more than 100,000 healthy breastfed babies in the United States, many lost more than these limits. By 72 hours, more than a quarter of the babies born by Caesarean had lost 10% or more (Flaherman et al., 2015).</p>
<p>So use 7% as the point where you <strong>watch a full feed</strong> and count diapers, and 10% as the point where you <strong>tell the provider the same day</strong>. Formula is not the automatic answer to either one.</p>''') + box("life", "special situations", '''<ul>
<li><strong>Children who cannot stand or lie straight:</strong> use arm span or segment lengths, and the same method each time. Wheelchair and lift scales give weight. Ask for a dietitian.</li>
<li><strong>Genetic conditions</strong> such as Down syndrome may have their own charts. The provider chooses.</li>
<li><strong>Braids, beads and head coverings:</strong> ask first. Offer a private room and time. If the hair cannot be moved, chart that.</li>
<li><strong>Teenagers:</strong> weigh with the back to the scale if they wish. Talk about health and energy, not about size. Comments on weight can do harm.</li>
<li><strong>All families:</strong> small parents often have small, healthy children. Not enough money for food is also common. Ask with care, and offer help.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>The same day:</strong> a newborn who has lost close to 10% or more, is still losing after day 4, has not started to gain by day 5, or is not back at birth weight by 2 weeks. A head that is growing fast, with vomiting, sleepiness or a full soft spot, needs a call now.</li>
<li><strong>At the visit:</strong> any measure under the 3rd or over the 97th percentile, a line that drops or climbs across others, weight loss in any child, or a worried parent.</li></ul>
''' + sbar("\"I'm calling about Milo Trudeau, 5 days old. He has lost 11% of his birth weight, and he is hard to wake for feeds.\"",
 "\"He was born at 39 weeks and weighed 3600 g. He is breastfed only. This is the first home visit.\"",
 "\"Today he weighs 3200 g with no clothes on. I checked it twice. He has had 2 wet diapers in 24 hours, and no stool since yesterday. His gums look yellow.\"",
 "\"I think that he needs to be seen today, with a bilirubin test and help with feeding. Can you see him now, or should I send them to the hospital?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2027-01-14 1030 Well-baby visit, 4 months 2 days, born at 40 weeks. Weight 6.42 kg, no clothes, infant scale. Length 62.8 cm, lying, length board, 2 people. Head circumference 41.2 cm, largest of 2. Plotted on WHO charts for Canada (boys): all three between 15th and 50th percentile, same lines as at 2 months. Breastfeeding about 8 times a day. Parent pleased, no concerns. Results explained, copy given. ——— N. Hussein, BScN student")
