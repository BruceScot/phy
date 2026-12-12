# L143 Barut 的自场量子电动力学：不量子化电磁场，也不要真空涨落

| 字段 | 内容 |
|---|---|
| 类型 | 理论 |
| 状态 | 有争议 |
| 来源 | 边缘 |
| 适用范围 | 单个束缚电子与自身场、外场和边界的相互作用（Lamb 位移、自发辐射、$g-2$ 低阶、腔中效应、Casimir–Polder 力）；光场统计性质（反聚束、单光子计数）、多粒子纠缠和高阶辐射修正不在已演示的范围内 |
| 置信度 | 2 |
| 可参考性 | 5 |
| 标签 | 自场QED, Barut, 无二次量子化, 无真空涨落, 源场, Lamb位移, 自发辐射, 非线性薛定谔, 推迟, 边缘理论 |
| 方向 | 底层理论、真空结构 |
| 对象 | 场与势、原子与束缚态 |
| 用途 | 机制与模型、争议与开放 |
| 关联想法 | M001、M003 |
| 录入 | 2026-12-05 · 期刊信息已核实；各篇具体数值结果待核实 |

## 内容

A. O. Barut（科罗拉多大学）及合作者（J. P. Dowling、J. F. van Huele、Y. Salamin、J. Kraus、N. Ünal 等）在 1980–1990 年代于 *Phys. Rev. A* 等期刊发表了数十篇论文，提出"自场量子电动力学"（self-field QED）：

