"""T01 两线圈动量传递：数值计算与动量守恒检验。

模型：两个同轴小线圈（磁偶极子），线圈 1 位于 z=0，线圈 2 位于 z=d，磁矩沿 +z。
单位：mu0/4pi = 1，c = 1，d = 1（于是 tau = d/c = 1，eps0 = 1/(4 pi)，mu0 = 4 pi）。

对每一时刻计算：
  F1, F2      两线圈所受的相互作用力（z 分量，轴上点偶极子精确推迟解）
  flux_mid    单位时间穿过中间平面 z=d/2、进入上半空间的场动量（由麦克斯韦应力张量）
  P_low, P_up 下、上半空间中暂存的相互作用场动量 eps0 * int (E x B)_z dV
并检验：
  上半空间  F2 + dP_up/dt  = flux_mid
  下半空间  F1 + dP_low/dt = -flux_mid
  全空间    F1 + F2 + d(P_low+P_up)/dt = 0

用法：python3 simulate.py [输出 json 路径]
"""
import json
import sys
import numpy as np

MU0 = 4 * np.pi
EPS0 = 1 / (4 * np.pi)
D = 1.0


# ---------- 源：平滑通电（7 次多项式，m 的前三阶导数都连续），返回 m, m', m'' ----------
def ramp(t, T):
    t = np.asarray(t, dtype=float)
    x = np.clip(t / T, 0.0, 1.0)
    inside = (t > 0) & (t < T)
    m = 35 * x**4 - 84 * x**5 + 70 * x**6 - 20 * x**7
    md = np.where(inside, (140 * x**3 - 420 * x**4 + 420 * x**5 - 140 * x**6) / T, 0.0)
    mdd = np.where(inside, (420 * x**2 - 1680 * x**3 + 2100 * x**4 - 840 * x**5) / T**2, 0.0)
    return m, md, mdd


def const(t):
    t = np.asarray(t, dtype=float)
    return np.ones_like(t), np.zeros_like(t), np.zeros_like(t)


def source(kind, T):
    return (lambda t: ramp(t, T)) if kind == "ramp" else const


# ---------- 推迟偶极场（mu0/4pi = 1, c = 1） ----------
def dipole_fields(src, t, rho, dz):
    """偶极子位于 (0, z0)，dz = z - z0。返回 (B_rho, B_z, E_phi)。"""
    r = np.sqrt(rho**2 + dz**2)
    st, ct = rho / r, dz / r
    m, md, mdd = src(t - r)
    Br = st * ct * (3 * m / r**3 + 3 * md / r**2 + mdd / r)
    Bz = (3 * ct**2 - 1) * (m / r**3 + md / r**2) + (ct**2 - 1) * mdd / r
    Ep = -st * (md / r**2 + mdd / r)
    return Br, Bz, Ep


# ---------- 轴上相互作用力（精确） ----------
def G(src, t):
    """线圈在距离 d 处、轴上产生的 dB_z/dz 乘 m 的系数：F = m_other(t) * G。"""
    m, md, mdd = src(t - D)
    return 2 * (-3 * m / D**4 - 3 * md / D**3 - mdd / D**2)   # mu0/2pi = 2


def forces(s1, s2, t):
    F2 = s2(t)[0] * G(s1, t)
    F1 = -s1(t)[0] * G(s2, t)
    return F1, F2


# ---------- 积分网格 ----------
def geom(a, b, n, h0):
    """从 a 到 b 的几何加密节点，第一段长约 h0（靠近 a）。"""
    L = b - a
    if h0 * n >= L:
        steps = np.full(n, L / n)
    else:
        lo, hi = 1.0 + 1e-12, 2.0                  # 二分法解 h0 (q^n - 1)/(q - 1) = L
        for _ in range(200):
            q = 0.5 * (lo + hi)
            if h0 * (q**n - 1) / (q - 1) > L:
                hi = q
            else:
                lo = q
        steps = h0 * q ** np.arange(n)
    nodes = a + np.concatenate([[0], np.cumsum(steps)])
    nodes[-1] = b
    return nodes


