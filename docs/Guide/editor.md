# Desktop controls

Use [touch controls](touch.md) for phones and tablets. The desktop workspace also supports touch mode through Preferences.

For an overview of the workspace and its windows, see [Editor interface](interface.md).

## Navigate and edit faster

- **Frame and navigate.** Press **F** to frame the selection. Middle-click a surface to focus it. Scroll over geometry to zoom toward the pointer. Hold the right mouse button and scroll to adjust fly speed for this session. Under **Preferences → General**, set **Camera Smoothing (s)** to zero for an instant response. On touchscreens, pan and pinch with two fingers.
- **Find a reference.** In a picker, search with several words from the name, type and parent path. For example, try the name of an imported model followed by a mesh name. Right-click a populated field on desktop to **Show in Hierarchy** or **Show in Assets**. Use **Clear Reference** when the field allows an empty choice.
- **Trace a dependency.** Right-click an object, asset or populated field and choose **Find References** on desktop. Search by owner or field. Click a result to inspect the owner, or double-click an object to frame it. Results cover direct, explicit links in the level. To trace a texture through a material to a mesh, run the command on the texture, then on the material. Inferred defaults and names inside Lua source are excluded.
- **Assign by dragging.** On desktop, drag an asset tile or a Hierarchy **icon** to a reference value. A cyan outline means the field accepts it. Release to assign or press **Esc** to cancel. Drag the Hierarchy **name** to move an object in the tree. Touch users can use the picker button.
- **Repeat a spacing.** Press **Ctrl+D**, move the copy, then press **Ctrl+D** again to repeat the translation. Each batch is one undo step. Changing selection, rotating, scaling, undoing or making an unrelated edit ends the sequence. A group must move together.
- **Fine-tune values.** Hold **Shift** while dragging a numeric caption for smaller changes or **Alt** for larger ones. Right-click **Reset Property** where a default exists. Reset the whole vector from its caption or one axis from its label. Set move, rotate and scale increments under **Preferences → General** and hold **Ctrl** while dragging a gizmo to snap.
- **Review long lists.** Right-click a collection header or open a track's menu for **Expand All** and **Collapse All**. These commands leave selection and level data alone.

## See farther in the viewport

If distant scenery disappears while editing, increase **Preferences → General → Editor Camera Far Clip**. The distance defaults to 1,000 world units and accepts values from 1 to 100,000. It applies across projects. Camera Preview and playtest use each level camera’s own clipping settings.

## Adjust a number

Drag the slider beside a bounded value such as **Field Of View** or **Smoothness**. Use the number box for a precise value. One drag takes one Undo. In very narrow panes, drag the field name or enter the number directly.

## Compare and copy items

Use the trash button on a shader or script property row to remove it. Shader properties show a confirmation. Clear any script property overrides before removing their definition.

You can keep several waypoints, trigger actions, script attachments, animation nodes or property editors open together. Clicking a title selects it even when you close the row. Clicking a field moves the highlight to that field alone, including across windows. Your Hierarchy selection stays intact. On a container node, the chevron shows or hides its children separately.

**Edit → Copy Object** copies the hierarchy selection. **Paste Object** is available only while objects are on the editor clipboard. Copying a field, node, track, key selection or script attachment replaces that copy. In the Animation pane, right-click a node and choose **Copy Node** to copy that node.
