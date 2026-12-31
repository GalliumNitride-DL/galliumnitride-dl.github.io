# Model Lab

[Download Model Lab](/samples/Model%20Lab.dlfclevel) or [get the original FBX file](/samples/HingedCase.fbx).

We imported a single FBX model and placed it twice in this scene. The two cases share the same meshes and materials. Why can we open one of them and leave the other one closed?

![Two placements of the same hinged case, one open and one closed.](/samples/Model%20Lab%20Scene.png)

*The hinge is a group named Lid. The cover and its inlays rotate together.*

## Test the hinge

Each time we place a model, the editor creates a separate group of objects in the Hierarchy. The lid on each case has its own Transform.

1. Open the bundle. In **Hierarchy**, expand **Open Case → Body** and select **Lid**. Press **F** over the Viewport to bring it into view.
2. In **Inspector → Transform**, change **Rotation X** from `21` to `0`. The cover closes. The second case stays put.
3. Press **Ctrl+Z** to reopen the lid. Expand **Lid** to see which parts move with it.

## Compare a shared material

Select **Body** under each case in turn. Both have two material slots referring to the same two assets, **Lagoon** and **Rubber**.

Follow the **Lagoon** reference to **Assets** and change the material's **Albedo**. You'll see the change on both cases. Press **Ctrl+Z** to restore the original color.

> To give only one case a different color, right-click the material slot on that case and choose **Make Unique** first. You can now edit the new [material](../materials.md) independently.

## Try the import

In a new saved level, [import the source FBX](../models.md). Choose **Preserve Hierarchy** so you can still rotate the hinge. Compare the **Parts** tree with the objects in this sample.
