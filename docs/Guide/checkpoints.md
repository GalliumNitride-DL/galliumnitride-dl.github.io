# Crowns and Diamonds

A **Crown** serves as a checkpoint. A **Diamond** counts toward the player's collection. If you followed [Adding More Objects](Beginner/Objects.md), you’ve already seen both of them in Playtest.

You can adjust where the Line picks up a Crown or a Diamond independently of where you place its model.

## Pickup settings

Select a Crown or Diamond. The outline in the Viewport shows its **pickup volume**. The [Line](line.md) collects the object on touching this volume. You don’t need a separate Trigger.

<!-- Screenshot
ID: pickups-box-size
Subject: A Crown’s pickup volume
Show: A top view of a Crown on a road that doubles back on itself. Show the box crossing both stretches, then the same box resized to cover only the intended stretch.
-->

| Field | What it does |
|---|---|
| **Line** | **Any Line** lets the first Line that reaches the pickup collect it. Choose a particular Line to ignore all others. |
| **Material** | Replaces the pickup’s built-in appearance. Choose **Default** to restore it. |
| **Spin Speed (°/s)** | How fast the model spins while it waits to be collected. The default is 72 degrees per second. Use 0 to stop it or a negative number to reverse it. The pickup volume stays in place. |
| **Shape** | **Box**, **Sphere** or **Capsule**. |
| **Center** | Offset of the volume from the object’s origin, along its local axes. Moving the center leaves the model where it is. |
| **Size** | Full width, height and depth of a Box, before scaling. A Crown starts at `(1, 100, 500)` and a Diamond at `(1.5, 3, 1.5)`. |
| **Radius** | Distance from the center to the surface of a Sphere, or the radius of a Capsule. The default is 0.75. |
| **Height** | Full length of a Capsule along its local Y axis, including the ends. The default is 2. The volume is always at least as tall as its diameter. |

Each dimension has a minimum of 0.01. The object's [Transform](transforms.md) affects the volume as well as the model.

## Crown {#set-up-a-crown}

A new Crown's box is very wide along its local Z axis. If the road doubles back on itself, the Line may collect the Crown long before you see it. Check the box from above and rotate it or reduce **Size** if it crosses the wrong stretch of road.

**Crown Icon** links this Crown to a [Crown Icon](#crown-icon). You can leave it at **None**. It has no effect on where the Line respawns.

### Respawn

There are two decisions to make here.

- **Time** determines where to resume the music and animations.
- **Line Data** determines the state of each Line when the run resumes.

You can set these independently. For instance, you can resume at the exact time the player collected the Crown but always put the Line in the middle of the road. Use **On Pickup** for Time and **Manual** for Line Data.

| Field | What it does |
|---|---|
| **Time** | **On Pickup** uses the moment the Line touched the Crown. **Fixed** uses a time you specify. The player still has to collect the Crown. |
| **Level Time** | Appears for **Fixed**. Enter the time in seconds from the beginning of the level, starting at 0. Select the Crown to see this time on the Timeline. |
| **Line Data** | **Automatic** restores each Line as it was at the resume time. **Manual** uses the values you enter below. Both affect every Line, even if just one can collect the Crown. |
| **Record on Next Run** | Records the first pickup of this Crown in the next Playtest. When you leave Playtest, the editor fills in **Fixed** time and **Manual** data for all Lines. You can undo this edit. The switch clears after the test, even if you missed the Crown. |

### Why does Collections show Pickup?

If you start Playtest from Preview, the editor may never see the Line at the specified **Level Time**. In this case **Collections** shows **Pickup** and lets you resume at the actual pickup with the Line data recorded there. You'll also see this if you collect the Crown *before* its fixed time. Once you reach that time, the configured settings take over.

### Manual Line Data

Expand a Line's name to see its settings. After adding or removing Lines, use **Update Line Data** to bring the list up to date. A manual checkpoint needs an entry for every Line.

<!-- Screenshot
ID: crown-manual-line-data
Subject: The Crown Inspector
Show: A Crown with Time set to Fixed and Line Data set to Manual. Show the Level Time marker on the Timeline and the expanded settings for one Line.
-->

| Field | Value on respawn |
|---|---|
| **Position** | World position of the center of the Line's head. |
| **Rotation** | Current heading as world rotation in degrees. |
| **Next Way** | Heading after the next successful turn, also in world degrees. The Line’s own **Next Way** is relative to its parent, so the two values can differ. |
| **Speed** | Forward speed in level units per second. |
| **Vertical Speed** | Vertical velocity in units per second. Positive means rising and negative means falling. |
| **Controllable** | Whether the player can turn the Line once it’s on the ground. |

## Crown Icon

A Crown Icon marks the destination of the aura that appears when the player collects a Crown. Position it with its Transform, then assign it in the Crown's **Crown Icon** field. The icon has no pickup volume or respawn settings of its own.

## Diamond

A Diamond uses just the [pickup settings](#pickup-settings). When the Line picks one up, it breaks into pieces. If you assigned a material, the pieces use it too. Expand **Diamonds** in **Collections** to see which ones you've collected.

## Respawning in Playtest {#check-a-crown-rewind}

After a fatal collision, **Respawn** returns you to the active Crown. An explicit [Level Fail](triggers.md#action-reference) action removes this shortcut. During Playtest you can still open **Collections** and choose **Respawn** beside any available Crown. **Active** marks the current checkpoint. The time beside a Crown tells you where you'll resume.

> After you respawn, the level waits for a click, a tap or **Space**. The first input continues the run. It won’t turn the Line.

### What gets rewound?

- The music and Game Start tracks return to the resume time. The Lines lose their tails and the cameras return to the restored scene.
- [Broadcast tracks](triggers.md#open-a-gate-with-a-broadcast) resume from the most recent send that still applies. Later sends are discarded. A one-use Trigger becomes available again if you went back to before it fired.
- You keep the Crown you used. Crowns and Diamonds collected after the point you returned to become available for collection again. Diamond fragments disappear.
- A script's own variables survive the rewind. See [Checkpoint callbacks](../Scripting/Checkpoints.md) for handling them and [Script Lab](../Scripting/ScriptLab.md) for a sample level.
