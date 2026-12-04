"""Guiones y voces de la tanda Ricks Clips 3 (episodios 22-23, fondos de imagen nítidos). Reusa vozrc.py.
Uso: py vozrc22.py <build> --tomas | py vozrc22.py <build>"""
import sys
from pathlib import Path
import vozrc

ENLACE = vozrc.ENLACE
vozrc.GUIONES = {
    "ep22": [
        ("gancho", "narra", "Ramón ha tirado el café sobre el cargador inalámbrico de su coche. Otra vez.", 0.12),
        ("grito", "ramon", "¡Mi cargador! ¡Está hecho una sopa!", 0.18),
        ("contexto", "narra", "La base de carga junta polvo, migas y marcas. Y Ramón tiene un talento especial para llenarla de todo.", 0.20),
        ("plan", "ramon", "Fácil. Lo limpio con la manga.", 0.20),
        ("fallo", "narra", "La manga quedó negra. Y el cargador, más pegajoso que antes.", 0.30),
        ("producto", "paco", "Yo uso esta cubierta de silicona. Protege la base del polvo y de las marcas, se limpia en un momento y es tan fina que el móvil carga igual.", 0.20),
        ("modelo", "paco", "Solo vale para el Model Y Juniper Premium y Performance. Para el Standard, no.", 0.25),
        ("remate", "narra", "El cargador de Paco, como nuevo. El de Ramón ya sabe a café.", 0.25),
        ENLACE,
    ],
    "ep23": [
        ("gancho", "narra", "Cada vez que Ramón frena, su consola suena como una maraca.", 0.12),
        ("grito", "ramon", "¡Yo no he sido! ¡Suena sola!", 0.18),
        ("contexto", "narra", "Monedas, llaves, un cable y tres bolígrafos, todo suelto en la consola central y chocando en cada curva.", 0.20),
        ("plan", "ramon", "Fácil. Pongo un trapo encima para que no suene.", 0.20),
        ("fallo", "narra", "El trapo aguantó hasta la primera curva. Las monedas rodaron por todo el coche y el cable se enredó en la palanca.", 0.30),
        ("producto", "paco", "Yo uso esta bandeja organizadora. Lleva acolchado de silicona que reduce el ruido, tiene dos orificios para los cables y se lava con agua.", 0.20),
        ("modelo", "paco", "Encaja en el Model Y Juniper y en el Model 3 Highland.", 0.25),
        ("remate", "narra", "La consola de Paco va en silencio. La de Ramón sigue sonando como una maraca.", 0.25),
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
