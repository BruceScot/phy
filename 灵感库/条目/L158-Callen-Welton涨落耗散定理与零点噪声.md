# L158 Callen–Welton 涨落–耗散定理：从"电阻"推出真空涨落，以及零点噪声能不能测到

| 字段 | 内容 |
|---|---|
| 类型 | 理论 |
| 状态 | 已证实（定理本身）/ 有争议（零点项的"实在性"和可测性的诠释） |
| 来源 | 经典 |
| 适用范围 | 处于热平衡（含零温基态）的线性耗散系统；用于电路噪声、布朗运动、真空中的电磁场。远离平衡、强驱动时需推广 |
| 置信度 | 5（定理）/ 3（诠释） |
| 可参考性 | 5 |
| 标签 | 涨落耗散定理, 零点能, Nyquist噪声, 辐射电阻, 真空涨落, 量子噪声, 对称化关联, 暗能量 |
| 方向 | 真空结构 |
| 对象 | 真空 |
| 用途 | 争议与开放、约束 |
| 关联想法 | M003 |
| 录入 | 2026-12-08 · 已核实（Phys. Rev. 83, 34 (1951)；Koch 等 1981；Beck–Mackey 与 Jetzer–Straumann 之争）；部分噪声探测文献待核实 |

## 内容

**定理（已确立）**：Callen 与 Welton（1951）把 Nyquist（1928）的电阻热噪声公式推广到任意线性耗散系统，并做了量子化。对一个"广义电阻" $R(\omega)$，其共轭广义力的涨落谱（单边约定）为

$$\langle V^2\rangle_\omega=\frac{2}{\pi}R(\omega)\,E(\omega,T),\qquad E(\omega,T)=\hbar\omega\Big[\frac12+\frac{1}{e^{\hbar\omega/k_BT}-1}\Big].$$

高温时回到经典的 $k_BT$；零温时剩下 $\tfrac12\hbar\omega$ 的 **零点项**。

**用在真空上**（作者原文的三个应用之一）：把一个振荡偶极子的 **辐射电阻**（向真空辐射能量造成的耗散）代入定理，就得到真空中电场的涨落谱——包括 Planck 黑体谱和零点部分。也就是说，"真空中有零点涨落"可以从"偶极子会向真空辐射"这一耗散事实 **推出来**，两者是同一枚硬币的两面。这正是 Welton 1948 年解释 Lamb 位移（L028）时用的"抖动电子"图像的理论基础。

**实验（已确立）**：Koch、Van Harlingen、Clarke（1981）测量了电阻分流的 Josephson 隧道结中电流噪声，在 $\hbar\omega>k_BT$ 的频段看到了与 $\tfrac12\hbar\omega$ 零点项一致的噪声，题为"观测零点涨落"。

**争议一：零点项能否被"测到"（诠释有争议）**。量子噪声的谱在正、负频率上不对称：$S(+\omega)$ 对应系统 **吸收** 能量，$S(-\omega)$ 对应系统 **放出** 能量。零温下系统处于基态，不能放出能量；处于基态的被动探测器也就无法从中吸收能量。Callen–Welton 公式中的 $\tfrac12\hbar\omega$ 来自 **对称化** 的关联函数（两者的平均）。一派观点（如 Lesovik–Loosen 1997、Gavish–Levinson–Imry 2000，期刊信息待核实）认为：Koch 实验之所以"看到"零点项，是因为其测量方式（非线性混频）本身对应对称化关联，或者探测器并不处于基态；Deblock 等（2003，Science）用超导隧道结作为探测器，分别测到了吸收谱与发射谱的不对称。

**争议二：零点噪声与暗能量（边缘）**。Beck 与 Mackey（2005）提出：既然 Josephson 结测到了零点噪声，若真空零点能的总量不超过观测到的暗能量密度，则零点谱必须在 $\nu_c\approx1.69\times10^{12}$ Hz 处截断；他们建议把 Josephson 结噪声测量推到这个频率以上来"在实验室里测暗能量"。Jetzer 与 Straumann（2005、2006）反驳：涨落–耗散关系与真空能的零点平移无关，噪声测量对暗能量没有任何约束。

