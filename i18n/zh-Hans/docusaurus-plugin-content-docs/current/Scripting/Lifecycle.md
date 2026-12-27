# 回调与执行顺序

[Lua API](README.md) / [创作指南](../README.md)

脚本返回一个 Lua 表。键必须是下表中区分大小写的回调名，值必须是 Lua 函数。只需实现用到的回调。辅助函数和状态放在返回表外的 `local` 变量中。DLFC 会忽略回调的返回值。

## 哪些实例会收到事件？

每次派发事件时，先执行场景脚本，再按层级顺序执行对象脚本，父对象先于子对象。同一对象上的挂载顺序可通过拖动调整。已禁用或本次运行中已出错的实例会被跳过。隐藏对象仍可运行脚本逻辑，只有 `OnRender` 检查所属对象是否可见。

**All** 表示已启用、正常运行且实现了相应回调的全部实例。与皇冠无关的对象也能收到皇冠事件。可检查 `e.crown.id` 进行筛选。
**Line**、**Trigger** 和 **Diamond** 事件发送给所有场景脚本，以及挂在所列参与对象上的脚本。仅在属性中引用线条不会让其他对象订阅线条事件。
**Input** 表示声明了匹配广播输入的挂载实例，场景和对象均适用。只需一个输入匹配。

## 回调索引

每个 `e` 都有 `time`（事件发生时的关卡秒数）、`sequence`（事件序号）和 `attempt`（从 1 开始的尝试次数）。事件时间可能早于 `ctx.time`。仅使用该事件列出的字段。`?` 表示可能为 `nil`。`Update` 和 `OnRender` 的第二个参数另有含义。时间和序号的边界见[皇冠复活](Checkpoints.md)。

