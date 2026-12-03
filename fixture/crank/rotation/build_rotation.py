"""Build the manual 120-degree spindle and board-mounted tilt stand."""

from math import atan, cos, degrees, radians, sin, sqrt
from pathlib import Path

import cadquery as cq


ROOT = Path(__file__).resolve().parent
TILT = degrees(atan(1 / sqrt(2)))
DECK_ORIGIN_HEIGHT = 40.0
CRANK_Y = 110.0
BOARD_Y = (-35.0, 86.0)
RAIL_Y = (*BOARD_Y, 121.0)
DETENT_ANGLES = (-90, 150, 30)
MAGNET_RADIUS = 26.5


def block(x, y, z, width, depth, height):
    return cq.Workplane("XY", origin=(x, y, z)).box(width, depth, height, centered=(True, True, False))


def cylinder(x, y, z, diameter, height):
    return cq.Workplane("XY", origin=(x, y, z)).circle(diameter / 2).extrude(height)


def slot(x, y, z, length, width, height):
    return cq.Workplane("XY", origin=(x, y, z)).slot2D(length, width, angle=90).extrude(height)


def around(part, angle):
    return part.rotate((0, 0, 0), (0, 0, 1), angle)


def in_tilted_frame(part):
    return part.rotate((0, 0, 0), (0, 1, 0), TILT).translate((0, 0, DECK_ORIGIN_HEIGHT))


def bearing_seats(part, x, y):
    part = part.cut(cylinder(x, y, -7.60, 7.0, 13.70))
    part = part.cut(cylinder(x, y, -7.60, 16.18, 5.10))
    return part.cut(cylinder(x, y, 1.00, 16.18, 5.10))


def detent_tower(angle, dots):
    magnet = cylinder(MAGNET_RADIUS, 0, 5.9, 13.0, 16.5)
    index_tab = block(32.2, 0, 6.0, 10.2, 10.0, 16.4).edges("|Z").fillet(1.0)
    tower = magnet.union(index_tab).cut(cylinder(MAGNET_RADIUS, 0, 20.26, 6.24, 2.25))
    for i in range(dots):
        y = (i - (dots - 1) / 2) * 2.35
        tower = tower.cut(cylinder(34.5, y, 21.68, 1.55, 0.82))
    return around(tower, angle)


def drive_deck():
    part = block(0, 45.5, 0, 84.0, 181.0, 6.0).edges("|Z").fillet(3.0)
    part = part.union(cylinder(0, 0, -7.5, 26.0, 7.7))
    part = bearing_seats(part, 0, 0)
    part = part.cut(slot(0, CRANK_Y, -0.1, 31.0, 26.5, 6.20))
    for x in (-18, 18):
        for y in (CRANK_Y - 10, CRANK_Y + 10):
            part = part.cut(cylinder(x, y, -0.1, 3.45, 6.20))
    for x in (-32, 32):
        for y in RAIL_Y:
            part = part.cut(cylinder(x, y, -0.1, 3.45, 6.20))
    for index, angle in enumerate(DETENT_ANGLES, start=1):
        part = part.union(detent_tower(angle, index))
    return part.translate((0, 0, 7.5))


def crank_bearing_slide():
    part = cylinder(0, CRANK_Y, -7.5, 25.7, 13.5)
    part = part.union(block(0, CRANK_Y, -2.5, 44.5, 33.0, 2.5).edges("|Z").fillet(2.0))
    part = bearing_seats(part, 0, CRANK_Y)
    for x in (-18, 18):
        for y in (CRANK_Y - 10, CRANK_Y + 10):
            part = part.cut(slot(x, y, -2.58, 7.6, 3.35, 2.65))
    return part.translate((0, 0, 7.5))


def setscrew(x, y, z):
    return cq.Workplane("YZ", origin=(x + 2.3, y, z)).circle(1.30).extrude(8.0)


def rotating_cup():
    part = cylinder(0, 0, 2.8, 60.0, 5.1)
    part = part.union(cylinder(0, 0, 0, 20.0, 3.0))
    part = part.cut(cylinder(0, 0, 6.0, 54.6, 2.0))
    part = part.cut(cylinder(0, 0, -0.08, 5.12, 5.92))
    part = part.cut(setscrew(0, 0, 1.8))
    part = part.cut(cylinder(0, -MAGNET_RADIUS, 2.73, 6.24, 2.22))
    pointer = (cq.Workplane("XY", origin=(0, -29.4, 7.35))
               .polyline([(-1.6, 0.6), (1.6, 0.6), (0, -0.65)]).close().extrude(0.65))
    return part.cut(pointer)


def hand_crank():
    hub = cylinder(0, CRANK_Y, 0, 20.0, 8.8)
    arm = block(11.5, CRANK_Y, 6.7, 34.6, 12.0, 5.8).edges("|Z").fillet(2.2)
    part = hub.union(arm)
    part = part.cut(cylinder(0, CRANK_Y, -0.08, 5.12, 8.20))
    part = part.cut(setscrew(0, CRANK_Y, 3.2))
    return part.cut(cylinder(22, CRANK_Y, 6.60, 4.35, 6.00))


def turning_grip():
    part = cylinder(22, CRANK_Y, 0, 14.0, 21.0).edges(">Z").fillet(1.9)
    part = part.cut(cylinder(22, CRANK_Y, -0.10, 4.35, 21.2))
    return part.cut(cylinder(22, CRANK_Y, 16.8, 8.4, 4.3))


def tilt_stand():
    half_depth = 36.0
    low = DECK_ORIGIN_HEIGHT - half_depth / sqrt(2)
    high = DECK_ORIGIN_HEIGHT + half_depth / sqrt(2)
    outline = [(-half_depth, 0), (half_depth, 0), (half_depth, low), (-half_depth, high)]
    rails = [cq.Workplane("XZ", origin=(0, y + 8, 0)).polyline(outline).close().extrude(16)
             for y in RAIL_Y]
    part = rails[0]
    for x in (-32.0, 32.0):
        part = part.union(block(x, 43.0, 0, 8.0, 170, 5.0))
    for rail in rails[1:]:
        part = part.union(rail)
    # The rear rail retains both side supports but leaves the sliding shaft free.
    clearance = in_tilted_frame(block(0, CRANK_Y + 1.5, -19.0, 49.0, 41.0, 19.2))
    part = part.cut(clearance)
    for x in (-32.0, 32.0):
        for y in RAIL_Y:
            part = part.cut(in_tilted_frame(cylinder(x, y, -10, 2.75, 10.1)))
    for x in (-41.0, 41.0):
        for y in BOARD_Y:
            part = part.union(cylinder(x, y, 0, 14.0, 4.8))
            part = part.cut(cylinder(x, y, -0.1, 4.5, 5.0))
    return part


def main():
    (ROOT / "cad").mkdir(exist_ok=True)
    (ROOT / "printable").mkdir(exist_ok=True)
    parts = {
        "drive_deck": drive_deck(), "crank_bearing_slide": crank_bearing_slide(),
        "rotating_cup": rotating_cup(), "hand_crank": hand_crank(),
        "turning_grip": turning_grip(), "tilt_stand": tilt_stand(),
    }
    for name, part in parts.items():
        shape = part.val()
        if len(shape.Solids()) != 1 or not shape.isValid():
            raise RuntimeError(f"{name} is not a single valid solid")
        cq.exporters.export(part, str(ROOT / "cad" / f"{name}.step"))
        cq.exporters.export(part, str(ROOT / "printable" / f"{name}.stl"),
                            tolerance=0.012, angularTolerance=0.1)
        print(f"Generated {name}", flush=True)


if __name__ == "__main__":
    main()
