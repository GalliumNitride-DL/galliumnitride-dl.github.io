# 在 DLFC 0.5 中使用智能体

[创作者指南](../README.md) | [工具参考](#工具参考) | [示例](#示例) | [常见问题](#常见问题)

通过编辑器内置的模型上下文协议（MCP）服务器，智能体可以检查和编辑**当前在 DLFC 中打开的关卡**。独立版编辑器即可使用，无需 Unity 项目、UnityMCP 或额外的辅助程序。关卡的打开、保存和切换由你操作。执行 Lua 脚本也需要你在编辑器中亲自批准。

## 连接

1. 打开关卡。首次试用时，建议使用 [Shader Lab](/samples/Shader%20Lab.dlfclevel) 的副本。选择**偏好设置 → MCP → 启动服务器**。默认端口为 47119，修改前请先停止服务器。
2. 点击**复制客户端配置**，在同一台电脑的客户端中添加 HTTP MCP 服务器。默认地址是 `http://127.0.0.1:47119/mcp`。请使用编辑器显示的完整地址，保留 `127.0.0.1` 和 `/mcp`。
3. 请智能体调用 `editor_state`，报告当前关卡名称、有无未保存的更改以及所选对象，暂时不要修改任何内容。核对名称是否正确。`document` 为空表示需要先打开关卡。
4. 用完后点击**停止服务器**。服务器接受本机客户端连接，无需令牌。请仅在信任本机其他软件时启动。客户端可能读取脚本源代码和屏幕截图。

如果客户端支持 JSON，可以使用默认配置。

```json
{"url":"http://127.0.0.1:47119/mcp"}
```

### 可选的智能体技能

点击技能名称下载 ZIP 文件。可以用表格中的示例提问验证配置。

将所需技能的 ZIP 文件解压，把最外层的技能文件夹放入客户端的技能目录。Codex 默认使用 `~/.codex/skills/`。例如，安装后应有 `~/.codex/skills/dlfc-level/SKILL.md`。每份技能包自带参考数据。要操作编辑器，还需要单独配置上面的连接。

| 技能 | 可以这样提问 |
|---|---|
| [`$dlfc-level`](/downloads/dlfc-level.zip) | “检查当前关卡中失效的引用，查找 Bridge.Open 的接收端。不要更改关卡和视图。” |
| [`$dlfc-shader-graph`](/downloads/dlfc-shader-graph.zip) | “说明 Tidal glass 如何使用材质，比较完整程序与不透明模式下的开销，不要修改着色器图。” |
| [`$dlfc-lua`](/downloads/dlfc-lua.zip) | “写一个复活后能回退的转向计数器，列出需要配置的属性和测试步骤。” |

## 工具参考

以当前服务器的 `tools/list` 返回的键名和类型为准。下方示例给出 `tools/call` 的 `params` 部分，大多数客户端会补全其余消息。表中标为**是**的工具都需要 `editor_state` 返回的 `document` 字符串和 `revision` 整数，**读取和采样操作也一样**。这样，其他人在期间修改关卡时，过期的操作会被拒绝。写入后请回读核对。选择、播放和视图变化可能不会生成撤销记录或改变修订号。

分页参数为从 0 开始的 `offset` 和每页条数 `limit`（默认 50，范围 1–200）。读取到不足一页或达到返回的总数时即可停止。请原样保留 ID 的大小写。向量、颜色和列表使用 JSON 数组，编辑项使用对象。不要将它们作为带引号的 JSON 字符串传递。

### 检查关卡

| 工具 | 需文档和修订号 | 参数和结果 |
|---|---|---|
| `editor_state` | 否 | 无参数。返回文档标识、修订号、名称、所选对象和资源、时钟、试玩状态、可用对象类型及窗口 ID。`saved` 表示已有保存位置，`dirty` 表示有未保存的修改。 |
| `objects` | 否 | 分页列出层级中的对象，`search` 按名称筛选。指定 `id` 可读取对象、可编辑的组件字段和材质槽。遇到重名对象请核对父级。 |
| `asset_info` | 否 | 指定 `kind` 分页列出资源，再加 `id` 可读取单个资源和引用方。类型包括 `Mesh`、`Model`、`Material`、`Texture`、`Sprite`、`Font`、`Skybox`、`ShaderGraph` 和 `Script`。 |
| `level_checks` | 否 | 无参数。返回统计数据、失效引用和缺少收发端的广播等问题。检查脚本绑定时不会运行 Lua。 |
| `history` | 是 | `read` 按从新到旧的顺序分页返回历史记录、当前位置和保存点。`undo`、`redo` 和 `move`（附 `position`）操作共享撤销历史。 |
| `broadcasts` | 是 | `read` 分页列出收发端和最近的活动。`rename` 需要 `from` 和 `to`。合并到已有频道还需 `merge: true`。Lua 中写死的字符串不会自动更新。 |

### 编辑关卡

| 工具 | 需文档和修订号 | 参数和结果 |
|---|---|---|
| `object_edit` | 是 | `create` 使用 `objectKinds` 中的 `kind`，返回新 `id`。可选 `name`、`parent` 和 `index`。`move` 和 `delete` 使用 `ids`，最多 128 个。移动到根层级时省略 `parent`。 |
| `set_properties` | 是 | `edits` 包含 1–128 项，每项含 `id`、`property`、`value`，可选 `component`。同一字段在一批内只能出现一次。整批可一步撤销。编辑材质槽时可用 `expectedMeshId` 核对网格。有覆盖值时更换网格须明确传入 `SlotOverrides`。 |
| `selection` | 是 | `select`、`clear`、`copy`、`cut`、`paste`、`duplicate`、`frame`。可指定 `ids` 或使用当前选择。粘贴和创建副本会返回 ID。这些操作可能改变视图或剪贴板。 |
| `asset_edit` | 是 | `create` 按 `kind` 创建 Material、Sprite、Skybox 或 ShaderGraph（可选 `target`）。`set` 使用 `kind`、`id`、`property` 和 `value`。`remove` 使用 `kind` 和 `id`。已保存的关卡可通过 `import` 和本机完整 `path` 导入文件。`refresh` 刷新资源列表。 |
| `environment` | 是 | 省略 `edits` 即为读取。可设置 `FogEnabled` 等字段。`edits.Post.Stack` 会整体替换有序效果列表，请保留其他效果的 ID、设置和着色器图参数。 |
| `music` | 是 | `read` 读取当前音乐。关卡已保存且没有音乐时，可用 `import` 和本机完整 `path` 导入。替换已有音乐请在关卡设置中操作。 |
| `job_status` | 否 | 传入音乐导入操作返回的 `id`，等到 `complete` 或 `failed`。任务 ID 仅适用于当前文档。 |

`asset_info` 可以读取脚本资源。通用的创建操作还能创建空白对象脚本。请在**脚本**窗口、属性面板或关卡设置中编辑源代码、属性定义和挂载关系。参见[脚本指南](../Scripting.md)。

### 动画和事件

| 工具 | 需文档和修订号 | 参数和结果 |
|---|---|---|
| `animation` | 是 | `subject` 可为 `object:ID`、`material:ID` 或 `environment`。`read` 返回轨道和可用属性。`sample` 使用关卡时间 `time`（秒）及可选的 `starts`。`replace` 整体写入 `tracks` 数组，最多 64 条轨道。保留原有 ID，新增项省略 ID。 |
| `trigger_actions` | 是 | `read` 读取由 `id` 指定的触发器。`replace` 需提供完整有序的 `actions` 数组，空数组会清空全部动作。 |
| `waypoint` | 是 | 指定线条的 `id`。`read` 列出路径点，`append` 向后延长，`insert` 用右侧相邻点的 `index` 插入中点。`edit` 需要 `index` 及世界坐标 `position`、`time` 或 `teleport`。`delete` 使用 `index`，`clear` 清空路径，`record` 使用布尔值 `record`。 |
| `crown` | 是 | `read` 传入皇冠 `id`，返回建议的 `lineRows`。`record` 配合 `record: true` 可在下次试玩中记录。手动填写时用 `set_properties` 设置 `Lines`，每个线条对象提供一行世界空间数据。 |

先读取原有轨道或动作，再在副本上修改完整列表。`keyModes` 为空表示该属性在当前目标上不能使用关键帧。瞬移终点与前一点时间相同，不能放在首位，也不能连续出现。

### 着色器图

| 工具 | 需文档和修订号 | 参数和结果 |
|---|---|---|
| `graph_catalog` | 否 | 不带 ID 时分页读取节点、端口键、限制和模板。带着色器图 `id` 时读取完整 `source`、使用该图的材质、诊断、编译开销和指令。要查找滤镜引用，还需读取 `environment`。 |
| `graph_validate` | 否 | 用 `id` 及可选的 `source`、`bindings` 和 `create` 试验着色器图或材质绑定。检查 `isError` 和 `valid` 两项。不会写入。 |
| `graph_edit` | 是 | 提交验证过的参数并附上当前文档和修订号。一次可撤销的操作可包含完整图源、绑定或两者。仅在提供新 ID 和完整图源时使用 `create: true`。 |

材质绑定使用 `materialId`，可附加按属性 ID 索引、带有类型的 `overrides`。`reset: true` 会清除已有覆盖值。着色器图 ID 为空字符串时材质切回 Standard。屏幕滤镜图应在后处理列表中指定。

### 预览和试玩

| 工具 | 需文档和修订号 | 参数和结果 |
|---|---|---|
| `playback` | 是 | 非试玩时可用 `play`、`pause`、`stop`、`step`，`seek` 附 `seconds`，`speed` 附 `speed`（0.5–2），`preview` 和 `fog` 附 `enabled`。试玩时使用 `enter`、`tap`、`collections`（附 `enabled`）、`respawn`（附已拾取的皇冠 `id`）、`restart` 和 `exit`。 |
| `run_events` | 否 | 试玩期间分页读取事件，查看阶段、尝试次数、可用复活点、收集数量和失败原因。有脚本运行时，`scripts` 包含错误次数、用时和最近最多 20 条消息。 |
| `workspace` | 是 | 操作窗口、导航、工具和外观。具体选项见下方。部分操作会更改编辑器偏好设置。 |
| `screenshot` | 否 | `source` 可为 `editor`、`viewport`、`camera`（最终合成结果）或 `asset`（附 `kind` 和 `id`）。可选的 `width` 和 `height` 默认为 960 × 540，上限为 1920 × 1080。返回 PNG 图像和元数据。 |

- **窗口** — `show`、`hide`、`float` 和 `dock` 使用 `pane`。`split` 在 `pane` 中传入分隔区 ID，在 `value` 中传入比例。`reset_layout` 恢复默认布局。
- **视口** — `tool` 的 `value` 为工具名称。`orientation` 和 `pivot` 用于切换。`orbit`、`pan`、`look` 的 `value` 为两个数字，`fly`、`focus` 为三个，`zoom` 为单个数字。
- **时间轴** — `timeline_fit`、`timeline_pan`（`value` 为归一化位置）、`timeline_zoom`（缩放量 `value` 和可选的锚点 `fraction`，锚点范围 0–1）。
- **外观** — `scale` 可为 0（自动）、85、100、115、130、150。`theme` 可为 `slate` 或 `neutral`。`opacity` 范围 0.5–1。各选项都通过 `value` 传入。

含脚本的关卡需要你在本地检查并批准当前版本后才能试玩。`respawn` 成功后，先用 `run_events` 核对状态，再单独发送 `tap` 继续。继续的这次点击不会触发转向。

## 示例

### 检查文档

```json
{"name":"editor_state","arguments":{}}
```

下方示例中的 `DOCUMENT` 和 `12` 分别替换为返回的文档标识和修订号。请查询真实的对象和轨道 ID。

### 采样桥梁动画并保持播放头不动

先读取桥梁动画，找到所需的广播轨道。假设广播在第 4 秒到达，第 5 秒时轨道已经播放了 1 秒。`starts` 的键是轨道 ID。未指定的广播轨道保持休眠。

```json
{
  "name": "animation",
  "arguments": {
    "document": "DOCUMENT", "revision": 12,
    "operation": "sample", "subject": "object:BRIDGE_ID",
    "time": 5, "starts": {"TRACK_ID": 4}
  }
}
```

查看 `values[path].value` 和 `values[path].writer`。采样不会触发场景中的触发器。

### 试验深度滤镜而不创建资源

请选用未占用的 ID 和名称。此图将视线前向深度除以 10 再限制在 0–1 之间。相机前方 5 个单位处的表面应得到 0.5。成功的结果包含 `valid: true` 和 `program.sceneDepth: true`。验证过程不会改动效果列表。

```json
{
  "name": "graph_validate",
  "arguments": {
    "id": "mcp_depth_demo",
    "create": true,
    "source": {
      "name": "Eye Depth 10",
      "target": "ScreenFilter",
      "displacement": 0,
      "nodes": [
        {"id":"depth","kind":"sceneDepth","x":0,"y":0},
        {"id":"scale","kind":"divide","x":240,"y":0,
         "inputs":{"b":{"type":"Float","values":[10]}}},
        {"id":"mask","kind":"saturate","x":480,"y":0},
        {"id":"output","kind":"output","x":720,"y":0}
      ],
      "edges": [
        {"from":"depth","output":"out","to":"scale","input":"a"},
        {"from":"scale","output":"out","to":"mask","input":"a"},
        {"from":"mask","output":"out","to":"output","input":"baseColor"}
      ]
    }
  }
}
```

### 进行一次可撤销的修改

此示例**会改变**桥梁的名称及其相对父级的位置。先检查对象、父级和动画。写入后回读对象，并对比修改前后的 `level_checks` 结果。

```json
{
  "name": "set_properties",
  "arguments": {
    "document": "DOCUMENT", "revision": 12,
    "edits": [
      {"id":"BRIDGE_ID","property":"Name","value":"North Bridge"},
      {"id":"BRIDGE_ID","property":"LocalPosition","value":[0,1,6]}
    ]
  }
}
```

## 常见问题

| 结果 | 处理方法 |
|---|---|
| `no_document`、`user_save_required` | 在 DLFC 中打开或保存关卡。 |
| `document_conflict` | 再次读取 `editor_state`。文档已切换时请停止。若仍是同一关卡，核对最新数据，仅重新应用原本计划的改动。 |
| `editor_busy`、`playtest_active` | 完成当前输入、拖动或选择操作，或退出试玩后再编辑。 |
| `animated_property` | 查看哪个轨道正在写入字段。编辑该轨道，或退出预览后再编辑基础值。 |
| `graph_invalid`、`graph_binding` 或 `valid: false` | 查看 `diagnostic.node`、`diagnostic.port` 和错误消息。核对着色阶段、类型、材质模式、使用者和设备限制，再次验证。 |
| `bad_arguments`、`edit_rejected` | 重新读取服务器提供的格式和目标字段。检查不支持的属性、错误的类型和数组格式。 |
| 修改后超时 | 先刷新文档状态，再回读目标。重复操作可能创建第二个对象或撤销其他人的修改。 |

客户端开发者可通过 HTTP POST 向 `/mcp` 发送 JSON-RPC 2.0，内容类型为 `application/json`，协议版本为 `2025-11-25`。请准确使用回环地址和端口。带有 Origin 标头的请求会被拒绝。单个请求上限 1 MiB，超时为 15 秒。请分别检查协议错误、工具的 `isError` 和 `structuredContent`。仅凭 HTTP 成功状态无法判断编辑是否成功。
