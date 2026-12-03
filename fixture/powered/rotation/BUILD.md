# Powered 120° spindle

This stage turns the existing Ø54 mm sculpture disk through its three clockwise positions. The sculpture remains one rigid piece and the LED and screen remain stationary. The pedestal carries a separately supported output shaft so the motor drives the belt and carries no sculpture load.

## Printed parts

| Part | File | Build orientation |
| --- | --- | --- |
| Bearing and motor deck | [drive_deck.stl](printable/drive_deck.stl) | Flip it so the broad top of the plate sits on the bed and the lower bearing boss points up. |
| Sculpture cup | [rotating_cup.stl](printable/rotating_cup.stl) | Hub down. Support the underside of the tray from the bed. |
| Home-switch tower | [home_switch_tower.stl](printable/home_switch_tower.stl) | Foot down with support under the top shelf. |
| Angled stand | [tilt_stand.stl](printable/tilt_stand.stl) | Four bottom ears on the bed. The rails already provide the 35.264° tilt. |

Start with opaque PETG or PLA+, a 0.4 mm nozzle, 0.20 mm layers and four walls around load-bearing pieces. Remove support material from bearing pockets and slide the actual bearings in by hand before assembling. Each nominal bearing pocket is Ø16.18 mm for a Ø16 mm bearing. The cup has a Ø54.6 mm seat and a nominal Ø5.12 mm shaft hole. Dry-fit, clean or ream as needed. The unmodified sculpture disk sits flat inside the rim.

## Hardware

| Qty | Part |
| ---: | --- |
| 1 | 200-full-step NEMA 17 pancake stepper, **20–25 mm body depth**, standard 31 mm square mounting pattern and Ø5 mm × roughly 20 mm exposed shaft |
| 1 each | 16-tooth and 24-tooth GT2 pulleys, Ø5 mm bores, for a 6 mm belt |
| 1 | 160 mm closed-loop GT2 belt, 6 mm wide |
| 2 | 625 bearings, 5 × 16 × 5 mm |
| 1 | 5 × 40 mm hardened or ground shaft for the output spindle |
| 1 | 5 mm shaft collar and two 5 mm-ID thrust shims with OD no larger than 8 mm |
| 1 | M3 × 10 cup set screw |
| 4 | M3 motor mounting screws with washers, typically M3 × 10. Verify their engagement depth against the chosen motor. |
| 4 | M3 × 14 stand-to-deck screws for printed pilot holes |
| 2 | M3 × 10 tower screws and nuts |
| 1 | Normally-open subminiature lever microswitch with approximately 9.5 mm mounting-hole pitch and two M2 screws with washers and nuts |
| 4 | M4 board screws with low-profile heads for the Ø4.5 mm stand ears |

Use a suitable STEP/DIR controller and current-limited driver for the motor. Standard long-body NEMA 17 motors can contact the tabletop under the tilted deck, so use the depth above. Leave the motor cable clear of the belt and rotating cup.

## Assemble and index

1. Press the two bearings into the opposite ends of the drive deck's quill. Fit the ground shaft through both. The lower bearing spans local Z −7.5 to −2.5 mm and the top one spans +1 to +6 mm, relative to the underside of the main deck. Capture the shaft axially with a collar under the lower bearing and the upper pulley hub or its dedicated spacer above the upper bearing. Use the small thrust shims against the inner races. Set a trace of end play so neither outer race is clamped by the rotating parts.
2. Bolt the motor under the deck with the shaft pointing through its central slot. Mount the 16T pulley on the motor and the 24T pulley on the output shaft. Set both tooth sections at the same height, around **11–12 mm above the deck underside**. Slide the motor to tension the belt and tighten all four motor screws. Check that the widest pulley flange sits below local Z 20.2 mm so it clears the cup hub. Typical 13–15 mm-high pulleys fit when the teeth and hubs are oriented and spaced to leave this clearance.
3. Install the 5 mm shaft with its upper end at approximately local Z +25.6 mm. Seat the cup so its hub end is at +20.2 mm, tray underside at +23.0 mm and disk seat at +26.2 mm. Tighten the M3 set screw onto a small shaft flat. Secure the sculpture disk into the cup with a thin removable adhesive liner. The angled fixture needs a positive grip on the disk.
4. Fasten the switch tower beside the cup on the −X side, then mount the lever switch on its horizontal shelf with the lever facing the flag. Use the tower slots to make the cup tab press and release the lever once per revolution. Set it to approach the switch **clockwise**. Determine the home-to-JARED offset during optical alignment, because the switch trips at the leading edge of the tab.
5. Wire switch COM to ground and NO to the controller input with a pull-up. With this arrangement, the signal is low when the lever is pressed. The 16T/24T drive requires **180° of motor rotation for every 120° of spindle rotation**. A 200-step motor therefore takes 100 full steps or 1,600 pulses at 16× microstepping per stop. Home slowly at startup and use the same approach direction at every target to limit belt and switch variation.

## Keep the fixed light aligned

The nominal tabletop build mounts the deck on the 35.264° stand with the low end toward the screen. Put the bench reference at the board projection of the deck origin. The board mounting holes are **X ±41 mm**, **Y −35 and +86 mm** from that reference. The motor sits toward +Y, to the side of the beam. The drive-deck origin is 40 mm above the board.

The optical datum is the spindle center **32.5 mm above the bottom of the sculpture disk**. The powered stand places that datum **33.89 mm forward and 87.93 mm above** the board reference. Aim the horizontal beam through it. The matte screen stays upright with its lower visible edge **93.23 mm above the board**, equivalent to a 5.303 mm crop above beam center. Adhesive pads and shims add their thickness to the nominal placement. The useful screen area remains approximately **90 × 46 mm**.

Use the [parametric CAD](build_rotation.py) or the editable STEP files for the [deck](cad/drive_deck.step), [cup](cad/rotating_cup.step), [switch tower](cad/home_switch_tower.step) and [tilt stand](cad/tilt_stand.step). Check spindle play, belt tension, switch repeatability and both optical alignments on the bench before running a continuous cycle.
