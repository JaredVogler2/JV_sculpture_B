"""Generate the three-stop carrier, Hall-sensor base, and emblem optical jig."""

import math
from pathlib import Path

import cadquery as cq


ROOT = Path(__file__).resolve().parents[1]
from build_low_profile import (  # noqa: E402
    BASE_HEIGHT, BASE_RADIUS, CARRIER_HEIGHT, MAGNET_POCKET_DEPTH,
    MAGNET_POCKET_DIAMETER, MAGNET_RADIUS, carrier, cutter, stationary_base,
)


SELECTOR_RADIUS = 43.0
SELECTOR_CENTRE = (-SELECTOR_RADIUS / math.sqrt(2), SELECTOR_RADIUS / math.sqrt(2))
SOURCE = (80.0, 165.0, 24.0)
SLIDE = (122.5, 123.75, 31.25)
SLIDE_LOCAL = tuple(SLIDE[i] - SOURCE[i] for i in range(2)) + (SLIDE[2],)
SOURCE_YAW = math.degrees(math.atan2(-165.0, 170.0))
CLIP_Y = 161.375 - SOURCE[1]
CLIP_WIDTH = 9.75


def placed_box(x, y, z, width, length, height):
    return (cq.Workplane("XY", origin=(x, y, z))
            .box(width, length, height, centered=(True, True, False)))


def radial(part):
    return part.rotate((0, 0, 0), (0, 0, 1), 135)


def three_stop_carrier():
    return carrier().cut(cutter(0, SELECTOR_RADIUS, 1.10, 6.30, CARRIER_HEIGHT))


def hall_index_base():
    plate = stationary_base()
    third = -MAGNET_RADIUS / math.sqrt(2)
    plate = plate.cut(cutter(third, third, -0.05, MAGNET_POCKET_DIAMETER, MAGNET_POCKET_DEPTH + 0.05))
    sensor_pocket = placed_box(SELECTOR_RADIUS, 0, -0.05, 13.0, 10.0, 3.30)
    wire_channel = placed_box(51.0, 0, -0.05, 5.0, 4.0, 2.05)
    return plate.cut(radial(sensor_pocket)).cut(radial(wire_channel))


def led_mount():
    # A 0.6 mm aperture in a thin 12.5 mm square metal shim seats flush at x=0.
    wall = placed_box(1.8, 0, 1.8, 3.6, 19.0, 31.2)
    front_shim_recess = placed_box(0.18, 0, SOURCE[2] - 6.4, 0.46, 12.8, 16.0)
    beam = cq.Workplane("YZ", origin=(-0.1, 0, SOURCE[2])).circle(3.6).extrude(4.0)
    holder = wall.cut(front_shim_recess).cut(beam)
    # Attach the LED or small heatsink behind the aperture with its own bracket.
    for y in (-7.1, 7.1):
        hole = cq.Workplane("YZ", origin=(-0.1, y, 14.0)).circle(1.6).extrude(4.0)
        holder = holder.cut(hole)
    return holder.rotate((0, 0, 0), (0, 0, 1), SOURCE_YAW)


def slide_mount():
    x, _, z = SLIDE_LOCAL
    floor = z - 13.5
    # One-sided clip at world y >= 156.5, beyond the projected card area.
    # The 65 × 27 mm transparent card cantilevers inward from this edge.
    post = placed_box(x, CLIP_Y, 2.0, 4.5, CLIP_WIDTH, z + 13.5 - 2.0)
    slot = placed_box(x, CLIP_Y, floor, 0.65, CLIP_WIDTH + 0.2, 28)
    return post.cut(slot)


def emblem_jig():
    x, _, _ = SLIDE_LOCAL
    foot = placed_box(0, 0, 0, 13.5, 19.5, 3.0).rotate((0, 0, 0), (0, 0, 1), SOURCE_YAW)
    slide_foot = placed_box(x, CLIP_Y, 0, 8.0, 13.0, 3.0)
    strap = placed_box(x / 2, CLIP_Y / 2, 0, x + 5.0, 11.0, 3.0)
    return foot.union(slide_foot).union(strap).union(led_mount()).union(slide_mount())


def main():
    (ROOT / "cad").mkdir(exist_ok=True)
    (ROOT / "printable").mkdir(exist_ok=True)
    models = {
        "three_stop_carrier": three_stop_carrier(),
        "hall_index_base": hall_index_base(),
        "emblem_optical_jig": emblem_jig(),
    }
    for name, model in models.items():
        solid = model.val()
        if not solid.isValid() or len(solid.Solids()) != 1:
            raise RuntimeError(f"{name} must be one valid solid")
        cq.exporters.export(model, str(ROOT / "cad" / f"{name}.step"))
        cq.exporters.export(model, str(ROOT / "printable" / f"{name}.stl"), tolerance=0.01, angularTolerance=0.1)
        print(f"{name} generated")


if __name__ == "__main__":
    main()
