# Scripting

You can use [Triggers](Guide/triggers.md) to send a broadcast when the Line enters an area. But what if you only want to send it the third time the Line enters? You need some way to remember how many times this has happened.

**Scripts** let you write your own logic in Lua. A script can remember a value between events, respond to a turn, modify an object or draw on the camera image. See the [Scripting Reference](Scripting/README.md) for the functions and properties available to you.

There are two places where you'll come across scripts in the editor.

- A **Script** in Assets contains the Lua code and the definitions of the properties you want to expose.
- A script **attachment** in the Inspector or Level Settings tells the editor where to run it and what values to give those properties.

You can attach the same script to several objects. They share the code, but each attachment has its own property values and its own copy of the script's local variables. In the example above, each Trigger can keep its own count.

> Scripts run in an approved local **Playtest**. Opening a level, scrubbing the Timeline or turning on **Preview** leaves the code idle.

## Script asset

**Assets → + → Create → Script** and the **+** button in the Script window offer two blank scripts, **Object Script** and **Scene Script**. **Turn Meter (Scene)**, **Visibility (Object)** and **Open Bridge (Trigger)** include sample code and properties.

| Inspector field | Function |
|---|---|
| Name | Identifies the asset in Assets, the Script window and its attachments. |
| Target | Determines where you can attach the script and which events it can receive. You can change the target if every existing attachment fits the new one. |
| Edit Script | Opens the code and property definitions shared by all attachments. |
| Properties and Attachments | Counts the fields defined on the asset and the instances using it in this level. An asset with no attachments won't run. |

### Target

The object a script is attached to is called its **owner**. **Target** determines which owners you can choose.

| Target | Where to attach it | What it receives |
|---|---|---|
| Scene | **Level Settings → Scripts** | Events across the level, including successful turns of any Line. There is no owner. |
| Object | **Inspector → Scripts** on an object | The owner is available as `ctx.owner`. Object-specific events depend on the owner's part in the event. |
| Trigger | **Inspector → Scripts** on a Trigger | An object script restricted to Triggers. Its owner is the Trigger. |

Changing **Target** leaves the source as you wrote it. Check any use of `ctx.owner` when switching to Scene.

> Assigning a Line reference to a property lets the script read that Line. It doesn't make the script an attachment of the Line. See [who receives each callback](Scripting/Lifecycle.md).

## Script window

<!-- Screenshot
ID: script-editor-window
Subject: Script window with Turn Meter open
Show: The source editor, Attachments button, expanded Runner property, and Diagnostics button.
Annotations: A — Source, B — Attachments, C — Script Properties, D — Diagnostics
-->

| Control | Function |
|---|---|
| Script | Selects the asset to edit. The text above the source shows its target. |
| + | Creates an asset. To use an existing one, choose **+ Add Script** on its owner. |
| Script text size | Scales the code and line numbers from 80% to 200%. The default is 100%. This choice stays with your editor. |
| Validate | Checks the syntax of this draft without running it. Use **Diagnostics** to locate a problem. |
| Sidebar | Shows or hides **Script Properties**. |
| Attachments | Lists the places that use this asset. Choose an entry to locate the corresponding attachment. The button is unavailable when the count is zero. |
| Diagnostics | Opens the list of setup issues, syntax errors and messages from the current or most recent run. |

### Editing the source

The code is part of the level. Save the level to keep it. **Tab** inserts four spaces.

While editing a script, **Ctrl+Z** undoes a burst of typing in that script. A pause, line break or paste starts a new step. **Ctrl+Y** or **Ctrl+Shift+Z** redoes it. If the next step in History belongs to another edit, use the main **Edit** menu.

> You can't edit the source, undo or redo during a Playtest.

## Script Properties

Use **Script Properties → +** to choose a field type. Expand the row to edit its definition. The same field then appears on every attachment of this asset.

For example, you might call a field **Number of visits** in the Inspector and use `visits` in Lua. In this case the **Label** is `Number of visits`, the **Key** is `visits` and the expression you use to read it is `ctx.props.visits`.

| Field | Function |
|---|---|
| Label | Name shown to the creator. Change this to improve the wording without changing the Lua expression. A blank label uses the key. |
| Key | Unique, case-sensitive name used by Lua. Use ASCII letters, numbers and underscores. The first character can't be a number. Lua keywords are reserved. Renaming a key requires updating the code that reads it. |
| Accessor | The expression below **Key** reads the current attachment's property. Right-click the property and choose **Copy Accessor** to copy it. |
| Default | Value used by each attachment until you give that attachment an override. |
| Required | Available for Text, Object, Line and the two Broadcast fields. An enabled attachment must supply a nonblank value or a valid reference before it can run. |

### Property types

| Type | Value on the attachment |
|---|---|
| Number | A number that can include a fractional part. |
| Integer | A whole number from −2,147,483,648 to 2,147,483,647. |
| Boolean | A checkbox. Its Lua value is `true` or `false`. |
| Text | A string of up to 4,096 UTF-16 code units. |
| Vector3 | Three components, X, Y and Z. In Lua, edit a copy and assign the vector back. |
| Color | Red, green and blue channels, normally between 0 and 1. The initial alpha is 1. |
| HDR Color | A color whose components can exceed 1. Some destinations limit the result. |
| Object | A reference to any scene object. An empty optional reference gives `nil`. |
| Line | A reference restricted to a Line. An empty optional reference gives `nil`. |
| Broadcast Input | Subscribes this attachment to **OnBroadcast** for a matching channel name. |
| Broadcast Output | Declares a channel this attachment can send to. |

