import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import fichas_video as fv


class ReelsRecetas(unittest.TestCase):
    def test_pide_las_fichas_de_los_reels_que_de_verdad_se_van_a_hacer(self):
        ofertas = [{"asin": a, "ahora": precio} for a, precio in
                   (("BARATO", 900), ("MOLDE", 2500), ("USADO", 9000), ("FREIDORA", 8000), ("ANTIGUO", 7000))]
        productos = [{"a": "MOLDE", "c": "molde"}, {"a": "FREIDORA", "c": "freidora"}, {"a": "ANTIGUO", "c": "horno"}]
        cola = [{"id": "extra-2026-12-15-1-USADO", "desde": "2026-12-15 19:00"},
                {"id": "extra-2026-12-01-1-ANTIGUO", "desde": "2026-12-01 19:00"}]
        with mock.patch.object(fv.rd, "ofertas", lambda sitio, hoy: ofertas):
            self.assertEqual(fv.reels_recetas("2026-12-22", cola, productos), ["FREIDORA", "ANTIGUO", "MOLDE"])


if __name__ == "__main__":
    unittest.main()
