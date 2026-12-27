# Shader Lab

Open [Shader Lab](/samples/Shader%20Lab.dlfclevel), choose **Camera Preview → 16:9**, enable **Preview**, and play or scrub the timeline. The bundle includes all three imported models and both normal maps. [View the gallery](/samples/Shader%20Lab.png) or [download the original FBX files](/samples/Shader%20Lab%20Sources.zip) for a separate import test.

![Copper relief, glass and ribbons in the Shader Lab gallery](/samples/Shader%20Lab.png)

## Compare the three exhibits

Press **Play** to start the stars. Select **Celestial hall → Starlight** to inspect the prewarmed box emitter, paired size curves, color gradient, and four-frame glint texture. Scrubbing alone does not advance particles.

| Display | What to try |
|---|---|
| Left, **Copper relief** | Compare **0 s**, **2 s**, and **6 s**. Both normal strengths reach zero at 2 s. Open **Engraved copper** to see a UV1 detail map blended with the material’s UV0 normal. |
| Center, **Tidal glass** | Watch the core through the shell. **Tide glass** combines vertex alpha, animated Opacity, and a bright rim that changes with the viewing angle. The material uses Transparent mode. |
| Right, **Ribbon veil** | **Aurora scan** uses a traveling wave for vertex displacement, emission, and alpha. The Visibility track fades the ribbons independently of their movement. |

## Inspect the camera buffers

In **Level Settings → Post-processing**, toggle **Depth veil** to compare the distant columns. Enable **Contour scan** to outline depth changes, or **Normal survey** to see world normals. The last two start off. At full strength, Normal survey replaces the earlier effects. The glass and ribbons disappear in that view because only opaque surfaces contribute to the camera’s depth and normals.

Rebuild individual effects with the [four shader recipes](../ShaderGraph/Examples.md), or learn how [camera coverage](post-processing.md) affects depth reads.
