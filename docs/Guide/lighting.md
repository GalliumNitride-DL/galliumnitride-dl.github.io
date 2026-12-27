# Lighting and skyboxes

Use **Level Settings → Lighting** to set the light around the scene. Edit individual [Light objects](light.md) in the Hierarchy.

## Choose the sun and sky

The **Sun Source** picker lists directional lights. **Automatic** uses the brightest active directional light. Choose a specific light when several are present and their intensities change over time.

1. Choose **Assets → + → Create → Skybox**.
2. Select the new asset and choose its sky type. **Procedural** works without any image files.
3. Assign the asset to **Level Settings → Lighting → Skybox**.
4. On the level camera, choose **Clear Mode → Skybox**. Inspect the result in **Camera Preview**.

| Skybox type | Inputs |
|---|---|
| Procedural | Sky Tint, Ground Color, Atmosphere and controls for the sun disk |
| Panoramic | A single panorama. Match the Image setting to the source and inspect the rear of the view. |
| Six-Sided | Six textures. Use the signed axis labels in the Inspector to orient each face. |
| Cubemap | Six square textures with matching dimensions. Check seams and run [Level Checks](checks.md). |

Use **Exposure** to adjust the sky's brightness. For an image-based sky, rotate the sky until a landmark frames the route.

## Fill shadows

**Ambient Light** determines how surfaces look away from direct light. Choose **Skybox** to draw color from the sky, **Color** for a uniform fill or **Gradient** to set separate colors for upward, sideways and downward faces.

A useful test is to place a white cube under the Sun, then compare its top, side and bottom. With Gradient selected, try a pale blue **Sky Color**, neutral **Equator Color** and darker **Ground Color**. Raise **Ambient Strength** if shaded faces lose detail. The HDR color picker supports values brighter than white through exposure.

**Reflection Strength** changes the environment's contribution to reflective surfaces. Test it on a smooth metallic [material](materials.md). A rough floor can hide the difference.
