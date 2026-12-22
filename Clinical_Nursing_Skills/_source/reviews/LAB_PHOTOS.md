# Photographs for the lab

No figure in the book is drawn for it. Each place on this list now has an open image, a table, or nothing. A photograph of your own
equipment would be better, because students would see what is in their lab. Nothing here holds up the book.

## Rules for every photograph

- At least 1,200 pixels on the long side. Even light, plain background, sharp labels.
- Demonstration stock only. No client names, wristbands, charts or screens.
- Written consent from every person in the photo, even if only their hands show. Keep the forms with the college.
- Canadian labels, in English or both languages. No "IU" on insulin.
- Show the practice that the book teaches: gloves where the step asks for them, sharps and cylinders secured.
- One step in each photo. In a series, keep the same angle and the same distance. Numbers and arrows are added afterwards, in the book's colours.
- Positions only for back blows and thrusts. Never strike or thrust on a person.

## How to add one

1. Save it as `assets/img/cnsNN/cnsNN_name.jpg`, at most 1,600 pixels on the long side.
2. In `figures_chNN.py`, find the name in the table below, or add it. Give it `photo="cnsNN_name.jpg"` and
   `source=dict(title="What it shows", author="Your name", place="this book", url="https://opensourcenursing.ca", licence="CC BY-NC-SA 4.0", licence_url="https://creativecommons.org/licenses/by-nc-sa/4.0/")`.
   Write the alt text and the caption from what the photo shows. Then run `python resolve_figures.py NN`.
3. For a new figure, put `{{fig:name}}` in the chapter text where it belongs, and build the chapter.
4. Chapter 13 keeps the same details in `figures.py`: `"PHOTO"` for the licence, and the source in `PHOTO`.

You can also give the photos to Claude Code and ask it to add them.

## No open picture exists (December 21, 2026)

Open sources have no picture that shows these points correctly. The figure number says where the point is now: a table, or only the steps.

| Done | Figure | Folder | Name in the source | What the figure teaches |
|---|---|---|---|---|
| [ ] | Table 2.5 | `cns02` | `missed` | The areas most often missed. |
| [ ] | Table 3.6 | `cns03` | `tilt30` | A 30-degree tilt keeps pressure off both the sacrum and the hip bone. |
| [ ] | none now | `cns03` | `slider` | A pair of slider sheets. |
| [ ] | none now | `cns03` | `drawsheet` | Placing a pair of slider sheets by turning the client from side to side. |
| [ ] | Table 3.13 | `cns03` | `chair` | Placing the wheelchair. |
| [ ] | none now | `cns03` | `stairs` | Up with the good, down with the bad. |
| [ ] | Table 3.16 | `cns03` | `controls` | The parts of a floor lift. |
| [ ] | Table 3.22 | `cns03` | `fit` | Fitting crutches and a cane. |
| [ ] | none now | `cns04` | `mouth_unconscious` | On the side, with the face turned down, fluid runs out of the mouth. |
| [ ] | none now | `cns04` | `eye_wipe` | Wipe from the inner corner to the outer corner, with water only. |
| [ ] | none now | `cns04` | `tilt30` | A tilt of about 30 degrees takes weight off both the sacrum and the hip bone. |
| [ ] | Table 8.3 | `cns08` | `feeding_position` | Position for eating: upright, as close to 90° as is safe, feet supported, head in the middle and tipped slight. |
| [ ] | Table 9.3 | `cns09` | `bedpan_place` | The end that goes under the buttocks is different for each pan. |
| [ ] | Table 9.9 | `cns09` | `scan_probe` | Aim until the dark bladder is in the middle of the screen. |
| [ ] | Table 9.16 | `cns09` | `male_balloon` | Urine can flow while the balloon is still in the urethra. |
| [ ] | none now | `cns09` | `sheath` | The gap, the spiral and the 30-minute check prevent the most serious injuries. |
| [ ] | none now | `cns09` | `wick` | Good placement prevents leaks. |
| [ ] | Table 10.6 | `cns10` | `footstool` | The same toilet, with and without a low footstool. |
| [ ] | Table 10.10 | `cns10` | `enema_bag` | The parts of a large-volume enema set: bag, tubing, clamp and tip. |
| [ ] | none now | `cns10` | `enema_how` | Height sets the pressure. |
| [ ] | none now | `cns11` | `strip_how` | Technique and timing for a urine test strip. |
| [ ] | none now | `cns11` | `port` | Take catheter urine from the sampling port. |
| [ ] | Table 12.14 | `cns12` | `measure` | Measure in millilitres. |
| [ ] | none now | `cns12` | `patch` | Changing a patch. |
| [ ] | none now | `cns12` | `nose` | Use the opposite hand and aim away from the septum. |
| [ ] | Table 14.26 | `cns14` | `air` | What to do if you think that air has entered a line. |
| [ ] | Table 15.14 | `cns15` | `irrigate` | Irrigating a wound. |
| [ ] | Table 16.4 | `cns16` | `cough` | A splinted cough, and the huff. |
| [ ] | none now | `cns16` | `sputum` | Look at the sample before you send it. |
| [ ] | Table 17.12 | `cns17` | `bleeding` | Blood follows gravity. |
| [ ] | none now | `cns17` | `measure` | Measure both legs. |
| [ ] | Table 17.16 | `cns17` | `fit` | Two fingers should slide in between the sleeve and the leg (Moore et al., 2013). |
| [ ] | none now | `cns18` | `strap` | Where the strap goes. |
| [ ] | Table 19.12 | `cns19` | `pads` | Pad 2 belongs on the side of the chest, under the armpit. |
| [ ] | none now | `cns19` | `aedhands` | Press the whole pad flat, edges too. |
| [ ] | Table 19.18 | `cns19` | `position` | Choose a position, then keep it. |
| [ ] | Table 20.5 | `cns20` | `prepost` | Screening for serious heart disease with a pulse oximeter (Narvey et al., 2017). |
| [ ] | Table 20.24 | `cns20` | `cheek` | Aim along the inside of the cheek, and let the child swallow between squirts. |

