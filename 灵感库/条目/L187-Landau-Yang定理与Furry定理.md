# L187 Landau–Yang 定理与 Furry 定理：光子变成物质的选择定则

| 字段 | 内容 |
|---|---|
| 类型 | 理论 |
| 状态 | 已证实 |
| 来源 | 经典 |
| 适用范围 | Landau–Yang：两个 **真实**（在壳）光子，依赖转动不变性与玻色对称；虚光子不受限。Furry：电荷共轭不变的 QED；弱作用破坏 C，非对称的介质背景（有限电荷密度）也会使其失效 |
| 置信度 | 5 |
| 可参考性 | 5 |
| 标签 | Landau-Yang定理, Furry定理, 选择定则, 电荷共轭, 正电子素, 玻色对称, Breit-Wheeler阈值, 偏振依赖 |
| 方向 | 物质的产生、基础 |
| 对象 | 光子、电子、原子与束缚态 |
| 用途 | 约束、方法与工具 |
| 关联想法 | M003、M004 |
| 录入 | 2026-12-16 · 已核实（正电子素两项上限、钡原子实验、p-Ps 三光子计算均已查阅摘要或正文）；Landau 1948、Yang 1950、Furry 1937 依二手来源转述；阈值分析为 Claude 推导 |

## 内容

能量和动量守恒只规定"够不够"，下面两条规定"准不准"。

**Landau–Yang 定理**（Landau 1948；Yang 1950）：总角动量为 1 的有质量体系，不能衰变成两个真实光子；反过来，**两个真实光子也不能合成总角动量为 1 的体系**。原因是两个横向、相同的玻色子，拼不出对交换对称的 $J=1$ 态。例如 Z 玻色子、ρ 介子不衰变为两个光子。

**Furry 定理**（1937）与电荷共轭：把电子和正电子互换，电磁场整体反号，所以每个光子带 $C=-1$，$n$ 个光子的 $C=(-1)^n$。推论：

- 三个光子（或任何奇数个外场）通过电子圈的振幅恰好抵消为零。真空对弱电磁场的最低阶非线性因此是 **四** 光子作用（光–光散射，L004），没有三光子作用。
- 正负电子束缚态的 $C=(-1)^{L+S}$。自旋反平行的仲正电子素（$^1S_0$，$C=+$）衰变为偶数个光子；自旋平行的正正电子素（$^3S_1$，$C=-$）衰变为奇数个光子，最少三个。

**实验检验**：

| 检验 | 结果 |
|---|---|
| 正正电子素 → 2γ（转动不变性禁止） | 分支比 $<3.5\times10^{-4}$（东京大学组，PRL 66） |
| 正正电子素 → 4γ（C 禁止） | 相对 3γ 的比值 $<2.6\times10^{-6}$，90% 置信（东京都立大学组，PRA 54，1996） |
| 钡原子 $J=0\to1$ 跃迁吸收两个同频光子（原子版 Landau–Yang，检验光子的玻色统计） | 违反概率 $\nu<4.0\times10^{-11}$，90% 置信（English、Yashchuk、Budker 2010） |

标准模型中弱作用破坏 C，所以仲正电子素 → 3γ 并非严格为零，但 Czarnecki 等（2026）算得分支比约 $2\times10^{-75}$，事实上不可能观测到。

## 依据与争议

- 支持：由对称性直接推出，不依赖微扰论；上表实验均未见违反。
- 边界：
  - 光子之一是虚的（$e^+e^-\to\gamma\gamma^*$、原子核库仑场中的过程），Landau–Yang 不适用。
  - 有超精细相互作用时，钡的禁戒跃迁会被打开（同一实验首次看到）。这不是违反定理，而是原子核参与后总角动量的账要重新算。
  - 胶子带色，定理不能照搬到两个胶子：Beenakker、Kleiss、Lustermans 指出，反对称色八重态的自旋 1 夸克偶素可以由两个在壳胶子形成（arXiv:1508.07115）。

## 可借鉴点

