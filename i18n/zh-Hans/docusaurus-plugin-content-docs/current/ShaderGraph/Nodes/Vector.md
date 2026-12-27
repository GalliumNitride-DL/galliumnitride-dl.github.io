# 向量

[全部节点](README.md) | [端口类型与默认值](../Types.md) | [编译结果](../Performance.md)

公式使用 HLSL 风格伪代码。展开示例可查看包含转换节点在内的完整连线及实际指令。结果取决于连线与常量。

[拆分](#split) / [合并](#combine) / [点积](#dot) / [叉积](#cross) / [长度](#length) / [距离](#distance) / [归一化](#normalize)

<a id="split"></a>

## 拆分

`split` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

将输入的各分量分别作为标量读出。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | 需要连线 |
| 输出 | X | `x` | 浮点数 | — |
| 输出 | Y | `y` | 浮点数 | — |
| 输出 | Z | `z` | 浮点数 | — |
| 输出 | W | `w` | 浮点数 | — |

二维向量只能读取 X、Y。连接 Z 或 W 会编译失败。读取 Alpha 时请使用四分量输入。

**着色器等效表达式**

```hlsl
x = In.x, y = In.y, z = In.z, w = In.w
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 顶点色 / RGBA → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, VertexColor  aux=0  [node]
Metallic = R0
```

</details>

[合并](Vector.md#combine) | [颜色转向量](Color.md#asVector) | [索引](README.md)

<a id="combine"></a>

## 合并

`combine` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

将独立标量组合成向量或 RGB 颜色。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | X | `x` | 浮点数 | `0` |
| 输入 | Y | `y` | 浮点数 | `0` |
| 输入 | Z | `z` | 浮点数 | `0` |
| 输入 | W | `w` | 浮点数 | `0` |
| 输出 | XY | `xy` | 二维向量 | — |
| 输出 | XYZ | `xyz` | 三维向量 | — |
| 输出 | XYZW | `out` | 四维向量 | — |
| 输出 | RGB | `rgb` | 颜色 | — |

XY 可作 UV，XYZ 可作方向，RGB 可作颜色。求值时会跳过该输出没有用到的分量。

**着色器等效表达式**

```hlsl
v = float4(X, Y, Z, W)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 合并 / Z = `0.5`
- UV / U → 合并 / X
- UV / V → 合并 / Y
- 合并 / XY → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=260  [node]
001  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[拆分](Vector.md#split) | [向量转颜色](Color.md#asColor) | [索引](README.md)

<a id="dot"></a>

## 点积

`dot` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

把对应分量的乘积相加，得到标量。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | A | `a` | 数值向量或标量¹ | 需要连线 |
| 输入 | B | `b` | 数值向量或标量¹ | 需要连线 |
| 输出 | 输出 | `out` | 浮点数 | — |

¹ 至少一个输入为向量，两个向量的宽度必须一致。

两个单位方向相同时得到 1，垂直时得到 0。若一端为标量，会扩展到另一端向量的宽度。

**着色器等效表达式**

```hlsl
out = dot(A, B)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 世界空间法线 / 输出 → 点积 / A
- 视线方向 / 输出 → 点积 / B
- 点积 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  1 instructions
000  DOT  R0, NormalWS, ViewWS  aux=3  [node]
Metallic = R0
```

</details>

[归一化](Vector.md#normalize) | [叉积](Vector.md#cross) | [索引](README.md)

<a id="cross"></a>

## 叉积

`cross` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

返回垂直的三维向量，长度与两向量张成的面积成正比。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | A | `a` | 三维向量 | 需要连线 |
| 输入 | B | `b` | 三维向量 | 需要连线 |
| 输出 | 输出 | `out` | 三维向量 | — |

交换输入可反转方向。平行输入得到零向量。用作轴之前请先归一化。

**着色器等效表达式**

```hlsl
out = cross(A, B)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 世界空间法线 / 输出 → 叉积 / A
- 视线方向 / 输出 → 叉积 / B
- 叉积 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  CROSS  R0, NormalWS, ViewWS  aux=0  [node]
001  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[点积](Vector.md#dot) | [归一化](Vector.md#normalize) | [索引](README.md)

<a id="length"></a>

## 长度

`length` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

计算数值向量的长度。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 数值向量 | 需要连线 |
| 输出 | 输出 | `out` | 浮点数 | — |

UV 减去 (0.5, 0.5) 后求长度可得到径向渐变。再乘以 8 并取小数部分可得到同心圆。标量请使用绝对值。

**着色器等效表达式**

```hlsl
out = length(In)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 世界空间法线 / 输出 → 长度 / 输入
- 长度 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  1 instructions
000  LENGTH  R0, NormalWS  aux=3  [node]
Metallic = R0
```

</details>

[距离](Vector.md#distance) | [归一化](Vector.md#normalize) | [索引](README.md)

<a id="distance"></a>

## 距离

`distance` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

计算两个数值向量之间的直线距离。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | A | `a` | 数值向量或标量¹ | 需要连线 |
| 输入 | B | `b` | 数值向量或标量¹ | 需要连线 |
| 输出 | 输出 | `out` | 浮点数 | — |

¹ 至少一个输入为向量，两个向量的宽度必须一致。

两端均使用世界坐标即可得到世界单位的距离。标量会扩展为与另一端相同宽度的向量。

**着色器等效表达式**

```hlsl
out = length(A - B)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 世界空间法线 / 输出 → 距离 / A
- 视线方向 / 输出 → 距离 / B
- 距离 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  1 instructions
000  DISTANCE  R0, NormalWS, ViewWS  aux=3  [node]
Metallic = R0
```

</details>

[长度](Vector.md#length) | [减法](Math.md#subtract) | [索引](README.md)

<a id="normalize"></a>

## 归一化

`normalize` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

保持方向，将非零向量的长度变为 1。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 数值向量 | 需要连线 |
| 输出 | 输出 | `out` | 数值向量 | — |

零向量仍为零。输入应为数值向量。RGB 请先转为向量再归一化。

**着色器等效表达式**

```hlsl
out = safeNormalize(In)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 世界空间法线 / 输出 → 归一化 / 输入
- 归一化 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  NORMALIZE  R0, NormalWS  aux=3  [node]
001  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[长度](Vector.md#length) | [点积](Vector.md#dot) | [索引](README.md)
