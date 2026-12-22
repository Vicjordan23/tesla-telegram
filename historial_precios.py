#!/usr/bin/env python3
"""Fecha de alta de cada producto, para el titular «Novedad». NO guarda precios.

Hasta el 22/12/2026 guardaba tambien el precio anterior. Las politicas de Amazon Afiliados prohiben el seguimiento de precios,
asi que las rebajas salen solo del precio de referencia que da Amazon (stock_amazon.json). No volver a guardar precios aqui.

Se ejecuta despues de actualizar_precios_web.py (workflow "Actualizar precios") y escribe historial_precios.json:
  {"_inicio": "AAAA-MM-DD", asin: {"alta": "AAAA-MM-DD"} o {} si ya estaba cuando empezo el registro}

Uso:  python historial_precios.py [--hoy AAAA-MM-DD] [--prueba]
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SALIDA = "historial_precios.json"


def aplicar(hist, ids, hoy):
    """Devuelve (registro nuevo, altas): apunta los productos nuevos y quita los precios que quedaran de antes."""
    nuevo = {k: v if k == "_inicio" else {c: v[c] for c in ("alta",) if c in v} for k, v in hist.items()}
    altas = [i for i in ids if i not in nuevo]
    for i in altas:
        nuevo[i] = {"alta": hoy} if "_inicio" in hist else {}
    nuevo.setdefault("_inicio", hoy)
    return nuevo, len(altas)


def main():
    args = sys.argv[1:]
    hoy = args[args.index("--hoy") + 1] if "--hoy" in args else datetime.now(timezone.utc).strftime("%Y-%m-%d")
    f = AQUI / SALIDA
    hist = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    precios = json.loads((AQUI / "precios.json").read_text(encoding="utf-8"))
    hist, altas = aplicar(hist, precios, hoy)
    print(f"Registro de altas: {len(hist) - 1} productos, {altas} nuevos hoy")
    if "--prueba" in args:
        print("Modo prueba: no se escribe nada.")
        return
    f.write_text(json.dumps(hist, ensure_ascii=False, separators=(",", ":"), sort_keys=True), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
