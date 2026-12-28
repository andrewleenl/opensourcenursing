from common import ref, about, link

SUMMARY = '''<h2 id="takeaways">Key takeaways</h2>
<ol class="takeaways">
<li><strong>The safest catheter is the one that is not used.</strong> Try toileting, a scan, intermittent catheterization or an external device first.</li>
<li><strong>Every indwelling catheter needs a reason today.</strong> Ask every day, and remove it as soon as the reason ends.</li>
<li><strong>Answer the bell.</strong> Falls happen when clients cannot wait. Lock the commode, and stay with a client who is at risk.</li>
<li><strong>Pads never replace help to the toilet.</strong> New incontinence has a cause. Look for it, and scan.</li>
<li><strong>Scan before you catheterize.</strong> Aim until the bladder is centred, and follow the volumes in the order.</li>
<li><strong>Catheterization is a controlled act.</strong> In hospital it always needs an order or directive. Ask for consent, and stop when the client says stop.</li>
<li><strong>Sterile technique, smallest size, no force.</strong> Do not test the balloon. Blood at the opening or a pelvic injury means stop and call first.</li>
<li><strong>Female urethra:</strong> keep holding the labia. If the catheter goes into the vagina, leave it there as a marker and use a new one.</li>
<li><strong>Male urethra:</strong> in to the Y, see urine, then fill the balloon. Pain means stop. Return the foreskin.</li>
<li><strong>Closed, secured, below the bladder, off the floor.</strong> Soap and water is enough for daily care.</li>
<li><strong>Cloudy urine is not an infection.</strong> Symptoms are the reason to test.</li>
<li><strong>Spinal cord injury at T6 or above:</strong> a sudden headache or a raised blood pressure means sit up, loosen, and check the bladder first.</li>
<li><strong>Let the balloon empty by itself,</strong> then check that the client voids. Reassess in 4 hours.</li>
<li><strong>External sheath:</strong> measure it, leave 3 cm at the tip, never tape in a ring, and check within 30 minutes.</li>
</ol>
'''

CASE = '''
<p class="case-intro">This case follows one client over two days in an Ontario hospital. Work through the stages in order, and answer each stage's question using only what is known at that point. The unit uses the voiding plan in Section 9.8 as its medical directive.</p>
<h3 class="stage">Stage 1 · Day 1, 0800, the catheter question</h3>
<p>Ramesh Pillai, 78, had his right knee replaced yesterday morning. A 16 Fr indwelling catheter was put in before surgery. He is awake, comfortable and stable. He sat in a chair last evening. He has an enlarged prostate and takes tamsulosin. The chart does not give a current reason for the catheter. Lindiwe Moyo, RPN, asks the night nurse, who says, "It saves him getting up. He would be wet all day without it."</p>
<div class="qslot" data-qids="q1"></div>
<h3 class="stage">Stage 2 · 1000, removal</h3>
<p>Mr. Pillai meets the directive, and agrees to have the catheter out. The chart says that the balloon was filled with 10 mL. Lindiwe attaches an empty syringe to the balloon port. After a minute, 4 mL of water has run into it, and then the flow stops.</p>
<div class="qslot" data-qids="q2"></div>
<h3 class="stage">Stage 3 · 1415, the voiding check</h3>
<p>The balloon emptied fully, and the catheter came out easily at 1010. Mr. Pillai has not voided. He shifts in the chair and says that he is full and "needs to go, but nothing comes". Lindiwe has helped him to stand with his walker at the toilet, with privacy and the tap running. The bladder scan shows 455 mL and 462 mL. His last bowel movement was 4 days ago.</p>
<div class="qslot" data-qids="q3"></div>
<h3 class="stage">Stage 4 · 1440, the full bladder</h3>
<p>The RN, Catrin Vaughan, catheterizes Mr. Pillai with a 14 Fr intermittent catheter. He takes a low dose of an anticoagulant to prevent clots, so she first checks that the directive covers him and that the prescriber knows. She uses plenty of lubricant. The catheter passes easily. The urine is clear, and 500 mL has drained so far. It is still flowing. A student who is watching says, "Should we clamp it now? I was taught never to take more than 500."</p>
<div class="qslot" data-qids="q4"></div>
<h3 class="stage">Stage 5 · Day 2, 1100, cloudy urine</h3>
<p>Mr. Pillai had a bowel movement in the evening. He has voided 3 times since, and his last two scans were 70 and 55 mL. This morning his daughter Meera looks at the urinal. "It's cloudy, and it smells. He must have an infection. Can you send it to the lab?" He has no burning, urgency, pain or fever. He is alert, and his vital signs are normal.</p>
<div class="qslot" data-qids="q5"></div>
'''

