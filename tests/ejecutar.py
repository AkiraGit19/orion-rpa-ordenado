"""
Ejecuta una versión del RPA dentro del entorno simulado.

Uso: python ejecutar.py <carpeta_del_rpa> <archivo_de_entrada> <grabacion.jsonl> <residentes 0|1> <ciclos>
La salida de consola se escribe en stdout (el que llama la guarda y la compara).
"""
import os
import runpy
import shutil
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))

import escenario  # noqa: E402
import simulador  # noqa: E402

carpeta, entrada, grabacion, residentes, ciclos = sys.argv[1:6]

# Copia limpia del RPA en una carpeta temporal (sin CACHE_IA previa), con el Excel de prueba.
trabajo = Path(tempfile.mkdtemp(prefix="rpa_sim_")) / "RPA"
shutil.copytree(carpeta, trabajo, ignore=shutil.ignore_patterns(".git", "__pycache__", "CACHE_IA", "tests"))
escenario.crear_clientes_xlsx(trabajo / "clientes.xlsx")
os.chdir(trabajo)
sys.path.insert(0, str(trabajo))

COB = None
if os.environ.get("COBERTURA"):
    import coverage
    COB = coverage.Coverage(data_file=os.environ["COBERTURA"], include=[str(trabajo) + "/*"])
    COB.start()
simulador.instalar_todo(grabacion, escenario.Escenario(), escenario.INICIO, int(ciclos),
                        respuestas=["10", residentes])
try:
    runpy.run_path(str(trabajo / entrada), run_name="__main__")
    simulador.GRAB("TERMINO_SOLO")
except simulador.FinSimulacion:
    simulador.GRAB("FIN", "ciclos completos")
finally:
    simulador.GRAB.cerrar()
    if COB:
        COB.stop()
        COB.save()
    sys.stdout.flush()
    print(f"\n@@CARPETA@@ {trabajo}", flush=True)
    os._exit(0)   # termina aunque quede el hilo de la ventana de control
