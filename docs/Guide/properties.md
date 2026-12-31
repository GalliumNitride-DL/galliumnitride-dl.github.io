# Animation properties

These tables list the properties you can animate in DLFC Level Editor 0.5.

Which properties appear in the editor depends on what you have selected. For instance, a Mesh has a Position property you can animate. A Line has a Position field in the Inspector too, but its path during a run is determined by gameplay.

The **Control** column gives the name to look for under **Add Node** in the [Animation window](animation.md) or **+ Add Property** in the [Keyframes window](keyframes.md). Deselect objects and assets to see the properties of the scene itself.

- **Float and vector** nodes can use an absolute target or a delta. Vector channels animate all components together.
- **Boolean** nodes switch instantly. Boolean keys hold their value until the next key.
- **Color** keys and nodes use absolute values. Only Albedo and particle Start Color include alpha. HDR colors can go above 1.

> A field can still be available for animation when the corresponding feature is turned off. For instance, changing Shadow Strength only becomes visible when the Light casts shadows.

**Property path** is the identifier used by [MCP](../MCP/Tools.md). The `animation` tool’s `read` operation lists the properties, limits and interpolation modes for the selected target. If you're using the editor directly, you can ignore this column.

## Objects

The three Transform properties are in local space. A [Line](line.md) follows gameplay or recorded waypoints, so only Enabled can be animated on it. Of the three Transform properties, a Follow Camera supports only Rotation. This controls the camera's orbit.

> Disabling an object hides it. Its animation tracks can still receive broadcasts.

| Control | Property path | Type | What the animation changes |
|---|---|---|---|
| Position | `transform.localPosition` | Vector3 | Position relative to the parent, in level units. |
| Rotation | `transform.localEulerAngles` | Vector3 | Euler angles in degrees relative to the parent. On a Follow Camera this controls the orbit. |
| Scale | `transform.localScale` | Vector3 | Multipliers along the local axes. A delta adds to each component. |
| Enabled | `object.enabled` | Boolean | Whether this object is active. Its tracks can still run while it is hidden. |

## Cameras

Both [cameras](cameras.md) expose Field of View. Distance, pivot offset and smooth time apply to a Follow Camera, which accepts individual property nodes. Use a [Keyframe Camera](keyframes.md) for clips that animate a full transform.

| Control | Property path | Type | What the animation changes |
|---|---|---|---|
| Field of View | `camera.fov` | Float | Vertical viewing angle, 1° to 179°. |
| Follow Distance | `camera.distance` | Float | Distance from the followed point in world units. Shown as **Distance** in the Inspector. |
| Pivot Offset | `camera.pivotOffset` | Vector3 | World-space offset from the Line, in level units. |
| Smooth Time | `camera.smoothTime` | Float | Follow delay in seconds. Zero follows immediately. |

## Lights

Range applies to Point and Spot [lights](light.md). Spot Angle applies only to Spot lights.

| Control | Property path | Type | What the animation changes |
|---|---|---|---|
| Color | `light.color` | Color | RGB tint of the light. |
| Intensity | `light.intensity` | Float | Brightness, starting at 0. |
| Range | `light.range` | Float | Reach in world units, at least 0.01. |
| Spot Angle | `light.spotAngle` | Float | Full cone angle, 1° to 179°. |
| Shadows | `light.shadows` | Boolean | Whether the light casts shadows. |
| Shadow Strength | `light.shadowStrength` | Float | Shadow darkness, 0 to 1. Visible with Shadows on. |

## Water

Color controls RGB. Use Opacity for transparency. A wave keeps moving while you scrub its [animated controls](water.md).

| Control | Property path | Type | What the animation changes |
|---|---|---|---|
| Color | `water.color` | Color | Base RGB tint of the surface. |
| Opacity | `water.opacity` | Float | How opaque the water looks, 0 to 1. |
| Wave Height | `water.height` | Float | Vertical size of the waves, 0 to 5. |
| Wavelength | `water.length` | Float | Spacing between crests, 0.2 to 50. |
| Wave Speed | `water.speed` | Float | Travel speed, −8 to 8. A negative value reverses the motion. |
| Direction | `water.direction` | Float | Heading in degrees, −3,600° to 3,600°. Extra turns are preserved. |
| Steepness | `water.steepness` | Float | Sharpness of crests, 0 to 1. |
| Reflection | `water.reflection` | Boolean | Whether to draw the reflected scene. |
| Reflectivity | `water.reflectivity` | Float | Strength of the reflection, 0 to 1. |
| Refraction | `water.refraction` | Boolean | Whether to render the view through the water. |
| Distortion | `water.distortion` | Float | Shift of reflected or refracted images, 0 to 1. |

