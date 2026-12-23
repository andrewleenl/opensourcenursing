# Figures for Chapter 11. Each Commons image was viewed, and its licence and size checked, on December 19, 2026.
# December 21, 2026: every picture viewed again; finger, strip, np and throat are now open images (finger and np built by
# photo_sets_ch11.py). strip_how, port, tubes, midstream, woundmap and levine keep their drawings: no open picture
# that teaches the same point was found.
FIGS = {
 # intro
 # 11.1
 "finger": dict(photo="cns11_finger_photo.jpg", source=[
     dict(kind="Images", title="Suitable puncture sites for capillary blood testing (panel b)", author="Rice University, OpenStax", url="https://openstax.org/books/clinical-nursing-skills/pages/10-4-blood-sampling", place="Clinical Nursing Skills, Figure 10.13", licence="CC BY-NC-SA 4.0", licence_url="https://creativecommons.org/licenses/by-nc-sa/4.0/"),
     dict(title="DSC 1141", author="British Columbia Institute of Technology (BCIT)", prep="via", url="https://openstax.org/books/clinical-nursing-skills/pages/10-4-blood-sampling", place="OpenStax, Clinical Nursing Skills, Figure 10.12", licence="CC BY 4.0", licence_url="https://creativecommons.org/licenses/by/4.0/")],
   change="Panel (b) of the drawing cut out without its label; numbered and placed side by side.",
   alt="Two pictures. 1, a drawing of a hand, palm up, with the sides of the pads of the middle and ring fingers shaded. 2, a photo: a gloved hand holds a client's finger to the end of a test strip in a glucose meter. A drop of blood from the side of the fingertip runs into the strip, and a gauze square is ready under the finger.",
   cap="Use the side of the pad of the middle or ring finger (1), and change fingers each time. Let the drop flow into the strip (2). Never use a swollen, bruised or cold finger."),
 "lancets": dict(photo="cns11_lancet_types_photo.jpg", source=[dict(kind="Photos", title="(20250417) Blood glucose meter 01", author="Roy Zuo", prep="via", place="Wikimedia Commons", url="https://commons.wikimedia.org/wiki/File:(20250417)_Blood_glucose_meter_01.jpg", licence="CC BY-SA 4.0", licence_url="https://creativecommons.org/licenses/by-sa/4.0/"), dict(title="Box of lancets", author="BrokenSphere", prep="via", place="Wikimedia Commons", url="https://commons.wikimedia.org/wiki/File:Box_of_lancets.JPG", licence="CC BY-SA 3.0", licence_url="https://creativecommons.org/licenses/by-sa/3.0/")], change="Cropped, numbered and placed side by side.",
   alt="Two photographs of lancets. 1, a clear plastic bag full of small blue lancets, with one lancet beside it on a white table. Each has a round cap over the needle. 2, a clear plastic box of safety lancets. Each is a short white plastic body with a round blue cap.",
   cap="Two kinds of lancet. 1, for a home lancing pen: they are for one person's own use. 2, single-use safety lancets: each one punctures once and then locks, so it cannot be used on a second client. Where nurses test many clients, use this kind."),
 "lo": dict(title="Low Blood Sugar - Glucose Monitor - 50191694906.jpg",
   alt="Photograph of a glucose meter with a test strip in it. The screen shows the letters Lo instead of a number.",
   cap="\"Lo\" is a result, not an error. The glucose is below what the meter can measure. Treat the client first."),
 # 11.2
 "strip": dict(title="Visually read a urine test strip by comparing it with the color key provided by the manufacturer. Color chart from Urinox-10 urine test strips by Diagnox is shown in this image.jpg", file="cns11_strip_packet.jpg", author="Hxa098020",
   alt="Photograph of two bare hands holding an open packet of urine test strips. The inside of the packet is printed with a colour chart: one row of colour blocks, with a reading time, for each test. A used strip lies along the left edge of the chart, so that each pad lines up with its row.",
   cap="Compare each pad with the chart on the bottle or packet that the strip came from, row by row, at the time the label gives for that pad. Do not let a wet strip touch the chart. The hands in this photo are bare: wear gloves."),
 "cup": dict(title="Urine sample for Culture and Sensitivity.jpg",
   alt="Photograph of a gloved hand holding a clear plastic specimen cup of yellow urine with a blue screw lid. There is no label on the cup that can be seen.",
   cap="A urine specimen in a sterile, screw-cap container. What is missing? A label. Put it on the cup, not on the lid."),
 # 11.4
 # 11.5
 # 11.6
 "port": dict(photo="cns11_port_photo.jpg", source=dict(kind="Photo", title="Foley Catheter with Collection Bag and Leg Strap", author="Landon Cerny", place="Nursing Assistant (Open RN)", url="https://wtcs.pressbooks.pub/nurseassist/chapter/5-8-assistance-with-toileting/", licence="CC BY 4.0", licence_url="https://creativecommons.org/licenses/by/4.0/"), change="Two parts enlarged and numbered.",
   alt="Two parts of one photograph of a manikin's leg with a urinary catheter. 1, a strap holds the catheter to the thigh, and clear drainage tubing curves down the leg and onto the bed. 2, a close-up of the start of the tubing, beside the strap: a small blue port with a screw-shaped end stands out from the clear connector.",
   cap="The sampling port, on a manikin. 1, it is at the top of the drainage tubing, where the catheter joins it. 2, close up: the blue port takes a needle-free syringe. If you must clamp, clamp the tubing below the port."),
 "jug24": dict(photo="cns11_jug24_photo.jpg", source=dict(kind="Photo", title="Trace metal-free 24 hour urine container", author="K. Johnson-Arbor, E. Tefera and J. Farrell Jr.", place="Wikimedia Commons", url="https://commons.wikimedia.org/wiki/File:Trace_metal-free_24_hour_urine_container.jpg", licence="CC BY 4.0", licence_url="https://creativecommons.org/licenses/by/4.0/"),
   change="Cropped and enlarged by OpenStax for Clinical Nursing Skills, Figure 10.2.",
   alt="Photograph of a large orange plastic jug lying on a table. It has a wide white screw cap, a moulded handle and a label that says trace element controlled.",
   cap="A container for a 24-hour urine collection. The label says \"trace element controlled\": this one is made for tests of metals, such as copper. Another test may need another container, so read the label first."),
 "stool": dict(title="Stool specimen container.jpg",
   alt="Photograph of a clear plastic stool specimen tube with a blank label. Its blue screw cap lies beside it, with a small spoon attached to the cap.",
   cap="A stool container with a spoon built into the cap."),
 "fit": dict(title="Faecal Immunochemical Testing.jpg",
   alt="Photograph of a fecal immunochemical test tube. The green cap has been taken off and has a thin stick with grooves at its end.",
   cap="A fecal immunochemical test (FIT) tube. Only the grooves at the end of the stick need stool. The tube in your client's kit may look different."),
 # 11.7
 "np": dict(photo="cns11_np_place_margin_photo.jpg", source=[
     dict(kind="Images", title="Man undergoes a COVID-19 swab test D", author="Navy Medicine (U.S. Navy)", prep="via", url="https://commons.wikimedia.org/wiki/File:Man_undergoes_a_COVID-19_swab_test_D.jpg", place="Wikimedia Commons", licence="Public domain", licence_url="https://creativecommons.org/publicdomain/mark/1.0/"),
     dict(title="Nasopharyngeal (NP) specimen collection steps", author="Centers for Disease Control and Prevention", prep="from the", url="https://archive.cdc.gov/www_cdc_gov/coronavirus/2019-ncov/downloads/lab/NP_Specimen_Collection_Infographic_FINAL_508.pdf", place="CDC archive", licence="Public domain", licence_url="https://creativecommons.org/publicdomain/mark/1.0/")],
   change="Cropped, numbered and placed side by side. White margin added.",
   alt="Three pictures. 1, a photo of a man's face in profile, while a gloved hand passes a thin swab straight back into his nostril. 2, a drawing of the inside of the nose, labelled proper swab placement: the swab lies level along the floor of the nose, just above the hard palate, and its tip reaches the back of the nose. 3, the same drawing, labelled improper swab placement and crossed out: the swab points up toward the top of the nose.",
   cap="A nasopharyngeal swab. 1 and 2, it follows the floor of the nose, straight back and parallel to the roof of the mouth, until it reaches the back. Aim for the ear. 3, wrong: a swab that points up toward the eyes hurts, and does not reach the nasopharynx."),
 "throat": dict(title="Throat Culture.png", file="cns11_throat.jpg", author="BruceBlaus", crop=(0, 0.4, 1, 1),
   alt="Medical drawing of a throat swab, seen from the front, with the face shown from the nose down. One gloved hand holds a wooden tongue depressor on the tongue. The other gloved hand touches a swab to one tonsil at the back of the open mouth. Labels: swab, tonsils, tongue depressor.",
   cap="A throat swab touches both tonsils and the back wall of the throat, and nothing else: not the tongue, the cheeks or the teeth."),
 "vtm": dict(title="Nasopharyngeal and oropharyngeal Swabs in VTM for SARS-CoV-2 Detection.jpg",
   alt="Photograph of many small plastic tubes with white caps standing in a white rack, with two red-capped tubes in a blue rack behind them.",
   cap="Swabs in tubes of transport medium, waiting to be tested. One wrong label in a rack like this could be impossible to trace."),
 # 11.8
 "levine": dict(photo="cns11_levine_margin_photo.jpg", source=dict(kind="Image", title="Wound Culture (Gloved)", author="BruceBlaus", prep="via", place="Wikimedia Commons", url="https://commons.wikimedia.org/wiki/File:Wound_Culture_(Gloved).png", licence="CC BY-SA 4.0", licence_url="https://creativecommons.org/licenses/by-sa/4.0/"), change="Cropped. White margin added.",
   alt="Drawing of a foot with a small open wound on top. A gloved hand holds gauze beside the wound, and the tip of a swab touches the wound bed. Labels: wound and swab stick.",
   cap="Swabbing a shallow wound with the Levine technique, after cleaning it. Press the moist tip into clean, red, living tissue while you turn it over 1 cm². Do not swab pus, slough, eschar or the skin around the wound."),
 # Added December 21, 2026 (more open images). Each was viewed, and its licence read on its own page.
 "urine_culture": dict(title="Urine cultured on Oxoid Brilliance UTI Agar plate.jpg", author="Nathan Reading",
   alt="Photograph of a round culture plate seen from above. Streaks of dark blue colonies cover the upper half, and pink and purple colonies cover the lower half, on pale agar.",
   cap="A urine culture. The laboratory spreads the urine on a plate and grows what is in it. Germs from the skin grow too, which is why the way the specimen is collected matters."),
 "transport_swab": dict(title="Sterile charcoal transport swab.jpg",
   alt="Photograph of a swab kit on a grey surface. A long white swab with a black cap lies across a clear tube. The tube holds black transport medium at one end and has a blank label with spaces for the client's details.",
   cap="A swab with its tube of transport medium. Check that the kit is in date, and label the tube at the bedside."),
}
