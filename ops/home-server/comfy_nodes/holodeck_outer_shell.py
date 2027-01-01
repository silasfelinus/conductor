"""Our two nodes for TRELLIS.2: keep only the outside, and match the colours to the picture.

Both live in this one file because the private engine loads it by name and copies it
in at each start, so a pull updates them with no relay restart.

Outer shell. TRELLIS.2 draws many solid things as a thin hollow wall with mixed face directions.
ComfyUI's own remesher reads inside and outside from those directions, so it returns
both walls full of pinholes, and Decimate Mesh then stalls far above a headset budget.
Here the outside is whatever can be reached from the edge of the box once pinholes
are sealed, so a closed skin comes back whatever the faces say. An opening wider than
about 2% of the box stays open. Written against ComfyUI 0.41.0's own remesh helpers.

Picture colours. TRELLIS.2 paints darker than the picture it was given (gold comes back
as copper). The model is turned until it lines up with the picture, each family of alike
colours is compared with the picture at the same pixels, and the whole texture is moved by
those differences. It changes colours, never adds detail, and leaves the texture alone
when the model and picture cannot be lined up.
"""
import logging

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


LINEAR_TO_LMS = np.array([[.4122214708, .5363325363, .0514459929],
                          [.2119034982, .6806995451, .1073969566],
                          [.0883024619, .2817188376, .6299787005]])
LMS_TO_OKLAB = np.array([[.2104542553, .7936177850, -.0040720468],
                         [1.9779984951, -2.4285922050, .4505937099],
                         [.0259040371, .7827717662, -.8086757660]])
VIEW = 256  # pixels across when the model and picture are compared


def to_oklab(rgb):
    rgb = np.asarray(rgb, np.float64)
    linear = np.where(rgb <= .04045, rgb / 12.92, ((rgb + .055) / 1.055) ** 2.4)
    return np.cbrt(linear @ LINEAR_TO_LMS.T) @ LMS_TO_OKLAB.T


def to_rgb(lab):
    lms = (lab @ np.linalg.inv(LMS_TO_OKLAB).T) ** 3
    linear = (lms @ np.linalg.inv(LINEAR_TO_LMS).T).clip(0, 1)
    return np.where(linear <= .0031308, linear * 12.92, 1.055 * linear ** (1 / 2.4) - .055)


def surface_points(vertices, faces, uvs, texture, count=400_000):
    """Evenly spread points on the surface, with their texture colour."""
    triangles = vertices[faces]
    area = np.linalg.norm(np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0]), axis=1)
    rng = np.random.default_rng(0)
    chosen = rng.choice(len(faces), count, p=area / area.sum())
    weight = rng.dirichlet((1, 1, 1), count)[..., None]
    points, at = (triangles[chosen] * weight).sum(1), (uvs[faces[chosen]] * weight).sum(1)
    height, width = texture.shape[:2]
    return points, texture[(at[:, 1] * height).astype(int).clip(0, height - 1),
                           (at[:, 0] * width).astype(int).clip(0, width - 1)]


def draw(points, colours, turn, tilt, size):
    """The model's own colours from one side, filling the frame: picture, covered, depth."""
    a, e = np.radians(turn), np.radians(tilt)
    x = points[:, 0] * np.cos(a) - points[:, 2] * np.sin(a)
    back = points[:, 0] * np.sin(a) + points[:, 2] * np.cos(a)
    y = points[:, 1] * np.cos(e) - back * np.sin(e)
    depth = points[:, 1] * np.sin(e) + back * np.cos(e)
    near = 1 / (1 - .3 * depth)  # a mild camera; the model is about one unit across
    x, y = x * near, y * near
    zoom = size * .94 / max(np.ptp(x), np.ptp(y))
    row = (size / 2 - (y - (y.max() + y.min()) / 2) * zoom).astype(int).clip(0, size - 1)
    column = (size / 2 + (x - (x.max() + x.min()) / 2) * zoom).astype(int).clip(0, size - 1)
    order = np.argsort(depth)
    row, column = row[order], column[order]
    picture, covered, front = np.zeros((size, size, 3)), np.zeros((size, size), bool), np.full((size, size), -9.)
    picture[row, column], covered[row, column], front[row, column] = colours[order], True, depth[order]
    return picture, covered, front


def frame(picture, mask, size):
    """The thing in the picture, filling the frame the same way."""
    rows, columns = np.nonzero(mask)
    top, bottom, left, right = rows.min(), rows.max() + 1, columns.min(), columns.max() + 1
    zoom = size * .94 / max(bottom - top, right - left)
    row, column = np.mgrid[0:size, 0:size]
    row = ((row - size / 2) / zoom + (top + bottom) / 2).round().astype(int)
    column = ((column - size / 2) / zoom + (left + right) / 2).round().astype(int)
    inside = (row >= 0) & (row < picture.shape[0]) & (column >= 0) & (column < picture.shape[1])
    row, column = row.clip(0, picture.shape[0] - 1), column.clip(0, picture.shape[1] - 1)
    return picture[row, column], mask[row, column] & inside


