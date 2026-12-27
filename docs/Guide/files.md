# Saving and sharing

Use an editable folder while working with several source files. A bundle keeps the editable level and registered media together in one file.

## Save and share a bundle

| File command | What happens |
|---|---|
| Save as Bundle | Creates a `.dlfclevel` file and makes it the destination for Save. |
| Export Bundle | Writes a copy of the current level and leaves the current save destination and unsaved indicator alone. |
| Open Bundle | Opens a private working copy. Save writes the changes back into the selected bundle. |
| Save As | Creates a regular editable folder with the level and media. |

A bundle includes the level, script sources, shader graphs, song and registered asset files. Extra files in the project folder stay behind. Keep your original artwork separately. The editor rebuilds the waveform as needed. Save after importing or replacing media. A bundle is a portable archive and anyone with a copy can inspect its contents.

## Before sending a level

1. Run **Level Settings → Level Checks**. Fix missing assets, object references and broadcasts without a matching endpoint.
2. Save, then export the bundle. Open a copy and check its song, materials and cameras. If it includes scripts, review the code before approving a local playtest.
3. For a folder project, include `level.json`, the `geometry` directory and all media folders. On Android, [export to device storage](touch.md#android-storage) before clearing app data.

## Version compatibility

DLFC 0.5 uses level schema 16 and bundle format 1. An older editor refuses a newer schema. If that happens, update the editor before opening the level. Starting with the next release, each editor will support at least its immediate predecessor. Use **Save As** or **Export Bundle** to keep a copy for the earlier editor.
