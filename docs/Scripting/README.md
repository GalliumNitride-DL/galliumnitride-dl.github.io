# Scripting Reference

Suppose you want an object to move every time the player turns. You could place a Trigger at each turn, but what if the player turns somewhere else?

With a script, you can respond to the turn itself. [Scripting](../Scripting.md) in the Manual shows how to do just that. If you'd like to see several scripts working together, have a look at [Script Lab](ScriptLab.md).

Scripts run during local Playtest with your approval.

**Alpha 0.5 / Level schema 16 / MoonSharp 2.0**

## Find a topic

| Section | Look here to… |
|---|---|
| [Scripting Mechanics](Mechanics.md) | Follow a callback from an event to a visible change. |
| [Context](Context.md) | Read the current time, scene, player input and attachment properties. |
| [Callbacks](Lifecycle.md) | Look up callback arguments, recipients and permissions. |
| [Objects and Members](Objects.md) | Find the fields available on a specific object and check which ones can change. |
| [Actions and Draw](Commands.md) | Queue gameplay commands or draw an overlay. |
| [Lua Helpers](Helpers.md) | Check available functions, math, vectors, rotations and colors. |

Search by the identifier from your code, including its capitalization when you copy it back into Lua. A **?** after a type means the result may be `nil`. After an argument name it marks an optional argument. **R** means read-only and **RW** means writable in a callback that permits changes.

## Before running a script

Review the source and attachments before granting permission. **Validate** checks syntax. **Playtest** asks for approval before running scripts. The editor's Preview leaves scripts idle. The [execution limits](Limits.md) give a script a budget but cannot prevent every freeze or crash.
