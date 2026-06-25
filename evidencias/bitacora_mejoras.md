# Bitacora de mejora continua

Completa esta tabla con mínimo cuatro registros.

| No. | Error, debilidad o mejora detectada | Evidencia | Ajuste aplicado | Resultado despues del ajuste |
|---:|---|---|---|---|
| 1 | Ruta incorrecta del archivo CSV en `src/main.py` | Al ejecutar `python src/main.py` apareció `FileNotFoundError: [Errno 2] No such file or directory: '.../datos/produccion_final.csv'`. | Cambié la ruta a `data/produccion_final.csv` en `src/main.py`. | El script cargó los datos correctamente y continuó con el procesamiento. |
| 2 | Carpeta de salida mal nombrada en `src/main.py` | El script intentaba guardar en `resultado/` y fallaba con `OSError` o al no encontrar la carpeta. | Actualicé `OUTPUT_DIR` a `resultados` y agregué `OUTPUT_DIR.mkdir(parents=True, exist_ok=True)`. | Se generaron `resultados/reporte_final.txt` y `resultados/resumen_por_finca.csv`. |
| 3 | Columnas incorrectas usadas en el resumen y el gráfico | `KeyError: 'cantidad'` en `src/main.py` y `KeyError: 'total'` en `src/generar_grafico.py`. | Cambié los campos usados a `cantidad_producida` y `total_produccion` según el CSV real. | El cálculo del resumen y la lectura del CSV para el gráfico se realizaron sin errores. |
| 4 | Nombre de archivo de salida no coincidía con el validador | La validación esperaba `reporte_final.txt` y `grafico_produccion.png`, pero el código generaba `reporte.txt` y `grafico.png`. | Renombré los archivos de salida a `reporte_final.txt` y `grafico_produccion.png`. | `src/validar_entrega_final.py` completó los criterios y devolvió 12/12. |

## Version final

La versión final corrigió las rutas y nombres de archivos del proyecto, ajustó las columnas usadas para procesar los datos y aseguró que la carpeta de salida `resultados` se cree automáticamente. Además, se completó la documentación del README y las evidencias para que el proyecto sea reproducible y fácil de validar.
