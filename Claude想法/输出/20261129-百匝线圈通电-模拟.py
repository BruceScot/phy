# 直径 1 m、100 匝线圈接通 10 A 直流时的暂态：逐匝集总参数梯形网络（变压器绕组冲击分析的标准模型）
# 每一匝 = 一个电感（与所有其他匝有互感）+ 匝电阻；相邻匝之间有匝间电容；绕组表面的匝对周围有对地电容。
# 线性时不变系统，用矩阵指数精确求解。输出每一匝的电流和中心附近两点的磁场，供演示页面读取。
# 运行：python3 本文件名 [输出json路径]    需要 numpy、scipy
import sys, json, base64
import numpy as np
from scipy.special import ellipk, ellipe
from scipy.linalg import expm, solve

mu0 = 4e-7*np.pi; eps0 = 8.854e-12
a0 = 0.5            # 平均半径 m
N = 100
rw = 0.69e-3        # 铜线半径（1.5 mm² 导线）
rho = 1.72e-8
I_final = 10.0
Rs, Ls = 0.1, 1.0e-6          # 电源内阻与引线电感（估计）

def M_loops(a, b, dz):
    m = 4*a*b/((a+b)**2 + dz**2); k = np.sqrt(m)
    return mu0*np.sqrt(a*b)*((2/k - k)*ellipk(m) - 2/k*ellipe(m))

def loop_field(a, z0, rho_p, z_p):
    """半径 a、位于 z0 的圆环，单位电流，在 (rho_p, z_p) 处的 (B_rho, B_z)"""
    z = z_p - z0
    if rho_p < 1e-9:
        return 0.0, mu0*a*a/(2*(a*a + z*z)**1.5)
    m = 4*a*rho_p/((a + rho_p)**2 + z*z); K, E = ellipk(m), ellipe(m)
    pre = mu0/(2*np.pi*np.sqrt((a + rho_p)**2 + z*z))
    Bz = pre*(K + (a*a - rho_p**2 - z*z)/((a - rho_p)**2 + z*z)*E)
    Br = pre*z/rho_p*(-K + (a*a + rho_p**2 + z*z)/((a - rho_p)**2 + z*z)*E)
    return Br, Bz

def geometry(kind):
    if kind == 'bundle':      # 10 层 × 每层 10 匝，逐层来回绕，导线中心距 1.5 mm
        p = 1.5e-3; pos = []
        for k in range(N):
            layer, i = divmod(k, 10)
            j = i if layer % 2 == 0 else 9 - i
            pos.append((a0 + (layer - 4.5)*p, (j - 4.5)*p))
        Cpm, gap = 50e-12, p           # 相邻（接触）导线间电容约 50 pF/m（估计）
    else:                      # 单层螺线管，匝距 3 mm，长约 30 cm
        p = 3e-3; pos = [(a0, (k - 49.5)*p) for k in range(N)]
        Cpm, gap = np.pi*eps0/np.arccosh(p/(2*rw)), p
    return np.array(pos), Cpm, gap

