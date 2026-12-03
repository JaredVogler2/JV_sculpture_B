# Fixed LED, lens, and screen

Three stationary stands line up on the fixture mounting surface. The Fresnel lens collimates light from one LED while the sculpture turns. All three optical holders use the same slotted uprights and foot sockets. The beam center adjusts from 60 to 115 mm above the mounting surface.

## Printed and optical parts

| Qty | File or stock | Size and material |
|---:|---|---|
| 6 | [Upright](printable/upright.stl) | 20 × 129 × 8 mm, black PETG or PLA+ |
| 6 | [Foot](printable/upright_foot.stl) | 30 × 34 × 10 mm, black PETG or PLA+ |
| 1 | [LED carrier](printable/led_heatsink_carrier.stl) | 86 × 54 × 6 mm, black PETG |
| 1 | [Lens frame](printable/lens_frame.stl) and [retainer](printable/lens_retainer.stl) | 118 mm square bodies with mounting ears, black PETG or PLA+ |
| 1 | [Screen frame](printable/screen_frame.stl) | 128 × 64.1 × 4.5 mm, black PETG or PLA+ |
| 1 | Square Fresnel condenser | Trim a stock lens to 112 × 112 mm. Obtain about 100 mm focal length and a clear, active 108 × 108 mm central area. Sheet thickness 0.7–1.4 mm. |
| 1 | Matte white card | 98 × 54 mm, up to 1.3 mm thick. The frame masks it to a 90 × 46 mm viewing area. |
| 1 | White LED on a metal-core board and matching driver | Select a current-limited driver and a light source whose small emitting area can fill the lens. The LED board should fit within the central 20 × 20 mm area between the clamps. |
| 1 | External aluminum heat sink | About 40 × 40 mm, 12–20 mm fin depth. Choose stiff front and rear edge lands for the clamping bars. Match its thermal rating to the LED. |
| 1 | Opaque aperture shim | 0.1–0.25 mm thin metal with a 0.6 mm hole. Fix it just ahead of the LED using the metal light assembly. |
| 4 | Metal clamping bars | Approximately 55 × 8 × 1.5 mm stainless steel or aluminum. Drill two Ø4.5 mm holes 48 mm apart. |
| 4 | M4 threaded rods and matching nuts and washers | About 70 mm long. Allow four nuts per rod, with washers under nuts that contact printed surfaces. |
| 6 | M5 × 25 mm bolts with nuts and washers | Clamp the optical holders to the vertical slots. |
| 6 | M3 × 40 mm screws with nuts and washers | Fasten the uprights in their foot sockets. |
| 4 | M3 × 8 mm screws with nuts and 0.5 mm washers | Close the lens retainer. Plain M3 hex nuts fit the frame recesses. |
| 12 | M4 table fasteners and washers | Foot holes are Ø4.5 mm. Select lengths and inserts suitable for the mounting board. |

Print all parts in their supplied orientation with their broad backs on the build plate. Use a 0.4 mm nozzle, 0.20 mm layers, at least four walls, and 25% infill or more. Clear any elephant foot at the upright slots and test the fit before bolting down the feet. The horizontal M3 holes are short and can be cleaned with a 3.3 mm drill. Use snug hardware pressure that leaves the acrylic flat.

## Hole coordinates

Use the vertical tabletop projection of the sculpture optical datum as **X0, Y0**. Positive X follows the beam toward the screen. Positive Y follows the marked side of the placement template. Each upright has a 30 × 34 mm foot. Drill both holes at the stated X positions for **each** Y shown.

| Station | Post axes (X, Y), mm | Foot hole X, mm | Foot hole Y, mm |
|---|---|---|---|
| LED | (−286, ±38) | −296 and −276 | −38 and +38 |
| Lens | (−142, ±68) | −152 and −132 | −68 and +68 |
| Screen | (+95.3, ±57) | +85.3 and +105.3 | −57 and +57 |

The nominal optical locations are **LED aperture X−250 mm**, **lens optical center X−150 mm**, and **matte card face X+90 mm**. The LED setting assumes a measured 100 mm focal length. If the measured value differs substantially, shift both LED feet along X by **100 mm minus the measured focal length**. Use rod nuts for remaining focus adjustment. The feet can be clamped on a test board during setup before drilling.

## Assembly and alignment

1. Fit each upright's bottom into a foot pocket. Pass an M3 × 40 bolt sideways through its aligned cross hole and fit the nut. The outer profile stands 132 mm above the bench. Mount the feet parallel to the beam, with the two table fastener holes arranged along X.
2. Mount the lens and screen carriers on the **upstream** faces of their uprights with one M5 bolt through each support slot. The LED carrier goes on the **downstream** faces of its posts. Slide each until its rail screw centers are at the fixture's measured beam height, then tighten. The crank and powered fixtures use 87.93 mm above their mounting surface. The older low wedge fixture uses about 60.64 mm.
3. Insert the four M3 hex nuts into the lens frame before the frame goes against its uprights. Lay the acrylic sheet in the shallow front register and close the retainer with M3 × 8 screws and 0.5 mm washers under their heads. Check that the screw tips do not protrude on the post side. Add thin paper pads at the corners if the sheet moves. The frame traps the edges without contacting the clear 108 mm square area. Follow the lens manufacturer's groove orientation.
4. Fit the matte card into the back of the screen frame and tape its four outer edges to the frame. Keep tape out of the viewing window. The lower visible edge is 5.303 mm above the beam center. The lens, optical datum and screen are 150 mm and 90 mm apart, respectively.
5. Clamp the LED heat sink between the bars on the **external metal** fixture. Two bars run across the upstream sink face, two across the downstream face, at roughly 14 mm above and below the beam. Threads at Y = ±24 mm pass outside the sink. Hold the sink with the metal bars and nuts before attaching the rod ends to the printed carrier. Position the first metal sink surface at least **8 mm** clear of printed plastic. Keep the fins open to air. Keep the printed carrier behind the light source. Mount the LED and aperture shim to the metal assembly, and route the cable along the fixed mount.
6. At low LED current, center the aperture and adjust the axial nuts so the aperture sits one measured focal length upstream of the Fresnel. Start from X−250 mm and move the aperture in small steps while checking the word edges at the screen. Check that all intended content lies inside the illuminated area. Aim for approximately ±1 mm around the focus setting. Make sure the whole illuminated crop clears the chassis and mount surfaces before tightening.

A square clear opening is intentional. A circular 110 mm aperture cannot illuminate the extreme upper corners of a 90 × 46 mm screen whose bottom crop starts 5.303 mm above beam center. The prescribed square opening leaves approximately 2.7 mm optical-height margin at the top when correctly centered and focused.

Use the LED and driver manufacturers' electrical, eye-safety, and thermal limits. Verify that the metal assembly sheds heat and the printed carrier remains cool at the intended continuous current. These mechanical CAD fits are modeled and exported. The build still needs a physical optical and thermal check.

[CAD source](build_optics.py) · [LED carrier STEP](cad/led_heatsink_carrier.step) · [Lens frame STEP](cad/lens_frame.step) · [Lens retainer STEP](cad/lens_retainer.step) · [Screen STEP](cad/screen_frame.step) · [Upright STEP](cad/upright.step) · [Foot STEP](cad/upright_foot.step)
