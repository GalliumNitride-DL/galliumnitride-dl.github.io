# Lighting and skyboxes

When you create a level, you'll find a directional [Light](light.md) named **Sun** in the Hierarchy and a Skybox asset named **Sky** in Assets.

Select **Sun** to change the direction of the sunlight. Select **Sky** to change the appearance of the sky. **Level Settings → Lighting** determines which Light and Skybox the level uses.

## Sun Source and Skybox {#choose-the-sun-and-sky}

The Sun and the Skybox are related. If you use a procedural sky, rotating the Sun also moves the sun disk across the sky.

| Field | Function |
|---|---|
| Sun Source | A directional Light in the scene. Its rotation determines the position of the sun in a procedural sky. **Automatic** uses the brightest active directional light. If you want a particular light to remain the sun as other lights change intensity, assign it here. |
| Skybox | The [Skybox asset](#skybox-inspector) used for the background, sky lighting and reflections. **None** clears the assignment. |

> If the sky looks right in the Viewport but you can't see it in **Camera Preview**, check **Clear Mode** on the [camera](cameras.md). A camera that clears to a solid color can hide the sky even though it's still lighting the level. Choose **Skybox** to draw it.

## Ambient Light {#fill-shadows}

Why can you still see the side of a cube facing away from the sun, even in a level with only one Light?

The scene also receives **Ambient Light**. You can use the sky to light the scene, or choose the colors yourself.

<!-- Screenshot
ID: lighting-ambient-gradient
Subject: Ambient Light in Gradient mode
Show: A white cube and sphere under distinct Sky, Equator and Ground colors. Include the corresponding fields in Level Settings.
-->

| Mode | Fields |
|---|---|
| Skybox | Uses the level's skybox. There are no additional color fields. |
| Color | **Color** supplies the same ambient light from every direction. |
| Gradient | **Sky Color** lights upward-facing surfaces, **Equator Color** lights vertical surfaces and **Ground Color** lights downward-facing surfaces. A sloping surface receives a blend. |

These color fields support HDR. Use **Exposure** in the color picker for a color brighter than white.

**Ambient Strength** multiplies the ambient light in any of the three modes. It ranges from 0 to 8. At 1 you get the original strength. At 0 you can still see direct light from the Sun and other lights.

### Reflection Strength

**Reflection Strength** controls how much of the environment appears in reflections, from 0 to 1. The difference is easiest to see on a smooth metallic [material](materials.md).

## Skybox Inspector

Use **Assets → + → Create → Skybox** to create another sky. Creating it doesn't replace the level's current sky. Assign the new asset in **Level Settings → Lighting** when you want to use it.

**Name** identifies the asset in the editor. **Type** determines which fields appear below it.

- All four types have **Exposure**, a brightness multiplier from 0 to 8. A value of 1 leaves the original brightness unchanged.
- **Panoramic**, **Six-Sided** and **Cubemap** use images. **Tint** colors the images and **Rotation** turns the sky around the vertical axis, from −360° to 360°.

### Procedural

A procedural sky generates its own sun, atmosphere and horizon. It needs no textures.

| Field | Function |
|---|---|
| Sun Disk | **None** hides the disk, **Simple** draws a basic disk and **High Quality** gives you more control over its appearance. Hiding the disk leaves the Light itself on. |
| Sun Size | Apparent size of the disk, from 0 to 1. |
| Sun Convergence | How tightly the light around the disk is concentrated in High Quality mode, from 1 to 10. |
| Atmosphere | Thickness of the atmosphere, from 0 to 5. This changes how much light scatters through the sky, particularly near the horizon. |
| Sky Tint | Tints the sky above the horizon. |
| Ground Color | Colors the lower part of the skybox. This is separate from the ambient **Ground Color** and any floor material. |

### Panoramic

A panoramic skybox wraps one image around the scene.

| Field | Function |
|---|---|
| Panorama | One [texture](images.md#texture) containing the panorama. |
| Image | Choose **360 Degrees** for a complete panorama or **180 Degrees** for a view covering half the sky. |
| Mirror Back | For a 180° image, fills the back half with a mirrored copy of the front. |

### Six-Sided and Cubemap

Imagine looking at the sky from inside a cube. These two types use one [texture](images.md#texture) for each face of the cube. Check the axis signs on the left and right faces when you assign images exported by another program.

| Pair | Positive axis | Negative axis |
|---|---|---|
| Z | Front (+Z) | Back (−Z) |
| X | Left (+X) | Right (−X) |
| Y | Up (+Y) | Down (−Y) |

**Six-Sided** uses the images separately. **Cubemap** assembles them into one cube texture. For Cubemap, all six images must be square and have the same dimensions. [Level Checks](checks.md) can help you find a missing or mismatched face.
