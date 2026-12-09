"""Figure for Run 4: sheet levels vs the pair's two candidate quantities.
Horizontal lines: the two Q_h sheet levels (h=1 -> 1/4, h=1/2 -> 1/16).
Markers: the pair's Casimir deficit s^2 = k^2/4 (its actual quadratic
level -- sits on the 1/4 line at minimal charge, never at 1/16) and the
pair product (k/4)^2 (a charge product -- touches 1/16 at k=1 only,
while ranging over every quarter-square).
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(7.2, 4.2))
ax.axhline(0.25, color='#7fa7cf', lw=2, label='sheet level Q, h = 1 (EM): 1/4')
ax.axhline(0.0625, color='#b08fcf', lw=2, label='sheet level Q, h = 1/2 (closed refined): 1/16')
k = np.arange(1, 5)
ax.plot(k, (k / 2) ** 2, 'o-', color='#c0392b', ms=7,
        label='pair Casimir deficit $s^2 = k^2/4$ (its quadratic level)')
ax.plot(k, (k / 4) ** 2, 's--', color='#555555', ms=6,
        label='pair product $(k/4)^2$ (charge product, not a level)')
ax.annotate('touches 1/16 at k = 1 only', xy=(1, 0.0625), xytext=(1.7, 0.10),
            arrowprops=dict(arrowstyle='->', color='#555555'), fontsize=9)
ax.annotate('deficit min = 1/4: the EM sheet', xy=(1, 0.25), xytext=(1.9, 0.33),
            arrowprops=dict(arrowstyle='->', color='#c0392b'), fontsize=9)
ax.set_xlabel('pair quantum $k$  ($s/\\hbar = k/2$)')
ax.set_ylabel('squared offset / level value')
ax.set_xticks(k)
ax.set_ylim(0, 1.1)
ax.set_title('Run 4: the 1/16 sheet and the dyon candidates -- empty slot')
ax.legend(fontsize=8, loc='upper left')
fig.tight_layout()
fig.savefig('occupant_levels.png', dpi=150)
print('wrote occupant_levels.png')
