#!/usr/bin/env python3
"""Precios del dia para recetasdeairfryer.com, con la Creators API de Amazon (la misma de Tesla).

Lee recetas_asins.json (productos enlazados en la web, de mas a menos usado) y escribe
ofertas_recetas.json, que la web descarga sola. Los enlaces (y su tag) los pone la web.
"""
import datetime
import json
import re
import sys
import time
import urllib.error
from pathlib import Path
from zoneinfo import ZoneInfo

import buscar_productos as bp

AQUI = Path(__file__).resolve().parent
TAG = "freidoras002-21"
RECURSOS = ["itemInfo.title", "images.primary.large", "images.variants.large", "offersV2.listings.price",
            "offersV2.listings.availability"]
ACCESORIO = (r"accesorio|\bpapel\b|\bmoldes?\b|rejilla|pinzas|pulverizador|term[oó]metro|silicona|pinchos|"
             r"brochetas|forro|bandeja|aceitero|spray|b[aá]scula|guantes?\b|\bkit\b|para freidora")
DOBLE = r"compartimento doble|doble (cesta|caj[oó]n)|dos (cestas|cajones)|2 (cestas|cajones)|\bdual\b"


def tipo(titulo, asin=""):
    t = titulo.lower()
    if re.search(r"robot (de )?cocina", t):
        return "otro"
    # Los libros en papel tienen por codigo su ISBN (empieza por numero).
    if asin[:1].isdigit() or (re.search(r"\b(libro|recetario)\b|mis (mejores )?recetas", t)
                              and not re.search(r"\d ?(l|w)\b", t)):
        return "libro"
    if re.search(r"\baccesorios?\b|accessory", t[:45]):
        return "accesorio"
    # Si el titulo empieza por la freidora (con o sin marca), es el aparato aunque cite accesorios.
    m = re.match(r"\s*(\S+\s+){0,3}?(freidora|air ?fryer)", t)
    if m and not re.search(ACCESORIO, t[:m.end()]):
        return "doble" if re.search(DOBLE, t) else "freidora"
    if re.search(ACCESORIO, t):
        return "accesorio"
    if re.search(r"\bhorno\b", t):
        return "horno"
    if re.search(r"freidora|air ?fryer", t):
        return "doble" if re.search(DOBLE, t) else "freidora"
    return "otro"


def producto(item):
    """Ficha corta de un item de la API, o None si hoy no tiene precio y disponibilidad."""
    titulo = (((item.get("itemInfo") or {}).get("title") or {}).get("displayValue") or "").strip()
    img = ((((item.get("images") or {}).get("primary") or {}).get("large") or {}).get("url") or "")
    ofertas = item.get("offersV2") or {}
    for o in (ofertas.get("listings", []) if isinstance(ofertas, dict) else ofertas):
        if (o.get("availability") or {}).get("type") in ("OUT_OF_STOCK", "UNAVAILABLE"):
            continue
        precio = o.get("price") or {}
        money = precio.get("money") or {}
        p = money.get("amount")
        if not (titulo and img and isinstance(p, (int, float)) and p > 0 and money.get("currency", "EUR") == "EUR"):
            continue
        base = precio.get("savingBasis") or {}
        antes = (base.get("money") or {}).get("amount")
        antes = antes if isinstance(antes, (int, float)) and antes > p else 0
        return {"a": item.get("asin"), "t": titulo, "img": img, "p": round(p * 100),
                "antes": round(antes * 100), "d": int((antes - p) * 100 / antes) if antes else 0,
                "c": tipo(titulo, item.get("asin") or ""),
                **({"pvpr": True} if antes and base.get("savingBasisType") == "LIST_PRICE" else {})}  # rebaja sobre el precio recomendado
    return None


def fotos_de(item):
    """Direcciones de hasta 4 fotos (la principal primero), tenga o no precio. La web las usa 24 horas y no guarda copias."""
    im = item.get("images") or {}
    urls = [((x or {}).get("large") or {}).get("url") for x in [im.get("primary"), *(im.get("variants") or [])]]
    return list(dict.fromkeys(u for u in urls if u))[:4]


def leer(asins):
    """(productos con precio, {asin: fotos} de todos los que devuelve la API)."""
    token, out, fotos = bp.obtener_token(), [], {}
    for i in range(0, len(asins), 10):
        cuerpo = {"itemIds": asins[i:i + 10], "partnerTag": TAG, "marketplace": bp.MARKET, "resources": RECURSOS}
        try:
            r = bp.post_json(bp.GET_ITEMS, cuerpo, {"Authorization": f"Bearer {token}", "x-marketplace": bp.MARKET})
        except urllib.error.HTTPError as e:
            print(f"  getItems HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:200]}")
            time.sleep(3)
            continue
        items = (r.get("itemsResult") or {}).get("items") or []
        out += [x for x in map(producto, items) if x]
        fotos.update({i["asin"]: f for i in items if i.get("asin") and (f := fotos_de(i))})
        time.sleep(1.2)
    return out, fotos


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    asins = json.loads((AQUI / "recetas_asins.json").read_text(encoding="utf-8"))
    # Hora de inicio: la web la enseña junto a los precios (lo pide Amazon) y ninguno es más viejo que ella.
    inicio = datetime.datetime.now(ZoneInfo("Europe/Madrid"))
    productos, fotos = leer(asins)
    print(f"Con precio hoy: {len(productos)} de {len(asins)}")
    if len(productos) < 0.3 * len(asins):
        sys.exit("AVISO: muy pocos precios; no se toca ofertas_recetas.json.")
    salida = {"f": inicio.date().isoformat(), "h": f"{inicio.hour}:{inicio.minute:02d}", "productos": productos, "fotos": fotos}
    (AQUI / "ofertas_recetas.json").write_text(json.dumps(salida, ensure_ascii=False), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