- **可以直接给 E20261212-01 的"考卷"加一条（建议编号 K9）**：两个真实光子生成的电子对，总角动量不能为 1，且 $C=+$，即 $(-1)^{L+S}=+1$。特别是，"两个光子 → 自旋平行、相对静止的 $e^+e^-$ 对"是 **禁止** 的。任何用场线断裂或重联描述光子变电子对的模型，都必须自动给出这条禁令，否则立即出局。它的好处是不需要算截面，只看对称性就能判。
- **阈值附近的偏振依赖，对猜想 D 是一道很尖锐的题**（Claude 推导，信心较高）：
  1. 刚过阈值时电子对几乎静止，以 $L=0$ 为主；$C=+$ 要求 $S=0$，即 $^1S_0$ 态，$J^P=0^-$。
  2. 两个光子的 $0^-$ 态正比于 $(\boldsymbol\epsilon_1\times\boldsymbol\epsilon_2)\cdot\hat{\mathbf k}$，即场的组合 $\mathbf E\cdot\mathbf B$，只在两个偏振 **垂直** 时不为零。
  3. 偏振平行时只能从 $L=1$ 等态开始，截面被压低为 $\beta^3$；垂直时为 $\beta$（$\beta$ 为质心系中的电子速度）。
  4. 核对：非偏振截面 $\sigma_{\rm BW}$（L134 的公式）在 $\beta=0.1$ 时数值为 $1.01\,\pi r_e^2\beta$，确实由线性项主导，因此阈值处 $\sigma_\perp\approx2\pi r_e^2\beta$，$\sigma_\parallel/\sigma_\perp\to0$。
  
  猜想 D 的直观图像是"电场平行时两组场线顶头相撞，最容易重联"。而 QED 在阈值处说的正好相反：**电场垂直时才能成对，平行时被压低到零**。这不必然否定猜想 D，但它必须解释这一反转，例如把重联的条件改写成 $\mathbf E\cdot\mathbf B\neq0$ 而不是"电场反平行"。这也给出了该记录"下一步"第 3 项所要的第一个目标数值。
- **$\mathbf E\cdot\mathbf B$ 作为"成对"的指标**：同一个组合在磁重联中标记磁力线冻结条件被打破（存在沿磁场方向的电场，L177、L179）。两个领域用同一个量判断"线能不能断"，是 M004 目前最具体的一处接口（类比，信心中低：前者是量子选择定则，后者是宏观流体判据，数学来源不同）。
- **"C 为奇就不行"是检验真空模型的廉价工具**：若某个介质式真空模型（L077、L146）给出与场强平方成正比的响应，等于允许三光子作用，意味着真空能区分电子与正电子，与 Furry 定理及正电子素数据冲突（这里破坏的是 C，不一定破坏 V3 的 CPT）。看模型的最低阶非线性是二次还是三次，一步就能筛。

## 参考文献

- L. D. Landau, Dokl. Akad. Nauk SSSR 60, 207–209 (1948)
- C. N. Yang, "Selection Rules for the Dematerialization of a Particle into Two Photons", Phys. Rev. 77, 242–245 (1950)
- W. H. Furry, "A Symmetry Theorem in the Positron Theory", Phys. Rev. 51, 125 (1937)（卷页依通行引用）
- "Direct search for orthopositronium decay into two photons", Phys. Rev. Lett. 66(10)（东京大学；作者与页码待核实）, https://www.osti.gov/biblio/5865598
- "Four-photon decay of orthopositronium: A test of charge-conjugation invariance", Phys. Rev. A 54(3) (1996)（东京都立大学；作者与页码待核实）, https://www.osti.gov/biblio/383129
- D. English, V. V. Yashchuk, D. Budker, "Spectroscopic Test of Bose-Einstein Statistics for Photons", Phys. Rev. Lett. 104, 253604 (2010)，arXiv:1001.1771
- A. Czarnecki, D. Dagia, T. Gao, R. Toor, "Parapositronium decay into three photons and implications for the neutral pion", arXiv:2602.14899 (2026)
