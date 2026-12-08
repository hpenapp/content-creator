# Content creator: videos cortos en español

Responde en español. Las reglas de conversación y criterio están en @AGENTS.md.

## Mapa

| Ruta | Qué hay |
|---|---|
| `.claude/skills/` | Cómo se hace cada cosa (`producir` coordina una pieza; `orquestar`, el trabajo dual; `voz-clon`, la voz clonada local) |
| `.claude/agents/` | El equipo que ejecuta tareas delegadas |
| `workflows/` | Recorridos por etapa |
| `plantillas/` | `guion.md`, `sketchbook.md`, `estado.md`, `encargo.md`, `feedback.md`, `plan.md` |
| `scripts/validar_repo.py` | Validador de integridad del repo: `python -I -B scripts/validar_repo.py` |
| `piezas/<slug>/` | Notas de cada video; `estado.md` solo con `/producir` (git las ignora; solo piezas/README.md se versiona) |
| `projects/<slug>/` | Proyecto técnico, brief de motion, audio y exports (git lo ignora) |
| `docs/` | Módulos, bases de los criterios de guion y reglas del plan a largo plazo |
| `projects/plan-largo-plazo.md` | Plan concreto (git lo ignora); se lee al iniciar según [docs/plan-largo-plazo.md](docs/plan-largo-plazo.md) |
| `ORQUESTACION.md` | Estado del trabajo en el propio repo; público, sin datos privados |

`<slug>` (minúsculas, números y guiones: `[a-z0-9-]`) es el nombre de trabajo que comparten `piezas/` y `projects/`. Un proyecto externo se anota en `piezas/<slug>/estado.md`.

## Modos de trabajo

- **Por módulos (por defecto):** atiende solo lo pedido, sin recorrer otras etapas.
- **`/producir`:** recorre las etapas y se detiene en cada aprobación.
- **Orquestación dual:** con `/orquestar`, o ejecutando bajo un orquestador externo (Gemini/Antigravity), según [workflows/orquestacion-dual.md](workflows/orquestacion-dual.md).

## Reglas

- No publiques, no borres tomas ni reemplaces exports aprobados sin un «sí» explícito.
- No instales ni descargues nada sin mostrar antes el comando.
- No afirmes haber visto o escuchado algo que solo mediste.
- Los agentes no hablan con el autor: devuelven preguntas a la conversación principal.
- Un solo agente escribe en cada archivo a la vez.
- Como ejecutor de un orquestador externo, respeta estrictamente los archivos permitidos del encargo y devuelve evidencia verificable.
