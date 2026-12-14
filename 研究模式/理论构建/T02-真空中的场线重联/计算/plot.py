"""由 frames.json、results.json 生成 T02 的图。依赖：numpy、matplotlib。运行：python3 plot.py"""
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["Noto Sans CJK SC", "WenQuanYi Zen Hei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

F = json.load(open("frames.json"))
R = json.load(open("results.json"))
x, y = np.array(F["x"]), np.array(F["y"])
ysel = np.abs(y) <= 6


def panel(ax, fr, title, rho=False):
    p = np.array(fr["psi"]).T[ysel]
    lv = [v for v in np.linspace(-1, 1, 33) if abs(v) > 0.02]
    ax.contour(x, y[ysel], p, levels=lv, linewidths=0.6, cmap="coolwarm", vmin=-1, vmax=1)
    if rho:
        r = np.array(fr["rho"]).T[ysel]
        m = np.abs(r).max() or 1
        ax.contourf(x, y[ysel], r / m, levels=[-1.01, -0.15], colors=["#4f8dff"], alpha=0.45)
        ax.contourf(x, y[ysel], r / m, levels=[0.15, 1.01], colors=["#ff6b5a"], alpha=0.45)
    ax.set_title(title, fontsize=9)
    ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([])


times = [0.0, 3.5, 4.5, 5.0, 5.5, 9.0]
pick = lambda frames, t: min(frames, key=lambda f: abs(f["t"] - t))
fig, axes = plt.subplots(4, len(times), figsize=(2.4 * len(times), 7.2))
rows = [("linear", "线性：场线同向环绕", False), ("linear_opposite", "线性：第二束反号", False),
        ("nonlinear", f"非线性（η×{F['eta_factor']:.0e}）：电场线与极化电荷", True), ("carrier", "线性：带载波", False)]
for i, (key, name, rho) in enumerate(rows):
    for j, t in enumerate(times):
        panel(axes[i, j], pick(F[key], t), f"{name}\nt={t}" if j == 0 else f"t={t}", rho)
plt.tight_layout()
plt.savefig("场线拓扑.png", dpi=110)

fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
S = R["scaling"]
eps = np.array([S[k]["eps"] for k in S])
ax[0].loglog(eps, [S[k]["Qplus_peak"] for k in S], "o-", label="极化电荷峰值 Q₊/ψ_max")
ax[0].loglog(eps, [S[k]["scattered_energy_fraction"] for k in S], "s-", label="散射能量占比")
ax[0].loglog(eps, 5 * eps, ":", color="gray", label="∝ ε")
ax[0].loglog(eps, 10 * eps**2, "--", color="gray", label="∝ ε²")
ax[0].set_xlabel("ε = 4ηa²"); ax[0].legend(fontsize=8); ax[0].set_title("标度律", fontsize=10)
L = R["runs"]["linear"]; N = R["runs"]["nonlinear_x3e4"]
ax[1].plot(L["t"], L["nO_D"], label="线性：闭合环的个数")
ax[1].plot(N["t"], np.array(N["Qplus"]) / max(N["Qplus"]) * max(L["nO_D"]), label="非线性：极化电荷（归一）")
ax[1].set_xlabel("t"); ax[1].legend(fontsize=8); ax[1].set_title("拓扑与极化电荷随时间", fontsize=10)
plt.tight_layout()
plt.savefig("标度律.png", dpi=110)
print("done")
