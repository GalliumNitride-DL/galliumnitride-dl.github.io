# Sprites and text

Use Sprite and Text objects for signs, labels and flat artwork placed in the 3D scene. Check them from **Camera Preview**, since size and facing depend on the camera angle.

## Sprite

1. [Import a texture and create a Sprite asset](images.md#sprite). A Texture supplies pixels. The Sprite asset defines the rectangle and pivot to display.
2. Create a **Sprite** object and choose that asset in its **Sprite** field.
3. Set **Tint** to white to preserve the original colors. **Flip X** or **Flip Y** mirrors the drawing on one axis without changing its parent.

An image 200 pixels wide at 100 pixels per unit occupies two level units before scaling. Change the object’s Scale to resize one instance or adjust **Pixels Per Unit** on the asset to resize all its instances.

## Text

Choose **Create → Text** and replace the initial word “Text”. Select a [font](images.md#font) that contains the characters you need.

- Choose **Font Size** for fixed lettering, or turn on **Auto Size** and set the minimum and maximum to fit a label.
- Set the width and height before judging wrapping, alignment or overflow. A wider text area can keep a station name on one line.
- Use color and style for contrast. If the sign appears washed out, check fog and the final [post-processing](post-processing.md) stack.

## Facing and sorting

| Facing | When to use it |
|---|---|
| Fixed | A sign painted on a wall. Rotate it with the wall. |
| Billboard | A label that should face the camera as the view moves. |
| Yaw Billboard | An upright sign that turns toward the camera around the vertical axis. |

Use **Sorting Order** to draw one transparent label over another. Higher values draw later. If solid geometry hides the sign, move it slightly in front of the surface.
