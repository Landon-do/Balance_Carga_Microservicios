# Balance de carga y minimización de comunicación (30 microservicios, 2 clusters)

Tarea de MA2015 (Tec de Monterrey). Landon Treviño, A01199312.

- `Balance_de_Carga_a01199312.pdf`: reporte entregable (incluye código y tablas del Excel).
- `codigo/`: `datos.py` (lee el Excel), `exacto.py` (modelo entero con HiGHS), `ga_balance.py` (algoritmo genético), `figs.py` (figuras). Correr desde la carpeta `codigo/`.
- `datos/`: archivo original `sistema_balance_carga_30_tareas.xlsx`.
- `resultados/`: `balance_anexo.xlsx`, `exacto.json`, `ga.json` y figuras.

Resultado: comunicación cruzada mínima 5,335 MB/s (38.5 % del tráfico), cargas 236 / 244 (diferencia 3.28 %). El GA alcanzó el óptimo en 10 de 30 corridas.

Dependencias: `numpy`, `scipy`, `openpyxl`, `matplotlib`.
