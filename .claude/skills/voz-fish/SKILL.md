---
name: voz-fish
description: "Genera locuciones con Fish Audio (servicio externo, por créditos) con etiquetas de emoción y tiempos por palabra. Úsala solo cuando el autor pida Fish Audio; la voz habitual de la serie es local, con voz-clon."
---

# Voz con Fish Audio (opcional)

La voz por defecto sigue siendo la local, con [voz-clon](../voz-clon/SKILL.md). Fish se usa en una pieza solo si el autor lo pide para esa pieza.

## Antes de publicar: permisos

Revisado el 2026-12-28 en [planes](https://fish.audio/plan/) y [términos](https://fish.audio/terms/) (los términos, leídos en parte). Vuelve a comprobarlo antes de publicar.

- **Plan gratuito:** la ayuda dice que su audio es solo para proyectos personales no comerciales, aunque la tabla de esa misma página menciona «Commercial use». Úsalo en un video final solo si el autor lo aprueba y el canal no está monetizado ni tiene patrocinios. Anota en `piezas/<slug>/guion.md` la voz, su id y «plan gratuito», para saber qué videos cambiar si después se monetiza.
- **Plan de pago:** cubre el audio generado durante la suscripción. No des por cubierto lo que se generó antes gratis: regenéralo.
- **Voces de otros usuarios:** ningún plan da derechos sobre ellas. Usa voces propias, marcadas «Safe to use» o con permiso de su dueño, y anota cuál es el caso. Esa marca significa, según Fish, voz diseñada con IA y no clonada de una persona real.
- Descarta voces de personajes, actores o personas reconocibles.
- Fish recomienda avisar que la voz es de IA; decláralo en `publicacion.md`.

## Reglas

- **Gasto:** cada generación necesita el «sí» del autor con los créditos exactos a la vista. Buscar voces y cotizar (`dry_run: true`) es gratis.
- **Privacidad:** el texto sale del equipo y el audio queda en un enlace permanente, abierto a quien lo tenga. Nada de datos personales ni de clientes.
- No subas ni clones la voz del autor sin que lo pida.
- No repitas una llamada que falló o tardó: puede haberse cobrado. Búscala con `list_speech_history` o `get_speech`.
- Nadie más que el autor juzga cómo suena. Reporta solo lo medido.

## Flujo

1. **Texto:** guion aprobado y pasado por `humanizer`. No cambies palabras; solo agrega etiquetas.
2. **Voz:** `search_voices` con `language: es` y `source: voice_design` (voces diseñadas con IA), de preferencia del autor «Fish Official», y `get_voice`. La herramienta no muestra la marca «Safe to use»: confírmala en la ficha web de la voz. Propón 2 o 3 con su enlace de muestra.
3. **Prueba corta:** una o dos frases, para que el autor elija.
4. **Cotización:** `text_to_speech` con `dry_run: true`. Cuesta 1 crédito por byte UTF-8, etiquetas incluidas (los acentos valen 2). El plan gratuito admite 500 bytes por llamada: parte el texto en una pausa natural.
5. **Generación,** tras el «sí»: los mismos parámetros sin `dry_run`, con `timestamps: true`.
6. **Descarga** a `projects/<slug>/public/` con nombre nuevo (`voz-<nombre>-v<N>-a.mp3`). No sobrescribas tomas.
7. **Tiempos:** guarda la lista `segments` de cada tramo en un `.json` y únelos:

   ```bash
   python -I -B .claude/skills/voz-fish/scripts/fish_palabras.py guion.txt palabras.json a.json:0 b.json:24.5
   ```

   `guion.txt` lleva el texto sin etiquetas; el número es el segundo en que empieza cada tramo en el audio unido. Sale el formato de `06-palabras.json`. Se detiene si una palabra no coincide.
8. **Ajuste, si hace falta:** [ajustar_voz.py](scripts/ajustar_voz.py) mueve solo los silencios para que las frases caigan en su escena. Pide WAV mono de 16 bits; las voces finales de `voz-whisper` salen en 24, así que conviértelas antes.

   ```bash
   ffmpeg -n -i voz-final.wav -ac 1 -c:a pcm_s16le voz.wav
   python -I -B .claude/skills/voz-fish/scripts/ajustar_voz.py voz.wav palabras.json plan.json salida.wav salida.json
   ```

   `plan.json` es una lista `[[0, 0.16], [3, 1.93]]`: índice de la palabra que abre la frase y segundo en que debe oírse. Sirve también con voces de `voz-clon`.
9. **Comprobación:** transcribe con `voz-whisper` y compara con el guion, mide sonoridad con `ebur128` y pide al autor que escuche.

## Etiquetas de emoción

Entre corchetes, antes de la frase: `[excited]`, `[soft]`, `[sad]`, `[whispering]`, `[laughing]`, `[chuckling]`, `[sighing]`, `[emphasis]`, `[pause]`, `[long pause]`. Una por cambio real de intención. `s3-pro` funcionó bien en español con ellas; otras etiquetas podrían leerse en voz alta. Una pausa al inicio de un tramo no deja silencio: agrégala al unir.
