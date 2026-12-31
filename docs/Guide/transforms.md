# Transforms and shared properties

Regardless of the [type of object](objects.md) you select, the first two fields in the Inspector are **Name** and **Enabled**. Below them you’ll find its **Transform**, followed by the properties specific to this object type. The **Scripts** section is at the bottom.

## Name and Enabled

| Field | What it controls |
|---|---|
| **Name** | The name you see in the Hierarchy, pickers and other editor windows. Two objects can have the same name. Renaming one keeps its references intact. |
| **Enabled** | Whether the object appears and participates in the level. Turning it off hides the object and disables its scene interactions, including collisions. The Hierarchy dims disabled objects. |

If you disable an object, what happens to its children? They disappear as well. Each child keeps its own **Enabled** setting. When you enable the parent again, only the children that were enabled reappear.

> A disabled object can still receive a broadcast and play an animation. This is useful if you want the object to appear later. Animate **Enabled** on the object and send it a [broadcast](triggers.md#open-a-gate-with-a-broadcast) when it should appear.

## Position, rotation and scale

The **Transform** describes where the object is, which way it faces and how large it is. Each field has three components in **X, Y, Z** order. In the level’s coordinate system, positive X points right, positive Y points up and positive Z points forward.

An object at the top level of the Hierarchy uses the level's coordinate system, also called **world space**. For a child object, the values you see in the Inspector are relative to its parent. We call this **local space**.

| Field | Meaning |
|---|---|
| **Position** | Location of the object’s pivot, in units along the parent’s axes. At `(0, 0, 0)` the pivot coincides with the parent’s origin. |
| **Rotation** | Angles in degrees around the X, Y and Z axes, relative to the parent. A Y rotation of `90` turns the forward direction from +Z to +X. |
| **Scale** | Size multiplier on each local axis. `(1, 1, 1)` keeps the original size. The parent’s scale also affects the final size and the spacing between its children. |

For example, suppose a parent has a Position of `(10, 0, 0)`, zero Rotation and a Scale of `(1, 1, 1)`. A child at `(0, 0, 2)` is at `(10, 0, 2)` in world space. Turn the parent 90° around Y. The child is now at `(12, 0, 0)`, although its Position in the Inspector is still `(0, 0, 2)`.

<!-- Screenshot
ID: transforms-local-world
Subject: Local and world space
Show: The same child selected before and after rotating its parent 90 degrees about Y. Include the Hierarchy, the unchanged Position and the local Move gizmo.
-->

> The [Global / Local switch](editor.md) changes the orientation of the Move and Rotate tools in the Viewport. Both settings leave the Inspector in local space.

A few object types use their Transform differently.

- A [Line](line.md#set-the-starting-pose) with no waypoints starts at its Position and Rotation. Recorded waypoints are in world space and take precedence at the start of Playtest.
- A [Follow Camera](cameras.md#follow-camera) calculates its position from a Line and uses Rotation as the viewing angle.
- A [billboard](sprite-text.md#facing-and-sorting) faces the camera while keeping its original Rotation for when you switch back to Fixed.

## Parents and pivots {#build-a-hinged-door}

In the Hierarchy, drag the object you want to move onto its new parent. Drag it to empty space to move it back to the top level. The editor recalculates the object’s local Transform to keep it in place.

> Try to keep a parent’s Scale at `(1, 1, 1)` if you intend to rotate its children. Scaling the parent unevenly can distort a rotated child. A scale of 0 on any axis can prevent reparenting altogether.

The **pivot** is the point about which an object rotates. To swing a door around its edge, for example, you can place an Empty at the hinge, make the door its child and rotate the Empty.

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

When you select several objects, the Inspector shows their common properties. If a value differs between objects, you can still edit it. Changing one component of a vector leaves the other two components on each object alone. See [Selection and History](selection.md) for field selection and clipboard commands.
