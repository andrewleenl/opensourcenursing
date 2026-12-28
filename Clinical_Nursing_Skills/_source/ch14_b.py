from lib import steps, box, table, doc, sbar, skill_open

STD = "Standard nursing practice"
POL = "Agency policy"
WA = "Western Australia Department of Health (2025)"
EFLM = "Simundic et al. (2018)"
DM = "Doyle &amp; McCutcheon (2015)"
OL = "Olinde (2025)"
HSE = "HSE (2026)"
WHO = "WHO (2024)"
KCL = "Baxter Corporation (2018b)"
MIVI = "Pinkney et al. (2014)"
ORN = "Ernstmeyer &amp; Christman (2023)"

PIV = skill_open('''<p>A peripheral intravenous (IV) catheter is a short, soft tube that a nurse slides into an arm vein over a needle. It gives a path for fluids, drugs and blood. It suits treatment that is expected to last up to about a week (Zingg et al., 2023). Longer treatment, or a drug that harms small veins, needs another device (Section 14.11).</p>{{fig:sites}}''',
 "starting a peripheral IV", '''<p>This is a controlled act. In a hospital you need an order or directive. Outside a hospital, a competent RN or RPN may initiate it for one purpose only (Table 14.2). Most employers certify nurses before they insert IVs on their own. If the client is hard to access, ask for the IV team or a nurse who is trained to use ultrasound.</p>''',
 ["Peripheral catheters with a safety device, in two sizes", "Short extension set with a needleless cap", "10 mL of 0.9% sodium chloride in a prefilled flush syringe", "Chlorhexidine in 70% alcohol swabstick", "Single-use tourniquet", "Clear dressing, securement device and tape", "Clean gloves, gauze, waterproof pad", "Sharps container within arm's reach", "Numbing cream or lidocaine, if ordered"]) + '''
{{fig:gauges}}
''' + table("Table 14.3 Choosing the catheter", ["Gauge", "Often used for", "Remember"], [
 ("14 to 18", "Trauma, surgery, fast fluids or blood", "Needs a large vein. Hurts more."),
 ("20 to 22", "Most adults: fluids, antibiotics, a routine unit of red cells", "The everyday choice."),
 ("24", "Infants, older adults, fragile veins", "Slow flow. Blood can be given, but more slowly."),
], "Choose the smallest and shortest catheter that will do the job (HSE, 2026). <a href=\"#fig-gauges\">{{ref:gauges}}</a> shows five sizes. Sources for use: Berta (2020); Ernstmeyer &amp; Christman (2023); Ontario Regional Blood Coordinating Network [ORBCoN] (2026).") + '''
<h2 id="{ID}-vein">Choosing the vein</h2>
{{fig:arm_veins}}
<p>Look for a vein that is soft, straight and bouncy, on the arm that the client uses less. Start low on the forearm, above the wrist, so that you can move up if you need a new site (<a href="#fig-arm_veins">{{ref:arm_veins}}</a>). Experts do not all agree: most recent guidance puts the forearm first (Gorski, 2024; Pittiruti et al., 2023), and one expert panel prefers the hand (Zingg et al., 2023). Hang the arm down or use a warm pack for a few minutes to fill the veins. Do not slap them. Keep the bend of the elbow for emergencies and blood samples (<a href="#fig-sites">{{ref:sites}}</a>). Put a new IV above a failed, leaking or sore site (HSE, 2026). Use the other arm if this one is swollen or has lymphedema, an infection, a burn, a fresh wound or a fracture, if it is weak after a stroke, or if it has a PICC. Four points need more care:</p>
{{fig:fistula}}
<ul>
<li><strong>Dialysis fistula or graft: never use that arm.</strong> Not for an IV, not for blood, not for a blood pressure (Canadian Association of Nephrology Nurses and Technologists [CANNT], 2023; Kidney Foundation of Canada, 2020). Ask, and look at the bare arm for a scar, a thick vein or needle marks in a row (<a href="#fig-fistula">{{ref:fistula}}</a>). A working fistula also has a <strong>thrill</strong>: a vibration that you can feel over it (Kidney Foundation of Canada, 2020).</li>
<li><strong>Kidney disease, with no fistula yet.</strong> The forearm is the wrong first choice here. Each needle in those veins can spoil a future fistula. Canadian kidney nurses ask you to use the back of the hand for blood samples, and to keep IVs and blood pressure cuffs off the arm that is planned for the fistula (CANNT, 2023). Ask the client, look for a vein-saving armband, and call the kidney team.</li>
<li><strong>Past breast surgery with lymph nodes removed.</strong> If the arm is swollen, use the other arm. If it is not, use the other arm if you can, and respect the client's wishes. The evidence for a lifelong ban is weak: in a large study, blood draws and injections were not linked to swelling (Ferguson et al., 2016). Western Australia's guideline no longer lists it as a reason to avoid the arm. If only that arm is available, follow agency policy.</li>
<li><strong>The wrist.</strong> The radial nerve is close to the skin on the thumb side, and the median nerve on the palm side. Nerve injury can be permanent (Gorski, 2024).</li>
</ul>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 14.4 Starting a peripheral IV (★ critical step)", [
 (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Check the order and the reason.", "A client who can take fluids and drugs by mouth may not need an IV.", "HSE (2026)"),
 (True, "Ask about allergies (chlorhexidine, latex, tape), blood thinners, past trouble with IVs, and <strong>any arm that must not be used</strong>.", "The client often knows which vein works.", "HSE (2026); CANNT (2023)"),
 (True, "Explain, and ask for consent.", "Consent comes before the needle.", "HSE (2026); CNO ({y:consent})"),
 (False, "Set up a clean surface. Prime the extension set with saline. Open the catheter package. Put the sharps container within reach. Sit down, with good light.", "Once the needle is in, you cannot go looking for things.", HSE),
 (False, "Put the tourniquet 10 to 15 cm above the site. It should be snug, but you can still feel the radial pulse. Find the vein with your fingertip. <strong>Then release the tourniquet.</strong>", "It should hold back the veins and not the arteries. Left on, it hurts and can injure the arm.", "Ernstmeyer &amp; Christman (2023); Liu (2025); " + OL),
 (False, "Wash the skin if it is dirty. Clip long hair; do not shave it. Clean your hands and put on gloves.", "Antiseptic does not work through dirt. Shaving leaves small cuts.", "HSE (2026); Western Australia Department of Health (2025); London Health Sciences Centre [LHSC] (2025e)"),
 (True, "<strong>Scrub the site with chlorhexidine in alcohol for 30 seconds,</strong> back and forth.", "Germs on the skin can follow the catheter into the vein.", "WHO (2024); HSE (2026); LHSC (2025e); O'Grady et al. (2011); Olinde (2025)"),
 (True, "<strong>Let it dry by itself.</strong> Do not blow, fan or wipe.", "The antiseptic works while it dries.", "WHO (2024); HSE (2026); LHSC (2025e); O'Grady et al. (2011); Olinde (2025)"),
 (True, "Do not touch the site again.", "A touch puts germs back.", "WHO (2024); HSE (2026); O'Grady et al. (2011); Olinde (2025)"),
 (False, "Put the tourniquet back on. With your other hand, pull the skin gently toward the hand, below the site.", "This holds the vein still, so that it does not roll away.", "Liu (2025)"),
 (False, "Hold the catheter <strong>bevel up, at 10° to 30°</strong> (<a href=\"#fig-puncture\">{{ref:puncture}}</a>). Go in slowly, in the same direction as the vein. Use the lower angle for a shallow vein. <strong>Stop when you see blood in the flash chamber.</strong>", "A steep or fast entry goes through the back of the vein.", "Liu (2025)"),
 (False, "Lower the catheter until it is almost flat. Advance 1 to 2 mm.", "The needle tip is ahead of the catheter tip (<a href=\"#fig-insert\">{{ref:insert}}</a>).", "LHSC (n.d.-b); Liu (2025)"),
 (True, "Then <strong>hold the needle still and slide the catheter off it</strong> into the vein, up to the hub.", "The soft catheter goes in, and the needle goes no further.", "Wang et al. (2024); Liu (2025)"),
 (True, "Never push the needle back into the catheter.", "A needle that goes back in can cut off a piece of the catheter.", "Wang et al. (2024)"),
 (True, "<strong>Stop</strong> if the client feels an electric shock, tingling or numbness, if bright red blood pulses back, or if a lump forms. <strong>Release the tourniquet, take the needle and catheter out,</strong> and press with gauze. Do not probe.", "These are signs of a nerve, an artery, or a leaking vein. With the tourniquet still on, the site bleeds into the tissue. Press on an artery for at least 5 minutes.", "Boeson et al. (2000), for nerves; Gorski (2024); Liu (2025)"),
 (True, "Release the tourniquet. Press on the vein above the catheter tip.", "Pressure stops the bleeding.", "HSE (2017); Liu (2025)"),
 (True, "Take out the needle, set off the safety device, and <strong>drop it straight into the sharps container.</strong>", "A used hollow needle is the most dangerous sharp on the ward (Section 2.8).", HSE + "; Liu (2025); O. Reg. 474/07"),
 (False, "Connect the extension set.", "Closes the line.", "HSE (2026)"),
 (True, "<strong>Draw back for blood, then flush with 3 to 5 mL of saline,</strong> slowly. Watch and feel above the site. If there is swelling, pain or resistance, stop, take the catheter out, and press.", "These signs mean that the catheter is not in the vein. Nothing else goes in until you know that it is.", HSE + "; Liu (2025); Ontario Health atHome (2025)"),
 (False, "Secure the hub, and cover the site with a clear dressing. Do not put tape over the hole in the skin. Write the date, time and size on the dressing.", "You must be able to see the site. A catheter that moves irritates the vein.", WHO + "; " + HSE),
 (False, "<strong>Two tries, then stop.</strong> After two failed attempts, ask someone with more skill. Use a new catheter each time, higher up or in the other arm.", "Each failed try hurts, uses up a vein and raises the risk of infection.", "LHSC (2025e); HSE (2026); Western Australia Department of Health (2025)"),
 (False, "Complete your after-care routine (Section 1.1). Teach the client what to report. Chart the site, size, number of tries, flush and reason.", "The next nurse needs to know when and why it went in.", HSE + "; CNO ({y:documentation})"),
]) + '''
<p class="small">Source note: For step 16, no open Ontario or Canadian source was found in December 2026. The step rests on a United States case report, a summary of the 2024 United States infusion standards, and a medical manual.</p>
{{fig:insert}}
{{fig:puncture}}
''' + box("deeper", "how strong a chlorhexidine?", '''<p>For central lines, the 2011 United States guideline asks for more than 0.5% chlorhexidine with alcohol, and for peripheral lines it accepts 70% alcohol, iodine or chlorhexidine (O'Grady et al., 2011). Most newer guidance, for all lines, uses <strong>2% chlorhexidine in 70% alcohol</strong> (HSE, 2026; Zingg et al., 2023). The World Health Organization accepts solutions with or without chlorhexidine, as long as the skin is always disinfected (WHO, 2024). For a baby under 2 months, follow the pediatric policy, because chlorhexidine can burn very young skin (HSE, 2026). For an allergy, use povidone-iodine, and let it dry. Scrub and dry times differ by product, so read the package.</p>''') + box("life", "peripheral IVs", '''<ul>
<li><strong>Children:</strong> use numbing cream early enough to work, and distraction. Let a parent hold and comfort the child, not hold them down. Infants may have an IV in the hand or foot, placed by a trained nurse. In newborns, other sites come before the scalp (WHO, 2024). Check the site every hour (Fraser Health, 2023b).</li>
<li><strong>Older adults:</strong> skin and veins are thin. Try a small catheter, a low angle, and a very light tourniquet over a sleeve, or none (Ernstmeyer &amp; Christman, 2023). Use skin barrier under tape.</li>
<li><strong>Confusion:</strong> cover the site with a sleeve or net, out of sight, and keep it checkable. This is better than tying the hands (Section 18.3).</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li>Two failed attempts, or no vein that you can use.</li>
<li>Numbness, tingling or shooting pain that does not go away after the needle is out.</li>
<li>An artery punctured by mistake: press for at least 5 minutes, and report.</li>
<li>A needlestick injury: encourage the wound to bleed, then wash it right away, well but gently, with soap and water. Do not scrub. Follow Section 2.8.</li></ul>
<h2 id="{ID}-document">Documentation example</h2>
''' + doc("1015 IV ordered for antibiotic. Consent given. L hand avoided, client L-handed. 22 G catheter to R mid-forearm, 1st attempt. Skin prepped with chlorhexidine 2%/alcohol 70%. Blood return present, flushed with 5 mL 0.9% NaCl, no pain or swelling. Clear dressing, dated. Taught to report pain, wetness or swelling. ——— Ifeoma Obi, BScN student")

VENI = skill_open('''<p>Venipuncture is putting a needle into a vein to take blood. (For a drop of blood from the finger, see Section 11.1.) The needle is in the arm for about a minute, but the result can decide the client's treatment for days. Most errors happen before the tube reaches the laboratory: the wrong name, the wrong tube, or cells that broke on the way out.</p>{{fig:veni_draw}}''',
 "taking blood", '''<p>Blood sampling is a controlled act that always needs an order or directive, in every setting. It is not on the list that nurses may initiate (O. Reg. 275/94, ss. 15, 15.1). In many hospitals laboratory staff draw the blood. Nurses do it in critical care, emergency, clinics and homes, after training.</p>''',
 ["Order and printed labels", "Tubes in the right colours, not expired (<a href=\"#fig-tubes\">{{ref:tubes}}</a>)", "Safety needle or butterfly set, and a tube holder (<a href=\"#fig-butterfly\">{{ref:butterfly}}</a>)", "Single-use tourniquet", "70% alcohol wipes", "Chlorhexidine-alcohol swabstick and culture bottles, for blood cultures", "Clean gloves, gauze and tape", "Sharps container within arm's reach", "Transport bag"]) + '''
{{fig:butterfly}}
<h2 id="{ID}-site">Where, and where not</h2>
<p>The median cubital vein, at the front of the elbow, is the best place for a blood sample. It is large and does not roll. The cephalic vein is next. Use the basilic vein, on the little finger side, only if there is nothing else, because a nerve and an artery lie beside it (Gorski, 2024). Do not use the wrist. If the client has kidney disease, use the back of the hand (Section 14.1). Do not draw through an old IV, or above a running IV: the fluid will change the result. Avoid bruised, swollen or infected skin, and never use a fistula arm.</p>
<h2 id="{ID}-tubes">Tubes, order and mixing</h2>
''' + table("Table 14.5 Common tubes, in the order of draw", ["Tube", "What is inside, and what it is for", "Remember"], [
 ("1. Blood culture bottles", "Broth that feeds germs. Finds bacteria or yeast in the blood.", "First, because they must stay sterile."),
 ("2. Light blue", "Citrate. Clotting tests such as INR.", "Must be full: at least 90% of the line."),
 ("3. Red or gold", "Plain, or clot activator, often with gel. Many chemistry tests.", "The blood is meant to clot."),
 ("4. Green", "Heparin. Chemistry tests that are needed fast.", "Never for a heparin level."),
 ("5. Lavender or pink", "EDTA. Complete blood count, blood group.", "EDTA holds potassium. If it gets into the next tube, potassium looks high."),
 ("6. Grey", "Fluoride, which stops cells from using sugar. Glucose.", "Last of the usual tubes."),
], "Order: Simundic et al. (2018). Colours and turns differ between makers, so follow your laboratory's chart. The guideline asks for 5 gentle turns in all: 1 right away and 4 more at the end. One turn is upside down and back again.") + '''
{{fig:tubes}}
<h2 id="{ID}-spoil">What spoils a sample, or hurts the client</h2>
<ul>
<li><strong>Hemolysis</strong> means that red cells broke. Potassium leaks out, so it looks too high. Causes are shaking, a very thin needle, pulling hard on a syringe, and drawing through an IV catheter. The two sources here disagree about wet alcohol: Alberta Precision Laboratories [APL] (2023) says that it can break cells, and the joint guideline says that it does not. Let it dry anyway.</li>
<li><strong>A clot or a short tube.</strong> The tube was not turned, or not filled. Never pour blood from one tube into another to fill it.</li>
<li><strong>Nerve injury.</strong> A shock, tingling or burning down the arm means that the needle touched a nerve. Stop at once, release the tourniquet, and take the needle out. Do not try to adjust it. Use the other arm (Gorski, 2024).</li>
<li><strong>Fainting.</strong> Ask before you start if the client is afraid of needles or has fainted. Let them lie down. If they go pale or sweaty, take the tourniquet off and the needle out, press, and lower the head. Ask everyone to rest for 5 minutes after (Simundic et al., 2018).</li></ul>
<p class="small">Sources for the first two points: APL (2023); Simundic et al. (2018).</p>
<p><strong>Blood cultures in brief.</strong> Take them before the first dose of antibiotic if this does not delay treatment for a very sick client. Follow your laboratory's kit for the number of sets and the volume. Clean the skin in two steps. First, scrub with 70% alcohol for 30 seconds, and let it dry. Then scrub with 2% chlorhexidine in 70% alcohol for 30 seconds, and let it dry for 1 to 2 minutes (APL, 2022). Use povidone-iodine if the client is allergic to chlorhexidine. If your laboratory's kit gives other steps, follow the kit. Fill each bottle to its mark, because too little or too much can hide an infection (APL, 2023). Fill the aerobic bottle first (APL, 2022), so that air in butterfly tubing does not go into the anaerobic one. Scrub the bottle tops too. Use a separate vein for each set, as your policy says, and write the site on each label.</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 14.6 Venipuncture for blood samples (★ critical step)", [
 (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Check the order and what the test needs: fasting, time, ice.", "The wrong timing or handling can spoil the result.", "Simundic et al. (2018)"),
 (True, "<strong>Ask the client to say their full name and date of birth, and match them to the armband, the order and the labels.</strong>", "A wrong name on a tube can lead to wrong treatment. On a blood bank sample, it can lead to death.", EFLM + "; Berta (2020)"),
 (True, "<strong>Ask about blood thinners, latex allergy, and any arm that must not be used.</strong>", "A needle in a fistula arm can damage the fistula.", EFLM + "; CANNT (2023), for the arm"),
 (False, "Seat or lay the client down. Ask about fainting. Line up the tubes in order.", "People faint. They should not be standing or on a high stool.", EFLM),
 (False, "Clean your hands. Put on new gloves.", "Gloves go on before the tourniquet, so that it is not on for too long.", EFLM),
 (False, "Put the tourniquet about 7.5 cm (a hand's width) above the site (<a href=\"#fig-veni_draw\">{{ref:veni_draw}}</a>). Find the vein with your fingertip. <strong>Keep it on for no more than 1 minute in all.</strong> The client keeps the hand open and <strong>does not pump the fist</strong>.", "Trapped blood changes many results. Pumping the fist can raise potassium falsely.", EFLM + "; Gorski (2024)"),
 (False, "Wipe the site once with 70% alcohol. <strong>Let it dry.</strong> Do not touch it again. For blood cultures, release the tourniquet once you have found the vein. Clean with alcohol and then with chlorhexidine in alcohol, as described above, and let each one dry. Put the tourniquet back on without touching the site.", "Germs from the skin spoil a blood culture. Wet alcohol stings.", EFLM + "; APL (2022), for blood cultures"),
 (True, "Pull the skin tight. Go in with the <strong>bevel up, at 5° to 30°</strong>, along the vein. If the client feels a shock or tingling, stop: <strong>release the tourniquet, take the needle out,</strong> and press.", "A low angle keeps the needle in the vein and away from deeper nerves and the artery.", EFLM + "; Gorski (2024)"),
 (False, "Hold the holder still, and push the first tube (or the discard tube) onto the needle inside it. <strong>Release the tourniquet as soon as blood flows.</strong>", "It must be off before the needle comes out, or the site will bleed into the tissue.", EFLM),
 (False, "<strong>Fill the tubes in the order of draw</strong> (Table 14.5). Let each one fill to its line. <strong>With a butterfly, if the blue tube is first, fill a discard tube before it.</strong>", "Additive that is carried into the next tube changes that result. A short blue tube gives a wrong clotting time.", EFLM),
 (False, "Turn each tube over gently once as it comes off, and at least 4 more times at the end. Never shake.", "Mixing stops clots. Shaking breaks the cells.", EFLM),
 (False, "Check that the tourniquet is off. Take the last tube out of the holder.", "The vacuum in a tube can still pull on the vein, and blood can drip from the needle.", STD),
 (True, "<strong>Cover with gauze, without pressing. Take the needle out, and press with the gauze at the same moment.</strong>", "Pressing while the needle is in hurts. Pressing as it leaves stops the bleeding and prevents a bruise.", EFLM),
 (True, "With your other hand, set off the safety device, and <strong>put the needle straight into the sharps container.</strong> Keep pressing, or ask the client to press. The arm stays straight.", "A used hollow needle can injure you. A bent arm can bruise.", EFLM + "; O. Reg. 474/07"),
 (False, "Press for about 2 minutes, or up to 10 minutes if the client takes a blood thinner. Check that the bleeding has stopped. Let the client rest for 5 minutes.", "Clotting takes longer with these drugs.", EFLM),
 (True, "<strong>Label every tube at the bedside, before you leave the client.</strong> Check each label with the client or the armband again.", "An unlabelled tube that leaves the room belongs to nobody.", EFLM + "; Berta (2020)"),
 (False, "Complete your after-care routine (Section 1.1). Send the tubes within the time that the laboratory gives. Chart the time, site and tests.", "Some tests spoil within minutes.", EFLM + "; CNO ({y:documentation})"),
]) + '''
''' + box("safety", "Blood bank samples", '''<p>A group and crossmatch sample decides which blood the client will get. Label it at the bedside, with the armband in front of you, and sign it as your blood bank asks. Never print or stick on labels in advance for this tube. A label cannot be corrected after you have walked away (Alberta Health Services [AHS], 2017). Mislabelled samples are a known cause of the most serious transfusion reaction (Berta, 2020). If any letter or number does not match, start again.</p>''') + box("life", "blood samples", '''<ul>
<li><strong>Children:</strong> take the smallest volume that the laboratory accepts, and keep track of the total. Use numbing cream and comfort holds.</li>
<li><strong>Older adults:</strong> a butterfly and a light tourniquet bruise less. Press longer.</li>
<li><strong>Anyone who has fainted before:</strong> do it lying down, and stay for a few minutes after.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li>A critical result: repeat it back, and tell the prescriber right away (Section 1.6).</li>
<li>Bleeding that does not stop, a growing lump, or numbness in the hand.</li>
<li>A result that does not fit the client. Ask about the draw: long tourniquet, fist pumping, or blood taken above an IV.</li></ul>
<h2 id="{ID}-document">Documentation example</h2>
''' + doc("0640 CBC, electrolytes and INR drawn from R median cubital vein with 21 G butterfly, 1 attempt. Discard tube used. Tourniquet on less than 1 min. 3 tubes labelled at bedside with client and armband. On warfarin: pressure x 8 min, no bleeding or swelling. Sent to lab 0650. ——— Keanu Stonefish, RPN")

PRIME = skill_open('''<p>Priming means filling the tubing with fluid to push out the air. Then you connect it and start the primary infusion: the main fluid that runs all the time.</p>{{fig:set_photo}}''',
 "IV fluids", '''<p>IV fluid is a medication. You need an order with the fluid, the rate or time, and any additive. "TKVO" (to keep the vein open) does not mean the same thing everywhere. Fraser Health (2023b) accepts it as any rate from 1 to 50 mL/h. If your policy does not define it, ask for a number. Priming is not a controlled act, but giving the fluid is (CNO, {y:scope}, {y:medication}).</p>''',
 ["Ordered IV bag", "Primary IV set (pump set if you will use a pump; see <a href=\"#fig-set_photo\">{{ref:set_photo}}</a>)", "IV pole, and pump if needed", "Alcohol wipes", "Flush syringe with 0.9% sodium chloride", "Labels for the bag and the tubing", "Clean gloves"]) + '''
{{fig:set_parts}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 14.7 Priming a set and starting a primary infusion (★ critical step)", [
 (False, "Clean your hands. Prepare in a clean, quiet place, for one client at a time (Table 12.6).", "Interruptions and two clients at once lead to mix-ups.", "Section 12.1"),
 (True, "<strong>Check the bag against the order twice as you prepare it</strong> (Section 12.1): fluid, strength, additives, volume, expiry.", "Bags look alike.", "CNO ({y:medication})"),
 (True, "Check allergies, kidney and heart disease, and the last electrolytes.", "Too much fluid, or the wrong one, can harm a client with heart or kidney disease.", "Baxter Corporation (2018b)"),
 (True, "Take off the outer wrap. Squeeze the bag. <strong>Do not use it if it leaks, is cloudy, or has bits in it.</strong>", "A leak or a cloudy look means that it may not be sterile.", KCL),
 (False, "<strong>Close the roller clamp</strong> before you spike the bag.", "An open clamp lets fluid run out and fills the line with air.", "Queensland Ambulance Service (2020); Doyle &amp; McCutcheon (2015)"),
 (False, "Take the cover off the bag port and the spike. Push the spike straight in with a twist.", "Both are sterile and open into the fluid. Spike a bag only once.", "Baxter Corporation (2018b); HSE (2026)"),
 (True, "<strong>Do not touch the spike or the port.</strong> If you do, get a new one.", "A part that has been touched is no longer sterile.", "Baxter Corporation (2018b); Berta (2020), for blood bags; HSE (2026)"),
 (False, "Hang the bag. Squeeze the drip chamber and let go, until it is <strong>one third to one half full</strong>.", "Too low, and air goes down the line. Too full, and you cannot see the drops (<a href=\"#fig-drip_chamber\">{{ref:drip_chamber}}</a>).", "Queensland Ambulance Service (2020), for filling the chamber; Doyle &amp; McCutcheon (2015), for the level"),
 (False, "Open the clamp slowly. Turn each port and the back-check valve upside down, and tap them as the fluid passes.", "Ports trap air. Slow filling makes fewer bubbles.", "Queensland Ambulance Service (2020); Doyle &amp; McCutcheon (2015)"),
 (True, "<strong>Run fluid to the very end, until no air is left.</strong>", "Air in the tubing can go into the vein.", "McCarthy et al. (2016); Queensland Ambulance Service (2020); Doyle &amp; McCutcheon (2015)"),
 (False, "Close the clamp.", "Stops the flow until you are ready.", "Queensland Ambulance Service (2020)"),
 (False, "Keep the sterile cap on the end.", "The end goes straight into the client's blood.", "Island Health (2021); HSE (2026); Doyle &amp; McCutcheon (2015)"),
 (False, "Label the bag with the client's name, additives, date, time and your initials. Label the tubing with the date that it must be changed (Section 14.6).", "A label shows the next nurse how old it is. Do not write on the bag itself; use a label.", "Fraser Health (2023b); " + DM),
 (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "<strong>Confirm two identifiers against the MAR, ask about allergies, and do the third check:</strong> the label on the bag against the MAR.", "Nothing later will show that the bag went to someone else.", "Accreditation Canada (2020), for the two identifiers; CNO ({y:medication})"),
 (False, "Hang the bag on the client's pole. If you use a pump, load the tubing (Section 14.4). Then clean your hands. Put on gloves if your risk assessment or policy calls for them.", "You have handled the bag, the pole and the labels. Germs on your hands can get into the line.", "Section 1.1; HSE (2026)"),
 (True, "Look at the site. <strong>Scrub the cap for 15 seconds and let it dry.</strong>", "Germs on the cap go into the blood.", HSE + "; Island Health (2021)"),
 (True, "Draw back for blood, and flush. <strong>Stop if there is pain, swelling or resistance.</strong>", "Never start an infusion into a line that you have not tested.", HSE + "; Island Health (2021)"),
 (True, "<strong>Trace the tubing from the client's IV site up to this bag (<a href=\"#fig-set_parts\">{{ref:set_parts}}</a>).</strong> Scrub the cap again, let it dry, and connect with a twist. Open the clamps.", "Two lines that look alike are easy to mix up.", MIVI),
 (False, "Start at the ordered rate, by pump (Section 14.4) or gravity (Section 14.5). Secure the tubing with a loop that does not pull.", "A loop takes the strain if the tubing is caught.", STD),
 (False, "Stay for the first few minutes. Watch the drops, the site and the client. Come back within the hour.", "Most set-up errors show early.", STD),
 (False, "Complete your after-care routine (Section 1.1). Chart the fluid, rate, time and site. Start the intake and output record (Section 8.3).", "The record is the only way to see fluid build up.", "CNO ({y:documentation})"),
]) + '''
<p class="small">Source note: For steps 5 and 8 to 11, no open Ontario or Canadian guideline, standard or policy was found in December 2026. An Australian ambulance service procedure, a review of air embolism and a Canadian open textbook are cited instead.</p>
{{fig:drip_chamber}}
''' + box("judge", "bubbles", '''<p>A student sees a line of tiny bubbles in the tubing, and pulls the IV out. That is not needed. Most people tolerate small bubbles. Air becomes dangerous in larger amounts: sources say that about 10 mL can have serious effects (Doyle &amp; McCutcheon, 2015). Close the clamp, stretch the tubing, and flick the bubbles up to the drip chamber, or draw them out at a port with a sterile syringe. Be much stricter with a central line, with infants, and with a client who has a hole between the sides of the heart.</p>''') + box("life", "IV fluids", '''<ul>
<li><strong>Children:</strong> always use a pump. Work from the weight-based order, and hang a bag or a small chamber that does not hold more than a few hours of fluid, as policy says.</li>
<li><strong>Older adults, and heart or kidney disease:</strong> fluid overload can come quickly. Listen to the lungs and weigh the client daily.</li>
<li><strong>At home:</strong> teach the client who to call, how to close the clamp, and what a good site looks like.</li></ul>''') + '''
<h2 id="{ID}-subcut">Fluid under the skin (hypodermoclysis)</h2>
<p>Not every dry client needs an IV. Fluid can also run slowly into the fat under the skin. It is used for mild or moderate dehydration, most often in long-term care and palliative care, when a client cannot drink enough. It is not for shock, severe dehydration, or anyone who needs fluid fast. It needs an order, and it has to fit the client's goals of care. The main points of a Winnipeg guide (Winnipeg Regional Health Authority [WRHA], 2025):</p>
<ul>
<li><strong>Stop and ask first</strong> if the client has heart failure or fluid overload, a bleeding or clotting disorder, a blood thinner, a lot of edema, very little fat, or broken skin at the sites (Island Health, 2017; WRHA, 2018).</li>
<li><strong>Read the order.</strong> It names the reason, the solution, the rate, the total volume and when to reassess. The usual solution is 0.9% sodium chloride.</li>
<li><strong>Choose the thigh or the abdomen.</strong> The upper arm is second choice. Use a separate line for the fluid, label it "hypodermoclysis only", and give no medication through it.</li>
<li><strong>Run it slowly.</strong> Winnipeg uses 30 to 50 mL an hour, and no more than 1,000 to 1,500 mL in 24 hours. Island Health (2017) in British Columbia starts at 30 mL an hour, allows up to 100 mL an hour if it is tolerated, and sets a limit of 1,000 mL a day at each site. Follow the order and your policy.</li>
<li><strong>Check the site and the client every hour while it runs.</strong> Some soft swelling is expected. Change the site for redness, pain, a leak, or fluid that pools and does not absorb.</li>
<li><strong>Change the site</strong> every 24 to 48 hours, or after 1.5 to 2 L. Use new tubing with each new site, and a new bag every 24 hours.</li>
<li><strong>Stop, and call at once,</strong> for shortness of breath, a new cough, full neck veins, restlessness, or new confusion. These can be fluid overload or a salt imbalance.</li>
</ul>
<h2 id="{ID}-report">What to report</h2>
<ul><li>Shortness of breath, new crackles, fast weight gain or a falling oxygen saturation. Slow the fluid to the lowest rate that policy allows, sit the client up, and call.</li>
<li>An order that does not fit: for example, fluid with potassium when the client has passed no urine.</li>
<li>Sudden shortness of breath after a line came apart (see air embolism, Section 14.11).</li></ul>
''' + sbar("\"This is Ifeoma Obi, student nurse with Daniela Moretti, RN, on 5 East. Mr. Castonguay in bed 12 is short of breath, 4 hours into his IV fluid.\"",
 "\"He is 81, and has heart failure. He came in with dehydration. He has 0.9% sodium chloride at 125 mL/h, 500 mL so far, and 150 mL of urine.\"",
 "\"His breathing rate is 26, and his saturation is 91% on room air. It was 96% this morning. I hear crackles at both bases. I think that he has too much fluid.\"",
 "\"We have sat him up, and slowed the IV to 20 mL/h under our directive. Can you come and see him now, and tell us if you want the fluid stopped?\"") + '''
<h2 id="{ID}-document">Documentation example</h2>
''' + doc("1030 1,000 mL 0.9% NaCl started at 75 mL/h by pump to 22 G R forearm as ordered. Blood return present, flushed with 5 mL, no pain. Line traced. Tubing labelled for change. 1045 infusing well, site soft and dry, resps 18, chest clear. Intake and output started. ——— Ifeoma Obi, BScN student")

