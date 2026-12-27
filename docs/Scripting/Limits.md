# Validation, budgets and diagnostics

[Lua API](README.md) / [Creator guide](../README.md)

**Review code before approving it.** Local Playtest can execute scripted levels. Opening a level, selecting an asset, checking a level or scrubbing Preview leaves Lua idle. The restricted environment still has no hard memory limit or wall-clock timeout. A script can freeze or crash the application.

## Which check caught the problem?

| Stage | What to check |
|---|---|
| Level Checks | Enabled attachments, compatible owners, unique keys, required references and declared channel endpoints. No source execution or syntax pass. |
| Validate | Parses the selected draft. A valid Lua file can still return the wrong table or access an unavailable component. |
| Starting Playtest | Checks the active setup. With local approval, compiles enabled assets and runs top-level code per attachment. Invalid startup tables prevent entry. |
| During Playtest | Check Diagnostics for the attachment, callback, message and source line when available. A new run clears the old runtime log. |

The approval belongs to this open document and its reviewed script content and bindings. Changing scripts, attachment order, enabled flags or property wiring may require approval again. Switching levels clears it. A shared level never grants its own approval. MCP cannot approve code.

Only the [listed helpers](Helpers.md) and public [context](Context.md) are available. There is no file or network I/O, module loader, dynamic code loader, OS access, debug library, coroutine API, raw table access, reflection, direct Unity API or access to another attachment's Lua state. Scripts cannot spawn or delete scene objects.

## Budgets for 0.5

| Resource | Limit | Scope |
|---|---|---|
| Lua source | 65,536 bytes | Each asset as UTF-8, no NUL. |
| Active source | 524,288 bytes | Distinct assets used by enabled attachments. |
| Enabled attachments | 128 | Whole level. One instance of each Scene script. |
| Script properties | 128 | Each asset. |
| Lua instructions | 10,000 | Each invocation, including top-level initialization. |
| Shared instructions | 200,000 | Each step. Each call charges at least one 500-instruction slice. |
| Host calls | 16,384 | Each step, including property access through proxies and helper calls. |
| Object writes | 256 | Each callback. Once 256 distinct object and path pairs are staged, further writes fail. |
| Queued actions | 256 | Per step and in the outstanding queue. |
| Events | 512 | Pending queue and delivered per step. One event can invoke many callbacks. |
| HUD primitives | 64 | One frame shared across attachments. |
| Logs | 20 | Each one-second real-time window across the run. Excess messages are suppressed. |
| Diagnostics | 128 | Most recent entries. Each message is truncated to 512 UTF-16 units. |

## If a callback fails

A Lua error during a callback discards that invocation's staged world writes, field changes, queued commands, drawings and logs. The failing attachment stops receiving callbacks for the rest of the run. Previous successful callbacks retain their effects. A Crown restore does not re-enable the attachment.

Four callback faults or exhaustion of a shared instruction, host-call, action or event budget halts the script runtime. End the playtest, correct the problem, validate and try again.

| Symptom | First check |
|---|---|
| Nothing happens in Preview | Start an approved local playtest. Make sure the attachment is enabled. |
| `Unknown property` | Match the key exactly, including case. Use the declared key even if the label differs. |
| `Unavailable property` | Verify the object's component and subtype. For example, a Keyframe Camera has no follow distance. |
| `This callback cannot modify the world.` | Move that assignment or command into a [writable callback](Lifecycle.md). |
| A broadcast reaches a track but misses a script | Declare a matching Broadcast Input on the receiving instance. Compare the effective values, including overrides. |
| `Callback instruction budget exceeded.` | Bound loops and stored history. Cache repeated lookups locally. Prefer event callbacks over polling in every frame. |
