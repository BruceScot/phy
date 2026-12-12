"""T02 真空中的场线重联：二维 TE 光脉冲对撞，线性麦克斯韦与 Euler–Heisenberg 非线性真空对比。

单位：c = 1；场以 Schwinger 临界场 E_c 为单位（e = E/E_c，b = cB/E_c）；
长度以脉冲宽度为单位（EH 作用量在弱场展开中是局域的，长度单位可任选）。

拉氏量（弱场展开，Heaviside–Lorentz，自然单位）：
    L = (e^2 - b^2)/2 + eta * [ (e^2 - b^2)^2 + 7 (e.b)^2 ],   eta = alpha/(90 pi)
本构关系：D = e + 4 eta (e^2-b^2) e + 14 eta (e.b) b
          H = b + 4 eta (e^2-b^2) b - 14 eta (e.b) e
二维 TE：e = (ex, ey)，b = bz，e.b = 0。
方程：dDx/dt = dHz/dy，dDy/dt = -dHz/dx，dbz/dt = -(dey/dx - dex/dy)。
数值方法：周期区域上的谱方法求导 + RK4 时间推进。

依赖：numpy。运行：python3 simulate.py  （约一两分钟）
输出：results.json，frames.json（供演示页使用）
"""
import json
import numpy as np

ALPHA = 1 / 137.035999
ETA_PHYS = ALPHA / (90 * np.pi)

