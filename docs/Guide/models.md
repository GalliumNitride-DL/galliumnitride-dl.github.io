# FBX and OBJ models

The DLFC Level Editor can import 3D models in two formats, **FBX** and **OBJ**.

- An **FBX Model** can contain several meshes arranged in a hierarchy. If you import a piano, for example, you can keep the lid and the keys as separate objects and animate them individually.
- An **OBJ Mesh** gives you a single mesh. You can still assign different materials to different parts of the mesh.

Both imports are under **Assets → + → Import**. Save the level first. The bundle keeps its own copy of the imported geometry. You can share it without sending the source model along.

## Import an FBX model

Choose **Model (FBX)** and select a file. The **Import Model** window lets you check the model and adjust the settings before adding it to your level.

### Preview and Parts

Expand the model in **Parts** and select a row. The editor highlights the corresponding part of the model, which comes in handy if the author didn't give the parts particularly descriptive names. On a touchscreen, **Preview** has its own tab.

<!-- Screenshot
ID: fbx-import-parts
Subject: Import Model, Parts
Show: A model with several meshes. Expand one mesh and select one of its material slots so the corresponding faces are highlighted in Preview.
-->

| Control or readout | Function |
|---|---|
| Preview | Drag across the image to orbit the model. Click or tap the image without dragging to clear the part highlight. |
| Dimensions | Width, height and depth in level units after applying **Scale**. |
| Meshes / Triangles / Materials | Geometry and source materials found in the file. The counts describe the model under review, before merging. |
| Unresolved images | Image references that still need files or level textures for the materials you're creating. |
| Notices | Types of issues listed under **Settings → Report**. |
| Parts | Expand a group to inspect its children and a mesh to see its material slots. Select a row to highlight the group, part or slot in the preview. |

### Settings

**Layout** determines what happens when you place the imported model in the scene. If you want to open the lid of our piano, choose **Preserve Hierarchy**. If it's just part of the background, you can merge the parts into one mesh.

| Field | Function |
|---|---|
| Layout → Preserve Hierarchy | Keeps the parts and groups you can move independently. Use this if the original pivots matter. |
| Layout → Merge Static Mesh | Applies the parts' transforms to the geometry and combines it into a single mesh. Individual pivots are lost. Each material slot can still have its own material. |
| Scale | A positive multiplier for the whole model. At 1, one meter in the source file corresponds to one level unit. The importer accounts for the FBX file's unit setting. |
| Collision | Initially **None**. After placement, change **Collision** on each [Mesh object](mesh.md) the Line should interact with. |

### Settings → Materials

Choose a material from the numbered dropdown. **Affected parts** shows all the parts of this model that use the selected material. Your choice of **Assignment** applies to all of them. The preview updates as you change the assignment.

<!-- Screenshot
ID: fbx-import-material
Subject: Import Model, Settings and Materials
Show: An FBX with an external image missing. Show the selected source material, affected parts, Create assignment and Locate Image button.
-->

| Field | Function |
|---|---|
| Opaque / Fade | The initial mode inferred for a new material. An opacity below 1 gives **Fade**. You can edit the [material](materials.md) after importing. |
| Assignment → Create | Creates a material from the supported surface colors, opacity, metallic, roughness and images. Smoothness is 1 minus roughness. |
| Assignment → Use Existing | Uses the level material you choose in **Material**. You must select one before importing. |
| Assignment → Leave Unassigned | Leaves the corresponding slots empty. They draw white until a material is assigned. |
| Albedo / Emission | Shown for the corresponding image references under **Create**. **From File** means the importer has a usable image. **Missing** means it couldn't load one. You can select a texture already in the level. |
| Locate Image… | Opens the file picker for a PNG or JPEG. Use this for images stored separately from the FBX. The editor doesn't open external paths supplied by the FBX automatically. |

### Settings → Report

The report lists repairs, skipped parts and settings that need attention. The importer can generate missing normals and tangents, repair invalid UV coordinates and skip triangles with repeated points. A mesh with unusable UV0 coordinates may still display correctly with a solid color, but a normal map needs a valid UV layout.

Check layered textures, UV transforms and Phong gloss manually. A Phong gloss value on its own gives the default smoothness.

> The editor imports static meshes. It skips skinned and morphed meshes, cameras, lights, animations and constraints. If you want to keep a particular pose of an animated model, export a static copy in that pose.

### Finish the import

