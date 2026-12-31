# Post-processing

After the [cameras](cameras.md) have drawn the level, we can make further changes to the resulting image. For example, we can make bright objects glow, change the color of the entire image, or fade the picture to black at the end of the level. This is called **post-processing**.

> You can see the result in **Camera Preview**, including during Playtest. Post-processing leaves the Viewport and the editor interface unchanged.

## Post-processing effects {#grade-the-final-picture}

Open **Level Settings → Post-processing**. The list starts empty. Use **+ Add Effect** to append an effect. You can add the same effect several times.

The order of the effects matters. The editor applies them from top to bottom. Each effect receives the picture produced by the one above it.

For example, suppose you have a **Color Adjustments** effect with **Exposure** set to 1. If you put it before **Bloom**, more of the picture may be bright enough to glow. If you put it after Bloom, it brightens the picture with the glow already in it.

<!-- Screenshot
ID: post-processing-order
Subject: Effect order in Level Settings
Show: The same Camera Preview with Color Adjustments before Bloom and after Bloom. Keep the two effects and their order visible.
Annotations: A — Color Adjustments first, B — Bloom first
-->

### Managing effects

Right-click an effect's title to open its context menu.

| Control | Function |
|---|---|
| Entry title | Expands or collapses the settings. Collapsing an effect leaves it running. |
| Enabled | Uncheck to skip this effect and keep its settings. |
| Grip | Drag to change the order. You can also use **Move Up** or **Move Down** in the context menu. Animations stay with the effect you move. |
| Insert Before / Insert After | Places a new effect next to this one. |
| Copy Effect / Paste as New | Copies the settings into a separate entry. The copy has its own animation targets. |
| Remove Effect | Deletes the entry. If animations refer to it, the editor asks before removing the associated bindings. The trash button does the same thing. |

### Animating effects

To animate an effect, choose **Edit → Deselect All** and open **Animation**. The scene's [animation properties](properties.md) include **Enabled** and individual effect values. If you have two instances of the same effect, check which entry you are animating.

## Bloom

Bloom spreads light from bright areas into their surroundings.

| Field | Range | Function |
|---|---|---|
| Threshold | 0 to 16 | Brightness above which a pixel contributes to the glow. The editor compares the brightest of its red, green and blue channels with this value. |
| Intensity | 0 to 8 | Strength of the glow added to the original image. At 0 you get the original image. |
| Scatter | 0 to 1 | How far the glow spreads around the bright areas. |
| Tint | Color | Colors the glow. White preserves its original color. |

> Bloom and Tone Mapping require a high dynamic range (HDR) image. On devices where the required HDR format is unavailable, the editor skips these effects.

## Color Adjustments

These fields affect the colors of the whole image. With all four numbers set to 0 and a white Filter, they leave the picture unchanged.

| Field | Range | Function |
|---|---|---|
| Exposure (EV) | −8 to 8 | Each increase of 1 doubles the brightness. Each decrease of 1 halves it. |
| Contrast | −100 to 100 | Increases or decreases the difference between light and dark areas around middle gray. At −100 the picture becomes uniformly gray. |
| Saturation | −100 to 100 | Controls how vivid colors are. At −100 the picture is grayscale. |
| Hue Shift | −180° to 180° | Rotates the hues in the picture. |
| Filter | Color | Multiplies the picture by the chosen color. White leaves it unchanged. |

## Tone Mapping

An HDR image can contain colors brighter than the screen can display. **Tone Mapping** determines how to fit these colors into the range of the screen.

| Mode | Result |
|---|---|
| None | Passes the picture through. |
| Neutral | Leaves darker values alone and gradually compresses highlights above middle gray. |
| Filmic | Also changes the contrast of darker areas. |

You can animate **Enabled** on this effect. **Mode** stays fixed.

## Vignette

A vignette gradually tints the image toward its edges. You can use it to darken the corners and draw attention to a particular part of the picture.

