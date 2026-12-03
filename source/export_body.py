"""Export the tilted-beam shadow body and verify the STL's three projections."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import binary_fill_holes, gaussian_filter
import vtk
from vtk.util.numpy_support import numpy_to_vtk, vtk_to_numpy


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PITCH = 1.25
WORLD = np.array([[2, -1, -1], [0, 1, -1], [1, 1, 1]], dtype=float)
WORLD /= np.linalg.norm(WORLD, axis=1)[:, None]
UP = np.array([-1 / np.sqrt(3), 0, np.sqrt(2/3)])
SCREEN_RIGHT = np.array([0., -1., 0.])
BEAM = np.array([np.sqrt(2/3), 0., 1/np.sqrt(3)])


def art_mesh(volume, coordinate_origin, pitch):
    padded = np.pad(binary_fill_holes(volume), pad_width=1).astype(np.uint8)
    image = vtk.vtkImageData()
    image.SetDimensions(*padded.shape[::-1])
    image.GetPointData().SetScalars(numpy_to_vtk(padded.ravel(), deep=True))
    contour = vtk.vtkFlyingEdges3D()
    contour.SetInputData(image)
    contour.SetValue(0, .5)
    contour.ComputeNormalsOff()
    contour.Update()
    mesh = contour.GetOutput()
    coords = vtk_to_numpy(mesh.GetPoints().GetData())
    coords[:] = ((coords - 1 + coordinate_origin) @ WORLD.T) * pitch
    mesh.GetPoints().Modified()
    return mesh


def write(mesh, destination):
    writer = vtk.vtkSTLWriter()
    writer.SetFileTypeToBinary()
    writer.SetFileName(str(destination))
    writer.SetInputData(mesh)
    if not writer.Write():
        raise RuntimeError("STL export failed")


def read(path):
    reader = vtk.vtkSTLReader()
    reader.SetFileName(str(path))
    reader.Update()
    return reader.GetOutput()


def check_mesh(mesh):
    edge = vtk.vtkFeatureEdges()
    edge.SetInputData(mesh)
    edge.BoundaryEdgesOn()
    edge.NonManifoldEdgesOn()
    edge.FeatureEdgesOff()
    edge.ManifoldEdgesOff()
    edge.Update()
    connected = vtk.vtkPolyDataConnectivityFilter()
    connected.SetInputData(mesh)
    connected.SetExtractionModeToAllRegions()
    connected.Update()
    if edge.GetOutput().GetNumberOfCells() or connected.GetNumberOfExtractedRegions() != 1:
        raise RuntimeError("The export must be one watertight component")


def screen_images(mesh, lowest_visible_v, focal_length=120, throw=130):
    points = vtk_to_numpy(mesh.GetPoints().GetData()).astype(float)
    faces = vtk_to_numpy(mesh.GetPolys().GetConnectivityArray()).reshape((-1,3))
    images = {}
    # A finite 0.6 mm emitter behind the collimator creates a small penumbra.
    # This Gaussian is an approximation to the ray-angle spread and excludes
    # lens distortion. All projected edges come from the actual exported mesh.
    half_penumbra = .6 * throw / focal_length / 2
    scale = 12
    for angle, name in zip((0,-120,-240), ("jared","vogler","emblem")):
        t = np.radians(angle)
        s, c = np.sin(t), np.cos(t)
        yaw = np.array([[c,-s,0],[s,c,0],[0,0,1]])
        rotated = points @ yaw.T
        u = rotated @ SCREEN_RIGHT
        v = rotated @ UP
        image = Image.new("L",(round(90*scale),round(46*scale)),255)
        pen = ImageDraw.Draw(image)
        px = (45+u) * scale
        py = (46-(v-lowest_visible_v)) * scale
        selected = faces[v[faces].max(axis=1) >= lowest_visible_v]
        for face in selected:
            pen.polygon(list(zip(px[face],py[face])),fill=24)
        proof = gaussian_filter(np.array(image,dtype=float), sigma=.45*half_penumbra*scale)
        images[name] = Image.fromarray(proof.clip(0,255).astype(np.uint8))
    return images


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--field",type=Path,default=HERE / "reinforced_volume.npz")
    cli.add_argument("--blender",default=shutil.which("blender"))
    options = cli.parse_args()
    if not options.blender:
        raise SystemExit("Blender is required for the platform union")
    with np.load(options.field) as data:
        coordinates = data["coordinates"]
        volume = data["volume"]
        root = data["voxel_root_q"]
        pitch = float(data["pitch_mm"]) if "pitch_mm" in data.files else PITCH
        crop = float(np.max(data["lower"])) * pitch / np.sqrt(2)

    mesh = art_mesh(volume, float(coordinates[0]), pitch)
    check_mesh(mesh)
    low_z = mesh.GetBounds()[4]
    root_z = float(np.dot(WORLD[2],root) * pitch)
    base_bottom = np.floor(low_z) - 3.5
    base_top = base_bottom + 3.2
    stack = {"floor":float(base_bottom),"plate_top":float(base_top),"stem_top":root_z+6.0,
             "plate_radius":27.0,"stem_radius":7.5,"stem_lower_overlap":.6}
    (ROOT / "printable").mkdir(exist_ok=True)
    (ROOT / "proof").mkdir(exist_ok=True)
    destination = ROOT / "printable/jv_fdm_three_shadows.stl"
    with TemporaryDirectory(prefix="jv-fdm-") as scratch:
        scratch = Path(scratch)
        art = scratch / "art.stl"
        write(mesh, art)
        geometry_info = scratch / "base.json"
        geometry_info.write_text(json.dumps(stack))
        subprocess.run([options.blender,"-b","-t","2","--python",str(HERE / "fuse_platform_blender.py"),
                        "--",str(art),str(geometry_info),str(destination)],check=True)

    finished = read(destination)
    check_mesh(finished)
    bounds = finished.GetBounds()
    dimensions = [round(bounds[i+1]-bounds[i],2) for i in (0,2,4)]
    datum = -base_bottom
    crop_v = crop + datum * UP[2]
    for name, image in screen_images(finished,crop_v).items():
        image.save(ROOT / f"proof/{name}.png")
    description = {
        "pitch_mm":pitch,"body_dimensions_mm":dimensions,"triangles":finished.GetNumberOfCells(),
        "plate_diameter_mm":stack["plate_radius"]*2,"plate_thickness_mm":3.2,
        "axis_datum_z_above_plate_bottom_mm":round(datum,3),
        "visible_screen_lower_edge_v_relative_to_beam_mm":round(crop,3),
        "light_direction_xyz":BEAM.tolist(),"screen_up_xyz":UP.tolist(),
        "view_angles_counterclockwise_deg":[0,-120,-240],
    }
    (ROOT / "source/geometry.json").write_text(json.dumps(description,indent=2)+"\n")
    print("Verified watertight, one connected surface:",description)


if __name__ == "__main__":
    main()
