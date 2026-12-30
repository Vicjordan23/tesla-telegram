import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

try:
    import pines
except ImportError:  # actualizar.yml pasa las pruebas sin Pillow
    raise unittest.SkipTest("falta Pillow")


def pin(i, tablero, puntos=None):
    return {"id": f"{tablero}-{i}", "tablero": tablero, "titulo": "Qué broca usar & cómo", "texto": "Texto <b>", "ruta": "/x", "puntos": puntos or [["Broca", "La de pared"], ["", "Sin percusión"]]}


TODOS = [pin(i, t) for t in pines.TABLEROS for i in range(10)]


class Pruebas(unittest.TestCase):
    def test_primer_dia_uno_por_tablero_y_nunca_repite(self):
        hechos = {}
        primero = pines.elegir(TODOS, hechos)
        self.assertEqual({p["tablero"] for p in primero}, set(pines.TABLEROS))
        vistos = 0
        while (hoy := pines.elegir(TODOS, hechos)):
            self.assertFalse({p["id"] for p in hoy} & set(hechos))
            hechos |= {p["id"]: "2026-12-30" for p in hoy}
            vistos += len(hoy)
        self.assertEqual(vistos, len(TODOS))

    def test_canal_valido_y_con_utm(self):
        raiz = ET.fromstring(pines.canal("carga", [(TODOS[0], "2026-12-30", 10)]))
        self.assertIn("utm_source=pinterest", raiz.find("channel/item/link").text)
        self.assertEqual(raiz.find("channel/item/title").text, "Qué broca usar & cómo")

    def test_lamina(self):
        self.assertEqual(pines.imagen(pin(1, "carga", [["", "palabra " * 12]] * 5)).size, (1000, 1500))


if __name__ == "__main__":
    unittest.main()
