# 数学

[全部节点](README.md) | [端口类型与默认值](../Types.md) | [编译结果](../Performance.md)

公式使用 HLSL 风格伪代码。展开示例可查看包含转换节点在内的完整连线及实际指令。结果取决于连线与常量。

[加法](#add) / [减法](#subtract) / [乘法](#multiply) / [除法](#divide) / [一减](#oneMinus) / [取负](#negate) / [绝对值](#absolute) / [符号](#sign) / [幂](#power) / [四次方](#fourthPower) / [平方根](#squareRoot) / [倒数](#reciprocal) / [指数（底数 2）](#exp2) / [对数（底数 2）](#log2) / [向下取整](#floor) / [向上取整](#ceiling) / [四舍五入](#round) / [截断](#truncate) / [小数部分](#fraction) / [余数](#remainder)

<a id="add"></a>

## 加法

`add` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

对应分量相加。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | A | `a` | 动态 | `0` |
| 输入 | B | `b` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

为原有的自发光叠加亮色。标量会让三个通道增加相同数值。

**着色器等效表达式**

```hlsl
out = A + B
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 加法 / A
- UV / V → 加法 / B
- 加法 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SWZ  R1, UV0  aux=1  [coord]
002  ADD  R0, R0, R1  aux=0  [node]
Metallic = R0
```

</details>

[减法](Math.md#subtract) | [乘法](Math.md#multiply) | [索引](README.md)

<a id="subtract"></a>

## 减法

`subtract` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

计算带符号的差值。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | A | `a` | 动态 | `0` |
| 输入 | B | `b` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

从 UV 减去 (0.5, 0.5) 可将原点移到中心。交换 A 和 B 可反转方向。

**着色器等效表达式**

```hlsl
out = A - B
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 减法 / A
- UV / V → 减法 / B
- 减法 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SWZ  R1, UV0  aux=1  [coord]
002  SUB  R0, R0, R1  aux=0  [node]
Metallic = R0
```

</details>

[加法](Math.md#add) | [绝对值](Math.md#absolute) | [索引](README.md)

<a id="multiply"></a>

## 乘法

`multiply` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

对应分量相乘。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | A | `a` | 动态 | `0` |
| 输入 | B | `b` | 动态 | `1` |
| 输出 | 输出 | `out` | 动态 | — |

RGB 乘以遮罩可使颜色变暗。若要求乘积之和，请先将颜色转成数值向量再用点乘。

**着色器等效表达式**

```hlsl
out = A * B
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 乘法 / A
- UV / V → 乘法 / B
- 乘法 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SWZ  R1, UV0  aux=1  [coord]
002  MUL  R0, R0, R1  aux=0  [node]
Metallic = R0
```

</details>

[除法](Math.md#divide) | [点积](Vector.md#dot) | [索引](README.md)

<a id="divide"></a>

## 除法

`divide` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

逐分量相除，除数为零时对应分量返回零。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | A | `a` | 动态 | `0` |
| 输入 | B | `b` | 动态 | `1` |
| 输出 | 输出 | `out` | 动态 | — |

视空间深度除以 10 后，在十个单位处达到 1。用最大值约束过小的正分母可避免尖峰。

**着色器等效表达式**

```hlsl
out = safeDiv(A, B)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 除法 / A
- UV / V → 除法 / B
- 除法 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SWZ  R1, UV0  aux=1  [coord]
002  DIV  R0, R0, R1  aux=0  [node]
Metallic = R0
```

</details>

[倒数](Math.md#reciprocal) | [重新映射](Range.md#remap) | [索引](README.md)

<a id="oneMinus"></a>

## 一减

`oneMinus` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

以中点为中心反转 0～1 遮罩。

![一减](/media/shader-graph/oneMinus.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

0.2 变为 0.8。超过 1 的值会变为负数。要限定范围，可先限制到 0～1。

**着色器等效表达式**

```hlsl
out = 1 - In
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 一减 / 输入
- 一减 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SUB  R0, One, R0  aux=0  [node]
Metallic = R0
```

</details>

[取负](Math.md#negate) | [减法](Math.md#subtract) | [索引](README.md)

<a id="negate"></a>

## 取负

`negate` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

反转各分量的符号。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

对平移速度取负可反向运动，零保持不变。

**着色器等效表达式**

```hlsl
out = -In
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 取负 / 输入
- 取负 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  NEG  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[一减](Math.md#oneMinus) | [绝对值](Math.md#absolute) | [索引](README.md)

<a id="absolute"></a>

## 绝对值

`absolute` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

分别取各分量的绝对值。

![绝对值](/media/shader-graph/absolute.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

U 减去 0.5 后取绝对值，得到以中心为轴的对称渐变。

**着色器等效表达式**

```hlsl
out = abs(In)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 绝对值 / 输入
- 绝对值 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  ABS  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[符号](Math.md#sign) | [减法](Math.md#subtract) | [索引](README.md)

<a id="sign"></a>

## 符号

`sign` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

各分量分别返回 −1、0 或 +1。

![符号](/media/shader-graph/sign.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

可根据居中坐标选择方向。正中心返回零。

**着色器等效表达式**

```hlsl
out = sign(In)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 符号 / 输入
- 符号 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SIGN  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[绝对值](Math.md#absolute) | [阶跃](Range.md#step) | [索引](README.md)

<a id="power"></a>

## 幂

`power` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

底数各分量使用同一标量指数。

![幂](/media/shader-graph/power.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 底数 | `a` | 动态 | `0` |
| 输入 | 指数 | `b` | 浮点数 | `2` |
| 输出 | 输出 | `out` | 动态 | — |

指数大于 1 可收窄遮罩。只要指数非零，负底数即使遇到整数指数也返回零。

**着色器等效表达式**

```hlsl
out = exponent == 0 ? 1 : (base <= 0 ? 0 : pow(base, exponent))
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 幂 / 底数
- 幂 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  POWI  R0, R0, 2  aux=0  [node]
Metallic = R0
```

</details>

[四次方](Math.md#fourthPower) | [平方根](Math.md#squareRoot) | [索引](README.md)

<a id="fourthPower"></a>

## 四次方

`fourthPower` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

连续平方两次，负值也会产生正结果。

![四次方](/media/shader-graph/fourthPower.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

输入 −0.5 时结果为 0.0625。接在波形之后可收窄波峰。

**着色器等效表达式**

```hlsl
out = (In * In) * (In * In)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 四次方 / 输入
- 四次方 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  POW4  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[幂](Math.md#power) | [0～1 波形](Procedural.md#wave01) | [索引](README.md)

<a id="squareRoot"></a>

## 平方根

`squareRoot` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

计算非负平方根。

![平方根](/media/shader-graph/squareRoot.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

遮罩值 0.25 变为 0.5。负值变为零。

**着色器等效表达式**

```hlsl
out = sqrt(max(0, In))
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 平方根 / 输入
- 平方根 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SQRT  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[幂](Math.md#power) | [绝对值](Math.md#absolute) | [索引](README.md)

<a id="reciprocal"></a>

## 倒数

`reciprocal` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

逐分量取倒数。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

可将正的重复次数转换为单格大小。输入恰好为零时返回零。

**着色器等效表达式**

```hlsl
out = safeDiv(1, In)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 倒数 / 输入
- 倒数 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  DIV  R0, One, R0  aux=0  [node]
Metallic = R0
```

</details>

[除法](Math.md#divide) | [最大值](Range.md#maximum) | [索引](README.md)

<a id="exp2"></a>

## 指数（底数 2）

`exp2` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

计算 2 的各输入分量次幂，结果受虚拟机数值范围限制。

![指数（底数 2）](/media/shader-graph/exp2.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

将自发光乘以该结果。输入 1 时亮度翻倍，−1 时亮度减半。

**着色器等效表达式**

```hlsl
out = In < -126 ? 0 : exp2(min(20, In))
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 指数（底数 2） / 输入
- 指数（底数 2） / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  EXP2  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[对数（底数 2）](Math.md#log2) | [乘法](Math.md#multiply) | [索引](README.md)

<a id="log2"></a>

## 对数（底数 2）

`log2` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

计算以 2 为底的对数。

![对数（底数 2）](/media/shader-graph/log2.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

8 对应 3。零和负数返回 −126。显示前可根据需要设置下限。

**着色器等效表达式**

```hlsl
out = log2(max(In, exp2(-126)))
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 对数（底数 2） / 输入
- 对数（底数 2） / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  LOG2  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[指数（底数 2）](Math.md#exp2) | [最大值](Range.md#maximum) | [索引](README.md)

<a id="floor"></a>

## 向下取整

`floor` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

向负无穷取整。

![向下取整](/media/shader-graph/floor.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

对缩放后的 UV 向下取整可得到整数格编号。−1.2 变为 −2。

**着色器等效表达式**

```hlsl
out = floor(In)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 向下取整 / 输入
- 向下取整 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  FLOOR  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[向上取整](Math.md#ceiling) | [小数部分](Math.md#fraction) | [索引](README.md)

<a id="ceiling"></a>

## 向上取整

`ceiling` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

向正无穷取整。

![向上取整](/media/shader-graph/ceiling.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

可得到下一个网格边界。−1.2 变为 −1，1.2 变为 2。

**着色器等效表达式**

```hlsl
out = ceil(In)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 向上取整 / 输入
- 向上取整 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  CEIL  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[向下取整](Math.md#floor) | [截断](Math.md#truncate) | [索引](README.md)

<a id="round"></a>

## 四舍五入

`round` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

取最接近的整数，恰好居中时取偶数。

![四舍五入](/media/shader-graph/round.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

1.5 和 2.5 都得到 2。帧序号不能提前变化时请用向下取整。

**着色器等效表达式**

```hlsl
out = round(In)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 四舍五入 / 输入
- 四舍五入 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  ROUND  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[向下取整](Math.md#floor) | [截断](Math.md#truncate) | [索引](README.md)

<a id="truncate"></a>

## 截断

`truncate` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

向零截断小数部分。

![截断](/media/shader-graph/truncate.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

−1.9 变为 −1。向下取整会得到前一个格子 −2。

**着色器等效表达式**

```hlsl
out = trunc(In)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 截断 / 输入
- 截断 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  TRUNC  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[向下取整](Math.md#floor) | [余数](Math.md#remainder) | [索引](README.md)

<a id="fraction"></a>

## 小数部分

`fraction` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

将坐标循环映射到左闭右开区间 [0, 1)。

![小数部分](/media/shader-graph/fraction.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

−0.2 的结果为 0.8。对秒数取小数部分可得到每秒重复一次的渐变。

**着色器等效表达式**

```hlsl
out = In - floor(In)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 小数部分 / 输入
- 小数部分 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  FRAC  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[向下取整](Math.md#floor) | [余数](Math.md#remainder) | [索引](README.md)

<a id="remainder"></a>

## 余数

`remainder` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

余数的符号与被除数相同。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | A | `a` | 动态 | `0` |
| 输入 | B | `b` | 动态 | `1` |
| 输出 | 输出 | `out` | 动态 | — |

−5 除以 2 余 −1。除数为零或商的绝对值达到 8,388,608 时返回零。

**着色器等效表达式**

```hlsl
out = safeFmod(A, B)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 余数 / A
- UV / V → 余数 / B
- 余数 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SWZ  R1, UV0  aux=1  [coord]
002  REM  R0, R0, R1  aux=0  [node]
Metallic = R0
```

</details>

[小数部分](Math.md#fraction) | [截断](Math.md#truncate) | [索引](README.md)
