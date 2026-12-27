"""Verify bilingual Lua contracts, optionally against the game checkout, and build the skill API."""

import argparse
import json
import re
from pathlib import Path

from library import DATA, DOCS, read_json

OUTPUT = DATA / "lua-api.json"
PAGES = ("Lifecycle", "Context", "Objects", "Commands", "Helpers")
ROW = re.compile(r"^\| `([^`]+)` \| `([^`]+)` \| (.+) \|$", re.MULTILINE)
LUA = re.compile(r"^```lua\n(.*?)^```$", re.MULTILINE | re.DOTALL)


def check(ok, message):
    if not ok:
        raise ValueError(message)


def compare(label, source, docs):
    source, docs = set(source), set(docs)
    check(source == docs, f"{label}: missing {sorted(source-docs)}, unexpected {sorted(docs-source)}")


def read(path):
    return path.read_text(encoding="utf-8-sig")


def symbols(pattern, text):
    return set(re.findall(pattern, text))


def enum(text, name):
    body = re.search(r"\benum " + name + r"\s*\{([^{}]+)\}", text).group(1)
    return {x.strip() for x in body.split(",") if x.strip()}


def section(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0]


def collect():
    index = {key: {} for key in ("callbacks", "context", "fieldTypes", "members", "actions", "draw", "helpers")}
    for page in (*PAGES, "Examples"):
        english, chinese = (read(folder / "Scripting" / f"{page}.md") for folder in DOCS.values())
        blocks = LUA.findall(english)
        check(blocks == LUA.findall(chinese), f"{page}: English and Chinese Lua examples differ")
        if page == "Examples":
            check(len(blocks) == 3, "Expected three standalone Scene examples")
        if page not in PAGES:
            continue
        rows = ROW.findall(english)
        check([(a, b) for a, b, _ in rows] == [(a, b) for a, b, _ in ROW.findall(chinese)],
              f"{page}: bilingual API signatures or types differ")
        for signature, contract, description in rows:
            symbol = signature.split("(")[0]
            key = {
                "Lifecycle": "callbacks",
                "Context": "context" if symbol.startswith("ctx.") else "fieldTypes",
                "Objects": "members",
                "Commands": "actions" if symbol.startswith("ctx.actions:") else "draw",
                "Helpers": "helpers",
            }[page]
            check(symbol not in index[key], f"{page}: duplicate {symbol}")
            # The portable skill has no local Markdown pages.
            description = re.sub(r" See \[[^\]]+\]\([^)]+\.md\)\.$", "", description)
            index[key][symbol] = {"signature": signature, "type": contract, "description": description.replace("`", "")}
    for locale, folder in DOCS.items():
        intro = read(folder / ("Scripting/Workshop.md" if locale == "en-US" else "Scripting.md"))
        callbacks = read(folder / "Scripting/Lifecycle.md")
        missing = [name for name in index["callbacks"] if name not in callbacks]
        check(not missing, f"{locale}: Missing callback names from Lifecycle.md: {missing}")
        check(len(LUA.findall(intro)) >= 3, f"{locale}: expected at least three introductory scripts")
    return index


