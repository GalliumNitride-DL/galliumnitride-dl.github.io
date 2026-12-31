# Editor Controls

| Topic | Description |
|---|---|
| [Editor interface](interface.md) | Windows, docking, toolbar buttons or Preferences |
| [Desktop controls](editor.md) | Camera navigation, transform tools or the Timeline |
| [Selection and History](selection.md)  | Shared Inspector fields, colors, references, copy and paste or Undo |
| [Touch controls](touch.md) | The landscape workspace, gestures or the on-screen keyboard |
| [Saving and sharing](files.md) | Creating, opening or sharing a level |

## Editor States

When using the DLFC Level Editor, you must distinguish the two states the editor is in: **Edit** and **Playtest**. Edit mode can be further divided into **Preview** and **Preview Off** (normal edit).

[Images of the Top-Right toolbar indicating the three states]

- **Editing with Preview off**: No animation is applied to the scene. You can edit every editable property. The values you set in the Inspector determine the initial value of the property (if it has animations).
  > With preview off, the timeline and playback controls basically serve as a music player with no extra functionality.

- **Editing with Preview on**: Certain animations are applied to the scene.
  - All Game Start animation tracks are evaluated.
  - The Follow Camera smoothly follows the Line (ignores timeline time).
  - If the Line has recorded waypoints, it moves along them.
  
  **Broadcast tracks, triggers and scripts are not evaluated** (because they are non-deterministic).
  
  You can scrub the timeline to evaluate the animation at a specific time. If a property is animated, the Inspector will reject changes to it while Preview is on. You can still edit non-animated properties and the animation tracks and nodes themselves.

- **Playtest**: Test-play the level with all animations, triggers, broadcasts and scripts evaluated. Typically you cannot edit properties while in Playtest.

> The **Camera Preview** shows the combined image from enabled level cameras. It is used for both Preview and Playtest.

## Starting and ending a Playtest

With preview off, playtest starts at the beginning of the level (level time zero).

If **Preview** is enabled, the playtest starts at the time indicated by the timeline playhead. If the Line has recorded waypoints, it starts at the corresponding position along the route. Similarly, Game Start tracks are evaluated at that time. This is useful for testing a specific section of the level without having to play from the beginning.

> Same with Preview mode, triggers are not evaluated until you start a Playtest. We recommend that you use Game Start tracks for deterministic, previewable animations and only use triggers for gameplay-determined events such as special diamonds.

During a Playtest, you can see the view and control the Line from the **Camera Preview** window. The window also tracks the diamonds and crowns you collected during the run, and you can respawn from any collected checkpoint.

[Collection Traker shot]