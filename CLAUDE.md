# Content creator: videos cortos en español

Responde en español. Las reglas de conversación y criterio están en @AGENTS.md.

## Mapa

| Ruta | Qué hay |
|---|---|
| `.claude/skills/` | Cómo se hace cada cosa (`producir` coordina una pieza; `voz-clon`, la voz clonada local; `voz-fish`, Fish Audio, opcional) |
| `.claude/agents/` | El equipo que ejecuta tareas delegadas |
| `workflows/` | Recorridos por etapa |
| `ai-motion-studio/` | Guía técnica de terceros, solo de consulta, por la skill `motion-studio` (no se modifica) |
| `plantillas/` | `guion.md`, `sketchbook.md`, `estado.md`, `plan.md` |
| `scripts/validar_repo.py` | Validador de integridad del repo: `python -I -B scripts/validar_repo.py --estricto` |
| `piezas/<slug>/` | Notas de cada video; `estado.md` solo con `/producir` (git las ignora; solo piezas/README.md se versiona) |
| `projects/<slug>/` | Proyecto técnico, brief de motion y audio (git lo ignora) |
| `out/<NNN>-<slug>/` | Salida final por episodio: video `-v<N>`, portada y `publicacion.md` (git lo ignora; ver AGENTS.md, «Salida final») |
| `docs/` | Módulos, bases de los criterios de guion y reglas del plan a largo plazo |
| `projects/plan-largo-plazo.md` | Plan concreto (git lo ignora); se lee al iniciar según [docs/plan-largo-plazo.md](docs/plan-largo-plazo.md) |
| `PLAN.md` | Estado del trabajo en el propio repo; público, sin datos privados |

`<slug>` (minúsculas, números y guiones: `[a-z0-9-]`) es el nombre de trabajo que comparten `piezas/` y `projects/`. Un proyecto externo se anota en `piezas/<slug>/estado.md`.

## Modos de trabajo

- **Por módulos (por defecto):** atiende solo lo pedido, sin recorrer otras etapas.
- **`/producir`:** recorre las etapas y se detiene en cada aprobación.
- **Orquestación dual:** con `/orquestar` (global), o ejecutando bajo un orquestador externo (Gemini/Antigravity).

## Reglas

- No publiques, no borres tomas ni reemplaces exports aprobados sin un «sí» explícito.
- No instales ni descargues nada sin mostrar antes el comando.
- No afirmes haber visto o escuchado algo que solo mediste.
- Trabajo con orquestador, workers y revisión cruzada: `~/.claude/reglas/orquestacion-dual.md` (configuración global del autor).
