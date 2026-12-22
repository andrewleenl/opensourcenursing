from common import ref, about, link

SUMMARY = '''<h2 id="takeaways">Key takeaways</h2>
<ol class="takeaways">
<li><strong>Awake, upright, small amounts, no rush.</strong> Sit down to help, and keep the client up for at least 30 minutes after eating.</li>
<li><strong>Follow the dysphagia plan exactly.</strong> Ice, ice cream, gelatin and broth are thin fluids.</li>
<li><strong>Stop the meal</strong> at the first cough, wet voice or change in breathing.</li>
<li><strong>Thick drinks lower aspiration, but have not been shown to prevent pneumonia.</strong> Watch for dehydration.</li>
<li><strong>Measure in millilitres.</strong> Ice chips count as half. Every flush counts. Balance = intake − output.</li>
<li><strong>Urine below 0.5 mL/kg/h in an adult needs a call.</strong></li>
<li><strong>No nasal tube with a possible skull base or facial fracture.</strong> Never force a tube, and pull it back at once if the client cannot breathe well.</li>
<li><strong>Every tube placed blindly needs an X-ray before anything goes down it.</strong> Then mark it and record the number.</li>
<li><strong>Never trust air and a stethoscope, or bubbles.</strong> A pH of 5.5 or lower (or your agency's lower limit) helps, but it is only one part of the check.</li>
<li><strong>Check the mark before every use, and every 4 hours during a continuous feed.</strong> If in doubt, do not use the tube.</li>
<li><strong>Keep the head of the bed at 30° to 45°,</strong> and trace the line before you connect.</li>
<li><strong>Do not stop a feed for a small residual volume alone.</strong> Look at the whole client.</li>
<li><strong>One medication at a time, with water in between.</strong> Never crush extended-release or enteric-coated products, and never use an intravenous (IV) syringe.</li>
<li><strong>A gastrostomy tube that comes out in the first 4 weeks is an emergency.</strong> Put nothing in the opening.</li>
</ol>
'''

CASE = '''
<p class="case-intro">This case follows one client through three days in an Ontario hospital. Work through the stages in order, and answer each stage's question using only what is known at that point.</p>
<h3 class="stage">Stage 1 · Tuesday 0745, breakfast</h3>
<p>Hiroshi Tanabe, 74, has Parkinson disease. He was admitted on Sunday with pneumonia. His dysphagia plan is level 4 food and level 2 drinks on the International Dysphagia Diet Standardisation Initiative (IDDSI) scale. His wife, Michiko, usually helps him with breakfast, but she is late today. Sam, RPN, brings in the tray. Mr. Tanabe is lying low in the bed. He opens his eyes when Sam says his name, and then closes them again. His answer is one word, and his voice sounds wet. The juice on the tray is level 2.</p>
<div class="qslot" data-qids="q1"></div>
<h3 class="stage">Stage 2 · Tuesday 1500, end of the shift</h3>
<p>By noon he was awake, his voice was clear, and the speech-language pathologist had seen him. From 0700 to 1500 he took 150 mL of thickened juice, 120 mL of thickened tea and 180 mL of pureed soup. His intravenous (IV) fluid ran at 75 mL/h for the 8 hours, and he had one 50 mL IV antibiotic. He passed 140 mL, 110 mL and 95 mL of urine, and he vomited 80 mL.</p>
<div class="qslot" data-qids="q2"></div>
<h3 class="stage">Stage 3 · Wednesday 1000, a new tube</h3>
<p>He is still too tired to eat enough. He and Michiko agree to a feeding tube for a short time, and the physician writes the order. Nadia, RN, checks that he has had no nose or head injury. She explains each step, and he agrees to raise his left hand if he wants her to pause. When the tube is in about 25 cm, he starts to cough hard and cannot speak. His oxygen saturation falls from 94% to 87%.</p>
<div class="qslot" data-qids="q3"></div>
<h3 class="stage">Stage 4 · Wednesday 1115, waiting</h3>
<p>He recovered quickly. The second try, in the other nostril, went smoothly. The mark is at the nostril, at 57 cm. The fluid from the tube is pale green, with a pH of 4.5. The X-ray was taken 10 minutes ago, and nobody has read it yet. His noon medications are due soon.</p>
<div class="qslot" data-qids="q4"></div>
<h3 class="stage">Stage 5 · Thursday 1400, after a coughing spell</h3>
<p>The X-ray confirmed that the tube was in the stomach. His feed has been running at 60 mL/h since Wednesday afternoon. At 1400, Michiko says that he had a bad coughing spell 15 minutes ago, but is fine now. He smiles and gives a thumbs up. Oxygen saturation is 95%. The mark on the tube now reads 49 cm at the nostril.</p>
<div class="qslot" data-qids="q5"></div>
'''

