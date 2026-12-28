from lib import box, table
from common import outcomes

OUTCOMES = outcomes(6)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''<p>Machines can give you numbers. They cannot tell you that a client is paler than this morning, that a calf has become tight, or that a person who was joking yesterday cannot follow a sentence today. You find these things with your eyes, your hands, your ears and your questions. Nurses are with clients more than anyone else on the team, so nurses are often the first to notice a change.</p>
<p>This chapter covers ten assessment skills, and some of the care that goes with them. Vital signs are in Chapter 5, pain scales in Chapter 7, wounds in Chapter 15, what to do when a client gets worse in Chapter 19, and newborns and children in Chapter 20.</p>
''' + box("canada", "What the evidence says about familiar habits", '''<ul>
<li><strong>Bowel sounds tell you little.</strong> When doctors listened to recordings, they identified a blocked bowel only 22% of the time (Felder et al., 2014). Passing gas, passing stool, nausea, pain and swelling of the abdomen tell you more.</li>
<li><strong>Clear lungs on auscultation do not rule out disease.</strong> In a meta-analysis of 34 studies, the stethoscope picked up only 37% of cases of acute lung disease (Arts et al., 2020).</li>
<li><strong>The Glasgow Coma Scale words changed in 2014.</strong> We now say "to pressure", not "to pain", and "normal flexion", not "withdrawal" (Teasdale et al., 2014).</li>
<li><strong>A pulse does not rule out compartment syndrome.</strong> Pain is the early sign. A missing pulse is a late one (NSW Agency for Clinical Innovation [ACI], 2026).</li>
<li><strong>Do not test for Homans' sign.</strong> It cannot confirm or rule out a clot in the leg (Pennisi &amp; Costa, 2026).</li>
</ul>''') + '''
<h2 id="kinds">Four kinds of assessment</h2>
''' + table("Table 6.2 Choosing the right kind of assessment", ["Kind", "When", "What you do"], [
 ["First look", "Every time you enter the room", "Is the client awake, breathing easily and a normal colour? Is anything unsafe? This takes seconds."],
 ["Head-to-toe screening", "Start of the shift, on admission or transfer, and by unit routine", "A quick check of every body system (Section 6.2)."],
 ["Focused assessment", "A symptom, a risk or an abnormal finding", "A full look at one system, such as the lungs (Section 6.3)."],
 ["Ongoing checks", "A client who could get worse", "The same short set of checks, at set times, compared each time (Sections 6.6 and 6.7)."]]) + '''
<h2 id="normal">What is normal for this client?</h2>
<p>A finding means little alone. Compare it in three ways: <strong>with the other side</strong> of the body, <strong>with last time</strong>, and <strong>with the client's own normal</strong>. Ask, "Is this new for you?" Ask the family too. A change from the client's own normal is often more important than whether a number is inside a textbook range.</p>
<h2 id="skin-tone">Assessing colour in every skin tone</h2>
<p>Many textbooks describe colour changes as they look on white skin only. This means that serious signs can be missed in clients with darker skin. Use good light, compare with nearby skin, look in the places listed in Table 6.3, and feel as well as look. Chart what you see, such as "lips grey", not only a label.</p>
''' + table("Table 6.3 Colour changes in different skin tones", ["Change", "Darker skin", "Lighter skin", "Best places to look"], [
 ["Cyanosis (low oxygen in the blood)", "Grey or whitish. Skin with yellow undertones can look grey-green.", "Blue or purple", "Lips, tongue, inside of the mouth, nail beds"],
 ["Pallor (loss of colour)", "Ashen grey, or yellowish on brown skin", "Pale, less pink", "Inside of the lower eyelids, mouth, palms, nail beds"],
 ["Erythema (redness from more blood flow)", "Purple or darker than nearby skin, or not visible. Feel for warmth, firmness and swelling.", "Pink or red", "The area itself, compared with nearby skin"],
 ["Jaundice (yellowing)", "May be hard to see on the skin", "Yellow or orange", "Whites of the eyes"]],
 "Based on Lapum and Hughes (2024).") + box("judge", "Finding it is only half of the skill", '''<p>An assessment helps a client only if someone acts on it. For each finding, ask: Is it new? Is it serious? Who needs to know, and how soon? Then report it with SBAR (Situation, Background, Assessment, Recommendation; Section 1.6) and chart it at the time. If you are worried and cannot say why, report that too. Section 19.1 explains how to call the rapid response team.</p>''')
