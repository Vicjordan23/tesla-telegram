"""Guion y voces del episodio 5 (Gemini TTS, voces fijas de SERIE.md). Uso: py voz.py <carpeta_build>
Entrada: <build>/gemini/{narra,ramon,paco}.wav, descargados de AI Studio con las frases separadas por <long pause>.
Salida: voz/NN.wav y web/timeline.json con el tiempo de cada frase y (estimado) de cada palabra."""
import array
import json
import subprocess
import sys
import wave
from pathlib import Path

import imageio_ffmpeg

SR = 24000
RITMO = 1.12  # leve aceleración sin cambiar el tono
CALMA = {}  # frases que salieron atropelladas: se frenan

# (escena, voz, texto dicho, pausa posterior en s)
GUION = [
    ("gancho", "narra", "Tu Tesla se queda sin batería contigo dentro. ¿Sabes salir?", 0.15),
    ("boton", "ramon", "¡El botón no hace nada! ¡Voy a romper el cristal!", 0.20),
    ("palanca", "paco", "Quieto. Delante de los botones de las ventanillas hay una palanca. Tira de ella hacia arriba.", 0.35),
    ("heroe", "narra", "Ramón sale como un héroe. Pero se ha dejado detrás a su suegra.", 0.25),
    ("cable", "paco", "Atrás, muchos modelos tienen un cable bajo una tapa, en el fondo del hueco de la puerta. Quita la tapa y tira hacia delante.", 0.35),
    ("ojo", "narra", "Ojo: no todos lo tienen, y es solo para emergencias, porque puede dañar la ventanilla.", 0.30),
    ("manual", "paco", "Búscalo hoy en el manual de tu coche, antes de necesitarlo.", 0.30),
    ("suegra", "narra", "La suegra salió. Y Ramón preguntó, bajito:", 0.25),
    ("enlace", "ramon", "Oye... ¿me pasas el enlace?", 0.45),
]
FINAL = 4.2  # tarjeta de cierre


