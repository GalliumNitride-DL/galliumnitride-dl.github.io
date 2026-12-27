# DLFC Lua API

[Creator guide](../README.md)

**Alpha 0.5 / Level schema 16 / MoonSharp 2.0**

Write logic for a local playtest. A script asset supplies source code and default properties. Each attachment gets a private instance. Return a table of named Lua functions. A Scene script observes the level. An Object script can also work directly with its owner. A Trigger script is an Object script restricted to Triggers.

**Start with [the first project](../Scripting.md)** to wire a Trigger to a bridge, or paste one of [three complete examples](Examples.md) into a blank Scene script. **Check scripts you receive before approving them.** Validation and Preview leave Lua idle.

| Look up | What you will find |
|---|---|
| [Callbacks and delivery order](Lifecycle.md) | All 21 callbacks, recipients, payload fields and write permissions. |
| [Context and properties](Context.md) | `ctx`, the level clock, scene queries, player input and all 11 property types. |
| [Object and component members](Objects.md) | Handles, transforms, Lines, cameras, lights, particle systems and animation conflicts. |
| [Actions and HUD](Commands.md) | Queue gameplay actions, broadcast a channel and draw on the composed camera image. |
| [Helpers and value types](Helpers.md) | Available Lua functions, math, strings, vectors, quaternions and colors. |
| [Crown restores](Checkpoints.md) | What survives Retry, how to rewind history and how Restart differs. |
| [Limits and diagnostics](Limits.md) | Validation, local approval, language restrictions, budgets and error recovery. |
| [Script Lab](ScriptLab.md) | A sample level with a relay, lights, particles, HUD and a Crown rewind test. |

### Find a member quickly

Search within a page using the exact English identifier. For example, follow [`OnLineTurn`](Lifecycle.md) to count successful turns, [`ctx.actions:requestTurn`](Commands.md) to request a turn, or [`obj.line.nextWay`](Objects.md) to change the next direction. A request and a completed turn are separate events.
