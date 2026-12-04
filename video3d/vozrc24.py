"""Guiones y voces de la tanda «fondos dibujados» (episodios 24-25). Reusa vozrc.py.
Uso: py vozrc24.py <build> --tomas | py vozrc24.py <build>"""
import sys
from pathlib import Path
import vozrc

ENLACE = vozrc.ENLACE
vozrc.GUIONES = {
    "ep24": [
        ("gancho", "narra", "Ramón mete su maleta en el Tesla arrastrándola por el borde del maletero. Otra vez.", 0.12),
        ("grito", "ramon", "¡Qué ruido! ¡Si solo es una maletita!", 0.18),
        ("contexto", "narra", "El borde del maletero va forrado de tela, y cada maleta, caja o bolsa de Navidad lo deja lleno de arañazos y roces.", 0.20),
        ("plan", "ramon", "Fácil. Pongo una toalla encima y listo.", 0.20),
        ("fallo", "narra", "La toalla se resbaló con la primera maleta. Y el borde acabó con una raya nueva.", 0.30),
        ("producto", "paco", "Yo uso este protector de umbral. Es de TPE, cubre el borde de lado a lado, se sujeta con velcro y se mete bajo el sello de goma, sin herramientas.", 0.20),
        ("modelo", "paco", "Solo vale para el Model Y Juniper Premium y Performance. Para el Standard, no.", 0.25),
        ("remate", "narra", "El maletero de Paco sigue como nuevo. El de Ramón ya lleva su firma.", 0.25),
        ENLACE,
    ],
    "ep25": [
        ("gancho", "narra", "Ramón trae el árbol de Navidad en el maletero del Tesla. Con barro y todo.", 0.12),
        ("grito", "ramon", "¡Mi árbol! ¡Se me ha caído todo el pino!", 0.18),
        ("contexto", "narra", "Un árbol deja agujas, tierra y agua por todo el maletero. Y esas manchas no se van con un par de pasadas.", 0.20),
        ("plan", "ramon", "Fácil. Lo cubro con unos periódicos.", 0.20),
        ("fallo", "narra", "El periódico se empapó en un minuto. Y el maletero acabó hecho un bosque.", 0.30),
        ("producto", "paco", "Yo uso esta alfombrilla de maletero. Es de TPE, impermeable y antideslizante, y se limpia con una manguera.", 0.20),
        ("modelo", "paco", "Es para el Model Y, incluido el Juniper, en cualquier versión.", 0.25),
        ("remate", "narra", "El maletero de Paco sigue limpio. El de Ramón todavía huele a pino.", 0.25),
        ENLACE,
    ],
    "ep26": [
        ("gancho", "narra", "Todas las mañanas, una paloma deja su firma en el Tesla de Ramón.", 0.12),
        ("grito", "ramon", "¡Esa paloma me tiene manía!", 0.18),
        ("contexto", "narra", "Pájaros, hojas, polvo, escarcha. Y Ramón lavando el coche cada dos días.", 0.20),
        ("plan", "ramon", "Fácil. Lo tapo con una sábana.", 0.20),
        ("fallo", "narra", "La sábana salió volando con el primer viento. Y la paloma, tan tranquila, mirando.", 0.30),
        ("producto", "paco", "Yo uso esta funda exterior impermeable. Tiene abertura para cargar sin quitarla, cremallera en la puerta y correas antiviento. Y viene con su bolsa.", 0.20),
        ("remate", "narra", "El coche de Paco amanece limpio. El de Ramón, con paloma nueva.", 0.25),
        ENLACE,
    ],
    "ep27": [
        ("gancho", "narra", "Con la lluvia, el pie de Ramón resbala del pedal de su Tesla. Y casi no frena.", 0.12),
        ("grito", "ramon", "¡Frena! ¡Que no frena!", 0.18),
        ("contexto", "narra", "Suela mojada, pedal liso y un semáforo en rojo. No es una buena combinación.", 0.20),
        ("plan", "ramon", "Fácil. Conduzco con calcetines de lana.", 0.20),
        ("fallo", "narra", "Con los calcetines resbalaba todavía más. Y el semáforo, cada vez más cerca.", 0.30),
        ("producto", "paco", "Yo uso estos pedales antideslizantes de Spigen. Son de acero inoxidable, con relieve de goma que agarra, borde ancho y se ponen en un minuto.", 0.20),
        ("tesla", "paco", "Están hechos para Tesla, así que ojo: no valen para cualquier coche.", 0.25),
        ("remate", "narra", "El pie de Paco no se mueve de su sitio. El de Ramón, de momento, tampoco frena.", 0.25),
        ENLACE,
    ],
}
if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if "--tomas" in sys.argv:
        for quien, voz in (("narra", "Daro"), ("ramon", "Arlo"), ("paco", "Elio")):
            print("\n=== %s.wav · voz %s ===" % (quien, voz))
            print(" <long pause>\n".join(vozrc.frases(quien)))
    else:
        vozrc.main(Path(sys.argv[1]))