PUMP = skill_open('''<p>An infusion pump pushes fluid at a set rate and sounds an alarm when something stops the flow (<a href="#fig-pump_channels">{{ref:pump_channels}}</a>). It is more exact than gravity. It is also very obedient: it will run the wrong drug, at the wrong rate, into the wrong client, if that is how it was set. In an analysis of Canadian incidents with portable pumps, some of them fatal, wrong programming was one of the most common problems (Institute for Safe Medication Practices Canada [ISMP Canada], 2021).</p>''',
 "pumps", '''<p>The pump is a tool. The controlled act is giving the drug or fluid, which needs an order (CNO, {y:scope}). Use only pumps that you have been trained on. Use a pump for every central line, all opioid and high-alert infusions, all children, and any drug that your IV manual lists (Doyle &amp; McCutcheon, 2015). Students do not program a patient-controlled analgesia (PCA) pump alone.</p>''',
 ["Infusion pump, plugged in, with a current inspection sticker", "Tubing made for that pump", "Order, electronic medication administration record (eMAR) and bag label", "Labels for each line", "A second nurse for high-alert drugs"]) + '''
{{fig:pump_channels}}
{{tab:pump_check}}
<h2 id="{ID}-library">What a smart pump can do, and what it cannot</h2>
<p>A smart pump holds a <strong>drug library</strong>: a list of drugs, strengths and dose limits for each type of unit. A <strong>soft limit</strong> is a warning that you can pass. A <strong>hard limit</strong> cannot be passed (Sproul &amp; Newman, 2023). The library works only if you choose the right care area and the right drug. It is skipped completely if you run a drug as "basic infusion". It cannot tell that the bag is wrong, that the order has changed, or that the line goes to another client.</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 14.9 Programming an infusion pump (★ critical step)", [
 (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Do the medication checks (Section 12.1). <strong>Work out the rate yourself first.</strong> For a fluid: volume ÷ hours = mL/h.", "If you know the answer, you will notice when the screen is wrong.", STD),
 (False, "Prime the tubing (Section 14.3). Close the roller clamp, then load the tubing as the pump shows (<a href=\"#fig-pump_hands\">{{ref:pump_hands}}</a>).", "A closed clamp stops fluid from running in while the door is open.", "Manufacturer's instructions"),
 (False, "Turn the pump on. <strong>Answer \"new client?\" truthfully,</strong> and choose the right care area.", "Old settings and the wrong care area bring the wrong limits.", "Sproul &amp; Newman (2023); " + POL),
 (True, "<strong>Choose the drug or fluid from the library.</strong> Match the strength on the screen to the strength on the bag label.", "A tenfold error in strength gives a tenfold error in dose.", "Sproul &amp; Newman (2023); ISMP Canada (2021)"),
 (True, "Enter the rate or dose, then the volume to be infused (VTBI). <strong>Look at the unit each time:</strong> mL/h, mg/h, mcg/kg/min. Enter the weight if it asks, in kilograms.", "In one test, pairs of nurses found 28 of 32 planned pump errors. In 3 of the 4 that they missed, the pump was set in micrograms.", "ISMP Canada (2006, 2021)"),
 (False, "Set the VTBI a little below what the bag holds.", "The pump will tell you before the bag runs dry and air enters the line.", POL),
 (False, "<strong>If a warning appears, stop.</strong> Check the order, the units and the weight. Do not pass a soft limit until you know why it appeared. Ask pharmacy.", "Warnings that are passed by habit do not protect anyone.", "Sproul &amp; Newman (2023)"),
 (True, "<strong>For a high-alert drug, get an independent double check</strong> before you press start (Section 12.2). The second nurse works it out alone, from the order, without being told your answer.", "A person who is told the answer tends to see that answer.", "Colquhoun &amp; Koczmara (2005); ISMP Canada (2024)"),
 (True, "<strong>Trace the line from the client to the pump and the bag</strong> (<a href=\"#fig-syringe_pumps\">{{ref:syringe_pumps}}</a>). Label it near the client and near the pump.", "In a simulation, about 8% of line-tracing tasks went wrong when clients had several lines.", MIVI),
 (False, "Clean your hands. Put on gloves if your risk assessment or policy calls for them.", "You have handled the pump, the pole and the labels. Germs on your hands can get into the line.", "Section 1.1; HSE (2026)"),
 (True, "<strong>Scrub the cap for 15 seconds, let it dry, and flush.</strong> Stop if there is pain, swelling or resistance.", "Germs on the cap go into the blood. A pump can push fluid into the tissue with no alarm.", HSE + "; Island Health (2021)"),
 (False, "Scrub the cap again, let it dry, and connect. Open the clamps, and press start.", "A closed clamp stops the flow.", MIVI),
 (False, "Look at the drip chamber and the first screen. Come back in 15 minutes, then at least hourly. Compare the volume infused with the bag.", "A running pump is not proof that the fluid is going into the vein.", STD),
 (False, "Complete your after-care routine (Section 1.1). Chart the drug, rate, time and double check.", "The next nurse starts from your numbers.", "CNO ({y:documentation})"),
]) + '''
{{fig:pump_hands}}
''' + table("Table 14.10 What the alarm may mean", ["Alarm", "Look for", "Do not"], [
 ("Occlusion below the pump", "Closed clamp, kink, bent arm, <strong>infiltrated site</strong>", "Do not press start again and again. Look at the site first. Let the pressure out as the pump's guide says, so that a sudden dose is not pushed in."),
 ("Occlusion above the pump", "Closed roller clamp, spike not through, empty bag", "Do not raise the rate."),
 ("Air in line", "Low drip chamber, empty bag, loose join", "Do not run the air into the client."),
 ("Infusion complete", "Next bag, or a secondary that has ended", "Do not silence it and leave."),
 ("Low battery", "Plug pulled out", "Do not switch it off if the drug is keeping the client alive."),
], "General guide. Each pump has its own messages. Never turn alarms down so far that nobody can hear them.") + '''
<h2 id="{ID}-pca">Programming a PCA pump</h2>
<p>A PCA pump gives an opioid, so a small error can stop someone's breathing. Section 7.5 explains how to monitor the client. ISMP Canada staff recommend an independent double check, charted by both nurses, at four times: <strong>the first set-up, every change of setting, every change of the drug bag or cassette, and every transfer</strong> (Colquhoun &amp; Koczmara, 2005). The second nurse checks each of these on the screen against the order:</p>
<ol>
<li>the right client, and the right line: IV, not epidural</li>
<li>the drug, and the strength on the cassette in mg/mL or mcg/mL</li>
<li>the strength that was typed into the pump: it must be the same</li>
<li>the dose for each press, and the lockout time in minutes</li>
<li>the continuous rate, if any, and the hourly or 4-hour limit</li>
<li>the tubing, traced to the client, with a back-check valve if another fluid runs in the same line.</li>
</ol>
<p>Lock the pump, and keep the key or code safe. An error that everyone fears here is the strength: if the cassette holds 5 mg/mL and the pump is told 1 mg/mL, each press gives five times the dose.</p>
{{fig:syringe_pumps}}
''' + box("rn", "Potassium by pump: work out the mmol per hour", '''<p>The pump shows mL/h. The danger of potassium is in <strong>mmol/h</strong>, so work that out before you press start.</p>
<p><strong>Example.</strong> A premixed bag holds 40 mmol of potassium chloride in 1,000 mL. The order is 125 mL/h. 40 mmol ÷ 1,000 mL × 125 mL/h = <strong>5 mmol/h</strong>.</p>
<p>The Canadian label for this kind of bag gives these limits: in general no more than <strong>10 mmol/h</strong> or 120 mmol in a day, and never more than <strong>20 mmol/h</strong> without cardiac monitoring (Baxter Corporation, 2018b). Your hospital's limit may be lower. If the sum is over the limit, do not start. Call the prescriber and pharmacy.</p>
<ul><li><strong>Before:</strong> read the last potassium and creatinine, and check the urine output. Kidneys that fail cannot clear potassium. Ask pharmacy about other drugs that raise it.</li>
<li><strong>During:</strong> repeat the potassium as ordered. High potassium often gives no symptoms until the heart rhythm changes. Weakness, tingling, confusion or a slow or irregular pulse means stop the infusion and call.</li>
<li><strong>At the site:</strong> potassium irritates tissue. Pain or redness needs a look at the vein, and not only a slower rate.</li>
<li><strong>With a fluid order that changes:</strong> work out the mmol/h again. A higher rate also gives more potassium.</li></ul>''') + box("life", "pumps", '''<ul>
<li><strong>Infants and children:</strong> use pumps that allow small rates, and check the weight that was entered. A misplaced decimal matters most in the smallest client.</li>
<li><strong>Older adults:</strong> alarms at night disturb sleep and frighten people who are confused. Fix the cause early.</li>
<li><strong>Walking with a pump:</strong> unplug, coil the cord, keep the IV arm on the pole side, and plug it in again after. The pole rolls and can cause a fall.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li>Any programming error, even if no harm is seen. Assess the client first, then call.</li>
<li>A pump that gives too much, too little, or an alarm that you cannot explain. Take it out of use, tag it, and keep the settings and tubing for review.</li></ul>
<h2 id="{ID}-document">Documentation example</h2>
''' + doc("1400 Heparin 25,000 units/500 mL started at 18 mL/h (900 units/h) by pump, library entry \"Heparin, Medicine\". Independent double check of order, strength, rate and line with S. Gauthier, RN. Line traced and labelled. 1415 infusing, site clear, 5 mL infused. ——— Daniela Moretti, RN")
