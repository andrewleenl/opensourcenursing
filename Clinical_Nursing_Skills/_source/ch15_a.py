from lib import box, table
from common import outcomes

OUTCOMES = outcomes(15)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''<p>A nurse changes a dressing, and writes "wound looks good". The next nurse writes "wound looks the same". Two weeks later the wound is bigger, and nobody can say when it changed. Most harm in wound care does not come from clumsy hands. It comes from a wound that nobody measured, a piece of packing that nobody counted, or a drain that filled with air at midnight.</p>
<p>This chapter covers nine skills. The first two protect the wound from germs. The third, assessment, decides everything that follows. The rest are treatments. Related skills are in other chapters: hand hygiene and gloves (Chapter 2), skin checks and pressure injury staging (Section 4.10), pain (Chapter 7), ostomy care (Chapter 10), the wound swab (Section 11.8) and central line dressings (Section 14.11).</p>
''' + box("canada", "What has changed, and what older notes get wrong", '''<ul>
<li><strong>Most wounds do not need sterile gloves.</strong> Trials have not found more infections with clean technique (Purssell et al., 2024). Some clients and some wounds still need sterile technique. The next section shows how to choose.</li>
<li><strong>Wet-to-dry gauze is out.</strong> Pulling dry gauze off a wound tears away healthy tissue and hurts. Wounds Canada strongly discourages it (Orsted et al., 2025).</li>
<li><strong>Tap water is often fine.</strong> Trials have not shown more infections with drinkable tap water than with saline. The evidence is weak, so it is for low-risk wounds only (Fernandez et al., 2022; International Wound Infection Institute [IWII], 2025).</li>
<li><strong>Packing is loose, counted, and sometimes not needed.</strong> Small drained abscesses may heal as well without packing, and with less pain (Tecson et al., 2025).</li>
<li><strong>Suction therapy does not speed up every wound.</strong> In the largest trial of open surgical wounds, most of them on diabetic feet and legs, it did not (Arundel et al., 2025).</li></ul>''') + '''
<h2 id="law">Is this wound care a controlled act?</h2>
<p>In Ontario, a <strong>controlled act</strong> is a task that can harm people if the wrong person does it. Wound care can be one. It depends on <strong>depth</strong>. The line is the <strong>dermis</strong>, the deep layer of the skin, or the surface of a mucous membrane.</p>
''' + table("Table 15.2 Wound care and the law in Ontario", ["Wound", "Controlled act?", "What you need"], [
  ("Not below the dermis: a shallow skin tear, a scrape, a closed incision that is dry", "No", "Competence, the care plan, and agency policy. Employers often still ask for an order or protocol."),
  ("Below the dermis, or below a mucous membrane", "Yes: cleansing, soaking, irrigating, probing, debriding, packing and dressing", "In a hospital: always an order or directive. In some settings outside hospitals: an order, or a nurse who may initiate."),
  ("Sutures and staples", "They go through the dermis, and removal is not on the list that nurses may initiate", "An order or directive, in every setting"),
 ], "Sources: CNO ({y:scope}); O. Reg. 275/94, ss. 14, 15, 15.1. Deciding that a depth counts as \"below the dermis\" takes an assessment. If you are not sure, treat it as a controlled act.") + '''
