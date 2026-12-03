import numpy as np
import matplotlib.pyplot as plt

# Данные
L  = 100e-3              # Гн
T0 = 67.8e-6             # с
C0 = T0**2 / (4*np.pi**2 * L)   # Ф

C_uF = np.array([0.001, 0.003, 0.005, 0.007, 0.009])  # мкФ
T_exp_ms = np.array([0.0926, 0.127, 0.156, 0.176, 0.202])  # мс

C = C_uF * 1e-6
T_exp = T_exp_ms * 1e-3

# Теория
T_theor = 2*np.pi*np.sqrt(L*(C + C0))

# График
fig, ax = plt.subplots(figsize=(6,5))
ax.plot(T_theor*1e3, T_exp*1e3, 'o', ms=9, color='C0', label='эксперимент')

tt = np.linspace(0, T_theor.max()*1.1, 100)*1e3
ax.plot(tt, tt, '--', color='gray', label='$T_{exp}=T_{theor}$')

ax.set_xlabel('$T_{theor}$, мс')
ax.set_ylabel('$T_{exp}$, мс')
ax.grid(True, alpha=0.3)
ax.legend()
plt.tight_layout()
plt.savefig('Texp_vs_Ttheor.png', dpi=150)
plt.show()