from lib import steps, box, table, doc, sbar, skill_open

EPA, WA = "Houghton et al. (2010)", "WA Country Health Service (2026)"
CW = "Cleland &amp; Wasiak (2007)"
STD = "Standard nursing practice"

HEAT = skill_open('''<p>Superficial heat warms the skin and the tissue just under it. It relaxes muscle and can ease aches. The best evidence is for back pain that has lasted less than 3 months: heat gives a small benefit for a short time (French et al., 2006). For most other uses the evidence is thin, so the risk of a burn has to stay very low.</p>{{fig:heat_pad}}''',
 "heat", '''<p>A simple warm pack is not a controlled act, and RNs and RPNs can both apply one. Many agencies still want an order, a care plan entry or a physiotherapist's advice, and some do not allow hot packs at all. Check your policy. If an unregulated care provider applies the pack, the nurse still does the screening, and makes sure that the skin is checked.</p>''',
 ["Warm pack and the agency's warming device, or another approved heat product", "Dry cover or towel, every time", "Two small items for a sensation test, for example one cool and one comfortably warm", "Timer", "Call bell", "Wipes to clean the pack afterward"]) + '''
<h2 id="{ID}-who">Who should not have heat</h2>
<p>Skin starts to feel painfully hot just above 43 °C. It starts to burn when the deepest layer of the outer skin reaches 44 °C (Martin &amp; Falder, 2017). The hotter the skin gets, the faster it burns: above 60 °C, it takes only seconds (Cleland &amp; Wasiak, 2007). A client who cannot feel or report heat gets no warning, and does not move away in time (Table 7.8).</p>
''' + table("Table 7.7 Heat: when not to use it, and why", ["Do not apply heat", "Why"], [
  ("If the client cannot feel heat, or cannot tell you about it", "There is no warning before a burn. This includes numb skin, confusion and heavy sedation."),
  ("On a new injury, or on any area that is red, hot and swollen", "Heat adds to swelling. Inflammation starts soon after an injury. It is usually strongest in the first few days, and can last longer."),
  ("Where there is bleeding, or in an untreated bleeding disorder", "More blood flow can make it bleed more."),
  ("Where blood flow is poor", "The blood cannot carry the heat away, so the skin burns sooner."),
  ("Over a known or suspected blood clot, infection or cancer, or skin that had radiation in the last 6 months", "More blood flow may spread or worsen the problem."),
  ("On broken, newly grafted or very swollen skin, or heat-sensitive skin disease such as eczema", "Heat travels unevenly through damaged skin, and heat can make eczema worse."),
  ("Over skin staples, jewellery or a medication patch", "Metal gets hot. Heat makes a patch release more drug, which can cause an overdose (Institute for Safe Medication Practices Canada [ISMP Canada], 2012)."),
  ("On the testes; on the trunk or over large areas in pregnancy; or over large areas in severe heart failure", "It can harm sperm, raise body temperature, or strain the heart."),
 ], "Source, unless another is given: Houghton et al. (2010), a Canadian review for physiotherapists. Intact skin over a deep metal implant, such as a hip replacement, is not a reason to avoid a warm pack.") + '''
{{tab:heat}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 7.9 Applying heat (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Check the order or policy, the site and the length of treatment. Explain what it should feel like, and get consent.", "The client needs to know that it should feel comfortably warm, never hot.", "Agency policy; " + EPA),
  (True, "<strong>Screen the client with Table 7.7.</strong> If any row applies, do not use heat. Offer another comfort measure.", "These clients can be harmed even when the pack is used correctly.", EPA),
  (True, "<strong>Test sensation at the site.</strong> Ask the client, with eyes closed, to tell warm from cool, or sharp from dull. Make sure that they can use the call bell and move the pack.", "Light touch is carried by different nerves, so a light touch test alone is not enough.", EPA + "; " + WA),
  (False, "Look at the skin. Take off jewellery. Wash off liniment or cream, and dry the skin.", "Some creams widen the blood vessels, and heat on top can burn.", EPA),
  (False, "Warm the pack only in the agency's warming device, at its set temperature. Do not use a microwave.", "A microwave gives a temperature that you cannot know. Set temperatures differ between products: one hospital uses 60 °C for gel packs.", WA + "; " + CW),
  (True, "<strong>Put the pack in a dry cover. Test it on your own inner wrist.</strong> It should feel comfortable.", "The cover slows the heat. The wrist test finds a pack that is too hot before it touches the client.", WA + "; " + CW),
  (False, "Place the pack <em>on top of</em> the client. Do not let them lie on it, and do not pin or strap it. For a sore back, help the client to lie on one side, rolled a little forward onto a pillow, so that the pack rests on the back. Tuck a folded towel beside the pack to stop it from sliding. Give them the call bell, and start the timer.", "Body weight squeezes the small blood vessels shut, so the heat stays in one place.", EPA + ", for not lying on the pack; " + STD),
  (True, "<strong>Lift the pack and look at the skin within 5 minutes.</strong> Then keep checking through the treatment. Remove it at once for pain, marked redness, blisters or sweating all over.", "Skin can burn before the client notices. Slight pinkness is normal. In dark skin, colour change is harder to see, so also feel the skin and ask about pain.", WA + "; " + EPA),
  (False, "<strong>Marked redness or a blister: treat it as a burn.</strong> Cool the area for 20 minutes, under cool running water or with cool, wet cloths that you change often. Do not use ice, and do not break a blister. Call the prescriber now.", "Heat that stays in the skin can deepen the burn. Ice can injure the skin more. A broken blister is more likely to get infected.", "AboutKidsHealth (2025); Canadian Red Cross (2025), for cooling"),
  (False, "Take the pack off after 20 minutes.", "Longer contact raises the risk of a burn. Some sources say 15 to 20 minutes.", WA + "; " + CW),
  (False, "Look at the skin again. Recheck it 20 minutes later. If it is still red, cool it as in step 10, report it, and complete an incident report.", "Redness that stays may be a burn.", WA),
  (False, "Reassess the pain with the same scale.", "You need to know whether it is worth repeating.", "Section 7.1"),
  (False, "Complete your after-care routine (Section 1.1). Clean the pack, return it to the device, and document.", "Packs are shared between clients.", WA + "; CNO ({y:documentation})"),
 ]) + '''<p class="small">Source note: No Ontario or Canadian source was found in December 2026 for testing the pack on your own inner wrist (step 7). A hospital procedure from Western Australia and a U.S. patient safety case are cited instead.</p>
