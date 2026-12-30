#!/usr/bin/env python3
"""Pins de Pinterest de chollesla.es, sin API ni programas de pago (30/12/2026, vic). Mismo sistema que chollobrico.

Pinterest publica solo lo que encuentra en un canal RSS de una web reclamada. Este script coge los consejos de
https://chollesla.es/pines.json (apps/web/src/lib/pines.ts de teslachollos), dibuja AL_DIA láminas nuevas (1000 x 1500) y las añade al canal
de su tablero. El workflow «Pins de Pinterest» lo sube a la rama «pines» y apps/web/pinterest.mjs (teslachollos) lo sirve en la web:

    https://chollesla.es/pinterest/trucos.xml   (y uno por cada tablero de TABLEROS)

Las láminas son solo texto: nada de fotos de Amazon ni precios. hechos.json, en la misma rama, guarda qué día salió cada una.

Uso: python3 pines.py CARPETA [pines.json]   (el segundo, para probar con un archivo; sin él se lee de la web)
"""
import html
import json
import sys
import urllib.request
from datetime import datetime
from email.utils import format_datetime
from itertools import zip_longest
from pathlib import Path
from zoneinfo import ZoneInfo

from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
WEB = "https://chollesla.es"
IMAGENES = "https://raw.githubusercontent.com/Vicjordan23/tesla-telegram/pines/"
FUENTE = AQUI / "fabrica" / "motor" / "fuentes" / "Montserrat-VF.ttf"
LOGO = AQUI / "marca" / "icono-192.png"
MADRID = ZoneInfo("Europe/Madrid")
AL_DIA = 3
EN_CANAL = 100
CANAL = " Las rebajas del día en accesorios para Tesla, en Telegram: t.me/chollesla"

# canal -> (nombre del tablero en Pinterest, rótulo de la lámina, color de la cabecera)
TABLEROS = {
    "trucos": ("Tesla: trucos y cómo se hace", "Trucos para tu Tesla", "#16202e"),
    "carga": ("Tesla: carga, batería y autonomía", "Carga y batería", "#0c4a3e"),
    "averias": ("Tesla: avisos y problemas", "Avisos y problemas", "#4a1313"),
    "comparar": ("Qué Tesla elegir: medidas y comparativas", "Qué Tesla elegir", "#0b2a4a"),
    "accesorios": ("Accesorios Tesla: cómo elegir", "Accesorios", "#3b1f55"),
}
ACENTO, TINTA = "#d31a20", "#16202e"


def elegir(todos, hechos):
    """Los pins de hoy, alternando tableros. El primer día, uno por tablero: Pinterest no deja conectar un canal vacío."""
    quedan = [p for p in todos if p["id"] not in hechos]
    con_pin = {p["tablero"] for p in todos if p["id"] in hechos}
    estrenos = [next(p for p in quedan if p["tablero"] == t) for t in TABLEROS
                if t not in con_pin and any(p["tablero"] == t for p in quedan)]
    # Cada día empieza por el tablero con menos láminas puestas, en proporción a las que tiene.
    parte = {t: sum(p["id"] in hechos for p in todos if p["tablero"] == t) / max(1, sum(p["tablero"] == t for p in todos)) for t in TABLEROS}
    turnos = zip_longest(*([p for p in quedan if p["tablero"] == t] for t in sorted(TABLEROS, key=parte.get)))
    orden = {p["id"]: p for p in [*estrenos, *(p for turno in turnos for p in turno if p)]}
    return list(orden.values())[:max(AL_DIA, len(estrenos))]


def letra(tamano, peso):
    f = ImageFont.truetype(str(FUENTE), tamano)
    f.set_variation_by_axes([peso])
    return f


def lineas(d, texto, fuente, ancho):
    salida, actual = [], ""
    for palabra in texto.split():
        prueba = f"{actual} {palabra}".strip()
        if actual and d.textlength(prueba, font=fuente) > ancho:
            salida.append(actual)
            actual = palabra
        else:
            actual = prueba
    return [*salida, actual]


