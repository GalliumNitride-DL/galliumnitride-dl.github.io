# Level Settings

Open **Window → Level Settings** to change the whole level. On touchscreens, tap the sliders in the upper left. The settings stay with the level when you share it.

| Section | Use it for |
|---|---|
| [Music](#music) | Import the track and inspect its timing |
| [Environment](#environment) | Adjust gravity and fog |
| [Lighting](lighting.md) | Choose a Sun, skybox, ambient colors and reflection strength |
| [Post-processing](post-processing.md) | Arrange effects on the combined camera image |
| [Scripts](../Scripting.md) | Attach logic that receives events across the scene |
| [Level Statistics and Level Checks](checks.md) | Inspect costs and locate broken connections |

![Level Settings beside the First Light course, with Sun and Sky assigned](/media/first-light/lighting.png)

*First Light uses the Sun object and the Sky asset for lighting. Import the soundtrack in Music at the top of the same panel.*

## Music

Save the level, then choose **Music → Import**. Select one MP3, Ogg Vorbis or WAV file. The track must be 2 seconds to 5 minutes long and no larger than 12 MiB. On Android, use **Device Files** to choose an external file.

The waveform appears in the Timeline. Start playback at zero and place a turn or animation against a recognizable sound. Use [half-speed playback](editor.md#preview-timing) to adjust a tight transition. The level can continue after the song ends. Use a [Level Complete action](triggers.md#action-reference) to finish the run.

**Replace** changes the song. **Clear** removes the track from the level. Keep the original outside the project and save a copy before replacing it. Check the timings of existing animations and waypoints against the new waveform.

## Environment

**Gravity** pulls the Line downward. A starting value of `9.81` is useful for testing. Raising gravity shortens the time a jumping Line stays airborne. Recheck landing positions and the first turn after a jump in Playtest.

Turn on **Fog** and choose a color close to the horizon. Use **Linear** to specify the distance where fog begins and the distance where it reaches full strength. Try `25` and `80` on a long road. **Exponential** and **Exponential Squared** use **Density** to control how quickly fog thickens.

The **Fog** button in the toolbar hides fog in the editing view. Use the setting here to change the level itself.

## Animate a level setting

Choose **Edit → Deselect All**, then open **Animation**. Add a **Game Start** track and choose an available setting in **Add Node**. For linear fog, animate the end distance from its original value toward a nearer point. Scrub with **Preview** on and inspect the result through **Camera Preview**. See the [list of animatable properties](properties.md).
