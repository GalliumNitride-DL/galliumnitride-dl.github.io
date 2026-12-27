# 导数

[全部节点](README.md) | [端口类型与默认值](../Types.md) | [编译结果](../Performance.md)

公式使用 HLSL 风格伪代码。展开示例可查看包含转换节点在内的完整连线及实际指令。结果取决于连线与常量。

[DDX](#ddx) / [DDY](#ddy) / [导数宽度](#fwidth)

<a id="ddx"></a>

## DDX

`ddx` | 光照 / 屏幕滤镜 | 片元

估算沿屏幕 X 方向相邻片元的有符号差值。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

可试用 U 渐变。斜率随投影和分辨率变化。导数不能依赖另一个导数。

**着色器等效表达式**

```hlsl
out = ddx(In)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → DDX / 输入
- DDX / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  DDX  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[DDY](Derivative.md#ddy) | [导数宽度](Derivative.md#fwidth) | [索引](README.md)

<a id="ddy"></a>

## DDY

`ddy` | 光照 / 屏幕滤镜 | 片元

估算沿屏幕 Y 方向相邻片元的有符号差值。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

只关心大小时请取绝对值。DDX、DDY 和 Fwidth 不能嵌套。

**着色器等效表达式**

```hlsl
out = ddy(In)
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → DDY / 输入
- DDY / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  DDY  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[DDX](Derivative.md#ddx) | [导数宽度](Derivative.md#fwidth) | [索引](README.md)

<a id="fwidth"></a>

## 导数宽度

`fwidth` | 光照 / 屏幕滤镜 | 片元

估算一个像素在输入信号中的变化宽度。

![以 2 × 2 像素组计算 13 × 13 棋盘格的变化宽度。](/media/shader-graph/fwidth.png)

_以 2 × 2 像素组计算 13 × 13 棋盘格的变化宽度。_

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 输入 | `a` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

在阈值两侧用该宽度设定平滑阶跃的边界，可柔化轮廓。请在信号转成二值遮罩之前计算宽度。

**着色器等效表达式**

```hlsl
out = abs(ddx(In)) + abs(ddy(In))
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 导数宽度 / 输入
- 导数宽度 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  6 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  DDX  R1, R0  aux=0  [node]
002  ABS  R1, R1  aux=0  [node]
003  DDY  R0, R0  aux=0  [node]
004  ABS  R0, R0  aux=0  [node]
005  ADD  R0, R1, R0  aux=0  [node]
Metallic = R0
```

</details>

[DDX](Derivative.md#ddx) | [平滑阶跃](Range.md#smoothstep) | [索引](README.md)
