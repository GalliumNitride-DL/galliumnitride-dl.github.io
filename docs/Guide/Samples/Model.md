# Model Lab

[Download Model Lab](/samples/Model%20Lab.dlfclevel) or [get the original FBX file](/samples/HingedCase.fbx).

One imported model appears in two poses. Both cases use the same meshes and materials. Each has its own objects in the Hierarchy.

![Two placements of the same hinged case, one open and one closed.](/samples/Model%20Lab%20Scene.png)

*The hinge is a group named Lid. The cover and its inlays rotate together.*

## Test the hinge

1. Open the bundle. In **Hierarchy**, expand **Open Case → Body** and select **Lid**. Press **F** over the Viewport to bring it into view.
2. In **Inspector → Transform**, change **Rotation X** from `21` to `0`. The cover closes. The second case stays put.
3. Press **Ctrl+Z** to reopen the lid. Expand **Lid** to see which parts move with it.

## Compare a shared material

Select **Body** under each case in turn. Compare their material slots. Follow a material reference to **Assets**, select the material and change its **Albedo**. Look at both cases. Undo the change.

To give only one placement a new finish, choose **Make Unique** on its material slot before editing. The new material belongs to that slot.

## Try the import

In a new saved level, [import the source FBX](../models.md). Choose **Preserve Hierarchy** so you can still rotate the hinge. Compare the **Parts** tree with the objects in this sample.
