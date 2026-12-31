# Level Settings

When you select an object, you can change its properties in the Inspector. Where do you change the properties of the level itself?

Open **Window → Level Settings**. If you're using the Touch workspace, tap the sliders in the upper left.

> **Level Settings** are saved with the level. **Preferences** belong to your copy of the editor. For example, everyone who opens your level will hear the same music, but they can each choose their own UI scale.

| Section | What you can change or inspect |
|---|---|
| [Music](#music) | The level's soundtrack. |
| [Environment](#environment) | Gravity and fog. |
| [Lighting](lighting.md) | The sun, skybox, ambient light and reflections. |
| [Post-processing](post-processing.md) | Effects applied to the picture from the level's cameras. |
| [Scripts](#scripts) | Scripts attached to the scene. |
| [Level Statistics and Level Checks](checks.md) | The contents of the level and problems the editor can find. |

![Level Settings with Sun and Sky assigned](/media/first-light/lighting.png)

*In this level, Sun is a Light object in the Hierarchy and Sky is a Skybox asset in Assets. Both are assigned in Level Settings.*

## Music

You can assign one music track to your level. [Save the level](files.md) before importing music.

The editor accepts MP3, Ogg Vorbis (`.ogg`) and WAV files. The track must be between 2 seconds and 5 minutes long, and the file can be up to 12 MiB.

<!-- Screenshot
ID: level-music-track
Subject: Music and Timeline
Show: A level with a music track assigned. Include the track name, Replace and Clear buttons and the corresponding waveform in the Timeline.
-->

| Control | Function |
|---|---|
| Track | Displays the name of the current file. **Track file missing** means the level refers to a file the editor can't find. |
| Import | Copies the music into the level and generates its waveform for the Timeline. On Android, use **Device Files** to select a file outside the app. |
| Replace | Appears in place of **Import** when a track is assigned. Replaces the current file and waveform. |
| Clear | Removes the music and its waveform from the level. |

Keep your original music file. **Replace** and **Clear** remove the old copy from the level.

> The times of your waypoints and animations stay the same when you replace the music. For example, if the new track has an extra second of silence at the beginning, all the turns you've recorded will now be a second early.

The level can continue after the music ends. Use the [Level Complete](triggers.md#action-reference) action to finish the level.

## Environment

### Gravity

**Gravity** is the downward acceleration in level units per second squared, from 0 to 100. The default is 9.81. With the same initial jump speed, a larger value makes the Line land sooner.

### Fog

There are two **Fog** switches in the editor.

- **Level Settings → Environment → Fog** enables fog in the level. Turn it on to display the fields below.
- **Fog** in the toolbar controls whether you see the fog in the Viewport while editing. You can turn it off to see distant objects more clearly without affecting Playtest.

The farther an object is from the camera, the more it blends into the fog. **Mode** determines how quickly this happens.

| Field | Function |
|---|---|
| Mode | **Linear** uses a start and an end distance. **Exponential** and **Exponential Squared** use density. |
| Color | The color distant surfaces blend into. |
| Start distance | In Linear mode, the distance from the camera where fog starts to appear. |
| End distance | In Linear mode, the distance where fog reaches full strength. Keep it greater than **Start distance**. Both distances are in level units, up to 100,000. |
| Density | In either exponential mode, how quickly the fog thickens with distance. The range is 0 to 1. At 0 there is no visible fog. |

At the same density, **Exponential Squared** generally leaves the foreground clearer than **Exponential** and obscures distant objects more quickly.

<!-- Screenshot
ID: level-fog-modes
Subject: Fog modes
Show: A row of objects receding from the same camera in the three modes. Use identical density in both exponential modes.
Annotations: A — Linear, B — Exponential, C — Exponential Squared
-->

## Scripts

**+ Add Script** lists [Scene scripts](../Scripting/Attachments.md). If there are none, create a **Scene Script** in Assets first. A script attached here belongs to the scene, so you don't have to create an object just to run it.

Expand an attachment to see **Enabled** and the properties that script defines. The values you enter here apply to this attachment. **Reset Overrides** in its context menu restores the script's defaults. Drag the grip to reorder attachments. The trash button removes the attachment and leaves the script in Assets.

## Animating level settings {#animate-a-level-setting}

If you open the Animation window with an object selected, you'll see that object's animation tracks. To animate the level itself, choose **Edit → Deselect All**. The target in Animation should now read **Scene**.

You can animate gravity, fog distances, colors, lighting strengths and individual post-processing effects. The fog mode and ambient light mode stay fixed.

See the [animation property reference](properties.md) for the available fields. Use [Preview](editor.md#preview-timing) to inspect a change at a particular time.
