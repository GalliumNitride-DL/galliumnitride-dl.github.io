"""Render the bilingual Shader Graph reference from verified Unity snapshots and author notes."""
import argparse
import csv
import re

from library import DATA, DOCS, GRAPH_MEDIA, read_json


catalog = read_json(DATA / "graph-catalog.json")
examples = read_json(DATA / "graph-examples.json")
plots = read_json(DATA / "graph-plots.json")
nodes = {d["kind"]: d for d in catalog["nodes"]}
with (DATA / "node-notes.psv").open(encoding="utf-8") as stream:
    rows = list(csv.DictReader(stream, delimiter="|"))
notes = {row["kind"]: row for row in rows}
assert set(examples) == set(nodes) == set(notes), set(examples) ^ set(nodes) or set(notes) ^ set(nodes)
assert len(nodes) == catalog["total"] == len(rows)
assert all(len(r) == 7 and all(r.values()) for r in rows)
groups = {}
for key, definition in nodes.items():
    groups.setdefault(definition["category"], []).append(key)


def number(v):
    return format(v, ".8g")


def val(value):
    if value["type"] == "Texture2D":
        return value["textureId"] or "∅"
    values = value["values"]
    return number(values[0]) if len(values) == 1 else "(" + ", ".join(map(number, values)) + ")"


def plot_svg(key, data):
    """Plot actual compiler fixture output, with the input in the horizontal direction."""
    xs, ys = (data["left"], data["right"]), data["values"]
    left, right = xs
    bottom, top = min(0, min(ys)), max(1, max(ys))
    def x(v):
        return 51 + (v-left)*302/(right-left)
    def y(v):
        return 15 + (top-v)*113/(top-bottom)
    labels = []
    ticks = []
    for v in sorted({left, right, *([0] if left < 0 < right else [])}):
        ticks.append(f"M{x(v):g},11 V133")
        labels.append(f'<text x="{x(v):g}" y="151" text-anchor="middle">{v:g}</text>')
    for v in sorted({bottom, top, 0}):
        ticks.append(f"M47,{y(v):g} H358")
        labels.append(f'<text x="40" y="{y(v)+4:g}" text-anchor="end">{v:g}</text>')
    points = []
    for i, v in enumerate(ys):
        jump = i and abs(v-ys[i-1]) > .75 and key in {"step","sign","floor","ceiling","round","truncate","fraction"}
        px = x(left+(right-left)*i/(len(ys)-1))
        points.append(f'{"M" if not i or jump else "L"}{px:.1f},{y(v):.1f}')
        if jump or i==0 or i==len(ys)-1:
            labels.append(f'<circle cx="{px:.1f}" cy="{y(v):.1f}" r="2.5" fill="#77e6f8"/>')
    return [
        '<svg xmlns="http://www.w3.org/2000/svg" width="380" height="164" viewBox="0 0 380 164">',
        f'<title>{key} (x = U)</title>',
        '<rect width="380" height="164" rx="5" fill="#111c27"/>',
        f'<path stroke="#536d82" stroke-dasharray="3 4" d="{" ".join(ticks)}"/>',
        f'<path stroke="#6adef0" stroke-width="2.2" stroke-linejoin="round" fill="none" d="{" ".join(points)}"/>',
        '<g fill="#cee0ef" font-size="12" font-family="monospace">', *labels, '</g>', '</svg>'
    ]


