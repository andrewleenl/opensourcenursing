from common import ref, about, link

SUMMARY = '''<h2 id="takeaways">Key takeaways</h2>
<ol class="takeaways">
<li><strong>Timing and position come first:</strong> 15 to 30 minutes after a meal, feet on a low stool, knees above the hips.</li>
<li><strong>Every client on a regular opioid needs a bowel plan from day 1.</strong> Docusate alone is not a plan.</li>
<li><strong>Liquid stool after days of nothing may be overflow</strong> around an impaction. It may also be an infection. Assess before you treat.</li>
<li><strong>Do the rectal safety screen every time:</strong> low platelets or white cells, obstruction, unexplained pain, bleeding, recent surgery, heart problems, spinal cord injury, allergy.</li>
<li><strong>Suppository:</strong> left side, past the sphincter, against the wall, not in the stool. Which end goes first matters less.</li>
<li><strong>Phosphate enema:</strong> at most one in 24 hours. Not in kidney disease, heart problems, dehydration or children under 2 without a prescriber. Call if nothing comes out in 30 minutes.</li>
<li><strong>Enema:</strong> no more than 10 cm deep in an adult, low and slow, and never against resistance.</li>
<li><strong>Removing stool by hand:</strong> one finger, plenty of lubricant, no hooking, and stop when the client says stop.</li>
<li><strong>Faint with a slow pulse: lay them flat. Headache with high blood pressure in a spinal cord injury at T6 or above: sit them up.</strong></li>
<li><strong>A healthy stoma is pink to red, moist and shiny.</strong> Pale, dusky, purple, brown or black means call now.</li>
<li><strong>Barrier opening 1 to 2 mm bigger than the stoma.</strong> Empty the pouch at one-third full.</li>
<li><strong>Ileostomy:</strong> over 1200 mL in 24 hours, call. No output with cramps, call. Nothing goes into the stoma, and no laxatives.</li>
</ol>
'''

CASE = '''
<p class="case-intro">This case follows one client through 3 weeks in an Ontario hospital. Work through the stages in order, and answer each stage's question using only what is known at that point.</p>
<h3 class="stage">Stage 1 · Day 6, 0900, "diarrhea"</h3>
<p>Soledad Reyes, 79, broke her hip and had surgery 6 days ago. She takes hydromorphone every 4 hours, and docusate. The record shows no formed stool since she was admitted. This morning she has leaked small amounts of brown liquid stool three times. Her abdomen is full, and she does not want breakfast. She has had no antibiotics since the day of surgery. The night nurse charted "diarrhea x 3" and suggests asking for loperamide, a drug that slows the bowel. Her nurse is Rajiv Herrera, RPN.</p>
<div class="qslot" data-qids="q1"></div>
<h3 class="stage">Stage 2 · 1030, an order</h3>
<p>Rajiv has the client on contact precautions until infection is ruled out. With an order, he does a digital rectal examination, and finds a large mass of hard stool. The order set on the chart includes "sodium phosphate enema, 1, rectally, as needed". Ms. Reyes has stage 4 chronic kidney disease and takes a diuretic. Her mouth is dry.</p>
<div class="qslot" data-qids="q2"></div>
<h3 class="stage">Stage 3 · 1400, relieving the impaction</h3>
<p>The prescriber changes the order to a mineral oil enema, followed by removal of stool by hand. Her pulse before starting is 82. Rajiv removes some softened stool. Then Ms. Reyes goes pale and sweaty and says, "I'm going to faint." Her pulse is 46.</p>
<div class="qslot" data-qids="q3"></div>
<h3 class="stage">Stage 4 · Day 15, a new stoma</h3>
<p>Ms. Reyes felt better, but then told her daughter that her stools had been narrow for months, and that she had lost weight. Tests found a cancer low in the bowel. Yesterday she had surgery, with a loop ileostomy. At 0800 the stoma was red and moist. At 1200 Anneliese Roy, RN, sees through the clear pouch that it is dark purple. Ms. Reyes says that it does not hurt.</p>
<div class="qslot" data-qids="q4"></div>
<h3 class="stage">Stage 5 · Day 21, getting ready to go home</h3>
<p>The surgeon released a tight stitch, and the stoma has been red ever since. Now Ms. Reyes is dizzy when she stands. Her ileostomy output was 1700 mL in the last 24 hours. She is very thirsty, and has been drinking jug after jug of water and tea. Her daughter asks if a smaller pouch would "slow it down".</p>
<div class="qslot" data-qids="q5"></div>
'''

