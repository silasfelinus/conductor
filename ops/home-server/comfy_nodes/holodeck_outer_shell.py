"""Keep only the outside of a TRELLIS.2 surface.

TRELLIS.2 draws many solid things as a thin hollow wall with mixed face directions.
ComfyUI's own remesher reads inside and outside from those directions, so it returns
both walls full of pinholes, and Decimate Mesh then stalls far above a headset budget.
Here the outside is whatever can be reached from the edge of the box once pinholes
are sealed, so a closed skin comes back whatever the faces say. An opening wider than
about 2% of the box stays open. Written against ComfyUI 0.41.0's own remesh helpers.
"""
import numpy as np
import torch
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

import comfy.model_management
from comfy_api.latest import IO, ComfyExtension
from comfy_extras.mesh3d.postprocess import remesh

CORNERS = [[x, y, z] for z in (0, 1) for y in (0, 1) for x in (0, 1)]


def drop_specks(faces, vertices, share):
    f = faces.cpu().numpy()
    pairs = np.concatenate([f[:, :2], f[:, 1:]])
    _, label = connected_components(
        coo_matrix((np.ones(len(pairs), np.int8), (pairs[:, 0], pairs[:, 1])), shape=(vertices, vertices)),
        directed=False)
    part = label[f[:, 0]]
    counts = np.bincount(part)
    return faces[torch.from_numpy(counts[part] >= counts.max() * share).to(faces.device)]


def corner_keys(voxels, side):
    corners = (voxels[:, None] + torch.tensor(CORNERS, device=voxels.device)[None]).reshape(-1, 3)
    return torch.unique((corners[:, 0] * side + corners[:, 1]) * side + corners[:, 2])


def grow(solid, steps, within=None):
    """Grow by about a ball: faces and edges take turns."""
    for step in range(steps):
        shape = ndimage.generate_binary_structure(3, 1 + step % 2)
        solid = ndimage.binary_dilation(solid, shape, mask=within)
    return solid


def outer_shell(vertices, faces, resolution=512, seal=5, speck_share=0.005):
    """Close the outside of a surface; `seal` is how many cells wide half a pinhole may be."""
    device = vertices.device
    side = resolution + 1
    cell = (resolution + 4 * seal) / resolution / resolution  # room for the seal around a full-size shape
    scale, center = cell * resolution, torch.zeros(3, device=device)
    triangles = vertices[faces.long()]
    voxels, tree = remesh._build_narrow_band_voxels(vertices, faces, center, scale, resolution, cell)
    if voxels.numel() == 0:
        raise ValueError("The shape is empty")

    def distance_at(keys):
        grid = torch.stack([keys // (side * side), keys // side % side, keys % side], 1)
        return remesh._udf_exact((grid.float() / resolution - 0.5) * scale + center, triangles, tree=tree)[0]

    keys = corner_keys(voxels, side)
    wall = np.zeros(side ** 3, bool)
    wall[keys[distance_at(keys) <= cell].cpu().numpy()] = True
    wall = wall.reshape(side, side, side)
    label, _ = ndimage.label(~grow(wall, seal))
    if not label[0, 0, 0]:
        raise ValueError("The shape does not fit its box")
    outside = grow(label == label[0, 0, 0], seal, ~wall)
    del label, wall

    # Every cell with a corner on each side holds a piece of the skin.
    some, every = outside, outside
    for axis in range(3):
        low, high = [slice(None)] * 3, [slice(None)] * 3
        low[axis], high[axis] = slice(None, -1), slice(1, None)
        some, every = some[tuple(low)] | some[tuple(high)], every[tuple(low)] & every[tuple(high)]
    voxels = torch.from_numpy(np.argwhere(some & ~every)).to(device)
    keys = corner_keys(voxels, side)
    field = (distance_at(keys) - cell).abs().clamp(cell * 1e-3, cell)
    field = torch.where(torch.from_numpy(outside.reshape(-1)[keys.cpu().numpy()]).to(device), field, -field)
    points, made = remesh._dual_contour(voxels, field, keys, resolution, scale, center)
    made = drop_specks(made, len(points), speck_share)
    used, index = torch.unique(made, return_inverse=True)
    return points[used], index.reshape(-1, 3)


class HolodeckOuterShell(IO.ComfyNode):
    @classmethod
    def define_schema(cls):
        return IO.Schema(
            node_id="HolodeckOuterShell", display_name="Holodeck Outer Shell", category="3d/mesh",
            description="One closed outside surface from a TRELLIS.2 shape.",
            inputs=[IO.Mesh.Input("mesh"),
                    IO.Int.Input("resolution", default=512, min=64, max=1024, step=64)],
            outputs=[IO.Mesh.Output("mesh")])

    @classmethod
    def execute(cls, mesh, resolution):
        from comfy_extras.nodes_mesh_postprocess import (
            _mesh_face_count, _prepare_gpu_mesh_processing, _process_mesh_batch)
        device = comfy.model_management.get_torch_device()
        _prepare_gpu_mesh_processing(device, _mesh_face_count(mesh) * 512)

        def one(v, f, c):
            points, made = outer_shell(v.to(device).float(), f.to(device).long(), resolution)
            return points.to(v.device), made.to(device=f.device, dtype=torch.int32), None

        return _process_mesh_batch(mesh, one)


class HolodeckMesh(ComfyExtension):
    async def get_node_list(self):
        return [HolodeckOuterShell]


async def comfy_entrypoint():
    return HolodeckMesh()