## Photographs to take first (19 figures)

The row says what is there now.

| Done | Figure | Folder | Name in the source | What to show |
|---|---|---|---|---|
| [ ] | 1.7 | `cns01` | `call_pad` | The pad under a hand, and the pad beside a cheek. Now a chart. |
| [ ] | 2.2 | `cns02` | `pump` | A cupped, dry palm with the rub in it, under a dispenser beside a bed. No rings or bracelets. It can also be the first panel of 2.5. |
| [ ] | 2.3 | `cns02` | `rubsteps` | Photos of the movements: palm to palm, back of the hand, between the fingers, thumb, fingertips in the palm, and dry hands. Now an open illustration. |
| [ ] | Table 3.6 | `cns03` | `tilt30` | From the foot of the bed: a manikin tilted about 30 degrees onto a wedge or pillow behind the back, hips off the mattress. No open photo exists. |
| [ ] | none now | `cns03` | `slider` | From the side: a pair of slider sheets under a manikin, the edge of each sheet in view, in two colours. No open photo exists. |
| [ ] | none now | `cns03` | `drawsheet` | Three photos from the foot of the bed: roll, tuck, roll back. Use slider sheets in two colours. |
| [ ] | 3.12 | `cns03` | `logroll` | From a step stool: three people and a manikin. The hands must show on the far shoulder, hip, waist and knee. |
| [ ] | 3.23 | `cns03` | `ceiling` | The lab's lift with a manikin in the sling, and every strap on the bar in view. |
| [ ] | none now | `cns04` | `mouth_unconscious` | A manikin on its side, face tilted down, with the suction tip in the lower cheek and a basin under the chin. |
| [ ] | 4.30 | `cns04` | `mitred_corner` | Four photos of one real corner, from the same spot. Now four open photos of a top cover. |
| [ ] | none now | `cns04` | `eye_wipe` | A gloved hand wiping a closed eye of a manikin with a cloth, from the inner corner outward. No open photo exists. |
| [ ] | 5.14 | `cns05` | `cuff_fit` | A cuff on a bare upper arm: the artery mark over the inside of the arm, the lower edge about 3 cm above the elbow crease. Then three cuffs side by side. No open photo with a known licence. |
| [ ] | 5.15 | `cns05` | `bp_position` | Optional: a colleague seated for a blood pressure, back supported, feet flat, arm resting at heart level. Now a chart. |
| [ ] | 5.19 | `cns05` | `spo2_ear` | The sensor clip on an earlobe. |
| [ ] | 6.4, 6.5, 6.6 | `cns06` | `lungs_back`, `lungs_side`, `lungs_front` | A colleague's bare back, side and front, with numbered stickers where you listen. Compare with the drawings for the order. |
| [ ] | 6.10 | `cns06` | `heart_areas` | A manikin's chest with five lettered stickers: aortic, pulmonic, Erb's point, tricuspid and mitral. |
| [ ] | 6.24 | `cns06` | `pulse_sites` | Two gloved fingertips on the posterior tibial pulse, and on the dorsalis pedis pulse. No open photo with a known licence. |
| [ ] | 11.3 | `cns11` | `finger` | A palm, and one fingertip close up. Marks are added afterwards. |
| [ ] | 12.12 | `cns12` | `patch_apply` | A plain demonstration patch on an upper arm. The shoulder and the elbow are both in view. Nothing written on the patch. |
| [ ] | 12.28 | `cns12` | `neb_mask` | The mask on a manikin or a colleague who sits upright, with the cup upright. |
| [ ] | 17.8 | `cns17` | `applyaes` | Four photos: hand in to the heel, turned back, foot in, drawn up the leg. |
| [ ] | 17.14 | `cns17` | `rolling` | Three photos: on the back with the knees bent, rolled to the side, pushing up with the legs over the edge. Now three open photos of a client who gets help. Yours can show the pillow and the push with the arms. |
| [ ] | 19.3 | `cns19` | `hands` | Compressions on a manikin in a bed, arms straight. Now an open photo on a training manikin. Yours can show a bed. |
| [ ] | 19.15 | `cns19` | `backblow` | Two colleagues, position only. The other arm is across the chest. |
| [ ] | 19.16 | `cns19` | `thrust` | Two colleagues, position only, with both hands in view. Keep the panel that shows where the fist goes. |
| [ ] | 19.24 | `cns19` | `nasal` | A trainer device held with the thumb under the plunger and two fingers on the nozzle. |
| [ ] | 20.11 | `cns20` | `twohand` | Two gloved hands on a postpartum model. |

