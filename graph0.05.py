import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import math
import japanize_matplotlib
import pandas as pd

def get_vec(array):
    v_vec = []
    for i in range(len(array)-1):
        v = round((array[i+1]-array[i])/0.05,2)
        v_vec.append(v)
    return v_vec
plt.rcParams['font.size'] = 16
FONTSIZE = 20
tyokkei = 45.01
x_1 = np.array([round(2*i/tyokkei,2) for i in [-1.5, 0.0, 1.0, 0.0, 1.0, 2.0, 10.0, 25.5, 46.0, 68.5, 72.0, 64.0, 12.0, -35.0, -36.0, -31.0, -28.0, -2.5, 29.5, 66.5, 88.0, 92.0, 83.5, 57.0, 19.0, -9.5, -25.0, -27.5, -14.5, 17.5, 58.0, 87.0, 99.0, 104.0, 84.5, 51.5, 13.0, -16.5, -23.5, -29.5, -9.5, 27.0]])
y_1 = np.array([round(2*i/tyokkei,2)for i in [0.5, -0.5, -0.5, -2.5, -4.5, -9.5, -22.0, -40.0, -48.5, -52.0, -66.0, -93.5, -120.5, -134.0, -132.0, -138.5, -166.5, -190.5, -207.0, -211.5, -210.5, -218.0, -248.5, -278.5, -294.0, -294.5, -297.0, -312.0, -341.5, -372.5, -387.0, -387.5, -388.0, -410.0, -445.0, -468.0, -477.5, -472.5, -474.5, -503.0, -533.0, -559.5]])
theta_1 = (np.array([1.27, 4.29, 9.93, 23.03, 22.62, 37.48, 37.41, 22.99, -18.97, -33.69, -60.26, -46.4, -1.51, 21.25, 47.49, 54.64, 54.64, 45.0, 15.59, -12.38, -44.09, -57.09, -53.88, -24.1, -2.73, 27.18, 56.31, 65.9, 48.69, 18.43, 2.49, -30.26, -52.59, -69.78, -46.22, -16.31, 8.65, 37.65, 55.12, 51.55, 43.99, 14.04]))
t_1 = (np.array([round(i*0.05,2) for i in range(len(x_1))]))
vx_1 = np.array(get_vec(x_1))
vy_1 = np.array(get_vec(y_1))
ax_1 = np.array(get_vec(vx_1))
ay_1 = np.array(get_vec(vy_1))

x_2 = np.array([round(2*i/tyokkei,2) for i in [0.0, -1.0, 1.5, 0.5, 5.5, 7.5, 20.0, 48.0, 64.0, 73.0, 70.0, 50.0, 32.5, -16.0, -37.0, -37.0, -33.5, -13.0, 26.0, 60.5, 81.5, 83.5, 74.0, 47.0, 6.5, -28.0, -43.5, -46.0, -37.5, -9.5, 26.5, 59.5, 75.0, 76.5, 64.0, 32.0, -8.0, -40.0, -58.5, -61.5, -54.5]])
y_2 = np.array([round(2*i/tyokkei,2) for i in [0.5, -0.5, -4.0, -5.5, -7.5, -16.0, -35.0, -46.5, -53.0, -62.5, -80.5, -108.0, -131.0, -133.5, -131.5, -145.0, -168.0, -194.0, -214.5, -216.0, -216.5, -226.5, -257.5, -285.0, -301.5, -304.5, -302.5, -315.0, -345.5, -374.0, -386.0, -386.0, -387.0, -399.0, -434.0, -465.0, -481.5, -486.0, -488.5, -499.5, -527.0]])
theta_2 = (np.array([-1.36, 7.13, 20.73, 18.43, 29.93, 39.61, 33.69, 7.91, -26.57, -59.66, -47.73, -33.69, -16.86, 11.0, 43.78, 51.84, 58.3, 32.91, 9.04, -24.57, -46.91, -59.47, -49.69, -27.76, -6.63, 25.51, 45.0, 56.31, 46.79, 28.39, 5.31, -21.8, -52.59, -63.43, -52.13, -21.8, -6.2, 19.29, 48.69, 56.69, 44.12]))
t_2 = (np.array([i*0.05 for i in range(len(x_2))]))
vx_2 = np.array(get_vec(x_2))
vy_2 = np.array(get_vec(y_2))
ax_2 = np.array(get_vec(vx_2))
ay_2 = np.array(get_vec(vy_2))

def plot2data(a,b,c,d,label1,label2,labelx,labely,title,color1='blue',color2="red",marker='o',marker2="o"):
    fig, axs = plt.subplots(1, 1, figsize=(8, 6), sharex=False)
    axs.plot(a,b, label=label1, color=color1, marker=marker)
    axs.plot(c,d, label=label2, color=color2, marker=marker2)
    axs.set_xlabel(labelx, fontsize = FONTSIZE)
    axs.set_ylabel(labely, fontsize = FONTSIZE)
    axs.legend()
    axs.grid(True)
    axs.set_title(title, fontsize = FONTSIZE)
    plt.tight_layout()
    plt.show()

def plot1data(a,b,label1,labelx,labely,title,color1='blue',marker="o"):
    fig, axs = plt.subplots(1, 1, figsize=(8, 6), sharex=False)
    axs.plot(a,b, label=label1, color=color1, marker=marker)
    axs.set_xlabel(labelx)
    axs.set_ylabel(labely)
    axs.legend()
    axs.grid(True)
    axs.set_title(title, fontsize = FONTSIZE)
    plt.tight_layout()
    plt.show()
    
