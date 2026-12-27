# Object reference

Choose an object from **Create**, then select it in the Hierarchy to edit it in the Inspector. This reference summarizes the available types and their main controls; linked guides show workflows in context.

Most objects share **Name**, **Enabled**, **Transform** (position, rotation and scale) and **Scripts** controls. The controls under the object-specific heading vary by type. See [Animation properties](properties.md) for properties that can be animated.

## Empty
Creates an Object with the shared controls and no object-specific renderer or gameplay controls.

## Mesh
A Mesh provides geometry for the level. A new Mesh uses a plain cube when no mesh is selected; its Inspector has **Mesh**, **Material** and **Collision** controls. The visible material does not change the collision. See [Models](models.md) and [Materials](materials.md).

## Sprite
Displays a sprite asset. A new Sprite has **None** selected, so choose an asset to display it. Adjust **Tint**, **Flip X/Y**, **Sorting Order** and **Facing** (Fixed, Billboard or Yaw Billboard).

## Text
Displays text in the level. Set content, font, size, style and color; alignment, wrapping, overflow, width and height control the layout. **Sorting Order** and **Facing** control presentation. A new Text object displays “Text”.

## Light
Illuminates the scene. Choose **Directional**, **Point** or **Spot**, then adjust color, intensity and shadows. Point and Spot lights have a range; Spot also exposes a spot angle.

## Water
Creates a wave surface. Controls include color and opacity, wave height, wavelength, speed, direction and steepness, reflection and refraction, surface dimensions and subdivisions. See [Water](water.md).

## Particle System
Emits particles for visual effects. **Main** controls playback, duration, simulation space and particle limit. Configure start properties, emission and bursts, shape, motion, color over lifetime and rendering through its modules. See [Particle systems](particles.md).

## Particle Force Field
Defines a field that can influence linked particle systems. Adjust its shape, range, direction, gravity, rotation, drag and falloff. Link it under the emitter's **External Forces** module; only linked fields affect it. See [Particle systems](particles.md).

## Line
The Line is the moving player object. Its Inspector includes speed, next direction, controllability, material and waypoints; it can record waypoints on a run. Start with [Your first level](start.md) to place and test one.

## Trigger
Defines a volume that runs configured actions on activation. Set shape and size, activation and repeatability, then add actions in the Inspector. A new Trigger has no actions. The action menu includes Line Turn, Set Line Next Way, Line Jump, Set Line Speed, Set Line Controllable, Teleport, Play/Pause/Stop/Emit Particles, Camera Follow, Broadcast, Level Complete and Level Fail. In Level Complete, leaving Line at None uses the triggering Line.

## Crown
A Crown is a checkpoint with its own activation volume; it does not need an extra Trigger. Choose a Line, material, spin speed and volume, and configure the respawn time and Line data. A Crown Icon can be assigned as the visible destination for its aura. See [Crowns and Diamonds](checkpoints.md).

## Crown Icon
A visible destination for a Crown's aura. Create it, position it and assign it in the Crown's **Crown Icon** field. Its own Inspector shows the shared object controls. See [Crowns and Diamonds](checkpoints.md).

## Diamond
A collectible with its own activation volume; it does not need an extra Trigger. Choose the Line, material, spin speed and volume. See [Crowns and Diamonds](checkpoints.md) for pickup and respawn behavior.

## Follow Camera
A camera that stays with a Line. Select **Follow Line** or leave it at None to use the first Line. Adjust field of view, clipping, clear mode, distance, pivot offset and smooth time. See [Your first level](start.md) and [Keyframes and cameras](keyframes.md).

## Keyframe Camera
A camera for a shot positioned independently of the Line. It has depth, field of view, clipping and clear-mode controls; animate eligible properties using keyframes. See [Keyframes and cameras](keyframes.md).
