# Lua 辅助函数与数值类型

[Lua API](README.md) / [创作指南](../README.md)

本页列出 0.5 试玩环境内置的全部辅助函数。调用库函数时使用点号。`?` 表示可选参数或可能为空的结果。数值输入必须有限。向量、颜色、四元数和插值参数使用单精度分量，范围为 ±1,000,000。

## 基本函数

| 签名 | 结果 | 行为 |
|---|---|---|
| `assert(value, message?)` | `value` | 首个参数为真值时返回该参数，否则使回调报错。可选消息最多 512 个 UTF-16 单元。 |
| `error(message)` | `never` | 以最多 512 个 UTF-16 单元的字符串报错。详见[错误处理](Limits.md)。 |
| `ipairs(list)` | `iterator` | 从下标 1 连续遍历，遇到首个 `nil` 停止。使用 `for i, v in ipairs(list) do … end`。命名字段请直接访问。 |
| `type(value)` | `string` | 返回小写运行时类型，如 `"number"`、`"table"`、`"function"` 或 `"nil"`。向量也是表。 |
| `tonumber(value)` | `number?` | 接受数值或最多 128 个 UTF-16 单元的数字字符串。小数点用句点。非法数字字符串返回 `nil`，其他参数类型报错。 |
| `tostring(value)` | `string` | 转换有限数值、长度受限的字符串、布尔值或 `nil`。对象句柄应传入 `obj.name` 或 `obj.id`。 |
| `string.len(text)` | `int` | 统计 UTF-16 单元数，最多 4,096。一个增补字符可能占两个单元。 |
| `string.lower(text)` | `string` | 与语言设置无关的小写转换。输入最多 4,096 个 UTF-16 单元。 |
| `string.upper(text)` | `string` | 与语言设置无关的大写转换。输入最多 4,096 个 UTF-16 单元。 |

可以使用 Lua 控制流、局部函数、表和算术运算。追加元素可写成 `list[#list + 1] = value`。环境不提供 `pairs`、`print`、`require`、`table.insert`、通用字符串格式化、系统库或直接的 Unity 调用。输出诊断信息请使用 `ctx.log`。

## 数学

| 表达式 | 结果 | 行为 |
|---|---|---|
| `math.pi` | `number` | 圆周率。一整圈为 `2 * math.pi` 弧度。 |
| `math.sin(x)` | `number` | 正弦，输入为弧度。 |
| `math.cos(x)` | `number` | 余弦，输入为弧度。 |
| `math.tan(x)` | `number` | 正切，输入为弧度。避开 π/2 的奇数倍。 |
| `math.rad(degrees)` | `number` | 角度转弧度。 |
| `math.deg(radians)` | `number` | 弧度转角度。 |
| `math.abs(x)` | `number` | 绝对值。 |
| `math.sqrt(x)` | `number` | 平方根。输入应为非负数，避免产生非有限值。 |
| `math.floor(x)` | `number` | 向下取整。 |
| `math.ceil(x)` | `number` | 向上取整。 |
| `math.min(a, b)` | `number` | 两个数中较小的数。 |
| `math.max(a, b)` | `number` | 两个数中较大的数。 |
| `math.clamp(x, low, high)` | `number` | 将数值限制在闭区间内。下界不得高于上界。 |
| `math.lerp(a, b, t)` | `number` | 从 a 线性插值到 b，将 t 限制在 0–1。 |
| `math.smoothstep(a, b, t)` | `number` | 使用两端斜率为零的三次曲线，从 a 插值到 b。将 t 限制在 0–1。 |
| `math.random()` | `number` | 本实例随机序列的下一个值，包含 0，不包含 1。不接受范围或种子选项。复活继续使用原序列，重新开始按挂载顺序创建新序列。 |

一秒周期的脉冲可使用 `0.5 + 0.5 * math.sin(2 * math.pi * ctx.time)`。模拟掷骰子可使用 `1 + math.floor(6 * math.random())`。`OnRender` 中的随机调用也会推进游戏逻辑使用的同一个随机序列。

## 向量、旋转与颜色

| 表达式 | 结果 | 行为 |
|---|---|---|
| `Vector3(x, y, z)` | `Vector3` | 创建包含 `x`、`y`、`z` 的向量。对于向量 a、b 和标量 n，支持 `a + b`、`a - b`、`-a`、`a * n`、`n * a` 及 `a / n`。避免除以零。 |
| `v.magnitude` | `number` | 向量长度。 |
| `v.normalized` | `Vector3` | 单位方向。极短向量返回零向量。 |
| `Vector3.lerp(a, b, t)` | `Vector3` | 在两个向量间插值，将 t 限制在 0–1。 |
| `Vector3.dot(a, b)` | `number` | 点积。对于单位向量，结果为夹角余弦值。 |
| `Vector3.cross(a, b)` | `Vector3` | 垂直于两个输入的向量。交换输入顺序会反转方向。 |
| `Quaternion.euler(angles)` | `Quaternion` | 将以**度**为单位的欧拉角向量转换为包含 `x`、`y`、`z` 和 `w` 的四元数。 |
| `Quaternion.slerp(a, b, t)` | `Quaternion` | 在两个旋转间进行球面插值，将 t 限制在 0–1。输入自动归一化，接近零的四元数会被拒绝。 |
| `Color(r, g, b, a?)` | `Color` | 包含 `r`、`g`、`b` 和 `a` 的 RGBA 表。透明度默认为 1。普通通道使用 0–1。目标允许时 HDR 值可以高于 1。 |

先修改副本，再将整个值赋回。例如，在网格对象的可写回调中读取 `local p = ctx.owner.transform.localPosition`，执行 `p.y = 2`，最后执行 `ctx.owner.transform.localPosition = p`。只修改临时向量不会改变对象。
