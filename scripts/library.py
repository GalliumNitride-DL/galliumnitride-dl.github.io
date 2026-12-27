"""Layout shared by the generator, skill packer and reference checks."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
GRAPH_MEDIA = ROOT / "static/media/shader-graph"
DOCS = {
    "en-US": ROOT / "docs",
    "zh-Hans": ROOT / "i18n/zh-Hans/docusaurus-plugin-content-docs/current",
}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))
