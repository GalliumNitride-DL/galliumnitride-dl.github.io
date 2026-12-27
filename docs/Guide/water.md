# Water

1. Choose **Create → Water**. Set Width and Depth in local units. Subdivisions controls the number of cells per edge. Start at 48 and reduce it for larger facets.
2. Try Wave Height **0.8**, Wavelength **2**, and Wave Speed **0.5**. Rotate the wave direction independently of the object. Set height to zero for a still plane.
3. Enable **Reflection** for a mirrored view of the scene above the surface. Enable **Refraction** to see the scene across the surface through distorted water. Each switch adds a camera render per visible surface and viewing camera. For lower-end devices, begin with both off.
4. Try a keyframe on Opacity or Wave Height. The waves run on Unity time, so dragging the playhead or respawning restores animated controls while the ripples keep moving.

Each Water has a private material. A Line passes through the surface. Add a separate Ground mesh for a playable floor.

## Test reflection and refraction

1. Place one mesh above the water and another just below it. Check the view through a level camera.
2. Start with both switches off. Toggle **Reflection** and look for the mesh above the water. Toggle **Refraction** and check the shape of the submerged mesh.
3. If the view is expensive on the target device, disable the less visible effect first. A distant pool may only need color and moving waves.

For a changing shoreline, try [keyframing](keyframes.md) the wave height. See [animatable water properties](properties.md) for the available controls.
