#!/usr/bin/env python3
"""Actualiza precios.json y stock_amazon.json con la Creators API de Amazon (solo Amazon desde el 11/12/2026).
Se ejecuta cada dia a las 9:00 (cron-job.org -> workflow «Actualizar precios»).
Uso: python actualizar_precios_web.py [--aplicar]   (sin --aplicar solo informa)
"""
import datetime
import json
import os
import sys
import time
import urllib.error
from pathlib import Path

AQUI = Path(__file__).resolve().parent
HOY = datetime.date.today().isoformat()
MAX_DIAS = 10  # sin precio nuevo en este tiempo (agotado, retirado...) se le quita y los publicadores lo saltan


# Disponibilidad y ofertas flash de Amazon (08/12/2026): {ASIN: {"t": tipo, "m": mensaje, "deal": {...}}}.
# Solo datos que da la propia API de Amazon: la web los usa para avisos reales («quedan pocas», «oferta flash»).
STOCK_AMAZON = {}
NO_DISPONIBLE = ("OUT_OF_STOCK", "UNAVAILABLE")


def precios_amazon(asins):
    """{ASIN: (precio, precio)} con la Creators API (getItems). {} si no hay credenciales o la API no da precio."""
    if not (os.environ.get("CREATORS_API_CREDENTIAL_ID") and os.environ.get("CREATORS_API_CREDENTIAL_SECRET")):
        print("  Amazon: faltan los secretos de la Creators API; se omite.")
        return {}
    import buscar_productos as bp  # reutiliza token y llamadas
    token = bp.obtener_token()
    out, muestra = {}, True
    for i in range(0, len(asins), 10):
        lote = asins[i:i + 10]
        recursos = ["offersV2.listings.price", "offersV2.listings.availability", "offersV2.listings.dealDetails"]
        cuerpo = {"itemIds": lote, "partnerTag": bp.TAG, "marketplace": bp.MARKET, "resources": recursos}
        try:
            try:
                r = bp.post_json(bp.GET_ITEMS, cuerpo, {"Authorization": f"Bearer {token}", "x-marketplace": bp.MARKET})
            except urllib.error.HTTPError as e:
                if e.code != 400:
                    raise
                cuerpo["resources"] = recursos[:2]  # por si la API no admite dealDetails: precio y stock igualmente
                r = bp.post_json(bp.GET_ITEMS, cuerpo, {"Authorization": f"Bearer {token}", "x-marketplace": bp.MARKET})
        except urllib.error.HTTPError as e:
            print(f"  Amazon getItems HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:300]}")
            time.sleep(2)
            continue
        time.sleep(1.2)
        for it in (r.get("itemsResult") or {}).get("items") or []:
            ofertas = it.get("offersV2") or {}
            listings = ofertas.get("listings", []) if isinstance(ofertas, dict) else ofertas
            if muestra and listings:
                print("  Amazon muestra de listing:", json.dumps(listings[0])[:400])
                muestra = False
            for o in listings:
                if not isinstance(o, dict):
                    continue
                disp = o.get("availability") or {}
                if disp.get("type") in NO_DISPONIBLE:
                    continue
                info = {k: v for k, v in (("t", disp.get("type")), ("m", disp.get("message")), ("max", disp.get("maxOrderQuantity"))) if v}
                precio = o.get("price") or {}
                base = precio.get("savingBasis") or {}
                antes = (base.get("money") or {}).get("amount")
                if isinstance(antes, (int, float)) and antes > 0:  # precio de referencia que muestra Amazon (para los chollos del dia)
                    info["ref"] = {"p": round(float(antes) * 100), "t": base.get("savingBasisType", "")}
                if o.get("dealDetails"):
                    info["deal"] = o["dealDetails"]
                if info:
                    STOCK_AMAZON[it.get("asin")] = info
                money = (o.get("price") or {}).get("money") or {}
                amount = money.get("amount")
                if isinstance(amount, (int, float)) and amount > 0 and money.get("currency", "EUR") == "EUR":
                    c = round(float(amount) * 100)
                    out[it.get("asin")] = (c, c)
                    break
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    aplicar = "--aplicar" in sys.argv or os.environ.get("APLICAR", "").lower() in ("1", "true", "yes")
    productos = json.loads((AQUI / "productos.json").read_text(encoding="utf-8"))
    activos = [p["asin"] for p in productos if not p.get("pausado")]
    precios = json.loads((AQUI / "precios.json").read_text(encoding="utf-8"))
    tabla = precios_amazon(activos)
    cambios, ok = 0, 0
    for a in activos:
        if a not in tabla:
            continue
        ok += 1
        c = tabla[a][0]
        cambios += bool(precios.get(a) and precios[a]["p"] != c)
        precios[a] = {"p": c, "d": 0, "f": HOY}
    print(f"Con precio nuevo: {ok} de {len(activos)} | cambiados: {cambios} | sin actualizar: {len(activos) - ok}")
    if ok < 0.5 * len(activos):
        sys.exit("AVISO: la API ha dado menos de la mitad de los precios; no se toca nada.")
    limite = (datetime.date.today() - datetime.timedelta(days=MAX_DIAS)).isoformat()
    caducados = [a for a in activos if a in precios and precios[a]["f"] < limite]
    for a in caducados:
        del precios[a]
    print(f"Precios caducados (mas de {MAX_DIAS} dias): {len(caducados)}")
    if not aplicar:
        print("Modo prueba (sin --aplicar): no se escribe nada.")
        return
    (AQUI / "precios.json").write_text(json.dumps(precios, ensure_ascii=False), encoding="utf-8", newline="\n")
    if STOCK_AMAZON:
        (AQUI / "stock_amazon.json").write_text(json.dumps({"f": HOY, "items": STOCK_AMAZON}, ensure_ascii=False), encoding="utf-8", newline="\n")
    print("precios.json y stock_amazon.json escritos.")


if __name__ == "__main__":
    main()
