"""Guion y voz (edge-tts) del Short animado. Uso: py voz.py <carpeta_build>
Genera voz/NN.mp3 y web/timeline.json con el tiempo de cada frase y de cada palabra."""
import asyncio
import json
import subprocess
import sys
from pathlib import Path

import edge_tts
import imageio_ffmpeg

NARRA = ("es-ES-AlvaroNeural", "+22%", "+2Hz")
RAMON = ("es-MX-JorgeNeural", "+12%", "-12Hz")  # voz E, elegida por Vic el 30/11/2026
PACO = ("es-ES-AlvaroNeural", "+18%", "+24Hz")

# (escena, voz, texto dicho, pausa posterior en s)
GUION = [
    ("gancho", NARRA, "Escondió una luz debajo de una goma de su coche.", 0.05),
    ("risa", NARRA, "Y su cuñado casi se muere de risa.", 0.30),
    ("cueva", NARRA, "Verás: Paco estrena Tesla. Tiene maletero delantero, pero de noche es una cueva.", 0.25),
    ("foco", NARRA, "Su cuñado Ramón tiene un plan mejor: el foco más bestia de la ferretería.", 0.20),
    ("burla", RAMON, "¿Una tirita de luz? ¡Esto sí que alumbra!", 0.25),
    ("apuesta", NARRA, "Se apuestan una cena. Gana quien encuentre antes sus llaves.", 0.30),
    ("noche", NARRA, "Entonces cae la noche. Y pasa algo raro.", 0.55),
    ("sombra", NARRA, "Ramón enciende su foco, y cada bolsa lanza una sombra negra. Justo encima de las llaves.", 0.20),
    ("cegado", NARRA, "Se asoma más. El foco le rebota en la cara. Ya no ve nada.", 0.35),
    ("abre", NARRA, "Paco abre el capó, y la luz rodea todo el hueco.", 0.20),
    ("llaves", PACO, "¡Mis llaves!", 0.35),
    ("truco", NARRA, "El truco: una sola luz, por fuerte que sea, deja una sombra detrás de cada cosa.", 0.15),
    ("linea", NARRA, "Una línea de luz alumbra desde muchos lados a la vez, y las sombras casi desaparecen.", 0.35),
    ("cena", NARRA, "Ramón pagó la cena. Y en el postre preguntó, bajito:", 0.25),
    ("enlace", RAMON, "Oye... ¿me pasas el enlace?", 0.45),
]
FINAL = 3.2  # tarjeta de cierre


def duracion(mp3):
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    crudo = subprocess.run([ff, "-v", "error", "-i", str(mp3), "-f", "s16le", "-ac", "1", "-ar", "24000", "-"],
                           stdout=subprocess.PIPE, check=True).stdout
    return len(crudo) / 2 / 24000, crudo


async def decir(texto, voz, destino):
    nombre, ritmo, tono = voz
    com = edge_tts.Communicate(texto, nombre, rate=ritmo, pitch=tono, boundary="WordBoundary")
    palabras = []
    with open(destino, "wb") as f:
        async for trozo in com.stream():
            if trozo["type"] == "audio":
                f.write(trozo["data"])
            elif trozo["type"] == "WordBoundary":
                palabras.append((trozo["offset"] / 1e7, trozo["duration"] / 1e7, trozo["text"]))
    return palabras


def recorte(crudo):
    """Segundos de silencio al principio y al final (umbral bajo)."""
    import array
    m = array.array("h", crudo)
    ini = next((i for i, v in enumerate(m) if abs(v) > 350), 0)
    fin = next((i for i in range(len(m) - 1, 0, -1) if abs(m[i]) > 350), len(m) - 1)
    return max(0.0, ini / 24000 - 0.02), min(len(m) / 24000, fin / 24000 + 0.08)


def con_puntuacion(texto, palabras):
    """Devuelve a cada palabra la puntuación del guion."""
    pos, salida = 0, []
    bajo = texto.lower()
    for off, dur, w in palabras:
        i = bajo.find(w.lower(), pos)
        if i < 0:
            salida.append((off, dur, w))
            continue
        j = i + len(w)
        a = i
        while a > 0 and texto[a - 1] in "¿¡":
            a -= 1
        while j < len(texto) and texto[j] in ".,:;?!…":
            j += 1
        salida.append((off, dur, texto[a:j]))
        pos = j
    return salida


async def main(build):
    (build / "voz").mkdir(parents=True, exist_ok=True)
    (build / "web").mkdir(parents=True, exist_ok=True)
    t, lineas = 0.12, []
    for n, (escena, voz, texto, pausa) in enumerate(GUION):
        mp3 = build / "voz" / ("%02d.mp3" % n)
        palabras = await decir(texto, voz, mp3)
        _, crudo = duracion(mp3)
        a, b = recorte(crudo)
        pal = [{"t": round(t + off - a, 3), "d": round(d, 3), "w": w}
               for off, d, w in con_puntuacion(texto, palabras)]
        lineas.append({"id": escena, "voz": "ramon" if voz is RAMON else "paco" if voz is PACO else "narra",
                       "texto": texto, "t0": round(t, 3), "t1": round(t + b - a, 3),
                       "corte_a": round(a, 3), "corte_b": round(b, 3), "mp3": mp3.name, "palabras": pal})
        t += (b - a) + pausa
    datos = {"fps": 30, "dur": round(t + FINAL, 3), "final": round(t, 3), "lineas": lineas}
    (build / "web" / "timeline.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    for l in lineas:
        print("%6.2f-%6.2f %-8s %d pal. %s" % (l["t0"], l["t1"], l["id"], len(l["palabras"]), l["texto"]))
    print("Duración total:", datos["dur"])


if __name__ == "__main__":
    bucle = asyncio.get_event_loop()
    bucle.run_until_complete(main(Path(sys.argv[1])))