<p>You may still see hot water bottles and electric pads (<a href="#fig-heat_pad">{{ref:heat_pad}}</a>) brought from home. Burn specialists advise against devices whose temperature cannot be measured (Cleland &amp; Wasiak, 2007), and many agencies do not allow them. Follow your policy. When you visit a client at home, teach safe use.</p>
{{fig:water_cover}}
''' + box("teach", "using heat at home", '''<ul>
<li>Use heat for 15 to 20 minutes at a time, with a cloth between it and the skin (Cleland &amp; Wasiak, 2007). Set a timer, and do not use it in bed at night.</li>
<li>Do not lie on it. Do not put it over a medication patch (ISMP Canada, 2012).</li>
<li>A hot water bottle is not the best choice, because you cannot tell how hot it is. If the client uses one anyway, teach them never to fill it with boiling water, not to overfill it, to use a cover (<a href="#fig-water_cover">{{ref:water_cover}}</a>), and to throw it out if it is cracked or leaks (Oxfordshire County Council, 2025).</li>
<li>Tell a nurse or doctor about a net-like red or brown pattern on the skin (<a href="#fig-heat_rash">{{ref:heat_rash}}</a>). It comes from weeks or months of heat that is not hot enough to burn. Rarely, skin cancer can develop in it (Harview &amp; Krenitsky, 2023).</li></ul>''') + '''
{{fig:heat_rash}}
''' + box("life", "heat", '''<ul>
<li><strong>Infants</strong> are at high risk, and a baby cannot tell you that it burns. In one report, a warm compress burned the arm of a 4-month-old at the site of a leaking intravenous (IV) line (Cleland &amp; Wasiak, 2007).</li>
<li><strong>Older adults:</strong> sensation, circulation and memory may all be reduced. Check more often.</li>
<li><strong>Pregnancy:</strong> avoid heat on the trunk, which includes the lower back, or on large areas, because it can raise body temperature (Houghton et al., 2010).</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li>Blisters, broken skin, strong pain, or redness that lasts more than 20 minutes after removal. Start to cool a burn first (Table 7.9, step 10).</li>
<li>Faintness, or sweating all over.</li>
<li>Pain that is worse, or a red, hot, swollen area that was not there before.</li></ul>
''' + sbar("This is Emil, RN on 2 South. Farhan Qureshi has a possible burn from a warm pack.", "He is 67, with low back strain. He had a covered gel pack on his lower back for 20 minutes, ending at 1410.",
 "It is now 1435. He has a red patch, 4 by 3 cm, still warm and sore, with no blister. The skin was normal before, and slightly pink at the 5-minute check.", "Could you come to look at it? I have stopped all heat, I am cooling the area with cool water, and I have started an incident report.") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-11-18 1435 At 1350, low back pain 5/10, dull ache, no leg pain or numbness. Tells warm from cool at site. Skin intact. Lying on L side with pillow support, covered warm pack to lower back 1350 to 1410 per care plan. Skin slightly pink at 1355 and 1410, usual colour at 1430. Pain 3/10 at 1430, able to sit up in chair. ——— M. Baraka, RPN")

COLD = skill_open('''<p>Cold narrows the blood vessels, slows the nerves and dulls pain. It is often used for a new sprain or after joint surgery. The evidence is weaker than many people think. After knee replacement, cold may lower pain slightly at 48 hours, but the certainty is low (Aggarwal et al., 2025). For back pain, there is too little research to say (French et al., 2006). Some clients still find it helpful, so offer it, time it and check it.</p>{{fig:gel_pack}}''',
 "cold", '''<p>A simple cold pack is not a controlled act, and RNs and RPNs can both apply one. Check whether your agency needs an order, above all after surgery. Sources differ here. A Canadian review supports short sessions of cold after surgery (Houghton et al., 2010). One hospital policy does not allow packs on surgical incisions during the hospital stay (WA Country Health Service, 2026). Follow the surgeon's order and your policy.</p>''',
 ["Cold gel pack (<a href=\"#fig-gel_pack\">{{ref:gel_pack}}</a>), or a sealed bag of ice with a little water and the air squeezed out, or a single-use instant pack (<a href=\"#fig-cold_instant\">{{ref:cold_instant}}</a>)", "Dry cloth or cover", "Waterproof pad", "Timer", "Call bell"]) + '''
{{fig:cold_instant}}
{{fig:ice_packs}}
<h2 id="{ID}-who">Who should not have cold</h2>
''' + table("Table 7.10 Cold: when not to use it, and when to take care", ["Client or site", "What to do, and why"], [
  ("Cold allergy (cold urticaria)", "Do not use. It causes hives, and can lead to a whole-body reaction."),
  ("Raynaud's disease", "Do not use. Cold makes the small arteries in the fingers and toes shut down."),
  ("Cryoglobulinemia or cold agglutinin disease", "Do not use. Cold makes blood proteins clump, or breaks down red blood cells."),
  ("Sickle cell disease", "Do not use. Cold narrows the vessels. This can make a pain crisis worse and injure the tissue (Beck et al., 2022). Covered warmth may help, if Table 7.7 allows it."),
  ("Active bleeding, or an untreated bleeding disorder", "Do not use. Cold alone does not stop a serious bleed. Press on it, and call for help (Section 19.1)."),
  ("Poor blood flow at the site", "Do not use. Narrower vessels can starve the tissue of oxygen."),
  ("Over a blood clot, a chronic wound, a healing nerve, or the front of the neck", "Do not use."),
  ("Numb skin, for example with diabetes or after a stroke", "Use only with great care. Look at the skin often, and do not rely on what the client feels."),
  ("Skin that is numb from an epidural or a nerve block", "After an epidural, do not use on the numb area (Section 7.5). After a nerve block, use cold only if the surgeon or the anesthesia team orders it for that area, and check the skin yourself. The client cannot feel an injury start."),
  ("Fragile or damaged skin, infected tissue, or near the eyes", "Use only with great care. Keep it short, and look at the skin more often."),
  ("High blood pressure or heart failure", "Avoid cooling large areas. Wide cooling raises blood pressure."),
  ("Confusion", "A nurse must stay in control of the timing. Do not teach home use."),
 ], "Source, unless another is given: Houghton et al. (2010). Unlike heat, cold can be used on an injury that is freshly swollen.") + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 7.11 Applying cold (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Check the order or policy, the site and the timing. Explain, and get consent.", "The client should expect the area to feel cold, and then numb.", "Agency policy"),
  (True, "<strong>Screen the client with Table 7.10.</strong> Ask, \"Has cold ever given you hives, or turned your fingers white? Do you have sickle cell disease? Do you have an epidural or a nerve block?\"", "A reaction to cold can be serious, and clients may not think to mention it.", EPA + "; Beck et al. (2022)"),
  (False, "Before you start, check the colour, warmth, movement and feeling of the area and below it (Section 6.7).", "You need a starting point, so that you can see a change.", STD),
  (True, "<strong>Put a dry cloth between the pack and the skin, every time.</strong>", "A gel pack from the freezer is colder than 0 °C, and can freeze skin (<a href=\"#fig-ice_packs\">{{ref:ice_packs}}</a>). A layer is always needed over staples or a new incision.", EPA + "; " + WA),
  (False, "Lay the pack over the area. Do not bind it on with an elastic wrap. Give the client the call bell, and start the timer.", "A tight wrap presses the cold against the skin, and can also reduce blood flow.", EPA),
  (True, "<strong>Leave it on for no more than 20 minutes.</strong> Stop at 10 to 15 minutes where there is little fat or a nerve is close to the skin, such as the ankle, the elbow or the side of the knee. For a hand, about 5 minutes is enough.", "Longer sessions are linked with frostbite and nerve injury. A thick muscle cools more slowly than a joint or a hand.", EPA + "; " + WA),
  (True, "<strong>Lift the pack and look at the skin within 5 minutes, then keep checking. Remove it at once</strong> if the skin is very pale, grey, blue-black or blistered, or if you see hives, shivering or goose bumps.", "The skin goes numb, so the client may not feel an injury start. These are signs of frostbite, allergy, or cooling of the whole body. In dark skin, compare the colour with the skin beside it, and feel for hard or waxy skin, or raised welts.", WA + "; " + EPA),
  (False, "<strong>Skin that is hard, waxy, blistered or very pale: treat it as a cold injury.</strong> Cover it with a loose, dry cloth, and let it warm slowly under a blanket. Do not rub it, and do not use a warm pack. Leave blisters alone. Call the prescriber now.", "Rubbing can do more damage. Numb skin cannot warn of a burn.", "City of Toronto (2023); Canadian Red Cross (2025)"),
  (False, "Leave it off for at least twice as long as it was on. About 2 hours is preferred (Table 7.12).", "The skin must warm up before the next session.", EPA),
  (False, "Recheck skin, circulation and pain. Help the client to stand, if the leg was treated.", "Cold makes the limb weaker and less steady for a while, so the client could fall.", EPA),
  (False, "Complete your after-care routine (Section 1.1). Clean or discard the pack, and document.", "The record should show time on, time off and the skin.", "CNO ({y:documentation})"),
 ]) + '''
{{tab:cold}}
<p>You may still see ice ordered or left on "continuously". A simple pack should come off after 20 minutes at the latest. Cooling machines with a pump and a pad are different. Follow the surgeon's order and the manufacturer's directions, and check the skin under the pad.</p>
''' + box("life", "cold", '''<ul>
<li><strong>Infants and young children</strong> cool quickly and cannot report numbness. Use cold only if it is ordered, for short times, and stay with them.</li>
<li><strong>Older adults</strong> have more trouble controlling their body temperature. Cover the rest of the body, and watch for shivering (Houghton et al., 2010).</li>
<li><strong>Clients with dementia</strong> may move the pack or forget it. Stay, or check often.</li></ul>''') + box("teach", "using cold at home", '''<p>Wrap a bag of frozen peas in a thin cloth. Use it for 10 to 15 minutes over a joint, or up to 20 minutes over thick muscle. Set a timer. Then leave it off for at least twice as long (Houghton et al., 2010). Do not fall asleep with it on. Do not put ice on a burn. Cool water helps, but ice can deepen the injury (Houghton et al., 2010).</p>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Report now:</strong> blue-black or blistered skin; a limb that is cold, pale or numb after the area has had time to warm; or hives with trouble breathing. If the surgeon cannot come to the limb at once, call the rapid response team.</li>
<li><strong>Report soon:</strong> pain or swelling that keeps rising although cold is used as ordered.</li></ul>
''' + sbar("This is Wren, RPN on Orthopedics. Colette Fortin's knee is more painful, and her foot is numb.", "She is 59, and had a knee replacement this morning. She has had a covered cold pack for 15 minutes every 2 hours, as ordered.",
 "I took the pack off at 1540. At 1610 her foot is still numb and pale, the pulse is hard to feel, and pain is 9 out of 10 when I move her toes. It was 5 at noon. The bandage looks tight.", "I need you to see her now. I have left the cold off and kept the leg at heart level. May I loosen the bandage now?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-12-02 1450 At 1400, L ankle sprain, day 1. Pain 6/10 with weight bearing. No history of cold reaction. Foot warm, usual colour, normal feeling, pedal pulse present. Gel pack in cloth cover to L ankle 1400 to 1415. Skin checked 1405 and 1415: cool, slightly pale, no blisters. 1445 skin warm, feeling normal, pain 4/10. Next session not before 1600. ——— W. Leclair, RPN")
