# Callbacks and delivery order

[Lua API](README.md) / [Creator guide](../README.md)

Return one Lua table. Its keys must be supported callback names, matching case exactly, and every value must be a Lua function. Define just the callbacks you need. Keep helpers and state in `local` variables outside the returned table. DLFC ignores callback return values.

## Who receives an event?

For each event, Scene scripts run first, followed by Object scripts in hierarchy order, parent before child. On each owner, drag attachments to choose their order. Disabled or faulted attachments are skipped. A hidden owner can still run script logic. Only `OnRender` checks the owner's visibility.

- **All** means all enabled, working instances with that callback. A Crown event can arrive even on an unrelated object. Check `e.crown.id` to filter it.
- **Line**, **Trigger** and **Diamond** include all Scene scripts plus the object scripts on the listed participants. Referencing a Line in a property does not subscribe an unrelated object to Line events.
- **Input** means an attachment with a matching Broadcast Input in either scope. One matching input suffices.

## Callback index

Each `e` includes `time` (event level seconds), `sequence` (event cursor) and `attempt` (starts at 1). An event can precede `ctx.time`. Use the fields listed for that event only. `?` means the value may be `nil`. `Update` and `OnRender` have different second arguments. [Checkpoint fields](Checkpoints.md) explain the time and sequence boundaries.

| Signature | Payload | Delivery and meaning |
|---|---|---|
| `OnLoad(ctx, e)` | `playtest:bool` | All. Handles and attachment properties are ready. Local Playtest sets `playtest` to true. Runs before the first tap, including on restart. |
| `OnRestart(ctx, e)` | `—` | All. Only on explicit restart. All new instances finish loading first. |
| `OnPlayerAction(ctx, e)` | `action:string, requestId:int, origin:string` | All. One accepted `Start`, `Continue` or `Turn` input. The origin is `Player`. A turn request can affect several Lines or none. |
| `OnGameStart(ctx, e)` | `—` | All. Follows the Start input and initial animation sample, before initial pickup checks. Earlier events do not replay when starting from Preview. |
| `OnLineTurn(ctx, e)` | `line:Line, origin:string, requestId:int?, buffered:bool, previousRotation:Vector3, rotation:Vector3, nextWay:Vector3` | Line. Successful turn. Origin is `Player`, `Trigger` or `Script`. Only player turns have a request ID. `buffered` marks a delayed turn. Both rotations are world Euler degrees. The *next* heading is local Euler degrees. |
| `OnEnterGround(ctx, e)` | `line:Line, position:Vector3` | Line. The movement ground probe changes to grounded. Position is in world space. |
| `OnExitGround(ctx, e)` | `line:Line, position:Vector3` | Line. The movement ground probe changes to airborne. Position is in world space. |
| `OnTeleport(ctx, e)` | `line:Line, previousPosition:Vector3, position:Vector3` | Line. Positions before and after a teleport in world space. A teleport refreshes the ground baseline without a landing event. |
| `OnLineDie(ctx, e)` | `line:Line, cause:string, fatal:bool` | Line. Cause is `Obstacle`, `Water`, `Air` or `Custom`. `fatal` says whether this death ends the run. Other Lines may survive a nonfatal death. |
| `OnTrigger(ctx, e)` | `trigger:Trigger, line:Line, activation:string` | Trigger and Line. Once per accepted `Enter`, `Turn` or `Exit` activation, even with an empty native action list. Native actions have already run by the callback. |
| `OnBroadcast(ctx, e)` | `channel:string, line:Line?, senderId:string, sender:Trigger?` | Input. A Trigger sends its object ID and handle. A script sends its attachment ID, normally with `sender == nil`. A script may omit the Line. |
| `OnDiamondPick(ctx, e)` | `diamond:Diamond, line:Line, count:int` | Diamond and Line. `count` is the resulting number of Diamonds. |
| `OnCheckpointPick(ctx, e)` | `crown:Crown, line:Line, count:int, pickupTime:number, targetTime:number, resumeTime:number?, pending:bool, usedFallback:bool, manualLineData:bool` | All. A Line collects a Crown. `count` is the resulting number of Crowns. A fixed destination may still be pending. |
| `OnCheckpointChanged(ctx, e)` | `crown:Crown, count:int, pickupTime:number, targetTime:number, resumeTime:number?, pending:bool, usedFallback:bool, manualLineData:bool` | All. A previously collected Crown reached its fixed sample time. Check `pending` and `resumeTime`. No second pickup or Line is implied. |
| `OnRespawn(ctx, e)` | `crown:Crown, reason:string, previousTime:number, pickupTime:number, targetTime:number, resumeTime:number, cutSequence:int, manualLineData:bool, usedFallback:bool` | All. Once after a successful `Retry` or `Jump` and before the first waiting frame. Adjust private history here. |
| `OnContinue(ctx, e)` | `—` | All. Follows an accepted Continue input after a restore. This tap does not turn the Line. |
| `OnPauseChanged(ctx, e)` | `paused:bool` | All. Effective clock pause or resume. Start, audio hold and waiting for Continue are separate states. |
| `OnFinish(ctx, e)` | `result:string, cause:string?` | All. First terminal result, `Failed` or `Completed`. The cause may be absent. A playtest may subsequently return to a Crown. |
| `Update(ctx, dt)` | `dt:number` | All. Once per advancing simulation step while actions are accepted. Use positive level seconds, already speed-scaled. No updates during a pause, wait or restore. |
| `OnRender(ctx, frame)` | `aspect:number, state:string` | All visible owners and Scene scripts. After resolving edits, including initialization and restore. Draw using the composed image's width divided by height and current phase. Cached drawings can be shown again without another call. |
| `OnUnload(ctx, e)` | `—` | All. Best-effort cleanup on exit or before restarting. Its sequence is zero. A halted VM may skip cleanup. |

## What can I change?

| Callbacks | World and writable fields | Actions | HUD |
|---|---|---|---|
| `OnLoad`, `OnRestart`, `OnRespawn` | Yes | Return `false` | No |
| `OnGameStart`, `OnContinue` | Yes | Queue for the next advancing step | No |
| `OnPauseChanged`, `OnFinish`, `OnUnload` | No | Error | No |
| `OnRender` | No | Error | Yes |
| All others | Yes | Queue if `ctx.player.canAct`, otherwise return `false` | No |

Changing Lua locals is always possible. Object-specific restrictions still apply, including the requirement that the Line is running before assigning its position.

## One advancing step

1. Native gameplay and animation produce events and sampled values. The runtime dispatches queued events, then `Update` if the run can advance.
2. Each successful callback commits its edits. Other callbacks see committed values. The runtime applies poses and drains queued actions once, in order.
3. The game checks pickups and delivers a second batch of events. Commands from this batch wait until the next advancing step. A broadcast cannot reenter Lua recursively.
4. The game applies remaining edits and prepares the HUD. A track started by a script broadcast shows its elapsed value on the next animation evaluation.

[Actions and drawing](Commands.md) / [Property conflicts](Objects.md) / [Failure behavior](Limits.md)
