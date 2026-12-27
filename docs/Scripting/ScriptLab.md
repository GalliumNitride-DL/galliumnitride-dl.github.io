# Script Lab

[Download Script Lab](/samples/Script%20Lab.dlfclevel) | [Scripting reference](README.md)

Guide a signal across a suspended causeway. The golden Line takes four corners automatically. Each turquoise relay sends a pulse. The third pulse raises a bridge ahead of the Line. The complete trip takes about 14 seconds and uses no external media.

![Three relay stations send pulses toward a bridge. The Crown comes after the second pulse and the third pulse raises the bridge.](/media/lua/relay.svg)

*Follow the signal from the three relays to the bridge. Returning to Halfway Crown leaves two pulses in the counter.*

## Run it

1. Choose **File → Open Bundle** and open `Script Lab.dlfclevel`. Keep **Preview** off so the run starts at zero.
2. In **Assets → Scripts**, open the four scripts and review them. **Validate** checks syntax without running them. Start **Playtest** and approve local execution only if you trust the code.
3. Click the play area or press **Space** once. Watch the turquoise bars and the two counters in the upper left. Native Trigger actions handle the turns. You can leave the controls alone.
4. At **Level complete**, open **Collections**. Choose **Respawn** beside **Halfway Crown**. Check the readout before continuing, then click or press **Space** to cross the bridge again.

| Moment | Pulses | Turns | Diamonds | Bridge |
|---|---:|---:|---:|---|
| Start | 0 | 0 | 0 | Lowered |
| Halfway Crown | 2 | 1 | 1 | Lowered |
| Finish | 3 | 4 | 3 | Raised |
| Waiting after respawn | 2 | 1 | 1 | Lowered |
| Finish again | 3 | 4 | 3 | Raised |

**Restart** resets both counters. If the bars stay empty, confirm you started an approved playtest. Timeline scrubbing never runs Lua. Check **Diagnostics** for a missing reference or a script error.

## Trace the signal

![SendPulse in the Script editor with Runner and Send pulse in the sidebar](/media/lua/send-pulse.png)

*Select Attachments (3) to find the three relays that share SendPulse. The Runner field identifies which Line can send the pulse.*

| Script | Where to look | What to follow |
|---|---|---|
| [SendPulse](/samples/ScriptLab/SendPulse.lua) | **01 Pulse relays → Station 1 → Relay 1** | The same script is attached to all three Triggers. Each accepted entry from Runner queues `Relay.Pulse`. |
| [SignalBoard](/samples/ScriptLab/SignalBoard.lua) | **Level Settings → Scripts** | A Scene attachment receives `Relay.Pulse`, counts turns and draws the HUD. At the threshold it sends `Bridge.Open` to the animation on **02 Lift bridge**. Inspect both channels in **Window → Broadcasts**. |
| [Beacon](/samples/ScriptLab/Beacon.lua) | **Station 1 → Pulse light 1** | A sine wave sets point light intensity from `ctx.time`. The same calculation runs on load, each advancing step and immediately after a jump. |
| [Starburst](/samples/ScriptLab/Starburst.lua) | **03 Collections → Diamond 1** | The **Sparkles** override gives each Diamond its own emitter. The burst is queued on pickup. |

The first broadcast reaches SignalBoard after the action queue has been flushed for that step. A broadcast it queues in response waits for the next advancing step. The bridge has plenty of time to rise before the Line arrives.

## Experiment on a copy

- **Move the lift earlier.** Set **Pulses required** to **2** on SignalBoard in Level Settings. The animation now starts before the Crown. After respawn it resumes at the Crown's point in the animation. The HUD still counts all three relays.
- **Change one burst.** Set **Particles** to **96** on Diamond 2. Compare the burst on the bridge with the diamonds on either side. The script default stays at 32.
- **Inspect the rewind.** In SignalBoard, compare `rewind` with `OnRespawn`. The Lua tables survive a jump. The script keeps an entry only if its time and sequence are both within the restored history. This lets the third relay reach the threshold again.

Changing a script or its attachment settings requires another local review before playtest.
