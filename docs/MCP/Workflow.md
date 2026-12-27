# Introduction to agentic workflows

An agent can use tools in the running editor to inspect your level and act on a request. You can work in small steps, look at the results and decide which edits to keep.

## Ask a question first

Open a copy of [First Light](../Guide/Beginner/Pyramid.md) in DLFC. [Connect your client](Connection.md) and try this request.

> Inspect the current level. Which objects make the pyramid open? Show me the names of the sender, the receivers and the channel. Leave the level unchanged.

Check the reply against **Window → Broadcasts**. The **Open gate** Trigger sends `Open` to **Left half** and **Right half**. The **Finish** Trigger completes the level separately.

## Make one change you can see

> Change both opening animations to last two seconds. Keep the endpoints and triggers as they are. Make one edit per half and tell me which values changed.

Inspect the two **Broadcast** tracks, then run **Playtest** from zero. The halves should still be clear by the time you arrive. Use **Edit → Undo** twice to return to the original timing or save the result yourself.

## Choose your next step

- [Connect to DLFC](Connection.md) covers server setup and a read-only check.
- [Agent skills](Skills.md) give an agent reusable instructions about the editor.
- [Tool reference](Tools.md) lists the operations and their inputs for client developers and agents.
