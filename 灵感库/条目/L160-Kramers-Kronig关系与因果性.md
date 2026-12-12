# L160 Kramers–Kronig 关系：因果性如何约束色散，以及真空中的"超光速相速度"

| 字段 | 内容 |
|---|---|
| 类型 | 理论 |
| 状态 | 已证实 |
| 来源 | 经典 |
| 适用范围 | 线性、时间平移不变、因果的响应（介电函数、折射率、前向散射振幅）。非线性响应、弯曲时空中的真空极化等情形下解析性可能失效 |
| 置信度 | 5 |
| 可参考性 | 5 |
| 标签 | Kramers-Kronig, 色散关系, 因果性, 解析性, 前沿速度, 求和规则, 正定性约束, 超光速 |
| 方向 | 推迟与动量传递、真空结构 |
| 对象 | 场与势、时间 |
| 用途 | 约束 |
| 关联想法 | M002、M003 |
| 录入 | 2026-12-08 · 已核实（Toll 1956；Gell-Mann–Goldberger–Thirring 1954；Hollowood–Shore 2008）；Kronig 1926、Kramers 1927 卷页待核实 |

## 内容

**关系本身（已确立）**：Kronig（1926）与 Kramers（1927）指出，介质的复响应函数 $\chi(\omega)=\chi'+i\chi''$ 的实部（色散）和虚部（吸收）不是独立的：

$$\chi'(\omega)=\frac{2}{\pi}\,\mathcal P\!\int_0^\infty\frac{\omega'\chi''(\omega')}{\omega'^2-\omega^2}\,d\omega'.$$

**它从哪里来**：Toll（1956）严格证明，"输出不早于输入"（严格因果性）与"响应函数在复频率上半平面解析"等价，后者再推出色散关系；证明不需要对振幅的解析行为做额外假设。换句话说，**Kramers–Kronig 关系就是因果性在频域上的写法**。

**推论**：
1. 任何频段有吸收，所有频段就都有色散，反之亦然。
2. 若 $n(\omega)-1$ 满足色散关系，则 $n(\infty)=1$，信号前沿以 $c$ 传播（与 L108 的 Sommerfeld–Brillouin 前沿速度一致）。低频的相速度、群速度可以超过 $c$，只要高频极限是 $c$。
3. 与 TRK 求和规则（L159）结合，高频尾部 $\chi\to-\omega_p^2/\omega^2$ 的系数由电子总数决定，进一步得到一族求和规则。
4. Gell-Mann、Goldberger、Thirring（1954）把这一思路用于量子场论中的前向散射振幅，结合光学定理（虚部 = 总截面），得到光子前向散射的色散关系，成为后来大量求和规则与 S 矩阵纲领的起点。
5. 现代版本：在有效场论中，前向散射振幅的解析性和幺正性要求某些低能系数为正（"正定性约束"，Adams 等 2006）。Euler–Heisenberg 有效拉氏量（L004）的两个四次项系数都为正，满足这一约束。

**真空中的案例**：
- Scharnhorst 效应（L058）：Casimir 板间垂直于板传播的低频光相速度略大于 $c$。若色散关系成立，这要求高频极限或吸收有相应补偿；Fearn 与 Gibb 等讨论过这类情形。
- Drummond–Hathrell 效应：弯曲时空中真空极化使低频光的相速度超过 $c$。Hollowood 与 Shore（2008）发现，此时高频极限仍是 $c$，因果性得到保证，但折射率在上半平面 **不解析**，Kramers–Kronig 关系本身被违反——这与零测地线汇聚、共轭点有关。

## 依据与争议

- 支持：色散关系在光学、凝聚态（椭偏光谱、反射谱分析）中是日常工具，大量数据遵守它；在粒子物理中，前向散射色散关系与实验吻合。
- 存疑和边界：
  - 色散关系依赖线性、平移不变和适当的增长条件；对非线性响应（强场真空，L004、L007）没有直接对应的简单形式。
  - Hollowood–Shore 的结果表明，"因果性 ⇒ Kramers–Kronig"在弯曲时空中的推导链条会断开，具体在哪一步断开、微观因果性是否保持，仍在讨论（待核实后续文献）。

## 可借鉴点

- **对 M002（过程必须有确定的时间）**：Kramers–Kronig 关系是"过程有时间方向和时间结构"最精确的数学表述之一：只要承认响应不早于激励，频域里的色散和吸收就被锁定在一起。作者主张静态力也应对应有时间的过程——可以把这一主张翻译成频域语言：**静态（$\omega\to0$）的响应值，由所有频率的吸收谱通过色散关系决定**，即 $\chi'(0)=\frac{2}{\pi}\int\chi''(\omega')/\omega'\,d\omega'$。静电极化率这样"瞬时"的量，本身就是动态过程在零频的极限。这为 M002 提供了一个已确立的支撑点，而不需要引入新的物理（信心较高）。
- **与 L152、L158 的衔接**：能满足 Kramers–Kronig 的是推迟响应函数（对易子），不是对称关联（反对易子）。所以"真空涨落"部分天然不受因果性约束（可以出现在光锥外），而"源辐射"部分必须满足色散关系。今后判断一个真空效应是否"有传播过程"，可以检查它对应的函数是否满足色散关系。
- **筛选替代理论的工具**：一个替代真空模型若给出某种低频真空折射率或光子–光子散射系数，可立即检查两件事：(1) 它是否能写成满足色散关系的形式；(2) 对应的有效场论系数是否满足正定性约束。不满足的模型要么违反因果性，要么违反幺正性。这可以列入约束清单（E20261203-01）。
- **"超光速"说法的统一判据**：L058、L100（负停留时间）、L108、L109（Kholmetskii）、L111（Van Flandern）都涉及某种"快于光"的说法。统一判据是：看高频极限 $n(\infty)$ 或前沿速度，而不是相速度、群速度或峰值位置。建议在背景文档中把这一判据写成一页，供以后评估同类说法时直接引用。

## 参考文献

- R. de L. Kronig, "On the theory of dispersion of X-rays", J. Opt. Soc. Am. 12, 547 (1926)（卷页待核实）
- H. A. Kramers, Atti Cong. Intern. Fisici Como 2, 545 (1927)（卷页待核实）
- J. S. Toll, "Causality and the Dispersion Relation: Logical Foundations", Phys. Rev. 104, 1760–1770 (1956)，DOI 10.1103/PhysRev.104.1760
- M. Gell-Mann, M. L. Goldberger, W. E. Thirring, "Use of Causality Conditions in Quantum Theory", Phys. Rev. 95, 1612 (1954)
- A. Adams, N. Arkani-Hamed, S. Dubovsky, A. Nicolis, R. Rattazzi, "Causality, analyticity and an IR obstruction to UV completion", JHEP 10, 014 (2006)
- T. J. Hollowood, G. M. Shore, "The refractive index of curved spacetime: the fate of causality in QED", Nucl. Phys. B 795, 138–171 (2008)，arXiv:0707.2303
- H. Fearn, R. H. Gibb, "Dispersion Relations and Relativistic Causality", arXiv:quant-ph/0310059（期刊信息待核实）
