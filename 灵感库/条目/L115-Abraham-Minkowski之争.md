# L115 Abraham–Minkowski 之争：介质中光子的动量是多少

| 字段 | 内容 |
|---|---|
| 类型 | 理论 |
| 状态 | 部分证实 |
| 来源 | 交叉 |
| 适用范围 | 线性电介质中的光（光学、冷原子、光纤）；推广到一切"场 + 物质"体系中动量如何在两者之间划分 |
| 置信度 | 4 |
| 可参考性 | 5 |
| 标签 | 光子动量, Abraham, Minkowski, 介质, 动能动量, 正则动量, 动量守恒, 隐藏动量 |
| 方向 | 推迟与动量传递 |
| 对象 | 光子、介质与凝聚态 |
| 用途 | 争议与开放 |
| 关联想法 | M002、M003 |
| 录入 | 2026-11-29 · Barnett 2010 与 Campbell 2005 已核实；She 2008、Jones–Richards 1954、Ashkin–Dziedzic 1973 的卷页待核实 |

## 内容

折射率为 $n$ 的介质中，一个能量为 $\hbar\omega$ 的光子带多少动量？1908–1910 年给出了两个答案：

- **Minkowski**：$p_M = n\hbar\omega/c$，动量随 $n$ 增大，对应电磁动量密度 $\mathbf D\times\mathbf B$；
- **Abraham**：$p_A = \hbar\omega/(nc)$，动量随 $n$ 减小，对应 $\mathbf E\times\mathbf H/c^2$。

两者相差的部分叫"Abraham 力"项，作用在介质上。一百年里两边各有实验支持（已确立）：

- 支持 Minkowski：Ketterle、Pritchard 组（Campbell 等 2005）在稀薄原子气体（玻色–爱因斯坦凝聚）中用光栅干涉仪测光子反冲频率，原子吸收光子得到的反冲动量是 $n\hbar k$；更早有 Jones–Richards（1954）液体中镜面受到的光压、Ashkin–Dziedzic（1973）激光照射液面隆起（卷页待核实）。
- 支持 Abraham：佘卫龙等（中山大学，2008）观察到光从细石英丝末端射出时，丝向后反冲（PRL，卷页待核实）。

Barnett（PRL 104, 070401, 2010）给出目前接受度最高的解释：两个动量都正确，只是含义不同。Abraham 动量是 **动能动量**（与光脉冲能量中心的运动相联系，类似质量乘速度）；Minkowski 动量是 **正则动量**（$h$ 除以介质中的波长，与平移对称性相联系）。在真空中两者一致，在介质中不一致。实验测到哪一个，取决于测量手段对应的是"整体位移"还是"相位/波长"。Barnett 本人也说，大自然为什么需要两个动量，还不清楚（据 Physics World 报道）。

## 依据与争议

- 支持：Barnett 方案把两类实验都解释了；总动量（场 + 介质）守恒在各种表述中都成立，分歧只在于如何把它拆成"场的"和"物质的"两部分。
- 反对或存疑：Barnett 的文章有正式商榷（arXiv:1202.2575 等）；对于色散、吸收介质和非平衡情形，划分方式仍有讨论；"光子在介质中"本身是一个准粒子（极化激元）概念，不是真空中的光子。

## 可借鉴点

- **直接用于 T01 两线圈问题**：库中"近场中两线圈的动量守恒"已经用到隐藏动量。Abraham–Minkowski 之争说明，**场动量与物质动量的划分不是唯一的**，只有总量有确定意义。T01 中讨论"动量在什么时候、通过什么传递"时，应先写清用的是哪种动量密度（$\mathbf E\times\mathbf H/c^2$ 还是 $\mathbf D\times\mathbf B$），再讨论时间。可以在 T01 的数值计算里分别画出两种划分下"场中动量"随时间的曲线：如果两者的到达时间相同，说明推迟时间是规范和划分无关的；如果不同，就要找出哪一个是可观测的。
- **与 M002 的关系**：作者要求"过程必须有确定的时间"。这里给出一个提醒：时间应附着在可观测量上（例如线圈受力的起始时刻），而不是附着在"某一份动量在场中"这种依赖划分的描述上。
- **可观测量**：Campbell 实验的思路——用干涉仪测反冲频率随 $n$ 的变化——是区分正则动量与动能动量的现成方法，可类比到"电子在结构化环境中吸收光子的反冲"（光电子发射方向的动量平衡）。
- **对底层理论的启发**：一个底层理论若给"光子"赋予实在的粒子图像，就必须回答介质中它带哪个动量；把动量作为场的整体属性、只在交换时确定，更容易同时容纳两类实验。

## 参考文献

- S. M. Barnett, "Resolution of the Abraham–Minkowski dilemma", Phys. Rev. Lett. 104, 070401 (2010)
- Physics World, "Both answers correct in century-old optics dilemma"（2010-02-26），https://physicsworld.com/a/both-answers-correct-in-century-old-optics-dilemma/
- G. K. Campbell et al., "Photon recoil momentum in dispersive media", Phys. Rev. Lett. 94, 170403 (2005)，arXiv:cond-mat/0502014
- W. She, J. Yu, R. Feng, "Observation of a push force on the end face of a nanometer silica filament exerted by outgoing light", Phys. Rev. Lett. (2008)（卷页待核实）
- 对 Barnett 方案的商榷：arXiv:1202.2575
