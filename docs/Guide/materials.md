# Materials

In [Adding More Objects](Beginner/Objects.md), we used a material to give the wall a color. We can also use a material to put an image on the wall, make its surface look metallic or make the wall transparent.

Choose **Assets → + → Create → Material** to create a new material. Select it in Assets to see its properties in the Inspector.

> Several objects can share the same material. If you only want to change the appearance of one Mesh object, right-click its material field and choose **Make Unique** first.

## Shader

**Name** is the name of the material you see in the editor. A **Shader** determines how the editor uses the material's properties to draw the surface.

- **Standard** is the built-in shader. It already supports all the [surface inputs](#build-a-surface) below.
- A **Lit** [Shader Graph](../ShaderGraph/Examples.md) lets you decide how to calculate any of these outputs yourself. To process the entire camera image, use a Screen Filter in [Post-processing](post-processing.md).

<!-- Screenshot
ID: material-lit-shader
Subject: Material Inspector with a Lit graph
Show: A Lit graph assigned in Shader, one exposed Float under Graph Properties, the Reset All Properties button and the Material Inputs heading.
-->

| Control | Function |
|---|---|
| New Graph | With Standard selected, creates a Lit graph, assigns it to this material and opens the graph editor. |
| Edit Graph | Opens the assigned graph. Changes to the graph itself affect every material using it. |
| Make Unique | Duplicates the graph for the current material. Carries over the material's property values and updates their animation tracks to use the copy. |

> **Make Unique** on a Mesh object's Material field gives you a copy of the *material*. **Make Unique** beside the shader gives you a copy of the *graph*. If several walls use the same material, making its graph unique still changes the graph for all those walls.

Changing **Shader** clears overrides for the previous graph. The editor asks for confirmation when there are overrides. If an animation still targets the old graph, remove or retarget it before switching. **Cutout** is only available with Standard. Choose a supported mode before assigning a Lit graph.

### Graph Properties

These fields come from the properties marked **Exposed** in the graph. Two materials using the same graph can have different values for these fields.

A material uses each property's default until you change it. A Float with **Limit Range** uses the limits set in the graph. Vector fields set the components together, color fields use the color picker and texture fields refer to textures in Assets.

**Reset All Properties** restores every exposed property on this material to its graph default in a single edit. It leaves the material inputs and animation tracks intact.

### Material Inputs

**Graph drives** lists the outputs connected in the graph. The remaining outputs use the corresponding material inputs.

For example, suppose you connected a **Color** node directly to **Base Color**. You can still edit the material's **Albedo**, but it will have no effect on Base Color. To use Albedo in this calculation, the graph has to read it from the material.

## Surface inputs {#build-a-surface}

The fields below describe the behavior of **Standard**. A Lit graph can also use these values in its calculations.

### Base color and texture

| Field | Function |
|---|---|
| Albedo | Base color and alpha of the surface. When a **Texture** is assigned, the color multiplies the image. White preserves the original colors. |
| Texture | Image used for the base color and alpha. Leave it empty to use a solid color. |
| Tiling X / Tiling Y | Scale the texture coordinates horizontally and vertically. A value of 1 uses the mesh's original mapping. A value of 2 covers twice the coordinate range. [Wrap](images.md#texture) determines what happens beyond the edges. |
| Offset X / Offset Y | Shift the sampled coordinates along each axis. One unit is one full image width or height. |

### Emission and reflections

| Field | Function |
|---|---|
| Emission | HDR color added to the surface, even in shadow. Black turns emission off. Use [Bloom](post-processing.md) for a halo around bright surfaces. Emission alone doesn't light the surrounding objects. |
| Metallic | From 0 for a nonmetal such as painted wood to 1 for bare metal. Higher values give the reflected light more of the surface color. |
| Smoothness | From 0 for broad, diffuse-looking reflections to 1 for sharp highlights. The result also depends on [environment reflections](lighting.md#fill-shadows). |
| Emission Texture | Multiplies **Emission** by the image. Black pixels stay dark. A black Emission color leaves the whole surface dark even with a texture. |

![Color picker with numeric RGB channels, a hue strip and a hexadecimal value](/media/reference/ColorActions.png)

*You can enter a HEX value or choose a color visually. HDR fields such as Emission also have an Exposure control.*

### Normal map

A normal map changes the direction used for lighting at each point on the surface. This can give a flat surface the appearance of grooves or bumps. The outline of the mesh stays the same.

| Field | Function |
|---|---|
| Normal Map | RGB texture containing the surface directions. |
| Normal Strength | Scales the normal map's effect from 0 to 2. Zero removes the detail, 1 uses the original strength. |
| Flip Green | Reverses the vertical component of the normal map. Try this if dents look raised. The source image stays unchanged. |

## Rendering mode {#choose-the-rendering-mode}

The fourth component of Albedo is **Alpha**. A value of 1 means fully opaque, and 0 means fully transparent. Whether changing it makes your wall transparent depends on **Mode**.

| Mode | How it uses alpha |
|---|---|
| Opaque | The surface hides what's behind it, regardless of alpha. |
| Cutout | A pixel is either fully drawn or discarded. Useful for leaves and fences that should still cast shadows. Standard only. |
| Fade | Decreasing alpha fades out the whole surface, including highlights. |
| Transparent | Decreasing alpha lets you see through the surface while preserving highlights, as on glass. |

In **Cutout** mode, **Cutoff** determines which pixels to discard. Pixels with an alpha below the cutoff are discarded. The range is 0 to 1 and the default is 0.5. Cutoff has no effect in the other modes.

**Fade** and **Transparent** skip depth writes and shadow casting. Transparent surfaces can appear to overlap in a different order as the camera moves.

> A completely transparent wall can still stop the Line. Check **Collision** on the [Mesh object](mesh.md).

## Normal and Alpha on a Lit graph {#try-a-normal-map-and-a-fade}

A normal map needs [usable UV0 coordinates and tangents](models.md#prepare-a-mesh-for-shaders). With a Lit graph, leave **Normal (Tangent Space)** unconnected to use the material map. To add a second layer, use **Normal Unpack** on a sampled normal texture and **Normal Blend** to combine it with the first normal.

A Lit graph can supply its own **Alpha**. Choose Fade or Transparent for the result to be visible. In Opaque, the editor skips calculations used only for Alpha. The [Shader Lab](shader-lab.md) walkthrough shows both surface detail and transparent materials.

## Animate a material

Select the material in Assets and open **Animation**. You can animate its color, emission, metallic, smoothness, normal strength and alpha cutoff. The cutoff only changes the appearance of a Cutout material. See [Animation properties](properties.md#materials) for the available paths.

An exposed graph Float, vector, Color or HDR Color can also be animated under **Shader Properties**. Color tracks control RGB. Texture references stay fixed. Renaming a graph property preserves the binding. Remove or retarget its animations before hiding it, deleting it or changing its type.

For example, a graph might multiply its emission color by an exposed Float named **Glow**. Animating Glow brightens or dims all the objects using this material. Other materials using the same graph can have their own values and animations.