def verify_source(index, game):
    # Keep registration checks narrow. Do not treat every animatable channel as a scripting API.
    source = game / "Assets/Scripts"
    runtime = source / "Scripting"
    contract = read(runtime / "ScriptContract.cs")
    objects = read(runtime / "ScriptObjects.cs")
    commands = read(runtime / "ScriptCommands.cs")
    sandbox = read(runtime / "ScriptSandbox.cs")
    registry = read(source / "Core/Animation/AnimationPropertyRegistry.cs")
    compare("callbacks", enum(contract, "Hook"), index["callbacks"])
    compare("field types", enum(read(source / "Core/Data/ScriptAsset.cs"), "ScriptFieldType"), index["fieldTypes"])

    for key, prefix, body in (
        ("actions", "ctx.actions:", section(commands, "DynValue Action(", "Color Tint(")),
        ("draw", "ctx.draw:", commands.split("DynValue Draw(", 1)[1]),
    ):
        compare(key, {prefix + n for n in symbols(r'case "(\w+)"', body)}, index[key])

    names = symbols(r'globals.Set\("(\w+)"', sandbox) - {"math", "string", "Quaternion"}
    for variable, label in (("math", "math"), ("strings", "string"), ("rotation", "Quaternion"), ("vector", "Vector3")):
        names.update(label + "." + n for n in symbols(variable + r'\.Set\("(\w+)"', sandbox))
    names.update("math." + n for n in symbols(r'\bOp\("(\w+)"', sandbox))
    names.update("v." + n for n in symbols(r'"(\w+)"\s*=>', section(sandbox, 'vectorMeta.Set("__index"', 'vectorMeta.Set("__add"')))
    compare("helpers", names, index["helpers"])

    handles = section(objects, "var handle = Proxy(", "identities.Add(").split("}, (key, v)")[0]
    component_names = symbols(r'"(\w+)"(?: when [^\n]+)? => Component\(key\)', handles)
    direct = symbols(r'"(\w+)"', handles) - component_names
    channels = symbols(r'Add<\w+>\("(\w+\.\w+)"', registry)
    fields = {p for p in channels if p.split(".")[0] in component_names}
    fields.update(symbols(r'"((?:transform|camera|line)\.\w+)"', objects))
    compare("object members", {"obj." + name for name in fields | direct}, index["members"])

    context = section(objects, "DynValue Context(", "DynValue Event(")
    # The level, scene and player sub-tables have their own keys.
    nested = set()
    for group, following in (("level", "scene"), ("scene", "player"), ("player", "actions")):
        part = section(context, f'"{group}" =>', f'"{following}" =>')
        nested.update(f"ctx.{group}{':' if n == 'find' else '.'}{n}" for n in symbols(r'"(\w+)"\s*=>', part))
        context = context.replace(part, "")
    direct = symbols(r'"(\w+)"(?: when hook == Hook.OnRender)?\s*=>', context) - {"level", "scene", "player"}
    compare("context", nested | {"ctx." + n for n in direct}, index["context"])

    event = section(objects, "DynValue Event(", "DynValue Frame()")
    event_fields = {"time", "sequence", "attempt"}
    for name, entry in index["callbacks"].items():
        if name not in {"Update", "OnRender"}:
            event_fields.update(symbols(r'(\w+):', entry["type"]))
    compare("event fields", symbols(r'"(\w+)"', event), event_fields)
    compare("render frame", symbols(r'"(\w+)"', objects.split("DynValue Frame()")[1]),
            symbols(r'(\w+):', index["callbacks"]["OnRender"]["type"]))
    limits = {name: int(value) for name, value in re.findall(r'\b(Max\w+|CallbackBudget|StepBudget) = (\d+)', contract)}
    version = re.search(r"^  bundleVersion:\s*(\S+)", read(game / "ProjectSettings/ProjectSettings.asset"), re.M)
    schema = re.search(r"\bCurrentVersion\s*=\s*(\d+)", read(source / "Core/Data/DLFCLevel.cs"))
    check(version and schema, "Cannot find app or level format version")
    version, schema = version.group(1).strip("'\""), int(schema.group(1))
    return version, schema, limits


def check_release(version, schema, limits):
    expected = [limits[name] for name in (
        "MaxSource", "MaxTotal", "MaxBindings", "CallbackBudget", "StepBudget", "MaxActions", "MaxEvents", "MaxDraw"
    )]
    for locale, folder in DOCS.items():
        docs = folder / "Scripting"
        intro = read(docs / "README.md")
        check(f"Alpha {version} /" in intro and f" {schema} / MoonSharp" in intro,
              f"{locale}: review scripting docs for {version}, schema {schema}")
        rows = re.findall(r"^\| [^|]+ \| ([\d,]+)[^|]* \| ", read(docs / "Limits.md"), re.M)
        # Rows for per-script properties, host calls, object writes, and logs use local literals.
        actual = [int(value.replace(",", "")) for value in rows]
        check(len(rows) == 13 and [actual[i] for i in (0, 1, 2, 4, 5, 8, 9, 10)] == expected,
              f"{locale}: review Limits.md against ScriptCatalog")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Regenerate lua-api.json after checking both languages")
    parser.add_argument("--game", type=Path, help="Also compare the documented API to this Unity checkout")
    args = parser.parse_args()
    if args.write and not args.game:
        parser.error("--write requires --game to verify the updated contract")
    index = collect()
    if args.game:
        version, schema, limits = verify_source(index, args.game)
    else:
        snapshot = read_json(OUTPUT)
        version, schema, limits = snapshot["version"], snapshot["levelSchema"], snapshot["limits"]
    check_release(version, schema, limits)
    output = {
        "version": version,
        "levelSchema": schema,
        "runtime": "MoonSharp 2.0, locally approved Playtest only",
        "notation": "R = read only, RW = writable where allowed, ? = optional argument or nullable value. obj = object handle.",
        "callbackContract": {
            "typeColumn": "Fields of e or frame, or the type of dt. Every e adds time:number, sequence:int, attempt:int.",
            "readOnly": ["OnPauseChanged", "OnFinish", "OnRender", "OnUnload"],
            "actionsReturnFalse": ["OnLoad", "OnRestart", "OnRespawn"],
            "actionsCanQueueBeforeAdvancing": ["OnGameStart", "OnContinue"],
            "otherActions": "Require ctx.player.canAct. Read-only callbacks reject writes and actions with an error.",
            "drawing": "Only OnRender. Coordinates normalized from the top left of the composite.",
            "retry": "Keep locals and runtime properties. Retain history only where time <= e.resumeTime and sequence <= e.cutSequence. No callback replay. Restart starts fresh.",
        },
        "limits": limits,
        **index,
    }
    generated = json.dumps(output, indent=2, ensure_ascii=False) + "\n"
    if args.write:
        OUTPUT.write_bytes(generated.encode("utf-8"))
    check(OUTPUT.is_file() and read(OUTPUT) == generated, "lua-api.json is stale. Run scripts/check_lua.py --game PATH --write after verifying changes.")
    print("Lua API checked in both languages:", ", ".join(f"{len(entries)} {key}" for key, entries in index.items()))


if __name__ == "__main__":
    main()
