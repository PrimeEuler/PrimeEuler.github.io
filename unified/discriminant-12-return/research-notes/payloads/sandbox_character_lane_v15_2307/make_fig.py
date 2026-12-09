"""Figure for Run 3: lambda_1(a) for the chi_12 operator and its
controls (arch = archimedean part only; abs = |chi| signs removed;
zeta reference). Vertical line: first chi atom (prime 5) enters the
kernel range at 2a = log 5. Symlog ordinate (linthresh 1e-3) because
the curves span +2.56 to -20.3.
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

a = np.array([0.1, 0.2, 0.35, 0.5, 0.7, 0.8047, 0.9, 1.0, 1.2, 1.5, 1.8, 2.2, 2.6, 3.0])
chi = np.array([2.556593, 1.816813, 1.187957, 0.764371, 0.343464, 0.162372, 0.077120,
                0.023083, 0.000835, -0.000001, -0.000016, -0.000302, -0.002828, -0.018674])
arch = np.array([2.556593, 1.816813, 1.187957, 0.764371, 0.343464, 0.162372, 0.014098,
                 -0.127699, -0.377534, -0.688603, -0.943838, -1.220304, -1.442649, -1.624345])
ab = np.array([2.556593, 1.816813, 1.187957, 0.764371, 0.343464, 0.162372, -0.088461,
               -0.391432, -1.119748, -2.527137, -4.425215, -7.937240, -12.993318, -20.334806])
zeta = np.array([0.456361, 0.094835, 0.001180, -0.000011, -0.000059, -0.000123, -0.000238,
                 -0.000414, -0.001336, -0.006058, -0.024187, -0.118749, -0.175046, -0.156000])

fig, ax = plt.subplots(figsize=(7.4, 4.4))
ax.plot(a, chi, 'o-', color='#c0392b', ms=5, label=r'$\lambda_1^{\chi_{12}}(a)$ (signed ramp)')
ax.plot(a, arch, 's--', color='#7fa7cf', ms=5, label=r'archimedean only (no ramp)')
ax.plot(a, ab, '^--', color='#555555', ms=5, label=r'$|\chi|$ control (signs removed)')
ax.plot(a, zeta, 'x:', color='#b08fcf', ms=6, label=r'$\lambda_1^{\zeta}(a)$ reference')
ax.axhline(0, color='k', lw=0.8)
ax.axvline(np.log(5) / 2, color='#c0392b', lw=1, ls=':')
ax.annotate('first $\\chi$ atom (prime 5, weight $-\\log 5/\\sqrt{5}$)\nenters at $2a = \\log 5$',
            xy=(np.log(5) / 2, 1.2), xytext=(1.35, 1.55), fontsize=8.5,
            arrowprops=dict(arrowstyle='->', color='#c0392b'))
ax.set_yscale('symlog', linthresh=1e-3)
ax.set_xlabel('aperture $a$')
ax.set_ylabel(r'$\lambda_1(a)$ (symlog)')
ax.set_title('Run 3: $\\lambda_1$ for $L(s,\\chi_{12})$ — the signed ramp is load-bearing')
ax.legend(fontsize=8.5, loc='lower left')
fig.tight_layout()
fig.savefig('lambda1_chi.png', dpi=150)
print('wrote lambda1_chi.png')
