"""Une los `segments` de Fish Audio con el guion y escribe palabras con puntuación y milisegundos.

Uso: python -I -B fish_palabras.py <guion.txt> <salida.json> <tramo.json:segundo_inicial> [...]
Cada tramo es la lista `segments` (o la respuesta completa) de text_to_speech con timestamps. No sobrescribe.
"""
import json
import re
import sys
from pathlib import Path


def limpia(t):
    return re.sub(r"[\W_]", "", t.lower())


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    guion = [p for p in Path(sys.argv[1]).read_text(encoding="utf-8-sig").split() if limpia(p)]
    salida = Path(sys.argv[2])
    if salida.exists():
        sys.exit(f"Ya existe {salida}: no se sobrescribe")
    voz = []
    for tramo in sys.argv[3:]:
        ruta, _, inicio = tramo.rpartition(":")
        try:
            inicio = float(inicio)
        except ValueError:
            sys.exit(f"Falta el segundo inicial en «{tramo}»: usa archivo.json:0")
        datos = json.loads(Path(ruta).read_text(encoding="utf-8-sig"))
        for s in datos["segments"] if isinstance(datos, dict) else datos:
            if limpia(s["text"]):
                voz.append((s["text"], s["start"] + inicio, s["end"] + inicio))
    for p, q in zip(voz, voz[1:]):
        if q[1] < p[2] - 0.001:
            sys.exit(f"«{q[0]}» ({q[1]:.2f} s) empieza antes de que acabe «{p[0]}» ({p[2]:.2f} s): revisa los segundos iniciales")
    for i, (p, v) in enumerate(zip(guion, voz)):
        if limpia(p) != limpia(v[0]):
            sys.exit(f"Palabra {i}: guion «{p}», voz «{v[0]}»")
    if len(guion) != len(voz):
        sys.exit(f"El guion tiene {len(guion)} palabras y la voz {len(voz)}")
    final = [{"text": p, "startMs": round(a * 1000), "endMs": round(b * 1000)} for p, (_, a, b) in zip(guion, voz)]
    salida.write_text(json.dumps(final, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(final)} palabras -> {salida}")


if __name__ == "__main__":
    main()