Q = [
 dict(id="q1", tag="Core", level="Applying", multi=False, skill=["8.1", "8.2"],
  stem="What should Sam do first?",
  opts=["Start with the juice, and watch closely for coughing",
        "Wake him with a cool cloth, and then offer half a teaspoon of food",
        "Hold the meal, sit him up, and check his breathing and SpO₂",
        "Add more thickener to the juice, and offer it by teaspoon"],
  ans=["c"],
  rat="<strong>C is correct.</strong> A drowsy client with a wet voice should not be given food or fluid. Sam keeps him safe first, checks breathing and oxygen saturation, and then reports the change (Heart and Stroke Foundation of Canada, 2021). <strong>A</strong> is incorrect: the right thickness does not make it safe to swallow while sleepy, and aspiration can be silent. <strong>B</strong> is incorrect: a client who has to be roused for each mouthful is not alert enough to eat. <strong>D</strong> is incorrect: nobody changes the thickness without a new assessment, and more thickener leaves more residue in the throat."),
 dict(id="q2", type="calc", tag="Core", level="Applying", skill=["8.3"],
  stem="What is Mr. Tanabe's fluid balance for the shift? Type a minus sign if the balance is negative.",
  ans=["675"], unit="mL", tol=0,
  rat="<strong>The balance is +675 mL.</strong> Oral intake is 150 + 120 + 180 = 450 mL. IV intake is 75 mL/h × 8 h = 600 mL, plus 50 mL = 650 mL. Total intake is 450 + 650 = 1100 mL. Output is 140 + 110 + 95 + 80 = 425 mL. The balance is 1100 − 425 = +675 mL. Common slips: leaving out the 600 mL of IV fluid (+75 mL) or the emesis (+755 mL) (Bowen, 2024)."),
 dict(id="q3", tag="Core", level="Applying", multi=False, skill=["8.4"],
  stem="What should Nadia do now?",
  opts=["Ask him to sip water and swallow while the tube goes down",
        "Hold the tube still until his oxygen saturation is back to 94%",
        "Move the tube forward quickly, past the back of his throat",
        "Pull the tube back right away, and stay with him"],
  ans=["d"],
  rat="<strong>D is correct.</strong> Hard coughing, no voice and a fall in oxygen saturation suggest that the tube is in the airway. It must come back at once, and right out if he does not settle (NSW Health, 2023). <strong>A</strong> is incorrect: water could go into the lungs. He also cannot have thin fluids. <strong>B</strong> is incorrect: the tube would still be in his airway. <strong>C</strong> is incorrect: moving it forward could push it into a lung and cause a pneumothorax."),
 dict(id="q4", tag="Core", level="Analyzing", multi=True, skill=["8.5"],
  stem="Which actions are correct at this point? Select all that apply.",
  opts=["Give nothing through the tube until the X-ray result is in the chart",
        "Flush the tube with 30 mL of water while they wait for the result",
        "Record the pH, the look of the fluid and the mark of 57 cm",
        "Push in air and listen over the stomach for a second check",
        "Ask for the X-ray to be read soon, and say that the noon doses may be late"],
  ans=["a", "c", "e"],
  rat="<strong>A, C and E are correct.</strong> A tube that was placed blindly needs an X-ray, read by a qualified person, before the first use (AACN, 2016). Recording the findings and following up on delays are part of safe care. <strong>B</strong> is incorrect: water is also something put into a tube that has not been confirmed. <strong>D</strong> is incorrect: this test is unreliable and must not be used, even as an extra."),
 dict(id="q5", tag="RN", level="Analyzing", multi=False, skill=["8.5", "8.6"],
  stem="What is the best action?",
  opts=["Stop the feed, assess him, and ask for an X-ray before the tube is used",
        "Pause the feed, push the tube in 8 cm, and restart when the mark is right",
        "Continue the feed, and check the mark and his breathing every hour",
        "Slow the feed to 30 mL/h, raise the head of the bed, and call the dietitian"],
  ans=["a"],
  rat="<strong>A is correct.</strong> The mark has moved from 57 cm to 49 cm, so 8 cm of tube has come out. The tip may be in the esophagus or the airway. A tube that has moved is not used until its position is confirmed again (NSW Health, 2023), and an X-ray settles the doubt (McGill University Health Centre, 2016). <strong>B</strong> is incorrect: a tube that is pushed in blindly needs to be confirmed again. <strong>C</strong> is incorrect: a small tube can be in the wrong place with few signs. <strong>D</strong> is incorrect: formula would still run through a tube that may be in the wrong place."),
 dict(id="n1", type="cloze", tag="Core", level="Understanding", skill=["8.1"],
  stem="A nurse teaches a new volunteer how to help a client with lunch. Choose the best word or phrase for each blank.",
  text="Help the client to sit [[1]]. Bring the spoon [[2]], and wait for a swallow before the next one. After the meal, keep the client upright for at least [[3]].",
  drops=[["at 45°, with the chin up", "near 90°, head slightly forward", "at 60°, head resting back"],
         ["from above the nose", "from the side of the face", "from below the mouth"],
         ["10 minutes", "30 minutes", "2 hours"]],
  ans=[1, 2, 1],
  rat="<strong>Upright, from below, 30 minutes.</strong> Sitting close to 90° with the head slightly forward helps food to go down the right way (Heart and Stroke Foundation of Canada, 2021). A spoon from above or a head that rests back opens the path to the airway. Staying up for at least 30 minutes after a meal lowers the chance that food comes back up. Ten minutes is too short, and two hours is not needed and tires many clients."),
 dict(id="q6", tag="Core", level="Applying", multi=False, skill=["8.2"],
  stem="A client's plan is level 2 (mildly thick) drinks. The agency uses a starch-based thickener. The client has a new order for polyethylene glycol (PEG) 3350 powder for constipation. What should the nurse do?",
  opts=["Stir the powder into the thickened juice, and give it right away",
        "Hold the dose, and ask the pharmacist for a safe way to give it",
        "Mix the powder with plain water, and give it in small sips",
        "Mix the powder with juice, and add twice the usual thickener"],
  ans=["b"],
  rat="<strong>B is correct.</strong> PEG 3350 makes starch-thickened fluid thin and watery, so the client could aspirate it (ISMP Canada, 2019). The pharmacist can suggest a xanthan gum thickener or another laxative. <strong>A</strong> is incorrect: this is the dangerous mixture. <strong>C</strong> is incorrect: thin fluid is not allowed in this plan, whatever its purpose. <strong>D</strong> is incorrect: the starch still breaks down, and the result cannot be predicted."),
 dict(id="n2", type="calc", tag="Core", level="Applying", skill=["8.3"],
  stem="A client who weighs 60 kg has a urinary catheter. In the last 4 hours, 72 mL of urine has drained. What is the urine output in mL/kg/h?",
  ans=["0.3"], unit="mL/kg/h", tol=0,
  rat="<strong>0.3 mL/kg/h.</strong> 72 mL ÷ 4 h = 18 mL/h. 18 mL/h ÷ 60 kg = 0.3 mL/kg/h. This is below 0.5 mL/kg/h, so check the catheter for a kink or a block, assess the client, and call the prescriber (London Health Sciences Centre, 2023)."),
 dict(id="n3", type="order", tag="Core", level="Applying", skill=["8.4"],
  stem="A nurse inserts a small-bore nasogastric tube for feeding. Put these steps in order, from first to last.",
  opts=["Measure the client, and mark the length on the tube",
        "Get an X-ray, and wait for the written result",
        "Slide the tube along the floor of the nose to the back of the throat",
        "Record the centimetre mark at the nostril, and start the feed as ordered",
        "Ask the client to tip the head forward and swallow as the tube moves down",
        "Tape the tube for now, and do the bedside checks"],
  ans=["a", "c", "e", "f", "b", "d"],
  rat="<strong>A, C, E, F, B, D.</strong> Measure first, because the length tells you when to stop. The tube goes straight back along the floor of the nose, and then down with each swallow. Tape it so that it cannot move while you do the bedside checks. These checks help you to decide whether to send the client for an X-ray or to start again (AACN, 2016). Nothing goes down the tube before the X-ray result is written. The mark is recorded when the place is confirmed, so that the next nurse can tell if the tube has moved."),
 dict(id="n4", type="matrix", tag="Core", level="Analyzing", skill=["8.5"],
  stem="A nurse checks five feeding tubes before the 1200 feeds. The agency's pH limit is 5.5. For each client, choose what to do with the tube.",
  rows=["Mark at 54 cm, the same as in the chart. X-ray result in the chart. No cough. Fluid pH 4.5",
        "Mark at 54 cm, the same as in the chart. The client vomited an hour ago, and there is a loop of tube in the mouth",
        "Tube replaced on the night shift. The only X-ray result in the chart is from three days ago",
        "Mark at 60 cm, the same as in the chart. X-ray result in the chart. Comfortable. Policy does not include pH",
        "Mark at 47 cm. The chart says 55 cm. The client feels well, and the oxygen saturation is 97%"],
  cols=["Use it", "Do not use it"], ans=[0, 1, 1, 0, 1],
  rat="<strong>Use tubes 1 and 4.</strong> Each has an X-ray result for this tube, a mark that has not moved, and a comfortable client. <strong>Do not use tubes 2, 3 and 5.</strong> In <strong>2</strong>, the mark has not moved, but the tube has coiled in the mouth after vomiting. In <strong>3</strong>, a new tube needs its own X-ray (AACN, 2016). In <strong>5</strong>, 8 cm has come out. A client can look well with a tube in the wrong place (NSW Health, 2023)."),
 dict(id="n5", type="calc", tag="Core", level="Applying", skill=["8.6"],
  stem="The order reads: \"1.2 kcal/mL formula, 1520 mL in 24 hours, by continuous enteral pump from 1400 to 0900 daily.\" At what rate should the nurse set the pump?",
  ans=["80"], unit="mL/h", tol=0,
  rat="<strong>80 mL/h.</strong> The feed runs from 1400 to 0900, which is 19 hours. 1520 mL ÷ 19 h = 80 mL/h. Dividing by 24 hours gives about 63 mL/h, and the client would miss more than 300 mL of food each day. The strength of the formula is not needed for the rate. Read the rate back against the order before you press start (ASPEN, 2024)."),
 dict(id="q7", tag="RN", level="Analyzing", multi=False, skill=["8.6"],
  stem="A client in intensive care has a continuous gastric feed. The unit still checks the gastric residual volume every 12 hours, and its policy limit is 500 mL. The volume is 220 mL. The abdomen is soft, and the client has had no vomiting and had a stool today. What should the nurse do?",
  opts=["Return the fluid, stop the feed, and call the physician for advice",
        "Discard the fluid, and restart the feed at half of the ordered rate",
        "Return the fluid, and change to hourly checks until it is below 100 mL",
        "Return the fluid, and continue the feed at this rate"],
  ans=["d"],
  rat="<strong>D is correct.</strong> The volume is below the limit, and there are no other signs that the client is not tolerating the feed. Stopping would only mean less nutrition (Critical Care Nutrition, 2015b; LHSC, 2025). <strong>A</strong> and <strong>B</strong> are incorrect: both cut the client's food for no good reason. <strong>C</strong> is incorrect: more checks add no safety and can block the tube. ASPEN (2024) advises against routine checks in intensive care."),
 dict(id="n6", tag="RN", level="Analyzing", multi=False, skill=["8.6"],
  stem="A client with a body mass index of 15 kg/m<sup>2</sup> has eaten almost nothing for 12 days. A tube feed started two days ago. Today there is new ankle swelling and weakness. Phosphate was 0.9 mmol/L before the feed and is 0.5 mmol/L now. What is the nurse's priority?",
  opts=["Raise the legs, and measure the ankles and the weight each morning",
        "Call the prescriber today, and ask about the feed rate and phosphate",
        "Call the dietitian, and ask for a higher feed rate from today",
        "Repeat the blood test in 48 hours, and leave the feed as it is"],
  ans=["b"],
  rat="<strong>B is correct.</strong> The client was at high risk: a body mass index below 16 kg/m<sup>2</sup> and little food for more than 10 days (NICE, 2017). Phosphate has fallen by 44% in two days. A fall of more than 30% within 5 days of starting to feed is severe refeeding syndrome (da Silva et al., 2020). The plan has to change now. <strong>A</strong> is incorrect: it treats the swelling as a simple fluid problem. <strong>C</strong> is incorrect: feeding faster can make the levels fall further. <strong>D</strong> is incorrect: waiting leaves the heart and the breathing muscles at risk."),
 dict(id="n7", type="bowtie", tag="RN", level="Analyzing", skill=["8.6", "8.7"],
  data="<p><strong>1010:</strong> Client with an 8 French nasogastric tube and a continuous feed at 65 mL/h. Medications were given by tube at 0945, with the bed flat for a dressing change. Now coughing, voice wet. Respirations 28 (16 at 0800). SpO<sub>2</sub> 89% on room air (96% at 0800). Temperature 37.1 °C. The mark is at 55 cm, the same as in the chart. Blood glucose 7.4 mmol/L.</p>",
  stem="Complete the diagram: the most likely problem, the two actions to take first, and the two findings to follow most closely.",
  groups=[dict(label="Actions to take first", opts=["Flush the tube with 30 mL of warm water", "Stop the feed, and sit the client up", "Slow the feed to 30 mL/h", "Suction if needed, give oxygen as ordered, and call for help", "Give 15 g of glucose by tube"], ans=["b", "d"]),
          dict(label="Most likely problem", opts=["Blocked feeding tube", "Hypoglycemia", "Refeeding syndrome", "Aspiration of feed"], ans=["d"]),
          dict(label="What to follow most closely", opts=["Oxygen saturation and work of breathing", "Number of stools", "Temperature and lung sounds", "Gastric residual volume every hour", "Skin at the nostril"], ans=["a", "c"])],
  rat="<strong>Aspiration.</strong> Sudden coughing, a wet voice, fast breathing and low oxygen saturation, after the bed was flat with the feed running, point to formula in the airway. A mark that has not moved does not rule it out. <strong>First actions:</strong> stop the feed, sit the client up, suction if needed, support oxygen and call for help (NSW Health, 2023). Slowing the feed still lets formula in, and a flush adds more fluid. The glucose is normal, so sugar is not needed. <strong>Follow</strong> the oxygen saturation and work of breathing now, and the temperature and lung sounds over the next days, because pneumonia may follow. <strong>Prevention:</strong> turn off the feed before the bed is laid flat."),
 dict(id="q8", tag="Core", level="Analyzing", multi=True, skill=["8.7"],
  stem="A client now takes all medications through a gastrostomy tube. Which orders must the nurse question before giving the next dose? Select all that apply.",
  opts=["Hydromorphone controlled-release capsule, 6 mg every 12 hours, by enteral tube",
        "Acetaminophen liquid, 650 mg, when needed for pain, by enteral tube",
        "Furosemide immediate-release tablet, 40 mg daily, by enteral tube",
        "Enteric-coated ASA tablet, 81 mg daily, by enteral tube",
        "Amoxicillin liquid, 500 mg every 8 hours, by enteral tube"],
  ans=["a", "d"],
  rat="<strong>A and D are correct.</strong> Crushing a controlled-release opioid releases 12 hours of medication at once, which can stop breathing. An enteric coating must not be crushed, and its pieces block the tube (ISMP Canada, 2013). <strong>B</strong>, <strong>C</strong> and <strong>E</strong> are suitable forms with the correct route. An immediate-release tablet can be crushed to a fine powder. The nurse still gives each one by itself, with water in between."),
 dict(id="n8", type="calc", tag="Core", level="Applying", skill=["8.7", "8.3"],
  stem="A client has three medications due by feeding tube. Each is mixed in 15 mL of water. The order says to flush with 30 mL before the first medication, 15 mL between medications, and 30 mL after the last. How much water does the nurse add to the intake record?",
  ans=["135"], unit="mL", tol=0,
  rat="<strong>135 mL.</strong> Mixing: 3 × 15 mL = 45 mL. Flushes: 30 mL before, two flushes of 15 mL between the three medications (30 mL), and 30 mL after = 90 mL. Total: 45 + 90 = 135 mL. If this happens three times a day, it is 405 mL, which matters for a client with a fluid limit. All of it is recorded as intake (LHSC, 2025)."),
 dict(id="q9", tag="Core", level="Applying", multi=False, skill=["8.8"],
  stem="A client's PEG tube was first inserted 10 days ago. The nurse finds it lying in the bed. The client feels well. What should the nurse do?",
  opts=["Rinse the tube, slide it back in gently, and check the pH before the next feed",
        "Insert a urinary catheter of the same size to hold the tract open",
        "Cover the opening, put nothing in it, and call the physician right now",
        "Cover the opening, and book a clinic visit for a new tube this week"],
  ans=["c"],
  rat="<strong>C is correct.</strong> Loss of a PEG tube in the first 4 weeks is an emergency. The stomach may not have sealed to the abdominal wall (Bischoff et al., 2022). <strong>A</strong> and <strong>B</strong> are incorrect: a tube or catheter pushed into a new tract can end up in the abdomen, outside the stomach. <strong>D</strong> is incorrect: the tract will close, and the client has no way to take food, water or medication."),
 dict(id="n9", tag="Core", level="Applying", multi=True, skill=["8.8"],
  stem="A nurse cares for a client whose PEG tube was inserted 6 months ago. Which findings or actions need to be reported or corrected? Select all that apply.",
  opts=["The outer disc presses a dent into the skin",
        "The site is dry, and has been left open to the air",
        "The tube is hard to move, and flushing it hurts",
        "The number at the skin is 2 cm higher than the number in the chart",
        "A thick pad has been folded under the disc",
        "Formula is leaking onto the skin"],
  ans=["a", "c", "d", "e", "f"],
  rat="<strong>All except B.</strong> A disc that dents the skin (<strong>A</strong>) or a thick pad under it (<strong>E</strong>) presses the inner bumper into the stomach wall. A tube that is hard to move and hurts when flushed (<strong>C</strong>) may already be a buried bumper: stop using it. A change in the number at the skin (<strong>D</strong>) means that the tube has moved. Leaking formula (<strong>F</strong>) breaks down the skin and needs a cause. <strong>B</strong> is normal care for a healed site (Bischoff et al., 2022)."),
 dict(id="q10", tag="RN", level="Analyzing", multi=False, skill=["8.6"],
  stem="A client with type 2 diabetes has a continuous tube feed and received long-acting insulin at 0800. At 1000 the tube comes out, and a new one cannot be placed until the afternoon. What is the nurse's priority?",
  opts=["Check the glucose now, and call the prescriber about IV dextrose",
        "Offer 120 mL of juice by mouth, and check the glucose in 15 minutes",
        "Plan to run the feed at twice the rate when the new tube is in",
        "Record the time, and check the glucose with the next routine set"],
  ans=["a"],
  rat="<strong>A is correct.</strong> The insulin is still working, but the sugar supply has stopped. IV dextrose may be needed to prevent hypoglycemia (Malcolm et al., 2018). <strong>B</strong> is incorrect: the client may not be able to swallow safely. <strong>C</strong> is incorrect: a faster rate needs an order, and does nothing about the risk now. <strong>D</strong> is incorrect: waiting could miss a serious low."),
]

