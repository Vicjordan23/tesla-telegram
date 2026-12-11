#!/usr/bin/env python3
"""Chollos del dia: los productos con mayor descuento REAL hoy (se ejecuta tras actualizar precios, cada dia a las 9:00).

Solo cuenta lo que da Amazon (precio de referencia y ofertas flash, en stock_amazon.json) o lo que hemos visto nosotros
(bajada de hoy en historial_precios.json). Nada inventado. Escribe ofertas_dia.json:
  {"f": "AAAA-MM-DD", "items": [{asin, ahora, antes, pct, ref: "antes"|"pvpr", flash, fin}]}   (precios en centimos)
"""
import json
from datetime import datetime, timezone
from pathlib import Path

AQUI = Path(__file__).resolve().parent
MIN_PCT, MIN_AHORRO, MAX_PCT, MAXIMO = 10, 200, 70, 24  # mas de 70 % suele ser un precio de referencia inflado


def leer(f, defecto):
    try:
        return json.loads((AQUI / f).read_text(encoding="utf-8"))
    except Exception:
        return defecto


def calcular(productos, precios, stock, historial, hoy, ahora_iso):
    items = (stock.get("items") or {}) if stock.get("f") == hoy else {}
    salida = []
    for p in productos:
        a = p["asin"]
        pr = precios.get(a)
        if p.get("pausado") or not pr or pr.get("f") != hoy:
            continue
        ahora, info, h = pr["p"], items.get(a) or {}, historial.get(a) or {}
        candidatos = []  # (antes, referencia): el precio anterior manda sobre el PVPR
        if h.get("fc") == hoy and h.get("p") == ahora and h.get("ant", 0) > ahora:
            candidatos.append((h["ant"], "antes"))
        ref = info.get("ref") or {}
        if ref.get("p", 0) > ahora:
            candidatos.append((ref["p"], "pvpr" if ref.get("t") == "LIST_PRICE" else "antes"))
        if not candidatos:
            continue
        antes, tipo = sorted(candidatos, key=lambda c: (c[1] != "antes", -c[0]))[0]
        pct = round((antes - ahora) * 100 / antes)
        if pct < MIN_PCT or pct > MAX_PCT or antes - ahora < MIN_AHORRO:
            continue
        deal = info.get("deal") or {}
        fin = deal.get("endTime") or ""
        flash = "flash" in (deal.get("badge") or "").lower() and fin > ahora_iso
        salida.append({"asin": a, "ahora": ahora, "antes": antes, "pct": pct, "ref": tipo, "flash": flash, "fin": fin if flash else ""})
    # primero los descuentos frente a un precio anterior real, despues los de PVPR; dentro, el mayor porcentaje
    salida.sort(key=lambda o: (o["ref"] != "antes" and not o["flash"], -o["pct"], -(o["antes"] - o["ahora"]), o["asin"]))
    vistos, final = set(), []
    for o in salida:  # sin variantes casi iguales (mismo comienzo de titulo)
        clave = next(p["titulo"][:25].lower() for p in productos if p["asin"] == o["asin"])
        if clave not in vistos:
            vistos.add(clave)
            final.append(o)
    return final[:MAXIMO]


def main():
    ahora = datetime.now(timezone.utc)
    hoy = ahora.strftime("%Y-%m-%d")
    lista = calcular(leer("productos.json", []), leer("precios.json", {}), leer("stock_amazon.json", {}),
                     leer("historial_precios.json", {}), hoy, ahora.strftime("%Y-%m-%dT%H:%M:%SZ"))
    (AQUI / "ofertas_dia.json").write_text(json.dumps({"f": hoy, "items": lista}, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(f"Chollos del dia {hoy}: {len(lista)}")
    for o in lista[:10]:
        print(f"  {o['asin']} -{o['pct']} % {o['antes'] / 100:.2f} -> {o['ahora'] / 100:.2f} ({o['ref']}{', flash' if o['flash'] else ''})")


if __name__ == "__main__":
    main()
