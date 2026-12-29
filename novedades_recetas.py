#!/usr/bin/env python3
"""Freidoras de aire y accesorios que hay en Amazon.es, para ver cuáles faltan en recetasdeairfryer.com (25/12/2026, Vic).

Busca con la Creators API (los más nuevos y los mejor valorados) y guarda novedades_recetas.json con título,
características, marca, fecha de salida, puesto en ventas y fotos. Solo informa: no publica ni cambia nada.
Lo lanza a mano el workflow «Novedades de Amazon (Recetas)», que lo deja como artefacto.
Con --seccion busca ollas lentas y heladeras Ninja CREAMi en vez de freidoras.
Con BUSQUEDAS="una cosa; otra cosa" busca solo eso (29/12/2026: productos para las guías que escribe Muse).
"""
import json
import os
import sys
import time
import urllib.error
from pathlib import Path

import buscar_productos as bp
from ofertas_recetas import TAG, producto

RECURSOS = ["itemInfo.title", "itemInfo.features", "itemInfo.byLineInfo", "itemInfo.productInfo",
            "browseNodeInfo.websiteSalesRank", "images.primary.large", "images.variants.large",
            "offersV2.listings.price", "offersV2.listings.availability"]
APARATOS = ["freidora de aire", "freidora de aire doble cesta", "freidora de aire ventana", "freidora sin aceite 2026",
            "freidora de aire cristal", "freidora de aire vapor", "horno freidora de aire", "microondas freidora de aire",
            "air fryer"] + [f"freidora de aire {m}" for m in (
                "Cosori", "Ninja", "Philips", "Cecotec", "Moulinex", "Tefal", "Taurus", "Xiaomi", "Bosch", "Russell Hobbs",
                "Princess", "Ufesa", "Create", "Jata", "Orbegozo", "Solac", "Aigostar", "Instant")]
ACCESORIOS = ["accesorios freidora de aire", "papel freidora de aire", "molde silicona freidora de aire",
              "rejilla freidora de aire", "pulverizador aceite cocina", "termometro cocina inalambrico",
              "accesorios freidora doble cesta", "limpiador freidora de aire", "recipiente cristal freidora de aire",
              "molde pan freidora de aire", "libro recetas freidora de aire 2026"]

SECCION = ["olla lenta", "olla de cocción lenta", "olla de cocción lenta programable", "olla lenta 6 litros", "olla lenta 3 litros",
           "Crock-Pot", "Crockpot digital", "olla lenta Russell Hobbs", "olla lenta Cecotec", "olla lenta Jata",
           "bolsas olla lenta", "libro recetas olla lenta", "Ninja CREAMi", "Ninja CREAMi Deluxe", "Ninja CREAMi Swirl",
           "vasos Ninja CREAMi", "tarrinas Ninja CREAMi Deluxe", "libro recetas Ninja CREAMi", "heladera con compresor",
           "goma xantana", "garras para desmenuzar carne"]


def main():
    token, vistos, fallos = bp.obtener_token(), {}, 0
    propias = [q.strip() for q in os.environ.get("BUSQUEDAS", "").split(";") if q.strip()]
    lista = propias or (SECCION if "--seccion" in sys.argv else APARATOS + ACCESORIOS)
    busquedas = [(q, orden) for q in lista for orden in ("NewestArrivals", "Relevance")]
    for q, orden in busquedas:
        for pagina in (1, 2):
            cuerpo = {"partnerTag": TAG, "marketplace": bp.MARKET, "keywords": q, "searchIndex": "All", "itemCount": 10,
                      "itemPage": pagina, "sortBy": orden, "languagesOfPreference": ["es_ES"], "resources": RECURSOS}
            if orden == "Relevance":
                cuerpo["minReviewsRating"] = 4
            time.sleep(1.1)
            try:
                r = bp.post_json(bp.API, cuerpo, {"Authorization": f"Bearer {token}", "x-marketplace": bp.MARKET})
            except urllib.error.HTTPError as e:
                fallos += 1
                print(f"{q} ({orden}, {pagina}): HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:300]}")
                continue
            items = (r.get("searchResult") or {}).get("items") or []
            for it in items:
                p = producto(it)
                if not p:
                    continue
                info = it.get("itemInfo") or {}
                ficha = vistos.setdefault(p["a"], {
                    **p, "puntos": (info.get("features") or {}).get("displayValues") or [], "linea": info.get("byLineInfo"),
                    "producto": info.get("productInfo"), "ventas": (it.get("browseNodeInfo") or {}).get("websiteSalesRank"),
                    "fotos": [((v or {}).get("large") or {}).get("url") for v in (it.get("images") or {}).get("variants") or []],
                    "sale_en": []})
                ficha["sale_en"].append(f"{q}/{orden}/{pagina}")
            if len(items) < 10:
                break
    if not vistos:
        sys.exit("La API no ha devuelto productos")
    print(f"::notice::{len(vistos)} productos, {fallos} búsquedas con fallo")
    Path("novedades_recetas.json").write_text(json.dumps(list(vistos.values()), ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
