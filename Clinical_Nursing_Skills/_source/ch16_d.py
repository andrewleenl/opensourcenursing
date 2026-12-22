from common import ref, about, link

D = "https://doi.org/"

SUMMARY = '''<h2 id="takeaways">Key takeaways</h2>
<ol class="takeaways">
<li><strong>Oxygen is a medication.</strong> It needs an order or directive, and a target range with a top and a bottom.</li>
<li><strong>Targets:</strong> 92 to 96% for most adults in Alberta, and 94 to 98% in the British and American guidelines. Use <strong>88 to 92%</strong> for a client at risk of carbon dioxide retention. Follow the order.</li>
<li><strong>Change the oxygen, then stay 5 minutes.</strong> Never stop it suddenly. A rising oxygen need is an alarm.</li>
<li><strong>Simple mask: never under 5 L/min. Venturi: the flow printed on the adapter. Non-rebreather: the bag stays full.</strong></li>
<li><strong>Fire:</strong> no smoking, no vaping, no flames, no oily products.</li>
<li><strong>Sleep apnea: CPAP on for every sleep, and that includes naps.</strong> Oxygen does not replace it.</li>
<li><strong>Breathe deeply, cough, huff and walk.</strong> The incentive spirometer is a reminder, not the treatment. Treat pain first.</li>
<li><strong>Peak flow:</strong> stand, deepest breath, hard and fast, best of three, then the zones on the client's own plan.</li>
<li><strong>Suction for a reason, not by the clock.</strong> Lowest pressure that works, no suction on the way in, about 10 seconds and never over 15, then oxygen and rest.</li>
<li><strong>Tracheostomy suction:</strong> sterile, shallow first, catheter half the tube or less, extra oxygen before, no routine saline.</li>
<li><strong>Tracheostomy care:</strong> two people for the ties. Suction, oxygen, spare tubes and obturator at the bedside, always.</li>
<li><strong>Blocked tube:</strong> call, oxygen to face and neck, inner cannula out, suction catheter, cuff down.</li>
<li><strong>Chest drain:</strong> below the chest, upright, water at 2 cm. Do not clamp as a habit, and do not strip or milk.</li>
<li><strong>Sputum:</strong> from the chest, not the mouth. Rinse with water for a culture. No tap water for tuberculosis, three samples, and an N95.</li>
</ol>
'''

CASE = '''
<p class="case-intro">This case follows one client through a week in hospital. Work through the stages in order, and answer each stage's question using only what is known at that point.</p>
<h3 class="stage">Stage 1 · Monday 0815, a very good number</h3>
<p>Evangelos Pappas, 68, came up from the emergency department overnight with pneumonia. He has severe chronic obstructive pulmonary disease (COPD), and he was in hospital last winter with high carbon dioxide. His order says: oxygen, target SpO₂ 88 to 92%. He is on a simple mask at 8 L/min, and his SpO₂ is 98%. Last night he was chatty. Now he has a headache, and falls asleep in the middle of a sentence. His respirations are 12. Dana Whitecloud, a practical nursing student, is with her instructor, Mr. Ferreira.</p>
<div class="qslot" data-qids="q1"></div>
<h3 class="stage">Stage 2 · Monday 1500, six weeks of coughing</h3>
<p>Mr. Pappas is awake, and his SpO₂ is 90% on a 28% Venturi mask. His daughter visits. She says that he has coughed for six weeks, sweats at night, and has lost 6 kilograms. Last spring he shared a room with a cousin who was later treated for tuberculosis (TB). The prescriber orders sputum for TB and for a bacterial culture.</p>
<div class="qslot" data-qids="q2"></div>
<h3 class="stage">Stage 3 · Wednesday 1000, "I can't cough"</h3>
<p>All three TB smears are negative, and infection control has ended the airborne precautions. A scan now shows infected fluid around the right lung, and a chest tube was put in on Tuesday. Mr. Pappas takes small breaths and will not cough. "It is like a knife," he says, with his hand on the tube site. His pain is 7/10. His last dose of pain medication was six hours ago. He has an order for a dose every 4 hours as needed. He is alert, and his respirations are 22.</p>
<div class="qslot" data-qids="q3"></div>
<h3 class="stage">Stage 4 · Thursday 1400, the water is still</h3>
<p>The drain has given 50 to 70 mL of cloudy fluid every hour. Since he moved to his chair at 1300, it has given nothing. The water in the water seal does not move when he breathes. His respirations are 22, and his SpO₂ is 90%. He says that he feels "a bit tight".</p>
<div class="qslot" data-qids="q4"></div>
<h3 class="stage">Stage 5 · Friday 1120, a sharp tug</h3>
<p>On the way back from the bathroom, the drainage tubing catches on the bed rail and comes apart from the chest tube. The chest tube is still stitched in place. The open end lies on the blanket, and you hear air hiss in as he breathes. There was a small air leak this morning. The sterile water and padded clamps are on the bedside table.</p>
<div class="qslot" data-qids="q5"></div>
'''

