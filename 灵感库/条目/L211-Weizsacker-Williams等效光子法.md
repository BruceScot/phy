# L211 Weizsäcker–Williams 等效光子法：快速电荷的库仑场就是一束光子

| 字段 | 内容 |
|---|---|
| 类型 | 理论 |
| 状态 | 已证实 |
| 来源 | 经典 |
| 适用范围 | 极相对论性带电粒子（$\gamma\gg1$）掠过靶或另一粒子、碰撞参数 $b$ 大于靶的尺度和 $\hbar/mc$ 的情形；被激发过程对入射"光子"虚度不敏感时最准。近距离碰撞、高频端 $\omega\gtrsim\gamma c/b$、纵向场分量重要时失效 |
| 置信度 | 5 |
| 可参考性 | 4 |
| 标签 | 等效光子, 虚光子, Weizsäcker-Williams, Fermi, 库仑场, 洛伦兹收缩, 轫致辐射, 双光子过程, 形成长度 |
| 方向 | 推迟与动量传递、物质的产生、基础 |
| 对象 | 光子、电子、场与势 |
| 用途 | 方法与工具、图像与类比、约束 |
| 关联想法 | M002、M003 |
| 录入 | 2026-12-30 · 已核实（题录按 Jackson 2007 的史学文章核对；Zolotorev–McDonald 的公式已读原文）；Fermi 1924、Weizsäcker 1934、Williams 1934/1935 原文未能打开 |

## 内容

一个以速度 $v\approx c$、洛伦兹因子 $\gamma$ 运动的电荷，在离它的轨迹垂直距离 $b$ 处产生的电场，被压扁成一个薄饼：横向分量（高斯单位）

$$E_\perp(t)=\frac{\gamma e b}{(b^2+\gamma^2v^2t^2)^{3/2}},\qquad B\approx\hat v\times E_\perp ,$$

峰值是静止时的 $\gamma$ 倍，持续时间只有约 $b/\gamma c$；纵向分量的峰值不增大，相对横向分量小 $1/\gamma$ 倍。横向的 $E$ 与 $B$ 互相垂直、大小相等，与一个沿运动方向传播的电磁脉冲几乎无法区分。

**等效光子法** 把这个脉冲做傅里叶分解，当作一束"准实"光子：被它扫过的靶（原子、原子核、另一个粒子）对电荷的反应，等于对这束光子的反应。所以"电荷引发的过程"的截面可以写成

$$\sigma_{\rm 电荷}\approx\int\sigma_\gamma(\omega)\,\frac{dN}{d\omega}\,d\omega ,\qquad \frac{dN}{d\omega}\approx\frac{2\alpha}{\pi}\,\frac{1}{\omega}\ln\frac{\gamma c}{\omega b_{\min}} ,$$

其中 $\sigma_\gamma$ 是真实光子引起同一过程的截面（标准教科书形式，例如 Jackson《经典电动力学》15.4 节，对数中的截断因子随推导略有不同）。

历史上：

- **Fermi（1924）** 最先把带电粒子的场看作"相当于具有某种频率分布的光的电场"，用来计算带电粒子对原子的激发和电离（Z. f. Physik 29, 315）。
- **Weizsäcker（1934）** 与 **Williams（1934、1935）** 各自把它用到极相对论情形：在电子静止系里，原子核的库仑场是一束光子，**轫致辐射就是这些虚光子在电子上的康普顿散射**。Weizsäcker 用 Klein–Nishina 公式这样算出的结果与 Bethe–Heitler 轫致辐射公式一致。所以这个方法后来叫 Weizsäcker–Williams 方法，Jackson 认为 Fermi 的优先权被低估了（Jackson 2007）。

现在它是高能物理的日常工具：L134 STAR 线性 Breit–Wheeler 过程中的"两个光子"，就是两个金核库仑场的等效光子；超边缘碰撞、$e^+e^-\to e^+e^-X$ 双光子物理、库仑激发都靠它。

Zolotorev 与 McDonald（arXiv:physics/0003096）进一步把多种经典辐射（同步辐射、波荡器辐射、渡越辐射、Čerenkov 辐射）都改写成 **"电荷携带的虚光子云在一个形成长度内被释放"**：每个形成长度、每个对数频率间隔大约放出 $\alpha$ 个光子，$dn_\omega\approx\alpha\,d\omega/\omega$；高频端在 $\omega_C\approx\gamma c/b_{\min}$ 以上指数截断，量子情形 $b_{\min}\approx\gamma\lambda_C$（$\lambda_C$ 为约化康普顿波长）。

## 依据与争议

