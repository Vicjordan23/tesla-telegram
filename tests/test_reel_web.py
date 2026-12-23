"""python3 -m unittest: reel semanal que presenta la web."""
import json
import sys
import unittest
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
import reel_web  # noqa: E402


def leer(nombre):
    return json.loads((RAIZ / nombre).read_text(encoding="utf-8"))


class ReelWeb(unittest.TestCase):
    def test_solo_los_domingos(self):
        dias = [(date(2026, 12, 21) + timedelta(k)).isoformat() for k in range(14)]
        self.assertEqual([d for d in dias if reel_web.toca(d)], ["2026-12-27", "2027-01-03"])

    def test_cambian_gancho_y_productos_cada_semana(self):
        datos = leer("productos.json"), leer("imagenes_ig.json"), leer("stock_amazon.json")["items"]
        domingos = [(date(2026, 12, 27) + timedelta(7 * k)).isoformat() for k in range(8)]
        vistos = [tuple(p["asin"] for _, dos in reel_web.elegir(d, *datos) for p in dos) for d in domingos]
        self.assertTrue(all(len(set(v)) == 6 for v in vistos))
        self.assertTrue(all(a != b for a, b in zip(vistos, vistos[1:])))
        ganchos = [reel_web.GANCHOS[reel_web.semana(d) % 4][0] for d in domingos[:4]]
        self.assertEqual(len(set(ganchos)), 4)

    def test_sin_productos_avisa(self):
        with self.assertRaises(RuntimeError):
            reel_web.elegir("2026-12-27", [], {}, {})


if __name__ == "__main__":
    unittest.main()
