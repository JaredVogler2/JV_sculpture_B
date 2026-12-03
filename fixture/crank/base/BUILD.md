# Three-piece crank fixture base

The printed base locates the hand-crank spindle and the stationary LED, Fresnel lens, and screen. It preserves the powered layout's XY hole coordinates. The larger middle tile extends behind the drive to support the crank stand's extra rear rail.

## Print

| Qty | Part | Print envelope |
|---:|---|---|
| 1 | [Source tile](printable/source_tile.stl) | 134 × 195 × 8 mm |
| 1 | [Lens and drive tile](printable/lens_drive_tile.stl) | 229 × 227 × 8 mm |
| 1 | [Screen tile](printable/screen_tile.stl) | 105 × 195 × 8 mm |

Print in PETG or PLA+ with the broad bottom on the bed. Start with a 0.4 mm nozzle, 0.20 mm layers, four walls, and 20–30% infill. Set the nut pockets against the bed. No external support is designed in. Check the center tile against the usable print area, including any brim. Remove elephant foot from the key edges and verify a smooth hand fit before assembling.

## Hardware

| Qty | Item |
|---:|---|
| 24 | Plain M4 hex nuts, approximately 7 mm across flats and 3.2 mm thick, for the underside pockets |
| 4 | Flat aluminum or steel splice straps, about 36 × 12 × 2.5 mm, with two Ø4.5 mm holes 22 mm apart along the length |
| 8 | M4 × 12 screws and two 0.8 mm flat washers per screw, for the four splice straps |
| 12 | M4 × 18 screws and flat washers, for the six optical feet |
| 4 | M4 × 14 low-profile screws with two thin washers each, for nominal 4.8–5.0 mm crank stand ears |

Check screw length against the actual stack. The screw ends and the captive nuts should sit flush with or above the bottom surface so the base rests flat. Subtract or add washers as needed while retaining sound thread engagement. Clear the printed Ø4.5 mm passages with a drill if necessary. Clean the nut recesses without rounding their flats.

## Assemble

1. Press the M4 nuts into the hex recesses on the underside of each plate. Hold them in place with a little removable tape if needed during assembly.
2. Lay the three plates on a rigid, flat bench. Put the LED on the negative X end and the screen on the positive X end. Slide the two keys at each seam into the next tile. The seam stations are X−194 and X+23 mm. The near and far metal straps go at Y−74 and Y+74 mm, with bolts at X = seam ±11 mm.
3. Tighten the splice bolts gradually while keeping the plates seated flat. The keys locate the tiles sideways and the straps keep the seams closed. Fasten the six optical feet and the four crank ears from above. The rear rail rests directly on the wide middle-tile extension without a fifth fastener. Keep the area beyond the rear wing clear so the crank knob and hand can sweep past.
4. Align the stationary white LED and Fresnel as listed in the optical setup. The holes fix the LED feet. Adjust focus at the LED carrier's axial rods rather than forcing movement at the feet. If the lens focal length is far from 100 mm, check the available rod travel before installing.

## Coordinate check

The shallow cross on the middle tile locates the projection of the optical datum onto the plate. Coordinates in [base-holes.csv](base-holes.csv) use this X0, Y0, with X increasing toward the screen. LED, lens and screen axes relative to the datum remain approximately X−250, X−150 and X+90 mm for a 100 mm focal-length lens. The drive holes remain at X−74.89 and X+7.11, and Y−35 and Y+86 mm. The rear wing covers X−90 to +20 and Y+102 to +134 mm, supporting the cradle's nominal rearmost point at Y+131 mm.

The installed base is 444 mm long, 227 mm wide across the wing, and 8 mm high. All fixture components sit on the same 8 mm plate-top datum. If measuring from the unraised bench, add 8 mm to the earlier optical heights. A beam height of 87.93 mm above the fixture mounting surface therefore sits 95.93 mm above the bench. The useful screen's lower edge is 5.303 mm above the beam.

The STEP assembly uses the fixture XY coordinates directly. Individual STLs and STEP tiles have local origins for printing. [tile-placement.json](tile-placement.json) gives the assembly translations. The keys and sockets are modeled with 0.25 mm clearance at each side and 0.35 mm clearance at the end. Digital CAD confirms the tiles do not intersect when seated. Print a fit coupon or check the first printed seam before committing both larger pieces if your printer has not been calibrated.

[CadQuery source](build_base.py) · [Base assembly STEP](cad/base_assembly.step) · [Source tile STEP](cad/source_tile.step) · [Middle tile STEP](cad/lens_drive_tile.step) · [Screen tile STEP](cad/screen_tile.step)
