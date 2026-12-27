# 三个可以直接运行的脚本

[Lua API](README.md) / [创作指南](../README.md)

以下三个示例都是完整的**场景**脚本，均可独立运行，无需自定义属性。在**资源**中创建空白场景脚本，使用一个代码块替换源码，然后在**关卡设置 → 脚本**中挂载。点击**检查语法**，审阅代码后再授权本机试玩。拖动预览时间轴不会执行 Lua。

## 确认加载顺序

```lua
return {
    OnLoad = function(ctx, e)
        ctx.log("Ready " .. tostring(ctx.attempt))
    end,
    OnRestart = function(ctx, e)
        ctx.log("Fresh script instance")
    end,
}
```

打开诊断面板。第一次加载时，无需点击开始，面板就会显示 `Ready 1`。重新开始会再次输出 `Ready 1`，然后输出 `Fresh script instance`。跳转到皇冠不会产生这两条消息。在皇冠处恢复效果应使用 `OnRespawn`。

## 显示当前钻石数

```lua
return {
    OnRender = function(ctx, frame)
        ctx.draw:text(0.04, 0.06, "Diamonds " .. tostring(ctx.scene.diamonds),
                      "#F2FAFF", 18)
    end,
}
```

查看相机预览左上角。刚开始时显示 `Diamonds 0`。拾取一颗钻石后，回到拾取前的皇冠。界面读取的是实时收集状态，因此计数会自动复原。

## 统计复活后仍有效的转向

```lua
local turns = {}

return {
    OnLineTurn = function(ctx, e)
        if #turns < 32 then
            turns[#turns + 1] = { time = e.time, sequence = e.sequence }
        end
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
    OnRender = function(ctx, frame)
        ctx.draw:text(0.04, 0.12, "Turns " .. tostring(#turns))
    end,
}
```

开始时显示 `Turns 0`。只使用一条线，在**拾取时**记录的皇冠之前转向两次，之后再转一次。跳回皇冠后应显示 `Turns 2`。继续时计数不变。这里统计所有线条和来源的成功转向，最多记录 32 次以限制回退开销。若只想统计某条线因玩家输入产生的转向，可在添加记录前判断 `e.origin == "Player"`，并核对所指定线条的 ID。

要试用触发器和广播输出，可以参考内置的[开桥示例](../Scripting.md)。另见[复活时哪些状态会保留](Checkpoints.md)。
