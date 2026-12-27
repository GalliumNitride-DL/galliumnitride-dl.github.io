# 纹理

[全部节点](README.md) | [端口类型与默认值](../Types.md) | [编译结果](../Performance.md)

公式使用 HLSL 风格伪代码。展开示例可查看包含转换节点在内的完整连线及实际指令。结果取决于连线与常量。

[采样二维纹理](#sampleTexture) / [纹理尺寸](#textureSize) / [场景深度](#sceneDepth) / [场景法线](#sceneNormal) / [场景位置](#scenePosition) / [屏幕纹素大小](#screenTexelSize) / [采样屏幕输入](#sampleInput) / [输入尺寸](#inputSize)

<a id="sampleTexture"></a>

## 采样二维纹理

`sampleTexture` | 光照 / 屏幕滤镜 | 片元

采样二维纹理属性的第 0 级 mip。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 纹理 | `texture` | 二维纹理 | 需要连线 |
| 输入 | UV | `uv` | 二维向量 | UV0 |
| 输出 | RGB | `out` | 颜色 | — |
| 输出 | RGBA | `rgba` | 四维向量 | — |
| 输出 | 透明度 | `alpha` | 浮点数 | — |

请连接纹理属性。属性未指定纹理时采样为白色。打包数据可用 RGBA。滤镜仅可额外采样一张图像。

**着色器等效表达式**

```hlsl
rgba = image.SampleLevel(bilinearSampler, uv, 0)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- image (二维纹理) = `∅`
- 属性 / 输出 → 采样二维纹理 / 纹理
- 采样二维纹理 / RGB → 输出 / 基础颜色

```text
CPU uniforms
Texture0 = image

Vertex  0 instructions

Fragment  2 instructions
000  SAMPLE_LOD  R0, UV0, Zero  aux=0  [node]
001  SWZ  R0, R0  aux=548  [node]
BaseColor = R0
```

</details>

[纹理尺寸](Texture.md#textureSize) | [UV](Input.md#uv) | [索引](README.md)

<a id="textureSize"></a>

## 纹理尺寸

`textureSize` | 光照 / 屏幕滤镜 | 片元

返回图像尺寸及其倒数。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 纹理 | `texture` | 二维纹理 | 需要连线 |
| 输出 | 大小 | `out` | 二维向量 | — |
| 输出 | 纹素大小 | `inverse` | 二维向量 | — |

512 × 256 图像的纹素步长为 (1/512, 1/256)。获取尺寸无需采样像素。

**着色器等效表达式**

```hlsl
size = float2(width, height), texel = 1 / size
```

<details><summary>光照图连线示例与实际编译结果</summary>

- image (二维纹理) = `∅`
- 属性 / 输出 → 纹理尺寸 / 纹理
- 纹理尺寸 / 大小 → 拆分 / 输入
- 拆分 / X → 输出 / 金属度

```text
CPU uniforms
Texture0 = image

Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, TexelInfo0  aux=260  [node]
001  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[采样二维纹理](Texture.md#sampleTexture) | [输入尺寸](Texture.md#inputSize) | [索引](README.md)

<a id="sceneDepth"></a>

## 场景深度

`sceneDepth` | 屏幕滤镜 | 片元

在屏幕坐标处读取相机的不透明物体深度。

![视空间深度除以 6。球面比平面更靠近相机。](/media/shader-graph/sceneDepth.png)

_视空间深度除以 6。球面比平面更靠近相机。_

**模式**　`0` 视空间 / `1` 线性 01 / `2` 原始值。默认选择模式 0。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | UV | `uv` | 二维向量 | 屏幕位置 |
| 输出 | 输出 | `out` | 浮点数 | — |

视空间为沿相机前方的世界距离，线性 01 为该值除以远裁剪距离。原始深度在不同图形接口上可能反转。透明玻璃不会写入深度。

**着色器等效表达式**

```hlsl
out = depthAt(saturate(uv), mode)
```

<details><summary>屏幕滤镜图连线示例与实际编译结果</summary>

- 场景深度 / 输出 → 输出 / 基础颜色

```text
CPU uniforms
Texture0 = Screen Input

Vertex  0 instructions

Fragment  2 instructions
000  SCENE  R0, ScreenUV  aux=0  [node]
001  SWZ  R0, R0  aux=512  [output]
BaseColor = R0
```

</details>

[场景位置](Texture.md#scenePosition) | [屏幕位置](Input.md#screenPosition) | [索引](README.md)

<a id="sceneNormal"></a>

## 场景法线

`sceneNormal` | 屏幕滤镜 | 片元

读取不透明表面的世界空间法线。

![不透明球面和平面的有符号法线映射到 RGB。](/media/shader-graph/sceneNormal.png)

_不透明球面和平面的有符号法线映射到 RGB。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | UV | `uv` | 二维向量 | 屏幕位置 |
| 输出 | 输出 | `out` | 三维向量 | — |

未覆盖的像素返回零。转成颜色前请将有符号分量映射到 0～1。可查看 Shader Lab 中的 Normal survey。

**着色器等效表达式**

```hlsl
out = opaqueNormalWS(saturate(uv))
```

<details><summary>屏幕滤镜图连线示例与实际编译结果</summary>

- 场景法线 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 基础颜色

```text
CPU uniforms
Texture0 = Screen Input

Vertex  0 instructions

Fragment  2 instructions
000  SCENE  R0, ScreenUV  aux=3  [node]
001  SWZ  R0, R0  aux=512  [output]
BaseColor = R0
```

</details>

[场景深度](Texture.md#sceneDepth) | [向量转颜色](Color.md#asColor) | [索引](README.md)

<a id="scenePosition"></a>

## 场景位置

`scenePosition` | 屏幕滤镜 | 片元

根据相机深度和投影还原世界坐标。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | UV | `uv` | 二维向量 | 屏幕位置 |
| 输出 | 输出 | `out` | 三维向量 | — |

拆分 Y 可制作高度雾。颜色和位置采样请使用相同 UV，保持边缘对齐。

**着色器等效表达式**

```hlsl
out = reconstructWorld(saturate(uv), depth, inverseViewProjection)
```

<details><summary>屏幕滤镜图连线示例与实际编译结果</summary>

- 场景位置 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 基础颜色

```text
CPU uniforms
Texture0 = Screen Input

Vertex  0 instructions

Fragment  2 instructions
000  SCENE  R0, ScreenUV  aux=4  [node]
001  SWZ  R0, R0  aux=512  [output]
BaseColor = R0
```

</details>

[场景深度](Texture.md#sceneDepth) | [世界空间位置](Geometry.md#positionWS) | [索引](README.md)

<a id="screenTexelSize"></a>

## 屏幕纹素大小

`screenTexelSize` | 屏幕滤镜 | 片元

返回屏幕输入在归一化坐标下的单像素步长。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输出 | 输出 | `out` | 二维向量 | — |

乘以 (1, 0) 再加到屏幕位置即可向右移动一像素。无需深度或法线缓冲区。

**着色器等效表达式**

```hlsl
out = 1 / float2(width, height)
```

<details><summary>屏幕滤镜图连线示例与实际编译结果</summary>

- 屏幕纹素大小 / 输出 → 拆分 / 输入
- 拆分 / X → 输出 / 基础颜色

```text
CPU uniforms
Texture0 = Screen Input

Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, TexelInfo0  aux=270  [node]
001  SWZ  R0, R0  aux=512  [output]
BaseColor = R0
```

</details>

[输入尺寸](Texture.md#inputSize) | [采样屏幕输入](Texture.md#sampleInput) | [索引](README.md)

<a id="sampleInput"></a>

## 采样屏幕输入

`sampleInput` | 屏幕滤镜 | 片元

读取后期处理栈中进入当前效果的图像。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | UV | `uv` | 二维向量 | UV0 |
| 输出 | RGB | `out` | 颜色 | — |
| 输出 | RGBA | `rgba` | 四维向量 | — |
| 输出 | 透明度 | `alpha` | 浮点数 | — |

初始图将 RGB 直接传到基础颜色。前面的效果可能扭曲画面，场景深度仍使用原始坐标。

**着色器等效表达式**

```hlsl
rgba = previousPass.SampleLevel(bilinearSampler, uv, 0)
```

<details><summary>屏幕滤镜图连线示例与实际编译结果</summary>

- 采样屏幕输入 / RGB → 输出 / 基础颜色

```text
CPU uniforms
Texture0 = Screen Input

Vertex  0 instructions

Fragment  2 instructions
000  SAMPLE_LOD  R0, UV0, Zero  aux=0  [node]
001  SWZ  R0, R0  aux=548  [node]
BaseColor = R0
```

</details>

[输入尺寸](Texture.md#inputSize) | [屏幕位置](Input.md#screenPosition) | [索引](README.md)

<a id="inputSize"></a>

## 输入尺寸

`inputSize` | 屏幕滤镜 | 片元

返回上一道效果的图像宽高及倒数。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输出 | 大小 | `out` | 二维向量 | — |
| 输出 | 纹素大小 | `inverse` | 二维向量 | — |

用宽除以高可校正圆形遮罩的纵横比。纹素大小输出等同于屏幕纹素大小。

**着色器等效表达式**

```hlsl
size = inputDimensions, texel = 1 / size
```

<details><summary>屏幕滤镜图连线示例与实际编译结果</summary>

- 输入尺寸 / 大小 → 拆分 / 输入
- 拆分 / X → 输出 / 基础颜色

```text
CPU uniforms
Texture0 = Screen Input

Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, TexelInfo0  aux=260  [node]
001  SWZ  R0, R0  aux=512  [output]
BaseColor = R0
```

</details>

[屏幕纹素大小](Texture.md#screenTexelSize) | [纹理尺寸](Texture.md#textureSize) | [索引](README.md)
