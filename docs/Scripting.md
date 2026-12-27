# Scripting

Raise a small cube every time the Line turns. You’ll use a **Scene Script** to listen for successful turns, then give it a reference to the cube it should move. The script runs in a locally approved **Playtest**. Scrubbing the Timeline leaves it idle.

![A Line changes direction twice. The marker rises one unit per turn and returns to its initial height on respawn.](/media/lua/marker.svg)

*Each turn adds one unit of height. This example deliberately starts the count over at a Crown.*

## Make a marker

1. Open a playable level with one Line, a floor and a camera. Turn **Preview** off to start at the beginning.
2. Choose **Create → Mesh**. Name the cube **Marker** and set **Collision** to **None**.
3. Move Marker next to the Line, just above the floor. Use **Camera Preview** to check that there's space above it. Leave its Position free of animation.

## Create the script

1. In **Assets**, choose **+ → Create → Script → Scene Script**. Open **Edit Script** in its Inspector if the code editor is closed.
2. In the sidebar, choose **Script Properties → + → Object**. Expand this property and set **Label** to `Marker` and **Key** to `marker`. Check **Required**. The label appears in the editor. Lua uses the lowercase key.
3. Replace the entire source with the following code.

```lua
local start
return {
    OnLoad = function(ctx, e)
        start = ctx.props.marker.transform.worldPosition
    end,
    OnLineTurn = function(ctx, e)
        local pose = ctx.props.marker.transform
        pose.worldPosition = pose.worldPosition + Vector3(0, 1, 0)
    end,
    OnRespawn = function(ctx, e)
        ctx.props.marker.transform.worldPosition = start
    end,
}
```

DLFC calls each named function when its event happens. `OnLoad` saves Marker’s starting position. `OnLineTurn` adds one world unit along Y for a successful turn. A tap that starts the run or fails to turn the Line leaves Marker where it is.

## Connect and test

1. Click **Validate** to check the syntax. Return to **Level Settings → Scripts → + Add Script** and choose the new Scene script.
2. Expand the attachment, click the picker beside **Marker**, and choose the cube. This connects `ctx.props.marker` to the object. Save the level.
3. Start **Playtest**. Review the code and select **Run Scripts** only if you trust it. Start the Line and turn twice on the floor. Marker should rise twice.
4. Stop Playtest. Marker should be back where you placed it. Script edits to the running level leave the saved scene intact.

If nothing moves, open **Diagnostics** in the Script window. Check the property key, the assigned cube and the enabled attachment. A script attached only to Marker would miss the Line’s turns. A Scene script receives them across the level.

## Checkpoints and restart

If the level has a Crown, pick it up, turn again and choose **Respawn**. The game rewinds the Line, while the script keeps its local variables. `OnRespawn` uses the saved position to reset Marker immediately. The next tap continues the run.

To keep the height earned before the Crown, [track the surviving turns](Scripting/Examples.md#count-successful-turns-across-retries). To try scripts on individual objects, see [Attaching and reusing scripts](Scripting/Attachments.md). For the complete API, open the [Scripting Reference](Scripting/README.md).
