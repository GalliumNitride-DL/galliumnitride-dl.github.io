"""Generate the English Lua lookup pages and sidebar from the verified API snapshot.

Run python scripts/lua_pages.py --write after checking lua-api.json with check_lua.py.
Without --write this only checks the files. Edit this generator to change per-type
notes or event field meanings. The five checked indexes remain the signature source.
"""

import argparse
import json
import re
from xml.etree import ElementTree

from library import DATA, DOCS, ROOT, read_json

API = read_json(DATA / "lua-api.json")
PAGES = DOCS["en-US"] / "Scripting"
OUTPUT = {}
SECTIONS = ["scripting"]


def slug(name):
    return "scripting-" + re.sub(r"([a-z])([A-Z])", r"\1-\2", name).lower().replace("/", "-")


def section(name, label, items):
    SECTIONS.append({"type": "category", "label": label,
                     "link": {"type": "doc", "id": slug(name)}, "items": [slug(f) for f in items]})


def page(name, title, *paragraphs):
    OUTPUT[PAGES / (name + ".md")] = "\n\n".join([f"# {title}", *filter(None, paragraphs)]) + "\n"
    return name


def table(rows, columns=("Member", "Type", "Behavior")):
    return "\n".join("| " + " | ".join(row) + " |" for row in
                     [columns, ("---",) * len(columns), *rows])


# Keep markup from the verified indexes. Skill snapshots intentionally contain only plain descriptions.
def descriptions():
    rows = {}
    for chapter in ["Lifecycle", "Objects", "Helpers", "Commands", "Context"]:
        source = (PAGES / (chapter + ".md")).read_text(encoding="utf-8")
        for signature, note in re.findall(r"^\| `([^`]+)` \| `[^`]+` \| (.+) \|$", source, re.M):
            note = re.sub(r" See \[[^\]]+\]\([^)]+\.md\)\.$", "", note)
            rows[signature] = note.removesuffix(" See the list below.")
    return rows


NOTES = descriptions()


def entries(items, section_name, columns=("Member", "Type", "Behavior")):
    return table([(f"`{API[section_name][key]['signature']}`", f"`{API[section_name][key]['type']}`",
                   NOTES[API[section_name][key]["signature"]]) for key in items], columns)


def context():
    topics = [
        ("Attachment", "Attachment and time", ("ctx.time", "ctx.attempt", "ctx.bindingId", "ctx.owner",
                                                "ctx.props", "ctx.actions", "ctx.draw", "ctx.log"),
         "Read `ctx` inside the current attachment’s callback. The owner can be absent, and drawing is available "
         "only during [OnRender](../Callbacks/OnRender.md). Use [script properties](Properties.md) "
         "to supply references, settings or broadcast channels per attachment."),
        ("Level", "Level and scene", tuple(k for k in API["context"] if k.startswith(("ctx.scene", "ctx.level"))),
         "The level describes the project and where the run started. The scene describes the current simulation. "
         "The run’s starting time stays fixed across a restore even when the current clock moves backward."),
        ("Player", "Player input", tuple(k for k in API["context"] if k.startswith("ctx.player.")),
         "The latest dispatched input can persist for several frames. Use [OnPlayerAction](../Callbacks/OnPlayerAction.md) "
         "for a single accepted input and [OnLineTurn](../Callbacks/OnLineTurn.md) for a successful change of direction."),
    ]
    seen = {k for _, _, keys, _ in topics for k in keys}
    if seen != set(API["context"]):
        raise ValueError("Review the context groupings")
    pages = [page("Context/" + name, title, text, entries(keys, "context"),
                  "Entries on `ctx` are read-only. `?` marks a result that may be `nil`. "
                  "See [Objects and Members](../Objects.md) for writes through a returned handle.")
             for name, title, keys, text in topics]
    pages.append(page("Context/Properties", "Script properties",
        "Declare each field in the Script sidebar. Lua reads the current attachment’s value through `ctx.props` "
        "using the case-sensitive key. The label can change independently. Use **Copy Accessor** to get the exact expression.",
        "Keys use ASCII letters, digits and underscores. The first character cannot be a digit. "
        "Lua keywords are reserved. Unknown keys raise an error.",
        "## Values and access",
        entries(API["fieldTypes"], "fieldTypes", ("Property type ID", "Lua type", "Behavior")),
        "`R` means read-only wiring. `RW` means writable during a permitted callback. "
        "Use `nil` checks for optional handles. The editor displays `Broadcast` as **Broadcast Output** "
        "and `BroadcastInput` as **Broadcast Input**.",
        "## Lifetime",
        "An explicit attachment override wins over the asset default. A successful callback changes the instance’s "
        "runtime value. This survives respawn. Restart builds a fresh copy using the authored values.",
        "Required references must be assigned. A nonempty reference must resolve even when optional. "
        "Channels are case-sensitive and limited to 256 UTF-16 units. Blank channels make no connection. "
        "Renaming a channel updates declared fields. Review any hard-coded names separately."))
    section("Context", "Context", pages)


