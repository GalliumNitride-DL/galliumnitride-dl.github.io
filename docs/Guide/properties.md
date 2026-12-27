# Animation properties

Select an object or material, open **Animation**, and add a property node. To key several properties on one clock, add a **Keyframe** node and choose **+ Add Property**. Deselect objects and assets to animate the scene.

- **Float and vector** nodes can use an absolute target or a delta. Vector channels animate all components together.
- **Boolean** nodes switch instantly. Boolean keys hold their value until the next key.
- **Color** keys and nodes use absolute values. Exposed color properties on a graph have three channels.

The tables list the built-in paths in 0.5. For an exact target, read its available properties with the [MCP animation tool](../MCP/README.md). A field can be unavailable for a particular target. Asset references stay fixed while the referenced material can animate.

## Objects

All three transform channels are unavailable on a Line. Its motion follows gameplay or recorded waypoints. A Follow Camera allows Rotation only, which controls the orbit around the target. Disabling an object hides it while tracks can still receive broadcasts.

| Control | Property path | Type |
|---|---|---|
| Position | `transform.localPosition` | Vector3 |
| Rotation | `transform.localEulerAngles` | Vector3 |
| Scale | `transform.localScale` | Vector3 |
| Enabled | `object.enabled` | Boolean |

## Cameras

Both cameras expose Field of View. Distance, pivot offset and smooth time apply to a Follow Camera, which accepts individual property nodes. Use a [Keyframe Camera](keyframes.md) for clips that animate a full transform.

| Control | Property path | Type |
|---|---|---|
| Field of View | `camera.fov` | Float |
| Follow Distance | `camera.distance` | Float |
| Pivot Offset | `camera.pivotOffset` | Vector3 |
| Smooth Time | `camera.smoothTime` | Float |

## Lights

Range applies to Point and Spot lights. Spot Angle applies only to Spot lights.

| Control | Property path | Type |
|---|---|---|
| Color | `light.color` | Color |
| Intensity | `light.intensity` | Float |
| Range | `light.range` | Float |
| Spot Angle | `light.spotAngle` | Float |
| Shadows | `light.shadows` | Boolean |
| Shadow Strength | `light.shadowStrength` | Float |

## Water

Color controls RGB. Use Opacity for transparency. A wave keeps moving while you scrub its [animated controls](water.md).

| Control | Property path | Type |
|---|---|---|
| Color | `water.color` | Color |
| Opacity | `water.opacity` | Float |
| Wave Height | `water.height` | Float |
| Wavelength | `water.length` | Float |
| Wave Speed | `water.speed` | Float |
| Direction | `water.direction` | Float |
| Steepness | `water.steepness` | Float |
| Reflection | `water.reflection` | Boolean |
| Reflectivity | `water.reflectivity` | Float |
| Refraction | `water.refraction` | Boolean |
| Distortion | `water.distortion` | Float |

## Materials

Select the asset in Assets. A shared material changes everywhere it is used. An exposed graph parameter uses `material.graph/<graphId>/<propertyId>`. Available values include Float, Vector2, Vector3, Vector4, Color and HDR Color. Texture inputs stay fixed. [Make a glow pulse](materials.md).

| Control | Property path | Type |
|---|---|---|
| Color | `material.albedo` | Color |
| Emission | `material.emissionColor` | Color |
| Metallic | `material.metallic` | Float |
| Smoothness | `material.smoothness` | Float |
| Normal Strength | `material.normalStrength` | Float |
| Alpha Cutoff | `material.cutoff` | Float |

## Environment

Clear the object and asset selection. Pick the properties that match the active fog and ambient modes.

