from lib import box, table
from common import outcomes

OUTCOMES = outcomes(11)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''<p>A laboratory can only test what it receives. If the specimen is from the wrong person, the wrong place or the wrong time, the machine will still print a neat, confident number, and somebody will act on it. This chapter is about the part that the laboratory cannot fix: what happens at the bedside.</p>
<p>It covers eight skills. Two are <strong>point-of-care tests</strong>, which you do beside the client with a device made for that use: blood glucose and the urine test strip. The other six collect a specimen for the laboratory. Two related skills are in other chapters: drawing blood from a vein (Section 14.2) and sputum, including sputum for tuberculosis (Section 16.9).</p>
''' + box("canada", "What has changed, and what older notes get wrong", '''<ul>
<li><strong>Colon cancer screening starts at 45.</strong> Since July 1, 2026, Ontario offers the home stool test to people aged 45 to 74, not 50 to 74. It takes one sample, with no change to food or medications (Government of Ontario, 2026).</li>
<li><strong>Do not dip urine to look for a bladder infection in long-term care.</strong> Choosing Wisely Canada tells homes not to buy the strips at all (Choosing Wisely Canada, n.d.). Section 11.2 explains why.</li>
<li><strong>There is no "test of cure" for <em>Clostridioides difficile</em>.</strong> The laboratory rejects it (Public Health Ontario [PHO], 2026a).</li>
<li><strong>Never swab pus.</strong> Clean the wound first, and then swab the cleanest part of the wound bed (International Wound Infection Institute [IWII], 2022).</li>
<li><strong>Many nasopharyngeal swabs do not go far enough.</strong> A review of Canadian instructions found that only 3 of 13 provinces and territories described a depth that reliably reaches the nasopharynx (Hiebert et al., 2021).</li>
<li><strong>Washed hands matter more than which drop of blood you use</strong> for a glucose test (Hortensius et al., 2011).</li>
</ul>''') + '''
<h2 id="who-may">Who may collect, and who may order</h2>
<p>These are two different questions. The first is about your hands. The second is about the requisition, the form that asks the laboratory to do a test.</p>
''' + table("Table 11.2 Specimen collection and the law in Ontario", ["Collection", "Controlled act?", "What you need"], [
  ("Urine (voided), stool that has been passed, throat swab, swab of the front of the nose", "No", "Competence, and a reason to collect"),
  ("Urine from a catheter port", "No. Nothing new enters the body.", "Competence, and a reason to collect"),
  ("Nasopharyngeal swab", "Yes: an instrument goes beyond the point where the nasal passages normally narrow", "An order or directive. See the note below."),
  ("Finger puncture for glucose", "Treated as a procedure below the dermis (the deep layer of the skin)", "An order or directive, and your agency's policy"),
  ("Blood from a vein", "Yes: a procedure below the dermis", "An order or directive"),
  ("Swab of an open wound", "Yes if the swab goes below the dermis or into a sinus", "An order or directive, or authority to initiate wound care, plus agency policy"),
 ], "Sources: CNO ({y:scope}); O. Reg. 275/94, ss. 14 to 15.1. Ontario's exemptions regulation lists \"skin pricking\" for laboratory staff beside taking blood from a vein, which suggests that a finger puncture is treated as a controlled act (O. Reg. 107/96, s. 7.16). Your agency's policy settles it.") + '''
