# Evidencias de pruebas

## Prueba 1: Verificacion de entorno

Comando ejecutado:

```bash
python src/00_verificar_entorno.py
```

Resultado obtenido:

- Python 3.12.10 detectado.
- Carpeta base del proyecto encontrada correctamente.
- Carpeta `data` existe.
- Carpeta `resultados` existe o se creó correctamente.
- El entorno base se verificó satisfactoriamente.

## Prueba 2: Exploracion de datos

Comando ejecutado:

```bash
python src/01_explorar_datos.py
```

Resultado obtenido:

- Archivo leído: `data/produccion_final.csv`.
- Filas y columnas: (1680, 9).
- Columnas: fecha, finca, zona, producto, cantidad_producida, unidad, costo_estimado, observacion, responsable.
- Datos de muestra cargados correctamente y el resumen por producto se calculó sin errores.

## Prueba 3: Ejecucion del proyecto final

Comando ejecutado:

```bash
python src/main.py
```

Resultado obtenido:

- Se generó `resultados/reporte_final.txt`.
- Se generó `resultados/resumen_por_finca.csv`.
- El reporte final muestra el total general producido y la finca/producto con mayor producción.

## Prueba 4: Generacion del grafico

Comando ejecutado:

```bash
python src/generar_grafico.py
```

Resultado obtenido:

- Se generó `resultados/grafico_produccion.png`.
- El gráfico de barras azul muestra la producción total por finca.
- Se confirmó que el archivo existe y se puede abrir correctamente.

## Prueba 5: Validacion final

Comando ejecutado:

```bash
python src/validar_entrega_final.py
```

Resultado obtenido:

- Se cumplieron 12 de 12 criterios.
- La entrega está lista para revisión.
- No se detectaron errores en la validación final.