def imagen(pin):
    """Lámina de 1000 x 1500: cabecera de color con el título y los puntos numerados debajo."""
    ANCHO, ALTO, M, PIE = 1000, 1500, 64, 120
    _, rotulo, color = TABLEROS[pin["tablero"]]
    lienzo = Image.new("RGB", (ANCHO, ALTO), "#ffffff")
    d = ImageDraw.Draw(lienzo)

    for tam in range(84, 47, -4):
        f = letra(tam, 800)
        titulo = lineas(d, pin["titulo"], f, ANCHO - 2 * M)
        if len(titulo) <= 4 and max(d.textlength(t, font=f) for t in titulo) <= ANCHO - 2 * M:
            break
    paso = round(tam * 1.14)
    # Línea opcional bajo el título: «Paso a paso», «Cara a cara»… Si no cabe en dos líneas, no va.
    f_sub = letra(36, 600)
    sub = lineas(d, pin["sub"], f_sub, ANCHO - 2 * M) if pin.get("sub") else []
    sub = sub if len(sub) <= 2 else []
    cabecera = 64 + 40 + 30 + paso * len(titulo) + (14 + 46 * len(sub) if sub else 0) + 56
    d.rectangle((0, 0, ANCHO, cabecera), fill=color)
    d.rectangle((0, cabecera, ANCHO, cabecera + 10), fill=ACENTO)
    d.text((M, 60), rotulo.upper(), font=letra(32, 700), fill="#ff9ea1")
    y = 64 + 40 + 30
    for t in titulo:
        d.text((M, y), t, font=f, fill="white")
        y += paso
    for n, t in enumerate(sub):
        d.text((M, y + 14 + 46 * n), t, font=f_sub, fill="#ff9ea1")

    # Los puntos: la letra más grande que quepa, repartidos por el hueco.
    hueco, x = ALTO - PIE - cabecera - 10, M + 84
    # En el móvil la lámina se ve pequeña: si con 5 puntos la letra baja de 32, se quedan los 4 primeros, y si no, 3.
    for puntos, tam in [*((pin["puntos"], t) for t in range(42, 31, -2)), *((pin["puntos"][:4], t) for t in range(42, 27, -2)), *((pin["puntos"][:3], t) for t in range(42, 23, -2))]:
        fuerte, normal, salto = letra(tam, 800), letra(tam - 2, 500), round(tam * 1.3)
        bloques = [([] if not a else lineas(d, a, fuerte, ANCHO - M - x), lineas(d, b, normal, ANCHO - M - x)) for a, b in puntos]
        altos = [salto * (len(a) + len(b)) for a, b in bloques]
        if sum(altos) + 34 * (len(altos) + 1) <= hueco:
            break
    else:
        raise ValueError("el texto no cabe")
    aire = min(90, (hueco - sum(altos)) // (len(altos) + 1))
    y = cabecera + 10 + (hueco - sum(altos) - aire * (len(altos) - 1)) // 2
    for n, ((a, b), alto) in enumerate(zip(bloques, altos), 1):
        d.ellipse((M, y - 2, M + 56, y + 54), fill=ACENTO)
        d.text((M + 28, y + 26), str(n), font=letra(32, 800), fill="white", anchor="mm")
        for t in a:
            d.text((x, y), t, font=fuerte, fill=color)
            y += salto
        for t in b:
            d.text((x, y), t, font=normal, fill=TINTA)
            y += salto
        y += aire

    d.rectangle((0, ALTO - PIE, ANCHO, ALTO), fill="#f1f4f8")
    logo = Image.open(LOGO).convert("RGBA").resize((76, 76), Image.LANCZOS)
    lienzo.paste(logo, (M, ALTO - PIE + 22), logo)
    d.text((M + 96, ALTO - PIE // 2), "chollesla.es", font=letra(38, 800), fill=color, anchor="lm")
    d.text((ANCHO - M, ALTO - PIE // 2), "Rebajas: t.me/chollesla", font=letra(28, 600), fill=TINTA, anchor="rm")
    return lienzo


def canal(tablero, piezas):
    """RSS 2.0 de un tablero. piezas: [(pin, día, bytes)], de la más reciente a la más antigua."""
    e = lambda t: html.escape(t, quote=True)
    nombre = TABLEROS[tablero][0]
    items = []
    for p, dia, bytes_ in piezas:
        enlace = f"{WEB}{p['ruta']}?utm_source=pinterest&utm_medium=social&utm_campaign=pin-{p['id']}"
        cuando = format_datetime(datetime.fromisoformat(dia).replace(hour=9, tzinfo=MADRID))
        items.append(
            f"<item><title>{e(p['titulo'][:100])}</title><link>{e(enlace)}</link><guid isPermaLink=\"false\">pin-{p['id']}</guid>"
            f"<pubDate>{cuando}</pubDate><description>{e(p['texto'][:400].rstrip() + CANAL)}</description>"
            f"<enclosure url=\"{IMAGENES}{p['id']}.jpg\" length=\"{bytes_}\" type=\"image/jpeg\"/></item>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel>'
            f"<title>{e(nombre)}</title><link>{WEB}/</link><description>{e(nombre)}: consejos de chollesla.es</description>"
            "<language>es</language>\n" + "\n".join(items) + "\n</channel></rss>\n")


def main():
    carpeta = Path(sys.argv[1])
    carpeta.mkdir(parents=True, exist_ok=True)
    estado = carpeta / "hechos.json"
    if len(sys.argv) > 2:
        todos = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    else:
        with urllib.request.urlopen(urllib.request.Request(f"{WEB}/pines.json", headers={"User-Agent": "Mozilla/5.0 (pines)"}), timeout=60) as r:
            todos = json.load(r)
    if len(todos) < 20:
        sys.exit(f"Solo {len(todos)} pins: la web no ha respondido bien, no se toca nada.")
    hechos = json.loads(estado.read_text(encoding="utf-8")) if estado.exists() else {}
    hoy = datetime.now(MADRID).date().isoformat()
    if hoy not in hechos.values():
        hechos |= {p["id"]: hoy for p in elegir(todos, hechos)}

    vivas = set()
    for tablero in TABLEROS:
        suyos = sorted(((p, hechos[p["id"]]) for p in todos if p["tablero"] == tablero and p["id"] in hechos), key=lambda x: x[1], reverse=True)
        piezas = []
        for p, dia in suyos[:EN_CANAL]:
            archivo = carpeta / f"{p['id']}.jpg"
            if not archivo.exists():
                try:
                    imagen(p).save(archivo, quality=90)
                except Exception as fallo:  # una lámina que falla no para las demás
                    print(f"::warning::{p['id']}: {fallo}")
                    continue
            vivas.add(archivo.name)
            piezas.append((p, dia, archivo.stat().st_size))
        (carpeta / f"{tablero}.xml").write_text(canal(tablero, piezas), encoding="utf-8")
        print(f"{TABLEROS[tablero][0]}: {len(piezas)} pins")
    for viejo in carpeta.glob("*.jpg"):
        if viejo.name not in vivas:
            viejo.unlink()
    estado.write_text(json.dumps(hechos, ensure_ascii=False, indent=0, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{len(hechos)} de {len(todos)} con pin.")


if __name__ == "__main__":
    main()
