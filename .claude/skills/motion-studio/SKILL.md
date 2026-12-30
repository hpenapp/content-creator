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

Antes de adoptar una herramienta, revisa su licencia en los [avisos](../../../ai-motion-studio/THIRD_PARTY_NOTICES.md): algunas son solo para uso no comercial.
