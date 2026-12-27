# Saving and sharing

A **bundle** is a single `.dlfclevel` file containing the level and its registered media. You can open it, edit it and save it again. A **level folder** keeps the working files together in a directory. The File menu has separate open commands for the two formats.

## File menu

| Command | What it opens or writes |
|---|---|
| New Level (Ctrl+N) | Starts a new level with the default scene settings and Sun. |
| Open Level (Ctrl+O) | Opens a level folder. Choose the folder containing the level. |
| Open Bundle | Opens a `.dlfclevel` file. The editor works from a private copy of its contents. Save updates the active bundle. See [Android storage](touch.md#android-storage) for device files. |
| Save Level (Ctrl+S) | Writes the current level to its active destination. Save an untitled level with **Save as Bundle** if you want to choose a single file from the outset. |
| Save Level As (Ctrl+Shift+S) | Creates a working folder under the chosen location and switches subsequent saves to that copy. |
| Save as Bundle | Writes a bundle and switches subsequent saves to it. |
| Export Bundle | Writes a separate snapshot, leaving the active save destination and unsaved indicator alone. |
| Reload from Disk (Ctrl+R) | Reopens the saved level at the current path. Available when that file exists. Any edits you choose to discard are lost. |
| Import Asset | Opens the [asset importer](assets.md). Save the level first so imported files have a destination. Use [Level Settings → Music](settings.md#music) for the soundtrack. |

## File picker

| Control | Effect |
|---|---|
| Path | Shows the current folder. On desktop you can type a folder path to jump to it. |
| Up | Goes to the parent folder. On Android the in-app browser stops at the app’s storage root. |
| File list | Shows folders and files compatible with this operation. A file that appears in another dialog may be filtered out here. |
| Name | Sets the name when saving. A bundle uses the `.dlfclevel` extension. |
| Device Files | Where available on Android, opens the system file picker to bring in a file from outside the app. |
| Confirmation button | Uses the selected file, folder or typed name for the operation shown in the title. |
| Cancel | Closes the picker without completing the operation. |

## Save and share a bundle

If you’re working on the original and want to send someone a copy, use **Export Bundle**. If you want to continue editing a new copy, use **Save as Bundle**. Check the name and destination before replacing a file.

Bundles contain the level data, script source, shader graphs, song and referenced asset files registered with the project. Loose files you happen to keep in a project directory stay behind. Keep your original artwork separately. Anyone with the bundle can inspect its contents.

An asterisk beside the level name means you have unsaved changes. In the save prompt, **Save** writes them before continuing, **Discard** continues without saving them, and **Cancel** leaves the current level open. Exporting a copy doesn’t clear that asterisk.

## Before sending a level

- Run [Level Checks](checks.md) and review missing assets, object references and unmatched broadcasts.
- Open a copy of the exported file to check its music, materials and cameras. Review any scripts before approving a local Playtest.
- On Android, export to device storage before clearing app data or uninstalling.

## Version compatibility

Keep a copy of the original before saving from a newer editor. If the editor reports that a file uses a newer format, open it with an editor that supports that format. Exporting a copy doesn’t convert it to an earlier version.
