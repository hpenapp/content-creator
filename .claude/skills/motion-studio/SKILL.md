---
name: motion-studio
description: "Consulta técnica en ai-motion-studio/ (copia de terceros) para elegir herramienta en 3D, video con IA, edición o audio. Úsala cuando un episodio necesite algo que motion, sonido o voz-whisper no cubren."
---

# Consulta técnica: ai-motion-studio

`ai-motion-studio/` es una copia sin cambios de [gmidave/ai-motion-studio](https://github.com/gmidave/ai-motion-studio) (commit `749a2ed`, [MIT](../../../ai-motion-studio/LICENSE)). Aquí solo se consulta; no se edita. Si choca con lo que diga el autor, `AGENTS.md`, la pauta de la serie o las skills propias, mandan estas.

## Lo que no cambia en la serie de animales

- Estilo, voces, zonas libres y sonido: los de la pauta (`projects/pauta-serie-animales.md`). Formato: 1080×1920 a **30 fps**.
- No uses `pipelines/render-and-master.sh` en episodios: recodifica a 60 fps y sobrescribe la salida. Sigue con `scripts/masterizar.py` y `scripts/qc.py --ep` del proyecto.
- Instalar o descargar algo (`setup/install.sh`, `npm`, `pip`, modelos) exige mostrar el comando y un «sí».
- Subtítulos: `auto-captions.sh` usa un modelo en inglés; transcribe con `voz-whisper`.

## Qué leer

| Necesidad | Guía |
|---|---|
| Elegir herramienta | Tabla «Task-to-Tool Routing» de [su AGENTS.md](../../../ai-motion-studio/AGENTS.md) |
| Escenas y personajes 3D | [3d-and-cad](../../../ai-motion-studio/skills/3d-and-cad/SKILL.md) y `projects/comun/plantilla-3d/` (privada, con su README) |
| Diagramas y motion graphics | [motion-graphics](../../../ai-motion-studio/skills/motion-graphics/SKILL.md) |
| Video o imagen con IA | [ai-video-and-splatting](../../../ai-motion-studio/skills/ai-video-and-splatting/SKILL.md) |
| Cortes y conversión | [editing-and-export](../../../ai-motion-studio/skills/editing-and-export/SKILL.md) |
| Música y efectos | [voice-and-audio](../../../ai-motion-studio/skills/voice-and-audio/SKILL.md) |

## Herramientas opcionales

Un clon no trae ninguna. Muestra el comando y espera el «sí»; los modelos no van al disco del sistema. Requisitos revisados el 2026-12-29 en la página de cada proyecto.

| Herramienta | Para qué | Comando que se mostraría | Cuidado |
|---|---|---|---|
| [rembg](https://github.com/danielgatis/rembg) | Quitar el fondo de una foto o imagen, sobre todo en portadas | `python -m venv projects/comun/herramientas/rembg` y, con el Python de ese entorno, `-m pip install "rembg[cpu,cli]" pillow` | Define `REMBG_HOME` antes del primer uso: descarga un modelo. El código es MIT, pero cada modelo tiene su licencia; `bria-rmbg` exige pago para uso comercial |
| [Blender](https://www.blender.org/download/) y [mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | Modelar un animal que no salga bien por código | Instalar Blender, `uv` y el addon; después `claude mcp add blender uvx mcp-for-blender` | Ejecuta Python dentro de Blender: usa `BLENDER_MCP_SAFE_MODE=1`, `DISABLE_TELEMETRY=true` y solo `localhost`. GPL-3.0 |
| [Tone.js](https://tonejs.github.io/) | Música o efectos hechos por código | Copiar `ai-motion-studio/templates/tonejs/` a `projects/<slug>/` | MIT. La plantilla carga la librería de internet. Exporta a WAV y mezcla con `sonido` |
| [TRELLIS](https://github.com/microsoft/TRELLIS) | Imagen a modelo 3D | Ninguno por ahora | Pide 16 GB de VRAM y solo está probado en Linux: comprueba el equipo antes de proponerlo |
| Fish Audio | Voz de un personaje o episodio especial | Skill [voz-fish](../voz-fish/SKILL.md) | Por créditos, con un «sí» por gasto |

Recorte con `rembg`, una vez instalado y con `REMBG_HOME` definido (en el equipo del autor, `E:/Archivo/04-Proyectos-Dev/Modelos-IA/rembg`):

```bash
projects/comun/herramientas/rembg/Scripts/rembg i -m isnet-general-use entrada.png salida-nueva.png
```

- Indica siempre `-m isnet-general-use` (modelo de [DIS](https://github.com/xuebinqin/DIS), Apache-2.0). Sin `-m` usa `bria-rmbg`: casi 1 GB y de pago para uso comercial. Por eso no uses `cutout-and-composite.py`, que no deja elegir modelo.
- No uses los modelos que piden una clave (`atlascloud`, `withoutbg`): son servicios externos.
- Sobrescribe la salida: usa un nombre nuevo. Revisa los bordes a la vista. No recortes a personas sin su permiso.

Antes de adoptar una herramienta, revisa su licencia en los [avisos](../../../ai-motion-studio/THIRD_PARTY_NOTICES.md): algunas son solo para uso no comercial.
