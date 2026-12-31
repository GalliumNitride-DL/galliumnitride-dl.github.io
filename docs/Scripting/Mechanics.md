# Scripting Mechanics

A Script is an asset in your level. You can attach the same Script to several objects. When you approve scripts for a local Playtest, the editor runs a separate copy for each enabled attachment.

For example, if two Triggers use the same Script to count the number of times the Line has entered them, each Trigger keeps its own count.

If you're new to the editor, [create and attach your first script](../Scripting.md) before trying these exercises.

| Question | Exercise |
|---|---|
| [What starts my code?](Basics.md) | Make the Line jump after a successful turn. |
| [In what order does it run?](Order.md) | Compare input requests with actual turns in Diagnostics. |
| [How do I change a field?](Access.md) | Raise a Mesh relative to its parent. |
| [How do I keep a script small?](Performance.md) | Count events without building a history. |
| [How do I share scripts?](Attachments.md) | Change the same bridge script independently on different Triggers. |
| [What if something fails?](Limits.md) | Identify the failing check and read the runtime budget. |

Use **one** example at a time. Each code block is a complete script. Create a blank asset of the specified type, replace its source and attach it to the indicated destination. Then validate, save and run Playtest. To compare more scripts, try the [standalone Scene examples](Examples.md) or [light, overlay and history exercises](Workshop.md).
