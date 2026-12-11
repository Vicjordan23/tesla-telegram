#!/usr/bin/env python3
"""Canal de Telegram en inglés (recuperado el 11/12/2026, solo Amazon). Publica una oferta real del día cada 2 horas.

Lee ofertas_dia.json (si no es de hoy, no publica). Enlaces de Amazon.es en inglés: con las Ganancias Globales,
quien entra desde EE. UU. pasa a Amazon.com y la venta cuenta. El tipo de producto se traduce por palabras clave.

Uso:  python publicar_en.py [--prueba]
"""
import html
import json
import os
import sys

import publicar_siguiente as ps

CANAL = os.environ.get("TELEGRAM_CHAT_EN") or "@TeslaAccessoriesDeals"
TAG = "teslacanal-21"
HORAS = (10, 12, 14, 16, 18, 20, 22)  # hora de Madrid; solo en el disparo de en punto
MARCAS = ("Spigen", "AstroAI", "Wigoo", "VION", "TPARTS", "BASENOR", "TAPTES", "Yeslak", "Jowua", "3W", "Anker", "UGREEN", "Baseus", "ESR")
TIPOS = (  # (palabra en el título español, nombre en inglés); gana la primera que aparezca en esta lista
    ("parasol", "Sunshade"), ("protector de pantalla", "Screen protector"), ("pantalla trasera", "Rear screen accessory"),
    ("alfombrilla de maletero", "Trunk mat"), ("alfombrillas", "Floor mats"), ("alfombrilla de carga", "Wireless charging pad"),
    ("guardabarros", "Mud flaps"), ("funda exterior", "Outdoor car cover"), ("tapones de válvula", "Valve caps"),
    ("organizador", "Storage organizer"), ("bandeja", "Storage tray"), ("soporte de móvil", "Phone mount"),
    ("cable", "Charging cable / accessory"), ("cargador", "Charger"), ("hub", "USB hub"), ("inflador", "Tyre inflator"),
    ("pedales", "Pedal covers"), ("umbral", "Door sill protector"), ("emblema", "Emblem / badge"), ("llavero", "Key holder"),
    ("funda", "Cover"), ("tapacubos", "Wheel covers"), ("rejilla", "Vent cover"), ("amortiguador", "Door dampers"),
    ("deflector", "Air deflector"), ("espejo", "Mirror accessory"), ("cortina", "Privacy shade"), ("colchón", "Camping mattress"),
    ("protector", "Protector"), ("luz", "Lighting accessory"), ("led", "LED accessory"), ("soporte", "Mount / holder"),
)


def tipo_en(titulo):
    t = titulo.lower()
    return next((en for es, en in TIPOS if es in t), "Tesla accessory")


def modelo_en(modelos):
    t = str(modelos).lower()
    y, tres = "model y" in t, "model 3" in t
    if y and not tres:
        return "for Tesla Model Y"
    if tres and not y:
        return "for Tesla Model 3"
    return "for Tesla Model 3 / Y" if y else "for Tesla"


def eur(c):
    return f"€{c / 100:,.2f}"


def construir(oferta, producto):
    titulo = producto.get("titulo", "")
    marca = next((m for m in MARCAS if m.lower() in titulo.lower()), "")
    nombre = f"{tipo_en(titulo)} {modelo_en(producto.get('modelos') or titulo)}" + (f" · {marca}" if marca else "")
    antes = "RRP" if oferta.get("ref") == "pvpr" else "was"
    texto = "\n".join([
        f"⚡ <b>{html.escape(nombre, quote=False)}</b>", "",
        f"🔥 <b>{eur(oferta['ahora'])}</b>  <s>{antes} {eur(oferta['antes'])}</s>  (-{oferta['pct']}%)",
        "📦 Price on Amazon.es today. It may change and can differ in other Amazon stores.",
        "Check that it fits your model and year before ordering.", "",
        "<i>Affiliate link: as an Amazon Associate I earn from qualifying purchases.</i>",
    ])
    return texto, f"https://www.amazon.es/-/en/dp/{oferta['asin']}?tag={TAG}"


def elegir(ofertas, ahora):
    """Una oferta distinta en cada franja, sin guardar estado: de mayor a menor rebaja y avanzando cada día."""
    lista = sorted(ofertas, key=lambda o: (-o["pct"], o["asin"]))
    if not lista:
        return []
    k = ahora.toordinal() * len(HORAS) + sum(1 for h in HORAS if h < ahora.hour)
    return [lista[(k + i) % len(lista)] for i in range(min(5, len(lista)))]


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    prueba = "--prueba" in sys.argv
    ahora = ps.hora_madrid()
    if not prueba and (ahora.hour not in HORAS or ahora.minute >= 30):
        print("Canal en inglés: no toca en esta franja.")
        return
    productos = json.loads((ps.AQUI / "productos.json").read_text(encoding="utf-8"))
    productos = productos if isinstance(productos, list) else list(productos.values())
    por_asin = {p["asin"]: p for p in productos if p.get("asin") and not p.get("pausado")}
    ofertas = [dict(o, asin=a) for a, o in ps.ofertas_de_hoy().items()
               if a in por_asin and o.get("antes", 0) > o.get("ahora", 0)]
    candidatas = [o for o in elegir(ofertas, ahora) if ps.imagen_de(o["asin"])]
    if not candidatas:
        print("Canal en inglés: hoy no hay ofertas con foto. No se publica.")
        return
    o = candidatas[0]
    texto, url = construir(o, por_asin[o["asin"]])
    if prueba:
        print(len(ofertas), "ofertas\n" + texto, "\nBOTON ->", url, "\nFOTO ->", ps.imagen_de(o["asin"]))
        return
    token = os.environ.get("TELEGRAM_BOT_TOKEN") or ps.leer_env().get("TELEGRAM_BOT_TOKEN")
    if not token:
        sys.exit("Falta TELEGRAM_BOT_TOKEN")
    teclado = {"inline_keyboard": [[{"text": "🛒 Buy on Amazon", "url": url}]]}
    r = ps._subir_foto(token, CANAL, ps.imagen_de(o["asin"]), texto, teclado)
    if not r.get("ok"):
        sys.exit(f"Canal en inglés: Telegram no publicó ({r.get('description')})")
    print("Publicado en", CANAL, o["asin"])


if __name__ == "__main__":
    main()
