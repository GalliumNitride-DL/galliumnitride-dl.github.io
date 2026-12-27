# UV

[全部节点](README.md) | [端口类型与默认值](../Types.md) | [编译结果](../Performance.md)

公式使用 HLSL 风格伪代码。展开示例可查看包含转换节点在内的完整连线及实际指令。结果取决于连线与常量。

[平铺与偏移](#tilingOffset) / [平移](#pan) / [旋转](#rotate) / [极坐标](#polar) / [序列帧](#flipbook)

<a id="tilingOffset"></a>

## 平铺与偏移

`tilingOffset` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

以原点为中心缩放 UV，再进行平移。

![平铺次数为 (2, 3) 的棋盘格。](/media/shader-graph/tilingOffset.png)

_平铺次数为 (2, 3) 的棋盘格。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | UV | `uv` | 二维向量 | UV0 |
| 输入 | 平铺 | `tiling` | 二维向量 | `(1, 1)` |
| 输入 | 偏移 | `offset` | 二维向量 | `(0, 0)` |
| 输出 | 输出 | `out` | 二维向量 | — |

平铺设为 (2, 3) 时，循环纹理横向重复两次，纵向重复三次。钳制模式会延伸边缘。

**着色器等效表达式**

```hlsl
out = uv * tiling + offset
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 平铺与偏移 / 平铺 = `(2, 3)`
- 平铺与偏移 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
CPU uniforms
K0 = (2, 3, 0, 0)

Vertex  0 instructions

Fragment  2 instructions
000  MUL  R0, UV0, K0  aux=0  [node]
001  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[平移](UV.md#pan) | [UV](Input.md#uv) | [索引](README.md)

<a id="pan"></a>

## 平移

`pan` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

以恒定速率移动采样坐标。

![0.2 秒时的棋盘格，速度为 (1, 0)。](/media/shader-graph/pan.png)

_0.2 秒时的棋盘格，速度为 (1, 0)。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | UV | `uv` | 二维向量 | UV0 |
| 输入 | 速度 | `speed` | 二维向量 | `(1, 0)` |
| 输入 | 时间 | `time` | 浮点数 | 关卡时间 |
| 输出 | 输出 | `out` | 二维向量 | — |

速度单位为每秒 UV 数。X 为正时采样点向右，看到的图案向左移动。

**着色器等效表达式**

```hlsl
out = uv + speed * time
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 平移 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
CPU uniforms
K0 = (1, 0, 0, 0)

Vertex  0 instructions

Fragment  3 instructions
000  MUL  R0, K0, LevelSeconds  aux=0  [node]
001  ADD  R0, UV0, R0  aux=0  [node]
002  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[关卡时间](Input.md#time) | [平铺与偏移](UV.md#tilingOffset) | [索引](README.md)

<a id="rotate"></a>

## 旋转

`rotate` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

绕中心点旋转采样坐标。

![旋转 0.65 弧度采样棋盘格。](/media/shader-graph/rotate.png)

_旋转 0.65 弧度采样棋盘格。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | UV | `uv` | 二维向量 | UV0 |
| 输入 | 中心 | `center` | 二维向量 | `(0.5, 0.5)` |
| 输入 | 弧度 | `angle` | 浮点数 | `0` |
| 输出 | 输出 | `out` | 二维向量 | — |

四分之一圈为 π/2。正角使采样坐标逆时针旋转，看到的图案方向相反。

**着色器等效表达式**

```hlsl
out = center + rotate2D(uv - center, radians)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 旋转 / 弧度 = `0.65`
- 旋转 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
CPU uniforms
K0 = (0.5, 0.5, 0, 0)
K1 = (-1, 1, 0, 0)

Vertex  0 instructions

Fragment  7 instructions
000  SUB  R0, UV0, K0  aux=0  [node]
001  SWZ  R1, R0  aux=257  [node]
002  MUL  R1, R1, K1  aux=0  [node]
003  MULI  R0, R0, 0.7960838  aux=0  [node]
004  MAD_RIR  R0, R1, 0.6051864, R0  aux=0  [node]
005  ADD  R0, R0, K0  aux=0  [node]
006  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[极坐标](UV.md#polar) | [正弦](Trigonometry.md#sine) | [索引](README.md)

<a id="polar"></a>

## 极坐标

`polar` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

将 UV 转换为半径和弧度角。

![按半径与角度采样棋盘格。](/media/shader-graph/polar.png)

_按半径与角度采样棋盘格。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | UV | `uv` | 二维向量 | UV0 |
| 输入 | 中心 | `center` | 二维向量 | `(0.5, 0.5)` |
| 输出 | 输出 | `out` | 二维向量 | — |

X 为半径，Y 在负 X 轴处跳变。把角度除以 2π 再加 0.5 可得到 0～1 渐变。

**着色器等效表达式**

```hlsl
out = float2(length(uv - center), atan2(uv.y - center.y, uv.x - center.x))
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 极坐标 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
CPU uniforms
K0 = (0.5, 0.5, 0, 0)

Vertex  0 instructions

Fragment  7 instructions
000  SUB  R0, UV0, K0  aux=0  [node]
001  LENGTH  R1, R0  aux=2  [node]
002  SWZ  R2, R0  aux=1  [node]
003  SWZ  R0, R0  aux=0  [node]
004  ATAN2  R0, R2, R0  aux=0  [node]
005  JOIN  R0, R1, R0  aux=0  [node]
006  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[双参数反正切](Trigonometry.md#atan2) | [长度](Vector.md#length) | [索引](README.md)

<a id="flipbook"></a>

## 序列帧

`flipbook` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

从规则网格纹理中选取一帧。

![在 4 × 4 网格上采样棋盘格的第 6 帧。](/media/shader-graph/flipbook.png)

_在 4 × 4 网格上采样棋盘格的第 6 帧。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | UV | `uv` | 二维向量 | UV0 |
| 输入 | 列、行 | `size` | 二维向量 | `(4, 4)` |
| 输入 | 帧 | `index` | 浮点数 | `0` |
| 输出 | 输出 | `out` | 二维向量 | — |

第 0 帧在左下角，先沿列前进。请使用非负帧号。每行四列时，第 6 帧位于从 1 开始计数的第 2 行第 3 列。4 × 4 图集从第 16 帧开始重复。

**着色器等效表达式**

```hlsl
out = (uv + tileXY(floor(frame))) / max(1, floor(grid))
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 序列帧 / 帧 = `6`
- 序列帧 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
CPU uniforms
K0 = (2, 1, 0, 0)
K1 = (4, 4, 0, 0)

Vertex  0 instructions

Fragment  3 instructions
000  ADD  R0, UV0, K0  aux=0  [node]
001  DIV  R0, R0, K1  aux=0  [node]
002  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[向下取整](Math.md#floor) | [关卡时间](Input.md#time) | [索引](README.md)
