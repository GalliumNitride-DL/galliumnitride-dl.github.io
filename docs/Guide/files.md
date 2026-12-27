# Saving and sharing

Use **File → Save as Bundle** to keep your editable level and its registered media in one `.dlfclevel` file. Press **Ctrl+S** to update that file. To share a snapshot without changing the active file, use **Export Bundle**.

## Save and share a bundle

| File command | What happens |
|---|---|
| Save as Bundle | Creates a `.dlfclevel` file and makes it the destination for Save. |
| Export Bundle | Writes a copy of the current level and leaves the current save destination and unsaved indicator alone. |
| Open Bundle | Opens a private working copy. Save writes the changes back into the selected bundle. |
| Save Level As | Creates a regular editable folder with the level and media. |

A bundle includes the level, script sources, shader graphs, song and registered asset files. Extra files in the project folder stay behind. Keep your original artwork separately. The editor rebuilds the waveform as needed. Save after importing or replacing media. A bundle is a portable archive and anyone with a copy can inspect its contents.

## Before sending a level

1. Run **Level Settings → Level Checks**. Fix missing assets, object references and broadcasts without a matching endpoint.
2. Save, then export the bundle. Open a copy and check its song, materials and cameras. If it includes scripts, review the code before approving a local playtest.
3. On Android, [export to device storage](touch.md#android-storage) before clearing app data.

## Version compatibility

Keep a copy of the original bundle before editing it with a newer release. If the editor reports a newer level format, update the editor before opening the level. Exporting a copy does not convert it to an earlier version.
