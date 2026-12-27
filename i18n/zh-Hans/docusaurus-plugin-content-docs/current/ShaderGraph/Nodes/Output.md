# 输出

[全部节点](README.md) | [端口类型与默认值](../Types.md) | [编译结果](../Performance.md)

公式使用 HLSL 风格伪代码。展开示例可查看包含转换节点在内的完整连线及实际指令。结果取决于连线与常量。

[输出](#output)

<a id="output"></a>

## 输出

`output` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

将连接的值送到最终表面或滤镜。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 顶点（光照） | 顶点偏移 | `offset` | 三维向量 | 零偏移 |
| 片元 | 基础颜色 | `baseColor` | 颜色 | 光照材质或上一道画面 |
| 片元 | 自发光 | `emission` | HDR 颜色 | 光照材质，滤镜中为零 |
| 片元（光照） | 金属度 | `metallic` | 浮点数 | 光照材质 |
| 片元（光照） | 光滑度 | `smoothness` | 浮点数 | 光照材质 |
| 片元（光照） | 透明度 | `alpha` | 浮点数 | 光照材质 |
| 片元（光照） | 法线（切线空间） | `normalTS` | 三维向量 | 光照材质 |

滤镜把自发光加到基础颜色上，将 RGB 限制到 0～65,504，输出 Alpha 为 1。未连接基础颜色时，使用上一道效果的颜色。

每张图只有一个固定输出节点。光照图中未接线的通道继承材质值。滤镜可直接叠加自发光，也可以显式采样上一道画面。

**着色器等效表达式**

```hlsl
result[channel] = connected ? graphValue : inheritedValue
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 材质输入 / 光滑度 → 一减 / 输入
- 一减 / 输出 → 输出 / 光滑度

```text
Vertex  0 instructions

Fragment  1 instructions
000  SUB  R0, One, Smoothness  aux=0  [invert]
Smoothness = R0
```

</details>

[材质输入](Input.md#material) | [采样屏幕输入](Texture.md#sampleInput) | [索引](README.md)
