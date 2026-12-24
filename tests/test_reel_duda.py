"""python3 -m unittest: reel que contesta una duda con una página de la web."""
import sys
import unittest
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
import reel_duda  # noqa: E402
import reel_web  # noqa: E402


class ReelDuda(unittest.TestCase):
    dias = [(date(2026, 12, 20) + timedelta(k)).isoformat() for k in range(60)]

    def test_empieza_el_26_y_nunca_coincide_con_el_de_la_web(self):
        suyos = [d for d in self.dias if reel_duda.toca(d)]
        self.assertEqual(suyos[:4], ["2026-12-26", "2026-12-28", "2026-12-30", "2027-01-01"])
        self.assertFalse([d for d in suyos if reel_web.toca(d)])

    def test_salen_todas_antes_de_repetir(self):
        suyos = [d for d in self.dias if reel_duda.toca(d)]
        self.assertEqual([reel_duda.turno(d) for d in suyos], list(range(len(suyos))))
        n = len(reel_duda.dudas())
        self.assertEqual(len({reel_duda.elegir(d)["slug"] for d in suyos[:n]}), n)

    def test_cada_duda_esta_completa(self):
        for d in reel_duda.dudas():
            self.assertEqual(len(d["lineas"]), 2, d["slug"])
            self.assertTrue(all(len(x) <= 18 for x in d["pantalla"].split("\n")), d["slug"])
            for k in range(1, 5):
                self.assertTrue((reel_duda.DUDAS / "capturas" / f"{d['slug']}-{k}.jpg").exists(), d["slug"])


if __name__ == "__main__":
    unittest.main()
