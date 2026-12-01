"""Guiones y voces de la tanda 2D (episodios 6-9). Voces fijas de SERIE.md, una sola toma por personaje.

Uso: py voz2d.py <build> --tomas   imprime el texto que se pega en AI Studio
     py voz2d.py <build>           trocea <build>/gemini/{narra,ramon,paco}.wav (frases separadas por
                                   <long pause>, en orden ep6..ep9) -> <build>/epN/web/timeline.json y voz/NN.wav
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
    "ep6": [
        ("gancho", "narra", "Alerta naranja: la compra de Ramón se ha escapado.", 0.12),
        ("grito", "ramon", "¡Mis naranjas! ¡Que alguien frene!", 0.18),
        ("suelta", "paco", "Otra vez la bolsa suelta en el suelo del coche.", 0.20),
        ("plan", "ramon", "Tranquilo. En el próximo viaje la sujeto con el pie.", 0.20),
        ("fallo", "narra", "En la primera rotonda, el pie dimitió.", 0.30),
        ("producto", "paco", "Mira: dos ganchos detrás del reposacabezas. La bolsa va colgada y no toca el suelo.", 0.20),
        ("modelo", "paco", "Son para las versiones Premium del Highland y del Juniper.", 0.25),
        ("remate", "narra", "Paco llegó con la compra entera. Ramón, con zumo.", 0.25),
        ENLACE,
    ],
    "ep7": [
        ("gancho", "narra", "En este coche hay más cables que pasajeros.", 0.12),
        ("grito", "ramon", "¡Socorro! ¡Me ha atrapado el cargador!", 0.18),
        ("suelta", "paco", "Pero ¿cuántos cables llevas ahí?", 0.15),
        ("plan", "ramon", "Siete. Y un ladrón de tres metros, por si acaso.", 0.20),
        ("fallo", "narra", "Y ninguno era el de su móvil.", 0.30),
        ("producto", "paco", "Yo pongo esto en la consola: dos cables USB C retráctiles, de cuarenta y cinco vatios.", 0.20),
        ("modelo", "paco", "Tiras, cargas, y el cable vuelve a su sitio.", 0.25),
        ("remate", "narra", "Paco cargó el móvil. Ramón sigue buscando la punta.", 0.25),
        ENLACE,
    ],
    "ep8": [
        ("gancho", "narra", "Ramón ha metido el árbol de Navidad en su Model Y.", 0.12),
        ("grito", "ramon", "¡Cabe de sobra! Solo hay que empujar.", 0.18),
        ("suelta", "paco", "Que le estás llenando el respaldo de barro.", 0.20),
        ("plan", "ramon", "Le pongo una sábana vieja, y listo.", 0.20),
        ("fallo", "narra", "La sábana aguantó hasta el primer bache.", 0.30),
        ("producto", "paco", "Yo llevo esta funda a medida detrás del asiento trasero. Repele el agua y el barro.", 0.20),
        ("modelo", "paco", "Es para el Model Y Juniper. Le paso un trapo, y listo.", 0.25),
        ("remate", "narra", "El coche de Ramón huele a pino. Para siempre.", 0.25),
        ENLACE,
    ],
    "ep9": [
        ("gancho", "narra", "Acaba de lavar el coche. Y la paloma lo sabe.", 0.12),
        ("grito", "ramon", "¡Recién lavado! ¡Fuera de aquí, bicho!", 0.18),
        ("suelta", "paco", "Si duerme en la calle, tápalo.", 0.20),
        ("plan", "ramon", "Mejor monto guardia con el paraguas toda la noche.", 0.20),
        ("fallo", "narra", "A las dos, Ramón se durmió. La paloma, no.", 0.30),
        ("producto", "paco", "Yo le pongo una funda de Model Y. Según el vendedor, aguanta lluvia, polvo y pájaros.", 0.20),
        ("modelo", "paco", "Eso sí: tapa el coche limpio y seco.", 0.25),
        ("remate", "narra", "El coche de Paco amaneció impecable. El bigote de Ramón, no.", 0.25),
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
