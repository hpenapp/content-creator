# Módulos

Un espacio para pensar, preparar y producir videos cortos por módulos, conversando con un agente. No hace falta recorrer todas las etapas: entras por la que necesitas.

Los módulos funcionan con cualquier agente que lea Markdown (Claude Code, Antigravity/Gemini, OpenCode u otro). `/producir` (el recorrido completo con paradas) y los agentes de `.claude/agents/` requieren Claude Code. Para el trabajo dual Gemini + Claude vía Orca, ver `~/.claude/reglas/orquestacion-dual.md` y `/orquestar` (globales).

## Entrar por lo que necesitas

| Lo que dices | Qué hacemos | Dónde paramos |
|---|---|---|
| «Traigo esta idea…» / «Rebotemos un guion…» | [Ideas y guion](../workflows/ideas-y-guion.md): conversar, encontrar el asunto y probar un recorrido | Mapa de la idea; guion completo cuando lo pidas |
| «Revisa / destroza este guion» | Skill [cuestionar-guion](../.claude/skills/cuestionar-guion/SKILL.md) | Veredicto y cambios prioritarios |
| «Que no suene a IA» (guion nuevo o textos de publicación) | Skill [humanizer](../.claude/skills/humanizer/SKILL.md): guiones nuevos antes de la voz y textos de `publicacion.md` | Texto natural, con datos y matices intactos |
| «Prepara esta grabación» | [Voz y subtítulos](../workflows/voz-y-subtitulos.md) con la skill voz-whisper | Voz y palabras verificadas; subtítulos si los pides |
| «Clonar voz para un guion» | Skill [voz-clon](../.claude/skills/voz-clon/SKILL.md) (en `.claude/skills/`) y después voz-whisper | El autor escucha y valida su voz clonada |
| «Usa Fish Audio en esta pieza» | Skill [voz-fish](../.claude/skills/voz-fish/SKILL.md): servicio externo, por créditos | Voz elegida y un «sí» por cada gasto |
| «Esta frase entra tarde / muévela a su escena» | [ajustar_voz.py](../.claude/skills/voz-fish/scripts/ajustar_voz.py), con cualquier voz | El autor escucha la versión nueva |
| «¿Con qué herramienta hago esto?» / «Hazlo en 3D» | Skill [motion-studio](../.claude/skills/motion-studio/SKILL.md) | Herramienta elegida; instalar exige un «sí» |
| «Abramos el sketchbook» | [Sketchbook visual](../workflows/sketchbook-visual.md): alternativas, secuencias y cuadros clave en el chat | Diseño elegido; puede quedarse como boceto |
| «Produzcamos estas secuencias» | [Producción](../workflows/produccion.md) con las skills motion y sonido | Vista previa; render cuando lo solicites |
| «Trabajen en pareja Gemini y Claude…» | Orquestación dual (Gemini + Claude): `~/.claude/reglas/orquestacion-dual.md`, con `~/.claude/plantillas/encargo.md` y `~/.claude/plantillas/feedback.md` | Dictamen y verificación; tras 2 rondas sin acuerdo, decide el autor |
| «Sigue con el plan» / «¿En qué vamos?» | [Plan a largo plazo](plan-largo-plazo.md) | Siguiente hito o la aprobación que falte |

Un recorrido posible es **idea → voz → sketchbook → producción**, pero también valen **voz lista → sketchbook** o **corrección → export**. Los tiempos de un boceto se ajustan al cerrar la voz.

## Qué se guarda

- `../piezas/<slug>/guion.md` y `sketchbook.md`: notas que el agente mantiene para retomar. Solo la que haga falta en cada etapa. Plantillas en [plantillas/](../plantillas/).
- `../piezas/<slug>/estado.md`: solo con `/producir`, creado desde [plantillas/estado.md](../plantillas/estado.md).
- `../projects/plan-largo-plazo.md`: plan privado a largo plazo, desde [plantillas/plan.md](../plantillas/plan.md). Reglas en [plan-largo-plazo.md](plan-largo-plazo.md).
- [criterios-de-guion.md](criterios-de-guion.md): bases (con fuentes) de los criterios editoriales y sus límites. Consulta opcional.

`<slug>` (minúsculas, números y guiones: `[a-z0-9-]`) es el mismo nombre en `piezas/` y `projects/`. Git también ignora `piezas/<slug>/` (solo `piezas/README.md` se versiona), así que los guiones y notas quedan privados en repositorios públicos. El código, audio, brief de motion y exports viven en `projects/<slug>/` (git lo ignora) o en un proyecto externo cuya ruta se anota en `piezas/<slug>/estado.md`. Las notas enlazan esos archivos en vez de duplicarlos.

## Empezar

Abre tu agente en la raíz del repositorio y di algo como:

- «Rebotemos un guion: traigo esta idea…»
- «Abramos sketchbook: me interesa contar ___; lo que me parece raro/chistoso es ___».

El agente devuelve una lectura de tu intención y una propuesta pequeña; una secuencia o decisión por ronda.
