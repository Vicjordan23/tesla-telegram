#!/usr/bin/env python3
"""Fotos y características oficiales (Creators API) de los productos que mañana/hoy tendrán reel.

Lo ejecuta «Actualizar precios» tras las ofertas del día y escribe fichas_video.json, que leen
reels_dia.py de tesla-telegram y de recetas-telegram (este último por la URL pública).
"""
import json
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta
from pathlib import Path

import buscar_productos as bp
import reels_dia as rd

AQUI = Path(__file__).resolve().parent
PULSADOS = "https://recetasdeairfryer.com/wp-json/raf2/v1/pulsados"
# 17/12/2026 (Vic: hasta 5 artículos al día por web): productos de los que los «Artículos automáticos» quieren la ficha
# completa para escribir su análisis. Los escribe cada repo; aquí solo se leen (públicos).
QUIEREN = ["https://raw.githubusercontent.com/Vicjordan23/teslachollos/main/scripts/fichas-quiero.txt",
           "https://raw.githubusercontent.com/Vicjordan23/recetas-telegram/main/fichas_quiero.txt"]
COLA_RECETAS = "https://raw.githubusercontent.com/Vicjordan23/recetas-telegram/main/reels/cola.json"
RECURSOS = ["itemInfo.title", "itemInfo.features", "images.primary.large", "images.variants.large"]


def ficha(item):
    img = item.get("images") or {}
    urls = [((img.get("primary") or {}).get("large") or {}).get("url")]
    urls += [(v.get("large") or {}).get("url") for v in img.get("variants") or []]
    info = item.get("itemInfo") or {}
    return {"titulo": (info.get("title") or {}).get("displayValue", ""),
            "puntos": (info.get("features") or {}).get("displayValues") or [],
            "fotos": [u for u in urls if u][:8]}


def reels_recetas(hoy, cola, productos, cuantos=15):
    """Candidatos a los 3 reels diarios de Recetas, elegidos como ofertas_extra() de su reels_dia.py: 20 € o más, sin salir en
    14 días y primero freidoras y hornos. 22/12/2026: aquí se pedían los de más descuento, que son otros, y los días que no
    coincidía ninguno (20 y 22/12) Recetas se quedaba sin reels."""
    limite = (datetime.strptime(hoy, "%Y-%m-%d") - timedelta(days=14)).strftime("%Y-%m-%d")
    usados = {e["id"].rsplit("-", 1)[-1] for e in cola if e.get("desde", "") >= limite}
    cat = {p["a"]: p["c"] for p in productos}
    lista = [o["asin"] for o in rd.ofertas("recetas", hoy) if o["ahora"] >= 2000 and o["asin"] not in usados]
    return sorted(lista, key=lambda a: cat.get(a) not in ("freidora", "doble", "horno"))[:cuantos]


def main():
    hoy = rd.ahora_madrid().strftime("%Y-%m-%d")
    asins = []
    for sitio in rd.SITIOS:
        try:
            asins += [o["asin"] for o in rd.ofertas(sitio, hoy)[:rd.CUANTOS + 4]]
        except Exception as e:  # una web sin datos no deja a la otra sin fichas
            print(f"{sitio}: {type(e).__name__}: {e}")
    try:
        with urllib.request.urlopen(COLA_RECETAS, timeout=30) as r:
            asins += reels_recetas(hoy, json.load(r), rd.datos("ofertas_recetas.json")["productos"])
    except Exception as e:
        print(f"::warning::reels de recetas: {type(e).__name__}: {e}")
    try:  # productos en los que han pinchado en la web de recetas: necesitan fotos para su ficha
        with urllib.request.urlopen(PULSADOS, timeout=30) as r:
            asins += [a for a in json.load(r) if re.fullmatch(r"[A-Z0-9]{10}", a)]
    except Exception as e:
        print(f"::warning::pulsados: {type(e).__name__}: {e}")
    pedidas = AQUI / "fichas_pedidas.txt"  # productos sobre los que se va a escribir una review o comparativa
    if pedidas.exists():
        asins += re.findall(r"\bB0[A-Z0-9]{8}\b", pedidas.read_text(encoding="utf-8"))
    for url in QUIEREN:
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                asins += re.findall(r"\bB0[A-Z0-9]{8}\b", r.read().decode("utf-8"))[:20]
        except Exception as e:  # sin la lista no pasa nada: solo hay menos análisis
            print(f"{url.split('/')[4]}: {type(e).__name__}")
    asins = list(dict.fromkeys(asins))
    if not asins:
        sys.exit("No hay productos")
    token, fichas = bp.obtener_token(), {}
    for i in range(0, len(asins), 10):
        cuerpo = {"itemIds": asins[i:i + 10], "partnerTag": bp.TAG, "marketplace": bp.MARKET, "resources": RECURSOS}
        try:
            r = bp.post_json(bp.GET_ITEMS, cuerpo, {"Authorization": f"Bearer {token}", "x-marketplace": bp.MARKET})
        except urllib.error.HTTPError as e:
            print(f"getItems HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:300]}")
            continue
        for item in (r.get("itemsResult") or {}).get("items") or []:
            fichas[item.get("asin")] = ficha(item)
        time.sleep(1.2)
    if not fichas:
        sys.exit("La API no ha devuelto fichas")
    print(f"::notice::pedidos {len(asins)}, recibidos {len(fichas)}")
    print(f"{len(fichas)} fichas; fotos de media: {sum(len(f['fotos']) for f in fichas.values()) / len(fichas):.1f}")
    (AQUI / "fichas_video.json").write_text(json.dumps({"f": hoy, "fichas": fichas}, ensure_ascii=False) + "\n",
                                            encoding="utf-8")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
