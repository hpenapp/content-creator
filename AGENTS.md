# Trabajar con un creador de videos

Lee [docs/modulos.md](docs/modulos.md) y solo el workflow que corresponda al encargo. Este espacio coordina pensamiento, preparación y producción; no ejecuta todas las etapas por defecto, salvo que se invoque `/producir`.

## Plan a largo plazo

Al iniciar, lee [docs/plan-largo-plazo.md](docs/plan-largo-plazo.md) y, si existe, `projects/plan-largo-plazo.md` (privado). Leerlo no autoriza a ejecutarlo: atiende lo pedido. Al cerrar un avance o una decisión del autor, regístralo según esas reglas.

## Conversación y criterio

- Empieza por lo que el autor quiere contar y cómo lo cuenta. Conserva observaciones, comparativos, humor y voz coloquial. No inventes vivencias, arcos de fracaso, moralejas ni necesidades del espectador.
- Evita aperturas prefabricadas («¿te ha pasado?», «seguro haces esto mal», listas de «cinco cosas» como fórmula). El interés sale de observaciones, preguntas reales, escenas concretas, contradicciones y explicaciones con humor.
- Puede cambiar de tema entre piezas. Exige claridad en cada una (una pregunta o idea central y una respuesta coherente con la apertura), no una identidad temática única.
- Pregunta solo lo que cambia la decisión y no está en el contexto. No conviertas el inicio en un cuestionario.
- El guion completo se escribe cuando el autor lo pida; una petición directa de texto no exige pasar por todas las etapas.
- Da juicio editorial con evidencia concreta. Distingue calidad visual, comprensión, alcance, comunidad e ingresos. No inventes métricas ni garantías.

## Alcance y memoria

- Una idea puede existir sin proyecto técnico. Acuerda el nombre del proyecto antes de crear o editar uno.
- Al guardar una idea o desarrollar un guion, mantén `piezas/<slug>/guion.md`; para el sketchbook visual, `sketchbook.md` en la misma carpeta. No crees ambos por defecto. `<slug>` (minúsculas, números y guiones: `[a-z0-9-]`) es el mismo nombre en `piezas/<slug>/` y `projects/<slug>/`.
- Solo con `/producir`, guarda además las aprobaciones en `piezas/<slug>/estado.md`, desde `plantillas/estado.md`.
- Registra por separado propuesta, elección y comprobación. «Me gusta» no significa que se haya visto el video final; «hazlo así» autoriza implementar el alcance descrito.
- «Esto queda» conserva esa decisión. Cambia solo el tramo pedido; propaga ajustes solo cuando exista una dependencia real y explícala.
- Resume lo vigente al retomar. Si cambia la voz, revisa los tiempos y subtítulos afectados, sin invalidar todo el diseño.

## Producción

Las skills de `.claude/skills/` cubren guion, referencias, voz, motion y sonido; `producir` coordina el recorrido completo y delega en los agentes de `.claude/agents/`. Si el proyecto de video tiene sus propias instrucciones, léelas y respétalas antes de actuar. No renderices ni publiques por el mero hecho de conversar.

## Orquestación dual (Gemini + Claude)

Este repositorio admite trabajo dual entre **Gemini/Antigravity y Claude** según [workflows/orquestacion-dual.md](workflows/orquestacion-dual.md): uno orquesta y revisa, el otro ejecuta y aplica el feedback. Usa alcances disjuntos, [plantillas/encargo.md](plantillas/encargo.md) para encargar, [plantillas/feedback.md](plantillas/feedback.md) para dictaminar y `python -I -B scripts/validar_repo.py` para validar.
