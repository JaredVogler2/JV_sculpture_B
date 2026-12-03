"""Reinforce the inclined three-shadow body without adding unwanted shadow rays."""
from pathlib import Path
import argparse
from itertools import product

import numpy as np
from scipy.ndimage import binary_dilation, convolve, generate_binary_structure, label


HERE = Path(__file__).resolve().parent
PITCH_MM = 1.25
MIN_AXIAL_SUM = -39
MAX_AXIAL_SUM = 35
FACES = generate_binary_structure(3, 1)
FACE_KERNEL = FACES.astype(np.int8)
FACE_KERNEL[1, 1, 1] = 0
ONE_RING = generate_binary_structure(3, 3)
NEIGHBORS = tuple(
    (dz, dy, dx)
    for dz, dy, dx in product((-1, 0, 1), repeat=3)
    if abs(dz) + abs(dy) + abs(dx) == 1
)


def three_projections(volume):
    """Return target-plane axes in their native order: (y,z),(z,x),(x,y)."""
    return volume.any(2).T, volume.any(1), volume.any(0).T


def supports_allowed(targets, limits, coords):
    left, right = np.meshgrid(coords, coords, indexing="ij")
    up = left + right
    a, b, c = (target | (up < limit) for target, limit in zip(targets, limits))
    axial = coords[:, None, None] + coords[None, :, None] + coords[None, None, :]
    within_height = (axial >= MIN_AXIAL_SUM) & (axial <= MAX_AXIAL_SUM)
    return a.T[:, :, None] & b[:, None, :] & c.T[None, :, :] & within_height, up, axial


def prune_redundant_tips(volume, targets, root_index):
    """Remove terminal voxels that do not carry a required shadow pixel."""
    totals = [volume.sum(2).T, volume.sum(1), volume.sum(0).T]
    while True:
        degree = convolve(volume.astype(np.int8), FACE_KERNEL, mode="constant")
        removed = 0
        for z, y, x in np.argwhere(volume & (degree == 1)):
            if abs(z - root_index[0]) + abs(y - root_index[1]) + abs(x - root_index[2]) <= 4:
                continue
            pairs = ((y, z), (z, x), (x, y))
            if any(target[p] and count[p] == 1 for target, count, p in zip(targets, totals, pairs)):
                continue
            live_neighbors = 0
            for dz, dy, dx in NEIGHBORS:
                point = z + dz, y + dy, x + dx
                if all(0 <= q < size for q, size in zip(point, volume.shape)):
                    live_neighbors += int(volume[point])
            if live_neighbors != 1:
                continue
            volume[z, y, x] = False
            for count, p in zip(totals, pairs):
                count[p] -= 1
            removed += 1
        if not removed:
            return volume


def verify(volume, targets, limits, up, axial):
    if label(volume, structure=FACES)[1] != 1:
        raise RuntimeError("The sculpture must remain a single face-connected body")
    degree = convolve(volume.astype(np.int8), FACE_KERNEL, mode="constant")
    loss = []
    for projected, target, floor in zip(three_projections(volume), targets, limits):
        missed = target & ~projected
        extra = projected & ~target & (up >= floor)
        iou = (target & projected).sum() / (target | extra).sum()
        loss.append((int(missed.sum()), int(extra.sum()), iou))
    if any(row[0] for row in loss):
        raise RuntimeError("A required shadow pixel disappeared")
    extent = axial[volume]
    height = (np.ptp(extent) + 3) / np.sqrt(3) * PITCH_MM
    return np.asarray(loss), np.bincount(degree[volume], minlength=7), height


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=Path, default=HERE / "sparse_seed.npz")
    parser.add_argument("--out", type=Path, default=HERE / "reinforced_volume.npz")
    args = parser.parse_args()
    seed = dict(np.load(args.seed))
    sparse = seed.pop("volume")
    limits = seed["lower"]
    coords = seed["coordinates"]
    root_index = tuple(int(q - coords[0]) for q in seed["voxel_root_q"])
    targets = tuple(seed[f"target_{axis}"] for axis in "xyz")
    allowed, up, axial = supports_allowed(targets, limits, coords)
    reinforced = sparse | (binary_dilation(sparse, structure=ONE_RING) & allowed)
    components, _ = label(reinforced, structure=FACES)
    reinforced = components == components[root_index]
    reinforced = prune_redundant_tips(reinforced, targets, root_index)
    for original, final, floor in zip(three_projections(sparse), three_projections(reinforced), limits):
        if np.any(final & ~original & (up >= floor)):
            raise RuntimeError("Reinforcement introduced a new visible shadow pixel")
    loss, neighbors, height = verify(reinforced, targets, limits, up, axial)
    print("Voxels", int(reinforced.sum()), "face neighbors", neighbors.tolist())
    print("Physical height mm", round(height, 3), "missed/extra/IoU", loss.tolist())
    np.savez_compressed(
        args.out, volume=reinforced, pitch_mm=PITCH_MM, axial_height_mm=height,
        face_neighbor_counts=neighbors, connected_components=1, loss=loss, **seed,
    )


if __name__ == "__main__":
    main()
