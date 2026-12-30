# Content creator: videos cortos en español

Skills y agentes para pensar, escribir, grabar y animar videos cortos, por módulos, con `/producir` en Claude Code o en pareja Gemini + Claude vía Orca.

## Empezar

Abre tu agente en la raíz de este repositorio. Los módulos sirven con cualquier agente que lea Markdown; `/producir` y los agentes del equipo requieren Claude Code.

- **Todo el recorrido:** `/producir` y cuenta tu idea. Se detiene para que apruebes idea, guion, voz, dirección visual y video final, y pide tu «sí» antes de renderizar.
- **Solo una parte:** pídela («rebotemos un guion», «prepara esta toma»). Ver [los módulos](docs/modulos.md).
- **Trabajo dual Gemini + Claude vía Orca:** uno orquesta y revisa, el otro ejecuta y corrige. Ver `~/.claude/reglas/orquestacion-dual.md` (configuración global del autor, no incluida en este repo) (global) y `/orquestar`.

## Equipo

| Agente | Qué hace |
|---|---|
| `ideas` | Propone ángulos |
| `guionista` | Escribe el guion |
| `editor-guion` | Critica el guion |
| `director-visual` | Secuencias y cuadros clave |
| `animador` | Remotion |
| `master-sonido` | Voz, efectos y mezcla |
| `control-calidad` | Revisa la entrega |
| `auditor` | Diagnostica qué falta en repo y entorno |

`/producir` dirige una pieza de video. `/orquestar` (trabajo dual Gemini + Claude vía Orca) y los agentes `ejecutor`, `revisor`, `explorador`, `probador` y `editor-simple` son globales (`~/.claude/`).

## Estructura

| Ruta | Contenido |
|---|---|
| `.claude/skills/` | `producir`, `cuestionar-guion`, `voz-whisper`, `voz-clon`, `referencias-opus`, `motion`, `sonido`, `humanizer`, `voz-fish`, `motion-studio` |
| `ai-motion-studio/` | Guía técnica de terceros, solo de consulta |
| `.claude/agents/` | `ideas`, `guionista`, `editor-guion`, `director-visual`, `animador`, `master-sonido`, `control-calidad`, `auditor` |
| `workflows/` | Recorridos por etapa |
| `plantillas/` | Notas base y [plan.md](plantillas/plan.md) |
| `docs/` | Módulos, criterios y [reglas del plan a largo plazo](docs/plan-largo-plazo.md) |
| `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` | Entrada para cada IA |
| `PLAN.md` | Estado del trabajo en el repositorio |
| `scripts/validar_repo.py` | Validador de integridad del repositorio |
| `piezas/<slug>/` | Notas de cada video y, con `/producir`, `estado.md` (git las ignora; solo piezas/README.md se versiona) |
| `projects/<slug>/` | Código, audio, brief de motion y exports (git lo ignora) |

## Requisitos

Python 3.7+ con NumPy, FFmpeg/ffprobe, `whisper-cli` de [whisper.cpp](https://github.com/ggml-org/whisper.cpp) y un modelo GGML multilingüe. Opcional, para clonación de voz local: [Qwen3-TTS](.claude/skills/voz-clon/SKILL.md) en un entorno aislado con GPU NVIDIA. Para animar, Node y un proyecto Remotion. Para el trabajo dual Gemini + Claude, Orca (`orca`). Comprueba la parte de voz con (en Windows usa `python` o `py -3.12`, no `python3`):

```bash
python -I .claude/skills/voz-whisper/scripts/requisitos.py
```

Comprueba la integridad del repositorio con:

```bash
python -I -B scripts/validar_repo.py
```

No se incluyen música, efectos, modelos, fuentes ni clips de terceros.

## Límites

Los agentes miden, pero no escuchan. La aprobación final es de quien ve y oye el video. No se publica nada automáticamente.

## Origen y licencia

Parte de las skills de [JustCarlos30/skills-videos-cortos](https://github.com/JustCarlos30/skills-videos-cortos). [MIT](LICENSE). La skill `humanizer` proviene de [blader/humanizer](https://github.com/blader/humanizer) (MIT, [su licencia](.claude/skills/humanizer/LICENSE)). `ai-motion-studio/` es una copia sin cambios de [gmidave/ai-motion-studio](https://github.com/gmidave/ai-motion-studio) (MIT, [su licencia](ai-motion-studio/LICENSE)); las herramientas que cataloga tienen licencias propias ([avisos](ai-motion-studio/THIRD_PARTY_NOTICES.md)).
