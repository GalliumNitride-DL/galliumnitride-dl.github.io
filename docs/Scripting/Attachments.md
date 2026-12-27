# Attaching and reusing scripts

A script asset contains the Lua source, a target and a set of properties. An attachment tells DLFC where to run the asset. Its property values can differ from the defaults on the asset.

| Target | Attach in | `ctx.owner` |
|---|---|---|
| Scene | Level Settings → Scripts | `nil` |
| Object | Select an object, then Inspector → Scripts | That object |
| Trigger | Select a Trigger, then Inspector → Scripts | That Trigger |

A Scene asset can run once per level. A reusable Object asset creates a separate instance on each attachment. Changing its source affects all instances. Drag the grip beside an attachment to change execution order within that list.

## Try the built-in bridge script

1. Put a Line on a path through a Trigger. Set the Trigger to **Enter** and **Repeatable**. Create **Assets → + → Create → Script → Open Bridge (Trigger)**. Select your Trigger and choose **Inspector → Scripts → + Add Script → OpenBridge**. The Open Bridge example creates an output called `Bridge.Open`.
2. Assign **Runner** to the Line. For a quick first test, set **Visits required** to 1 on this attachment. The script asset keeps its original default of 3. Setting this to 3 requires three separate accepted entries.
3. Give a bridge object an animation track that listens for `Bridge.Open`. Add a Position node. Check the connection in **Window → Broadcasts**.
4. In **Window → Script**, select **Validate**. Review **Diagnostics**, then start Playtest and approve only after reviewing the source. Tap to start. The bridge moves after the Line enters. The example sends on every accepted visit at or above the threshold.
5. Attach the same script to a second Trigger. Each attachment has its own visit counter. Create **Turn Meter (Scene)** in Assets, attach it in **Level Settings → Scripts → + Add Script** and assign the Line. It draws a bar for up to eight successful turns. Try jumping back to a Crown.

### Compare an override with the default

Leave **Visits required** at 3 in the Script sidebar, then change the value to 5 on a Trigger in the Inspector. Playtest five separate entries into that repeatable Trigger. The fifth accepted entry sends the first broadcast. A second Trigger using the default still needs three entries. Reset the first attachment’s field to restore its default.

If the broadcast never arrives, click the missing Runner entry in **Diagnostics**, assign the Line in the Inspector and try again. Use **Attachments** above the source to return to the Trigger.

## Edit the asset

- **Assets → + → Create → Script** and the Script pane's **+** offer blank Object and Scene scripts followed by three examples. To change where an asset can run, select it in Assets and change **Target**. Remove incompatible attachments first. Scene callbacks receive events from the whole level and have no owner. Review code that uses `ctx.owner` or expects a Trigger before switching.
- Use **+ Add Script** to choose an existing compatible asset. Drag the grip to change execution order. Multiple selected objects can receive the same script. Edit, reorder or remove their attachments together when the lists contain the same scripts in the same order. Each instance retains its own values until you edit them.
- Expand **Script Properties** in the sidebar. Drag to reorder fields. Right-click a field for **Copy Accessor** or **Delete Property**. Reset overrides before deleting a property. Deleting a script asset also removes every attachment after confirmation. One undo restores the asset, order and overrides.
- While typing, **Ctrl+Z** undoes the latest burst of typing in this script. Use **Ctrl+Y** or **Ctrl+Shift+Z** to redo. A pause, a line break or a paste starts a separate step. When a different edit is next in history, use the main Edit menu. Playtest locks undo and redo and starts a fresh runtime log. Current configuration issues can still appear.

## Attachment menus and text size

Right-click the attachment header to open its menu. The button on the right removes the attachment. **Copy Attachment** saves a copy for this level. **Paste as New** inserts a separate instance after the selected one. Right-click the **Scripts** heading or the Add row to append a copy, including to an empty list. The script must support the destination.

**Paste as Values** works between attachments of the same script. It copies the enabled state and overrides while preserving the destination ID and order. **Change Script** keeps the slot and enabled state and starts with the new script's defaults. Undo restores the previous settings.

The percentage dropdown in the Script toolbar scales code and line numbers from 80% to 200%. This preference is local to your editor. Save the level to keep your embedded Lua source.

Use **Copy Accessor** to paste the exact property expression into the script. Update any references after renaming a property key. A channel rename updates declared broadcast fields, while channel strings typed directly into Lua stay unchanged.

[Script properties](Context/Properties.md) lists the available field types and their rules.
