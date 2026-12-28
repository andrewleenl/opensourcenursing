from lib import steps, box, table, doc, sbar, skill_open

STD = "Standard nursing practice"
ILEO = "NSWOCC (2022b)"
COLO = "NSWOCC (2022a)"
BC = "Doyle &amp; McCutcheon (2015)"
QCH = "Queensway Carleton Hospital (2024)"
WA = "WA Country Health Service (2025)"

EMPTY = skill_open('''<p>An ostomy is a surgical opening that lets stool or urine leave through the abdomen. The part you can see is the <strong>stoma</strong>: the inner lining of the bowel, turned back and stitched to the skin. It has no feeling, and the client cannot hold anything back, so a pouch collects the output (<a href="#fig-bags">{{ref:bags}}</a>). Most pouches are emptied several times a day.</p>
<p>Emptying is the first skill a client needs before going home. It is also when you find dehydration, blockage and bleeding.</p>{{fig:worn}}''',
 "emptying a pouch", '''<p>Emptying a pouch is not a controlled act, because nothing goes into the stoma (CNO, {y:scope}). RNs, RPNs and students can do it, and unregulated care providers can be taught to. The nurse still assesses the output and the stoma, and acts on them.</p>
<p>The expert to call is an <strong>NSWOC</strong>: a nurse specialized in wound, ostomy and continence, who can also help you to find the right product. Many clients and older books still say "ET nurse". This chapter follows the national guides written by these nurses for clients (Nurses Specialized in Wound, Ostomy and Continence Canada [NSWOCC], 2022a, 2022b).</p>''',
 ["Gloves, and eye protection and a gown if splashing is likely", "Measuring container, if output is recorded", "Toilet, commode or bedpan", "Toilet paper or tissues", "Waterproof pad", "Pouch deodorant, if the client uses it"]) + '''
<h2 id="{ID}-types">Know the stoma in front of you</h2>
''' + table("Table 10.15 Types of ostomy and what to expect", ["Ostomy", "Usual place", "Output", "Watch for"], [
  ("Ileostomy (small bowel)", "Lower right abdomen (<a href=\"#fig-ileostomy\">{{ref:ileostomy}}</a>)", "Liquid to pasty, all day. About 1000 to 1200 mL a day early on, then 600 to 800 mL", "Dehydration, food blockage, burned skin"),
  ("Colostomy (large bowel)", "Anywhere along the colon, often lower left (<a href=\"#fig-colostomy\">{{ref:colostomy}}</a>)", "Pasty to formed. Often about 100 to 200 mL a day once the stool thickens", "Constipation, gas, hernia"),
  ("Loop ostomy", "Either", "From one of its two openings. The other makes mucus", "A rod under the loop. Do not remove it"),
  ("Urostomy", "Lower right abdomen", "Urine, all the time, often with strands of mucus", "<strong>No urine at all is an emergency</strong>"),
 ], "Sources: NSWOCC (2022a, 2022b); Queensway Carleton Hospital (2024); WA Country Health Service (2025). Normal amounts vary between sources and between clients.") + '''
{{fig:ileostomy}}
{{fig:colostomy}}
{{fig:bags}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 10.16 Emptying a drainable pouch (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Ask how the client does it at home, and how much they want to do today.", "Every time is a chance to teach. Handling the closure and emptying the pouch are the minimum skills to go home with.", "Miller et al. (2017)"),
  (False, "<strong>Empty the pouch when it is one-third full,</strong> with stool or gas. Never let it go past half full (<a href=\"#fig-worn\">{{ref:worn}}</a> shows a pouch that lies flat under clothing).", "Weight pulls the barrier off the skin, and it leaks.", ILEO + "; " + QCH),
  (False, "<strong>Decide whether you will measure the output:</strong> it is ordered, the stoma is new, or output seems high or low. If so, empty the pouch into a measuring container, and not into the toilet.", "Stool that has gone into the toilet cannot be measured.", ILEO + "; " + WA),
  (False, "Help the client to sit on the toilet or beside it, or place a pad and container at the bedside. If you are emptying into the toilet, put some toilet paper in the bowl first.", "Paper stops splashing.", QCH),
  (False, "Clean your hands and put on gloves. Add eye protection and a gown if splashing is likely.", "Ileostomy output is liquid and can spray.", STD),
  (False, "<strong>Tilt the end of the pouch up before you open it.</strong> Then point it down into the container or the toilet, and open the closure fully.", "If you open it while it hangs down, it spills at once.", QCH),
  (False, "Slide your thumb and finger down the outside of the pouch to push the stool out (<a href=\"#fig-emptying\">{{ref:emptying}}</a>). Do not press on the stoma.", "This empties the pouch without pulling on the skin.", QCH),
  (True, "<strong>Look at the output, and read the volume if you are measuring.</strong> Note the colour and thickness, and look for blood and whole pills.", "Read the volume at eye level, with the container on a flat surface. Output is how you find dehydration and blockage early. A whole pill was not absorbed.", ILEO + "; " + WA),
  (False, "Wipe the inside and then the outside of the opening with tissue until it is clean and dry. Rinsing the pouch is not required.", "Stool on the closure smells and can stop it sealing.", QCH),
  (False, "<strong>Close the pouch, and check the closure with a gentle tug.</strong>", "An open pouch under clothing is a mess for you and a humiliation for the client.", STD),
  (True, "<strong>Look at the stoma and the edge of the barrier.</strong> Report a stoma that is not pink to red.", "A stoma that has changed colour may be losing its blood supply.", ILEO + "; " + WA),
 (True, "If the barrier is leaking, itching or burning, change the whole system now (Section 10.6). Do not tape over a leak.", "Tape traps stool against the skin.", ILEO + "; " + WA),
  (False, "Empty the measuring container into the toilet, if you used one. Complete your after-care routine (Section 1.1). Record the output and add it to the fluid balance (Section 8.3).", "One pouch means little. The 24-hour total tells the story.", WA),
 ]) + '''
{{fig:emptying}}
<p><strong>Gas</strong> fills a pouch too. Many pouches have a filter. If not, tilt the end up, open it a little, let the gas out, and close it. Never poke a hole in a pouch.</p>
<p>Some clients with a colostomy use a <strong>closed pouch</strong>, which is thrown away after use and not emptied (NSWOCC, 2022a; Queensway Carleton Hospital, 2024).</p>
<h2 id="{ID}-high">Too much: high output and dehydration</h2>
<p>The colon takes back water and salt, and a client with an ileostomy has lost that step. Dehydration is the leading stoma-related reason for going back to hospital after ileostomy surgery. About 6 in 100 clients are readmitted with it in the first 30 days (Vogel et al., 2022).</p>
{{tab:output}}
<ul>
<li><strong>Call the surgeon or NSWOC when output is more than 1200 mL in 24 hours</strong> (NSWOCC, 2022b). Other sources use 1500 mL for "high output", some only after 2 days in a row (WA Country Health Service, 2025). Use your agency's limit, but do not wait for the number if the client looks dry.</li>
<li><strong>At home,</strong> emptying more than six to eight times a day is a warning sign (NSWOCC, 2022b).</li>
<li><strong>Do not just push water.</strong> Water, tea, coffee and juice have little salt. In a client with high output they draw salt into the bowel, and the output rises. These drinks are limited, and the client sips an oral rehydration solution instead (Nightingale, 2022). The team sets the amounts.</li>
<li><strong>In everyday life,</strong> when output is normal, the advice is still 1.5 to 2 L of fluid a day, with a little extra salt on food unless it is restricted (NSWOCC, 2022b). Ontario advice goes higher for an ileostomy: 2 to 3 L a day (Miller et al., 2017). Follow the advice of the client's surgeon or ostomy nurse.</li>
<li><strong>Potassium is lost too</strong> (NSWOCC, 2022b). Weak muscles or an irregular pulse may mean that it is low. Call.</li>
<li>Ask for blood work and a medication review. Diuretics and some blood pressure drugs are risky when a client is dry.</li></ul>
''' + box("rn", "Managing a high-output ileostomy", '''<p>The RN does more than report the number. The work is to put the picture together, find the cause and follow the response.</p>
<ul>
<li><strong>Read thirst as salt loss.</strong> A client who drinks a litre of water and then loses more from the stoma is short of sodium, not just water. Look for a fall in blood pressure on standing, a fast pulse, less urine, and weight loss from one day to the next.</li>
<li><strong>Look for a cause before you slow the bowel.</strong> Output can surge after a partial blockage, or with an infection in the abdomen, <em>C. difficile</em>, or a new drug. Laxatives, metformin, antibiotics and drugs that speed the stomach can all do it (WA Country Health Service, 2025). Drugs such as loperamide are not given if <em>C. difficile</em> is possible.</li>
<li><strong>Know what the blood work can hide.</strong> Creatinine may stay normal until a client is very dry. A low urine sodium shows salt loss earlier. Magnesium is often low too (Nightingale, 2022). Ask whether both have been checked.</li>
<li><strong>Carry out the fluid plan as one plan.</strong> A common plan limits water, tea, coffee and juice to 500 to 1000 mL a day, and adds a rehydration solution with at least 90 mmol/L of sodium, sipped through the day (Nightingale, 2022). Explain why, because it feels wrong to a thirsty person.</li>
<li><strong>Time the medication.</strong> Loperamide is usually ordered 30 minutes before meals and at bedtime (WA Country Health Service, 2025). Look for whole pills in the pouch, and ask the pharmacist about long-acting forms.</li>
<li><strong>Judge the trend over 24 to 72 hours:</strong> output, urine, daily weight, and lying and standing blood pressure. Call again if the output has not fallen, or if the pressure or urine is worse. Do not wait for the next round.</li>
</ul>''') + '''
<h2 id="{ID}-low">Too little: blockage</h2>
<p>Signs are cramps, a swollen abdomen or stoma, spurts of watery, foul output and then <strong>none at all</strong>, with nausea or vomiting. Popcorn, nuts, corn, raw vegetables, dried fruit and tough meat are common causes, above all in the first 6 to 8 weeks.</p>
<ul>
<li><strong>No ileostomy output for 4 hours or more, with cramps, nausea or a swollen abdomen, needs urgent review</strong> (Ostomy Canada Society, n.d.; WA Country Health Service, 2025).</li>
<li><strong>Never put anything into the stoma,</strong> and <strong>never give a laxative</strong> to a client with an ileostomy unless the surgical team directs it (NSWOCC, 2022b; Ostomy Canada Society, n.d.).</li>
<li>In hospital: nothing by mouth until you have called. Assess the abdomen, take vital signs, and look at the stoma. If it is swollen, change to a barrier with a larger opening.</li>
<li>At home, while the stoma is <em>still working and there is no vomiting</em>: no solid food, sip fluids, walk, try a warm bath, lie with the knees to the chest, and massage around the stoma. <strong>If output stops or vomiting starts, do not eat or drink, and go to the emergency department.</strong> Someone else should drive (NSWOCC, 2022b; Ostomy Canada Society, n.d.). The two guides differ about fluids: the first says not to drink once output has stopped, and the second allows sips. We chose the more cautious rule.</li></ul>
''' + box("deeper", "Clients with a urostomy", '''<p>A urostomy, or ileal conduit, carries urine through a short piece of bowel to the skin (<a href="#fig-urostomy">{{ref:urostomy}}</a>). The skills are the same, with these differences (Doyle &amp; McCutcheon, 2015; WA Country Health Service, 2025):</p>
<ul>
<li>Empty it at one-third full, through the tap. At night it can join a larger drainage bag.</li>
<li>Mucus in the urine is normal. Blood, a foul smell with fever, or <strong>no urine</strong> is not.</li>
<li>Thin tubes called stents may come out through a new stoma. <strong>Never pull or remove them.</strong> Follow your agency's policy on sterile technique while it is new.</li>
<li>During a change, hold a rolled gauze at the opening to soak up urine, so that the skin stays dry. Do not push it in.</li></ul>''') + '''
{{fig:urostomy}}
{{fig:kids}}
''' + box("life", "emptying a pouch at every age", '''<ul>
<li><strong>Newborns and infants:</strong> small pouches fill fast and babies dry out fast. Weigh or measure output, and know the limit set in mL per kilogram. Empty at each diaper change (<a href="#fig-kids">{{ref:kids}}</a>).</li>
<li><strong>Children and teens:</strong> let them learn a step at a time. Ask who at school knows. Teens often worry most about odour, sports and dating.</li>
<li><strong>Older adults:</strong> weak hands, poor sight or tremor make closures hard. An NSWOC can find an easier one. Clients who cannot say that they are thirsty need their output watched.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Emergency:</strong> no output with cramps or vomiting; steady bleeding from the stoma or blood filling the pouch; fainting or confusion with high output; no urine from a urostomy.</li>
<li><strong>The same shift:</strong> output above your agency's limit; thirst, dizziness, cramps, dark urine; whole pills in the pouch.</li></ul>
''' + sbar("\"This is Sylvie Arsenault, RPN on 6 South. Mr. Okoro's ileostomy output is 1650 mL in the last 24 hours, and he is dizzy when he stands.\"",
 "\"He is 5 days after a loop ileostomy. Yesterday his output was 900 mL. He has been drinking a lot of water because he is thirsty. He is still on his home water pill.\"",
 "\"Blood pressure 118 over 72 lying and 94 over 60 standing. Pulse 108. Dry mouth. 250 mL of dark urine in 8 hours. I think he is dehydrated.\"",
 "\"Please come to see him. Do you want blood work, IV fluids and an oral rehydration solution, and should I hold the water pill?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1100 Ileostomy pouch 1/3 full. Emptied 220 mL thin, dark green-brown stool, no blood. Client opened and closed the clip with verbal cues. Stoma red, moist. Barrier edge intact, no itching. Output since midnight: 410 mL. Intake 700 mL. States not thirsty, no dizziness. ——— S. Arsenault, RPN")

CHANGE = skill_open('''<p>Changing the pouching system means taking off the old skin barrier and pouch, checking the stoma and the skin, and putting on a new system that fits. The barrier is also called the <strong>wafer</strong> or <strong>flange</strong> (<a href="#fig-wafer">{{ref:wafer}}</a>). The aim is simple: no leaks and healthy skin. In a study of people in their first year with a stoma, 85% had some skin damage around it, and 43% had a leak outside the barrier in the 2 weeks before they were asked (Brady et al., 2025).</p>{{fig:wafer}}''',
 "changing a pouch and barrier", '''<p>This is not a controlled act, because nothing goes into the stoma (CNO, {y:scope}). RNs, RPNs and students can do it with competence. In many hospitals the NSWOC does the first change after surgery, or is with you for it. Know your policy.</p>
