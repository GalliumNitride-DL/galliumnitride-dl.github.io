# Asset System

If we want several walls to have the same color, we can create a single material and assign it to all of them. Later, changing **Albedo** on that material changes the color of every wall using it. This is what makes an asset useful. You can edit something once and reuse it throughout the level.

The **Hierarchy** lists the objects in the scene. **Window → Assets** lists the resources available to the current level, including the ones you haven't assigned to anything yet. Select either an object or an asset to see its properties in the **Inspector**.

![Texture shared by a material and sprite. Two walls use the same material.](/media/advanced/assets.svg)

*The two walls share a material. The Sprite uses the same image as the material. Changing the material's color affects both walls, while the Sprite keeps its own color.*

## Add an asset

Open the **+** menu in Assets. **Create** adds an asset you can define in the editor. **Import** takes a file from your device. If Import is unavailable, [save the level](files.md) first. Save again after importing to include the new assets in your bundle.

| Menu entry | What it adds |
|---|---|
| Create → Material | A [material](materials.md) with the Standard shader. You can assign a Lit graph later. |
| Create → Shader Graph → Lit | A graph that defines the surface of a material and can move its vertices. |
| Create → Shader Graph → Screen Filter | A graph that processes the picture at one point in the [post-processing list](post-processing.md). |
| Create → Script | A [Lua script](../Scripting.md). Choose **Object Script** or **Scene Script** for a blank script. **Turn Meter (Scene)**, **Visibility (Object)** and **Open Bridge (Trigger)** include example code. |
| Create → Skybox | A [skybox](lighting.md#skybox-inspector) you can assign under **Level Settings → Lighting**. |
| Create → Sprite | A [Sprite asset](images.md#sprite) with its own choice of texture, crop and pivot. Assign it to a Sprite object to display it. |
| Import → Model (FBX) | A [model](models.md) that can contain several meshes, materials and textures. You can review its parts before importing. |
| Import → Mesh | A single [mesh](models.md#give-a-mesh-several-materials) from an OBJ file. One mesh can have several material slots. |
| Import → Texture | A [texture](images.md#texture) from a PNG or JPEG image. |
| Import → Font | A [font](images.md#font) from a TTF, OTF or TTC file. |

You can also right-click the empty area in Assets to open the menu. For music, use [Level Settings → Music](settings.md#music).

Built-in mesh shapes (including **Half Pyramid**) and the **Caviar Dreams** font are available in every level. Their definitions are read-only. You can still change the properties of the objects using them.

## Find and manage assets

| Control | Function |
|---|---|
| Filter | Restricts the list to one asset type. **All Types** removes this restriction. |
| List / Grid | Switches between rows with details and larger thumbnails. Both views show the same assets. |
| Search assets | Matches text in the asset's name, type or displayed path, regardless of capitalization. A model can appear because one of its contents matches. |
| Open Contents | Opens a model's meshes and the materials and textures created with it. The chevron on the model does the same thing. **Back to Assets** returns to the main list. |
| Refresh | Looks for new OBJ, image and font files in the saved level's working folder. Existing paths keep their asset entries. Use **Import** to bring in a file from elsewhere on your device. |

The **Name** at the top of the Inspector is the name you see in the editor. **Rename** in the context menu changes the same field. Renaming an asset preserves references to it and leaves its file name alone.

To assign an asset, use the circle beside a compatible field. On desktop, you can also drag an asset onto that field. See [Assign or locate a reference](selection.md#assign-or-locate-a-reference).

### Which objects use this asset?

On desktop, right-click the asset and choose **Find References**. This shows direct references. If you look up a texture, you might see the material using it. Look up that material in turn to find the walls.

**Delete** asks you to confirm. The editor refuses to delete an asset that other items still need. Replace or clear those references first. A Script is a special case. The confirmation tells you how many attachments will be removed with it. Deleting a Model leaves the objects already placed in the scene and returns its contents to the main list.

## Shader Graph and Script inspectors

| Asset | Inspector entry | Function |
|---|---|---|
| Shader Graph | Lit / Screen Filter | Shows the type chosen at creation. The type is fixed. |
| Shader Graph | Edit Graph | Opens the [Shader Graph editor](../ShaderGraph/Examples.md) for this asset. |
| Shader Graph | Duplicate | Creates an independent graph. Existing materials and filters still use the original. |
| Shader Graph | Status | Shows compilation progress and then the node and property counts, or a compilation error. |
| Script | Target | **Scene** allows attachment in Level Settings. **Object** allows attachment to objects. **Trigger** restricts it to Triggers. Remove any incompatible attachments before changing the target. |
| Script | Edit Script | Opens the code and the script's property definitions. Changes to the script apply to all its attachments. |
| Script | Properties / Attachments | The number of properties defined by the script and the number of times it is attached in this level. Each [attachment](../Scripting/Attachments.md) can have its own values. |

For the other asset inspectors, see [FBX and OBJ models](models.md), [Materials](materials.md), [Textures, sprites and fonts](images.md) and [Lighting and skyboxes](lighting.md).
