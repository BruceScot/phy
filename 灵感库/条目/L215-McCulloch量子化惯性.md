# L215 McCulloch 的"量子化惯性"：惯性来自被宇宙视界截断的 Unruh 辐射

| 字段 | 内容 |
|---|---|
| 类型 | 猜想 |
| 状态 | 未证实 |
| 来源 | 边缘 |
| 适用范围 | McCulloch（Plymouth 大学）自 2007 年起提出的 MiHsC / Quantised Inertia（QI）；声称在加速度接近 $10^{-10}\,\mathrm{m/s^2}$ 时惯性质量减小，用以解释星系旋转曲线、宽双星、飞掠异常、EmDrive 推力等；高加速度下还原为牛顿惯性 |
| 置信度 | 1 |
| 可参考性 | 3 |
| 标签 | 量子化惯性, MiHsC, Unruh 辐射, 宇宙视界, 惯性起源, 低加速度, MOND 巧合, 宽双星, EmDrive, 动量守恒 |
| 方向 | 真空能与引力、真空结构、底层理论 |
| 对象 | 真空、时空与引力 |
| 用途 | 反例与教训、约束 |
| 关联想法 | M001、M002 |
| 录入 | 2027-01-01 · 部分核实：Renda 2019 预印本、McCulloch–Lucio 2019 预印本、Banik 等 2024 摘要、Vice 2018 报道已读；McCulloch 2007 原始论文未读，待核实 |

## 内容

以下按 Renda（2019）的复述和 McCulloch 的公开表述转述。

1. **机制**：物体加速时出现 Rindler 视界，并"看到" Unruh 辐射（温度 $T=\hbar a/2\pi c k_B$，见 L005）。McCulloch 认为 Unruh 辐射的波长只能取宇宙视界（Hubble 直径 $\Theta=2c/H_0$）能容纳的离散值（"量子化"），加速度很小时长波模式被截掉，物体前后两侧的 Unruh 辐射压力不对称，这个不对称就是惯性。
2. **公式**：修正后的惯性质量 $m_I=m_i\,(1-\beta\pi^2c^2/(a\Theta))$，$\beta\approx0.2$（Renda 2019 式 7 的写法；McCulloch 早期论文写作 $m_i(1-2c^2/|a|\Theta)$，两种写法系数不同，以原文为准，待核实）。特征加速度约 $2c^2/\Theta\approx2\times10^{-10}\,\mathrm{m/s^2}$。
3. **声称的应用**：不需暗物质解释星系旋转曲线；Gaia DR2 的 83 对宽双星"只有 QI 在误差范围内符合"（McCulloch–Lucio 2019）；解释 EmDrive 推力（L078）、Podkletnov 效应、飞掠异常；McCulloch 称将来"可以不带燃料发射太空舱"。
4. **资助**：2018 年 DARPA 向 McCulloch 领导的国际小组拨款约 130 万美元，检验 QI 推进（Vice 报道）。

## 依据与争议

- 支持（为什么有吸引力）：
  - 观测上确有一个"MOND 巧合"：星系动力学中拟合出的特征加速度 $a_0\approx1.2\times10^{-10}\,\mathrm{m/s^2}$ 与 $cH_0$ 同量级（[事实]，Milgrom 的 MOND 文献中早有讨论）。QI 试图从第一原理给出这个数。
  - Claude 核算：Unruh 谱的 Wien 峰波长 $\lambda_\mathrm{peak}\approx(2\pi)^2c^2/(4.965\,a)\approx7.95\,c^2/a$。地表加速度下约 $7\times10^{16}\,\mathrm{m}$（约 8 光年）；令其等于 $\Theta\approx8.8\times10^{26}\,\mathrm{m}$，得 $a\approx8\times10^{-10}\,\mathrm{m/s^2}$。所以"视界截断 Unruh 波长"确实落在 $a_0$ 附近，这是量纲分析的必然结果，不是独立证据。
