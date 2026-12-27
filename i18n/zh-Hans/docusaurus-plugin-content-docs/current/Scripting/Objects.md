# 对象与组件成员

[Lua API](README.md) / [创作指南](../README.md)

通过 `ctx.owner`、`ctx.props.runner` 等引用或 `ctx.scene:find(id)` 获取对象。将表中 `obj` 替换为该句柄。`R` 表示只读，`RW` 可在[允许修改的回调](Lifecycle.md)中写入，`?` 表示可能为 `nil`。缺少组件时返回 `nil`，访问已有组件上不可用的字段则可能报错。

脚本仅公开以下五组组件。动画路径或属性面板标签本身不会生成 Lua 成员。浮点数和向量分量必须有限，绝对值不超过 1,000,000，另有较小范围时以较小者为准。标量写入越界会报错。修改向量、旋转或颜色的分量后需整体赋回。

## 对象句柄

| 成员 | 类型 | 行为 |
|---|---|---|
| `obj.id` | `string R` | 稳定的对象 ID，适用于判断是否为同一对象。 |
| `obj.kind` | `string R` | 小写类型 ID。见下方列表。 |
| `obj.name` | `string R` | 显示名，可以重复。 |
| `obj.parent` | `Object? R` | 层级中的父对象。根对象没有父对象。 |
| `obj.isAlive` | `bool R` | 本次运行中有效的句柄为真。检查线条是否死亡应读取 `obj.line.dead`。 |
| `obj.enabled` | `bool RW` | 本地启用状态。隐藏对象时，已启用的脚本实例和动画轨道仍可运行。 |
| `obj.activeInHierarchy` | `bool R` | 包含所有上级对象影响的实际启用状态。 |
| `obj.collected` | `bool? R` | 当前是否已拾取。仅收集物组件可用。 |
| `obj.consumed` | `bool? R` | 触发器是否已被消耗。允许重复的触发器可再次触发。 |

类型 ID 有 `group`、`mesh`、`sprite`、`text`、`light`、`water`、`particlefield`、`particles`、`line`、`trigger`、`crown`、`crownicon`、`diamond`、`camera`（跟随相机）和 `keyframecamera`（帧动画相机）。

## 变换

相对父对象编辑时使用本地坐标。写入世界坐标时，父变换必须可逆。同一回调中避免用两套坐标修改同一个姿态，运行时会分别暂存本地与世界字段。

| 成员 | 类型 | 行为 |
|---|---|---|
| `obj.transform.localPosition` | `Vector3 RW` | 相对父对象的位置。运行中的线条会瞬移。跟随相机位置只读。 |
| `obj.transform.localEulerAngles` | `Vector3 RW` | 本地欧拉角，单位为度。线条朝向只读。 |
| `obj.transform.localRotation` | `Quaternion RW` | 与本地欧拉角表示同一朝向的四元数。线条上只读。 |
| `obj.transform.localScale` | `Vector3 RW` | 本地缩放。线条和跟随相机上只读。 |
| `obj.transform.worldPosition` | `Vector3 RW` | 世界绝对位置。运行中的线条会瞬移。跟随相机位置只读。 |
| `obj.transform.worldRotation` | `Quaternion RW` | 世界朝向。线条上只读。 |

写入线条位置要求 `ctx.player.canAct` 为真。如需排队移动，可使用 [teleport](Commands.md)，直接赋值会在回调提交时生效。帧动画相机支持完整变换。

## 线条

| 成员 | 类型 | 行为 |
|---|---|---|
| `obj.line.speed` | `number RW` | 每关卡秒 0–10,000 个世界单位。改变速度时保持运动连续。 |
| `obj.line.controllable` | `bool RW` | 允许输入转向。仍需满足接地与运行条件。 |
| `obj.line.nextWay` | `Vector3 RW` | 下次成功转向使用的本地欧拉角，单位为度。转向后与原本地朝向交换。 |
| `obj.line.grounded` | `bool R` | 最近一次接地检测的结果。 |
| `obj.line.dead` | `bool R` | 线条是否死亡。非致命死亡后关卡仍可继续。 |

