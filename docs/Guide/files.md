# Saving and sharing

We recommend saving your level as a **bundle**. This way, you only need one file (with the `.dlfclevel` extension) to open the level on another device or send it to someone else. You can continue editing a bundle just like any other level.

You can also save a level as a **folder**. In this case, keep the folder and its contents together. The editor has separate commands for opening a level folder and opening a bundle.

## File menu

**Save Level** writes to the folder or bundle you are currently working on. If you want to keep the original, choose a different destination before saving your changes.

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

The contents of the file picker depend on the command you used to open it. If you're looking for a `.dlfclevel` file and all you can see are folders, check that you chose **Open Bundle**.

<!-- Screenshot
ID: file-picker-bundle
Subject: Open Bundle
Show: The current path, parent folder button and a selected .dlfclevel file. Use a sample level and a path with no personal information.
-->

| Control | Effect |
|---|---|
| Path | Shows the current folder. On desktop you can type a folder path to jump to it. |
| Up | Goes to the parent folder. On Android the in-app browser stops at the app’s storage root. |
| File list | Shows folders and files compatible with this operation. A file that appears in another dialog may be filtered out here. |
| Name | Sets the name when saving. A bundle uses the `.dlfclevel` extension. |
| Device Files | Where available on Android, opens the system file picker to bring in a file from outside the app. |
| Confirmation button | Uses the selected file, folder or typed name for the operation shown in the title. |
| Cancel | Closes the picker without completing the operation. |

## Unsaved changes

An asterisk (*) next to the level name indicates that you have unsaved changes. If you try to close the level, the editor asks you what to do with them.

- **Save** saves your edits before continuing.
- **Discard** continues without saving your edits.
- **Cancel** leaves the current level open.

## Save as Bundle and Export Bundle {#save-and-share-a-bundle}

Both commands produce a `.dlfclevel` file. Which copy will you be editing afterwards?

- **Save as Bundle** switches you to the new bundle. Pressing **Ctrl+S** from now on will save to this file.
- **Export Bundle** gives you a copy to share. You continue working on the original, and any unsaved changes to it stay unsaved.

> If you still see an asterisk after exporting your level, this is why.

The bundle includes the level data, scripts, shader graphs, music and asset files registered with the level. Simply placing another file in the level folder won't include it in the bundle. Keep a separate copy of your original artwork. Anyone with the bundle can inspect its contents.

## Before sending a level

- Run [Level Checks](checks.md) and review missing assets, object references and unmatched broadcasts.
- Open a copy of the exported file to check its music, materials and cameras. Review any scripts before approving a local Playtest.
- On Android, export to device storage before clearing app data or uninstalling.

## Version compatibility

Keep a copy of the original before saving from a newer editor. If the editor reports that a file uses a newer format, open it with an editor that supports that format. Exporting a copy doesn’t convert it to an earlier version.
