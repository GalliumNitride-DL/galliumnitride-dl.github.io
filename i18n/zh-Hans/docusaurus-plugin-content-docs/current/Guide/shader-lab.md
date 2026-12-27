# Shader Lab 着色器实验室

打开 [Shader Lab](/samples/Shader%20Lab.dlfclevel)，将**相机预览**设为 **16:9**，开启**预览**，播放或拖动时间轴。关卡包已包含三个导入的模型和两张法线贴图。可以查看[展厅预览图](/samples/Shader%20Lab.png)，也可以下载[原始 FBX 文件](/samples/Shader%20Lab%20Sources.zip)单独测试导入。

![Shader Lab 中的铜浮雕、玻璃与光带](/samples/Shader%20Lab.png)

## 对比三件展品

点击**播放**后，星光开始闪烁。选择 **Celestial hall → Starlight**，查看盒形发射器的预热、两条大小曲线、颜色渐变和四帧星光贴图。仅拖动时间轴不会推进粒子模拟。

| 展品 | 操作和观察 |
|---|---|
| 左侧 **Copper relief** | 对比 **0 秒**、**2 秒**和 **6 秒**。第 2 秒时两层法线强度都降到零。打开 **Engraved copper**，查看如何将 UV1 细节贴图与材质的 UV0 法线贴图混合。 |
| 中间 **Tidal glass** | 透过玻璃观察发光核心。**Tide glass** 将顶点透明度、带动画的 Opacity 属性和随视角变化的边缘光结合起来。材质使用透明模式。 |
| 右侧 **Ribbon veil** | **Aurora scan** 用行进的波纹控制顶点位移、自发光和透明度。Visibility 轨道单独控制光带的淡入淡出。 |

## 观察相机缓冲区

在**关卡设置 → 后期处理**中开关 **Depth veil**，观察远处立柱的变化。启用 **Contour scan** 可描出深度突变的轮廓，启用 **Normal survey** 可查看世界空间法线。后两项默认关闭。Normal survey 强度调到最大时会覆盖之前的效果。只有不透明表面写入相机深度和法线，因此在该视图中看不到玻璃和光带。

可以跟随[四个着色器实例](../ShaderGraph/Examples.md)逐项重现效果，也可查看[相机覆盖范围](post-processing.md)对深度读取的影响。
