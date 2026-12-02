import json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from datos import *
plt.rcParams['font.family'] = 'serif'
ex = json.load(open('exacto.json'))['d24']; ga = json.load(open('ga.json'))
x = np.array(ex['x'])
fig, ax = plt.subplots(figsize=(7.2, 4.8))
pos = {}
for cl, cx in [(0, -1.6), (1, 1.6)]:
    ids = [i for i in range(n) if x[i] == cl]; m = len(ids)
    for k, i in enumerate(ids):
        a = 2 * np.pi * k / m + np.pi / 2; pos[i] = (cx + 0.95 * np.cos(a), 0.95 * np.sin(a))
for i, j, w in E:
    if x[i] != x[j]:
        ax.plot([pos[i][0], pos[j][0]], [pos[i][1], pos[j][1]], color='k', alpha=0.08 + 0.35 * (w / 100), lw=0.3 + w / 60, zorder=1)
for i in range(n):
    ax.scatter(*pos[i], s=330, c='white' if x[i] == 0 else '#bdbdbd', edgecolor='k', lw=.9, zorder=3)
    ax.text(pos[i][0], pos[i][1], tareas[i][1:], ha='center', va='center', fontsize=6.5, zorder=4)
for cl, cx in [(0, -1.6), (1, 1.6)]:
    L = carga[x == cl].sum(); ax.text(cx, -1.45, f'Cluster {cl+1}\n{(x==cl).sum()} tareas, carga {L:.0f}', ha='center', va='top', fontsize=9)
ax.set_xlim(-2.8, 2.8); ax.set_ylim(-2.1, 1.3); ax.set_aspect('equal'); ax.axis('off')
ax.set_title(f'Distribución óptima. Líneas = comunicación entre clusters ({ex["Z"]:.0f} MB/s)', fontsize=9.5)
plt.tight_layout(); plt.savefig('fig_grafo.png', dpi=190); plt.close()
# convergencia
L = max(len(r['hist']) for r in ga)
H = np.array([r['hist'] + [r['hist'][-1]] * (L - len(r['hist'])) for r in ga])
fig, ax = plt.subplots(figsize=(6.2, 3.6))
ax.fill_between(range(L), H.min(0), H.max(0), color='#ddd', label='mín–máx de 30 corridas')
ax.plot(H.mean(0), 'k', label='promedio'); ax.axhline(ex['Z'], color='k', ls='--', lw=.9, label=f'Óptimo exacto {ex["Z"]:.0f}')
ax.set_xlabel('Generación'); ax.set_ylabel('Mejor comunicación cruzada (MB/s)'); ax.set_ylim(5200, 7500); ax.legend(fontsize=8); plt.tight_layout(); plt.savefig('fig_conv.png', dpi=190); plt.close()
