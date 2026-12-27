# Object Types

An object has a place in the **Hierarchy** and a position in the level. An [asset](assets.md) supplies reusable data. For example, two Mesh objects can have different positions and share one stone material.

Choose **Create**, then select the new object in the Hierarchy to edit it. Start with [Transforms and shared properties](transforms.md) for **Name**, **Enabled**, **Transform** and **Scripts**.

## Empty

Creates a parent with just the shared controls. Group several pieces under an Empty to rotate them together around a pivot.

## Mesh

A new Mesh uses a plain cube. Assign geometry, material and collision separately. See [Mesh](mesh.md) for the difference between a floor, a hazard and decoration.

## Sprite

Displays a flat image. Create a [Sprite asset](images.md) first and assign it in the [Sprite Inspector](sprite-text.md). A new Sprite has no image.

## Text

Displays a label in the scene. Use [Text settings](sprite-text.md#text) for its font, size, alignment and wrapping.

## Light

Choose a [Directional, Point or Spot light](light.md) to illuminate scenery or cast shadows.

## Water

Creates a surface with waves, reflection and refraction. [Water](water.md) has no gameplay collision.

## Particle System

Emits individual particles over time or in bursts. Start with [a burst of sparks](particles.md#make-a-burst-of-sparks).

## Particle Force Field

Influences linked emitters. Adjust shape, range, direction, gravity, rotation, drag and falloff, then link the field in [External Forces](particles.md#connect-the-scene).

## Line

The player steers this object. [Line and Road Maker](line.md) covers speed, turns, waypoints, recording and building a playable road.

## Trigger

Runs a list of actions when a Line enters, turns inside or leaves a volume. Use [Triggers, Trigger Actions and Broadcasts](triggers.md) to control gameplay and start animations.

## Crown

A [checkpoint](checkpoints.md) records a place and time to resume after a collision. A Crown has its own activation volume.

## Crown Icon

A visual destination for a collected Crown’s aura. Create the icon, position it and select it in the [Crown](checkpoints.md#set-up-a-crown) Inspector. Its own Inspector contains just the shared controls.

## Diamond

A [collectible](checkpoints.md) with its own activation volume. Choose the Line, material and spin speed.

## Follow Camera

A [Follow Camera](cameras.md#follow-camera) frames a moving Line. Adjust its distance and smoothing, then animate its orbit with a Rotation node.

## Keyframe Camera

A [Keyframe Camera](cameras.md#keyframe-camera) can stay in a fixed location or follow a path you author. Try [a four-second camera move](keyframes.md#make-a-four-second-camera-move).
