"""Read just the public reference snapshots exported by a local DLFC Unity checkout."""
import argparse
import json
from pathlib import Path

from library import DATA, DOCS, GRAPH_MEDIA, ROOT


def collect(game):
    export = (game / "Tools/ReferenceExport").resolve()
    names = ("graph-catalog.json", "graph-examples.json", "graph-plots.json", "mcp-tools.json")
    inputs = {DATA / name: export / name for name in names}
    for locale in DOCS:
        name = f"locales/{locale}.json"
        inputs[DATA / name] = export / name

    catalog = json.loads(inputs[DATA / "graph-catalog.json"].read_text(encoding="utf-8-sig"))
    kinds = {n["kind"] for n in catalog["nodes"]}
    for image in (export / "Media/ShaderGraph").glob("*.png"):
        if image.stem in kinds:
            inputs[GRAPH_MEDIA / image.name] = image
    if not any(path.suffix == ".png" for path in inputs):
        raise SystemExit("Missing interpreter images. Export creator references in the Unity Editor.")

    # Validate all inputs before writing anything. Sources, levels and fixtures stay in the game.
    snapshots = {}
    for target, origin in inputs.items():
        if not origin.resolve().is_relative_to(export) or not target.resolve().is_relative_to(ROOT):
            raise SystemExit(f"Unexpected path for {origin.name}")
        if target.suffix == ".png":
            content = origin.read_bytes()
            if not content.startswith(b"\x89PNG\r\n\x1a\n"):
                raise SystemExit(f"Invalid PNG: {origin}")
        else:
            content = origin.read_text(encoding="utf-8-sig").encode("utf-8")
            obj = json.loads(content)
            if target.parent.name == "locales" and (not obj or not all(k.startswith("graph.") for k in obj)):
                raise SystemExit(f"Expected a graph-only locale export: {origin}")
        snapshots[target] = content
    return snapshots


def sync(game, check):
    snapshots = collect(game)
    changed = []
    for path, content in snapshots.items():
        if path.is_file():
            current = path.read_bytes()
            if current == content or (path.suffix == ".json" and json.loads(current) == json.loads(content)):
                continue
        changed.append(path.relative_to(ROOT).as_posix())
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
    if changed and check:
        raise SystemExit(f"Re-import stale game exports: {', '.join(changed)}")
    print(f"Verified {len(snapshots)} exported assets, {len(changed)} updated.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", type=Path, required=True, help="Path to a DLFC Unity checkout")
    parser.add_argument("--check", action="store_true", help="Compare without updating any files")
    args = parser.parse_args()
    sync(args.game, args.check)
