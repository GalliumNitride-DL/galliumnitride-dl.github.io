"""Check DLFC creator skills and MCP examples offline. Pass --pack to write ZIPs."""
from __future__ import annotations

import argparse
from io import BytesIO
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

import yaml
from jsonschema import Draft202012Validator

from library import DATA, DOCS, ROOT

SKILLS = ROOT / "skills"
DIST = ROOT / "static/downloads"
RESOURCES = {
    "dlfc-level": ("mcp-tools.json",),
    "dlfc-shader-graph": ("graph-catalog.json", "graph-examples.json", "node-notes.psv"),
    "dlfc-lua": ("lua-api.json",),
}


def check(ok, message):
    if not ok:
        raise ValueError(message)


def text(path):
    return path.read_text(encoding="utf-8-sig")


def read(name):
    return json.loads(text(DATA / name))


def check_call(call, validators, where):
    name = call["name"]
    check(name in validators, f"{where}: unknown tool {name}")
    check(set(call) == {"name", "arguments"}, f"{where}: expected tools/call params")
    validators[name].validate(call["arguments"])


def check_guide(path, validators, yes, no):
    guide = text(path) if path.name == "README.md" else text(path.with_name("Connection.md")) + "\n" + text(path)
    rows = re.findall(r"^\| `(\w+)` \| (\w+) \| (.+)$", guide, re.M)
    names = [name for name, _, _ in rows]
    check(sorted(names) == sorted(validators), f"{path}: every exported tool needs one table row")
    for name, protected, row in rows:
        schema = validators[name].schema
        guarded = {"document", "revision"} <= set(schema["required"])
        check(protected == (yes if guarded else no), f"{path}: {name} revision flag")
        options = schema["properties"].get("operation", {}).get("enum", [])
        for option in options:
            check(f"`{option}`" in (guide if name == "workspace" else row),
                  f"{path}: missing {name}.{option}")
    examples = [json.loads(block) for block in re.findall(r"```json\n(.*?)```", guide, re.S)]
    check(examples and examples[0] == {"url": "http://127.0.0.1:47119/mcp"}, f"{path}: client setup")
    for call in examples[1:]:
        check_call(call, validators, path)
    return examples


def check_examples(validators):
    en = check_guide(DOCS["en-US"] / "MCP/Tools.md", validators, "Yes", "No")
    zh = check_guide(DOCS["zh-Hans"] / "MCP/README.md", validators, "是", "否")
    check(en == zh, "MCP examples differ between locales")
    covered = {call["name"] for call in en[1:]}
    check({"editor_state", "animation", "graph_validate", "set_properties"} <= covered,
          "MCP guide lost a workflow example")
    count = 0
    for path in sorted(SKILLS.glob("dlfc-*/references/*.md")):
        for block in re.findall(r"```json\n(.*?)```", text(path), re.S):
            check_call(json.loads(block), validators, path)
            count += 1
    lua = text(SKILLS / "dlfc-lua/references/patterns.md")
    tested = text(DOCS["en-US"] / "Scripting/Examples.md")
    blocks = re.findall(r"```lua\n(.*?)```", lua, re.S)
    check(blocks and all(b in tested for b in blocks), "Keep skill Lua examples in the executable creator examples")
    api = read("lua-api.json")
    check("cutSequence" in api["callbacks"]["OnRespawn"]["type"], "Review Lua skill checkpoint instructions")
    catalog, examples = read("graph-catalog.json"), read("graph-examples.json")
    kinds = {node["kind"] for node in catalog["nodes"]}
    check(len(kinds) == catalog["total"] and set(examples) == kinds, "Graph catalog/example mismatch")
    for kind, item in examples.items():
        source = item["source"]
        args = {"create": True, "id": source["id"], "source": source}
        validators["graph_validate"].validate(args)
        check(item["program"] and any(n["kind"] == kind for n in source["nodes"]),
              f"Missing compiled graph example for {kind}")
    print(f"{len(validators)} tools, {len(en) - 1} bilingual calls, {count} skill calls, "
          f"{len(kinds)} graph sources and {len(blocks)} mirrored Lua example(s) passed")


def test_boundaries(validators):
    # Schema trials only. The editor must detect stale revisions and compile graph behavior.
    guard = {"document": "example", "revision": 12}
    cases = [
        ("animation", {"operation": "sample", "subject": "environment", "time": 1}),
        ("set_properties", {**guard, "edits": ['{"id":"x","property":"Enabled","value":false}']}),
        ("graph_validate", {"id": "x", "source": {"nodes": [], "instructions": []}}),
        ("graph_edit", {"id": "x", "create": True, "source": {"nodes": []}}),
        ("playback", {**guard, "operation": "enter", "approve": True}),
        ("asset_edit", {**guard, "operation": "edit_source", "kind": "Script"}),
    ]
    for name, args in cases:
        check(not validators[name].is_valid(args), f"Review changed tool contract for {name}: {args}")
    print(f"{len(cases)} negative schema trials rejected as expected")


