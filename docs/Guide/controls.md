# Editor Controls

The **Viewport** is where you arrange objects. **Camera Preview** shows the picture produced by the cameras in your level. You can move around in the Viewport without changing what the player sees.

| If you’re looking for… | See |
|---|---|
| Windows, docking, toolbar buttons or Preferences | [Editor interface](interface.md) |
| Camera navigation, transform tools or the Timeline | [Desktop controls](editor.md) |
| Shared Inspector fields, colors, references, copy and paste or Undo | [Selection and History](selection.md) |
| The landscape workspace, gestures or the on-screen keyboard | [Touch controls](touch.md) |
| Creating, opening or sharing a level | [Saving and sharing](files.md) |

## Which mode am I in?

**Play** and **Playtest** have very different effects. Play advances the time on the Timeline. Playtest lets you control the Line.

| State | What you see and edit |
|---|---|
| Editing with Preview off | The starting values you’ve set in the Inspector. You can still play the music and move the playhead. |
| Editing with Preview on | The pose at the playhead, including Game Start animations and [recorded Line positions](line.md). A property driven by Preview can take control of its handle. Turn Preview off to edit the starting pose. |
| Recording keyframes | Preview is on. Eligible edits to the recording target set keys in the current clip. See [Record edits](keyframes.md#record-edits) for the indicators. |
| Playtest | A separate run with player input, collisions, pickups, Triggers and any approved scripts. Level history is locked for the run. |

**Preview** and **Camera Preview** work independently. You can watch the cameras with Preview off, or scrub an animation in the Viewport with Camera Preview closed.

## Starting and ending a Playtest

| Control | Effect |
|---|---|
| Playtest | Enters the run. With Preview off, the run starts at zero. With Preview on, the starting time comes from the playhead. Game Start tracks and the music use that time. A Line needs waypoints to reconstruct its route. |
| Click or tap the game view, or press Space | Starts a waiting run, continues after a respawn or requests a turn during play. |
| Collections | Shows collected Diamonds and Crowns. Choose a collected Crown to return to it for testing. |
| Respawn | Returns to a checkpoint and waits for your next input. See [Crowns and Diamonds](checkpoints.md). |
| Restart | Starts the run over. Use this to test the opening again. |
| Exit, Esc or the active Playtest button | Leaves the run and returns to editing. On touch, use the stop button. |

Seeking ahead can show the pose of an animation. It can’t tell the editor which Triggers a player crossed, which broadcasts they sent or what a script did along the way. To check that sequence, play from before the first relevant event.

Changes made by gameplay stay in the run. **Record On Next Run** on a [Line](line.md) or [Crown](checkpoints.md) explicitly records data for editing.
