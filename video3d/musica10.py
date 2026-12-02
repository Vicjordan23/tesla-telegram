"""Música y efectos de los episodios 3D 10-13 (reutiliza los sintetizadores de musica.py; no toca musica2d.py).
Uso: py musica10.py <build>/epN   ->  audio.wav  (necesita web/timeline.json y voz/*.wav de voz10.py)"""
import json
import sys
import wave
from pathlib import Path

import numpy as np

from musica import (BEAT, SR, bajo, bombo, campana, chas, clic, disco_rayado, golpe, leer_voz, momento, pluck, poner,
                    pop, risa_comica, ruido, subida, zumbido)


def silbido(d=0.9):
    t = np.arange(int(d * SR)) / SR
    return ruido(d, 2) * np.minimum(1, t * 30) * np.exp(-t * 2.2) * 0.6


def rascazo(d=0.7):
    t = np.arange(int(d * SR)) / SR
    r = ruido(d)
    r = np.diff(np.append(r, 0))
    return r * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t)) * np.exp(-t * 2.5) * 0.9


def tintineo():
    s = np.zeros(int(0.5 * SR))
    for k, n in enumerate((96, 101, 99)):
        poner(s, k * 0.07, campana(n, 0.35), 0.6)
    return s


# efectos propios de cada episodio: (línea, palabra, desfase, sonido, volumen)
PROPIOS = {
    "ep10": [("gancho", "rueda", 0.35, silbido, 0.6), ("raro", "", 0.7, lambda: golpe(0.3), 0.5), ("raro", "", 1.5, lambda: golpe(0.3), 0.5),
             ("demo", "solo", 0.0, clic, 0.9), ("demo", "solo", 0.05, lambda: campana(91, 0.6), 0.3)],
    "ep11": [("gancho", "zancadilla", 0.0, lambda: golpe(0.7), 0.7), ("fallo", "", 0.3, rascazo, 0.45),
             ("producto", "encajado", 0.0, clic, 0.9), ("demo", "", 0.1, lambda: campana(91, 0.6), 0.3)],
    "ep12": [("gancho", "concierto", 0.0, tintineo, 0.6), ("gancho", "botellas", 0.0, tintineo, 0.6), ("grito", "", 0.2, tintineo, 0.5),
             ("fallo", "", 0.15, pop, 1.0), ("fallo", "", 0.2, silbido, 0.6), ("demo", "aquí", 0.0, clic, 0.9), ("demo", "allí", 0.0, clic, 0.9)],
    "ep13": [("gancho", "esto", 0.25, rascazo, 0.8), ("fallo", "", 0.1, lambda: golpe(0.5), 0.4),
             ("demo", "deslizo", 0.0, lambda: subida(0.4), 0.3), ("demo", "cierro", 0.0, lambda: golpe(0.3), 0.4)],
}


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
        if alegre and n % 8 == 0:
            poner(m, t, campana(84 + (n // 8) % 2 * 5, 0.8), 0.07)  # cascabel navideño
        n += 1
        t += BEAT
    return m


def efectos(dur, L, datos, ep):
    s = np.zeros(int(dur * SR))
    poner(s, 0.0, golpe(0.6), 0.45)
    for l in datos["lineas"][1:]:
        if l["id"] != "enlace":
            poner(s, l["t0"] - 0.16, zumbido(), 0.2)
    poner(s, L["grito"]["t0"], golpe(0.5), 0.40)
    poner(s, L["plan"]["t0"] + 0.2, pop(), 0.35)
    poner(s, L["raro"]["t0"] - 0.1, disco_rayado(), 0.30)
    poner(s, L["fallo"]["t0"] + 0.1, golpe(0.7), 0.55)
    poner(s, L["producto"]["t0"] - 0.45, subida(0.4), 0.25)
    poner(s, L["producto"]["t0"] + 0.15, campana(88, 1.0), 0.32)
    poner(s, L["truco"]["t0"] + 0.1, campana(91, 0.8), 0.22)
    poner(s, L["remate"]["t0"] + 0.1, pop(), 0.40)
    poner(s, L["remate"]["t1"] - 0.4, risa_comica(), 0.20)
    poner(s, L["enlace"]["t1"] + 0.15, pop(), 0.5)
    poner(s, datos["final"], golpe(0.7), 0.45)
    poner(s, datos["final"] + 0.25, campana(84, 1.6), 0.35)
    for lin, pal, extra, son, vol in PROPIOS.get(ep, []):
        poner(s, momento(L, lin, pal, extra) if pal else L[lin]["t0"] + extra, son(), vol)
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
    mez = voz + musica(dur, L) * (0.30 - 0.17 * suave) + efectos(dur, L, datos, build.name) * 0.55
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
