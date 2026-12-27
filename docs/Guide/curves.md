# Easing and curves

**Interpolation** on a node and **Outgoing** on a key determine how a value travels from its start to its destination. Duration determines *when* it arrives. The shape determines how much of the change has happened along the way.

| Control | Meaning |
|---|---|
| Ease | Uses a built-in shape. The thumbnail shows how progress changes from left to right. |
| Curve | Uses editable points and tangents. Switching to Curve for the first time creates an editable version of the selected ease. Switching back keeps both choices. |
| Hold | Available for outgoing keys. Keeps the current value until the next key, then switches to that key’s value. Boolean properties always step. |

## Built-in easings

**In** changes the start of the motion. **Out** changes its end. **In Out** applies the effect at both ends. For example, **In Out Sine** starts slowly, speeds up in the middle and slows to a stop.

| Family | Shape |
|---|---|
| Linear | Equal changes in equal amounts of time. |
| Sine | A gentle acceleration or deceleration. Available as In, Out and In Out. |
| Quad | A quadratic change. **In Quad** has completed one quarter of the movement halfway through. |
| Cubic | A stronger change than Quad. **In Cubic** has completed one eighth halfway through. |
| Back | Travels briefly outside the ordinary range. **In Back** moves away from the destination first. **Out Back** goes past it before returning. **In Out Back** does both. |
| Smooth Step | A smooth start and finish with zero slope at both ends. |

A property can have its own limits. If the value reaches a limit, you may see a flat part of the motion even though the curve continues past it.

## Shape timing with a curve

Click the small plot to open the curve editor. For animation, the horizontal axis is the fraction of elapsed time. The vertical axis is the fraction of the change. The dotted lines mark 0 and 1. A point at (0.5, 0.25) means one quarter of the change has happened halfway through.

![Curve editor with point and tangent controls.](/media/reference/CurveActions.png)

*The plot selects a point. The fields underneath let you enter its exact coordinates.*

| Control | Effect |
|---|---|
| Presets | Replaces the points with a built-in shape compatible with this field. |
| Fit / **F** | Fits the vertical range to the curve, including any overshoot. |
| Plot | Double-click or double-tap to insert a point. Select and drag a point to move it. A curve can contain up to 256 points including the endpoints. |
| Wheel or pinch | Zooms vertically around the pointer or gesture. Drag the background to pan vertically. These changes affect the view only. |
| Time | Horizontal coordinate of the selected point. Point times must remain distinct. The first and last stay at 0 and 1. |
| Value | Vertical coordinate. Values below 0 or above 1 can produce anticipation or overshoot where the field allows them. |
| Tangent mode | Sets the slope on either side of the point. See the modes below. |
| Chain | Appears on an interior Free point. The icon shows whether the two handles are linked or independent. Click to switch. |
| A and B | When a particle field displays two curves, choose which one to edit. Both remain visible. |
| Trash | Deletes the selected interior point. **Delete** or **Backspace** does the same. Both endpoints must remain. |
| × | Closes the picker and keeps your edits. |

On an **animation node**, the last value is fixed at 1. Changing the first value can make the animation jump as it starts. On a **keyframe transition**, the first and last values are fixed at 0 and 1 so the curve passes through both keys.

A [particle curve](particles.md) can represent a quantity or multiplier. Check its axis labels and the module’s units. A particle’s age, speed and distance are different inputs even when the plots look alike.

## Tangents and undo

A tangent sets the slope at a point. A horizontal tangent means the value is momentarily changing at zero speed.

| Mode | Effect |
|---|---|
| Smooth | Calculates a shared slope from neighboring segments. The slope is flat at the two ends and where the direction reverses. |
| Linear | Aims each side toward the adjacent point. Set both ends of a segment to Linear for a straight line. |
| Flat | Sets both slopes to zero. The value can still change between the points. |
| Free | Lets you drag the handles. Linked handles share a slope. Break the link to edit the incoming and outgoing slopes separately. |
| Step | Holds this point’s value until the following point. |

With a single continuous key selected, open its **Outgoing** curve. **Match Incoming** on the first point copies the ending slope of the preceding transition. **Match Outgoing** on the last point copies the starting slope of the next transition. A missing or held neighbor gives a flat tangent. Matching copies the slope once. The two curves remain independent.

The slopes are measured on the 0–1 axes. Identical slopes can still give different speeds in the level if the two transitions cover different distances or take different amounts of time.

While the picker is open, **Ctrl+Z** undoes one adjustment. **Ctrl+Y** or **Ctrl+Shift+Z** redoes it. One drag counts as one edit. Fit, zoom and pan leave the history alone. Click outside, press **Esc** or use **×** to finish. The remaining edits become one entry in [History](selection.md#return-to-an-earlier-edit).
