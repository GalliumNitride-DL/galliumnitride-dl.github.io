# 程序生成

[全部节点](README.md) | [端口类型与默认值](../Types.md) | [编译结果](../Performance.md)

公式使用 HLSL 风格伪代码。展开示例可查看包含转换节点在内的完整连线及实际指令。结果取决于连线与常量。

[0～1 波形](#wave01) / [渐变](#gradient) / [棋盘格](#checkerboard) / [哈希](#hash) / [值噪声](#noise)

<a id="wave01"></a>

## 0～1 波形

`wave01` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

产生在 0～1 之间变化的移动正弦波。

![以 U 驱动 X，时间为 0.2 秒。](/media/shader-graph/wave01.png)

_以 U 驱动 X，时间为 0.2 秒。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | X | `x` | 浮点数 | `0` |
| 输入 | 时间 | `time` | 浮点数 | 关卡时间 |
| 输入 | 频率 | `frequency` | 浮点数 | `25.132742` |
| 输入 | 速率 | `rate` | 浮点数 | `-3.2` |
| 输出 | 输出 | `out` | 浮点数 | — |

频率单位为弧度每单位，速率为弧度每秒。默认频率在 U 方向产生四个周期。速率设为零可静止。

**着色器等效表达式**

```hlsl
out = 0.5 + 0.5 * sin(X * frequency + time * rate)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 0～1 波形 / X
- 0～1 波形 / 输出 → 输出 / 金属度

```text
CPU uniforms
K0 = (25.1327419, -3.2, 0, 0)

Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  OSC01  R0, R0, LevelSeconds, K0  aux=0  [node]
Metallic = R0
```

</details>

[关卡时间](Input.md#time) | [四次方](Math.md#fourthPower) | [索引](README.md)

<a id="gradient"></a>

## 渐变

`gradient` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

根据限制在 0～1 的因子混合两种颜色。

![以 U 驱动 T，亮度从暗色到青色显示。](/media/shader-graph/gradient.png)

_以 U 驱动 T，亮度从暗色到青色显示。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 起点 | `a` | 颜色 | `(0, 0, 0)` |
| 输入 | 终点 | `b` | 颜色 | `(1, 1, 1)` |
| 输入 | T | `t` | 浮点数 | `0.5` |
| 输出 | 输出 | `out` | 颜色 | — |

将屏幕位置 Y 接到 T 可绘制竖直天空渐变。T 小于零时保持起始色，大于 1 时保持结束色。

**着色器等效表达式**

```hlsl
out = lerp(start, end, saturate(T))
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 渐变 / T
- 渐变 / 输出 → 输出 / 基础颜色

```text
CPU uniforms
K0 = (0, 0, 0, 0)
K1 = (1, 1, 1, 0)

Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SAT  R0, R0  aux=0  [node]
002  LERP  R0, K0, K1, R0  aux=0  [node]
BaseColor = R0
```

</details>

[线性插值](Range.md#lerp) | [限制到 0～1](Range.md#saturate) | [索引](README.md)

<a id="checkerboard"></a>

## 棋盘格

`checkerboard` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

在矩形网格上交替输出零和一。

![每轴八格。](/media/shader-graph/checkerboard.png)

_每轴八格。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | UV | `uv` | 二维向量 | UV0 |
| 输入 | 缩放 | `scale` | 二维向量 | `(8, 8)` |
| 输出 | 输出 | `out` | 浮点数 | — |

默认每个轴八格。接入插值遮罩可检查拉伸和镜像 UV 岛。

**着色器等效表达式**

```hlsl
out = fmod(abs(floor(U * scale.x) + floor(V * scale.y)), 2)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 棋盘格 / 输出 → 输出 / 金属度

```text
CPU uniforms
K0 = (8, 8, 0, 0)

Vertex  0 instructions

Fragment  7 instructions
000  MUL  R0, UV0, K0  aux=0  [node]
001  FLOOR  R0, R0  aux=0  [node]
002  SWZ  R1, R0  aux=0  [node]
003  SWZ  R0, R0  aux=1  [node]
004  ADD  R0, R1, R0  aux=0  [node]
005  ABS  R0, R0  aux=0  [node]
006  REMI  R0, R0, 2  aux=0  [node]
Metallic = R0
```

</details>

[平铺与偏移](UV.md#tilingOffset) | [向下取整](Math.md#floor) | [索引](README.md)

<a id="hash"></a>

## 哈希

`hash` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

为每个整数格生成可复现的 [0, 1) 数值。

![输入为 UV0 乘以 16 的哈希。](/media/shader-graph/hash.png)

_输入为 UV0 乘以 16 的哈希。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | UV | `uv` | 二维向量 | UV0 |
| 输出 | 输出 | `out` | 浮点数 | — |

普通 UV0 几乎都落在一个格内。把 UV 乘以 16 可显示 16 × 16 的随机色块。

**着色器等效表达式**

```hlsl
out = hash2(floor(uv))
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 哈希 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  1 instructions
000  HASH2  R0, UV0  aux=0  [node]
Metallic = R0
```

</details>

[值噪声](Procedural.md#noise) | [向下取整](Math.md#floor) | [索引](README.md)

<a id="noise"></a>

## 值噪声

`noise` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

用平滑三次权重混合四个角点的哈希值。

![缩放为 8 的值噪声。](/media/shader-graph/noise.png)

_缩放为 8 的值噪声。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | UV | `uv` | 二维向量 | UV0 |
| 输入 | 缩放 | `scale` | 浮点数 | `8` |
| 输出 | 输出 | `out` | 浮点数 | — |

缩放控制网格密度。把平移接到 UV 可制作飘动的云层。它比单次哈希使用更多算术指令。

**着色器等效表达式**

```hlsl
out = smoothValueNoise(uv * scale)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 值噪声 / 输出 → 输出 / 金属度

```text
CPU uniforms
K0 = (1, 0, 0, 0)
K1 = (0, 1, 0, 0)
K2 = (1, 1, 0, 0)

Vertex  0 instructions

Fragment  16 instructions
000  MULI  R0, UV0, 8  aux=0  [node]
001  FLOOR  R1, R0  aux=0  [node]
002  FRAC  R0, R0  aux=0  [node]
003  SMOOTH01  R0, R0  aux=0  [node]
004  HASH2  R2, R1  aux=0  [node]
005  ADD  R3, R1, K0  aux=0  [node]
006  HASH2  R3, R3  aux=0  [node]
007  SWZ  R4, R0  aux=0  [node]
008  LERP  R2, R2, R3, R4  aux=0  [node]
009  ADD  R3, R1, K1  aux=0  [node]
010  HASH2  R3, R3  aux=0  [node]
011  ADD  R1, R1, K2  aux=0  [node]
012  HASH2  R1, R1  aux=0  [node]
013  LERP  R1, R3, R1, R4  aux=0  [node]
014  SWZ  R0, R0  aux=1  [node]
015  LERP  R0, R2, R1, R0  aux=0  [node]
Metallic = R0
```

</details>

[哈希](Procedural.md#hash) | [平滑阶跃](Range.md#smoothstep) | [索引](README.md)
