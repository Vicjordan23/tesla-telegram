"""Guiones y voces de los episodios 3D 10-13 (voces fijas de SERIE.md, una sola toma por personaje).

Uso: py voz10.py <build> --tomas   imprime el texto que se pega en AI Studio
     py voz10.py <build>           trocea <build>/gemini/{narra,ramon,paco}.wav (frases separadas por
                                   <long pause>, en orden ep10..ep13) -> <build>/epN/web/timeline.json y voz/NN.wav
Cortes a mano, si hacen falta: <build>/gemini/cortes.json -> {"narra": [[ini, fin], ...]} (todas las frases de esa voz).
"""
import json
import sys
import wave
from pathlib import Path

import imageio_ffmpeg

import voz
from voz import SR, leer, palabras, trocear

voz.RITMO = 1.04  # en esta tanda casi sin acelerar: los episodios deben durar 50-60 s

ENLACE = ("enlace", "ramon", "Oye... ¿me pasas el enlace?", 0.35)
FINAL = 4.5  # tarjeta de cierre
# respiros extra para que se vean los gags (s); el ep11 es el más corto y lleva algo más
EXTRA = {"grito": 0.15, "veras": 0.1, "apuesta": 0.25, "raro": 0.2, "fallo": 0.45, "producto": 0.15, "demo": 0.45, "truco": 0.15, "remate": 0.1}
EXTRA_EP = {"ep11": {"fallo": 0.35, "demo": 0.4, "plan": 0.25, "gancho": 0.25}, "ep12": {"demo": 0.2, "fallo": 0.2}}