Q = [
 dict(id="q1", skill=["16.2"], tag="Core", level="Analyzing", multi=False,
  stem="What should Dana and Mr. Ferreira do first?",
  opts=["Let him sleep, leave the mask on at 8 L/min, and check on him again in an hour",
        "Take the mask off and leave him on room air until his SpO₂ has come down to 90%",
        "Step the oxygen down toward 88 to 92%, stay with him, and call for urgent help",
        "Change to a non-rebreather mask at 15 L/min, and call for urgent help"],
  ans=["c"],
  rat="<strong>C is correct.</strong> He is at risk of carbon dioxide retention, his SpO₂ is above the target, and headache and sleepiness suggest that carbon dioxide is rising. Titrating to 88 to 92% lowers deaths in COPD (Austin et al., 2010). He needs a prescriber and a blood gas now. <strong>A</strong> is incorrect: 98% is above his target, and drowsiness is a danger sign. <strong>B</strong> is incorrect: stopping oxygen suddenly can make the SpO₂ fall below where it started (O'Driscoll et al., 2017). <strong>D</strong> is incorrect: he is not short of oxygen, and more would make this worse."),
 dict(id="q2", skill=["16.9"], tag="Core", level="Applying", multi=True,
  stem="Which actions are correct? Select all that apply.",
  opts=["Have him rinse his mouth with tap water before each TB sample",
        "Move him to an airborne infection isolation room before he coughs up a sample",
        "Collect three separate TB samples, at least 1 hour apart",
        "Pour the three TB samples together into one jar",
        "Wear a fit-tested N95 respirator in his room",
        "Put a sample in the specimen fridge if it must wait for more than 1 hour"],
  ans=["b", "c", "e", "f"],
  rat="<strong>B, C, E and F are correct.</strong> <strong>B</strong> and <strong>E:</strong> suspected TB needs airborne precautions: an isolation room and a fit-tested N95 for staff (Provincial Infectious Diseases Advisory Committee [PIDAC], 2025b). <strong>C:</strong> three samples can be collected on the same day, at least 1 hour apart (Behr et al., 2022). <strong>F:</strong> a sample that waits for more than 1 hour is kept at 2 to 8 °C (Public Health Ontario [PHO], 2026). <strong>A</strong> is incorrect: tap water can hold harmless relatives of TB and give a false positive (PHO, 2026). He rinses only for the bacterial culture. <strong>D</strong> is incorrect: the laboratory does not test pooled samples (PHO, 2026)."),
 dict(id="q3", skill=["16.1"], tag="Core", level="Applying", multi=False,
  stem="What should the nurse do first?",
  opts=["Give the ordered pain medication, then help him to cough with a pillow",
        "Set his incentive spirometer 500 mL higher, and ask him to use it 10 times every hour",
        "Call for an order to suction him through the nose, and clear his chest for him",
        "Tell him about the risk of pneumonia, and ask him to try one hard cough now"],
  ans=["a"],
  rat="<strong>A is correct.</strong> Pain is what stops him. The dose is available, he is alert, and his breathing rate is safe. A pillow held over the site makes the cough hurt less (MyHealth.Alberta.ca, 2026). <strong>B</strong> is incorrect: a spirometer does not work well alone, and good pain relief should go with it (Restrepo et al., 2011). <strong>C</strong> is incorrect: suction is for a client who cannot cough, not for one whose pain has not been treated. It also has real risks. <strong>D</strong> is incorrect: fear does not relieve pain, and he has already told you why he cannot cough."),
 dict(id="q4", skill=["16.8"], tag="Core", level="Applying", multi=False,
  stem="You have just checked his breathing and his breath sounds. What is the next action?",
  opts=["Squeeze and pull along the tube toward the unit to clear a clot",
        "Clamp the tube near his chest, and call for a chest X-ray",
        "Record that the lung has filled again, and plan to remove the tube",
        "Follow the tubing from his chest to the unit, and look for a kink"],
  ans=["d"],
  rat="<strong>D is correct.</strong> Drainage and tidaling stopped when he moved to the chair, so he may be sitting on the tube, or it may be kinked. Check the simple cause first. If there is no kink, call the prescriber, because the tube may be blocked. <strong>A</strong> is incorrect: this is stripping. It can create very high suction in the chest, and it has no proven benefit (Doyle &amp; McCutcheon, 2015). <strong>B</strong> is incorrect: clamping stops all drainage and can trap air (London Health Sciences Centre, 2023). <strong>C</strong> is incorrect: a lung that has filled again also stops tidaling, but steady drainage that ends suddenly points to a blockage."),
 dict(id="q5", skill=["16.8"], tag="RN", level="Analyzing", multi=False,
  stem="What should the nurse do first?",
  opts=["Phone the physician for advice before you touch the open tube",
        "Put the open end of the chest tube 2 cm under the sterile water",
        "Clamp the chest tube, and keep it clamped until the physician arrives",
        "Pull the chest tube out, and cover the hole with a dressing taped on all sides"],
  ans=["b"],
  rat="<strong>B is correct.</strong> Water over the end makes a new seal at once: air can still leave, but it cannot go in (London Health Sciences Centre, 2023). Then call for help, clean the ends and connect a new unit. <strong>A</strong> is incorrect: air can go into his chest with every breath while you talk. Make the seal first, stay with him, and then call. <strong>C</strong> is incorrect: he has an air leak. A clamp that stays on can trap air and cause a tension pneumothorax (London Health Sciences Centre, 2023). Some texts allow a clamp for a moment during the change (Doyle &amp; McCutcheon, 2015), but not a long wait. <strong>D</strong> is incorrect: the tube is still in place and he still needs it. Removing it needs an order."),
 dict(id="p1", skill=["16.2"], tag="Core", level="Applying", multi=False,
  stem="A client with no lung disease is on a simple face mask at 3 L/min. The target is 92 to 96%, and the SpO₂ is 94%. What should the nurse do?",
  opts=["Leave the mask and the flow as they are, and check the SpO₂ again at the next round",
        "Change to nasal prongs at 3 L/min, then check the SpO₂ over the next 5 minutes",
        "Add a humidifier bottle, and ask about dryness in the nose and mouth",
        "Tighten the strap, and tape over the side holes to raise the concentration"],
  ans=["b"],
  rat="<strong>B is correct.</strong> A simple mask must run at 5 L/min or more. Below that, the client breathes in carbon dioxide that stays in the mask (Alberta Health Services, 2026). At 3 L/min, nasal prongs are the right device. Watch for 5 minutes after any change (O'Driscoll et al., 2017). <strong>A</strong> is incorrect: the number is fine, but the device is not safe at this flow. <strong>C</strong> is incorrect: humidity is not needed at low flow, and it does not solve the problem. <strong>D</strong> is incorrect: the holes let carbon dioxide out."),
 dict(id="p2", skill=["16.3"], tag="Core", level="Analyzing", multi=False,
  stem="A client with asthma has a personal best peak flow of 400 L/min. Their plan has zones at 80% and 60%. Today's three blows are 210, 230 and 225 L/min. What should the nurse conclude?",
  opts=["Green zone: the three blows are close together, which shows good control",
        "Yellow zone: the average blow, 222, is more than half of the personal best",
        "No zone: the client has to repeat the test until all three blows match",
        "Red zone: the best blow, 230, is below 60% of the personal best, which is 240"],
  ans=["d"],
  rat="<strong>D is correct.</strong> Use the highest of the three, 230. Then 230 ÷ 400 = 57.5%, and 60% of 400 is 240. This is the red zone on a Canadian plan, and the client needs treatment now (Asthma Canada, n.d.). <strong>A</strong> is incorrect: close results show a steady effort, not good control. <strong>B</strong> is incorrect: use the highest, not the average (MyHealth.Alberta.ca, 2024a). Half of personal best is the limit in some other plans, not this one. <strong>C</strong> is incorrect: small differences are expected."),
 dict(id="p3", skill=["16.7"], tag="Core", level="Applying", multi=False,
  stem="An adult has a tracheostomy tube with an inside diameter of 8 mm. What is the largest suction catheter that the nurse should use?",
  opts=["12 French", "14 French", "16 French", "Any size that slides in easily"],
  ans=["a"],
  rat="<strong>A is correct.</strong> The catheter should fill no more than half of the inside of the tube (Blakeman et al., 2022). Half of 8 mm is 4 mm. One French is about 0.33 mm, so 4 mm is 12 French. The shortcut gives the same answer: 8 × 1.5 = 12. <strong>B</strong> and <strong>C</strong> are incorrect: they are about 4.7 mm and 5.3 mm wide. Air cannot get past them easily, so the suction pulls air out of the lungs. <strong>D</strong> is incorrect: a catheter can slide in and still leave too little room for air."),
 dict(id="p4", skill=["16.6"], tag="RN", level="Analyzing", multi=False,
  stem="A client with a cuffed tracheostomy suddenly cannot breathe. The upper airway is open. Help is on the way, and oxygen is on the face and the neck. The nurse takes out the inner cannula, but a suction catheter still will not pass. What is the next step?",
  opts=["Push the catheter harder until it breaks through the plug",
        "Attach a breathing bag to the tube, and squeeze it firmly",
        "Deflate the cuff, then look, listen and feel for breathing",
        "Pour 10 mL of saline into the tube, and wait for it to loosen the mucus"],
  ans=["c"],
  rat="<strong>C is correct.</strong> With the cuff down, air can pass around the tube to the mouth. Then check at the mouth and the tracheostomy again (McGrath et al., 2012). If the client is no better, a trained person removes the tube. <strong>A</strong> is incorrect: the tube may be out of the trachea, and force can injure the tissues. <strong>B</strong> is incorrect: if the tube is out of place, the bag pushes air into the neck. <strong>D</strong> is incorrect: it wastes time, and saline can lower the oxygen level (Blakeman et al., 2022)."),
 dict(id="p5", skill=["16.6"], tag="Core", level="Evaluating", multi=True,
  stem="A nurse watches a student give tracheostomy care. Which actions show safe practice? Select all that apply.",
  opts=["Cutting a gauze square to fit around the tube",
        "Having a second person hold the flange, so that the tube stays in during the tie change",
        "Taking the old ties off first, to clean the skin under them",
        "Checking that two spare tubes and the obturator are at the bedside",
        "Putting the speaking valve on while the cuff is inflated"],
  ans=["b", "d"],
  rat="<strong>B and D are correct.</strong> <strong>B:</strong> the tube can come out during a tie change, so a second person holds it (National Tracheostomy Safety Project [NTSP], 2013). <strong>D:</strong> the spare tubes and the obturator must be there before they are needed (Doyle &amp; McCutcheon, 2015). <strong>A</strong> is incorrect: loose threads can be breathed in. Use a pre-cut dressing (NTSP, 2013). <strong>C</strong> is incorrect: the new ties go on before the old ones come off (Nova Scotia Health, 2026). <strong>E</strong> is incorrect and can kill: with the cuff up, the client can breathe in but not out (Faculty of Intensive Care Medicine [FICM] &amp; Intensive Care Society, 2020)."),
 dict(id="n1", type="calc", skill=["16.2"], tag="Core", level="Applying", unit="minutes", tol=0, ans=["70"],
  stem="A client needs oxygen at 4 L/min for a trip to another building. The gauge on the E cylinder reads 1,500 psi. The agency changes a cylinder when it reaches 500 psi. The factor for an E cylinder is 0.28 L for each psi. For how many minutes can the nurse use this cylinder before it must be changed?",
  rat="<strong>70 minutes.</strong> Use only the oxygen above the change point: 1,500 − 500 = 1,000 psi. Then 1,000 × 0.28 = 280 L, and 280 L ÷ 4 L/min = 70 minutes. If you answered 105, you used the whole tank and left nothing for a delay. The factor is from the College of Respiratory Therapists of Ontario (2022). The change point of 500 psi is from Alberta Health Services (2026)."),
 dict(id="n2", type="order", skill=["16.4"], tag="Core", level="Applying",
  stem="A client who is drowsy after a seizure has saliva and blood pooling in the mouth. Oxygen is on by mask. The nurse has put on gloves, a mask and eye protection. Put the steps for Yankauer suction in order.",
  opts=["Turn the client onto their side, facing the nurse",
        "Cover the hole on the handle, and keep the tip moving for no more than 10 to 15 seconds",
        "Put the mask back on, and check the breathing and the SpO₂",
        "Set the suction, and test it with a little water",
        "Lift the mask, and slide the tip in along the cheek with the hole open"],
  ans=["a", "d", "e", "b", "c"],
  rat="<strong>The order is A, D, E, B, C.</strong> Turn the client first, so that fluid starts to run out of the mouth at once (Djärv et al., 2025). Then set and test the suction, before the tip goes in. Slide the tip along the cheek with no suction, so that it does not grab the lining or reach the back of the throat. Cover the hole for no more than 10 to 15 seconds (WA Country Health Service, 2019). Then the oxygen goes back on, and you look again to see whether it worked."),
 dict(id="n3", type="matrix", skill=["16.5"], tag="Core", level="Analyzing",
  stem="Four adults in hospital each have an order for nasopharyngeal suction as needed. What should the nurse do for each one now?",
  cols=["Suction now", "No suction; check again later", "No suction; call for advice now"],
  rows=["Wet sounds in the throat, a weak cough that does not clear, and SpO₂ 90% on 2 L/min",
        "Quiet breathing and a strong cough. The last suction was 4 hours ago",
        "Sore throat, drooling, leaning forward, and a harsh noise on breathing in",
        "Wet sounds in the throat. The nose has been bleeding since a fall on the face this morning"],
  ans=[0, 1, 2, 2],
  rat="<strong>Row 1, suction now:</strong> there is a clear sign of mucus that the client cannot move. <strong>Row 2, check again later:</strong> suction is for a reason, never by the clock. <strong>Row 3, call now:</strong> these are signs of epiglottitis. A catheter can close the airway completely, so this is an emergency. <strong>Row 4, call now:</strong> a nosebleed and a recent injury to the face are reasons to stop and have the risk weighed first (American Association for Respiratory Care, 2004)."),
 dict(id="n4", type="bowtie", skill=["16.8"], tag="RN", level="Analyzing",
  stem="A client has a chest tube for a hemothorax after a car crash. It drained 150 mL of blood an hour until 1300, and nothing since. At 1330 the blood pressure is 88/60 (it was 122/74), the pulse is 124, the respirations are 30 and the SpO₂ is 88% on 4 L/min. The breath sounds are almost gone on that side. The water seal is still. The tubing has no kinks. Choose the most likely problem, two actions to take first, and two things to watch most closely.",
  groups=[dict(label="Most likely problem", opts=["The bleeding has stopped, and the lung is full again", "The tube is blocked, and blood is pressing on the heart and lungs", "The pleural fluid drained too fast, and the lung is swollen", "The wall suction is set too high"], ans=["b"]),
          dict(label="Actions to take first", opts=["Strip the tube toward the unit", "Call the rapid response team and the surgeon", "Clamp the tube until the X-ray is done", "Raise the oxygen to reach the target", "Lift the unit to the height of the bed"], ans=["b", "d"]),
          dict(label="What to watch most closely", opts=["Blood pressure and pulse", "Peak flow", "Breathing effort and SpO₂", "Temperature"], ans=["a", "c"])],
  rat="<strong>The problem:</strong> when a tube that drains blood stops suddenly, think of a clot. Blood then collects and can cause a tension hemothorax (London Health Sciences Centre, 2023). Falling blood pressure, a fast pulse and quiet breath sounds fit this. A lung that had filled again would make the client better, not worse. Swelling after fast drainage brings cough and chest pain while fluid is flowing. High wall suction does not stop the drainage. <strong>First actions:</strong> call the rapid response team and the surgeon, because the client needs a working tube and perhaps surgery. Raise the oxygen toward the target. Stripping can create very high suction in the chest (Doyle &amp; McCutcheon, 2015), a clamp makes the pressure worse, and a raised unit lets fluid run back. <strong>Watch</strong> the blood pressure and pulse, and the breathing and SpO₂. They show how fast the pressure is rising. Peak flow and temperature do not change the next step."),
 dict(id="n5", tag="Core", level="Applying", skill=["16.2"],
  stem="A client with sleep apnea had surgery this morning, and has an opioid ordered for pain. The client is dozing with nasal prongs at 2 L/min, and the SpO₂ is 95%. The client's own CPAP machine, already checked by the agency, is in the closet. What should the nurse do?",
  opts=["Leave the client to rest, and check the SpO₂ again in 1 hour",
        "Check breathing and sedation, and help the client to put on the CPAP",
        "Raise the oxygen to 4 L/min for as long as the client is asleep",
        "Keep the CPAP in the closet until the client settles for the night"],
  ans=["b"],
  rat="<strong>B is correct.</strong> The throat can close in any sleep, and opioids make this more likely. A client who normally uses CPAP goes on using it after surgery (Holt et al., 2019). <strong>A</strong> is incorrect: with oxygen on, the SpO₂ can look good while the breathing slows and carbon dioxide rises. <strong>C</strong> is incorrect: oxygen does not replace CPAP, and it can hide the problem. <strong>D</strong> is incorrect: a nap carries the same risk as the night, and most serious events happen in the first 24 hours (Chaudhry et al., 2024)."),
]
PRACTICE_QIDS = ["p1", "n1", "p2", "n2", "n3", "p3", "p4", "p5", "n4", "n5"]

