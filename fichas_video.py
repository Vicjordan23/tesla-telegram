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
from pathlib import Path

import buscar_productos as bp
import reels_dia as rd

AQUI = Path(__file__).resolve().parent
PULSADOS = "https://recetasdeairfryer.com/wp-json/raf2/v1/pulsados"
# 17/12/2026 (Vic: hasta 5 artículos al día por web): productos de los que los «Artículos automáticos» quieren la ficha
# completa para escribir su análisis. Los escribe cada repo; aquí solo se leen (públicos).
QUIEREN = ["https://raw.githubusercontent.com/Vicjordan23/teslachollos/main/scripts/fichas-quiero.txt",
           "https://raw.githubusercontent.com/Vicjordan23/recetas-telegram/main/fichas_quiero.txt"]
RECURSOS = ["itemInfo.title", "itemInfo.features", "images.primary.large", "images.variants.large"]


def ficha(item):
    img = item.get("images") or {}
    urls = [((img.get("primary") or {}).get("large") or {}).get("url")]
    urls += [(v.get("large") or {}).get("url") for v in img.get("variants") or []]
    info = item.get("itemInfo") or {}
    return {"titulo": (info.get("title") or {}).get("displayValue", ""),
            "puntos": (info.get("features") or {}).get("displayValues") or [],
            "fotos": [u for u in urls if u][:8]}


def main():
    hoy = rd.ahora_madrid().strftime("%Y-%m-%d")
    asins = []
    for sitio in rd.SITIOS:
        try:
            asins += [o["asin"] for o in rd.ofertas(sitio, hoy)[:rd.CUANTOS + 4]]
        except Exception as e:  # una web sin datos no deja a la otra sin fichas
            print(f"{sitio}: {type(e).__name__}: {e}")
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
