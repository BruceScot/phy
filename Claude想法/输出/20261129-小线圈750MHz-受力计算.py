# 线圈 1：单匝，直径 10 cm，通 750 MHz 正弦电流（峰值 10 A，假定沿圆周均匀）；
# 线圈 2：100 匝，直径 20 cm，始终通 10 A 直流；两线圈同轴、相距 10 cm。
# 计算：稳态时两线圈受力的幅度与相位；接通过程中线圈 2 受力；辐射、电压、感应电流的量级。
# 运行：python3 本文件名   需要 numpy、scipy
import numpy as np
from scipy.special import ellipk, ellipe
mu0 = 4e-7*np.pi; c = 2.998e8
a1, a2, d, N2, I2, I1 = 0.05, 0.10, 0.10, 100, 10.0, 10.0
f = 750e6; w = 2*np.pi*f; k = w/c; lam = c/f; P = 1/f
rw = 0.69e-3

def M(a, b, z):
    m = 4*a*b/((a+b)**2 + z*z); kk = np.sqrt(m)
    return mu0*np.sqrt(a*b)*((2/kk - kk)*ellipk(m) - 2/kk*ellipe(m))
h = 1e-7; dM = (M(a1, a2, d+h) - M(a1, a2, d-h))/(2*h)
F0 = abs(N2*I1*I2*dM)
print(f"波长 {lam*100:.1f} cm，周期 {P*1e9:.3f} ns；线圈 1 周长 {2*np.pi*a1*100:.1f} cm = {2*np.pi*a1/lam:.2f} λ，线圈 2 每匝周长 {2*np.pi*a2/lam:.2f} λ，间距 = {d/lam:.2f} λ")
print(f"准静态力幅度 F0 = {F0*1e3:.2f} mN（对应线圈 1 电流 10 A）")

phi = np.linspace(0, 2*np.pi, 1441)[:-1]; dphi = phi[1] - phi[0]
R = np.sqrt((a2 - a1*np.cos(phi))**2 + (a1*np.sin(phi))**2 + d*d)
wgt = a1*d*np.cos(phi)*dphi
# 稳态复振幅：I1 = Re[I e^{-iωt}] → B_x 复振幅 ∝ Σ (1/R^3 − iω/(cR^2)) e^{ikR}
G = np.sum((1/R**3 - 1j*w/(c*R**2))*np.exp(1j*k*R)*wgt)/np.sum(wgt/R**3)
amp, lag = abs(G), np.angle(G)
print(f"稳态：线圈 2 受力幅度 = {amp:.3f} F0 = {amp*F0*1e3:.2f} mN，相位比线圈 1 电流落后 {np.degrees(lag):.1f}°（{lag/w*1e9:.3f} ns）")
print(f"      线圈 1 受力幅度 = F0 = {F0*1e3:.2f} mN，与自身电流同相")
# 两力之和（吸引为正：f1 = F0 cos ωt，f2 = amp F0 cos(ωt − lag)）
S = 1 - G   # f1 − f2 的复振幅（以 F0 为单位）
print(f"      两力之差 f1 − f2（进入场中的动量变化率）幅度 = {abs(S):.3f} F0 = {abs(S)*F0*1e3:.2f} mN；周期平均为 0")
print(f"      准静态近似下两者应相同；推迟使二者在每一瞬间都不同")

# 接通过程：线圈 1 电流 = 10·env(t)·sin ωt
def sm(x):
    x = np.clip(x, 0, 1); return 35*x**4 - 84*x**5 + 70*x**6 - 20*x**7
def dsm(x):
    x = np.clip(x, 0, 1); return 140*x**3 - 420*x**4 + 420*x**5 - 140*x**6
def I1t(t, Tr):
    if Tr <= 0:
        e = (t > 0).astype(float); de = 0*t
    else:
        e = sm(t/Tr); de = dsm(t/Tr)/Tr
    return I1*e*np.sin(w*t), I1*(de*np.sin(w*t) + e*w*np.cos(w*t))
def f2(t, Tr):
    tr = t - R/c; I, dI = I1t(tr, Tr)
    return np.sum((I/R**3 + dI/(c*R**2))*wgt)/np.sum(wgt/R**3)*F0/I1   # 吸引为正
Rmin, Rmax = R.min(), R.max()
print(f"\n线圈 2 开始受力 {Rmin/c*1e9:.3f} ns，消息扫过整个线圈 2 到 {Rmax/c*1e9:.3f} ns（{(Rmax-Rmin)/c/P:.2f} 个周期）")
for Tr in [0, 4*P]:
    ts = np.linspace(0, Tr + 6*P, 3000); F = np.array([f2(t, Tr) for t in ts])
    print(f"接通方式 {'突然（正弦从零开始）' if Tr==0 else '4 个周期平滑接通'}：最大 |f2| = {np.abs(F).max()*1e3:.2f} mN；"
          f"最后两个周期的平均 = {F[ts > Tr + 4*P].mean()*1e3:.4f} mN")

# 工程量级
L1 = mu0*a1*(np.log(8*a1/rw) - 2)
Rr = 20*np.pi**2*(2*np.pi*a1/lam)**4
print(f"\n线圈 1：电感约 {L1*1e9:.0f} nH，感抗 {w*L1:.0f} Ω；10 A 峰值时环上感应电压峰值约 {w*L1*I1/1e3:.1f} kV")
print(f"       小环辐射电阻公式给出 {Rr:.0f} Ω（周长已达 0.79 λ，公式只作量级参考），辐射功率约 ½I²R = {0.5*I1**2*Rr/1e3:.1f} kW，"
      f"对应辐射压力上限 P/c = {0.5*I1**2*Rr/c*1e6:.0f} μN")
# 线圈 2 中的射频感应电流（把整个绕组在射频下近似看作一个闭合导体环，量级估计）
Lring = mu0*a2*(np.log(8*a2/5e-3) - 2)
emf = w*M(a1, a2, d)*I1
Iind = emf/(w*Lring)
print(f"线圈 2（射频下近似为一个闭合环）：单匝感应电动势峰值约 {emf:.0f} V，感应射频电流约 {Iind:.2f} A（量级估计）")
print(f"       它与线圈 1 电流相互作用的平均力约 ½·I1·Iind·|dM/dz| = {0.5*I1*Iind*abs(dM)*1e6:.2f} μN（排斥，量级估计）")
m2 = N2*2*np.pi*a2*np.pi*rw**2*8960
print(f"线圈 2 质量约 {m2:.2f} kg；{amp*F0*1e3:.1f} mN、750 MHz 的力引起的振动振幅约 {amp*F0/(m2*w*w):.1e} m")
