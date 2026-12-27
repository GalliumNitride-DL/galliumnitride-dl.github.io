# Particle Systems

A Particle System creates many small images or meshes from one object. The object is the **emitter**. Each particle lives for its own **lifetime**. The emitter can keep producing particles long after the first ones disappear.

## Inspect a working effect

Open [Particle Lab](/samples/Particle%20Lab.dlfclevel), enable **Preview** and start playback. Use **Camera Preview** to see the three displays together. Select **Orbit / Donut** for paired curves, **Cascade / Fountain** for collisions or **Vortex / Hemisphere** for the force field.

![Particle Lab gallery](/samples/Particle%20Lab.png)

*Use the [Particle Lab walkthrough](Samples/Particle.md) to compare a shaped emitter, collisions and an external force field in one scene.*

## Choose how long the effect runs

Under **Main**, set **Duration** for one emission cycle. Turn on **Loop** for a continuous fountain. Set **Start Delay** to wait before the effect begins. Under **Start Properties**, set a particle’s initial lifetime, speed, size and color.

Choose **World** space if a passing vehicle should leave smoke behind. Choose **Local** if a halo should follow the vehicle. Choose **Custom** to supply an explicit **Reference** object.

## Make a burst of sparks

1. Create a **Particle System**. Under **Emission**, set Rate to 0. Add a burst at 0 seconds with Count 24. Set Min Count to 12 for 12–24 sparks. Leave Min Count at 0 for exactly 24 sparks.
2. Open **Add Module** and choose **Color over Lifetime**. Use the field chevron to choose **Gradient**. Add an orange stop between white and red on the lower rail. Set the rightmost stop on the upper rail to 0% alpha. Stop positions and opacity can be edited numerically. Ctrl+Z works inside the color picker, then inside the gradient. Closing the gradient records one edit.
3. Add **Size over Lifetime** and choose **Random Between Two Curves**. Use **A** and **B** to draw two downward curves on one plot. The shading shows the range of sizes. Use **Collision** to choose Ground, Obstacle or both. Sparks always pass through Lines, pickups and Water.
4. To add wind, create a **Particle Force Field**, set Direction, and link it under **External Forces** on the emitter. Only linked fields affect it.
5. To add a flash on impact, create a second Particle System and turn off its **Play on Start**. Under **Sub Emitters** on the first system, reference the second and choose Collision. Set Count on the link. For a volume effect, choose Trigger instead, add a Trigger under **Triggers**, and set Enter to Emit. These contacts never execute gameplay actions.

Press Play with Preview on. To repeat your test, press Stop and start again. The **Add Module** menu opens an existing module or adds it to your stack. Click its trash icon to remove it. You can restore its settings by adding it again.

## Trigger a burst during play

To throw sparks when the Line crosses a gate, turn off **Play on Start** on the emitter. Put a Trigger across the road, choose **Enter**, and add **Emit Particles** to its Actions. Select the emitter in **Particle System** and set **Count** to `24`. The action supplies the count for this burst. For a whole timed sequence, choose **Play Particles** to run the emitter’s own schedule.

Use Playtest to cross the gate. Scrubbing can show where the emitter will be without firing the action.

## Choose a module

| Goal | Controls |
|---|---|
| Keep sparks attached to a moving object or leave them behind | Choose Local or World simulation space. Use a referenced transform for a third frame of reference. |
| Leave an even trail behind a moving emitter | Set a rate over distance. Compare **Transit / Distance trail** in Particle Lab at different speeds. |
| Emit around a tube | Select the Donut shape. The two large rings show the inner and outer edges. The small cross sections show the tube thickness. |
| Follow a route or spiral | Add velocity, orbital and radial movement. Gravity remains in world space. |
| Change an existing particle | Add force, drag, speed limits or noise. These act after birth. |
| Vary the look over time | Use Color, Size or Rotation over Lifetime. The by-speed variants use the speed of each particle. |
| Flip between drawings | Use Texture Sheet Animation. Choose the grid, row and timing source. Try age for an explosion or FPS for a constant flicker. |
| Draw a tail | Use Trails. Set width, color and lifetime. With an empty trail material, the tail uses the main material. |
| Change the shape of each particle | Use Renderer to pick a billboard, stretch or mesh mode. A texture with alpha gives a billboard its silhouette. |

## Edit a distribution

Try a single value first. Use Random Between Two Constants to vary each birth within a range. For two curves, the editor displays both profiles with a shared scale. Check the horizontal axis before changing a point. It can represent age, emitter cycle, speed, distance or length.

![Gradient with opacity stops above and three color stops below](/media/advanced/gradient.svg)

*The colors change from white to orange to red. Opacity stays at 100% until the orange stop and then fades to zero.*

In a gradient, the upper rail controls opacity and the lower rail controls RGB. Tap an empty spot to add a stop. Use two to eight stops per rail. Fixed mode creates hard transitions. Left and Right move a stop by 1%, or 10% with Shift. Random Color samples one position on a gradient.

## Connect the scene

- **Collision** tests enabled Ground and Obstacle meshes. Particle contact cannot push the Line or fire gameplay actions.
- **External Forces** uses up to eight linked fields per system. The hemisphere extends along local +Y from the equator. A cylinder is centered on its local Y axis.
- **Triggers** watches up to eight Trigger volumes. Enter, Exit, Inside and Outside support Ignore, Kill and Emit. Inside and Outside can repeat every simulation step. Emit activates the corresponding sub-emitter event.
- **Sub Emitters** reference templates for Birth, Death, Collision or Trigger events. Set the count on the link. The template’s regular emission and burst schedule do not run as part of the link. Child effects can nest three levels. Cycles are invalid.

## Playback and limits

Pausing and scrubbing freeze live particles. Stop clears particles and trails. A Crown restore rewinds emitter controls, clears active effects and starts a new movement history. Past bursts do not replay.

| Limit | What you see |
|---|---|
| 4,096 particles per emitter and 32,768 per world | Excess births are skipped. Check **Level Statistics → More** while previewing. |
| 64 bursts per emitter | Each row accepts up to 64 repeats. |
| 8 sub-emitter links per system and 64 private child systems per world | Each child can reserve up to 128 slots from the shared budget. |
| Prewarm | A looping emitter can simulate up to two local seconds before playback. Seeking skips prewarm. |

See [animation properties](properties.md#particle-systems) for controls you can key. Trigger actions can play, pause or stop a system, or emit a specific number of particles.
