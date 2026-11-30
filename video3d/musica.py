"""Música de fondo y efectos sintetizados (sin derechos de terceros) + mezcla con la voz.
Uso: py musica.py <carpeta_build>   ->  audio.wav  (necesita web/timeline.json y voz/*.mp3)"""
import json
import subprocess
import sys
import wave
from pathlib import Path

import imageio_ffmpeg
import numpy as np

SR = 44100
RNG = np.random.RandomState(2026)
BEAT = 60 / 116


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


def t_(d):
    return np.arange(int(d * SR)) / SR


def poner(mez, t0, s, v=1.0):
    i = int(t0 * SR)
    if i >= len(mez) or i + len(s) <= 0:
        return
    a = max(0, -i)
    n = min(len(s), len(mez) - i)
    mez[i + a:i + n] += s[a:n] * v


def pluck(m, d=0.35):
    t = t_(d)
    f = hz(m)
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) + 0.12 * np.sin(6 * np.pi * f * t)
    return s * np.exp(-t * 13) * np.minimum(1, t * 400)


def bajo(m, d=0.4):
    t = t_(d)
    f = hz(m)
    s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)
    return s * np.exp(-t * 6) * np.minimum(1, t * 300)


def ruido(d, suave=1):
    s = RNG.uniform(-1, 1, int(d * SR))
    if suave > 1:
        s = np.convolve(s, np.ones(suave) / suave, mode="same")
    return s


def bombo():
    t = t_(0.18)
    return np.sin(2 * np.pi * (90 * t - 150 * t * t)) * np.exp(-t * 22)


def chas():
    t = t_(0.09)
    r = ruido(0.09)
    return np.diff(np.append(r, 0)) * np.exp(-t * 55)


def clic():
    t = t_(0.05)
    return (np.sin(2 * np.pi * 1900 * t) + ruido(0.05) * 0.6) * np.exp(-t * 130)


def zumbido(d=0.28):
    t = t_(d)
    env = np.sin(np.pi * t / d) ** 2
    return ruido(d, 14) * env * 2.2


def pop():
    t = t_(0.12)
    return np.sin(2 * np.pi * (380 * t + 2600 * t * t)) * np.exp(-t * 30)


def campana(base=88, d=0.9):
    t = t_(d)
    s = sum(np.sin(2 * np.pi * hz(base + k) * t) for k in (0, 7, 12)) / 3
    return s * np.exp(-t * 5)


def golpe(d=0.8):
    t = t_(d)
    return (np.sin(2 * np.pi * (55 * t - 12 * t * t)) + ruido(d, 40) * 0.8) * np.exp(-t * 5)


def subida(d=1.1):
    t = t_(d)
    return np.sin(2 * np.pi * (180 * t + 260 * t * t)) * (t / d) ** 2 * 0.7 + ruido(d, 6) * (t / d) ** 3 * 0.5


def disco_rayado():
    t = t_(0.5)
    f = 500 + 420 * np.sin(2 * np.pi * 7 * t)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6) * 0.7 + ruido(0.5, 3) * np.exp(-t * 14)


def risa_comica():
    s = np.zeros(int(0.9 * SR))
    for k in range(5):
        poner(s, k * 0.14, pluck(76 - k * 2, 0.12), 0.8)
    return s


def balido(d=0.55, base=330):
    t = t_(d)
    f = base * (1 + 0.05 * np.sin(2 * np.pi * 11 * t))
    fase = 2 * np.pi * np.cumsum(f) / SR
    s = sum(np.sin(fase * k) / k for k in (1, 2, 3, 4, 5, 6))
    return s * (0.6 + 0.4 * np.sin(2 * np.pi * 11 * t)) * np.sin(np.pi * t / d) ** 0.6 * 0.45


def bocina():
    t = t_(0.28)
    return (np.sin(2 * np.pi * 370 * t) + np.sin(2 * np.pi * 466 * t)) * 0.4 * np.minimum(1, t * 90) * np.minimum(1, (0.28 - t) * 40)


def musica(dur, L):
    """Tres estados: pícara (Am), tensa mientras falla el plan de Ramón, triunfal (C) con el protector."""
    m = np.zeros(int(dur * SR))
    corte = L["raro"]["t0"] + 0.35
    triunfo = L["paco"]["t0"]
    picara = [(45, (69, 72, 76)), (41, (65, 69, 72)), (43, (67, 71, 74)), (40, (64, 68, 71))]
    feliz = [(48, (72, 76, 79)), (43, (71, 74, 79)), (45, (72, 76, 81)), (41, (72, 77, 81))]
    t, n = 0.0, 0
    while t < dur:
        if t < corte or t >= triunfo:
            acordes = feliz if t >= triunfo else picara
            raiz, notas = acordes[(n // 4) % 4]
            poner(m, t, bajo(raiz if n % 2 == 0 else raiz + 7), 0.55)
            poner(m, t + BEAT / 2, pluck(notas[(n) % 3]), 0.30)
            poner(m, t + BEAT * 0.75, pluck(notas[(n + 1) % 3]), 0.20)
            if t >= triunfo:
                poner(m, t, bombo(), 0.55)
                poner(m, t + BEAT / 2, chas(), 0.18)
            else:
                poner(m, t + BEAT / 2, chas(), 0.10)
                if n % 4 == 3:
                    poner(m, t + BEAT * 0.5, pluck(notas[2] + 5), 0.22)
        n += 1
        t += BEAT
    # noche: colchón grave y latido
    a, b = corte, triunfo
    td = t_(b - a)
    drone = (np.sin(2 * np.pi * hz(33) * td) + 0.6 * np.sin(2 * np.pi * hz(40) * td) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.35 * td)))
    drone *= np.minimum(1, td * 2) * np.minimum(1, (b - a - td) * 4)
    poner(m, a, drone, 0.22)
    x = a + 0.5
    while x < b - 0.3:
        poner(m, x, bombo(), 0.5)
        poner(m, x + 0.22, bombo(), 0.3)
        x += 1.15
    return m


