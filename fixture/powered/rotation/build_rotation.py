"""Build the tabletop 120-degree motorized spindle, reference XY coordinates in mm."""

from math import atan, degrees, sqrt
from pathlib import Path

import cadquery as cq


ROOT = Path(__file__).resolve().parent
TILT = degrees(atan(1 / sqrt(2)))
DECK_ORIGIN_HEIGHT = 40.0
MOTOR_Y = 60.0
RAIL_Y = (-35.0, 86.0)


def block(x, y, z, width, depth, height):
    return cq.Workplane("XY", origin=(x, y, z)).box(width, depth, height, centered=(True, True, False))


def round_cut(x, y, z, diameter, height):
    return cq.Workplane("XY", origin=(x, y, z)).circle(diameter / 2).extrude(height)


def slot(x, y, z, length, width, height, angle=90):
    return cq.Workplane("XY", origin=(x, y, z)).slot2D(length, width, angle=angle).extrude(height)


def drive_deck():
    # Shaft bearings press in from the top and bottom, against printed shoulders.
    part = block(0, 25, 0, 84.0, 140.0, 6.0).edges("|Z").fillet(3.0)
    part = part.union(round_cut(0, 0, -7.5, 26.0, 7.7))
    part = part.cut(round_cut(0, 0, -7.6, 7.0, 13.7))
    part = part.cut(round_cut(0, 0, -7.6, 16.18, 5.1))
    part = part.cut(round_cut(0, 0, 1.0, 16.18, 5.1))
    # 22 mm NEMA17 nose ring and 31 × 31 mm M3 pattern. Slots tension the belt.
    part = part.cut(slot(0, MOTOR_Y, -0.1, 28.0, 22.35, 6.2))
    for x in (-15.5, 15.5):
        for y in (MOTOR_Y - 15.5, MOTOR_Y + 15.5):
            part = part.cut(slot(x, y, -0.1, 8.2, 3.35, 6.2))
    for x in (-32.0, 32.0):
        for y in RAIL_Y:
            part = part.cut(round_cut(x, y, -0.1, 3.45, 6.2))
    for y in (-9.0, 9.0):
        part = part.cut(round_cut(-36.0, y, -0.1, 3.45, 6.2))
    # Shift to a flat build datum so the lower bearing boss can face down.
    return part.translate((0, 0, 7.5))


def rotating_cup():
    # The print's z=0 is at the shaft socket end. Tray underside is z=2.8.
    part = round_cut(0, 0, 2.8, 60.0, 5.1)
    part = part.union(round_cut(0, 0, 0, 20.0, 3.0))
    part = part.cut(round_cut(0, 0, 6.0, 54.6, 2.0))
    part = part.cut(round_cut(0, 0, -0.08, 5.12, 5.92))
    set_screw = cq.Workplane("YZ", origin=(2.3, 0, 1.5)).circle(1.30).extrude(8.0)
    part = part.cut(set_screw)
    # Rounded tab engages the switch before the JARED dwell; align by hand.
    flag = block(-31.2, 0, 4.1, 6.0, 4.6, 3.5).edges("|Z").fillet(1.0)
    return part.union(flag)


def home_switch_tower():
    # Located at x=-36 from the spindle, tangent travel is adjustable in Y.
    foot = block(-36, 0, 0, 8.0, 27.0, 3.5)
    wall = block(-40.0, 0, 3.2, 4.0, 17.0, 11.4)
    deck = block(-40.6, 0, 14.2, 19.0, 18.0, 2.1)
    part = foot.union(wall).union(deck)
    for y in (-9.0, 9.0):
        part = part.cut(slot(-36.0, y, -0.08, 6.0, 3.25, 3.68))
    # Two nominal 9.5 mm-spaced switch mounts; slots allow mini-lever adjustment.
    for x in (-45.25, -35.75):
        part = part.cut(slot(x, 0, 14.1, 5.0, 2.6, 2.3, angle=0))
    return part


def tilt_stand():
    half_depth = 36.0
    low = DECK_ORIGIN_HEIGHT - half_depth / sqrt(2)
    high = DECK_ORIGIN_HEIGHT + half_depth / sqrt(2)
    outline = [(-half_depth, 0), (half_depth, 0), (half_depth, low), (-half_depth, high)]
    rails = [cq.Workplane("XZ", origin=(0, y + 8, 0)).polyline(outline).close().extrude(16)
             for y in RAIL_Y]
    part = rails[0].union(rails[1])
    for x in (-32.0, 32.0):
        part = part.union(block(x, 25.5, 0, 8.0, 128, 5.0))
        for y in RAIL_Y:
            pilot = (round_cut(x, y, -10, 2.75, 10.1)
                     .rotate((0, 0, 0), (0, 1, 0), TILT).translate((0, 0, DECK_ORIGIN_HEIGHT)))
            part = part.cut(pilot)
    for x in (-41.0, 41.0):
        for y in RAIL_Y:
            part = part.union(round_cut(x, y, 0, 14.0, 4.8))
            part = part.cut(round_cut(x, y, -0.1, 4.5, 5.0))
    # Pocket encompasses the 42 mm motor at both extremes of the tension slots.
    motor_clearance = (block(0, 61.0, -26.0, 44.0, 47.5, 26.2)
                       .rotate((0, 0, 0), (0, 1, 0), TILT)
                       .translate((0, 0, DECK_ORIGIN_HEIGHT)))
    return part.cut(motor_clearance)


def main():
    (ROOT / "cad").mkdir(exist_ok=True)
    (ROOT / "printable").mkdir(exist_ok=True)
    parts = {"drive_deck": drive_deck(), "rotating_cup": rotating_cup(),
             "home_switch_tower": home_switch_tower(), "tilt_stand": tilt_stand()}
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
