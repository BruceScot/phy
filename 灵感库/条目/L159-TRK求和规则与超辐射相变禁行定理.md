# L159 TRK 求和规则与 $A^2$ 项：为什么腔中的真空不会自发"凝聚出光子"

| 字段 | 内容 |
|---|---|
| 类型 | 理论 |
| 状态 | 已证实（求和规则）/ 有争议（禁行定理的适用边界） |
| 来源 | 经典 |
| 适用范围 | 非相对论带电粒子以最小耦合 $\mathbf p\to\mathbf p-e\mathbf A$ 与电磁场耦合的系统，热平衡；禁行定理最干净的版本要求腔场在样品上近似均匀。截断到少数能级、换规范或开放驱动体系时结论会变化 |
| 置信度 | 5（求和规则）/ 4（均匀场禁行定理） |
| 可参考性 | 5 |
| 标签 | TRK求和规则, 振子强度, A²项, 抗磁项, 超辐射相变, Dicke模型, 规范不变性, 腔QED, 禁行定理 |
| 方向 | 结构化环境中的真空 |
| 对象 | 光子、真空、介质与凝聚态 |
| 用途 | 争议与开放、约束 |
| 关联想法 | — |
| 录入 | 2026-12-08 · 已核实（Rzążewski 等 1975、Nataf–Ciuti 2010、Viehmann 等 2011、Andolina 等 2019）；1925 年原始文献卷页待核实 |

## 内容

**求和规则（1925，已确立）**：Thomas、Reiche 与 Kuhn 分别得到：一个原子从基态出发、到所有激发态的振子强度之和等于电子数，

$$\sum_n f_{n0}=\sum_n\frac{2m\,\omega_{n0}}{\hbar}\,|\langle n|x|0\rangle|^2=N.$$

它只依赖于 $[x,p]=i\hbar$ 和"势能只依赖坐标"，与原子的具体结构无关。在色散理论里，它保证介电函数在高频时趋于自由电子形式 $\varepsilon(\omega)\to1-\omega_p^2/\omega^2$（与 L160 的 Kramers–Kronig 关系衔接）。

**$A^2$ 项的作用**：最小耦合 $(\mathbf p-e\mathbf A)^2/2m$ 展开后有两项：顺磁项 $-e\,\mathbf p\cdot\mathbf A/m$ 和抗磁项 $e^2A^2/2m$。前者在二阶微扰中让能量降低，后者让能量升高。TRK 求和规则恰好保证，在均匀的长波场中两者精确抵消到"自由电子"水平，系统的基态不会因为与光耦合而失稳。

**超辐射相变之争**：
- Hepp–Lieb（1973）和 Wang–Hioe（1973）发现：Dicke 模型（$N$ 个二能级原子耦合一个腔模，只保留 $\mathbf p\cdot\mathbf A$ 项）在耦合足够强时有热平衡相变，基态中出现宏观数量的光子——"真空自发凝聚出光"。
- Rzążewski、Wódkiewicz、Żakowicz（1975）指出：把被丢掉的 $A^2$ 项加回来，并用 TRK 求和规则约束其系数，相变条件永远无法满足。这就是 **超辐射相变的禁行定理**。
- Nataf 与 Ciuti（2010）提出电路 QED 中 Cooper 对盒电容耦合可以违反对应的求和规则，从而绕过禁行定理；Viehmann、von Delft、Marquardt（2011）给出完整的微观处理，认为标准电路 QED 同样受禁行定理约束，并把定理推广到多能级原子。此后双方还有评论与回应。
- Andolina 等（2019）证明：对与均匀腔场耦合的一般非相对论多体系统，**规范不变性** 本身就禁止平衡态"光子凝聚"。后续工作（同组 2020 年，期刊信息待核实）指出，若腔场在空间上不均匀，可以出现类似磁静力学失稳的光子凝聚。
- 开放、被驱动的体系（例如腔中玻色凝聚体，Baumann 等 2010）可以实现 Dicke 型相变，但那是非平衡相变，不违反禁行定理。

