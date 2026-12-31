# Editor Controls

| Topic | Description |
|---|---|
| [Editor interface](interface.md) | Windows, docking, toolbar buttons or Preferences |
| [Desktop controls](editor.md) | Camera navigation, transform tools or the Timeline |
| [Selection and History](selection.md)  | Shared Inspector fields, colors, references, copy and paste or Undo |
| [Touch controls](touch.md) | The landscape workspace, gestures or the on-screen keyboard |
| [Saving and sharing](files.md) | Creating, opening or sharing a level |

<span id="which-mode-am-i-in"></span>

## Editor States

You can either **edit** a level or **Playtest** it. While editing, there's one more distinction worth making. Is **Preview** on or off?

<!-- Screenshot
ID: editor-states
Subject: Edit and Playtest controls
Show: Compare the top-right toolbar in Edit with Preview off, Edit with Preview on and Playtest. Keep the same playhead time in all three views.
-->

### Editing with Preview off

The values in the Inspector are the ones you give the object before any animation is applied. You can edit these values even if you have already animated the object.

> With Preview off, the Timeline and playback controls basically serve as a music player. You can listen for the exact moment when you want something to happen.

### Editing with Preview on

Scrub the Timeline to see the level at a particular time. The editor evaluates **Game Start** tracks. If the Line has [waypoints](line.md), it moves along its recorded path. A Follow Camera follows the Line and smooths its movement as you move the playhead.

An animated field can now show a different value each time you move the playhead. The Inspector disables ordinary edits to that field. You can still edit other fields, change the animation itself or [record keyframes](keyframes.md#record-edits).

Preview doesn't play through all the events that would have led up to that point. Triggers and scripts don't run, and a Broadcast track normally has no starting time. In the Keyframes window you can supply a temporary **Broadcast at** time to preview a clip.

### Playtest

You control the Line and the game responds to your input. Collisions, Triggers and broadcasts now take effect. [Scripts](../Scripting.md) run with your approval. Most editing controls and Undo are unavailable until you stop the Playtest.

> **Camera Preview** is a window. It shows the combined image from the enabled cameras in your level. You can use it while editing as well as during a Playtest.

## Starting and ending a Playtest

With Preview off, Playtest starts at the beginning of the level. With Preview on, it starts at the playhead. The music, Game Start tracks and the Line’s recorded path all start at the corresponding time.

This is convenient if you want to test a particular section of your level. Keep in mind that the Line hasn't passed through any earlier Triggers. For example, if a Trigger was supposed to open a gate a few seconds ago, you may find the gate still closed.

> We recommend using Game Start tracks for changes that should always happen at a particular time. Use a Trigger when the change depends on what the player does.

During a Playtest, click or tap in **Camera Preview** to start the run and turn the Line. You can check how many Diamonds and Crowns you've picked up and [respawn at a collected Crown](checkpoints.md#check-a-crown-rewind).

<!-- Screenshot
ID: playtest-collections
Subject: Collections in Camera Preview
Show: Show the collected Diamonds, a collected Crown and its Respawn command.
-->

**Restart** starts another run. To return to editing, use the Playtest control again.
