# One-light spindle fixture

This optional fixture holds the [one-piece sculpture](../printable/jv_fdm_three_shadows.stl) on a manually indexed turntable. The LED, lens and screen stay fixed. Use the angled platform for a level beam on a tabletop, or keep the platter level and put the sloped lamp off the table edge.

## Print and assemble

| Part | Print file | Geometry |
| --- | --- | --- |
| Fixed base | [stationary_index_base.stl](printable/stationary_index_base.stl) | Ø70 mm × 4.4 mm with three magnet seats |
| Rotating cup | [rotating_cup.stl](printable/rotating_cup.stl) | Ø60 mm with a Ø54.6 mm × 1.8 mm pocket |
| Angled platform | [angled_platform.stl](printable/angled_platform.stl) | 62 × 78 mm with a 35.264° seat |

Print each fixture part flat. A 0.4 mm nozzle, 0.20 mm layers, at least three walls and 20% infill are reasonable starting settings. Clear any elephant foot at the pivot, magnet pockets and cup. The sculpture has separate [slicing guidance](../README.md).

Fit three 6 × 2 mm disc magnets in the underside of the fixed base and one in the top of the cup. Mark the same pole on each magnet and seat that pole upwards on all four. Secure the magnets in their recesses with a small amount of epoxy. Insert an M4 × 8 countersunk screw up through the base and cup and fit a plain M4 hex nut down in the cup recess. Adjust the nut to leave the cup turning freely with minimal play, then use removable threadlocker to retain that adjustment. The screw and nut sit below the floor of the cup, leaving a flat seat for the sculpture.

Seat the sculpture's Ø54 mm disk against the floor of the rim. Use a thin, secure adhesive liner so the print cannot move when tipped. Align JARED with the first base notch and mark the cup. As seen looking down the spindle toward the base, rotating **clockwise** reveals JARED at 0°, VOGLER at 120°, and the Boeing emblem at 240°.

## Set the optical datum

The datum is on the spindle axis **32.5 mm above the underside of the sculpture disk**. With the base and cup assembled flat, that is 41.3 mm above the tabletop plus the thickness of any adhesive. Use a **90 × 46 mm** matte visible screen, perpendicular to the beam and centered horizontally. Set its bottom edge **5.303 mm above the beam center**, measured upwards in the screen plane. At the nominal sizes, the cup rim has at least 13 mm of projected clearance below that edge at every yaw. The screen crop also hides the sculpture's lower connections.

Use a fixed white LED behind an approximately 100 mm focal-length collimating lens with 100–110 mm of clear aperture. The LED's emitting spot or aperture should be about 0.6 mm across. Set the lens about 150 mm before the datum, the LED one measured focal length farther upstream, and the screen about 90 mm downstream. Use the LED manufacturer's matching current-limited driver and heat sink. Aim and test on the matte card at low brightness before raising power. This setup uses a diffuse white LED and a matte screen.

### Level beam on a tabletop

Place the **high end of the wedge toward the LED** and secure the fixed spindle base to the sloping seat. The spindle then leans 35.264° toward the screen. The optics are level and the screen is upright. Nominally the beam center is **60.64 mm above the table** and the screen's lower edge is **65.94 mm above the table**. An aperture of 110 mm sits clear of the tabletop at this height. The sculpture still turns at the same three stops.

### Level platter at the table edge

Place the spindle axis about **62 mm inboard of the table edge**. Clamp the table-edge optical bracket separately so it can hold the lens and LED below the top. The beam rises at **35.264°** toward the spindle, and the screen tilts perpendicular to it. Measure the screen's crop along the screen face instead of vertically above the table.

For the nominal 41.3 mm datum height, the locations below are measured from the table edge along the beam's horizontal heading. Negative distances are off the edge.

| Point | Horizontal distance from edge | Height from tabletop |
| --- | ---: | ---: |
| LED aperture, 100 mm lens | −142.1 mm | −103.0 mm |
| Lens center | −60.5 mm | −45.3 mm |
| Sculpture datum | +62.0 mm | +41.3 mm |
| Screen beam center | +135.5 mm | +93.3 mm |

The lowest visible ray crosses the table edge about 4 mm above the top in this layout. A thick rim or lip above the table surface reduces that clearance. Leave free space upstream of the sculpture for the light path and rotate the cup by hand before permanently fixing the optical mounts.

## Files and verification

[CadQuery source](build_spinner.py) · [Fixed-base STEP](cad/stationary_index_base.step) · [Cup STEP](cad/rotating_cup.step) · [Platform STEP](cad/angled_platform.step)

The cradle, light arm and support fits remain bench checks. The indexed optical poses and cropped image use the same CAD datum as the sculpture's simulated shadows.
