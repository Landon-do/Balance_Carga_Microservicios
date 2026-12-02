import openpyxl, numpy as np
wb = openpyxl.load_workbook('../datos/sistema_balance_carga_30_tareas.xlsx', data_only=True)
ws = wb.active
rows = list(ws.iter_rows(values_only=True))
tareas = [r[0] for r in rows[4:] if r[0] and str(r[0]).startswith('T') and isinstance(r[1], (int, float))]
carga = np.array([r[1] for r in rows[4:] if r[0] and str(r[0]).startswith('T') and isinstance(r[1], (int, float))], float)
idx = {t: i for i, t in enumerate(tareas)}
E = [(idx[r[3]], idx[r[4]], float(r[5])) for r in rows[4:] if r[3] and isinstance(r[5], (int, float))]
n = len(tareas); LT = carga.sum(); WT = sum(w for _, _, w in E)