## Useful, but less urgent

| Done | Figure | Folder | Name in the source | What to show |
|---|---|---|---|---|
| [ ] | 2.5 | `cns02` | `sink` | A free-standing staff sink, hands-free taps, no cupboard below, hand rub not beside it. Now a checklist chart. |
| [ ] | 2.14 | `cns02` | `hamper` | A linen hamper and a waste bin with foot pedals. English or bilingual labels. |
| [ ] | 13.6 | `cns13` | `sharps_wall` | A wall-mounted sharps container with its fill line visible. One photo does for both. Now a clear photo of a free-standing container, with English and German on its label. |
| [ ] | 3.4 | `cns03` | `corridor` | A floor lift, a sit-to-stand lift and a wheelchair, side by side, against a plain wall. Now a chart. |
| [ ] | 3.5 | `cns03` | `fowler` | A manikin in bed, from the side, at about 30 degrees, 45 degrees and upright, knees of the bed bent a little. Now an open illustration of the bed alone. |
| [ ] | 3.9 | `cns03` | `pressure` | Optional: a manikin on its side and one in a chair, with the pressure sites marked afterwards. Now an open illustration of a standing body. |
| [ ] | 3.11 | `cns03` | `moveup` | Two caregivers sliding a client up the bed with a pair of slider sheets. Hands and equipment are enough; faces are not needed. Now an open illustration (BruceBlaus). |
| [ ] | 3.1 | `cns03` | `load` | A nurse lifting a box close to the body with the knees bent, and the same box held at arm's length while bending forward. Now a chart. |
| [ ] | 3.21 | `cns03` | `floorlift` | Your own floor lift, whole, with the base legs open. Now a clear photo of a European one. |
| [ ] | Table 3.16 | `cns03` | `controls` | Hanger bar, hand control, control box and emergency stop, close enough to label. |
| [ ] | 4.17 | `cns04` | `razors` | A disposable razor and an electric shaver on a plain surface. Now two open photos. |
| [ ] | 4.31 | `cns04` | `made_bed` | A made bed at its lowest height, brakes on. The photo there now shows the bed raised. |
| [ ] | 1.5 | `cns01` | `bed_panel` | The controls on a bed rail, evenly lit, with the nurse call button in view. |
| [ ] | 7.12 | `cns07` | `pca_pump` | A PCA pump with its button. Cover any client label. |
| [ ] | 8.13 | `cns08` | `ph_strips` | Canadian pH strips for gastric fluid, beside their chart. |
| [ ] | 8.17 | `cns08` | `crushers` | A tablet crusher with a pouch. |
| [ ] | Table 10.10 | `cns10` | `enema_bag` | A disposable enema set: bag, tubing, clamp and tip. |
| [ ] | Table 10.11 | `cns10` | `lax_caution` | The active ingredient panel on a Canadian sodium phosphate enema box. |
| [ ] | 11.5 | `cns11` | `strip` | A gloved hand holding a urine strip beside the chart on its own bottle. |
| [ ] | 12.1 | `cns12` | `cart` | A locked medication cart with a clear top. |
| [ ] | 13.4 | `cns13` | `insulin_vs_tb` | 1 mL, 3 mL and insulin syringes side by side, scales readable. |
| [ ] | 13.8 | `cns13` | `vial_insulin` | A Canadian multi-dose insulin vial marked in units per mL. |
| [ ] | 13.10 | `cns13` | `ampule` | A 1 mL glass ampule on a plain surface. The photo there now is good; replace it only if you want a Canadian label. |
| [ ] | 13.12 | `cns13` | `powder_vial` | A Canadian powder vial. Ceftriaxone 1 g matches Table 13.5. |
| [ ] | 16.10 | `cns16` | `cylinder` | A portable oxygen cylinder upright in its holder, with the gauge in view. |
| [ ] | 19.13 | `cns19` | `aedcheck` | An AED with its status light on ready, and pads that are in date. |
