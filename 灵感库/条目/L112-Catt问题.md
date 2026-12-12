# L112 Catt 问题：传输线里的电荷从哪里来

| 字段 | 内容 |
|---|---|
| 类型 | 观点 |
| 状态 | 有争议 |
| 来源 | 民科 |
| 适用范围 | 传输线、电容器充放电中的电压阶跃（TEM 波）；Catt 将其推广为"电流不存在" |
| 置信度 | 1 |
| 可参考性 | 4 |
| 标签 | Catt, 传输线, TEM波, 能流, 坡印廷矢量, 电荷来源, 民科 |
| 方向 | 推迟与动量传递 |
| 对象 | 电荷、场与势 |
| 用途 | 争议与开放、方法与工具 |
| 关联想法 | M002 |
| 录入 | 2026-11-28 · 部分待核实（Catt 原始文章的具体论证） |

## 内容

英国电子工程师 Ivor Catt（1935–2025）从 1978 年起在《Wireless World》《Electronics World》等刊物发表文章（如 "Displacement current"、"The Two T.E.M. Signals"，1978；"Death of Electric Current"，1980），并出版《The Catt Anomaly》（2001）。

所谓"Catt 问题"（Catt anomaly / Catt question）大意是：一个电压阶跃沿双导体传输线以接近光速前进，阶跃前沿经过的地方，下导体表面立刻出现负电荷。这些电荷从哪里来？

- 不能来自上导体：两导体之间没有导电通路，位移电流不是真实电荷流动。
- 不能从后方沿导线流来：那样电子要以光速运动，而导体中电子的漂移速度极慢。

Catt 由此主张：传输线（以及充好电的电容器）中实际存在的只是以光速运动的"能流"（TEM 波，Heaviside 的"能量电流"），"电荷"和"电流"是派生概念甚至不存在；一个"静止"的充电电容器内部其实是来回反射的光速 TEM 波。

## 依据与争议

- Catt 的依据：传输线的阶跃响应确实由 TEM 波描述；能量沿导体间的介质（坡印廷矢量）流动，而不是在导线里（L086）。充电电容器可以分解为两列反向 TEM 波的叠加，这在数学上成立。
- 标准解答：电荷不需要以光速运动。导体中自由电子极多，前沿处每个电子只需移动极小距离，表面电荷密度就能达到 $\sigma=\varepsilon_0E$。"前沿以光速前进"是 **一种模式**（表面电荷与场的组合）以光速移动，而不是某个电子以光速移动，类似体育场人浪。Darney 在《Electronics World》（2020-11-20）的回答也走这条思路。
- 与已确立物理的冲突："电流不存在"与霍尔效应、电子荷质比测量、电解中的电荷计量、超导磁通量子化等直接冲突。Catt 的提问是好问题，结论则否定了大量直接测量。
- 主流物理期刊几乎没有正式回应，讨论主要在工程期刊和网络上（待核实是否有同行评审的回应）。

## 可借鉴点

- **与 M002 对照**：Catt 的"能流是首要的，电荷是派生的"恰好是"场携带并传递动量"图像的极端版本。可以用它来检验 Claude想法/输出/20261128-场如何传递动量.md 中的说法：在传输线前沿，动量和能量分别在哪里、以什么速度移动。
- 具体可算：理想双线传输线上的阶跃，写出前沿处的面电荷 $\sigma(z,t)$、面电流 $K=\sigma c$ 和单个电子位移 $\Delta z=\sigma/(n e)$。以铜（$n\approx8.5\times10^{28}\,\mathrm{m^{-3}}$）、1 V/mm 场强估算，$\Delta z$ 远小于原子间距。这是一个"模式速度 ≠ 载流子速度"的现成教学算例。
- 对 T01 两线圈模型：接收线圈中感应电流的"建立"同样是表面电荷重新分布的模式，可以直接借用 TEM 前沿图像来讨论"推迟时间"的定义。
- 启发：Catt 把"能量以光速来回反射"当作静态场的内部结构。这一图像与 M002"过程必须有确定时间"相容，可作为"静态场是动态平衡"的直观模型来讨论，但要注意它在静电学中只是数学分解，不是可观测的区分。

## 参考文献

- Ivor Catt，维基百科条目：https://en.wikipedia.org/wiki/Ivor_Catt
- I. Darney, "Updating Circuit Theory: Answering the Catt Question", Electronics World (2020-11-20)，https://www.electronicsworld.co.uk/updating-circuit-theory-answering-the-catt-question/30617/
- I. Catt, *The Catt Anomaly: Science Beyond the Crossroads* (2001)；"Death of Electric Current", Wireless World (1980)（原文待核实）
- A. Yakovlev（纽卡斯尔大学）对 Catt 能流观点的讨论博客：https://blogs.ncl.ac.uk/alexyakovlev/?p=471
