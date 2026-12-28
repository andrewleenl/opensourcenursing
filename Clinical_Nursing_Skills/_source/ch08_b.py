from lib import steps, box, table, doc, sbar, skill_open

MEALS = skill_open(
 '<p>Many clients can eat well if someone opens the lids, moves the tray closer and takes away the urinal. Others need help with every mouthful. The aim is the same for both: enough food and fluid, taken safely, with as much control and pleasure as possible.</p>',
 "Who may help a client to eat", '''<p>Helping a client to eat by mouth is not a controlled act. RNs, RPNs, students, trained support workers and family members can all do it. The nurse stays responsible for checking that eating is safe <strong>today</strong>: the diet order, the dysphagia plan (Section 8.2) and how alert the client is. If the client has had a stroke and no swallowing screen has been passed, nothing goes by mouth, not even pills (Section 6.10).</p>''',
 ["Diet order, allergy list and any dysphagia plan", "The correct meal tray, with the client's name on it (<a href=\"#fig-tray\">{{ref:tray}}</a>)", "Hand wipe, napkin or clothing protector (ask first)", "Glasses, hearing aids and dentures, if worn", "Adapted cup, plate or cutlery from the care plan (<a href=\"#fig-cups\">{{ref:cups}}</a>)", "A chair for you", "Gloves only if you expect contact with body fluids"]) + '''
{{fig:tray}}
<h3>What the common diet orders mean</h3>
<p>Hospitals use slightly different lists, so check yours. If an order is not clear, ask the dietitian or the prescriber before you serve the tray.</p>
<ul>
<li><strong>Nothing by mouth:</strong> no food, drinks or ice chips. Ask which medications the client may still take, and how. Keep giving mouth care.</li>
<li><strong>Clear fluids:</strong> fluids that you can see through, such as water, broth, apple juice, plain gelatin, and tea or coffee without milk. No milk, and no juice with pulp (Memorial Sloan Kettering Cancer Center, 2026). This is for a short time only, because it gives little food value. If the client takes insulin or a diabetes pill, ask the prescriber about the dose.</li>
<li><strong>Full fluids:</strong> clear fluids, plus milk, yogurt, pudding, ice cream, strained cream soup and smooth hot cereal. No pieces of fruit, nuts or vegetables. Clients may need to eat 6 to 8 times a day to get enough (Humber River Health, 2024).</li>
<li><strong>Diabetic:</strong> about the same amount of carbohydrate at each meal, with sugar-reduced drinks and desserts (Alberta Health Services [AHS], 2026b). If a client on insulin misses a meal or leaves most of it, check the blood glucose and report it right away.</li>
<li><strong>Low sodium:</strong> foods with little or no added salt. It is common in heart disease, kidney disease and high blood pressure. Food may taste bland, so watch how much the client eats (AHS, 2026b).</li>
<li><strong>Kidney (renal):</strong> not one diet. The limits on protein, sodium, potassium, phosphorus and fluid are set for each client (AHS, 2026b). Find out which limits this client has, and count the fluids.</li>
</ul>
<p>A client can have more than one order at once, such as a diabetic diet with a changed texture. <strong>Clear fluids and full fluids include thin fluids.</strong> Broth, juice and gelatin are not safe for a client who must have thickened drinks. If the client also has a dysphagia plan, stop and call before you serve the tray (Section 8.2).</p>
<h2 id="{ID}-position">Set up the position first</h2>
<p>Position does more for safety than any other single step that you control. Eating in a chair is better than eating in bed (Table 8.3).</p>
{{tab:feeding_position}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 8.4 Assisting a client with a meal (★ critical step)", [
 (False, "Do the routine in Section 1.1.", "Sets up safe care.", "Section 1.1"),
 (True, "Check the diet order, allergies and any dysphagia plan. Match the tray to the client with two identifiers.", "The wrong tray can cause an allergic reaction or choking.", "Heart and Stroke Foundation of Canada (2021); O. Reg. 246/22, s. 79 (long-term care)"),
 (True, "Check that the client is awake, alert and able to swallow their own saliva. If they are drowsy or drooling, or if their voice sounds wet, do not give food or fluid. Report it.", "A person needs to be alert to swallow safely.", "Heart and Stroke Foundation of Canada (2021)"),
 (False, "Offer the toilet. Help the client to clean their hands and mouth, and to put in dentures, glasses and hearing aids. Clear away anything unpleasant.", "A clean mouth, sight and comfort all help a person to eat.", "Heart and Stroke Foundation of Canada (2021); Standard nursing practice"),
 (True, "Help the client to sit upright, in a chair if possible. In bed, raise the head as close to 90° as is safe, and use pillows for support. Keep the head in the middle and tipped slightly forward.", "Sitting up helps food to go down the right way. A head that is tipped back opens the path to the airway.", "Heart and Stroke Foundation of Canada (2021)"),
 (False, "Make it easy: turn off the television, open the packets, cut up the food, and put everything within reach. Say what is on the plate and ask what they would like first.", "Fewer distractions help the client to focus. Choice protects dignity.", "Heart and Stroke Foundation of Canada (2021)"),
 (False, "Check that the food is not too hot. Ask the client to test a small amount, or feel the outside of the dish. Never blow on the food.", "Food must be safe and pleasant to eat. Blowing spreads germs.", "O. Reg. 246/22, s. 79; Standard nursing practice"),
 (False, "Encourage the client to feed themselves, even a little. If they cannot, sit down at eye level and help.", "After a stroke, self-feeding is recommended to lower the risk of aspiration pneumonia. Sitting shows that you have time.", "Heart and Stroke Foundation of Canada (2025)"),
 (False, "Offer small amounts with a teaspoon. Bring the spoon from below the mouth. Wait until the client has swallowed and the mouth is clear before you offer more. Never rush.", "Large or fast mouthfuls are a choking risk. A spoon from above makes the client tip the head back.", "Heart and Stroke Foundation of Canada (2021); Standard nursing practice"),
 (False, "Alternate food and drinks if the care plan allows. Talk with the client, but not while they have food in the mouth.", "A meal is a social event. Talking with a full mouth is a choking risk.", "Heart and Stroke Foundation of Canada (2021)"),
 (True, "Watch the whole time. Stop if the client coughs, chokes, has a wet voice, is short of breath or changes colour. For choking, act at once (Section 19.4).", "These are signs that food or fluid may be entering the airway. On darker skin, check the lips and tongue.", "Heart and Stroke Foundation of Canada (2021); Section 6.1"),
 (False, "When they have finished, check the cheeks and under the tongue for food. Offer mouth care (Section 4.3).", "Food left in the mouth can be breathed in later.", "Heart and Stroke Foundation of Canada (2021)"),
 (False, "Keep the client upright for at least 30 minutes after eating.", "Lying down soon after a meal lets food come back up.", "Heart and Stroke Foundation of Canada (2021)"),
 (False, "Record how much the client ate and drank (Section 8.3), how much help they needed and any problems. Complete the closing routine.", "Small changes in intake are easy to miss unless they are written down.", "College of Nurses of Ontario (CNO, {y:documentation})")]) + '''
{{fig:cups}}
<h2 id="{ID}-dementia">When the client has dementia</h2>
<p>A person with dementia may turn away, close the mouth, or not know what the spoon is for. This is not "refusing to eat". It may mean "too fast", "too hot", "I don't see it" or "I have pain". Slow down, offer one food at a time, and try again in a few minutes.</p>
<p>There are three ways to guide the hand. In a small trial with 30 residents who had advanced dementia, people ate more with the first two methods (67% and 65% of the meal) than with the third (60%) (Batchelor-Murphy et al., 2017):</p>
<ul>
<li><strong>Direct hand:</strong> you hold the spoon.</li>
<li><strong>Under hand:</strong> you hold the spoon, and the client's hand rests on top of yours. The client feels the movement and stays part of the meal.</li>
<li><strong>Over hand:</strong> your hand covers the client's hand. Some people with dementia pull away from this. It can still help other clients, such as a person with weakness after a stroke.</li>
</ul>
''' + box("canada", "The rules for meals in long-term care in Ontario", '''<p>Ontario's regulation sets minimum standards for meals in long-term care homes (O. Reg. 246/22, ss. 75, 79):</p>
<ul>
<li>All residents are monitored during meals, and each has enough time to eat at their own pace.</li>
<li>Staff use proper techniques, including safe positioning, and have suitable seating.</li>
<li><strong>No one helps more than two residents at the same time if they need total help to eat or drink.</strong></li>
<li>A meal is not served to a resident who needs help until someone is there to give it.</li>
<li>A weight change of 5% or more in 1 month, 7.5% in 3 months or 10% in 6 months must be assessed by the team.</li>
</ul>''') + box("judge", "Words and habits that protect dignity", '''<ul>
<li>Say "help with eating" or "clothing protector", not "feeder" or "bib".</li>
<li>Ask about food that matters: halal, kosher or vegetarian meals, traditional foods, fasting days, food from home.</li>
<li>Do not mix all the food together unless the client wants it that way.</li>
<li>Do not stand over the client, look at your phone, or talk to a coworker over their head.</li>
</ul>''') + box("life", "Children and older adults", '''<ul>
<li><strong>Children:</strong> let them feed themselves with their hands or a small spoon, and let the family help. Young children choke easily on round, hard or sticky foods. Infant feeding is in Chapter 20.</li>
<li><strong>Older adults:</strong> thirst gets weaker with age, so offer drinks often. Poorly fitting dentures, a dry mouth, low mood and some medications can all reduce appetite.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report at once: choking, a wet voice, breathing that changes during a meal, or new drowsiness. Report the same day: eating or drinking much less than usual, new trouble with chewing, or weight loss.</p>
''' + sbar("I am calling about Mrs. Adaeze Nwosu, 84, in room 12. She has eaten very little for three days.",
 "She was admitted with a hip fracture five days ago. She needs help to set up her tray. Her dentures are at home.",
 "She ate about one quarter of each meal and drank 600 mL yesterday. She is alert and has no cough or wet voice. She says that her gums are sore.",
 "I have asked her daughter to bring the dentures. Could we have a dietitian referral today, and could someone look at her mouth with me?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-08-05 1230 Up in chair for lunch at 1200, sitting upright, feet flat. Dentures in. Tray set up; fed self soup and half a sandwich, with help for tea. Intake: soup 175 mL, tea 180 mL; ate about 75%. No cough or wet voice. Mouth clear after meal, mouth care done. 1310 Upright since the meal. No cough. — T. Student, PN student")

DYS = skill_open(
 '<p><strong>Dysphagia</strong> means difficulty with swallowing. It is common after a stroke and in Parkinson disease, dementia, and head and neck cancer. Food or fluid can enter the airway. This is called <strong>aspiration</strong>. It can be silent, with no cough at all. A dysphagia plan may change how food and drinks are made, how the client sits, and how help is given.</p>',
 "Follow the plan; do not write it", '''<p>Following a dysphagia plan is part of safe care for every nurse and student. It is not a controlled act. The decision about texture and thickness belongs to a trained dysphagia clinician, most often a speech-language pathologist. <strong>Never change a texture or a thickness on your own</strong>, in either direction (Heart and Stroke Foundation of Canada, 2021). If the plan seems wrong today, stop, keep the client safe, and ask for a new assessment.</p>''',
 ["The written dysphagia plan: food texture, drink thickness, position, strategies", "The thickener named in the plan, with its own scoop and label directions", "A measured amount of the drink", "A fork or a 10 mL syringe for testing thickness, if your agency tests", "Teaspoon and cup, as the plan says", "Suction, set up and tested, if the plan or your assessment calls for it (Chapter 16)", "Supplies for mouth care"]) + '''
