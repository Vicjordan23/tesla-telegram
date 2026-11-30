#!/usr/bin/env python3
"""Generador de enlaces de afiliado por canal (Amazon.es, Tesla Accesorios).

Uso (desde proyecto/):
  python generar_enlaces.py B0GY6GB73J
  python generar_enlaces.py "https://www.amazon.es/dp/B0GY6GB73J/ref=xyz?th=1"
  python generar_enlaces.py B0GY6GB73J B0FLRDQYV3 --canal tg
  python generar_enlaces.py --catalogo            # todos los activos x todos los canales
  python generar_enlaces.py --catalogo --csv enlaces.csv

Cada canal necesita su ID de seguimiento creado antes en Amazon Afiliados
(Gestionar ID de seguimiento). Hasta que Vic los cree, ponlos en CANALES con
creado=False y el script avisa y usa el ID general.
Formato de salida: https://www.amazon.es/dp/<ASIN>?tag=<ID>   (sin precios).
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

TAG_GENERAL = "teslaaccesorios-21"

# canal -> (ID de seguimiento, creado en Amazon?). Cambiar a True cuando Vic lo cree.
CANALES = {
    "tg": ("teslaaccesorios-tg-21", False),
    "fb": ("teslaaccesorios-fb-21", False),
    "reddit": ("teslaaccesorios-reddit-21", False),
    "foros": ("teslaaccesorios-foros-21", False),
}

AVISO = ("En calidad de Afiliado de Amazon, obtengo ingresos por las compras "
         "adscritas que cumplen los requisitos.")

ASIN_RE = re.compile(r"(?:/dp/|/gp/product/|/exec/obidos/ASIN/)([A-Z0-9]{10})(?:[/?#]|$)")
BARE_RE = re.compile(r"^[A-Z0-9]{10}$")


def extraer_asin(texto):
    t = texto.strip()
    if BARE_RE.match(t.upper()):
        return t.upper()
    m = ASIN_RE.search(t)
    if m:
        return m.group(1)
    raise ValueError(f"No encuentro un ASIN en: {texto!r} (los enlaces cortos amzn.to no se pueden leer; usa el ASIN o la URL larga)")


def tag_de(canal):
    tag, creado = CANALES[canal]
    return (tag if creado else TAG_GENERAL), creado


def enlace(asin, canal):
    tag, _ = tag_de(canal)
    return f"https://www.amazon.es/dp/{asin}?tag={tag}"


def cargar_catalogo():
    ruta = Path(__file__).with_name("productos.json")
    with open(ruta, encoding="utf-8") as f:
        return [p for p in json.load(f) if not p.get("pausado")]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("productos", nargs="*", help="ASIN o URL de amazon.es")
    ap.add_argument("--canal", choices=list(CANALES), action="append", help="limitar a un canal (repetible)")
    ap.add_argument("--catalogo", action="store_true", help="usar todos los productos activos de productos.json")
    ap.add_argument("--csv", help="guardar el resultado en un CSV")
    a = ap.parse_args()

    canales = a.canal or list(CANALES)
    filas = []
    if a.catalogo:
        for p in cargar_catalogo():
            filas.append((p["asin"], p["titulo"]))
    for x in a.productos:
        try:
            filas.append((extraer_asin(x), ""))
        except ValueError as e:
            print(f"ERROR: {e}", file=sys.stderr)
            return 1
    if not filas:
        ap.print_help()
        return 1

    sin_crear = [c for c in canales if not CANALES[c][1]]
    if sin_crear:
        print(f"AVISO: ID aún no creado en Amazon para: {', '.join(sin_crear)}. "
              f"Se usa el ID general {TAG_GENERAL} (no se podrá medir ese canal).\n", file=sys.stderr)

    salida = [(asin, tit, c, tag_de(c)[0], enlace(asin, c)) for asin, tit in filas for c in canales]

    if a.csv:
        with open(a.csv, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["asin", "titulo", "canal", "id_seguimiento", "enlace"])
            w.writerows(salida)
        print(f"Guardado {len(salida)} enlaces en {a.csv}")
    else:
        for asin, tit, c, tag, url in salida:
            print(f"[{c:6}] {asin}  {url}" + (f"   # {tit}" if tit else ""))
    print(f"\nAviso para los textos: {AVISO}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
