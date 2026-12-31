# Sprites and text

You can place an image or a piece of text in the level with **Create → Sprite** or **Create → Text**. Like a Mesh, the Sprite or Text object has a position in the scene. As the camera moves away from it, it appears smaller on the screen.

Both objects have [Facing and Sorting Order](#facing-and-sorting) settings. These are particularly useful when you want a sign to face the player or a piece of text to appear in front of a picture.

## Sprite

The **Sprite** field takes a [Sprite asset](images.md#sprite). If you’ve imported a Texture and can’t find it in this field, create a Sprite asset first. The asset determines which part of the texture to use, where its pivot is and how many pixels fit in one level unit.

| Inspector field | What it controls |
|---|---|
| **Sprite** | The Sprite asset to display. **None (nothing drawn)** leaves the object in the Hierarchy without a visible image. |
| **Tint** | Multiplies the color of each pixel by the chosen color, including alpha. Opaque white preserves the original image. Decreasing alpha makes this copy more transparent. |
| **Flip X** | Mirrors the image from left to right. |
| **Flip Y** | Mirrors the image from top to bottom. Both flips affect the drawing only. Children keep their original positions. |
| **Sorting Order** | Which overlapping images draw in front. See [Facing and sorting](#facing-and-sorting). |
| **Facing** | Whether the image keeps its rotation or turns to face the camera. |

> A 200-pixel-wide sprite at **100 Pixels Per Unit** is two units wide. To enlarge just one copy, adjust its **Transform → Scale**. Changing Pixels Per Unit on the asset resizes every copy.

## Text

The text sits inside a rectangle. **Width** and **Height** change how much room the letters have. The object’s **Scale** resizes the rectangle and the letters together.

<!-- Screenshot
ID: text-auto-size
Subject: Fitting text inside its rectangle
Show: The same two lines of text at a fixed Font Size and with Auto Size on. Show the rectangle in the Viewport and the size fields in the Inspector.
-->

### Text and font

| Inspector field | What it controls |
|---|---|
| **Text** | The string to display. You can enter several lines in the same field. |
| **Font** | A [font asset](images.md#font) in your level. New objects use Caviar Dreams. Clearing the field uses the default font. Choose a font that contains the characters you need. |
| **Font Size** | Fixed size of the lettering when Auto Size is off. The default is 36. This is a font size, so a letter’s height also depends on the font. |
| **Auto Size** | Fits the text to its rectangle within the size limits below. The fixed size takes effect again if you turn this off. |
| **Min Size** | Smallest allowed fitted size. Appears with Auto Size on. Defaults to 18. |
| **Max Size** | Largest allowed fitted size. Appears with Auto Size on. Defaults to 72. If the text still won’t fit at Min Size, check Wrapping and Overflow. |
| **Style** | **Normal**, **Bold**, **Italic** or **Bold Italic**. Applies to the text as a whole. |
| **Color** | Color and opacity of the lettering. |

### Alignment and layout

**Horizontal** sets the alignment of the lines inside the rectangle. **Vertical** positions the whole block of text.

| Inspector field | What it controls |
|---|---|
| **Horizontal** | Aligns each line to the left, center or right. **Justified** spreads words to fill the width except at a paragraph’s end. **Flush** spreads the last line too. **Geometry** centers the visible shapes of the letters. |
| **Vertical** | Positions the text at the top, middle or bottom. **Baseline** aligns by the line the letters sit on, **Capline** by the height of capital letters and **Geometry** by the visible letter shapes. |
| **Wrapping** | Whether long lines break at the rectangle’s edge and whether extra spaces affect the layout. |
| **Overflow** | What happens to text that doesn’t fit after sizing and wrapping. |
| **Width** | Rectangle width in local units. Defaults to 20. A narrower width can add lines when wrapping is on. |
| **Height** | Rectangle height in local units. Defaults to 5. Affects vertical alignment, fitting and overflow. |
| **Sorting Order** | Drawing order for overlapping labels. |
| **Facing** | Whether the text keeps its rotation or turns to face the camera. |

### Wrapping and overflow

**Normal** wraps long lines. **No Wrap** starts a new line only at an explicit line break. Choose **Preserve Whitespace** or **Preserve Whitespace No Wrap** to include whitespace in the layout with or without automatic wrapping.

| Overflow | Result |
|---|---|
| **Overflow** | Lets characters extend outside the rectangle. This is the default. |
| **Ellipsis** | Shortens the text and marks the omission with an ellipsis when there’s room. |
| **Truncate** | Stops displaying characters that don’t fit. |
| **Masking**, **Scroll Rect** | Text rendering modes for clipping or a scrollable region. A Text object has no scrolling controls. |
| **Page**, **Linked** | Modes for splitting text into pages or continuing in a linked text box. The Inspector has no page selector or linked text field. Use separate objects if readers need to see the rest. |

## Facing and sorting

**Facing** determines how the object is rotated when a camera draws it. Use **Camera Preview** to check the result as the camera moves around the object.

| Facing | Result |
|---|---|
| **Fixed** | Keeps the object’s own rotation, as you’d usually want for a sign painted on a wall. |
| **Billboard** | Turns to face the camera on all axes. |
| **Yaw Billboard** | Turns around the vertical axis only. This keeps the image upright as the camera moves above or below it. |

Switch back to **Fixed** to see the original Rotation again.

**Sorting Order** defaults to 0. Higher values draw later within the same sorting layer. For instance, if a Sprite and some Text overlap, giving the Text a higher Sorting Order lets you draw the lettering over the image.

> An opaque wall can still hide both objects. If a sign flickers against the wall, move it slightly in front of the wall.
