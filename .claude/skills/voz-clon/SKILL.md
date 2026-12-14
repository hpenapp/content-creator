---
name: voz-clon
description: Clona la voz del autor localmente con Qwen3-TTS (GPU CUDA) para generar tomas a partir de un guion y entregarlas después a voz-whisper.
---

# Voz clonada local

Genera tomas a partir de texto con **Qwen3-TTS** (`Qwen/Qwen3-TTS-12Hz-1.7B-Base`, licencia Apache 2.0), pensado para producir mucho volumen en local, sin pagar por toma. Clona solo la voz del autor.

## Instalar (una vez)

Entorno aislado en `projects/.venv-tts`, con PyTorch CUDA 12.8 para GPU NVIDIA RTX. **Muestra los comandos y pide un «sí» antes de instalar o descargar nada.** Desde la raíz del repositorio, en PowerShell:

```powershell
py -3.12 -m venv projects\.venv-tts
projects\.venv-tts\Scripts\python.exe -m pip install --upgrade pip
projects\.venv-tts\Scripts\python.exe -m pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu128
projects\.venv-tts\Scripts\python.exe -m pip install qwen-tts soundfile
```

Comprueba el entorno (solo lee; sale con 1 si falta algo):

```powershell
projects\.venv-tts\Scripts\python.exe -I .claude/skills/voz-clon/scripts/clonar.py --verificar
```

Los pesos no vienen con `qwen-tts`: **la primera generación los descarga de Hugging Face (varios GB)**. Avísalo y pide el «sí» antes de esa primera corrida. `--verificar` no revisa los pesos.

## Flujo para cualquier pieza

1. **Muestra (una sola, reutilizable):** guarda 10–20 s limpios del autor en `projects/voces/<nombre>.wav` y su transcripción literal en `projects/voces/<nombre>.txt` (UTF-8). Todo dentro de `projects/`, que git ignora.

   `Qwen3-TTS-12Hz-1.7B-Base` clona tanto el **timbre** como la **energía, el ritmo y la expresividad** de `<nombre>.wav`: una muestra plana o de guía neutra da tomas planas. Graba la muestra con tu voz en el tono narrativo y cálido que busca la serie (p. ej., cuentacuentos expresivo; mismo criterio si usas una muestra sintética propia aprobada por el autor) y reemplaza una referencia aprobada solo con un «sí» explícito y tras respaldarla.
2. **Toma cruda:** escribe el texto aprobado, solo lo que se dice (sin títulos ni acotaciones), en `projects/<slug>/.work/guion-voz.txt` y genera:

```powershell
projects/.venv-tts/Scripts/python.exe -I .claude/skills/voz-clon/scripts/clonar.py --ref-audio projects/voces/<nombre>.wav --ref-text-file projects/voces/<nombre>.txt --texto-file projects/<slug>/.work/guion-voz.txt --salida projects/<slug>/.work/voz-clonada.wav
```

3. **Cadena de [voz-whisper](../voz-whisper/SKILL.md):** pasa ese WAV por `voz.py` para limpiar, recortar silencios, obtener los timestamps `palabras.json` con Whisper y masterizar a `≈−14 LUFS`. En orden: `entrada` → `limpiar` → `silencios` → `transcribir` → `palabras` → `ajustar` → `cortar` → `masterizar` → `entregar`.

```powershell
python -I .claude/skills/voz-whisper/scripts/voz.py entrada <slug> --project-dir projects/<slug> --entrada projects/<slug>/.work/voz-clonada.wav
```

Las paradas de `voz-whisper` no cambian: cotejo de la transcripción después de `palabras` y aprobación de la voz final antes de `entregar`. Revisa los tiempos: Whisper los estima.

## Opciones y cuidados

- Textos cortos pueden ir con `--ref-text` y `--texto`. `--idioma` es `Spanish` por defecto.
- `--dispositivo` usa `cuda` si está disponible y si no `cpu` (mucho más lento). `--attn` es `sdpa` por defecto.
- No sobrescribe `--salida` sin `--reemplazar`; no reemplaces una toma aprobada sin un «sí» explícito. Para probar variantes, usa nombres distintos.

## Expresividad

- Por defecto se usa `non_streaming_mode=True`: el modelo lee la oración completa antes de entonar. `--streaming` vuelve a `False`.
- `--temperatura`, `--top-p`, `--subtalker-temperatura` y `--repetition-penalty` solo se envían si los indicas; las dos primeras activan `do_sample` y la tercera `subtalker_dosample`. `--semilla` fija el azar de torch para repetir una variante (no garantiza un resultado idéntico en GPU).
- Escribe la intención con puntuación: `¡…!`, `¿…?`, `...` antes de un remate y comas donde quieras respirar. Es una indicación al modelo, no una garantía.
- `--por-bloques` genera cada línea no vacía por separado, reutiliza la misma referencia y une las tomas con `--pausa-ms` de silencio (220 por defecto). Pon una idea completa por línea. La entonación puede variar entre bloques: escucha las uniones. El paso `cortar` de `voz-whisper` puede acortar esas pausas.

```powershell
projects/.venv-tts/Scripts/python.exe -I .claude/skills/voz-clon/scripts/clonar.py --ref-audio projects/voces/<nombre>.wav --ref-text-file projects/voces/<nombre>.txt --texto-file projects/<slug>/.work/guion-hablado.txt --por-bloques --pausa-ms 220 --temperatura 0.95 --salida projects/<slug>/.work/voz-expresiva.wav
```

## Límite

Los agentes miden, pero no escuchan. El autor es quien valida cómo suena su voz clonada: parecido, acento, pronunciación, entonación y palabras omitidas o inventadas. Que el script termine bien no aprueba la toma.
