# Mesh

A floor, an obstacle and a piece of scenery can all use exactly the same cube. **Mesh** determines the shape you see, **Material** determines how the surface looks, and **Collision** determines what happens when the Line touches it.

## Mesh settings {#set-up-a-platform}

| Field | What it controls |
|---|---|
| **Mesh** | The mesh asset used by this object. **None (plain cube)** gives you a cube one unit across before scaling. Use the circle at the right to choose a built-in primitive or an imported mesh. |
| **Material** | The [material](materials.md) applied to the shape. **None (inherit)** uses the mesh’s default material, or a plain white surface if there’s no default. When the object has several material slots, expand **Materials** instead. |
| **Collision** | How the whole object interacts with the Line. All material slots share this setting. |

| Collision | Behavior |
|---|---|
| **None** | The Line passes through. Use this for scenery, even if the object looks solid. |
| **Ground** | The Line can run, land and turn on the surface. |
| **Obstacle** | Contact kills the Line. [Over When Die](line.md#set-the-starting-pose) on that Line decides whether its death ends the run. |

> The visible surface and the collision shape can differ. Making a material transparent or moving its vertices with a shader leaves the collider in place.

## Change the shape

Changing **Mesh** keeps the object’s [Transform](transforms.md), so a new shape with a different size or pivot may appear somewhere unexpected. The two sides of a **Half Pyramid**, for instance, fit together when they share a pivot and one has been turned 180° around Y.

The **Change Mesh?** prompt appears if replacing a mesh would clear slot overrides or the current material would cover the new mesh’s defaults. **Keep Base** carries the base material over. **Use Mesh Defaults** clears it. Replacing the mesh clears the old slot overrides in either case.

## Materials

An imported mesh can be divided into parts that use different materials. Each part has a **slot**. The Inspector shows **Materials** when the mesh has several slots or there are slot overrides.

| Control | What it does |
|---|---|
| **Base Material** | Applies to every slot without its own override. Choose **Use Mesh Defaults** to let each slot use its asset default instead. |
| Named slot | Shows the material currently used for this part. Assigning one here overrides the base and the mesh default for just this part of this object. |
| **Reset** | Clears the override on the selected row. The slot uses the base material, or its mesh default if there’s no base. |
| **Assign to All** | Clears all slot overrides so the base material covers every part. Available after you choose a base material. |
| **Reset All** | Clears both the base and all slot overrides on the object. The mesh’s default assignments remain intact. |

Right-click a material field and choose **Reveal Material** to select the shared asset. **Make Unique** creates a separate copy for the selected assignment. Use it before changing a material if you want the other objects using it to stay as they are.

For the defaults shared by every placement of a model, see [Material slots](models.md#give-a-mesh-several-materials).
