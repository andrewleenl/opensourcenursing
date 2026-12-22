from lib import box, table
from common import outcomes

OUTCOMES = outcomes(8)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''<p>Food is care. A meal brings comfort, company and culture as well as energy. It can also be dangerous: food or fluid can go into the lungs, and formula can run through a tube that is in the wrong place. This chapter covers both sides. The first three skills are about eating, drinking and measuring. The last five are about <strong>enteral</strong> tubes, which carry formula, water and medication straight into the stomach or the small bowel.</p>
<p>Some related skills are in other chapters: weight, height and body mass index in Section 5.10, the bedside swallowing screen in Section 6.10, mouth care in Section 4.3, blood glucose in Chapter 11, general medication safety in Chapter 12, suctioning in Chapter 16, choking in Section 19.4, and feeding infants in Chapter 20.</p>
''' + box("canada", "What has changed in this area", '''<ul>
<li><strong>The "whoosh test" is not safe.</strong> Pushing air down a tube while you listen over the stomach cannot tell you where the tip is. Bubbles in a cup of water cannot either (American Association of Critical-Care Nurses [AACN], 2016).</li>
<li><strong>The old nose-ear-xiphoid measurement is often too short.</strong> A tube that is too short can end in the esophagus (Boeykens et al., 2023).</li>
<li><strong>Routine checks of what is left in the stomach are on the way out.</strong> A pathway for intensive care now says not to use them routinely (American Society for Parenteral and Enteral Nutrition [ASPEN], 2024). A small amount is not a reason to stop a feed.</li>
<li><strong>Thick fluids are not harmless.</strong> They lower the chance that fluid enters the airway, but there is no good proof that they prevent pneumonia, and people may drink less (Hansen et al., 2022; Werden Abrams et al., 2023).</li>
</ul>''') + '''
<h2 id="risk">Find the client who is at risk</h2>
<p>Many hospitals in Canada use the <strong>Canadian Nutrition Screening Tool (CNST)</strong> when an adult is admitted. It was tested in Canadian hospitals (Laporte et al., 2015). It has two questions (Alberta Health Services [AHS], 2018):</p>
<ol>
<li>Have you lost weight in the past 6 months <strong>without trying</strong>?</li>
<li>Have you been eating less than usual <strong>for more than a week</strong>?</li>
</ol>
<p>Two "yes" answers mean that the client is at risk, and a dietitian should see them. The tool finds risk. It does not diagnose malnutrition (AHS, 2026a). If the client cannot answer, ask someone who knows them well. Tell clients that everyone is asked these questions.</p>
<h2 id="team">Who does what</h2>
''' + table("Table 8.2 The nutrition team", ["Team member", "What they do", "What you bring to them"], [
 ["Nurse", "Screens, assists, gives feeds, measures, watches for problems and speaks up", "What you see at every meal and every feed"],
 ["Dietitian", "Assesses nutrition, and plans the diet, the formula, the rate and the water", "Poor intake, weight change, diarrhea, a feed that is often stopped"],
 ["Speech-language pathologist", "Assesses swallowing, and recommends food textures and drink thickness", "Coughing, a wet voice, food left in the mouth, a change in alertness"],
 ["Occupational therapist", "Advises on seating, positioning and adapted utensils", "A client who slides down, cannot grip, or cannot reach the mouth"],
 ["Pharmacist", "Advises on the form of each medication, and on interactions with formula", "A new tube, a blocked tube, any tablet you are not sure about"],
 ["Client and family", "Know what the client likes, believes and can do", "Ask them first"]],
 "Based in part on Heart and Stroke Foundation of Canada (2021).") + box("judge", "A tube is not the next step for everyone", '''<p>Tube feeding is a treatment, and a capable client can refuse it. In advanced dementia, a review of 12 studies found no longer survival and no better nutrition with tube feeding, and more deaths (Lee et al., 2021). These were not randomized trials, so they cannot prove cause. They do mean that the client's values, and careful help with eating by hand, belong in the conversation. If you hear a concern about a feeding plan, take it to the team (consent is in Section 1.3).</p>''')