# Mismos identificadores en los cuatro episodios (la escena y la música se apoyan en ellos).
# (id, voz, texto, pausa posterior)
GUIONES = {
    "ep10": [
        ("gancho", "narra", "Diciembre. Ramón sale al coche… y la rueda está más blanda que el turrón.", 0.15),
        ("grito", "ramon", "¡Me han pinchado! ¡Seguro que ha sido el vecino!", 0.20),
        ("veras", "narra", "Verás: con el frío, el aire de las ruedas se encoge. Y la presión baja sola.", 0.20),
        ("plan", "ramon", "Bah. Me voy a la gasolinera, que tiene el compresor de monedas.", 0.15),
        ("pulla", "paco", "Ramón, la gasolinera está a ocho kilómetros…", 0.15),
        ("apuesta", "ramon", "¿Apostamos un café a que llego antes de que tú encuentres la llave?", 0.30),
        ("raro", "narra", "Entonces… pasa algo raro.", 0.15),
        ("fallo", "ramon", "¡¿Fuera de servicio?! ¡¿Y la cola?!", 0.30),
        ("producto", "narra", "Mientras tanto, Paco saca esto: un inflador digital que cabe en la guantera.", 0.15),
        ("demo", "paco", "Pongo la presión que dice la pegatina de la puerta… y se para solo.", 0.25),
        ("truco", "narra", "El truco: unos diez grados menos de temperatura son, más o menos, una décima de bar menos. "
                           "Por eso en invierno hay que mirar las ruedas más a menudo.", 0.25),
        ("remate", "paco", "Café con leche, por favor.", 0.35),
        ENLACE,
    ],
    "ep11": [
        ("gancho", "narra", "Ramón entra en su garaje… y el cable de carga le hace la zancadilla.", 0.15),
        ("grito", "ramon", "¡¿Quién ha dejado aquí esta serpiente?!", 0.20),
        ("veras", "narra", "Verás: el cable de carga es largo, pesa y siempre acaba tirado en el suelo.", 0.20),
        ("plan", "ramon", "Lo enrollo en el suelo como una manguera y listo. Lo de colgar cosas es de abuelos.", 0.15),
        ("pulla", "paco", "Ramón, que lo vas a pisar con la rueda…", 0.15),
        ("apuesta", "ramon", "¿Apostamos la cena a que mañana ni lo toco?", 0.30),
        ("raro", "narra", "Entonces… pasa algo raro.", 0.15),
        ("fallo", "ramon", "¡Se ha enganchado en la rueda! ¡Me lo llevo de paseo!", 0.30),
        ("producto", "narra", "En el garaje de al lado, Paco cuelga el cable en un soporte de pared, "
                              "y el conector queda encajado en su sitio.", 0.15),
        ("demo", "paco", "Ni barro, ni tropiezos, ni pisotones.", 0.25),
        ("truco", "narra", "El truco: lo que está en el suelo se pisa, se moja y se ensucia. "
                           "Arriba y recogido, el cable dura más y el conector no se llena de polvo.", 0.25),
        ("remate", "paco", "Cena en el italiano, ¿eh?", 0.35),
        ENLACE,
    ],
    "ep12": [
        ("gancho", "narra", "Compra de Navidad. Ramón abre el maletero delantero… y suena un concierto de botellas.", 0.15),
        ("grito", "ramon", "¡Mi cava! ¡Mis polvorones!", 0.20),
        ("veras", "narra", "Verás: el maletero delantero es una cueva perfecta… para que todo baile.", 0.20),
        ("plan", "ramon", "Yo lo sujeto con mis calcetines de lana. Ingeniería de la buena.", 0.15),
        ("pulla", "paco", "Ramón… ¿y la rotonda de la salida?", 0.15),
        ("apuesta", "ramon", "¿Apostamos los turrones a que llega todo entero?", 0.30),
        ("raro", "narra", "Entonces… pasa algo raro.", 0.15),
        ("fallo", "ramon", "¡Ha explotado el cava! ¡Polvorones con espuma!", 0.30),
        ("producto", "narra", "En el otro coche, Paco ha puesto dos divisores en el maletero delantero. "
                              "Cada cosa en su hueco.", 0.15),
        ("demo", "paco", "Botellas aquí, dulces allí. Y a casa.", 0.25),
        ("truco", "narra", "El truco: cuando el coche frena o gira, lo que va suelto sigue moviéndose por inercia. "
                           "Si no tiene espacio para correr, no choca.", 0.25),
        ("remate", "paco", "Los turrones, de almendra, por favor.", 0.35),
        ENLACE,
    ],
    "ep13": [
        ("gancho", "narra", "Viaje de Navidad. Ramón arrastra la maleta por el maletero… y se oye esto.", 0.15),
        ("grito", "ramon", "¡¿Qué ha sido ese rascazo?!", 0.20),
        ("veras", "narra", "Verás: el borde del maletero es donde apoyas todo. Maletas, cajas, el árbol…", 0.20),
        ("plan", "ramon", "Una raya da carácter. Los coches con cicatrices son de valientes.", 0.15),
        ("pulla", "paco", "Ramón, que aún tiene el plástico de nuevo…", 0.15),
        ("apuesta", "ramon", "¿Apostamos quién carga más rápido? ¡Sin miramientos!", 0.30),
        ("raro", "narra", "Entonces… pasa algo raro.", 0.15),
        ("fallo", "ramon", "¡La raya tiene forma de mi cara! ¡Y la ruedecita de la maleta, también!", 0.30),
        ("producto", "narra", "Paco tiene un protector en el umbral del maletero. La maleta roza el protector, "
                              "no la pintura.", 0.15),
        ("demo", "paco", "Apoyo, deslizo y cierro. Como nuevo.", 0.25),
        ("truco", "narra", "El truco: una maleta pesada que se arrastra concentra todo el peso en una esquina pequeña. "
                           "Un protector de material blando y duradero se lleva el roce.", 0.25),
        ("remate", "paco", "Y gané: a mí me toca elegir la música del viaje.", 0.35),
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
        t, lineas = 0.10, []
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
            t += d + pausa + EXTRA.get(ident, 0) + EXTRA_EP.get(ep, {}).get(ident, 0)
        datos = {"fps": 30, "dur": round(t + FINAL, 3), "final": round(t, 3), "lineas": lineas}
        (carpeta / "web" / "timeline.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
        print("==", ep, "duración", datos["dur"])
        for l in lineas:
            print("%6.2f-%6.2f (%4.1f l/s) %-8s %s" % (
                l["t0"], l["t1"], len(l["texto"]) / (l["t1"] - l["t0"]), l["id"], l["texto"][:60]))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if "--tomas" in sys.argv:
        for quien, voz in (("narra", "Daro"), ("ramon", "Arlo"), ("paco", "Elio")):
            print("\n=== %s.wav · voz %s · %d frases ===" % (quien, voz, len(frases(quien))))
            print(" <long pause>\n".join(frases(quien)))
    else:
        main(Path(sys.argv[1]))