Q = [
 dict(id="q1", tag="Core", level="Analyzing", skill=["9.7", "9.8"], multi=False,
  stem="What should Lindiwe do about the catheter?",
  opts=["Keep it until he can walk to the bathroom alone, and review it then",
        "Change it for a new catheter, and ask for a date to review it",
        "Remove it under the directive, and plan help to the toilet or urinal",
        "Clamp it for 2 hours at a time today, and then remove it"],
  ans=["c"],
  rat="<strong>C is correct.</strong> The reason for the catheter ended with the surgery. Being slow to move is not an accepted reason, and nurse-led removal is recommended (Patel et al., 2023; SHA, 2025). He needs a plan for getting to the toilet or using a urinal. <strong>A</strong> is incorrect: a catheter can tie him to the bed, and toileting help protects him from falls. <strong>B</strong> is incorrect: a new catheter still has no reason, and routine changes do not prevent infection. <strong>D</strong> is incorrect: clamping makes little or no difference to voiding after removal (Ellahi et al., 2021)."),
 dict(id="q2", tag="Core", level="Applying", skill=["9.8"], multi=False,
  stem="What should Lindiwe do next?",
  opts=["Reposition the syringe and the catheter, and wait longer",
        "Pull the catheter out now, with slow and steady traction",
        "Draw back firmly on the plunger to get the last 6 mL",
        "Cut the balloon port to let the water run out"],
  ans=["a"],
  rat="<strong>A is correct.</strong> Only 4 of the 10 mL has come back, so the balloon is still partly full. Moving the syringe and the catheter, then waiting, often restarts the flow (SHA, 2025). <strong>B</strong> is incorrect: pulling a partly filled balloon through the prostate would injure him. <strong>C</strong> is incorrect: strong suction can crease the balloon (Geng et al., 2024). <strong>D</strong> is incorrect: the valve is never cut, and a cut catheter can slide into the bladder."),
 dict(id="q3", tag="Core", level="Applying", skill=["9.3", "9.8"], multi=True,
  stem="Which actions fit the directive and the evidence now? Select all that apply.",
  opts=["Put the indwelling catheter back until he is ready to go home",
        "Arrange one intermittent catheterization under the directive",
        "Wait for the 1800 scan before doing anything more",
        "Ask for treatment of his constipation",
        "Press firmly on his bladder to push the urine out",
        "Keep him moving, and keep helping him to stand to void"],
  ans=["b", "d", "f"],
  rat="<strong>B, D and F are correct.</strong> He cannot void, and has more than 400 mL with symptoms. The directive calls for care of constipation, moving, and intermittent catheterization (Choosing Wisely Canada, 2019). An expert panel also supports catheterizing at 300 mL or more with symptoms (Chrouser et al., 2024). <strong>A</strong> is incorrect: intermittent catheterization comes first, and an indwelling catheter brings back the risk of infection. <strong>C</strong> is incorrect: he has symptoms, and an overstretched bladder can be damaged. <strong>E</strong> is incorrect: pressing hurts, and does not treat the cause."),
 dict(id="q4", tag="RN", level="Applying", skill=["9.4"], multi=False,
  stem="What is Catrin's best response?",
  opts=["\"Yes. Clamp it for 30 minutes to protect his blood pressure.\"",
        "\"Take the catheter out now. The rest will come when he voids.\"",
        "\"Ask the physician how much we are allowed to drain today.\"",
        "\"No. We let it drain fully, and watch how he feels.\""],
  ans=["d"],
  rat="<strong>D is correct.</strong> A review of the trials found no benefit from draining in stages: bleeding was no less common, and there was no collapse with fast drainage (Wu et al., 2022). The nurse still watches the client. <strong>A</strong> is incorrect: this is the older teaching that the evidence does not support. <strong>B</strong> is incorrect: urine left behind is the problem that she is treating. <strong>C</strong> is incorrect: the order is to empty the bladder, and nothing about him suggests a special limit."),
 dict(id="q5", tag="Core", level="Analyzing", skill=["9.7"], multi=False,
  stem="What is the best reply to Meera?",
  opts=["\"You are right. I will send a urine test and ask about an antibiotic.\"",
        "\"He has no signs of infection. We will watch for fever, pain or burning.\"",
        "\"I will dip the urine first. If it is positive, he has an infection.\"",
        "\"Cloudy urine is normal at his age. There is nothing to watch for.\""],
  ans=["b"],
  rat="<strong>B is correct.</strong> Change in how urine looks or smells, without symptoms, is not a reason to test. Offer fluids, explain the signs to look for, and check him again (Choosing Wisely Canada, 2025; Public Health Ontario, 2019). <strong>A</strong> is incorrect: treating bacteria without symptoms does not help, and can harm. <strong>C</strong> is incorrect: a dipstick is often positive in older adults without infection. <strong>D</strong> is incorrect: there <em>is</em> something to watch for. He had a catheter within the last 2 days, so fever, pain or new burning would matter."),
 dict(id="q6", tag="Core", level="Analyzing", skill=["9.7"], multi=False,
  stem="A client with a T3 spinal cord injury and an indwelling catheter has a sudden pounding headache and a flushed face. The blood pressure is 152/90. The usual is 98/60. What should the nurse do first?",
  opts=["Give acetaminophen, and take the blood pressure again in 30 minutes",
        "Lay the client flat with the legs raised, and call for help",
        "Sit the client upright, and check the catheter for a blockage",
        "Give the ordered nitrate, and then look for the cause"],
  ans=["c"],
  rat="<strong>C is correct.</strong> This is autonomic dysreflexia. Sitting up lowers the pressure, and a full bladder is the most common trigger, so the catheter is checked first (Krassioukov et al., 2021). <strong>A</strong> is incorrect: waiting risks a stroke. Pressure is checked every 1 to 2 minutes. <strong>B</strong> is incorrect: lying flat with the legs raised pushes the pressure higher. <strong>D</strong> is incorrect: drugs may be needed at 150 mmHg or above, but sitting up and removing the cause start at once, and a nitrate is dangerous after a drug such as sildenafil."),
 dict(id="q7", tag="Core", level="Applying", skill=["9.5"], multi=False,
  stem="A nurse is inserting an indwelling catheter through a female urethra. The catheter is in about 8 cm, and there is no urine. The bladder scan showed 600 mL. What should the nurse do?",
  opts=["Take it out, wipe it with antiseptic, and try a little higher",
        "Leave it there, and use a new sterile catheter above it",
        "Fill the balloon to hold it, then wait for the urine to start",
        "Advance it further until it stops or urine appears"],
  ans=["b"],
  rat="<strong>B is correct.</strong> Urine usually appears after about 5 to 7.5 cm. With a full bladder and no urine at 8 cm, the catheter is probably in the vagina. Left there, it marks the wrong opening. A new sterile catheter goes in just in front of it (SHA, 2025). <strong>A</strong> is incorrect: the catheter is contaminated, and wiping does not make it sterile. <strong>C</strong> is incorrect: a balloon is never filled before urine is seen. <strong>D</strong> is incorrect: pushing further in the vagina causes injury and will not reach the bladder."),
 dict(id="q8", tag="Core", level="Applying", skill=["9.6"], multi=False,
  stem="Urine starts to flow when a catheter has been passed 18 cm into a male urethra. Several centimetres are still outside. What is the next step?",
  opts=["Advance the catheter until the Y reaches the tip of the penis",
        "Fill the balloon with 5 mL first, and ask about pain",
        "Pull back 2 cm, and then fill the balloon slowly",
        "Fill the balloon with the full volume, then pull back until it stops"],
  ans=["a"],
  rat="<strong>A is correct.</strong> The holes are above the balloon, so urine can flow while the balloon is still in the prostate. Going in to the Y puts the balloon in the bladder (Geng et al., 2024; NSWOCC, 2024a). <strong>B</strong> and <strong>D</strong> are incorrect: filling it now could tear the urethra, and pain is a late warning. <strong>C</strong> is incorrect: pulling back moves the balloon further into the urethra."),
 dict(id="q9", tag="Core", level="Analyzing", skill=["9.7"], multi=True,
  stem="A nurse checks clients who have indwelling catheters. Which findings need to be corrected? Select all that apply.",
  opts=["The catheter is secured to the thigh with some slack",
        "The bag hangs from the raised bed rail",
        "A loop of tubing hangs lower than the bag, full of urine",
        "The bag lies on the floor beside a low bed",
        "One measuring jug is used to empty three clients' bags",
        "The tubing was disconnected and reconnected for a walk"],
  ans=["b", "c", "d", "e", "f"],
  rat="<strong>B, C, D, E and F are correct.</strong> <strong>B:</strong> a rail moves, which pulls on the catheter and can lift the bag above the bladder (SHA, 2025). <strong>C:</strong> urine that sits in a loop stops the flow and can run back. <strong>D:</strong> the bag must be off the floor. <strong>E:</strong> each client needs their own container. <strong>F:</strong> the system must stay closed, and a system that has come apart is replaced (Patel et al., 2023). <strong>A</strong> is good practice: slack stops the catheter from pulling."),
 dict(id="q10", tag="Core", level="Applying", skill=["9.9"], multi=False,
  stem="A nurse applied an external sheath catheter 30 minutes ago. The client's penis is now swollen and darker than before. What should the nurse do first?",
  opts=["Call the prescriber, and leave the sheath on until you hear back",
        "Wrap a warm cloth around the sheath to ease the swelling",
        "Loosen the leg bag straps, empty the bag, and check again",
        "Take the sheath and any tape off right away"],
  ans=["d"],
  rat="<strong>D is correct.</strong> Swelling and a dark colour mean that blood flow is blocked. The sheath must come off at once, and the client is then assessed and reported. This is why the penis is checked 15 to 30 minutes after the sheath goes on (SHA, 2025). <strong>A</strong> is incorrect: the call comes next, but the blood flow stays blocked while you wait, and that could cost the client tissue. <strong>B</strong> is incorrect: a warm cloth helps to loosen a sheath that sticks, but it does not restore the blood flow. <strong>C</strong> is incorrect: the sheath is the cause, not the leg bag."),
 dict(id="n1", type="matrix", tag="Core", level="Analyzing", skill=["9.1", "9.2"],
  stem="Which choice fits each client best? Choose one for each row.",
  rows=["Walks a few steps with one person, but gets dizzy on the long walk to the bathroom",
        "Has a new spinal injury, and is logrolled by 4 people",
        "Must stay in bed, and lifts the hips easily with no back or hip injury",
        "Is in bed on the first night after a hip repair, and cannot lift the hips"],
  cols=["Commode", "Regular bedpan", "Fracture pan"],
  ans=[0, 2, 1, 2],
  rat="<strong>Row 1:</strong> this client can get up with help, so a commode keeps them moving and shortens the walk. <strong>Row 2:</strong> a flat pan needs the least movement, and it goes into place during the logroll. <strong>Row 3:</strong> a client who can lift the hips can use a regular pan. <strong>Row 4:</strong> the flat end of a fracture pan slides under without a lift (Christianson &amp; Morris, 2024). Check the movement limits for the operation before you turn this client."),
 dict(id="n2", tag="Core", level="Applying", skill=["9.2"], multi=True,
  stem="A client with dementia and an unsteady walk is sitting on a wheeled commode. The nurse is called to another room. Which actions are right? Select all that apply.",
  opts=["Put the call bell in the client's hand, and come back in 5 minutes",
        "Stay with the client, and ask a co-worker to answer the other call",
        "Fasten a belt around the client and the commode",
        "Keep every wheel locked until the client is back in the chair",
        "Offer the client a brief in place of the commode"],
  ans=["b", "d"],
  rat="<strong>B and D are correct.</strong> Staff stay with a client who needs help on the toilet, and wheels are locked on equipment (Victoria Department of Health, 2026). <strong>A</strong> is incorrect: this client may not remember to call, and may stand up alone. <strong>C</strong> is incorrect: this is a restraint, and it can tip the commode with the client in it. <strong>E</strong> is incorrect: a brief does not replace help to the toilet (O. Reg. 246/22, s. 56)."),
 dict(id="n3", type="order", tag="Core", level="Applying", skill=["9.8"],
  stem="A nurse is removing an indwelling catheter under a directive. Put the steps in order.",
  opts=["Compare the water in the syringe with the charted volume",
        "Ask the client to breathe out, and slide the catheter out",
        "Look up the volume of the balloon",
        "Write down the time, and plan the voiding check",
        "Attach an empty syringe, and let the water flow in by itself"],
  ans=["c", "e", "a", "b", "d"],
  rat="The volume is looked up first (<strong>C</strong>), or the nurse cannot tell whether the balloon is empty. The water then flows in without suction (<strong>E</strong>), and the total is compared with the chart (<strong>A</strong>). Only then is the catheter moved (<strong>B</strong>). The time of removal starts the clock for the voiding check (<strong>D</strong>) (Choosing Wisely Canada, 2019; SHA, 2025)."),
 dict(id="n4", type="cloze", tag="Core", level="Analyzing", skill=["9.3"],
  stem="A unit's directive uses the volumes of the expert panel in Table 9.10. Complete the nurse's plan for a client who last voided 5 hours ago.",
  text="At 1300 the client has no symptoms, and the scan shows 340 mL. The nurse should [[1]]. At 1430 the client has pain and cannot void, and the scan shows 390 mL. The nurse should now [[2]].",
  drops=[["catheterize once", "insert a Foley", "help to void, then rescan"],
         ["wait for 500 mL", "catheterize once", "insert a Foley"]],
  ans=[2, 1],
  rat="<strong>Blank 1:</strong> without symptoms, the panel's limit is 500 mL, so 340 mL calls for help to void and another scan. <strong>Blank 2:</strong> with symptoms, the limit is 300 mL. The client now has pain and 390 mL, so the bladder is emptied. Intermittent catheterization is preferred to an indwelling catheter (Chrouser et al., 2024). The same volume can need a different action when the client changes."),
 dict(id="n5", type="bowtie", tag="RN", level="Analyzing", skill=["9.4"],
  stem="Read the chart entry, and complete the bow-tie.",
  data="<p><strong>1600.</strong> Client, 81, with an enlarged prostate. Passing only dribbles for 2 weeks. Creatinine 240 µmol/L. A catheter was put in at 1545, drained 1,650 mL, and was left in as urology ordered.</p><p><strong>1600 to 1700:</strong> urine 340 mL. <strong>1700 to 1800:</strong> urine 310 mL. Drinking poorly, drowsy. Blood pressure 124/70 at 1600, 102/58 at 1800. Pulse 78, now 104.</p>",
  groups=[dict(label="Actions to take", opts=["Call the prescriber now with the hourly volumes and vital signs", "Clamp the catheter for an hour to slow the urine", "Ask for orders for fluid replacement and electrolytes", "Ask the client to drink less until the urine slows"], ans=["a", "c"]),
          dict(label="Most likely problem", opts=["Catheter-associated infection", "Postobstructive diuresis", "Kidneys making too little urine", "Autonomic dysreflexia"], ans=["b"]),
          dict(label="What to monitor", opts=["Urine ketones", "Skin around the catheter", "Serum potassium and sodium", "Urine output, blood pressure and pulse"], ans=["c", "d"])],
  rat="<strong>Problem:</strong> more than 200 mL an hour for 2 hours in a row after a long blockage is postobstructive diuresis (Halbgewachs &amp; Domes, 2015). His pressure is falling and his pulse is rising, so he is already losing too much fluid. <strong>Actions:</strong> this cannot wait for the next round. He needs assessment, fluid and blood work today. Clamping fills the bladder again, and does not stop the kidneys. Drinking less makes the loss worse. <strong>Monitor:</strong> volume and salts are what he is losing. Infection, low output and dysreflexia do not fit a high output with a falling pressure."),
 dict(id="w1", tag="Core", level="Applying", multi=False, skill=["9.8"],
  stem="A client's catheter came out at 0900. The directive says to reassess 4 hours after removal, or sooner for pain or fullness. At 1100, the client has not voided, feels no fullness or pain, and has had one cup of tea. What should the nurse do?",
  opts=["Ask the prescriber for an order to put the catheter back in",
        "Offer the toilet and fluids, and reassess with a scan by 1300",
        "Catheterize once, and write down the volume that drains",
        "Report to the prescriber that the client has urinary retention"],
  ans=["b"],
  rat="<strong>B is correct.</strong> Two hours without a void is not yet a problem in a client who is comfortable and has had little to drink. The directive gives the bladder 4 hours, and the scan then shows what is in it (Choosing Wisely Canada, 2019). Check sooner if pain or fullness starts. <strong>A</strong> is incorrect: a new indwelling catheter brings back the risk of infection, with no sign that it is needed. <strong>C</strong> is incorrect: there is no scan result and no symptom that calls for a catheter. <strong>D</strong> is incorrect: nothing shows retention yet."),
 dict(id="w2", tag="Core", level="Applying", multi=False, skill=["9.4"],
  stem="A nurse is catheterizing a client for a scan of 520 mL. The client agreed to it, is alert, and understands why it is needed. With the catheter 3 cm in, the client says, \"Stop. I don't want this.\" What should the nurse do?",
  opts=["Finish quickly, because the client agreed to it before the start",
        "Hold the catheter still, and explain why it has to be done",
        "Take it out, and ask the substitute decision-maker to agree",
        "Take it out, cover the client, and ask what would help"],
  ans=["d"],
  rat="<strong>D is correct.</strong> A client can withdraw consent at any time, even halfway through (CNO, {y:consent}). The nurse stops, covers the client, and then talks about what happened and the other choices. The bladder is still full, so the nurse also tells the prescriber and keeps checking for pain. <strong>A</strong> is incorrect: the earlier consent ended when the client said stop. <strong>B</strong> is incorrect: explaining helps, but only after the catheter is out. Holding it in place carries on with something the client has refused. <strong>C</strong> is incorrect: a substitute decides only for a client who is not able to decide, and this client is able."),
]

