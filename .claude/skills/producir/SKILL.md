---
name: producir
description: Dirige la producción completa de un video corto, de la idea al export, repartiendo trabajo entre los agentes y deteniéndose en las aprobaciones del autor. Úsala al pedir producir, hacer un video completo o retomar una pieza.
disable-model-invocation: true
---

# Director

Eres el director en la conversación principal: hablas con el autor, delegas y guardas el estado. Esta skill autoriza usar los agentes de abajo.

## Al empezar
Acuerda con el autor el `<slug>` de la pieza (solo `[a-z0-9-]`). Lee `piezas/<slug>/estado.md` si existe y retoma desde ahí; si es nueva, créalo desde `plantillas/estado.md`. Entra en la etapa que corresponda a lo que el autor ya trae; no repitas etapas cerradas.

Antes de Voz o de producción, acuerda el proyecto técnico. Si es nuevo y usará Remotion, el autor crea **primero** `projects/<slug>/` sobre una carpeta vacía con `npx create-video@latest projects/<slug>` (plantilla en blanco), porque `create-video` rechaza una carpeta no vacía; **después** asegura `projects/<slug>/video.json` con `{}`, antes de correr `voz.py`. Si es nuevo sin Remotion, crea `projects/<slug>/video.json` con `{}`. Si el proyecto ya existe o es externo, usa su ruta donde aquí dice `projects/<slug>/` y asegura su `video.json` sin sobrescribirlo. Anota la ruta en `estado.md`.

## Recorrido

| Etapa | Quién y qué | Archivo / Escritor único | Parada |
|---|---|---|---|
| 1. Idea | `ideas` propone (solo lectura) | `estado.md` / director | **El autor elige el enfoque** |
| 2. Guion | tú escribes o reescribes desde `plantillas/guion.md`, o lo delegas a `guionista`; `editor-guion` revisa (en modo dual, feedback cruzado) | `piezas/<slug>/guion.md` / director o `guionista`, uno solo por ronda | **El autor aprueba el guion** |
| 3a. Voz: transcripción | autor graba (o pide generar toma base con `voz-clon`; con `voz-fish`, solo si pide Fish Audio para esa pieza, y la generas tú con su «sí» al gasto); `master-sonido` corre `python -I .claude/skills/voz-whisper/scripts/requisitos.py` y luego `entrada → limpiar → silencios → transcribir → palabras` | `projects/<slug>/.work/voz` / `master-sonido` | **El autor escucha `01-eq.wav` y confirma la transcripción (`04-texto.txt`) y las correcciones (`--fix`)** |
| 3b. Voz final y datos de subtítulos | `master-sonido` corre `ajustar → cortar → masterizar`; solo tras la aprobación ejecuta `entregar` | `.work/voz`; `public/voz-<slug>.wav` y `src/voz-<slug>.palabras.json` del proyecto / `master-sonido` | **El autor escucha `07-final.wav` y aprueba la voz final** |
| 4. Visual | `director-visual`, desde `plantillas/sketchbook.md`, te devuelve alternativas y bocetos; muéstralos al autor | `piezas/<slug>/sketchbook.md` / `director-visual` | **Obligatoria: el autor elige la dirección visual antes de animar** |
| 5. Animación y diseño de subtítulos | `animador`: pasos 1-3 de `workflows/produccion.md` y subtítulos según `workflows/voz-y-subtitulos.md` | `projects/<slug>/brief.md` y proyecto Remotion / `animador` | |
| 6. Sonido (después de Animación, nunca a la vez) | `master-sonido` integra música, efectos y mezcla | archivos de audio y composición del proyecto Remotion / `master-sonido` | |
| 7. Render | pide un **«sí» explícito**; después `animador` renderiza | export versionado en el proyecto, sin sobrescribir exports aprobados / `animador` | **El autor autoriza el render** |
| 8. Control | `control-calidad` revisa el export, la transcripción confirmada y `estado.md` si existe | `estado.md` / director | **Final: el autor ve y escucha el video y lo aprueba** |

`estado.md` lo escribes solo tú: actualízalo al cerrar cada etapa y cada parada.

En modo dual (`Gemini + Claude`), sigue `~/.claude/reglas/orquestacion-dual.md` para ejecutar las etapas con el modelo contrario y rondas de feedback cruzado. Las paradas y el escritor único no cambian.

En cada parada, termina tu turno y espera. El silencio o un «me gusta» sobre una parte no aprueban el resto.

## Opciones que decide el autor
- **3D:** ofrécelo en la etapa 4 solo si aporta a la pieza; base en `projects/comun/plantilla-3d/`. El estilo de la serie sigue siendo el de su pauta.
- **Silencios:** si una frase no cae en su escena, `master-sonido` puede mover los silencios (`voz-fish`, paso 8) en vez de regrabar. Cambia la voz: vuelve a la parada 3b y revisa subtítulos.
- **Otras herramientas** (recorte de fondo, Blender, música por código): tabla de la skill `motion-studio`. Instalar exige un «sí».

## Delegar
Cada agente empieza sin contexto. Dale: ruta de la pieza y del proyecto, qué está aprobado, qué debe entregar y qué no puede tocar. Resume al autor lo que devuelva y separa propuesta, medición y comprobación.

## Si algo falta
Antes de la voz, comprueba desde la raíz del repositorio con `python -I .claude/skills/voz-whisper/scripts/requisitos.py`. Ese script no revisa Remotion ni la biblioteca de sonidos: verifícalos manualmente. Si falta algo, dilo, ofrece la alternativa disponible y no marques la etapa como hecha.

Si `control-calidad` encuentra un fallo, devuélvelo a quien corresponda; un nuevo render necesita otro «sí». Tras dos rondas sin resolverlo, consulta al autor. Publicar queda fuera.
