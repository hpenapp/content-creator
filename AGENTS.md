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

Las skills de `.claude/skills/` cubren guion, referencias, voz, motion y sonido; `producir` coordina el recorrido completo y delega en los agentes de `.claude/agents/`. `humanizer` (en `.claude/skills/`) es obligatoria en guiones aún no hechos, antes de la voz, y en textos de publicación con fecha de salida desde 2026-12-16 (Ep. 9+). Si el proyecto de video tiene sus propias instrucciones, léelas y respétalas antes de actuar. No renderices ni publiques por el mero hecho de conversar.

- **Voz:** por defecto, local con `voz-clon`. [voz-fish](.claude/skills/voz-fish/SKILL.md) (Fish Audio, externo y por créditos) es opcional: solo si el autor lo pide para esa pieza, con un «sí» por gasto y los permisos revisados antes de publicar.
- **Consulta técnica:** [motion-studio](.claude/skills/motion-studio/SKILL.md) da acceso a `ai-motion-studio/`, copia de terceros que no se edita. No cambia el estilo ni el formato de la serie.

### Salida final de cada episodio

El autor publica con una app externa que lee `out/` en la raíz del repo (git lo ignora). Renderiza ahí directamente, sin copiar desde otra carpeta:

```text
out/<NNN>-<slug>/<NNN>-<slug>-v<N>.mp4
out/<NNN>-<slug>/portada-<NNN>-<slug>-1080x1920.png
out/<NNN>-<slug>/publicacion.md
```

- `NNN`: número de episodio con tres dígitos (`001`, `010`, `120`); no se repite. `slug`: `[a-z0-9-]`.
- Cada corrección sube `N`; nunca sobrescribas una versión anterior.
- `publicacion.md`: título de YouTube; texto y hashtags para YouTube, Facebook, Instagram y TikTok; si es contenido para niños; si requiere etiqueta de IA.
- Confirmación: solo cuando el autor confirme un episodio como terminado, añade o actualiza en la lista inicial de su `publicacion.md` la línea `- Confirmado: sí` (exactamente así, con tilde; la app solo reconoce esa forma) y, solo si el autor da fecha y hora, `- Salida: AAAA-MM-DD HH:MM`. Sin confirmación, no escribas la línea o déjala como `- Confirmado: no`. No muevas ni copies archivos para esto.
- No edites otros repositorios (tampoco los de publicación).
- No escribas `projects/publicacion/cola.json` ni `projects/publicacion/bitacora.jsonl`. No publiques ni programes nada.

## Orquestación dual

La forma de trabajar con orquestador y workers es global: `~/.claude/reglas/orquestacion-dual.md` y `/orquestar`.
Aquí: los agentes de dominio de `.claude/agents/` y el validador `python -I -B scripts/validar_repo.py --estricto`.

## Proyecto y estructura

- Instrucciones, skills y agentes para producir videos cortos en español (guion, voz, motion, sonido y publicación). Sin código de aplicación ni dependencias propias.
- Intocables sin un «sí» del autor: `piezas/` y `projects/` (privados, git los ignora), los exports aprobados y `out/`. `projects/publicacion/cola.json` y `bitacora.jsonl` no se escriben.

## Comandos

- Instalar: nada para validar (Python 3 del sistema). Las dependencias de voz y audio, solo con el comando mostrado antes y un «sí» del autor.
- Validar (pruebas y lint): `python -I -B scripts/validar_repo.py --estricto`.
