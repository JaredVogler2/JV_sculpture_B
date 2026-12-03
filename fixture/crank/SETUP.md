# Hand-cranked shadow fixture

One level beam runs from the fixed LED through the lens and sculpture to an upright matte screen. A side crank rotates the one-piece sculpture. The assembled printed base locates the stationary parts and sets the optical distances. Only the LED needs power. [Watch the rotation and shadows](../../media/rotation-and-shadows.mp4?raw=1)

![Hand-cranked assembly](crank-fixture-layout.png)

| Sculpture rotation clockwise | Shadow |
| --- | --- |
| 0° | JARED |
| 120° | VOGLER |
| 240° | Boeing emblem |

Measure clockwise by looking along the spindle toward the base. Start at the JARED detent and turn the crank **one half-turn clockwise** to advance the sculpture 120° to the next reveal. The output detents give you a tactile stop. The lens, lamp and screen stay fixed while the shadow changes.

## Assemble in this order

1. Print and join the [locating base](base/BUILD.md). Use the locating features to seat the base sections flush, and tighten their fasteners. The station holes determine the positions of the optical posts and the rotary stand. The extra wing supports the drive on the crank side.
2. Assemble the [crank and indexed spindle](rotation/BUILD.md). Keep the geared spindle leaned **35.264° toward the screen** and the crank on the open side. Fit the Ø54 mm disk of the [one-piece sculpture](../../printable/jv_fdm_three_shadows.stl) into its cup and secure it against sliding.
3. Install the [fixed LED, lens and screen mounts](../optics/SETUP.md) on the base holes. Use the base guide's mounting screws and captive nuts for the six optical posts. The LED uses a separate metal heatsink and current-limited driver.
4. Set the lamp and lens centers **87.93 mm above the top mounting surface** of the assembled base. Set the white screen’s visible bottom edge **93.23 mm above that same surface**, and focus the LED along X so its aperture is one measured focal length behind the lens.
5. Use the first detent for **JARED**. Loosen the sculpture disk fastening temporarily, turn the sculpture on the cup to square up JARED on the screen, then secure it. Verify the other two stops without moving the lamp or screen.

## Distances the base sets

X follows the beam toward the screen, and the sculpture's optical datum is X = 0.

| Optical component | Position along X |
| --- | ---: |
| LED aperture, nominal 100 mm focal length | −250 mm |
| Fresnel active plane | −150 mm |
| Sculpture optical datum | 0 mm |
| Matte screen face | +90 mm |

The **lens-to-sculpture distance is 150 mm** and the **sculpture-to-screen distance is 90 mm**. The base locates the lamp posts for a nominal 100 mm focal length. The lamp carrier's threaded rods allow its aperture to move along the beam to match the lens's measured focal length. The screen window is **90 × 46 mm**.

The assembled base measures **444 × 227 mm** at its widest points. Its largest printed piece is **229 × 227 mm** before a brim. Use opaque PETG or PLA+ on a 0.4 mm nozzle. Follow the part orientations in the build guides and keep the LED heatsink off the printed carrier. Fit, backlash, focus and repeatability still need a physical bench check.

All nine crank and base STLs sliced without warnings in PrusaSlicer 2.8.1 for both materials on a 256 mm bed. CAD checks confirmed the base joints fit and the printed drive parts clear the visible shadow area through a full rotation.
