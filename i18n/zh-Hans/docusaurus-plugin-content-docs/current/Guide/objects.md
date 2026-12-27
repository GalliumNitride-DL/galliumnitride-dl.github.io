# 对象参考

从 **Create** 菜单创建对象，在 Hierarchy 中选中后，可在 Inspector 中编辑。本页概述各类型及主要控件；链接的指南提供具体操作。

多数对象共有 **Name**、**Enabled**、**Transform**（位置、旋转、缩放）和 **Scripts** 控件。各类型的专用控件不同。可动画化的属性见[动画属性](properties.md)。

## Empty
创建一个具有共有控件、但没有专用渲染或玩法控件的 Object。

## Mesh
为关卡提供几何体。未选择网格时，新 Mesh 使用普通立方体。Inspector 提供 **Mesh**、**Material** 和 **Collision** 控件；可见材质不会改变碰撞。参见[模型](models.md)和[材质](materials.md)。

## Sprite
显示 Sprite 资源。新对象选中 **None**，需选择资源才会显示。可调整 Tint、Flip X/Y、Sorting Order 和 Facing（Fixed、Billboard、Yaw Billboard）。

## Text
在关卡中显示文本。设置内容、字体、大小、样式和颜色，并调整对齐、换行、溢出、宽高、Sorting Order 和 Facing。新对象显示“Text”。

## Light
照亮场景。选择 Directional、Point 或 Spot，调整颜色、强度和阴影。Point 和 Spot 有范围，Spot 还可调整角度。

## Water
创建波浪水面。可调整颜色、透明度、波高、波长、速度、方向、陡峭度、反射、折射、尺寸和细分。参见[水](water.md)。

## Particle System
发射粒子以产生视觉效果。Main 控制播放、时长、模拟空间和数量上限；通过模块配置初始属性、发射和爆发、形状、运动、生命周期颜色及渲染。参见[粒子系统](particles.md)。

## Particle Force Field
定义影响已链接粒子系统的力场。可调整形状、范围、方向、重力、旋转、阻力和衰减。在发射器的 External Forces 模块中链接力场；只有已链接的力场生效。参见[粒子系统](particles.md)。

## Line
Line 是移动的玩家对象。Inspector 提供速度、下一方向、可控性、材质和路点等控件，可在运行时记录路点。参见[第一个关卡](start.md)。

## Trigger
定义激活时执行所配置动作的区域。设置形状、大小、激活方式和可重复性，再添加动作。新 Trigger 没有动作。动作菜单包括 Line Turn、Set Line Next Way、Line Jump、Set Line Speed、Set Line Controllable、Teleport、Play/Pause/Stop/Emit Particles、Camera Follow、Broadcast、Level Complete 和 Level Fail。Level Complete 的 Line 保留 None 时使用触发它的 Line。

## Crown
Crown 是带有自身激活区域的检查点，无需额外 Trigger。选择 Line、材质、旋转速度和区域，并配置重生时间及 Line 数据。可指定 Crown Icon 作为光环的可见目标。参见[皇冠和钻石](checkpoints.md)。

## Crown Icon
Crown 光环的可见目标。创建并放置它，然后将其指定到 Crown 的 **Crown Icon** 字段。它自己的 Inspector 显示通用对象控件。参见[皇冠和钻石](checkpoints.md)。

## Diamond
带有自身激活区域的收集物，无需额外 Trigger。选择 Line、材质、旋转速度和区域。拾取与重生行为参见[皇冠和钻石](checkpoints.md)。

## Follow Camera
跟随 Line 的相机。选择 **Follow Line**，或保留 None 以使用第一个 Line。可调节视野、裁剪、清除模式、距离、枢轴偏移和平滑时间。参见[第一个关卡](start.md)和[关键帧与相机](keyframes.md)。

## Keyframe Camera
可独立于 Line 放置以构图的相机。它提供深度、视野、裁剪和清除模式控件；可用关键帧动画化支持的属性。参见[关键帧与相机](keyframes.md)。