| 签名 | 数据 | 接收者与含义 |
|---|---|---|
| `OnLoad(ctx, e)` | `playtest:bool` | All。对象句柄和挂载属性已就绪。本机试玩中 `playtest` 为真。在首次点击前执行，重新开始时也会调用。 |
| `OnRestart(ctx, e)` | `—` | All。仅在明确重新开始时调用，此时所有新实例都已加载。 |
| `OnPlayerAction(ctx, e)` | `action:string, requestId:int, origin:string` | All。每次接受 `Start`、`Continue` 或 `Turn` 输入时触发一次。来源为 `Player`。转向请求可能影响多条线，也可能没有线条转向。 |
| `OnGameStart(ctx, e)` | `—` | All。开始输入和首次动画采样后、初始收集检查前调用。从预览开始时不会重放之前的事件。 |
| `OnLineTurn(ctx, e)` | `line:Line, origin:string, requestId:int?, buffered:bool, previousRotation:Vector3, rotation:Vector3, nextWay:Vector3` | Line。成功转向。来源为 `Player`、`Trigger` 或 `Script`，仅玩家转向有请求 ID。`buffered` 表示延迟生效。前后旋转均为世界欧拉角，下一次方向为本地欧拉角，单位为度。 |
| `OnEnterGround(ctx, e)` | `line:Line, position:Vector3` | Line。移动检测从离地变为接地。位置使用世界坐标。 |
| `OnExitGround(ctx, e)` | `line:Line, position:Vector3` | Line。移动检测从接地变为离地。位置使用世界坐标。 |
| `OnTeleport(ctx, e)` | `line:Line, previousPosition:Vector3, position:Vector3` | Line。瞬移前后的世界坐标。瞬移重置接地基准，不会产生落地事件。 |
| `OnLineDie(ctx, e)` | `line:Line, cause:string, fatal:bool` | Line。原因为 `Obstacle`、`Water`、`Air` 或 `Custom`。`fatal` 表示是否结束本次运行。非致命死亡时其他线条仍可继续。 |
| `OnTrigger(ctx, e)` | `trigger:Trigger, line:Line, activation:string` | Trigger 和 Line。每次接受 `Enter`、`Turn` 或 `Exit` 激活时执行一次，原生动作列表为空也有效。回调执行时原生动作已处理。 |
| `OnBroadcast(ctx, e)` | `channel:string, line:Line?, senderId:string, sender:Trigger?` | Input。触发器发送自身 ID 和对象句柄。脚本发送挂载 ID，通常 `sender == nil`。脚本可省略线条。 |
| `OnDiamondPick(ctx, e)` | `diamond:Diamond, line:Line, count:int` | Diamond 和 Line。`count` 为收集后的钻石数。 |
| `OnCheckpointPick(ctx, e)` | `crown:Crown, line:Line, count:int, pickupTime:number, targetTime:number, resumeTime:number?, pending:bool, usedFallback:bool, manualLineData:bool` | All。线条收集皇冠。`count` 为收集后的皇冠数。固定目标时间可能尚未到达。 |
| `OnCheckpointChanged(ctx, e)` | `crown:Crown, count:int, pickupTime:number, targetTime:number, resumeTime:number?, pending:bool, usedFallback:bool, manualLineData:bool` | All。已收集的皇冠到达固定采样时间。检查 `pending` 和 `resumeTime`。这不是再次拾取，不携带线条。 |
| `OnRespawn(ctx, e)` | `crown:Crown, reason:string, previousTime:number, pickupTime:number, targetTime:number, resumeTime:number, cutSequence:int, manualLineData:bool, usedFallback:bool` | All。成功 `Retry` 或 `Jump` 后、首个等待画面前执行一次。可在此修正私有历史记录。 |
| `OnContinue(ctx, e)` | `—` | All。复活后接受继续输入时执行。这次点击不会使线条转向。 |
| `OnPauseChanged(ctx, e)` | `paused:bool` | All。时钟实际暂停或恢复。开始、等待音频及等待继续是独立状态。 |
| `OnFinish(ctx, e)` | `result:string, cause:string?` | All。首次进入结束状态，结果为 `Failed` 或 `Completed`，原因可能为空。试玩结束后仍可跳回皇冠。 |
| `Update(ctx, dt)` | `dt:number` | All。允许操作且模拟向前推进时，每步一次。`dt` 是已乘速度倍率的正关卡秒数。暂停、等待或复活期间不执行。 |
| `OnRender(ctx, frame)` | `aspect:number, state:string` | 可见对象和场景脚本。处理完变更后绘制，也用于初始化及复活。`aspect` 为合成图像宽高比，`state` 为当前阶段。显示缓存绘制结果时可能不再调用。 |
| `OnUnload(ctx, e)` | `—` | All。退出或重新开始前尽可能执行清理。序号为零。已停止的虚拟机可能跳过清理。 |

## 各回调能修改什么？

| 回调 | 世界及可写属性 | 命令 | 画面绘制 |
|---|---|---|---|
| `OnLoad`、`OnRestart`、`OnRespawn` | 可以 | 返回 `false` | 不可 |
| `OnGameStart`、`OnContinue` | 可以 | 排队至下一推进步 | 不可 |
| `OnPauseChanged`、`OnFinish`、`OnUnload` | 不可 | 报错 | 不可 |
| `OnRender` | 不可 | 报错 | 可以 |
| 其余回调 | 可以 | 仅 `ctx.player.canAct` 为真时排队，否则返回 `false` | 不可 |

Lua 局部变量始终可修改。对象本身的限制仍适用，例如线条必须处于运行状态才能修改位置。

## 一次推进步

1. 原生逻辑和动画产生事件及采样值。先派发已排队的事件，若可继续推进，再执行 `Update`。
2. 每个回调成功后提交修改，后续回调可以读到。应用姿态，然后按入队顺序执行一次命令队列。
3. 检查收集物，派发第二批事件。这一批产生的命令等到下一个推进步执行。广播不会递归调用 Lua。
4. 应用剩余修改并准备画面叠加层。脚本广播启动的轨道在下一次动画求值时显示已过时长对应的值。

[命令与绘制](Commands.md) / [属性冲突](Objects.md) / [错误处理](Limits.md)
