# Particle Systems

Suppose we want to put a fountain next to the road. We can use a **Particle System** to create the droplets of water. Each droplet is a *particle*. The object that produces them is the *emitter*. We only need to place the emitter in the scene. The system takes care of creating the individual particles, moving them and removing them when their lifetimes are up.

To see a Particle System in action, turn on **Preview** and play the Timeline. You can create one with **Create → Particle System**, or select one of the emitters in [Particle Lab](Samples/Particle.md).

![Particle Lab gallery](/samples/Particle%20Lab.png)

*In Particle Lab, select Orbit / Donut to see two size curves, Cascade / Fountain to see particles bounce, or Vortex / Hemisphere to see a force field.*

## Particle System Inspector

Each section of the Inspector controls one aspect of the effect. We call these sections **modules**. Here are a few that you’ll see frequently.

| Module | What it determines |
|---|---|
| [Main](#main) | When the emitter starts, how long it runs and whether it repeats. |
| [Start Properties](#start-properties) | The initial size, speed, rotation, color and lifetime of a particle. |
| [Emission](#emission) | When to create particles and how many to create. |
| [Shape](#shape) | Where they appear and which way they travel initially. |
| [Motion](#motion) | How they move after emission. |
| [Renderer](#renderer) | Whether each particle appears as an image or a mesh, and how the camera draws it. |

Click the arrow beside a module to expand or collapse it. **+ Add Module** opens an existing module or adds a new one.

> Collapsing a module only hides its fields. To stop using an optional module, click its trash can. If you add it again, you’ll get its previous settings back.

## Edit a distribution

You don’t have to give every particle the same speed, size or color. You can let the system choose a value at random, or supply a curve or gradient to vary it over time. We call the way a field supplies its values a **distribution**.

Click the arrow on the right of a field to choose its distribution. Numbers and colors have slightly different choices.

| Number | Color | How the value is chosen |
|---|---|---|
| Constant | Color | Use the value you entered. |
| Random Between Two Constants | Random Between Two Colors | Pick a value between the two you specified. |
| Curve | Gradient | Read the value at the current position on the curve or gradient. |
| Random Between Two Curves | Random Between Two Gradients | Pick a blend of the two curves or gradients. |
| — | Random Color | Pick a random position on a single gradient. |

### Curves

Before editing a [curve](curves.md), check what the horizontal axis represents. This depends on which module you are editing.

- In **Start Properties**, a falling **Size** curve gives each successive particle a smaller initial size during the emitter’s cycle.
- In **Size over Lifetime**, the same shape makes each individual particle shrink as it ages.

This distinction also applies to gradients.

| Horizontal axis | Left to right |
|---|---|
| Emitter Cycle | Start to end of one emission cycle. |
| Particle Age | Birth to death of an individual particle. |
| Speed | Lower to upper end of **Speed Range**. Speeds outside the range use the nearest end. |
| Noise | Lowest to highest input to **Remap Curve**. |
| Distance | **Start Range** to **End Range** of a force field. |
| Trail Length | One end of the trail to the other. |

For **Random Between Two Curves**, click **A** or **B** to edit the corresponding curve. Both use the same scale. The shaded area between the two curves shows the range of possible values.

<!-- Screenshot
ID: particles-paired-curves
Subject: A particle field with two curves
Show: A Size field set to Random Between Two Curves. Keep the field and the open editor in view with A selected, both curves visible and their range shaded.
-->

### Gradients

A gradient specifies how a color changes. Each point on either edge of the gradient is called a *stop*. The top row controls opacity and the bottom row controls color. You can adjust them independently.

![Gradient with opacity stops above and three color stops below](/media/advanced/gradient.svg)

*The lower row changes the color from white to orange to red. The upper row keeps the particle opaque until it turns orange, then fades it out.*

Click an empty spot on either row to add a stop. You can have two to eight stops on each row. Select a stop and drag it or enter its **Position %** directly. The Left and Right arrow keys move it by 1%, or 10% if you hold Shift. Use Delete or the trash can to remove it.

- **Alpha %** controls opacity at a stop on the upper row. At 0% the particle is invisible.
- **Color** sets the red, green and blue components at a stop on the lower row.
- **Blend** changes the value gradually between neighboring stops. **Fixed** changes it in steps.

Ctrl+Z and Ctrl+Y work in the open picker. If you open the color picker from a gradient, close the color picker to undo edits to the gradient. Closing the gradient records your changes as one edit.

## Main

**Duration** is the length of one cycle of the emitter. **Lifetime**, under Start Properties, is how long an individual particle lives after it appears. The last particles can still be visible after the emitter stops.

If you move the emitter, do the particles move with it? This depends on **Space**. For instance, if you move the fountain, you may want the droplets that are already in the air to continue falling where they are. In this case, choose **World**.

| Field | Function |
|---|---|
| Play on Start | Starts the system automatically. Turn this off if a [Trigger](#trigger-a-burst-during-play) should start the effect. |
| Loop | Repeats the emission cycle when it reaches **Duration**. |
| Prewarm | Available with **Loop**. Simulates up to one cycle, limited to two seconds of simulation time, so you can have particles on screen right from the start. |
| Duration | Length of one cycle in seconds, from 0.01 to 3,600. |
| Start Delay | Seconds to wait before the first cycle. The delay doesn't repeat with each loop. |
| Simulation Speed | Multiplies the rate at which time passes for this system, including the delay. 1 is normal speed, 0 freezes the system and 4 is the maximum. |
| Space | **Local** makes existing particles follow the emitter. **World** leaves them moving independently when you move the emitter. **Custom** lets them follow another object. |
| Reference | In **Custom** space, the object the particles follow. If it's missing, the system uses Local space. |
| Scaling | **Hierarchy** includes the scales of the emitter and its parents. **Local** uses only the emitter's own scale. **Shape** scales the region particles come from without scaling the particles themselves. |
| Seed | A positive integer that determines the sequence of random choices. Change it to vary an otherwise identical effect. |
| Max Particles | How many particles this system can have alive at once, from 1 to 4,096. |

## Start Properties

The system reads these fields when it creates a particle. Changing the initial size, for instance, affects the next particles it creates. To change the size of particles already on screen, use [Size over Lifetime](#color-size-and-rotation).

| Field | Function |
|---|---|
| Lifetime | How long each particle lives, from 0.01 to 120 seconds. |
| Speed | Initial speed in level units per second, from −500 to 500. A negative value sends the particle in the opposite direction. |
| 3D Size | Lets you set the initial size along each axis separately. |
| Size, Size Y, Size Z | **Size** applies to all axes. With **3D Size** on, it applies to X and you can set Y and Z separately. |
| 3D Rotation | Shows **Rotation X** and **Rotation Y** in addition to **Rotation Z**. |
| Rotation X, Rotation Y, Rotation Z | Initial angles in degrees. |
| Flip Rotation | Probability of reversing the direction of rotation. At 0.5, about half the particles rotate the other way. |
| Start Tint, Color | The system multiplies **Color** by **Start Tint**. Leave the tint white to keep the colors you chose in the distribution. The material can tint them further. |
| Size Multiplier, Speed Multiplier | Scale the initial size and speed without changing the curves you drew. |

## Emission

A Particle System can create particles at regular intervals, distribute them along the path it travels or create a group of particles all at once. You can use all three methods at the same time.

For instance, suppose both multipliers are 1. A **Rate** of 10 gives you ten particles per second, even when the emitter is stationary. A **Rate over Distance** of 10 gives you ten particles per unit traveled. With both settings in effect, moving the emitter two units in one second gives you 30 particles.

| Field | Function |
|---|---|
| Rate | Number of particles to emit per second, from 0 to 2,000. |
| Rate Multiplier | Multiplies **Rate** over the emitter cycle. For a random distribution, the system makes its random choice once per cycle. |
| Distance Multiplier | Multiplies **Rate over Distance**. |
| Rate over Distance | Particles per unit the emitter travels in world space. The particles are spread along its path. A stationary emitter produces none this way. |
| Bursts | Groups of particles emitted at specific times. Click **+ Add Burst** to add a group. |

### Bursts

Each entry under **Bursts** describes one group of particles. **Cycles** repeats the burst within the emitter’s cycle. **Loop** in Main repeats the entire cycle, including all its bursts.

| Field | Function |
|---|---|
| Time | Seconds from the start of the cycle. For a looping system, place the burst before the end of the cycle. |
| Count | Number of particles in a burst, or the upper limit if you set **Min Count**. |
| Min Count (0 fixed) | Leave this at 0 to emit exactly **Count** particles. Otherwise the system picks a number from **Min Count** through **Count**, inclusive. |
| Cycles | How many times to fire this burst in each emission cycle, including the first time. |
| Interval (s) | Seconds between firings, with a minimum of 0.01 seconds. |
| Probability | Chance of firing each time the burst is due. 1 always fires and 0 never fires. |

### A single burst {#make-a-burst-of-sparks}

To emit a single burst of 12 to 24 sparks at the start, set **Time** to 0, **Count** to 24, **Min Count** to 12 and **Cycles** to 1. Set **Probability** to 1 to make sure it fires.

> If you only want to see the burst, remember to turn off **Loop** and set both **Rate** and **Rate over Distance** to 0.

## Shape

**Shape** determines where a particle appears and which way it travels initially. For instance, **Donut** places the particles around a ring. To change the shape of the particles themselves, see [Renderer](#renderer).

<!-- Screenshot
ID: particles-donut-shape
Subject: The Donut emitter in Particle Lab
Show: Select the emitter and show its wireframe in the Viewport with Shape expanded. Mark the radius of the ring and the radius of the tube separately.
-->

| Shape | Emission region |
|---|---|
| Point | All particles start at the emitter's origin. This hides the remaining shape settings. |
| Sphere, Hemisphere | A sphere or half a sphere. **Radius** sets the outer radius. |
| Circle | A flat disk of the given **Radius**. |
| Donut | A tube bent into a ring. **Radius** measures from the center of the ring to the center of the tube. **Tube Radius** sets the radius of the tube's cross section. |
| Cone | **Radius** sets the base radius. **Angle** controls how far the particles spread, from 0° to 90°. Turn on **Emit From Volume** to emit throughout the cone instead of just at its base. **Length** then sets the cone's length. |
| Box | **Box Size** sets the dimensions. **Emit From** selects the entire volume, the shell or the edges. |
| Rectangle | A flat rectangle with the given **Box Size**. |
| Edge | A straight segment extending **Radius** units to either side of its center. |
| Mesh | Emits from the vertices, edges or triangles of **Source Mesh**. An empty reference uses a cube. |

### Shape settings

The fields you see depend on the shape. For more on how the common shapes emit particles, see [Unity's Shape module](https://docs.unity3d.com/6000.0/Documentation/Manual/PartSysShapeModule.html).

| Field | Function |
|---|---|
| Thickness | For round shapes, 0 emits from the outer surface or rim and 1 uses the entire region. |
| Arc | Portion of a round shape to use, in degrees. 360° uses the full circle. |
| Traversal | For round shapes, Edge and Mesh. **Random** picks positions independently. **Loop** moves around the region repeatedly. **Ping Pong** reverses at each end. **Burst Spread** distributes the particles in a burst across the region. |
| Spread | For nonrandom traversal, sets the spacing between possible positions as a fraction of the region. 0 gives continuous positions and 0.1 spaces them 10% apart. |
| Traversal Speed | For **Loop** and **Ping Pong**, controls how fast the emission point travels. A negative value reverses the direction. |
| Region | Chooses vertices, edges or triangle surfaces on **Source Mesh**. |
| Use Mesh Colors | Tints particles with the mesh's vertex colors. |
| Normal Offset | Moves the starting point along the mesh normal. |
| Submesh (-1 all) | Restricts emission to a single submesh, starting at 0. Use −1 for the whole mesh. |
| Texture Mask | Available for shapes other than Point and Edge. Samples a readable texture to control which particles appear and how they're colored. |
| Alpha Cutoff | With a mask assigned, discards particles where the mask's alpha falls below this value. |
| Use Mask Color | Applies the mask's color and opacity to the particles. |
| Position, Rotation, Scale | Offset, rotate and scale the emission region relative to the emitter. The object's Transform stays the same. |
| Align to Direction | Turns particles to face their initial direction of travel. |
| Random Direction | Blends the shape's emission direction toward a random direction. |
| Spherize Direction | Blends the emission direction toward a direction pointing away from the center. |
| Random Position | Adds a random offset to each starting position. |

## Motion

**Velocity** specifies the speed and direction of a particle. **Gravity** changes that velocity each second. Going back to our fountain, with an upward initial velocity and downward gravity, each droplet rises, slows down and falls.

| Field | Function |
|---|---|
| Gravity | Acceleration along the world axes, in level units per second squared. This is independent of the gravity in Level Settings. |
| Velocity | Adds a constant velocity along each axis. |
| Orbital Velocity | Makes particles travel around the X, Y and Z axes. A negative value reverses the direction. |
| Radial Velocity | Positive values move particles away from the center and negative values draw them in. |
| Drag | Slows moving particles down. |

### Velocity over Lifetime

This module adds to the velocities in **Motion**. Its curves follow the age of each particle.

| Field | Function |
|---|---|
| Space | **World** uses the world axes and **Local** uses the emitter's axes. **Simulation** uses World for a system in World space and Local otherwise. |
| Linear X, Linear Y, Linear Z | Additional velocity along each axis, in level units per second. |
| Orbital X, Orbital Y, Orbital Z | Additional motion around each axis. |
| Orbit Center | Offsets the point the particles orbit. |
| Radial | Additional speed away from or toward the center. |
| Speed Modifier | Multiplies the particle's speed. A value of 1 leaves it unchanged. |

### Limit Velocity over Lifetime

**Speed Limit** determines how fast the particle is allowed to travel. **Dampen** determines how quickly it slows down if it exceeds that speed.

| Field | Function |
|---|---|
| Separate Axes | Limits the three components of velocity independently. This also shows **Space**, with the same choices as in **Velocity over Lifetime**. |
| Speed Limit, Limit Y, Limit Z | **Speed Limit** sets the maximum speed in units per second. With **Separate Axes** on, it sets the X limit and the other two fields set the Y and Z limits. |
| Dampen | Fraction of the excess speed to remove. At 1 the particle slows to the limit immediately. |
| Drag | Additional drag over the particle's lifetime. This adds to **Drag** in Motion. |
| Multiply by Size, Multiply by Speed | Increase drag in proportion to particle size, speed or both. |

### Inherit Velocity

Use this module with **Main → Space** set to **World**. A moving emitter can pass some of its velocity to the particles.

| Field | Function |
|---|---|
| Current Velocity | Off uses the emitter's velocity when each particle appears. On continues to use the emitter's current velocity as it moves. |
| Multiplier | Fraction of the velocity to inherit, from −5 to 5. At 1 the particle inherits the full velocity. Negative values reverse it. |

### Lifetime by Emitter Speed

**Speed Range** sets the lower and upper speeds of the emitter in units per second. **Lifetime** multiplies the particle's initial lifetime according to the emitter's speed when the particle appears. If the emitter stops moving later, the particle still has the lifetime it received at birth.

### Force over Lifetime

This module adds an acceleration that can vary with the age of the particle. The particle’s velocity keeps changing as long as a force is applied.

| Field | Function |
|---|---|
| Local Space | Uses the emitter's axes for the force. Leave this off to use the world axes. Gravity stays in world space either way. |
| Force Multiplier | Scales all three components. A negative multiplier reverses the force. |
| Force X, Force Y, Force Z | Acceleration along each axis over the particle's lifetime. |
| Randomize Each Step | For random distributions, picks a new force at each simulation step. Otherwise each particle keeps its random choice. |

## Color, size and rotation

The **over Lifetime** modules follow the particle from birth to death. The **by Speed** modules use the speed of the *particle*. Each has its own **Speed Range** in units per second. You can use both versions at the same time.

| Modules | Fields |
|---|---|
| Color over Lifetime, Color by Speed | **Color** multiplies the current color, including its alpha. To fade a particle without changing its hue, use a white gradient and edit only the alpha stops. |
| Size over Lifetime, Size by Speed | **Size** multiplies the initial size. Turn on **Separate Axes** to use **Size** for X and set **Size Y** and **Size Z** independently. |
| Rotation over Lifetime, Rotation by Speed | **Spin Z** sets the rotation speed in degrees per second. **Separate Axes** also shows **Spin X** and **Spin Y**. A negative value reverses the spin. |

## Noise

Noise makes nearby particles move in similar, irregular patterns. As they move apart, they can drift in different directions. See [Unity's Noise module](https://docs.unity3d.com/6000.0/Documentation/Manual/PartSysNoiseModule.html) for more on how these settings interact.

| Field | Function |
|---|---|
| Quality | **Low**, **Medium** and **High** control how much detail the simulation computes. Higher quality costs more. |
| Separate Axes | Allows a different strength curve on each axis. |
| Strength, Strength Curve, Strength Y, Strength Z | **Strength** scales the effect. **Strength Curve** varies it over the particle's lifetime. With **Separate Axes** on, this curve applies to X and you can set Y and Z separately. |
| Frequency | How quickly the pattern varies across space. Higher values give finer variations. |
| Scroll Speed | Moves the noise pattern over time. Use a negative value to move it the other way. |
| Damping | Adjusts strength as you change the frequency to keep the movement in proportion to the pattern. |
| Octaves | Number of noise layers, from 1 to 4. Each additional layer adds detail and takes more time to compute. |
| Octave Scale, Octave Multiplier | With more than one octave, **Octave Scale** multiplies the frequency of each successive layer and **Octave Multiplier** multiplies its strength. |
| Remap, Remap Curve | Turn on **Remap** to change how each input noise value maps to an output value. |
| Position, Rotation, Size | How much the noise affects each of these properties over the particle's lifetime. |

## Connect the scene

Particles can react to other objects. A particle can bounce off the road or create another effect when it enters a Trigger. The Trigger's gameplay actions still depend on the Line.

### External Forces

Creating a [Particle Force Field](#particle-force-field) in the scene is only half the work. Each Particle System you want it to affect must also have a reference to it here.

| Field | Function |
|---|---|
| Influence | Multiplies the forces from the linked fields, from −10 to 10. 0 ignores the fields. |
| Force Fields | Click **+ Add Reference** and set **Reference** to a [Particle Force Field](#particle-force-field). You can link up to eight different fields. A field has no effect on a system that doesn't reference it. |

### Collision

The **Collision** module uses the [Collision setting on a Mesh](mesh.md) to determine which surfaces the particles can hit. You can make a particle bounce off an Obstacle just as you would a piece of Ground.

> Collisions affect the particle alone. Particles pass through the Line and its tail, collectibles, Triggers and Water.

| Field | Function |
|---|---|
| Surfaces | **Ground** or **Obstacle** tests meshes with the corresponding collision setting. **All** tests both. |
| Quality | **High** checks collisions directly. **Medium** and **Low** can reuse collision results for nearby particles. |
| Max Shapes | Maximum number of collision shapes to consider, from 1 to 2,048. Surfaces beyond this limit can be missed. |
| Voxel Size | In **Medium** and **Low**, sets the size of the region that shares a cached result. Smaller regions give finer collision detail. |
| Bounce | How much of the particle's motion into a surface comes back out. At 0 there's no rebound. |
| Dampen | Fraction of speed lost on impact. |
| Lifetime Loss | Fraction of the particle's initial lifetime to subtract on impact. At 1 the particle disappears. |
| Radius Scale | Scales the radius used for contact without resizing the visible particle. |
| Min Kill Speed, Max Kill Speed | Removes the particle if its speed after impact falls below the minimum or exceeds the maximum. |

### Triggers

The Particle System uses the volume of a [Trigger](triggers.md) to decide what to do with a particle. A particle entering that volume won’t execute the Trigger’s gameplay actions.

**Volumes** takes up to eight Trigger objects. Click **+ Add Reference** and choose each **Reference**. **Radius Scale** adjusts the particle radius used for testing whether it touches a volume.

| Field | When the system checks the reaction |
|---|---|
| Inside | Each simulation step while inside a volume. |
| Outside | Each simulation step while outside the volumes. |
| Enter | Once when a particle crosses into a volume. |
| Exit | Once when it leaves. |

**Ignore** does nothing. **Kill** removes the particle. **Emit** sends a **Trigger** event to [Sub Emitters](#sub-emitters). If you want one flash as a particle crosses the boundary, choose **Enter**. Choosing **Inside** can produce a flash on every step.

### Sub Emitters

A particle can produce more particles. For instance, a droplet hitting the ground can create a little splash. Set **Event** to **Collision** and choose a second Particle System to define the splash.

Under **Emitters**, click **+ Add Reference**. Each entry uses another Particle System as a template for a burst.

> The second system is still an object in the scene. Turn off its **Play on Start** if you only want to see the splash when a droplet hits the ground.

| Field | Function |
|---|---|
| Reference | Particle System whose settings the new particles use. A chain can go three levels deep and can't lead back to itself. |
| Event | **Birth** and **Death** respond to the parent particle appearing and disappearing. **Collision** requires a hit in the Collision module. **Trigger** requires an **Emit** reaction in the Triggers module. |
| Count | Number of particles to create per event. The linked system's normal rates and scheduled bursts don't run for this event. |
| Probability | Chance of emitting the burst when the event occurs, from 0 to 1. |
| Inherit Color, Inherit Size, Inherit Rotation, Inherit Lifetime | Carry the corresponding properties of the parent particle into the child effect. |

## Texture Sheet Animation

A texture sheet contains several pictures arranged in a grid. Assign the texture to the [material](materials.md) used by the Renderer. Each cell of the grid is one frame.

| Field | Function |
|---|---|
| Columns, Rows | Number of frames across and down the texture, from 1 to 128 in each direction. |
| Time Mode | **Lifetime** follows the particle's age. **Speed** selects a frame according to the particle's speed. **FPS** advances at a fixed rate. |
| FPS | Frames per second in **FPS** mode, from 0.1 to 120. |
| Speed Range | In **Speed** mode, the lower and upper speeds corresponding to the start and end of the sequence. |
| Single Row | Restricts each particle to one row. Otherwise the animation uses the entire sheet. |
| Row Mode, Row | With **Single Row** on, **Custom** lets you pick a **Row** starting at 0. **Random** picks a row for each particle. **Mesh Index** uses the index of the particle's mesh. |
| Start Frame | Starting position in the sequence, expressed as a fraction from 0 to 1. |
| Frame | In **Lifetime** mode, how far through the sequence to go at each point in the particle's life. A curve from 0 to 1 plays the sequence forward. |
| Cycles | How many times to repeat the sequence over the particle's lifetime, from 1 to 128. |
| Frame Blending | Blends adjacent frames for smoother transitions. |

## Trails

The **Trails** module has two modes. With **Ribbon** off, each particle leaves a trail along the path it travels. With **Ribbon** on, the system connects different particles in order of age. [Unity's Trails module](https://docs.unity3d.com/6000.0/Documentation/Manual/PartSysTrailsModule.html) describes both modes.

| Field | Function |
|---|---|
| Ribbon Count | With **Ribbon** on, splits the particles into 1 to 64 ribbons. At 2, one ribbon connects every other particle and the second connects the rest. |
| Ratio | With **Ribbon** off, the fraction of particles that leave a trail. |
| Lifetime Fraction | How long each point on a trail lasts as a fraction of the particle's lifetime. |
| Min Distance | How far the particle must travel before adding another point. Lower values give smoother trails with more points. |
| World Space | Leaves the points in world space when the emitter moves. |
| Die With Particle | Removes the entire trail when its particle dies. Otherwise the remaining points disappear as they reach their own lifetime. |

**Ratio**, **Lifetime Fraction**, **Min Distance**, **World Space** and **Die With Particle** apply only to individual trails. See [Playback and limits](#playback-and-limits) for the caps on trail length and count.

| Field | Function |
|---|---|
| Texture Mode | **Stretch** fits the texture along the whole trail. **Tile** repeats it according to distance. **Distribute Per Segment** assigns each segment an equal part of the texture. **Repeat Per Segment** repeats the whole texture on each segment. **Static** keeps the texture fixed to the trail points. |
| Size Affects Width | Multiplies the width by the particle's size. |
| Size Affects Lifetime | For individual trails, scales the lifetime of the trail points by the particle's size. |
| Inherit Color | Tints the trail with the particle's own color. |
| Width | Width along the length of the trail. Use a curve to taper one end. |
| Color over Trail | Color and opacity from one end of the trail to the other. |
| Color over Lifetime | Color and opacity of the entire trail as the particle ages. |
| Material | The material used to draw the trail. Leave this empty to use the Renderer material. |

## Renderer

A *billboard* is a flat image in the scene. How it faces the camera depends on **Render Mode** and **Alignment**. A mesh particle has a 3D shape of its own.

### Shape and alignment

| Field | Function |
|---|---|
| Render Mode | **Billboard** draws a flat image. **Stretched** elongates it in the direction of travel. **Horizontal** lies flat and **Vertical** stays upright. **Mesh** draws a 3D mesh for each particle. |
| Mesh | In **Mesh** mode, the first mesh in the selection. An empty reference uses a cube. |
| Additional Meshes, First Weight | Click **+ Add Reference** and choose a mesh in **Reference**. **Weight** determines how often it's picked relative to the others. **First Weight** applies to the first mesh. |
| Alignment | **View** aligns to the camera plane. **Facing** points each particle toward the camera's position. **Local** and **World** use the emitter's axes and the world axes respectively. **Velocity** aligns particles with their motion. |

### Sorting and appearance

**Sort Mode** determines the order of particles within this system. **Sorting Fudge** and **Order in Layer** affect how the system is drawn with other objects.

| Field | Function |
|---|---|
| Sort Mode | Draw order within the system. **None** skips sorting. **Distance** uses distance to the camera and **Depth** uses distance along its viewing direction. **Oldest In Front** and **Youngest In Front** use particle age. |
| Sorting Fudge | Adjusts the whole system's draw order relative to other transparent objects. Lower values bring the system toward the front. |
| Order in Layer | Sorting priority within the same layer. Higher values draw in front of lower ones. |
| Size Limits | Minimum and maximum size on screen as a fraction of the viewport. Hidden in Mesh mode. |
| Allow Roll | Allows billboards to roll with the camera. Hidden in Mesh mode. |
| Flip | Probability of flipping each particle along each axis, from 0 to 1. |
| Pivot | Offset of the pivot relative to the particle's size. |

### Stretched billboards

Use **Stretched** to give a particle the appearance of a streak. The length of the streak can depend on both the speed of the particle and the movement of the camera.

| Field | Function |
|---|---|
| Stretch | In **Stretched** mode, the length multiplier before accounting for motion. |
| Velocity Scale, Camera Scale | In **Stretched** mode, how much the particle's speed and the camera's motion contribute to the stretch. |
| Freeform | In **Stretched** mode, keeps the particle from narrowing as you look along its direction of travel. |
| Rotate With Stretch | With **Freeform** on, lets you choose whether particles rotate to match the stretch direction. Otherwise they rotate automatically. |

### Material and blending

| Field | Function |
|---|---|
| Blend | **Alpha** uses opacity to mix the particle with what's behind it. **Additive** adds light, so overlapping particles look brighter. |
| Material | Supplies the tint, texture, tiling, offset and emission color. If empty, the particle starts out white before you apply its colors. |
| Depth Fade | Softens the edge where a particle intersects a surface in the camera's depth buffer. 0 turns fading off. |

> Particles use their own unlit shader. Assigning a material doesn't run its Shader Graph on each particle. Particles neither cast nor receive shadows. See [Unity's Renderer module](https://docs.unity3d.com/6000.0/Documentation/Manual/PartSysRendererModule.html) for more on the billboard modes.

## Particle Force Field

Choose **Create → Particle Force Field**. A force field is a separate object. It affects particles as they travel through a region of the level. You can link the same field to several systems and adjust **Influence** independently in each system's [External Forces](#external-forces) module.

<!-- Screenshot
ID: particles-force-field
Subject: A Particle Force Field and its emitter
Show: The Hemisphere field from Particle Lab selected in the Viewport, together with its Inspector. Show the same field assigned in External Forces on the Particle System.
-->

| Field | Function |
|---|---|
| Shape | **Sphere**, **Hemisphere**, **Cylinder** or **Box**. The hemisphere extends from its equator along local positive Y. The cylinder is centered on the object and runs along local Y. |
| Start Range, End Range | Inner and outer boundaries of the region where the field acts. Set **Start Range** to 0 for the effect to reach the center. |
| Length | Length of a **Cylinder** along its axis. |
| Direction | Force along each of the field's axes. |
| Gravity | Pulls particles toward the focus. A negative value pushes them away. |
| Gravity Focus | Where the pull is directed. 0 puts the focus at the center and 1 moves it to the outer edge. |
| Rotation Speed | How fast particles rotate around the field. A negative value reverses the rotation. |
| Rotation Attraction | How strongly particles are drawn into the rotating flow. |
| Drag | Slows particles moving through the field. |
| Falloff | Multiplies the field's effects according to distance, from **Start Range** to **End Range**. A constant 1 keeps the same strength throughout. A curve from 1 to 0 fades the effect toward the edge. |

See [Unity's Particle System Force Field](https://docs.unity3d.com/6000.0/Documentation/Manual/class-ParticleSystemForceField.html) for more on the field controls. The [Particle Force Field property list](properties.md#particle-force-fields) shows which settings you can animate.

## Trigger a burst during play

In a [Trigger action](triggers.md#action-reference), choose the target **Particle System**. These actions run when the Line activates the Trigger in Playtest. Moving the playhead across the same point in Preview won't fire them.

| Action | Effect |
|---|---|
| Play Particles | Starts the system's emission schedule or resumes a paused system. |
| Pause Particles | Freezes the system, including particles already on screen. |
| Stop Particles | Stops emission. Turn on **Clear** to remove the remaining particles immediately. |
| Emit Particles | Creates **Count** particles right away. This also works if you removed the Emission module. |

## Playback and limits

Why do some of the particles look different when you go back to a particular time in the level? The emitter has a playback time of its own. The particles you see also depend on what has happened to them since they were created.

| Operation | What happens |
|---|---|
| Pause or drag the playhead | The particles freeze on screen. |
| Stop | The particles and their trails disappear. |
| Start Playtest from Preview | The system starts with a fresh set of particles. |
| Respawn at a Crown | The emitter settings and its position in the cycle are restored. The previous particles are cleared, earlier bursts don’t replay and the system starts measuring distance again. |
| Teleport the Line | Distance measurement starts over. The jump doesn't leave particles all the way from the departure point to the arrival point. |

Changing **Duration**, **Seed**, **Max Particles**, **Space**, **Scaling**, **Play on Start**, **Start Delay** or **Prewarm** restarts the emitter. Changing the sub-emitter links rebuilds the child effects. See [Particle System animation properties](properties.md#particle-systems) for the fields you can animate.

### Simulation limits

If some particles seem to be missing, check **Level Statistics → More** during Preview.

| Limit | What happens at the limit |
|---|---|
| 4,096 particles per emitter and 32,768 in the level | The systems take turns getting priority. A particle that couldn't be created is skipped. |
| 64 burst entries per emitter | Each entry can fire up to 64 times per cycle. |
| 8 references per list and 64 child systems per level | Each child reserves up to 128 particles from the shared limit. A burst larger than the available capacity is cut short. |
| Individual trails | **Ratio** is capped at 256 divided by **Max Particles**. **Lifetime Fraction** is capped at two seconds divided by the estimated longest initial lifetime, before size and speed modifiers. |
| Simulation time | Each step covers at most 1/30 of a level second. After a long stall, the system simulates only the most recent 0.25 seconds. It skips bursts in the missed interval. |
| Prewarm | Looping systems share up to 600 warmup steps per frame. Starting after a seek skips prewarm. |
