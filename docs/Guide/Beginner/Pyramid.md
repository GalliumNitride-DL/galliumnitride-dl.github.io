# The Ending Pyramid

You will soon discover that our level cannot be completed yet. In this section we will create the iconic ending pyramid of Dancing Line, and mark the level complete when the player reaches it.

We will come across Triggers inside the DLFC Level Editor.

## Make the two Halves of the Pyramid

The **Half Pyramid** is a model asset built into the DLFC Level Editor. To use it, we create a mesh object and assign the Half Pyramid mesh to it.

1. Choose **Create → Mesh** to create a new mesh object. Give it a name.
2. In the **Mesh** section, click the circle next to **Mesh** and in the popup window, choose **Half Pyramid**. You will see the shape appear in the Viewport. The model is large, so you might need to scale it down a bit by changing the **Scale** fields in the Transform section.
3. Assign a material to the mesh if you like.

![half-pyramid](/media/first-light/half-pyramid.png)

Then we create the second half of the pyramid. Instead of repeating the steps above, we can **duplicate** the first half and move it to the other side. Press `Ctrl+D` while selecting the object to create an identical copy. Change its **Rotation** to `(0, 180, 0)`. You'll see the second half moving (or rather, rotating) to the intended position.

![full-pyramid](/media/first-light/full-pyramid.png)

## Open Pyramid with a Trigger

In the previous section we [animated the wall](Animation.md#animate-the-wall) with the **Game Start** track, which runs as soon as the level starts. Now we will use a **Broadcast** track to wait for a signal before starting the animation. The signal is sent by a **Trigger** and we call it a **Broadcast**.

When creating the Broadcast track, we assign it a **Broadcast ID** to listen for. We give it a name, such as `open`. When a Trigger sends a Broadcast with the ID `open`, the Broadcast track will start running its animation nodes.

Within the Broadcast track, we can add a **Transform / Position** node to move the pyramid halves out of the way. For example:

![right-animation](/media/first-light/right.png)

Similarly, we can add a Broadcast track to the left half of the pyramid. The only difference is that the X value is negative.

> We can [copy and paste animation tracks](../animation.md#reuse-an-animation) between objects.

A **Trigger** runs actions when the Line crosses its boundary (by default). In this case, we want to send a Broadcast when the Line enters the Trigger.

1. Choose **Create → Trigger** and give it a name, such as **Open gate**.
2. Move it in front of the pyramid and scale it to a comfortable size. You can see the Trigger's boundary in the Viewport as a green box. The Line must enter this box to activate the Trigger.
3. Under **Actions**, choose **+ Add Trigger Action → Broadcast**. Expand the action, enter `open` in **Broadcast** and press Enter. This makes the Trigger send a Broadcast with the ID `open` when activated.

![Open gate](/media/first-light/trigger-action.png)

When you reach the pyramid in Playtest, the Trigger will send a Broadcast to the two halves of the pyramid, and they will open up.

> If you encounter problems, go to **Window → Broadcasts** for a dedicated window showing all Broadcasts with their senders and receivers, as well as broadcast history for the latest Playtest session. See [Trace a broadcast](../triggers.md#trace-a-broadcast).

## Completing the Level

Level completion is handled by [Trigger Actions](../triggers.md#action-reference) as well. We can add another trigger within the pyramid with the **Level Complete** action.

![Level complete](/media/first-light/level-complete.png)

When the Line enters this Trigger, the level will be marked as complete. You can see the "level complete" message in the Playtest window when it is triggered.

![Level complete message](/media/first-light/complete.png)