<p><strong>What nurses may not initiate.</strong> In some settings outside hospitals, RNs and RPNs may start certain controlled acts without an order. The list is shorter than many people think:</p>
<ul>
<li><strong>Venipuncture is on the list for one purpose only:</strong> to start and keep open a peripheral intravenous (IV) line with 0.9% saline, when the person needs medical attention and waiting is likely to harm them (O. Reg. 275/94, ss. 15, 15.1). <strong>Drawing blood for tests is not on the list.</strong> It needs an order or a directive in every setting.</li>
<li><strong>For the nose, the list covers <em>assisting</em></strong> a person with health management activities. Unlike the item for the anus, it does not mention <em>assessing</em>. A swab for a test is an assessment, so get an order or a directive.</li></ul>
<p><strong>Who may order the test.</strong> A laboratory or specimen collection centre works from a requisition. The regulation names who may sign one, including physicians, dentists, midwives and nurse practitioners. RPNs and general class RNs are not on that list (O. Reg. 45/22, ss. 17, 18). So a nurse collects under an order, or under a directive that an authorized prescriber has approved.</p>
<p><strong>Point-of-care tests are different.</strong> RPNs and RNs are exempt from the laboratory licensing rules when they perform a test with a device that Health Canada has authorized for point-of-care use, and when they collect the specimen for it (O. Reg. 45/22, s. 27). That removes the need for a laboratory licence. It does not remove the need for an order when the collection is a controlled act, or for your employer's training and quality checks.</p>
<h2 id="every-specimen">Six rules for every specimen</h2>
<ol>
<li><strong>Know why.</strong> Ask what the result will change. A test that nobody needs can still cause harm: a false positive leads to antibiotics, worry and more tests.</li>
<li><strong>Collect before the antibiotic,</strong> if that is possible and safe. Do not delay treatment for a client who may have sepsis.</li>
<li><strong>Use two identifiers,</strong> and have the client say them: "Please tell me your full name and date of birth." Compare with the wristband and the requisition. If anything does not match, stop until it is sorted out (Simundic et al., 2018). No wristband, or the client cannot speak? See Section 1.1.</li>
<li><strong>Label the container at the bedside, right after you collect, before you step away.</strong> Full name, a second identifier, the date and time, who collected it, and the source. Put the label on the container, not on the lid.</li>
<li><strong>Protect yourself and the people who carry it.</strong> Gloves, a lid that is closed tightly, a biohazard bag, and the paper in the outside pocket.</li>
<li><strong>Send it now.</strong> A specimen is alive. Germs grow or die, and cells break down, while it sits on the counter. If it must wait, know whether it goes in the fridge.</li></ol>
<p>At the bedside, work in this order:</p>
{{tab:label}}
''' + box("safety", "Before or after? The labelling debate", '''<p>You may see labels printed and stuck on first. Here is what the sources say.</p>
<ul>
<li>The joint European and Latin American guideline says that labelling must be done <strong>in the presence of the client</strong>. It leaves the choice of before or after to each institution (Simundic et al., 2018).</li>
<li>Some Public Health Ontario swab kits tell you to label the tube as one of the first steps, with the client in front of you (PHO, 2025a, 2026b).</li>
<li>A Newfoundland and Labrador laboratory policy says that containers must <strong>not</strong> be labelled ahead of time, because this creates a high risk of a mix-up. They are labelled right after collection, beside the client (Eastern Health, 2023).</li></ul>
<p><strong>This book teaches after, at the bedside.</strong> Every source agrees on the part that matters: never away from the client. In a study of blood samples that turned out to be from the wrong person, labelling away from the bedside was the most common risk factor (Varey et al., 2013).</p>''') + table("Table 11.4 Storage and time limits: examples", ["Specimen", "Container", "Keep it, and get it there"], [
  ("Urine for culture", "Sterile, leak-proof", "In the fridge if it will wait. Over 4 hours at room temperature is too long. Within 24 hours if kept cold or in preservative (LaRocco et al., 2016)."),
  ("<em>C. difficile</em>", "Empty and sterile, with no liquid in it", "2 to 8 °C. Within 48 hours (PHO, 2026a)."),
  ("Stool for bacteria or protozoa", "Vial with transport liquid (Cary-Blair)", "Fridge. Same day (PHO, 2026c)."),
  ("Stool for other parasites", "Vial with a fixative (SAF)", "Room temperature, or fridge. Same day (PHO, 2026d)."),
  ("Nasopharyngeal swab", "Viral transport medium", "2 to 8 °C. If it will take more than 72 hours to arrive, the laboratory freezes it at −70 °C (PHO, 2025b)."),
  ("Home stool test (FIT)", "The tube in the kit", "As the kit says. Ideally within 2 days (Government of Ontario, 2026)."),
 ], "Your laboratory's own directory comes first. Limits differ between laboratories and change over time.") + '''