- 与已确立物理的冲突和存疑：
  1. **推导本身不成立**：Renda（2019，据称是第一篇对 QI 的批评性分析）指出，QI 中连续与离散 Unruh 模式的线性关系只说是"直接计算"而未给出；能量密度只计入峰值波长一项，而经典加速度下峰值波长只占总能量密度的很小一部分。按 Renda 改正后的推导，$F(a)$ 不再单调，在 $a\approx1.2\times10^{-9}\,\mathrm{m/s^2}$ 处出现 $F\approx2.17$ 的峰，这是任何其他模型都没有的预言。
  2. **Unruh 辐射本身未被测到**（Renda 称之为 QI 的主要弱点；见 L005）。而且 Unruh 热浴依赖观测者：惯性系中的观察者看不到这股辐射。一个由"辐射压"产生的力，在惯性系里也必须有对应的描述（例如辐射反作用或与真空涨落的耦合），QI 没有给出（Claude 论证，信心中）。
  3. **动量守恒**：Koberlein 指出该想法"违反牛顿第三定律，也违反狭义相对论"（转引自 Vice）。若 QI 让闭合腔（EmDrive）获得推力，反冲动量只能交给宇宙视界。
  4. **宽双星数据**：Banik 等（2024，MNRAS，8611 对 Gaia DR3 宽双星）发现数据以 19σ 偏向牛顿动力学，MOND 被以 16σ 排除（$\alpha_\mathrm{grav}=-0.021^{+0.065}_{-0.045}$）。QI 没有外场效应，低加速度下的增强比 MOND 更大，因此受到更强的排除（Claude 推断，信心中高；Hernandez、Chae 等对 Banik 的方法有异议，见 arXiv:2312.03162，争论仍在）。
  5. **EmDrive 本身已被系统误差解释**（L078），用 QI 去"解释"一个不存在的效应，反而是减分项。

## 可借鉴点

1. **给"惯性来自真空"类模型加一条动量接收者检查（对接 M002、T01）。** QI 的推力如果存在，反冲动量只能交给 $10^{26}\,\mathrm{m}$ 之外的宇宙视界，并且要在加速发生的当下交付：这等于超距作用，恰好违反作者在 M002 中"过程必须有确定时间"的要求。可以把它写成一条通用检查：**闭合系统获得净动量 ⇒ 必须指出动量的接收者、接收时刻和传递路径**。T01 中场动量的账目就是这条检查的正面示例，L076（HRP）和 L078（EmDrive）都应过这一关。
2. **"宇宙视界截断"给出 $cH_0$ 量级是量纲必然，不算证据。** 任何"真空模式被 Hubble 尺度截断"的论证，都会给出加速度 $\sim cH_0$、能量密度 $\sim H_0^2c^2/G$（后者即全息暗能量的数值）。项目在"真空能与引力"方向做类似推理时，应先做量纲分析，说明结论中哪些数字是量纲决定的、哪些是模型独有的（参照 L145 的数字命理教训）。
3. **一个真正值得保留的问题（Claude，信心低）。** $a_0\sim cH_0$ 的巧合本身是观测事实，无论 MOND 是否正确。如果项目想借真空结构（L005、L023、L024）讨论惯性或引力，这个巧合是一个可以拿来检验的目标：模型应当 **同时** 解释星系尺度的 $a_0$ 和宽双星、太阳系尺度的牛顿行为（Banik 2024 的结果是硬约束）。
4. **对照 L076。** HRP 用零点场的洛伦兹力给出惯性，QI 用被截断的 Unruh 谱给出惯性；两者都把惯性归于加速体与真空谱的相互作用，都缺少惯性系中的对应描述。二者可以并列写入覆盖地图"非主流"，作为"惯性来自真空"这一思路的两个失败样本，标出各自失败的位置（HRP：谱与截断频率需要调参；QI：推导与动量守恒）。

## 参考文献

- M. Renda, "A sceptical analysis of Quantized Inertia", arXiv:1908.01589 (2019)（期刊版未查到，待核实）
- M. E. McCulloch, J. H. Lucio, "Testing Newton/GR, MoND and quantised inertia on wide binaries", arXiv:1908.01434 (2019)（期刊版待核实）
- I. Banik et al., "Strong constraints on the gravitational law from Gaia DR3 wide binaries", MNRAS 527, 4573 (2024), doi:10.1093/mnras/stad3393, arXiv:2311.03436
- X. Hernandez, K.-H. Chae 等对上文方法的异议：arXiv:2312.03162（标题 "On the methodological shortcomings in the Wide Binary Gravity test of Banik et al. 2024"）
- M. E. McCulloch, "Modelling the Pioneer anomaly as modified inertia", MNRAS 376, 338 (2007)（QI 的起点，未读，待核实）
- "DARPA Is Researching Quantized Inertia, a Theory of Physics Many Think Is Pseudoscience", Vice (2018-10-02)
