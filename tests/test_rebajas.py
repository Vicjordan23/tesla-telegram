"""Las rebajas salen solo del precio de referencia de Amazon, nunca de un historial propio."""
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import historial_precios  # noqa: E402
import ofertas_dia  # noqa: E402
import publicar_siguiente as ps  # noqa: E402

HOY = "2026-12-22"
P = {"asin": "B000000001", "titulo": "Alfombrillas"}
PR = {"tienda": "amazon", "p": 2000, "final": 2000, "dto": 0, "desde": False, "f": HOY}


def stock(ref, f=HOY):
    return {"f": f, "items": {"B000000001": {"ref": ref} if ref else {}}}


class Rebajas(unittest.TestCase):
    def baja(self, s, hoy=HOY, pr=PR):
        with mock.patch.object(ps, "_json", lambda n: s if n == "stock_amazon.json" else {"B000000001": {"ant": 9000, "p": 2000, "fc": HOY, "fant": HOY}}):
            return ps.bajada_real(P, pr, hoy)

    def test_precio_anterior_de_amazon(self):
        self.assertEqual(self.baja(stock({"p": 2500, "t": "WAS_PRICE"})), {"antes": 2500, "ahora": 2000, "pct": 20})

    def test_sin_referencia_no_hay_bajada_aunque_haya_historial(self):
        self.assertIsNone(self.baja(stock(None)))

    def test_no_cuentan_pvpr_datos_viejos_ni_rebajas_minimas(self):
        self.assertIsNone(self.baja(stock({"p": 2500, "t": "LIST_PRICE"})))
        self.assertIsNone(self.baja(stock({"p": 2500, "t": "WAS_PRICE"}, "2026-12-21")))
        self.assertIsNone(self.baja(stock({"p": 2500, "t": "WAS_PRICE"}), "2026-12-24"))
        self.assertIsNone(self.baja(stock({"p": 2050, "t": "WAS_PRICE"})))

    def test_chollos_del_dia(self):
        def calc(ref):
            return ofertas_dia.calcular([P], {"B000000001": {"p": 2000, "f": HOY}}, stock(ref), HOY, HOY + "T08:00:00Z")
        self.assertEqual(calc(None), [])
        self.assertEqual([(o["antes"], o["ref"]) for o in calc({"p": 2500, "t": "WAS_PRICE"})], [(2500, "antes")])
        self.assertEqual([(o["antes"], o["ref"]) for o in calc({"p": 2500, "t": "LIST_PRICE"})], [(2500, "pvpr")])

    def test_el_registro_no_guarda_precios(self):
        viejo = {"_inicio": "2026-11-16", "A": {"p": 1, "ant": 2, "fc": HOY}, "B": {"p": 1, "alta": "2026-12-15"}}
        nuevo, altas = historial_precios.aplicar(viejo, ["A", "B", "C"], HOY)
        self.assertEqual(nuevo, {"_inicio": "2026-11-16", "A": {}, "B": {"alta": "2026-12-15"}, "C": {"alta": HOY}})
        self.assertEqual(altas, 1)


if __name__ == "__main__":
    unittest.main()
