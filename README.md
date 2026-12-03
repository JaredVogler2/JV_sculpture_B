# JARED VOGLER with the Boeing emblem

The 38.6 mm rotor uses the [original Umbra Mechanica name cap](https://github.com/JaredVogler2/JV_sculpture-) on a three-stop magnetic carrier. Turn it counterclockwise as seen from above. At 0° and 90°, the fixed name LED reveals **JARED** and **VOGLER**. At 45°, a Hall sensor switches to a separate fixed lamp and acetate stencil, revealing the **Boeing circle-and-airplane emblem**. The side fixture is 44.75 mm high.

[Download the offline preview](preview.html) and open it in a browser to rotate through the three shadows.

## Print and assemble the rotor

| Part | Print file | Notes |
| --- | --- | --- |
| Name cap | [sculpture_cap.stl](printable/sculpture_cap.stl) | Put the lid flat on the bed with the letters up. Use tree supports under letter overhangs. |
| Rotor carrier | [three_stop_carrier.stl](printable/three_stop_carrier.stl) | Print flat with the magnet pockets facing up. |
| Index base | [hall_index_base.stl](printable/hall_index_base.stl) | Print flat with the magnet-pocket openings on the bed. The ceilings of the magnet pockets bridge across. |
| Side fixture | [emblem_optical_jig.stl](printable/emblem_optical_jig.stl) | Print flat. Clear the hole in the LED bracket and check the 0.65 mm film slot. |

An opaque black PETG profile with 0.20 mm layers and three perimeters is a starting point. Pass one M4 × 12 countersunk screw up through the base and carrier. Add one M4 hex nut in the central recess and adjust it so the carrier spins freely. Secure it with a small amount of removable threadlocker. The screw and nut should sit flush or recessed. Align the four asymmetric cap holes and fasten with four M3 × 10 countersunk screws.

Seat four 12.7 × 3.175 mm disc magnets in the large pockets, three in the base and one in the carrier. Set the same marked pole upwards on all four. Fit one axially magnetized 6 × 2 mm disc into the small carrier pocket as the selector magnet. Fit a low-profile digital Hall switch in the underside base pocket with its sensing face flat to the magnet track. Route its leads through the radial exit. Adjust the sensor before securing it so it triggers at the middle detent and releases as the carrier leaves it.

## Place the lights and film

Measure in millimetres from the turntable axis at the tabletop. Positive X points toward the screen and positive Y points left as seen from the name LED. Place the screen in the plane X = 250 and use a matte card at least 250 mm wide and 110 mm high, centered at Y = 0.

| Point | X | Y | Height above tabletop |
| --- | ---: | ---: | ---: |
| Name LED emitter | −300 | 0 | 16 |
| Emblem LED aperture | 80 | 165 | 24 |
| Printed emblem center on film | 122.5 | 123.75 | 31.25 |
| Emblem center on screen | 250 | 0 | 53 |

Place the side fixture so its aperture is at the specified coordinates, with its long foot pointing toward the screen. Aim the emblem LED inward at the aperture. Fix a thin opaque metal shim with a centered 0.6 mm hole into the recess and put the LED immediately behind it on the light-source side. Use a properly heatsunk LED with a suitable current-limited driver. Keep any added mounting hardware behind the aperture and outside the name beam.

Print [boeing-gobo.svg](boeing-gobo.svg) at 100% scale on compatible clear film, and trim it to 65 × 27 mm. Slide the long clear left side into the fixture's outside clip. Viewed from the rotor toward the screen, the aircraft nose points right. The film is parallel to the screen. The clip sits outside the projected area and the 28.75 mm mark projects to about 115 × 95 mm. If the printer's black ink transmits too much light, align a second clear print and check that the two silhouettes overlap.

## Route power automatically

Use a regulated 5 V low-voltage supply, a 5 V omnipolar digital Hall switch with open-drain output, and a 5 V active-low SPDT relay module with a coil driver and flyback diode. Confirm the relay module's input current and the Hall output's sink rating. Fit a 10 kΩ pull-up to 5 V if the module input has no suitable pull-up.

| Connection | Destination |
| --- | --- |
| Supply +5 V and ground | Hall supply and relay logic supply. LED drivers share the supply return. |
| Hall output | Active-low relay input. |
| Relay COM | Supply +5 V to feed the selected LED driver. |
| Relay NC | Name LED driver's input power. |
| Relay NO | Emblem LED driver's input power. |

Use a break-before-make relay and size both contacts and supply for the drivers. Power each LED through its matching driver. The relay should be released at 0° and 90° and energized at 45°. Test this with the LED drivers disconnected first, then align both shadows with only their selected lamps lit.

## CAD and bench checks

[Original cap STEP](cad/sculpture_cap.step) · [Carrier STEP](cad/three_stop_carrier.step) · [Index base STEP](cad/hall_index_base.step) · [Side fixture STEP](cad/emblem_optical_jig.step) · [CadQuery source](source/build_boeing.py)

The CAD and projected light paths can be checked digitally. Magnet hold, sensor switching window, relay wiring, film opacity and brightness still need a physical bench check. Set up the two name states first, then center the emblem at the middle detent and adjust the Hall position for reliable switching.
