---
name: voz-whisper
description: Prepara una grabación en español para video con limpieza, transcripción local con whisper.cpp, cortes de silencios y masterización. Conserva la toma y revisa palabras y cortes antes de entregar; no genera ni clona voces.
---

# Voz con Whisper

Whisper transcribe; FFmpeg procesa el audio. El script incluido implementa un preset de voz, no una mejora garantizada para cualquier micrófono. Compara la entrada y la salida a volumen parecido; si aparecen siseos, bombeo o pérdida de consonantes, conserva la entrada y ajusta el procesamiento al caso antes de seguir.

## Preparar

Usa `.claude/skills/voz-whisper/scripts/voz.py`. Requiere Python 3.7+ con NumPy, FFmpeg/ffprobe y `whisper-cli` de whisper.cpp en PATH, y un modelo GGML local compatible (por ejemplo, small multilingüe). No descarga modelos ni instala dependencias. Identifica faltantes antes de procesar. El reconocimiento está configurado en español.

Acuerda una carpeta de proyecto de salida. Debe contener `video.json` (puede ser `{}` para uso independiente); el script usa `.work/voz`, `public` y `src` dentro de ella. El slug es una etiqueta en minúsculas, números y guiones. Pasa siempre `--project-dir`; sin él, el script busca `projects/<slug>` en la raíz del repositorio. Usa una carpeta nueva por toma o `--work` nuevo para conservar resultados anteriores: los pasos intermedios se sobrescriben si se repiten.

## Comprobar requisitos y Windows

**En Windows:** usa `python`, o `py -3.12` si `python` apunta a una versión sin NumPy; evita `python3`. En otros sistemas, usa el intérprete de Python 3 disponible. Pon las rutas entre comillas.

Antes de procesar, desde la raíz del repositorio (solo lee):

```bash
python -I .claude/skills/voz-whisper/scripts/requisitos.py
```

Si el modelo está en otra ruta, añade `--modelo "/ruta/ggml-small.bin"`. Para tareas solo de mezcla, añade `--solo-mezcla`.

## Procesar por etapas

Desde la raíz del repositorio, sustituyendo las rutas:

```bash
python -I .claude/skills/voz-whisper/scripts/voz.py entrada mi-video --project-dir "/ruta/proyecto" --entrada "/ruta/toma.wav"
python -I .claude/skills/voz-whisper/scripts/voz.py limpiar mi-video --project-dir "/ruta/proyecto"
python -I .claude/skills/voz-whisper/scripts/voz.py silencios mi-video --project-dir "/ruta/proyecto"
python -I .claude/skills/voz-whisper/scripts/voz.py transcribir mi-video --project-dir "/ruta/proyecto" --modelo "/ruta/ggml-small.bin"
python -I .claude/skills/voz-whisper/scripts/voz.py palabras mi-video --project-dir "/ruta/proyecto"
```

Escucha `01-eq.wav`. Coteja `04-texto.txt` con lo realmente grabado y el guion: la grabación manda si cambió el texto. Whisper puede inventar u omitir palabras. Corrige con `palabras --fix /ruta/correcciones.json`, objeto `{"mal": "bien"}`; sustituye la primera coincidencia exacta de cada clave y falla si no aparece. No uses el texto aprobado para ocultar una palabra que nunca se grabó. No pases correcciones vacías.

En PowerShell, guarda el archivo de correcciones en UTF-8:

```powershell
'{"mal": "bien"}' | Set-Content -Encoding utf8 "correcciones.json"
python -I .claude/skills/voz-whisper/scripts/voz.py palabras mi-video --project-dir "C:\ruta\proyecto" --fix "correcciones.json"
```

Después del cotejo ejecuta, con el mismo slug y `--project-dir`, `ajustar`, `cortar` y `masterizar`. Inspecciona las palabras de poca energía y los cortes. No uses `todo` para saltarte esta revisión en una toma nueva.

El corte usa silencios medidos por energía, no fronteras de Whisper: conserva 120/140 ms de margen y aplica rampas de 8 ms. Puede afectar pausas expresivas; escucha cada unión y conserva pausas importantes para el humor o la intención. Los tiempos ajustados son aproximados, no alineación fonética exacta. No aceleres ni elimines frases sin encargo.

## Entregar

Escucha completo `07-final.wav`; verifica inicio/final, consonantes, respiraciones, pausas y sincronía de `06-palabras.json`. Por defecto, `voz.py` normaliza cerca de −14 LUFS con true peak de −1 dBTP o menos, igual que el punto de partida de la skill `sonido`. Si tras escuchar su toma real el autor decide subir o bajar la voz, repite `masterizar` con `--ganancia-db <dB>`. Reporta duración, LUFS y pico medidos; el preset no garantiza un objetivo exacto. Para el true peak usa FFmpeg `ebur128=peak=true`.

Ejecuta `entregar` solo cuando el autor haya escuchado `07-final.wav` y lo apruebe:

```bash
python -I .claude/skills/voz-whisper/scripts/voz.py entregar mi-video --project-dir "/ruta/proyecto"
```

Copia el WAV a `public/voz-<slug>.wav` y las palabras a `src/voz-<slug>.palabras.json`. `--nombre` cambia el nombre base: admite `[A-Za-z0-9._-]` y debe empezar por letra o número. Sin `--reemplazar` rechaza archivos existentes; úsalo solo con un «sí» explícito, porque no se reemplazan tomas aprobadas por defecto. Entrega rutas, cambios realizados y escucha pendiente si no pudiste reproducirlo; métricas no equivalen a escucha.

## Límites de entrada

WAV y otros audios se convierten a mono. `--canal` solo selecciona pista de AUP3; en audio convencional se mezclan canales. Si hay voz en un canal y ruido en otro, extrae el canal correcto a un archivo nuevo antes de procesarlo. El lector AUP3 soporta un waveclip float32 por pista; para proyectos complejos exporta WAV desde Audacity. Conserva siempre el original.

Los archivos de texto y JSON se escriben en UTF-8.
