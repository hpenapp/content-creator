---
name: motion
description: Diseña y revisa motion graphics en Remotion a partir de un guion, con causalidad, jerarquía visual y animación determinista por frame. Úsala al animar o corregir movimiento, una vez clara la historia.
---

# Motion que explica

Lee el brief, la voz y las restricciones del proyecto. El brief es `projects/<slug>/brief.md`, o `brief.md` en la raíz del proyecto externo; en `/producir` lo escribe solo `animador`. Antes de programar, define qué debe entenderse, la frase o acción que causa el movimiento y el cuadro de entrada y salida. Si la historia no está clara, resuelve ese punto antes de añadir efectos.

## Contrato breve por escena

Anota en ese brief: idea, objeto protagonista, causa de cada transición, énfasis, tiempos, estado de entrada/salida y eventos sonoros. Usa los tiempos reales de voz cuando existan; no inventes sincronía exacta a partir del texto.

- Un protagonista por momento; los secundarios acompañan sin competir. Deja tiempo para entender el resultado de cada acción.
- El movimiento debe revelar una relación: causa, consecuencia, contraste, acumulación o cambio de escala. Un corte directo puede resolver una transición.
- Reserva el mayor énfasis para los descubrimientos importantes. No hagas un impacto por palabra; número de golpes y tiempo de quietud dependen de la pieza.
- Compón textos y objetos sin solapes. Usa márgenes de la plataforma si están verificados; no llames oficial a una guía de terceros. Revisa a tamaño de móvil.
- Usa anticipación, peso y asentamiento cuando ayuden a entender la acción. No mantengas rebotes, cámara o partículas después de que cumplieron su función.
- Si una captura explica mejor un paso, úsala. No rehagas una pieza aprobada cuando un export existente resuelve el mismo contenido.

## Remotion

Lee primero la estructura existente y sus comandos de proyecto. Calcula animación desde `useCurrentFrame()` y fps; usa `interpolate` o `spring` con extrapolación y duración controladas. Dentro de `Sequence`, el frame es local: convierte los tiempos globales cuando corresponda. Evita reloj de pared, `Math.random()` sin semilla y efectos CSS que avancen independientemente del render.

Recursos locales referenciados con `staticFile()`. Registra procedencia y licencias. Si adoptas una técnica de referencia, describe qué adaptaste; no atribuyas la calidad o viralidad a una herramienta por sí sola.

## Fondos ilustrados con Gen AI (B1)

Para un estilo híbrido (fondo pictórico y personajes 2D), el fondo puede generarse como una imagen vertical `9:16` vacía —sin protagonista, otros personajes, texto ni marca de agua— siguiendo la referencia de estilo del proyecto (p. ej., con un worker de Orca `--agent antigravity` y generación nativa de imágenes). Respeta la altura del horizonte y el tercio superior despejado definidos en el sketchbook.

- Reutiliza el mismo PNG en todo el video y la portada. Cárgalo en local con `staticFile()` mediante un componente determinista por frame (p. ej., `FondoPintado` en una carpeta común del proyecto, con deriva suave, `zoom` y tinte de luz).
- Para un lote ya aprobado de varios episodios, genera por lotes de hábitats y guarda una biblioteca local compartida para reutilizar biomas. Sin acceso o cuota, usa un hábitat compatible o un fondo SVG como respaldo.
- Mantén en Remotion/SVG los personajes animados por piezas, los testigos recurrentes, la tipografía y los subtítulos: preserva rigging, sincronía y rigor anatómico.
- Una portada ilustrada completa con protagonista generado (B2) es solo una opción puntual; antes de adoptarla, revisa a ojo la anatomía, que no haya texto ni marca de agua y que el tercio superior quede despejado.
- Registra la procedencia y mantén la divulgación de IA en `publicacion.md` cuando corresponda.

## Revisar

Revisa inicio, momento explicativo y final de cada escena y reproduce el tramo completo: las imágenes quietas no prueban legibilidad temporal. Comprueba continuidad, subtítulos y una sola pista de voz. Ejecuta los chequeos definidos por el proyecto. Renderiza cuando se solicite; mide audio y revisa el archivo final, no solo la vista previa. Informa qué viste, qué escuchaste y qué queda pendiente.

## Vertical 9:16

Si el proyecto no define otra cosa, parte de 1080×1920 a 30 fps y deja libres aproximadamente 10 % arriba, 20 % abajo y 10 % a la derecha. Es un criterio de trabajo, no una norma de plataforma: compruébalo en la app de destino.

- Subtítulos en bloques cortos, con contraste suficiente y siempre en la misma zona.
- Cada texto permanece lo bastante para leerlo dos veces en voz baja.
- Extrae stills de entrada, cambio y resultado de cada secuencia y míralos reducidos a tamaño de teléfono.
