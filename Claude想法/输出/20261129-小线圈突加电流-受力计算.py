# 线圈 1：单匝，直径 10 cm；线圈 2：100 匝，直径 20 cm，通 10 A，同轴相距 10 cm。
# 线圈 1 电流从 0 突增到 10 A 时，线圈 2 受力随时间的变化：
#   (1) 纳秒尺度：推迟场（Jefimenko 公式对线圈 1 圆环积分，精确）；
#   (2) 微秒到毫秒：线圈 2 中的感应电流（楞次定律）。
# 运行：python3 本文件名   需要 numpy、scipy
import numpy as np
from scipy.special import ellipk, ellipe
mu0 = 4e-7*np.pi; c = 2.998e8
a1, a2, d = 0.05, 0.10, 0.10
N2, I1f, I2 = 100, 10.0, 10.0
rw = 0.69e-3; rho = 1.72e-8

def M(a, b, z):
    m = 4*a*b/((a+b)**2 + z*z); k = np.sqrt(m)
    return mu0*np.sqrt(a*b)*((2/k - k)*ellipk(m) - 2/k*ellipe(m))
h = 1e-7; dM = (M(a1, a2, d+h) - M(a1, a2, d-h))/(2*h)
F_static = N2*I1f*I2*dM
print(f"单匝互感 M = {M(a1,a2,d)*1e9:.2f} nH，总互感 N2·M = {N2*M(a1,a2,d)*1e6:.3f} μH，dM/dz = {dM*1e9:.1f} nH/m")
print(f"稳态力 F = N2·I1·I2·dM/dz = {F_static*1e3:.2f} mN（负号 = 吸引）")

# 推迟时间范围
Rmin = np.hypot(a2-a1, d); Rmax = np.hypot(a2+a1, d)
print(f"线圈 1 导线到线圈 2 导线的距离 {Rmin*100:.1f}–{Rmax*100:.1f} cm，光速传播 {Rmin/c*1e9:.3f}–{Rmax/c*1e9:.3f} ns")

# 线圈 1 电感，以及"突然"到 10 A 需要的电压
L1 = mu0*a1*(np.log(8*a1/rw) - 1.75)
print(f"线圈 1 电感约 {L1*1e9:.0f} nH；1 ns 内升到 10 A 需约 {L1*10/1e-9:.0f} V，1 μs 内需约 {L1*10/1e-6:.2f} V")

# 平滑台阶（7 次多项式）
def sm(x):
    x = np.clip(x, 0, 1); return 35*x**4 - 84*x**5 + 70*x**6 - 20*x**7
def dsm(x):
    x = np.clip(x, 0, 1); return 140*x**3 - 420*x**4 + 420*x**5 - 140*x**6

phi = np.linspace(0, 2*np.pi, 721)[:-1]; dphi = phi[1]-phi[0]
Rv = np.sqrt((a2 - a1*np.cos(phi))**2 + (a1*np.sin(phi))**2 + d*d)
def F2(t, T):
    """线圈 2 受力（z 向，负 = 吸引），线圈 1 电流在 [0,T] 内平滑升到 I1f"""
    tr = t - Rv/c
    I = I1f*sm(tr/T); dI = I1f*dsm(tr/T)/T
    Bx = mu0/(4*np.pi)*np.sum((I/Rv**3 + dI/(c*Rv**2))*a1*d*np.cos(phi))*dphi
    return -N2*I2*2*np.pi*a2*Bx
print(f"\n检验：t→∞ 时推迟公式给出 {F2(1e-6, 1e-10)*1e3:.2f} mN，应与稳态力一致")

for T in [0.05e-9, 0.5e-9, 5e-9]:
    ts = np.linspace(0, T + 1.0e-9, 4000)
    F = np.array([F2(t, T) for t in ts])/F_static
    i0 = np.argmax(np.abs(F) > 1e-4)
    print(f"\n线圈 1 上升时间 T = {T*1e9:.2f} ns：线圈 2 受力从 t = {ts[i0]*1e9:.3f} ns 开始；"
          f"最大值 {F.max():.2f} F0，最小值 {F.min():.2f} F0")
    for tt in [0.3e-9, 0.4e-9, 0.5e-9, 0.6e-9, 0.8e-9, T+0.6e-9, T+1e-9]:
        print(f"   t = {tt*1e9:5.2f} ns：F2/F0 = {F2(tt, T)/F_static:7.3f}")

# 感应电流：线圈 2 由电压源供电（串联电阻 R2）
L2 = mu0*N2**2*a2*(np.log(8*a2/5e-3) - 2)    # 紧密绕组，等效截面半径约 5 mm
R2 = rho*N2*2*np.pi*a2/(np.pi*rw**2)
Mt = N2*M(a1, a2, d)
dI2 = -Mt*I1f/L2
print(f"\n线圈 2：L2 ≈ {L2*1e3:.2f} mH，R2 ≈ {R2:.2f} Ω，L2/R2 ≈ {L2/R2*1e3:.1f} ms")
print(f"线圈 1 突增 10 A 后，线圈 2 电流（磁通守恒）变化 ΔI2 = −M·ΔI1/L2 = {dI2*1e3:.1f} mA（相对 10 A 为 {dI2/I2*100:.3f}%），"
      f"之后按 L2/R2 恢复")
print(f"受力因此先减小 {abs(dI2/I2)*100:.3f}%，即 {abs(F_static*dI2/I2)*1e6:.1f} μN")
# 线圈 2 两端的感应电压
for T in [1e-9, 1e-6]:
    print(f"线圈 1 在 {T*1e9:.0f} ns 内升到 10 A 时，线圈 2 两端感应电压约 Mt·ΔI/T = {Mt*I1f/T:.1f} V")