def make_grid(R, n_rho=420, n_seg=110, n_far=160, h0=2e-4):
    rho_nodes = np.concatenate([[0.0], geom(h0, R, n_rho, h0)])
    half = geom(0.0, 0.5, n_seg, h0)                         # 0 -> 0.5，靠近 0 加密
    near0 = np.concatenate([-half[::-1], half[1:]])            # [-0.5, 0.5]，关于 z=0 对称
    near1 = near0 + 1.0                                        # [0.5, 1.5]，关于 z=1 对称
    low = -0.5 - geom(0.0, R - 0.5, n_far, 0.01)[::-1][:-1]    # [-R, -0.5)
    high = 1.5 + geom(0.0, R - 0.5, n_far, 0.01)[1:]           # (1.5, 1+R]
    z_nodes = np.concatenate([low, near0, near1[1:], high])
    rc = 0.5 * (rho_nodes[1:] + rho_nodes[:-1]); dr = np.diff(rho_nodes)
    zc = 0.5 * (z_nodes[1:] + z_nodes[:-1]); dzs = np.diff(z_nodes)
    RHO, Z = np.meshgrid(rc, zc)
    W = 2 * np.pi * RHO * np.outer(dzs, dr)                    # 体积元
    return RHO, Z, W, rc, dr


def run(kind1, kind2, T, n_t=None, grid_scale=1.0):
    s1, s2 = source(kind1, T), source(kind2, T)
    if n_t is None:
        n_t = int((T + 3.5) / 0.0055) + 1
    t = np.linspace(-0.5, T + 3.0, n_t)
    R = t[-1] + 2.5
    RHO, Z, W, rc, dr = make_grid(R, n_rho=int(420 * grid_scale), n_seg=int(110 * grid_scale),
                                  n_far=int(160 * grid_scale))
    upper = Z > 0.5
    F1, F2 = forces(s1, s2, t)
    P_up = np.zeros(n_t); P_low = np.zeros(n_t); flux = np.zeros(n_t)
    for i, ti in enumerate(t):
        B1r, B1z, E1 = dipole_fields(s1, ti, RHO, Z)
        B2r, B2z, E2 = dipole_fields(s2, ti, RHO, Z - D)
        g = -EPS0 * (E1 * B2r + E2 * B1r)                      # 相互作用动量密度 g_z
        gw = g * W
        P_up[i] = gw[upper].sum(); P_low[i] = gw[~upper].sum()
        # 中间平面 z = 1/2 上的相互作用应力 T_zz
        b1r, b1z, e1 = dipole_fields(s1, ti, rc, 0.5)
        b2r, b2z, e2 = dipole_fields(s2, ti, rc, -0.5)
        Tzz = (b1z * b2z - b1r * b2r) / MU0 - EPS0 * e1 * e2
        flux[i] = -(Tzz * 2 * np.pi * rc * dr).sum()          # 进入上半空间的 z 动量流
    dt = t[1] - t[0]
    dPu, dPl = np.gradient(P_up, dt), np.gradient(P_low, dt)
    res_up = F2 + dPu - flux
    res_low = F1 + dPl + flux
    res_tot = F1 + F2 + dPu + dPl
    return dict(t=t, F1=F1, F2=F2, flux=flux, P_up=P_up, P_low=P_low,
                res_up=res_up, res_low=res_low, res_tot=res_tot)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "results.json"
    F0 = 6.0                                                  # 静态吸引力大小 3 mu0 m1 m2 / (2 pi d^4)
    data = {"units": "mu0/4pi=1, c=1, d=1; 力以 F0=6 归一化, 动量以 F0*tau 归一化", "cases": []}
    for kind2, label in (("const", "A"), ("ramp", "B")):
        for T in (0.5, 1.0, 2.0, 4.0):
            r = run("ramp", kind2, T)
            rel = lambda a: float(np.max(np.abs(a[2:-2])) / F0)
            info = {"scenario": label, "T": T,
                    "max_res_up": rel(r["res_up"]), "max_res_low": rel(r["res_low"]),
                    "max_res_tot": rel(r["res_tot"]),
                    "max_imbalance": float(np.max(np.abs(r["F1"] + r["F2"])) / F0),
                    "final_flux": float(r["flux"][-1] / F0), "final_F2": float(r["F2"][-1] / F0)}
            print(info)
            step = max(1, len(r["t"]) // 360)                 # 输出降采样；残差已在全分辨率下计算
            for k, v in r.items():
                v = v[::step]
                info[k] = np.round(v if k == "t" else v / F0, 6).tolist()
            data["cases"].append(info)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    print("写入", out)


if __name__ == "__main__":
    main()
