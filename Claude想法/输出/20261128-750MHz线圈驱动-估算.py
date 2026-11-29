# 750 MHz 双线圈驱动方案的数量级估算（配合 20261128-750MHz双线圈驱动电路方案.md）
# 运行：python3 本文件名   （需要 numpy、scipy）
import numpy as np
from scipy.special import ellipk, ellipe

mu0 = 4e-7*np.pi; c = 2.998e8
f = 750e6; w = 2*np.pi*f; k = w/c; lam = c/f
rho = 1.68e-8                       # 铜电阻率
delta = np.sqrt(2*rho/(w*mu0))      # 趋肤深度
R_cap = 0.1                         # 调谐电容等效串联电阻（估计值）

def M(a, d):
    """两个同轴、等半径 a 的圆环，间距 d 的互感（准静态，精确椭圆积分）"""
    m = 4*a*a/((2*a)**2 + d**2); kk = np.sqrt(m)
    return mu0*a*((2/kk - kk)*ellipk(m) - 2/kk*ellipe(m))

def loop(a, b):
    L = mu0*a*(np.log(8*a/b) - 2)
    Rl = rho*(2*np.pi*a)/(2*np.pi*b*delta)
    Rr = 20*np.pi**2*(2*np.pi*a/lam)**4
    return L, Rl, Rr

print(f"波长 {lam*100:.1f} cm，k = {k:.2f} /m，铜趋肤深度 {delta*1e6:.2f} um\n")
for a in [0.010, 0.015]:
    b = 1.5e-3                       # 3 mm 铜管
    L, Rl, Rr = loop(a, b); R = Rl + Rr + R_cap; X = w*L
    print(f"环半径 {a*100:.1f} cm：L={L*1e9:.1f} nH，X={X:.0f} Ω，C={1/(w*w*L)*1e12:.2f} pF，"
          f"R损耗={Rl:.3f}，R辐射={Rr:.3f}，R总≈{R:.2f} Ω，Q≈{X/R:.0f}")
    for I in [1, 2, 3]:
        print(f"   I={I} A(rms)：环耗散 {I*I*R:.1f} W（其中辐射 {I*I*Rr:.1f} W），电容两端 {I*X:.0f} V(rms)")
    for d in [0.02, 0.03, 0.05]:
        h = 1e-6; dM = (M(a, d+h) - M(a, d-h))/(2*h)
        x = k*d
        g = np.exp(1j*x)*(-3 + 3j*x + x*x)/(-3)     # 偶极近似下推迟修正因子（相对准静态）
        F1A = abs(dM)                               # 两环各 1 A rms、同相时的平均力
        # 推迟导致的周期平均净力（偶极近似），φ=90°，I=3 A rms
        m = 3*np.sqrt(2)*np.pi*a*a
        Img = (mu0/(2*np.pi))*np.imag(np.exp(1j*x)*(-3 + 3j*x + x*x))/d**4
        print(f"   d={d*100:.0f} cm：M={M(a,d)*1e9:.2f} nH，ωM={w*M(a,d):.1f} Ω，耦合系数={M(a,d)/L:.3f}，"
              f"F(各1A)={F1A*1e6:.3f} uN，F(各3A)={9*F1A*1e6:.2f} uN={9*F1A/9.81e-6:.3f} mg，"
              f"kd={x:.2f}，推迟使力增大 {100*(abs(g)-1):.1f}%，净力(3A,90°)≈{abs(m*m*Img)*1e9:.1f} nN")
    print()
