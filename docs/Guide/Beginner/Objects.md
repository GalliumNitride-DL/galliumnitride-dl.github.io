# Adding More Objects

Make a wall the Line can hit, then put two pickups in front of it. This time the run should end at the wall.

Continue with your level or [download the starting point](/tutorial/01-floor.dlfclevel).

## Make a wall

With **Preview** off, choose **Create → Mesh**. Name the new cube **Wall**. Enter the settings below and leave Rotation at zero.

| Setting | Value |
|---|---|
| Position | `(0, 1, 32)` |
| Scale | `(3, 2, 1)` |
| Collision | **Obstacle** |

**Obstacle** makes the wall dangerous. Its color is a separate setting.

## Give the wall a color

A **material** is an asset that describes how a surface looks. You can use the same material on several objects.

1. Open **Assets** beside the Hierarchy. Choose **+ → Create → Material**.
2. Select the new material and name it **Coral**. In the Inspector, click the **Albedo** color swatch. Choose a bright orange-red or enter `#FF5742` in the hex field. Close the picker.
3. Return to **Hierarchy** and select **Wall**. In its Mesh section, click the circle at the right of **Material**. Choose **Coral**.
4. Press **F** over the Viewport to inspect your wall.
5. Select **Line**. Use the circle next to its **Material** field to assign **Coral** here too. This makes the trail easy to see against the white floor.

![The orange-red Wall with Coral in its Material field and Obstacle for Collision.](/media/first-light/wall.png)

*The same cube shape works for both the floor and the wall. Collision determines how the Line interacts with each.*

## Place the pickups

Create each object from the **Create** menu. Change only its **Position**.

| Object | Position | What happens during play |
|---|---|---|
| Diamond | `(0, 1, 10)` | The player collects it. |
| Crown | `(0, 1, 20)` | The player gains a place to restart. |

![The Diamond and Crown sitting above the same straight floor in the Viewport.](/media/first-light/pickups.png)

*Both pickups sit on the centerline at X = 0.*

## Test the checkpoint

Start **Playtest** and press **Space** once. Let the Line travel straight. Watch the pickup counts as it collects the Diamond and the Crown. It should hit the wall just before eight seconds.

![The Level failed panel with Respawn available and both counters at 1/1.](/media/first-light/obstacle.png)

*At this stage the wall blocks the route. The two counters above the picture confirm that both pickups worked.*

Choose **Respawn**. The Line waits there until you click or press Space again. Stop Playtest and save the level. In the next lesson, you’ll clear the path by moving the wall.

[Download this stage](/tutorial/02-obstacle.dlfclevel) or continue to [Animating Objects](Animation.md).
