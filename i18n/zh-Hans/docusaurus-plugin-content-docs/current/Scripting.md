# 本地试玩脚本

[创作指南](README.md) | [Lua API 参考](Scripting/README.md) | [Script Lab](Scripting/ScriptLab.md) | [皇冠复活与重新开始](#皇冠复活与重新开始)

此原型使用 MoonSharp 2.0，适用于关卡格式 16。脚本保存在关卡内。**只运行自己信任的代码。** 打开关卡、查看资源、检查关卡和拖动时间轴都不会执行 Lua。点击**检查语法**只解析当前源码。启用脚本后，首次**试玩**需要在本机授权。点击取消即可继续编辑。

授权仅对当前打开的关卡和已审阅的脚本、挂载配置有效。更改源代码、默认值、引用、挂载顺序或启用状态后需要重新确认。切换关卡会清除授权。MCP 无法代替用户授权。可以在“脚本”中禁用挂载实例。隐藏对象不会停用其脚本逻辑。

## 第一个脚本

1. 在路径上放置触发器，激活方式选择**进入**，允许重复触发。选择**资源 → + → 创建 → 脚本 → 开桥（触发器）**。选中触发器，在**属性 → 脚本 → + 添加脚本**中选择 OpenBridge。开桥示例定义了名为 `Bridge.Open` 的广播输出。
2. 将 **Runner** 指向玩家线条。先在挂载实例上把 **Visits required** 改为 1，脚本资源的默认值仍为 3。若使用 3，需要分别进入触发器三次。
3. 在桥梁对象上创建接收 `Bridge.Open` 的动画轨道，添加位置节点。通过**窗口 → 广播**查看连接。
4. 打开**窗口 → 脚本**，点击**检查语法**，查看**诊断**。审阅代码后启动试玩并授权。点击开始，线条进入触发器后桥梁移动。达到次数要求后，每次有效进入都会广播。
5. 将相同脚本挂到第二个触发器。两个实例分别计数。在资源中创建**转向计数（场景）**示例，在**关卡设置 → 脚本 → + 添加脚本**中挂载并指定线条。每次成功转向都会增加进度条长度，最多记录八次。试试回到较早的皇冠。

对象脚本可以挂到多个符合要求的对象。每个场景脚本在同一关卡只能挂载一次。未覆盖的字段继承资源默认值。键名如 `runner` 区分大小写，必须是有效的 Lua 标识符。**复制访问表达式**会复制 `ctx.props.runner`。修改键名后需要更新源码。广播重命名只修改已声明的频道值，写在代码中的字符串需要手动更新。

### 检查挂载实例的覆盖值

在脚本侧栏将 **Visits required** 保持为 3，在属性面板中为一个触发器单独设为 5。试玩时分别进入这个可重复触发的区域五次。第五次有效进入时应发出第一次广播。另一个使用默认值的触发器仍然只需三次。重置第一个实例的字段即可恢复默认值。

如果始终收不到广播，点击**诊断**中缺少 Runner 的条目，在属性面板中指定线条后重试。使用源码上方的**挂载**可回到触发器。

## 编辑与复用脚本

- **资源 → + → 创建 → 脚本**和脚本窗口的 **+** 提供空白对象脚本、场景脚本和三个示例。在资源中选中脚本后，可在属性面板更改**挂载目标**。请先移除不兼容的挂载。场景脚本会收到整个关卡的事件，且没有所属对象。切换前请检查依赖 `ctx.owner` 或触发器的代码。
- 使用 **+ 添加脚本**选择已有的兼容资源。拖动手柄调整执行顺序。可以为多个对象同时挂载脚本。当脚本及顺序一致时，可以批量修改、排序或移除挂载。未修改的值各自保留。
- 在侧栏展开**脚本属性**。拖动手柄排序，右键可复制访问表达式或删除属性。删除属性前需要重置其覆盖值。确认删除脚本资源会一并移除全部挂载。撤销可同时恢复资源、顺序和覆盖值。
- 编辑源代码时，**Ctrl+Z** 撤销当前脚本最近一段输入，**Ctrl+Y** 或 **Ctrl+Shift+Z** 重做。停顿、换行和粘贴会分隔操作。若下一项是其他编辑，请使用主菜单。试玩期间无法撤销或重做。每次试玩会重置运行日志，当前配置问题仍会显示。

### 挂载菜单与文字大小

右键点击挂载标题行打开菜单。右侧按钮用于移除挂载。选择**复制挂载**后，可在同一关卡中**粘贴为新实例**，将副本插入所选行之后。右键点击**脚本**标题或添加行可将副本追加到列表末尾，空列表也适用。脚本必须支持目标对象或场景。

**粘贴属性值**仅适用于同一脚本，会复制启用状态和覆盖值，保留目标实例的 ID 和顺序。**更换脚本**保留顺序和启用状态，使用新脚本的默认值。撤销可恢复之前的设置。

脚本工具栏的百分比下拉框可将代码和行号缩放至 80% 至 200%。该偏好保存在本机。Lua 源代码随关卡一起保存。

## 编写脚本

脚本返回由回调函数组成的表。顶层代码会为每个实例初始化独立状态。下例挂载到灯光对象，无需自定义字段。

```lua
local elapsed = 0
return {
    Update = function(ctx, dt)
        elapsed = elapsed + dt
        ctx.owner.light.intensity = 1 + 0.25 * math.sin(elapsed * 4)
    end,
    OnRespawn = function(ctx, e)
        elapsed = e.resumeTime - ctx.level.startTime
    end,
}
```

需要直接跟随音乐时间的效果可以使用 `ctx.time`。从预览进入试玩时，起点为预览时间，之前的回调不会补发。脚本变量、运行时赋值和绘制结果都不会写入关卡文件。

### 上下文

| 成员 | 含义 |
| --- | --- |
| `ctx.time`、`ctx.attempt` | 当前关卡时间（秒）和尝试次数。初始为第 1 次，每次成功复活会跳到目标时间并增加次数。 |
| `ctx.owner`、`ctx.bindingId` | 挂载对象及挂载实例 ID。场景脚本的对象为 `nil`。 |
| `ctx.props.key` | 实例字段。数值、整数、布尔、文本、三维向量、颜色和 HDR 颜色可以赋值。对象与线条字段返回对象句柄或 `nil`。引用和广播连接在运行时固定。 |
| `ctx.level.name`、`duration`、`startTime` | 关卡名、音乐时长（未知时为 0）和本次运行起始时间，单位为秒。 |
| `ctx.scene:find(id)` | 按唯一 ID 查找对象，找不到时返回 `nil`。对象名可以重复。 |
| `ctx.scene.state` | `WaitingStart`（等待开始）、`WaitingContinue`（等待继续）、`WaitingAudio`（等待音频）、`Running`、`Paused`、`Failed` 或 `Completed`。 |
| `ctx.scene.primaryCamera`、`crown` | 当前主相机和生效的皇冠，均可能为 `nil`。 |
| `ctx.scene.crowns`、`diamonds` | 当前已收集的皇冠和钻石数量。 |
| `ctx.player.canAct`、`action`、`requestId` | 当前能否操作，以及最近派发的输入类型和请求 ID。 |
| `ctx.log(value)` | 将数字、字符串、布尔值或 `nil` 输出到诊断面板，包含尝试次数和关卡时间。用点号调用。 |

### 对象与属性

可读取 `id`、`kind`、`name`、`parent`、`isAlive` 和 `activeInHierarchy`。修改 `enabled` 控制对象自身的启用状态。父对象仍可能隐藏整个子树。不存在的组件返回 `nil`。收集物的 `collected` 和触发器的 `consumed` 为只读。

| 组件 | 属性 |
| --- | --- |
| `transform` | `localPosition`、`localEulerAngles`（度）、`localRotation`（四元数）、`localScale`、`worldPosition`、`worldRotation`（四元数）。整体赋值。设置世界坐标时请确保父变换可逆。 |
| `line` | `speed`（单位/关卡秒）、`controllable`、`nextWay`（本地欧拉角，度）。`grounded` 和 `dead` 只读。运行中修改线条位置会瞬移。当前朝向和缩放由游戏控制。 |
| `camera` | `fov`（度）。跟随相机还有 `distance`（别名 `followDistance`）、`pivotOffset`、`smoothTime`。跟随相机自行控制位置和缩放。需要完整变换时请使用帧动画相机。 |
| `light` | `intensity`、`color`、`shadows`、`shadowStrength`、非平行光的 `range`、聚光灯的 `spotAngle`。 |
| `particles` | `emissionRate`、`distanceMultiplier`、`startColor`、`sizeMultiplier`、`speedMultiplier`、`radius`、`angle`、`velocity`、`orbital`、`radial`、`gravity`、`forceMultiplier`、`drag`、`noiseStrength`、`noiseFrequency`、`fieldStrength`。详见[成员取值范围](Scripting/Objects.md)。 |

向量读取结果是副本，修改后需要整体赋回。支持 `Vector3(x,y,z)`、`v.magnitude`、`v.normalized`、加减、标量乘除、`Vector3.dot(a,b)`、`Vector3.cross(a,b)` 和 `Vector3.lerp(a,b,t)`。旋转支持 `Quaternion.euler(vector)` 和 `Quaternion.slerp(a,b,t)`。`Color(r,g,b,a)` 默认不透明。普通颜色使用 0–1 通道。数值必须有限且处于属性允许范围。另见[所有数值辅助函数](Scripting/Helpers.md)。

每步先采样动画，再运行脚本。后续回调能读到前面成功提交的赋值，最后一次赋值生效。动画下次写入同一属性时会取代脚本覆盖值，即使轨道正保持结束值。未受动画控制时写入的值会持续生效，不受其他属性动画影响，轨道释放该属性后也会恢复。对没有动画的值逐帧相加会累积。

### 命令和绘制

命令和绘制方法用冒号调用。下表的 `runner` 为线条，`emitter` 为粒子对象。命令按顺序入队，接受后返回 `true`。已入队的转向仍须满足转向条件。

| 调用 | 结果 |
| --- | --- |
| `ctx.actions:broadcast(ctx.props.open, runner)` | 发送已声明的广播输出。线条参数可省略。只有匹配的广播输入收到回调。动画轨道照常监听频道。 |
| `ctx.actions:requestTurn(runner)` | 请求转向，来源为 `Script`。 |
| `ctx.actions:jump(runner, 5)` | 增加 5 单位/秒的竖直速度。 |
| `ctx.actions:teleport(runner, Vector3(1,2,3))` | 瞬移到指定的世界坐标并重置移动起点。 |
| `ctx.actions:emit(emitter, 12)` | 一次发射 1–256 个粒子。 |
| `ctx.actions:complete()`、`ctx.actions:fail()` | 结束关卡。第一个结束结果生效。编辑器中仍可跳转到已获得的皇冠。 |

只在 `OnRender(ctx, frame)` 中绘制。坐标从合成画面左上角开始，范围为 0–1。`frame.aspect` 是宽高比，`frame.state` 是当前状态。画面外的内容会裁剪。覆盖层不拦截输入。绘制顺序与调用顺序一致。颜色可用 Color 或十六进制字符串，默认为白色。

```lua
return {
    OnRender = function(ctx, frame)
        ctx.draw:rect(0.03, 0.04, 0.22, 0.06, "#142736")
        ctx.draw:line(0.03, 0.10, 0.25, 0.10, "#4ADCF4", 2)
        ctx.draw:text(0.04, 0.05, "钻石 " .. ctx.scene.diamonds, "#FFFFFF", 16)
    end,
}
```

矩形参数为 x、y、宽、高和颜色。线段参数为两端坐标、颜色和线宽（1–16）。文字参数为 x、y、文本（最多 256 个字符）、颜色和字号（8–64）。颜色和尺寸可以省略。所有相机共享最后绘制的覆盖层。建议在模拟回调中计数。

## 回调顺序

完整签名、事件字段及写入权限见[回调索引](Scripting/Lifecycle.md)。

除 Update 和 OnRender 外，统一使用 `function(ctx, e)`。事件包含 `time`、`sequence` 和 `attempt`。事件时间可能早于 `ctx.time`。场景挂载先执行，然后按层级顺序处理对象，同一对象按挂载顺序执行。场景脚本可观察全部对象事件。对象脚本接收涉及自身的线条、触发器或钻石事件。所有启用的挂载均会接收生命周期、玩家输入和皇冠事件。广播按已声明的输入频道分发。

| 回调 | 时机和常用字段 |
| --- | --- |
| `OnLoad`、`OnRestart` | 对象句柄就绪后初始化。试玩加载时 `e.playtest` 为真。重新开始时所有新实例先执行加载，再执行重新开始回调。 |
| `OnPlayerAction` | `action` 为 Start、Turn 或 Continue。一次输入可以控制多条线，使用同一个 `requestId`。 |
| `OnGameStart` | 接受开始输入后、检查初始收集物前。 |
| `OnLineTurn` | 实际完成转向。提供 `line`、`origin`（Player、Trigger 或 Script）、可选 `requestId`、`buffered`、前后世界欧拉角 `previousRotation` 和 `rotation`、本地 `nextWay`。 |
| `OnEnterGround`、`OnExitGround` | 移动中接地状态改变，含 `line` 和世界位置 `position`。 |
| `OnTeleport`、`OnLineDie` | 瞬移含 `line`、`previousPosition`、`position`。死亡含 `line`、`cause`、`fatal`，包括不结束关卡的死亡。 |
| `OnTrigger` | 每次接受激活只发送一次，允许原生动作列表为空。含 `trigger`、`line`、`activation`。 |
| `OnBroadcast` | `channel`、可选 `line`、`senderId`。原生广播的 `sender` 为触发器。脚本广播使用挂载 ID。 |
| `OnDiamondPick` | `diamond`、`line`、收集后的 `count`。 |
| `OnCheckpointPick`、`OnCheckpointChanged` | 获得皇冠和后续目标就绪。读取 `crown`、`pickupTime`、`targetTime`、`resumeTime`、`pending`、`usedFallback`、`manualLineData`、`count`。拾取时还有 `line`。 |
| `OnRespawn`、`OnContinue` | 成功复活后和接受继续输入后各触发一次。详见下节。 |
| `OnPauseChanged` | 时钟暂停或恢复时读取 `paused`。等待开始和等待继续是独立状态。 |
| `OnFinish` | 首次结束的 `result` 和可选 `cause`。试玩失败后仍可能复活。 |
| `Update(ctx, dt)` | 每个向前推进的模拟步一次。`dt` 是应用速度倍率后的关卡秒数，始终为正。 |
| `OnRender(ctx, frame)` | 处理完变更后绘制。隐藏对象跳过绘制。 |
| `OnUnload` | 退出或重新开始时尽可能执行的清理回调。 |

每步先处理原生动作并采样动画，再派发排队事件并执行 Update。随后提交赋值，执行一次命令队列，检查收集物，在显示画面前派发新事件。第二批回调产生的命令在下一个推进步执行。脚本广播按实际发送时间启动轨道，在下次采样时显示已经过的进度。广播环路不会在同一次调用内递归执行。

加载、重新开始、复活时可以初始化字段，此时游戏命令返回 false。在 OnGameStart 或 OnContinue 中请求的命令于首次推进时执行。暂停、结束、绘制和卸载回调不能改写世界或实例属性，仍能修改 Lua 局部变量。

## 皇冠复活与重新开始

同一时间戳发生两个事件时如何处理，参见[皇冠复活](Scripting/Checkpoints.md)中的示例。

**复活会保留原来的 Lua 实例，重新开始会创建新实例。** 无效跳转不会改变运行状态。成功复活（Retry）或跳转（Jump）会取消待执行命令、抛弃目标之后的事件，并恢复时间、线条、收集物、触发器消耗状态、相机及动画轨道。此前的广播按已经过的时间恢复动画，不会重新派发历史回调。

原生恢复完成后、显示第一个 **WaitingContinue** 画面前，执行一次 `OnRespawn`。事件包含 `crown`、`reason`（Retry 或 Jump）、`previousTime`、`pickupTime`、`targetTime`、`resumeTime`、`cutSequence`、`attempt`、`manualLineData` 和 `usedFallback`。固定目标时间可以早于拾取时间。目标尚在未来时，试玩会临时使用拾取位置。请以实际的 `resumeTime` 和 `cutSequence` 为准。设置固定复活时间不会自动回退 Lua 变量。

- **保留**累计次数时无需处理。开桥示例会记住访问次数，即使之前的广播已经回退。
- **重置**临时连击时，在 OnRespawn 中赋值 `combo = 0`。
- **回退**事件历史时，只保留同时满足时间和序号条件的记录。同一时间可能存在拾取前后的多次事件。转向计数示例使用以下方法。

```lua
local turns = {}
return {
    OnLineTurn = function(ctx, e)
        turns[#turns + 1] = { time = e.time, sequence = e.sequence }
    end,
    OnRespawn = function(ctx, e)
        local kept = {}
        for _, turn in ipairs(turns) do
            if turn.time <= e.resumeTime and turn.sequence <= e.cutSequence then
                kept[#kept + 1] = turn
            end
        end
        turns = kept
    end,
}
```

局部变量、实例字段、随机数序列以及普通未动画化属性的赋值都会保留。线条快照和动画采样会恢复各自控制的属性。需要覆盖时请在 OnRespawn 中重新赋值。引擎会重新检查接触状态，不会制造额外的拾取或转向。再次点击只会继续运行。暂停、等待音频、恢复、等待输入及结束后均不执行 Update。

## 语言和限制

脚本运行在受限的 Lua 环境中。提供 `assert`、`error`、`ipairs`、`type`、`tonumber`、`tostring`、`string.len/lower/upper` 和 `math.pi/sin/cos/tan/abs/sqrt/floor/ceil/rad/deg/min/max/clamp/lerp/smoothstep/random`。三角函数使用弧度。随机数范围为 [0, 1)，每个挂载实例有独立序列。没有文件、网络、系统、模块加载、动态代码加载、调试、原始表访问、协程、Unity 对象或反射接口。本原型不支持动态创建、删除对象或直接访问其他实例的 Lua 状态。

| 项目 | 限制 |
| --- | --- |
| 启用的源码 | 每个资源 64 KiB UTF-8，合计 512 KiB |
| 实例和属性 | 最多 128 个启用的挂载实例，每个资源最多 128 个属性 |
| Lua 指令 | 每次调用 10,000 条，每步共 200,000 条，按 500 条一组计费 |
| 宿主调用 | 每步 16,384 次宿主调用、256 条命令、512 个事件，每个回调最多修改 256 个不同的对象属性 |
| 输出 | 每帧 64 条绘制命令，每秒 20 条日志，保留最近 128 条消息 |

配置、语法或初始化错误会阻止进入试玩。普通回调出错时会丢弃本次尚未提交的修改、命令和绘制，并停用发生错误的挂载实例，其他实例继续运行。请在诊断面板查看错误和可用的行号。累计四次回调错误或耗尽共享预算会停止试玩。更正源码后重新开始。**此环境无法强制限制堆内存和实际执行时间。** 请避免生成超大字符串、嵌套过深的源码或无限增长的表，仅用于可信的本地试玩。
