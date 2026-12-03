"""Generate the three PETG or PLA+ hand-crank fixture base tiles."""
from dataclasses import dataclass
from pathlib import Path
import csv
import json

import cadquery as cq

HERE = Path(__file__).resolve().parent
HEIGHT = 8.0
YMIN, YMAX = -93.0, 102.0
KEY_DEPTH = 12.0
KEY_WIDTH = 30.0
KEY_Y = (-30.0, 30.0)
STRAP_Y = (-74.0, 74.0)
SEAMS = (-194.0, 23.0)
CROSS_STRAP_PITCH = 22.0
NUT_SEAT_DEPTH = 3.6
NUT_CIRCUM_DIAMETER = 8.4


@dataclass(frozen=True)
class Tile:
    name: str
    begin: float
    end: float
    female: bool
    male: bool

    @property
    def assembling_center(self):
        return (self.begin + self.end) / 2, (YMIN + YMAX) / 2, 0.0


TILES = (
    Tile("source_tile", -316.0, SEAMS[0], False, True),
    Tile("lens_drive_tile", SEAMS[0], SEAMS[1], True, True),
    Tile("screen_tile", SEAMS[1], 128.0, True, False),
)
STATIONS = (
    ("LED posts", (-296.0, -276.0), (-38.0, 38.0)),
    ("Lens posts", (-152.0, -132.0), (-68.0, 68.0)),
    ("Hand crank stand", (-74.89, 7.11), (-35.0, 86.0)),
    ("Screen posts", (85.3, 105.3), (-57.0, 57.0)),
)


def slab(x0, x1, y0, y1, height=HEIGHT, z=0.0):
    return cq.Workplane("XY").box(
        x1 - x0, y1 - y0, height, centered=(True, True, False)
    ).translate(((x0 + x1) / 2, (y0 + y1) / 2, z))


def fixing_hole(part, x, y):
    passage = cq.Workplane("XY", origin=(x, y, -.10)).circle(2.25).extrude(HEIGHT + .20)
    seat = cq.Workplane("XY", origin=(x, y, -.10)).polygon(6, NUT_CIRCUM_DIAMETER).extrude(NUT_SEAT_DEPTH + .10)
    return part.cut(passage).cut(seat)


def holes():
    result = [
        (station, x, y)
        for station, xs, ys in STATIONS
        for y in ys
        for x in xs
    ]
    for i, seam in enumerate(SEAMS, start=1):
        for y in STRAP_Y:
            for sign in (-1, 1):
                result.append((f"Joint {i} strap", seam + sign * CROSS_STRAP_PITCH / 2, y))
    return result


def build_tile(spec):
    tile = slab(spec.begin, spec.end, YMIN, YMAX).edges("|Z").fillet(4)
    if spec.name == "lens_drive_tile":
        # The crank stand has an unbolted rear support out to Y=131 mm.
        rear_support = slab(-90.0, 20.0, 96.0, 134.0).edges("|Z").fillet(4)
        tile = tile.union(rear_support)
    if spec.male:
        for y in KEY_Y:
            tongue = slab(spec.end - 1.0, spec.end + KEY_DEPTH, y - KEY_WIDTH / 2, y + KEY_WIDTH / 2)
            tile = tile.union(tongue.edges("|Z").fillet(1.0))
    if spec.female:
        for y in KEY_Y:
            clearance = .25
            socket = slab(
                spec.begin - 1.0, spec.begin + KEY_DEPTH + .35,
                y - KEY_WIDTH / 2 - clearance, y + KEY_WIDTH / 2 + clearance,
                height=HEIGHT + .20, z=-.10,
            )
            tile = tile.cut(socket)
    for _, x, y in holes():
        if spec.begin < x < spec.end:
            tile = fixing_hole(tile, x, y)
    if spec.name == "lens_drive_tile":
        # The datum mark is a shallow cross that leaves the plate underside flat.
        for half_x, half_y in ((3, .30), (.30, 3)):
            mark = slab(-half_x, half_x, -half_y, half_y, .45, HEIGHT - .35)
            tile = tile.cut(mark)
    return tile


def check_assembly(tiles):
    for left, right in zip(tiles, tiles[1:]):
        overlap = left.intersect(right)
        if overlap.val().Volume() > 0.01:
            raise RuntimeError("The locating tabs interfere with their sockets")
    for tile in tiles:
        shape = tile.val()
        if not shape.isValid() or len(shape.Solids()) != 1:
            raise RuntimeError("A plate is not a single valid solid")


def main():
    printable = HERE / "printable"
    cad = HERE / "cad"
    printable.mkdir(parents=True, exist_ok=True)
    cad.mkdir(parents=True, exist_ok=True)
    world = [build_tile(t) for t in TILES]
    check_assembly(world)
    positions = {}
    for spec, tile in zip(TILES, world):
        center = spec.assembling_center
        local = tile.translate(tuple(-value for value in center))
        shape = local.val()
        bounds = shape.BoundingBox()
        if max(bounds.xlen, bounds.ylen) > 235.01:
            raise RuntimeError(f"{spec.name} exceeds 235 mm in the print plane")
        size = [round(d, 3) for d in (bounds.xlen, bounds.ylen, bounds.zlen)]
        positions[spec.name] = {"assembly_translation_mm": center, "bounds_mm": size}
        cq.exporters.export(local, str(printable / f"{spec.name}.stl"), tolerance=.04, angularTolerance=.12)
        cq.exporters.export(local, str(cad / f"{spec.name}.step"))
        print(spec.name, size, center)
    assembly = cq.Assembly(name="hand_crank_base")
    for spec, tile in zip(TILES, world):
        assembly.add(tile, name=spec.name)
    assembly.export(str(cad / "base_assembly.step"))
    (HERE / "tile-placement.json").write_text(json.dumps(positions, indent=2) + "\n")
    with (HERE / "base-holes.csv").open("w") as stream:
        rows = csv.writer(stream, lineterminator="\n")
        rows.writerow(("part", "x_mm", "y_mm", "clearance_mm"))
        rows.writerows((part, f"{x:.2f}", f"{y:.2f}", "4.50") for part, x, y in holes())


if __name__ == "__main__":
    main()
