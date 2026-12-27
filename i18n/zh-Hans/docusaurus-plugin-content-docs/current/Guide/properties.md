# 动画属性

选择对象或材质，打开**动画**并添加属性节点。若想在一个片段中同时控制多个属性，可添加**关键帧**节点，再选择 **+ 添加属性**。要编辑场景动画，请取消对象和资源选择。

- **浮点数和向量**节点支持绝对值和增量。向量的所有分量一起变化。
- **布尔值**节点立即切换。布尔关键帧在下一帧到来前保持原值。
- **颜色**节点和关键帧使用绝对值。着色器图公开的颜色属性使用三个通道。

下表列出 0.5 的内置路径。要查找特定目标支持的属性，请用 [MCP 动画工具](../MCP/README.md)读取实际列表。某些字段只在特定目标上提供。资源引用保持固定，但可以为引用的材质制作动画。

## 对象

线条的位置、旋转和缩放均不可通过变换轨道修改。线条运动由玩法逻辑或录制的路径点决定。跟随相机从目标获取位置，不能为其位置或缩放制作动画。禁用对象会隐藏它，轨道仍可接收广播。

| 控件 | 属性路径 | 类型 |
|---|---|---|
| 位置 | `transform.localPosition` | 三维向量 |
| 旋转 | `transform.localEulerAngles` | 三维向量 |
| 缩放 | `transform.localScale` | 三维向量 |
| 启用 | `object.enabled` | 布尔值 |

## 相机

两类相机都能调整视野角。跟随距离、轴心偏移和平滑时间适用于跟随相机，可用单独的属性节点控制。需要变换关键帧时请使用[帧动画相机](keyframes.md)。

| 控件 | 属性路径 | 类型 |
|---|---|---|
| 视野角 | `camera.fov` | 浮点数 |
| 跟随距离 | `camera.distance` | 浮点数 |
| 轴心偏移 | `camera.pivotOffset` | 三维向量 |
| 平滑时间 | `camera.smoothTime` | 浮点数 |

## 光源

范围适用于点光源和聚光灯，聚光角度仅适用于聚光灯。

| 控件 | 属性路径 | 类型 |
|---|---|---|
| 颜色 | `light.color` | 颜色 |
| 强度 | `light.intensity` | 浮点数 |
| 范围 | `light.range` | 浮点数 |
| 聚光角度 | `light.spotAngle` | 浮点数 |
| 阴影 | `light.shadows` | 布尔值 |
| 阴影强度 | `light.shadowStrength` | 浮点数 |

## 水面

颜色控制 RGB，透明度通过不透明度调节。拖动时间轴查看[水面动画](water.md)时，波浪本身仍在运动。

| 控件 | 属性路径 | 类型 |
|---|---|---|
| 颜色 | `water.color` | 颜色 |
| 不透明度 | `water.opacity` | 浮点数 |
| 波高 | `water.height` | 浮点数 |
| 波长 | `water.length` | 浮点数 |
| 波速 | `water.speed` | 浮点数 |
| 方向 | `water.direction` | 浮点数 |
| 陡度 | `water.steepness` | 浮点数 |
| 反射 | `water.reflection` | 布尔值 |
| 反射强度 | `water.reflectivity` | 浮点数 |
| 折射 | `water.refraction` | 布尔值 |
| 扭曲 | `water.distortion` | 浮点数 |

## 材质

在资源中选中材质。共用同一材质的对象会一起变化。公开图参数的路径是 `material.graph/<graphId>/<propertyId>`。可为浮点数、二维至四维向量、颜色和 HDR 颜色制作动画，纹理输入保持固定。[制作发光脉冲](materials.md)。

| 控件 | 属性路径 | 类型 |
|---|---|---|
| 颜色 | `material.albedo` | 颜色 |
| 自发光 | `material.emissionColor` | 颜色 |
| 金属度 | `material.metallic` | 浮点数 |
| 光滑度 | `material.smoothness` | 浮点数 |
| 法线强度 | `material.normalStrength` | 浮点数 |
| 透明度裁剪阈值 | `material.cutoff` | 浮点数 |

## 环境

取消对象和资源选择，选用符合当前雾效模式和环境光模式的属性。

