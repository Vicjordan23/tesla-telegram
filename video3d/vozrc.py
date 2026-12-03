"""Guiones y voces de la tanda estilo Ricks Clips (episodios 14-15). Voces fijas de SERIE.md, una sola toma por personaje.

Uso: py voz2d.py <build> --tomas   imprime el texto que se pega en AI Studio
     py voz2d.py <build>           trocea <build>/gemini/{narra,ramon,paco}.wav (frases separadas por
                                   <long pause>, en orden ep14, ep15) -> <build>/epN/web/timeline.json y voz/NN.wav
"""
import json
import sys
import wave
from pathlib import Path

import imageio_ffmpeg

from voz import SR, leer, palabras, trocear

ENLACE = ("enlace", "ramon", "Oye... ¿me pasas el enlace?", 0.35)
FINAL = 4.0  # tarjeta de cierre

# (id, voz, texto, pausa posterior)
GUIONES = {
    "ep14": [
        ("gancho", "narra", "Ramón lava su coche tres veces por semana. Y siempre está sucio.", 0.12),
        ("grito", "ramon", "¡Pero si lo acabo de lavar!", 0.18),
        ("contexto", "narra", "En invierno, cada rueda es una manguera de barro: gira, recoge el agua sucia de la carretera y la lanza contra tu propia carrocería.", 0.20),
        ("plan", "ramon", "Fácil. Le pego unas bolsas de plástico a las ruedas.", 0.20),
        ("fallo", "narra", "Las bolsas duraron doscientos metros. Una acabó en el parabrisas del coche de atrás.", 0.30),
        ("producto", "paco", "Yo llevo cuatro guardabarros. Paran el barro y las piedrecitas justo detrás de cada rueda.", 0.20),
        ("modelo", "paco", "Son para el Model Y Juniper, y se ponen sin taladrar.", 0.25),
        ("remate", "narra", "Paco lava el coche una vez al mes. Ramón ya va por el cuarto lavado esta semana.", 0.25),
        ENLACE,
    ],
    "ep15": [
        ("gancho", "narra", "El coche de Ramón huele a perro mojado. Y Ramón no tiene perro.", 0.12),
        ("grito", "ramon", "¡Yo no huelo nada!", 0.18),
        ("contexto", "narra", "Todo el aire que respiras dentro del coche pasa por un filtro escondido. Con los años se llena de polvo, polen y humedad, y empieza a oler.", 0.20),
        ("plan", "ramon", "Lo arreglo yo: cinco ambientadores de pino.", 0.20),
        ("fallo", "narra", "Ahora huele a perro mojado. En un bosque.", 0.30),
        ("producto", "paco", "Yo cambié el filtro del habitáculo por este: HEPA, con carbón activado contra los olores. Vienen dos.", 0.20),
        ("modelo", "paco", "Vale para el Model 3 y el Model Y, también Highland y Juniper.", 0.25),
        ("remate", "narra", "Tesla recomienda cambiarlo cada dos años. El de Ramón tenía cinco.", 0.25),
        ENLACE,
    ],
}


def frases(quien):
    return [g[2] for guion in GUIONES.values() for g in guion if g[1] == quien]


def main(build):
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    fijos = build / "gemini" / "cortes.json"
    fijos = json.loads(fijos.read_text(encoding="utf-8")) if fijos.exists() else {}
    cola = {}
    for quien in ("narra", "ramon", "paco"):
        m = leer(ff, build / "gemini" / (quien + ".wav"))
        cortes = fijos.get(quien) or trocear(m, frases(quien))
        cola[quien] = [m[int(max(0, a - 0.03) * SR):int((b + 0.10) * SR)] for a, b in cortes]
    for ep, guion in GUIONES.items():
        carpeta = build / ep
        (carpeta / "voz").mkdir(parents=True, exist_ok=True)
        (carpeta / "web").mkdir(parents=True, exist_ok=True)
        t, lineas = 0.08, []
        for n, (ident, quien, texto, pausa) in enumerate(guion):
            x = cola[quien].pop(0)
            nombre = "%02d.wav" % n
            with wave.open(str(carpeta / "voz" / nombre), "wb") as f:
                f.setnchannels(1)
                f.setsampwidth(2)
                f.setframerate(SR)
                f.writeframes(x.tobytes())
            d = len(x) / SR
            pal = [{"t": round(t + a, 3), "d": round(du, 3), "w": w} for a, du, w in palabras(x, texto)]
            lineas.append({"id": ident, "voz": quien, "texto": texto, "t0": round(t, 3), "t1": round(t + d, 3),
                           "mp3": nombre, "palabras": pal})
            t += d + pausa
        datos = {"fps": 30, "dur": round(t + FINAL, 3), "final": round(t, 3), "lineas": lineas}
        (carpeta / "web" / "timeline.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
        print("==", ep, "duración", datos["dur"])
        for l in lineas:
            print("%6.2f-%6.2f (%4.1f l/s) %-5s %s" % (
                l["t0"], l["t1"], len(l["texto"]) / (l["t1"] - l["t0"]), l["voz"], l["texto"]))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if "--tomas" in sys.argv:
        for quien, voz in (("narra", "Daro"), ("ramon", "Arlo"), ("paco", "Elio")):
            print("\n=== %s.wav · voz %s ===" % (quien, voz))
            print(" <long pause>\n".join(frases(quien)))
    else:
        main(Path(sys.argv[1]))