LX, LY = 24.0, 24.0
NX, NY = 384, 384
x = (np.arange(NX) - NX // 2) * (LX / NX)
y = (np.arange(NY) - NY // 2) * (LY / NY)
X, Y = np.meshgrid(x, y, indexing="ij")
kx = 2 * np.pi * np.fft.fftfreq(NX, LX / NX)
ky = 2 * np.pi * np.fft.fftfreq(NY, LY / NY)
KX, KY = np.meshgrid(kx, ky, indexing="ij")
K2 = KX**2 + KY**2
K2[0, 0] = 1.0
dA = (LX / NX) * (LY / NY)


def dx(f):
    return np.real(np.fft.ifft2(1j * KX * np.fft.fft2(f)))


def dy(f):
    return np.real(np.fft.ifft2(1j * KY * np.fft.fft2(f)))


def stream(fx, fy):
    """f = (d psi/dy, -d psi/dx) 的流函数 psi（只取无散部分）。"""
    curl = np.fft.fft2(dy(fx) - dx(fy))  # = laplacian psi
    p = -curl / K2
    p[0, 0] = 0
    return np.real(np.fft.ifft2(p))


def pulse(x0, direction, amp, sx=0.5, sy=3.0, carrier=0.0, sign=1.0):
    """单个脉冲：psi 为高斯包络（可选载波），沿 x 方向以光速运动。
    右行 psi(x - t)：b = -d psi/dx；左行：b = +d psi/dx。"""
    env = np.exp(-((X - x0) ** 2) / (2 * sx**2) - Y**2 / (2 * sy**2))
    psi = env * (np.cos(carrier * (X - x0)) if carrier else 1.0)
    ex, ey = dy(psi), -dx(psi)
    b = -direction * dx(psi)
    s = sign * amp / np.max(np.hypot(ex, ey))
    return psi * s, ex * s, ey * s, b * s


def e_from_D(Dx, Dy, b, eta, iters=6):
    ex, ey = Dx.copy(), Dy.copy()
    for _ in range(iters):
        f = 1 + 4 * eta * (ex**2 + ey**2 - b**2)
        ex, ey = Dx / f, Dy / f
    return ex, ey


def rhs(state, eta):
    Dx, Dy, b = state
    ex, ey = e_from_D(Dx, Dy, b, eta)
    H = b * (1 + 4 * eta * (ex**2 + ey**2 - b**2))
    return np.array([dy(H), -dx(H), -(dx(ey) - dy(ex))])


def critical_points(psi, m, thr=0.1):
    """数 psi 的局部极值（O 点，即闭合场线的中心）。只数 |psi| 超过初始最大值 m 的 thr 倍者。"""
    cnt = 0
    for sgn in (1, -1):
        f = sgn * psi
        is_max = f > thr * m
        for sx_ in (-1, 0, 1):
            for sy_ in (-1, 0, 1):
                if sx_ == 0 and sy_ == 0:
                    continue
                is_max &= f >= np.roll(np.roll(f, sx_, 0), sy_, 1)
        cnt += int(is_max.sum())
    return cnt


def axis_reconnection(psi):
    """沿 y = 0 轴：两个最大值之间的鞍点值与最大值之比（=1 表示两环已合并成一环）。"""
    row = psi[:, NY // 2]
    i0 = np.argmax(row)
    m = row[i0]
    # 找另一个局部最大
    peaks = [i for i in range(1, NX - 1) if row[i] >= row[i - 1] and row[i] >= row[i + 1] and row[i] > 0.3 * m]
    if len(peaks) < 2:
        return 1.0, len(peaks)
    a, c = sorted(peaks, key=lambda i: -row[i])[:2]
    lo, hi = min(a, c), max(a, c)
    return float(row[lo:hi + 1].min() / min(row[a], row[c])), len(peaks)


def run(eta, amp, carrier=0.0, T=14.0, dt=0.02, frames_every=0, sign2=1.0):
    p1 = pulse(-5.0, +1, amp, carrier=carrier)
    p2 = pulse(+5.0, -1, amp, carrier=carrier, sign=sign2)
    ex = p1[1] + p2[1]
    ey = p1[2] + p2[2]
    b = p1[3] + p2[3]
    f = 1 + 4 * eta * (ex**2 + ey**2 - b**2)
    state = np.array([ex * f, ey * f, b])
    nsteps = int(round(T / dt))
    rec = {"t": [], "nO_D": [], "nO_E": [], "recon": [], "Qplus": [], "rho_max": [], "energy": []}
    frames = []
    psi0max = np.abs(stream(state[0], state[1])).max()
    for n in range(nsteps + 1):
        t = n * dt
        if n % 10 == 0 or (frames_every and n % frames_every == 0):
            Dx, Dy, bz = state
            ex, ey = e_from_D(Dx, Dy, bz, eta)
            psiD = stream(Dx, Dy)
            psiE = stream(ex, ey)
            rho = dx(ex) + dy(ey)  # 极化电荷密度（∇·D = 0）
            if n % 10 == 0:
                r, _ = axis_reconnection(psiD)
                rec["t"].append(round(t, 3))
                rec["nO_D"].append(critical_points(psiD, psi0max))
                rec["nO_E"].append(critical_points(psiE, psi0max))
                rec["recon"].append(r)
                rec["Qplus"].append(float(np.clip(rho, 0, None).sum() * dA / psi0max))
                rec["rho_max"].append(float(np.abs(rho).max()))
                e2 = ex**2 + ey**2
                rec["energy"].append(float(0.5 * (e2 + bz**2).sum() * dA))
            if frames_every and n % frames_every == 0:
                sl = (slice(None, None, 4), slice(None, None, 4))
                frames.append({"t": round(t, 3), "psi": np.round(psiD[sl] / psi0max, 4).tolist(),
                               "rho": np.round(rho[sl], 8).tolist()})
        if n == nsteps:
            break
        k1 = rhs(state, eta)
        k2 = rhs(state + 0.5 * dt * k1, eta)
        k3 = rhs(state + 0.5 * dt * k2, eta)
        k4 = rhs(state + dt * k3, eta)
        state = state + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return state, rec, frames


def scattered_fraction(sNL, sL, eta):
    """非线性与线性结果之差的能量，占总能量的比例。"""
    exN, eyN = e_from_D(*sNL, eta)
    d = (exN - sL[0]) ** 2 + (eyN - sL[1]) ** 2 + (sNL[2] - sL[2]) ** 2
    tot = sL[0] ** 2 + sL[1] ** 2 + sL[2] ** 2
    return float(d.sum() / tot.sum())


if __name__ == "__main__":
    import sys
    out = {"eta_phys": ETA_PHYS, "runs": {}, "notes": "amp = 峰值电场/E_c；eps = 4 eta amp^2；Qplus = 正极化电荷总量/初始最大流函数"}
    amp = 0.1  # 峰值电场 = 0.1 E_c
    sL, recL, framesL = run(0.0, amp, frames_every=25)
    out["runs"]["linear"] = recL
    sLo, recLo, framesLo = run(0.0, amp, frames_every=25, sign2=-1.0)
    out["runs"]["linear_opposite"] = recLo
    scat = {}
    for fac in (1, 1e3, 1e4, 3e4):
        eta = ETA_PHYS * fac
        sN, recN, framesN = run(eta, amp, frames_every=(25 if fac == 3e4 else 0))
        scat[str(fac)] = {"eta": eta, "eps": 4 * eta * amp**2,
                          "scattered_energy_fraction": scattered_fraction(sN, sL, eta),
                          "Qplus_peak": max(recN["Qplus"]), "Qplus_final": recN["Qplus"][-1],
                          "rho_max_peak": max(recN["rho_max"])}
        if fac == 3e4:
            out["runs"]["nonlinear_x3e4"] = recN
            nlframes = framesN
        print(f"eta x{fac:g}: eps={4*eta*amp**2:.3e} scat={scat[str(fac)]['scattered_energy_fraction']:.3e} "
              f"Q+peak={scat[str(fac)]['Qplus_peak']:.3e} Q+final={recN['Qplus'][-1]:.3e}", flush=True)
    out["scaling"] = scat
    eta = ETA_PHYS * 1e4
    sNo, recNo, _ = run(eta, amp, sign2=-1.0)
    out["opposite_x1e4"] = {"scattered_energy_fraction": scattered_fraction(sNo, sLo, eta),
                            "Qplus_peak": max(recNo["Qplus"])}
    print("opposite x1e4", out["opposite_x1e4"], flush=True)
    sC, recC, framesC = run(0.0, amp, carrier=2.0, frames_every=25)
    out["runs"]["linear_carrier"] = {"t": recC["t"], "nO_D": recC["nO_D"]}
    out["checks"] = {"linear_energy_rel_drift": (max(recL["energy"]) - min(recL["energy"])) / recL["energy"][0],
                     "linear_Qplus_max": max(recL["Qplus"])}
    json.dump({"x": x[::4].round(3).tolist(), "y": y[::4].round(3).tolist(), "eta_factor": 3e4,
               "linear": framesL, "linear_opposite": framesLo, "nonlinear": nlframes, "carrier": framesC},
              open("frames.json", "w"))
    json.dump(out, open("results.json", "w"), indent=1)
    print("linear nO_D", recL["nO_D"][::5]); print("opposite nO_D", recLo["nO_D"][::5]); print("carrier nO_D", recC["nO_D"][::5])
    print("linear recon", [round(r, 3) for r in recL["recon"][::5]])
    print("checks", out["checks"])