## 依据与争议

- 支持：定理在电路噪声、布朗运动、介电和磁响应中反复得到验证；L152（Herter 等 2026）在时域上直接验证了对称关联与推迟响应之间的涨落–耗散关系。
- 存疑：
  - 零点项是"可以被吸收的真实能量"，还是"测量对称化关联时出现的项"？主流观点（主观判断，信心中等偏高）：零点涨落体现在对称化关联函数和许多可观测效应（Lamb 位移、Casimir 力）中，但处于基态的系统不能从中提取能量；"能否测到"取决于探测器是否处于基态、测的是哪种关联。
  - Beck–Mackey 的论证混淆了"涨落谱中的零点项"与"引力感受到的真空能量密度"。前者在噪声测量中由电路的 $R(\omega)$ 决定，后者是宇宙学常数问题（L017）。反驳方的论点在主流中被接受，Beck–Mackey 的预言没有得到实验支持（截至录入时，信心中等；后续是否有 THz 段 Josephson 噪声测量待核实）。

## 可借鉴点

- **对 M003（真空是理论的基础）**：涨落–耗散定理把"真空涨落"变成了 **一个可以推导的量**，而不是独立的假设：只要承认 (1) 偶极子会向真空辐射（耗散）、(2) 系统处于基态并满足量子力学的对易关系，真空涨落谱就被唯一确定。这给替代真空模型提了一个具体要求：若一个模型改动了真空的"涨落"，它必须同时改动"辐射阻尼"，否则就违反该定理；反之亦然。这条可以直接写入约束清单（E20261203-01）。
- **把"真空涨落是否真实"改写为可回答的问题**：与 L152 结合，问题应拆成两个——(a) 对称化关联（反对易子）是否非零：是，已测到；(b) 基态真空能否向探测器 **释放能量**：不能，发射谱在零温为零。很多关于"零点能"的混乱（包括 L080 零点能永动机、Beck–Mackey 暗能量）都来自混淆 (a) 与 (b)。
- **对 M002**：涨落–耗散定理要求推迟响应函数（有时间方向、有传播时间）与对称关联（无时间方向）一起出现。作者"过程必须有确定时间"的要求，可以精确地落在推迟响应函数上；对称关联描述的是关联而不是过程，二者不应混为一谈。
- **非平衡下的破缺作为检验窗口**：定理只在平衡时成立。在强驱动、腔中真空修饰（L010）或动力学 Casimir（L051）等非平衡体系中，测量对称关联与推迟响应的比值是否偏离 $\coth(\hbar\omega/2k_BT)$，可以定量地刻画"真空被驱离平衡的程度"。

## 参考文献

- H. B. Callen, T. A. Welton, "Irreversibility and Generalized Noise", Phys. Rev. 83, 34–40 (1951)，DOI 10.1103/PhysRev.83.34
- H. Nyquist, Phys. Rev. 32, 110 (1928)
- R. H. Koch, D. J. Van Harlingen, J. Clarke, "Observation of Zero-Point Fluctuations in a Resistively Shunted Josephson Tunnel Junction", Phys. Rev. Lett. 47, 1216 (1981)
- C. Beck, M. C. Mackey, "Could dark energy be measured in the lab?", Phys. Lett. B 605, 295–300 (2005)，arXiv:astro-ph/0406504
- P. Jetzer, N. Straumann, "Has dark energy really been discovered in the lab?", Phys. Lett. B 606, 77 (2005)，arXiv:astro-ph/0411034；"Josephson junctions and dark energy", arXiv:astro-ph/0604522（DOI 10.1016/j.physletb.2006.06.020）
- G. B. Lesovik, R. Loosen, JETP Lett. 65, 295 (1997)（待核实）
- U. Gavish, Y. Levinson, Y. Imry, Phys. Rev. B 62, R10637 (2000)（待核实）
- R. Deblock, E. Onac, L. Gurevich, L. P. Kouwenhoven, Science 301, 203 (2003)（待核实）
- L. Reggiani, E. Alfinito, "Why zero-point quantum noise cannot be detected at thermal equilibrium", arXiv:1612.07076（观点性论文，期刊信息待核实）
