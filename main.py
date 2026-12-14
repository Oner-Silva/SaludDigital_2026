import subprocess
import sys
from pathlib import Path

notebooks = [
    "scripts/1_Crear_Carpetas.ipynb",
    "scripts/2_Crear_Estructura.ipynb",
    "scripts/3_Generar_Data_Turismo.ipynb",
    "scripts/4_Proceso_ETL.ipynb",
    "scripts/5_Loading_MongoDB.ipynb",
    "scripts/6_Reportes.ipynb",
]

def ejecutar_flujo():
    print("=== INICIANDO PIPELINE BIG DATA: SaludDigital_2026 ===\n")
    for nb in notebooks:
        ruta = Path(nb)
        if not ruta.exists():
            print(f"[ERROR] No se encontró el archivo: {nb}")
            sys.exit(1)

        print(f"-> Ejecutando {nb}...")
        comando = [
            sys.executable, "-m", "jupyter", "nbconvert",
            "--to", "notebook", "--execute", "--inplace", str(ruta)
        ]
        resultado = subprocess.run(comando, capture_output=True, text=True)

        if resultado.returncode != 0:
            print(f"[FALLO] Error al ejecutar {nb}:\n{resultado.stderr}")
            sys.exit(1)

        print(f"[OK] {nb} completado correctamente.\n")

    print("=== FLUJO COMPLETADO EXITOSAMENTE ===")

if __name__ == "__main__":
    ejecutar_flujo()