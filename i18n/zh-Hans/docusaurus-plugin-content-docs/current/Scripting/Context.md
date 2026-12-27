# 上下文与脚本属性

[Lua API](README.md) / [创作指南](../README.md)

DLFC 会向回调传入 `ctx`。在回调内读取实时值。`ctx.log(value)` 使用点号。`ctx.scene:find(id)`、`ctx.actions:…` 和 `ctx.draw:…` 使用冒号，冒号会自动传入接收者。

## 上下文

上下文条目均为只读。返回的对象可以有可写成员。类型末尾的 `?` 表示可以为 `nil`。

| 成员 | 类型或返回值 | 用法 |
|---|---|---|
| `ctx.time` | `number` | 当前关卡秒数。等待开始时为所选起点。复活后可能变小。 |
| `ctx.attempt` | `int` | 从 1 开始，成功回到皇冠时加一，重新开始时重置为 1。 |
| `ctx.bindingId` | `string` | 本挂载实例的稳定 ID，可用于识别广播发送者。 |
| `ctx.owner` | `Object?` | 挂载该脚本的对象或触发器。场景脚本为 `nil`。 |
| `ctx.props` | `Properties` | 本实例的属性值，按键访问。未知键会报错。 |
| `ctx.level.name` | `string` | 关卡名。 |
| `ctx.level.duration` | `number` | 音乐时长，单位为秒，时长未知时为 0。 |
| `ctx.level.startTime` | `number` | 本次运行起始关卡秒数，包含预览偏移。回到皇冠不会更改起点。 |
| `ctx.scene:find(id)` | `Object?` | 按稳定字符串 ID 查找对象，最多 256 个 UTF-16 单元。找不到时返回 `nil`。可复用的脚本建议声明引用，避免写死 ID。 |
| `ctx.scene.state` | `string` | 取值为 `WaitingStart`、`WaitingContinue`、`WaitingAudio`、`Running`、`Paused`、`Failed`、`Completed` 之一。 |
| `ctx.scene.primaryCamera` | `Object?` | 当前主相机，可能为空。 |
| `ctx.scene.crown` | `Crown?` | 当前有效的皇冠，可能为空。 |
| `ctx.scene.crowns` | `int` | 当前皇冠数，已计入回退。 |
| `ctx.scene.diamonds` | `int` | 当前钻石数，已计入回退。 |
| `ctx.player.canAct` | `bool` | 关卡和时钟正在推进且未等待开始、音频或继续时为真。每条线的转向仍受单独限制。 |
| `ctx.player.action` | `string?` | 最近一次派发的 `Start`、`Turn` 或 `Continue` 输入。初始为 `nil`，两帧间会保留。 |
| `ctx.player.requestId` | `int?` | 最近的玩家输入 ID，初始为 `nil`。可与 `OnLineTurn` 的 `e.requestId` 比较。 |
| `ctx.actions` | `Actions` | 游戏命令队列。见[允许调用的阶段](Lifecycle.md)。 |
| `ctx.draw` | `Drawing?` | 仅在 `OnRender` 中可用。见[画面绘制](Commands.md)。 |
| `ctx.log(value)` | `nil` | 输出有限数值、字符串、布尔值或 `nil`，附带尝试次数和时间。回调成功后才提交。详见[限制](Limits.md)。 |

## 定义属性

在脚本侧栏添加属性。标签显示在属性面板中。键是区分大小写的唯一标识符，只允许英文字母、数字和下划线，首字符不能为数字，不能使用 Lua 关键字。**复制访问表达式**可得到 `ctx.props.runner` 这样的表达式。修改键后还需更新源码。

每个挂载实例优先使用自身覆盖值，否则使用资源默认值。赋值成功后仅影响本实例，持续到重新开始。对象引用的指向固定，所指对象仍可修改。向量和颜色读取结果是副本，修改后需整体赋回。

| 属性类型 ID | Lua 值及权限 | 规则 |
|---|---|---|
| `Number` | `number RW` | 有限数值。 |
| `Integer` | `int RW` | −2,147,483,648 至 2,147,483,647 的整数。 |
| `Boolean` | `bool RW` | 使用 `true` 或 `false`，不接受数字。 |
| `Text` | `string RW` | 最多 4,096 个 UTF-16 单元。启动时必填字段不能留空或仅含空白。 |
| `Vector3` | `Vector3 RW` | 三个数值分量。读取副本，修改后整体赋回。 |
| `Color` | `Color RW` | 编辑时为 RGB，初始完全不透明。普通颜色建议使用 0–1 通道值。 |
| `HDRColor` | `Color RW` | 编辑时为 RGB，初始完全不透明。允许大于 1 的高亮值，赋给目标时可能受限。 |
| `Object` | `Object? R` | 任意现有对象。可选引用为空时返回 `nil`。 |
| `Line` | `Line? R` | 线条句柄。可选引用为空时返回 `nil`。 |
| `Broadcast` | `string R` | 广播输出。发送前需在当前挂载实例上声明该频道。 |
| `BroadcastInput` | `string R` | 广播输入。让本实例接收频道匹配的 `OnBroadcast` 事件。 |

必填引用必须赋值。非空引用即使是可选项也必须有效。频道名区分大小写，最多 256 个 UTF-16 单元。空值或只有空白的频道不会连接，必填频道不可为空。广播重命名命令只会更新已声明的属性。

[对象成员](Objects.md) / [构造数值](Helpers.md) / [挂载流程](../Scripting.md)
