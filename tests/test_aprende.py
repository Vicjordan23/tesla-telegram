import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import aprende  # noqa: E402
import metricas_meta  # noqa: E402

AHORA = datetime(2027, 1, 10, tzinfo=timezone.utc)


def datos(vistas, dias=5):
    cola, rend = [], {}
    for f, vs in vistas.items():
        for i, v in enumerate(vs):
            cola.append({"id": f"{f}{i}", "gancho": {"formula": f}})
            rend[f"{f}{i}"] = {"fecha": (AHORA - timedelta(days=dias)).isoformat(), "facebook": v, "instagram": 0}
    return cola, rend


def test_la_formula_con_mas_vistas_suma():
    p = aprende.puntos(*datos({"pregunta": [300] * 5, "llamada": [100] * 6}), AHORA)
    assert p["pregunta"] > 0 >= p["llamada"]


def test_con_pocos_videos_o_recientes_no_cambia_nada():
    assert aprende.puntos(*datos({"pregunta": [300] * 4}), AHORA) == {}
    assert aprende.puntos(*datos({"pregunta": [300] * 6}, dias=1), AHORA) == {}
    assert aprende.puntos([], {}, AHORA) == {}


def test_premiar_no_rompe_con_datos_raros():
    assert aprende.premiar(None, {"pregunta": 1}) is None
    r = aprende.premiar([{"formula": "Pregunta", "nota": 6}, "x", {"nota": 1}], {"pregunta": 1.5})
    assert r == [{"formula": "Pregunta", "nota": 7.5}, "x", {"nota": 1}]


def test_apuntar_guarda_la_cifra_mas_alta(tmp_path):
    ruta = tmp_path / "r.json"
    aprende.apuntar([("a", "facebook", "2027-01-01T00:00:00+00:00", 50)], ruta)
    aprende.apuntar([("a", "facebook", "2027-01-01T00:00:00+00:00", 40), ("a", "instagram", "2027-01-01T00:00:00+00:00", 7)], ruta)
    assert json.loads(ruta.read_text())["a"] == {"fecha": "2027-01-01T00:00:00+00:00", "facebook": 50, "instagram": 7}


def test_filas_por_reel(monkeypatch):
    monkeypatch.setattr(metricas_meta, "POR_REEL", {"9": 12})
    pub = {"dia-1": {"facebook": {"id": "9", "fecha": "2027-01-01 12:00 UTC"}, "instagram": {"id": "8"}}, "x": None}
    assert metricas_meta.filas_por_reel(pub) == [("dia-1", "facebook", "2027-01-01T12:00:00+00:00", 12)]
