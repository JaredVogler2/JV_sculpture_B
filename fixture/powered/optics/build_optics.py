"""Build the fixed Fresnel, aperture-LED, and matte-screen supports."""
from pathlib import Path

import cadquery as cq

HERE = Path(__file__).resolve().parent
CROP = 5.303
FOOT_X = 30.0
FOOT_Y = 34.0
FOOT_H = 10.0
UPRIGHT_WIDTH = 20.0
UPRIGHT_THICKNESS = 8.0
LENS_RAIL = 68.0
SCREEN_RAIL = 57.0
LED_RAIL = 38.0


def box(width, length, height, x=0, y=0, z=0):
    return cq.Workplane("XY").box(
        width, length, height, centered=(True, True, False)
    ).translate((x, y, z))


def drill(part, points, diameter, length=16.0, z=-1.0):
    cutters = cq.Workplane("XY", origin=(0, 0, z)).pushPoints(points).circle(diameter / 2).extrude(length)
    return part.cut(cutters)


def upright_foot():
    foot = box(FOOT_X, FOOT_Y, FOOT_H)
    foot = drill(foot, [(-10, 0), (10, 0)], 4.5)
    foot = foot.cut(box(UPRIGHT_THICKNESS + .45, UPRIGHT_WIDTH + .45, 8, z=3))
    cross_hole = cq.Workplane("XZ", origin=(0, 18, 6)).circle(1.70).extrude(36)
    return foot.cut(cross_hole)


def upright():
    # CAD Y is upward when installed. The tenon seats 3 mm above the table.
    profile = box(UPRIGHT_WIDTH, 129, UPRIGHT_THICKNESS, y=64.5)
    # Slot ends centered 56 and 113 above the tenon foot, 59 and 116 from tabletop.
    slot = cq.Workplane("XY", origin=(0, 0, -1)).center(0, 84.5).slot2D(62.6, 5.6, 90).extrude(10)
    cross_hole = cq.Workplane("YZ", origin=(-11, 3, 4)).circle(1.65).extrude(22)
    return profile.cut(slot).cut(cross_hole)


def lens_frame():
    # Rear face is z=0, facing the posts. The lens rests on the 3.6 mm shoulder.
    rim = box(118, 118, 5)
    for sign in (-1, 1):
        rim = rim.union(box(24, 54, 5, x=sign * 67, y=0))
    rim = rim.cut(box(108, 108, 8, z=-1))
    rim = rim.cut(box(112.4, 112.4, 2.4, z=3.6))
    rim = drill(rim, [(-LENS_RAIL, 0), (LENS_RAIL, 0)], 5.6)
    # Retainer screws are outside the lens perimeter, away from the light field.
    points = [(sign * 66, vertical) for sign in (-1, 1) for vertical in (-19, 19)]
    rim = drill(rim, points, 3.4)
    for x, y in points:
        nut_seat = cq.Workplane("XY", origin=(x, y, -0.1)).polygon(6, 6.55).extrude(2.7)
        rim = rim.cut(nut_seat)
    return rim


def lens_retainer():
    front = box(118, 118, 2.8)
    for sign in (-1, 1):
        for vertical in (-19, 19):
            front = front.union(box(17, 14, 2.8, x=sign * 63.5, y=vertical))
    front = front.cut(box(108, 108, 5, z=-1))
    points = [(sign * 66, vertical) for sign in (-1, 1) for vertical in (-19, 19)]
    return drill(front, points, 3.4)


def screen_frame():
    midpoint = CROP + 23.0
    frame = box(108.0, 58.0, 4.5, y=midpoint)
    for sign in (-1, 1):
        frame = frame.union(box(18, 17.5, 4.5, x=sign * 55, y=2))
    frame = frame.cut(box(90, 46, 8, y=midpoint, z=-1))
    # The 98 × 54 mm matte card seats in the back and is held by external tape.
    frame = frame.cut(box(98.4, 54.4, 1.4, y=midpoint, z=-.1))
    return drill(frame, [(-SCREEN_RAIL, 0), (SCREEN_RAIL, 0)], 5.6)


def led_heatsink_carrier():
    # This carrier holds metal rods. Printed surfaces do not contact the sink.
    frame = box(86, 54, 6).cut(box(46, 46, 8, z=-1))
    frame = drill(frame, [(-LED_RAIL, 0), (LED_RAIL, 0)], 5.6)
    bolt_points = [(sign * 24, vertical) for sign in (-1, 1) for vertical in (-14, 14)]
    for x, y in bolt_points:
        lug = cq.Workplane("XY", origin=(x, y, 0)).circle(4.5).extrude(6)
        frame = frame.union(lug)
    return drill(frame, bolt_points, 4.5)


def main():
    parts = {
        "upright_foot": upright_foot(),
        "upright": upright(),
        "lens_frame": lens_frame(),
        "lens_retainer": lens_retainer(),
        "screen_frame": screen_frame(),
        "led_heatsink_carrier": led_heatsink_carrier(),
    }
    for subfolder in ("printable", "cad"):
        (HERE / subfolder).mkdir(parents=True, exist_ok=True)
    for name, part in parts.items():
        shape = part.val()
        if not shape.isValid() or len(shape.Solids()) != 1:
            raise RuntimeError(f"{name} must be one valid solid")
        cq.exporters.export(part, str(HERE / "cad" / f"{name}.step"))
        cq.exporters.export(
            part, str(HERE / "printable" / f"{name}.stl"),
            tolerance=0.03, angularTolerance=0.12
        )
        bbox = shape.BoundingBox()
        print(f"{name}: {bbox.xlen:.3f} × {bbox.ylen:.3f} × {bbox.zlen:.3f} mm")


if __name__ == "__main__":
    main()
