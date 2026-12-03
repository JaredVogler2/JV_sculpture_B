"""Export the manually indexed side-light sculpture's shallow spinner."""

from math import cos, radians, sin, sqrt
from pathlib import Path

import cadquery as cq


ROOT = Path(__file__).resolve().parent
THICKNESS = 4.4
MAGNET_RADIUS = 20.0
MAGNET_DIAMETER = 6.25
MAGNET_DEPTH = 3.05
DETENTS = (0, 120, 240)


def cylinder(x, y, z, diameter, height):
    return cq.Workplane("XY", origin=(x, y, z)).circle(diameter / 2).extrude(height)


def ring(inner, outer, z, height):
    return cq.Workplane("XY", origin=(0, 0, z)).circle(outer / 2).circle(inner / 2).extrude(height)


def index_notches(part, radius, angles, top):
    for angle in angles:
        notch = (cq.Workplane("XY", origin=(radius, 0, top - 0.6))
                 .polyline([(-3, 0), (1, -1.6), (1, 1.6)]).close().extrude(0.7)
                 .rotate((0, 0, 0), (0, 0, 1), angle))
        part = part.cut(notch)
    return part


def fixed_base():
    part = cylinder(0, 0, 0, 70.0, THICKNESS)
    part = part.faces("<Z").workplane().cskHole(4.25, 8.6, 90)
    part = part.cut(ring(17.0, 44.0, THICKNESS - 0.30, 0.40))
    for angle in DETENTS:
        t = radians(angle)
        x, y = MAGNET_RADIUS * cos(t), MAGNET_RADIUS * sin(t)
        part = part.cut(cylinder(x, y, -0.08, MAGNET_DIAMETER, MAGNET_DEPTH + 0.08))
    return index_notches(part, 35.0, DETENTS, THICKNESS)


def carrier():
    part = cylinder(0, 0, 0, 60.0, THICKNESS)
    part = part.union(ring(54.6, 60.0, THICKNESS - 0.04, 1.84))
    part = part.cut(cylinder(0, 0, -0.08, 4.25, THICKNESS + 0.16))
    part = part.cut(cylinder(0, 0, THICKNESS - 3.35, 12.5, 3.45))
    part = part.cut(cylinder(MAGNET_RADIUS, 0, THICKNESS - MAGNET_DEPTH, MAGNET_DIAMETER, MAGNET_DEPTH + 0.1))
    return index_notches(part, 30.0, (0,), THICKNESS + 1.8)


def angled_platform():
    # Rotate the whole optical arrangement by atan(1/sqrt(2)) to level its beam.
    half_depth = 31.0
    low_end = 5.0
    high_end = low_end + 2 * half_depth / sqrt(2)
    outline = [(-half_depth, 0), (half_depth, 0), (half_depth, low_end), (-half_depth, high_end)]
    return cq.Workplane("XZ", origin=(0, 39, 0)).polyline(outline).close().extrude(78.0)


def main():
    (ROOT / "cad").mkdir(exist_ok=True)
    (ROOT / "printable").mkdir(exist_ok=True)
    parts = {"stationary_index_base": fixed_base(), "rotating_cup": carrier(),
             "angled_platform": angled_platform()}
    for name, part in parts.items():
        shape = part.val()
        if len(shape.Solids()) != 1 or not shape.isValid():
            raise RuntimeError(f"{name} must export as one valid solid")
        cq.exporters.export(part, str(ROOT / "cad" / f"{name}.step"))
        cq.exporters.export(part, str(ROOT / "printable" / f"{name}.stl"),
                            tolerance=0.01, angularTolerance=0.1)
        print(f"Generated {name}")


if __name__ == "__main__":
    main()
