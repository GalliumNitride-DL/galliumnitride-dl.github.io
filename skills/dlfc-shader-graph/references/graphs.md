# Wiring DLFC 0.5 graphs

## Choose an output

| Target | Valid output input keys | Caveats |
|---|---|---|
| `Lit` | `offset`, `baseColor`, `emission`, `metallic`, `smoothness`, `alpha`, `normalTS` | Offset is object-space displacement. Physics stays unchanged. Empty fragment sockets inherit material inputs. |
| `ScreenFilter` | `baseColor`, `emission` | `sampleInput` is the preceding color image. An effect owns its graph parameters. No material binding. |

Exactly one permanent `output` node. Check availability for the target and all upstream dependencies. The first stage restriction encountered can invalidate an otherwise generic arithmetic chain. Textures and derivatives require the fragment stage. Derivatives cannot be nested. A generic UV port with no wire usually uses UV0. A scene buffer node defaults to screen UV. An unwired Time port on Pan or Wave 01 reads level seconds.

- `Float` can fill each vector or RGB component. Use Split/Combine for widths and explicit vector/color conversions. A `Color` graph value is three channels, each 0–1. `HDRColor` accepts RGB up to 65504. Give Alpha its own channel.
- Texture properties use `type: "Texture2D"` with `textureId`. Numeric defaults and overrides use `type` and `values` arrays of the proper length. Only `Float` supports `min` and `max`. Reference properties using their ID, never the display label.
- Use `kind` and port keys, preserving case. Set `option` by zero-based index. Keep node IDs unique. Each destination input receives at most one wire. For an existing graph, edit a copy of `source` and submit the whole graph. Omit `source` to change just material bindings.
- For Lit use Opaque, Fade or Transparent. Standard supports Cutout. Opaque discards alpha-only execution but keeps the wires. Fade and Transparent skip depth writes and shadow casting. UV1 can control detail sampling. Tangents still come from UV0.
- Screen Filter scene depth and world normals describe opaque geometry. They exclude earlier color distortions and blended objects. Check camera composition when a depth-dependent effect passes through unchanged. Inspect `program.sceneDepth` and `program.sceneNormals`.

## Validate a filter

This `tools/call` parameter object generates a grayscale ramp from eye depth, reaching white at ten units. Use a fresh graph ID and name. Validation cannot add an effect to the stack.

```json
{
  "name": "graph_validate",
  "arguments": {
    "id": "mcp_depth_demo",
    "create": true,
    "source": {
      "name": "Eye Depth 10",
      "target": "ScreenFilter",
      "displacement": 0,
      "nodes": [
        {"id":"depth","kind":"sceneDepth","x":0,"y":0},
        {"id":"scale","kind":"divide","x":240,"y":0,
         "inputs":{"b":{"type":"Float","values":[10]}}},
        {"id":"mask","kind":"saturate","x":480,"y":0},
        {"id":"output","kind":"output","x":720,"y":0}
      ],
      "edges": [
        {"from":"depth","output":"out","to":"scale","input":"a"},
        {"from":"scale","output":"out","to":"mask","input":"a"},
        {"from":"mask","output":"out","to":"output","input":"baseColor"}
      ]
    }
  }
}
```

After an authorized graph creation, verify the graph independently before editing the stack. Read `environment`, preserve the complete ordered array and its existing IDs, and write `edits.Post.Stack` if requested. The stack edit is a separate operation. Check errors after each step. If a later operation fails, report which changes landed.

## Validate an exposed parameter override

Use an actual Lit graph ID, a material assigned to it and the exposed property's stable ID and exact type. A nonempty `bindings` array changes the listed materials on commit. This example assumes an exposed HDR Color with ID `glow`.

```json
{
  "name": "graph_validate",
  "arguments": {
    "id": "GRAPH_ID",
    "bindings": [{
      "materialId": "MATERIAL_ID",
      "overrides": {"glow": {"type": "HDRColor", "values": [0.2, 0.6, 2]}}
    }]
  }
}
```

To reassign a material to Standard use an empty `id` without `source`. `reset: true` explicitly discards the previous overrides on that binding. Check shared material users and existing animation tracks before making such a change.

## Interpret costs

Read `program.cpu`, `vertex`, `fragment`, `registers` and `samples`. Compare `opaqueProgram` when applicable. Additional scene samples can be more expensive than arithmetic. A direct wire can compile to zero instructions. Unused branches, constants and uniform arithmetic can disappear from GPU listings. A node's sample listing is illustrative. Actual costs depend on its wiring and rendering mode. Use the live `limits` and respect device validation before making portability claims.