| Control | Property path | Type |
|---|---|---|
| Environment / Gravity | `environment.gravity` | Float |
| Fog / Color | `environment.fogColor` | Color |
| Fog / Density | `environment.fogDensity` | Float |
| Fog / Start | `environment.fogStartDistance` | Float |
| Fog / End | `environment.fogEndDistance` | Float |
| Ambient / Color | `environment.ambientColor` | Color |
| Ambient / Sky Color | `environment.ambientSkyColor` | Color |
| Ambient / Equator Color | `environment.ambientEquatorColor` | Color |
| Ambient / Ground Color | `environment.ambientGroundColor` | Color |
| Ambient / Strength | `environment.ambientStrength` | Float |
| Ambient / Reflection Strength | `environment.reflectionStrength` | Float |

## Post-processing

Each [effect](post-processing.md) exposes its own fields. Replace `<id>` with the effect instance ID. Reordering preserves this ID. A repeated effect has a separate ID. Screen Filter parameters use `environment.post.<id>.graph/<graphId>/<propertyId>`. Use the complete path reported by the editor to preserve escaped IDs.

| Control | Property path | Type |
|---|---|---|
| Enabled | `environment.post.<id>.enabled` | Boolean |
| Bloom / Threshold | `environment.post.<id>.bloomThreshold` | Float |
| Bloom / Intensity | `environment.post.<id>.bloomIntensity` | Float |
| Bloom / Scatter | `environment.post.<id>.bloomScatter` | Float |
| Bloom / Tint | `environment.post.<id>.bloomTint` | Color |
| Color Adjustments / Exposure (EV) | `environment.post.<id>.exposure` | Float |
| Color Adjustments / Contrast | `environment.post.<id>.contrast` | Float |
| Color Adjustments / Saturation | `environment.post.<id>.saturation` | Float |
| Color Adjustments / Hue Shift | `environment.post.<id>.hue` | Float |
| Color Adjustments / Filter | `environment.post.<id>.filter` | Color |
| Vignette / Color | `environment.post.<id>.vignetteColor` | Color |
| Vignette / Intensity | `environment.post.<id>.vignetteIntensity` | Float |
| Vignette / Softness | `environment.post.<id>.vignetteSoftness` | Float |
| Vignette / Center X | `environment.post.<id>.centerX` | Float |
| Vignette / Center Y | `environment.post.<id>.centerY` | Float |
| Lens / Chromatic Shift | `environment.post.<id>.aberration` | Float |
| Lens / Distortion | `environment.post.<id>.distortion` | Float |
| Lens / Scale | `environment.post.<id>.lensScale` | Float |
| Screen Fade / Color | `environment.post.<id>.fadeColor` | Color |
| Screen Fade / Opacity | `environment.post.<id>.fade` | Float |

## Particle systems

Tint, shape, speed and size apply at birth. Motion and force can affect particles that are already visible. See [particle modules](particles.md).

| Control | Property path | Type |
|---|---|---|
| Emission Rate | `particles.emissionRate` | Float |
| Start Color | `particles.startColor` | Color |
| Size Multiplier | `particles.sizeMultiplier` | Float |
| Speed Multiplier | `particles.speedMultiplier` | Float |
| Velocity | `particles.velocity` | Vector3 |
| Gravity | `particles.gravity` | Vector3 |
| Drag | `particles.drag` | Float |
| Radius | `particles.radius` | Float |
| Angle | `particles.angle` | Float |
| Orbital | `particles.orbital` | Vector3 |
| Radial | `particles.radial` | Float |
| Noise Strength | `particles.noiseStrength` | Float |
| Noise Frequency | `particles.noiseFrequency` | Float |
| Field Strength | `particles.fieldStrength` | Float |
| Distance Multiplier | `particles.distanceMultiplier` | Float |
| Force Multiplier | `particles.forceMultiplier` | Float |

## Particle force fields

Link the field in the emitter’s External Forces module for it to influence particles.

| Control | Property path | Type |
|---|---|---|
| Direction | `particlefield.direction` | Vector3 |
| Pull | `particlefield.pull` | Float |
| Spin | `particlefield.spin` | Float |
| Vortex | `particlefield.vortex` | Float |
| Drag | `particlefield.drag` | Float |
| Range | `particlefield.range` | Float |