def leer(ff, ruta):
    crudo = subprocess.run([ff, "-v", "error", "-i", str(ruta), "-af", "atempo=%.3f" % RITMO,
                            "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                           stdout=subprocess.PIPE, check=True).stdout
    return array.array("h", crudo)


def silencios(m, minimo):
    """Lista de (ini, fin) en segundos de los silencios internos de más de `minimo` s."""
    paso = SR // 100
    voz = [i for i in range(len(m) // paso) if max(abs(v) for v in m[i * paso:(i + 1) * paso]) > 500]
    rachas = []
    for i in voz:
        if rachas and i - rachas[-1][-1] <= 3:
            rachas[-1].append(i)
        else:
            rachas.append([i])
    voz = [i for r in rachas if len(r) > 4 for i in r]  # sin chasquidos sueltos
    sil = [(a / 100 + 0.01, b / 100) for a, b in zip(voz, voz[1:]) if (b - a) / 100 > minimo]
    return sil, voz[0] / 100, voz[-1] / 100 + 0.01


def trocear(m, textos):
    """Corta el audio en len(textos) frases eligiendo los silencios que mejor cuadran con la longitud."""
    sil, ini, fin = silencios(m, 0.15)
    n = len(textos)
    if n == 1:
        return [(ini, fin)]
    total_sil = sum(b - a for a, b in sil)
    por_letra = (fin - ini - total_sil) / sum(len(t) for t in textos)
    cortes = [(ini, ini)] + sil + [(fin, fin)]
    acum = [0.0]
    for a, b in cortes[1:]:
        acum.append(acum[-1] + b - a)

    def coste(i, j, k):  # frase k entre el corte i y el corte j
        voz = cortes[j][0] - cortes[i][1] - (acum[j - 1] - acum[i])
        d = (voz - por_letra * len(textos[k])) / 0.4
        premio = 0 if j == len(cortes) - 1 else 6 * (cortes[j][1] - cortes[j][0])
        return d * d - premio

    mejor = {(0, 0): (0.0, [0])}
    for k in range(n):
        for j in range(1, len(cortes)):
            if (k == n - 1) != (j == len(cortes) - 1):
                continue
            op = [(mejor[(k, i)][0] + coste(i, j, k), mejor[(k, i)][1] + [j])
                  for i in range(j) if (k, i) in mejor]
            if op:
                mejor[(k + 1, j)] = min(op)
    camino = mejor[(n, len(cortes) - 1)][1]
    return [(cortes[i][1], cortes[j][0]) for i, j in zip(camino, camino[1:])]


def palabras(m, texto):
    """Tiempos estimados: reparte la voz según las letras y ancla la puntuación a las pausas reales."""
    sil, ini, fin = silencios(m, 0.12)
    trozos = texto.split()
    peso = [len(w.strip("¿¡.,:;?!…")) + 1.5 for w in trozos]

    def repartir(p0, p1, a, b):
        huecos = [(x, y) for x, y in sil if x >= a - 0.01 and y <= b + 0.01]
        tramos, x = [], a
        for s0, s1 in huecos:
            tramos.append((x, s0))
            x = s1
        tramos.append((x, b))
        voz = sum(y - x for x, y in tramos)

        def real(v, abre):
            for x, y in tramos:
                if v < y - x - 1e-6 or (not abre and v <= y - x + 1e-6):
                    return x + v
                v -= y - x
            return b

        total, v, sale = sum(peso[p0:p1]), 0.0, []
        for k in range(p0, p1):
            d = voz * peso[k] / total
            t0, t1 = real(v, True), real(v + d, False)
            sale.append((t0, max(0.08, t1 - t0), trozos[k]))
            v += d
        return sale

    anclas, usados = [(0, ini, ini)], set()
    base = repartir(0, len(trozos), ini, fin)
    for k, w in enumerate(trozos[:-1]):
        if w[-1] not in ".,:;?!…":
            continue
        est = base[k][0] + base[k][1]
        cerca = [s for s in sil if s not in usados and s[0] > anclas[-1][2] and abs(s[0] - est) < 0.6]
        if cerca:
            s = max(cerca, key=lambda s: (s[1] - s[0]) - 0.3 * abs(s[0] - est))
            usados.add(s)
            anclas.append((k + 1, s[0], s[1]))
    anclas.append((len(trozos), fin, fin))
    sale = []
    for (p0, _, a), (p1, b, _) in zip(anclas, anclas[1:]):
        sale += repartir(p0, p1, a, b)
    return sale


def main(build):
    (build / "voz").mkdir(parents=True, exist_ok=True)
    (build / "web").mkdir(parents=True, exist_ok=True)
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    cola = {}
    # cortes a mano (si el reparto automático falla): gemini/cortes.json -> {"ramon": [[ini, fin], ...]}
    fijos = build / "gemini" / "cortes.json"
    fijos = json.loads(fijos.read_text(encoding="utf-8")) if fijos.exists() else {}
    for quien in ("narra", "ramon", "paco"):
        m = leer(ff, build / "gemini" / (quien + ".wav"))
        textos = [g[2] for g in GUION if g[1] == quien]
        cola[quien] = [m[int(max(0, a - 0.03) * SR):int((b + 0.10) * SR)] for a, b in fijos.get(quien) or trocear(m, textos)]
    t, lineas = 0.12, []
    for n, (escena, quien, texto, pausa) in enumerate(GUION):
        x = cola[quien].pop(0)
        if escena in CALMA:
            lento = subprocess.run([ff, "-v", "error", "-f", "s16le", "-ac", "1", "-ar", str(SR), "-i", "-",
                                    "-af", "atempo=%.3f" % CALMA[escena], "-f", "s16le", "-"],
                                   input=x.tobytes(), stdout=subprocess.PIPE, check=True).stdout
            x = array.array("h", lento)
        nombre = "%02d.wav" % n
        with wave.open(str(build / "voz" / nombre), "wb") as f:
            f.setnchannels(1)
            f.setsampwidth(2)
            f.setframerate(SR)
            f.writeframes(x.tobytes())
        d = len(x) / SR
        pal = [{"t": round(t + a, 3), "d": round(du, 3), "w": w} for a, du, w in palabras(x, texto)]
        lineas.append({"id": escena, "voz": quien, "texto": texto, "t0": round(t, 3), "t1": round(t + d, 3),
                       "corte_a": 0, "corte_b": round(d, 3), "mp3": nombre, "palabras": pal})
        t += d + pausa
    datos = {"fps": 30, "dur": round(t + FINAL, 3), "final": round(t, 3), "lineas": lineas}
    (build / "web" / "timeline.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    for l in lineas:
        print("%6.2f-%6.2f (%4.1f letras/s) %-8s %s" % (
            l["t0"], l["t1"], len(l["texto"]) / (l["t1"] - l["t0"]), l["id"], l["texto"]))
    print("Duración total:", datos["dur"])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
