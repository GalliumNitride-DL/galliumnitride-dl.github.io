# Post-processing

Use a level camera to adjust color, highlights and lens effects. Keep the camera in the same position while comparing settings.

## Grade the final picture

Open **Level Settings → Post-processing** and **Camera Preview**. The level cameras combine in depth order. The effect list starts empty. Choose **+ Add Effect**, then drag entries by their grips to change the order. The top effect runs first. You can add an effect more than once. Each copy has its own values and animation bindings. The editing viewport and interface keep their original colors.

- Try **Bloom** on a bright emissive object. Threshold controls which highlights contribute. Lower Threshold for a dimmer source. Move **Color Adjustments** above Bloom to change the brightness that enters the threshold.
- **Color Adjustments** includes exposure, contrast, saturation, hue and a color filter. **Tonemapping** offers None, Neutral and Filmic. On hardware without a suitable HDR target, bloom and tonemapping are bypassed.
- **Vignette** shapes the corners. **Lens** controls distortion, scale and chromatic shift. **Screen Fade** blends the final image toward a color. Key its opacity from 0 to 1 for a fade out.
- Deselect objects and assets to edit scene tracks. Animate effect switches and values with property nodes or keyframes. The tonemapping mode stays fixed.

## Make a screen filter

1. Choose **Assets → + → Create → Shader Graph → Screen Filter**. Choose **Lit** for a surface material. The graph type is fixed at creation.
2. The new filter already connects **Sample Input → RGB** to **Output → Base Color**, so it passes the previous image through unchanged. Insert **One Minus** between them to invert the test pattern. For distortion, change **Screen Position** and feed it into the sample’s UV. **Input Size** gives the image dimensions and the size of one texel.
3. In **Level Settings → Post-processing**, choose **+ Add Effect → Screen Filter**. Pick the graph in **Shader**. Set its exposed properties directly on the effect. **Reset All Properties** restores that instance’s defaults.
4. To animate a parameter, deselect objects and add a scene animation for that filter’s float, vector or color property. Texture references stay fixed. Two effects can use the same graph with independent settings and animation. Remove or retarget parameter tracks before switching the graph.

The filter outputs Base Color plus Emission. It can sample one additional texture. A missing or invalid filter passes the input through.

![Screen Filter graph and effect parameters](/media/reference/ScreenFilter.png)

*Edit the graph to change the filter’s calculation. Edit the exposed properties in Level Settings to adjust just one copy of the filter.*

## Read depth and normals in a screen filter

To try a depth mask, [create a screen filter](#make-a-screen-filter). Divide **Scene Depth** in **Eye** mode by 10, apply **Saturate**, and connect the result to **Base Color**. Surfaces 5 units ahead of the camera appear midgray. Surfaces at 10 units or farther appear white.

| Screen Filter node | Result |
|---|---|
| Scene Depth | **Eye** measures forward distance in world units. **Linear 01** divides that distance by the camera’s far clip distance. **Raw** returns device depth, which may use reversed Z. |
| Scene Normal | World-space surface normal. To visualize it, multiply by 0.5, add 0.5, then use **Split** and **Combine** to route XYZ to RGB. |
| Scene Position | World-space point reconstructed from depth and the camera projection. |
| Screen Texel Size | One pixel in UV units, `(1 / width, 1 / height)`. Multiply by `(1, 0)` and add to **Screen Position** to sample one pixel to the right. |

Leave the UV on the first three nodes empty to sample the current pixel. UVs clamp at the image edges. These nodes read opaque geometry before transparent objects and post-processing. **Sample Input** reads the previous effect’s color, so a distortion earlier in the stack can move the color away from the original depth. For best alignment, perform the distortion in this filter and give the color and depth samples the same UVs.

The graph preview uses a test sphere in front of a plane. Check the actual level in **Camera Preview**. For depth and normals, use a single camera or a final camera that clears the full image. If several cameras contribute to the image or a required buffer is unavailable, the affected filter passes the previous image through. Other effects continue to run.

Try the **Depth veil** and **Normal survey** filters in [Shader Lab](shader-lab.md).
