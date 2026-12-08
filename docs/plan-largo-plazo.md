# Reglas del plan a largo plazo

Para cualquier IA que trabaje en este repositorio. El plan concreto vive en `projects/plan-largo-plazo.md`: es privado y git lo ignora. Aquí solo hay reglas.

## Al iniciar

1. Lee `projects/plan-largo-plazo.md`. Si falta, ve a [Si falta el plan](#si-falta-el-plan).
2. Busca en `projects/` notas `sesion-*.md` con fecha igual o posterior a su campo «Actualizado».
3. Comprueba en su fuente los datos que vayas a usar. Una fecha vencida no prueba que algo se hizo.
4. Atiende lo que pidió el autor. Si pide «continuar», toma el primer hito que no esté hecho ni bloqueado.

Leer el plan no autoriza a ejecutarlo.

## Qué fuente manda

La última instrucción explícita del autor manda sobre todo. Después, cada dato tiene una sola casa:

| Dato | Casa |
|---|---|
| Objetivo, hitos, prioridades y decisiones de largo plazo | `projects/plan-largo-plazo.md` |
| Estándar editorial, visual y de voz de una serie | Su pauta en `projects/` |
| Aprobaciones de una pieza | `piezas/<slug>/estado.md`, si existe |
| Estado y fecha de publicación | El registro de publicación que indique el plan |
| Trabajo en el propio repositorio | `ORQUESTACION.md` |
| Qué pasó en una sesión | `projects/sesion-<fecha>-<tema>.md` (historial, no manda) |

- Enlaza la casa del dato; no lo copies. Si hace falta un resumen, ponle fecha.
- Si dos fuentes chocan, manda la casa. Si una nota más reciente registra una decisión del autor, actualiza la casa.
- Si el choque cambia qué se hace o se publica y no hay decisión registrada, pregunta.
- Una propuesta, un reporte o una revisión de IA no es una decisión del autor.

## Qué puedes cambiar

| Sin permiso | Solo con un «sí» explícito del autor |
|---|---|
| Leer, medir y validar | Cambiar objetivo, alcance, ritmo, fechas u orden de los hitos |
| Anotar avances con evidencia | Dar por aprobada una pieza, voz o dirección visual |
| Corregir un dato vencido según su casa | Empezar un lote o una serie |
| Registrar una decisión que el autor acaba de tomar | Renderizar, programar, publicar o cancelar |
| Proponer opciones, marcadas como propuesta | Pagar, instalar, usar credenciales o abrir cuentas |
| | Borrar, o reemplazar algo aprobado |

Un «sí» cubre solo lo enumerado y esa versión. Lo que falte aquí y sea difícil de revertir, se pregunta.

## Cómo registrar

Al lograr un avance, tomar el autor una decisión o cerrar la sesión:

1. Actualiza primero la casa del dato.
2. Actualiza en el plan el hito, el siguiente paso y «Actualizado» (fecha y hora).
3. Anota cada decisión con fecha y las palabras del autor. Si reemplaza otra, marca la anterior como «sustituida»; no la borres.
4. Si quedó trabajo abierto, deja una nota de sesión.

- Estados de un hito: `pendiente`, `en curso`, `bloqueado` (con motivo), `hecho` (con evidencia).
- Distingue medido de visto o escuchado.
- Un solo escritor a la vez. Vuelve a leer el plan justo antes de editarlo; los workers reportan y el orquestador designa quién escribe.

## Privacidad

- En archivos versionados, commits y PR: sin marcas, cuentas, credenciales, enlaces o IDs de publicaciones, guiones ni rutas personales. Tampoco en `ORQUESTACION.md`.
- Cita `projects/` y `piezas/<slug>/` como código, no como enlace: no existen en un clon limpio.
- Las credenciales no se guardan ni en el plan.

## Si falta el plan

1. En un worktree secundario, `projects/` no se copia. Localiza el árbol principal con `git worktree list` (primera línea) y lee ahí el plan. Para escribirlo, hazlo solo en el principal y si tu encargo lo permite.
2. En un clon limpio, dilo y sigue con lo pedido usando los módulos. No reconstruyas el plan de memoria ni desde git.
3. Si el autor quiere un plan, créalo desde [plantillas/plan.md](../plantillas/plan.md) con lo que confirme.