FIELD = {
    "time": "Event timestamp in level seconds. Delivery can occur later.",
    "sequence": "Cursor ordering events, including events with equal timestamps.",
    "attempt": "Current attempt, starting at 1. Increments on a successful restore.",
    "playtest": "True for an editor playtest.",
    "action": "Accepted input. One of `Start`, `Continue` or `Turn`.",
    "requestId": "ID shared by the accepted input and any resulting player turns. Absent for non-player turns.",
    "origin": "Source of this event.",
    "line": "Participating [Line](../Members/Line.md). A script broadcast can omit it.",
    "buffered": "Whether the accepted turn waited in a buffer.",
    "previousRotation": "Orientation before turning, in world Euler degrees.",
    "rotation": "Orientation after turning, in world Euler degrees.",
    "nextWay": "Heading for the next turn, in local Euler degrees.",
    "position": "Line position in world units at the event.",
    "previousPosition": "World position before the teleport.",
    "fatal": "Whether the death ends the run.",
    "trigger": "The [Trigger](../Members/Trigger.md) that activated.",
    "activation": "Accepted activation mode. One of `Enter`, `Turn` or `Exit`.",
    "channel": "Exact channel name shared by the sender and the matching Broadcast Input.",
    "senderId": "Trigger object ID or sending script attachment ID.",
    "sender": "Sending Trigger handle, normally `nil` for a script.",
    "diamond": "The [Diamond](../Members/Diamond.md) just collected.",
    "count": "Resulting number of collected items of this type.",
    "crown": "The [Crown](../Members/Crown.md) whose checkpoint this event describes.",
    "pickupTime": "Level time at collection, in seconds.",
    "targetTime": "Requested level time, equal to the pickup time for automatic timing.",
    "resumeTime": "Actual usable destination in level seconds. A pending sample may have no destination yet.",
    "pending": "The fixed sample is still outstanding. A temporary fallback can be usable.",
    "usedFallback": "The editor used the pickup sample while the fixed sample was unavailable.",
    "manualLineData": "The destination uses manually configured Line data.",
    "reason": "`Retry` after death or `Jump` to a collected Crown in Playtest.",
    "previousTime": "Level time immediately before the restore.",
    "cutSequence": "Last surviving event cursor at the destination.",
    "paused": "True on entering pause, false on resuming.",
    "result": "Terminal state. Either `Completed` or `Failed`.",
    "cause": "Reason for death or failure, if applicable.",
    "aspect": "Width divided by height for the final camera image.",
    "state": "Current scene state. See [Level and scene](../Context/Level.md).",
    "dt": "Positive number of level seconds since the last advancing step, including playback speed.",
}

RECIPIENT = {
    "All": "All enabled attachments with this callback.",
    "Line": "Scene scripts and scripts on the affected Line.",
    "Trigger and Line": "Scene scripts and scripts on either participating object.",
    "Diamond and Line": "Scene scripts and scripts on the Diamond or the collecting Line.",
    "Input": "Only attachments with a matching Broadcast Input, in either scope.",
    "All visible owners and Scene scripts": "Scene scripts and attachments whose owners are active in the hierarchy.",
}