| Field | Range | Function |
|---|---|---|
| Color | Color | The color the picture fades toward at the corners. |
| Intensity | 0 to 1 | How much of this color appears at the outer edge of the vignette. |
| Softness | 0.01 to 1 | Width of the transition. Higher values bring the shading closer to the center. |
| Center X / Center Y | 0 to 1 each | Horizontal and vertical position of the unaffected center. The middle of the picture is `(0.5, 0.5)`. |

## Lens

These controls distort the image around its center. The cameras themselves keep their original position and field of view.

| Field | Range | Function |
|---|---|---|
| Chromatic Shift | 0 to 1 | Separates the red and blue channels near the edges. |
| Distortion | −1 to 1 | Bends the picture around its center. The two signs bend it in opposite directions. At 0 there is no bend. |
| Scale | 0.5 to 2 | Magnifies the picture about its center. Use a value above 1 to crop out stretched edges after distortion. |

## Screen Fade

**Color** is the solid color to fade to. **Opacity** controls the blend, from 0 for the original picture to 1 for the solid color. If you want the final picture to be exactly this color, put Screen Fade last.

## Screen Filter {#make-a-screen-filter}

A **Screen Filter** is an effect you define in a [Shader Graph](../ShaderGraph/README.md). Choose **Assets → + → Create → Shader Graph → Screen Filter**. The graph type is fixed when you create it.

A new filter connects **Sample Input → RGB** to **Output → Base Color**. This sends the incoming picture straight to the output, so you won't see any change yet. The filter adds **Emission** to **Base Color**. It can sample one additional texture besides the incoming picture.

| Field | Function |
|---|---|
| Shader | Selects a Screen Filter graph directly. You don't need to create a material. **None (bypass)** passes the picture through unchanged. |
| Exposed properties | Values for this particular copy of the filter. Two entries can use the same graph with different settings. You can animate float, vector and color values. Texture assignments stay fixed. |
| Edit Graph | Opens the graph shared by all its users. |
| Reset All Properties | Removes the overrides on this entry and restores the defaults defined in the graph. |

Changing **Shader** clears the old overrides. If you have animated a graph property, remove or retarget that animation before switching graphs. A missing or invalid filter passes the picture through unchanged.

![Screen Filter graph and effect parameters](/media/reference/ScreenFilter.png)

*Edit the graph to change the calculation for all copies. Use Level Settings to change the values for just one copy.*

## Read depth and normals in a screen filter

The color and the depth at the same point on the screen can come from different objects. If you look through a transparent window, you see the glass, but the depth may belong to the wall behind it.

| [Texture node](../ShaderGraph/Nodes/Texture.md) | What it reads |
|---|---|
| Sample Input | The picture after the preceding effect, or the combined camera picture for the first effect. |
| Input Size | The input image dimensions and the size of one texel. |
| Scene Depth | **Eye** gives the distance along the camera's forward axis in level units. **Linear 01** divides that distance by the far clip distance. **Raw** gives device depth, which can be reversed. |
| Scene Normal | The surface normal in world space. |
| Scene Position | The position in world space reconstructed from depth and the camera's projection. |
| Screen Texel Size | One screen pixel in UV units, `(1 / width, 1 / height)`. |

Leave the UV input empty to sample the current pixel. Samples outside the picture use the edge values. **Scene Depth**, **Scene Normal** and **Scene Position** read opaque geometry before transparent objects and post-processing. An earlier Lens effect can distort the picture without moving the corresponding depth samples.

### Which camera supplies the depth?

A filter that needs scene data works with one camera, or with a final camera that clears the whole picture. If several cameras contribute to the picture or a required buffer is unavailable, the editor skips that filter and continues with the next effect.

> The graph preview uses a sphere in front of a plane. Check the result for your level in **Camera Preview**.

See **Depth veil** and **Normal survey** in [Shader Lab](shader-lab.md).
