# Gatos Chat GPT · Estudio 3

## Bruma · plano vertical

La escena activa en plan.json es `{"escena":"bruma","acercamiento":1.0}`. Linux requiere Python 3.10+, g++ con C++17, librsvg2-2, libcairo2 y FFmpeg con libx264 y AAC. Ejecuta `python3 -m unittest` y `python3 estudio.py`. En Actions usa Lote SVG y descarga resultados. La salida de Bruma incluye video.mp4 de seis segundos a 720 × 1280 y 48 fps, informe.json y planos.jpg con doce muestras. El valor de acercamiento admite de 0.90 a 1.18 y regula los dos acercamientos al soldado.

### Reparto de tareas

Los nombres identifican funciones del programa. Se reparten fotogramas entre hasta ocho procesos, sin llamadas a modelos externos.

| Equipo | Trabajo | Implementación |
|---|---|---|
| Órbita | Velocidad de cámara y recorrido | arte.curve y camera |
| Iris | Encuadre, escala y profundidad de campo | arte.actors y luz.cpp |
| Atlas | Bosque por capas y paralaje | arte.forest |
| Pulso | Rodillas, ojos, tela y tentáculos | arte.ronin, face y alien |
| Prisma | Luz, bordes y grano | luz.cpp y arte.grad |
| Corte | Montaje de los seis planos y exportación | arte.actors y motor.run |
| Eco | Pasos, metal y golpe | motor.sound |
| Vigía | Decodificación, actividad y hoja de revisión | motor.run y test_bruma.py |

Los archivos de la tabla están en bruma/. Para otra historia, conserva los actores y cambia los tiempos de camera, actors y sound de manera conjunta. Las tomas empiezan en 0, 1.55, 2.20, 3.15, 3.90 y 4.90 s. Revisa el contacto de los pies, dirección de la espada y continuidad de la mirada en el MP4. El control automático mide cambios visuales, no anatomía. El fondo usa capas 2D con desplazamiento según la distancia. El proyecto no incluye material de referencia privado.

## Escenas cuadradas anteriores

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
