# 输入

[全部节点](README.md) | [端口类型与默认值](../Types.md) | [编译结果](../Performance.md)

公式使用 HLSL 风格伪代码。展开示例可查看包含转换节点在内的完整连线及实际指令。结果取决于连线与常量。

[浮点数](#float) / [二维向量](#float2) / [三维向量](#float3) / [四维向量](#float4) / [颜色](#color) / [HDR 颜色](#hdrColor) / [属性](#property) / [关卡时间](#time) / [UV](#uv) / [屏幕位置](#screenPosition) / [材质输入](#material)

<a id="float"></a>

## 浮点数

`float` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

向着色器图提供一个数值。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 字段 | 值 | `value` | 浮点数 | `0` |
| 输出 | 输出 | `out` | 浮点数 | — |

在平滑度上试用 0.45。接入向量端口时，所有分量都会使用这个数值。

**着色器等效表达式**

```hlsl
out = value
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 浮点数 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  0 instructions
Metallic = Zero
```

</details>

[属性](Input.md#property) | [合并](Vector.md#combine) | [索引](README.md)

<a id="float2"></a>

## 二维向量

`float2` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

保存两个数值，常用于坐标或范围。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 字段 | 值 | `value` | 二维向量 | `(0, 0)` |
| 输出 | 输出 | `out` | 二维向量 | — |

将平铺设为 (2, 1) 可使横向重复次数翻倍。用拆分节点单独读取 X。

**着色器等效表达式**

```hlsl
out = float2(x, y)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 二维向量 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  0 instructions
Metallic = Zero
```

</details>

[UV](Input.md#uv) | [合并](Vector.md#combine) | [索引](README.md)

<a id="float3"></a>

## 三维向量

`float3` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

保存偏移或方向等三个分量。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 字段 | 值 | `value` | 三维向量 | `(0, 0, 0)` |
| 输出 | 输出 | `out` | 三维向量 | — |

将 (0, 0.2, 0) 接到顶点偏移可沿局部 Y 轴抬高表面。检查最大偏移，碰撞体仍在原处。

**着色器等效表达式**

```hlsl
out = float3(x, y, z)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 三维向量 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  0 instructions
Metallic = Zero
```

</details>

[向量转颜色](Color.md#asColor) | [合并](Vector.md#combine) | [索引](README.md)

<a id="float4"></a>

## 四维向量

`float4` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

保存四个独立的数值分量。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 字段 | 值 | `value` | 四维向量 | `(0, 0, 0, 0)` |
| 输出 | 输出 | `out` | 四维向量 | — |

可保存四种遮罩的权重再拆分。W 不会自动控制材质的不透明度。

**着色器等效表达式**

```hlsl
out = float4(x, y, z, w)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 四维向量 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  0 instructions
Metallic = Zero
```

</details>

[拆分](Vector.md#split) | [合并](Vector.md#combine) | [索引](README.md)

<a id="color"></a>

## 颜色

`color` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

从颜色选择器获取 RGB。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 字段 | 值 | `value` | 颜色 | `(1, 1, 1)` |
| 输出 | 输出 | `out` | 颜色 | — |

可用作染色。光照材质使用混合模式时，通过透明度端口单独设置不透明度。

**着色器等效表达式**

```hlsl
out = float3(r, g, b)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 颜色 / 输出 → 输出 / 基础颜色

```text
CPU uniforms
K0 = (1, 1, 1, 0)

Vertex  0 instructions

Fragment  0 instructions
BaseColor = K0
```

</details>

[HDR 颜色](Input.md#hdrColor) | [颜色转向量](Color.md#asVector) | [索引](README.md)

<a id="hdrColor"></a>

## HDR 颜色

`hdrColor` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

提供数值可超过 1 的 RGB。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 字段 | 值 | `value` | HDR 颜色 | `(1, 1, 1)` |
| 输出 | 输出 | `out` | HDR 颜色 | — |

将 (2, 0.5, 0.1) 接到自发光。泛光需要在后期处理中另行添加。

**着色器等效表达式**

```hlsl
out = float3(r, g, b)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- HDR 颜色 / 输出 → 输出 / 基础颜色

```text
CPU uniforms
K0 = (1, 1, 1, 0)

Vertex  0 instructions

Fragment  0 instructions
BaseColor = K0
```

</details>

[颜色](Input.md#color) | [材质输入](Input.md#material) | [索引](README.md)

<a id="property"></a>

## 属性

`property` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

通过持久 ID 读取图属性。

从侧栏拖动图属性可创建该节点。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输出 | 输出 | `out` | 声明类型 | — |

从图属性拖入声明。输出类型取决于声明。纹理要接到纹理端口。公开值可以在每个材质或滤镜上分别覆盖。

**着色器等效表达式**

```hlsl
out = boundValue(propertyId)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- gain (浮点数) = `0.6`
- 属性 / 输出 → 输出 / 金属度

```text
CPU uniforms
U0 = gain
P0 = U0

Vertex  0 instructions

Fragment  0 instructions
Metallic = P0
```

</details>

[浮点数](Input.md#float) | [采样二维纹理](Texture.md#sampleTexture) | [索引](README.md)

<a id="time"></a>

## 关卡时间

`time` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

读取当前关卡时间，单位为秒。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输出 | 输出 | `out` | 浮点数 | — |

乘以速率后接入正弦。拖动时间轴或回到皇冠会改变相位。多个效果可共用同一时钟。

**着色器等效表达式**

```hlsl
out = levelSeconds
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 关卡时间 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  0 instructions
Metallic = LevelSeconds
```

</details>

[平移](UV.md#pan) | [0～1 波形](Procedural.md#wave01) | [索引](README.md)

<a id="uv"></a>

## UV

`uv` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

读取纹理坐标或其中一个分量。

![UV0 基准棋盘格，金边标出图像底部。](/media/shader-graph/uv.png)

_UV0 基准棋盘格，金边标出图像底部。_

**模式**　`0` UV0 / `1` UV1（仅光照图）。默认选择模式 0。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输出 | UV | `out` | 二维向量 | — |
| 输出 | U | `u` | 浮点数 | — |
| 输出 | V | `v` | 浮点数 | — |

UV1 是网格的第二套坐标，仅适用于光照图。缺失时返回 (0, 0)。滤镜使用整幅图像的 UV0。

**着色器等效表达式**

```hlsl
uv = channel == 0 ? uv0 : uv1
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / UV → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, UV0  aux=0  [channel]
Metallic = R0
```

</details>

[平铺与偏移](UV.md#tilingOffset) | [屏幕位置](Input.md#screenPosition) | [索引](README.md)

<a id="screenPosition"></a>

## 屏幕位置

`screenPosition` | 光照 / 屏幕滤镜 | 片元

输出当前相机的视口坐标，原点在左下角。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输出 | UV | `out` | 二维向量 | — |
| 输出 | X | `x` | 浮点数 | — |
| 输出 | Y | `y` | 浮点数 | — |

将 Y 接入渐变可让色带在网格移动时保持屏幕位置。屏幕滤镜可用场景深度读取距离。

**着色器等效表达式**

```hlsl
uv = viewportPixel / viewportSize
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 屏幕位置 / UV → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, ScreenUV  aux=0  [channel]
Metallic = R0
```

</details>

[UV](Input.md#uv) | [采样屏幕输入](Texture.md#sampleInput) | [索引](README.md)

<a id="material"></a>

## 材质输入

`material` | 光照 | 片元

读取纹理采样和动画生效后、图覆盖前的光照材质输入。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输出 | 基础颜色 | `baseColor` | 颜色 | — |
| 输出 | 自发光 | `emission` | HDR 颜色 | — |
| 输出 | 金属度 | `metallic` | 浮点数 | — |
| 输出 | 光滑度 | `smoothness` | 浮点数 | — |
| 输出 | 透明度 | `alpha` | 浮点数 | — |
| 输出 | 法线（切线空间） | `normalTS` | 三维向量 | — |

将基础颜色乘以色调后再输出。直接连入其他颜色会覆盖原色。法线使用切线空间。

**着色器等效表达式**

```hlsl
out = sampledMaterial[channel]
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 材质输入 / 基础颜色 → 输出 / 基础颜色

```text
Vertex  0 instructions

Fragment  0 instructions
BaseColor = BaseColor
```

</details>

[属性](Input.md#property) | [输出](Output.md#output) | [索引](README.md)
