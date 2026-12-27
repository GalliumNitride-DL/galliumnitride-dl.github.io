# Level Settings

When you select an object, you can change its properties in the Inspector. Where do you change the properties of the level itself?

Open **Window → Level Settings**. On a touchscreen, tap the sliders in the upper left. Unlike your Preferences, these settings are saved with the level.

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

A level can have one music track. Save the level before importing music. You can use an MP3, Ogg Vorbis (`.ogg`) or WAV file from 2 seconds to 5 minutes long, up to 12 MiB.

| Control | Function |
|---|---|
| Track | Displays the name of the current file. **Track file missing** means the level refers to a file the editor can't find. |
| Import | Copies the music into the level and generates its waveform for the Timeline. On Android, use **Device Files** to select a file outside the app. |
| Replace | Appears in place of **Import** when a track is assigned. Replaces the current file and waveform. |
| Clear | Removes the music and its waveform from the level. |

Keep your original music file. **Replace** and **Clear** remove the old copy from the level. Neither retimes your waypoints or animations. If you replace a track with a version that has an extra second of silence at the beginning, your turns will now be a second early.

The level can continue after the music ends. Use the [Level Complete](triggers.md#action-reference) action to finish a run.

## Environment

**Gravity** is the downward acceleration in level units per second squared, from 0 to 100. The default is 9.81. With the same initial jump speed, a larger value makes the Line land sooner.

**Fog** enables fog for the level and displays the fields below. If you just want to see through the fog while editing, turn off **Fog** on the toolbar. The level will still have fog in Playtest.

| Field | Function |
|---|---|
| Mode | **Linear** uses a start and end distance. **Exponential** and **Exponential Squared** use density. At the same density, Exponential Squared generally leaves the foreground clearer and obscures distant objects more quickly. |
| Color | The color distant surfaces blend into. |
| Start distance | In Linear mode, the distance from the camera where fog starts to appear. |
| End distance | In Linear mode, the distance where fog reaches full strength. Keep it greater than **Start distance**. Both distances are in level units, up to 100,000. |
| Density | In either exponential mode, how quickly the fog thickens with distance. The range is 0 to 1. At 0 there is no visible fog. |

## Scripts

**+ Add Script** lists [Scene scripts](../Scripting/Attachments.md). If there are none, create a **Scene Script** in Assets first. A script attached here belongs to the scene, so you don't have to create an object just to run it.

Expand an attachment to see **Enabled** and the properties that script defines. The values you enter here apply to this attachment. **Reset Overrides** in its context menu restores the script's defaults. Drag the grip to reorder attachments. The trash button removes the attachment and leaves the script in Assets.

## Animate a level setting

Choose **Edit → Deselect All** and open **Animation**. The target should read **Scene**. Scene tracks can animate gravity, fog distances, colors, lighting strengths and individual effects. You still choose the fog mode and ambient light mode in Level Settings.

See the [animation property reference](properties.md) for the available fields. Use [Preview](editor.md#preview-timing) to inspect a change at a particular time.
