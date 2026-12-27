# 逻辑

[全部节点](README.md) | [端口类型与默认值](../Types.md) | [编译结果](../Performance.md)

公式使用 HLSL 风格伪代码。展开示例可查看包含转换节点在内的完整连线及实际指令。结果取决于连线与常量。

[比较](#compare) / [选择](#select)

<a id="compare"></a>

## 比较

`compare` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

按所选关系逐分量比较，返回数值遮罩。

**模式**　`0` 等于 / `1` 不等于 / `2` 小于 / `3` 小于等于 / `4` 大于 / `5` 大于等于。默认选择模式 0。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | A | `a` | 动态 | `0` |
| 输入 | B | `b` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

公式展示相等模式。判断近似相等时，可比较 A 与 B 之差的绝对值是否小于容差。

**着色器等效表达式**

```hlsl
out = (A == B) ? 1 : 0
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 比较 / A
- UV / V → 比较 / B
- 比较 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SWZ  R1, UV0  aux=1  [coord]
002  CMP  R0, R0, R1  aux=0  [node]
Metallic = R0
```

</details>

[阶跃](Range.md#step) | [选择](Logic.md#select) | [索引](README.md)

<a id="select"></a>

## 选择

`select` | 光照 / 屏幕滤镜 | 顶点（光照）或片元

通过数值条件在两个值之间选择。

| 方向 | 端口 | 键 | 类型 | 未连接时 |
|---|---|---|---|---|
| 输入 | 条件 | `a` | 动态 | `0` |
| 输入 | 真 | `b` | 动态 | `1` |
| 输入 | 假 | `c` | 动态 | `0` |
| 输出 | 输出 | `out` | 动态 | — |

负数在内的所有非零值都会选择真分支。两个输入都可能产生采样开销。

**着色器等效表达式**

```hlsl
out = condition != 0 ? whenTrue : whenFalse
```

<details><summary>光照图连线示例与实际编译结果</summary>

- UV / U → 选择 / 条件
- 选择 / 输出 → 输出 / 金属度

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SELECT_RII  R0, R0, 1, 0  aux=0  [node]
Metallic = R0
```

</details>

[比较](Logic.md#compare) | [线性插值](Range.md#lerp) | [索引](README.md)
