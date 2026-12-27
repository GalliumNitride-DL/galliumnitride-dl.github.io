# Introduction to agentic workflows

An agent can use tools in the running editor to inspect your level and act on a request. You can work in small steps, look at the results and decide which edits to keep.

## Ask a question first

Open the level you made in [The Ending Pyramid](../Guide/Beginner/Pyramid.md). [Connect your client](Connection.md) and try this request.

> Inspect the current level. Which objects make the pyramid open? Show me the names of the sender, the receivers and the channel. Leave the level unchanged.

Check the reply against **Window → Broadcasts**. If you used the name `open` in the tutorial, you should see one Trigger sending `open` and both halves of the pyramid listening for it. The other Trigger ends the level.

## Make one change you can see

> Change both opening animations to last two seconds. Keep the endpoints and triggers as they are. Make one edit per half and tell me which values changed.

Inspect the two **Broadcast** tracks, then run **Playtest** from zero. Do the two halves still open in time for the Line to pass through? Use **Edit → Undo** twice to return to the original timing or save the result yourself.

## Choose your next step

- [Connect to DLFC](Connection.md) covers server setup and a read-only check.
- [Agent skills](Skills.md) give an agent reusable instructions about the editor.
- [Tool reference](Tools.md) lists the operations and their inputs for client developers and agents.
