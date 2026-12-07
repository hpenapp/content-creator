#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Clonación de voz local con Qwen3-TTS (Python 3.7+ para --help y --verificar).

Uso: projects/.venv-tts/Scripts/python.exe -I .claude/skills/voz-clon/scripts/clonar.py [opciones]
Detalle en el SKILL.md de voz-clon.
"""

import argparse
import importlib
import inspect
import os
import sys

sys.dont_write_bytecode = True

MODELO = "Qwen/Qwen3-TTS-12Hz-1.7B-Base"
USA_VENV = ("Usa el intérprete del entorno aislado: projects/.venv-tts/Scripts/python.exe "
            "(instalación en el SKILL.md de voz-clon; pide «sí» antes de instalar).")


def die(mensaje):
    sys.exit("clonar.py: " + mensaje)


def importar(nombre):
    """Devuelve (módulo, None) o (None, motivo), sin traceback."""
    try:
        return importlib.import_module(nombre), None
    except Exception as error:  # un DLL roto no siempre lanza ImportError
        return None, "%s: %s" % (type(error).__name__, error)


class AyudaEnEspanol(argparse.HelpFormatter):
    def add_usage(self, usage, actions, groups, prefix=None):
        super().add_usage(usage, actions, groups, "uso: " if prefix is None else prefix)


def argumentos():
    parser = argparse.ArgumentParser(
        description="Genera una toma con la voz clonada del autor usando Qwen3-TTS en local.",
        epilog=USA_VENV,
        formatter_class=AyudaEnEspanol,
        add_help=False,
    )
    opciones = parser.add_argument_group("opciones")
    opciones.add_argument("-h", "--help", action="help", help="muestra esta ayuda y termina")
    opciones.add_argument("--verificar", action="store_true",
                          help="comprueba torch, CUDA, GPU, qwen_tts y soundfile; no genera audio")
    opciones.add_argument("--ref-audio", help="muestra limpia de 10–20 s de la voz del autor (WAV)")
    referencia = opciones.add_mutually_exclusive_group()
    referencia.add_argument("--ref-text", help="transcripción literal de la muestra")
    referencia.add_argument("--ref-text-file", help="archivo UTF-8 con la transcripción de la muestra")
    texto = opciones.add_mutually_exclusive_group()
    texto.add_argument("--texto", help="texto que se va a decir")
    texto.add_argument("--texto-file", help="archivo UTF-8 con el texto que se va a decir")
    opciones.add_argument("--idioma", default="Spanish", help="idioma del texto (por defecto: %(default)s)")
    opciones.add_argument("--salida", help="WAV de salida; crea las carpetas que falten")
    opciones.add_argument("--modelo", default=MODELO,
                          help="id de Hugging Face o carpeta local (por defecto: %(default)s); "
                               "un id sin caché se descarga al usarlo")
    opciones.add_argument("--dispositivo",
                          help="cuda, cuda:0 o cpu (por defecto: cuda si está disponible; si no, cpu)")
    opciones.add_argument("--attn", default="sdpa",
                          help="implementación de atención (por defecto: %(default)s)")
    opciones.add_argument("--reemplazar", action="store_true",
                          help="permite sobrescribir --salida si ya existe")
    prosodia = parser.add_argument_group("prosodia y expresividad (sin indicarlas, valen las del modelo)")
    prosodia.add_argument("--streaming", action="store_true",
                          help="usa non_streaming_mode=False (por defecto es True: lee la oración "
                               "completa antes de entonar)")
    prosodia.add_argument("--temperatura", type=float,
                          help="temperatura de muestreo; más alta, más variación (activa do_sample)")
    prosodia.add_argument("--top-p", type=float, help="muestreo top-p (activa do_sample)")
    prosodia.add_argument("--subtalker-temperatura", type=float,
                          help="temperatura del sub-talker (activa subtalker_dosample)")
    prosodia.add_argument("--repetition-penalty", type=float, help="penalización de repeticiones")
    prosodia.add_argument("--semilla", type=int, help="semilla de torch para repetir una variante")
    prosodia.add_argument("--por-bloques", action="store_true",
                          help="genera cada línea no vacía del texto por separado y las une")
    prosodia.add_argument("--pausa-ms", type=int, default=220,
                          help="silencio entre bloques con --por-bloques (por defecto: %(default)s)")
    return parser.parse_args()


def verificar():
    listo = True

    def estado(ok, nombre, detalle):
        print("%-5s %s: %s" % ("OK" if ok else "FALTA", nombre, detalle))
        return ok

    torch, motivo = importar("torch")
    listo &= estado(torch is not None, "torch", torch.__version__ if torch else motivo)
    cuda, gpu, detalle = False, None, "requiere torch"
    if torch:
        try:
            cuda = torch.cuda.is_available()
            detalle = "disponible" if cuda else "torch.cuda.is_available() es False"
            if cuda:
                gpu = torch.cuda.get_device_name(0)
        except Exception as error:
            detalle = "%s: %s" % (type(error).__name__, error)
    listo &= estado(cuda, "CUDA", detalle)
    listo &= estado(gpu is not None, "GPU", gpu or "no detectada")
    for nombre in ("qwen_tts", "soundfile"):
        modulo, motivo = importar(nombre)
        listo &= estado(modulo is not None, nombre, "importado" if modulo else motivo)

    if not listo:
        print("\nIntérprete actual: %s\n%s" % (sys.executable, USA_VENV))
        return 1
    print("\nEntorno listo. No se comprobó si los pesos del modelo están descargados.")
    return 0


def leer_texto(directo, archivo, bandera):
    if archivo:
        if not os.path.isfile(archivo):
            die("no existe el archivo de %s-file: %s" % (bandera, archivo))
        try:
            with open(archivo, encoding="utf-8-sig") as entrada:
                directo = entrada.read()
        except (OSError, UnicodeError) as error:
            die("no se pudo leer %s como UTF-8: %s" % (archivo, error))
    if not (directo or "").strip():
        die("falta %s o %s-file (con texto no vacío)" % (bandera, bandera))
    return directo.strip()


def opciones_generacion(args):
    """Solo lo que se pidió; el resto queda con los valores por defecto del modelo."""
    kwargs = {"non_streaming_mode": not args.streaming}
    for destino, valor in (("temperature", args.temperatura), ("top_p", args.top_p),
                           ("subtalker_temperature", args.subtalker_temperatura),
                           ("repetition_penalty", args.repetition_penalty)):
        if valor is not None:
            kwargs[destino] = valor
    if args.temperatura is not None or args.top_p is not None:
        kwargs["do_sample"] = True
    if args.subtalker_temperatura is not None:
        kwargs["subtalker_dosample"] = True
    return kwargs


def argumentos_prompt(modelo, ref_audio, ref_text):
    """Calcula la referencia una sola vez si la versión de qwen_tts lo permite."""
    referencia = {"ref_audio": ref_audio, "ref_text": ref_text}
    crear = getattr(modelo, "create_voice_clone_prompt", None)
    if crear is None:
        return referencia
    try:
        parametros = inspect.signature(crear).parameters
    except (TypeError, ValueError):
        return referencia
    if "ref_audio" not in parametros or "ref_text" not in parametros:
        return referencia
    return {"voice_clone_prompt": crear(**referencia)}


def generar_por_bloques(modelo, numpy, texto, ref_text, args, kwargs):
    bloques = [linea.strip() for linea in texto.splitlines() if linea.strip()]
    referencia = argumentos_prompt(modelo, args.ref_audio, ref_text)
    ondas, sr = [], None
    for numero, bloque in enumerate(bloques, 1):
        print("Bloque %d/%d: %s" % (numero, len(bloques), bloque), flush=True)
        opciones = dict(kwargs)
        opciones.update(referencia)
        wavs, sr_bloque = modelo.generate_voice_clone(text=bloque, language=args.idioma, **opciones)
        onda = numpy.asarray(wavs[0] if isinstance(wavs, list) else wavs)
        if sr is None:
            sr = sr_bloque
        elif sr_bloque != sr:
            raise ValueError("los bloques salieron con distinta frecuencia: %s y %s" % (sr, sr_bloque))
        else:
            ondas.append(numpy.zeros(int(round(sr * args.pausa_ms / 1000.0)), dtype=onda.dtype))
        ondas.append(onda)
    return numpy.concatenate(ondas), sr


def generar(args):
    # Todo lo que se puede validar sin cargar el modelo va primero.
    if not args.ref_audio:
        die("falta --ref-audio")
    if not os.path.isfile(args.ref_audio):
        die("no existe la muestra: %s" % args.ref_audio)
    ref_text = leer_texto(args.ref_text, args.ref_text_file, "--ref-text")
    texto = leer_texto(args.texto, args.texto_file, "--texto")
    if args.pausa_ms < 0:
        die("--pausa-ms no puede ser negativa")
    if not args.salida:
        die("falta --salida")
    salida = os.path.abspath(args.salida)
    if os.path.isdir(salida):
        die("--salida es una carpeta: %s" % salida)
    if os.path.exists(salida):
        if os.path.samefile(salida, args.ref_audio):
            die("--salida no puede ser la propia muestra de referencia")
        if not args.reemplazar:
            die("ya existe %s; elige otro nombre o usa --reemplazar" % salida)

    modulos = {}
    necesarios = ("torch", "soundfile", "qwen_tts") + (("numpy",) if args.por_bloques else ())
    for nombre in necesarios:
        modulos[nombre], motivo = importar(nombre)
        if modulos[nombre] is None:
            die("no se pudo importar %s (%s). %s" % (nombre, motivo, USA_VENV))
    torch = modulos["torch"]

    dispositivo = args.dispositivo or ("cuda" if torch.cuda.is_available() else "cpu")
    if dispositivo.startswith("cuda") and not torch.cuda.is_available():
        die("se pidió %s pero CUDA no está disponible; revisa con --verificar" % dispositivo)
    if dispositivo == "cpu":
        print("Aviso: generando en CPU; será mucho más lento.", file=sys.stderr)

    try:
        modelo = modulos["qwen_tts"].Qwen3TTSModel.from_pretrained(
            args.modelo,
            device_map=dispositivo,
            dtype=torch.float32 if dispositivo == "cpu" else torch.bfloat16,
            attn_implementation=args.attn,
        )
        if args.semilla is not None:
            torch.manual_seed(args.semilla)
            if torch.cuda.is_available():
                torch.cuda.manual_seed_all(args.semilla)
        kwargs = opciones_generacion(args)
        if args.por_bloques:
            resultado = generar_por_bloques(
                modelo, modulos["numpy"], texto, ref_text, args, kwargs)
        else:
            resultado = modelo.generate_voice_clone(
                text=texto, language=args.idioma, ref_audio=args.ref_audio, ref_text=ref_text,
                **kwargs)
        os.makedirs(os.path.dirname(salida), exist_ok=True)
        if isinstance(resultado, tuple):
            wavs, sr = resultado
            # Qwen3-TTS devuelve una lista con una onda por texto.
            onda = wavs[0] if isinstance(wavs, list) else wavs
            modulos["soundfile"].write(salida, onda, sr)
        elif hasattr(resultado, "save"):
            resultado.save(salida)
        else:
            die("salida no reconocida de generate_voice_clone: %s" % type(resultado).__name__)
    except Exception as error:
        die("falló la generación: %s: %s" % (type(error).__name__, error))

    print("Toma generada: %s" % salida)
    print("Sin escuchar: el autor debe validar cómo suena antes de usarla.")
    return 0


def main():
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8", errors="replace")
    args = argumentos()
    return verificar() if args.verificar else generar(args)


if __name__ == "__main__":
    sys.exit(main())
