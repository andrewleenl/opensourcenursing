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
 "meter": dict(title="(20250417) Blood glucose meter 01.jpg",
   alt="Photograph of a clear plastic bag full of small blue lancets, with one lancet beside it on a white table. Each has a round cap over the needle.",
   cap="Lancets that fit a home lancing pen. They are for one person's own use. Where nurses test many clients, use safety lancets that lock after one puncture."),
 "lo": dict(title="Low Blood Sugar - Glucose Monitor - 50191694906.jpg",
   alt="Photograph of a glucose meter with a test strip in it. The screen shows the letters Lo instead of a number.",
   cap="\"Lo\" is a result, not an error. The glucose is below what the meter can measure. Treat the client first."),
 # 11.2
 "strip": dict(title="Visually read a urine test strip by comparing it with the color key provided by the manufacturer. Color chart from Urinox-10 urine test strips by Diagnox is shown in this image.jpg", file="cns11_strip_packet.jpg", author="Hxa098020",
   alt="Photograph of two bare hands holding an open packet of urine test strips. The inside of the packet is printed with a colour chart: one row of colour blocks, with a reading time, for each test. A used strip lies along the left edge of the chart, so that each pad lines up with its row.",
   cap="Compare each pad with the chart on the bottle or packet that the strip came from, row by row, at the time the label gives for that pad. Do not let a wet strip touch the chart. Wear gloves."),
 "cup": dict(title="Urine sample for Culture and Sensitivity.jpg",
   alt="Photograph of a gloved hand holding a clear plastic specimen cup of yellow urine with a blue screw lid. There is no label on the cup that can be seen.",
   cap="A urine specimen in a sterile, screw-cap container. What is missing? A label. Put it on the cup, not on the lid."),
 # 11.4
 # 11.5
 # 11.6
 "stool": dict(title="Stool specimen container.jpg",
   alt="Photograph of a clear plastic stool specimen tube with a blank label. Its blue screw cap lies beside it, with a small spoon attached to the cap.",
   cap="A stool container with a spoon built into the cap."),
 "fit": dict(title="Faecal Immunochemical Testing.jpg",
   alt="Photograph of a fecal immunochemical test tube. The green cap has been taken off and has a thin stick with grooves at its end.",
   cap="A fecal immunochemical test (FIT) tube. Only the grooves at the end of the stick need stool. The tube in your client's kit may look different."),
 # 11.7
 "np": dict(photo="cns11_np_photo.jpg", source=[
     dict(kind="Images", title="Man undergoes a COVID-19 swab test D", author="Navy Medicine (U.S. Navy)", prep="via", url="https://commons.wikimedia.org/wiki/File:Man_undergoes_a_COVID-19_swab_test_D.jpg", place="Wikimedia Commons", licence="Public domain", licence_url="https://creativecommons.org/publicdomain/mark/1.0/"),
     dict(title="Nasopharyngeal swab (Figure 10.6)", author="Rice University, OpenStax", url="https://openstax.org/books/clinical-nursing-skills/pages/10-3-sputum-collection", place="Clinical Nursing Skills", licence="CC BY-NC-SA 4.0", licence_url="https://creativecommons.org/licenses/by-nc-sa/4.0/")],
   change="Cropped, numbered and placed side by side.",
   alt="Two pictures. 1, a photo of a man's face in profile, head level, while a gloved hand passes a thin swab straight back into his nostril, level with the floor of the nose. 2, a line drawing of the inside of the head from the side: a hand passes a swab back through the nasal cavity, above and parallel to the roof of the mouth.",
   cap="A nasopharyngeal swab follows the floor of the nose, straight back and parallel to the roof of the mouth. Aim for the ear, not for the eyes."),
 "throat": dict(title="Throat Culture.png", author="BruceBlaus", crop=(0, 0.4, 1, 1),
   alt="Medical drawing of a throat swab, seen from the front, with the face shown from the nose down. One gloved hand holds a wooden tongue depressor on the tongue. The other gloved hand touches a swab to one tonsil at the back of the open mouth. Labels: swab, tonsils, tongue depressor.",
   cap="A throat swab touches both tonsils and the back wall of the throat, and nothing else: not the tongue, the cheeks or the teeth."),
 "vtm": dict(title="Nasopharyngeal and oropharyngeal Swabs in VTM for SARS-CoV-2 Detection.jpg",
   alt="Photograph of many small plastic tubes with white caps standing in a white rack, with two red-capped tubes in a blue rack behind them.",
   cap="Swabs in tubes of transport medium, waiting to be tested. One wrong label in a rack like this could be impossible to trace."),
 # 11.8
 "levine": dict(title="Wound Culture (Gloved).png", crop=(0, 0, .485, 1),
   alt="Drawing of a foot with a small open wound on top. A gloved hand holds gauze beside the wound, and the tip of a swab touches the wound bed. The label reads shallow wound culture.",
   cap="Swabbing a shallow wound. For the Levine technique, clean the wound first, moisten the tip with sterile saline, and press it into clean, red, living tissue while you turn it over 1 cm². Pressing brings up fluid from below the surface. Do not sweep it in a zigzag, and do not swab pus, slough, eschar or the skin around the wound."),
 # Added December 21, 2026 (more open images). Each was viewed, and its licence read on its own page.
 "lancets": dict(title="Box of lancets.JPG",
   alt="Photograph of a clear plastic box that holds about fifteen single-use safety lancets. Each is a short white plastic body with a round blue cap.",
   cap="Single-use safety lancets. Each one punctures once and then locks, so it cannot be used on a second client."),
 "urine_culture": dict(title="Urine cultured on Oxoid Brilliance UTI Agar plate.jpg", author="Nathan Reading",
   alt="Photograph of a round culture plate seen from above. Streaks of dark blue colonies cover the upper half, and pink and purple colonies cover the lower half, on pale agar.",
   cap="A urine culture. The laboratory spreads the urine on a plate and grows what is in it. Germs from the skin grow too, which is why the way the specimen is collected matters."),
 "transport_swab": dict(title="Sterile charcoal transport swab.jpg",
   alt="Photograph of a swab kit on a grey surface. A long white swab with a black cap lies across a clear tube. The tube holds black transport medium at one end and has a blank label with spaces for the client's details.",
   cap="A swab with its tube of transport medium. Check that the kit is in date, and label the tube at the bedside."),
}