def render(locale):
    zh = locale == "zh-Hans"
    loc = read_json(DATA / "locales" / (locale + ".json"))
    folder = DOCS[locale] / "ShaderGraph"
    def t(en, cn):
        return cn if zh else en

    def lang(key):
        return loc["graph." + key]

    def category(cat):
        return lang("category." + cat)

    def name(key):
        return lang("node." + key)

    def path(key, prefix=""):
        return f"{prefix}{nodes[key]['category']}.md#{key}"

    def link(key):
        return f"[{name(key)}]({path(key)})"

    def port_name(key, p):
        # These two node pairs share identical labels. The UI has English fallbacks.
        alias = {"sampleInput": "sampleTexture", "inputSize": "textureSize"}.get(key, key)
        lookup = f"graph.port.{key}.{p['key']}"
        return loc[lookup] if lookup in loc else lang(f"port.{alias}.{p['key']}")

    def stage(d):
        if d["vertexOnly"]:
            return t("Vertex", "顶点")
        if d["fragmentOnly"] or not d["lit"]:
            return t("Fragment", "片元")
        return t("Vertex (Lit) or fragment", "顶点（光照）或片元")

    def target(d):
        return " / ".join([s for k, s in (("lit", t("Lit", "光照")), ("screenFilter", t("Screen Filter", "屏幕滤镜"))) if d[k]])

    def default(k, p):
        if "default" in p:
            return "`" + val(p["default"]) + "`"
        if k == "output":
            if p["key"] == "offset":
                return t("Zero displacement", "零偏移")
            if p["key"] in catalog["ScreenFilterRules"]["outputs"]:
                if p["key"] == "baseColor":
                    return t("Lit material or previous pass", "光照材质或上一道画面")
                return t("Lit material or zero in a filter", "光照材质，滤镜中为零")
            return t("Lit material", "光照材质")
        if p["key"] == "time":
            return name("time")
        if p["key"] == "uv":
            return name("screenPosition") if k in ("sceneDepth","scenePosition","sceneNormal") else "UV0"
        return t("Wire required", "需要连线")

    def demo(k):
        source, program = examples[k]["source"], examples[k]["program"]
        ids = {n["id"]:n["kind"] for n in source["nodes"]}
        def socket(node_id, key, side):
            kind = ids[node_id]
            p = next(p for p in nodes[kind][side] if p["key"] == key)
            return name(kind) + " / " + port_name(kind, p)
        usage = [f"- {p['name']} ({lang('type.' + p['default']['type'])}) = `{val(p['default'])}`" for p in source["properties"]]
        for n in source["nodes"]:
            if n.get("option"):
                usage.append(f"- {name(n['kind'])} → {lang('option.'+n['kind']+'.'+str(n['option']))}")
            for key, v in n.get("inputs",{}).items():
                usage.append(f"- {socket(n['id'],key,'inputs')} = `{val(v)}`")
        for e in source["edges"]:
            a = socket(e["from"], e["output"], "outputs")
            b = socket(e["to"], e["input"], "inputs")
            usage.append(f"- {a} → {b}")
        # Raw float encodings are preserved in graph-examples.json.
        program = re.sub(r"Raw words\n(?:\([^\n]+\)\n?)+", "", program)
        if program.startswith("CPU uniforms\n\n"):
            program = program[len("CPU uniforms\n\n"):]
        program = re.sub(r"\n{3,}", "\n\n", program).strip()
        mode = "Lit" if source["target"] == "Lit" else "Screen Filter"
        summary = t(mode + " wiring and actual compiler output", ("光照" if mode == "Lit" else "屏幕滤镜") + "图连线示例与实际编译结果")
        return [f"<details><summary>{summary}</summary>", "", *usage, "", "```text", program, "```", "", "</details>", ""]

    def figure(k):
        if k in plots:
            caption = t("Raw output against U with the other inputs at their defaults.",
                        "横轴为 U，纵轴为原始输出，其余输入均为默认值。")
            return [f"![{name(k)}](/media/shader-graph/{k}.svg)", "", f"_{caption}_", ""]
        captions = {
            "sceneDepth": ("Eye depth divided by 6. The sphere is nearer than the plane.", "视空间深度除以 6。球面比平面更靠近相机。"),
            "sceneNormal": ("Opaque sphere and plane. Signed normals mapped to RGB.", "不透明球面和平面的有符号法线映射到 RGB。"),
            "normalWS": ("World normals mapped from [−1, 1] to RGB.", "世界法线由 [−1, 1] 映射到 RGB。"),
            "normalStrength": ("Sphere normals used as a test tangent map at strength 1.7.", "以球面法线作为测试切线空间法线，强度为 1.7。"),
            "positionWS": ("World position relative to the center, scaled by 1/3 and mapped to RGB.", "以球心为基准的世界坐标缩小到三分之一，再映射到 RGB。"),
            "viewWS": ("Normalized direction toward the origin from each test point, mapped to RGB.", "从各测试点指向原点的单位方向映射到 RGB。"),
            "uv": ("Baseline checker with UV0. The gold edge marks the bottom of the image.", "UV0 基准棋盘格，金边标出图像底部。"),
            "fwidth": ("Fwidth of a 13 × 13 checker evaluated in 2 × 2 pixel groups.", "以 2 × 2 像素组计算 13 × 13 棋盘格的变化宽度。"),
            "hash": ("Hash of UV0 multiplied by 16.", "输入为 UV0 乘以 16 的哈希。"),
            "pan": ("Checker at 0.2 seconds and speed (1, 0).", "0.2 秒时的棋盘格，速度为 (1, 0)。"),
            "wave01": ("Wave at 0.2 seconds with U driving X.", "以 U 驱动 X，时间为 0.2 秒。"),
            "gradient": ("U drives T, with brightness shown from dark to cyan.", "以 U 驱动 T，亮度从暗色到青色显示。"),
            "noise": ("Value Noise at scale 8.", "缩放为 8 的值噪声。"),
            "checkerboard": ("Eight cells per axis.", "每轴八格。"),
            "rotate": ("Checker sampled with a rotation of 0.65 radians.", "旋转 0.65 弧度采样棋盘格。"),
            "polar": ("Checker sampled using radius and angle.", "按半径与角度采样棋盘格。"),
            "flipbook": ("Frame 6 of a 4 × 4 grid over a checker.", "在 4 × 4 网格上采样棋盘格的第 6 帧。"),
            "tilingOffset": ("Checker with tiling (2, 3).", "平铺次数为 (2, 3) 的棋盘格。")
        }
        if k not in captions:
            return []
        caption = t(*captions[k])
        return [f"![{caption}](/media/shader-graph/{k}.png)", "", f"_{caption}_", ""]

    def entry(k):
        note, d = notes[k], nodes[k]
        description = note[t("summary_en","summary_zh")]
        tip = note[t("example_en","example_zh")]
        lines = [f'<a id="{k}"></a>', "", f"## {name(k)}", "", f"`{k}` | {target(d)} | {stage(d)}", "",
                 description, "", *figure(k)]
        if k == "property":
            lines += [t("Create this node by dragging a property from the sidebar.", "从侧栏拖动图属性可创建该节点。"), ""]
        if d["options"]:
            opts = []
            for i in range(len(d["options"])):
                opt = f"`{i}` {lang('option.'+k+'.'+str(i))}"
                if d["screenFilter"] and i not in catalog["ScreenFilterRules"]["options"][k]:
                    opt += t(" (Lit only)", "（仅光照图）")
                opts.append(opt)
            lines += [t("**Modes**", "**模式**") + "　" + " / ".join(opts) + t(". Mode 0 is the default.", "。默认选择模式 0。"), ""]
        lines += [t("| Role | Port | Key | Type | Unconnected input |", "| 方向 | 端口 | 键 | 类型 | 未连接时 |"), "|---|---|---|---|---|"]
        for side in ("inputs","outputs"):
            for p in d[side]:
                if side == "outputs":
                    role = t("Out", "输出")
                elif p["connectable"]:
                    role = t("In", "输入")
                else:
                    role = t("Field", "字段")
                if k == "output":
                    role = t("Vertex", "顶点") if p["key"]=="offset" else t("Fragment", "片元")
                    if p["key"] not in catalog["ScreenFilterRules"]["outputs"]:
                        role += t(" (Lit)", "（光照）")
                typ = lang("type."+p["type"])
                if p["type"]=="Auto":
                    typ = t("Dynamic", "动态")
                if k == "property":
                    typ = t("Declared type", "声明类型")
                if k in ("length","distance","dot","normalize") and p["type"]=="Auto":
                    typ = t("Numeric vector", "数值向量")
                    if k in ("dot","distance"):
                        typ += t(" or scalar¹", "或标量¹")
                v = default(k, p) if side == "inputs" else "—"
                lines.append(f"| {role} | {port_name(k, p)} | `{p['key']}` | {typ} | {v} |")
        if k in ("dot","distance"):
            lines.extend(["",t("¹ At least one input must be a vector. Two vectors must match in width.", "¹ 至少一个输入为向量，两个向量的宽度必须一致。")])
        if k=="output":
            lines.extend(["", t("A filter adds Emission to Base Color, clamps RGB to 0–65,504 and outputs alpha 1. If Base Color is unwired, the previous pass supplies it.", "滤镜把自发光加到基础颜色上，将 RGB 限制到 0～65,504，输出 Alpha 为 1。未连接基础颜色时，使用上一道效果的颜色。")])
        lines.extend(["",tip,"",t("**Shader equivalent**","**着色器等效表达式**"),"","```hlsl",note["formula"],"```","",*demo(k)])
        lines += [" | ".join(link(i) for i in note["related"].split(",")) + " | " + t("[Index](README.md)", "[索引](README.md)"), ""]
        return lines

    def all_nodes():
        lines = [t("# Shader nodes", "# 着色器节点"), "",
            t("[Shader Graph](../README.md) | [Types](../Types.md) | [Reading instructions](../Performance.md)", "[着色器图](../README.md) | [类型](../Types.md) | [解读指令](../Performance.md)"), "",
            t(f"Find any of the {len(nodes)} definitions by display name or stable key. Property is created from the sidebar and Output is fixed. Filter availability is shown per row.",
              f"可按显示名称或稳定键搜索全部 {len(nodes)} 种节点。属性节点从侧栏创建，输出节点固定。每行列出适用的图类型。"),"",
            t("Node examples include the full compiler listing for one small graph. The [source graphs](/data/graph-examples.json) are indexed by the same keys. Formulas are HLSL-style pseudocode. See [numeric conventions](../Types.md) for helpers and limits.",
              "每个示例包含一张小型图的编译结果。[示例源图](/data/graph-examples.json)可按相同键查找。公式使用 HLSL 风格伪代码，辅助函数和数值边界见[类型说明](../Types.md)。"), "",
            " / ".join(f"[{category(cat)} ({len(keys)})]({cat}.md)" for cat, keys in groups.items()), ""]
        for cat, keys in groups.items():
            lines += [f"## {category(cat)}", "", t("| Node | Key | Graph | Stage |","| 节点 | 键 | 图类型 | 阶段 |"),"|---|---|---|---|"]
            for k in keys:
                lines.append(f"| {link(k)} | `{k}` | {target(nodes[k])} | {stage(nodes[k])} |")
            lines.append("")
        return lines

    yield folder/"Nodes/README.md", all_nodes()
    for cat, keys in groups.items():
        lines = [f"# {category(cat)}", "",
            t("[All nodes](README.md) | [Port types and defaults](../Types.md) | [Compiler listings](../Performance.md)",
              "[全部节点](README.md) | [端口类型与默认值](../Types.md) | [编译结果](../Performance.md)"), "",
            t("The equations are HLSL-style pseudocode. Expand an example to see actual instructions for the entire wiring, including any conversion nodes. Results depend on connections and constants.",
              "公式使用 HLSL 风格伪代码。展开示例可查看包含转换节点在内的完整连线及实际指令。结果取决于连线与常量。"), "",
            " / ".join(f"[{name(k)}](#{k})" for k in keys), ""]
        for k in keys:
            lines.extend(entry(k))
        yield folder/"Nodes"/(cat+".md"), lines


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on drift instead of writing.")
    args = parser.parse_args()
    files = [(GRAPH_MEDIA/(k+".svg"), plot_svg(k,v)) for k,v in plots.items()]
    for locale in DOCS:
        files.extend(render(locale))
    if args.check:
        wanted = {page for page, _ in files}
        existing = set(GRAPH_MEDIA.glob("*.svg"))
        for locale in DOCS:
            existing.update((DOCS[locale]/"ShaderGraph"/"Nodes").glob("*.md"))
        if existing - wanted:
            raise SystemExit(f"Obsolete generated pages or plots: {existing - wanted}")
    for page, lines in files:
        body = "\n".join(lines).rstrip()+"\n"
        if args.check:
            if not page.exists() or page.read_text(encoding="utf8") != body:
                raise SystemExit(f"Out of date: {page}")
        else:
            page.parent.mkdir(parents=True, exist_ok=True)
            page.write_text(body, encoding="utf8", newline="\n")
    print(f"{len(nodes)} nodes, {len(groups)} categories, {len(DOCS)} languages")


if __name__ == "__main__":
    main()
