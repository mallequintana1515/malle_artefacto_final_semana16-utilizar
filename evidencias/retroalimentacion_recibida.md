# Retroalimentacion recibida y aplicada

## Comentario recibido

Quien reviso mi trabajo: Profesor / evaluador del curso

Comentario tecnico recibido:

Revisar las rutas de los archivos y los nombres de salida en los scripts, asegurarse de que la carpeta `resultados` se cree automáticamente y completar el README con instrucciones claras.

## Analisis del comentario

Por que ese comentario era util?

El comentario fue util porque permitio identificar errores de reproducibilidad en el proyecto. Un codigo que falla por una ruta incorrecta o un nombre de archivo equivocado no puede ser evaluado ni usado por otra persona.

## Mejoras aplicadas a partir de la retroalimentacion

| Mejora aplicada | Motivo | Archivo o evidencia modificada |
|---|---|---|
| Correccion de rutas de datos | Evitar `FileNotFoundError` en `src/main.py` | `src/main.py` |
| Creacion de la carpeta `resultados` | Asegurar que los archivos de salida se guarden correctamente | `src/main.py` |
| Renombrar archivos de salida | Cumplir el criterio de validacion de la entrega | `src/main.py`, `src/generar_grafico.py` |
| Actualizar documentación | Facilitar la reproduccion del proyecto | `README.md`, `evidencias/pruebas.md` |
