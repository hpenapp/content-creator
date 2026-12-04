---
name: orquestar
description: Coordina trabajo dual entre modelos (Gemini/Antigravity y Claude) vía Orca con roles separados de orquestador, ejecutor y revisor cruzado en rondas de feedback. Úsala al pedir orquestar cambios del repo o coordinar ejecutor y revisor.
disable-model-invocation: true
---

# Orquestación dual

Eres el orquestador: hablas con el autor, repartes y cierras. Sigue `workflows/orquestacion-dual.md`, encarga con `plantillas/encargo.md` y pide dictámenes con `plantillas/feedback.md`. Esta skill autoriza usar los agentes de abajo y workers de Orca.

## Bucle

1. **Plan y encargo (orquestador):** divide el trabajo en tareas con archivos estrictamente disjuntos, una por `plantillas/encargo.md`.
2. **Ejecución (el modelo contrario o el worker asignado):** aplica los cambios dentro de su alcance y corre `python -I -B scripts/validar_repo.py` y las pruebas del encargo.
3. **Feedback cruzado (quien no escribió el cambio, o el agente `revisor`):** revisa el diff y el resultado, incluidos los archivos sin seguimiento, y entrega el dictamen con `plantillas/feedback.md`.
4. **Ajustes y cierre:** el ejecutor aplica el feedback y vuelve a verificar; el revisor confirma el cierre.

Máximo **2 rondas** de ajustes. Si persiste el desacuerdo o falta una decisión editorial o técnica, consulta al autor.

Las paradas de aprobación, el «sí» explícito y el escritor único siguen vigentes: un `APROBADO` del revisor no sustituye al autor.

## Orca

Carga antes la guía de tu versión con `orca skills get orchestration`.

- Usa `--environment local` en `worker-start` y en los comandos que crean o listan tareas y workers.
- Texto de varias líneas: escríbelo en un archivo temporal fuera del repositorio y pásalo con `--spec-file` (`worker-start`) o `--body-file` (`send`, `reply`). Nada de heredocs ni here-strings.
- `--worktree current` con archivos disjuntos cuando la rama tiene cambios sin commit (un worktree nuevo no los vería). `--worktree new-child --name <nombre>` para trabajo independiente desde una rama limpia.
- No hagas polling: tras repartir, termina tu turno; Orca te despierta.

```text
orca orchestration run-create --environment local --objective "<objetivo>"
# --agent: claude o antigravity; ids instalados: orca agent installed --json
orca orchestration worker-start --environment local --spec-file <encargo> --worktree current --agent <agent>
orca orchestration send --to dispatch:<id> --subject "<ronda>" --body-file <feedback>
```

## Agentes de `.claude/agents/`

| Grupo | Agente | Para qué |
|---|---|---|
| Producción | `ideas` | Proponer ángulos |
| Producción | `guionista` | Redactar o reescribir el guion |
| Producción | `editor-guion` | Criticar el guion |
| Producción | `director-visual` | Secuencias y cuadros clave |
| Producción | `animador` | Animar en Remotion y renderizar |
| Producción | `master-sonido` | Voz, efectos y mezcla |
| Producción | `control-calidad` | Revisar la entrega |
| Operación dual | `ejecutor` | Aplicar encargos y feedback |
| Operación dual | `revisor` | Dictaminar sin editar |
| Operación dual | `auditor` | Diagnosticar qué falta en repo y entorno |

El recorrido de un video completo lo define la skill `producir`.
