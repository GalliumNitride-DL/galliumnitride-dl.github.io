# Context draw

The [OnRender](../Callbacks/OnRender.md) callback supplies `ctx.draw` for the final camera image. Calls appear in drawing order. The overlay clips at the image edges and ignores pointer input.

## Coordinates

![Image coordinates extend from zero at the upper left to one at the lower right.](/media/lua/draw.svg)

*The origin is at the top left. Width scales with image width and height scales with image height.*

Coordinates, rectangle width and rectangle height each range from 0 to 1. For a square on a wide image, divide the normalized height by `frame.aspect` to obtain the normalized width.

## Methods

| Signature | Result | Arguments and effect |
| --- | --- | --- |
| `ctx.draw:rect(x, y, width, height, color?)` | `bool` | Fill a rectangle from its upper left. Width and height are fractions of the image. A zero dimension draws nothing. |
| `ctx.draw:line(x1, y1, x2, y2, color?, thickness?)` | `bool` | Draw between two endpoints. Thickness is 1–16 UI units, default 2. |
| `ctx.draw:text(x, y, text, color?, size?)` | `bool` | Plain string up to 256 UTF-16 units, anchored at the upper left. Font size is 8–64 UI units, default 16. Rich text is off. |

A trailing `?` marks an optional argument. A color is a [Color](../Values/Color.md) or a hexadecimal `#RRGGBB` or `#RRGGBBAA` string. Omitting it or passing `nil` selects white.

Drawing returns `true` on success. The shared budget is 64 commands per frame across all attachments. A cached overlay can remain visible without another call to Lua.
