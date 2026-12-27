# Transforms and shared properties

Each row in the Hierarchy represents an object. Select one to see its name, enabled state, position, rotation and scale. The section below Transform depends on the [object type](objects.md).

## Position, rotation and scale

The Inspector shows a transform **relative to the parent**. At the root of the Hierarchy these values are in world space. X is right, Y is up and Z is forward for an unrotated object.

| Field | Meaning | Example |
|---|---|---|
| Position | Offset from the parent origin along its axes | `(0, 2, 0)` puts a root object two units above the origin |
| Rotation | Angles in degrees around the local axes | `(0, 90, 0)` turns forward toward +X under an unrotated parent |
| Scale | Size multiplier along each axis | `(4, 1, 8)` turns a unit cube into a platform four units wide and eight long |

**Global** and **Local** change the gizmo orientation. The Inspector still shows local values. For recorded Line positions, see [world-space waypoints](line.md#edit-waypoints).

## Build a hinged door

1. Create an **Empty** and name it `Hinge`. Place its origin at the left edge of the door.
2. Create a **Mesh** and drag its Hierarchy name onto Hinge. Keep Hinge at unit scale.
3. Give the child local **Position** `(1, 0, 0)`, **Rotation** `(0, 0, 0)` and **Scale** `(2, 3, 0.2)`. Its left edge now touches the hinge.
4. Change Hinge’s Y rotation from `0` to `90`. The door swings around its edge. To open it during play, [animate](animation.md) Hinge’s Rotation.

Reparenting tries to preserve the object's world pose and recalculates its local fields. A zero scale on the destination can prevent the move. A rotated, unevenly scaled parent can distort a child. Keep pivot groups at unit scale and resize their visible children.

## Name, Enabled and Scripts

Give objects names you can find in the Hierarchy, such as `West Door`. Reference fields keep their target when you rename it. Two objects may share a name.

Turn off **Enabled** to hide an object and disable its scene interaction. A disabled parent also hides its descendants, while each child keeps its own Enabled setting. Disabled rows appear dim in Hierarchy.

Animation tracks can still receive broadcasts and change Enabled. An active [script attachment](../Scripting.md) on a hidden owner can still run logic. Disable the attachment separately to silence its callbacks.

To change a shared field on several objects together, see [Selection and History](selection.md).