PRACTICE_QIDS = ["q6", "q7", "q8", "q9", "q10", "n1", "n2", "n3", "n4", "n5", "w1", "w2"]

TERMS = [
 ("asymptomatic bacteriuria", "Bacteria in the urine of a person who has no symptoms of infection. It is common with a catheter, and usually is not treated."),
 ("autonomic dysreflexia", "A sudden, dangerous rise in blood pressure in a person with a spinal cord injury at T6 or above, often caused by a full bladder."),
 ("bifurcation", "The Y near the outer end of a catheter, where the balloon port and the drainage channel divide."),
 ("bladder diary", "A record of drinks, voids, leaks and urges that shows a person's pattern."),
 ("bladder scanner", "A portable ultrasound machine that estimates the volume of urine in the bladder."),
 ("catheter-associated urinary tract infection (CAUTI)", "A urinary tract infection, with symptoms, in a person who has a catheter or had one in the last 2 days."),
 ("clean technique", "Catheterization with washed hands and clean equipment, used by clients and families at home."),
 ("closed drainage system", "A catheter, tubing and bag that stay connected, so that bacteria cannot enter."),
 ("commode", "A chair with an opening in the seat and a pail underneath."),
 ("coudé catheter", "A catheter with a curved tip, used to pass an enlarged prostate."),
 ("external catheter", "A device that collects urine outside the body."),
 ("fracture pan", "A bedpan with one thin, flat end, for clients who cannot lift their hips. Also called a slipper pan."),
 ("French (Fr)", "The unit for the outside width of a catheter. 1 Fr is one third of a millimetre."),
 ("functional incontinence", "Loss of urine because the person cannot reach or use the toilet in time, although the bladder works."),
 ("indwelling catheter", "A catheter that stays in the bladder, held by a balloon. Also called a Foley catheter."),
 ("intermittent catheterization", "Putting a catheter in to empty the bladder, and then taking it out right away."),
 ("meatus", "An opening of the body. The urethral meatus is where urine leaves the body."),
 ("medical directive", "A written order in advance that lets nurses do a procedure for any client who meets set conditions."),
 ("overflow incontinence", "Dribbling from a bladder that is too full because it does not empty."),
 ("paraphimosis", "A foreskin that is stuck behind the head of the penis. It can cut off the blood supply, and is an emergency."),
 ("passive deflation", "Letting the water in a catheter balloon flow into the syringe by itself."),
 ("postobstructive diuresis", "Very large amounts of urine after a blocked bladder is drained. It can cause a dangerous loss of water and salts."),
 ("post-void residual (PVR)", "The urine left in the bladder right after voiding."),
 ("prompted voiding", "Regularly asking a person if they need the toilet, helping them to go, and praising success."),
 ("suprapubic catheter", "A catheter that enters the bladder through the wall of the lower abdomen."),
 ("trial of void (TOV)", "Removing a catheter and checking whether the person can empty the bladder."),
 ("urinary retention", "Not being able to empty the bladder, fully or at all."),
]

