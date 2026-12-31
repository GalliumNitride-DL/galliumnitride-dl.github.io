# Shader Lab

[Download Shader Lab](/samples/Shader%20Lab.dlfclevel) or [download the original FBX files](/samples/Shader%20Lab%20Sources.zip) for a separate import test.

The first three Shader Graphs in Assets are **Lit** graphs, one for each exhibit. The other three are **Screen Filters**. They process the image of the entire gallery.

Open the bundle and choose **Camera Preview → 16:9**. With **Preview** on, play or scrub the Timeline. All three imported models and both normal maps are included in the bundle. [View the gallery](/samples/Shader%20Lab.png).

![Copper relief, glass and ribbons in the Shader Lab gallery](/samples/Shader%20Lab.png)

*From left to right, compare detail normals on metal, a transparent shell and animated ribbons.*

## Compare the three exhibits

| Display | What to try |
|---|---|
| Left, **Copper relief** | Compare **0 s**, **2 s**, and **6 s**. Both normal strengths reach zero at 2 s. Open **Engraved copper** to see a UV1 detail map blended with the material’s UV0 normal. |
| Center, **Tidal glass** | Watch the core through the shell. **Tide glass** combines vertex alpha, animated Opacity, and a bright rim that changes with the viewing angle. The material uses Transparent mode. |
| Right, **Ribbon veil** | **Aurora scan** uses a traveling wave for vertex displacement, emission, and alpha. The Visibility track fades the ribbons independently of their movement. |

### The stars

Press **Play** to start the stars in the background. These are [particles](particles.md). Scrubbing alone won't advance them. Select **Celestial hall → Starlight** to inspect the prewarmed box emitter, paired size curves, color gradient and four-frame glint texture.

## Inspect the camera buffers

In **Level Settings → Post-processing**, you'll find three Screen Filters.

| Effect | What to look for |
|---|---|
| **Depth veil** | Toggle it on and off and compare the distant columns. |
| **Contour scan** | Enable it to outline changes in depth. |
| **Normal survey** | Enable it to display the surface normals in world space. At full strength this filter replaces the results of the earlier effects. |

Contour scan and Normal survey start disabled.

![Normal survey in the Shader Graph editor with Overlay exposed beside the preview](/media/graph-guide/normal-survey.png)

*Open 06 Normal survey in Assets. Follow the wires from Scene Normal to the output, then adjust Overlay to mix the colors with the incoming image.*

> Why do the glass and ribbons disappear at full strength? Only opaque surfaces contribute to the camera's depth and normals. The original color image includes the transparent materials, but Normal survey completely replaces that image at full strength.

Look up the [Shader Graph controls](../ShaderGraph/Examples.md), or learn how [camera coverage](post-processing.md) affects depth reads.
