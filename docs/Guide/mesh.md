# Mesh

Use a Mesh for a platform, obstacle or piece of scenery. A **Mesh object** is one placement in the level. Its **Mesh** field chooses the shape and its **Material** field chooses the surface.

## Set up a platform

1. Choose **Create → Mesh**. An empty Mesh field uses a unit cube. Keep the default rotation and use **Scale** `(6, 1, 10)`.
2. Set **Position** to `(0, -0.5, 0)`. The top face now sits at Y = 0.
3. Choose **Ground** under **Collision**. With no scaled parent, a Line centered at `(0, 0.5, 0)` starts resting on the platform.
4. To make a barrier, duplicate the Mesh and set its collision to **Obstacle**. Give it a contrasting [material](materials.md) and move it away from the spawn point.

| Collision | Effect during Playtest |
|---|---|
| None | A Line passes through the shape. Useful for background scenery. |
| Ground | Provides a solid surface to land on and turn on. |
| Obstacle | Contact kills the Line. **Over When Die** on the Line decides whether that death ends the run. |

The same material works on all three. Transparent pixels and vertex displacement in a shader do not change the gameplay collision shape. Run a playtest to check clearance.

## Change the shape

Use the ring button on the Mesh field to pick a built-in shape or imported geometry. **Half Pyramid** is a single half of an ending. Its origin lies along the cut face. Place the second half and animate the two objects independently.

A model placed from Assets creates ordinary objects. Select a mesh child to change its geometry or material. A pivot group has no Mesh section. For separate colors on different surfaces, see [material slots](models.md#give-a-mesh-several-materials).
