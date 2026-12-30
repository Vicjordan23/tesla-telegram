"""Reparto de las rebajas por el día y resumen de las 21:00."""
import sys
import unittest
from datetime import datetime
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import ofertas_noche as on  # noqa: E402
import publicar_siguiente as ps  # noqa: E402

PRODUCTOS = [{"asin": a, "titulo": f"Alfombrilla {a}"} for a in "ABCDE"]
OFERTAS = {a: {"asin": a, "antes": 3000, "ahora": 2000, "pct": 33, "ref": "antes"} for a in "AB"}


def dia(funcion):
    return [funcion(datetime(2026, 12, 30, h, m, 5)) for h in range(8, 24) for m in (2, 32)]


class Reparto(unittest.TestCase):
    def setUp(self):
        for nombre, valor in (("ofertas_de_hoy", lambda: OFERTAS), ("rebajas_menores", lambda p, o: ["C", "D"])):
            m = mock.patch.object(ps, nombre, valor)
            m.start()
            self.addCleanup(m.stop)

    def test_ofertas_seguidas_y_luego_una_de_cada_dos(self):
        salida = dia(lambda t: ps.chollo_de_la_franja(PRODUCTOS, t))
        self.assertEqual(salida[:14], [None] * 3 + ["A", "B", None, "C", None, "D", None, "A", None, "B", None])
        self.assertEqual(set(salida[14:]), {None})

    def test_solo_suena_la_primera_vez(self):
        suenan = dia(lambda t: (a := ps.chollo_de_la_franja(PRODUCTOS, t)) and ps.es_estreno(a, t))
        self.assertEqual(suenan.count(True), 2)


class Resumen(unittest.TestCase):
    def test_hora(self):
        self.assertTrue(on.toca(datetime(2026, 12, 30, 21, 2)))
        self.assertFalse(on.toca(datetime(2026, 12, 30, 21, 32)))
        self.assertFalse(on.toca(datetime(2026, 12, 27, 21, 2)))  # domingo

    def test_con_pocas_rebajas_no_sale(self):
        with mock.patch.object(on, "elegir", lambda: [1, 2]):
            self.assertFalse(on.publicar("", ""))

    def test_el_titular_no_presume_del_pvpr(self):
        with mock.patch.object(ps, "datos_precio", lambda p: {"f": "2026-12-30"}):
            texto = on.construir([(PRODUCTOS[0], 3000, 2000, 33, False), (PRODUCTOS[1], 9000, 3000, 67, True)])
        self.assertIn("hasta un 33 % menos", texto)
        self.assertIn("PVPR", texto)


if __name__ == "__main__":
    unittest.main()
