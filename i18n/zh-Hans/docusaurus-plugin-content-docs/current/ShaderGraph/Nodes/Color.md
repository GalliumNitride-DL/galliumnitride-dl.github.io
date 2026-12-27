# 颜色

[全部节点](README.md) | [端口类型与默认值](../Types.md) | [编译结果](../Performance.md)

公式使用 HLSL 风格伪代码。展开示例可查看包含转换节点在内的完整连线及实际指令。结果取决于连线与常量。

[向量转颜色](#asColor) / [颜色转向量](#asVector) / [灰度](#grayscale) / [饱和度](#saturation) / [对比度](#contrast)

<a id="asColor"></a>

## 向量转颜色

`asColor` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

将三维向量解释为 RGB，保持分量值。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 向量 | `a` | 三维向量 | 需要连线 |
| 输出 | 输出 | `out` | 颜色 | — |

有符号法线先乘以 0.5 再加 0.5。该转换不会进行伽马校正。

**着色器等效表达式**

```hlsl
out = colorTag(vector.xyz)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 世界空间法线 / 输出 → 向量转颜色 / 向量
- 向量转颜色 / 输出 → 输出 / 基础颜色

```text
Vertex  0 instructions

Fragment  0 instructions
BaseColor = NormalWS
```

</details>

[颜色转向量](Color.md#asVector) | [合并](Vector.md#combine) | [索引](README.md)

<a id="asVector"></a>

## 颜色转向量

`asVector` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

使颜色通道可以参与数值向量运算。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 颜色 | `a` | 颜色 | 需要连线 |
| 输出 | 输出 | `out` | 三维向量 | — |

对 RGB 进行点乘前可先转换。法线贴图需要用法线解码节点。

**着色器等效表达式**

```hlsl
out = float3(color.rgb)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 材质输入 / 基础颜色 → 颜色转向量 / 颜色
- 颜色转向量 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, BaseColor  aux=0  [channel]
Metallic = R0
```

</details>

[向量转颜色](Color.md#asColor) | [法线解码](Geometry.md#normalUnpack) | [索引](README.md)

<a id="grayscale"></a>

## 灰度

`grayscale` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

将 RGB 转成一个加权亮度值。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 颜色 | `a` | 颜色 | 需要连线 |
| 输出 | 输出 | `out` | 浮点数 | — |

可用作标量遮罩。纯绿贡献 0.7152，纯蓝贡献 0.0722。

**着色器等效表达式**

```hlsl
out = dot(rgb, float3(0.2126, 0.7152, 0.0722))
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 材质输入 / 基础颜色 → 灰度 / 颜色
- 灰度 / 输出 → 输出 / 金属度

```text
CPU uniforms
K0 = (0.2126, 0.7152, 0.0722, 0)

Vertex  0 instructions

Fragment  1 instructions
000  DOT  R0, BaseColor, K0  aux=3  [node]
Metallic = R0
```

</details>

[饱和度](Color.md#saturation) | [点积](Vector.md#dot) | [索引](README.md)

<a id="saturation"></a>

## 饱和度

`saturation` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

在加权灰度和原色之间插值。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 颜色 | `a` | 颜色 | 需要连线 |
| 输入 | 饱和度 | `b` | 浮点数 | `1` |
| 输出 | 输出 | `out` | 颜色 | — |

0 为灰色，1 恢复原色。大于 1 时部分通道可能为负。

**着色器等效表达式**

```hlsl
out = lerp(grayscale(rgb), rgb, amount)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 饱和度 / 饱和度 = `1.5`
- 材质输入 / 基础颜色 → 饱和度 / 颜色
- 饱和度 / 输出 → 输出 / 基础颜色

```text
CPU uniforms
K0 = (0.2126, 0.7152, 0.0722, 0)

Vertex  0 instructions

Fragment  2 instructions
000  DOT  R0, BaseColor, K0  aux=3  [node]
001  LERP_RRI  R0, R0, BaseColor, 1.5  aux=0  [node]
BaseColor = R0
```

</details>

[灰度](Color.md#grayscale) | [对比度](Color.md#contrast) | [索引](README.md)

<a id="contrast"></a>

## 对比度

`contrast` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

缩放各通道相对中灰色的偏差。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 颜色 | `a` | 颜色 | 需要连线 |
| 输入 | 对比度 | `b` | 浮点数 | `1` |
| 输出 | 输出 | `out` | 颜色 | — |

设为 0 时所有颜色变为 0.5 灰。超过 1 时，亮部在输出限幅前可能大于 1。

**着色器等效表达式**

```hlsl
out = (rgb - 0.5) * amount + 0.5
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 对比度 / 对比度 = `1.5`
- 材质输入 / 基础颜色 → 对比度 / 颜色
- 对比度 / 输出 → 输出 / 基础颜色

```text
Vertex  0 instructions

Fragment  2 instructions
000  SUBI  R0, BaseColor, 0.5  aux=0  [node]
001  MAD_RII  R0, R0, 1.5, 0.5  aux=0  [node]
BaseColor = R0
```

</details>

[饱和度](Color.md#saturation) | [限制范围](Range.md#clamp) | [索引](README.md)