- **Import** adds a Model to Assets. Open its chevron or choose **Open Contents** to see the meshes, materials and textures created for it. Materials and textures you reused remain in their original locations.
- **Import and Place** also puts a copy in front of the editor camera and selects it in the Hierarchy. The import and placement share one undo step.
- **Cancel** closes the review without adding the model. Global shortcuts such as Undo are suspended during review.

## Model Inspector

**Name** is editable. The source file name, number of parts and import scale describe the model. Choose **Place** in the Inspector or context menu, or double-click the asset, to add another copy.

Each placement consists of ordinary objects. Select a part in the Hierarchy to change its transform, mesh, materials or collision. Groups that only serve as pivots have no Mesh section. Each placement has independent transforms, but the mesh and material assets can be shared. Deleting the Model keeps placed objects and returns its contents to the main Assets list.

![Hinged case in Model Lab](/samples/Model%20Lab.png)

*In [Model Lab](Samples/Model.md), each lid rotates independently even though both cases use the same meshes and materials.*

## Mesh Inspector

Select a mesh in Assets to see the settings below. For a mesh imported with an FBX, expand the model in Assets first. Selecting an object in the Hierarchy opens the [Mesh component](mesh.md) on that particular object instead.

| Field | Function |
|---|---|
| Name | Display name of the mesh. Built-in primitives are read-only. |
| Source | **Primitive** for a built-in shape, **File** for imported geometry. The source is fixed. |
| Shape | Identifies a built-in primitive such as Cube or Half Pyramid. |
| Path | Identifies the source or stored geometry for an imported mesh. Editing the original model outside the editor leaves the imported geometry unchanged. Import a revised file separately. |
| Preview and counts | When geometry is available, the Inspector shows the mesh and its vertex and triangle counts. A mesh with several slots highlights the corresponding faces when you select a material row. Click the preview to clear the highlight. |
| Default Materials | One reference per material slot. Each is the fallback for that part on every object using the mesh. Right-click a row and choose **Rename Slot** to change its label without reassigning the material. |

## Give a mesh several materials

A mesh can have several **material slots**. Each slot corresponds to a group of faces. You can assign a different material to each group, even when the entire mesh belongs to one object.

For OBJ files, export the groups with `usemtl` names, then choose **Import → Mesh**. The editor keeps the slot names. You assign the materials yourself. OBJ import doesn't include MTL libraries or scene hierarchies.

<!-- Screenshot
ID: model-material-slots
Subject: Mesh asset and Mesh object
Show: The same two-slot mesh in Assets and on a placed object. Show a material override for just one of the slots.
Annotations: A — Default Materials, B — Base Material, C — Slot override
-->

### Which material will I see?

A Mesh object can override the defaults on the mesh asset. For each slot the editor uses the first available material in the following order.

| Priority | Material |
|---|---|
| 1 | The object's override for that slot |
| 2 | The object's **Base Material** |
| 3 | The mesh asset's default for that slot |
| 4 | Plain white |

**Reset** clears one override. **Assign to All** clears the individual overrides while keeping the base. **Reset All** clears both the base and overrides. Right-click a material field and choose **Make Unique** to give one object its own editable copy.

When you change the mesh, the old slot overrides no longer apply. If prompted, **Keep Base** retains the object's base material and **Use Mesh Defaults** clears it. Undo restores the previous assignment. For simultaneous slot edits, select objects that share the same mesh.

### Prepare a mesh for shaders

- **UV0** maps the main texture and establishes the directions for tangent-space normal maps. Include the original tangents when exporting a baked normal map. Missing tangents are calculated from UV0.
- FBX also supports **UV1** for a second mapping and one set of RGBA vertex colors. Both layout options preserve these channels. A missing UV1 supplies `(0, 0)`. Missing vertex colors supply white.
- Assign [normal maps](materials.md) after import. If the report warns about UV0, unwrap the affected faces and export again.

## Import limits

The limits apply to each import. For an FBX, check the counts in **Import Model** before you decide whether to merge the meshes.

| Item | Limit |
|---|---|
| Source file | 32 MiB per FBX or OBJ. Triangulate complex faces before exporting. |
| FBX hierarchy | 2,048 nodes. |
| Geometry | Up to 1,000,000 vertices and 2,000,000 triangles. Splitting seams can increase the vertex count. Repeated parts also count against the FBX triangle budget. |
| Material slots | 128 per mesh. If merging would exceed this limit, choose **Preserve Hierarchy**. |
| Images brought in with an FBX | PNG or JPEG, up to 4096 × 4096 pixels and 16 MiB per image. The combined budget for distinct staged images is 64 MiB and 33,554,432 pixels. |
