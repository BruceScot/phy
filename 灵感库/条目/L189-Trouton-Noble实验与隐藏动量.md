# L189 Trouton–Noble 实验与隐藏动量：静止的受力体系里也有能量和动量在流动

| 字段 | 内容 |
|---|---|
| 类型 | 实验 |
| 状态 | 已证实 |
| 来源 | 历史 |
| 适用范围 | 匀速运动或静止的、由静电力与机械应力维持平衡的体系。零结果没有争议；对它的 **解释方式**，以及磁体中隐藏动量的具体载体，仍有争论 |
| 置信度 | 4 |
| 可参考性 | 5 |
| 标签 | Trouton-Noble, 以太, 隐藏动量, 能量惯性, von Laue, 应力, Shockley-James, 能量中心定理, 动量流 |
| 方向 | 推迟与动量传递 |
| 对象 | 场与势、时空与引力 |
| 用途 | 约束、争议与开放 |
| 关联想法 | M002、M003 |
| 录入 | 2026-12-16 · 已核实（Babson 等 2009、Boyer 2014、Franklin、Ivezić 论文已查阅）；Trouton–Noble 1903、Laue 1911、Shockley–James 1967、Teukolsky 1996 依二手来源，灵敏度数值待核实 |

## 内容

**实验（1901–1903）**：Trouton 与 Noble 用极细的悬丝吊起一个充电的平行板电容器。按以太理论，它随地球穿过以太时，运动电荷产生的磁场会让两极板受到一个二阶（$\propto v^2/c^2\approx10^{-8}$）的力偶，把它转到特定方向。结果是没有转动。Tomaschek、Chase（1920 年代）和 Hayden（1994）以更高灵敏度重复，仍为零。

**悖论**：狭义相对论同样要面对它。在电容器的静止系里没有力矩；换到运动的参考系，按通常公式计算，两极板受的电磁力确实不共线，**有一个不为零的力矩，但电容器不转**。

**标准解答（von Laue 1911）**：电容器靠机械应力撑住两极板。在运动参考系里，应力不断在一处对物体做功、在另一处取回，能量沿支撑结构 **持续流动**。能量流带有动量（$\mathbf g=\mathbf S/c^2$），因此机械角动量一直在变化，变化率正好等于电磁力矩。两者相消，不发生转动。

**同一件事的静止版本：隐藏动量**。Shockley 与 James（1967）提出：磁体放在电场中，系统静止，但场动量 $\varepsilon_0\int\mathbf E\times\mathbf B\,dV$ 不为零。能量中心静止的封闭体系总动量必须为零，所以必有另一份动量抵消它。Coleman 与 Van Vleck（1968）指出它是载流子的相对论性机械动量。对电场中的电流回路，

$$\mathbf p_{\rm hid}=\frac{1}{c^2}\,\mathbf m\times\mathbf E ,$$

静态时恒等于场动量的负值（Babson、Reynolds、Bjorkquist、Griffiths 2009）。数值很小：$m=1\ \mathrm{A\,m^2}$、$E=10^6$ V/m 时约 $10^{-11}$ kg·m/s。

## 依据与争议

- 支持：零结果多次重复；能量中心定理与 $\mathbf g=\mathbf S/c^2$ 是相对论的直接推论。
- 解释上的分歧（都同意不转动）：
  - Laue、Pauli、Teukolsky：有真实的机械力矩抵消电磁力矩；
  - Franklin：在相对论中力与加速度不同向，加速度本来就沿连线，谈"力矩"是误用旧概念；
  - Ivezić：三维力矩不是协变量，用四维量计算，根本没有悖论；
  - Jefimenko：来自电磁场角动量的变化率。
