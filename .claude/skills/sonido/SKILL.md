---
name: sonido
description: Selecciona efectos de una biblioteca local y ajusta mezcla y sincronía para videos. Úsala para diseñar golpes, transiciones, ambientes o música bajo voz; requiere recursos propios o con permiso de uso.
---

# Sonido con intención

Identifica el video, fps, duración y biblioteca disponible. Esta skill no incluye audios. Usa la biblioteca autorizada del usuario y respeta las reglas del proyecto sobre su origen (por ejemplo, una carpeta o script obligatorio). No inventes rutas ni presupongas que existe un script.

1. Fija primero eventos visuales y narrativos y escribe la hoja de sonido del sketchbook (sección «Hoja de sonido» de `plantillas/sketchbook.md`): qué cuenta cada efecto, en qué palabra entra, carácter y papel. Elige efectos por causa perceptible o intención narrativa; evita ruido por cada palabra. Menos efectos y más claros: cuenta cuántos hay antes y después. Un ambiente continuo puede ser intencional. La fuente del efecto importa menos que este diseño.
2. Busca candidatos en el catálogo disponible. Nombres y etiquetas no prueban cómo suenan: preescucha antes de elegir. Si no puedes escuchar, presenta la selección como provisional.
3. Copia solo los recursos usados a la carpeta del proyecto. Conserva la biblioteca original y documenta origen, licencia y cambios. No redistribuyas packs comprados por el hecho de tenerlos localmente.
4. Alinea el ataque o pico del efecto con el impacto, no necesariamente el inicio del archivo. Calcula inicio = cuadro del impacto / fps − tiempo del pico. Si resulta negativo, ajusta el montaje o recorta una copia sin destruir el original. Respeta las colas y evita clics de corte.
5. Mantén inteligible la voz; automatiza música y efectos en remates y pausas. Mide el conjunto, no solo pistas aisladas. En Remotion evita duplicar voz o montar un efecto fuera de su duración.
6. Reproduce y mide el export final. Con FFmpeg, `ffmpeg -i video.mp4 -af ebur128=peak=true -f null -` permite leer LUFS y true peak. Usa el objetivo del proyecto; si falta, propone uno como criterio de trabajo, no regla universal de plataforma. Un pico correcto no garantiza mezcla agradable.

`voz.py` entrega la voz base cerca de −14 LUFS (ajustable con `--ganancia-db`). Eso no mide la mezcla: verifica la mezcla completa contra el objetivo del proyecto o, como punto de partida, ≈−14 LUFS y −1 dBTP o menos.

Entrega archivos usados, eventos de sincronía, mediciones y pendientes reales. No afirmes haber escuchado si solo analizaste métricas. Descargar o generar nuevos recursos requiere que esté dentro del encargo; prioriza lo existente.

## Punto de partida de mezcla

Valores iniciales si el proyecto no fija otros. No son una norma de plataforma y se ajustan escuchando.

| Elemento | Referencia |
|---|---|
| Mezcla completa | cerca de −14 LUFS integrados |
| True peak | −1 dBTP o menos |
| Música bajo voz | unos 18 a 24 dB por debajo de la voz |
| Efectos | por debajo de la voz; súbelos solo en un remate sin habla |
| Ducking | los efectos protagonistas suben en pausas de voz de 0.25 s o más y bajan bajo la voz |

Si no hay biblioteca autorizada, entrega la lista de eventos sonoros (tiempo, intención y tipo de efecto) y déjalos pendientes.