## 依据与争议

- 支持：求和规则在原子光谱中被广泛检验；禁行定理的论证只用到规范不变性和正则对易关系，结构稳固。
- 存疑和边界：
  - 截断到有限能级会破坏规范不变性，偶极规范与 Coulomb 规范给出不同结论，这在超强耦合（L053）研究中引发了"规范歧义"的系列讨论（例如 Di Stefano 等 2019，Nature Physics，待核实）。
  - 禁行定理只禁止 **平衡态、均匀场** 中的光子凝聚；非均匀场、开放驱动体系、磁耦合（而非电偶极耦合）体系的结论各不相同，尚无统一图像。

## 可借鉴点

- **对 M003（真空是理论的基础）**：这是一个具体的"真空稳定性定理"：光子–电子耦合越强，真空越"想"凝聚出光子，但抗磁项总是恰好把它拉回来，而这个"恰好"来自规范不变性。任何底层真空模型都要回答：它用什么机制保证同样的抵消？若模型中没有 $A^2$ 项的对应物（例如只把电子当作对光场的线性响应偶极子），就会预言不存在的真空相变。建议列入约束清单（E20261203-01）："重现 TRK 求和规则 / 均匀场中无平衡光子凝聚"。
- **"光形成物质特性"的反例和正例**：作者在 M003 中设想多个光子在条件下形成电荷和质量。本条提示一个已证明的限制——在平衡、均匀耦合下，光与电子系统 **不能** 自发形成宏观光子凝聚态；而 L148（微腔光子玻色凝聚）能凝聚，恰恰是因为它依靠染料分子的热化和腔边界给的有效质量，是另一条路线。把两条放在一起，可以清楚地看到"光子凝聚需要什么条件"。
- **判断模型时的实用检查**：凡是看到"把 $\mathbf p\cdot\mathbf A$ 截断到两能级就预言新奇相变"的论文（包括腔量子材料 L010 的一些理论），先检查是否保留了 $A^2$ 项、是否满足 TRK 求和规则。这是一个十分钟就能做的筛选。
- **与 L053 对照**：L053 说超强耦合下基态里有"虚光子"；本条说这些虚光子永远不会在平衡态下变成宏观凝聚。两者合起来刻画了"耦合改变真空"的上限。

## 参考文献

- W. Thomas, Naturwissenschaften 13, 627 (1925)；F. Reiche, W. Thomas, Z. Phys. 34, 510 (1925)；W. Kuhn, Z. Phys. 33, 408 (1925)（卷页待核实）
- K. Hepp, E. H. Lieb, Ann. Phys. 76, 360 (1973)；Y. K. Wang, F. T. Hioe, Phys. Rev. A 7, 831 (1973)
- K. Rzążewski, K. Wódkiewicz, W. Żakowicz, "Phase Transitions, Two-Level Atoms, and the $A^2$ Term", Phys. Rev. Lett. 35, 432 (1975)
- P. Nataf, C. Ciuti, "No-go theorem for superradiant quantum phase transitions in cavity QED and counter-example in circuit QED", Nature Communications 1, 72 (2010)，DOI 10.1038/ncomms1069，arXiv:1006.1801
- O. Viehmann, J. von Delft, F. Marquardt, "Superradiant Phase Transitions and the Standard Description of Circuit QED", Phys. Rev. Lett. 107, 113602 (2011)，arXiv:1103.4639
- G. M. Andolina, F. M. D. Pellegrino, V. Giovannetti, A. H. MacDonald, M. Polini, "Cavity QED of strongly correlated electron systems: A no-go theorem for photon condensation", Phys. Rev. B 100, 121109 (2019)，arXiv:1905.11227
- K. Baumann, C. Guerlin, F. Brennecke, T. Esslinger, Nature 464, 1301 (2010)（开放体系 Dicke 相变）