def lua_pages():
    # Preserve the verified chapter content while routing site links to the portable equivalents.
    links = {"Helpers.md": "lua-api.json", "Objects.md": "lua-api.json", "Context.md": "lua-api.json",
             "Examples.md": "patterns.md"}
    for page in ("Lifecycle.md", "Commands.md", "Checkpoints.md", "Limits.md"):
        source = text(DOCS["en-US"] / "Scripting" / page)
        source = re.sub(r"\A---\n.*?\n---\n", "", source, flags=re.S)
        source = re.sub(r"^\[Lua API\]\(README\.md\).*$", "[API](lua-api.json) / [Patterns](patterns.md)",
                        source, flags=re.M)
        for original, local in links.items():
            source = source.replace(f"]({original})", f"]({local})")
        yield f"references/{page}", source


def package(name, extras):
    folder = SKILLS / name
    body = text(folder / "SKILL.md")
    match = re.match(r"\A---\n(.+?)\n---\n", body, re.S)
    check(match, f"{name}: missing YAML frontmatter")
    meta = yaml.safe_load(match[1])
    check(meta["name"] == name and 1 <= len(meta["description"]) <= 1024, f"{name}: invalid skill metadata")
    config = folder / "agents/openai.yaml"
    ui = yaml.safe_load(text(config))["interface"]
    check(ui["display_name"] and 25 <= len(ui["short_description"]) <= 64 and
          "$" + name + " " in ui["default_prompt"], f"{name}: invalid agent metadata")

    # Allowlist the packaged files to exclude client config, session captures and caches.
    paths = [folder / "SKILL.md", config, *sorted((folder / "references").glob("*.md"))]
    for path in paths:
        check(path.resolve().is_relative_to(SKILLS.resolve()), f"Unexpected external resource {path}")
    files = {path.relative_to(folder).as_posix(): text(path) for path in paths}
    if name == "dlfc-lua":
        files.update(lua_pages())
    for resource in extras:
        rel = f"references/{resource}"
        check(rel in body, f"{name}: explain when to consult {rel}")
        files[rel] = text(DATA / resource)
    for ref in re.findall(r"\x60(references/[\w.-]+)\x60", body):
        check(ref in files, f"{name}: missing release reference {ref}")
    for key, contents in files.items():
        if key.endswith(".md"):
            for link in re.findall(r"\]\(([^)#]+)", contents):
                target = (Path(key).parent / link).as_posix()
                check(target in files, f"{name}/{key}: missing packaged link {target}")

    data = BytesIO()
    with ZipFile(data, "w") as archive:
        for path, contents in sorted(files.items()):
            # Fixed time, Unix file mode and LF make repeated packs independent of source metadata.
            item = ZipInfo(f"{name}/{path}", (1980, 1, 1, 0, 0, 0))
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            archive.writestr(item, contents.encode("utf-8"), ZIP_DEFLATED, compresslevel=9)
    with ZipFile(data) as archive:
        check(archive.testzip() is None, f"{name}: archive checksum error")
        check(all(archive.read(f"{name}/{path}").decode("utf-8") == contents
                  for path, contents in files.items()), f"{name}: archive content mismatch")
    return data.getvalue()


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--pack", action="store_true", help="Write validated ZIPs to static/downloads/")
    options = args.parse_args()
    tools = read("mcp-tools.json")
    validators = {}
    for tool in tools:
        schema = tool["inputSchema"]
        Draft202012Validator.check_schema(schema)
        validators[tool["name"]] = Draft202012Validator(schema)
    check(len(tools) == len(validators), "Duplicate tool name")
    check_examples(validators)
    test_boundaries(validators)
    packages = {name: package(name, extras) for name, extras in RESOURCES.items()}
    print(f"{len(packages)} standalone packages verified in memory")
    if not options.pack:
        # Compare the contents, allowing small compression differences across Python versions.
        for name, data in packages.items():
            path = DIST / f"{name}.zip"
            reason = f"Stale {name} download. Run python scripts/check.py --pack."
            check(path.is_file(), reason)
            with ZipFile(BytesIO(data)) as fresh, ZipFile(path) as published:
                check(fresh.namelist() == published.namelist(), reason)
                check(all(fresh.read(p) == published.read(p) for p in fresh.namelist()), reason)
    else:
        DIST.mkdir(parents=True, exist_ok=True)
        for name, data in packages.items():
            output = DIST / f"{name}.zip"
            if not output.exists() or output.read_bytes() != data:
                output.write_bytes(data)
            print(f"{output.relative_to(ROOT)} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