<h2 id="{ID}-levels">Names for textures and thickness</h2>
<p>Words such as "nectar" and "honey" mean different things to different people. The <strong>International Dysphagia Diet Standardisation Initiative (IDDSI)</strong> made one scale with numbers from 0 to 7 (Cichero et al., 2017). Many places in Canada use it, but not all. In 2022, for example, Alberta Health Services (AHS) was using its own terms (AHS, 2022). Use the words in your client's plan, and never guess which level an old word means.</p>
''' + table("Table 8.5 Drink thickness in the IDDSI framework, and the 10-second flow test", ["IDDSI level and name", "What it is like", "Left in a 10 mL syringe after 10 seconds"], [
 ["0 Thin", "Flows like water", "Less than 1 mL"],
 ["1 Slightly thick", "A little thicker than water; still goes through a straw", "1 to 4 mL"],
 ["2 Mildly thick", "Runs off a spoon, but not as fast as a thin drink", "4 to 8 mL"],
 ["3 Moderately thick", "Pours slowly; can be drunk from a cup or taken with a spoon", "More than 8 mL, but some still flows"],
 ["4 Extremely thick", "Holds its shape on a spoon; cannot be drunk from a cup", "Flow test not used; check with a fork and spoon"]],
 "A summary in our own words, based on International Dysphagia Diet Standardisation Initiative (2019). It is not an official IDDSI chart. The test needs a syringe of the right length; see iddsi.org for the full method, the food tests and the current version.") + '''
