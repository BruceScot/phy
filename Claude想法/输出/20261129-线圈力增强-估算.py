# 线圈力增强方案的数量级估算（配合 20261129-线圈力增强与动态过程.md）
# 运行：python3 本文件名   （需要 numpy、scipy）
import numpy as np
from scipy.special import ellipk, ellipe
mu0 = 4e-7*np.pi; c = 2.998e8; rho = 1.68e-8
f = 750e6; k = 2*np.pi*f/c; lam = c/f

def M(a, b, d):
    """同轴圆环（半径 a、b，轴向间距 d）的互感，准静态精确公式"""
    m = 4*a*b/((a+b)**2 + d**2); kk = np.sqrt(m)
    return mu0*np.sqrt(a*b)*((2/kk - kk)*ellipk(m) - 2/kk*ellipe(m))
def dMdz(a, b, d, h=1e-7):
    return (M(a, b, d+h) - M(a, b, d-h))/(2*h)

print("== 1. 正弦方案：两个 1.5 cm 单匝环、各 3 A rms、同相，力随间距的变化 ==")
a = 0.015
for d in [0.003, 0.005, 0.01, 0.02, 0.03, 0.05, 0.10, 0.20, 0.40]:
    F = 9*abs(dMdz(a, a, d))
    x = k*d; g = abs(np.exp(1j*x)*(-3 + 3j*x + x*x))/3   # 偶极近似下推迟因子（仅 d>>a 时可信）
    note = f"，推迟因子 {g:.2f}" if d >= 0.05 else ""
    print(f"  d={d*100:5.1f} cm  F={F*1e6:9.3f} uN = {F/9.81e-6:8.4f} mg{note}")

print("\n== 2. 推荐方案：大线圈（单匝，半径 2 cm）通梯形脉冲，小线圈（多匝）通直流 ==")
A = 0.02
def grad_ring(A, z):            # 单匝圆环轴上 dBz/dz（每安培）
    R = np.hypot(A, z); return -1.5*mu0*A*A*z/R**5
zs = np.linspace(0.001, 0.05, 2000); gz = np.abs(grad_ring(A, zs))
z0 = zs[np.argmax(gz)]
print(f"  轴上梯度最大处 z = {z0*100:.2f} cm（理论 A/2），每安培梯度 {gz.max()*1e3:.3f} mT/m")
a2 = 0.005; N2 = 50; I2 = 1.0
m2 = N2*I2*np.pi*a2**2
Ipk = 30.0; tr = 30e-9; tflat = 100e-9; Tp = 400e-9
Iavg = Ipk*(tflat + tr)/Tp                              # 梯形：上升、平顶、下降（各 tr）
Irms2 = Ipk**2*(tflat + 2*tr/3)/Tp
F_avg = m2*gz.max()*Iavg; F_pk = m2*gz.max()*Ipk
print(f"  小线圈 {N2} 匝、半径 {a2*100} cm、{I2} A 直流：磁矩 {m2*1e3:.2f} mA·m²")
print(f"  脉冲：峰值 {Ipk} A，上升/下降 {tr*1e9:.0f} ns，平顶 {tflat*1e9:.0f} ns，周期 {Tp*1e9:.0f} ns；平均电流 {Iavg:.1f} A")
print(f"  平均力 {F_avg*1e6:.1f} uN = {F_avg/9.81e-6:.2f} mg；峰值力 {F_pk*1e6:.0f} uN；小线圈电流反向，读数变化 {2*F_avg/9.81e-6:.1f} mg")
# 大线圈参数
b = 1.5e-3; L1 = mu0*A*(np.log(8*A/b) - 2); Ls = 10e-9
for V in [50, 80, 400]:
    print(f"  母线 {V} V：dI/dt = {V/(L1+Ls)/1e9:.2f} A/ns，升到 {Ipk:.0f} A 需 {Ipk*(L1+Ls)/V*1e9:.1f} ns（L1={L1*1e9:.0f} nH + 杂散 {Ls*1e9:.0f} nH）")
d10 = np.sqrt(2*rho/(2*np.pi*10e6*mu0)); R1 = rho*2*np.pi*A/(2*np.pi*b*d10)
print(f"  大线圈电阻（10 MHz 趋肤）约 {R1*1e3:.0f} mΩ，耗散约 {Irms2*R1:.1f} W；每个脉冲磁能 {0.5*L1*Ipk**2*1e6:.0f} uJ")
# 绕数的取舍：固定电压和上升时间，N 匝时可达到的安匝数
print("  固定 80 V、30 ns 上升：", end="")
for N in [1, 2, 4]:
    LN = N*N*L1 + Ls; I = 80*tr/LN; print(f" N={N}: {N*I:.0f} 安匝", end=";")
print()
# 小线圈：电感、互感、感应电压与电流扰动
r_in = 0.226; l_in = 0.118; b_in = 0.059          # 平均半径、长度、厚度（英寸）
L2 = 0.8*r_in**2*N2**2/(6*r_in + 9*l_in + 10*b_in)*1e-6   # Wheeler 多层线圈公式
R = np.hypot(A, z0); M12 = mu0*A*A*N2*np.pi*a2**2/(2*R**3)
print(f"  小线圈电感约 {L2*1e6:.0f} uH，互感约 {M12*1e9:.0f} nH；脉冲上升时小线圈两端感应电压 {M12*Ipk/tr:.0f} V，"
      f"若小线圈回路闭合（经旁路电容），电流扰动 {M12*Ipk/L2*1e3:.0f} mA（相对 {I2} A 为 {M12*Ipk/L2/I2*100:.0f}%）")
# 推迟时间
print(f"  大线圈导线到小线圈中心的推迟时间 R/c = {R/c*1e12:.0f} ps；上升时间 {tr*1e9:.0f} ns，(τ/T)^2 = {(R/c/tr)**2:.1e}")

print("\n== 3. 直流对照：同样两个 1.5 cm 单匝环、间隙 3 mm、各 30 A 直流 ==")
F = 900*abs(dMdz(0.015, 0.015, 0.003)); print(f"  F = {F*1e3:.2f} mN")
