# Scripting in local playtests

[Creator guide](README.md) | [Lua API reference](Scripting/README.md) | [Script Lab](Scripting/ScriptLab.md) | [Checkpoint behavior](#checkpoints-and-restart)

This is the MoonSharp 2.0 prototype for level format 16. Scripts live in the level. **Run only code you trust.** Opening a level, browsing assets, checking the level and scrubbing the timeline leave Lua idle. **Validate** parses the selected source without executing it. **Playtest** asks for local approval before it runs any enabled attachment. Cancel leaves you in the editor.

Approval stays in this open document for the reviewed scripts and attachment settings. Editing source, defaults, references, attachment order or enabled flags changes that approval scope. Switching levels clears it. MCP cannot grant permission. Disable an attachment in its Scripts section to leave it out of playtest. An invisible owner can still run an enabled script.

## First project

1. Put a Line on a path through a Trigger. Set the Trigger to **Enter** and **Repeatable**. Create **Assets → + → Create → Script → Open Bridge (Trigger)**. Select your Trigger and choose **Inspector → Scripts → + Add Script → OpenBridge**. The Open Bridge example creates an output called `Bridge.Open`.
2. Assign **Runner** to the Line. For a quick first test, set **Visits required** to 1 on this attachment. The script asset keeps its original default of 3. Setting this to 3 requires three separate accepted entries.
3. Give a bridge object an animation track that listens for `Bridge.Open`. Add a Position node. Check the connection in **Window → Broadcasts**.
4. In **Window → Script**, select **Validate**. Review **Diagnostics**, then start Playtest and approve only after reviewing the source. Tap to start. The bridge moves after the Line enters. The example sends on every accepted visit at or above the threshold.
5. Attach the same script to a second Trigger. Each attachment has its own visit counter. Create **Turn Meter (Scene)** in Assets, attach it in **Level Settings → Scripts → + Add Script** and assign the Line. It draws a bar for up to eight successful turns. Try jumping back to a Crown.

An object asset can be reused on compatible owners. Each scene asset can be attached once per level. Attachment fields inherit the asset defaults until overridden. Keys such as `runner` are case-sensitive Lua identifiers. **Copy Accessor** copies `ctx.props.runner`. Update the source when renaming a key. The broadcast rename command edits declared channel values. It cannot update hard-coded Lua strings.

### Check an attachment override

Leave **Visits required** at 3 in the Script sidebar, then change the value to 5 on a Trigger in the Inspector. Playtest five separate entries into that repeatable Trigger. The fifth accepted entry sends the first broadcast. A second Trigger using the default still needs three entries. Reset the first attachment’s field to restore its default.

If the broadcast never arrives, click the missing Runner entry in **Diagnostics**, assign the Line in the Inspector and try again. Use **Attachments** above the source to return to the Trigger.

## Editing and reusing scripts

- **Assets → + → Create → Script** and the Script pane's **+** offer blank Object and Scene scripts followed by three examples. To change where an asset can run, select it in Assets and change **Target**. Remove incompatible attachments first. Scene callbacks receive events from the whole level and have no owner. Review code that uses `ctx.owner` or expects a Trigger before switching.
- Use **+ Add Script** to choose an existing compatible asset. Drag the grip to change execution order. Multiple selected objects can receive the same script. Edit, reorder or remove their attachments together when the lists contain the same scripts in the same order. Each instance retains its own values until you edit them.
- Expand **Script Properties** in the sidebar. Drag to reorder fields. Right-click a field for **Copy Accessor** or **Delete Property**. Reset overrides before deleting a property. Deleting a script asset also removes every attachment after confirmation. One undo restores the asset, order and overrides.
- While typing, **Ctrl+Z** undoes the latest burst of typing in this script. Use **Ctrl+Y** or **Ctrl+Shift+Z** to redo. A pause, a line break or a paste starts a separate step. When a different edit is next in history, use the main Edit menu. Playtest locks undo and redo and starts a fresh runtime log. Current configuration issues can still appear.

### Attachment menus and text size

Right-click the attachment header to open its menu. The button on the right removes the attachment. **Copy Attachment** saves a copy for this level. **Paste as New** inserts a separate instance after the selected one. Right-click the **Scripts** heading or the Add row to append a copy, including to an empty list. The script must support the destination.

**Paste as Values** works between attachments of the same script. It copies the enabled state and overrides while preserving the destination ID and order. **Change Script** keeps the slot and enabled state and starts with the new script's defaults. Undo restores the previous settings.

The percentage dropdown in the Script toolbar scales code and line numbers from 80% to 200%. This preference is local to your editor. Save the level to keep your embedded Lua source.

## Writing a script

Return a table of named functions. Top-level code sets up private state once per attachment, before any callbacks. This object script needs a Light owner and no fields.

```lua
local elapsed = 0
return {
    Update = function(ctx, dt)
        elapsed = elapsed + dt
        ctx.owner.light.intensity = 1 + 0.25 * math.sin(elapsed * 4)
    end,
    OnRespawn = function(ctx, e)
        elapsed = e.resumeTime - ctx.level.startTime
    end,
}
```

Use `ctx.time` instead of a timer for effects tied directly to level time. Preview starts use the selected timestamp. Earlier callbacks do not replay. Script variables, assignments and drawings never change the saved level.

### Context

| Member | Meaning |
| --- | --- |
| `ctx.time`, `ctx.attempt` | Current level seconds and attempt number, initially 1. A restore moves time to the destination and increments the attempt. |
| `ctx.owner`, `ctx.bindingId` | Owner object handle or `nil` for a scene script, and this attachment's ID. |
| `ctx.props.key` | Runtime field. Number, Integer, Boolean, Text, Vector3, Color and HDR Color values are writable. Object and Line references are handles or `nil`. References and both channel types keep their wiring. |
| `ctx.level.name`, `duration`, `startTime` | Level name, music length in seconds or 0, and run origin in level seconds. |
| `ctx.scene:find(id)` | Object by stable ID or `nil`. Names may repeat. |
| `ctx.scene.state` | `WaitingStart`, `WaitingContinue`, `WaitingAudio`, `Running`, `Paused`, `Failed` or `Completed`. |
| `ctx.scene.primaryCamera`, `crown` | Current primary camera and active Crown, each possibly `nil`. |
| `ctx.scene.crowns`, `diamonds` | Numbers currently collected. |
| `ctx.player.canAct`, `action`, `requestId` | Whether gameplay accepts actions, plus the latest dispatched input and its ID. |
| `ctx.log(value)` | Print a number, string, Boolean or `nil` to Diagnostics with attempt and level time. Use a period for this call. |

### Objects and properties

Read `id`, `kind`, `name`, `parent`, `isAlive` and `activeInHierarchy`. Assign `enabled` for local activation. A parent can still hide the subtree. Unavailable components return `nil`. Pickups expose `collected` and Triggers expose `consumed`. These are read-only.

| Component | Fields |
| --- | --- |
| `transform` | `localPosition`, `localEulerAngles` (degrees), `localRotation` (quaternion), `localScale`, `worldPosition` and `worldRotation` (quaternion). Assign a whole value. Use a nonsingular parent for world poses. |
| `line` | `speed` in units per level second, `controllable` and `nextWay` (local Euler degrees). Read `grounded` and `dead`. Position assignments while running teleport the Line. Facing and scale stay under gameplay control. |
| `camera` | `fov` in degrees. Follow Camera also has `distance` (alias `followDistance`), `pivotOffset` and `smoothTime`. It owns position and scale. Use Keyframe Camera for full transforms. |
| `light` | `intensity`, `color`, `shadows`, `shadowStrength`, `range` for local lights, `spotAngle` for spotlights. |
| `particles` | `emissionRate`, `distanceMultiplier`, `startColor`, `sizeMultiplier`, `speedMultiplier`, `radius`, `angle`, `velocity`, `orbital`, `radial`, `gravity`, `forceMultiplier`, `drag`, `noiseStrength`, `noiseFrequency` and `fieldStrength`. See [member ranges](Scripting/Objects.md). |

Read a vector, edit the copy and assign it back. Use `Vector3(x,y,z)`, `v.magnitude`, `v.normalized`, `+`, `-`, scalar `*` and `/`, `Vector3.dot(a,b)`, `Vector3.cross(a,b)` and `Vector3.lerp(a,b,t)`. Rotations use `Quaternion.euler(vector)` and `Quaternion.slerp(a,b,t)`. Colors use `Color(r,g,b,a)` with alpha defaulting to 1. Normal color channels use 0–1. Write finite numbers within the field's valid range. See [all value helpers](Scripting/Helpers.md).

Animation samples first. Successful assignments are visible to later callbacks in the same step. The last writer wins. A track writing that property replaces the override on the next sample, even during Hold. Values written while a property is free survive unrelated tracks and become visible again when a track releases it. For a steady pulse use a fixed base or an active track. Adding to an unanimated value every frame accumulates.

### Commands and drawing

Use a colon for action and drawing methods. The following calls use a Line handle `runner` and particle object `emitter`. Commands queue in order and return `true` when accepted. A queued turn still requires a playable Line and a valid turn window.

| Call | Effect |
| --- | --- |
| `ctx.actions:broadcast(ctx.props.open, runner)` | Send a declared Broadcast Output. The Line argument is optional. Only matching Broadcast Inputs receive the callback. Animation tracks listen by channel as usual. |
| `ctx.actions:requestTurn(runner)` | Request an ordinary turn with origin `Script`. |
| `ctx.actions:jump(runner, 5)` | Add 5 units per second to vertical velocity. |
| `ctx.actions:teleport(runner, Vector3(1,2,3))` | Move to an absolute world position and reset the movement anchor. |
| `ctx.actions:emit(emitter, 12)` | Emit a burst of 1–256 particles. |
| `ctx.actions:complete()`, `ctx.actions:fail()` | Finish the run. The first terminal result wins. Explicit failure still allows editor Crown navigation. |

Draw only inside `OnRender(ctx, frame)`. Use normalized coordinates from the top left of the composed image. `frame.aspect` is width divided by height. `frame.state` is the current phase. The overlay clips to the image and ignores pointer input. Drawing order follows call order. Colors accept a Color value or a hex string and default to white.

```lua
return {
    OnRender = function(ctx, frame)
        ctx.draw:rect(0.03, 0.04, 0.22, 0.06, "#142736")
        ctx.draw:line(0.03, 0.10, 0.25, 0.10, "#4ADCF4", 2)
        ctx.draw:text(0.04, 0.05, "Diamonds " .. ctx.scene.diamonds, "#FFFFFF", 16)
    end,
}
```

Rectangle arguments are x, y, width and height. Lines take two endpoints and optional thickness (1–16). Text takes x, y, up to 256 characters and optional size (8–64). The final two arguments for text and lines are color and size. The cached overlay is shared across cameras. Keep counters in simulation callbacks.

## Callback order

For exact signatures, event fields and write permissions, see the [callback index](Scripting/Lifecycle.md).

Use `function(ctx, e)` except for Update and OnRender. Events have `time`, `sequence` and `attempt`. An event can be older than `ctx.time`. Scene attachments run first, then objects in hierarchy order, then attachments in their saved order on each owner. Scene scripts see all subject events. Object scripts see events involving their own Line, Trigger or Diamond. All enabled attachments receive lifecycle, player and checkpoint callbacks. Broadcast delivery uses input channels in either scope.

| Callback | When and useful fields |
| --- | --- |
| `OnLoad`, `OnRestart` | Initialize after handles exist. `e.playtest` is true on load. An explicit restart runs all loads first, then restart callbacks on fresh instances. |
| `OnPlayerAction` | `action` is Start, Turn or Continue. `requestId` identifies one accepted input across Lines. |
| `OnGameStart` | Start accepted, before initial pickup checks. |
| `OnLineTurn` | An actual turn. `line`, `origin` (Player, Trigger or Script), optional `requestId`, `buffered`, previous and new world Euler angles `previousRotation` and `rotation`, local `nextWay`. |
| `OnEnterGround`, `OnExitGround` | A change in grounded state during movement, with `line` and world `position`. |
| `OnTeleport`, `OnLineDie` | Teleport gives `line`, `previousPosition` and `position`. Death gives `line`, `cause` and `fatal`, including nonfatal deaths. |
| `OnTrigger` | Once per accepted activation even with zero native actions. Read `trigger`, `line` and `activation`. |
| `OnBroadcast` | `channel`, optional `line` and `senderId`. For native sends `sender` is the Trigger. A script sender uses its attachment ID. |
| `OnDiamondPick` | `diamond`, `line`, resulting `count`. |
| `OnCheckpointPick`, `OnCheckpointChanged` | Crown pickup and later destination availability. Read `crown`, `pickupTime`, `targetTime`, `resumeTime`, `pending`, `usedFallback`, `manualLineData` and `count`. Pick also gives `line`. |
| `OnRespawn`, `OnContinue` | Once per successful restore, then once per accepted Continue. See below. |
| `OnPauseChanged` | Effective clock pause or resume. Read `paused`. Waiting for Start or Continue is separate. |
| `OnFinish` | First terminal `result` and optional `cause`. A failed playtest can still be restored. |
| `Update(ctx, dt)` | Once per advancing simulation step. `dt` is positive level seconds including speed scaling. |
| `OnRender(ctx, frame)` | Draw after resolving changes. Hidden owners skip drawing. |
| `OnUnload` | Best-effort cleanup on exit and before a fresh restart. |

Native actions and track evaluation precede queued event callbacks and Update. The engine commits assignments, flushes queued actions once, checks pickups and delivers resulting events before presentation. Commands from this second event batch wait for the next advancing step. A script broadcast starts its track at send time with the first visible sample on the next evaluation. A broadcast loop cannot recursively run Lua in the same call.

Load, restart and restore allow field initialization. Gameplay commands wait for Start or Continue and return false during initialization or restore. Commands requested in OnGameStart or OnContinue queue for the first advancing step. Pause, finish, drawing and unload are read-only for world and property writes. Lua locals can still change there.

## Checkpoints and restart

See [Crown restores](Scripting/Checkpoints.md) for a worked example with two events at the same timestamp.

**Retry keeps the same Lua instances. Restart creates new ones.** A rejected jump does nothing. A successful Retry or editor Jump cancels pending commands and discards the abandoned future. It restores the clock, Lines, collections, trigger consumption, cameras and animation starts. Earlier broadcasts resume at the correct elapsed time. No historical callback is sent again.

`OnRespawn` runs once after that restore and before the first **WaitingContinue** frame. It receives `crown`, `reason` (Retry or Jump), `previousTime`, `pickupTime`, `targetTime`, `resumeTime`, `cutSequence`, `attempt`, `manualLineData` and `usedFallback`. A fixed target may precede pickup. A future target can use the pickup as a temporary playtest fallback. Use the actual `resumeTime` and `cutSequence`. Changing the configured time alone does not rewrite Lua history.

- **Keep** a lifetime counter by leaving it untouched. Open Bridge remembers visits even when its earlier broadcast has been rewound.
- **Reset** a temporary combo by assigning `combo = 0` in OnRespawn.
- **Rewind** a history by retaining only entries within both limits. Equal timestamps can straddle the Crown. This is how the turn meter handles a second visit to the same instant.

```lua
local turns = {}
return {
    OnLineTurn = function(ctx, e)
        turns[#turns + 1] = { time = e.time, sequence = e.sequence }
    end,
    OnRespawn = function(ctx, e)
        local kept = {}
        for _, turn in ipairs(turns) do
            if turn.time <= e.resumeTime and turn.sequence <= e.cutSequence then
                kept[#kept + 1] = turn
            end
        end
        turns = kept
    end,
}
```

Private locals, runtime fields, random sequence and ordinary unanimated assignments survive. Native Line samples and restored tracks reconstruct the channels they own. Reapply any intentional override in OnRespawn. The engine refreshes contacts without inventing a pickup or turn. A fresh tap continues without turning. No Update runs during pause, audio hold, restore, waiting or after finish.

## Language and limits

MoonSharp runs a restricted Lua environment. Helpers include `assert`, `error`, `ipairs`, `type`, `tonumber`, `tostring`, `string.len/lower/upper` and `math.pi/sin/cos/tan/abs/sqrt/floor/ceil/rad/deg/min/max/clamp/lerp/smoothstep/random`. Trigonometry uses radians. Random returns a per-instance value in [0, 1). No file, network, OS, module loading, dynamic code loading, debug, raw table access, coroutines, Unity objects or reflection APIs are exposed. Runtime spawning, deletion and direct access to another instance's Lua state are outside this prototype.

| Budget | Limit |
| --- | --- |
| Active source | 64 KiB UTF-8 per asset, 512 KiB total |
| Attachments and fields | 128 enabled attachments, 128 fields per asset |
| Lua work | 10,000 instructions per call, 200,000 per step charged in 500-instruction slices |
| Host work | 16,384 host calls, 256 commands and 512 events per step, 256 distinct writes per callback |
| Output | 64 HUD commands per frame, 20 logs per second, 128 recent messages |

Invalid setup, syntax or initialization blocks entry. An ordinary callback error discards its staged edits, actions and drawing and disables that attachment for the run. Check Diagnostics for the source line when available. Other attachments keep running. Four callback failures or exhaustion of shared budgets halt the playtest. Restart after correcting the source. These limits provide **no hard heap or wall-clock isolation**. Avoid huge strings, deeply nested source and unbounded tables. This prototype is for trusted local testing.
