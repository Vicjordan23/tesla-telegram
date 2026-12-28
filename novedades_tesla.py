#!/usr/bin/env python3
"""Accesorios Tesla que hay en Amazon.es por versión del coche, para ver qué le falta a chollesla.es (28/12/2026, Vic).

Busca cada tipo de accesorio para cada versión (también Standard y las anteriores a Highland y Juniper, que el
buscador semanal no cubre) y lee la ficha entera de lo que ya está en el catálogo. Guarda novedades_tesla.json.
Solo informa: no publica ni cambia nada. Lo lanza a mano «Novedades de Amazon (Tesla)», que lo deja como artefacto.
"""
import json
import sys
import time
from pathlib import Path

import buscar_productos as bp

RECURSOS = ["itemInfo.title", "itemInfo.features", "itemInfo.byLineInfo", "itemInfo.productInfo", "itemInfo.technicalInfo",
            "browseNodeInfo.websiteSalesRank", "images.primary.large", "offersV2.listings.price", "offersV2.listings.availability"]
VERSIONES = ["model y juniper", "model 3 highland", "model y standard 2026", "model 3 standard 2026", "model y 2022", "model 3 2021"]
TIPOS = ["alfombrillas", "alfombrilla maletero", "alfombrilla frunk", "protector pantalla", "funda asiento", "parasol techo",
         "parasol parabrisas", "organizador consola", "organizador maletero", "tapacubos", "aleron", "guardabarros",
         "barras techo", "soporte movil", "luz ambiental", "protector umbral", "cubre maletero", "colchon", "nevera",
         "escobillas limpiaparabrisas", "filtro habitaculo hepa", "pedales", "funda volante", "volante yoke",
         "pantalla trasera", "pantalla cuadro instrumentos", "hub usb", "palanca intermitentes", "difusor trasero",
         "protector respaldo asiento", "funda reposabrazos", "cortinas camping", "cadenas nieve", "bola remolque",
         "funda exterior coche", "tuercas llantas", "red maletero", "altavoz subwoofer", "frunk electrico"]
SUELTAS = ["tesla funda perro", "tesla cojin lumbar", "tesla silla bebe protector", "tesla usb dashcam ssd", "tesla compresor",
           "tesla almohadilla gato elevacion", "tesla kit reparacion pinchazos", "tesla llavero tarjeta", "tesla cable tipo 2",
           "tesla cargador portatil tipo 2", "tesla adaptador ccs", "tesla adaptador v2l", "tesla soporte wall connector",
           "tesla vinilo", "tesla ppf", "tesla marco matricula", "tesla emblema", "tesla papelera", "tesla mosquitera",
           "tesla cofre techo", "tesla portabicicletas", "tesla portaesquis", "tesla limpiador asientos", "tesla carplay inalambrico",
           "tesla mando juego", "tesla mesa volante", "tesla ganchos asiento", "tesla bateria 12v", "tesla ambientador"]


def ficha(it):
    info = it.get("itemInfo") or {}
    return {"asin": it.get("asin"), "titulo": bp.titulo_de(it), "precio": bp.precio_de(it), "foto": bp.foto_de(it),
            "puntos": (info.get("features") or {}).get("displayValues") or [], "linea": info.get("byLineInfo"),
            "producto": info.get("productInfo"), "tecnica": info.get("technicalInfo"),
            "ventas": (it.get("browseNodeInfo") or {}).get("websiteSalesRank"), "sale_en": []}


def main():
    token, vistos, inicio = bp.obtener_token(), {}, time.time()
    propios = [p["asin"] for p in json.loads((bp.AQUI / "productos.json").read_text(encoding="utf-8"))]
    for i in range(0, len(propios), 10):
        r = bp.pedir(token, bp.GET_ITEMS, {"itemIds": propios[i:i + 10], "partnerTag": bp.TAG, "marketplace": bp.MARKET,
                                           "languagesOfPreference": ["es_ES"], "resources": RECURSOS})
        for it in (r.get("itemsResult") or {}).get("items") or []:
            vistos[it["asin"]] = {**ficha(it), "catalogo": True}
    busquedas = [(f"tesla {v} {t}", estrellas) for t in TIPOS for v in VERSIONES for estrellas in (4, 0)]
    busquedas += [(q, estrellas) for q in SUELTAS for estrellas in (4, 0)]
    for q, estrellas in busquedas:
        if time.time() - inicio > 25 * 60:
            print(f"::warning::Se acabó el tiempo en «{q}»")
            break
        r = bp.pedir(token, bp.API, {"partnerTag": bp.TAG, "marketplace": bp.MARKET, "keywords": q, "searchIndex": "All",
                                     "itemCount": 10, "sortBy": "Relevance", "languagesOfPreference": ["es_ES"], "resources": RECURSOS,
                                     **({"minReviewsRating": estrellas} if estrellas else {})})
        for it in (r.get("searchResult") or {}).get("items") or []:
            vistos.setdefault(it["asin"], ficha(it))["sale_en"].append(f"{q}/{estrellas}")
    if not vistos:
        sys.exit("La API no ha devuelto productos")
    print(f"::notice::{len(vistos)} productos")
    Path("novedades_tesla.json").write_text(json.dumps(list(vistos.values()), ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