def efectos(dur, L, datos):
    s = np.zeros(int(dur * SR))

    def w(lin, palabra, extra=0.0):
        for p in L[lin]["palabras"]:
            if palabra.lower() in p["w"].lower():
                return p["t"] + extra
        return L[lin]["t0"] + extra

    for l in datos["lineas"][1:]:
        if l["id"] not in ("mapa", "linea", "grita"):
            poner(s, l["t0"] - 0.16, zumbido(), 0.22)
    poner(s, 0.0, zumbido(0.6), 0.45)
    poner(s, 1.25, clic(), 0.8)
    poner(s, 1.27, campana(96, 0.6), 0.28)
    poner(s, L["risa"]["t0"] + 0.9, risa_comica(), 0.28)
    poner(s, w("viaje", "salen"), bocina(), 0.30)
    poner(s, w("viaje", "salen", 0.34), bocina(), 0.30)
    poner(s, w("viaje", "sol", -0.4), subida(0.8), 0.22)
    poner(s, w("viaje", "espejo"), campana(100, 0.8), 0.30)
    for k in range(8):
        poner(s, w("huellas", "huellas", -0.05) + k * 0.1, pop(), 0.28)
    poner(s, w("huellas", "desaparecido"), disco_rayado(), 0.25)
    poner(s, w("plan", "plan", -0.1), golpe(0.5), 0.35)
    poner(s, w("plan", "caja", 0.4), golpe(0.7), 0.60)
    poner(s, w("apuesta", "comida"), pop(), 0.45)
    poner(s, w("apuesta", "gana"), zumbido(0.9), 0.40)
    poner(s, w("apuesta", "pueblo"), bocina(), 0.28)
    poner(s, L["raro"]["t0"] + 0.35, disco_rayado(), 0.30)
    poner(s, w("falla", "sombra"), campana(86, 0.7), 0.25)
    poner(s, w("falla", "que", -0.05), golpe(0.9), 0.55)
    poner(s, L["grita"]["t0"] - 0.1, golpe(0.5), 0.35)
    poner(s, w("ovejas", "salta"), zumbido(0.7), 0.50)
    poner(s, w("ovejas", "desvío"), bocina(), 0.30)
    for k, (d, base, v) in enumerate([(0.0, 330, 0.45), (0.45, 420, 0.32), (0.95, 280, 0.34), (1.3, 370, 0.22)]):
        poner(s, w("ovejas", "aparece", d), balido(0.5, base), v)
    poner(s, L["paco"]["t0"] + 0.7, clic(), 0.8)
    poner(s, w("paco", "mate"), subida(0.9), 0.28)
    poner(s, w("paco", "apaga", 0.2), campana(84, 1.4), 0.40)
    poner(s, w("mapa", "desvío"), campana(91, 1.0), 0.40)
    poner(s, w("truco", "devuelve"), subida(0.7), 0.22)
    poner(s, w("truco", "espejo"), golpe(0.5), 0.30)
    for k in range(10):
        poner(s, w("linea", "reparte") + k * 0.09, pop(), 0.18)
    poner(s, w("linea", "casi"), campana(88, 1.0), 0.30)
    poner(s, w("comida", "pag"), clic(), 0.5)
    poner(s, w("comida", "pag", 0.07), campana(79, 0.5), 0.3)
    poner(s, L["enlace"]["t1"] + 0.15, pop(), 0.5)
    poner(s, datos["final"], golpe(0.7), 0.45)
    poner(s, datos["final"] + 0.25, campana(84, 1.6), 0.35)
    return s


def leer_voz(ruta, a, b):
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    crudo = subprocess.run([ff, "-v", "error", "-i", str(ruta), "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                           stdout=subprocess.PIPE, check=True).stdout
    x = np.frombuffer(crudo, np.int16).astype(np.float64) / 32768
    x = x[int(a * SR):int(b * SR)]
    n = int(0.008 * SR)
    x[:n] *= np.linspace(0, 1, n)
    x[-n:] *= np.linspace(1, 0, n)
    return x


def main(build):
    datos = json.loads((build / "web" / "timeline.json").read_text(encoding="utf-8"))
    dur = datos["dur"]
    L = {l["id"]: l for l in datos["lineas"]}
    voz = np.zeros(int(dur * SR))
    for l in datos["lineas"]:
        x = leer_voz(build / "voz" / l["mp3"], l["corte_a"], l["corte_b"])
        rms = np.sqrt(np.mean(x[np.abs(x) > 0.02] ** 2))
        poner(voz, l["t0"], x * (0.16 / rms))
    # la música baja cuando hay voz
    activa = np.zeros(len(voz))
    for l in datos["lineas"]:
        activa[int(l["t0"] * SR):int(l["t1"] * SR)] = 1
    n = int(0.12 * SR)
    c = np.cumsum(np.insert(activa, 0, 0))
    suave = (c[n:] - c[:-n]) / n
    suave = np.pad(suave, (n // 2, len(voz) - len(suave) - n // 2), mode="edge")
    mus = musica(dur, L) * (0.30 - 0.17 * suave)
    mez = voz + mus + efectos(dur, L, datos) * 0.55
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
