import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

# --- Данные из п.2.3 ---
R_kOm = np.array([0.41, 0.44, 0.61, 0.81, 1.01, 1.21, 1.41, 1.61, 1.81, 2.01])
U = {
    2: np.array([11.52, 11.28, 9.68, 8.64, 7.68, 6.8, 6.24, 5.44, 4.72, 4.16]),
    3: np.array([7.84, 7.44, 5.52, 4.32, 3.04, 2.32, 1.84, 1.36, 1.04, 0.64]),
    4: np.array([5.44, 4.88, 3.36, 2.24, 1.28, 0.88, 0.56, np.nan, np.nan, np.nan]),
    5: np.array([3.6, 3.6, np.nan, np.nan, np.nan, np.nan, np.nan, np.nan, np.nan, np.nan]),
    6: np.array([2.56, np.nan, np.nan, np.nan, np.nan, np.nan, np.nan, np.nan, np.nan, np.nan]),
}

# n=2, пары (2,4), (3,5), (4,6)
n = 2
pairs = [(2,4), (3,5), (4,6)]
R_L = 35e-3  # кОм

Theta_list, R_list = [], []
for j, R in enumerate(R_kOm):
    thetas = []
    for m1, m2 in pairs:
        u1, u2 = U[m1][j], U[m2][j]
        if not np.isnan(u1) and not np.isnan(u2) and u2 > 0:
            thetas.append((1/n) * np.log(u1/u2))
    if thetas:
        Theta_list.append(np.mean(thetas))
        R_list.append(R)

Theta = np.array(Theta_list)
R = np.array(R_list)
R_sigma = R + R_L  # кОм
Y = 1 / Theta**2
X = 1 / R_sigma**2

# МНК
res = linregress(X, Y)
k, b, r = res.slope, res.intercept, res.rvalue
R_cr_exp = 2 * np.pi * np.sqrt(k)
sigma_k = res.stderr
sigma_Rcr = np.pi * sigma_k / np.sqrt(k)  # dR/dk = pi/sqrt(k)

print(f"{'R, кОм':>8} {'Theta':>10} {'R_sum':>8} {'1/Theta^2':>12} {'1/R^2':>12}")
for r_, th, rs, y, x in zip(R, Theta, R_sigma, Y, X):
    print(f"{r_:>8.3f} {th:>10.4f} {rs:>8.4f} {y:>12.3f} {x:>12.3f}")

print(f"\nНаклон k = {k:.4e} ± {sigma_k:.2e}")
print(f"R_cr (из наклона) = {R_cr_exp:.3f} ± {sigma_Rcr:.3f} кОм")
print(f"R_cr (теория 2*sqrt(L/C)) = {2*np.sqrt(0.1/6e-9)/1e3:.3f} кОм")
print(f"R_cr (прямой эксперимент из файла) = 5.320 кОм")
print(f"r = {r:.4f}")
print(f"Свободный член b = {b:.4f} (теория -1/(4*pi^2) = {-1/(4*np.pi**2):.4f})")

# График
plt.figure(figsize=(7,5))
plt.plot(X, Y, 'o', ms=8, color='C0', label='эксперимент')
xx = np.linspace(0, X.max()*1.05, 100)
plt.plot(xx, k*xx + b, '-', color='C1', label=f'МНК')
plt.xlabel('$1/R_\\Sigma^2$, кОм$^{-2}$')
plt.ylabel('$1/\\Theta^2$')
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig('invTheta2_invR2.png', dpi=150)
plt.show()