<p>In some settings outside hospitals, RNs and RPNs may <strong>initiate</strong> the wound care in the second row without an order. Since July 1, 2023, the list has been the same for both (O. Reg. 275/94, ss. 15, 15.1). You may initiate only if all of these are true:</p>
<ul>
<li>You have the knowledge, skill and judgment to do the procedure, <strong>and</strong> to decide that this client's condition calls for it.</li>
<li>You have weighed the known risks and benefits, how predictable the outcome is, and whether you have the safeguards and resources to manage what might happen.</li>
<li>You accept accountability for the decision.</li>
<li>Your employer allows it. Some do not.</li></ul>
<p>A general class RN who meets the same conditions may also <em>order</em> this wound care for another nurse to do (O. Reg. 275/94, s. 15). An RPN may not. In a hospital, nurses always need an order or directive for a controlled act, because the <em>Public Hospitals Act</em> requires one (CNO, {y:scope}).</p>
<h2 id="clean-sterile">Clean or sterile technique?</h2>
<p>All wound care is <strong>aseptic</strong>: the goal is to keep germs out of the wound. There are two standards. Both need hand hygiene (Provincial Infectious Diseases Advisory Committee [PIDAC], 2014), both use new or cleaned supplies for one client only, and in both, <strong>nothing dirty touches the wound</strong>.</p>
<ul>
<li><strong>Sterile (surgical) technique:</strong> sterile gloves, sterile supplies and a sterile field.</li>
<li><strong>Clean (standard) technique:</strong> clean gloves and some clean supplies. The part that touches the wound stays sterile, and you do not touch it. This is called <strong>no-touch</strong>. In the Aseptic Non Touch Technique (ANTT) system, these parts are <em>key-parts</em>, and the wound is the <em>key-site</em> (Rowley &amp; Clare, 2019).</li></ul>
<p><strong>What the evidence shows.</strong> A review pooled nine studies of wound care. Clean technique did not lead to more infections than sterile technique (Purssell et al., 2024). Two large trials in emergency departments found the same for stitching simple cuts. In the one led from Toronto, 4.4% of cuts became infected with clean gloves, and 6.1% with sterile gloves (Perelman et al., 2004). In the other, the rates were 5.7% and 6.8% (Zwaans et al., 2022). The differences were small enough to be chance. These studies have gaps. They tell us little about clients with very weak immune systems, or about deep surgical wounds. So choose by risk.</p>
''' + table("Table 15.3 Choosing a technique by risk", ["Question", "Leans to clean, no-touch", "Leans to sterile"], [
  ("Who is the client?", "Healthy defences", "Weak immune system, steroids, chemotherapy, burns, poor circulation to the limb"),
  ("What is the wound?", "Chronic, shallow, or open with the base in view", "New incision, less than 48 hours old. Deep, into a body cavity, or with bone or tendon showing"),
  ("What will you do?", "Short and simple. Nothing sterile needs to be touched by hand", "Long or complex. You must handle a sterile part. Cutting away tissue"),
  ("Where are you?", "Home, clinic, long-term care", "Hospital, or a procedure room"),
 ], "Sources: British Columbia Provincial Nursing Skin and Wound Committee [BCPNSWC] (2015); IWII (2025); Tecson et al. (2025). Agency policy decides. If you must touch the part that goes into the wound, wear sterile gloves.") + '''
<h2 id="healing">How wounds heal</h2>
<ul>
<li><strong>Primary intention:</strong> the edges are closed with sutures, staples, strips or glue. New skin cells seal the surface in about 2 to 3 days (Tecson et al., 2025). The strength underneath takes weeks.</li>
<li><strong>Secondary intention:</strong> the wound is left open, and fills from the bottom up with <strong>granulation tissue</strong>, which is new, red, bumpy tissue.</li>
<li><strong>Tertiary intention (delayed closure):</strong> the wound is left open on purpose, often because of infection, and closed later.</li></ul>
<p>An open wound heals faster when it is <strong>moist</strong>, warm and undisturbed. New skin cells can slide across a moist surface. They have to burrow under a scab (Orsted et al., 2025). The exception is a wound that cannot heal because too little blood reaches it. That wound is kept dry (Section 15.6).</p>
''' + box("safety", "Four rules for every wound", '''<ol>
<li><strong>Treat the cause.</strong> No dressing heals a pressure injury while the client is still lying on it.</li>
<li><strong>Treat the pain first.</strong> Give the pain relief early enough to be working when you start (Chapter 7).</li>
<li><strong>Measure it, the same way every time.</strong></li>
<li><strong>Count what goes in and what comes out.</strong> Packing, foam and gauze that stay behind cause infection.</li></ol>''') + box("judge", "When the plan is not working", '''<p>Ask for a wound care nurse or the prescriber when a wound has not started to improve in 3 weeks (BCPNSWC, 2015), when it gets bigger or smells worse, when you can feel bone, or when you are not sure what you are looking at. Nurses specialized in wound, ostomy and continence (NSWOCs) work in many Ontario hospitals and in home care. RPNs consult the RN or the wound nurse when the client becomes complex, unpredictable or at high risk (CNO, {y:rpn}, {y:scope}).</p>''')
