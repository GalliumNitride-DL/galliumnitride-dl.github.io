# Transforms and shared properties

Select an object in the **Hierarchy** or the **Viewport** to edit its properties. The first two rows and the **Transform** section are common to every [object type](objects.md). You’ll find the object’s own settings below them and **Scripts** at the end.

## Name and Enabled

| Field | What it controls |
|---|---|
| **Name** | The name you see in the Hierarchy, pickers and other editor windows. Two objects can have the same name. Renaming one keeps its references intact. |
| **Enabled** | Whether the object appears and participates in the level. Turning it off hides the object and disables its scene interactions, including collisions. The Hierarchy dims disabled objects. |

Disabling a parent also disables its children. Each child keeps its own **Enabled** setting, so turning the parent back on brings back only the children that were enabled.

> A disabled object can still receive a broadcast and play an animation. This is useful if you want the object to appear later. Animate **Enabled** on the object and send it a [broadcast](triggers.md#open-a-gate-with-a-broadcast) when it should appear.

## Position, rotation and scale

The **Transform** describes where the object is, which way it faces and how large it is. Each field has three components in **X, Y, Z** order. In the level’s coordinate system, positive X points right, positive Y points up and positive Z points forward.

| Field | Meaning |
|---|---|
| **Position** | Location of the object’s pivot, in units along the parent’s axes. At `(0, 0, 0)` the pivot coincides with the parent’s origin. |
| **Rotation** | Angles in degrees around the X, Y and Z axes, relative to the parent. A Y rotation of `90` turns the forward direction from +Z to +X. |
| **Scale** | Size multiplier on each local axis. `(1, 1, 1)` keeps the original size. The parent’s scale also affects the final size and the spacing between its children. |

These values are in **local space**. For an object at the top level of the Hierarchy, local space and world space coincide. A child inherits the movement, rotation and scale of its parent.

**Global** and **Local** on the toolbar change the direction of the handles you drag in the Viewport. The Inspector still displays local values. See [Desktop controls](editor.md) for the difference between **Center** and **Pivot**.

A few object types use their Transform differently.

- A [Line](line.md#set-the-starting-pose) with no waypoints starts at its Position and Rotation. Recorded waypoints are in world space and take precedence at the start of Playtest.
- A [Follow Camera](cameras.md#follow-camera) calculates its position from a Line and uses Rotation as the viewing angle.
- A [billboard](sprite-text.md#facing-and-sorting) faces the camera while keeping its original Rotation for when you switch back to Fixed.

## Parents and pivots {#build-a-hinged-door}

Drag an object’s name onto another object in the Hierarchy to make it a child. The editor recalculates its local Transform to keep it in place. A zero scale on the new parent can prevent the move. A rotation combined with uneven parent scale can distort a child.

An Empty is useful when several objects need to share a pivot. For a door, place the Empty at the hinge and make the door its child. Rotating the Empty now swings the door around its edge. Keeping the Empty at unit scale lets you resize the door independently.

## Scripts {#name-enabled-and-scripts}

An attachment connects a [script asset](../Scripting/Attachments.md) to this particular object. The same script can be attached to several objects, each with its own settings.

| Control | What it does |
|---|---|
| **+ Add Script** | Opens the picker for compatible scripts. Create a script in Assets first if the list is empty. |
| **Enabled** inside an attachment | Lets that attachment receive callbacks during an approved Playtest. Disable the attachment separately if its code should stop when its owner is hidden. |
| Script properties | Use the defaults from the script until you override them here. **Reset** for an individual property or **Reset Overrides** for the attachment restores the script defaults. |
| Drag handle or **Move Up** and **Move Down** | Changes the order of attachments on this object. |
| Trash button | Removes the attachment from this object. The script asset stays in Assets. |

Right-click the attachment header for **Edit Script**, **Change Script** and the copy and paste commands. Editing the script changes the shared asset. **Paste as Values** applies settings to another attachment of the same script.

For editing several objects at once, see [Selection and History](selection.md).
