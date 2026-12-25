import io
import sys
from pathlib import Path

import pytest

Image = pytest.importorskip("PIL.Image")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import marca  # noqa: E402


def foto(ancho, alto, color=(20, 60, 200)):
    b = io.BytesIO()
    Image.new("RGB", (ancho, alto), color).save(b, "PNG")
    return b.getvalue()


@pytest.mark.parametrize("medidas", [(500, 500), (200, 500), (500, 120), (40, 3000), (3000, 40)])
def test_telegram_siempre_horizontal_con_logo_y_foto_entera(medidas):
    im = Image.open(io.BytesIO(marca.con_logo_telegram(foto(*medidas))))
    assert im.size == (1280, 1024)
    azul = [(x, y) for x in range(0, 1280, 4) for y in range(0, 1024, 4) if im.getpixel((x, y))[2] > 150 and im.getpixel((x, y))[0] < 90]
    rojo = [y for x in range(0, 1280, 4) for y in range(0, 1024, 4) if im.getpixel((x, y))[0] > 180 and im.getpixel((x, y))[2] < 90]
    assert azul and rojo
    assert max(y for _, y in azul) < min(rojo)  # el producto no pisa el logo
    assert max(rojo) < 1024 * 0.97  # el logo no toca el borde de abajo


def test_foto_en_blanco_o_corrupta_no_rompe():
    assert Image.open(io.BytesIO(marca.con_logo_telegram(foto(500, 500, (255, 255, 255))))).size == (1280, 1024)
    assert marca.con_logo_telegram(b"no es una foto") == b"no es una foto"
