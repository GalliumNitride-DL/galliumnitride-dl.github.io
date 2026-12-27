# Crown restores and script state

[Lua API](README.md) / [Creator guide](../README.md)

**A Crown restores game time. Your Lua instance keeps its memory.** Choose how each variable should behave before writing a checkpoint callback. For example, a lifetime attempt counter should persist. A combo might reset to zero. A score that counts turns along the surviving route should rewind.

## Retry, Jump or Restart?

| Operation | When it applies | What Lua observes |
|---|---|---|
| Retry | After an ordinary fatal collision with a usable active Crown. Respawn is manual. | `OnRespawn` with `reason == "Retry"`. |
| Jump | In the editor, choose any collected Crown with a valid destination, even after explicit failure. | `OnRespawn` with `reason == "Jump"`. No restore callback for an invalid choice. |
| Continue | Tap once after a restore. | `OnPlayerAction`, then `OnContinue`. No turn for this tap. |
| Restart | Start a fresh run. | Best-effort `OnUnload`, new instances, all `OnLoad` calls, then `OnRestart`. |

## Read the destination

`OnCheckpointPick` announces the pickup. A fixed Crown can use an earlier recorded sample. For a fixed time still ahead, the editor may temporarily offer the pickup sample. When the run reaches the fixed time, `OnCheckpointChanged` reports the new status. Check `pending`, `usedFallback` and `resumeTime` together.

| Field | Meaning |
|---|---|
| `pickupTime` | When the player actually collected the Crown. |
| `targetTime` | Configured fixed time or the pickup time for automatic timing. |
| `pending` | On collection or change, the final sample is still unavailable. A fallback can be usable in the meantime. |
| `usedFallback` | The editor is using a pickup sample in place of a missing fixed sample. |
| `manualLineData` | Manual Line data applies to this destination. A pickup fallback uses the sampled Lines. |
| `resumeTime` | Usable destination in level seconds. May be `nil` on a pending checkpoint event. Always available on `OnRespawn`. |
| `previousTime` | Only on restore. Time being left behind. |
| `cutSequence` | Only on restore. Last event sequence allowed to survive at this destination. |

**Use both boundaries.** Suppose two turns share time 12.5, one with sequence 41 and another with sequence 43. A Crown with `resumeTime = 12.5` and `cutSequence = 42` retains only the first. Keep a record if `record.time <= e.resumeTime and record.sequence <= e.cutSequence`. Use the original event's time and sequence when appending the record. [Try the complete turn counter](Examples.md).

## What changes on restore?

| State | Retry or Jump | Restart |
|---|---|---|
| Attempt | Increments before `OnRespawn` | 1 |
| Locals, globals, runtime `ctx.props` and random sequence | Preserved per attachment | Reinitialized |
| Line and clock | Restored from the destination, with manual Line overrides if configured | Run start |
| Collected items | Future pickups are discarded. The chosen Crown stays collected even if its time precedes pickup. | Fresh run |
| Triggers and cameras | Consumption and follow changes rebuilt from surviving events | Initial state |
| Animation | Game Start tracks resampled. Most recent surviving broadcast takes precedence. | Fresh evaluation |
| Script property writes to objects | Free-channel overrides can persist. An active animation owns the next sample. | Cleared |
| Pending actions and events | Abandoned work cleared. No historical callback replay. | Cleared |
| Particles | Persistent emitter timing is rebuilt. Old bursts are not replayed. | Initial state |
| Faulted attachment | Still disabled. A halted VM cannot restore. | Fresh instance |

After native restoration, DLFC delivers `OnRespawn`, applies script edits and checks contacts again before drawing the waiting frame. That callback can reset counters or reapply intended overrides. Gameplay commands return `false` there. Queue them in `OnContinue` if needed. Wait for a fresh tap. `Update` stays idle while waiting.

## A short test

1. Place a **Repeatable** Trigger before a Crown. Send a broadcast that starts a long animation. Send the same channel again after the Crown.
2. Jump back. The animation should resume at the elapsed time of the earlier send. The script should receive one restore callback and no repeated historical broadcast.
3. Continue and cross the second sender again. This is a new event. Restart and check that your private counter starts fresh.
