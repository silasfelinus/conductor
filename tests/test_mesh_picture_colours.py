"""The colour step of ops/home-server/comfy_nodes/holodeck_outer_shell.py, without ComfyUI."""
import importlib.util
import sys
from pathlib import Path
from types import ModuleType, SimpleNamespace

import pytest

np = pytest.importorskip("numpy")
pytest.importorskip("scipy")

SOURCE = Path(__file__).resolve().parents[1] / "ops" / "home-server" / "comfy_nodes" / "holodeck_outer_shell.py"
PURPLE, TEAL, GOLD, INK = (.55, .25, .6), (.3, .72, .72), (.9, .72, .3), (.03, .02, .02)
DARK_PURPLE, DARK_TEAL, DARK_GOLD = (.3, .11, .36), (.14, .37, .45), (.6, .32, .14)


@pytest.fixture
def node(monkeypatch):
    """The node file with ComfyUI's own modules stood in for; torch only passes arrays along."""
    class Tensor(np.ndarray):
        double = float = long = cpu = lambda self: self
        numpy = lambda self: np.asarray(self)
        unsqueeze = lambda self, axis: np.expand_dims(self, axis)

    fakes = {name: ModuleType(name) for name in (
        "torch", "comfy", "comfy.model_management", "comfy_api", "comfy_api.latest",
        "comfy_extras", "comfy_extras.mesh3d", "comfy_extras.mesh3d.postprocess")}
    fakes["torch"].from_numpy = lambda array: array.view(Tensor)
    fakes["comfy"].model_management = fakes["comfy.model_management"]
    fakes["comfy_api.latest"].IO = SimpleNamespace(ComfyNode=object, NodeOutput=lambda *values: values)
    fakes["comfy_api.latest"].ComfyExtension = object
    fakes["comfy_extras.mesh3d.postprocess"].remesh = None
    for name, module in fakes.items():
        monkeypatch.setitem(sys.modules, name, module)
    spec = importlib.util.spec_from_file_location("holodeck_nodes_under_test", SOURCE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.tensor = lambda array: np.asarray(array)[None].view(Tensor)
    return module


def figure(colours):
    """A wide body, a band, a tower to one side and an inked nose, each with its own patch of texture."""
    boxes = [((-.5, -.3, -.3), (.5, .0, .3)), ((-.4, .0, -.25), (.3, .15, .25)),
             ((-.4, .15, -.2), (-.05, .5, .2)), ((.1, -.2, .3), (.3, -.05, .42))]
    vertices, faces, uvs = [], [], []
    for part, (low, high) in enumerate(boxes):
        corner = np.array([[x, y, z] for x in (0, 1) for y in (0, 1) for z in (0, 1)])
        start = len(vertices)
        vertices += list(np.array(low) + corner * (np.array(high) - low))
        uvs += [((part + .5) / len(boxes), .5)] * 8
        for a, b, c, d in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)):
            faces += [(start + a, start + b, start + c), (start + a, start + c, start + d)]
    return (np.array(vertices), np.array(faces), np.array(uvs),
            np.repeat(np.array([colours], float), 16, 0).repeat(4, 1))


def picture_of(node, colours, turn=32, tilt=6):
    points, seen = node.surface_points(*figure(colours), count=300_000)
    drawn, covered, _ = node.draw(points, seen, turn, tilt, 320)
    return drawn, node.ndimage.binary_closing(covered)


def patches(texture):
    return texture[8, [2, 6, 10, 14]]


def test_each_colour_moves_to_the_picture_and_ink_stays_dark(node):
    picture, mask = picture_of(node, (PURPLE, TEAL, GOLD, INK))
    got = patches(node.match_picture(*figure((DARK_PURPLE, DARK_TEAL, DARK_GOLD, INK)), picture, mask))
    for colour, wanted in zip(got[:3], (PURPLE, TEAL, GOLD)):
        assert np.abs(colour - wanted).max() < .06
    assert got[3].max() < .12


def test_a_colour_hidden_in_the_picture_keeps_its_hue(node):
    """The gold is only on the far side: it must not turn into the purple that was seen."""
    vertices, faces, uvs, texture = figure((DARK_PURPLE, DARK_TEAL, DARK_PURPLE, DARK_GOLD))
    picture, mask = picture_of(node, (PURPLE, TEAL, PURPLE, GOLD), turn=212)
    red, green, blue = patches(node.match_picture(vertices, faces, uvs, texture, picture, mask))[3]
    assert red > green > blue


def test_a_picture_of_something_else_changes_nothing(node):
    _, _, _, texture = model = figure((DARK_PURPLE, DARK_TEAL, DARK_GOLD, INK))
    rows, columns = np.mgrid[0:320, 0:320]
    cross = (abs(rows - 160) < 12) | (abs(columns - 160) < 12)
    other = np.full((320, 320, 3), .5)
    assert node.match_picture(*model, other, cross) is None
    assert node.match_picture(*model, other, np.zeros((320, 320), bool)) is None
    vertices, faces, uvs, _ = map(node.tensor, model)
    for mask in (cross, np.full((320, 320), np.nan)[:0]):  # unlike, then broken
        kept, = node.HolodeckPictureColours.execute(
            SimpleNamespace(vertices=vertices, faces=faces, uvs=uvs), node.tensor(texture),
            node.tensor(other), node.tensor(mask))
        assert np.array_equal(kept[0], texture)
