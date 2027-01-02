# L218 "变化的磁场并不产生电场"：Jefimenko 的因果论与"电磁场互相激发"之争

| 字段 | 内容 |
|---|---|
| 类型 | 观点 |
| 状态 | 有争议 |
| 来源 | 边缘 |
| 适用范围 | 经典电动力学的诠释与教学：Maxwell 方程中 Faraday 定律和 Ampère–Maxwell 定律是否表达因果关系；Jefimenko（2004）及其后的物理教育文献。数学内容（推迟积分解）无争议，争议只在"什么是原因" |
| 置信度 | 3 |
| 可参考性 | 5 |
| 标签 | Jefimenko 方程, 因果性, 电磁感应, 位移电流, 推迟场, 自持电磁波, 初值问题, 边界条件, 场的独立性, 诠释 |
| 方向 | 推迟与动量传递、基础 |
| 对象 | 场与势、光子、电荷、时间 |
| 用途 | 争议与开放、图像与类比、方法与工具 |
| 关联想法 | M002、M003、M004 |
| 录入 | 2027-01-01 · 部分核实：Jefimenko 2004 题录、Kinsler 2019 预印本、Suárez 等预印本已读；Jefimenko 原文正文、Hill 2010 与 Savage 2012 正文未读，待核实 |

## 内容

1. **Jefimenko 的主张**（Eur. J. Phys. 25, 287, 2004，据题录与二手转述）：Maxwell 方程把 **同一时刻** 的量联系在一起，而原因必须先于结果，所以这些方程本身不能表达因果关系。真正的因果方程是它们的推迟解（即 Jefimenko 方程）：$(\mathbf r,t)$ 处的 $\mathbf E$ 和 $\mathbf B$ 都由推迟时刻 $t-R/c$ 的电荷密度、电流密度及其时间导数决定。由此得出：**"变化的磁场产生电场""变化的电场（位移电流）产生磁场"都不是因果关系**，$\mathbf E$ 和 $\mathbf B$ 是同一批源的共同结果，彼此并不产生。
2. **教育文献中的支持**：Suárez、Martí、Zuza、Guisasola（arXiv:2204.13479）认为场的唯一来源是电荷和电流密度，Faraday 定律与 Ampère–Maxwell 定律联系的是同时的量，"不能蕴含因果关系"；$\mathbf E$ 与 $\mathbf B$ 是同一实体的分量；真空中的位移电流 $\varepsilon_0\partial_t\mathbf E$ 不是磁场的源。
3. **另一派**：Kinsler（Eur. J. Phys. 32, 1687, 2011；2019 年关于 Faraday 定律的预印本 arXiv:1705.08406）主张从微分方程的 **时间演化形式** 看因果：$\partial_t\mathbf B=-\nabla\times\mathbf E$、$\partial_t\mathbf E=c^2\nabla\times\mathbf B-\mathbf J/\varepsilon_0$ 说明"此刻的空间旋度决定下一刻的变化"，这是局域的、逐步推进的因果。他同时指出常见写法 $\mathcal E=-\partial_t\Phi$ 也不表达所说的因果方向。Hill（Phys. Teach. 48, 410, 2010）、Savage（Phys. Teach. 50, 226, 2012）也参与了这场讨论（立场细节待核实）。
4. 教科书中常见的说法是电磁波靠"电场变化产生磁场、磁场变化又产生电场"自我维持、向前传播。这正是 Jefimenko 一派要否定的图像。

## 依据与争议

- 两种观点的数学内容完全等价：推迟积分解是 Maxwell 方程在"无入射场"边界条件下的解。分歧在 **图像层面**（原则第 4 条）。
- Claude 的判断（信心中高）：
  1. Jefimenko 方程 **依赖一个边界条件**：它假设过去无穷远没有源外进来的自由场（推迟条件，即只取特解、齐次解为零）。对一束早已脱离源的自由光脉冲，或一个给定初始场的空腔，在所考虑的区域和时间段内没有任何源，场的演化完全由初值经 Maxwell 方程决定。此时说"只有电荷是原因"，需要把原因一直追溯到很久以前、很远之外的源，这是一种选择而不是定理。Einstein 与 Ritz 1909 年关于推迟与超前解的争论、Wheeler–Feynman 吸收体理论（L068）讨论的正是这个选择。
  2. Kinsler 的时间演化形式给出的是 **局域** 因果，Jefimenko 给出的是 **源–场** 因果；前者适合描述已经存在的自由场如何演化，后者适合描述场从何而来。两者不矛盾。
  3. "$\mathbf E$ 与 $\mathbf B$ 互相产生"这句话作为 **因果断言** 确实站不住：在洛伦兹变换下两者互相混合，不可能一个是另一个的原因；但作为对自由波局域演化的 **描述**，它并没有错。

