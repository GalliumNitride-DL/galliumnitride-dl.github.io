# MCP

Remember the two halves of the [ending pyramid](../Guide/Beginner/Pyramid.md)? Suppose you've opened someone else's level and would like to know which Trigger makes their pyramid open. You can look it up in **Window → Broadcasts**, or you can ask an AI agent to look through the level for you.

**Model Context Protocol (MCP)** lets the agent's app communicate with the running editor. The agent can inspect and edit the level you have open. You decide which level to open, when to save it and whether to approve scripts for Playtest.

| Task | Page |
|---|---|
| Trace the ending pyramid in the beginner level | [Introduction to agentic workflows](Workflow.md) |
| Connect an agent and verify the level | [Connect to DLFC](Connection.md) |
| Give the agent instructions for a specific task | [Agent skills](Skills.md) |
| Look up an operation, argument or error | [Tool reference](Tools.md) |

## Connect

Open **Preferences → MCP → Start Server**, then follow [the connection steps](Connection.md). This listener accepts local clients without a token. Stop it between sessions.

## Your first agent workflow

If you built the beginner level, [trace the broadcast that opens the pyramid](Workflow.md). For a read-only exercise with an unfamiliar level, open a copy of [Shader Lab](../Guide/shader-lab.md) and try this request.

> Inspect the current level without editing, playing it or moving the view. Which shader graph supplies the glass material on the center exhibit? Tell me how you checked.

The agent should find **02  Tidal glass** in the material list and **02  Tide glass** in the graph list. Select the material in **Assets** and compare its **Shader** field. If the agent finds neither, check the name of the open level.

![Copper on the left, translucent glass in the center and glowing ribbons on the right](/samples/Shader%20Lab.png)

*The center exhibit has two names to look up. The material controls the instance, and the graph defines its wiring.*

## Optional agent skills

A skill packages instructions and reference data for a task. [Download the level skill](/downloads/dlfc-level.zip) or [compare all three skills](Skills.md). You can run either exercise without installing one.

## Tool reference

[Look up the tools](Tools.md) by task. The client can inspect the active document and revision before writing changes. A stale edit will be rejected if the document has changed.

## Examples

The [tested requests](Tools.md#examples) inspect a level, sample a broadcast track, validate a depth filter and rename a bridge. The last request changes the open level.

## Troubleshooting

If the client cannot connect, check [the local server](Connection.md#connection-problems). If a tool returns an error, see [the error table](Tools.md#troubleshooting).
