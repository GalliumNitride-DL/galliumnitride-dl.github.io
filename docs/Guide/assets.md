# Asset System

An **asset** is a resource you can use in your level. The wall we created in [Adding More Objects](Beginner/Objects.md) is an object in the scene. Its mesh (the shape of the wall) and material (which determines how the wall looks) are both assets.

You can assign an asset to as many objects as you like. If several walls use the same material, changing the material's **Albedo** will change the color of all of them.

> Select the wall in the **Hierarchy** to change which material it uses. Select the material in **Assets** to change the material itself.

![Texture shared by a material and sprite. Two walls use the same material.](/media/advanced/assets.svg)

*The two walls share a material. The Sprite uses the same image as the material. Changing the material's color affects both walls, while the Sprite keeps its own color.*

## Add an asset

Choose **Window → Assets** to see all the assets available in this level, including the ones you haven't assigned to anything yet. Click **+** or right-click an empty area of the window.

- **Create** adds an asset that you can define in the editor.
- **Import** adds an asset from a file on your device. [Save the level](files.md) first so the editor has somewhere to keep the file. Save again after importing to include the asset in your bundle.

<!-- Screenshot
ID: assets-create-import
Subject: Assets window
Show: The + menu with Import expanded and the type filter, view switch and search box visible.
-->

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

> The music is a setting of the level. To import a song, open [Level Settings → Music](settings.md#music).

Built-in mesh shapes (including **Half Pyramid**) and the **Caviar Dreams** font are available in every level. Their definitions are read-only. You can still change the properties of the objects using them.

## Asset Browser {#find-and-manage-assets}

You can search for a particular asset or limit the list to one type. Changing these settings only changes what you see in this window.

| Control | Function |
|---|---|
| Filter | Restricts the list to one asset type. **All Types** removes this restriction. |
| List / Grid | Switches between rows with details and larger thumbnails. Both views show the same assets. |
| Search assets | Matches text in the asset's name, type or displayed path, regardless of capitalization. A model can appear because one of its contents matches. |
| Open Contents | Opens a model's meshes and the materials and textures created with it. The chevron on the model does the same thing. **Back to Assets** returns to the main list. |
| Refresh | Looks for new OBJ, image and font files in the saved level's working folder. Existing paths keep their asset entries. Use **Import** to bring in a file from elsewhere on your device. |

The **Name** at the top of the Inspector is the name you see in the editor. **Rename** in the context menu changes the same field. Renaming an asset preserves references to it and leaves its file name alone.

### Assigning an asset

Click the circle at the right of a reference field in the Inspector to choose a compatible asset. On desktop, you can also drag an asset from the Assets window onto that field. See [Assign or locate a reference](selection.md#assign-or-locate-a-reference).

> Clicking the name of the assigned asset helps you locate it. To change the assignment, click the circle.

### Which objects use this asset?

On desktop, right-click the asset and choose **Find References**. The window lists the objects and assets that *directly* reference this asset.

In the figure above, looking up the texture would give us the material and the Sprite asset. To find the two walls, we'd have to look up the material in turn.

### Deleting an asset

Right-click an asset and choose **Delete**. The editor asks for confirmation. If other items still need the asset, you'll have to replace or clear those references first.

- When deleting a **Script**, the confirmation tells you how many attachments will be removed along with it.
- When deleting a **Model**, you keep the objects you've already placed in the scene. The model's contents return to the main Assets list.

## Shader Graph and Script inspectors

### Shader Graph

Several materials can use the same Lit graph. Similarly, you can use a Screen Filter graph more than once in a level.

| Inspector entry | Function |
|---|---|
| Lit / Screen Filter | Shows the type chosen at creation. The type is fixed. |
| Edit Graph | Opens the [Shader Graph editor](../ShaderGraph/Examples.md) for this asset. |
| Duplicate | Creates an independent graph. Existing materials and filters still use the original. |
| Status | Shows compilation progress and then the node and property counts, or a compilation error. |

### Script

Creating a Script adds it to Assets. You still have to attach it to [an object or the scene](../Scripting.md) for it to run in Playtest.

| Inspector entry | Function |
|---|---|
| Target | **Scene** allows attachment in Level Settings. **Object** allows attachment to objects. **Trigger** restricts it to Triggers. Remove any incompatible attachments before changing the target. |
| Edit Script | Opens the code and the script's property definitions. Changes to the script apply to all its attachments. |
| Properties / Attachments | The number of properties defined by the script and the number of times it is attached in this level. Each [attachment](../Scripting/Attachments.md) can have its own values. |

For the other asset inspectors, see [FBX and OBJ models](models.md), [Materials](materials.md), [Textures, sprites and fonts](images.md) and [Lighting and skyboxes](lighting.md).