- 已确立事实：方法在其适用范围内与完整的 QED 计算一致，误差通常是对数精度的修正（$\ln\gamma$ 量级）；高能实验中广泛使用并得到检验。
- 局限：等效光子的虚度 $Q^2$ 不为零，上限约为 $(\hbar/b)^2$（对原子核取 $b\gtrsim R$），所以它们只是"近似真实"（见 L134 中对 STAR 的讨论）；纵向场分量和近距离碰撞不能用这种方法处理；对 $\omega\gtrsim\gamma c/b$ 的高频部分不可靠。
- 史学：Fermi 1924 是否已经包含"选对参考系"这一关键步骤，Jackson 认为没有，Weizsäcker 和 Williams 的贡献是在静止系中做计算（Jackson 2007）。

## 可借鉴点

1. **给 M002 一个"虚光子有确定时间"的具体读法。** 作者不认可"虚光子没有确定飞行时间"的图像。等效光子法里的"虚光子"其实就是一个 **有确定到达时刻和持续时间（约 $b/\gamma c$）的经典场脉冲**，只是把它做了傅里叶分解。脉冲的虚度不为零，恰好对应它的有限时长和有限横向尺寸。可以把这个例子写进 Claude想法/输出/20261128-场如何传递动量.md 的补充：至少在快速电荷的情形，"交换虚光子"和"一个确定时刻扫过的场脉冲"是同一组数学，图像之争落在原则第 4 条所说的"图像层面"，可以直接对照。建议在 T01 中补一个算例：让一个电荷以 $\gamma=10$ 掠过一个静止的检验电荷，算检验电荷获得的动量 $\Delta p=2e^2/(bv)$ 在时间上的分布（宽度 $\sim b/\gamma c$），与"瞬时作用"和"推迟到达"两种说法对照。
2. **"束缚场"与"辐射"的界线是定量的，不是本体论的。** 同一个场，在 $\gamma\to\infty$ 时成为光子束，在 $\gamma\to1$ 时是库仑场；辐射是这片光子云中被"抖落"的部分（轫致辐射 = 虚光子的康普顿散射；Zolotorev–McDonald：在一个形成长度内释放）。这与 L201 形成长度、L203 Schott 能量（束缚场暂存能量）是同一个问题的三个侧面，覆盖地图可以把三条放在一起读。
3. **给 E20261212-01 的猜想 A、D 一条可以直接核对的约束。** 如果电子是某种光子或场的结构，那么它高速运动时携带的"光子含量"必须是：每个对数频率间隔约 $(2\alpha/\pi)\ln(\cdots)$ 个光子，在电子静止系中于 $\omega\sim mc^2/\hbar$（即横向尺度 $\sim\lambda_C$）处截断。换句话说，电子的场在康普顿波长以内"不再像光子"。任何电子结构模型都要给出这个截断的位置和形状，并与 Bethe–Heitler 轫致辐射谱对照。
4. **成对产生的另一条路。** Landau 与 Lifshitz（1934）用同样思路计算两个带电粒子碰撞产生电子对（题录待核实）：两束等效光子相撞就是 Breit–Wheeler 过程。这说明"光子产生电荷"（M003）在实验上最常见的实现方式，其实是 **两个电荷的库仑场相撞**。若猜想 A/D 认为光子与电荷场在结构上不同，就需要解释为什么等效光子与真实光子给出相同的成对产生截面（在 $Q^2\to0$ 极限下）。

## 参考文献

- E. Fermi, "Über die Theorie des Stoßes zwischen Atomen und elektrisch geladenen Teilchen", Z. f. Physik 29, 315 (1924)（未能打开，题录按 Jackson 2007 转引）
- C. F. von Weizsäcker, "Ausstrahlung bei Stößen sehr schneller Elektronen", Z. f. Physik 88, 612 (1934)（同上）
- E. J. Williams, Phys. Rev. 45, 729 (1934)（同上）；"Correlation of certain collision problems with radiation theory", Kgl. Danske Vid. Selsk. Mat.-fys. Medd. 13, No. 4 (1935)（卷号待核实）
- J. D. Jackson, "Examples of the Zeroth Theorem of the History of Physics", arXiv:0708.4249（Am. J. Phys. 76, 704 (2008)，期刊题录凭记忆，待核实）
- M. S. Zolotorev, K. T. McDonald, "Classical Radiation Processes in the Weizsäcker-Williams Approximation", arXiv:physics/0003096
- J. D. Jackson, *Classical Electrodynamics*, 3rd ed., §15.4–15.6
- L. D. Landau, E. M. Lifshitz, Phys. Z. Sowjetunion 6, 244 (1934)（凭记忆，待核实）
