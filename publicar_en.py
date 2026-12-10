#!/usr/bin/env python3
"""Canal de Telegram en inglés (10/12/2026). Publica una oferta por franja de 30 min con enlace de afiliado.

Solo tiendas con envío a EE. UU. y afiliación mundial comprobadas: Tesery, Hansshow y Jowua. Nada de Amazon.es
ni AliExpress (enlaces generados para España). Lee catalogo_en.json (título, precio en USD y foto), que escribe
actualizar_precios_web.py, así que al publicar no se pide nada a las tiendas.

Uso:  python publicar_en.py [--prueba]
Si el canal aún no existe o el bot no es administrador, avisa y termina sin error.
"""
import html
import json
import os
import random
import sys
import time

import publicar_siguiente as ps

CANAL = os.environ.get("TELEGRAM_CHAT_EN") or "@TeslaAccessoriesDeals"
WEB = "https://chollesla.es/en?utm_source=telegram&utm_medium=social&utm_campaign=en"
TURNO = ("tesery", "hansshow", "tesery", "hansshow", "jowua")
NOMBRES = {"tesery": "Tesery", "hansshow": "Hansshow", "jowua": "Jowua"}
ENLACES = {  # cada tienda con SU enlace de afiliado, nunca mezclar
    "tesery": "https://www.tesery.com/products/{h}?ref=AccesoriosTesla&utm_medium=affiliate&utm_source=goaffpro",
    "hansshow": "https://www.hansshow.com/products/{h}?bg_ref=nBeGMuizu9",
    "jowua": "https://www.jowua-life.com/products/{h}?ghref=5866:1343863&discount=accesoriostesla",
}


def dolares(centimos):
    return f"${centimos / 100:,.2f}"


def candidatos(catalogo, franja, intentos=5):
    """Los productos de la franja: primero el que toca y, si falla, los siguientes de la misma tienda."""
    turno = [t for t in TURNO if any(p["tienda"] == t for p in catalogo.values())]
    if not turno:
        return []
    pos = franja % len(turno)
    tienda = turno[pos]
    lista = sorted(a for a, p in catalogo.items() if p["tienda"] == tienda)
    random.Random(2026).shuffle(lista)
    k = (franja // len(turno)) * turno.count(tienda) + turno[:pos].count(tienda)
    return [catalogo[lista[(k + i) % len(lista)]] for i in range(min(intentos, len(lista)))]


def construir(p):
    tienda = p["tienda"]
    descuento = ps.DESCUENTOS.get(tienda, 0)
    final = round(p["p"] * (1 - descuento))
    desde = "from " if p.get("d") else ""
    lineas = [f"⚡ <b>{html.escape(p['t'][:200], quote=False)}</b>", ""]
    if descuento:
        lineas.append(f"<s>{dolares(p['p'])}</s> ➜ <b>{desde}{dolares(final)}</b> with code <code>{ps.CODIGOS[tienda]}</code> ({round(descuento * 100)}% off)")
    else:
        lineas.append(f"<b>{desde}{dolares(final)}</b>")
    lineas += [
        f"🏬 {NOMBRES[tienda]} · ships to the US",
        "Check that it matches your model and year before ordering.",
        "",
        "<i>Affiliate link: I may earn a commission at no extra cost to you.</i>",
    ]
    return "\n".join(lineas), ENLACES[tienda].format(h=p["h"])


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    prueba = "--prueba" in sys.argv
    ruta = ps.AQUI / "catalogo_en.json"
    if not ruta.exists():
        print("Aún no hay catalogo_en.json (lo crea el workflow «Actualizar precios»). No se publica.")
        return
    lista = candidatos(json.loads(ruta.read_text(encoding="utf-8")), int(time.time() // 1800))
    if prueba:
        for p in lista[:1]:
            texto, url = construir(p)
            print(texto, "\nBOTON ->", url, "\nFOTO ->", p["img"])
        return
    token = os.environ.get("TELEGRAM_BOT_TOKEN") or ps.leer_env().get("TELEGRAM_BOT_TOKEN")
    if not token:
        sys.exit("Falta TELEGRAM_BOT_TOKEN")
    error = "sin productos"
    for p in lista:
        texto, url = construir(p)
        teclado = {"inline_keyboard": [
            [{"text": f"🛒 Buy at {NOMBRES[p['tienda']]}", "url": url}],
            [{"text": "🔥 Buying guides: chollesla.es", "url": WEB}],
        ]}
        try:
            res = ps._subir_foto(token, CANAL, p["img"], texto, teclado, silencio=True)
        except Exception as e:  # foto caída o corte de red: probar con el siguiente
            error = f"{type(e).__name__} {e}"
            continue
        if res.get("ok"):
            print("Publicado:", p["h"])
            return
        error = res.get("description", "")
        if "chat not found" in error.lower() or res.get("error_code") == 403:
            print(f"El canal {CANAL} aún no está listo ({error}). Créalo y añade el bot como administrador.")
            return
    sys.exit(f"No se pudo publicar en {CANAL}: {error}")


if __name__ == "__main__":
    main()
