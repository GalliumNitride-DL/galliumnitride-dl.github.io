# Crowns and Diamonds

Create a **Crown** for a checkpoint or a **Diamond** for a collectible. Each pickup has its own activation volume. Select the pickup to see it in the viewport. No extra Trigger is needed.

## Set up a Crown

1. Place a Crown across the route. Check the activation box from above. A wide box might cover more than one part of a winding path. Rotate it or reduce its size until only the intended segment crosses it.
2. Keep **Time → On Pickup** and **Line Data → Automatic** for the first trial. Choose a specific Line if you want only that Line to collect the Crown. A restore still moves every Line back.
3. Enter Playtest and cross the Crown. After a fatal collision, choose **Respawn**. For practice, open **Collections** and choose any available Crown. The Line waits for a click, tap or Space before continuing.

| To control… | Choose |
|---|---|
| The resume timestamp | **Fixed** and a level time in seconds. Check the marker on the timeline. |
| Each Line's pose, speed and next direction | **Manual** Line Data. Use **Update Line Data** after adding or removing Lines. |
| A specific run's pickup moment | **Record on Next Run**. Cross the Crown in playtest. When you exit, the first accepted contact fills in the fixed time and manual data. |
| The visible destination for the aura | Create a **Crown Icon** and assign it on the Crown. |

A Diamond can use a different material or spin speed. Its fragments disappear on respawn. When you go back to a point before the Diamond was collected, it becomes available again.

## Check a Crown rewind

First, [animate a material](materials.md#animate-a-material) that responds to `Pulse`. Place a Crown after a Trigger that broadcasts `Pulse` and before another trigger that sends it again. Make the pulse long enough to see. Play through both triggers, then choose the earlier Crown in Collections. The camera returns to the chosen time and the material resumes the earlier pulse at its elapsed time. The later broadcast is discarded. The Line waits until you click or press Space. A prior Crown may invalidate later pickups.

For a reproducible report include the editor version, the level copy, the start and Crown times, the selected subject, track, channel, expected value and observed value. State whether you were scrubbing, playing from Preview or respawning.

For a working route, try [Script Lab](../Scripting/ScriptLab.md). The [Lua checkpoint guide](../Scripting/Checkpoints.md) explains how to restore your own counters.
