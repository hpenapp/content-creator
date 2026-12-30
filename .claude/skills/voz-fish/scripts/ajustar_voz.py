"""Coloca frases en segundos concretos moviendo solo los silencios de una voz (WAV mono, 16 bits).

Uso: python -I -B ajustar_voz.py <voz.wav> <palabras.json> <plan.json> <salida.wav> <salida.json>
plan.json: [[índice de la palabra que abre la frase, segundo en que debe oírse], ...]; la primera es la 0.
Falla si dos frases se enciman o si no hay silencio donde cortar. No sobrescribe.
"""
import json
import sys
import wave
from array import array
from pathlib import Path

PASO = 0.01                 # ventana de medida, s
ANTES, DESPUES = 0.06, 0.22  # margen que se conserva alrededor de cada frase, s
SILENCIO = 0.01             # -40 dB respecto al pico


def main():
    if len(sys.argv) != 6:
        sys.exit(__doc__)
    ent, pal, plan, sal, sal_pal = map(Path, sys.argv[1:])
    if sal.resolve() == sal_pal.resolve():
        sys.exit("Las dos salidas no pueden ser el mismo archivo")
    for s in (sal, sal_pal):
        if s.exists():
            sys.exit(f"Ya existe {s}: no se sobrescribe")
    with wave.open(str(ent)) as w:
        if (w.getnchannels(), w.getsampwidth()) != (1, 2):
            sys.exit("La voz debe ser WAV mono de 16 bits")
        sr, x = w.getframerate(), array("h", w.readframes(w.getnframes()))
    palabras = json.loads(pal.read_text(encoding="utf-8-sig"))
    plan = json.loads(plan.read_text(encoding="utf-8-sig"))
    es_num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    if not isinstance(plan, list) or not all(
            isinstance(q, list) and len(q) == 2 and type(q[0]) is int and es_num(q[1]) and q[1] >= 0 for q in plan):
        sys.exit("El plan debe ser una lista de [índice, segundo], con segundos de 0 en adelante")
    indices = [i for i, _ in plan]
    if not plan or indices[0] != 0 or indices != sorted(set(indices)) or indices[-1] >= len(palabras):
        sys.exit("El plan debe empezar en la palabra 0, ir en orden y usar índices que existan")

    n = int(PASO * sr)
    nivel = [max(max(x[i:i + n]), -min(x[i:i + n])) for i in range(0, len(x), n)]
    suena = [v > SILENCIO * max(nivel) for v in nivel]

    # Corte entre frases: centro del silencio más largo entre el centro de una palabra y el de la siguiente.
    centro = lambda p: int((p["startMs"] + p["endMs"]) / 2000 / PASO)
    cortes = [0]
    for i in indices[1:]:
        mejor, largo = None, 0
        k, fin = centro(palabras[i - 1]), min(centro(palabras[i]), len(suena))
        while k < fin:
            j = k
            while j < fin and not suena[j]:
                j += 1
            if j - k > largo:
                mejor, largo = (k + j) // 2, j - k
            k = max(j, k + 1)
        if largo < 5:
            sys.exit(f"No hay silencio antes de «{palabras[i]['text']}» (palabra {i})")
        cortes.append(mejor)
    cortes.append(len(suena))

    trozos, previo = [], 0
    for k, (i, meta) in enumerate(plan):
        vivos = [v for v in range(cortes[k], cortes[k + 1]) if suena[v]]
        if not vivos:
            sys.exit(f"La frase de la palabra {i} no tiene sonido")
        ini, fin = vivos[0] * n, min(len(x), (vivos[-1] + 1) * n)
        a = max(cortes[k] * n, ini - int(ANTES * sr))
        b = min(len(x), cortes[k + 1] * n, fin + int(DESPUES * sr))
        if k + 1 < len(plan):  # si la siguiente frase queda cerca, se acorta el silencio final, nunca la voz
            b = max(fin, min(b, ini + round((plan[k + 1][1] - ANTES - meta) * sr)))
        destino = round(meta * sr) - (ini - a)
        if destino < 0:
            a, destino = a - destino, 0
        if destino < previo:
            sys.exit(f"«{palabras[i]['text']}» (palabra {i}) se encima; ponla en {(previo + ini - a) / sr:.2f} s o después")
        y, f1, f2 = x[a:b], int(0.02 * sr), int(0.1 * sr)
        f1, f2 = min(f1, ini - a), min(f2, b - fin)
        for q in range(f1):
            y[q] = int(y[q] * q / f1)
        for q in range(f2):
            y[-1 - q] = int(y[-1 - q] * q / f2)
        trozos.append((destino, y))
        previo = destino + len(y)
        hasta = indices[k + 1] if k + 1 < len(plan) else len(palabras)
        mueve = lambda ms: round((min(max(ms * sr / 1000, ini), fin) - ini) / sr * 1000 + meta * 1000)
        for p in palabras[i:hasta]:
            p["startMs"], p["endMs"] = mueve(p["startMs"]), mueve(p["endMs"])
        print(f"{palabras[i]['text']:>14}  {ini / sr:6.2f} -> {meta:6.2f} s")

    final = array("h", bytes(2 * previo))
    for d, y in trozos:
        final[d:d + len(y)] = y
    with wave.open(str(sal), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(final.tobytes())
    sal_pal.write_text(json.dumps(palabras, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{previo / sr:.2f} s -> {sal}")


if __name__ == "__main__":
    main()