def callbacks():
    contract = API["callbackContract"]
    pages = []
    for name, item in API["callbacks"].items():
        who, description = NOTES[item["signature"]].split(". ", 1)
        event = name not in {"OnRender", "Update"}
        prefix = "e." if event else ("frame." if name == "OnRender" else "")
        types = [("time", "number"), ("sequence", "int"), ("attempt", "int")] if event else []
        if item["type"] != "—":
            types.extend(field.split(":") for field in item["type"].split(", "))
        arguments = []
        for key, kind in types:
            meaning = FIELD[key]
            if name == "OnLineTurn" and key == "origin":
                meaning = "`Player`, `Trigger` or `Script`."
            if name == "OnPlayerAction" and key == "origin":
                meaning = "Always `Player`."
            if name == "OnUnload" and key == "sequence":
                meaning = "Always zero for this cleanup event."
            if name == "OnRespawn" and key == "resumeTime":
                meaning = "Level time after restore. Use together with `e.cutSequence` to trim private history."
            arguments.append((f"`{prefix}{key}`", f"`{kind}`", meaning))
        if name in contract["readOnly"]:
            permission = "World and property writes and gameplay actions raise an error."
        elif name in contract["actionsReturnFalse"]:
            permission = "World and writable property changes are allowed. Gameplay actions return `false`."
        elif name in contract["actionsCanQueueBeforeAdvancing"]:
            permission = "World and writable property changes are allowed. Actions queue for the next advancing step."
        else:
            permission = "World and writable property changes are allowed. Actions queue while `ctx.player.canAct` is true and otherwise return `false`."
        if name == "OnRender":
            permission += " This is the only callback with access to [drawing](../Commands/Draw.md)."
        else:
            permission += " Drawing is unavailable."
        see = {
            "OnRespawn": "[Which state survives a restore?](../Checkpoints.md)",
            "OnCheckpointPick": "[Pending destinations and fallbacks](../Checkpoints.md)",
            "OnCheckpointChanged": "[Read a destination](../Checkpoints.md)",
            "OnLineTurn": "[Move an object on each successful turn](../../Scripting.md)",
            "OnPlayerAction": "[Compare a request and an actual turn](../Order.md)",
            "Update": "[Budgeting work](../Performance.md)",
            "OnBroadcast": "[Sending a broadcast](../Commands/Actions.md)",
            "OnRender": "[Draw the current Diamond count](../Examples.md)",
        }.get(name)
        pages.append(page("Callbacks/" + name, name, f"`{item['signature']}`", description,
                          "**Recipients** — " + RECIPIENT[who], "## Arguments",
                          "`ctx` is the [current attachment context](../Context.md)." +
                          (" A trailing `?` means the value can be `nil`." if "?" in item["type"] else ""),
                          table(arguments, ("Argument", "Type", "Meaning")),
                          "## Permissions", permission, see))
    section("Lifecycle", "Callbacks", [*pages, "Checkpoints"])

# The runtime exposes components selectively. These are kind IDs, not localized labels.
OBJECTS = [
    ("Empty", "Empty", "group", "Transform and activation apply to the group. Child objects have their own handles."),
    ("Mesh", "Mesh", "mesh", "Lua exposes the object and its transform. Mesh asset, material slots and collision mode are authored in the Inspector."),
    ("Sprite", "Sprite", "sprite", "Sprite asset, tint, facing and sorting settings have no Lua member."),
    ("Text", "Text", "text", "World text has no writable Lua content property. For changing on-screen counters use [drawing](../Commands/Draw.md)."),
    ("Light", "Light", "light", "All Lights support color, intensity and shadows. Check the authored light type before accessing range or spot angle."),
    ("Water", "Water", "water", "Water rendering options are configured in the Inspector. The surface exposes only the shared members."),
    ("ParticleSystem", "Particle System", "particles", "Some values affect only newly emitted particles or require the corresponding module. Use [emit](../Commands/Actions.md) to queue a burst."),
    ("ParticleForceField", "Particle Force Field", "particlefield", "The force field exposes its transform. The influence multiplier belongs to the [Particle System](ParticleSystem.md)."),
    ("Line", "Line", "line", "Position writes teleport a running Line and require `ctx.player.canAct`. The run controls facing and scale. The next turn direction uses local Euler angles."),
    ("Trigger", "Trigger", "trigger", "The trigger's volume follows its transform. Its native actions have already run by [OnTrigger](../Callbacks/OnTrigger.md)."),
    ("Crown", "Crown", "crown", "A collected Crown stays collected when used as a destination. [Checkpoint events](../Callbacks/OnCheckpointPick.md) supply timing and Line details."),
    ("CrownIcon", "Crown Icon", "crownicon", "The icon is a destination for a visual effect. Read collection status from the [Crown](Crown.md)."),
    ("Diamond", "Diamond", "diamond", "A Diamond can become available again after going back to a Crown. [OnDiamondPick](../Callbacks/OnDiamondPick.md) reports each pickup."),
    ("FollowCamera", "Follow Camera", "camera", "The camera follows a Line. Its transform rotation controls the viewing angle. Position and scale are read-only."),
    ("KeyframeCamera", "Keyframe Camera", "keyframecamera", "The camera has independent transform control. The camera component exposes field of view only."),
]


