"""
generar_grafico.py - VERSION CORREGIDA

Este script crea un gráfico de producción por finca a partir del resumen generado.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
RESUMEN_FILE = BASE_DIR / "resultados" / "resumen_por_finca.csv"
GRAFICO_FILE = BASE_DIR / "resultados" / "grafico_produccion.png"


def main():
    df = pd.read_csv(RESUMEN_FILE)
    por_finca = df.groupby("finca")["total_produccion"].sum().sort_values(ascending=False)

    plt.figure(figsize=(10, 6))
    por_finca.plot(kind="bar", color="#2e86c1")
    plt.title("Producción total por finca")
    plt.xlabel("Finca")
    plt.ylabel("Producción total")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(GRAFICO_FILE, dpi=150)
    plt.close()
    print("Gráfico generado en:", GRAFICO_FILE)


if __name__ == "__main__":
    main()