plot2data(t_1,x_1,t_2,x_2,'データ1','データ2','t (s)','x(cm)','図4　時刻tにおけるコインの水平方向距離x(cm)')
plot2data(t_1,y_1,t_2,y_2,'データ1','データ2','t (s)','y(cm)','図5　時刻tにおけるコインの鉛直方向距離y(cm)')
plot2data(x_1,y_1,x_2,y_2,'データ1','データ2','x (cm)','y(cm)','図6　時刻tにおけるコインの位置(x(t),y(t))(cm)')
plot2data(t_1,theta_1,t_2,theta_2,'データ1','データ2','t(s)','θ(°)','図7　時刻tにおけるコインと水面がなす角θ(°)')
plot2data(t_1[:-1],vx_1,t_2[:-1],vx_2,'データ1','データ2','t(s)','vx(cm/s)','図8　時刻tにおけるコインの水平方向の平均の速度vx(cm/s)')
plot2data(t_1[:-1],vy_1,t_2[:-1],vy_2,'データ1','データ2','t(s)','vy(cm/s)','図9　時刻tにおけるコインの鉛直方向の平均の速度vy(cm/s)')
plot2data(t_1[:-2],ax_1,t_2[:-2],ax_2,'データ1','データ2','t(s)','ax(cm/s^2)','図10　時刻tにおけるコインの平均の鉛直方向の加速度ax(cm/s^2)')
plot2data(t_1[:-2],ay_1,t_2[:-2],ay_2,'データ1','データ2','t(s)','ay(cm/s^2)','図11　時刻tにおけるコインの平均の鉛直方向の加速度ay(cm/s^2)')
plot1data(x_1[:-1],vx_1,'データ1','x(cm)','vx(cm/s)','図12　データ1横軸x(cm) 縦軸vx(cm/s)')
plot1data(x_2[:-1],vx_2,'データ2','x(cm)','vx(cm/s)','図13　データ2横軸x(cm) 縦軸vx(cm/s)',color1='red')
plot1data(vx_1[:-1],ax_1,'データ1','vx(cm/s)','ax(cm/s^2)','図14　データ1横軸vx(cm/s) 縦軸ax(cm/s^2)')
plot1data(vx_2[:-1],ax_2,'データ2','vx(cm/s)','ax(cm/s^2)','図15　データ2横軸vx(cm/s) 縦軸ax(cm/s^2)',color1='red')

t = np.linspace(0, 2.1, 500)  
A = 2.5511
B = 0.3767
w = 10.6830
C = 0.8830
phi= 3.0616
x_fit1 = A * np.sin(w  * t+phi) + B * t+C  
A = 2.6618
B = -0.6818
w = 10.5115
C = 1.5135
phi= 3.2240
x_fit2 = A * np.sin(w  * t+phi) + B * t+C  

a,b,c,A,f,phi =  [-1.31155, -9.96953, 1.51014, -0.64335, 3.49236, 0.71236]
y_fit1 = a*t*t + b*t + c + A * np.sin(2*np.pi*f*t + phi)

a,b,c,A,f,phi = [-1.17726, -10.12148,1.28594, -0.62546, 3.42339, 1.13727]
y_fit2 = a*t*t + b*t + c + A * np.sin(2*np.pi*f*t + phi)

A = 2.6618
B = -0.6818
w = 10.5115
C = 1.5135
phi= 3.2240
t = np.linspace(0, 2.1, 500)  
x_fit2 = A * np.sin(w  * t+phi) + B * t+C  
plot2data(t,x_fit1,t_1,x_1,r'フィッティング曲線','データ1','t(s)','x(cm)','図16　データ1のx座標とフィッティング曲線',marker=None,color1='green',color2='blue')
plot2data(t,x_fit2,t_2,x_2,r'フィッティング曲線','データ2','t(s)','x(cm)','図17　データ2のx座標とフィッティング曲線',marker=None,color1='green',color2='red')
plot2data(t,y_fit1,t_1,y_1,r'フィッティング曲線','データ1','t(s)','y(cm)','図18　データ1のy座標とフィッティング曲線',marker=None,color1='green',color2='blue')
plot2data(t,y_fit2,t_2,y_2,r'フィッティング曲線','データ2','t(s)','y(cm)','図19　データ2のy座標とフィッティング曲線',marker=None,color1='green',color2='red')
plot2data(x_1,y_1,x_fit1,y_fit1,'データ1','モデル曲線','x(cm)','y(cm)','図20　データ1の時刻tにおけるコインの位置(x(t),y(t))(cm)とモデル曲線',marker='o',marker2=None,color1='blue',color2='green')
plot2data(x_2,y_2,x_fit2,y_fit2,'データ2','モデル曲線','x(cm)','y(cm)','図21　データ2の時刻tにおけるコインの位置(x(t),y(t))(cm)とモデル曲線',marker='o',marker2=None,color1='red',color2='green')
plot2data(x_1,y_1,x_fit1,y_fit1,'データ1','モデル曲線','x(cm)','y(cm)','図10　データ1の時刻tにおけるコインの位置(x(t),y(t))(cm)とモデル曲線',marker='o',marker2=None,color1='blue',color2='green')
plot2data(x_2,y_2,x_fit2,y_fit2,'データ2','モデル曲線','x(cm)','y(cm)','図11　データ2の時刻tにおけるコインの位置(x(t),y(t))(cm)とモデル曲線',marker='o',marker2=None,color1='red',color2='green')