Q = [
 dict(id="q1", tag="Core", level="Analyzing", multi=False, skill=["10.1", "10.4"],
  stem="What should Rajiv do first?",
  opts=["Call the prescriber for loperamide, and offer fluids to replace the losses",
        "Assess her abdomen and stool record, and ask for a rectal check",
        "Record the stools as loose, and look for a pattern over the next 24 hours",
        "Offer a fibre supplement with breakfast and again with supper"],
  ans=["b"],
  rat="<strong>B is correct.</strong> Six days on an opioid without formed stool, and then small liquid leaks, suggest overflow around an impaction (Royal College of Nursing, 2026). He also starts contact precautions, because three loose stools in a day could be an infection (PIDAC, 2013). <strong>A</strong> is incorrect: loperamide would make an impaction worse, and it is unsafe until infection is ruled out. <strong>C</strong> is incorrect: waiting lets the impaction grow, and exposes others if this is an infection. <strong>D</strong> is incorrect: bulk-forming products are avoided when impaction is possible (Schuster et al., 2015)."),
 dict(id="q2", tag="Core", level="Evaluating", multi=False, skill=["10.3"],
  stem="What is the best action about the sodium phosphate enema?",
  opts=["Give it now, as one enema in 24 hours is the limit on the label",
        "Give half of the bottle, as a smaller dose is safer for her kidneys",
        "Give it after two glasses of water, to protect her kidneys",
        "Hold it, and ask for another product, as phosphate could build up"],
  ans=["d"],
  rat="<strong>D is correct.</strong> She has kidney disease and signs of dehydration, and she is older. Phosphate can build up to a fatal level. Eight of 11 older adults in one report had received a standard dose, and five of the 11 died (Ori et al., 2012). <strong>A</strong> is incorrect: the label also says not to use it in kidney disease or dehydration without asking a doctor (U.S. Food and Drug Administration, 2023). <strong>B</strong> is incorrect: a smaller dose is not what was ordered, and is still absorbed. <strong>C</strong> is incorrect: water by mouth does not remove the risk."),
 dict(id="q3", tag="Core", level="Applying", multi=False, skill=["10.4"],
  stem="What should Rajiv do right away?",
  opts=["Take his finger out, lay her flat, check her blood pressure and call for help",
        "Take his finger out, sit her up with her legs down, and loosen her clothing",
        "Keep his finger still until her pulse comes back up, and then finish quickly",
        "Take his finger out, and help her to the commode to pass the rest of the stool"],
  ans=["a"],
  rat="<strong>A is correct.</strong> Pale, sweaty, faint and a pulse that has dropped from 82 to 46 fit a vagal response, which rectal stimulation can cause (Ernstmeyer &amp; Christman, 2023). Remove the cause, lay her flat and get help. <strong>B</strong> is incorrect: this is the first step for autonomic dysreflexia, where the blood pressure is high. She has no spinal cord injury. Sitting up now could make her pass out. <strong>C</strong> is incorrect: the finger is the trigger. <strong>D</strong> is incorrect: standing a client who is about to faint will cause a fall."),
 dict(id="q4", tag="Core", level="Analyzing", multi=False, skill=["10.6"],
  stem="What is the best action?",
  opts=["Check the colour again at the end of the shift, and compare it with the last note",
        "Put a warm cloth over the pouch, and look at the colour again in 30 minutes",
        "Call the surgeon now, and stay to assess her and the stoma",
        "Chart the change, and ask the ostomy nurse to visit tomorrow"],
  ans=["c"],
  rat="<strong>C is correct.</strong> A dusky or purple stoma may be losing its blood supply, and needs a call right away (WA Country Health Service, 2025). Anneliese also takes vital signs, and checks that the barrier is not squeezing the stoma. <strong>A</strong> and <strong>D</strong> are incorrect: hours matter. A stoma has no feeling, so the lack of pain means nothing (Queensway Carleton Hospital, 2024). <strong>B</strong> is incorrect: warmth does not fix a lost blood supply, and it delays the call."),
 dict(id="q5", tag="Core", level="Applying", multi=True, skill=["10.5"],
  stem="Which actions are right? Select all that apply.",
  opts=["Encourage her to drink more water, as she is thirsty",
        "Take her blood pressure and pulse lying and standing, to see how dry she is",
        "Change to a smaller pouch, to slow the output",
        "Tell the surgical team about her output and dizziness today",
        "Ask about an oral rehydration solution, and limits on water and tea",
        "Ask whether her diuretic should be held, as it takes away more fluid"],
  ans=["b", "d", "e", "f"],
  rat="<strong>B, D, E and F are correct.</strong> Output of 1700 mL is over every limit in this chapter, and she is dizzy. Dehydration is the leading cause of readmission after an ileostomy (Vogel et al., 2022). <strong>B</strong> shows how dry she is. <strong>D:</strong> over 1200 mL a day is reported (NSWOCC, 2022b). <strong>E:</strong> a rehydration solution replaces salt as well as water (Nightingale, 2022). <strong>F:</strong> a diuretic takes away more fluid, and her kidneys are already weak. <strong>A</strong> is incorrect: large amounts of water raise the output. <strong>C</strong> is incorrect: a pouch collects stool and does not control it. A smaller one will leak."),
 dict(id="n1", tag="RN", level="Analyzing", multi=False, skill=["10.1", "10.5"],
  stem="An RN receives report on four clients. Which client should the RN assess first?",
  opts=["Day 4 after a hip repair, on hydromorphone, no stool for 3 days, passing gas, soft abdomen",
        "Day 9 after an ileostomy, no output for 5 hours, with cramps and one episode of vomiting",
        "Day 6 after an ileostomy, 1000 mL of output in 24 hours, with blood pressure as usual",
        "Day 12 after a colostomy, no stool since yesterday, passing gas, eating a light diet"],
  ans=["b"],
  rat="<strong>B is correct.</strong> An ileostomy that stops for 4 hours or more with cramps or vomiting may be blocked, and needs urgent review (WA Country Health Service, 2025). <strong>A</strong> is incorrect: this is probably constipation from the opioid. It needs a better bowel plan today, but there are no signs of obstruction. <strong>C</strong> is incorrect: this amount is expected early after surgery. Keep measuring. <strong>D</strong> is incorrect: a colostomy may not pass stool every day, and gas shows that the bowel is working."),
 dict(id="p1", tag="Core", level="Applying", multi=False, skill=["10.2"],
  stem="A nurse is inserting a bisacodyl suppository and feels soft stool in the rectum. Where should the suppository go?",
  opts=["Just inside the anus, close to the sphincter", "Deep into the centre of the soft stool",
        "Past the sphincter, against the rectal wall", "As far as the finger will reach, past any resistance"],
  ans=["c"],
  rat="<strong>C is correct.</strong> Bisacodyl works by touching the bowel wall, about 7 to 10 cm in for an adult (Alberta Health Services, 2022, 2023). <strong>A</strong> is incorrect: it will be pushed out. <strong>B</strong> is incorrect: inside stool it cannot reach the wall. <strong>D</strong> is incorrect: pushing past resistance can tear the bowel."),
 dict(id="n2", tag="Core", level="Applying", multi=True, skill=["10.2"],
  stem="A nurse is about to give a rectal suppository. Which findings mean that the nurse should stop and talk with the prescriber first? Select all that apply.",
  opts=["No stool for 3 days, and a soft abdomen",
        "Platelets far below normal this morning, after chemotherapy",
        "Small hemorrhoids that do not hurt or bleed",
        "Surgery on the rectum 2 weeks ago",
        "A client who asks to insert it without help"],
  ans=["b", "d"],
  rat="<strong>B and D are correct.</strong> With low platelets, even a small tear can bleed, so suppositories are avoided (BC Cancer, 2018). After recent rectal surgery, a finger or a suppository could injure the healing tissue (Royal College of Nursing, 2026). <strong>A</strong> is incorrect: this is why the suppository was ordered. <strong>C</strong> is incorrect: go gently and use enough lubricant. Painful, swollen hemorrhoids would be different. <strong>E</strong> is incorrect: many clients prefer this. Teach them how, and stay near."),
 dict(id="p4", tag="Core", level="Analyzing", multi=True, skill=["10.3"],
  stem="For which clients should the nurse <strong>not</strong> give the ordered enema, and call the prescriber? Select all that apply.",
  opts=["A client on chemotherapy whose white cells are very low",
        "A client with no stool for 4 days, a soft abdomen and normal blood work",
        "A client with vomiting, a hard, swollen abdomen and no gas",
        "A client with new, severe pain in the lower right abdomen and no diagnosis",
        "A client whose phosphate enema from 6 hours ago did not work, with a second one ordered"],
  ans=["a", "c", "d", "e"],
  rat="<strong>A, C, D and E are correct.</strong> <strong>A:</strong> enemas are avoided with very low white cells (BC Cancer, 2018). <strong>C</strong> suggests a bowel obstruction, and the bowel could tear. <strong>D:</strong> laxatives and enemas are not used for pain that has no known cause (U.S. Food and Drug Administration, 2023). <strong>E:</strong> more than one phosphate enema in 24 hours can be harmful, even if the first did not work. The first one may still be inside. <strong>B</strong> is incorrect: this is the usual reason for an enema, after simpler measures."),
 dict(id="n3", type="order", tag="Core", level="Applying", skill=["10.3"],
  stem="A nurse gives a ready-to-use enema to an adult. Put these steps in order, from first to last.",
  opts=["Insert the tip gently toward the navel, as the client breathes out",
        "Help the client to the toilet, and look at what comes out",
        "Do the rectal safety screen, and ask for consent",
        "Squeeze the bottle slowly, and then take the tip out slowly",
        "Help the client onto the left side, with the hips and knees bent",
        "Ask the client to hold the fluid for as long as the label says"],
  ans=["c", "e", "a", "d", "f", "b"],
  rat="<strong>C, E, A, D, F, B.</strong> The safety screen comes first, because the answer may be not to give the enema at all. The left side lets the fluid follow the curve of the bowel, and no tip is ever inserted while a client sits or stands (Alberta Health Services, 2023). Slow squeezing limits cramps. The client then holds the fluid so that it can work. Help with the walk to the toilet prevents a fall, and looking at the result tells you whether the fluid came out."),
 dict(id="n4", type="matrix", tag="Core", level="Analyzing", skill=["10.4"],
  stem="During a rectal check, a client suddenly feels unwell. For each finding, choose the problem that it fits best.",
  rows=["Pulse falls from 80 to 44, and the client looks pale",
        "Pounding headache in a client with a T3 spinal cord injury",
        "Blood pressure 84/50. It was 122/74 before the check",
        "Flushed, sweating face, and blood pressure 168/94 in a client whose usual is 100/60",
        "The client needs to lie flat"],
  cols=["Vagal response", "Autonomic dysreflexia"], ans=[0, 1, 0, 1, 0],
  rat="<strong>Vagal response (1, 3 and 5):</strong> the pulse and the blood pressure fall, so the client is pale and faint. Lying flat brings blood back to the brain. <strong>Autonomic dysreflexia (2 and 4):</strong> a spinal cord injury at T6 or above, a pounding headache, flushing, and a systolic pressure more than 20 mmHg above usual. This client sits up with the legs down (Krassioukov et al., 2021). In both, take the finger out and call for help. The blood pressure tells you which way to move the bed."),
 dict(id="p2", tag="Core", level="Applying", multi=False, skill=["10.4"],
  stem="During bowel care, a client with a T4 spinal cord injury says, \"My head is pounding.\" His face is flushed and sweaty. What should the nurse do first?",
  opts=["Stop, and sit him up with his legs down", "Stop, lay him flat, and raise his legs on two pillows",
        "Finish the bowel care quickly, and then sit him up", "Phone the physician for an order before you change his position"],
  ans=["a"],
  rat="<strong>A is correct.</strong> This is autonomic dysreflexia until proven otherwise. Remove the trigger, sit him up, loosen clothing, call for help, and check the blood pressure every 1 to 2 minutes (KITE Research Institute, 2021; Krassioukov et al., 2021). <strong>B</strong> is incorrect: lying flat lets the pressure in the head rise. <strong>C</strong> is incorrect: more stimulation can push the pressure higher. The rectum is dealt with after the pressure is controlled. <strong>D</strong> is incorrect: sitting him up needs no order, and the pressure can climb while you wait. Call for help as you do it."),
 dict(id="p5", tag="RN", level="Evaluating", multi=False, skill=["10.4"],
  stem="A client with an old T8 spinal cord injury is admitted with pneumonia. Every second morning at home, his caregiver removes stool by hand. The unit says, \"We don't do that here. He can have a laxative.\" He has now missed two sessions. What should the RN do?",
  opts=["Chart that he was offered a laxative, and review the plan when the pneumonia is treated",
        "Ask his caregiver to come in every second morning, and chart the result each time",
        "Ask for polyethylene glycol, and give it until stool passes without help",
        "Ask the charge nurse today for a nurse who is competent to do his routine"],
  ans=["d"],
  rat="<strong>D is correct.</strong> For this client, removal of stool is routine, necessary care. Missing it risks impaction, incontinence and autonomic dysreflexia, which is sometimes seen with injuries a little below T6 (Alberta Health Services, 2022). A nurse who is not competent must find one who is (Royal College of Nursing, 2026). <strong>A</strong> is incorrect: the care is needed now, whatever the reason for the admission. <strong>B</strong> is incorrect: family may help if they and the client wish, but the hospital is responsible for his care. <strong>C</strong> is incorrect: he cannot empty his bowel on his own, so this would cause incontinence and skin damage."),
 dict(id="n5", type="calc", tag="Core", level="Applying", skill=["10.5"],
  stem="A client had a loop ileostomy 4 days ago. In the last 24 hours, the pouch was emptied of 310 mL, 280 mL, 345 mL, 260 mL and 225 mL. What was the total output, in mL?",
  ans=["1420"], unit="mL", tol=0,
  rat="<strong>1420 mL.</strong> 310 + 280 + 345 + 260 + 225 = 1420 mL. No single emptying looks alarming, but the total is over 1200 mL in 24 hours. Assess for dehydration and call the surgeon or NSWOC (NSWOCC, 2022b). It is also close to the 1500 mL that other agencies use for high output."),
 dict(id="n6", type="bowtie", tag="RN", level="Analyzing", skill=["10.5"],
  data="<p><strong>Day 8 after an ileostomy, 0900.</strong> Output 1900 mL in 24 hours (1100 mL the day before). Drinks about 3 L of water and tea a day. Urine 400 mL in 24 hours, dark. Blood pressure 116/70 lying and 88/54 standing. Pulse 112. Temperature 36.8 °C. Abdomen soft, no pain. Stoma red and moist. Takes ramipril and hydrochlorothiazide at 1000.</p>",
  stem="Complete the diagram: the most likely problem, the two actions to take first, and the two findings to follow most closely.",
  groups=[dict(label="Actions to take first", opts=["Encourage another litre of water before noon", "Call the surgical team now with the trend", "Give a fibre supplement to thicken the output", "Hold the 1000 medications until you have spoken with the prescriber", "Change to a barrier with a larger opening"], ans=["b", "d"]),
          dict(label="Most likely problem", opts=["Food blockage", "Loss of blood supply to the stoma", "Salt and water loss from high output", "Normal output for this stage"], ans=["c"]),
          dict(label="What to follow most closely", opts=["Lying and standing blood pressure", "Bowel sounds every hour", "Size of the stoma", "24-hour output and urine", "Colour of the stool"], ans=["a", "d"])],
  rat="<strong>Salt and water loss from a high-output ileostomy.</strong> Output has jumped to 1900 mL, the pressure falls on standing, the pulse is fast and there is little urine. A red stoma and a soft abdomen without pain make lost blood supply or a blockage unlikely. <strong>First actions:</strong> call with the trend, because the client may need IV fluid, blood work and a rehydration solution. Ask about the ramipril and the hydrochlorothiazide before you give them: both can lower the pressure further and strain the kidneys. More water and tea pull salt into the bowel and raise the output (Nightingale, 2022). <strong>Follow</strong> the lying and standing pressure, and the 24-hour output and urine. They show whether the plan is working."),
 dict(id="p3", tag="Core", level="Understanding", multi=False, skill=["10.6"],
  stem="A client's skin is raw and wet in a ring around the ileostomy. The stoma is 30 mm across, and the opening in the barrier is 40 mm. What is the best plan?",
  opts=["Put zinc cream on the raw ring, and keep the 40 mm opening", "Measure the stoma again, and cut the opening to 31 or 32 mm",
        "Measure again, and cut the opening to 28 mm for a tight grip", "Leave the pouch off for a day, and let the skin dry in the air"],
  ans=["b"],
  rat="<strong>B is correct.</strong> Only 1 to 2 mm of skin should show (NSWOCC, 2022b). At 40 mm, a wide ring of skin is sitting in stool. <strong>A</strong> is incorrect: cream stops the barrier from sticking, and the cause is still there. <strong>C</strong> is incorrect: an opening smaller than the stoma can cut or squeeze it. <strong>D</strong> is incorrect: output never stops, so the skin would be burned more."),
 dict(id="n7", type="cloze", tag="Core", level="Applying", skill=["10.6", "10.5"],
  stem="A nurse teaches a client with a new ileostomy to change the pouching system at home. Choose the best word or phrase for each blank.",
  text="Wash the skin with [[1]], and pat it dry. Empty the pouch when it is [[2]]. If the skin itches or burns under the barrier, [[3]].",
  drops=[["baby wipes", "warm water", "an alcohol swab"],
         ["one-third full", "three-quarters full", "completely full"],
         ["tape the edges down", "wait for the set change day", "change the system now"]],
  ans=[1, 0, 2],
  rat="<strong>Warm water, one-third full, change it now.</strong> Baby wipes leave a film that stops the barrier from sticking, and alcohol irritates the skin. A heavy pouch pulls the barrier off (NSWOCC, 2022b). Itching or burning often means that stool is already under the barrier. Tape or waiting keeps it against the skin."),
 dict(id="w1", tag="Core", level="Applying", multi=False, skill=["10.2"],
  stem="A nurse placed a bisacodyl suppository against the rectal wall 20 minutes ago. The client has mild cramps and has not passed stool. The abdomen is soft. What should the nurse do?",
  opts=["Leave the call bell in reach, and check on the client again in 20 minutes",
        "Give a second suppository, and place it higher than the first",
        "Ask the prescriber for an order for a cleansing enema",
        "Remove the stool by hand with a gloved, lubricated finger"],
  ans=["a"],
  rat="<strong>A is correct.</strong> Bisacodyl takes 15 to 60 minutes to act, and mild cramps are expected (Alberta Health Services, 2022). At 20 minutes, the drug needs time, and the client needs a quick way to get help to the toilet. <strong>B</strong> is incorrect: a second dose is not ordered, and the first may still work. <strong>C</strong> is incorrect: an enema may be the next step, but it is too early to say that this one failed. <strong>D</strong> is incorrect: removing stool by hand can injure the bowel, and nothing shows that it is needed."),
]
PRACTICE_QIDS = ["n1", "p1", "n2", "p4", "n3", "n4", "p2", "p5", "n5", "n6", "p3", "n7", "w1"]

