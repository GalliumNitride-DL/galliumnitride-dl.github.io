# 游戏命令与画面绘制

[Lua API](README.md) / [创作指南](../README.md)

本页方法都使用冒号调用。`?` 表示可省略的末尾参数。线条、触发器或发射器参数需要**对象句柄**，例如 `ctx.props.runner` 或 `e.line`。不能传入 `e.line.line` 这样的组件、名称或字符串 ID。

## 游戏命令

| 签名 | 返回值 | 参数与效果 |
|---|---|---|
| `ctx.actions:broadcast(channel, line?)` | `bool` | 传入当前挂载实例已声明的广播输出字符串，最多 256 个 UTF-16 单元，需完全匹配。可传入或省略线条句柄。匹配的输入收到 `OnBroadcast`，监听轨道以发送时间为起点。 |
| `ctx.actions:requestTurn(line)` | `bool` | 请求线条正常转向。存活、接地、可控且未冻结时立即转向。存活且未冻结的线条最多缓存请求 0.08 关卡秒。通过来源为 `Script` 的 `OnLineTurn` 确认成功。 |
| `ctx.actions:jump(line, velocity)` | `bool` | 在线条世界 Y 轴速度上增加 −10,000 至 10,000 范围内的数值，单位为世界单位每秒。正值向上。死亡或冻结的线条忽略该冲量。 |
| `ctx.actions:teleport(line, position)` | `bool` | 将存活线条移动到 `Vector3` 表示的世界绝对位置并重设运动锚点。可在 `OnTeleport` 读取前后位置。 |
| `ctx.actions:emit(emitter, count)` | `bool` | 在粒子系统对象上排队爆发 1–256 个粒子，只接受整数。发射器和模拟预算可能限制实际可见数量。 |
| `ctx.actions:complete()` | `bool` | 以 `Completed` 结束。首个结束结果生效，并清除剩余队列。 |
| `ctx.actions:fail()` | `bool` | 以 `Failed` 结束，原因为 `Custom`。主动失败会禁用常规重试，编辑器试玩仍允许跳转到可用皇冠。 |

### 如何判断命令是否成功？

`true` 表示接受请求并放入当前回调的队列。回调成功后才会提交。执行时仍可能因游戏状态而无法生效。每次推进步按顺序执行一次命令队列。
`false` 表示未排队。包括 `OnLoad`、`OnRestart`、`OnRespawn`，以及在其他可写回调中游戏不接受操作的时段。`OnGameStart` 和 `OnContinue` 可以为下一个推进步排队。
从只读回调发送命令会报错。在允许排队时，句柄无效、频道未声明或参数越界也会报错。回调出错会丢弃本次排队的命令。见[错误处理](Limits.md)。

开桥触发器可声明键为 `open`、值为 `Bridge.Open` 的广播输出。在 `OnTrigger` 中调用 `ctx.actions:broadcast(ctx.props.open, e.line)`。接收脚本需单独声明指向 `Bridge.Open` 的**广播输入**。动画轨道可以直接监听。

## 画面绘制

仅 `OnRender(ctx, frame)` 提供 `ctx.draw`。合成画面左上角为 `(0, 0)`，右下角为 `(1, 1)`。以画面比例指定的坐标和尺寸均须在 0–1 范围内。叠加层裁剪超出边缘的部分，保留绘制顺序，不拦截输入。要绘制正方形，可使用 `frame.aspect`。例如高度取 `0.1`，宽度取 `0.1 / frame.aspect`。

| 签名 | 返回值 | 参数与效果 |
|---|---|---|
| `ctx.draw:rect(x, y, width, height, color?)` | `bool` | 从左上角开始填充矩形，宽高为画面比例。任一维为零时不会显示。 |
| `ctx.draw:line(x1, y1, x2, y2, color?, thickness?)` | `bool` | 连接两个端点。线宽为 1–16 个界面单位，默认 2。 |
| `ctx.draw:text(x, y, text, color?, size?)` | `bool` | 以左上角为锚点绘制纯文本，最多 256 个 UTF-16 单元。字号为 8–64 个界面单位，默认 16。不解析富文本。 |

颜色可以是[颜色值](Helpers.md)或 `"#39DFF4"`、`"#39DFF480"` 等十六进制字符串。省略或传入 `nil` 时为白色。绘制成功返回 `true`。所有挂载实例每帧共享 64 条绘制命令。重绘缓存画面时不一定再次运行 Lua。请在绘制回调之外维护模拟状态。[试用画面计数器](Examples.md)。
