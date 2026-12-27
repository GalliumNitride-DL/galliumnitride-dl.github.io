# FBX and OBJ models

Choose FBX for a hierarchy with movable parts. Use OBJ when you want one static mesh with named material slots.

## Import an FBX model

Try [Model Lab](/samples/Model%20Lab.dlfclevel) to inspect two copies of a hinged case. Rotate either **Lid** around local X. The other stays put. To try the import yourself, use [HingedCase.fbx](/samples/HingedCase.fbx).

![Hinged case in Model Lab](/samples/Model%20Lab.png)

*The [Model Lab walkthrough](Samples/Model.md) shows which child to rotate to open a lid independently.*

1. Save your level, then open **Assets → + → Import → Model (FBX)**. Drag the preview to orbit. The dimensions show level units after scaling. At **Scale** 1, one meter in the FBX becomes one level unit. For example, a 200 cm table is 2 units wide.
2. Keep **Preserve Hierarchy** for parts you want to edit or animate separately, such as a piano lid. **Merge Static Mesh** bakes those transforms into a single mesh. If the combined mesh exceeds 128 slots, keep the hierarchy.
3. In **Parts**, select a group, mesh or slot to highlight its geometry. Click the preview to clear the highlight. In **Settings → Materials**, choose a source material and select **Create**, **Use Existing** or **Leave Unassigned**. Locate missing images yourself or pick a texture from the level. Unassigned slots use white by default. Check **Settings → Report** for repairs and omitted data.
4. **Import** adds a reusable Model to Assets. **Import and Place** also selects a new group in front of the viewport. Both actions take one undo step. **Cancel** leaves the level unchanged.

Open the chevron on the Model in Assets or choose **Open Contents** to see its meshes, generated materials and textures. Assets you mapped from elsewhere stay in their original location. **Back to Assets** returns to the main list. While importing or picking a reference, editor shortcuts such as Undo are suspended.

To place another copy, double-click a Model or choose **Place** in its Inspector or context menu. Select a mesh child such as **Body** in the Hierarchy to edit its Mesh, material slots and collision. The root and pivots such as **Lid** are groups. Each copy has independent transforms and shares mesh and material assets. Use **Make Unique** on a material slot to edit just that copy. Collision starts at **None**. Set **Ground** or **Obstacle** on the appropriate Mesh objects if the Line should interact with them.

The saved level uses its own geometry and images. You can share a bundle without the FBX. Deleting the Model removes its template and leaves existing objects intact. The folder contents return to the main asset list.

### Prepare a mesh for shaders

- Export **UV0** for the main texture and tangent-space normal map. Use **UV1** for an independent detail texture or mask. Both layout options keep the first two UV sets and the first RGBA vertex color set. A missing UV1 supplies `(0, 0)` and missing vertex colors supply white.
- Include the original tangents when exporting a baked normal map. The importer generates missing tangents from UV0 and splits vertices at mirrored seams. A triangle with collapsed or missing UV0 has no reliable direction for normal mapping. If the report flags this, unwrap those faces and export again.
- Assign the normal texture on the material after import. To use extra channels from a model imported before this feature, import the original FBX again.

Export a static copy of skinned or morphed geometry and triangulate complex faces in the modeling tool. Animation clips, lights and cameras are omitted. The limit is 32 MiB per FBX. Use PNG or JPEG images up to 4096 × 4096 and 16 MiB each.

## Give a mesh several materials

Export a triangulated OBJ with named `usemtl` groups. Import it from **Assets → + → Import → Mesh**. Select the new mesh asset to inspect counts and defaults. Click a material row to identify the group in the preview. Click the preview to return to the normal materials. OBJ material names identify slots. Assign the actual materials in the editor.

For a piano, set the mesh's **Body** default to Black and its **Keys** default to Ivory. Assign the mesh to two Mesh objects and choose **Use Mesh Defaults**. On just one copy, set Keys to Glow. Both copies still have a black body. Use **Reset** on Keys to restore Ivory.

| Precedence | Assignment |
|---:|---|
| 1 | The object's explicit slot override |
| 2 | The object's base material |
| 3 | The mesh asset's default for that slot |
| 4 | Plain white |

**Assign to All** clears overrides and uses the chosen base. **Reset All** also clears the base. A mesh swap clears the old mesh's overrides. Undo restores them. Multi-select objects sharing a mesh to edit matching slots. Use separate objects when different parts require different collision tags.

[Save a bundle](files.md) to keep the generated mesh data with your level. Changing the original OBJ leaves the imported geometry unchanged. Import an updated source as a separate mesh. The OBJ importer skips MTL files and hierarchies. Use [Model (FBX)](#import-an-fbx-model) to keep the hierarchy.

Next, [try a normal map](materials.md) or [compare the models in Shader Lab](shader-lab.md).
