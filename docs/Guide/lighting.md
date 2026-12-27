# Lighting and skyboxes

A new level has a directional [Light](light.md) named **Sun** and a Skybox asset named **Sky**. Select Sun in the Hierarchy to change the angle of the sunlight. Select Sky in Assets to change the appearance of the sky. **Level Settings → Lighting** is where you choose which light and which skybox the level uses.

## Choose the sun and sky

| Field | Function |
|---|---|
| Sun Source | A directional Light in the scene. Its rotation determines the position of the sun in a procedural sky. **Automatic** uses the brightest active directional light. If you want a particular light to remain the sun as other lights change intensity, assign it here. |
| Skybox | The [Skybox asset](#skybox-inspector) used for the background, sky lighting and reflections. **None** clears the assignment. |

If the sky looks right in the Viewport but you can't see it in **Camera Preview**, check the [camera](cameras.md). A camera set to clear to a solid color can hide the sky even though the level still uses the sky for lighting. Choose **Clear Mode → Skybox** to draw it.

## Fill shadows

The parts of an object facing away from the sun can still receive light. **Ambient Light** determines where this light comes from.

| Mode | Fields |
|---|---|
| Skybox | Uses the level's skybox. There are no additional color fields. |
| Color | **Color** supplies the same ambient light from every direction. |
| Gradient | **Sky Color** lights upward-facing surfaces, **Equator Color** lights vertical surfaces and **Ground Color** lights downward-facing surfaces. A sloping surface receives a blend. |

These color fields support HDR. Use **Exposure** in the color picker for a color brighter than white.

**Ambient Strength** multiplies the ambient light in any of the three modes. It ranges from 0 to 8. At 1 you get the original strength. At 0 you can still see direct light from the Sun and other lights.

**Reflection Strength** controls how much of the environment appears in reflections, from 0 to 1. The difference is easiest to see on a smooth metallic [material](materials.md).

## Skybox Inspector

Use **Assets → + → Create → Skybox** to create another sky. Creating it doesn't replace the level's current sky. Assign the new asset in **Level Settings → Lighting** when you want to use it.

**Name** identifies the asset in the editor. **Type** determines which fields appear below it. All four types have **Exposure**, a brightness multiplier from 0 to 8. An exposure of 1 leaves the original brightness unchanged.

### Procedural

A procedural sky needs no textures.

| Field | Function |
|---|---|
| Sun Disk | **None** hides the disk, **Simple** draws a basic disk and **High Quality** gives you more control over its appearance. Hiding the disk leaves the Light itself on. |
| Sun Size | Apparent size of the disk, from 0 to 1. |
| Sun Convergence | How tightly the light around the disk is concentrated in High Quality mode, from 1 to 10. |
| Atmosphere | Thickness of the atmosphere, from 0 to 5. This changes how much light scatters through the sky, particularly near the horizon. |
| Sky Tint | Tints the sky above the horizon. |
| Ground Color | Colors the lower part of the skybox. This is separate from the ambient **Ground Color** and any floor material. |

### Panoramic

All three image-based skyboxes have **Tint**, which colors the image, and **Rotation**, which turns the sky about the vertical axis from −360° to 360°.

| Field | Function |
|---|---|
| Panorama | One [texture](images.md#texture) containing the panorama. |
| Image | Choose **360 Degrees** for a complete panorama or **180 Degrees** for a view covering half the sky. |
| Mirror Back | For a 180° image, fills the back half with a mirrored copy of the front. |

### Six-Sided and Cubemap

Both types take six [textures](images.md#texture). The labels give the direction covered by each face. In particular, check the signs on the left and right faces when assigning images exported by another program.

| Pair | Positive axis | Negative axis |
|---|---|---|
| Z | Front (+Z) | Back (−Z) |
| X | Left (+X) | Right (−X) |
| Y | Up (+Y) | Down (−Y) |

**Six-Sided** uses the images separately. **Cubemap** assembles them into one cube texture. For Cubemap, all six images must be square and have the same dimensions. [Level Checks](checks.md) can help you find a missing or mismatched face.