<p>Food has levels too: 3 (liquidized), 4 (pureed), 5 (minced and moist), 6 (soft and bite-sized) and 7 (regular, including easy to chew). For adults, the pieces in level 5 are no wider than 4 mm (IDDSI, 2019). <a href="#fig-puree">{{ref:puree}}</a> and <a href="#fig-minced_mash">{{ref:minced_mash}}</a> show how two textures are checked.</p>
{{fig:puree}}
{{fig:minced_mash}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 8.6 Giving food and fluids with dysphagia precautions (★ critical step)", [
 (False, "Do the routine in Section 1.1.", "Sets up safe care.", "Section 1.1"),
 (True, "Read the current plan. Check that the food texture and the drink thickness on the tray match it. If they do not, do not serve it.", "The wrong texture can block the airway or be aspirated.", "Heart and Stroke Foundation of Canada (2021)"),
 (True, "Check alertness, voice and breathing. Do not start if the client is drowsy, short of breath or has a wet voice.", "Swallowing is less safe when a client is tired or unwell. It can change from one meal to the next.", "Heart and Stroke Foundation of Canada (2021)"),
 (False, "Give mouth care before the meal.", "It removes germs that could go into the lungs, and it moistens the mouth.", "Heart and Stroke Foundation of Canada (2021)"),
 (True, "Position the client upright, as close to 90° as is safe, with the head in the middle and slightly forward. Use other positions, such as a chin tuck or a head turn, only if they are in the plan.", "Slumping, or a head that is tipped back, lets food into the airway. Head positions help some clients and harm others.", "Heart and Stroke Foundation of Canada (2021); Standard nursing practice"),
 (True, "Thicken the drink: measure the fluid, add the exact amount of thickener on the label for the level ordered, stir as directed, and let it stand for the full time. Check the thickness before you serve it.", "Thickener keeps working for several minutes. Guessing gives the wrong level, and a drink that is too thin can be aspirated.", "International Dysphagia Diet Standardisation Initiative (2019); Heart and Stroke Foundation of Canada (2021); product label"),
 (True, "Keep all thin fluids away unless the plan allows them. This includes ice chips, ice cream, gelatin, broth, and foods with thin liquid in them, such as cereal in milk.", "Ice, ice cream and gelatin melt into a thin fluid in the mouth. Mixed textures are hard to control.", "Heart and Stroke Foundation of Canada (2021)"),
 (False, "Offer half to one teaspoon at a time. Watch the front of the neck rise with the swallow. Ask for a second swallow if the plan says so.", "Small amounts are easier to control. The rise shows that the client has swallowed.", "Heart and Stroke Foundation of Canada (2021)"),
 (True, "Stop if there is a cough, a wet voice, a change in breathing or colour, or a fall in oxygen saturation. Keep the client upright, encourage coughing, and call for help. Suction if needed.", "These are signs of possible aspiration. A weak cough may be the only sign, and sometimes there is no sign. On darker skin, check the lips and tongue.", "Heart and Stroke Foundation of Canada (2021); Section 6.1; Standard nursing practice"),
 (False, "Do not crush, mix or thicken medications until the pharmacist and the speech-language pathologist have agreed how to give them.", "Crushing can change how a medication works. Thickener can change how it is absorbed.", "Heart and Stroke Foundation of Canada (2021); Werden Abrams et al. (2023)"),
 (False, "At the end, check the cheeks for food, give mouth care, and keep the client upright for at least 30 minutes.", "Food left behind can be aspirated later.", "Heart and Stroke Foundation of Canada (2021)"),
 (False, "Record what was taken, the texture and thickness, the help given and any signs. Report problems the same day. Complete the closing routine.", "The team adjusts the plan from what you see.", "College of Nurses of Ontario (CNO, {y:documentation})")]) + '''
{{tab:meal_stop}}
<h2 id="{ID}-thick">Do thickened drinks work?</h2>
<p>Thickened drinks flow more slowly, which gives weak muscles more time. A meta-analysis of randomized trials found a lower risk of aspiration with thickened fluids (odds ratio 0.59) (Chu &amp; Chao, 2025). That is a useful effect. It is not the same as fewer infections or longer life.</p>
<ul>
<li>A 2022 review found no convincing evidence that thickened drinks or modified food prevent pneumonia or death, or improve quality of life or nutrition (Hansen et al., 2022).</li>
<li>In 8916 hospitalized people with dementia, those on thick liquids did not die less often than those on thin liquids. They needed a breathing tube less often, but they had more respiratory problems (Makhnevich et al., 2024). The two groups were matched, not randomized.</li>
<li>A review of 33 studies reported dehydration, lower intake, residue in the throat and poorer quality of life (Werden Abrams et al., 2023).</li>
</ul>
<p>The Canadian stroke recommendations still advise modified textures and fluids for people who need them (Heart and Stroke Foundation of Canada, 2025). So the plan is a balance, made with the client and looked at again often. <strong>Your part is to watch hydration:</strong> offer drinks often, measure what is taken, and report dry lips, dark urine, constipation or new confusion.</p>
''' + box("safety", "A laxative that makes thick drinks thin", '''<p><strong>Polyethylene glycol (PEG) 3350</strong> is a common laxative powder. Do not mix it into a drink thickened with a <strong>starch-based</strong> thickener. The drink turns thin and watery, and the client may aspirate it. In one Canadian report, a hospital client was given the laxative in a thickened juice, and died soon after a suspected aspiration (Institute for Safe Medication Practices Canada [ISMP Canada], 2019). Ask the pharmacist. A thickener based on xanthan gum may be used instead, but the evidence is limited, so check that the drink is still thick just before you give it (AHS, 2026c).</p>''') + box("safety", "Nothing by mouth must not mean no Parkinson medication", '''<p>Medications for Parkinson disease, such as levodopa, have to be given at the right times. Late or missed doses can cause confusion and worse movement (Grimes et al., 2019), and can make swallowing worse too (NSW Health, 2023b). Stopping them suddenly can cause a rare reaction that can kill, with stiff muscles, a high temperature and a falling level of consciousness (NSW Health, 2023b). If the client can no longer swallow safely:</p>
<ul>
<li><strong>Do not just chart the dose as held.</strong> Call the prescriber and the pharmacist right away, and ask for a form or a route that is safe now. Do not wait for the swallowing assessment or for a feeding tube to go in (NSW Health, 2023b).</li>
<li>Tell them which product the client takes, when the last dose was given and when the next one is due. Some levodopa tablets are slow-release, and must not be crushed (Section 8.7).</li>
<li>Give each dose at the client's own times from home, not at the unit's standard times (NSW Health, 2023b).</li>
<li>Question an order for metoclopramide, prochlorperazine or haloperidol. These block dopamine, and work against the Parkinson medication (NSW Health, 2023b).</li>
</ul>
<p>The advice on timing and on sudden stopping is also in the Canadian guideline (Grimes et al., 2019). No Canadian source was found in December 2026 for the other points, so an Australian safety notice is cited.</p>''') + box("teach", "Teaching the client and family", '''<ul>
<li>Show how to measure, mix and wait. Ask them to show you.</li>
<li>Explain that soup, ice cream and melting ice count as thin drinks.</li>
<li>Ask them to check with the nurse before they bring food in. It is also fine to say, "I miss coffee." Thickened coffee is possible.</li>
<li>If the client understands the risk and still chooses to eat or drink in another way, do not argue and do not walk away. Bring the team together to plan the safest way to respect the choice (Section 1.3).</li>
</ul>''') + box("life", "Children and older adults", '''<ul>
<li><strong>Infants and children:</strong> never thicken breast milk or formula without a plan from the child's team. Some thickeners are not safe for babies, especially babies born early.</li>
<li><strong>Older adults:</strong> dysphagia may look like slow eating, weight loss or repeated chest infections. Do not accept it as normal aging.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
''' + sbar("This is Tamar, the student nurse on 3 East, with my instructor. Mr. Olek Baran coughed and had a wet voice at breakfast, so I stopped the meal.",
 "He is 70 and has Parkinson disease. His plan is level 5 food and level 2 drinks. He has been on it for two weeks.",
 "He coughed after three teaspoons of juice that I had checked for thickness. He is alert. Respirations 22, SpO<sub>2</sub> 94% on room air; it was 97% at 0700. His voice is clearer now.",
 "I am keeping him upright with nothing by mouth. Could you assess him now, and ask the speech-language pathologist to see him today? His levodopa is due at 0900, and he should not miss it. How can we give it safely?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-08-08 0815 Breakfast: IDDSI level 5 cereal, level 2 apple juice, checked before serving. Seated at 90°. Coughed after third teaspoon of juice; voice wet. Meal stopped. Respirations 22, SpO2 94% on room air (97% at 0700). Nurse K. Duval, RN, and physician informed 0820. Nothing by mouth until reassessed. Referral to speech-language pathologist sent. Levodopa due 0900: physician and pharmacist called 0820 for a safe form or route. 0835 New order received. — T. Student, RN student")

IO = skill_open(
 '<p><strong>Intake and output (I&amp;O)</strong> is a record of all the fluid that goes into the body and all the fluid that comes out. It helps the team to see dehydration, fluid overload and kidney problems early. It only helps if the numbers are real. A guess written as a number can lead to the wrong treatment.</p>',
 "When to measure", '''<p>Measuring I&amp;O is not a controlled act. A prescriber may order it. A nurse can also start it as part of an assessment, for example for a client with vomiting, heart failure, a fever, a new catheter or a tube feed. Support workers and families can help to record. The nurse adds up the numbers, decides what they mean and acts on them.</p>''',
 ["I&amp;O record, paper or electronic", "List of the volumes that your agency's cups and bowls hold", "Measuring container with millilitre marks, one for each client (<a href=\"#fig-read_volume\">{{ref:read_volume}}</a>)", "Urinal, bedpan, or a collection container that sits in the toilet", "Scale for pads or dressings, if used", "Gloves, and eye protection if there could be a splash"]) + '''
{{fig:read_volume}}
<h2 id="{ID}-counts">What counts</h2>
''' + table("Table 8.8 What to record as intake and as output", ["Intake", "Output"], [
 ["Drinks, including thickened drinks", "Urine"],
 ["Soup, ice cream, pudding, yogurt, gelatin and other food that is liquid at room temperature or is mostly fluid", "Emesis (vomit)"],
 ["Ice chips: <strong>half</strong> of their volume", "Liquid stool and ostomy output"],
 ["Tube feeds, water flushes, and water given with medications", "Stomach drainage from a tube"],
 ["Intravenous (IV) fluids, IV medications and IV flushes, and blood products", "Wound, chest and other drains"],
 ["Irrigation fluid that stays in or will drain out later", "Blood loss that can be measured"]],
 "Based on Bowen (2024). Agencies differ on details such as pudding and ice cream, so use your agency's list.") + '''
<p>Sweat and the water lost in breathing cannot be measured. These are called <strong>insensible losses</strong>. Do not make up a number, but do report heavy sweating, fever or fast breathing.</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 8.9 Measuring intake and output (★ critical step)", [
 (False, "Do the routine in Section 1.1.", "Sets up safe care.", "Section 1.1"),
 (False, "Explain why you are measuring, and ask the client and family to help. Put a sign up if your agency uses one.", "Drinks and toilet visits that nobody mentions are the most common gaps.", "Northern Care Alliance NHS Foundation Trust (2024)"),
 (False, "Measure in millilitres (mL). Look up what each cup and bowl holds. Record what the client <strong>drank</strong>, not what was served.", "A 250 mL cup that is half full when it comes back means 125 mL of intake.", "Northern Care Alliance NHS Foundation Trust (2024)"),
 (False, "Do not work out intake from what is missing from the water jug.", "The water may have been spilled, or a visitor may have had some.", "Northern Care Alliance NHS Foundation Trust (2024)"),
 (False, "Record ice chips as half of their volume.", "Ice takes up more space than the water it becomes, with air between the chips.", "Bowen (2024)"),
 (False, "Add IV fluids, tube feeds and <strong>every</strong> flush. Read the volume given from the pump, and compare it with the order.", "Flushes add up: six flushes of 30 mL are 180 mL.", "London Health Sciences Centre (2023)"),
 (False, "Put on gloves for output. Use a separate container for each client.", "Urine and other fluids can carry germs.", "Agency policy; see Chapter 2"),
 (False, "Pour the fluid into a marked container on a flat surface. Read it at eye level, at the bottom of the curve.", "Looking down from above, or reading marks on a urine bag, gives a wrong number.", "Standard nursing practice"),
 (False, "For a wet pad, weigh it and subtract the weight of a dry one. Count 1 g as 1 mL. If you cannot weigh it, record the number of times and the size.", "One millilitre of water weighs one gram, so this is close enough for urine.", "Northern Care Alliance NHS Foundation Trust (2024)"),
 (False, "Look at the fluid before you discard it: colour, smell, clots, blood.", "The appearance can matter more than the volume.", "Standard nursing practice"),
 (False, "Discard the fluid. Take off your gloves and clean your hands.", "This keeps germs off the record.", "Agency policy; see Chapter 2"),
 (False, "Write each number down at once, with the time and the type. Write 0 if there was none.", "Numbers from memory at the end of a shift are often wrong. An empty box could mean \"none\" or \"not measured\".", "Northern Care Alliance NHS Foundation Trust (2024)"),
 (False, "At the set time, add up the intake and the output. <strong>Balance = intake − output.</strong>", "A positive balance means more went in. A negative balance means more came out.", "Bowen (2024)"),
 (True, "Compare with the last few days, the daily weight and how the client looks. Report a urine output below 0.5 mL/kg/h in an adult, or a downward trend.", "Low urine output can be an early sign of shock, dehydration or kidney injury.", "London Health Sciences Centre (2023); Northern Care Alliance NHS Foundation Trust (2024)"),
 (False, "Complete the closing routine.", "Leaves the client safe.", "Section 1.1")]) + '''
<h2 id="{ID}-example">A worked example</h2>
{{tab:io_balance}}
<ol>
<li><strong>Add the intake.</strong> By mouth: 180 + 120 + 100 + 120 + 60 = 580 mL. By IV: 75 mL/h × 8 h = 600 mL, plus 100 mL for the antibiotic = 700 mL. Total: 580 + 700 = <strong>1280 mL</strong>.</li>
<li><strong>Add the output.</strong> Urine: 325 + 250 + 275 = 850 mL. Total: 850 + 120 + 45 = <strong>1015 mL</strong>.</li>
<li><strong>Find the balance.</strong> 1280 − 1015 = <strong>+265 mL</strong>.</li>
<li><strong>Check the urine output.</strong> The client weighs 70 kg. 850 mL ÷ 8 h = 106 mL/h. 106 ÷ 70 = <strong>1.5 mL/kg/h</strong>. This is above 0.5 mL/kg/h.</li>
</ol>
''' + box("judge", "One number is not the answer", '''<p>I&amp;O charts are often incomplete, even in good hospitals. A daily weight, taken at the same time on the same scale, is a better guide to fluid change: 1 kg gained or lost in a day is about 1 L of fluid. If the chart says +200 mL and the client is 2 kg heavier with swollen ankles, believe the client and the scale. Section 5.10 explains weighing.</p>''') + box("life", "Children and older adults", '''<ul>
<li><strong>Infants and children:</strong> weigh diapers. The limit for low urine output is higher for small children, so use your pediatric policy. Small losses matter more in a small body.</li>
<li><strong>Older adults:</strong> some drink less because they are afraid of not reaching the toilet in time. Plan toilet help along with the drinks.</li>
<li><strong>Fluid limits:</strong> for a client with a fluid restriction, plan the day with them: how much with meals, how much with pills, how much to keep for the evening.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
''' + sbar("I am calling about low urine output for Mr. Desmond Pryce, 66, on 5 North.",
 "He had bowel surgery yesterday. He weighs 80 kg. He has a urinary catheter and IV fluid at 100 mL/h.",
 "He has passed 110 mL of urine in the last 4 hours. That is about 28 mL/h, or 0.34 mL/kg/h. The catheter is not kinked and his bladder is not full to the touch. BP 102/60, pulse 108. His balance since midnight is +900 mL.",
 "Could you assess him now? Would you like a bladder scan, blood work or a change in his fluids?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-08-11 1500 I&O 0700 to 1500. Intake: oral 580 mL, IV 700 mL, total 1280 mL. Output: urine 850 mL (clear, yellow), emesis 120 mL (green, no blood), wound drain 45 mL (pink), total 1015 mL. Balance +265 mL. Urine 1.5 mL/kg/h. Weight 70.2 kg at 0630 (yesterday 70.0 kg). — T. Student, PN student")
