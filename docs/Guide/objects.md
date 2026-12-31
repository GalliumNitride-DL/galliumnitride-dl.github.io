# Object Types

The floor, the wall and the Line we created in [Get Started](Beginner/README.md) are all **objects**. You can find them in the **Hierarchy**. Select one to see its properties in the **Inspector**.

To add another object, use **Create** on the menu bar, or the **+** button in the [Touch workspace](touch.md).

Each object has a [name, an Enabled switch and a Transform](transforms.md). The object's type determines which fields you see below the Transform. If you select several objects, the Inspector shows the settings they have in common.

<!-- Screenshot
ID: objects-hierarchy-inspector
Subject: The Hierarchy and Inspector
Show: Two Mesh objects using the same material. Select one and keep its Transform, Mesh and Material fields in view.
-->

> Suppose we have ten trees in a level. Each tree is a separate object. They can all use the same mesh and material [assets](assets.md). Moving one tree leaves the other nine in place. Changing the material's color affects all ten.

## Empty

An Empty has just the shared settings. You won’t see the Empty itself in Playtest. Its [Transform](transforms.md#build-a-hinged-door) comes in handy when you want to move or rotate several objects as a group. You can make them all children of the Empty and animate the Empty alone.

## Mesh

A [Mesh](mesh.md) gives a 3D model a place in the level. You can choose its shape, assign materials and decide whether it acts as Ground, an Obstacle or scenery. A new Mesh is a plain cube.

## Sprite

A [Sprite](sprite-text.md#sprite) displays a flat image in the scene. Assign a Sprite asset to see it. You can tint it, flip it or make it face the camera.

## Text

[Text](sprite-text.md#text) displays a string in the scene. You can choose the font, fit the lettering to a rectangle and set its alignment, wrapping and facing.

## Light

A [Light](light.md) illuminates objects and can cast shadows. Choose Directional, Point or Spot. The Sun in a new level is a Directional light.

## Water

[Water](water.md) draws a surface with waves and optional reflection and refraction. The Line can pass through it.

## Particle System

A [Particle System](particles.md) emits small images or meshes. Its modules control how particles appear, move, interact with the scene and disappear.

## Particle Force Field

A [Particle Force Field](particles.md#particle-force-field) affects particles from the systems that reference it under **External Forces**. It has no effect on the Line.

## Line

The [Line](line.md) is the cube you control during gameplay. Its Inspector determines the speed and direction of the Line, its appearance and what happens when it dies. You can also record its path and use **Road Maker** to build a road along it.

## Trigger

A [Trigger](triggers.md) runs actions when a Line enters a volume, turns inside it or leaves it. Actions can affect the Line, control a camera or particle system, send a broadcast or end the level.

## Crown

A [Crown](checkpoints.md#set-up-a-crown) is a checkpoint. It has its own pickup volume and determines when and where the player resumes the level.

## Crown Icon

A [Crown Icon](checkpoints.md#crown-icon) gives a collected Crown’s aura a destination. It has only the shared Inspector fields. Choose the icon on the Crown itself.

## Diamond

A [Diamond](checkpoints.md#diamond) is a collectible. Its Inspector controls which Line can collect it, what it looks like and the shape of its pickup volume.

## Follow Camera

A [Follow Camera](cameras.md#follow-camera) follows a Line. Its rotation determines the angle from which you see the Line.

## Keyframe Camera

A [Keyframe Camera](cameras.md#keyframe-camera) uses its own Transform. It can stay still or move along a path you animate.
