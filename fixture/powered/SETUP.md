# Fixed-light shadow fixture

This fixture holds the body, the light and the screen on one board. The motor rotates the sculpture on a single axis. The LED, Fresnel lens and matte card remain fixed. Start with a **flat beam and an upright screen**. The drive tilts the spindle axis **35.264° toward the screen** to match the sculpture's optical geometry.

| Stop, clockwise looking down the spindle | Shadow |
| --- | --- |
| 0° | JARED |
| 120° | VOGLER |
| 240° | Boeing circle-and-plane emblem |

![Fixed optics and motor-driven fixture](fixture-layout.png)

## Parts and assembly

1. Print and assemble the [powered rotation parts](rotation/BUILD.md). Use the shallow 1.8° NEMA17 and the specified GT2 pulleys, belt and spindle bearings. Check the platform, belt tracking and homing motion without the sculpture installed.
2. Print the [LED, lens and screen mounts](optics/SETUP.md). The LED uses an external metal heat sink and current-limited driver. Mount the upright matte card with **90 × 46 mm visible** and align its lower edge with the screen-crop datum.
3. Fix the mounts and drive to a flat board approximately **430 × 210 mm**. Print the [two-page drilling template](layout/drill-template-letter.pdf) at actual size, or transfer the dimensions from the [board coordinates](layout/board-coordinates.csv). Align all optical parts on the same centerline. Secure the existing **54 mm sculpture disk** in the cup.
4. Set the home flag at the JARED position and verify the other two angles by hand before enabling the [automatic rotation controller](controller/README.md).

To check the optics by hand first, use the [manual spinner and wedge](../SETUP.md). Its beam height is lower. Adjust the optical posts and move the visible screen crop by the same amount.

## Optical placement for the powered fixture

Measure from the sculpture's optical datum projected onto the mounting board. **X = 0** is that datum, **X increases toward the screen**, and **Y = 0** is the beam centerline. The tilt-stand reference is **33.89 mm upstream of the optical datum**. Use the center marked in the placement drawing to locate the frame.

| Component or reference | X from optical datum | Height above board |
| --- | ---: | ---: |
| LED emitting spot, with a measured 100 mm focal length | −250.0 mm | 87.93 mm |
| Fresnel active plane | −150.0 mm | 87.93 mm at center |
| Sculpture optical datum | 0.0 mm | 87.93 mm |
| Matte screen face | +90.0 mm | 93.23 mm at the lower visible edge |

The emitter-to-lens distance equals the **measured lens focal length**. For example, move the emitter 5 mm farther upstream if the lens is 105 mm. Preserve the lens and screen locations when making this focus adjustment. Fit the lens with its intended orientation and test the beam on a blank card before installing the sculpture. A **108 × 108 mm clear opening** passes the whole crop at the designed height. Adjust the source and screen to reproduce the common datum. Mask the area below the visible crop with matte black or leave it open.

The optical axis for the original hand-turned wedge sits **60.64 mm** above the board. With that option, set the screen lower visible edge at **65.94 mm**. The same lens-to-sculpture and sculpture-to-screen distances apply.

## Print and bench checks

Print in opaque PETG or PLA+ with the orientations and fit notes for each part. Standard fasteners, bearings, motor, belt, switch, LED, heat sink, lens and screen are separate hardware. Use the exported STL geometry and your own printer profile.

All ten fixture STLs sliced successfully with a 0.4 mm nozzle and 0.20 mm layers. CAD checks verified clearance for the specified motor across its adjustment range. Ray checks found the full visible area inside the beam. The control sequence passed a host-side simulation with 24 indexed reveals and a bounded homing timeout. Motor current, switch placement, pulley retention, printed fit and light alignment still need a bench check.