| 控件 | 属性路径 | 类型 |
|---|---|---|
| 环境 / 重力 | `environment.gravity` | 浮点数 |
| 雾效 / 颜色 | `environment.fogColor` | 颜色 |
| 雾效 / 密度 | `environment.fogDensity` | 浮点数 |
| 雾效 / 起点 | `environment.fogStartDistance` | 浮点数 |
| 雾效 / 终点 | `environment.fogEndDistance` | 浮点数 |
| 环境光 / 颜色 | `environment.ambientColor` | 颜色 |
| 环境光 / 天空颜色 | `environment.ambientSkyColor` | 颜色 |
| 环境光 / 赤道颜色 | `environment.ambientEquatorColor` | 颜色 |
| 环境光 / 地面颜色 | `environment.ambientGroundColor` | 颜色 |
| 环境光 / 强度 | `environment.ambientStrength` | 浮点数 |
| 环境光 / 反射强度 | `environment.reflectionStrength` | 浮点数 |

## 后期处理

每个[后期处理效果](post-processing.md)只提供与自身类型相关的属性。`<id>` 代表效果实例的标识符，重新排序后不变。重复添加同一效果会得到不同的标识符。屏幕滤镜参数使用 `environment.post.<id>.graph/<graphId>/<propertyId>`。使用编辑器返回的完整路径可保留转义字符。

| 控件 | 属性路径 | 类型 |
|---|---|---|
| 启用 | `environment.post.<id>.enabled` | 布尔值 |
| 泛光 / 阈值 | `environment.post.<id>.bloomThreshold` | 浮点数 |
| 泛光 / 强度 | `environment.post.<id>.bloomIntensity` | 浮点数 |
| 泛光 / 扩散 | `environment.post.<id>.bloomScatter` | 浮点数 |
| 泛光 / 色调 | `environment.post.<id>.bloomTint` | 颜色 |
| 颜色调整 / 曝光 (EV) | `environment.post.<id>.exposure` | 浮点数 |
| 颜色调整 / 对比度 | `environment.post.<id>.contrast` | 浮点数 |
| 颜色调整 / 饱和度 | `environment.post.<id>.saturation` | 浮点数 |
| 颜色调整 / 色相偏移 | `environment.post.<id>.hue` | 浮点数 |
| 颜色调整 / 滤色 | `environment.post.<id>.filter` | 颜色 |
| 暗角 / 颜色 | `environment.post.<id>.vignetteColor` | 颜色 |
| 暗角 / 强度 | `environment.post.<id>.vignetteIntensity` | 浮点数 |
| 暗角 / 柔和度 | `environment.post.<id>.vignetteSoftness` | 浮点数 |
| 暗角 / 中心 X | `environment.post.<id>.centerX` | 浮点数 |
| 暗角 / 中心 Y | `environment.post.<id>.centerY` | 浮点数 |
| 镜头 / 色差 | `environment.post.<id>.aberration` | 浮点数 |
| 镜头 / 畸变 | `environment.post.<id>.distortion` | 浮点数 |
| 镜头 / 缩放 | `environment.post.<id>.lensScale` | 浮点数 |
| 屏幕淡化 / 颜色 | `environment.post.<id>.fadeColor` | 颜色 |
| 屏幕淡化 / 不透明度 | `environment.post.<id>.fade` | 浮点数 |

## 粒子系统

初始颜色、形状、速度倍率和大小倍率影响新粒子。运动和力也能影响存活中的粒子。详见[粒子模块](particles.md)。

| 控件 | 属性路径 | 类型 |
|---|---|---|
| 发射速率 | `particles.emissionRate` | 浮点数 |
| 初始颜色 | `particles.startColor` | 颜色 |
| 大小倍率 | `particles.sizeMultiplier` | 浮点数 |
| 速度倍率 | `particles.speedMultiplier` | 浮点数 |
| 速度向量 | `particles.velocity` | 三维向量 |
| 重力 | `particles.gravity` | 三维向量 |
| 阻力 | `particles.drag` | 浮点数 |
| 半径 | `particles.radius` | 浮点数 |
| 角度 | `particles.angle` | 浮点数 |
| 轨道速度 | `particles.orbital` | 三维向量 |
| 径向速度 | `particles.radial` | 浮点数 |
| 强度 | `particles.noiseStrength` | 浮点数 |
| 频率 | `particles.noiseFrequency` | 浮点数 |
| 影响强度 | `particles.fieldStrength` | 浮点数 |
| 距离倍数 | `particles.distanceMultiplier` | 浮点数 |
| 力的倍数 | `particles.forceMultiplier` | 浮点数 |

## 粒子力场

要让力场起作用，请在发射器的外部力模块中引用它。

| 控件 | 属性路径 | 类型 |
|---|---|---|
| 方向力 | `particlefield.direction` | 三维向量 |
| 引力 | `particlefield.pull` | 浮点数 |
| 旋转速度 | `particlefield.spin` | 浮点数 |
| 旋转吸引力 | `particlefield.vortex` | 浮点数 |
| 阻力 | `particlefield.drag` | 浮点数 |
| 终止范围 | `particlefield.range` | 浮点数 |