TERMS = list({
 "Acid-fast bacilli (AFB)": "Bacteria, such as the ones that cause tuberculosis, that hold on to a special stain. The name of the laboratory test for them.",
 "Air leak": "Air that gets into a chest drainage system from the lung or from a loose connection. It shows as bubbles in the water seal.",
 "Atelectasis": "Closed or collapsed air sacs in part of a lung.",
 "Carbon dioxide retention (hypercapnia)": "Too much carbon dioxide in the blood, because breathing does not clear it.",
 "Chest tube": "A tube in the pleural space that lets out air, blood or fluid.",
 "CPAP": "Continuous positive airway pressure. A machine blows air through a mask to hold the throat open during sleep.",
 "Cuff": "A small balloon near the end of a tracheostomy tube that seals the trachea.",
 "Deep suction": "Suction in which the catheter goes past the end of the tube until it touches the airway.",
 "FiO₂": "The fraction of inspired oxygen: how much of the air that a person breathes in is oxygen. Room air is 0.21, or 21%.",
 "Haldane effect": "Oxygen pushes carbon dioxide off hemoglobin and into the blood.",
 "Huff": "A long, strong breath out with the mouth open. It moves mucus with less effort than a cough.",
 "Hypoxemia": "Too little oxygen in the blood.",
 "Incentive spirometer": "A hand-held device that shows how deep a breath in is.",
 "Inner cannula": "The removable inside tube of a tracheostomy. Taking it out is the fastest way to clear a plug.",
 "Laryngectomy": "Removal of the voice box. The stoma in the neck is then the only airway.",
 "Nasopharyngeal suction": "Suction with a soft catheter through the nose to the throat. A controlled act.",
 "Non-rebreather mask": "An oxygen mask with a reservoir bag and one-way valves, for a high concentration of oxygen.",
 "Obstructive sleep apnea": "A condition in which the throat closes again and again during sleep, so that breathing stops for a short time.",
 "Obturator": "A solid guide with a rounded tip, used to put in a tracheostomy tube and then taken out at once.",
 "Peak expiratory flow (PEF)": "The fastest speed at which a person can blow air out after a full breath in.",
 "Personal best": "The client's highest peak flow over two to three weeks of good asthma control.",
 "Pleural space": "The thin, sealed gap between the lung and the chest wall.",
 "Pneumothorax": "Air in the pleural space.",
 "Shallow suction": "Suction in which the catheter goes only to the end of the tracheostomy tube.",
 "Speaking valve": "A one-way valve that lets a person with a tracheostomy breathe out through the mouth and speak. The cuff must be down.",
 "Stoma": "An opening made by surgery, here in the front of the neck.",
 "Subcutaneous emphysema": "Air under the skin. It crackles when you press on it.",
 "Tension pneumothorax": "Trapped air in the pleural space that presses on the heart and the other lung. A life-threatening emergency.",
 "Tidaling": "The rise and fall of the water in the water seal with each breath.",
 "Titration": "Changing a dose in small steps until the target is reached.",
 "Venturi mask": "A mask with an adapter that mixes air and oxygen to give a set concentration.",
 "Water seal": "The chamber with 2 cm of water that lets air leave the chest but not go back.",
}.items())

