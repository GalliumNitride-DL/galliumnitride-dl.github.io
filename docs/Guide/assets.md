# Asset System

Assets belong to the open level. A single asset can supply data to many objects. Select the asset in **Assets** to change it everywhere or select one object in **Hierarchy** to change that placement.

![Texture shared by a material and sprite. Two walls use the same material.](/media/advanced/assets.svg)

*One texture feeds both the brick material and a Sprite. Changing the material affects both walls. Changing Wall A’s transform moves only that wall.*

## Add an asset

1. Save your project with **File → Save as Bundle**. Import needs a saved destination.
2. Open **Window → Assets**. Use **+ → Create** for an asset you author in the editor or **+ → Import** for a source file.
3. Select the asset and set a descriptive name. Choose it from a compatible [reference field](selection.md#assign-or-locate-a-reference) or drag its tile onto the field on desktop.
4. Save again. Keep the original source files for later edits.

| Asset | Where to get it | What to do with it |
|---|---|---|
| Model | Import → Model (FBX) | [Place and edit a group](models.md) with independently movable parts |
| Mesh | Built-in shapes, imported model contents or Import → Mesh (OBJ) | Choose geometry on a [Mesh object](mesh.md) |
| Texture | Import → Texture | Set [filtering and wrapping](images.md), then assign it to a material, Sprite or skybox |
| Font | Caviar Dreams or Import → Font | Change the appearance of [Text](sprite-text.md#text) |
| Material | Create → Material | Choose [shading and surface inputs](materials.md) |
| Sprite | Create → Sprite | Select a [rectangle of a texture](images.md#sprite) for a Sprite object |
| Skybox | Create → Skybox | Assign a [sky](lighting.md) in Level Settings |
| Shader Graph | Create → Shader Graph | Build a [Lit surface or a Screen Filter](../ShaderGraph/Examples.md) |
| Script | Create → Script | [Attach logic](../Scripting.md) to an object or the scene |

To add a song, use [Level Settings → Music](settings.md#music).

## Find and manage assets

Search by name or narrow the list to a type with the filter. Switch between the grid of thumbnails and the list to see file paths. Built-in meshes such as Cube and Half Pyramid and the built-in font are available in every level.

An imported Model groups its generated assets. Open its chevron or choose **Open Contents** to browse the meshes, materials and textures it owns. Use **Back to Assets** to leave the group.

On desktop, right-click an editable asset for **Rename** or **Delete**. Use **Find References** first to see which fields need replacements. The object using a material and the material itself have separate names. To change one object's appearance independently, choose **Make Unique** on its material field before editing the copy.
