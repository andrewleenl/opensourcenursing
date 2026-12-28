"""Chapter 19, skill 19.7."""
from lib import steps, box, table, doc, sbar, skill_open

HYPO = skill_open('''<p><strong>Hypoglycemia</strong> is low blood sugar. The brain runs on glucose and cannot store it, so a low level causes shaking and hunger first, then confusion, seizure and unconsciousness. It is the most common emergency in diabetes care, and a nurse can treat it in minutes. The skill is to choose the route that is safe for this client, test again, and stop it from happening a second time.</p>
<p>This chapter uses the Diabetes Canada alert value for people who take insulin or pills that raise insulin: <strong>below 3.9 mmol/L</strong> (Lega et al., 2023). Many agency protocols use <strong>below 4.0</strong>. The difference does not matter at the bedside. Follow the number in your directive.</p>''',
"food is free, needles and IV glucose need authority",
'''<ul>
<li>Glucose tablets, juice and sugar are <strong>not a controlled act</strong>. Most agencies have a <strong>hypoglycemia directive</strong>, so that the nurse does not wait for a call.</li>
<li>Glucagon by injection, and glucose into a vein, are controlled acts (giving a substance by injection). You need an order or a directive. In an emergency, the exception in section 29 (1) (a) of the <em>Regulated Health Professions Act, 1991</em> applies.</li>
<li>Glucagon also comes as a nasal powder, which is not an injection. At work it still needs an order or a directive.</li>
<li>Both registered nurses (RNs) and registered practical nurses (RPNs) treat a client who can swallow. A client who cannot swallow is unstable: call the RN and the team. Section 14.9 covers medication given directly into a vein.</li>
</ul>''',
["Glucose meter and strips (Section 11.1)", "Glucose tablets, or 150 mL of juice or regular pop, or sugar packets (<a href=\"#fig-fifteen\">{{ref:fifteen}}</a>)", "The hypoglycemia directive or order", "Glucagon: 3 mg nasal powder, or 1 mg for injection", "IV glucose 50% in water (D50W), where staff can give it", "A snack with carbohydrate and protein"]) + '''
{{fig:fifteen}}
<h2 id="{ID}-recognize">Recognize it</h2>
<ul>
<li><strong>Early warning signs:</strong> shaking, sweating, a fast heart, hunger, anxiety, nausea, tingling.</li>
<li><strong>Signs that the brain is short of sugar:</strong> confusion, odd or angry behaviour, weakness, drowsiness, slurred speech, blurred vision, headache, dizziness.</li>
<li><strong>No warning at all:</strong> after years of diabetes, or many recent lows, the early signs can disappear. Beta blockers can hide them too. This is called <strong>hypoglycemia unawareness</strong>.</li>
</ul>
<p>Severity depends on the number and on what the client can do. <strong>Level 1</strong> is below 3.9 and down to 3.0 mmol/L. <strong>Level 2</strong> is below 3.0. <strong>Level 3</strong> means that the person needs someone else's help, at any number (Lega et al., 2023).</p>
<h2 id="{ID}-steps">Steps</h2>
{{tab:hypo}}
''' + steps("Table 19.25 Treating hypoglycemia in an adult (★ critical step)", [
 (False, "<strong>Test now.</strong> If there is no meter within reach, or the person is getting worse, treat first and test after.", "A little extra sugar does no lasting harm. A low brain sugar does.", "Section 11.1; Resuscitation Council UK [RCUK] (2025c)"),
 (True, "<strong>Can they swallow safely?</strong> They must be awake, able to sit up, and able to follow \"take a sip and swallow\". If you doubt it, the answer is no.", "Juice in the lungs is worse than five more minutes of low sugar.", "Lega et al. (2023); RCUK (2025c)"),
 (False, "<strong>Awake, but NPO for surgery, a test or a failed swallowing screen? Give nothing by mouth on your own decision.</strong> Follow the directive for NPO clients. It is usually IV glucose, or glucagon if no IV can be started (step 9). Call the prescriber now, and tell the surgery or test team.", "Sugar by mouth can delay surgery, or go into the lungs. The low sugar still needs treatment at once.", "Kingston Health Sciences Centre (2019); agency policy"),
 (False, "<strong>On thickened fluids? Do not give juice, pop or sugar in water.</strong> Give the form of sugar that the care plan or directive names. One Ontario hospital prefers jam.", "Thin fluids can go into the airway.", "Kingston Health Sciences Centre (2019); agency policy"),
 (False, "<strong>Does the client take acarbose?</strong> If yes, use glucose (dextrose) tablets. If there are none, use 15 mL of honey or 250 mL of milk. Do not use table sugar, juice or regular pop.", "Acarbose stops the gut from splitting table sugar.", "Strides Pharma Canada (2026); Kingston Health Sciences Centre (2019)"),
 (False, "<strong>Awake and swallowing: 15 g of fast sugar.</strong> For example, 4 glucose tablets of 4 g, or 150 mL of juice or regular pop (<a href=\"#fig-fifteen\">{{ref:fifteen}}</a>). Sugar cubes are another choice (<a href=\"#fig-cubes\">{{ref:cubes}}</a>). Stay while they finish it.", "15 g raises the glucose by about 2.1 mmol/L in 20 minutes. Tablets come first, because the dose is exact.", "Lega et al. (2023); Djärv et al. (2025)"),
 (False, "<strong>Confused or drowsy, but swallowing: call for help and give 20 g.</strong>", "This is severe. They need more sugar and another pair of eyes.", "Lega et al. (2023)"),
 (True, "<strong>Cannot swallow, or will not wake: nothing by mouth</strong>, not even gel on the gums. Turn them on the side, open the airway, and call the team or 911.", "Gel has to be swallowed to work. It can slide into the airway.", "Lega et al. (2023); RCUK (2025c)"),
 (True, "<strong>With a working IV, give IV glucose:</strong> 10 to 25 g, which is 20 to 50 mL of D50W, over 1 to 3 minutes. <strong>With no IV, give glucagon now:</strong> 3 mg into one nostril, or 1 mg IM or under the skin (<a href=\"#fig-glucagon\">{{ref:glucagon}}</a>). Both need an order or a directive.", "IV glucose is the fastest. Use a good vein, because D50W damages tissue if it leaks out. Glucagon pushes stored sugar out of the liver, so it does not depend on an IV.", "Lega et al. (2023); Sections 14.9 and 14.10"),
 (False, "After glucagon, keep the client on the side, and have someone start an IV. If they do not respond in 15 minutes, they need IV glucose. When they are awake, can swallow and are not NPO, give sugar by mouth, and then a snack or a meal.", "Vomiting is common. Glucagon fails when the liver has no sugar stored.", "Amphastar Pharmaceuticals (2024)"),
 (True, "<strong>Test again in 15 minutes.</strong> Still below 3.9 mmol/L and swallowing safely: give another 15 g, and repeat until it is 3.9 or higher. Cannot swallow, or NPO: nothing by mouth, and get IV glucose.", "One treatment is often not enough. Testing sooner shows the old number.", "Lega et al. (2023)"),
 (False, "Do not keep pouring in sugar. After each 15 g, wait for the test.", "Overtreating swings the glucose high for hours.", "Lega et al. (2023)"),
 (False, "Back in range: give the meal if it is due. If it is more than 1 hour away, give a snack with 15 g of carbohydrate and some protein.", "Fast sugar is used up fast.", "Lega et al. (2023)"),
 (False, "<strong>Ask why.</strong> Missed or late meal? Vomiting? New dose? More activity? Alcohol? Weaker kidneys? Call before the next insulin or diabetes pill.", "The same dose at the same time tomorrow will do the same thing.", "Lega et al. (2023); Section 13.5"),
 (False, "Document the numbers, the times, what was given, and who was told.", "Two lows in a few days should change the plan, and only the chart shows the pattern.", "CNO ({y:documentation})"),
]) + '''
{{fig:cubes}}
{{fig:glucagon}}
<p><strong>What not to reach for.</strong> Diet drinks have no sugar. Chocolate and milk are slow, because of the fat and protein. Milk is a second choice only with acarbose, when there are no glucose tablets. Orange juice is slower than tablets. Glucose gel raises the level by less than 1 mmol/L in 20 minutes (Lega et al., 2023). Use a slower food if it is all you have, and then test again.</p>
''' + table("Table 19.26 Why did it happen, and what to do about it", ["Cause", "Clue", "Next step"], [
 ("Insulin without enough food", "Tray late, sent back, or NPO for a test", "Call before the next dose. Ask for a plan on NPO days."),
 ("A pill that raises insulin, such as gliclazide or glyburide", "Low sugar that comes back hours later, often in an older adult", "Long monitoring. One treatment is not enough. Glucagon works less well."),
 ("Kidney or liver disease", "New rise in creatinine, or jaundice", "Insulin lasts longer. The dose needs review."),
 ("Alcohol", "Drinking last night, no supper", "Glucagon may fail. IV glucose and food."),
 ("More activity than usual", "First day back at physiotherapy", "A snack before activity, or a new dose plan."),
 ("Sepsis", "Fever, fast breathing, no diabetes", "Treat the low, then call the rapid response team (Section 19.1)."),
], "Sources: Lega et al. (2023) for alcohol, secretagogues, liver and kidney disease; the rest is standard nursing practice.") + box("judge", "treat the person, then the number", '''<p>A client reads 3.6 mmol/L, feels well, and lunch is in front of her. Another reads 4.4, is sweating, and cannot say what day it is. Who needs you first? The second one. People who live with high sugar can feel low at a normal level, and a sensor or a cold, unwashed finger can be wrong. Test again, look for another cause, and call. The first client still gets her 15 g now, and lunch after.</p>''') + box("life", "children, pregnancy and older adults", '''<ul>
<li><strong>Children with type 1 diabetes:</strong> about 0.3 g of carbohydrate for each kilogram. That is 5 g under 5 years, 10 g from 5 to 10 years, and 15 g over 10 years. Children on an automated insulin pump may need less (Halperin et al., 2025).</li>
<li><strong>An unconscious child</strong> aged 4 or older can have nasal or injected glucagon. Injection is preferred under 4 years, at a smaller dose (Halperin et al., 2025).</li>
<li><strong>Newborns</strong> have their own protocol and numbers. Follow the newborn unit's directive.</li>
<li><strong>Pregnancy:</strong> lows are common in the first weeks, and sleep can hide them. Teach the partner to use glucagon.</li>
<li><strong>Older adults:</strong> a low can look like dementia, a stroke or a fall. Targets are often looser on purpose. A second low means that the treatment is too strong.</li>
</ul>''') + box("teach", "before the client goes home", '''<ul>
<li>Carry fast sugar everywhere: in the coat, the car, and beside the bed.</li>
<li>15 g, wait 15 minutes, test again. Then eat.</li>
<li>Keep glucagon at home and at work if you take insulin. Show someone how to use it. They call 911 after giving it.</li>
<li>Test before driving. If you feel low, pull over, turn off the engine and treat it. Do not drive again until your glucose is at least 5.0 mmol/L and 40 minutes have passed, because the brain recovers more slowly than the number (Houlden et al., 2018).</li>
<li>Wear medical identification. Tell your team about every severe low.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report at once: a client who cannot swallow or will not wake, a glucose below 3.0 mmol/L, a level still low after two treatments, a seizure, and any use of glucagon or IV glucose. Report the same shift: any reading below 3.9, even if it is fixed, and before the next dose of insulin or a diabetes pill.</p>
''' + sbar("\"This is Halvor Strandberg, RPN on 2 West. Mrs. Apinya Wongsakul's glucose was 2.7, and it is now 5.8. I need a new plan before her supper insulin.\"",
"\"She is 77, with type 2 diabetes. She had 14 units of insulin at 0800, and she ate almost nothing at breakfast because of nausea. Her creatinine went up from 98 to 164 since Monday.\"",
"\"At 1040 she was sweating and confused, but she could swallow. I gave 20 grams of glucose, then 15 more at 1055. She is clear now, and she has eaten half a sandwich. I think the insulin is too much for her kidneys and her appetite.\"",
"\"Please review the insulin before 1630. Can we test every 2 hours until then? And can we treat the nausea?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1040 Diaphoretic, confused to time, follows commands, swallows water without cough. Capillary glucose 2.7 mmol/L. Glucose tablets 20 g PO per directive. RN at bedside. 1055 glucose 3.6: glucose 15 g PO. 1110 glucose 5.8, oriented × 3, skin dry. Ate half a cheese sandwich and 125 mL milk at 1115. Took 25% of breakfast today (nausea), had insulin 14 units at 0800. Creatinine 164 µmol/L (98 on Monday). Dr. Pelletier notified 1120: hold supper insulin until reviewed, glucose every 2 h. Daughter aware. ——— H. Strandberg, RPN")
