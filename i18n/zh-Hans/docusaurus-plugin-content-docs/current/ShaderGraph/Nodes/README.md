# 着色器节点

[着色器图](../README.md) | [类型](../Types.md) | [解读指令](../Performance.md)

可按显示名称或稳定键搜索全部 92 种节点。属性节点从侧栏创建，输出节点固定。每行列出适用的图类型。

每个示例包含一张小型图的编译结果。[示例源图](/data/graph-examples.json)可按相同键查找。公式使用 HLSL 风格伪代码，辅助函数和数值边界见[类型说明](../Types.md)。

[输入 (11)](Input.md) / [几何 (12)](Geometry.md) / [数学 (20)](Math.md) / [范围 (8)](Range.md) / [三角函数 (5)](Trigonometry.md) / [逻辑 (2)](Logic.md) / [向量 (7)](Vector.md) / [颜色 (5)](Color.md) / [纹理 (8)](Texture.md) / [UV (5)](UV.md) / [程序生成 (5)](Procedural.md) / [导数 (3)](Derivative.md) / [输出 (1)](Output.md)

## 输入

| 节点 | 键 | 图类型 | 阶段 |
|---|---|---|---|
| [浮点数](Input.md#float) | `float` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [二维向量](Input.md#float2) | `float2` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [三维向量](Input.md#float3) | `float3` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [四维向量](Input.md#float4) | `float4` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [颜色](Input.md#color) | `color` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [HDR 颜色](Input.md#hdrColor) | `hdrColor` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [属性](Input.md#property) | `property` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [关卡时间](Input.md#time) | `time` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [UV](Input.md#uv) | `uv` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [屏幕位置](Input.md#screenPosition) | `screenPosition` | 光照 / 屏幕滤镜 | 片元 |
| [材质输入](Input.md#material) | `material` | 光照 | 片元 |

## 几何

| 节点 | 键 | 图类型 | 阶段 |
|---|---|---|---|
| [物体空间位置](Geometry.md#positionOS) | `positionOS` | 光照 | 顶点 |
| [物体空间法线](Geometry.md#normalOS) | `normalOS` | 光照 | 顶点 |
| [世界空间位置](Geometry.md#positionWS) | `positionWS` | 光照 | 片元 |
| [世界空间法线](Geometry.md#normalWS) | `normalWS` | 光照 | 片元 |
| [视线方向](Geometry.md#viewWS) | `viewWS` | 光照 | 片元 |
| [顶点色](Geometry.md#vertexColor) | `vertexColor` | 光照 | 顶点（光照）或片元 |
| [切线](Geometry.md#tangent) | `tangent` | 光照 | 片元 |
| [副切线](Geometry.md#bitangent) | `bitangent` | 光照 | 片元 |
| [方向变换](Geometry.md#transformDirection) | `transformDirection` | 光照 | 片元 |
| [法线解码](Geometry.md#normalUnpack) | `normalUnpack` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [法线强度](Geometry.md#normalStrength) | `normalStrength` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [法线混合](Geometry.md#normalBlend) | `normalBlend` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |

## 数学

| 节点 | 键 | 图类型 | 阶段 |
|---|---|---|---|
| [加法](Math.md#add) | `add` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [减法](Math.md#subtract) | `subtract` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [乘法](Math.md#multiply) | `multiply` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [除法](Math.md#divide) | `divide` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [一减](Math.md#oneMinus) | `oneMinus` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [取负](Math.md#negate) | `negate` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [绝对值](Math.md#absolute) | `absolute` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [符号](Math.md#sign) | `sign` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [幂](Math.md#power) | `power` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [四次方](Math.md#fourthPower) | `fourthPower` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [平方根](Math.md#squareRoot) | `squareRoot` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [倒数](Math.md#reciprocal) | `reciprocal` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [指数（底数 2）](Math.md#exp2) | `exp2` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [对数（底数 2）](Math.md#log2) | `log2` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [向下取整](Math.md#floor) | `floor` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [向上取整](Math.md#ceiling) | `ceiling` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [四舍五入](Math.md#round) | `round` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [截断](Math.md#truncate) | `truncate` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [小数部分](Math.md#fraction) | `fraction` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [余数](Math.md#remainder) | `remainder` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |

## 范围

| 节点 | 键 | 图类型 | 阶段 |
|---|---|---|---|
| [最小值](Range.md#minimum) | `minimum` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [最大值](Range.md#maximum) | `maximum` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [限制范围](Range.md#clamp) | `clamp` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [限制到 0～1](Range.md#saturate) | `saturate` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [线性插值](Range.md#lerp) | `lerp` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [阶跃](Range.md#step) | `step` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [平滑阶跃](Range.md#smoothstep) | `smoothstep` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [重新映射](Range.md#remap) | `remap` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |

## 三角函数

| 节点 | 键 | 图类型 | 阶段 |
|---|---|---|---|
| [正弦](Trigonometry.md#sine) | `sine` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [余弦](Trigonometry.md#cosine) | `cosine` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [反正弦](Trigonometry.md#arcsine) | `arcsine` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [反余弦](Trigonometry.md#arccosine) | `arccosine` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [双参数反正切](Trigonometry.md#atan2) | `atan2` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |

## 逻辑

| 节点 | 键 | 图类型 | 阶段 |
|---|---|---|---|
| [比较](Logic.md#compare) | `compare` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [选择](Logic.md#select) | `select` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |

## 向量

| 节点 | 键 | 图类型 | 阶段 |
|---|---|---|---|
| [拆分](Vector.md#split) | `split` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [合并](Vector.md#combine) | `combine` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [点积](Vector.md#dot) | `dot` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [叉积](Vector.md#cross) | `cross` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [长度](Vector.md#length) | `length` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [距离](Vector.md#distance) | `distance` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [归一化](Vector.md#normalize) | `normalize` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |

## 颜色

| 节点 | 键 | 图类型 | 阶段 |
|---|---|---|---|
| [向量转颜色](Color.md#asColor) | `asColor` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [颜色转向量](Color.md#asVector) | `asVector` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [灰度](Color.md#grayscale) | `grayscale` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [饱和度](Color.md#saturation) | `saturation` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [对比度](Color.md#contrast) | `contrast` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |

## 纹理

| 节点 | 键 | 图类型 | 阶段 |
|---|---|---|---|
| [采样二维纹理](Texture.md#sampleTexture) | `sampleTexture` | 光照 / 屏幕滤镜 | 片元 |
| [纹理尺寸](Texture.md#textureSize) | `textureSize` | 光照 / 屏幕滤镜 | 片元 |
| [场景深度](Texture.md#sceneDepth) | `sceneDepth` | 屏幕滤镜 | 片元 |
| [场景法线](Texture.md#sceneNormal) | `sceneNormal` | 屏幕滤镜 | 片元 |
| [场景位置](Texture.md#scenePosition) | `scenePosition` | 屏幕滤镜 | 片元 |
| [屏幕纹素大小](Texture.md#screenTexelSize) | `screenTexelSize` | 屏幕滤镜 | 片元 |
| [采样屏幕输入](Texture.md#sampleInput) | `sampleInput` | 屏幕滤镜 | 片元 |
| [输入尺寸](Texture.md#inputSize) | `inputSize` | 屏幕滤镜 | 片元 |

## UV

| 节点 | 键 | 图类型 | 阶段 |
|---|---|---|---|
| [平铺与偏移](UV.md#tilingOffset) | `tilingOffset` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [平移](UV.md#pan) | `pan` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [旋转](UV.md#rotate) | `rotate` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [极坐标](UV.md#polar) | `polar` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [序列帧](UV.md#flipbook) | `flipbook` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |

## 程序生成

| 节点 | 键 | 图类型 | 阶段 |
|---|---|---|---|
| [0～1 波形](Procedural.md#wave01) | `wave01` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [渐变](Procedural.md#gradient) | `gradient` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [棋盘格](Procedural.md#checkerboard) | `checkerboard` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [哈希](Procedural.md#hash) | `hash` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
| [值噪声](Procedural.md#noise) | `noise` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |

## 导数

| 节点 | 键 | 图类型 | 阶段 |
|---|---|---|---|
| [DDX](Derivative.md#ddx) | `ddx` | 光照 / 屏幕滤镜 | 片元 |
| [DDY](Derivative.md#ddy) | `ddy` | 光照 / 屏幕滤镜 | 片元 |
| [导数宽度](Derivative.md#fwidth) | `fwidth` | 光照 / 屏幕滤镜 | 片元 |

## 输出

| 节点 | 键 | 图类型 | 阶段 |
|---|---|---|---|
| [输出](Output.md#output) | `output` | 光照 / 屏幕滤镜 | 顶点（光照）或片元 |