PRACTICE_QIDS = ["n1", "q6", "n2", "n3", "n4", "n5", "q7", "n6", "n7", "q8", "n8", "q9", "n9", "q10"]

TERMS = [
 ("aspiration", "Food, fluid, saliva or stomach contents going into the airway or lungs. Silent aspiration happens with no cough."),
 ("bolus feed", "A set volume of formula given over a short time, several times a day."),
 ("buried bumper syndrome", "The inner bumper of a gastrostomy tube grows into the stomach wall, often because the outer disc is too tight."),
 ("Canadian Nutrition Screening Tool (CNST)", "Two questions that find adults at risk of malnutrition when they are admitted to hospital."),
 ("closed system", "A sealed, ready-to-hang container of formula that is not opened before it is connected."),
 ("CoNEX", "Corrected nose-ear-xiphoid: a formula for how far to insert a nasogastric tube in an adult."),
 ("dysphagia", "Difficulty with swallowing."),
 ("ENFit", "A connector design for enteral equipment that does not fit IV lines."),
 ("enteral", "Through the stomach or bowel, usually by a tube."),
 ("enteric-coated", "Covered with a layer that keeps a tablet from dissolving in the stomach. Do not crush."),
 ("fluid balance", "Total intake minus total output over a set time."),
 ("gastric residual volume (GRV)", "The amount of fluid that can be drawn back from the stomach during tube feeding."),
 ("gastrostomy tube (G-tube)", "A tube through the abdominal wall into the stomach."),
 ("hang time", "The longest time that formula may stay at room temperature once it is opened or spiked."),
 ("insensible losses", "Water lost through the skin and breath. It cannot be measured directly."),
 ("International Dysphagia Diet Standardisation Initiative (IDDSI)", "The group that made the 0 to 7 scale for drink thickness and food texture."),
 ("jejunostomy tube", "A tube that ends in the jejunum, part of the small bowel."),
 ("nasogastric (NG) tube", "A tube through the nose and esophagus into the stomach."),
 ("NEX", "The distance from the tip of the nose to the earlobe to the xiphoid. Used alone, it is often too short."),
 ("percutaneous endoscopic gastrostomy (PEG)", "A gastrostomy tube placed through the skin with the help of a camera in the stomach."),
 ("refeeding syndrome", "Dangerous shifts in fluid and electrolytes when a malnourished person starts to be fed again."),
 ("stoma", "An opening made in the body, such as the opening for a gastrostomy tube."),
 ("stylet", "A wire inside a small-bore tube that stiffens it for insertion. Never put it back in while the tube is in the client."),
 ("tract", "The passage through the abdominal wall from the stoma to the stomach."),
 ("xiphoid", "The small tip at the lower end of the breastbone."),
]