## 相机

读取跟随参数前先检查 `obj.kind == "camera"`。本组中帧动画相机只提供 `fov`。

| 成员 | 类型 | 行为 |
|---|---|---|
| `obj.camera.fov` | `number RW` | 透视相机垂直视场角，1–179 度。两种相机均支持。 |
| `obj.camera.distance` | `number RW` | 跟随相机。沿相机视轴从支点向后偏移的距离。 |
| `obj.camera.followDistance` | `number RW` | `distance` 的别名。两者对应同一个值。 |
| `obj.camera.pivotOffset` | `Vector3 RW` | 跟随相机。在跟随点上叠加的世界坐标偏移。 |
| `obj.camera.smoothTime` | `number RW` | 跟随相机。跟随平滑时间，单位为秒，不能为负。 |

## 灯光

| 成员 | 类型 | 行为 |
|---|---|---|
| `obj.light.color` | `Color RW` | 灯光颜色。通道限制在 0–1。需要更亮时提高强度。 |
| `obj.light.intensity` | `number RW` | 非负的亮度倍率。 |
| `obj.light.range` | `number RW` | 点光源和聚光灯。至少 0.01 个世界单位。 |
| `obj.light.spotAngle` | `number RW` | 仅聚光灯。光锥角度，1–179 度。 |
| `obj.light.shadows` | `bool RW` | 在支持的情况下启用投影。 |
| `obj.light.shadowStrength` | `number RW` | 阴影强度，0–1。 |

## 粒子系统

这些值作用于当前发射器。倍率或形状设置即使有效，也可能要等相应模块启用或切换到适用形状后才可见。使用 `ctx.actions:emit(obj, count)` 排队爆发。粒子力场是另一种对象。

| 成员 | 类型 | 行为 |
|---|---|---|
| `obj.particles.emissionRate` | `number RW` | 0–2,000。按时间发射曲线的倍率。 |
| `obj.particles.distanceMultiplier` | `number RW` | 0–100。按距离发射的倍率。 |
| `obj.particles.startColor` | `Color RW` | 新粒子的初始染色。RGBA 限制在 0–1。 |
| `obj.particles.sizeMultiplier` | `number RW` | 0–100。新粒子的初始大小倍率。 |
| `obj.particles.speedMultiplier` | `number RW` | 0–100。新粒子的初始速度倍率。 |
| `obj.particles.radius` | `number RW` | 0–500。适用发射形状的半径。 |
| `obj.particles.angle` | `number RW` | 0–90 度。锥形发射角度。 |
| `obj.particles.velocity` | `Vector3 RW` | 线速度偏移，使用速度模块设定的空间，默认使用模拟空间。 |
| `obj.particles.orbital` | `Vector3 RW` | 绕各轴的轨道速度偏移。 |
| `obj.particles.radial` | `number RW` | −500 至 500。径向速度偏移。 |
| `obj.particles.gravity` | `Vector3 RW` | 叠加到粒子力上的世界空间加速度。 |
| `obj.particles.forceMultiplier` | `number RW` | −100 至 100。力曲线倍率，不影响重力。 |
| `obj.particles.drag` | `number RW` | 0–100。叠加到速度限制模块的阻力。 |
| `obj.particles.noiseStrength` | `number RW` | 0–100。已启用噪声曲线的强度倍率。 |
| `obj.particles.noiseFrequency` | `number RW` | 0–50。噪声模块的频率。 |
| `obj.particles.fieldStrength` | `number RW` | −10 至 10。外部力场的影响倍率。 |

## 当动画也在写入同一属性时

成功的回调会把修改提交到当前运行，后续回调可以读取。在同一回调中回读相同属性能看到暂存值。`activeInHierarchy` 等派生字段及其他坐标空间仍可能反映之前的姿态。

动画下一次写入某属性时会重新覆盖脚本值，包括保持的结束值。在属性未受动画控制时写入的脚本值不受其他通道影响，轨道释放该属性时也可恢复。制作脉冲时建议使用固定基准。持续对未受动画控制的属性做加法会累积。
