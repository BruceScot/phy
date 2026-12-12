# L134 STAR：两个光子碰撞产生电子–正电子对（线性 Breit–Wheeler 过程）

| 字段 | 内容 |
|---|---|
| 类型 | 实验 |
| 状态 | 部分证实 |
| 来源 | 前沿 |
| 适用范围 | RHIC 金–金超边缘碰撞（$\sqrt{s_{NN}}=200$ GeV），两核擦肩而过、不发生强相互作用；光子来自核的库仑场（等效光子），虚度很小但不为零；对的不变质量在数百 MeV 以上。不是两束"真正的"自由光子对撞 |
| 置信度 | 4（数据本身）/ 3（"真实光子""真空双折射"的解读） |
| 可参考性 | 5 |
| 标签 | Breit-Wheeler, 光子-光子对撞, 对产生, 线偏振, 角关联, 真空双折射, 超边缘碰撞, 物质产生 |
| 方向 | 物质的产生 |
| 对象 | 光子、电子 |
| 用途 | 约束、争议与开放 |
| 关联想法 | M003 |
| 录入 | 2026-12-03 · 已核实（arXiv:1910.12400、PRL 127, 052302 摘要与 DOE 报道）；中心度依赖的解释待核实 |

## 内容

1934 年 Breit 和 Wheeler 计算了两个光子碰撞产生电子–正电子对的截面，这是"光变成物质"最简单的过程（只需两个光子，区别于 SLAC E144 的多光子非线性版本，L044）。条件是两个光子的质心能量 $\sqrt{s}\ge 2m_ec^2$。截面为

$$\sigma_{\rm BW}=\frac{\pi r_e^2}{2}(1-\beta^2)\left[(3-\beta^4)\ln\frac{1+\beta}{1-\beta}-2\beta(2-\beta^2)\right],\qquad \beta=\sqrt{1-\frac{4m_e^2c^4}{s}}$$

STAR 合作组（PRL 127, 052302, 2021；arXiv:1910.12400）利用金核高速飞行时被洛伦兹压缩的库仑场——在实验室系里近似为一团沿运动方向传播、横向线偏振的光子——研究两核"擦肩而过"时两团光子相撞产生的电子对：

- 共记录 6085 个"独占"电子–正电子对（除这对之外探测器里没有别的东西）。
- 对的方位角分布有很强的四阶调制：$\cos4\Delta\phi$ 振幅为 $(16.8\pm2.5)\%$。这是两个线偏振光子各带 $J_z=\pm1$、合起来转移角动量 $\pm2$ 的直接标志。
- 不变质量谱光滑，没有 $\rho,\omega,\phi$ 等矢量介子共振（上限 0.2%），说明对来自 $\gamma\gamma\to e^+e^-$ 而不是强子过程。
- 对的总横动量集中在很低处；截面随碰撞中心度显著变化（核靠得越近，光子的横动量分布越宽）。
- 作者称动量和角分布与"线偏振**真实**光子碰撞"的 QED 计算一致，并认为结果与真空双折射有关。

## 依据与争议

- 支持：截面、不变质量谱、$p_T$ 分布和 $\cos4\Delta\phi$ 振幅都与最低阶 QED 计算一致；ATLAS、CMS 在 LHC 铅–铅超边缘碰撞中也测到 $\gamma\gamma\to\ell^+\ell^-$ 和光–光散射（L004）。
- 存疑（"真实光子"）：等效光子来自核的库仑场，严格说是虚光子；其虚度受核尺寸限制，约 $Q\lesssim\hbar c/R\approx30$ MeV（金核 $R\approx7$ fm，Claude 估算），远小于对的质量，所以"近似真实"。DOE 的报道也只说"在实验精度内"与真实光子一致。真正用两束自由光子做线性 Breit–Wheeler 的实验尚未实现（有"真空黑腔光子对撞机"等方案，Pike 等 2014，Nature Photonics，待核实卷页）。
- 存疑（"真空双折射"）：$\cos4\Delta\phi$ 来自 Breit–Wheeler 截面对两光子偏振相对取向的依赖。截面就是真空折射率的**虚部**（吸收），所以严格说测到的是"真空二向色性"；经色散关系才与实部（双折射）相连。这属于间接联系，不等于直接测到偏振光穿过强场后的相位差（Claude 的分析，置信度中等）。
- 中心度依赖：横动量随碰撞参数展宽，可以用光子分布依赖碰撞参数解释，也有人讨论夸克–胶子等离子体中的磁场或散射效应；哪种解释占主导，待核实。
- 后续利用：Xu 等（arXiv:2211.02132）提出，若有质量的暗光子参与，会带来 $J_z=0$ 分量，产生额外的 $\cos2\phi$ 项；用 $\cos2\phi/\cos4\phi$ 之比可约束暗光子混合参数（与 L062 对接）。

## 可借鉴点

- **M003 的直接实验锚点**：作者设想"多个光子在一定条件下形成电荷和质量"。这里有已测的最简版本：两个光子 → 一对正负电荷。任何"电子由光子构成"的模型（如 L113 环形光子模型）至少要重现四个可观测量：① 阈值 $\sqrt s=2m_ec^2$；② 上面的截面形状 $\sigma_{\rm BW}(\beta)$；③ $\cos4\Delta\phi$ 振幅（角动量从光子偏振转移到电子对的方式）；④ 产生的总电荷为零、电荷量子化为 $\pm e$。可以拿这四条作为 E20261203-01 第 6 节"物质的产生"的具体条目。
- **偏振→角关联是"过程结构"的探针**：$\cos4\Delta\phi$ 把入射光子的偏振（场的方向）印在出射粒子的角分布上。对 M002 的启发：问"对是在哪里、何时形成的"，可以借用 STAR 的做法，改变碰撞参数（即光子的空间分布）看对的横动量如何变化——这是一个把"形成区"变成可测量的现成数据集。
- **虚光子与真实光子的边界是定量的**：本实验给出一个具体例子，说明"虚光子"在什么条件下可以当真实光子用（$Q^2\ll M^2$），以及剩余差异如何检验（$\cos2\phi$ 项、$J_z=0$ 分量）。可以把它写进对 M002 的回应：虚与实在这里不是两种东西，而是虚度这个连续参数的两端，且虚度可测。
- 与 L044（多光子 Breit–Wheeler）、L057（LUXE/E-320）、L124（伽马偏振）连起来，可以画出"光变物质"从微扰（两光子）到非微扰（强场多光子）的完整实验路线图。

## 参考文献

- G. Breit, J. A. Wheeler, "Collision of Two Light Quanta", Phys. Rev. 46, 1087 (1934)（卷页待核实）
- STAR Collaboration (J. Adam et al.), "Measurement of $e^+e^-$ Momentum and Angular Distributions from Linearly Polarized Photon Collisions", Phys. Rev. Lett. 127, 052302 (2021); arXiv:1910.12400
- U.S. DOE Office of Science, "Making Matter from Collisions of Light"（科研亮点）, https://www.energy.gov/science/henp/articles/making-matter-collisions-light
- I. Xu, N. Lewis, X. Wang, J. D. Brandenburg, L. Ruan, "Search for Dark Photons in Polarized $\gamma\gamma\to e^+e^-$ at RHIC", arXiv:2211.02132 (2022)
- O. J. Pike, F. Mackenroth, E. G. Hill, S. J. Rose, "A photon–photon collider in a vacuum hohlraum", Nature Photonics (2014)（卷页待核实）
