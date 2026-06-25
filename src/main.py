"""
main.py - VERSION CORREGIDA

Este archivo genera:
- resultados/reporte_final.txt
- resultados/resumen_por_finca.csv
"""
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "produccion_final.csv"
OUTPUT_DIR = BASE_DIR / "resultados"


def cargar_datos():
    """Carga el archivo CSV principal."""
    df = pd.read_csv(DATA_FILE)
    return df


def generar_resumen(df):
    """Genera resumen por finca y producto."""
    resumen = (
        df.groupby(["finca", "producto"]) ["cantidad_producida"]
        .agg(total_produccion="sum", promedio_produccion="mean", registros="count")
        .reset_index()
    )
    return resumen


def construir_reporte(df, resumen):
    """Construye el texto del reporte final."""
    total_general = df["cantidad_producida"].sum()
    registros = len(df)
    finca_top = resumen.sort_values("total_produccion", ascending=False).iloc[0]

    lineas = [
        "REPORTE FINAL DE PRODUCCION RURAL",
        "----------------------------------",
        f"Registros analizados: {registros}",
        f"Total general producido: {round(total_general, 2)}",
        "",
        "Principales resultados por finca y producto:",
        f"Finca destacada: {finca_top['finca']}",
        f"Producto destacado: {finca_top['producto']}",
        f"Total producido en esa combinacion: {round(finca_top['total_produccion'], 2)}",
    ]
    return "\n".join(lineas)


def guardar_resultados(resumen, reporte):
    """Guarda el resumen y el reporte en la carpeta de resultados."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    resumen.to_csv(OUTPUT_DIR / "resumen_por_finca.csv", index=False)
    with open(OUTPUT_DIR / "reporte_final.txt", "w", encoding="utf-8") as archivo:
        archivo.write(reporte)


def main():
    df = cargar_datos()
    resumen = generar_resumen(df)
    reporte = construir_reporte(df, resumen)
    guardar_resultados(resumen, reporte)
    print(reporte)
    print("\nEntrega final generada en resultados/")


if __name__ == "__main__":
    main()
