# Adding More Objects

We will add obstacle objects and collectible diamonds and crowns to the level, and assign them materials to give them color.

## Make a wall

> Normally (*but not always, you'll see*), you should turn off **Preview** before editing objects.

Choose **Create → Mesh** which creates a default cube. We will use it as a wall to block the Line. Same as creating the floor, select the new Mesh in the **Hierarchy** and change its **Transform** properties to your liking.

Unlike the floor, we want the line to collide with the wall. In the **Mesh** section, set **Collision** to **Obstacle**.

Here is an example, the wall is placed at `(0, 0, 15)` and scaled to `(15, 15, 1)`.

![The wall](/media/first-light/wall-transform.png)

Now when you Playtest, the Line will stop and the game will fail when it hits the wall. The Camera Preview window will prompt you to replay or exit Playtest.

## Give the wall a color

Up to now, everything we have created has been plain white. We can give the objects color by assigning them a **material**.

> A [material](../materials.md) is an asset that describes how an object's surface looks. You can use the same material on several objects.

1. Open **Assets** beside the Hierarchy. Choose **+ → Create → Material**.
2. Select the new material and give it a name. In the Inspector, click the **Albedo** (which is just a fancy term for *base color*) color swatch. This will bring up a color picker. Choose a color you like (such as a bright-red `#FF5742`) and close the picker. Alternatively you can edit the HEX value directly in the Inspector.
3. Return to **Hierarchy** and select the wall you've just created. In its Mesh section, click the circle at the right of **Material**. This will open a list of available materials inside the project. Choose the material you just created. The wall will now appear in the color you picked.
   > You can also drag the material from the Assets window and drop it onto the Material field in the Inspector.

4. Similarly, you can create a material for the floor and the Line. Or you can use the same material for these objects.

> If you don't assign a material to the object, it will use the default white material.

![The wall material Inspector](/media/first-light/wall-material.png)

> An **Asset** is a resource that can be used in the level. The Line, obstacle and camera we've created are **objects** of the scene, and some of them use assets such as materials.

## Place the Collectibles

Diamonds and Crowns are important collectibles in Dancing Line. You can create them in the DLFC Level Editor via **Create → Diamond** and **Create → Crown**.

Just like the original Dancing Line, the Diamond is an ordinary collectible, while the Crown also serves as a [checkpoint](../checkpoints.md) to resume the level from.

![The Diamond and Crown sitting above the same straight floor in the Viewport.](/media/first-light/pickups.png)

Start **Playtest** and give them a try. If you fail after picking up a Crown, you can choose to **Respawn** to resume from the Crown's position and pick up time.

> Whatever you create within the level, respawn handling is always automatically managed by the DLFC Level Editor. You don't need to worry about state rewind or all that stuff at all.
>
> The only exception is if you write custom scripts, in which case you will need to handle the [respawn logic](../../Scripting/Checkpoints.md) manually in the scripts you write.