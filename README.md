# Artefacto final Semana 16 - Analisis de produccion rural

## Nombre del proyecto
Analisis de produccion rural por finca y producto

## Problema contextual
Este proyecto cierra un analisis de produccion rural para una institucion que requiere comprender resultados de fincas con datos de produccion, productos y costos. La solucion lee un CSV de produccion, genera un resumen por finca y producto, crea un reporte y produce un grafico final.

## Descripcion breve
El proyecto carga el archivo `data/produccion_final.csv`, calcula la produccion total y promedio por finca y producto, guarda los resultados en `resultados/` y crea un grafico de produccion por finca.

## Entorno utilizado
- Visual Studio Code
- Python 3
- pandas
- matplotlib

## Instalacion
Ejecuta:

```bash
pip install -r requirements.txt
```

## Ejecucion
Para validar y generar resultados usa:

```bash
python src/00_verificar_entorno.py
python src/01_explorar_datos.py
python src/main.py
python src/generar_grafico.py
python src/validar_entrega_final.py
```

## Resultados generados
El proyecto final crea los siguientes archivos:

- `resultados/reporte_final.txt`
- `resultados/resumen_por_finca.csv`
- `resultados/grafico_produccion.png`

## Evidencias obligatorias
Incluye los archivos de evidencia:

- `evidencias/pruebas.md`
- `evidencias/bitacora_mejoras.md`
- `evidencias/reflexion_transferencia.md`
- `evidencias/retroalimentacion_recibida.md`

## Objetivo
La entrega final busca que otra persona pueda reproducir los pasos, entender el proceso y verificar los resultados usando los comandos indicados.