> An optional reference can be empty. A reference that points to a missing object still needs fixing.

Broadcast names are case-sensitive. An empty name makes no connection. Renaming a channel updates declared fields. Check names written directly in the code yourself.

### Reordering and deleting properties

Drag the grip or use **Move Up** and **Move Down** to reorder the fields. To delete a field, first reset its overrides on any attachments that use them. **Delete Property** removes its definition. Check the script for any remaining uses of the key. See [Script properties](Scripting/Context/Properties.md) for access from Lua.

## Scripts on an object or the scene

**+ Add Script** lists existing assets that you can attach here. Expand an attachment to see **Enabled** and the properties defined in the Script window.

If you change one of these values here, it becomes an **override**. This attachment now uses the value you gave it, even if you change the default in the Script window later. All other attachments still use the default or their own overrides.

<!-- Screenshot
ID: script-attachment-overrides
Subject: Script attachment in the Inspector
Show: A Trigger's Open Bridge attachment with a changed property value, with the right-click menu showing the corresponding Reset command.
-->

> To stop an attachment from running, uncheck **Enabled** on the attachment itself. Hiding the object can leave its scripts running. The drawing callback **OnRender** skips hidden owners.

### Execution order

The editor delivers an event to eligible Scene scripts first, then to eligible objects in Hierarchy order, parents before children. On the same owner the list runs from top to bottom. Drag the grip to change that order. See [Order of execution](Scripting/Order.md).

### Attachment menu

Right-click the attachment header. On desktop you can also right-click **Scripts** or the Add row to paste into an empty list.

| Command | Result |
|---|---|
| Edit Script | Opens the shared asset. |
| Change Script | Keeps the slot and its Enabled state. The replacement starts with its own defaults. |
| Copy Attachment | Copies the script reference, Enabled state and overrides for use in this level. |
| Paste as New | Makes a separate attachment after the selected row. Pasting on the section heading appends it. The script must support the destination. |
| Paste as Values | Copies Enabled and overrides between attachments of the same script. The destination keeps its identity and order. |
| Reset followed by a field name | Removes that override. The field follows the asset default again. |
| Reset Overrides | Removes all property overrides on the attachment. |
| Move Up and Move Down | Change the order on this owner. |
| Remove | Removes only the attachment. The row's trash button does the same. |

With several objects selected you can add a compatible script to all of them. To edit, reorder or remove existing attachments together, their lists must contain the same scripts in the same order. Values can differ until you edit them.

Deleting the asset in **Assets** removes all its attachments after confirmation. Undo restores the asset, the attachment order and the overrides.

## Playtest and diagnostics

**Level Checks** and **Validate** check different things. A script may pass both checks and still produce an error when it runs.

| Where to look | What you can check |
|---|---|
| Level Checks | Whether the attachments are set up correctly, including required references. |
| Validate | Whether the selected source is valid Lua syntax. This doesn't run the code. |
| Diagnostics | Setup issues, syntax errors and messages from Playtest. Select an entry to locate its field, attachment or source line when available. |

> Before choosing **Run Scripts**, review the code and its attachments. Approval applies to the open level and the reviewed setup. Changes to scripts or their attachments can require approval again. Switching levels clears approval.

A new Playtest clears the previous runtime log. Current setup issues can still appear. See [Validation and limits](Scripting/Limits.md) for errors and execution budgets.

## What happens after a turn or a respawn?

Returning to a Crown rewinds the Line. A script keeps its local variables and runtime property values. **OnRespawn** gives the script a chance to decide what to keep. Restart creates new instances from the authored values. Stopping Playtest restores the level you were editing.

For example, suppose a cube named **Marker** should rise one unit each time a Line turns, then return to its original height whenever the player respawns. The event belongs to the Line. The cube is just the object we want to move.

![A Line changes direction twice. The marker rises one unit per turn and returns to its initial height on respawn.](/media/lua/marker.svg)

*An accepted turn raises Marker. A tap that only starts the run leaves it where it is.*

This example uses a **Scene Script** attached in **Level Settings**. It has a required **Object** property labeled **Marker**, with the key `marker`. Assign the cube to this field. Give it **Collision → None** and leave its Position free of animation.

```lua
local start
return {
    OnLoad = function(ctx, e)
        start = ctx.props.marker.transform.worldPosition
    end,
    OnLineTurn = function(ctx, e)
        local pose = ctx.props.marker.transform
        pose.worldPosition = pose.worldPosition + Vector3(0, 1, 0)
    end,
    OnRespawn = function(ctx, e)
        ctx.props.marker.transform.worldPosition = start
    end,
}
```

**OnLoad** remembers the original world position. **OnLineTurn** raises the cube on each successful turn. **OnRespawn** uses the saved position, so even turns made before the Crown no longer count. To keep those turns instead, see [counting successful turns across retries](Scripting/Examples.md#count-successful-turns-across-retries).