1. 出发点是经典的狄拉克–麦克斯韦耦合方程：电子用波函数 $\psi$ 描述，电磁场 $A_\mu$ 是 **经典场**，不做二次量子化。
2. 用格林函数把场解出，$A_\mu(x)=\int D(x-y)\,e\bar\psi\gamma_\mu\psi(y)\,d^4y$，再代回电子方程。于是电磁场被消去，得到一个只含 $\psi$ 的 **非线性、非局域** 作用量，其中包含电子与"自己过去的电流"的相互作用。Barut 把它概括为"物质直接与物质相互作用，包括与自身"。
3. 对这个方程做迭代，把自能项按束缚态展开，得到能级移动（实部）和衰减率（虚部）。据摘要，Barut 等 1992 年的相对论性 Lamb 位移计算"在第一阶迭代上与 Mohr 的量子化理论结果相同"，但重整化步骤更简单（[PRA 45, 7740](https://doi.org/10.1103/PhysRevA.45.7740)）。
4. 同一框架还被用于：自发辐射与爱因斯坦 A 系数（PRA 37, 2284, 1988）、腔中自发辐射（PRA 36, 649, 1987）、边界附近的 Lamb 位移与长程 Casimir–Polder 力（PRA 36, 2550, 1987）、$g-2$（PRA 38, 4405, 1988；Z. Naturf. 44A, 1051, 1989）、库仑场中的真空极化（PRD 41, 3822, 1990）。
5. 在诠释上，作者把真空看作 **空的**，不需要零点涨落；与此相对应的效应全部归为辐射反作用（自场）。

思想来源：E. T. Jaynes 1960–70 年代的"新经典辐射理论"（neoclassical theory）也试图不量子化场来解释自发辐射和 Lamb 位移；Barut 的版本更系统，并把非线性推到相对论情形（Jaynes 的具体文献本次未核对，待核实）。

## 依据与争议

- 支持：
  - 在单电子、一阶辐射修正的层面，自场与量子化场的结果一致，这与"源场解释和真空涨落解释等价"（L008）是同一件事的两面：在对称（Weyl）排序下 Lamb 位移可以全部归于辐射反作用。Dowling 后来专门写文讨论"多经典才算经典"（Found. Phys. 23, 895, 1993），即只有哪些效应真正需要场的量子化。
  - 论文发表在主流期刊，计算可检查；不属于"无法计算"的民间说法。
- 与已确立物理的冲突或空白：
  1. **光场统计**：光子反聚束（L037）、单光子探测器上的"一次只响一个"、亚泊松统计、Hong–Ou–Mandel 干涉，都要求场本身是量子的。只量子化电子、不量子化场的理论一般给不出这些结果。自场 QED 文献是否给出过反聚束的计算，本次未找到（待核实）。
  2. **非线性与多粒子**：消去场后方程对 $\psi$ 是非线性的。量子力学中的非线性修改往往与无超光速信号、纠缠的线性叠加冲突（Gisin、Polchinski 关于非线性量子力学的论证）；多电子情形下 $\psi$ 是位形空间函数，"自场"如何定义有歧义。
  3. **精度**：现代 Lamb 位移和电子 $g-2$ 的理论值包含两圈、三圈乃至五圈修正（L028、L029）。自场 QED 只在一阶迭代上演示了与标准 QED 一致，高阶是否也一致，未见系统证明（待核实）。
  4. Barut 1995 年去世后，这一方向基本无人继续，主流也没有系统反驳，属于"被搁置"而不是"被否定"。

## 可借鉴点

- **直接服务 M002（不认可虚光子、过程须有确定时间）**：自场 QED 是一个现成的、发表过的形式体系，里面没有虚光子，相互作用通过格林函数 $D(x-y)$ 连接电子在不同时刻的电流。可以拿来检验："Lamb 位移来自电子与自己过去的场相互作用"在时域里具体是多长的时间尺度？Barut–Blaive 1992 把氢原子当作"发射天线"、使用推迟辐射场（PRA 45, 2810），是这个问题的最佳切入点。注意：Barut 不同论文用的是推迟格林函数还是 Feynman 因果传播子，需逐篇核对（待核实），这正是 M002 关心的区别。
- **分界清单**：把 QED 的预言按"只需电子量子化、场经典即可得到"和"必须量子化场"分成两栏。前者（Lamb 位移一阶、自发辐射率、Casimir–Polder、Purcell 效应）是底层理论容易重现的部分；后者（反聚束、压缩光、光子数态）才是对底层理论的硬约束。这张清单可以直接并入 E20261203-01 的约束清单。
- **与 L006（SED）对照**：SED 保留经典零点场、丢掉辐射反作用的量子性；自场 QED 丢掉零点场、保留量子化的电子。两条"半经典"路线失败或成功的位置不同，可以定位"量子性到底要放在哪一侧"。
- **对 M003（真空是基础）的反面意见**：自场 QED 说明，至少在单电子低阶效应上，"真空有结构"并不是必需的假设——同样的数字可以由空真空加自作用得到。若项目要坚持"真空是基础"，需要找到只能由真空结构解释、而自场无法解释的现象（候选：动力学 Casimir 效应 L051、真空涨落直接测量 L014、类比霍金辐射 L055）。

## 参考文献

- A. O. Barut, J. F. van Huele, "QED based on self-energy: Lamb shift and spontaneous emission without field quantization", Phys. Rev. A 32, 3887 (1985)
- A. O. Barut, J. P. Dowling, "QED based on self-energy, without second quantization: The Lamb shift and long-range Casimir–Polder van der Waals forces near boundaries", Phys. Rev. A 36, 2550 (1987)
- A. O. Barut, J. P. Dowling, "QED based on self-energy: Spontaneous emission in cavities", Phys. Rev. A 36, 649 (1987)
- A. O. Barut, J. P. Dowling, J. F. van Huele, "QED based on self-fields, without second quantization: A nonrelativistic calculation of g−2", Phys. Rev. A 38, 4405 (1988)
- A. O. Barut, J. P. Dowling, "Interpretation of self-field quantum electrodynamics", Phys. Rev. A 43, 4060 (1991)
- A. O. Barut, B. Blaive, "Retarded radiation field and spontaneous emission for the hydrogen atom as an emitting antenna", Phys. Rev. A 45, 2810 (1992)
- A. O. Barut, J. Kraus, Y. Salamin, N. Ünal, "Relativistic theory of the Lamb shift in self-field quantum electrodynamics", Phys. Rev. A 45, 7740 (1992)
- J. P. Dowling, "Spontaneous Emission in Cavities: How Much More Classical Can You Get?", Found. Phys. 23, 895 (1993)
- 论文汇总页（含 PDF 链接，整理者立场偏向支持）：https://worrydream.com/refs/Barut_1991_-_Self-field_papers.html
