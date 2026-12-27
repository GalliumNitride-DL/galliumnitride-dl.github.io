# FBX and OBJ models

If you import a piano, you may want to open its lid or animate its keys separately. An **FBX Model** can keep these parts as individual objects with their own pivots. An **OBJ Mesh** stores one shape. You can still give different parts of that shape different materials.

Both imports are under **Assets → + → Import**. Save the level first. The bundle keeps its own copy of the imported geometry. You can share it without sending the source model along.

## Import an FBX model

Choose **Model (FBX)** to open **Import Model**. On desktop the preview stays beside the settings. On a touchscreen, **Preview** has its own tab.

| Control or readout | Function |
|---|---|
| Preview | Drag across the image to orbit the model. Click or tap the image without dragging to clear the part highlight. |
| Dimensions | Width, height and depth in level units after applying **Scale**. |
| Meshes / Triangles / Materials | Geometry and source materials found in the file. The counts describe the model under review, before merging. |
| Unresolved images | Image references that still need files or level textures for the materials you're creating. |
| Notices | Types of issues listed under **Settings → Report**. |
| Parts | Expand a group to inspect its children and a mesh to see its material slots. Select a row to highlight the group, part or slot in the preview. |

### Settings

| Field | Function |
|---|---|
| Layout → Preserve Hierarchy | Keeps the parts and groups you can move independently. Use this if the original pivots matter. |
| Layout → Merge Static Mesh | Applies the parts' transforms to the geometry and combines it into a single mesh. Individual pivots are lost. Each material slot can still have its own material. |
| Scale | A positive multiplier for the whole model. At 1, one meter in the source file corresponds to one level unit. The importer accounts for the FBX file's unit setting. |
| Collision | Initially **None**. After placement, change **Collision** on each [Mesh object](mesh.md) the Line should interact with. |

### Settings → Materials

The numbered dropdown selects one source material. **Affected parts** shows which parts share that assignment. The preview updates as you change the assignment.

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

The editor imports static meshes. It skips skinned and morphed meshes, cameras, lights, animations and constraints. Export a static copy if you need the shape of a deformed model. Check layered textures, UV transforms and Phong gloss manually. Phong gloss alone gives the default smoothness.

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

| Field | Function |
|---|---|
| Name | Display name of the mesh. Built-in primitives are read-only. |
| Source | **Primitive** for a built-in shape, **File** for imported geometry. The source is fixed. |
| Shape | Identifies a built-in primitive such as Cube or Half Pyramid. |
| Path | Identifies the source or stored geometry for an imported mesh. Editing the original model outside the editor leaves the imported geometry unchanged. Import a revised file separately. |
| Preview and counts | When geometry is available, the Inspector shows the mesh and its vertex and triangle counts. A mesh with several slots highlights the corresponding faces when you select a material row. Click the preview to clear the highlight. |
| Default Materials | One reference per material slot. Each is the fallback for that part on every object using the mesh. Right-click a row and choose **Rename Slot** to change its label without reassigning the material. |

## Give a mesh several materials

A **slot** is a group of faces that can share a material. For OBJ files, export the groups with `usemtl` names, then choose **Import → Mesh**. OBJ imports retain the slot names. Assign the materials in the editor. MTL libraries and scene hierarchies are omitted.

A Mesh object can override the defaults on the mesh asset. For each slot the editor uses the first available entry in this order.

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

| Item | Limit |
|---|---|
| Source file | 32 MiB per FBX or OBJ. Triangulate complex faces before exporting. |
| FBX hierarchy | 2,048 nodes. |
| Geometry | Up to 1,000,000 vertices and 2,000,000 triangles. Splitting seams can increase the vertex count. Repeated parts also count against the FBX triangle budget. |
| Material slots | 128 per mesh. If merging would exceed this limit, choose **Preserve Hierarchy**. |
| Images brought in with an FBX | PNG or JPEG, up to 4096 × 4096 pixels and 16 MiB per image. The combined budget for distinct staged images is 64 MiB and 33,554,432 pixels. |
