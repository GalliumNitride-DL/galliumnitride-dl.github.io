# DLFC 0.5 runtime recipes

Examples are `tools/call` parameters. Substitute the live document handle, revision and resource IDs. Check live schema names before writing against another version.

## Find a broken link

1. Read `level_checks`. Use `objects` with `search` for a candidate name, then `id` for the complete object and its editable `fields`. For duplicate objects, trace each parent. Names can change. IDs identify a particular object.
2. Read `asset_info` by `kind` and optional `id`. Trace immediate users one link at a time, for example Texture → Material → Mesh owner. Check slot `origin` as well as `materialId`. A shared default may reach many objects.
3. For a signal, use `broadcasts` with `operation: "read"` and inspect senders and receivers as well as recent activity. Resolve object IDs, attachment IDs, property IDs and track IDs separately. A script can also send a channel. Searching names in source cannot prove the wiring.

If the client exposes only pure reads, inspect Trigger actions, object and material tracks, Script asset definitions and accessible attachment overrides in returned fragments. A default channel value may be overridden or disabled. Scene tracks and Scene attachments can remain out of view. Name every unverified scope. A clean Level Check cannot establish that a particular receiver exists or that a message actually fired.

```json
{"name":"broadcasts","arguments":{"document":"DOCUMENT","revision":12,"operation":"read","offset":0,"limit":50}}
```

Only rename on request. Merging two connected channels requires `merge: true`. Preserve unrelated Trigger actions by reading and replacing the complete ordered list through `trigger_actions`. Declared wiring follows a rename. Hard-coded Lua strings require separate review.

## Position objects

Use `object_edit` with `operation: "create"` and a kind from `editor_state.objectKinds`. Read the returned ID. Apply parent-relative transforms via `set_properties`. Each batch accepts 1–128 distinct object/component/field tuples. Root fields include `Name`, `Enabled`, `LocalPosition`, `LocalEulerAngles` and `LocalScale`. Discover valid `component` and `property` keys from the object's `fields`.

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

For mesh slots, read `materialSlots`. Use `expectedMeshId` to guard against a mesh swap. Changing `MeshId` on an overridden mesh requires an explicit `SlotOverrides` decision. Match slots by ID, never by list order. If a reparent would require unsupported shear, report the failed move and keep the existing pose.

## Inspect motion without disturbing the view

Use `animation` with `operation: "read"`. Subject = `object:ID`, `material:ID` or `environment`. The returned `properties` describe available paths, widths, limits, deltas and `keyModes`. An empty `keyModes` excludes keyframes, including on Follow Cameras. Use the reported paths for exposed graph properties.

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

This samples at level time 5 seconds with a hypothetical last broadcast start at 4 seconds. Map **track IDs** to times in [0, sample time]. Omitted Broadcast tracks stay idle. Check `values[path].writer` and `value`. A null writer indicates no contributing animation node. Sampling does not run Lua, physics or Triggers.

For edits, preserve the full returned `tracks` collection in `operation: "replace"`. A key time is local to its node. A Game Start track uses elapsed level time. A Broadcast track uses time since the last dispatch. Check before, during and after the change. An empty replacement deletes the collection.

## Diagnose a checkpoint or playtest

- Use `waypoint` with `read` to get world positions and level times. `insert` uses the right neighbor's index. `append` creates a default extension. Use `edit` separately for an explicit point. A teleport arrival must immediately follow a regular point at the same time.
- Use `crown` with `read` to inspect proposed `lineRows`. Editing manual `Lines` uses world position, rotation, next way, speed, vertical speed and controllability for each Line. Recording is an explicit state change.
- With permission to playtest, `playback` → `enter` requires prior local approval for active scripts. Check `run_events` before a `tap`. Distinguish starting a run, making a turn and continuing after a restore.
- Inspect `destinations` for a valid Crown ID. A successful `respawn` waits for a fresh input. Verify the attempt and destination before issuing `tap`. Future pickups and broadcasts can be lost. `restart` creates a fresh script runtime.
- For visual verification, capture `screenshot` with `source: "camera"` for the composed frame or `"viewport"` for the editing view. Include the observed timestamp. A screenshot cannot prove collision or script behavior.