NSW = "Nurses Specialized in Wound, Ostomy and Continence Canada"
SHAD = "https://documentfinder.saskhealthauthority.ca/en/permalink/policies"

REFS = [
 ref("rn"), ref("scope"), ref("rpn"), ref("consent"), ref("reg275"),
 'Agency for Healthcare Research and Quality. (2020). Appendix C. Sample bladder scan policy. In <em>Toolkit for reducing catheter-associated urinary tract infections in hospital units: Implementation guide</em>. ' + link("https://www.ahrq.gov/hai/cauti-tools/impl-guide/implementation-guide-appendix-c.html"),
 'Alberta Health Services. (2020). <em>Urinary drainage bags: Home living, supportive living, long-term care</em> [Information sheet]. ' + link("https://www.albertahealthservices.ca/assets/healthinfo/ipc/hi-ipc-cchss-clean-drainage-bag-cc.pdf"),
 'Bauer, S. B., Nijman, R. J. M., Drzewiecki, B. A., Sillen, U., &amp; Hoebeke, P. (2015). International Children\'s Continence Society standardization report on urodynamic studies of the lower urinary tract in children. <em>Neurourology and Urodynamics, 34</em>(7), 640–647. ' + link("https://doi.org/10.1002/nau.22783"),
 'Becton Dickinson. (2024). <em>BD PureWick urine collection system: Directions for use</em> (BD-96202). ' + link("https://pages.bd.com/rs/825-YNO-689/images/BD%20PureWick%E2%84%A2%20Urine%20Collection%20System%20Directions%20for%20Use.pdf?version=0"),
 'Calpe-Damians, N., Wennberg-Capellades, L., Ventura-Rosado, A., Gonzalez-Engroba, R., Enríquez-Pérez, N., Vicario-Martos, C., Roldos-Gales, A., Guri-López, T., Rafart-Aguado, S., Ramírez-Ramon, A., &amp; Llauradó-Serra, M. (2024). Effectiveness and safety of a simple catheter securement device aimed at preventing catheter-associated urinary tract infection in intensive care unit patients: A randomized controlled trial. <em>Nursing in Critical Care, 29</em>(6), 1788–1798. ' + link("https://doi.org/10.1111/nicc.13111"),
 'Campeau, L., Shamout, S., Baverstock, R. J., Carlson, K. V., Elterman, D. S., Hickling, D. R., Steele, S. S., &amp; Welk, B. (2020). Canadian Urological Association best practice report: Catheter use. <em>Canadian Urological Association Journal, 14</em>(7), E281–E289. ' + link("https://doi.org/10.5489/cuaj.6697"),
 'Canadian Red Cross. (2011). <em>Commode: Stationary and wheeled</em> [Instructions]. ' + link("https://cdn.redcross.ca/prodmedia/crc/documents/How-We-Help/Community-Health-Services-in-Canada/Instructions-for-care-and-use-of-a-commode-stationary-or-wheeled.pdf"),
 'Choosing Wisely Canada. (2019). <em>Lose the tube: A toolkit for appropriate use of urinary catheters in hospitals</em> (Version 1.3). ' + link("https://choosingwiselycanada.org/wp-content/uploads/2017/07/CWC_Urinary-Catheter_Toolkit_All_v1.2_2017-07-12.pdf"),
 'Choosing Wisely Canada. (2025). <em>Long-term care: Recommendations</em>. ' + link("https://choosingwiselycanada.org/recommendation/long-term-care/"),
 'Christianson, T. M., &amp; Morris, K. (2024). <em>Personal care skills for health care assistants</em> (2nd ed.). BCcampus. ' + link("https://opentextbc.ca/hcalabtheoryandpractice/"),
 'Chrouser, K., Fowler, K. E., Mann, J. D., Quinn, M., Ameling, J., Hendren, S., Krapohl, G., Skolarus, T. A., Bernstein, S. J., &amp; Meddings, J. (2024). Urinary retention evaluation and catheterization algorithm for adult inpatients. <em>JAMA Network Open, 7</em>(7), Article e2422281. ' + link("https://doi.org/10.1001/jamanetworkopen.2024.22281"),
 'Controlled Acts, O. Reg. 107/96. (1996). Under <em>Regulated Health Professions Act, 1991</em>, S.O. 1991, c. 18. ' + link("https://www.ontario.ca/laws/regulation/960107"),
 'Ellahi, A., Stewart, F., Kidd, E. A., Griffiths, R., Fernandez, R., &amp; Omar, M. I. (2021). Strategies for the removal of short-term indwelling urethral catheters in adults. <em>Cochrane Database of Systematic Reviews, 2021</em>(6), Article CD004011. ' + link("https://doi.org/10.1002/14651858.CD004011.pub4"),
 'European Association of Urology Nurses. (2024). <em>Urethral intermittent catheterisation in adults</em> [Guideline]. ' + link("https://nurses.uroweb.org/guidelines/urethral-intermittent-catheterisation-in-adults"),
 'Eustice, S., Roe, B., &amp; Paterson, J. (2000). Prompted voiding for the management of urinary incontinence in adults. <em>Cochrane Database of Systematic Reviews, 2000</em>(2), Article CD002113. ' + link("https://doi.org/10.1002/14651858.CD002113"),
 'Fasugba, O., Koerner, J., Mitchell, B. G., &amp; Gardner, A. (2017). Systematic review and meta-analysis of the effectiveness of antiseptic agents for meatal cleaning in the prevention of catheter-associated urinary tract infections. <em>Journal of Hospital Infection, 95</em>(3), 233–242. ' + link("https://doi.org/10.1016/j.jhin.2016.10.025"),
 'Forest-Lalande, L., Parsons, L., McPhee, S., Kuhnke, J. L., Hoover, J., Lillington, T., &amp; Dann, L. J. (2025). Best practice recommendations for the prevention and management of moisture-associated skin damage. In J. L. Kuhnke, C. A. Burrows, R. M. Evans, H. L. Orsted, &amp; S. Rosenthal (Eds.), <em>Best practice recommendations for skin health and wound management 2025</em>. Wounds Canada. ' + link("https://doi.org/10.56885/JWRY3671"),
 'General, O. Reg. 246/22. (2022). Under <em>Fixing Long-Term Care Act, 2021</em>, S.O. 2021, c. 39, Sched. 1. ' + link("https://www.ontario.ca/laws/regulation/220246"),
 'Geng, V., Lurvink, H., Pearce, I., &amp; Vahr Lauridsen, S. (2024). <em>Indwelling catheterisation in adults: Urethral and suprapubic</em>. European Association of Urology Nurses. ' + link("https://nurses.uroweb.org/guidelines/indwelling-catheterisation-in-adults-urethral-and-suprapubic"),
 'Halbgewachs, C., &amp; Domes, T. (2015). Postobstructive diuresis: Pay close attention to urinary retention. <em>Canadian Family Physician, 61</em>(2), 137–142. ' + link("https://pmc.ncbi.nlm.nih.gov/articles/PMC4325860/"),
 'Jackson, Q., Yedlinsky, N. T., &amp; Gray, M. (2024). Lifelong care of patients after gender-affirming surgery. <em>American Family Physician, 109</em>(6), 560–565. ' + link("https://www.aafp.org/afp/2024/0600/gender-affirming-surgery"),
 'Knisely, T. (2025). Urethral injury resulting in hypovolemic shock following traumatic Foley catheter removal. <em>Spartan Medical Research Journal, 10</em>(2), 96. ' + link("https://doi.org/10.51894/001c.144542"),
 'Krassioukov, A., Linsenmeyer, T. A., Beck, L. A., Elliott, S., Gorman, P., Kirshblum, S., Vogel, L., Wecht, J., &amp; Clay, S. (2021). Evaluation and management of autonomic dysreflexia and other autonomic dysfunctions: Preventing the highs and lows. <em>Topics in Spinal Cord Injury Rehabilitation, 27</em>(2), 225–290. ' + link("https://doi.org/10.46292/sci2702-225"),
 'Leslie, S. W., Sajjad, H., &amp; Sharma, S. (2026). Prevention of inappropriate self-extraction of Foley catheters. In <em>StatPearls</em>. StatPearls Publishing. ' + link("https://www.ncbi.nlm.nih.gov/books/NBK482270/"),
 'London Health Sciences Centre. (2023). <em>Standards for fluid balance monitoring</em>. Critical Care Trauma Centre. ' + link("https://www.lhsc.on.ca/critical-care-trauma-centre/standards-for-fluid-balance-monitoring"),
 'Mackenzie Health. (2023). <em>Adult in-patient in and out bladder catheterization post bladder scan medical directive</em>. ' + link("https://www.ppno.ca/wp-content/uploads/2023/05/Adult-In-Patient-In-and-Out-Bladder-Catheterization-Post-Bladder-Scan-Medical-Directive.pdf"),
 'Meneses, V., Parenti, S., Burns, H., &amp; Adams, R. (2020). Latex allergy guidelines for people with spina bifida. <em>Journal of Pediatric Rehabilitation Medicine, 13</em>(4), 601–609. ' + link("https://doi.org/10.3233/PRM-200741"),
 'Mitchell, B., Curryer, C., Holliday, E., Rickard, C. M., &amp; Fasugba, O. (2021). Effectiveness of meatal cleaning in the prevention of catheter-associated urinary tract infections and bacteriuria: An updated systematic review and meta-analysis. <em>BMJ Open, 11</em>(6), Article e046817. ' + link("https://doi.org/10.1136/bmjopen-2020-046817"),
 'Nova Scotia Health. (2026). <em>Clinical practice supports: Nursing skills and procedures: Urinary catheters</em>. ' + link("https://library.nshealth.ca/Clinical-Practice-Nursing/Urinary-Catheters"),
 NSW + ', Canadian Nurse Continence Advisors, Urology Nurses of Canada, &amp; Infection Prevention and Control Canada. (2020). <em>Clean intermittent urethral catheterization in adults: Canadian best practice recommendations for nurses</em>. ' + link("https://ipac-canada.org/wp-content/uploads/2025/03/Clean-Intermittent-Urethral-Catheterization-Adults-for-Nurses-BPR-May2020.pdf"),
 NSW + '. (2024a). <em>Adult indwelling urinary catheter decision aid</em>. ' + link("https://www.nswoc.ca/_files/ugd/9d080f_5926d2d98eec4995ac82564617c7d4cf.pdf"),
 NSW + '. (2024b). <em>Adult intermittent urinary catheter decision aid</em>. ' + link("https://www.nswoc.ca/_files/ugd/9d080f_52e190f798d84d7a922418a05f8964b3.pdf"),
 NSW + '. (2024c). <em>Paediatric indwelling urinary catheter decision aid</em>. ' + link("https://www.nswoc.ca/_files/ugd/9d080f_22b9dce3ae9147b193539fa8f5f37f77.pdf"),
 'Open Resources for Nursing. (2024). <em>Nursing fundamentals</em> (2nd ed.). WisTech Open. ' + link("https://wtcs.pressbooks.pub/nursingfundamentals/"),
 'Patel, P. K., Advani, S. D., Kofman, A. D., Lo, E., Maragakis, L. L., Pegues, D. A., Pettis, A. M., Saint, S., Trautner, B., Yokoe, D. S., &amp; Meddings, J. (2023). Strategies to prevent catheter-associated urinary tract infections in acute-care hospitals: 2022 update. <em>Infection Control &amp; Hospital Epidemiology, 44</em>(8), 1209–1231. ' + link("https://doi.org/10.1017/ice.2023.137"),
 'Prieto, J. A., Murphy, C. L., Stewart, F., &amp; Fader, M. (2021). Intermittent catheter techniques, strategies and designs for managing long-term bladder conditions. <em>Cochrane Database of Systematic Reviews, 2021</em>(10), Article CD006008. ' + link("https://doi.org/10.1002/14651858.CD006008.pub5"),
 'Provincial Infectious Diseases Advisory Committee. (2025). <em>Routine practices and additional precautions in all health care settings</em> (3rd ed., 4th revision). Public Health Ontario. ' + link("https://www.publichealthontario.ca/-/media/Documents/B/2012/bp-rpap-healthcare-settings.pdf"),
 'Provincial Workplace Safety and Health Working Group. (2019). <em>Safe work procedure: Log roll for spinal precautions on bed or stretcher</em>. Winnipeg Regional Health Authority. ' + link("https://professionals.wrha.mb.ca/old/professionals/safety/files/PWSHWG/LogRollForSpinalPrecautionsOnBedOrStretcher.pdf"),
 'Pryor, N., Wang, J., Young, J., Townsend, W., Ameling, J., Henderson, J., &amp; Meddings, J. (2024). Clinical outcomes of female external urine wicking devices as alternatives to indwelling catheters: A systematic review and meta-analysis. <em>Infection Control &amp; Hospital Epidemiology, 45</em>(9), 1121–1129. ' + link("https://doi.org/10.1017/ice.2024.73"),
 'Public Health Agency of Canada. (2013). <em>Routine practices and additional precautions for preventing the transmission of infection in healthcare settings</em>. ' + link("https://www.canada.ca/en/public-health/services/publications/diseases-conditions/routine-practices-precautions-healthcare-associated-infections/part-b.html"),
 'Public Health Ontario. (2019). <em>Urinary tract infection (UTI) program: Asymptomatic bacteriuria</em> (1st revision). ' + link("https://www.publichealthontario.ca/-/media/Documents/U/2018/uti-asymptomatic-bacteriuria.pdf"),
 'Public Services Health and Safety Association. (2008). <em>Optimizing your safe client handling program: Appendices</em>. ' + link("https://www.msdprevention.com/sites/default/files/2024-03/Client%20Handling%20Appendices%20PDF%20FINAL.pdf"),
 'Royal Hospital for Women. (2024). <em>Bladder scanner continence assessment in urinary retention and management</em> (RHW CLIN080). South Eastern Sydney Local Health District. ' + link("https://www.seslhd.health.nsw.gov.au/sites/default/files/documents/RHW-CLIN080-BladderScannerContinenceAssessmentInUrinaryRetentionManagement.pdf"),
 'Saint, S., Kaufman, S. R., Rogers, M. A. M., Baker, P. D., Ossenkop, K., &amp; Lipsky, B. A. (2006). Condom versus indwelling urinary catheters: A randomized trial. <em>Journal of the American Geriatrics Society, 54</em>(7), 1055–1061. ' + link("https://doi.org/10.1111/j.1532-5415.2006.00785.x"),
 'Saskatchewan Health Authority. (2025). <em>Urinary catheterization</em> (Clinical procedure CS-CP-0023). ' + link(SHAD + "10848"),
 'Saskatchewan Health Authority. (2026). <em>Suprapubic catheter care</em> (Clinical procedure CS-CP-0083). ' + link(SHAD + "10989"),
 'Schachter, C. L., Stalker, C. A., Teram, E., Lasiuk, G. C., &amp; Danilkewich, A. (2009). <em>Handbook on sensitive practice for health care practitioners: Lessons from adult survivors of childhood sexual abuse</em>. Public Health Agency of Canada. ' + link("https://cdho.org/wp-content/uploads/2023/07/sensitivepractice.pdf"),
 'Shepherd, A. J., Mackay, W. G., &amp; Hagen, S. (2017). Washout policies in long-term indwelling urinary catheterisation in adults. <em>Cochrane Database of Systematic Reviews, 2017</em>(3), Article CD004012. ' + link("https://doi.org/10.1002/14651858.CD004012.pub5"),
 'Victoria Department of Health. (2026). <em>Falls</em> [Older people in hospital]. State Government of Victoria. ' + link("https://www.health.vic.gov.au/older-people-in-hospital/falls-mobility-and-self-care/falls"),
 'WorkSafeNB. (n.d.). <em>Practical techniques for client handling: Turning client to side</em>. Retrieved December 27, 2026, from ' + link("https://www.worksafenb.ca/media/60403/turning-client-to-side.pdf"),
 'Wu, M.-Y., Chang, J.-R., Lee, Y.-K., Lin, P.-C., &amp; Tsai, T.-Y. (2022). The effect and safety of rapid and gradual urinary decompression in urine retention: A systematic review and meta-analysis. <em>Medicina, 58</em>(10), Article 1441. ' + link("https://doi.org/10.3390/medicina58101441"),
 'Zou, M., Lu, R., Jiang, Y., Liu, P., Tian, B., Liang, Y., Wang, X., &amp; Jiang, L. (2023). Association between toileting and falls in older adults admitted to the emergency department and hospitalised: A cross-sectional study. <em>BMJ Open, 13</em>(6), Article e065544. ' + link("https://doi.org/10.1136/bmjopen-2022-065544"),
 'European Association of Urology Nurses. (2016). <em>Male external catheters in adults: Urinary catheter management</em> [Guideline]. ' + link("https://nurses.uroweb.org/guidelines/male-external-catheters-in-adults-urinary-catheter-management"),
 'Hamilton Health Sciences. (2018). <em>Working with you to reduce the risk of falls while in the hospital</em> (PD 5371). ' + link("https://www.hamiltonhealthsciences.ca/wp-content/uploads/2019/08/FallsTipsReducingRiskPORTRAIT-trh.pdf"),
]

ABOUT = about(9, "Urinary elimination and catheterization", 11)
