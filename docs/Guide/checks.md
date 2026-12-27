# Level Statistics and Level Checks

The last two sections of **Level Settings** describe the current level. Use **Level Statistics** to see what the level contains and **Level Checks** to locate problems in it.

## Read the statistics

The first few rows show **Objects**, **Animation tracks**, **Assets** and, if available, **Music duration**. Expand **More** for the breakdown.

| Statistic | What the editor counts |
|---|---|
| Objects | Objects in the Hierarchy, including children. The rows for individual object types, Crowns and Diamonds are part of this total. |
| Animation tracks | Tracks on objects, materials and the scene itself. |
| Animation nodes | Nodes in those tracks, including containers and the nodes inside them. A Keyframe node with several keys still counts as one node. |
| Triggers / Trigger actions | The number of Trigger objects and the total number of actions in their lists. |
| Waypoints | Waypoints on all Lines. |
| Broadcast channels | Distinct nonempty message IDs used by Trigger actions and animation tracks. Sending the same message several times still uses one channel. |
| Assets | Entries in the level's asset library, including the contents of imported models. |
| Referenced assets | Distinct assets the checker finds references to. A material used by ten objects counts once. A texture can count because a material refers to it, even if you never placed that material on a Mesh. |
| Unused assets | The difference between **Assets** and **Referenced assets**. Check [Find References](assets.md) before deleting anything. |
| Known file size | Total size in bytes of the source files the editor could measure, including music. A file at the same path counts once. The size of the saved bundle can differ. |
| Unknown files | Files whose size couldn't be determined. An unsaved level might have no folder to check yet. |
| Unique mesh triangles | Triangles in the mesh assets the editor could load. Each mesh counts once, including all its submeshes. |
| Placed mesh triangles | Triangles counted once per Mesh object using the asset, including children. This includes objects outside the camera's view. |
| Unknown meshes | Mesh assets the editor couldn't include in the triangle counts. |
| Music duration / Music format | The track's length in seconds and its file extension. The duration says nothing about where the level ends. |

The triangle counts are useful for comparing two versions of a level. They don't tell you how many triangles a particular camera draws in a frame.

### Particle preview

When you preview a level with [particle systems](particles.md), **More** also shows how the available particle capacity is being used.

| Statistic | Meaning |
|---|---|
| Preview particles | Particles currently alive in the preview. |
| Main emissions skipped | Particles requested by the main emitters that couldn't be emitted within the available capacity. |
| Child capacity | Space reserved for sub-emitters. Some of these slots can be empty. |
| Child systems skipped | Sub-emitter links the preview couldn't allocate within the child system or particle limits. |

## Resolve an issue

Choose **Check Level** to refresh the report. Expand an issue to see all the locations involved. Click a location to select the object or asset in its Inspector, or to open the corresponding track in Animation. In **Action 3**, for example, 3 means the third action on that Trigger.

| Finding | What to check |
|---|---|
| Empty broadcast, no sender or no receiver | In [Broadcasts](triggers.md#trace-a-broadcast), compare the message ID in the Trigger action with the ID on the receiving track. Capitalization matters. A sender or receiver provided only by script can be invisible to this check. |
| Missing file or asset | Check the displayed path and the field using the asset. A material may be missing a texture, a Sprite its source image or the level its music file. Reassign the field or import the missing file. |
| Model or material slot | Check the [model's parts and slots](models.md). A slot override needs a corresponding slot on the Mesh. |
| Missing Line, camera or particle system | Check the target of the indicated action or object reference. It must point to an object of the appropriate type. |
| Crown Icon or Line Data | Check the assigned [Crown Icon](checkpoints.md). For manual Line Data, use **Update Line Data** after changing the set of Lines and review each entry. |
| Particle reference or sub-emitter | Check the custom simulation space, force fields and Trigger volumes. Each sub-emitter must exist, and its children must neither lead back to it nor exceed the nesting limit. |
| Sun Source or cubemap | Use a directional Light for the [sun](lighting.md). A Cubemap needs six square images of equal dimensions. |
| Shader graph or shader assignment | Open the graph and read its compilation error. Check that the assigned graph and its property values are valid for the [material](materials.md) or [screen filter](post-processing.md) using it. |
| Script setup | Check the [attachment](../Scripting/Attachments.md), the script's target and any required property values. |

Run **Check Level** again after making changes. **No issues found** means these checks passed. The editor can't tell whether the player can make a jump, survive a respawn or reach the finish. Test those in Playtest before [sharing the level](files.md#before-sending-a-level).
