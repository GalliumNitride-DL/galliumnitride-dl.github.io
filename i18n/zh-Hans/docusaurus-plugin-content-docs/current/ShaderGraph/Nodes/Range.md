# 范围

[全部节点](README.md) | [端口类型与默认值](../Types.md) | [编译结果](../Performance.md)

公式使用 HLSL 风格伪代码。展开示例可查看包含转换节点在内的完整连线及实际指令。结果取决于连线与常量。

[最小值](#minimum) / [最大值](#maximum) / [限制范围](#clamp) / [限制到 0～1](#saturate) / [线性插值](#lerp) / [阶跃](#step) / [平滑阶跃](#smoothstep) / [重新映射](#remap)

<a id="minimum"></a>

## 最小值

`minimum` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

逐分量取较小值。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | A | `a` | 动态 | `0` |
| 输入 | B | `b` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

对于黑底白色遮罩，可保留交集。使用常数 B 可设置上限。

**着色器等效表达式**

```hlsl
out = min(A, B)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 最小值 / A
- UV / V → 最小值 / B
- 最小值 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SWZ  R1, UV0  aux=1  [coord]
002  MIN  R0, R0, R1  aux=0  [node]
Metallic = R0
```

</details>

[最大值](Range.md#maximum) | [限制范围](Range.md#clamp) | [索引](README.md)

<a id="maximum"></a>

## 最大值

`maximum` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

逐分量取较大值。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | A | `a` | 动态 | `0` |
| 输入 | B | `b` | 动态 | `1` |
| 输出 | 输出 | `out` | 动态 | — |

合并两个遮罩且不累加重叠区域的亮度。使用常数 B 可设置下限。

**着色器等效表达式**

```hlsl
out = max(A, B)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 最大值 / A
- UV / V → 最大值 / B
- 最大值 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SWZ  R1, UV0  aux=1  [coord]
002  MAX  R0, R0, R1  aux=0  [node]
Metallic = R0
```

</details>

[最小值](Range.md#minimum) | [限制范围](Range.md#clamp) | [索引](README.md)

<a id="clamp"></a>

## 限制范围

`clamp` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

将数值限制在两个端点之间，反向端点会自动排序。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输入 | 最小 | `b` | 动态 | `0` |
| 输入 | 最大 | `c` | 动态 | `1` |
| 输出 | 输出 | `out` | 动态 | — |

可将变化的透明度保持在 0.2～0.8。交换端点不会反转渐变。

**着色器等效表达式**

```hlsl
out = clamp(In, min(lo, hi), max(lo, hi))
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 限制范围 / 输入
- 限制范围 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SAT  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[限制到 0～1](Range.md#saturate) | [重新映射](Range.md#remap) | [索引](README.md)

<a id="saturate"></a>

## 限制到 0～1

`saturate` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

逐分量限制到 [0, 1]。

![限制到 0～1](/media/shader-graph/saturate.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

将视空间深度除以淡化距离，再限制到 0～1 后送入线性插值，可防止超出终点。

**着色器等效表达式**

```hlsl
out = saturate(In)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 限制到 0～1 / 输入
- 限制到 0～1 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SAT  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[限制范围](Range.md#clamp) | [一减](Math.md#oneMinus) | [索引](README.md)

<a id="lerp"></a>

## 线性插值

`lerp` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

通过标量或对应宽度的数值遮罩混合 A 与 B。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | A | `a` | 动态 | `0` |
| 输入 | B | `b` | 动态 | `1` |
| 输入 | T | `c` | 动态 | `0.5` |
| 输出 | 输出 | `out` | 动态 | — |

T 为 1.5 时会越过 B。渐变节点会限制插值因子。要逐通道混合 RGB 请使用三维数值向量。

**着色器等效表达式**

```hlsl
out = A + (B - A) * T
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 线性插值 / B = `0.75`
- UV / U → 线性插值 / T
- 线性插值 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  LERP_RIR  R0, Zero, 0.75, R0  aux=0  [node]
Metallic = R0
```

</details>

[渐变](Procedural.md#gradient) | [平滑阶跃](Range.md#smoothstep) | [索引](README.md)

<a id="step"></a>

## 阶跃

`step` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

在阈值处从 0 切换到 1。

![阶跃](/media/shader-graph/step.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 边缘 | `a` | 动态 | `0.5` |
| 输入 | 输入 | `b` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

第一个端口是阈值。阈值为 0.5 时，输入恰好为 0.5 也返回 1。柔和边界可使用平滑阶跃。

**着色器等效表达式**

```hlsl
out = In >= Edge ? 1 : 0
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 阶跃 / 输入
- 阶跃 / 输出 → 输出 / 金属度

```text
CPU uniforms
K0 = (0.5, 0.5, 0.5, 0.5)

Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  STEP  R0, K0, R0  aux=0  [node]
Metallic = R0
```

</details>

[平滑阶跃](Range.md#smoothstep) | [比较](Logic.md#compare) | [索引](README.md)

<a id="smoothstep"></a>

## 平滑阶跃

`smoothstep` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

以两端切线水平的三次曲线完成平滑过渡。

![平滑阶跃](/media/shader-graph/smoothstep.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输入 | 最小 | `b` | 动态 | `0` |
| 输入 | 最大 | `c` | 动态 | `1` |
| 输出 | 输出 | `out` | 动态 | — |

端口依次为输入、最小值、最大值。上下限相等或降序时在最小值处阶跃。反向渐变请接一减。

**着色器等效表达式**

```hlsl
out = hi <= lo ? step(lo, In) : smoothstep(lo, hi, In)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 平滑阶跃 / 输入
- 平滑阶跃 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SMOOTH01  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[阶跃](Range.md#step) | [导数宽度](Derivative.md#fwidth) | [索引](README.md)

<a id="remap"></a>

## 重新映射

`remap` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

将标量或各向量分量从一个区间映射到另一个区间。

![重新映射](/media/shader-graph/remap.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输入 | 输入范围 | `from` | 二维向量 | `(0, 1)` |
| 输入 | 输出范围 | `to` | 二维向量 | `(-1, 1)` |
| 输出 | 输出 | `out` | 动态 | — |

默认将 0、0.5、1 映射到 −1、0、1。区间外会继续外推。反向输出端点可翻转映射。输入端点相同时返回第一个输出端点。

**着色器等效表达式**

```hlsl
out = to.x + safeDiv(In - from.x, from.y - from.x) * (to.y - to.x)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 重新映射 / 输入
- 重新映射 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  MAD_RII  R0, R0, 2, -1  aux=0  [node]
Metallic = R0
```

</details>

[限制到 0～1](Range.md#saturate) | [线性插值](Range.md#lerp) | [索引](README.md)
