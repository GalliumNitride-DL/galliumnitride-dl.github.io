# Animating Objects

Animations are what give life to your level. You can create all kinds of animations inside the DLFC Level Editor (for example, [trigger animations](Pyramid.md#open-pyramid-with-a-trigger), [keyframe animations](../keyframes.md), and more).

Here we will start with the simplest kind: animating with predefined animation nodes.

<span id="move-the-wall"></span>

## Animate the wall

Inside the DLFC Level Editor, each object holds a collection of **animation tracks**. Each track represents a sequence of changes to the object over time. Each track
consists of **animation nodes** that describe a single change to the object.

When in Playtest, the nodes and tracks are evaluated to determine the object's state.

> Assets and the scene itself can hold animation tracks of their own, too (see [Choose the target](../animation.md#choose-the-target)). They can be used to animate properties such as a material's color or the scene's fog. They work the same way as objects' tracks.

For example, we can animate the wall to move to another position at a fixed time.

1. Select the wall object in the Hierarchy and open **Animation** beside the Inspector.
2. Choose **Add Track → Game Start**. This adds an empty **animation track** to the wall object. The track will start as soon as the player starts the level.
3. Within the new track, choose **+ Add Node**. Search for `Position` and choose **Transform / Position**. This creates a new **animation node** inside the track that alters the wall's position when evaluated.

![Wall add node](/media/first-light/wall-add-node.png)

4. Now we can set the node's properties to define how the wall moves.

> All transform animations take place in [**local space**](../transforms.md#position-rotation-and-scale) (relative to the object's parent).

![Wall node properties](/media/first-light/wall-animation-node.png)

- **Delay** is how long the node waits before starting the animation.
- **Duration** is how long the animation takes to complete.
- [**Interpolation**](../curves.md) defines how the animation progresses over time. For example, **In Out Sine** starts slowly, speeds up in the middle, and slows down at the end, creating a smooth motion.
- **Value** is the final value to animate the position to.
- **Use Delta** determines whether the value above is absolute or relative to the object's starting position. If checked, the wall will move relative to its starting position.

In the configuration in the above screenshot, the wall will wait for 1 second after the level starts, then move to `(0, 30, 15)` over 2 seconds, with the In Out Sine interpolation. The wall will rise up into the air and out of the way of the Line.

> By default, all the animation nodes within a track are evaluated sequentially, and the delay of each node means the waiting time after its previous node finishes.
>
> If you want to animate multiple properties at the same time, you can use the **Parallel** node to group several nodes together. See [Special nodes](../animation.md#special-nodes).

## Check the Motion with Preview

Turn on **Preview** in the top toolbar. If you drag the playhead across the Timeline, you will see the wall rise up at the right time. You can also Playtest the level to see the animation in action.

## Animate the Follow Camera

Similarly, we can animate the Follow Camera to rotate around the Line while it moves forward. This is done by animating its **Rotation** property.

> The Follow Camera is the only object in DLFC Level Editor whose Transform / Rotation is treated differently. See [how the Follow Camera orbits the Line](../cameras.md#follow-camera).
