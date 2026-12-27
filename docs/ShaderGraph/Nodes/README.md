# Node Library

[Shader Reference](../README.md) | [Port types](../Types.md) | [Compiler output](../Performance.md)

Choose a category, then pick a node in the page outline. For a direct lookup, search any of the 92 nodes by name or stable key. Graph and Stage show where the editor accepts the node.

The figures illustrate individual operations. Expand a listing to see the actual wiring and instructions for a separate test graph. The [source graph collection](/data/graph-examples.json) uses the same keys. Node formulas use [shader-style pseudocode](../Types.md#numeric-conventions).

| Category | What it does |
|---|---|
| [Input (11)](Input.md) | Supply constants, parameters, texture coordinates and the level clock. |
| [Geometry (12)](Geometry.md) | Read positions, directions and normals. |
| [Math (20)](Math.md) | Calculate each component independently. |
| [Range (8)](Range.md) | Limit, remap and blend values. |
| [Trigonometry (5)](Trigonometry.md) | Convert between angles and circular motion. |
| [Logic (2)](Logic.md) | Turn a comparison into a numeric mask or choose between two values. |
| [Vector (7)](Vector.md) | Pack, unpack and measure vectors. |
| [Color (5)](Color.md) | Convert between RGB and numeric vectors or adjust image contrast and saturation. |
| [Texture (8)](Texture.md) | Sample an image or read its dimensions. |
| [UV (5)](UV.md) | Transform texture coordinates before sampling. |
| [Procedural (5)](Procedural.md) | Generate a repeating pattern, mask or gradient without an image asset. |
| [Derivative (3)](Derivative.md) | Measure changes between neighboring fragments for edge detection and smoothing. |
| [Output (1)](Output.md) | Route values to the fixed destinations of a Lit material or a Screen Filter. |

## Input

| Node | Key | Graph | Stage |
|---|---|---|---|
| [Float](Input.md#float) | `float` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Vector2](Input.md#float2) | `float2` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Vector3](Input.md#float3) | `float3` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Vector4](Input.md#float4) | `float4` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Color](Input.md#color) | `color` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [HDR Color](Input.md#hdrColor) | `hdrColor` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Property](Input.md#property) | `property` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Level Time](Input.md#time) | `time` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [UV](Input.md#uv) | `uv` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Screen Position](Input.md#screenPosition) | `screenPosition` | Lit / Screen Filter | Fragment |
| [Material Inputs](Input.md#material) | `material` | Lit | Fragment |

## Geometry

| Node | Key | Graph | Stage |
|---|---|---|---|
| [Object Position](Geometry.md#positionOS) | `positionOS` | Lit | Vertex |
| [Object Normal](Geometry.md#normalOS) | `normalOS` | Lit | Vertex |
| [World Position](Geometry.md#positionWS) | `positionWS` | Lit | Fragment |
| [World Normal](Geometry.md#normalWS) | `normalWS` | Lit | Fragment |
| [View Direction](Geometry.md#viewWS) | `viewWS` | Lit | Fragment |
| [Vertex Color](Geometry.md#vertexColor) | `vertexColor` | Lit | Vertex (Lit) or fragment |
| [Tangent](Geometry.md#tangent) | `tangent` | Lit | Fragment |
| [Bitangent](Geometry.md#bitangent) | `bitangent` | Lit | Fragment |
| [Transform Direction](Geometry.md#transformDirection) | `transformDirection` | Lit | Fragment |
| [Normal Unpack](Geometry.md#normalUnpack) | `normalUnpack` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Normal Strength](Geometry.md#normalStrength) | `normalStrength` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Normal Blend](Geometry.md#normalBlend) | `normalBlend` | Lit / Screen Filter | Vertex (Lit) or fragment |

## Math

| Node | Key | Graph | Stage |
|---|---|---|---|
| [Add](Math.md#add) | `add` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Subtract](Math.md#subtract) | `subtract` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Multiply](Math.md#multiply) | `multiply` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Divide](Math.md#divide) | `divide` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [One Minus](Math.md#oneMinus) | `oneMinus` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Negate](Math.md#negate) | `negate` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Absolute](Math.md#absolute) | `absolute` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Sign](Math.md#sign) | `sign` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Power](Math.md#power) | `power` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Fourth Power](Math.md#fourthPower) | `fourthPower` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Square Root](Math.md#squareRoot) | `squareRoot` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Reciprocal](Math.md#reciprocal) | `reciprocal` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Exponential (Base 2)](Math.md#exp2) | `exp2` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Logarithm (Base 2)](Math.md#log2) | `log2` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Floor](Math.md#floor) | `floor` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Ceiling](Math.md#ceiling) | `ceiling` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Round](Math.md#round) | `round` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Truncate](Math.md#truncate) | `truncate` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Fraction](Math.md#fraction) | `fraction` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Remainder](Math.md#remainder) | `remainder` | Lit / Screen Filter | Vertex (Lit) or fragment |

## Range

| Node | Key | Graph | Stage |
|---|---|---|---|
| [Minimum](Range.md#minimum) | `minimum` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Maximum](Range.md#maximum) | `maximum` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Clamp](Range.md#clamp) | `clamp` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Saturate](Range.md#saturate) | `saturate` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Lerp](Range.md#lerp) | `lerp` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Step](Range.md#step) | `step` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Smoothstep](Range.md#smoothstep) | `smoothstep` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Remap](Range.md#remap) | `remap` | Lit / Screen Filter | Vertex (Lit) or fragment |

## Trigonometry

| Node | Key | Graph | Stage |
|---|---|---|---|
| [Sine](Trigonometry.md#sine) | `sine` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Cosine](Trigonometry.md#cosine) | `cosine` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Arcsine](Trigonometry.md#arcsine) | `arcsine` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Arccosine](Trigonometry.md#arccosine) | `arccosine` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Atan2](Trigonometry.md#atan2) | `atan2` | Lit / Screen Filter | Vertex (Lit) or fragment |

## Logic

| Node | Key | Graph | Stage |
|---|---|---|---|
| [Compare](Logic.md#compare) | `compare` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Select](Logic.md#select) | `select` | Lit / Screen Filter | Vertex (Lit) or fragment |

## Vector

| Node | Key | Graph | Stage |
|---|---|---|---|
| [Split](Vector.md#split) | `split` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Combine](Vector.md#combine) | `combine` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Dot Product](Vector.md#dot) | `dot` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Cross Product](Vector.md#cross) | `cross` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Length](Vector.md#length) | `length` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Distance](Vector.md#distance) | `distance` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Normalize](Vector.md#normalize) | `normalize` | Lit / Screen Filter | Vertex (Lit) or fragment |

## Color

| Node | Key | Graph | Stage |
|---|---|---|---|
| [Vector to Color](Color.md#asColor) | `asColor` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Color to Vector](Color.md#asVector) | `asVector` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Grayscale](Color.md#grayscale) | `grayscale` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Saturation](Color.md#saturation) | `saturation` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Contrast](Color.md#contrast) | `contrast` | Lit / Screen Filter | Vertex (Lit) or fragment |

## Texture

| Node | Key | Graph | Stage |
|---|---|---|---|
| [Sample Texture 2D](Texture.md#sampleTexture) | `sampleTexture` | Lit / Screen Filter | Fragment |
| [Texture Size](Texture.md#textureSize) | `textureSize` | Lit / Screen Filter | Fragment |
| [Scene Depth](Texture.md#sceneDepth) | `sceneDepth` | Screen Filter | Fragment |
| [Scene Normal](Texture.md#sceneNormal) | `sceneNormal` | Screen Filter | Fragment |
| [Scene Position](Texture.md#scenePosition) | `scenePosition` | Screen Filter | Fragment |
| [Screen Texel Size](Texture.md#screenTexelSize) | `screenTexelSize` | Screen Filter | Fragment |
| [Sample Input](Texture.md#sampleInput) | `sampleInput` | Screen Filter | Fragment |
| [Input Size](Texture.md#inputSize) | `inputSize` | Screen Filter | Fragment |

## UV

| Node | Key | Graph | Stage |
|---|---|---|---|
| [Tiling and Offset](UV.md#tilingOffset) | `tilingOffset` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Pan](UV.md#pan) | `pan` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Rotate](UV.md#rotate) | `rotate` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Polar Coordinates](UV.md#polar) | `polar` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Flipbook](UV.md#flipbook) | `flipbook` | Lit / Screen Filter | Vertex (Lit) or fragment |

## Procedural

| Node | Key | Graph | Stage |
|---|---|---|---|
| [Wave 01](Procedural.md#wave01) | `wave01` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Gradient](Procedural.md#gradient) | `gradient` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Checkerboard](Procedural.md#checkerboard) | `checkerboard` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Hash](Procedural.md#hash) | `hash` | Lit / Screen Filter | Vertex (Lit) or fragment |
| [Value Noise](Procedural.md#noise) | `noise` | Lit / Screen Filter | Vertex (Lit) or fragment |

## Derivative

| Node | Key | Graph | Stage |
|---|---|---|---|
| [DDX](Derivative.md#ddx) | `ddx` | Lit / Screen Filter | Fragment |
| [DDY](Derivative.md#ddy) | `ddy` | Lit / Screen Filter | Fragment |
| [Fwidth](Derivative.md#fwidth) | `fwidth` | Lit / Screen Filter | Fragment |

## Output

| Node | Key | Graph | Stage |
|---|---|---|---|
| [Output](Output.md#output) | `output` | Lit / Screen Filter | Vertex (Lit) or fragment |
