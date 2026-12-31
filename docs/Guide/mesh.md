# Mesh

We used a **Mesh** for both the floor and the wall in [Get Started](Beginner/Objects.md). Both were cubes. The Line could run on one of them and would die upon hitting the other. What distinguishes the two is their **Collision** setting.

## Mesh settings {#set-up-a-platform}

A Mesh object refers to a mesh asset for its shape and a material asset for its appearance. The **Collision** setting belongs to the object itself.

| Field | What it controls |
|---|---|
| **Mesh** | The mesh asset used by this object. **None (plain cube)** gives you a cube one unit across before scaling. Use the circle at the right to choose a built-in primitive or an imported mesh. |
| **Material** | The [material](materials.md) applied to the shape. **None (inherit)** uses the mesh’s default material, or a plain white surface if there’s no default. When the object has several material slots, expand **Materials** instead. |
| **Collision** | How the whole object interacts with the Line. All material slots share this setting. |

### Collision

| Collision | Behavior |
|---|---|
| **None** | The Line passes through. Use this for scenery, even if the object looks solid. |
| **Ground** | The Line can run, land and turn on the surface. |
| **Obstacle** | Contact kills the Line. [Over When Die](line.md#set-the-starting-pose) on that Line decides whether its death ends the run. |

> The visible surface and the collision shape can differ. Making a material transparent or moving its vertices with a shader leaves the collider in place.

## Changing the mesh {#change-the-shape}

Changing **Mesh** keeps the object’s [Transform](transforms.md), so a new shape with a different size or pivot may appear somewhere unexpected. The two sides of a **Half Pyramid**, for instance, fit together when they share a pivot and one has been turned 180° around Y.

The **Change Mesh?** prompt appears if replacing a mesh would clear slot overrides or the current material would cover the new mesh’s defaults. **Keep Base** carries the base material over. **Use Mesh Defaults** clears it. Replacing the mesh clears the old slot overrides in either case.

## Materials

An imported mesh can be divided into parts called **submeshes**. Each has a material **slot**. If there’s more than one slot or you’ve overridden a slot, you’ll see **Materials** in the Inspector.

Which material will you see on a particular part? An assignment on the slot takes precedence. Otherwise the part uses **Base Material**. If you leave both empty, it uses the mesh asset’s default for that slot.

<!-- Screenshot
ID: mesh-material-slots
Subject: Material assignments on a Mesh object
Show: A placed model with Materials expanded in the Inspector. Show one overridden slot and one slot using the base material, with the corresponding parts visible in the Viewport.
-->

| Control | What it does |
|---|---|
| **Base Material** | Applies to every slot without its own override. Choose **Use Mesh Defaults** to let those slots use the defaults on the mesh asset. |
| Named slot | Shows the material currently used for this part. Assigning one here overrides the base and the mesh default for just this part of this object. |
| **Reset** | Clears the override on the selected row. The slot uses the base material, or its mesh default if there’s no base. |
| **Assign to All** | Clears all slot overrides so the base material covers every part. Available after you choose a base material. |
| **Reset All** | Clears both the base and all slot overrides on the object. The mesh’s default assignments remain intact. |

Right-click a material field and choose **Reveal Material** to select the shared asset. **Make Unique** creates a separate copy for the selected assignment. Use it before changing a material if you want the other objects using it to stay as they are.

For the defaults shared by every placement of a model, see [Material slots](models.md#give-a-mesh-several-materials).
