# Piezas

Una carpeta por idea trabajada: `<slug>/guion.md` y, si se llega al diseño visual, `sketchbook.md` (plantillas en `../plantillas/`). Solo con `/producir` se añade `estado.md`, desde `../plantillas/estado.md`. `<slug>` (minúsculas, números y guiones: `[a-z0-9-]`) es el mismo nombre que en `projects/<slug>/`. `git` ignora las piezas locales y solo versiona este `README.md`, para mantener guiones y notas privados en repositorios públicos. Los bocetos van junto a la nota, por ejemplo en `bocetos/`.

Las notas guardan intención, recorrido, diseño y decisiones. El código, audio, brief de motion y exports viven en `projects/<slug>/` (git lo ignora) o en un proyecto externo cuya ruta se anota en `piezas/<slug>/estado.md`. Enlázalos desde aquí sin duplicarlos.
