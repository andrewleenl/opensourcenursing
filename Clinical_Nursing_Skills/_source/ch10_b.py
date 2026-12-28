from lib import steps, box, table, doc, sbar, skill_open
from common import INITIATE

STD = "Standard nursing practice"
RCN = "Royal College of Nursing (2026)"
HCA = "Alberta Health Services (2023)"
ORN = "Ernstmeyer &amp; Christman (2023)"
SK = "Schuster et al. (2015)"
VIC = "Victoria Department of Health (2026)"

ROUTINE = skill_open('''<p>A good bowel routine uses what the body already does. Eating starts a wave of movement in the colon, so the best time to try is <strong>15 to 30 minutes after a meal</strong> (Royal College of Nursing, 2026). Privacy, time, a good position, fluids, food and movement do the rest. Most constipation in hospitals and long-term care homes can be prevented, and prevention is mostly nursing work.</p>
<p>The Canadian Association of Gastroenterology describes constipation as fewer than 3 stools a week, with stool that is mostly hard or lumpy, or difficult to pass (Schuster et al., 2015). Ask what is usual for <em>this</em> client. Three times a day and three times a week can both be normal.</p>''',
 "bowel routines", '''<p>Helping with a bowel routine is not a controlled act and needs no order. RNs, RPNs, students and unregulated care providers can all do it. The nurse assesses, plans and judges whether the plan is working. Laxatives are medications: follow the order, the bowel protocol or your agency's policy.</p>
<p>In Ontario long-term care homes the law requires a bowel program. Each resident who is incontinent must have an assessment and their own plan, and must get help to the toilet. A continence product may not be used in place of that help (O. Reg. 246/22, s. 56).</p>''',
 ["Toilet, commode or bedpan (Sections 9.1 and 9.2)", "Low, stable footstool, or a raised toilet seat if there are hip precautions", "Call bell, toilet paper, and what the client needs for hand hygiene", "Gloves", "pH-balanced cleanser, soft cloths and barrier cream if skin is at risk", "Bowel record and stool form scale used by your agency"]) + '''
{{tab:causes}}
<h2 id="{ID}-assess">Assess the stool and the pattern</h2>
<p>Do not chart "BM x 1" alone. Record the time, amount, form and colour. Most agencies use the Bristol Stool Form Scale, which sorts stool into seven types, from hard lumps (type 1) to fully liquid (type 7). Form is a useful clue, because it tracks how long stool has spent in the gut (Lewis &amp; Heaton, 1997).</p>
''' + table("Table 10.4 What stool form tells you", ["What you see", "Bristol type", "What it may mean", "What to do"], [
  ("Separate hard lumps, or a hard, lumpy log", "1 and 2", "Slow transit: constipation", "Check fluids, food, movement and medications. Follow the bowel plan."),
  ("A smooth or lightly cracked log that passes easily", "3 and 4", "The usual goal", "Keep doing what works."),
  ("Soft pieces, mushy stool or water", "5, 6 and 7", "Tends toward diarrhea. Also think of <strong>overflow</strong> leaking around an impaction.", "Count the stools. Check when the last formed stool was. Think about infection, and see below."),
  ("Black and tarry, red, or pale grey", "Any", "Possible bleeding, or a bile problem. Iron and some foods also change the colour.", "Report before you flush. Save it for another nurse to see."),
 ], "Type groups: Schuster et al. (2015). Descriptions are in our own words. Use your agency's approved copy of the scale when you chart.") + box("safety", "New diarrhea: two traps", '''<ul>
<li><strong>Is it an infection?</strong> Three or more loose stools in 24 hours, above all after antibiotics, may be <em>Clostridioides difficile</em> (<em>C. difficile</em>). Start contact precautions now and do not wait for the result. Use a commode for that client only, and clean it with a sporicide (Provincial Infectious Diseases Advisory Committee [PIDAC], 2013). Wash your hands with soap and water if a staff sink is right there. If not, use hand rub. See Sections 2.2 and 2.7, and Section 11.6 for the specimen.</li>
<li><strong>Is it overflow?</strong> Small amounts of liquid stool in a client who has not had a formed stool for days may be leaking past an impaction (Royal College of Nursing, 2026). Medication to stop diarrhea would make this worse. See Section 10.4.</li></ul>''') + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 10.5 Supporting a bowel routine (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Ask, in private: \"When did you last have a bowel movement? What was it like? What is normal for you? What helps at home?\"", "The client's own normal is your baseline.", RCN),
  (True, "<strong>Look for warning signs before you treat it as constipation:</strong> vomiting, a hard or swollen abdomen, severe pain, no gas, blood, weight loss, or a new, lasting change in bowel habit at any age.", "These can mean obstruction, bleeding or cancer. A laxative could cause harm and lose time.", RCN + "; " + SK),
  (False, "<strong>Read the medication list.</strong> Opioids, iron, anticholinergic drugs and some antidepressants constipate. Anyone on a regular opioid needs a bowel plan from the first day. Ask the prescriber if there is none.", "The bowel does not get used to opioids, so this constipation does not go away by itself.", "BC Cancer (2018)"),
  (False, "Plan the time: 15 to 30 minutes after a meal, most often breakfast. Offer a warm drink.", "Food and a warm drink start movement in the colon.", RCN + "; " + SK),
  (True, "<strong>Answer the call bell at once when someone needs the toilet.</strong> Assess transfers first, and lock the brakes (Sections 3.6 to 3.8).", "The urge fades if it is ignored. In one hospital 45% of falls were linked to toileting, most often on the way there.", "O. Reg. 246/22, s. 56(2); Hamilton Health Sciences (2018); Tzeng (2010); " + VIC),
  (True, "<strong>Check for hip precautions before the client sits down.</strong> If there are any, the knees must stay lower than the hips: use a raised toilet seat and no footstool. If you are not sure, ask first.", "After some hip surgery, bending the hip past 90° can push the joint out of its socket. Not every surgeon orders precautions (Section 3.2).", "Alberta Health Services (2020); London Health Sciences Centre (n.d.); Crompton et al. (2020)"),
  (False, "If there are no hip precautions, help the client to sit with feet flat on a low footstool, knees higher than the hips, leaning forward with a straight back and elbows on the thighs.", "This opens the angle between the rectum and the anal canal. Healthy volunteers who used a footstool strained less and felt emptier.", RCN + "; Modi et al. (2019)"),
  (True, "<strong>Do not leave a client alone if they may fall, faint or try to stand up.</strong> Stay within reach, look away, and keep talking to a minimum. Otherwise leave the call bell in their hand and close the door.", "Straining can drop the blood pressure. Privacy matters, but not more than a broken hip.", VIC),
  (False, "Give enough time, but not endless time. If nothing has come after about 10 minutes, help them up, and try again after the next meal.", "Long sitting presses on the skin and swells the veins around the anus.", STD),
  (False, "Put on gloves. Help to clean from front to back. Pat dry. If there is incontinence, use a pH-balanced cleanser and a barrier product (Sections 4.2 and 4.10).", "Stool breaks down skin quickly. Alkaline soap and rough cloths add to the damage.", RCN),
  (False, "Look at the stool before you flush or discard it. <strong>Take off your gloves and clean your hands.</strong> Then help the client to clean their own hands, and help them up.", "You cannot assess what you have flushed. Gloves that have wiped stool should not touch the client's hands, clothes or walker.", STD),
  (False, "<strong>Review the record every day.</strong> If there has been no stool for 2 to 3 days, or by the limit in your bowel protocol, act: assess the abdomen (Section 6.5), then take the next step in the plan.", "Waiting until day 6 turns a drink and a laxative into an impaction.", "BC Cancer (2018); agency policy"),
  (False, "Complete your after-care routine (Section 1.1). Chart, and teach what worked.", "The next shift can repeat what helped.", "CNO ({y:documentation})"),
 ]) + '''<p class="small">Source note: No Ontario or Canadian source was found in December 2026 for staying within reach of a client on the toilet who may fall (step 9). Guidance from the state of Victoria, Australia, is cited instead.</p>
{{tab:footstool}}
<h2 id="{ID}-food">Fluids, fibre, movement and laxatives</h2>
<ul>
<li><strong>Fluid:</strong> about 1.5 to 2 L a day suits most adults (Royal College of Nursing, 2026). Check for fluid limits first, as in heart or kidney failure.</li>
<li><strong>Fibre</strong> (see <a href="#fig-fibre_foods">{{ref:fibre_foods}}</a> for some foods): build up slowly, by about 5 g a week, toward 20 to 30 g a day (Schuster et al., 2015). <strong>Fibre without fluid can cause an impaction.</strong> Do not push fibre or bulk laxatives in clients who drink little, stay in bed, have trouble swallowing, take opioids, or may be impacted or obstructed.</li>
<li><strong>Movement:</strong> a walk, or sitting up in a chair, is worth trying for general health. The evidence that it treats constipation is weak (Schuster et al., 2015).</li>
<li><strong>Laxatives for constipation from opioids:</strong> an osmotic laxative (one that holds water in the stool, such as polyethylene glycol 3350) together with a stimulant (such as senna) is the usual advice. Bulk-forming laxatives are avoided (Royal College of Nursing, 2026). Docusate alone is not recommended (Choosing Wisely Canada, 2024). If you see it as the only laxative for a client on opioids, ask for a review.</li>
<li><strong>How soon a laxative by mouth works:</strong> senna or bisacodyl, 6 to 12 hours. Lactulose, 24 to 48 hours. Polyethylene glycol 3350, 48 to 96 hours. A bulk-forming laxative such as psyllium, 12 to 72 hours (Schuster et al., 2015). Tell the client what to expect. No stool the day after a first dose of polyethylene glycol does not mean that it has failed. For a client who needs relief sooner, ask the prescriber what else can be used. New pain, vomiting or a swollen abdomen is never a reason to wait for a laxative to work.</li>
<li><strong>Thickened fluids:</strong> polyethylene glycol 3350 can turn a starch-thickened drink thin and unsafe. Ask the pharmacist first (Section 8.2).</li></ul>
{{fig:fibre_foods}}
''' + box("life", "bowel routines at every age", '''<ul>
<li><strong>Infants:</strong> grunting and a red face with <em>soft</em> stool is normal. Hard pellets, blood, or a baby who vomits or will not feed is not.</li>
<li><strong>Children:</strong> holding stool in because it hurt last time is common. Feet supported, no hurry and no shame. Adult laxatives and enemas are never given without a prescriber's direction.</li>
<li><strong>Pregnancy:</strong> constipation is common. Iron tablets add to it. Check any laxative with the prescriber.</li>
<li><strong>Older adults:</strong> confusion, not eating, or new agitation may be the only sign. Ask about toilets that are too low, too far away or shared.</li>
<li><strong>Neurological conditions:</strong> clients who manage their own bowel care are usually the experts in it. Ask for their routine, and keep it going (Alberta Health Services, 2022).</li>
<li><strong>End of life:</strong> comfort leads. Keep the bowel plan going while the client takes opioids, and stop what adds more burden than relief.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> vomiting with a swollen, painful abdomen; black or bloody stool; fainting on the toilet.</li>
<li><strong>The same day:</strong> no stool by your protocol's limit; liquid stool after days without any; three or more loose stools in 24 hours.</li>
<li><strong>To the prescriber:</strong> an opioid without a bowel plan; weight loss, or a lasting change in bowel habit.</li></ul>
''' + sbar("\"This is Farah Nazari, RPN on 3 East, calling about Mr. Delacroix. He has had no bowel movement for 4 days and is uncomfortable.\"",
 "\"He is 74, 5 days after a hip replacement. He takes hydromorphone every 4 hours. His only laxative is docusate.\"",
 "\"His abdomen is soft and slightly full, with bowel sounds. He is passing gas, and he has no vomiting. I think this is constipation from the opioid.\"",
 "\"Could you order a stimulant and an osmotic laxative? I will have him up to the toilet after breakfast, and call you if he vomits or his abdomen becomes hard.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("0840 Assisted to toilet with walker 20 min after breakfast. Hip precautions kept: raised toilet seat, no footstool. Stayed within reach. Large, formed, brown stool, Bristol type 3, passed with mild straining. No blood. Cleaned self, hands washed. \"Best I've felt since I got here.\" Abdomen soft. Usual pattern at home is once daily after coffee; added to care plan. ——— F. Nazari, RPN")

SUPP = skill_open('''<p>A rectal suppository is a small, solid dose that melts or dissolves in the rectum (<a href="#fig-supp_size">{{ref:supp_size}}</a>). This section covers suppositories that empty the bowel. Suppositories that carry a drug to the rest of the body, such as acetaminophen, use the same hand skills. Their medication checks are in Section 12.10.</p>''',
 "rectal suppositories", f'''<p>Putting a finger beyond the anal verge is a controlled act (CNO, {{y:scope}}). {INITIATE}</p>
<p>A suppository is also a medication. Use your medication checks, and have an order if the drug needs a prescription or your agency requires one (CNO, {{y:medication}}). Know your agency's rules about which suppositories nurses may give under a bowel protocol. Students do this under supervision.</p>''',
 ["Ordered suppository, checked against the medication administration record (MAR)", "Gloves, ideally nitrile", "Water-based lubricant, never petroleum jelly", "Waterproof pad, drape and tissues", "Commode, bedpan or a clear path to the toilet", "Call bell"]) + '''
{{fig:supp_size}}
''' + table("Table 10.7 Common suppositories that empty the bowel", ["Type", "How it works", "Time to act", "Good to know"], [
  ("Glycerin (<a href=\"#fig-glycerin\">{{ref:glycerin}}</a>)", "Draws water in, softens and lubricates", "15 to 60 minutes", "Sources disagree on placement. One Alberta guideline for neurogenic bowel says to put it into the stool. Most others say against the wall. Follow your policy and the label."),
  ("Bisacodyl 10 mg", "Stimulates the bowel wall", "15 to 60 minutes", "It <strong>must touch the rectal wall</strong>. It does nothing inside hard stool. Can cause cramps."),
 ], "Sources: Alberta Health Services (2022). Your product's label comes first.") + '''
{{fig:glycerin}}
{{fig:supp_place}}
<h2 id="{ID}-end">Which end goes in first?</h2>
<p>You may be taught one firm rule. The evidence does not support one. A single study of 100 people found that suppositories inserted blunt end first were easier to keep in, and that people hardly ever needed to push a finger into the anal canal (Abd-el-Maeboud et al., 1991). A later review found no other good research and judged that one study too weak to change practice alone (Bradshaw &amp; Price, 2007). Canadian teaching material says rounded end first (Alberta Health Services, 2023). Follow the product label and your agency's policy. Then put your effort into what does matter: <strong>past the sphincter, against the wall, not in the stool</strong> (<a href="#fig-supp_place">{{ref:supp_place}}</a>).</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 10.8 Inserting a rectal suppository (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Check the suppository against the MAR. Read the label for storage, lubrication and which end goes first.", "Routes and products differ.", "CNO ({y:medication}); " + RCN),
  (True, "<strong>Do the rectal safety screen</strong> (see the <a href=\"#rectal-screen\">Introduction</a>). If any answer is yes, do not insert. Call the prescriber.", "Even a small tear can bleed, or let bacteria into the blood, in a client with low platelets or low white cells. Pain with fever or vomiting can mean appendicitis.", "BC Cancer (2018); Health Canada (2009); " + RCN),
  (False, "Ask the client to empty their bladder. Bring the commode or bedpan close, and place the call bell.", "A full bladder adds discomfort, and the urge can come quickly.", RCN),
  (True, "<strong>Position the client on their left side with hips and knees bent.</strong> If the spine is unstable, use a team logroll instead. Drape them, and put a pad under the hips. Never insert while they are standing or sitting.", "This follows the natural curve of the bowel. Inserting in a standing or sitting client can damage the lining.", HCA + "; " + RCN),
  (False, "Open the wrapper, and squeeze lubricant onto a clean tissue. Clean your hands and put on gloves. Lift the upper buttock and look. Note hemorrhoids, tears, bleeding, skin problems or stool.", "You may find a reason to stop.", RCN),
  (False, "Lubricate the suppository, and your index finger, with the water-based lubricant.", "This lowers friction and pain.", HCA),
  (False, "<strong>Tell the client before you touch them.</strong> Rest your finger at the anus for a few seconds. Ask for a slow breath out.", "The sphincter tightens, and then lets go. Pushing while it is tight hurts and can tear.", RCN),
  (False, "<strong>Slide the suppository 7 to 10 cm along the rectal wall, toward the navel.</strong> You should feel it go past the sphincter. Keep it out of the stool.", "Short of the sphincter it is pushed out. Inside stool it cannot work.", HCA + "; " + ORN),
  (True, "<strong>Stop if you meet resistance, or if there is severe pain, bleeding, or dizziness with a slow pulse.</strong> Never force it.", "Force can tear the bowel. Pressure in the rectum can set off a vagal response.", HCA + "; " + ORN),
  (False, "Withdraw your finger slowly. Check the glove for blood. Hold the buttocks gently together if the client has the urge to push. Wipe the area. <strong>Take off your gloves and clean your hands.</strong>", "Blood on the glove needs to be reported.", RCN + "; " + STD),
  (False, "Ask the client to stay on their side for 5 to 10 minutes, and to hold the suppository for as long as the label says, if they can.", "It needs time to melt and work.", ORN),
  (True, "<strong>Before you leave, lower the bed so that the client's feet will rest flat on the floor, check the brakes, and put the call bell in the client's hand.</strong> Come back in the expected time, and help them to the toilet.", "A sudden urge in a weak client is a fall about to happen. The bed is still at your working height.", "Hamilton Health Sciences (2018); " + ORN + "; " + RCN + "; Tzeng (2010)"),
  (False, "Complete your after-care routine (Section 1.1). Chart the dose, the time and the result.", "The result shows whether the plan works.", "CNO ({y:documentation})"),
 ]) + '''
''' + box("life", "suppositories at every age", '''<ul>
<li><strong>Infants and young children:</strong> use only the product, strength and size ordered for the child. Insert less far than in an adult: 1 to 2 inches, or about 2.5 to 5 cm (Ernstmeyer &amp; Christman, 2023). In a small infant even that can be too far, so follow your pediatric policy. Never cut a suppository unless pharmacy says that you can.</li>
<li><strong>Children and teens:</strong> ask the child's permission as well as the parent's. Let a parent hold their hand.</li>
<li><strong>Older adults:</strong> the sphincter may be weak and the skin thin. If they cannot hold a suppository, lie them on the side a little longer, and tell the prescriber if it keeps happening.</li>
<li><strong>Clients with limited mobility:</strong> the right side or another position is acceptable if the left side hurts.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li>Bleeding, severe pain, resistance, or a hard mass that you can feel.</li>
<li>Dizziness, sweating, a pale face or a slow pulse during insertion.</li>
<li>No result within the expected time. Check for an impaction (Section 10.4) before you give more.</li></ul>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1015 No BM x 3 days, abdomen soft. Consent given. Platelets and WBC normal this a.m. Positioned L side. Perianal skin intact, no bleeding. Bisacodyl 10 mg PR given as ordered, placed against rectal wall. Small amount of soft stool felt. Tolerated well. 1050 To commode with assist x 1, large soft brown stool, Bristol type 4. ——— K. Osei, PN student, Practical Nursing Program")
