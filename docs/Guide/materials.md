# Materials

A material describes how a surface looks. The same material can be used by several objects, so changing its color on the **Assets** tab can change a whole section of your level at once.

Choose **Assets → + → Create → Material**, or select an existing material in Assets. If you only want to change one Mesh object's appearance, right-click its material field and choose **Make Unique** first.

## Shader

**Name** identifies the material. **Shader** determines how its inputs are used to draw the surface. You can choose **Standard** or a **Lit** Shader Graph from this level. Screen Filters belong in [Post-processing](post-processing.md).

| Control | Function |
|---|---|
| New Graph | With Standard selected, creates a Lit graph, assigns it to this material and opens the graph editor. |
| Edit Graph | Opens the assigned graph. Changes to the graph itself affect every material using it. |
| Make Unique | Here, this duplicates the **graph** for the current material. It carries over the material's property values and remaps their animation tracks. Other objects that share this same material still share its new graph. |

Changing **Shader** clears overrides for the previous graph. The editor asks for confirmation when there are overrides. If an animation still targets the old graph, remove or retarget it before switching. **Cutout** is only available with Standard. Choose a supported mode before assigning a Lit graph.

### Graph Properties

The graph author chooses which properties to expose. A material uses each property's default until you supply a different value. Float properties with **Limit Range** use the bounds from the graph. Vector fields set the components together, color fields use the color picker and texture fields refer to textures in Assets.

**Reset All Properties** restores every exposed property on this material to its graph default in a single edit. It leaves the material inputs and animation tracks intact.

### Material Inputs

**Graph drives** lists the outputs connected in the graph. If the graph supplies its own **Base Color**, for instance, editing **Albedo** may have no visible effect. It depends on whether the graph reads that input. An unconnected output uses the corresponding material input.

## Surface inputs {#build-a-surface}

These controls are available on Standard materials and as inputs to Lit graphs. The numbers below describe the ordinary behavior of Standard.

| Field | Function |
|---|---|
| Albedo | Base color and alpha of the surface. When a **Texture** is assigned, the color multiplies the image. White preserves the original colors. |
| Texture | Image used for the base color and alpha. Leave it empty to use a solid color. |
| Tiling X / Tiling Y | Scale the texture coordinates horizontally and vertically. A value of 1 uses the mesh's original mapping. A value of 2 covers twice the coordinate range. [Wrap](images.md#texture) determines what happens beyond the edges. |
| Offset X / Offset Y | Shift the sampled coordinates along each axis. One unit is one full image width or height. |
| Emission | HDR color added to the material's own surface, even in shadow. Black turns the contribution off. Use [Bloom](post-processing.md) for a halo around bright surfaces. Emission alone doesn't place a light in your scene. |
| Metallic | From 0 for a nonmetal such as painted wood to 1 for bare metal. Higher values give the reflected light more of the surface color. |
| Smoothness | From 0 for broad, diffuse-looking reflections to 1 for sharp highlights. The result also depends on [environment reflections](lighting.md#fill-shadows). |
| Emission Texture | Multiplies **Emission** by the image. Black pixels stay dark. A black Emission color leaves the whole surface dark even with a texture. |
| Normal Map | RGB image that changes the direction used for lighting at each point on the surface. It can give a flat surface the appearance of grooves or bumps. |
| Normal Strength | Scales the normal map's effect from 0 to 2. Zero removes the detail, 1 uses the original strength. |
| Flip Green | Reverses the vertical component of the normal map. Try this if dents look raised. The source image stays unchanged. |
| Mode | Determines how the surface uses alpha. See the modes below. |
| Cutoff | Standard only. In **Cutout**, discards pixels whose alpha is below this threshold, from 0 to 1. The default is 0.5. The field has no effect in the other modes. |

![Color picker with numeric RGB channels, a hue strip and a hexadecimal value](/media/reference/ColorActions.png)

*You can enter a HEX value or choose a color visually. HDR fields such as Emission also have an Exposure control.*

## Rendering mode {#choose-the-rendering-mode}

| Mode | How it uses alpha |
|---|---|
| Opaque | The surface hides what's behind it, regardless of alpha. |
| Cutout | A pixel is either fully drawn or discarded. Useful for leaves and fences that should still cast shadows. Standard only. |
| Fade | Decreasing alpha fades out the whole surface, including highlights. |
| Transparent | Decreasing alpha lets you see through the surface while preserving highlights, as on glass. |

Fade and Transparent skip depth writes and shadow casting. Transparent layers may overlap differently as the camera moves. A visually transparent wall can still stop the Line. The [Mesh object's Collision setting](mesh.md) controls that.

## Normal and Alpha on a Lit graph {#try-a-normal-map-and-a-fade}

A normal map needs [usable UV0 coordinates and tangents](models.md#prepare-a-mesh-for-shaders). With a Lit graph, leave **Normal (Tangent Space)** unconnected to use the material map. To add a second layer, use **Normal Unpack** on a sampled normal texture and **Normal Blend** to combine it with the first normal.

A Lit graph can supply its own **Alpha**. Choose Fade or Transparent for the result to be visible. In Opaque, the editor skips calculations used only for Alpha. The [Shader Lab](shader-lab.md) walkthrough shows both surface detail and transparent materials.

## Animate a material

Select the material in Assets and open **Animation**. You can animate its color, emission, metallic, smoothness, normal strength and alpha cutoff. The cutoff only changes the appearance of a Cutout material. See [Animation properties](properties.md#materials) for the available paths.

An exposed graph Float, vector, Color or HDR Color can also be animated under **Shader Properties**. Color tracks control RGB. Texture references stay fixed. Renaming a graph property preserves the binding. Remove or retarget its animations before hiding it, deleting it or changing its type.

For example, a graph might multiply its emission color by an exposed Float named **Glow**. Animating Glow brightens or dims all the objects using this material. Other materials using the same graph can have their own values and animations.
