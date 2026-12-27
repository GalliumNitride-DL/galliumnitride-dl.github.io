"""Build the four silent First Light tutorial downloads. Run with --check to compare."""
import argparse
import io
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

OUTPUT = Path(__file__).resolve().parents[1] / "static" / "tutorial"
NAMES = ["01-floor", "02-obstacle", "03-animation", "04-first-light"]


def chapter(stage):
    objects = []
    meshes = [dict(id="cube", name="Cube", source="Primitive", shape="Cube", path="")]
    materials = []

    def add(key, name, kind, position, rotation=(0, 0, 0), scale=(1, 1, 1), **fields):
        entry = dict(id=key, name=name, enabled=True, kind=kind, localPosition=position,
                     localEulerAngles=rotation, localScale=scale, components=[dict(type=kind, **fields)])
        objects.append(entry)
        return entry

    def move(owner, target, duration, *, rotate=False, broadcast=False):
        trigger = dict(kind="Broadcast", broadcastId="Open") if broadcast else dict(kind="GameStart")
        node = dict(id=owner["id"] + "_node", type="property", duration=duration,
                    path="transform.localEulerAngles" if rotate else "transform.localPosition",
                    value=target, ease="InOutSine")
        owner["tracks"] = [dict(id=owner["id"] + "_track", trigger=trigger, end="Hold", nodes=[node])]

    add("sun", "Sun", "light", (0, 0, 0), (50, 330, 0), lightKind="Directional",
        color=[1, 244/255, 214/255, 1], intensity=1, shadows=True)
    add("floor", "Floor", "mesh", (0, -.5, 30), scale=(16, 1, 76), meshId="cube", collisionTag="Ground")
    add("line", "Line", "line", (0, .5, 0), speed=4, nextWay=(0, 90, 0), controllable=True,
        overWhenDie=True, materialId="coral" if stage >= 2 else None)
    camera = add("camera", "Follow Camera", "camera", (0, 0, 0), (35, 20, 0),
                 distance=12, followLineId="line")
    if stage >= 2:
        materials.append(dict(id="coral", name="Coral", albedo=[1, 87/255, 66/255, 1]))
        wall = add("wall", "Wall", "mesh", (0, 1, 32), scale=(3, 2, 1), meshId="cube",
                   collisionTag="Obstacle", materialId="coral")
        add("diamond", "Diamond", "diamond", (0, 1, 10))
        add("crown", "Crown", "crown", (0, 1, 20))
    if stage >= 3:
        move(wall, (4, 1, 32), 6)
        move(camera, (35, -20, 0), 12, rotate=True)
    if stage >= 4:
        meshes.append(dict(id="half", name="Half Pyramid", source="Primitive", shape="HalfPyramid", path=""))
        for key, yaw, x in [("Right", 0, 4), ("Left", 180, -4)]:
            half = add(key.lower(), key + " half", "mesh", (0, 0, 60), (0, yaw, 0),
                       (.05, .05, .05), meshId="half", collisionTag="None", materialId="coral")
            move(half, (x, 0, 60), 1, broadcast=True)
        add("open", "Open gate", "trigger", (0, 1, 50), size=(4, 2, 1),
            actions=[dict(type="broadcast", broadcastId="Open")])
        add("finish", "Finish", "trigger", (0, 1, 60), size=(4, 2, 1), actions=[dict(type="levelComplete")])
    return dict(version=16, name="First Light", environment=dict(sunSourceId="sun", skyboxId="sky"),
                assets=dict(meshes=meshes, materials=materials, skyboxes=[dict(id="sky", name="Sky")]),
                rootObjects=objects)


def encode(stage):
    stream = io.BytesIO()
    with ZipFile(stream, "w") as archive:
        for key, value in [("manifest", dict(format=1, files=[])), ("level", chapter(stage))]:
            entry = ZipInfo(key + ".json")
            entry.create_system = 0
            archive.writestr(entry, json.dumps(value, separators=(",", ":")), compress_type=ZIP_DEFLATED)
    return stream.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not args.check:
        OUTPUT.mkdir(parents=True, exist_ok=True)
    for i, name in enumerate(NAMES, 1):
        dest = OUTPUT / (name + ".dlfclevel")
        new = encode(i)
        if args.check:
            with ZipFile(dest) as saved, ZipFile(io.BytesIO(new)) as expected:
                assert saved.namelist() == expected.namelist()
                for item in saved.namelist():
                    assert saved.read(item) == expected.read(item), dest
        else:
            dest.write_bytes(new)
    print("First Light chapters verified." if args.check else "Wrote four First Light chapters.")