## 可借鉴点

1. **给 M002 的直接回应：经典推迟场已经让静态力"有确定的时间"。** 按 Jefimenko 方程，即使是静电库仑场，$(\mathbf r,t)$ 处的场也来自 $t-R/c$ 时刻的电荷；一个电荷被挪动后，远处受力在 $R/c$ 之后才改变，并且改变的过程可以逐项写出（T01 的计算已经在用这一点）。作者反对的"没有飞行时间"只出现在虚光子的动量空间描述中，不出现在推迟场描述中。建议在 M002 相关的输出文档中明确写出这一区分：**"静态力有没有传播时间"这个问题，在推迟场图像中答案是有（$R/c$）；在虚光子图像中问题本身不好定义**。两个图像计算结果相同，M002 的要求可以先用推迟场图像满足（留给消化）。
2. **对 M003、M004 的警示：光子"稳态波动"图像需要选边。** 作者设想光子原本是"电磁场的稳态波动"，某种机制打破稳态后电场被释放、形成电荷。这一设想隐含了"$\mathbf E$ 与 $\mathbf B$ 相互维持"的图像。按 Jefimenko 一派，自由光子中的 $\mathbf E$ 和 $\mathbf B$ 并不互相维持，它们是同一个脱离了源的场的两个分量，"释放其中一个"没有意义；按 Kinsler 一派，局域演化可以谈，但要打破的是旋度关系 $\partial_t\mathbf B=-\nabla\times\mathbf E$ 本身，这等于修改 Maxwell 方程（需要磁流或新的源项）。猜想 A、D 在写成数学之前，应先说明采用哪一种因果图像，以及"稳态被打破"对应方程中的哪一项（Claude，信心中）。
3. **两种因果对应两种数值方法，可直接用于 T02。** Jefimenko（源–场因果）对应推迟积分，适合由给定源求场；Kinsler（局域因果）对应 FDTD（Yee 格式）逐步推进，适合自由场的演化与场线重联（L213 的 Hertz 场线掐断就在两种方法中都能算）。T02 若做数值验证，可用两种方法对同一个例子各算一遍，满足方法第五节第 4 条的独立验证要求。
4. **边界条件也是"因素清单"的一项。** 方法第十节的方向性推导要求列出参与过程的全部因素；本条提示：推迟条件（无入射场）是一个常被默认、却会改变"谁是原因"结论的因素，应在 E20261130-01 之类的推导中显式列出（留给消化）。

## 参考文献

- O. D. Jefimenko, "Presenting electromagnetic theory in accordance with the principle of causality", Eur. J. Phys. 25(2), 287–296 (2004)（题录据 West Virginia 大学机构库；正文未读）
- P. Kinsler, "How to be causal: time, spacetime and spectra", Eur. J. Phys. 32, 1687 (2011), arXiv:1106.1792（题名凭记忆，待核实）
- P. Kinsler, "Faraday's Law and Magnetic Induction: cause and effect, experiment and theory", arXiv:1705.08406 (v4, 2019)
- Á. Suárez, A. C. Martí, K. Zuza, J. Guisasola, "Cause-effect relationships in Maxwell's equations and their implications in the teaching of electromagnetism in introductory physics courses", arXiv:2204.13479（期刊版待核实）
- S. E. Hill, Phys. Teach. 48, 410 (2010)；C. M. Savage, Phys. Teach. 50, 226 (2012)（据 Kinsler 引用，未读）
- D. J. Griffiths, *Introduction to Electrodynamics*，第 10.2 节（Jefimenko 方程）
