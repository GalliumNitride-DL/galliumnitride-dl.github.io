# Connect to DLFC

Use the standalone DLFC editor and a client that supports **HTTP MCP** on the same computer. DLFC includes its own server. You can leave Unity closed.

## Start the server

1. Open a level in DLFC. Use a spare copy for your first session.
2. Open **Preferences → MCP** and choose **Start Server**. Check the address shown in the panel. The default port is **47119**.
3. Choose **Copy Client Configuration**. In your client, add an HTTP MCP server. Paste the copied address into its URL field. If it expects a JSON server entry, the default entry looks like this.

```json
{"url":"http://127.0.0.1:47119/mcp"}
```

<!-- Screenshot
ID: mcp-server-preferences
Subject: Connecting to the editor
Show: Show Preferences with the MCP server running and the port and Copy Client Configuration controls visible.
-->

The listener accepts local clients without a token. Software on this computer can request level data, script sources, screenshots and edits while it runs. Start it only on a computer you trust. Your client may send results to its model provider. Check what you share before connecting.

## Verify the connection

Ask your agent to do just one thing.

> Call `editor_state`. Report the level name, unsaved state and selection. Make no changes.

Compare the name with the open level. An empty `document` means the editor has no active level. The `dirty` flag tells you whether unsaved edits exist. A level can already have a save location and still contain unsaved changes.

Use [the Shader Lab exercise](README.md#your-first-agent-workflow) when you're ready to try an edit. You retain control of opening and saving files. Review any scripts and approve them locally before a scripted playtest.

## Connection problems

| Symptom | Check |
|---|---|
| Server fails to start | Read the message in Preferences. If the port is busy, stop the server, select a free port, start again and copy the new configuration. |
| Client cannot find tools | Use the exact address from DLFC, including `127.0.0.1`, the port and `/mcp`. Check that the client runs on this machine and uses HTTP. |
| Browser reports an error | A browser address bar sends a different kind of request. Connect through the client and ask it to call `editor_state`. |
| A tool returns an error | Read the [tool troubleshooting table](Tools.md#troubleshooting). For a document conflict, check which level is active before continuing. |

Finish with **Preferences → MCP → Stop Server**. This ends the connection without saving your level.