<p><strong>Why laboratories reject specimens.</strong> The usual reasons are: no label, a label that does not match the requisition, no date, the wrong container, too little, a leak, an expired kit, or too long on the way (Eastern Health, 2023; PHO, 2026a, 2026e). Each one means doing it all again to the client. Call the laboratory if you are not sure. They would rather answer a question than throw away a specimen.</p>
<h2 id="blood">Blood specimens: what to know before Section 14.2</h2>
<p>Section 14.2 teaches venipuncture. These points apply whenever you help with, send or check blood tubes.</p>
{{tab:tubes}}
<ul>
<li><strong>Order of draw.</strong> Blood carries a little of the additive from one tube to the next. EDTA, for example, contains potassium, so a little of it in the next tube can give a false high potassium. The guideline order is: blood cultures, citrate, plain or clot activator, heparin, EDTA, fluoride, and then others (Simundic et al., 2018). Agency charts are nearly always the same. Follow yours.</li>
<li><strong>The arm.</strong> Never an arm with a dialysis fistula or graft. Avoid an arm that is paralyzed or has a lymph drainage problem. Do not use a bruised or swollen spot, or an IV line that is already in place.</li>
<li><strong>The tourniquet.</strong> On for no more than 1 minute, and off as soon as blood flows into the first tube. Do not ask the client to pump their fist. Both can change the results.</li>
<li><strong>Mix gently.</strong> Turn each tube over right away, as many times as the maker says. Shaking breaks the cells.</li>
<li><strong>Blood bank samples follow the strictest rules.</strong> A wrong label here can cause a fatal transfusion reaction. Complete and check the whole label before you leave the client. It cannot be corrected once you have walked away (Alberta Health Services [AHS], 2017).</li></ul>
<p class="small">Source for this list, unless another is named: Simundic et al. (2018).</p>
''' + box("safety", "A needlestick or a splash", '''<p>Any blood or body fluid can carry hepatitis B, hepatitis C or HIV. If a used lancet or needle breaks your skin, <strong>encourage the wound to bleed, then wash it right away, well but gently, with soap and water; do not scrub</strong> (Provincial Infectious Diseases Advisory Committee [PIDAC], 2026). Rinse splashed eyes, nose or mouth with plenty of water. Tell your instructor or supervisor at once, and get assessed the same hour. Section 2.8 has every step.</p>''') + box("judge", "Does this result fit this client?", '''<p>Ask that question before you act on any number. A glucose of 22.4 in a client who feels well and was peeling an orange a minute ago may be a true emergency, or it may be orange juice. A urine strip that is positive in a client with no symptoms may mean nothing at all.</p>
<ul><li>If the result fits the client, act on it.</li>
<li>If it does not fit, look at the client first. Are they safe? Then repeat the test with good technique, or ask for a laboratory test.</li>
<li>Never wait for a second test when the client is clearly unwell.</li></ul>''') + '''
<h2 id="{ID}-critical">When the laboratory phones with a critical result</h2>
<p>A critical result is one that may mean that the client is in danger now. The laboratory does not wait for someone to look in the chart. It calls. In a survey of 16 hospital laboratories in the Greater Toronto Area, all worked in a similar way: the caller gives the client's name, the test and the result, and the person who answers reads all three back (Leung et al., 2022).</p>
<ol>
<li><strong>Write it down as you hear it.</strong> Then read back the client's name, the test and the number, and wait for a yes (Section 1.6). Ask for a second identifier.</li>
<li><strong>Go to the client.</strong> How do they look? Take the vital signs.</li>
<li><strong>Call the physician or nurse practitioner right away.</strong> Give the result, the last result, how the client looks, and any medication that could be the cause. If nobody answers, go up the chain (Section 1.6).</li>
<li><strong>Chart</strong> the result, the time of the call, who you told and when, and what was ordered.</li>
</ol>
<p>Each laboratory sets its own limits, so learn yours. These examples show how much they vary. They are the lowest and highest limits in the same survey, and some are for children (Leung et al., 2022):</p>
<ul>
<li><strong>Potassium:</strong> low at 2.5 to 3.1 mmol/L, high at 5.5 to 6.6 mmol/L</li>
<li><strong>Sodium:</strong> low at 120 to 125 mmol/L, high at 150 to 160 mmol/L</li>
<li><strong>Glucose:</strong> low at 2.2 to 3.0 mmol/L, high at 16.7 to 30.0 mmol/L</li>
</ul>
<p>These are the limits for a phone call, and not for treatment. A client with a glucose below 3.9 mmol/L who takes insulin is treated now, whether or not the laboratory calls (Section 11.1).</p>
'''
