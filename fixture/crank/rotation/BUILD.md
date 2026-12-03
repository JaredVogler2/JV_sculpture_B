# Hand-cranked spindle

This stage turns the same Ø54 mm sculpture disk in the original fixed beam. Half a turn of the crank advances the sculpture 120°. Three magnetic catches index the artwork at the shadow positions, with a dot count beside each stop. The sculpture and hand crank each have their own supported shaft.

## Print the parts

| Part | Print file | Orientation |
| --- | --- | --- |
| Drive deck | [drive_deck.stl](printable/drive_deck.stl) | As exported, bearing boss on the bed. Support the broad deck from the plate and clear the lower bearing pocket. |
| Crank bearing slide | [crank_bearing_slide.stl](printable/crank_bearing_slide.stl) | Lower bearing seat on the bed, with support under the sliding flange. |
| Sculpture cup | [rotating_cup.stl](printable/rotating_cup.stl) | Hub down with support from the bed under the tray. |
| Hand crank | [hand_crank.stl](printable/hand_crank.stl) | Shaft socket down with support under the arm. |
| Turning grip | [turning_grip.stl](printable/turning_grip.stl) | Flat end down, recessed screw head up. |
| Tilt stand | [tilt_stand.stl](printable/tilt_stand.stl) | Four feet on the bed. The rails supply the tilt. |

Use PETG or PLA+, a 0.4 mm nozzle, 0.20 mm layers and at least four walls around the shafts and mounting features. Inspect the support preview before slicing. Clear the two shaft bores and all magnet seats. The bearing pockets are Ø16.18 mm and the sculpture pocket is Ø54.6 mm. Check the actual printed fits before pressing parts in.

## Hardware

| Qty | Part |
| ---: | --- |
| 2 | Smooth Ø5 × 45 mm steel shafts |
| 4 | 625 bearings, 5 × 16 × 5 mm |
| 2 | Ø5 mm shaft collars |
| 4 | Thin Ø5 mm-ID shaft shims with an OD no greater than 8 mm |
| 1 each | 16T and 24T GT2 pulleys with Ø5 mm bores for 6 mm belt |
| 1 | GT2 closed-loop belt, **260 mm pitch length**, 6 mm wide |
| 4 | Axially magnetized Ø6 × 2 mm disc magnets |
| 2 | M3 × 10 set screws for the printed cup and crank hubs |
| 4 | M3 × 14 screws, nuts and washers for the bearing slide |
| 6 | M3 × 14 screws for deck-to-stand fastening |
| 1 | M4 × 30 socket-head screw, two washers and an M4 locknut for the free-turning grip |
| 4 | Low-profile M4 board screws for the stand's mounting feet |

## Assemble the spindle and crank

The height measurements below use **the flat underside of the main deck plate** as assembled Z = 0. The bottom of the bearing boss is 7.5 mm lower. In the print-oriented deck STL, that boss starts at Z = 0 and the underside of the plate is at Z = 7.5 mm.

1. Press two bearings into the ends of each holder. Fit a shaft through each pair. Seat a lower shaft collar and upper pulley or spacer against the inner races using the small shims. Leave just enough axial play for free turning. Use the **24T pulley on the sculpture spindle** and the **16T pulley on the drive shaft**.
2. Bring the crank bearing slide in from under the large deck opening. Fasten its four slotted ears loosely. Fit the belt around both pulleys and align their tooth rows at about **11–12 mm above the underside of the deck**. The nominal shaft centers are 110 mm apart. Slide the crank bearings outwards until the belt is just tensioned, then tighten the four screws evenly. Spin both shafts and check for rubbing before adding the cup and hand crank.
3. Install the sculpture cup on the shorter exposed end of the output shaft. Its hub bottom is 20.2 mm above the deck underside. Install the crank arm on the other shaft, with the hub bottom at 21.0 mm. Leave a gap above each pulley. Tighten the radial set screws against small flats on the shaft ends. Fit the Ø14 mm grip with the M4 screw and locknut, leaving it free to turn around the screw.
4. Seat one magnet in the underside of the sculpture cup and one in each of the three tower pockets. Mark the same pole on each one and install that pole facing up. Verify attraction at one stop before bonding the magnets into their recesses. The nominal closest gap between cup and towers is 0.6 mm. A thin adhesive liner secures the sculpture disk in the cup when it is tipped.
5. Set the cup's triangular pointer at the **one-dot** index and rotate the sculpture in its seat until JARED reads correctly. Secure the disk. Turn clockwise as seen down the spindle to find **two dots for VOGLER** and **three dots for the Boeing emblem**. Approach each catch in the same direction when checking alignment. Use the output pointer and the magnet stop for the final position.

## Fit it to the existing board and light

Orient the stand with its lower rail ends toward the screen. The four board holes stay at **X ±41 mm and Y −35 / +86 mm** from the drive-deck reference. The third rail supports the extended crank end. It sits on the board and does not need a new board hole. Tighten six deck-to-stand screws into the inclined rail pilots.

The original beam datum is unchanged. The sculpture disk seats **26.2 mm above the deck underside**. With the stand installed, the beam center is **87.93 mm above the board**, **33.89 mm screenward** of the deck reference, and at **Y = 0**. Set the screen's lower edge at **93.23 mm**. The crank axis is nominally **Y = +110 mm**. Including 2.1 mm of inward tension adjustment, the physical grip stays beyond **Y = +78.9 mm** through a turn. A 25 mm hand allowance about the grip center stays beyond **Y = +60.9 mm**, clear of the sculpture's approximate 58 mm swept radius and the screen's ±45 mm horizontal crop.

[CadQuery source](build_rotation.py) · [Editable STEP files](cad/) · [Printable STLs](printable/)

The cup, shafts, slide, magnetic catches and printed stands are dimensioned for the same tilted fixture. Bearing fit, belt alignment, magnet feel and optical alignment remain bench checks.
