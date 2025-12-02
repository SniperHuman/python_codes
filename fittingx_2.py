import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

tyokkei = 45.01
x_1 =np.array([round(2*i/tyokkei,2) for i in [0.0, -1.0, 1.5, 0.5, 5.5, 7.5, 20.0, 48.0, 64.0, 73.0, 70.0, 50.0, 32.5, -16.0, -37.0, -37.0, -33.5, -13.0, 26.0, 60.5, 81.5, 83.5, 74.0, 47.0, 6.5, -28.0, -43.5, -46.0, -37.5, -9.5, 26.5, 59.5, 75.0, 76.5, 64.0, 32.0, -8.0, -40.0, -58.5, -61.5, -54.5]])
t_1 = np.array([round(i*0.05,2) for i in range(len(x_1))])

def func(t, A, B, w, C,phi):
    return A*np.sin(w*t+phi) + B*t + C

w0 = 2 * np.pi / 0.5 
p0 = [2, 1, w0, 0, 0]

popt, _ = curve_fit(func, t_1, x_1, p0=p0)
A_fit, B_fit, w_fit, C_fit, D_fit = popt

print(f"A = {A_fit:.4f}, B = {B_fit:.4f}, ω = {w_fit:.4f}, C = {C_fit:.4f}, phi = {D_fit:.4f}")

t_dense = np.linspace(min(t_1), max(t_1), 500)
y_fit = func(t_dense, *popt)

fig, ax = plt.subplots(figsize=(8, 6))
ax.plot(t_1, x_1, 'o', color='blue', label='x_1 data')
ax.plot(t_dense, y_fit, 'r-', linewidth=2, label=r'$A\sin(\omega t)+B\cos(\omega t)+C+Dt$')
ax.set_xlabel('t (s)')
ax.set_ylabel('x (cm)')
ax.set_title('図1.1　時刻tにおけるコインの水平方向距離 x(cm)')
ax.legend()
plt.grid(True)
plt.show()