REFS = [
 'Abdo, W. F., &amp; Heunks, L. M. (2012). Oxygen-induced hypercapnia in COPD: Myths and facts. <em>Critical Care, 16</em>(5), Article 323. ' + link(D + "10.1186/cc11475"),
 'Alberta Health Services. (2026). <em>Adult oxygen management: Category 1 and 2 allied health staff</em>. ' + link("https://www.albertahealthservices.ca/assets/info/hp/edu/if-hp-edu-ahc-adult-oxygen-management-cat1-2.pdf"),
 'American Association for Respiratory Care. (2004). AARC clinical practice guideline: Nasotracheal suctioning—2004 revision &amp; update. <em>Respiratory Care, 49</em>(9), 1080–1084.',
 'Asciak, R., Bedawi, E. O., Bhatnagar, R., Clive, A. O., Hassan, M., Lloyd, H., Reddy, R., Roberts, H., &amp; Rahman, N. M. (2023). British Thoracic Society clinical statement on pleural procedures. <em>Thorax, 78</em>(Suppl 3), s43–s68. ' + link(D + "10.1136/thorax-2022-219371"),
 'Asthma Canada. (n.d.). <em>Asthma action plan</em>. Retrieved December 19, 2026, from ' + link("https://asthma.ca/get-help/living-with-asthma/asthma-action-plan/"),
 'Austin, M. A., Wills, K. E., Blizzard, L., Walters, E. H., &amp; Wood-Baker, R. (2010). Effect of high flow oxygen on mortality in chronic obstructive pulmonary disease patients in prehospital setting: Randomised controlled trial. <em>BMJ, 341</em>, Article c5462. ' + link(D + "10.1136/bmj.c5462"),
 'Bauters, T., Van Schandevyl, G., &amp; Laureys, G. (2016). Safety in the use of vaseline during oxygen therapy: The pharmacist\'s perspective. <em>International Journal of Clinical Pharmacy, 38</em>(5), 1032–1034. ' + link(D + "10.1007/s11096-016-0365-7"),
 'Behr, M. A., Lapierre, S. G., Kunimoto, D. Y., Lee, R. S., Long, R., Sekirov, I., Soualhine, H., &amp; Turenne, C. Y. (2022). Chapter 3: Diagnosis of tuberculosis disease and drug-resistant tuberculosis. <em>Canadian Journal of Respiratory, Critical Care, and Sleep Medicine, 6</em>(Suppl 1), 33–48. ' + link(D + "10.1080/24745332.2022.2035638"),
 'Blakeman, T. C., Scott, J. B., Yoder, M. A., Capellari, E., &amp; Strickland, S. L. (2022). AARC clinical practice guidelines: Artificial airway suctioning. <em>Respiratory Care, 67</em>(2), 258–271. ' + link(D + "10.4187/respcare.09548"),
 'Boden, I., Skinner, E. H., Browning, L., Reeve, J., Anderson, L., Hill, C., Robertson, I. K., Story, D., &amp; Denehy, L. (2018). Preoperative physiotherapy for the prevention of respiratory complications after upper abdominal surgery: Pragmatic, double blinded, multicentre randomised controlled trial. <em>BMJ, 360</em>, Article j5916. ' + link(D + "10.1136/bmj.j5916"),
 'Canadian Lung Association. (n.d.). <em>My asthma action plan</em>. Retrieved December 19, 2026, from ' + link("https://www.lung.ca/wp-content/uploads/2026/09/Adult-Asthma-Action-Plan-0926-1.pdf"),
 'Centre hospitalier de l\'Université de Montréal. (2025). <em>Breathing exercises after surgery</em>. ' + link("https://www.chumontreal.qc.ca/sites/default/files/2026-02/1329-1-Breathing-exercises-after-surgery.pdf"),
 'Chang, S. J., Kim, E., Kwon, Y. O., Im, H., Park, K., Kim, J., Jeong, D., Kim, D., &amp; Park, J. H. (2023). Benefits and harms of normal saline instillation before endotracheal suctioning in mechanically ventilated adult patients in intensive care units: A systematic literature review and meta-analysis. <em>Intensive and Critical Care Nursing, 78</em>, Article 103477. ' + link(D + "10.1016/j.iccn.2023.103477"),
 'Chaudhry, R. A., Zarmer, L., West, K., &amp; Chung, F. (2024). Obstructive sleep apnea and risk of postoperative complications after non-cardiac surgery. <em>Journal of Clinical Medicine, 13</em>(9), Article 2538. ' + link("https://doi.org/10.3390/jcm13092538"),
 'Chu, D. K., Kim, L. H.-Y., Young, P. J., Zamiri, N., Almenawer, S. A., Jaeschke, R., Szczeklik, W., Schünemann, H. J., Neary, J. D., &amp; Alhazzani, W. (2018). Mortality and morbidity in acutely ill adults treated with liberal versus conservative oxygen therapy (IOTA): A systematic review and meta-analysis. <em>The Lancet, 391</em>(10131), 1693–1705. ' + link(D + "10.1016/S0140-6736(18)30479-3"),
 ref("rn"), ref("scope"), ref("rpn"),
 'Chen, R., Tang, L.-h., Sun, T., Zeng, Z., Zhang, Y.-y., Ding, K., &amp; Meng, Q.-t. (2020). Mechanism and management of fentanyl-induced cough. <em>Frontiers in Pharmacology, 11</em>, Article 584177. ' + link("https://doi.org/10.3389/fphar.2020.584177"),
 'College of Respiratory Therapists of Ontario. (2010). <em>Optimizing respiratory therapy services: A continuum of care from hospital to home: A training manual for paediatrics &amp; adults</em>. ' + link("https://lhsc.on.ca/media/2363/download"),
 'College of Respiratory Therapists of Ontario. (2022). <em>Oxygen therapy clinical best practice guideline</em>. ' + link("https://www.crto.on.ca/pdf/guidelines/Oxygen_CBPG.pdf"),
 'Djärv, T., Douma, M. J., Carlson, J. N., Singletary, E. M., Berry, D. C., Bradley, R. N., Cassan, P., Chang, W.-T., Charlton, N. P., Cimpoesu, D., Goolsby, C. A., Lim, S. H., Pek, J. H., Klaassen, B., Kule, A., Laermans, J., Macneil, F., Martinez-Mejias, A., Meyran, D., . . . Williamson, F. (2025). First aid: 2025 International Liaison Committee on Resuscitation consensus on science with treatment recommendations. <em>Circulation, 152</em>(16_suppl_1), S250–S282. ' + link(D + "10.1161/cir.0000000000001358"),
 'do Nascimento Junior, P., Módolo, N. S. P., Andrade, S., Guimarães, M. M. F., Braz, L. G., &amp; El Dib, R. (2014). Incentive spirometry for prevention of postoperative pulmonary complications in upper abdominal surgery. <em>Cochrane Database of Systematic Reviews</em>, Article CD006058.pub3. ' + link(D + "10.1002/14651858.CD006058.pub3"),
 ref("bccampus"),
 'Dunn, J. L., Larocque, M., Van Dyk, D., Vides, E., Khan, F. A., Wong, T., Long, R., &amp; Alvarez, G. G. (2022). Chapter 12: An introductory guide to tuberculosis care to improve cultural competence for health care workers and public health professionals serving Indigenous Peoples of Canada. <em>Canadian Journal of Respiratory, Critical Care, and Sleep Medicine, 6</em>(Suppl 1), 184–193. ' + link(D + "10.1080/24745332.2022.2041328"),
 'Ernstmeyer, K., &amp; Christman, E. (Eds.). (2023a). Nursing responsibilities for clients with chest tube drainage systems. In <em>Nursing advanced skills</em>. WisTech Open. ' + link("https://wtcs.pressbooks.pub/nursingadvancedskills/chapter/6-3-nursing-responsibilities-for-clients-with-chest-tube-drainage-systems/"),
 'Ernstmeyer, K., &amp; Christman, E. (Eds.). (2023b). <em>Nursing skills</em> (2nd ed.). WisTech Open. ' + link("https://wtcs.pressbooks.pub/nursingskills/"),
 'Faculty of Intensive Care Medicine &amp; Intensive Care Society. (2020). <em>Guidance for: Tracheostomy care</em>. ' + link("https://www.ficm.ac.uk/sites/ficm/files/documents/2021-11/2020-08%20Tracheostomy_care_guidance_Final.pdf"),
 'Forrester, J. D. (2026, May). Hemothorax. In <em>Merck manual: Professional version</em>. Merck &amp; Co. ' + link("https://www.merckmanuals.com/en-ca/professional/injuries-poisoning/thoracic-trauma/hemothorax"),
 ref("reg275"),
 'Global Initiative for Asthma. (2026). <em>Asthma management and prevention for adults, adolescents and children 6–11 years: A summary guide for healthcare providers</em>. ' + link("https://ginasthma.org/wp-content/uploads/2026/07/GINA-Summary-Guide-2026-WEB-WMS.pdf"),
 'Health Canada. (2014). <em>Health Canada warns of fire risk to oxygen therapy patients from e-cigarettes</em> [Consumer product update]. ' + link("https://recalls-rappels.canada.ca/en/alert-recall/consumer-product-update-health-canada-warns-fire-risk-oxygen-therapy-patients"),
 'Health Canada. (2022). <em>Pulse oximeters: For health care providers</em>. Government of Canada. ' + link("https://www.canada.ca/en/health-canada/services/drugs-medical-devices/pulse-oximeters/health-care-providers.html"),
 'London Health Sciences Centre. (2023). <em>Standard of care: Respiratory monitoring</em>. Critical Care Trauma Centre. ' + link("https://www.lhsc.on.ca/critical-care-trauma-centre/standard-of-care-respiratory-monitoring"),
 'McGill University Health Centre. (2025). <em>Caring for your chest drain</em> [Patient guide]. ' + link("https://muhc.ca/sites/default/files/micro/thoracic-surgery/EN_Chest_Tubes_May_2025.pdf"),
 'McGrath, B. A., Bates, L., Atkinson, D., &amp; Moore, J. A. (2012). Multidisciplinary guidelines for the management of tracheostomy and laryngectomy airway emergencies. <em>Anaesthesia, 67</em>(9), 1025–1041. ' + link(D + "10.1111/j.1365-2044.2012.07217.x"),
 'MedlinePlus. (2026). <em>How to use your peak flow meter</em>. U.S. National Library of Medicine. ' + link("https://medlineplus.gov/ency/patientinstructions/000043.htm"),
 'MyHealth.Alberta.ca. (2024a). <em>Asthma: Measuring peak flow</em>. ' + link("https://myhealth.alberta.ca/Health/pages/conditions.aspx?hwid=aa6664"),
 'MyHealth.Alberta.ca. (2024b). <em>Learning about using an incentive spirometer</em>. ' + link("https://myhealth.alberta.ca/Health/aftercareinformation/pages/conditions.aspx?hwid=abk9577"),
 'MyHealth.Alberta.ca. (2024c). <em>Sputum culture</em>. ' + link("https://myhealth.alberta.ca/Health/pages/conditions.aspx?hwid=hw5693"),
 'MyHealth.Alberta.ca. (2026). <em>Deep breathing, coughing, and moving after surgery</em>. ' + link("https://myhealth.alberta.ca/Alberta/Pages/deep-breathing-coughing-after-surgery.aspx"),
 'Holt, N. R., Downey, G., &amp; Naughton, M. T. (2019). Perioperative considerations in the management of obstructive sleep apnoea. <em>Medical Journal of Australia, 211</em>(7), 326–332. ' + link("https://doi.org/10.5694/mja2.50326"),
 'National Tracheostomy Safety Project. (2013). <em>Comprehensive tracheostomy care</em>. ' + link("https://www.tracheostomy.org.uk/storage/files/Comprehensive%20Tracheostomy%20Care.pdf"),
 'NHS Greater Glasgow and Clyde. (2022). <em>Care of patients with a tracheostomy or laryngectomy</em> (Version 3) [Clinical guideline]. ' + link("https://rightdecisions.scot.nhs.uk/media/2668/668-care-of-patients-with-a-tracheostomy.pdf"),
 'Nova Scotia Health. (2026). <em>Tracheostomy care at home</em> [Patient and family guide]. ' + link("https://www.nshealth.ca/sites/default/files/documents/0244-2026.06.02.pdf"),
 'O\'Driscoll, B. R., Howard, L. S., Earis, J., &amp; Mak, V. (2017). British Thoracic Society guideline for oxygen use in adults in healthcare and emergency settings. <em>BMJ Open Respiratory Research, 4</em>(1), Article e000170. ' + link(D + "10.1136/bmjresp-2016-000170"),
 'Ontario Office of the Fire Marshal. (2026). Medical oxygen fire safety. In <em>Fire safety guidebook</em>. Government of Ontario. ' + link("https://www.ontario.ca/document/fire-safety-guidebook/medical-oxygen-fire-safety"),
 'Ottawa Hospital Research Institute. (n.d.). <em>RESPONSE breathing program</em>. Retrieved December 19, 2026, from ' + link("https://ohri.ca/en/aging-innovation-perioperative-medicine-and-surgery-aims/aging-innovation-perioperative-medicine"),
 'Piraino, T., Madden, M., Roberts, K. J., Lamberti, J., Ginier, E., &amp; Strickland, S. L. (2022). AARC clinical practice guideline: Management of adult patients with oxygen in the acute care setting. <em>Respiratory Care, 67</em>(1), 115–128. ' + link(D + "10.4187/respcare.09294"),
 'Provincial Infectious Diseases Advisory Committee. (2025a). <em>Best practices for the prevention of acute respiratory infection transmission in all health care settings</em> (2nd rev.). Public Health Ontario. ' + link("https://www.publichealthontario.ca/-/media/Documents/A/24/acute-respiratory-infection-transmission.pdf"),
 'Provincial Infectious Diseases Advisory Committee. (2025b). <em>Routine practices and additional precautions in all health care settings</em> (3rd ed., revised June 2025). Public Health Ontario. ' + link("https://www.publichealthontario.ca/-/media/Documents/B/2012/bp-rpap-healthcare-settings.pdf"),
 'Public Health Ontario. (2026). <em>Mycobacterium – Culture</em> [Test information]. ' + link("https://www.publichealthontario.ca/en/Laboratory-Services/Test-Information-Index/Mycobacterium-Culture"),
 'Restrepo, R. D., Wettstein, R., Wittnebel, L., &amp; Tracy, M. (2011). Incentive spirometry: 2011. <em>Respiratory Care, 56</em>(10), 1600–1604. ' + link(D + "10.4187/respcare.01471"),
 'Rocker, G. (2017). Harms of overoxygenation in patients with exacerbation of chronic obstructive pulmonary disease. <em>Canadian Medical Association Journal, 189</em>(22), E762–E763. ' + link(D + "10.1503/cmaj.170196"),
 'Royal Children\'s Hospital Melbourne. (2022). <em>Chest drain management</em> [Nursing guideline]. ' + link("https://www.rch.org.au/rchcpg/hospital_clinical_guideline_index/Chest_drain_management/"),
 'Saskatchewan Health Authority. (2026). <em>Oral suctioning</em> (CS-PIER-0355) [Patient information]. ' + link("https://www.saskhealthauthority.ca/sites/default/files/2026-05/CS-PIER-0355-Oral-Suctioning-ALS-MND.pdf"),
 'Seegobin, R. D., &amp; van Hasselt, G. L. (1984). Endotracheal cuff pressure and tracheal mucosal blood flow: Endoscopic study of effects of four large volume cuffs. <em>British Medical Journal, 288</em>(6422), 965–968. ' + link(D + "10.1136/bmj.288.6422.965"),
 'Siemieniuk, R. A. C., Chu, D. K., Kim, L. H.-Y., Güell-Rous, M.-R., Alhazzani, W., Soccal, P. M., Karanicolas, P. J., Farhoumand, P. D., Siemieniuk, J. L. K., Satia, I., Irusen, E. M., Refaat, M. M., Mikita, J. S., Smith, M., Cohen, D. N., Vandvik, P. O., Agoritsas, T., Lytvyn, L., &amp; Guyatt, G. H. (2018). Oxygen therapy for acutely ill medical patients: A clinical practice guideline. <em>BMJ, 363</em>, Article k4169. ' + link(D + "10.1136/bmj.k4169"),
 'Sjoding, M. W., Dickson, R. P., Iwashyna, T. J., Gay, S. E., &amp; Valley, T. S. (2020). Racial bias in pulse oximetry measurement. <em>New England Journal of Medicine, 383</em>(25), 2477–2478. ' + link(D + "10.1056/NEJMc2029240"),
 'Sydney Children\'s Hospitals Network. (2025). <em>Chest drains</em> (Practice guideline No. 2015-9017, Version 5.1). ' + link("https://resources.schn.health.nsw.gov.au/policies/policies/pdf/2015-9017.pdf"),
 'Unified Referral and Intake System. (2015). <em>Caring for children that require oral and/or nasal suctioning in a community program</em> (2nd ed., revised). Government of Manitoba. ' + link("https://www.edu.gov.mb.ca/k12/specedu/uris/cpg/suctioning/clinical-practice-guidelines.pdf"),
 'WA Country Health Service. (2019). <em>Airway suctioning: Clinical practice standard</em>. Government of Western Australia. ' + link("https://www.wacountry.health.wa.gov.au/~/media/WACHS/Documents/About-us/Policies/Airway-Suctioning-Clinical-Practice-Standard.pdf"),
 'Wallen, M. A., Morrison, A. L., Gillies, D., O\'Riordan, E., Bridge, C., &amp; Stoddart, F. (2004). Mediastinal chest drain clearance for cardiac surgery. <em>Cochrane Database of Systematic Reviews</em>, Article CD003042.pub2. ' + link(D + "10.1002/14651858.CD003042.pub2"),
 'Wu, H., Wu, Y., Shen, W., Shi, J., Zhu, Y., Xu, Y., Shen, H., &amp; Ding, L. (2024). Risk factor evaluation of cuff pressure of &gt;30 cmH<sub>2</sub>O to stop air leakage during mechanical ventilation: A prospective observational study. <em>Nursing Open, 11</em>(6), Article e2187. ' + link(D + "10.1002/nop2.2187"),
]
ABOUT = about(16, "Respiratory care and oxygen therapy", 14)
