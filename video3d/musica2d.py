"""Música y efectos de los episodios 2D (reutiliza los sintetizadores de musica.py).
Uso: py musica2d.py <build>/epN   ->  audio.wav  (necesita web/timeline.json y voz/*.wav de voz2d.py)"""
import json
import sys
import wave
from pathlib import Path

import numpy as np

from musica import (BEAT, SR, bajo, bombo, campana, chas, disco_rayado, golpe, leer_voz, pluck, poner, pop,
                    risa_comica, subida, zumbido)


def musica(dur, L):
    """Pícara hasta que Paco enseña el producto; alegre después."""
    m = np.zeros(int(dur * SR))
    cambio = L["producto"]["t0"] - 0.1
    picara = [(45, (69, 72, 76)), (41, (65, 69, 72)), (43, (67, 71, 74)), (40, (64, 68, 71))]
    feliz = [(48, (72, 76, 79)), (43, (71, 74, 79)), (45, (72, 76, 81)), (41, (72, 77, 81))]
    t, n = 0.0, 0
    while t < dur:
        alegre = t >= cambio
        raiz, notas = (feliz if alegre else picara)[(n // 4) % 4]
        poner(m, t, bajo(raiz if n % 2 == 0 else raiz + 7), 0.55)
        poner(m, t + BEAT / 2, pluck(notas[n % 3]), 0.30)
        poner(m, t + BEAT * 0.75, pluck(notas[(n + 1) % 3]), 0.20)
        poner(m, t, bombo(), 0.50 if alegre else 0.30)
        poner(m, t + BEAT / 2, chas(), 0.18 if alegre else 0.10)
        n += 1
        t += BEAT
    return m


def efectos(dur, L, datos):
    s = np.zeros(int(dur * SR))
    poner(s, 0.0, golpe(0.6), 0.55)
    for l in datos["lineas"][1:]:
        if l["id"] != "enlace":
            poner(s, l["t0"] - 0.16, zumbido(), 0.22)
    poner(s, L["grito"]["t0"], golpe(0.5), 0.40)
    poner(s, L["plan"]["t0"] + 0.2, pop(), 0.40)
    poner(s, L["fallo"]["t0"] - 0.1, disco_rayado(), 0.30)
    poner(s, L["fallo"]["t0"] + 0.5, golpe(0.7), 0.60)
    poner(s, L["producto"]["t0"] - 0.45, subida(0.4), 0.25)
    poner(s, L["producto"]["t0"] + 0.15, campana(88, 1.0), 0.32)
    poner(s, L["producto"]["t0"] + 1.3, pop(), 0.35)
    if "modelo" in L: poner(s, L["modelo"]["t0"] + 0.2, campana(91, 0.8), 0.25)
    poner(s, L["remate"]["t0"] + 0.1, pop(), 0.40)
    poner(s, L["remate"]["t1"] - 0.5, risa_comica(), 0.20)
    poner(s, L["enlace"]["t1"] + 0.15, pop(), 0.5)
    poner(s, datos["final"], golpe(0.7), 0.45)
    poner(s, datos["final"] + 0.25, campana(84, 1.6), 0.35)
    return s


def main(build):
    datos = json.loads((build / "web" / "timeline.json").read_text(encoding="utf-8"))
    dur = datos["dur"]
    L = {l["id"]: l for l in datos["lineas"]}
    voz = np.zeros(int(dur * SR))
    activa = np.zeros(len(voz))
    for l in datos["lineas"]:
        x = leer_voz(build / "voz" / l["mp3"], 0, l["t1"] - l["t0"] + 0.02)
        rms = np.sqrt(np.mean(x[np.abs(x) > 0.02] ** 2))
        poner(voz, l["t0"], x * (0.16 / rms))
        activa[int(l["t0"] * SR):int(l["t1"] * SR)] = 1
    n = int(0.12 * SR)
    c = np.cumsum(np.insert(activa, 0, 0))
    suave = (c[n:] - c[:-n]) / n
    suave = np.pad(suave, (n // 2, len(voz) - len(suave) - n // 2), mode="edge")
    mez = voz + musica(dur, L) * (0.30 - 0.17 * suave) + efectos(dur, L, datos) * 0.55
    fin = int(0.6 * SR)
    mez[-fin:] *= np.linspace(1, 0, fin)
    mez = np.tanh(mez * 1.15) * 0.93
    with wave.open(str(build / "audio.wav"), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((mez * 32767).astype(np.int16).tobytes())
    print("audio.wav", round(dur, 2), "s · pico", round(float(np.abs(mez).max()), 3))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
