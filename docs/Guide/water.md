# Water

**Create → Water** adds a rectangular water surface to the level. Each Water object has its own material. You can adjust it directly in the Inspector without creating an asset or affecting any other Water objects.

> Water has no collision. If you want the Line to run across the water, you’ll need to put a [Mesh](mesh.md) there and set its **Collision** to **Ground**.

## Color and waves

The surface lies in the object's local XZ plane, with the pivot at its center. **Wave Height** controls how far the surface moves up and down. **Steepness** also moves it sideways. This is why reducing Steepness to 0 can leave you with moving waves.

| Field | Range | What it controls |
|---|---|---|
| **Color** | RGB | Base color of the surface before lighting. Use Opacity for transparency. |
| **Opacity** | 0–1 | How strongly the water’s own color covers the scene below. Defaults to 0.77. With Refraction on, lowering this value reveals more of the refracted image. |
| **Wave Height** | 0–5 | Vertical displacement of the surface in local units. Set it to 0 for flat water. Defaults to 0.5. |
| **Wavelength** | 0.2–50 | Spacing of the wave pattern in local units. A larger value gives you broader waves. Defaults to 4. |
| **Wave Speed** | −8 to 8 | Rate at which the pattern moves. Negative values reverse the movement. At 0 the waves keep their shape and stand still. Defaults to 0.5. |
| **Direction** | −3600° to 3600° | Rotates the pattern within the water’s local plane. A full turn is 360°. Defaults to 180°. |
| **Steepness** | 0–1 | Horizontal displacement along the wave pattern. Increasing it sharpens the slopes. At 0 the surface still moves vertically. Defaults to 0.2. |

## Reflection and refraction {#test-reflection-and-refraction}

When you look into a pool, you may see both the reflection of a tree and the stones on the bottom. **Reflection** gives you the image of the tree. **Refraction** gives you the distorted view of the stones. The two switches are independent.

<!-- Screenshot
ID: water-reflection-refraction
Subject: Reflection and Refraction
Show: The same pool and camera with Reflection alone, Refraction alone and both enabled. Place an object above the water and a patterned floor below it.
-->

| Field | What it controls |
|---|---|
| **Reflection** | Renders a mirrored view of the scene above the surface. Off by default. |
| **Reflectivity** | Strength of that image, from 0 to 1. Defaults to 0.55. Reflections become more prominent when you look almost parallel to the surface. |
| **Refraction** | Renders a view through the surface so you can distort the objects beneath it. Off by default. |
| **Distortion** | How much the wave slopes shift the reflected and refracted images. Ranges from 0 to 1 and defaults to 0.2. With both effects off there’s no image to distort. |

> Each effect requires an extra view of the scene for each visible water surface and viewing camera. If you don’t need an effect, turn it off. Setting Reflectivity or Distortion to 0 leaves the effect enabled.

## Surface dimensions

The surface is divided into a grid. A wave can only move the vertices of this grid. If you enlarge the surface without adding subdivisions, the vertices get farther apart and the smaller waves may disappear.

| Field | Range | What it controls |
|---|---|---|
| **Width** | 0.1–2000 | Size along local X, before Transform scale. Defaults to 20. |
| **Depth (Z)** | 0.1–2000 | Size along local Z, before Transform scale. Defaults to 20. This is the length of the surface, unrelated to how far underwater an object is. |
| **Subdivisions** | 2–160 | Number of cells along each edge. The default of 48 gives you a 48 × 48 grid. Decrease it for larger facets or increase it to show small waves on a large surface. |

## Animation and respawn

All the [water settings above the dimensions](properties.md#water) can be animated. Width, Depth (Z) and Subdivisions stay fixed. The waves themselves run on a separate clock. Scrubbing or going back to a Crown restores the animated values, while the ripples keep moving.