def find_view(points, colours, picture, mask, size=96):
    """The side the picture shows: (turn, tilt, outline overlap, colour likeness), best found."""
    points, colours = points[:60_000], colours[:60_000]
    wanted, thing = frame(picture, mask, size)
    wanted = to_oklab(wanted)

    def outline(turn, tilt):
        covered = ndimage.binary_closing(draw(points, colours, turn, tilt, size)[1])
        return (covered & thing).sum() / (covered | thing).sum()

    def likeness(turn, tilt):
        seen, covered, _ = draw(points, colours, turn, tilt, size)
        both = covered & thing
        if not both.any():
            return 0.
        a, b = to_oklab(seen[both]), wanted[both]
        a, b = a - a.mean(0), b - b.mean(0)
        return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum() + 1e-9))

    def judge(views):
        # An outline is the same from the front and the back, so colour decides between them.
        scored = [(turn, tilt, outline(turn, tilt), likeness(turn, tilt)) for turn, tilt in views]
        return max(scored, key=lambda view: view[2] + .35 * view[3])

    rough = sorted(((turn, tilt) for tilt in (-30, -15, 0, 15, 30) for turn in range(0, 360, 15)),
                   key=lambda view: -outline(*view))[:16]
    turn, tilt = judge(rough)[:2]
    return judge([(turn + a, tilt + b) for a in (-8, -4, 0, 4, 8) for b in (-8, -4, 0, 4, 8)])


def colour_shift(seen, wanted, most=12):
    """Families of alike colours on the model and how far the picture moves each one."""
    rng = np.random.default_rng(0)
    family = seen[rng.integers(len(seen))][None]
    while len(family) < most:
        away = ((seen[:, None] - family[None]) ** 2).sum(-1).min(1)
        if away.max() < .03 ** 2:
            break
        family = np.vstack([family, seen[np.argmax(away * (away <= np.quantile(away, .999)))]])
    for _ in range(12):
        member = ((seen[:, None] - family[None]) ** 2).sum(-1).argmin(1)
        family = np.stack([seen[member == i].mean(0) if (member == i).any() else family[i]
                           for i in range(len(family))])
    target, trust = family.copy(), np.zeros(len(family))
    for i in range(len(family)):
        there = wanted[member == i]
        if not len(there):
            continue
        # Settle on the main colour there, never a grey mix with a neighbour that is a pixel off.
        middle = np.median(there, 0)
        for _ in range(8):
            near = np.exp(-((there - middle) ** 2).sum(1) / (2 * .08 ** 2)) + 1e-9
            middle = (there * near[:, None]).sum(0) / near.sum()
        target[i], trust[i] = middle, len(there) * near.mean() ** 2
    shift = target - family
    # A family seen on few pixels borrows from alike families, and keeps its colour where there are none.
    few = .012 * len(seen)
    alike = np.exp(-((family[:, None] - family[None]) ** 2).sum(-1) / (2 * .10 ** 2)) * trust
    borrowed = alike @ shift / (alike.sum(1)[:, None] + few)
    own = (trust / (trust + few))[:, None]
    shift = own * shift + (1 - own) * borrowed
    # Dark lines stay dark even where they sit a pixel away from the picture's.
    room = np.minimum(.3, .5 * family[:, 0].clip(0))
    return family, shift * np.minimum(1, room / np.maximum(np.abs(shift[:, 0]), 1e-9))[:, None]


def match_picture(vertices, faces, uvs, texture, picture, mask):
    """The texture with the picture's colours, or None when the two cannot be lined up."""
    points, colours = surface_points(vertices, faces, uvs, texture)
    if mask.sum() < 1000:
        return None
    turn, tilt, overlap, likeness = find_view(points, colours, picture, mask)
    logging.info("Holodeck colours: turned %d, tilted %d, outline %.2f, colour %.2f", turn, tilt, overlap, likeness)
    if overlap < .7 or likeness < .15:
        return None
    wanted, thing = frame(picture, mask, VIEW)
    seen, covered, front = draw(points, colours, turn, tilt, VIEW)
    # Points that show through a gap in the nearer surface do not count.
    covered &= front > ndimage.maximum_filter(front, 5) - .04 * np.ptp(front[covered])
    both = ndimage.binary_erosion(covered & thing, iterations=3)
    if both.sum() < 300:
        return None
    family, shift = colour_shift(to_oklab(seen[both]), to_oklab(wanted[both]))
    flat, out = texture.reshape(-1, 3), []
    for start in range(0, len(flat), 200_000):
        lab = to_oklab(flat[start:start + 200_000])
        away = ((lab[:, None] - family[None]) ** 2).sum(-1)
        share = np.exp(-(away - away.min(1, keepdims=True)) / (2 * .035 ** 2))
        out.append(to_rgb(lab + share / share.sum(1, keepdims=True) @ shift))
    return np.concatenate(out).reshape(texture.shape)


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


class HolodeckPictureColours(IO.ComfyNode):
    @classmethod
    def define_schema(cls):
        return IO.Schema(
            node_id="HolodeckPictureColours", display_name="Holodeck Picture Colours", category="3d/texturing",
            description="Moves a baked colour texture to the colours of the picture the model was made from.",
            inputs=[IO.Mesh.Input("mesh"), IO.Image.Input("base_color"), IO.Image.Input("image"),
                    IO.Mask.Input("mask")],
            outputs=[IO.Image.Output(display_name="base_color")])

    @classmethod
    def execute(cls, mesh, base_color, image, mask):
        try:
            matched = match_picture(
                mesh.vertices.squeeze(0).double().cpu().numpy(), mesh.faces.squeeze(0).long().cpu().numpy(),
                mesh.uvs.squeeze(0).double().cpu().numpy(), base_color[0, ..., :3].double().cpu().numpy(),
                image[0, ..., :3].double().cpu().numpy(), mask.reshape(mask.shape[-2:]).cpu().numpy() > .5)
        except Exception:  # a darker model is better than none
            logging.exception("Holodeck colours: matching failed")
            matched = None
        if matched is None:
            logging.warning("Holodeck colours: kept the model's own colours")
            return IO.NodeOutput(base_color)
        return IO.NodeOutput(torch.from_numpy(matched).float().unsqueeze(0))


class HolodeckMesh(ComfyExtension):
    async def get_node_list(self):
        return [HolodeckOuterShell, HolodeckPictureColours]


async def comfy_entrypoint():
    return HolodeckMesh()
