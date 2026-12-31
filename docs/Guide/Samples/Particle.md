# Particle Lab

[Download Particle Lab](/samples/Particle%20Lab.dlfclevel)

The three displays in this scene demonstrate different ways to control particles. A fourth effect travels between the displays.

Open the bundle, switch to **Camera Preview**, turn on **Preview** and press **Play**. Give the scene a few seconds to fill up.

> Scrubbing the Timeline alone won't advance the [particle simulation](../particles.md).

![Three displays labeled Orbit, Cascade and Vortex in Particle Lab.](/samples/Particle%20Lab.png)

*Orbit shows changes over each particle’s lifetime. Cascade shows contact with the scene. Vortex shows an external influence.*

## Orbit

Select **01 Orbit → Orbit / Donut**. There are two different animations to look for here.

- In **Animation**, a Keyframe node inside a Loop changes the radius of the emitter.
- In the Inspector, **Size over Lifetime** changes the size of each particle as it ages. The two curves in this field determine the range of sizes.

Try moving the lower curve closer to the upper one and replay the effect. The particles should look more alike in size, even though the radius of the ring still changes. Undo your edit.

## Cascade

Where do the sparks at the bottom of the fountain come from?

Select **02 Cascade → Cascade / Fountain**. **Collision** lets the particles hit the stand. In **Sub Emitters**, the **Collision** event refers to a separate particle system called **Cascade / Impact sparks**.

On your copy, remove the Collision module with its trash button. Replay the effect and watch the particles near the stand. The sparks that depended on those collisions disappear too. Undo the edit to restore the module.

## Vortex

Select **03 Vortex → Vortex / Updraft**. Under **External Forces** you'll find a reference to **Vortex / Hemisphere**. This is a Particle Force Field. Select it in the Hierarchy, uncheck **Enabled** and replay the effect. Compare the path of the particles with and without the field.

There's also a **Triggers** module on the Updraft. When a particle enters **Vortex / Star gate**, the **Enter** setting sends a Trigger event to the **Vortex / Glint sheet** sub-emitter.

## Transit

Select **04 Transit → Transit / Distance trail**. Under **Emission**, the **Rate** is 0. How does it leave a trail?

The Position animation moves the emitter across the scene. **Rate over Distance** is set to 24, so the system emits 24 particles per unit of travel. When it stands still, no new particles are emitted. The **Trails** module isn't needed for this effect.

For a smaller example, see [a single burst](../particles.md#make-a-burst-of-sparks).
