# Gatos Chat GPT · Estudio 2

Videos de seis segundos a 24 fps, 864 × 864. En Linux usa Python 3.10+, librsvg2-2, libcairo2 y FFmpeg con libx264. Ejecuta `python3 -m unittest` y `python3 estudio.py`. GitHub Actions procesa los cambios en main y los arranques manuales. Descarga el MP4 y el informe desde resultados durante tres días. Solo usa información pública.

## Cambiar de escena

Edita plan.json y usa uno de estos planes.

- `{"escena":"jardin","cielo":"#8cd9db","alas":"#ff7040"}`
- `{"escena":"lago"}`
- `{"escena":"merienda"}`

El jardín usa ocho capas sincronizadas por estado(t). Cielo, paisaje, cuerpo, ropa, rostro, patas, mariposa y efectos. Para añadir una escena nueva programa sus componentes y regístrala en estudio.sequence. El motor de tarjetas SVG sigue disponible con `python3 motor.py`.

## Revisión y rendimiento

El sistema valida el XML, comprueba movimiento, decodifica el MP4 y revisa dimensiones, frecuencia y duración. No decide el mérito artístico. La prueba de movimiento está ajustada a estos clips activos y puede rechazar pausas intencionales. No procesa SVG externos.

Ocho hilos como máximo rasterizan en memoria. FFmpeg recibe los cuadros en orden con hasta 16 pendientes. La disponibilidad real de CPU depende del equipo. Ejecuta `python3 medir.py` para comparar cuatro y ocho hilos con los mismos fotogramas del lago. El tiempo del informe excluye la instalación, la espera de GitHub y la programación del molde.
