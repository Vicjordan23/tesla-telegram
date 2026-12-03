"""Guiones y voces de la tanda Ricks Clips 2 (episodios 16-17). Reusa vozrc.py con otros guiones.
Uso: py vozrc16.py <build> --tomas | py vozrc16.py <build>"""
import sys
from pathlib import Path
import vozrc

ENLACE = vozrc.ENLACE
vozrc.GUIONES = {
    "ep16": [
        ("gancho", "narra", "Ramón ha perdido la tarjeta llave de su coche. Por tercera vez este mes.", 0.12),
        ("grito", "ramon", "¡Estaba aquí! ¡Justo aquí!", 0.18),
        ("contexto", "narra", "La tarjeta llave del Tesla es fina, lisa y del tamaño de una tarjeta de crédito. Perfecta para esconderse en cualquier bolsillo.", 0.20),
        ("plan", "ramon", "Fácil. Me la guardo en el calcetín.", 0.20),
        ("fallo", "narra", "Dos horas después, la tarjeta seguía en el calcetín. Y el calcetín, en la lavadora.", 0.30),
        ("producto", "paco", "Yo uso este llavero tarjetero. La tarjeta va dentro, sin rayones, y lleva un mosquetón para colgarla. Vienen dos.", 0.20),
        ("modelo", "paco", "Vale para el Model 3 y el Model Y, también Highland y Juniper.", 0.25),
        ("remate", "narra", "Paco siempre encuentra su tarjeta. Ramón ya va por la cuarta.", 0.25),
        ENLACE,
    ],
    "ep17": [
        ("gancho", "narra", "Ramón lleva el móvil pegado con un chicle. Y el chicle ya no pega.", 0.12),
        ("grito", "ramon", "¡Se me ha caído otra vez!", 0.18),
        ("contexto", "narra", "El GPS tiene que estar a la vista, sin tocarlo y sin que baile en cada bache.", 0.20),
        ("plan", "ramon", "Fácil. Lo sujeto con una goma elástica.", 0.20),
        ("fallo", "narra", "La goma aguantó hasta la primera rotonda. El móvil, hasta la segunda, ya en el suelo.", 0.30),
        ("producto", "paco", "Yo uso este soporte magnético. Se engancha a la rejilla de ventilación, sin herramientas ni adhesivos.", 0.20),
        ("modelo", "paco", "Es para Model Y Juniper y Model 3 Highland, versiones Standard y Premium, y para iPhone con MagSafe.", 0.25),
        ("remate", "narra", "Paco llega a todas las rotondas con el móvil en su sitio. Ramón todavía lo busca bajo el asiento.", 0.25),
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
