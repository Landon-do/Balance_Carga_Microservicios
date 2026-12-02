import numpy as np, time, json
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
from datos import *
def resolver(dmax):
    m = len(E); nv = n + m
    c = np.concatenate([np.zeros(n), [w for _, _, w in E]])
    A = lil_matrix((2 * m + 1, nv)); lb = []; ub = []
    for k, (i, j, w) in enumerate(E):
        A[2*k, n+k] = 1; A[2*k, i] = -1; A[2*k, j] = 1; lb.append(0); ub.append(np.inf)      # y >= x_j - x_i
        A[2*k+1, n+k] = 1; A[2*k+1, i] = 1; A[2*k+1, j] = -1; lb.append(0); ub.append(np.inf) # y >= x_i - x_j
    # carga del cluster 2 = sum l_i x_i ;  |LT - 2*L2| <= dmax
    for i in range(n): A[2*m, i] = 2 * carga[i]
    lb.append(LT - dmax); ub.append(LT + dmax)
    integ = np.concatenate([np.ones(n), np.zeros(m)])
    bnds = Bounds(np.zeros(nv), np.ones(nv))
    # simetría: la tarea T01 en el cluster 1
    bl = np.zeros(nv); bu = np.ones(nv); bu[0] = 0
    t = time.perf_counter()
    r = milp(c, constraints=LinearConstraint(A.tocsr(), lb, ub), integrality=integ, bounds=Bounds(bl, bu), options={'mip_rel_gap': 0, 'time_limit': 600})
    t = time.perf_counter() - t
    x = np.round(r.x[:n]).astype(int)
    return dict(x=x.tolist(), Z=float(r.fun), t=t, status=int(r.status), dual=float(getattr(r, 'mip_dual_bound', r.fun)))
if __name__ == '__main__':
    out = {}
    for name, dmax in [('d24', 24), ('d48', 48)]:
        o = resolver(dmax); out[name] = o
        x = np.array(o['x']); L2 = carga[x == 1].sum()
        print(name, o['Z'], o['t'], o['status'], o['dual'], 'L1', LT - L2, 'L2', L2)
    json.dump(out, open('exacto.json', 'w'))