def members():
    all_members = API["members"]
    handle = [k for k in all_members if k.count(".") == 1 and k not in ("obj.collected", "obj.consumed")]
    transforms = [k for k in all_members if k.startswith("obj.transform.")]
    groups = {
        "crown": ["obj.collected"], "diamond": ["obj.collected"], "trigger": ["obj.consumed"],
        "keyframecamera": ["obj.camera.fov"],
        **{kind: [k for k in all_members if k.startswith(f"obj.{kind}.")]
           for kind in ("camera", "line", "particles", "light")},
    }
    if set(handle + transforms + sum(groups.values(), [])) != set(all_members):
        raise ValueError("Review exposed member groupings")
    pages = [page("Members/Common", "Common members",
        "An object handle identifies one object for the current run. `obj` denotes that handle. "
        "`R` means read-only. `RW` permits assignment in a [writable callback](../Lifecycle.md). "
        "A trailing `?` means the value can be `nil`.",
        "## Handle", entries(handle, "members"),
        "## Transform", entries(transforms, "members"),
        "Individual pages below reflect the Line and Follow Camera restrictions. A missing component returns `nil`. "
        "A missing field within an existing component can raise an error.",
        "## Object types",
        table([(f"[{title}]({file}.md)", f"`{kind}`") for file, title, kind, _ in OBJECTS],
              ("Inspector", "Kind ID")))]
    read_only = {
        "line": {"localRotation", "worldRotation", "localScale", "localEulerAngles"},
        "camera": {"localPosition", "worldPosition", "localScale"},
    }
    pose_notes = {
        "localPosition": "Position relative to the parent.",
        "localEulerAngles": "Orientation relative to the parent, in Euler degrees.",
        "localRotation": "Same orientation as local Euler angles, represented as a quaternion.",
        "localScale": "Scale relative to the parent.",
        "worldPosition": "Absolute position in world units.",
        "worldRotation": "Absolute orientation as a quaternion.",
    }
    for file, title, kind, note in OBJECTS:
        poses = []
        for key in transforms:
            field = key.rsplit(".", 1)[1]
            contract = all_members[key]["type"]
            if field in read_only.get(kind, set()):
                contract = contract.replace(" RW", " R")
            poses.append((f"`{key}`", f"`{contract}`", pose_notes[field]))
        pages.append(page("Members/" + file, title, f"**Kind** — `{kind}`", note,
            "`obj` is the [object handle](Common.md). `R` means read-only. `RW` permits assignment in a writable callback.",
            "## Type-specific members" if kind in groups else None,
            entries(groups[kind], "members") if kind in groups else None,
            "## Transform", table(poses), "## Handle", entries(handle, "members")))
    section("Objects", "Objects and Members", pages)


def commands():
    cols = ("Signature", "Result", "Arguments and effect")
    actions = page("Commands/Actions", "Context actions",
        "A method on `ctx.actions` accepts a request for the gameplay queue. Use a colon for method calls. "
        "Pass handles for Line and Particle System arguments. A trailing `?` marks an optional argument.",
        "## Methods", entries(API["actions"], "actions", cols),
        "## Queue behavior",
        "`true` means the request can join the queue when the callback returns successfully. "
        "An expired turn window or a dead Line can still prevent its effect. `false` leaves the queue unchanged.",
        "The queue drains once per advancing step in call order. Requests from the later batch of events "
        "wait until the next advancing step. A terminal result clears remaining requests.",
        "## Permissions",
        "`OnLoad`, `OnRestart` and `OnRespawn` return `false` for every action. `OnGameStart` and "
        "`OnContinue` can queue actions before advancement. Other writable callbacks require `ctx.player.canAct`.",
        "In a read-only callback an action raises an error. Invalid arguments or an undeclared channel "
        "raise errors when an action can be queued. A fault discards the requests from that callback. "
        "See [Callbacks](../Lifecycle.md) and [Limits](../Limits.md).")
    draw = page("Commands/Draw", "Context draw",
        "The [OnRender](../Callbacks/OnRender.md) callback supplies `ctx.draw` for the final camera image. "
        "Calls appear in drawing order. The overlay clips at the image edges and ignores pointer input.",
        "## Coordinates",
        "![Image coordinates extend from zero at the upper left to one at the lower right.](/media/lua/draw.svg)",
        "*The origin is at the top left. Width scales with image width and height scales with image height.*",
        "Coordinates, rectangle width and rectangle height each range from 0 to 1. "
        "For a square on a wide image, divide the normalized height by `frame.aspect` to obtain the normalized width.",
        "## Methods", entries(API["draw"], "draw", cols),
        "A trailing `?` marks an optional argument. A color is a [Color](../Values/Color.md) or a hexadecimal "
        "`#RRGGBB` or `#RRGGBBAA` string. Omitting it or passing `nil` selects white.",
        f"Drawing returns `true` on success. The shared budget is {API['limits']['MaxDraw']} commands per frame "
        "across all attachments. A cached overlay can remain visible without another call to Lua.")
    section("Commands", "Actions and Draw", [actions, draw])


