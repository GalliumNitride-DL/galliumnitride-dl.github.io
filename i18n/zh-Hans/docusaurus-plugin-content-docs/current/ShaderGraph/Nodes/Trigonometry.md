# 三角函数

[全部节点](README.md) | [端口类型与默认值](../Types.md) | [编译结果](../Performance.md)

公式使用 HLSL 风格伪代码。展开示例可查看包含转换节点在内的完整连线及实际指令。结果取决于连线与常量。

[正弦](#sine) / [余弦](#cosine) / [反正弦](#arcsine) / [反余弦](#arccosine) / [双参数反正切](#atan2)

<a id="sine"></a>

## 正弦

`sine` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

计算弧度角的正弦。

![正弦](/media/shader-graph/sine.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

关卡时间乘以 6.283185 后，每秒循环一次。范围为 −1 到 1。

**着色器等效表达式**

```hlsl
out = sin(In)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 正弦 / 输入
- 正弦 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SIN  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[余弦](Trigonometry.md#cosine) | [0～1 波形](Procedural.md#wave01) | [索引](README.md)

<a id="cosine"></a>

## 余弦

`cosine` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

计算弧度角的余弦。

![余弦](/media/shader-graph/cosine.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

余弦从 1 开始。合并同一角度的余弦和正弦可描出圆形轨迹。

**着色器等效表达式**

```hlsl
out = cos(In)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 余弦 / 输入
- 余弦 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  COS  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[正弦](Trigonometry.md#sine) | [旋转](UV.md#rotate) | [索引](README.md)

<a id="arcsine"></a>

## 反正弦

`arcsine` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

根据正弦值求角度，结果在 [−π/2, π/2] 内。

![反正弦](/media/shader-graph/arcsine.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

输入会被限制到 −1～1。需要完整一周的角度时请用 Atan2。

**着色器等效表达式**

```hlsl
out = asin(clamp(In, -1, 1))
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 反正弦 / 输入
- 反正弦 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  ASIN  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[正弦](Trigonometry.md#sine) | [反余弦](Trigonometry.md#arccosine) | [索引](README.md)

<a id="arccosine"></a>

## 反余弦

`arccosine` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

根据余弦值求 [0, π] 范围的角度。

![反余弦](/media/shader-graph/arccosine.svg)

_横轴为 U，纵轴为原始输出，其余输入均为默认值。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

输入两个单位方向的点积。相反的方向得到 π 弧度。

**着色器等效表达式**

```hlsl
out = acos(clamp(In, -1, 1))
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 反余弦 / 输入
- 反余弦 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  ACOS  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[点积](Vector.md#dot) | [反正弦](Trigonometry.md#arcsine) | [索引](README.md)

<a id="atan2"></a>

## 双参数反正切

`atan2` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

返回绕原点的有符号弧度角。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | Y | `a` | 动态 | `0` |
| 输入 | X | `b` | 动态 | `1` |
| 输出 | 输出 | `out` | 动态 | — |

先接 Y，再接 X。原点返回零。直接映射到颜色时，±π 处会产生接缝。

**着色器等效表达式**

```hlsl
out = Y == 0 ? (X < 0 ? PI : 0) : atan2(Y, X)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 双参数反正切 / Y
- UV / V → 双参数反正切 / X
- 双参数反正切 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SWZ  R1, UV0  aux=1  [coord]
002  ATAN2  R0, R0, R1  aux=0  [node]
Metallic = R0
```

</details>

[极坐标](UV.md#polar) | [旋转](UV.md#rotate) | [索引](README.md)
