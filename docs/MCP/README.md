# Use an agent with DLFC 0.5

[Creator guide](../README.md) | [Tool reference](#tool-reference) | [Examples](#examples) | [Troubleshooting](#troubleshooting)

The editor's Model Context Protocol (MCP) server lets an agent inspect and edit **the level currently open in DLFC**. It works with the standalone editor. A Unity project, UnityMCP and a separate helper are unnecessary. You control opening, saving and switching levels. Only you can approve Lua execution in the editor.

## Connect

1. Open the level. For a first trial, use a copy of [Shader Lab](/samples/Shader%20Lab.dlfclevel) and choose **Preferences → MCP → Start Server**. The default port is 47119. Stop the server first to change the port.
2. Choose **Copy Client Configuration**. Add the copied URL as an HTTP MCP server in a client on the same computer. The default is `http://127.0.0.1:47119/mcp`. Use the actual address shown, including `127.0.0.1` and `/mcp`.
3. Ask the agent to call `editor_state` and report the level name, unsaved state and selection without changing anything. Confirm that the name matches your editor. An empty `document` means you need to open a level.
4. After the session choose **Stop Server**. This listener accepts local clients without a token. Only run it while you trust other software on the computer. Source text and screenshots can be visible to the client.

For a client that accepts JSON, the default configuration is

```json
{"url":"http://127.0.0.1:47119/mcp"}
```

### Optional agent skills

Download the ZIP for each skill you want to use. The first request in each row gives you a way to check its behavior.

Extract each skill's ZIP into your client's skills directory. For example, Codex should find `~/.codex/skills/dlfc-level/SKILL.md` in a default installation. The skills carry their own reference data. The live connection is configured separately.

| Skill | First request |
|---|---|
| [`$dlfc-level`](/downloads/dlfc-level.zip) | “Inspect the active level for broken links. Trace the receivers of Bridge.Open. Leave the level and view unchanged.” |
| [`$dlfc-shader-graph`](/downloads/dlfc-shader-graph.zip) | “Explain how Tidal glass uses its material. Compare the full and opaque graph costs without editing.” |
| [`$dlfc-lua`](/downloads/dlfc-lua.zip) | “Draft a turn counter that rewinds on a Crown. Give me field definitions and a test plan.” |

## Tool reference

Use the exact keys and types in the connected server's `tools/list`. Examples below are the `params` of `tools/call`. Most clients construct the surrounding message. Each row marked **Yes** requires the current `document` string and `revision` integer from `editor_state`, **including read and sample operations**. They protect your work if another edit happens in between. Read back after writes. Changes to selection, playback or the view can occur without an undo entry or revision change.

For paged results use zero-based `offset` and `limit` (default 50, range 1–200). Continue until a short page or the reported total. Preserve actual IDs, including capitalization. Use JSON arrays for vectors, colors and collections, and objects for edits. A quoted JSON string is a different value.

### Inspect the level

| Tool | Document + revision | Arguments and result |
|---|---|---|
| `editor_state` | No | No arguments. Returns document, revision, name, selection, selected asset, clock, playtest state, supported object kinds and pane IDs. `saved` indicates a save location. Check `dirty` for unsaved edits. |
| `objects` | No | Page the hierarchy, optionally filtering by `search` in the name. Pass `id` for the object, editable component fields and any material slots. Use the parent chain to disambiguate names. |
| `asset_info` | No | Specify `kind`. Page the assets or add `id` to see one asset and its users. Kinds include `Mesh`, `Model`, `Material`, `Texture`, `Sprite`, `Font`, `Skybox`, `ShaderGraph` and `Script`. |
| `level_checks` | No | No arguments. Returns statistics and issues including broken references and unpaired broadcasts. Script wiring checks leave Lua idle. |
| `history` | Yes | `read` pages newest-first entries, position and save point. `undo`, `redo` and `move` (with `position`) affect the shared undo stack. |
| `broadcasts` | Yes | `read` pages endpoints and recent activity. `rename` takes `from` and `to`. Combining with an existing channel needs `merge: true`. Hard-coded Lua strings remain unchanged. |

### Edit the level

| Tool | Document + revision | Arguments and result |
|---|---|---|
| `object_edit` | Yes | `create` with a `kind` from `objectKinds` returns a new `id`. Optional `name`, `parent` and `index`. `move` and `delete` take `ids`, up to 128. Omit `parent` to move to the root. |
| `set_properties` | Yes | `edits` contains 1–128 entries with `id`, `property`, `value` and optional `component`. Each field can occur once per batch. A batch is one undo step. Use `expectedMeshId` for mesh slot edits. Include `SlotOverrides` explicitly when replacing a mesh with overrides. |
| `selection` | Yes | `select`, `clear`, `copy`, `cut`, `paste`, `duplicate` or `frame`. Supply `ids` when applicable or use the selection. Paste and duplicate return IDs. These operations can change the view or clipboard. |
| `asset_edit` | Yes | `create` with `kind` for a Material, Sprite, Skybox or ShaderGraph (optional `target`). `set` uses `kind`, `id`, `property` and `value`. `remove` takes `kind` and `id`. `import` takes a full local `path` in a saved level. `refresh` refreshes the asset list. |
| `environment` | Yes | Omit `edits` to read. Edit named fields such as `FogEnabled`. `edits.Post.Stack` replaces the ordered effect array. Preserve IDs, settings and graph parameters on unchanged entries. |
| `music` | Yes | `read` inspects the current music. `import` takes a full local `path` for a saved level with no music. Replace an existing song in Level Settings. |
| `job_status` | No | Use the `id` returned by music import. Wait for `complete` or `failed`. Job IDs belong to the current document. |

A script asset can be inspected with `asset_info`. The generic create operation can also make a blank Object script. Source, property definitions and attachments are authored in the **Script** pane and Inspector or Level Settings. Open [Scripting](../Scripting.md) for that workflow.

### Animate and wire events

| Tool | Document + revision | Arguments and result |
|---|---|---|
| `animation` | Yes | Set `subject` to `object:ID`, `material:ID` or `environment`. `read` returns tracks and supported properties. `sample` takes level `time` in seconds and optional `starts`. `replace` writes the entire `tracks` array, up to 64 tracks. Preserve existing IDs, omit new IDs. |
| `trigger_actions` | Yes | `read` the Trigger by `id`. `replace` takes the full ordered `actions` array. An empty array clears actions. |
| `waypoint` | Yes | Use a Line `id`. `read` lists points. `append` extends the path. `insert` uses the right neighbor's `index` to insert a midpoint. `edit` takes `index` and world `position`, `time` or `teleport`. `delete` takes `index`. `clear` removes all points. `record` takes a Boolean `record`. |
| `crown` | Yes | `read` takes a Crown `id` and returns proposed `lineRows`. `record` with `record: true` arms the next run. To enter manual data, use `set_properties` with one world-space `Lines` row per Line. |

Read existing tracks or actions first. Edit a copy of the entire collection. Empty `keyModes` means the property cannot be keyframed on that target. A teleport arrival shares its predecessor's time and cannot be first or immediately follow another teleport arrival.

### Work with shader graphs

| Tool | Document + revision | Arguments and result |
|---|---|---|
| `graph_catalog` | No | Without an ID, page the nodes, port keys, limits and templates. With graph `id`, read full `source`, material users, diagnostics, compiled costs and instructions. Check `environment` separately for filter uses. |
| `graph_validate` | No | Dry-run a graph or its material bindings with `id`, optional `source`, `bindings` and `create`. Check both `isError` and `valid`. No edit occurs. |
| `graph_edit` | Yes | Submit the validated arguments with current document and revision. Supply full source, bindings, or both in one undoable operation. Use `create: true` only with a fresh ID and source. |

Material bindings take `materialId` and optionally typed `overrides` keyed by property ID. Sending `reset: true` clears existing overrides. An empty graph ID switches a material to Standard. Assign Screen Filter graphs to the post-processing stack instead of a material.

### Preview and playtest

| Tool | Document + revision | Arguments and result |
|---|---|---|
| `playback` | Yes | Outside playtest use `play`, `pause`, `stop`, `step`, `seek` with `seconds`, `speed` with `speed` (0.5–2), or `preview` and `fog` with `enabled`. Use `enter`, `tap`, `collections` with `enabled`, `respawn` with a collected Crown `id`, `restart` and `exit` for playtests. |
| `run_events` | No | During playtest, page events and check phase, attempt, available Crown destinations, collection counts and failure cause. `scripts` includes fault counts, timings and up to 20 recent messages when a script runtime is present. |
| `workspace` | Yes | Control panes, navigation, tools or appearance. See below. Some choices change your editor preferences. |
| `screenshot` | No | `source` is `editor`, `viewport`, `camera` (composed result) or `asset` (add `kind` and `id`). Optional `width` and `height` default to 960 × 540 and are capped at 1920 × 1080. PNG image content accompanies the metadata. |

- **Panes** — `show`, `hide`, `float` and `dock` use `pane`. `split` takes a split ID in `pane` and a ratio in `value`. `reset_layout` restores the default arrangement.
- **Viewport** — `tool` takes a named `value`. `orientation` and `pivot` toggle. `orbit`, `pan` and `look` take two numbers in `value`. `fly` and `focus` take three. `zoom` takes a number.
- **Timeline** — `timeline_fit`, `timeline_pan` (normalized `value`) and `timeline_zoom` (numeric `value` and optional anchor `fraction` from 0 to 1).
- **Appearance** — `scale` takes 0 for automatic or 85, 100, 115, 130, 150. `theme` takes `slate` or `neutral`. `opacity` takes 0.5–1. Pass each choice as `value`.

Only start a scripted playtest after reviewing and approving the current revision locally. After a successful `respawn`, inspect `run_events` before sending a separate `tap` to continue. The continue tap leaves the heading unchanged.

## Examples

### Check the document

```json
{"name":"editor_state","arguments":{}}
```

Use the returned handle and revision wherever the examples say `DOCUMENT` and `12`. Look up real IDs for every object or track.

### Sample a bridge without moving the playhead

Read the bridge's animation and find the desired Broadcast track. Here the signal arrived at four seconds. At five seconds the track has advanced one second. `starts` keys are track IDs. Omitted Broadcast tracks stay dormant.

```json
{
  "name": "animation",
  "arguments": {
    "document": "DOCUMENT", "revision": 12,
    "operation": "sample", "subject": "object:BRIDGE_ID",
    "time": 5, "starts": {"TRACK_ID": 4}
  }
}
```

Inspect `values[path].value` and `values[path].writer`. Sampling never fires a Trigger.

### Validate a depth filter without creating it

Choose an unused ID and name. The graph reads forward depth, divides it by ten and limits the result to 0–1. A surface five units ahead should produce 0.5. A successful result has `valid: true` and `program.sceneDepth: true`. Validation leaves the effect stack untouched.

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

### Make a single undoable edit

This example **changes** the bridge's name and parent-relative position. Check the object, its parent and any animation first. After writing, read the object back and compare `level_checks` with the baseline.

```json
{
  "name": "set_properties",
  "arguments": {
    "document": "DOCUMENT", "revision": 12,
    "edits": [
      {"id":"BRIDGE_ID","property":"Name","value":"North Bridge"},
      {"id":"BRIDGE_ID","property":"LocalPosition","value":[0,1,6]}
    ]
  }
}
```

## Troubleshooting

| Result | What to do |
|---|---|
| `no_document`, `user_save_required` | Open or save the level in DLFC. |
| `document_conflict` | Re-read `editor_state`. Stop if the document changed. On the same level, inspect the latest data and reapply only the intended difference. |
| `editor_busy`, `playtest_active` | Finish typing, dragging or using a picker, or end playtest before editing. |
| `animated_property` | Check which track writes the field. Edit that track or leave Preview before editing the base value. |
| `graph_invalid`, `graph_binding` or `valid: false` | Inspect `diagnostic.node`, `diagnostic.port` and the error message. Check stage, type, material mode, users and device limits. Validate again. |
| `bad_arguments`, `edit_rejected` | Read the server schema and target fields again. Look for unsupported properties, wrong types or malformed arrays. |
| Timeout after a change | Refresh document state and read back the target first. A repeated request can create a second object or undo someone else's change. |

For client authors, DLFC accepts JSON-RPC 2.0 via HTTP POST to `/mcp`, `application/json`, protocol `2025-11-25`. Use the exact loopback host and port. Requests with an Origin header are rejected. Each request is limited to 1 MiB and 15 seconds. Inspect protocol errors, tool `isError` and `structuredContent` separately. An HTTP success alone does not establish that the edit succeeded.
