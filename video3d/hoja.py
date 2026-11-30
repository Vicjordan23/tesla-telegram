"""Hoja de contactos de las fotos de revisión. Uso: py hoja.py <carpeta_build> [columnas]"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

build = Path(sys.argv[1])
cols = int(sys.argv[2]) if len(sys.argv) > 2 else 6
fotos = sorted((build / "fotos").glob("f*.jpg"))
a, h = 360, 640
por_hoja = cols * 2
for n in range(0, len(fotos), por_hoja):
    grupo = fotos[n:n + por_hoja]
    hoja = Image.new("RGB", (cols * (a + 6), 2 * (h + 6)), "#ff00ff")
    for i, f in enumerate(grupo):
        im = Image.open(f).resize((a, h), Image.LANCZOS)
        ImageDraw.Draw(im).text((8, 8), str(n + i + 1), fill="white")
        hoja.paste(im, ((i % cols) * (a + 6), (i // cols) * (h + 6)))
    hoja.save(build / ("hoja%d.jpg" % (n // por_hoja + 1)), quality=88)
    print(build / ("hoja%d.jpg" % (n // por_hoja + 1)))
