# Level Statistics and Level Checks

Open **Level Settings** before sharing a level. Statistics describe the contents. Checks locate configuration problems you can fix in the editor.

## Resolve an issue

1. Choose **Level Checks → Check Level**. Expand an issue to see affected objects, assets or tracks.
2. Select a location. For a Trigger, the number after the name identifies the action in the list.
3. Correct the field and check the level again.

| Finding | What to inspect |
|---|---|
| Missing asset, file, Line or camera | Reassign the reference or import the missing source. Check texture references on materials. |
| Broadcast has no receiver or sender | Open [Broadcasts](triggers.md#trace-a-broadcast) and compare channel names, including capitalization. |
| Invalid Crown data | Check the assigned Crown Icon. For manual Line data use **Update Line Data** after changing the set of Lines. |
| Invalid Sun or cubemap | Choose a directional light and check that all six cubemap faces are equally sized squares. |
| Shader or script setup | Open the corresponding editor, inspect its diagnostics and check the references on the material or attachment. |

A clean report still leaves playability to you. Play from the start, collect a Crown, test a respawn and cross the finish before [sharing a bundle](files.md#before-sending-a-level).

## Read the statistics

Expand **Level Statistics → More** to inspect counts for objects, tracks, nodes, trigger actions, waypoints and assets. Compare the same level before and after adding a complex effect.

- **Unique mesh triangles** counts mesh geometry once. **Placed mesh triangles** includes copies. A hundred copies of a single mesh can have a small unique count and a large placed count.
- **Known file size** covers the files the editor can measure. Check **Unknown files** before using it as a size estimate.
- During particle preview, review **Preview particles**, **Main emissions skipped**, **Child capacity** and **Child systems skipped**. If visible bursts disappear under load, check the [particle limits](particles.md#playback-and-limits).
