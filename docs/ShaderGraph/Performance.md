# Compiler output and limits

[Shader Reference](README.md) | [Node Library](Nodes/README.md)

How many instructions does a [Remap](Nodes/Range.md#remap) node take? That depends on what you connect to it and where you use the result.

Open **Instructions** in the Shader Graph editor and check which material you're previewing. If its rendering mode is **Opaque**, the compiler skips calculations used only for Alpha. Choose **Fade** or **Transparent** if you're inspecting a glass material.

<!-- Screenshot
ID: graph-compiled-instructions
Subject: Reading the compiled graph
Show: Open Instructions for the Remap example below. Include the chosen preview material and the fragment instructions.
-->

## One node, two ways to read it

Wire **UV → U** to **[Remap](Nodes/Range.md#remap) → In** and connect **Out** to **Output → Metallic**. The default ranges map 0…1 to −1…1. For a point where U = 0.75 the raw result is 0.5. We use Metallic to inspect a scalar. To see the entire signed range, inspect the plot in the node entry.

```hlsl
result = to.x + safeDiv(U - from.x, from.y - from.x) * (to.y - to.x)
```

The 0.5 compiler produces the following program for this particular wiring.

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  MAD_RII  R0, R0, 2, -1  aux=0  [node]
Metallic = R0
```

1. **SWZ** extracts U from UV0. The auxiliary value selects the component. The result goes into temporary register R0.
2. **MAD_RII** reads R0 and two embedded constants, multiplies by 2 and adds −1. The default ranges eliminated subtraction of zero and division by one. The old value in R0 is no longer needed, so the compiler reuses its slot.
3. **Metallic = R0** routes the result. Brackets identify the source nodes in this example. Neither label adds an instruction.

Try replacing U with a **Float** set to 0.75. Constant inputs let the compiler compute the result in advance. Try an exposed Float instead. Its value can vary by instance without varying across a triangle.

Under each node, expand the listing to see the complete example, including adapters and its output. Find the stable node key in the [source graphs and compiler results](/data/graph-examples.json). In the editor, hover over a short mnemonic for the full opcode. **Copy Instructions** includes raw words and source IDs.

## Where time goes

| Counter | What it measures | What to try |
|---|---|---|
| CPU | Uniform expressions evaluated outside the per-vertex and per-pixel programs | Keep time and exposed parameters separate from UV math until needed. |
| Vertex | Instructions per vertex | More subdivisions make ripples smoother and add work. |
| Fragment | Instructions per shaded pixel | Compare at the actual screen coverage. Overlapping glass can shade one pixel repeatedly. |
| Samples | Emitted texture or scene reads | Reuse a sample's channels. Each filter processes the image again. |
| Registers | Temporary values needed simultaneously | Finish a branch before combining many independent values. A long, simple chain can use fewer slots than a short, wide graph. |

Try to keep common effects within **12 vertex instructions, 16 fragment instructions and two reads**. These are planning targets. Longer stage programs use structured buffers and need device support. Test the largest visible surface on the slowest intended device. Instruction counts alone cannot predict frame time.

## Limits in 0.5

| Scope | Limit |
|---|---|
| Source | 128 nodes including Output, 256 connections, 64 dependency levels, 128 KiB per graph |
| Properties | Eight numeric or color declarations and two texture declarations. A filter reserves a slot for its input and can sample one additional texture. |
| Stage | 256 instructions and eight live registers per stage |
| Fragment reads | Eight for Lit, sixteen for Screen Filter. Sampling uses bilinear filtering at mip zero for graph textures. |
| Level | 64 graphs, 256 materials with graph bindings or overrides, 2 MiB combined graph and material override data |

## When the image looks wrong

- **A wire is rejected.** Use **Show Node** if available. Check [types and stages](Types.md). An invalid edit leaves the last valid graph intact.
- **A material is magenta.** Reopen its graph, check the diagnostic, confirm the intended mode and cut the longest branch down to one input. Keep a copy before changing a shared graph.
- **A filter seems to do nothing.** Try inverting Sample Input first. For scene reads, check [camera coverage](../Guide/post-processing.md#read-depth-and-normals-in-a-screen-filter). Missing required buffers can pass the previous image through unchanged.
- **A texture looks flat white.** Inspect both the wire from the property and the assigned texture on the current instance. An empty slot samples white.
