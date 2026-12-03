"""Blender background-mode worker. Fuse the art, mount stem, and print platform."""
import json
from pathlib import Path
import sys
import bpy


def cylinder(name, radius, lower, upper):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=96,radius=radius,depth=upper-lower,location=(0,0,(lower+upper)/2)
    )
    item=bpy.context.object
    item.name=name
    return item


def join(a,b):
    bpy.context.view_layer.objects.active=a
    union=a.modifiers.new("Fused solid","BOOLEAN")
    union.operation="UNION"
    union.solver="EXACT"
    union.object=b
    bpy.ops.object.modifier_apply(modifier=union.name)
    bpy.data.objects.remove(b,do_unlink=True)


def main():
    source, dimensions, output = map(Path, sys.argv[sys.argv.index("--")+1:])
    fit=json.loads(dimensions.read_text())
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.wm.stl_import(filepath=str(source))
    art=bpy.context.object
    plate=cylinder("Mounting platform",fit["plate_radius"],fit["floor"],fit["plate_top"])
    stem=cylinder("Support at optical axis",fit["stem_radius"],
                  fit["plate_top"]-fit["stem_lower_overlap"],fit["stem_top"])
    join(plate,stem)
    join(plate,art)
    plate.location.z -= fit["floor"]
    bpy.ops.object.select_all(action="DESELECT")
    plate.select_set(True)
    bpy.ops.wm.stl_export(filepath=str(output),export_selected_objects=True,
                          ascii_format=False)


if __name__ == "__main__":
    main()
