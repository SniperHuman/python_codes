import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

tyokkei = 45.01
raw_vals = [0.5, -0.5, -4.0, -5.5, -7.5, -16.0, -35.0, -46.5, -53.0, -62.5, -80.5,
            -108.0, -131.0, -133.5, -131.5, -145.0, -168.0, -194.0, -214.5, -216.0,
            -216.5, -226.5, -257.5, -285.0, -301.5, -304.5, -302.5, -315.0, -345.5,
            -374.0, -386.0, -386.0, -387.0, -399.0, -434.0, -465.0, -481.5, -486.0,
            -488.5, -499.5, -527.0]
x = np.array([2*i/tyokkei for i in raw_vals])  
t = np.array([0.05*i for i in range(len(x))])   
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