<p>Some things are <strong>not</strong> yours to do without an order, training or both: removing a rod, putting a finger, tube, suppository or enema into a stoma, and irrigating a colostomy.</p>''',
 ["New pouching system, one-piece or two-piece", "Measuring guide, pen and curved scissors", "Warm water, soft, dry cloths and dry gauze. No baby wipes", "Adhesive remover, barrier ring or paste, and ostomy powder, <em>if</em> they are in the plan", "Gloves, waterproof pad, garbage bag", "Good light, and a mirror for the client"]) + '''
<h2 id="{ID}-look">Look at the stoma first</h2>
{{fig:side}}
<p>A healthy stoma is pink to red, moist and shiny, like the inside of the mouth (<a href="#fig-colours">{{ref:colours}}</a>, 1). It is swollen at first, and shrinks over 6 to 8 weeks. It may bleed a little when wiped, and stop with light pressure (NSWOCC, 2022b). An ileostomy stands out from the skin like a spout (<a href="#fig-side">{{ref:side}}</a>), so that liquid stool falls into the pouch. After surgery, look at it every time you take post-operative vital signs, then at least once a shift, and at every change (WA Country Health Service, 2025). Hospitals use a clear pouch at first so that you can see.</p>
{{fig:colours}}
''' + table("Table 10.18 Skin and stoma problems", ["What you see", "Likely cause", "What to do"], [
  ("Red, raw, wet, painful skin where stool has touched", "Opening too big, or a leak", "Measure again and refit. A thin dust of ostomy powder on moist, raw skin only, with the extra brushed off. Call the NSWOC if it does not improve."),
  ("Skin torn or stripped in the shape of the barrier", "Pulled off too fast or too often", "Use adhesive remover. Press the skin down, away from the barrier."),
  ("Itchy rash with small spots at the edges", "Possible yeast infection", "Needs assessment and an ordered treatment. Creams stop the barrier sticking."),
  ("Rash exactly where one product sits", "Possible allergy or sensitivity", "Stop that product. Call the NSWOC."),
  ("A bulge around the stoma (<a href=\"#fig-hernia\">{{ref:hernia}}</a>)", "Parastomal hernia", "Refer to the NSWOC or surgeon. <strong>Sudden pain, vomiting or a stoma that changes colour is an emergency.</strong>"),
  ("Stoma much longer than before", "Prolapse", "Call. Check the colour and the output."),
  ("Stoma level with the skin or below it", "Retraction", "Expect leaks. Refer for a barrier with a curved (convex) shape."),
  ("Stoma coming away from the skin edge", "Separation of the stitch line", "Report right away. Do not pack it without an order."),
 ], "Sources: NSWOCC (2022b); Nova Scotia Health (2023); Queensway Carleton Hospital (2024); WA Country Health Service (2025). On brown or black skin, inflamed skin may look purple, or darker than the skin around it, and not red (Dhoonmoon et al., 2023). Compare with the other side of the abdomen, and feel for warmth and wetness.") + '''
{{fig:hernia}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 10.19 Changing a pouch and skin barrier (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Choose a quiet time for the stoma: before breakfast, or before a meal. Never wait for a \"good time\" if it is leaking.", "Output is lowest before eating. Stool left on the skin burns it.", ILEO + "; " + STD),
  (False, "Lay out everything first. Place the client where they can see, lying or standing, with the abdomen as flat as possible. Put a pad underneath.", "Skin folds cause leaks. A client who can see can learn.", STD),
  (False, "Clean your hands and put on gloves. Empty the pouch.", "A full pouch spills when it is lifted.", QCH + "; " + BC),
  (True, "<strong>Before you lift the barrier, look for a rod under the stoma, or stents. Do not pull or remove them.</strong> Slide a rod gently to one side to free the barrier.", "The rod holds a new loop stoma above the skin. Only the surgeon or ostomy nurse takes it out.", "Miller et al. (2017); " + BC + "; " + WA),
  (True, "<strong>Remove the old system slowly, from the top down.</strong> Press the skin away from the barrier with one hand. Never rip it off.", "Pulling strips the skin.", QCH + "; Nova Scotia Health (2023); " + COLO + "; " + WA),
 (False, "Use adhesive remover if it sticks.", "It loosens the barrier without pulling the skin.", QCH + "; Nova Scotia Health (2023); " + COLO + "; " + WA),
  (False, "Look at the back of the old barrier. Where has it worn away or leaked?", "It shows you where the next leak will start.", STD),
  (False, "<strong>Wash the skin with warm water and a soft cloth, and pat it fully dry.</strong> Soap is not needed. No baby wipes, alcohol, oils, creams or lotion.", "These leave a film or irritate, and the barrier will not stick.", ILEO + "; Trillium Health Partners (2014)"),
  (False, "Take off the soiled gloves, clean your hands and put on clean gloves. Rest dry gauze over the stoma between steps. Do not push it in.", "This keeps stool off the new system, and the skin dry.", STD),
  (True, "<strong>Assess the stoma and skin. A pale, dusky, purple, brown or black stoma must be reported now (<a href=\"#fig-colours\">{{ref:colours}}</a>, 2).</strong>", "It may be losing its blood supply.", "Trillium Health Partners (2014); " + QCH + "; " + WA),
  (True, "<strong>Measure the stoma, and cut the opening 1 to 2 mm larger,</strong> following its shape (<a href=\"#fig-sizing\">{{ref:sizing}}</a>). Smooth the cut edge with your finger. Measure at each change for the first 6 to 8 weeks.", "Too big burns the skin. Too small rubs or cuts the stoma. The stoma shrinks, so last week's template is too large.", COLO + "; " + ILEO + "; " + WA),
  (False, "Use extras only if they are in the plan: powder on moist raw skin (brush off the rest), then a ring or paste to fill a dip. Let any skin barrier film dry.", "More products often mean more leaks.", "Nova Scotia Health (2023); " + QCH),
  (False, "<strong>Peel off the backing, and take the gauze away. Centre the opening over the stoma, starting at the lower edge, and smooth outward.</strong> Press next to the stoma first, with no wrinkles.", "The seal beside the stoma is the one that protects the skin.", WA + "; " + QCH),
  (False, "Two-piece: attach the pouch (<a href=\"#fig-puton\">{{ref:puton}}</a>), and tug gently to check. Close the end of the pouch.", "The commonest mistake is forgetting to close it.", "Trillium Health Partners (2014); " + QCH + "; " + STD),
  (False, "Ask the client to rest a warm hand over the barrier for 1 to 2 minutes, and to stay still for about 10 minutes if they can.", "Warmth helps the barrier to stick.", BC + "; " + QCH),
  (False, "Complete your after-care routine (Section 1.1). Put the used system in the garbage, never the toilet. Chart the size, the products and what the client did.", "The next nurse can repeat what worked.", WA + "; CNO ({y:documentation})"),
 ]) + '''
{{fig:puton}}
{{fig:sizing}}
{{fig:wornwafer}}
<p><strong>How big a gap?</strong> Canadian guides from NSWOCC say no more than 1 to 2 mm (NSWOCC, 2022a, 2022b). An older Canadian text says 2 mm (Doyle &amp; McCutcheon, 2015), and some hospitals say 3 mm (Queensway Carleton Hospital, 2024). They all agree on the idea: the barrier should not touch the stoma, and almost no skin should show (<a href="#fig-wornwafer">{{ref:wornwafer}}</a>).</p>
<p><strong>How often?</strong> Most people change the system once or twice a week, on a set day (NSWOCC, 2022b). During the first weeks, twice a week lets you measure again. If it always leaks on day 5, change it on day 4. A leak, itching or burning means change it <em>now</em>.</p>
''' + box("teach", "Before going home", '''<p>Hospital stays are short, so begin on the first day that the client feels able. Let them look, then touch, then do one step. At the least, they or a helper should be able to <strong>handle the closure and empty the pouch</strong> before discharge. They should also have watched at least one full change (Miller et al., 2017). Use teach-back: "Show me how you would do this at home."</p>
<ul>
<li><strong>Supplies:</strong> at least two or three extra systems to go home with, a written list with product numbers, and where to buy them. Do not leave them in a hot or cold car.</li>
<li><strong>Follow-up:</strong> a home care referral and an NSWOC visit. Bring supplies to every appointment.</li>
<li><strong>Danger signs:</strong> a change in stoma colour, no output with cramps or vomiting, output over 1200 mL in 24 hours, bleeding that does not stop, fever.</li>
<li><strong>Food:</strong> low fibre at first, small amounts, chewed well. Try one new food at a time. Ask for a dietitian.</li>
<li><strong>Medications:</strong> tell every prescriber and pharmacist about the ostomy. Long-acting and coated pills may not be absorbed. Never crush or open one without asking.</li>
<li><strong>Daily life:</strong> showers, swimming, work, travel, sports and sex are all possible. Avoid lifting more than 2.2 kg (5 lb) for about 6 weeks, or as the surgeon says, and hold a pillow over the abdomen to cough. This helps to lower the risk of a hernia (NSWOCC, 2022b).</li>
<li><strong>Feelings:</strong> grief, anger and shock are normal. Ask, "How is it for you to look at it?" Offer a visitor from Ostomy Canada Society who lives with an ostomy.</li></ul>''') + box("canada", "Help with the cost in Ontario", '''<p>Supplies cost a lot. Ontario's Assistive Devices Program pays a grant of $975 a year for one permanent ostomy to people living in the community, in two payments, and more to people living in long-term care homes. People with a temporary ostomy that is needed for 6 months or longer can also apply. A physician or nurse practitioner signs the form (Ontario Ministry of Health, 2026). Start it before discharge. Ask about private insurance, social assistance, Non-Insured Health Benefits for First Nations and Inuit clients, and Veterans Affairs as well.</p>''') + box("deeper", "Colostomy irrigation: for a few people only", '''<p>Some people with a <strong>descending or sigmoid colostomy</strong> put water into the stoma on a schedule, so that the bowel empties then and not at other times. It is optional. It starts only after full recovery from surgery, with the surgeon's approval and teaching from an NSWOC (NSWOCC, 2022a). It is <strong>never</strong> done with an ileostomy or in children (HealthLink BC, 2022). Putting the cone into the stoma is a controlled act when a nurse does it. Do not do it unless you have been trained and have an order or directive, or authority to initiate.</p>''') + box("life", "pouch changes at every age", '''<ul>
<li><strong>Infants:</strong> skin is thin, so adhesive removers, powders and pastes are used only if the pediatric team agrees. A parent can hold and feed the baby while you work.</li>
<li><strong>Teens and young adults:</strong> ask about privacy, partners, sports and body image. Speak with them alone for part of the visit.</li>
<li><strong>Pregnancy:</strong> the stoma changes shape as the abdomen grows. Measure more often.</li>
<li><strong>Older adults:</strong> pre-cut or mouldable barriers help if hands are weak. Teach a helper too.</li>
<li><strong>Cultural and spiritual needs:</strong> some clients want to be clean for prayer, or will not touch the stoma with one hand. Ask. An NSWOC can plan for this, for example with a two-piece system.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> a stoma that is not pink to red; bleeding that does not stop with light pressure; the stoma pulled in or separated from the skin; sudden pain with a bulge.</li>
<li><strong>The same day, to the NSWOC:</strong> broken skin, leaks in under 24 hours, or a barrier that will not stay on.</li></ul>
''' + sbar("\"This is Devon Blackbird, RN on 6 South. Ms. Lindqvist's new stoma has turned dusky purple. It was red at 0800.\"",
 "\"She had a sigmoid colostomy yesterday. No blood thinners except a preventive dose.\"",
 "\"All of the part I can see is dark purple and cool. I took the pouch off to be sure, and the opening is not squeezing it. Blood pressure 102 over 64, pulse 104, temperature 37.8. Her pain is up from 3 to 7.\"",
 "\"I am worried about the blood supply to the stoma. Please come now. I will stay with her, keep her NPO, and repeat the vital signs every 15 minutes.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("0730 Two-piece system changed before breakfast, day 4 of wear, no leak. Stoma red, moist, 32 mm round, protrudes 2 cm. Slight bleeding with wiping, stopped with pressure. Skin intact, same colour as rest of abdomen. Washed with water. New barrier cut to 34 mm, ring applied at 6 o'clock over small dip. Client measured and applied barrier with cues, closed pouch on own. Said, \"I can do this.\" Next change planned in 3 days. ——— D. Blackbird, RN")
