# Triggers, Trigger Actions and Broadcasts

A **Trigger** lets you specify what should happen when a Line reaches a particular place in the level. In [The Ending Pyramid](Beginner/Pyramid.md#open-pyramid-with-a-trigger), we used one Trigger to open the pyramid and another to finish the level.

There are two parts to a Trigger. **Activation** determines when it fires. The **Actions** list determines what happens each time it fires. A single Trigger can perform several actions, including sending a message to one or more animation tracks. We call this message a **broadcast**.

## Trigger settings {#choose-when-to-fire}

Select the Trigger to see its outline in the Viewport. The volume is centered on the Trigger's [Transform](transforms.md). Its dimensions are in local units, so scaling the Trigger also scales the volume.

| Field | What it does |
|---|---|
| **Shape** | **Box**, **Sphere** or **Capsule**. |
| **Size** | Full width, height and depth of a Box. The default is `(3, 3, 3)`. |
| **Radius** | Radius of a Sphere or Capsule. The default is 1.5. |
| **Height** | Full height of a Capsule along its local Y axis, including both rounded ends. The default is 3. The volume is always at least as tall as its diameter. |
| **Activation** | **Enter** fires when a Line enters the volume. **Turn** fires when it successfully turns inside. **Exit** fires when it leaves. |
| **Repeatable** | On by default. Turn this off to let the Trigger fire just once, even if several Lines pass through it. |
| **Actions** | What happens each time the Trigger fires, in order from top to bottom. |

The minimum size along each axis and the minimum radius are 0.01. Allow some room along the direction of travel. A fast Line can cross a very thin Trigger between two physics updates.

> **Repeatable** doesn’t make a Trigger fire continuously. For **Enter** to fire again, the same Line has to leave and come back, or another Line has to enter. A **Turn** Trigger can fire several times without the Line leaving. Returning to a [Crown](checkpoints.md#check-a-crown-rewind) before a one-use Trigger fired makes it available again.

![The green Trigger in front of the ending pyramid, with its Broadcast action in the Inspector](/media/first-light/gate.png)

*The first box sends a broadcast as the Line enters it. The second box at the pyramid ends the level.*

## Actions {#action-reference}

The Trigger performs its actions from top to bottom. For example, to turn the Line toward a new direction, put **Set Line Next Way** *before* **Line Turn**. Reverse their order and the Line will turn in the old direction first.

<!-- Screenshot
ID: triggers-action-order
Subject: Two actions on the same Trigger
Show: Set Line Next Way followed by Line Turn. Expand both entries, showing the Direction field and the target Line.
-->

Use **+ Add Trigger Action** to search for an action. Expand its row to edit it, drag the grip to move it or use the trash button to remove it.

Right-click an action for **Copy Action**, **Paste Action Before** and **Paste Action After**. Right-click the **Actions** header to **Append Action** or copy and paste the whole list. Pasting a list replaces the existing actions. You can edit several Triggers together if they have the same action types in the same order.

### Line actions

If your level has more than one Line, the Line that activates a Trigger and the Line affected by an action can be different.

The **Line** field on an action determines which Line it affects. **None (the triggering line)** uses the Line that activated the Trigger. If you assign a specific Line and later delete it, the action is skipped.

> Choosing a Line on the action still allows *any* Line to activate the Trigger.

| Action | Settings and behavior |
|---|---|
| **Line Turn** | Requests a turn using the Line’s current **Next Way**. The usual [turning rules](line.md#set-the-starting-pose) apply. |
| **Set Line Next Way** | **Direction** sets the rotation to use on the next turn, in degrees relative to the Line's parent. Defaults to `(0, 90, 0)`. The Line keeps its current heading until it turns. |
| **Line Jump** | Adds **Force** plus **Height** to the Line’s vertical speed. Both start at 0. Despite its name, **Height** doesn't specify the distance the Line will rise. That depends on its initial speed and gravity too. |
| **Set Line Speed** | **Speed** replaces the horizontal speed in level units per second. The default is 10. |
| **Set Line Controllable** | **Controllable** determines whether the Line can turn. The Line keeps moving either way. |
| **Teleport** | Adds **Delta** to the current world position. For example, `(0, 0, 10)` moves the Line ten units along world +Z regardless of which way it's facing. |

### Camera and particle actions

For **Camera Follow**, choose a camera in the [Follow Camera](cameras.md#follow-camera) field. Set **Mode** to **Detach** to hold the point the camera was following in place. Camera animation can still change the view. **Reattach** makes the camera follow the Line again.

For each of the following actions, choose the object to affect in **Particle System**. See [Particle System](particles.md) for the emission and lifetime settings.

| Action | Settings and behavior |
|---|---|
| **Play Particles** | Starts the system or resumes it if paused. |
| **Pause Particles** | Freezes the particles in place until playback resumes. |
| **Stop Particles** | Stops emission. **Clear** is on by default and removes existing particles immediately. Turn it off to let them finish their lifetimes. |
| **Emit Particles** | Emits a burst of **Count** particles. Enter 1 to 4,096. The default is 20. |

### Broadcast and level actions

A **Broadcast** can start any number of tracks. The last two actions below end the run for the entire level.

| Action | Settings and behavior |
|---|---|
| **Broadcast** | Enter the channel name in **Broadcast**. The **Line** field identifies the Line associated with the message. All matching tracks receive it. |
| **Level Complete** | Ends the run successfully for the whole level, regardless of which **Line** you choose. |
| **Level Fail** | Kills the specified **Line** and ends the run even if **Over When Die** is off. **Cause** records **Obstacle**, **Water**, **Air** or **Custom**. This also disables the usual **Respawn** shortcut. |

> Put **Level Complete** and **Level Fail** last. The remaining actions won’t run once the level has ended.

## Broadcast channels {#open-a-gate-with-a-broadcast}

A **Broadcast** action is a sender. A [Broadcast track](animation.md) is a receiver. A channel is simply the name they share. Enter the same text in the action's **Broadcast** field and the track's **Broadcast ID**. Names are case-sensitive.

![A single Open broadcast branches to two Position tracks. A later Trigger completes the run.](/media/advanced/broadcast.svg)

*One message starts both halves of the pyramid moving. If you followed [The Ending Pyramid](Beginner/Pyramid.md#open-pyramid-with-a-trigger), your channel is called `open` with a lowercase o. Either spelling works if all three names match.*

### Sending the same message again

Every matching track starts over when it receives the message again. Suppose we have a ten-second animation and a Trigger sends its broadcast at 5 seconds and again at 12 seconds.

- At 13 seconds, the animation is one second into its second run.
- If you respawn at 8 seconds, the second broadcast is discarded. The animation is now three seconds into its first run.

> Use Playtest to check the timing. Scrubbing the Timeline alone can't tell when the player will enter the Trigger.

## Broadcasts window {#trace-a-broadcast}

Open **Window → Broadcasts** to see which Triggers and tracks use a channel.

<!-- Screenshot
ID: triggers-broadcasts-window
Subject: The Broadcasts window
Show: Select the open channel from The Ending Pyramid after a Playtest. Show the sender, both receiving tracks and the time of the send under Activity Last Run.
-->

| Control | What it shows |
|---|---|
| **Search channels** | Filters the list by channel name. An unpaired channel is missing a sender or receiver. Check the spelling on both ends or run [Level Check](checks.md). |
| **Senders** | Triggers that send this message. Select a name to locate the Trigger. |
| **Receivers** | Tracks that listen for the message. Select one to locate it. **Track #2** means the second track on that owner, counting Game Start tracks too. |
| **Activity Last Run** | Sends from the latest Playtest, newest first. Earlier attempts stay in the list after you respawn, even if the message no longer affects the level. |
| **Rename** | Changes the channel name on connected senders and receivers together. If the new name already exists, **Merge** combines the channels. Check names typed directly in scripts separately. |