D = "https://doi.org/"
R = "Retrieved December 19, 2026, from "

REFS = [
 'Alberta Health Services. (2018). <em>Canadian Nutrition Screening Tool (CNST)</em> (Form 21101). ' + link("https://www.albertahealthservices.ca/frm-21101.pdf"),
 'Alberta Health Services. (2022). <em>Nutrition guideline: Dysphagia</em>. ' + link("https://www.albertahealthservices.ca/assets/info/nutrition/if-nfs-ng-dysphagia.pdf"),
 'Alberta Health Services. (2025). <em>Surgery admission adult order set</em> (Form 22233). ' + link("https://www.albertahealthservices.ca/frm-22233.pdf"),
 'Alberta Health Services. (2026a). <em>Canadian Nutrition Screening Tool: Frequently asked questions</em>. ' + link("https://www.albertahealthservices.ca/assets/info/nutrition/if-nfs-cnst-faq.pdf"),
 'Alberta Health Services. (2026b, June 16). <em>Polyethylene glycol 3350 laxative and thickening agents guidance</em> (FPP-11). Calgary Type A Continuing Care Home Formulary. ' + link("https://www.albertahealthservices.ca/assets/info/hp/ltc/if-hp-ltc-pharm-polyethylene-glycol-3350.pdf"),
 'Alberta Health Services. (n.d.-a). <em>Administering medication</em>. Pediatric Eating and Swallowing Clinical Practice Guide. ' + R + link("https://peas.albertahealthservices.ca/cpg/10317/Administering-Medication"),
 'Alberta Health Services. (n.d.-b). <em>Enteral nutrition administration time</em>. Pediatric Eating and Swallowing Clinical Practice Guide. ' + R + link("https://peas.albertahealthservices.ca/cpg/10554/Enteral-Nutrition-Administration-Time"),
 'Alberta Health Services. (n.d.-c). <em>Troubleshooting for enteral nutrition</em>. Pediatric Eating and Swallowing Clinical Practice Guide. ' + R + link("https://peas.albertahealthservices.ca/cpg/10316/Troubleshooting-for-Enteral-Nutrition"),
 'American Association of Critical-Care Nurses. (2016, September 15). <em>Feeding tube placement</em> [News release]. ' + link("https://www.aacn.org/newsroom/feeding-tube-placement"),
 'American Association of Critical-Care Nurses. (2020). <em>Initial and ongoing verification of feeding tube placement in adults</em> [Practice alert, published 2016, evidence updated 2020]. ' + link("https://www.aacn.org/clinical-resources/practice-alerts/initial-and-ongoing-verification-of-feeding-tube-placement-in-adults"),
 'American Society for Parenteral and Enteral Nutrition. (2024). <em>Enteral nutrition care pathway for critically ill adult patients</em>. ' + link("https://nutritioncare.org/wp-content/uploads/2024/12/EN-Pathway_Print.pdf"),
 'Batchelor-Murphy, M. K., McConnell, E. S., Amella, E. J., Anderson, R. A., Bales, C. W., Silva, S., Barnes, A., Beck, C., &amp; Colon-Emeric, C. S. (2017). Experimental comparison of efficacy for three handfeeding techniques in dementia. <em>Journal of the American Geriatrics Society, 65</em>(4), e89–e94. ' + link(D + "10.1111/jgs.14728"),
 'Bischoff, S. C., Austin, P., Boeykens, K., Chourdakis, M., Cuerda, C., Jonkers-Schuitema, C., Lichota, M., Nyulasi, I., Schneider, S. M., Stanga, Z., &amp; Pironi, L. (2022). ESPEN practical guideline: Home enteral nutrition. <em>Clinical Nutrition, 41</em>(2), 468–488. ' + link(D + "10.1016/j.clnu.2021.10.018"),
 'Boeykens, K., Holvoet, T., &amp; Duysburgh, I. (2023). Nasogastric tube insertion length measurement and tip verification in adults: A narrative review. <em>Critical Care, 27</em>(1), Article 317. ' + link(D + "10.1186/s13054-023-04611-6"),
 'Bowen, C. (2024). <em>Clinical nursing skills</em>. OpenStax. ' + link("https://openstax.org/books/clinical-nursing-skills/pages/19-2-nursing-assessment-for-fluid-and-electrolytes"),
 'Chu, Y.-H., &amp; Chao, J. C.-J. (2025). Effectiveness of diet modification on dietary nutrient intake, aspiration, and fluid intake for adults with dysphagia: A meta-analysis of randomized controlled trials. <em>The Journal of Nutrition, Health and Aging, 29</em>(4), Article 100486. ' + link(D + "10.1016/j.jnha.2025.100486"),
 'Cichero, J. A. Y., Lam, P., Steele, C. M., Hanson, B., Chen, J., Dantas, R. O., Duivestein, J., Kayashita, J., Lecko, C., Murray, J., Pillay, M., Riquelme, L., &amp; Stanschus, S. (2017). Development of international terminology and definitions for texture-modified foods and thickened fluids used in dysphagia management: The IDDSI framework. <em>Dysphagia, 32</em>(2), 293–314. ' + link(D + "10.1007/s00455-016-9758-y"),
 ref("rn"), ref("scope"), ref("rpn"), ref("documentation"), ref("medication"),
 'Critical Care Nutrition. (2015a). <em>Canadian clinical practice guidelines: 5.4 Strategies to optimize delivery and minimize risks of EN: Body position</em>. ' + link("https://criticalcarenutrition.com/docs/CPGs%202015/5.4%202015.pdf"),
 'Critical Care Nutrition. (2015b). <em>Canadian clinical practice guidelines: 5.5 Strategies to optimize delivery and minimize risks of EN: Threshold of gastric residual volumes</em>. ' + link("https://www.criticalcarenutrition.com/docs/CPGs%202015/5.5%202015.pdf"),
 'Crook, M. A. (2014). Refeeding syndrome: Problems with definition and management. <em>Nutrition, 30</em>(11–12), 1448–1455. ' + link(D + "10.1016/j.nut.2014.03.026"),
 'da Silva, J. S. V., Seres, D. S., Sabino, K., Adams, S. C., Berdahl, G. J., Citty, S. W., Cober, M. P., Evans, D. C., Greaves, J. R., Gura, K. M., Michalski, A., Plogsted, S., Sacks, G. S., Tucker, A. M., Worthington, P., Walker, R. N., Ayers, P., &amp; Parenteral Nutrition Safety and Clinical Practice Committees, American Society for Parenteral and Enteral Nutrition. (2020). ASPEN consensus recommendations for refeeding syndrome. <em>Nutrition in Clinical Practice, 35</em>(2), 178–195. ' + link(D + "10.1002/ncp.10474"),
 'De Lange, E., Boeykens, K., Beeckman, D., &amp; Torsy, T. (2024). The clinical effectiveness of the corrected nose-earlobe-xiphoid distance formula in determining the internal length of a nasogastric tube in adults: A retrospective study. <em>Intensive and Critical Care Nursing, 85</em>, Article 103783. ' + link(D + "10.1016/j.iccn.2024.103783"),
 'Deng, Y., Cui, Y., Zhao, J., Liu, S., Fu, Y., Zhang, T., &amp; Wang, J. (2026). Comparison of formula-derived nasogastric tube insertion lengths in neurosurgical critically ill adults: A retrospective radiographic study. <em>International Journal of Nursing Studies</em>, Article 105761. Advance online publication. ' + link(D + "10.1016/j.ijnurstu.2026.105761"),
 ref("bccampus"),
 'Ernstmeyer, K., &amp; Christman, E. (Eds.). (2023). <em>Nursing skills</em> (2nd ed.). WisTech Open. ' + link("https://wtcs.pressbooks.pub/nursingskills/"),
 'General, O. Reg. 246/22. (2022). Under <em>Fixing Long-Term Care Act, 2021</em>, S.O. 2021, c. 39, Sched. 1. ' + link("https://www.ontario.ca/laws/regulation/220246"),
 ref("reg275"),
 'Hansen, T., Beck, A. M., Kjaersgaard, A., &amp; Poulsen, I. (2022). Second update of a systematic review and evidence-based recommendations on texture modified foods and thickened liquids for adults (above 17 years) with oropharyngeal dysphagia. <em>Clinical Nutrition ESPEN, 49</em>, 551–555. ' + link(D + "10.1016/j.clnesp.2022.03.039"),
 'Heart and Stroke Foundation of Canada. (2021). <em>Taking action for optimal community and long-term stroke care: Section 3.3, nutrition and swallowing</em> [Slides]. ' + link("https://heartandstroke.ca/-/media/1-stroke-best-practices/tacls/tacls-swallowingnutrition-april20"),
 'Heart and Stroke Foundation of Canada. (2025). <em>Canadian stroke best practice recommendations: Stroke rehabilitation, section 6. Swallowing (dysphagia), nutrition and oral care</em>. ' + link("https://www.strokebestpractices.ca/recommendations/stroke-rehabilitation-delivery/6-swallowing-nutrition-and-oral-care"),
 'Hospital for Sick Children. (2026a, April 7). <em>What to consider when the pH of a gastric aspirate from a nasogastric (NG) tube is greater than 5.5?</em> Connected Care. ' + link("https://connectedcare.sickkids.ca/what-to-consider-when-the-ph-of-gastric-aspirate-from-ng-tube-is-greater-than-5-5/"),
 'Hospital for Sick Children. (2026b). <em>Transitioning to adult care with a G tube</em>. AboutKidsHealth. ' + link("https://www.aboutkidshealth.ca/globalassets/assets/transition-package---g-tubes.pdf"),
 'Institute for Safe Medication Practices. (2024). Survey results reveal tubing misconnections are common and underreported: Part I. <em>ISMP Medication Safety Alert! Acute Care, 29</em>(22), 1–5. ' + link("https://home.ecri.org/blogs/guidance-insights-tools/survey-results-reveal-tubing-misconnections-are-common-and-underreported-part-i"),
 'Institute for Safe Medication Practices Canada. (2011). <em>Alert: Reports of severe harm after intravenous administration of breast milk</em>. ' + link("https://ismpcanada.ca/wp-content/uploads/ISMPCSB2011-05-ALERT-Reports_of_Severe_harm_after_IV_admin_breast_milk.pdf"),
 'Institute for Safe Medication Practices Canada. (2013). Some liquid medications may be unsuitable for administration by enteral tube. <em>ISMP Canada Safety Bulletin, 13</em>(5). ' + link("https://ismpcanada.ca/wp-content/uploads/ISMPCSB2013-05_LiquidMedicationsEnteralTube.pdf"),
 'Institute for Safe Medication Practices Canada. (2019). Potentially harmful interaction between polyethylene glycol laxative and starch-based thickeners. <em>ISMP Canada Safety Bulletin, 19</em>(7). ' + link("https://ismpcanada.ca/wp-content/uploads/ISMPCSB2019-i7-PEG-Thickener.pdf"),
 'International Dysphagia Diet Standardisation Initiative. (2019). <em>Complete IDDSI framework: Detailed definitions 2.0</em>. ' + link("https://www.nhshighland.scot.nhs.uk/media/ap4fvgob/complete_iddsi_framework_detailed_definitions_july_2019.pdf"),
 'Kraft, M. D., Btaiche, I. F., &amp; Sacks, G. S. (2005). Review of the refeeding syndrome. <em>Nutrition in Clinical Practice, 20</em>(6), 625–633. ' + link(D + "10.1177/0115426505020006625"),
 'Laporte, M., Keller, H. H., Payette, H., Allard, J. P., Duerksen, D. R., Bernier, P., Jeejeebhoy, K., Gramlich, L., Davidson, B., Vesnaver, E., &amp; Teterina, A. (2015). Validity and reliability of the new Canadian Nutrition Screening Tool in the "real-world" hospital setting. <em>European Journal of Clinical Nutrition, 69</em>(5), 558–564. ' + link(D + "10.1038/ejcn.2014.270"),
 'Lee, Y.-F., Hsu, T.-W., Liang, C.-S., Yeh, T.-C., Chen, T.-Y., Chen, N.-C., &amp; Chu, C.-S. (2021). The efficacy and safety of tube feeding in advanced dementia patients: A systemic review and meta-analysis study. <em>Journal of the American Medical Directors Association, 22</em>(2), 357–363. ' + link(D + "10.1016/j.jamda.2020.06.035"),
 'London Health Sciences Centre. (2021). <em>Procedure: Insertion of an oral/nasal small bowel feeding tube</em> (reviewed January 17, 2025). Critical Care Trauma Centre. ' + link("https://www.lhsc.on.ca/critical-care-trauma-centre/procedure-insertion-of-an-oral/nasal-small-bowel-feeding-tube"),
 'London Health Sciences Centre. (2023). <em>Standards for fluid balance monitoring</em>. Critical Care Trauma Centre. ' + link("https://www.lhsc.on.ca/critical-care-trauma-centre/standards-for-fluid-balance-monitoring"),
 'London Health Sciences Centre. (2025). <em>Standard of care: Enteral feeding tubes and nutrition</em>. Critical Care Trauma Centre. ' + link("https://www.lhsc.on.ca/critical-care-trauma-centre/standard-of-care-enteral-feeding-tubes-and-nutrition"),
 'Lor, Y.-C., Shih, P.-C., Chen, H.-H., Liu, S.-J., Chao, H.-C., Hwang, L.-C., Hsu, Y.-F., &amp; Yeh, T.-L. (2018). The application of lidocaine to alleviate the discomfort of nasogastric tube insertion: A systematic review and meta-analysis. <em>Medicine, 97</em>(5), Article e9746. ' + link(D + "10.1097/MD.0000000000009746"),
 'Makhnevich, A., Perrin, A., Talukder, D., Liu, Y., Izard, S., Chiuzan, C., D\'Angelo, S., Affoo, R., Rogus-Pulia, N., &amp; Sinvani, L. (2024). Thick liquids and clinical outcomes in hospitalized patients with Alzheimer disease and related dementias and dysphagia. <em>JAMA Internal Medicine, 184</em>(7), 778–785. ' + link(D + "10.1001/jamainternmed.2024.0736"),
 'Malcolm, J., Halperin, I., Miller, D. B., Moore, S., Nerenberg, K. A., Woo, V., &amp; Yu, C. H. (2018). In-hospital management of diabetes. <em>Canadian Journal of Diabetes, 42</em>(Suppl. 1), S115–S123. ' + link(D + "10.1016/j.jcjd.2017.10.014"),
 'McGill University Health Centre. (2016). <em>Rapid review evidence summary: Verification of NGT placement</em>. Division of Nursing Research and MUHC Libraries. ' + link("https://www.muhclibraries.ca/Documents/RR_Final-Report_NG-Tube-Placement_AUG2016.pdf"),
 'National Institute for Health and Care Excellence. (2017). <em>Nutrition support for adults: Oral nutrition support, enteral tube feeding and parenteral nutrition</em> (Clinical guideline CG32, published 2006, updated August 2017). ' + link("https://www.nice.org.uk/guidance/cg32"),
 'Northern Care Alliance NHS Foundation Trust. (2024). <em>Hydration and fluid balance for adult inpatient areas</em> (Version 1.2). ' + link("https://www.nhsprofessionals.nhs.uk/-/media/lts-media/trusts/northern-care-alliance/ncame01623v12hydrationandfluidbalanceforadultinpatientareas.pdf"),
 'Nova Scotia Health. (2023). <em>Tube feeding general information: Patient and family guide</em>. ' + link("https://www.nshealth.ca/sites/default/files/documents/pamphlets/1189.pdf"),
 'NSW Health. (2023). <em>Insertion and management of nasogastric and orogastric tubes in adults</em> (Guideline GL2023_001). ' + link("https://www1.health.nsw.gov.au/pds/ActivePDSDocuments/GL2023_001.pdf"),
 'Royal Children\'s Hospital Melbourne. (2026). <em>Clinical practice guidelines: Gastrostomy</em>. ' + link("https://www.rch.org.au/clinicalguide/guideline_index/gastrostomy_common_problems/"),
 'Torsy, T., van Noort, H. H. J., Taylor, S., Eriksson, M., Verhaeghe, S., &amp; Beeckman, D. (2022). The accuracy of methods for determining the internal length of a nasogastric tube in adult patients: A systematic review. <em>The American Journal of Clinical Nutrition, 116</em>(3), 798–811. ' + link(D + "10.1093/ajcn/nqac146"),
 'Werden Abrams, S., Gandhi, P., &amp; Namasivayam-MacDonald, A. (2023). The adverse effects and events of thickened liquid use in adults: A systematic review. <em>American Journal of Speech-Language Pathology, 32</em>(5), 2331–2350. ' + link(D + "10.1044/2023_AJSLP-22-00380"),
 'Yasuda, H., Kondo, N., Yamamoto, R., Asami, S., Abe, T., Tsujimoto, H., Tsujimoto, Y., &amp; Kataoka, Y. (2021). Monitoring of gastric residual volume during enteral nutrition. <em>Cochrane Database of Systematic Reviews, 2021</em>(9), Article CD013335. ' + link(D + "10.1002/14651858.CD013335.pub2"),
]

ABOUT = about(8, "Nutrition, feeding and enteral tubes", 9)
