"""Validate DLFC's creator reference and standalone downloads, optionally against Unity exports."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
from xml.etree import ElementTree
from zipfile import ZipFile

from import_reference import sync
from library import DATA, DOCS, GRAPH_MEDIA, ROOT, read_json


def blocks(page, language):
    source = page.read_text(encoding="utf-8-sig")
    return re.findall(r"^\x60{3}" + language + r"\n(.*?)^\x60{3}$", source, re.S | re.M)


def check_examples(game):
    fixture = game / "Tools/ReferenceExport/fixtures"
    setups = read_json(fixture / "script-setup.json")
    scenes = read_json(fixture / "script-scenes.json")
    requests = read_json(fixture / "mcp-requests.json")
    for lang, folder in DOCS.items():
        setup = "Scripting/Workshop.md" if lang == "en-US" else "Scripting.md"
        if blocks(folder / setup, "lua") != setups[lang]:
            raise SystemExit(f"{lang} {setup} examples differ from the Unity script setup tests")
        if blocks(folder / "Scripting/Examples.md", "lua") != scenes:
            raise SystemExit(f"{lang} Scene examples differ from the Unity runtime tests")
        mcp = ["Connection", "Tools"] if lang == "en-US" else ["README"]
        if [json.loads(s) for name in mcp for s in blocks(folder / f"MCP/{name}.md", "json")] != requests:
            raise SystemExit(f"{lang} MCP examples differ from the Unity schema and compiler tests")
    print("Bilingual Lua and MCP examples match Unity fixtures.", flush=True)


def check_samples(game):
    samples = ROOT / "static/samples"
    with ZipFile(samples / "Script Lab.dlfclevel") as archive:
        level = json.loads(archive.read("level.json"))
    embedded = {item["name"]: item["source"] for item in level["assets"]["scripts"]}
    sources = {p.stem: p.read_text(encoding="utf-8-sig") for p in (samples / "ScriptLab").glob("*.lua")}
    if not sources or sources != embedded:
        raise SystemExit("Script Lab downloads differ from the scripts in the bundle")
    if game:
        for bundle in samples.glob("*.dlfclevel"):
            if bundle.read_bytes() != (game / "Samples" / bundle.name).read_bytes():
                raise SystemExit(f"Review the published copy of {bundle.name} against Samples in the game")
    print(f"{len(embedded)} Script Lab examples match the sample bundle.", flush=True)


def check_pages():
    en, zh = [{p.relative_to(folder).as_posix() for p in folder.rglob("*.md")} for folder in DOCS.values()]
    if en != zh:
        raise SystemExit(f"Unpaired translations: {sorted(en ^ zh)}")
    remap = read_json(DATA / "graph-examples.json")["remap"]["program"]
    for lang, folder in DOCS.items():
        listings = blocks(folder / "ShaderGraph/Performance.md", "text")
        if not listings or listings[0].strip() not in remap:
            raise SystemExit(f"{lang} Remap walkthrough differs from compiler output")
    for path in GRAPH_MEDIA.glob("*.svg"):
        ElementTree.parse(path)
    print(f"Matched {len(en)} Markdown pages per language.", flush=True)


def run(name, *args):
    subprocess.run([sys.executable, "-X", "utf8", str(Path(__file__).with_name(name)), *args],
                   cwd=ROOT, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pack", action="store_true", help="Write verified ZIPs to static/downloads")
    parser.add_argument("--game", type=Path, help="Also compare with a DLFC Unity checkout")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Checks require Python assertions. Disable optimized mode.")
    check_pages()
    check_samples(args.game)
    run("first_level.py", "--check")
    run("lua_pages.py")
    run("graph_docs.py", "--check")
    if args.game:
        game = args.game.resolve()
        sync(game, check=True)
        check_examples(game)
        run("check_lua.py", "--game", game)
    else:
        run("check_lua.py")
    run("skills.py", *(["--pack"] if args.pack else []))


if __name__ == "__main__":
    main()
