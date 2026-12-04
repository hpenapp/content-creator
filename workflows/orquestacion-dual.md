# Orquestación dual (Gemini + Claude)

Para trabajar en pareja **Gemini (Antigravity) + Claude** sobre este repositorio con Orca: uno **orquesta y revisa**, el otro **ejecuta y aplica cambios**; el primero da **feedback estructurado** y el contrario aplica los ajustes hasta cerrar con verificación. Los roles pueden invertirse si el autor lo pide.

## Roles

| Rol | Quién (por defecto) | Qué hace | Qué no hace |
|---|---|---|---|
| Orquestador / revisor cruzado | Antigravity/Gemini, o Claude con [`/orquestar`](../.claude/skills/orquestar/SKILL.md) | Conversa con el autor, diseña la arquitectura, reparte encargos con archivos disjuntos, revisa con ojos frescos y emite dictámenes | No pisa archivos de los workers mientras ejecutan |
| Ejecutor | Workers de Claude vía Orca (o Antigravity/Gemini si se invierten los roles) | Implementa dentro de su alcance, ejecuta pruebas y el validador, aplica las rondas de feedback | No sale de sus archivos permitidos |
| Autor (humano) | Quien pide el trabajo | Aprueba decisiones editoriales y creativas, instalaciones, renders y `commit`/`push` | |

## Ciclo en cuatro pasos

1. **Encargo.** El orquestador redacta cada encargo con [plantillas/encargo.md](../plantillas/encargo.md) y lo despacha por Orca. En esta máquina usa `--environment local` y pasa los textos largos desde archivo: `--spec-file` al crear el worker, `--body-file` al enviar o responder. En Windows, nunca heredocs.
2. **Ejecución.** El ejecutor trabaja solo en sus archivos permitidos, corre validaciones reales (incluida `python -I -B scripts/validar_repo.py`) y entrega evidencia y límites.
3. **Feedback cruzado.** El modelo contrario, o el agente `revisor`, revisa el diff o resultado sin editar archivos y devuelve un dictamen con [plantillas/feedback.md](../plantillas/feedback.md): `APROBADO`, `CAMBIOS REQUERIDOS` o `BLOQUEADO`.
4. **Ajustes y cierre.** Con `CAMBIOS REQUERIDOS`, el ejecutor corrige y vuelve a verificar; el revisor confirma el cierre. Con `BLOQUEADO`, se resuelve el impedimento o se consulta al autor.

**Tope de 2 rondas de ajustes.** Si después siguen el desacuerdo o el bloqueo, se escala al autor con opciones concretas.

## Evitar colisiones en Orca

- Un solo escritor por archivo a la vez. En paralelo, los alcances son estrictamente disjuntos.
- Si el trabajo depende de cambios sin commit en la rama actual: `--worktree current`, con archivos disjuntos.
- Si es independiente y parte de una rama limpia: `--worktree new-child`.
- Los workers en paralelo se lanzan desde una sola invocación del shell.
- El feedback a un worker existente se envía con `orca orchestration send --to dispatch:<id> --subject "..." --body-file <feedback>`.
- Espera el aviso de Orca; no hagas polling manual.

## Qué agente usar

Definidos en `.claude/agents/`:

| Caso | Agente |
|---|---|
| Proponer ángulos | `ideas` |
| Escribir o reescribir un guion | `guionista` |
| Criticar un guion | `editor-guion` |
| Secuencias y cuadros clave | `director-visual` |
| Animar en Remotion | `animador` |
| Voz, efectos y mezcla | `master-sonido` |
| Revisar un video antes de entregarlo | `control-calidad` |
| Cambios y mantenimiento del repositorio | `ejecutor` |
| Revisar un diff o resultado sin editarlo | `revisor` |
| Diagnosticar qué falta en repo y entorno | `auditor` |

Para recorrer una pieza completa de video con sus aprobaciones, usa [`/producir`](../.claude/skills/producir/SKILL.md).

## Cierre de sesión (opcional)

Para retomar otro día, guarda en `projects/sesion-<fecha>-<tema>.md` lo cerrado, lo pendiente, las decisiones del autor y el siguiente paso. `projects/` está en `.gitignore`: esa nota nunca va a git.
