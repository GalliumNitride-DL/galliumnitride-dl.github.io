# 几何

[全部节点](README.md) | [端口类型与默认值](../Types.md) | [编译结果](../Performance.md)

公式使用 HLSL 风格伪代码。展开示例可查看包含转换节点在内的完整连线及实际指令。结果取决于连线与常量。

[物体空间位置](#positionOS) / [物体空间法线](#normalOS) / [世界空间位置](#positionWS) / [世界空间法线](#normalWS) / [视线方向](#viewWS) / [顶点色](#vertexColor) / [切线](#tangent) / [副切线](#bitangent) / [方向变换](#transformDirection) / [法线解码](#normalUnpack) / [法线强度](#normalStrength) / [法线混合](#normalBlend)

<a id="positionOS"></a>

## 物体空间位置

`positionOS` | 光照 | 顶点

读取偏移前的网格局部顶点坐标。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输出 | 输出 | `out` | 三维向量 | — |

把 X 接入波形，只将位移接到顶点偏移。直接输入原位置会使位置在限幅前翻倍。

**着色器等效表达式**

```hlsl
out = vertex.positionOS
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 物体空间位置 / 输出 → 输出 / 顶点偏移

```text
Vertex  0 instructions
OffsetOS = PositionOS

Fragment  0 instructions
```

</details>

[物体空间法线](Geometry.md#normalOS) | [世界空间位置](Geometry.md#positionWS) | [索引](README.md)

<a id="normalOS"></a>

## 物体空间法线

`normalOS` | 光照 | 顶点

读取原始物体空间顶点法线。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输出 | 输出 | `out` | 三维向量 | — |

乘以 0.03 可产生膨胀效果。硬边两侧的法线不同，可能出现裂缝。

**着色器等效表达式**

```hlsl
out = vertex.normalOS
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 物体空间法线 / 输出 → 输出 / 顶点偏移

```text
Vertex  0 instructions
OffsetOS = NormalOS

Fragment  0 instructions
```

</details>

[物体空间位置](Geometry.md#positionOS) | [世界空间法线](Geometry.md#normalWS) | [索引](README.md)

<a id="positionWS"></a>

## 世界空间位置

`positionWS` | 光照 | 片元

读取偏移后表面的插值世界坐标。

![以球心为基准的世界坐标缩小到三分之一，再映射到 RGB。](/media/shader-graph/positionWS.png)

_以球心为基准的世界坐标缩小到三分之一，再映射到 RGB。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输出 | 输出 | `out` | 三维向量 | — |

拆分 Y 再重映射可按世界高度生成积雪遮罩。在滤镜中用场景位置还原坐标。

**着色器等效表达式**

```hlsl
out = fragment.positionWS
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 世界空间位置 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, PositionWS  aux=0  [channel]
Metallic = R0
```

</details>

[物体空间位置](Geometry.md#positionOS) | [场景位置](Texture.md#scenePosition) | [索引](README.md)

<a id="normalWS"></a>

## 世界空间法线

`normalWS` | 光照 | 片元

读取法线贴图生效前的世界空间表面法线。

![世界法线由 [−1, 1] 映射到 RGB。](/media/shader-graph/normalWS.png)

_世界法线由 [−1, 1] 映射到 RGB。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输出 | 输出 | `out` | 三维向量 | — |

与世界向上方向点乘可得到坡度遮罩。要查看 RGB，先乘以 0.5，再加 0.5，最后转成颜色。

**着色器等效表达式**

```hlsl
out = geometricNormalWS
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 世界空间法线 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, NormalWS  aux=0  [channel]
Metallic = R0
```

</details>

[物体空间法线](Geometry.md#normalOS) | [材质输入](Input.md#material) | [索引](README.md)

<a id="viewWS"></a>

## 视线方向

`viewWS` | 光照 | 片元

返回指向相机的世界空间方向。

![从各测试点指向原点的单位方向映射到 RGB。](/media/shader-graph/viewWS.png)

_从各测试点指向原点的单位方向映射到 RGB。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输出 | 输出 | `out` | 三维向量 | — |

将世界法线与视线方向点乘，限制到 0～1 后再用一减，可得到边缘光遮罩。

**着色器等效表达式**

```hlsl
out = viewDirectionWS
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 视线方向 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, ViewWS  aux=0  [channel]
Metallic = R0
```

</details>

[世界空间法线](Geometry.md#normalWS) | [点积](Vector.md#dot) | [索引](README.md)

<a id="vertexColor"></a>

## 顶点色

`vertexColor` | 光照 | 顶点（光照）或片元

片元读取插值顶点色，顶点阶段读取原色。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输出 | RGB | `out` | 颜色 | — |
| 输出 | RGBA | `rgba` | 四维向量 | — |
| 输出 | 透明度 | `alpha` | 浮点数 | — |

导入的网格若无顶点色则使用白色。将 Alpha 与材质透明度相乘可按顶点绘制淡化效果。

**着色器等效表达式**

```hlsl
rgba = mesh.color
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 顶点色 / RGB → 输出 / 基础颜色

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, VertexColor  aux=548  [node]
BaseColor = R0
```

</details>

[拆分](Vector.md#split) | [材质输入](Input.md#material) | [索引](README.md)

<a id="tangent"></a>

## 切线

`tangent` | 光照 | 片元

读取网格 U 方向对应的世界空间切线。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输出 | 输出 | `out` | 三维向量 | — |

配合副切线制作定向条纹。请先检查导入模型的 UV0 和切线。

**着色器等效表达式**

```hlsl
out = tangentWS
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 切线 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, TangentWS  aux=0  [channel]
Metallic = R0
```

</details>

[副切线](Geometry.md#bitangent) | [方向变换](Geometry.md#transformDirection) | [索引](README.md)

<a id="bitangent"></a>

## 副切线

`bitangent` | 光照 | 片元

读取表面切线基的第二个轴。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输出 | 输出 | `out` | 三维向量 | — |

镜像 UV 岛需要考虑手性符号。若直接叉乘导致细节翻转，请使用该输出。

**着色器等效表达式**

```hlsl
out = handedness * cross(normalWS, tangentWS)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 副切线 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, BitangentWS  aux=0  [channel]
Metallic = R0
```

</details>

[切线](Geometry.md#tangent) | [方向变换](Geometry.md#transformDirection) | [索引](README.md)

<a id="transformDirection"></a>

## 方向变换

`transformDirection` | 光照 | 片元

在物体、世界与切线空间之间转换方向并归一化。

**模式**　`0` 对象到世界 / `1` 世界到对象 / `2` 切线到世界 / `3` 世界到切线 / `4` 对象到切线 / `5` 切线到对象。默认选择模式 0。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 方向 | `in` | 三维向量 | 需要连线 |
| 输出 | 输出 | `out` | 三维向量 | — |

要将世界方向接到法线端口，可选世界到切线。转换会忽略平移和原始长度。

**着色器等效表达式**

```hlsl
out = safeNormalize(transformDirection(direction, from, to))
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 方向变换 → 世界到切线
- 视线方向 / 输出 → 方向变换 / 方向
- 方向变换 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  DIRECTION  R0, ViewWS  aux=3  [node]
001  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[世界空间法线](Geometry.md#normalWS) | [法线混合](Geometry.md#normalBlend) | [索引](README.md)

<a id="normalUnpack"></a>

## 法线解码

`normalUnpack` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

从 RGB 纹理解码有符号法线。

**模式**　`0` RGB / `1` 翻转绿色通道。默认选择模式 0。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | RGB | `in` | 颜色 | 需要连线 |
| 输出 | 输出 | `out` | 三维向量 | — |

用平坦的 (0.5, 0.5, 1) 测试。数据纹理应关闭 sRGB。凹凸颠倒时翻转绿色通道。

**着色器等效表达式**

```hlsl
out = safeNormalize((rgb * 2 - 1) * float3(1, flipGreen ? -1 : 1, 1))
```

<details><summary>光照图连线示例与实际编译结果</summary>

- normalMap (二维纹理) = `∅`
- 属性 / 输出 → 采样二维纹理 / 纹理
- 采样二维纹理 / RGB → 法线解码 / RGB
- 法线解码 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
CPU uniforms
Texture0 = normalMap

Vertex  0 instructions

Fragment  6 instructions
000  SAMPLE_LOD  R0, UV0, Zero  aux=0  [tex]
001  SWZ  R0, R0  aux=548  [tex]
002  MULI  R0, R0, 2  aux=0  [node]
003  SUBI  R0, R0, 1  aux=0  [node]
004  NORMALIZE  R0, R0  aux=3  [node]
005  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[法线强度](Geometry.md#normalStrength) | [采样二维纹理](Texture.md#sampleTexture) | [索引](README.md)

<a id="normalStrength"></a>

## 法线强度

`normalStrength` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

调整解码后法线的强度。

![以球面法线作为测试切线空间法线，强度为 1.7。](/media/shader-graph/normalStrength.png)

_以球面法线作为测试切线空间法线，强度为 1.7。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 法线 | `a` | 三维向量 | 需要连线 |
| 输入 | 强度 | `strength` | 浮点数 | `1` |
| 输出 | 输出 | `out` | 三维向量 | — |

0 得到平坦法线，1 保持原方向。大于 1 后 XY 继续增长，Z 停止插值。

**着色器等效表达式**

```hlsl
out = safeNormalize(float3(n.xy * s, lerp(1, n.z, saturate(s))))
```

<details><summary>光照图连线示例与实际编译结果</summary>

- 法线强度 / 强度 = `1.7`
- 材质输入 / 法线（切线空间） → 法线强度 / 法线
- 法线强度 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  7 instructions
000  SWZ  R0, NormalTS  aux=260  [node]
001  MULI  R0, R0, 1.7  aux=0  [node]
002  SWZ  R1, NormalTS  aux=2  [node]
003  LERP_RRI  R1, One, R1, 1  aux=0  [node]
004  JOIN  R0, R0, R1  aux=1  [node]
005  NORMALIZE  R0, R0  aux=3  [node]
006  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[法线解码](Geometry.md#normalUnpack) | [法线混合](Geometry.md#normalBlend) | [索引](README.md)

<a id="normalBlend"></a>

## 法线混合

`normalBlend` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

混合同一空间中的两条已解码法线。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 基础 | `a` | 三维向量 | 需要连线 |
| 输入 | 细节 | `b` | 三维向量 | 需要连线 |
| 输出 | 输出 | `out` | 三维向量 | — |

以材质输入为基础，使用 UV1 采样细节。两条法线仍使用 UV0 的切线基。

**着色器等效表达式**

```hlsl
out = safeNormalize(float3(base.xy + detail.xy, base.z * detail.z))
```

<details><summary>光照图连线示例与实际编译结果</summary>

- detail (二维纹理) = `∅`
- 属性 / 输出 → 采样二维纹理 / 纹理
- 采样二维纹理 / RGB → 法线解码 / RGB
- 材质输入 / 法线（切线空间） → 法线混合 / 基础
- 法线解码 / 输出 → 法线混合 / 细节
- 法线混合 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
CPU uniforms
Texture0 = detail

Vertex  0 instructions

Fragment  14 instructions
000  SAMPLE_LOD  R0, UV0, Zero  aux=0  [tex]
001  SWZ  R0, R0  aux=548  [tex]
002  MULI  R0, R0, 2  aux=0  [decode]
003  SUBI  R0, R0, 1  aux=0  [decode]
004  NORMALIZE  R0, R0  aux=3  [decode]
005  SWZ  R1, NormalTS  aux=260  [node]
006  SWZ  R2, R0  aux=260  [node]
007  ADD  R1, R1, R2  aux=0  [node]
008  SWZ  R2, NormalTS  aux=2  [node]
009  SWZ  R0, R0  aux=2  [node]
010  MUL  R0, R2, R0  aux=0  [node]
011  JOIN  R0, R1, R0  aux=1  [node]
012  NORMALIZE  R0, R0  aux=3  [node]
013  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[法线解码](Geometry.md#normalUnpack) | [法线强度](Geometry.md#normalStrength) | [索引](README.md)
