from lib import steps, box, table, doc, sbar, skill_open

STD = "Standard nursing practice"
POL = "Agency policy"
ERC = "Healthcare Excellence Canada (2023)"
MHA = "MyHealth.Alberta.ca (2026)"
DOW = "Downey (2020)"
WC9 = "Tecson et al. (2025)"

MOBIL = skill_open('''<p><strong>Early mobilization</strong> means getting a client to sit, stand and walk as soon as it is safe after surgery, often on the same day. Lying still has a price: muscles shrink, the base of the lungs closes, clots form, and the bowel sleeps.</p>
<p>Pain is the main barrier, and <strong>splinting</strong> helps. The client holds a firm pillow or folded blanket over the incision while moving, coughing, laughing or sneezing.</p>{{fig:splint}}''',
 "mobilizing after surgery", '''<p>Helping a client to move is not a controlled act. Most recovery plans include it from the first day. <strong>Check the orders for limits</strong>: weight bearing, a brace, hip rules, bed rest after some procedures, or how high the head may be.</p>
<p>RNs and RPNs both do this. The first time up after surgery needs a nurse or a physiotherapist at the bedside. Family and care staff can help later. Ask the physiotherapist to assess first if the client was weak before surgery, or had joint, spine or chest surgery.</p>''',
 ["Order and activity limits", "Firm pillow or folded blanket", "Non-slip shoes or socks", "Transfer belt, unless the client is on the do-not-use list (Section 3.6). A belt presses on a new chest, abdominal or back incision, so ask the physiotherapist first", "Walker or cane, if the client uses one", "Blood pressure cuff and pulse oximeter", "IV pole on wheels, and clips for drains and catheter", "Chair with arms, close to the bed", "A second person for the first time up"]) + '''
<h2 id="{ID}-evidence">What the evidence says</h2>
<ul>
<li><strong>Moving early.</strong> In a study of major abdominal surgery, each day without getting up away from the bedside went with about 3 times the odds of lung complications (Haines et al., 2013). Sicker people also get up later, so this does not prove the cause.</li>
<li><strong>Special programs.</strong> A review found little good evidence that a strict mobilization program does better than usual care (Castelino et al., 2016). Help the client up, and do not worry about a perfect protocol.</li>
<li><strong>On the day of surgery.</strong> The Canadian pathway for bowel surgery aims for the chair, and a short walk if possible, on the same day. Staff help and watch the first time (Healthcare Excellence Canada, 2023).</li>
<li><strong>Splinting.</strong> It is taught everywhere, and clients say that it helps. We found no good trial of it. It is cheap and safe, so teach it.</li></ul>
''' + box("deeper", "Does everybody need to cough?", '''<p>Traditional teaching is, "Turn, cough and deep breathe every hour." Canadian sources still ask for coughing. The Canadian pathway for bowel surgery encourages deep breathing and coughing exercises through the whole hospital stay (Healthcare Excellence Canada, 2023), and so do handouts for clients (MyHealth.Alberta.ca, 2026). The evidence for routine chest exercises after surgery is thin (Pasquina et al., 2006). The American respiratory therapists' guideline does not recommend special treatments to clear the airway if the client can clear it with a cough (Strickland et al., 2013).</p>
<p>A reasonable plan: <strong>deep breaths and walking for everyone. Coughing for clients who have mucus to clear.</strong> Follow your agency's plan, and see Section 16.1.</p>
<p><strong>Ask the surgeon before you ask for a strong cough</strong> after surgery on the brain or the eye, or a hernia repair. A cough raises the pressure in the head, the eye and the abdomen (Chen et al., 2020). Advice on this comes from how the body works, and not from trials.</p>''') + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 17.18 First time up after surgery, with a splinted incision (★ critical step)", [
 (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "Check the order for limits. Give pain relief early enough to work. Say what will happen, step by step.", "A client who hurts holds still and holds their breath.", ERC + "; " + STD),
 (False, "<strong>Assess before you start:</strong> awake and oriented? Pain? Nausea? Breathing, oxygen, pulse and blood pressure, lying down? Can they lift each leg and push with each foot?", "Problems that you find in bed do not become a fall.", ERC),
 (True, "<strong>Do not start</strong> if the client is very sleepy or confused, or has severe pain or vomiting, a very fast pulse, low blood pressure, shortness of breath, low oxygen, or <strong>a weak or numb leg after a nerve block</strong>. Treat or report it, and try later.", "A blocked leg cannot hold weight, even if it feels fine in bed.", ERC),
 (False, "Clear the path. Lower the bed, and lock it. Compression sleeves off. Empty and clip drains and the catheter bag. Free the IV line. Shoes on.", "Tubes pull out, and sleeves trip people.", "Moore et al. (2013); " + STD),
 (False, "Teach splinting: pillow over the incision, both hands on top, and press firmly (<a href=\"#fig-splint\">{{ref:splint}}</a>). Practise one cough or one big breath.", "It lowers the pull on the wound, and gives the client some control.", MHA + "; " + DOW),
 (False, "Raise the head of the bed. Bend the knees. <strong>Roll to the side in one piece</strong>: shoulders, hips and knees together, pillow held on. No sitting straight up, and no twisting.", "Sitting up from flat pulls hard on the abdominal muscles.", MHA),
 (False, "Push up with the arms while the legs go over the edge (<a href=\"#fig-rolling\">{{ref:rolling}}</a>). Breathe out during the push.", "The legs act as a weight that helps to lift the body.", MHA),
 (True, "<strong>Let the client sit on the edge of the bed for a few minutes, with feet on the floor.</strong>", "Blood loss, drugs and bed rest can all make blood pressure fall on standing.", STD + "; Freeman et al. (2011)"),
 (True, "Stay in front. Ask about dizziness. Watch the colour, and check the blood pressure the first time (Sections 3.5 and 5.8).", "These show a drop in blood pressure before a fall.", STD + "; Freeman et al. (2011)"),
 (True, "Dizzy, grey or sweating: lie them back down.", "Lying down helps the blood pressure to recover.", STD + "; Freeman et al. (2011)"),
 (True, "Stand with help, one person on each side the first time. <strong>Check the blood pressure again, and ask about dizziness.</strong>", "The fall in blood pressure shows within 3 minutes of standing.", ERC + "; Freeman et al. (2011)"),
 (True, "The first time, wait beside the bed for 1 to 3 minutes. <strong>Take a step only if the knees are firm and the head is clear.</strong> Dizzy, grey or sweating: sit them down at once, and then lie them down.", "Weak knees or a light head means that the client is not ready.", ERC + "; Freeman et al. (2011)"),
 (False, "Walk a few steps to the chair. Look ahead, stand tall, and do not let the client push the IV pole for support if a walker is needed.", "Bending over the incision makes the back and breathing worse.", STD),
 (False, "<strong>Look again in the chair:</strong> pulse, breathing, oxygen, pain, and the dressing. More blood on the dressing, or \"something gave way\": back to bed and call (Section 17.6).", "Movement can start a bleed or open a wound.", STD + "; " + DOW),
 (False, "Call bell in reach. Agree on a time to go back, and stay close. Sleeves back on. Walk again later, a little farther. Complete your after-care routine (Section 1.1), and document distance, help needed and how it went.", "Short and often is better than long and once.", ERC + "; " + STD),
]) + '''
{{fig:rolling}}
{{tab:ladder}}
''' + table("Table 17.20 Exercises in bed and chair", ["Exercise", "How", "How often"], [
 ("Ankle pumps", "Move both feet up and down, slowly and as far as is comfortable", "1 minute, up to 5 times, each hour while awake"),
 ("Ankle circles", "Turn both feet in a circle, 30 seconds each way", "Up to 5 times, each hour while awake"),
 ("Thigh squeeze (quadriceps)", "Push the back of the knee into the bed, hold, and let go", "Each hour while awake"),
 ("Heel slides, if the surgeon agrees", "Bend one knee by sliding the heel along the bed, and slide it back", "5 times each leg, each hour while awake"),
 ("Deep breaths", "See Section 16.1", "10 breaths, each hour while awake"),
], "Sources: Healthcare Excellence Canada (2023); MyHealth.Alberta.ca (2026). Leg exercises move blood, but they do not replace a blood thinner or a compression device.") + box("teach", "Going home", '''<ul>
<li>Walk several times a day, and add a little each day. Rest between walks.</li>
<li>Hold a pillow on the incision to cough, sneeze, laugh, or get out of a chair. In the car, put a small folded towel between the belt and the incision. Never leave the belt off.</li>
<li>Lifting: the surgeon gives the limit. After abdominal surgery, many are told to lift nothing over about 4.5 kg (10 lb) for 6 to 8 weeks (Downey, 2020).</li>
<li>Do not strain on the toilet. Drink, eat fibre as allowed, and ask for a stool softener with opioids.</li></ul>''') + box("life", "moving after surgery at every age", '''<ul>
<li><strong>Children:</strong> play gets them moving. A teddy bear makes a good splint. A child who refuses to move has pain until you show otherwise.</li>
<li><strong>After a Caesarean birth:</strong> splint before lifting the baby, and lift nothing heavier than the baby at first. Show side-lying feeding.</li>
<li><strong>Older adults:</strong> muscle is lost within days in bed. Give glasses, hearing aids and their own walker before they stand. Early walking also helps to prevent delirium (Aldecoa et al., 2024).</li>
<li><strong>Larger bodies:</strong> get a chair, walker and bed with the right weight limit first. Ask about a lift for the first time up. Never lift a client by yourself.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> fainting, chest pain or sudden breathlessness; a blood pressure that stays low; fresh blood; a wound that opens; a leg that is newly weak or numb.</li>
<li><strong>The same shift:</strong> dizziness that stops the client from standing, pain that stops movement despite treatment, or a client who cannot do what they could do yesterday.</li></ul>
''' + sbar("\"Hi, Dr. Haldane, it's Corinne, nurse on 6 North. Mr. Castellanos nearly fainted when he stood for the first time.\"",
 "\"He had part of his stomach removed this morning, and has an epidural.\"",
 "\"Lying down, he was 118/70 with a pulse of 84. After 1 minute standing he was 88/52 with a pulse of 110, pale and sweating. He is back in bed with his legs up, 112/68 now. Both legs are strong. The dressing is dry, nothing under him, and his belly is soft. Urine was 25 mL in the last hour; he weighs 70 kg.\"",
 "\"I am worried about low fluid, the epidural or bleeding. Would you come to see him? I will check him every 15 minutes, and keep him in bed until then.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1640 Day of surgery. Awake, oriented, pain 3/10 thirty min after analgesia, nausea 0. Straight leg raise strong both sides. Lying BP 126/74, P 80. Taught splinting with pillow; client showed it back. Log-rolled, sat on edge of bed 5 min: BP 120/72, P 86, no dizziness. Stood with 2 assists 2 min: BP 118/70, P 90, no dizziness. Walked 3 m to chair. After: SpO₂ 96% RA, RR 16, pain 4/10, dressing dry. In chair 25 min, back to bed with 1 assist. SCD reapplied, cycle seen. Plan: hallway walk this evening. ——— T. Beaulieu, BScN student")

INCISION = skill_open('''<p>An <strong>incision</strong> is a cut made by a surgeon and closed with sutures, staples, glue or strips. When the edges are held together, they heal in a thin line. This is <strong>healing by primary intention</strong>.</p>
<p>Your task is to compare: today with yesterday (<a href="#fig-healing">{{ref:healing}}</a>), this side with the other side, and what you see with what is normal for this day. This page is about closed surgical incisions. Open wounds are in Section 15.3, dressings in Section 15.4, and taking out sutures and staples in Section 15.8.</p>{{fig:staples}}''',
 "assessing an incision", '''<p>Looking at an incision is not a controlled act and needs no order. <strong>Taking off the first surgical dressing may need one.</strong> Many surgeons want to see the wound first, or want the dressing left for a set time. Check before you lift the edge.</p>
<p>RNs and RPNs both assess incisions. An RPN consults the RN or the surgeon when the incision is opening, when infection seems to be spreading, or when the client is unwell.</p>''',
 ["The order about the first dressing", "Operation date, and the last wound note", "Good light", "Clean gloves, and sterile gloves or forceps if policy says", "Single-use ruler, and a skin marker", "New dressing", "Sterile saline and sterile gauze: <strong>know where they are</strong>, in case a wound opens"]) + '''
<h2 id="{ID}-evidence">What the evidence says</h2>
<ul>
<li><strong>The first dressing.</strong> Leave it for about 48 hours if it is dry and whole. Use sterile saline if the wound must be cleaned in that time. After 48 hours, most clients may shower (NICE, 2020; Tecson et al., 2025). These times rest on how skin heals and on expert agreement. Trials are too small to prove them (Dumville et al., 2016; Toon et al., 2015).</li>
<li><strong>When infection shows.</strong> In 1,263 colon operations, infections were found on day 9 in the middle case, and half of them between days 4 and 16 (Martin et al., 2018). An infection within 30 days still counts as a surgical site infection, and later with an implant (Tecson et al., 2025).</li>
<li><strong>When wounds open.</strong> In 81 clients whose abdominal wound opened in the deep layer, the middle day was 7, and half were between days 4 and 10 (Kristensen et al., 2026).</li>
<li><strong>Infection is missed on dark skin.</strong> In 177,123 operations in an American database, surface infections were recorded less often in Black clients, although deep infections were about as common. The authors think that the early signs were missed (Yi et al., 2026). "Redness" is the wrong word to look for.</li></ul>
{{tab:days}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 17.22 Assessing an incision (★ critical step)", [
 (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "Find the operation, the day after surgery, the closure, and the last wound note. Offer pain relief.", "You cannot say \"better\" or \"worse\" without the last note.", STD),
 (False, "<strong>Ask before you look:</strong> \"Is it more sore than yesterday? Any leaking? Has anything popped or given way?\" Note fever, chills or a fast pulse.", "Pain that grows after it was getting better is an early sign of infection. A popping feeling can come before a wound opens.", "Ontario Health (2023); " + DOW),
 (False, "<strong>First dressing still on, dry and whole:</strong> leave it. Look at the edges, and feel gently around it. Mark any stain with the time. <strong>If it is soaked or lifting, or you suspect a problem, report it and act on the order.</strong>", "Lifting it early lets bacteria in and cools the wound.", "NICE (2020); " + WC9),
 (False, "To look: clean your hands, put on gloves, take off the dressing, change gloves with hand hygiene between. Do not touch the line with the gloves that took off the dressing.", "The outside of the dressing is dirty.", "NICE (2020)"),
 (True, "<strong>Edges:</strong> do they meet along the whole line (<a href=\"#fig-staples\">{{ref:staples}}</a>)? Count the closures (<a href=\"#fig-ports\">{{ref:ports}}</a>). Measure any gap (<a href=\"#fig-edges\">{{ref:edges}}</a>), and write where it is.", "A small gap today can be an open wound tomorrow.", WC9),
 (True, "<strong>Skin:</strong> look for <strong>any change in colour</strong>, and not only red. Then feel with the back of your hand: heat, swelling, firmness. <strong>Compare with skin farther away or on the other side.</strong>", "On brown and black skin, infection may look purple, grey or darker, or show no colour change. Touch finds it.", "Dhoonmoon et al. (2023); Ontario Health (2023)"),
 (True, "<strong>Drainage:</strong> how much, what colour, what smell? Pus, or <strong>a sudden gush of thin, clear or pink fluid</strong> from a dry incision: report it now.", "The gush can mean that the deep layers have opened, although the skin is still closed. Sometimes it is the only sign.", "Tecson et al. (2025), for drainage that is not normal; Davis (2022); Downey (2020)"),
 (False, "Bruise or swelling (<a href=\"#fig-bruise\">{{ref:bruise}}</a>)? Mark the edge, and write the time. Look again in an hour if it is new.", "A hematoma that grows is bleeding.", "Ernstmeyer &amp; Christman (2023)"),
 (False, "From day 5 to 9, with clean gloves, feel lightly along the closed line for a firm <strong>healing ridge</strong>.", "It is new collagen. No ridge by day 9 is a warning that the wound is weak.", WC9 + "; " + DOW),
 (False, "Cover it if it drains, rubs or sits in a skin fold, or if the order says so. Otherwise it can stay open to air after 48 hours.", "A clean, dry, closed incision does not need a cover.", WC9),
 (True, "Teach the client and the family <strong>what to look for at home, on their own skin</strong>, and whom to call. Have them repeat it.", "Infection often shows after the client has gone home.", "Ontario Health (2023); " + WC9),
 (False, "Complete your after-care routine (Section 1.1). Document what you saw, and not just \"looks good\".", "The next nurse has to compare with your words.", STD),
]) + '''
<p class="small">Source note: For a sudden gush of fluid as a sign that the deep layers have opened (step 8), we found no Ontario or Canadian guideline that we could open in December 2026. A surgery manual and a nursing journal from the United States are cited instead.</p>
{{fig:ports}}
{{fig:healing}}
{{fig:bruise}}
{{fig:edges}}
''' + table("Table 17.23 Expected or not?", ["What you check", "Expected", "Report"], [
 ("Edges", "Meet along the whole line. Sealed in about 2 to 4 days", "Any gap, or a closure that is missing or cutting in"),
 ("Colour", "Thin line, pink or a little darker, close to the edge. Fades", "Spreads, or gets darker, after the first days"),
 ("Swelling and firmness", "Mild, most in days 1 to 5. Then a firm ridge along the line", "Growing, tight, or a soft lump that moves like fluid"),
 ("Heat and pain", "Mild warmth. Pain goes down each day", "Hot. Pain that comes back or grows"),
 ("Drainage", "Little, from red to thin and pink (serosanguineous) to clear. Gone by about day 5", "Pus, smell, new bleeding, or a gush of thin, clear or pink fluid. Drainage that starts again, or is still there after day 5. After day 9, any drainage is abnormal"),
 ("Bruising", "Purple to green to yellow, and fades", "A bruise that grows or gets hard"),
], "Source: Tecson et al. (2025), with standard nursing practice. Some agencies use a scoring tool for incisions. These tools ask about the same points. Use the one in your policy.") + box("safety", "If the incision opens", '''<p><strong>Dehiscence</strong> is when the layers come apart. <strong>Evisceration</strong> is when bowel or other tissue comes through (<a href="#fig-evis">{{ref:evis}}</a>). It is rare, and it needs surgery now.</p>
<ol>
<li><strong>Stay, and call for help.</strong> Someone else calls the surgeon and the rapid response team. At home or in long-term care, call 911.</li>
<li><strong>Head of the bed low, knees slightly bent.</strong> No coughing, and no sitting up.</li>
<li><strong>Cover it with sterile gauze wet with sterile saline</strong>, and a dry sterile cover on top. Keep the gauze wet.</li>
<li><strong>Never push anything back in.</strong></li>
<li><strong>Nothing by mouth.</strong> Check vital signs and colour often. Make sure that the IV works. Stay calm, and say what you are doing.</li></ol>
<p>Sources: Downey (2020); Riesberg et al. (2021) for the moist cover. Step 4 and the timing of the checks are standard nursing practice. See also Section 15.8.</p>''') + '''
{{fig:evis}}
''' + box("deeper", "A pump on a closed incision", '''<p>Some clients at high risk leave the operating room with a small suction dressing over the closed incision. It is called <strong>closed incision negative pressure therapy</strong>. In a Cochrane review, it probably lowered infections. It made no clear difference to wounds that opened, and it may cause more skin blisters (Norman et al., 2022). Leave it in place for the ordered days. Check the seal, the light on the pump, the canister and the skin around the film (Section 15.9). If it fills with blood, turn it off, press, and call.</p>''') + box("life", "incisions at every age", '''<ul>
<li><strong>Newborns and children:</strong> small fingers explore. Cover the incision with clothing. A fussy child with a fever and a tender incision needs to be seen.</li>
<li><strong>After a Caesarean birth:</strong> an incision under a skin fold stays damp. Help the client to lift the fold, dry it and look every day, with a mirror or a phone photo.</li>
<li><strong>Older adults:</strong> healing is slower. Infection may show as confusion or poor appetite, with no fever.</li>
<li><strong>Slower healing and more risk:</strong> diabetes, smoking, steroids, obesity, poor nutrition, cancer treatment. Look more often, and for longer.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Emergency:</strong> evisceration, a wound that opens deeply, heavy bleeding, or skin that changes fast with severe pain, blisters or a crackling feeling.</li>
<li><strong>Right away:</strong> a gush of thin, clear or pink fluid, pus, a swelling that grows, or signs of infection with fever, a fast pulse or confusion.</li>
<li><strong>The same shift:</strong> a small gap, new drainage after it had stopped, spreading colour or heat, or more pain than yesterday.</li></ul>
''' + sbar("\"This is Ifeoma, home care nurse, about Mrs. Desjardins, date of birth March 3, 1958. Her abdominal incision looks infected.\"",
 "\"She is 8 days after an open bowel repair. She has type 2 diabetes. Two days ago, the incision was dry and not sore.\"",
 "\"She has dark brown skin. The lower 4 cm of the incision is darker than the skin beside it, hot and firm for 3 cm around, with cloudy yellow drainage. Pain went from 2 to 6. Temperature 38.3, pulse 98. The edges are closed.\"",
 "\"She needs to be seen today. Do you want her in the clinic or the emergency department? I have covered it with a dry dressing.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("0930 Day 3 after open appendix removal. Original dressing removed as ordered, 1 cm dry brown spot. Incision RLQ 7 cm, 8 staples intact, edges meet along full length. Thin darker line, no spread; skin warm as surrounding skin, soft, mild swelling 0.5 cm each side. No drainage or odour. Pain 2/10, was 4/10 yesterday. T 36.9 °C. Left open to air as ordered. Client and partner taught signs of infection on brown skin (heat, hardness, darker colour, more pain, drainage) and whom to call; partner repeated all five. ——— N. Ashevak, RPN")