def helpers():
    topics = [
        ("Basic", "Basic helpers", "",
         "Lua supports local functions, tables, control flow and arithmetic. "
         "The environment omits `pairs`, `print`, `require` and `table.insert`. Use `ctx.log` for diagnostics."),
        ("String", "String", "string.",
         "String helpers count UTF-16 code units. A character outside the basic multilingual plane consumes two units."),
        ("Math", "Math", "math.",
         "Angles use radians unless a function explicitly converts between degrees and radians. "
         "Each attachment has its own random sequence. Drawing and simulation share that sequence."),
        ("Vector3", "Vector3", ("Vector3", "v."),
         "A Vector3 contains `x`, `y` and `z`. Operations produce new values. "
         "A property read returns a copy. Assign the entire vector to commit a change."),
        ("Quaternion", "Quaternion", "Quaternion.",
         "A rotation contains `x`, `y`, `z` and `w`. Euler input uses degrees. "
         "Store the whole result when assigning a transform rotation."),
        ("Color", "Color", "Color",
         "Color components are `r`, `g`, `b` and `a`. Authored script property colors start opaque. "
         "Individual destinations can clamp channels even when the source is HDR."),
    ]
    pages, seen = [], set()
    for name, title, prefix, description in topics:
        names = [key for key in API["helpers"] if
                 (key.startswith(prefix) if prefix else "." not in key and key not in ("Vector3", "Color"))]
        if not names or seen.intersection(names):
            raise ValueError(f"Review helper group {title}")
        seen.update(names)
        pages.append(page("Values/" + name, title, description,
            entries(names, "helpers", ("Expression", "Result", "Behavior")),
            "`?` indicates an optional argument or nullable result." if any("?" in
                API["helpers"][k]["type"] + API["helpers"][k]["signature"] for k in names) else "",
            "Arguments for vector, color, rotation and interpolation helpers must be finite. "
            "Components must lie within ±1,000,000." if name in ("Vector3", "Color", "Quaternion", "Math") else ""))
    if seen != set(API["helpers"]):
        raise ValueError("Review helper groupings")
    section("Helpers", "Lua Helpers", pages)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Refresh the generated lookup pages")
    args = parser.parse_args()
    section("Mechanics", "Scripting Mechanics", [
        "Basics", "Order", "Access", "Performance", "Attachments", "Examples", "Workshop", "Limits"])
    context()
    callbacks()
    members()
    commands()
    helpers()
    for file in (ROOT / "static/media/lua").glob("*.svg"):
        ElementTree.parse(file)
    managed = {p.parent for p in OUTPUT}
    stale = {f for subdir in managed for f in subdir.glob("*.md")} - OUTPUT.keys()
    if stale:
        raise SystemExit(f"Review obsolete generated Lua pages {stale}")
    OUTPUT[DATA / "scripting-sidebar.json"] = json.dumps(SECTIONS, indent=2) + "\n"
    for file, content in OUTPUT.items():
        content = "\n".join(line.rstrip() for line in content.splitlines()) + "\n"
        if args.write:
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(content.encode("utf-8"))
        if not file.is_file() or file.read_text(encoding="utf-8") != content:
            raise SystemExit(f"Stale {file.name}. Run python scripts/lua_pages.py --write")
    print(f"{len(OUTPUT) - 1} Lua reference pages and generated sidebar verified.")


if __name__ == "__main__":
    main()