TERMS = list({
 "Anal verge": "The outer edge of the anus. Putting an instrument, hand or finger beyond it is a controlled act in Ontario.",
 "Autonomic dysreflexia": "A sudden, dangerous rise in blood pressure in a person with a spinal cord injury, usually at T6 or above, set off by something irritating below the injury.",
 "Bristol Stool Form Scale": "A chart that sorts stool into seven types, from hard lumps (type 1) to liquid (type 7).",
 "Colostomy": "A surgical opening from the large bowel to the skin of the abdomen.",
 "Digital removal of feces (DRF)": "Removing stool from the rectum with a gloved, lubricated finger. Also called manual disimpaction.",
 "Enema": "Fluid put into the rectum and lower colon to empty the bowel, soften stool or give a drug.",
 "Fecal impaction": "A large mass of hard stool that the client cannot pass.",
 "High-output stoma": "A stoma that loses so much fluid that the client may become dehydrated, often defined as more than 1200 to 1500 mL in 24 hours.",
 "Ileostomy": "A surgical opening from the small bowel to the skin of the abdomen.",
 "Neurogenic bowel dysfunction": "Loss of normal bowel control because of damage to the brain, spinal cord or nerves.",
 "NSWOC": "A nurse specialized in wound, ostomy and continence. Formerly called an enterostomal therapy (ET) nurse.",
 "Osmotic laxative": "A laxative that holds water in the stool, such as polyethylene glycol 3350.",
 "Overflow": "Liquid stool that leaks around an impaction and can be mistaken for diarrhea.",
 "Parastomal hernia": "Bowel that pushes through the muscle beside a stoma and makes a bulge.",
 "Peristomal skin": "The skin around a stoma.",
 "Skin barrier": "The sticky part of a pouching system that protects the skin. Also called a wafer or flange.",
 "Stimulant laxative": "A laxative that makes the bowel muscle contract, such as senna or bisacodyl.",
 "Stoma": "The part of the bowel that can be seen on the skin after ostomy surgery.",
 "Urostomy": "A surgical opening that lets urine leave the body through the skin of the abdomen.",
 "Vagal response": "A sudden slowing of the heart and a fall in blood pressure, for example when the rectum is stretched.",
}.items())