def build(kind, Rp):
    pos, Cpm, gap = geometry(kind)
    r, z = pos[:, 0], pos[:, 1]
    L = np.zeros((N, N))
    for i in range(N):
        for j in range(N):
            if i == j: L[i, i] = mu0*r[i]*(np.log(8*r[i]/rw) - 1.75)
            else: L[i, j] = M_loops(r[i], r[j], z[i] - z[j])
    Rt = rho*2*np.pi*r/(np.pi*rw**2)
    # 电容：节点 0..N（N 接地）。匝 k（0 起）连接节点 k 与 k+1。
    nn = N + 1; C = np.zeros((nn, nn))
    def addC(n1, n2, c):
        C[n1, n1] += c; C[n2, n2] += c; C[n1, n2] -= c; C[n2, n1] -= c
    def addCg(n1, c): C[n1, n1] += c
    for i in range(N):
        for j in range(i + 1, N):
            d = np.hypot(r[i] - r[j], z[i] - z[j])
            if d < 1.01*gap:            # 只计最近邻导线
                c = Cpm*2*np.pi*a0
                addC(i, j, c/2); addC(i + 1, j + 1, c/2)
    # 对地（周围环境）电容：束的外表面或螺线管每匝约 3 pF / 2 pF（估计）
    for i in range(N):
        if kind == 'bundle':
            surf = (i // 10 in (0, 9)) or ((i % 10) in (0, 9))
            cg = 3e-12 if surf else 0.0
        else: cg = 2e-12
        addCg(i, cg/2); addCg(i + 1, cg/2)
    addCg(0, 20e-12)                    # 引线与电源端子
    Cn = C[:N, :N]                      # 节点 N 接地
    # 状态 x = [I_0..I_{N-1}, V_0..V_{N-1}, I_s]
    nx = 2*N + 1; E = np.zeros((nx, nx)); A = np.zeros((nx, nx)); b = np.zeros(nx)
    E[:N, :N] = L; E[N:2*N, N:2*N] = Cn; E[-1, -1] = Ls
    for k in range(N):
        # L dI/dt = V_k - V_{k+1} - R I_k
        A[k, N + k] += 1
        if k + 1 < N: A[k, N + k + 1] -= 1
        A[k, k] -= Rt[k]
        # 节点电流：I_k 离开节点 k，进入节点 k+1；并联损耗电阻 Rp 同理
        A[N + k, k] -= 1
        if k + 1 < N: A[N + k + 1, k] += 1
        for (n1, s1) in ((k, 1), (k + 1, -1)):
            if n1 < N:
                A[N + n1, N + k] -= s1/Rp*1.0 if True else 0
                if k + 1 < N: A[N + n1, N + k + 1] += s1/Rp
    # 电源：Ls dIs/dt = V0 - Rs Is - V_0 ；Is 进入节点 0
    V0 = I_final*(Rt.sum() + Rs)
    A[-1, -1] = -Rs; A[-1, N] = -1; b[-1] = V0
    A[N, -1] += 1
    F = solve(E, A); g = solve(E, b)
    return dict(F=F, g=g, L=L, Rt=Rt, V0=V0, pos=pos, Cn=Cn)

def run(kind, Rp, times):
    S = build(kind, Rp)
    F, g = S['F'], S['g']
    xss = -solve(F, g)
    I = np.zeros((len(times), N)); Is = np.zeros(len(times))
    for n, t in enumerate(times):
        x = xss - expm(F*t) @ xss
        I[n] = x[:N]; Is[n] = x[-1]
    return S, I, Is, xss

if __name__ == '__main__':
    times = np.logspace(-8, -1, 561)
    out = {'times': times.tolist(), 'N': N, 'a': a0, 'I_final': I_final, 'geom': {}}
    pts = {'axis10': (0.0, 0.10), 'plane10': (0.10, 0.0), 'center': (0.0, 0.0)}
    for kind in ['bundle', 'solenoid']:
        Rp = 3e3 if kind == 'bundle' else 3e3
        S, I, Is, xss = run(kind, Rp, times)
        pos = S['pos']
        Ltot = S['L'].sum(); Rtot = S['Rt'].sum() + Rs
        print(f"[{kind}] L 总 = {Ltot*1e3:.2f} mH，R 总 = {Rtot:.2f} Ω，L/R = {Ltot/Rtot*1e3:.2f} ms，电源电压 {S['V0']:.1f} V，"
              f"稳态电流 {xss[:N].mean():.3f} A")
        # 最低自谐振：F 的特征值
        ev = np.linalg.eigvals(S['F']); osc = ev[np.abs(ev.imag) > 1]
        fr = np.sort(np.abs(osc.imag))/(2*np.pi)
        sl = osc[np.argmin(np.abs(osc.imag))]
        print(f"   最低振荡频率 {fr[0]/1e3:.1f} kHz，其衰减时间 {-1/sl.real*1e6:.1f} μs；最高 {fr[-1]/1e6:.1f} MHz")
        fields = {}
        for name, (rp, zp) in pts.items():
            bz = np.array([loop_field(pos[k, 0], pos[k, 1], rp, zp)[1] for k in range(N)])
            fields[name] = (I @ bz).tolist()
            print(f"   {name}: 稳态 B = {xss[:N] @ bz*1e3:.4f} mT")
        for tt in [1e-7, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2]:
            n = np.argmin(np.abs(times - tt))
            print(f"   t={times[n]:.1e} s：电源电流 {Is[n]:.4f} A，第1/50/100匝 {I[n,0]:.4f}/{I[n,49]:.4f}/{I[n,99]:.4f} A，"
                  f"B(轴上10cm) = {fields['axis10'][n]*1e3:.5f} mT")
        out['geom'][kind] = {
            'pos': pos.tolist(), 'Is': Is.tolist(), 'B': fields,
            'I_b64': base64.b64encode(I.astype('<f4').tobytes()).decode(),
            'L_mH': Ltot*1e3, 'R': Rtot, 'tau_ms': Ltot/Rtot*1e3, 'V0': S['V0'],
            'f0_kHz': fr[0]/1e3, 'decay_us': -1/sl.real*1e6}
    if len(sys.argv) > 1:
        json.dump(out, open(sys.argv[1], 'w'))
        print('已写出', sys.argv[1])
