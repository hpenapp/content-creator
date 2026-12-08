# Content creator: videos cortos en español

Skills y agentes para pensar, escribir, grabar y animar videos cortos, por módulos, con `/producir` en Claude Code o en pareja Gemini + Claude vía Orca.

## Empezar

Abre tu agente en la raíz de este repositorio. Los módulos sirven con cualquier agente que lea Markdown; `/producir`, `/orquestar` y los agentes del equipo requieren Claude Code.

- **Todo el recorrido:** `/producir` y cuenta tu idea. Se detiene para que apruebes idea, guion, voz, dirección visual y video final, y pide tu «sí» antes de renderizar.
- **Solo una parte:** pídela («rebotemos un guion», «prepara esta toma»). Ver [los módulos](docs/modulos.md).
- **Trabajo dual Gemini + Claude vía Orca:** uno orquesta y revisa, el otro ejecuta y corrige. Ver [orquestación dual](workflows/orquestacion-dual.md).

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
| `ejecutor` | Cambios y mantenimiento del repositorio |
| `revisor` | Revisión cruzada sin editar archivos |
| `auditor` | Diagnostica qué falta en repo y entorno |

Hay dos skills de dirección: `/producir` (una pieza de video) y `/orquestar` (trabajo dual Gemini + Claude vía Orca).

## Estructura

| Ruta | Contenido |
|---|---|
| `.claude/skills/` | `producir`, `orquestar`, `cuestionar-guion`, `voz-whisper`, `voz-clon`, `referencias-opus`, `motion`, `sonido` |
| `.claude/agents/` | `ideas`, `guionista`, `editor-guion`, `director-visual`, `animador`, `master-sonido`, `control-calidad`, `ejecutor`, `revisor`, `auditor` |
| `workflows/` | Recorridos, incluida la [orquestación dual](workflows/orquestacion-dual.md) |
| `plantillas/` | Notas base, [encargo.md](plantillas/encargo.md), [feedback.md](plantillas/feedback.md) y [plan.md](plantillas/plan.md) |
| `docs/` | Módulos, criterios y [reglas del plan a largo plazo](docs/plan-largo-plazo.md) |
| `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` | Entrada para cada IA |
| `ORQUESTACION.md` | Estado del trabajo en el repositorio |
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

Parte de las skills de [JustCarlos30/skills-videos-cortos](https://github.com/JustCarlos30/skills-videos-cortos). [MIT](LICENSE).