## Materials

Select the [material](materials.md) in Assets. The reference on the object stays fixed. All objects using the material share its animation. A Lit graph can replace individual material inputs. Check which outputs the graph drives if an animated input has no visible effect. See [Graph Properties](#graph-properties) for custom controls.

| Control | Property path | Type | What the animation changes |
|---|---|---|---|
| Color | `material.albedo` | Color | **Albedo** tint and alpha. Opacity depends on the rendering mode. |
| Emission | `material.emissionColor` | Color | HDR color of the light the surface appears to emit. |
| Metallic | `material.metallic` | Float | Metallic response, 0 to 1. |
| Smoothness | `material.smoothness` | Float | Sharpness of reflections, 0 to 1. |
| Normal Strength | `material.normalStrength` | Float | Normal map strength, 0 to 2. Zero flattens the detail. |
| Alpha Cutoff | `material.cutoff` | Float | Alpha threshold, 0 to 1. Applies to Standard in Cutout mode. |

## Environment

Clear the object and asset selection. Match the property to the active [fog](settings.md) and [ambient lighting](lighting.md) modes.

| Control | Property path | Type | What the animation changes |
|---|---|---|---|
| Environment / Gravity | `environment.gravity` | Float | Downward acceleration, 0 to 100 level units per second squared. |
| Fog / Color | `environment.fogColor` | Color | RGB color of distant scenery in fog. |
| Fog / Density | `environment.fogDensity` | Float | Exponential fog density, 0 to 1. |
| Fog / Start | `environment.fogStartDistance` | Float | Distance at which linear fog begins, 0 to 100,000. |
| Fog / End | `environment.fogEndDistance` | Float | Distance at which linear fog reaches full strength, 0 to 100,000. |
| Ambient / Color | `environment.ambientColor` | Color | HDR light from all directions in Color mode. |
| Ambient / Sky Color | `environment.ambientSkyColor` | Color | HDR light from above in Gradient mode. |
| Ambient / Equator Color | `environment.ambientEquatorColor` | Color | HDR light from the sides in Gradient mode. |
| Ambient / Ground Color | `environment.ambientGroundColor` | Color | HDR light from below in Gradient mode. |
| Ambient / Strength | `environment.ambientStrength` | Float | Ambient light multiplier, 0 to 8. |
| Ambient / Reflection Strength | `environment.reflectionStrength` | Float | Intensity of environment reflections, 0 to 1. |

## Post-processing

Each [effect](post-processing.md) has its own **Enabled** field. For Tone Mapping this is the only animated field. The effect number tells you its place in the stack. Its 32-digit hexadecimal ID replaces `<id>` in these paths. Reordering an effect keeps its ID. Two effects of the same type have different IDs.

| Control | Property path | Type | What the animation changes |
|---|---|---|---|
| Enabled | `environment.post.<id>.enabled` | Boolean | Whether this particular effect runs. |
| Bloom / Threshold | `environment.post.<id>.bloomThreshold` | Float | Brightness that starts the glow, 0 to 16. |
| Bloom / Intensity | `environment.post.<id>.bloomIntensity` | Float | Contribution of the glow, 0 to 8. |
| Bloom / Scatter | `environment.post.<id>.bloomScatter` | Float | Spread of the glow, 0 to 1. |
| Bloom / Tint | `environment.post.<id>.bloomTint` | Color | Color multiplier applied to the glow. |
| Color Adjustments / Exposure (EV) | `environment.post.<id>.exposure` | Float | Exposure, −8 to 8 stops. Each additional stop doubles brightness. |
| Color Adjustments / Contrast | `environment.post.<id>.contrast` | Float | Separation of lights and darks around middle gray, −100 to 100. |
| Color Adjustments / Saturation | `environment.post.<id>.saturation` | Float | Color intensity, −100 to 100. At −100 the image is grayscale. |
| Color Adjustments / Hue Shift | `environment.post.<id>.hue` | Float | Hue rotation, −180° to 180°. |
| Color Adjustments / Filter | `environment.post.<id>.filter` | Color | RGB multiplier for the whole image. |
| Vignette / Color | `environment.post.<id>.vignetteColor` | Color | Color toward the edges. |
| Vignette / Intensity | `environment.post.<id>.vignetteIntensity` | Float | Strength of the tint, 0 to 1. |
| Vignette / Softness | `environment.post.<id>.vignetteSoftness` | Float | Transition width, 0.01 to 1. |
| Vignette / Center X | `environment.post.<id>.centerX` | Float | Horizontal center, 0 to 1. The midpoint is 0.5. |
| Vignette / Center Y | `environment.post.<id>.centerY` | Float | Vertical center, 0 to 1. The midpoint is 0.5. |
| Lens / Chromatic Shift | `environment.post.<id>.aberration` | Float | Red and blue separation at the edges, 0 to 1. |
| Lens / Distortion | `environment.post.<id>.distortion` | Float | Bend around the center, −1 to 1. Zero leaves straight lines alone. |
| Lens / Scale | `environment.post.<id>.lensScale` | Float | Magnification about the center, 0.5 to 2. |
| Screen Fade / Color | `environment.post.<id>.fadeColor` | Color | RGB color to fade to. |
| Screen Fade / Opacity | `environment.post.<id>.fade` | Float | Amount of solid color, 0 to 1. |

## Graph Properties

Only **Exposed** graph properties can be animated on a material or Screen Filter. Texture references stay fixed. A property can be exposed even if it isn't connected to anything. If changing the value has no visible effect, check which input it feeds in the [Shader Graph](../ShaderGraph/Examples.md).

| Target | Path |
|---|---|
| Material using a Lit graph | `material.graph/<graphId>/<propertyId>` |
| Screen Filter in the scene | `environment.post.<id>.graph/<graphId>/<propertyId>` |

The graph and property IDs identify the [graph field](../ShaderGraph/Examples.md) even if its display name changes. When using MCP, copy the full path reported for that target. Within an ID, `~` is encoded as `~0` and `/` as `~1`.

- **Float**, **Vector2**, **Vector3** and **Vector4** accept values from −1,000,000 to 1,000,000 per component. A Float with **Limit Range** uses its narrower limits.
- **Color** stores RGB from 0 to 1. **HDR Color** stores RGB from 0 to 65,504.

## Particle systems

Tint, shape, speed and size apply at birth. Motion and force can affect particles that are already visible. See [particle modules](particles.md).

| Control | Property path | Type | What the animation changes |
|---|---|---|---|
| Emission Rate | `particles.emissionRate` | Float | **Emission → Rate**, 0 to 2,000 particles per second before Rate Multiplier. |
| Start Color | `particles.startColor` | Color | **Start Tint**, including alpha. Multiplies the Color distribution. |
| Size Multiplier | `particles.sizeMultiplier` | Float | Initial size scale, 0 to 100. |
| Speed Multiplier | `particles.speedMultiplier` | Float | Initial speed scale, 0 to 100. |
| Velocity | `particles.velocity` | Vector3 | Additional velocity along each axis in Motion. |
| Gravity | `particles.gravity` | Vector3 | World acceleration in units per second squared, independent of level gravity. |
| Drag | `particles.drag` | Float | **Motion → Drag**, 0 to 100. |
| Radius | `particles.radius` | Float | Emitter shape radius, 0 to 500. |
| Angle | `particles.angle` | Float | Cone angle, 0° to 90°. |
| Orbital | `particles.orbital` | Vector3 | **Orbital Velocity** around the three axes. |
| Radial | `particles.radial` | Float | **Radial Velocity**, −500 to 500. Positive values move particles outward. |
| Noise Strength | `particles.noiseStrength` | Float | **Noise → Strength**, 0 to 100. |
| Noise Frequency | `particles.noiseFrequency` | Float | **Noise → Frequency**, 0 to 50. |
| Field Strength | `particles.fieldStrength` | Float | **External Forces → Influence**, −10 to 10. Zero ignores linked fields. |
| Distance Multiplier | `particles.distanceMultiplier` | Float | Multiplier on Rate over Distance, 0 to 100. |
| Force Multiplier | `particles.forceMultiplier` | Float | Multiplier on Force over Lifetime, −100 to 100. |

## Particle force fields

Link the field in the emitter’s External Forces module for it to influence particles.

| Control | Property path | Type | What the animation changes |
|---|---|---|---|
| Direction | `particlefield.direction` | Vector3 | Force along the field's axes. |
| Pull | `particlefield.pull` | Float | **Gravity**, −100 to 100. A negative value repels particles. |
| Spin | `particlefield.spin` | Float | **Rotation Speed**, −100 to 100. |
| Vortex | `particlefield.vortex` | Float | **Rotation Attraction**, −100 to 100. |
| Drag | `particlefield.drag` | Float | Resistance to motion inside the field, 0 to 100. |
| Range | `particlefield.range` | Float | **End Range**, 0.01 to 1,000. |
