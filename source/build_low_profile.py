"""Generate the compact, manually indexed base for the UMBRA MECHANICA name cap."""

from pathlib import Path

import cadquery as cq


CARRIER_HEIGHT = 8.0
BASE_HEIGHT = 4.0
BASE_RADIUS = 53.0

# Original cap's footprint, slightly inset. Its mounting axis is the XY origin.
CARRIER_OUTLINE = [
    (47.4, -23.6), (43.6, 9.0), (34.3, 69.9), (-12.0, 59.9),
    (-51.3, 51.3), (-59.9, 12.0), (-69.9, -34.3), (-9.0, -43.6),
    (27.0, -47.9), (28.0, -47.6),
]

# Centres from the four circular pilot profiles in the source cap mesh.
CAP_SCREWS = [
    (40.56484, 17.93743), (-17.93743, -40.56484),
    (-62.43203, -30.89528), (30.89528, 62.43203),
]

MAGNET_RADIUS = 35.0
MAGNET_POCKET_DIAMETER = 13.0
MAGNET_POCKET_DEPTH = 3.30
AXLE_CLEARANCE_DIAMETER = 4.30


def cutter(x, y, z, diameter, depth):
    return (
        cq.Workplane("XY", origin=(x, y, z))
        .circle(diameter / 2)
        .extrude(depth)
    )


def carrier():
    plate = cq.Workplane("XY").polyline(CARRIER_OUTLINE).close().extrude(CARRIER_HEIGHT)
    plate = plate.edges("|Z").fillet(1.5)
    # Two source screws sit close to beveled sides of the cap. Broaden the
    # carrier locally to leave 2.5 mm of material around each threaded pilot.
    for x, y in CAP_SCREWS[:2]:
        plate = plate.union(cutter(x, y, 0, 7.6, CARRIER_HEIGHT))
    plate = plate.cut(cutter(0, 0, -0.05, AXLE_CLEARANCE_DIAMETER, CARRIER_HEIGHT + 0.1))
    # The nut can be adjusted before the cap is screwed onto the carrier.
    plate = plate.cut(cutter(0, 0, 3.55, 14.0, CARRIER_HEIGHT - 3.55 + 0.05))
    plate = plate.cut(
        cutter(-MAGNET_RADIUS, 0, 1.40, MAGNET_POCKET_DIAMETER, CARRIER_HEIGHT - 1.35)
    )
    for x, y in CAP_SCREWS:
        plate = plate.cut(cutter(x, y, 1.8, 2.6, CARRIER_HEIGHT - 1.75))
    return plate


def stationary_base():
    plate = cq.Workplane("XY").circle(BASE_RADIUS).extrude(BASE_HEIGHT)
    # Slight relief leaves a central bearing pad and a wide, continuous glide rim.
    plate = plate.cut(
        cq.Workplane("XY", origin=(0, 0, BASE_HEIGHT - 0.35))
        .circle(BASE_RADIUS - 4)
        .circle(8.0)
        .extrude(0.40)
    )
    plate = plate.faces("<Z").workplane().cskHole(AXLE_CLEARANCE_DIAMETER, 8.6, 90)
    for x, y in ((-MAGNET_RADIUS, 0), (0, -MAGNET_RADIUS)):
        plate = plate.cut(cutter(x, y, -0.05, MAGNET_POCKET_DIAMETER, MAGNET_POCKET_DEPTH + 0.05))
    return plate


def main():
    reference = Path(__file__).resolve().parent.parent
    parts = {"low_profile_carrier": carrier(), "low_profile_index_base": stationary_base()}
    for name, part in parts.items():
        shape = part.val()
        if not shape.isValid() or len(shape.Solids()) != 1:
            raise RuntimeError(f"{name} must be one valid solid")
        cq.exporters.export(part, str(reference / "cad" / f"{name}.step"))
        cq.exporters.export(
            part, str(reference / "printable" / f"{name}.stl"), tolerance=0.01, angularTolerance=0.1
        )
        size = shape.BoundingBox()
        print(f"{name}: {size.xlen:.2f} × {size.ylen:.2f} × {size.zlen:.2f} mm")


if __name__ == "__main__":
    main()
