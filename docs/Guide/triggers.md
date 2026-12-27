# Triggers, Trigger Actions and Broadcasts

A Trigger is an invisible volume. When a Line activates it, the editor runs its **Actions** in order. An action can change gameplay directly or send a named message called a broadcast.

## Choose when to fire

Choose **Create → Trigger** and place the volume across the route. **Box** uses Size, **Sphere** uses Radius, and **Capsule** uses Radius and Height. Check its extent from above and from the side.

| Activation | When it fires |
|---|---|
| Enter | The Line crosses into the volume |
| Turn | The Line successfully turns while inside the volume |
| Exit | The Line leaves the volume |

With **Repeatable** on, each accepted event can run the list again. An Enter trigger needs an exit before that Line can enter again. A Turn trigger can respond several times during one visit. With Repeatable off, the first accepted activation consumes the trigger for **all** Lines. Returning to a Crown before that activation makes it available again.

![The green Trigger in front of the ending pyramid, with its Broadcast action in the Inspector](/media/first-light/gate.png)

*In First Light, the box in front of the pyramid sends Open on entry. The second box at the pyramid ends the run.*

## Open a gate with a broadcast

1. Select the Trigger before the gate. Set **Activation** to Enter. Under **Actions**, choose **+ Add Trigger Action → Broadcast**. Enter `Open` in **Broadcast**.
2. Select the left half. In **Animation**, choose **Add Track → Broadcast** and enter `Open` in **Broadcast ID**. Add a Position node. For the First Light layout, leave **Use Delta** off, set Value to `(-4, 0, 60)` and Duration to `1`.
3. Give the right half a receiving track on the same channel, with `(4, 0, 60)` instead. This example assumes both objects have an aligned, unscaled parent or are at the root.
4. Play from before the Trigger. Both halves should move apart over one second. At speed 4 the Line travels four units in that time. Allow extra space before the gate.
5. For an ending, place a second Trigger beyond the opening and add **Level Complete** to it.

![A single Open broadcast branches to two Position tracks. A later trigger completes the run.](/media/advanced/broadcast.svg)

*The same message starts both tracks. A second Trigger after the opening controls when the run finishes.*

The channel name is case-sensitive. Repeating a broadcast restarts its tracks from the most recent send. A [Crown restore](checkpoints.md#check-a-crown-rewind) discards later sends and resumes the most recent surviving one. Ordinary Timeline scrubbing cannot predict the moment the player enters a trigger.

## Action reference

When an action has a **Line** field, **None (the triggering line)** uses the Line that activated the volume. Selecting another Line targets that Line. It does not filter which Line can enter the volume.

| Action | Behavior |
|---|---|
| Line Turn | Request a turn using the current Next Way. Grounding and controllability still apply. |
| Set Line Next Way | Set the local Euler **Direction** for the next turn. To turn immediately, put **Line Turn** after this action. |
| Line Jump | Add **Force** plus **Height** to upward velocity. Gravity and the current vertical speed affect the actual height reached. |
| Set Line Speed | Change forward speed from the activation time onward. |
| Set Line Controllable | Enable or disable turns. The Line keeps moving. |
| Teleport | Add **Delta** in world coordinates. A Delta of `(0, 0, 10)` moves the Line ten units along world +Z. |
| Camera Follow | Choose a Follow Camera and **Detach** or **Reattach** it. |
| Play Particles | Start or resume the selected Particle System. |
| Pause Particles | Suspend its playback. |
| Stop Particles | Stop the system. Enable **Clear** to remove existing particles. |
| Emit Particles | Emit **Count** particles from the selected system. |
| Broadcast | Send a named event to matching listeners. |
| Level Complete | End the run successfully. |
| Level Fail | End the run with the chosen **Cause**. |

Drag an action by its grip to reorder it. Right-click a row for **Copy Action**, **Paste Action Before** or **Paste Action After**. Put actions that end the run last. Later actions are skipped once the run has ended.

## Trace a broadcast

Open **Window → Broadcasts**. Search for the channel and select its sender to inspect the Trigger. Select a receiver to open the owner's track. **Track #2** means the second track on that owner, counting Game Start tracks too.

**Activity Last Run** lists the latest playtest’s sends, newest first. Calls from earlier attempts remain visible after a respawn. Check the attempt and time before assuming a message is still active.

- **No activity** — check the volume, Enabled state and activation. A Turn trigger needs a turn inside the volume.
- **An amber warning** — look for a missing sender or receiver and run [Level Checks](checks.md).
- **A send with no visible motion** — inspect the receiver’s Delay, target value and other tracks writing the same property.

Use **Rename** on the channel to change connected endpoints together. Using an existing name merges channels after confirmation. Check any message names typed directly inside scripts separately.
