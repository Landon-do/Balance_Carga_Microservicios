# Algoritmo genético para balance de carga + minimización de comunicación (2 clusters)
import numpy as np, time
from datos import *
EI = np.array([i for i, _, _ in E]); EJ = np.array([j for _, j, _ in E]); EW = np.array([w for _, _, w in E])
DMAX = 24.0   # |L1 - L2| <= 24  (<=10% de la carga del cluster mayor)
def cut(X):                       # comunicación cruzada de cada individuo (filas de X)
    return ((X[:, EI] != X[:, EJ]) * EW).sum(axis=1)
def reparar(x, r):                # deja el individuo factible en balance: mueve tareas del cluster más cargado al otro
    x = x.copy()
    for _ in range(200):
        L2 = carga[x == 1].sum(); d = LT - 2 * L2         # d = L1 - L2
        if abs(d) <= DMAX: break
        src = 0 if d > 0 else 1                            # cluster con más carga
        cand = np.where(x == src)[0]
        ok = [i for i in cand if abs(abs(d) - 2 * carga[i]) < abs(d)]
        if not ok: ok = list(cand)
        i = r.choice(ok); x[i] = 1 - x[i]
    return x
def ga(seed, pop=100, pc=0.9, pm=0.03, tk=3, elite=2, maxg=300, stall=60):
    r = np.random.default_rng(seed); t0 = time.perf_counter()
    P = np.array([reparar(r.integers(0, 2, n), r) for _ in range(pop)])
    F = cut(P); best = F.min(); bx = P[F.argmin()].copy(); ns = 0; hist = [best]; g_best = 0
    for g in range(1, maxg + 1):
        order = np.argsort(F); new = [P[k].copy() for k in order[:elite]]
        while len(new) < pop:
            a = [min(r.integers(0, pop, tk), key=lambda k: F[k]) for _ in range(2)]
            p1, p2 = P[a[0]], P[a[1]]
            if r.random() < pc:
                mask = r.random(n) < 0.5; c1 = np.where(mask, p1, p2); c2 = np.where(mask, p2, p1)   # cruce uniforme
            else: c1, c2 = p1.copy(), p2.copy()
            for c in (c1, c2):
                f = r.random(n) < pm; c = np.where(f, 1 - c, c)                                     # mutación bit-flip
                new.append(reparar(c, r))
        P = np.array(new[:pop]); F = cut(P)
        if F.min() < best - 1e-9: best = F.min(); bx = P[F.argmin()].copy(); ns = 0; g_best = g
        else: ns += 1
        hist.append(best)
        if ns >= stall: break
    return dict(x=bx.tolist(), Z=float(best), g=g, g_best=g_best, t=time.perf_counter() - t0, hist=hist)
if __name__ == '__main__':
    import json
    ex = json.load(open('exacto.json'))['d24']['Z']
    res = [ga(s) for s in range(30)]
    Z = np.array([r['Z'] for r in res]); print('exacto', ex, 'GA min', Z.min(), 'media', Z.mean(), 'max', Z.max(), 'std', Z.std(ddof=1), 'hits', (Z <= ex + 1e-6).sum(), 'tiempo', np.mean([r['t'] for r in res]), 'gen', np.mean([r['g_best'] for r in res]))
    json.dump(res, open('ga.json', 'w'))
