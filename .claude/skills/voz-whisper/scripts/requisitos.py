#!/usr/bin/env python3
"""Revisa lo que necesita voz.py. Solo lee: no instala ni descarga nada."""
import argparse, os, shutil, sys

MODELO = '~/.cache/whisper/ggml-small.bin'


def hay_numpy():
    try:
        import numpy  # noqa: F401
    except ImportError:
        return False
    return True


def main():
    sys.dont_write_bytecode = True
    for salida in (sys.stdout, sys.stderr):
        if hasattr(salida, 'reconfigure'):  # consola de Windows
            salida.reconfigure(encoding='utf-8', errors='replace')
    ap = argparse.ArgumentParser(prog='requisitos.py', description=__doc__)
    ap.add_argument('ruta_modelo', nargs='?', help='ruta del modelo GGML (forma anterior de --modelo)')
    ap.add_argument('--modelo', help='ruta del modelo GGML (por defecto %s)' % MODELO)
    ap.add_argument('--solo-mezcla', action='store_true',
                    help='solo Python, ffmpeg y ffprobe: sin NumPy, whisper-cli ni modelo')
    a = ap.parse_args()
    if a.ruta_modelo and a.modelo:
        ap.error('indica el modelo una sola vez: posicional o --modelo')

    checks = [('Python 3.7 o superior', sys.version_info >= (3, 7))]
    programas = ['ffmpeg', 'ffprobe']
    if not a.solo_mezcla:
        checks.append(('NumPy', hay_numpy()))
        programas.append('whisper-cli')
    checks += [(c, shutil.which(c) is not None) for c in programas]
    if not a.solo_mezcla:
        modelo = os.path.expanduser(a.modelo or a.ruta_modelo or MODELO)
        checks.append(('modelo ' + modelo, os.path.isfile(modelo)))
    for nombre, ok in checks:
        print('OK   ' if ok else 'FALTA', nombre)
    return 0 if all(ok for _, ok in checks) else 1


if __name__ == '__main__':
    sys.exit(main())
