"""Vídeo corto con precio ACTUAL de la web (sin IA, gratis).
Uso: py video_corto.py <oficiales.json de teslachollos> <ID> <nombre> "<titulo>" "<ETIQUETA>"
"""
import json
import sys
from pathlib import Path

import hacer_video as h

web, pid, nombre, titulo, etiqueta = sys.argv[1:6]
c = next(x for x in json.loads(Path(web).read_text(encoding="utf-8")) if x["id"] == pid)
precio = {"p": c["precioTienda"], "d": int(c["desde"]), "f": c["fecha"]}
# El motor pide precios y fotos por ID: se le dan los de la web (el repo es la fuente de precios).
h.leer = lambda archivos: {pid: precio if "precios.json" in archivos else c["foto"]}
h.hacer(pid, nombre, titulo, etiqueta)
final = int(precio["p"] * (1 - h.DTO[c["tienda"]]) + 0.5)
print("precio", h.eur(final), "fecha", c["fecha"], c["tienda"], c["enlace"])