def doi(d): return link("https://doi.org/" + d)
REFS = [
 'Abd-el-Maeboud, K. H., el-Naggar, T., el-Hawi, E. M. M., Mahmoud, S. A. R., &amp; Abd-el-Hay, S. (1991). Rectal suppository: Commonsense and mode of insertion. <em>The Lancet, 338</em>(8770), 798–800. ' + doi("10.1016/0140-6736(91)90676-g"),
 'Alberta Health Services. (2022). <em>Guidelines: Bowel management for patients with neurogenic bowel dysfunction</em>. ' + link("https://albertahealthservices.ca/assets/about/scn/ahs-scn-nrv-spinal-cord-injury-neurogenic-bowel-dysfunction-management.pdf"),
 'Alberta Health Services. (2023). <em>Medication assistance activity sheet: Rectal medication</em>. ' + link("https://www.albertahealthservices.ca/assets/info/seniors/if-sen-med-assist-activity-sheet-rectal.pdf"),
 'BC Cancer. (2018). <em>Symptom management guidelines: Constipation</em>. ' + link("http://www.bccancer.bc.ca/nursing-site/Documents/3.%20Constipation.pdf"),
 'Bradshaw, A., &amp; Price, L. (2007). Rectal suppository insertion: The reliability of the evidence as a basis for nursing practice. <em>Journal of Clinical Nursing, 16</em>(1), 98–103. ' + doi("10.1111/j.1365-2702.2005.01519.x"),
 'Brady, R. R. W., Sheard, D., Howard, K., Vestergaard, M., Boisen, E. B., Mather, R., Ainsworth, R., Hansen, H. D., &amp; Ajslev, T. A. (2025). The prevalence of leakage, peristomal skin complications and impact on quality of life in the first year following stoma surgery. <em>Nursing Reports, 15</em>(3), Article 107. ' + doi("10.3390/nursrep15030107"),
 'Choosing Wisely Canada. (2024). <em>Palliative care</em>. ' + link("https://choosingwiselycanada.org/recommendation/palliative-care/"),
 ref("rn"), ref("scope"), ref("rpn"),
 ref("consent"), ref("documentation"), ref("medication"),
 'Dhoonmoon, L., Nair, H. K. R., Abbas, Z., Andrews, E., McConnie, S., Pearson, J., Waheed, M., &amp; Wijeyaratne, M. (2023). <em>Wound care and skin tone: Signs, symptoms and terminology for all skin tones</em>. Wounds International. ' + link("https://woundsinternational.com/wp-content/uploads/2023/05/MULTI23_CD_SkinTones_WINT-web.pdf"),
 ref("bccampus"),
 'Ernstmeyer, K., &amp; Christman, E. (Eds.). (2023). Checklist for rectal medication administration. In <em>Nursing skills</em> (2nd ed.). WisTech Open. ' + link("https://wtcs.pressbooks.pub/nursingskills/chapter/15-5-checklist-for-rectal-medication-administration/"),
 'General, O. Reg. 246/22. (2022). Under <em>Fixing Long-Term Care Act, 2021</em>, S.O. 2021, c. 39, Sched. 1. ' + link("https://www.ontario.ca/laws/regulation/220246"),
 ref("reg275"),
 'HealthLink BC. (2022). <em>Bowel disease: Caring for your ostomy</em>. ' + link("https://www.healthlinkbc.ca/healthwise/bowel-disease-caring-your-ostomy"),
 'KITE Research Institute. (2021). <em>Can-SCIP guideline</em> [Canadian spinal cord injury practice guideline]. University Health Network. Retrieved December 19, 2026, from ' + link("https://kite-uhn.com/can-scip/en"),
 'Krassioukov, A., Linsenmeyer, T. A., Beck, L. A., Elliott, S., Gorman, P., Kirshblum, S., Vogel, L., Wecht, J., &amp; Clay, S. (2021). Evaluation and management of autonomic dysreflexia and other autonomic dysfunctions: Preventing the highs and lows. <em>Topics in Spinal Cord Injury Rehabilitation, 27</em>(2), 225–290. ' + doi("10.46292/sci2702-225"),
 'Lewis, S. J., &amp; Heaton, K. W. (1997). Stool form scale as a useful guide to intestinal transit time. <em>Scandinavian Journal of Gastroenterology, 32</em>(9), 920–924. ' + doi("10.3109/00365529709011203"),
 'Martelli, M. E. (n.d.). Enema administration. In <em>Gale encyclopedia of nursing and allied health</em>. Encyclopedia.com. Retrieved December 19, 2026, from ' + link("https://www.encyclopedia.com/medicine/encyclopedias-almanacs-transcripts-and-maps/enema-administration-0"),
 'Miller, D., Pearsall, E., Johnston, D., Frecea, M., &amp; McKenzie, M. (2017). Executive summary: Enhanced recovery after surgery: Best practice guideline for care of patients with a fecal diversion. <em>Journal of Wound, Ostomy and Continence Nursing, 44</em>(1), 74–77. ' + doi("10.1097/WON.0000000000000297"),
 'Modi, R. M., Hinton, A., Pinkhas, D., Groce, R., Meyer, M. M., Balasubramanian, G., Levine, E., &amp; Stanich, P. P. (2019). Implementation of a defecation posture modification device: Impact on bowel movement patterns in healthy subjects. <em>Journal of Clinical Gastroenterology, 53</em>(3), 216–219. ' + doi("10.1097/MCG.0000000000001143"),
 'Nightingale, J. M. D. (2022). How to manage a high-output stoma. <em>Frontline Gastroenterology, 13</em>(2), 140–151. ' + doi("10.1136/flgastro-2018-101108"),
 'Niv, G., Grinberg, T., Dickman, R., Wasserberg, N., &amp; Niv, Y. (2013). Perforation and mortality after cleansing enema for acute constipation are not rare but are preventable. <em>International Journal of General Medicine, 6</em>, 323–328. ' + doi("10.2147/IJGM.S44417"),
 'Nova Scotia Health. (2023). <em>Changing a one-piece colostomy or ileostomy pouch</em> (WI85-2230). ' + link("https://www.nshealth.ca/sites/default/files/documents/pamphlets/2230.pdf"),
 'Nurses Specialized in Wound, Ostomy and Continence Canada. (2022a). <em>A guide to living with a colostomy</em> (2nd ed.). ' + link("https://www.nswoc.ca/_files/ugd/9d080f_58583a56551e41338be7de2c0777b76f.pdf"),
 'Nurses Specialized in Wound, Ostomy and Continence Canada. (2022b). <em>A guide to living with an ileostomy</em> (2nd ed.). ' + link("https://www.nswoc.ca/_files/ugd/9d080f_cf19532eba504fd79c71485cd36099f4.pdf"),
 'Ontario Ministry of Health. (2026). <em>Grants: Policy and administration manual</em>. Assistive Devices Program. ' + link("https://www.ontario.ca/files/2026-09/moh-adp-policy-and-administration-manual-grants-en-2026-09-03.pdf"),
 'Ori, Y., Rozen-Zvi, B., Chagnac, A., Herman, M., Zingerman, B., Atar, E., Gafter, U., &amp; Korzets, A. (2012). Fatalities and severe metabolic disorders associated with the use of sodium phosphate enemas: A single center\'s experience. <em>Archives of Internal Medicine, 172</em>(3), 263–265. ' + doi("10.1001/archinternmed.2011.694"),
 'Ostomy Canada Society. (n.d.). <em>Bowel obstructions</em>. Retrieved December 23, 2026, from ' + link("https://www.ostomycanada.ca/ostomy-care-basics/potential-problems/bowel-obstructions/"),
 'Provincial Infectious Diseases Advisory Committee. (2013). <em>Annex C: Testing, surveillance and management of</em> Clostridium difficile <em>in all health care settings</em>. Public Health Ontario. ' + link("https://www.publichealthontario.ca/-/media/documents/C/2013/cdiff-testing-surveillance-management.pdf"),
 'Queensway Carleton Hospital. (2024). <em>Ostomy: Patient information booklet</em>. ' + link("https://qch.on.ca/uploads/SurgicalServices/2024/0907_Ostomy%20Information%20Booklet%20Sept%202020_revision%20Oct%202024.docx"),
 'Royal College of Nursing. (2026). <em>Bowel care: Management of lower bowel dysfunction, including digital rectal examination and digital removal of faeces</em>. ' + link("https://www.rcn.org.uk/-/media/Royal-College-Of-Nursing/Documents/Publications/2026/March/011-049.pdf"),
 'Schuster, B. G., Kosar, L., &amp; Kamrul, R. (2015). Constipation in older adults: Stepwise approach to keep things moving. <em>Canadian Family Physician, 61</em>(2), 152–158. ' + link("https://pmc.ncbi.nlm.nih.gov/articles/PMC4325863/"),
 'Trillium Health Partners. (2014). <em>Discharge from hospital following ileostomy surgery: An informational booklet for you and your family</em>. ' + link("https://www.thp.ca/patientsupport/caregiver-resources/Practical-Skills/Documents/Discharge%20from%20Hospital%20Following%20Ileostomy%20Surgery.pdf"),
 'Tzeng, H.-M. (2010). Understanding the prevalence of inpatient falls associated with toileting in adult acute care settings. <em>Journal of Nursing Care Quality, 25</em>(1), 22–30. ' + doi("10.1097/NCQ.0b013e3181afa321"),
 'U.S. Food and Drug Administration. (2018). <em>Tenga precaución al usar ciertos laxantes</em> [Use caution with certain laxatives]. ' + link("https://www.fda.gov/consumers/articulos-para-el-consumidor-en-espanol/tenga-precaucion-al-usar-ciertos-laxantes"),
 'U.S. Food and Drug Administration. (2023). <em>Over-the-counter monograph M007: Laxative drug products for over-the-counter human use</em> (Final Administrative Order OTC000032). ' + link("https://www.accessdata.fda.gov/drugsatfda_docs/omuf/Order/Final%20Administrative%20Order%20OTC000032_M007-Laxative%20Drug%20Products%20for%20OTC%20Human%20Use.pdf"),
 'Victoria Department of Health. (2026). <em>Falls</em> [Older people in hospital]. State Government of Victoria. ' + link("https://www.health.vic.gov.au/older-people-in-hospital/falls-mobility-and-self-care/falls"),
 'Vogel, I., Shinkwin, M., van der Storm, S. L., Torkington, J., Cornish, J. A., Tanis, P. J., Hompes, R., &amp; Bemelman, W. A. (2022). Overall readmissions and readmissions related to dehydration after creation of an ileostomy: A systematic review and meta-analysis. <em>Techniques in Coloproctology, 26</em>(5), 333–349. ' + doi("10.1007/s10151-022-02580-6"),
 'WA Country Health Service. (2025). <em>Stoma management guideline</em> (Version 4.00). ' + link("https://wacountry.health.wa.gov.au/~/media/WACHS/Documents/About-us/Policies/Stoma-Management-Guideline.pdf"),
 'Hamilton Health Sciences. (2018). <em>Working with you to reduce the risk of falls while in the hospital</em> (PD 5371). ' + link("https://www.hamiltonhealthsciences.ca/wp-content/uploads/2019/08/FallsTipsReducingRiskPORTRAIT-trh.pdf"),
]

ABOUT = about(10, "Bowel elimination and ostomy care", 7)
