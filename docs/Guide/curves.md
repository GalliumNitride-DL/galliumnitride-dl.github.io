# Easing and curves

An easing sets how quickly the value changes between two points. Use a preset for a standard acceleration or draw a curve for a pause, an overshoot or a sharper turn.

## Shape timing with a curve

On an animation node or a continuous key’s **Outgoing** setting, use the **E** with a rising line for **Ease**. Pick a name by its thumbnail. The adjacent three-point icon selects **Curve**. The first switch starts from the current preset. Switching back and forth keeps both choices.

Click the miniature plot to open the editor. Double-click or double-tap to insert a point. Select an interior point and use the trash icon at the lower right to remove it. The endpoints cannot be deleted. Drag a point or type its exact time and value. Time runs from 0 to 1 across a node or between consecutive keys. The dotted lines mark values 0 and 1. An animation node always ends at 1. An outgoing key transition also starts at 0.

![Curve editor and tangent controls](/media/reference/CurveActions.png)

*Use the plot to shape the transition, then enter exact coordinates for the selected point.*

## Tangents and undo

- Roll the wheel over the plot to zoom vertically around the pointer. Pinch on touchscreens. Drag the background to pan vertically. **Fit** restores the full view, including overshoot.
- **Free** exposes tangent handles. The chain shows their current state. Tap it to switch between linked handles and separate slopes. **Step** holds a value until the next point.
- When editing one key’s outgoing curve, select the first point and choose **Match Incoming** in the tangent menu. This copies the previous segment’s ending slope. On the last point, **Match Outgoing** copies the next segment’s starting slope. A missing or held segment gives a flat tangent. This copies a slope once in normalized curve coordinates. Segments with different durations or value changes can still have different speeds.
- Inside the [curve editor](/media/reference/CurveActions.png) or [color picker](/media/reference/ColorActions.png), press **Ctrl+Z** to undo an individual change. Press **Ctrl+Y** or **Ctrl+Shift+Z** to redo it. One drag counts as one edit. Pan, zoom and Fit leave the history unchanged.
- Click outside, press Escape or use **×** to finish. The remaining edits become one level history entry. Undoing every change before closing leaves the level history untouched.

## Try it on a camera

Use the [four-second shot](keyframes.md). On the first Field of View key, switch from Smooth Step to Curve. Add a point at time 0.5 and set its value to 0.25. At 1.25 seconds, the angle should be **57°**. One quarter of the 12° change has happened at half the time.
