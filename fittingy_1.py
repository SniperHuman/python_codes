import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

tyokkei = 45.01
x = np.array([round(2*i/tyokkei,2)for i in [0.5, -0.5, -0.5, -2.5, -4.5, -9.5, -22.0, -40.0, -48.5, -52.0, -66.0, -93.5, -120.5, -134.0, -132.0, -138.5, -166.5, -190.5, -207.0, -211.5, -210.5, -218.0, -248.5, -278.5, -294.0, -294.5, -297.0, -312.0, -341.5, -372.5, -387.0, -387.5, -388.0, -410.0, -445.0, -468.0, -477.5, -472.5, -474.5, -503.0, -533.0, -559.5]])

t = np.array([0.05*i for i in range(len(x))])   # 秒

def model(t, a, b, c, A, f, phi):
    return a*t**2 + b*t + c + A*np.sin(2*np.pi*f*t + phi)

A0 = (np.max(x)-np.min(x))/6
f0 = 3.4
p0 = [-1.0, 60.0, -30.0, A0, f0, 1.0]
popt, pcov = curve_fit(model, t, x, p0=p0, maxfev=20000)
a,b,c,A,f,phi = popt

print("フィット結果:")
print(f"a={a:.5f}, b={b:.5f}, c={c:.5f}, A={A:.5f}, f={f:.5f}, phi={phi:.5f}")

print(model(2,a,b,c,A,f,phi))
y_fit = model(t, *popt)
rmse = np.sqrt(np.mean((x-y_fit)**2))
print(f"RMSE = {rmse:.5f}")
print(np.pi*2*f)
t_fine = np.linspace(t[0], t[-1], 800)
plt.figure(figsize=(9,4))
plt.scatter(t, x, label='data', color='blue')
plt.plot(t_fine, model(t_fine, *popt), 'r-', label='fit', linewidth=2)
plt.xlabel("t [s]")
plt.ylabel("y [cm]")
plt.title(f"Quad + Sin fit (RMSE={rmse:.3f})")
plt.legend()
plt.grid(True)
plt.show()