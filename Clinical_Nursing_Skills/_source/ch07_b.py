from lib import steps, box, table, doc, sbar, skill_open

ASPMN = "Herr et al. (2024)"
ORN = "Ernstmeyer &amp; Christman (2024)"

PAIN = skill_open('''<p>A pain assessment finds out what the client feels, what may be causing it, and what it stops them from doing. It also gives you a starting point, so that you can tell whether your care helped. Assess pain on admission, with each set of routine checks, before and after a painful procedure, whenever the client reports pain, and after every treatment for pain.</p>''',
 "pain assessment", '''<p>Assessing pain is not a controlled act. RNs and RPNs both do it without an order. An unregulated care provider who hears about pain tells the nurse, and the nurse does the assessment. A student assesses pain under supervision, and reports to the nurse right away. Your employer chooses which scales are used and how often pain is checked. Medications for pain need an order or other authority (Chapter 12).</p>''',
 ["The pain scale that your agency uses, in the client's language if there is one", "Interpreter service, hearing aids and glasses, if needed", "Watch with a second hand", "Gloves, if you will touch an area that is not intact", "The client's chart: last pain scores, last doses, allergies and the pain plan"]) + '''
<h2 id="{ID}-scales">Choosing a scale</h2>
<p>There is no test that measures pain objectively (Herr et al., 2024). What the client tells you is the best information there is. Table 7.2 shows where to start, and Table 7.3 compares the common scales.</p>
{{tab:which_scale}}
''' + table("Table 7.3 Common pain scales and how they work", ["Scale", "Who it is for", "How it works", "Watch for"], [
  ("Numeric rating scale (NRS)", "Most adults and older children who can use numbers", "The client picks a number from 0 (no pain) to 10 (worst pain you can imagine). It works well in most settings (Hjermstad et al., 2011).", "Some clients cannot turn pain into a number. Offer words: none, mild, moderate, severe."),
  ("Faces Pain Scale-Revised", "Children from about 4 or 5 years of age (Hicks et al., 2001)", "The child points to one of six faces that shows how much they hurt.", "The child chooses, not you. Do not match the child's own face to the pictures."),
  ("FLACC: Face, Legs, Activity, Cry, Consolability", "Children from 2 months to 7 years who cannot report (Merkel et al., 1997)", "You watch the child and give 0, 1 or 2 for each of the five parts. The total is 0 to 10.", "The revised version adds a child's own pain behaviours, described by parents, for children with cognitive impairment (Malviya et al., 2006)."),
  ("PAINAD: Pain Assessment in Advanced Dementia", "Adults with advanced dementia who cannot report (Warden et al., 2003)", "You watch breathing, sounds, face, body language and how easily the person is comforted. Each scores 0, 1 or 2. The total is 0 to 10.", "Fear, hunger or a full bladder can also raise the score. Look for the cause."),
 ], "A behaviour score of 6 is not the same as a client saying 6. Use each scale to follow one client over time. The scales are described here in our own words. Use your agency's approved copy at the bedside.") + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 7.4 Assessing pain (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Read the chart: diagnosis, recent surgery, last pain score, last pain medication and its effect, and the scale used before.", "You need to know what is expected for this client, and what has changed.", "Standard nursing practice"),
  (True, "<strong>Ask the client about pain first, and accept the answer.</strong> Use their words: \"sore\", \"ache\", \"pressure\". Use a trained interpreter if you need one.", "Pain is personal, and the report should be respected. Some clients say no to \"pain\" but yes to \"discomfort\".", "Raja et al. (2020); " + ASPMN),
  (True, "<strong>If the pain is new, sudden, severe or different, or the client looks unwell, stop here and think of a complication first.</strong> Check the client and report now. Finish the assessment when help is on the way.", "Pain that you did not expect can mean bleeding, a leak, a blocked vessel or pressure inside a limb (Section 6.7). Chest pain can be a heart attack. A full history can wait. More medication alone would hide the problem.", "NYSORA (n.d.); British Orthopaedic Association (2025); Heart and Stroke Foundation of Canada (n.d.)"),
  (False, "Choose a validated scale that fits the client's age, thinking and language. Use the same one each time.", "Scores from different scales cannot be compared.", ASPMN + "; Hjermstad et al. (2011)"),
  (False, "Score the pain at rest, and again with movement, such as a deep breath, a cough or sitting up (Table 7.5).", "Pain that is low at rest can still stop a client from coughing and walking.", "Hospital for Sick Children (2025)"),
  (False, "Ask the rest of the story, with the PQRSTU questions in Table 7.6.", "The number tells you how much. These questions tell you what kind, and why.", ORN),
  (True, "<strong>If the client cannot report, look for causes of pain, then watch for pain behaviour</strong> with FLACC, PAINAD or your unit's tool. Watch during care as well as at rest. Ask the family what is usual.", "Being unable to speak does not mean being free of pain. Families often see small changes first.", ASPMN + "; Raja et al. (2020); Merkel et al. (1997); Warden et al. (2003)"),
  (False, "Do not use vital signs to prove or rule out pain. Record them, but let the client's report and behaviour guide you.", "Pain scores show no useful link to heart rate or blood pressure. In intensive care, changes are only a cue to look more closely.", "Lord &amp; Woollard (2011); Arbour &amp; Gélinas (2010)"),
  (False, "Look at and gently feel the area, with consent. Check the edges of dressings and casts, and the skin under tubing. Do not lift a new surgical dressing unless the order or policy allows it.", "You may find a cause that you can fix, such as a tight dressing or a full bladder.", "Standard nursing practice"),
  (False, "Ask what level of pain would let the client do what matters to them: \"What would you need it to be, to walk to the bathroom?\" Record it as the comfort-function goal.", "Zero may not be possible. A goal tied to activity shows whether the plan is working.", ORN),
  (False, "Act on the score, then check again with the same scale when the treatment should be working best, and within 1 hour. For an opioid, see Table 7.20.", "An untreated score helps no one. The second score shows whether the treatment worked.", ORN + "; agency policy"),
  (False, "Complete your after-care routine (Section 1.1). Chart the score, the scale, what you did and the result.", "The next nurse needs to see the trend.", "CNO ({y:documentation})"),
 ]) + '''
<p>How much of a drop matters? In studies of chronic pain, a fall of about 2 points, or about 30%, was the change that clients called meaningful (Farrar et al., 2001). The client's goal still comes first.</p>
{{tab:numeric_line}}
<h2 id="{ID}-pqrstu">Asking about the whole pain</h2>
<p><strong>Acute pain</strong> is a warning, and usually settles as the body heals. <strong>Chronic pain</strong> lasts for more than 3 months, and can go on after the tissue has healed (Canadian Pain Task Force, 2021). Pain from injured skin, muscle or bone is often sharp or aching. <strong>Nerve (neuropathic) pain</strong> burns, or feels like pins and needles. Common pain medications may not help it, so tell the prescriber (Ernstmeyer &amp; Christman, 2024).</p>
''' + table("Table 7.6 PQRSTU questions for pain", ["Letter", "Ask", "Example of an answer that changes your care"], [
  ("P: provokes, palliates", "What brings it on? What eases it or makes it worse?", "\"It stops if I sit forward.\""),
  ("Q: quality", "What does it feel like?", "\"Burning, like pins and needles\" can point to nerve pain."),
  ("R: region, radiation", "Show me where. Does it go anywhere else?", "Pain in the left arm or jaw may come from the heart (<a href=\"#fig-referred\">{{ref:referred}}</a>)."),
  ("S: severity", "How bad is it now, at rest and when you move? What is it at its worst?", "\"2 in bed, 8 when I cough.\""),
  ("T: timing, treatment", "When did it start? Does it come and go? What have you tried?", "\"It wakes me an hour before the next pill.\""),
  ("U: understanding", "What do you think is causing it? What does it stop you from doing?", "\"I am afraid my stitches will break.\""),
 ], "Adapted in our own words from Ernstmeyer &amp; Christman (2024).") + '''
{{fig:referred}}
''' + box("life", "pain at every age", '''<ul>
<li><strong>Newborns and infants</strong> feel pain. Use the tool that your unit uses for newborns, such as the Premature Infant Pain Profile-Revised (PIPP-R) (Campbell-Yeo et al., 2024). FLACC starts at 2 months.</li>
<li><strong>Children:</strong> use the family's word for pain ("owie", "bobo"). Ask a child about 4 or 5 years and older to choose a face, and older children to choose a number. A quiet child may still hurt. In talks with First Nations youth aged 8 to 17, many spoke about physical pain, but showed emotional pain mostly in their paintings (Latimer et al., 2018). Offer drawing, and give time.</li>
<li><strong>Older adults</strong> may expect pain with age and not mention it. Ask directly, and allow time. Many people with mild or moderate dementia can still answer a simple question.</li>
<li><strong>Clients with advanced dementia:</strong> a sudden change, such as refusing care, hitting out or not eating, may be pain. Look for a cause before you call it behaviour.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Report now:</strong> new chest pain; sudden severe pain; pain with a rigid abdomen, a cold or numb limb, or a change in alertness.</li>
<li><strong>Report soon:</strong> pain above the client's goal after treatment, pain that stops the client from coughing, walking or sleeping, or a new kind of pain.</li></ul>
''' + sbar("This is Sukhi, RPN on 4 West. Eileen Gallagher's pain is not controlled.", "She is 88, has advanced dementia, and had a hip repair 2 days ago. She has acetaminophen 4 times a day and nothing else ordered. She cannot answer questions.",
 "Her PAINAD was 2 at rest, but 7 when we turned her: she grimaced, moaned and pushed us away. The leg is warm, with normal pulses. The dressing is dry. One hour after acetaminophen it is still 6 with turning.", "I would like you to review her pain orders now, please. Can we have something to give before we turn her and before physiotherapy?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-11-12 0915 At 0905, unable to self-report, PAINAD 2 at rest, 7 with turning (grimacing, moaning, pushing away). R hip dressing dry and intact, R foot warm, pulses present. Acetaminophen 650 mg PO given 0910 as ordered. Repositioned on L side, pillow between knees. ——— S. Dhaliwal, RPN") + "\n" + doc("2026-11-12 1020 At 1010, PAINAD 6 with turning. Dr. Delgado notified 1015, orders received. ——— S. Dhaliwal, RPN")
