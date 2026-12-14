# Producir una pieza

Para implementar secuencias ya elegidas en `projects/<slug>/` o en un proyecto externo. No reconstruye las etapas anteriores.

1. **Proyecto.** Acuerda cuál es y lee sus instrucciones, brief y configuración antes de editar. El brief de motion es `projects/<slug>/brief.md` (o `brief.md` en la raíz del proyecto externo); créalo si no existe. Completa intención, público, guion, duración/formato y criterio de aprobación. Si el proyecto Remotion es nuevo, créalo primero sobre carpeta vacía (`npx create-video@latest projects/<slug>`), antes de crear `video.json`.
2. **Contrato de motion.** Lee la skill [motion](../.claude/skills/motion/SKILL.md) y anota en ese `brief.md`, por secuencia, qué debe entenderse, qué causa cada movimiento y los estados de entrada/salida, partiendo de lo acordado en el sketchbook.
3. **Implementar.** Arranca la vista previa del proyecto (p. ej. Remotion Studio) y comparte la URL real. Animación por frame, recursos locales, sin reloj ni aleatoriedad sin semilla. Primero cuadros clave; luego secuencia continua con voz. Si el sketchbook usa fondo pintado con Gen AI (B1), genera o reutiliza primero el PNG `9:16` vacío (sin protagonista, personajes, texto ni marca de agua; preferentemente por lotes de hábitat en un lote ya aprobado), respetando el horizonte y el tercio superior despejado del sketchbook, y cárgalo en local con `staticFile()` para el video y la portada; el fondo SVG queda como respaldo.
4. **Sonido.** Con imagen estable, sigue la skill [sonido](../.claude/skills/sonido/SKILL.md). Documenta archivos, procedencia y licencia.
5. **Revisar y entregar.** Ejecuta los chequeos del proyecto, revisa inicio, mitad y final en tamaño de teléfono. Renderiza solo cuando se pida; reproduce y escucha el archivo final. Entrega ruta exacta, comprobaciones y pendientes reales. Cierra la vista previa que abriste.

Pasar chequeos técnicos no equivale a aprobación: la aprueba quien ve y escucha el video.
