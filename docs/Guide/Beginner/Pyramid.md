# The Ending Pyramid

Build a pyramid out of two moving halves. As the Line approaches, one invisible box sends a signal to open both halves. A second box ends the run.

Continue with your level or [download the starting point](/tutorial/03-animation.dlfclevel).

![Top view showing the Open gate Trigger ten units before Finish and two halves moving away from the centerline.](/media/first-light/gate-plan.svg)

*The first box gives the halves time to move. The second box sits inside the pyramid.*

## Make the two halves

1. Turn **Preview** off. Choose **Create → Mesh** and name it **Right half**.
2. In the **Mesh** section, click the circle next to **Mesh** and choose **Half Pyramid**. Choose **Coral** for **Material** and set **Collision** to **None**. The gate is scenery.
3. Enter the first row below. Set all three Scale fields to `0.05`. The original shape is large.
4. Select **Right half** and press **Ctrl+D** once. Rename the copy **Left half** and set its Y rotation to `180`. Both halves need the same position.

| Object | Position | Rotation | Scale |
|---|---|---|---|
| Right half | `(0, 0, 60)` | `(0, 0, 0)` | `(0.05, 0.05, 0.05)` |
| Left half | `(0, 0, 60)` | `(0, 180, 0)` | `(0.05, 0.05, 0.05)` |

Press **F** over the Viewport with a half selected. You should see one closed pyramid. If only half is visible, check the copy’s Y rotation.

![The Left half Inspector shows a 180-degree Y rotation and a uniform 0.05 scale.](/media/first-light/pyramid.png)

*The two shapes meet at the same pivot. The green wireframe shows the finish box you’ll add below.*

## Send an opening signal

A **Trigger** runs actions when the Line crosses its boundary. A **Broadcast** action sends a named signal to every track listening for that name.

1. Choose **Create → Trigger** and name it **Open gate**.
2. Set **Position** to `(0, 1, 50)`. In the **Trigger** section, keep **Shape** at **Box** and set **Size** to `(4, 2, 1)`. Leave **Activation** on **Enter**.
3. Under **Actions**, choose **+ Add Trigger Action → Broadcast**. Expand the action, enter `Open` in **Broadcast** and press Enter.

![Open gate selected with one Broadcast action named Open. A green box spans the approach to the pyramid.](/media/first-light/gate.png)

*Size controls the invisible box. Leave the Trigger’s Transform scale at one.*

## Make both halves listen

1. Select **Right half**. In **Animation**, choose **Add Track → Broadcast**. Enter `Open` in **Broadcast ID** and click **Add Track**.
2. Choose **+ Add Node → Transform / Position**. Set **Duration** to `1` and **Value** to `(4, 0, 60)`. Leave **Use Delta** off.
3. Repeat on **Left half** with the same broadcast name and duration. Set **Value** to `(-4, 0, 60)`. The negative X moves this half in the opposite direction.

![Broadcast track on Right half listening for Open with a Position node ending at X = 4.](/media/first-light/receiver.png)

*Both tracks listen for Open. Only the sign of the X value changes.*

## Finish the run

Create one more **Trigger** named **Finish**. Set **Position** to `(0, 1, 60)` and **Size** to `(4, 2, 1)`. Keep **Box** and **Enter**. Choose **+ Add Trigger Action → Level Complete**.

Start **Playtest** with Preview off and press Space once. After about 12 seconds the gate starts opening. At about 15 seconds you should see **Level complete**.

![Playtest shows the Line between the two separated halves and a Level complete message.](/media/first-light/complete.png)

*The gate is open and both pickup counts read 1/1.*

If a half stays still, check **Window → Broadcasts**. The `Open` channel should have one sender and two receivers. Scrubbing the Timeline alone won’t fire the Trigger.

Choose **Exit**. Use **File → Save Level** to keep your work. To share a separate copy, choose **File → Export Bundle**.

[Download the finished First Light level](/tutorial/04-first-light.dlfclevel) or explore [Next Steps](Next.md).