- 隐藏动量的载体有争议：Boyer 认为对真实的多粒子磁体，外部电荷使磁体内部电极化，抵消量是 **内部的电磁动量**，不是机械动量，并称 Coleman–Van Vleck 的归因是重大失误。主流教材仍采用机械动量的说法。这是图像层面的分歧，总动量为零没有争议（原则第 4 条）。
- 网上流传有"成功的 Trouton–Noble 实验"（测到转动），出自边缘网站；高压下的电晕放电和离子风是常见的假信号来源（Claude 判断，未逐项核查）。

## 可借鉴点

- **对 M002 的一个强支撑（信心较高）**：作者认为"没有时间就没有过程"，不满足于把静态力说成没有过程。Trouton–Noble 给出已确立物理内部的回答：**静态受力的体系，只要换一个参考系看，就有能量和动量在场和支撑物之间持续流动**。静止系里的"应力"（动量流 $T^{ij}$）与运动系里的"能量流"（$T^{0i}$）是同一个张量的不同分量，所以静态力不是"什么都没发生"，而是进出处处相等的稳恒流动。限制也要说清：它说明有 **流**，没有给出单次传递的"飞行时间"，因为稳恒流没有可标记的前沿。要谈时间，仍须让源发生变化（E20261128-01）。
- **T01 两线圈课题必须补的一项账**：线圈 2 处在线圈 1 变化磁场产生的感应电场中时，它带有隐藏动量 $\mathbf m\times\mathbf E/c^2$。因此"线圈受到的冲量"不等于"线圈整体获得的动量"，两者相差 $\Delta\mathbf p_{\rm hid}$。检查动量守恒时，应当列三项：两线圈的整体动量、场动量、隐藏动量。Babson 等还指出一个易犯的错误：忽略边缘场会让场动量 **差一倍**（电容器在均匀磁场中，正确值是天真估算的一半），数值积分时要验证边缘区。
- **对 M003 中"电子由场构成"的检验工具**：只含电磁场的有限结构不能满足 Laue 条件（静止系中 $\int T^{ij}dV=0$），所以它在运动时会表现出 Trouton–Noble 力矩，**静止与匀速运动不等价**。这把约束 V20d 从抽象的"协变关系不成立"变成了具体的失败方式：这种模型会预言一个非球形的"电子"在地球运动中被扭转（Claude 推断，信心中）。检验 L113、L161 一类模型时，先算 $\int T^{ij}dV$。
- **方法上的教训**：二阶小量的零结果，逼出了"能量流就是动量"这一一般原理。解释零结果时，不要只问"为什么没有效应"，还要问"是什么恰好抵消了它"。

## 参考文献

- F. T. Trouton, H. R. Noble, Phil. Trans. R. Soc. Lond. A 202, 165 (1903)；Proc. R. Soc. Lond. 72, 132 (1903)
- M. von Laue, Annalen der Physik (1911)（卷页待核实）
- W. Shockley, R. P. James, "'Try simplest cases' discovery of 'hidden momentum' forces on 'magnetic currents'", Phys. Rev. Lett. 18, 876–879 (1967)
- S. Coleman, J. H. Van Vleck, "Origin of 'hidden momentum forces' on magnets", Phys. Rev. 171, 1370–1375 (1968)
- S. A. Teukolsky, "The explanation of the Trouton-Noble experiment revisited", Am. J. Phys. 64, 1104 (1996)
- D. Babson, S. P. Reynolds, R. Bjorkquist, D. J. Griffiths, "Hidden momentum, field momentum, and electromagnetic impulse", Am. J. Phys. 77, 826 (2009)
- T. H. Boyer, "Classical Interaction of a Magnet and a Point Charge: The Shockley-James Paradox", arXiv:1408.3742
- J. Franklin, "The lack of rotation in the Trouton–Noble experiment", arXiv:physics/0603110
- T. Ivezić, "Trouton–Noble paradox revisited", arXiv:physics/0606176
- L. M. Hayden, "High sensitivity Trouton–Noble experiment", Rev. Sci. Instrum. (1994)（作者名缩写与卷页待核实）
