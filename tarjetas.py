#!/usr/bin/env python3
"""Genera un carrusel de 4 tarjetas (1080x1350, PNG) por producto con Pillow, sin fotos de Amazon.

Uso:  python tarjetas.py B0GKJZGGWZ [otro_asin ...]   (sin argumentos: la franja actual, como Telegram)
Salida: tarjetas/<ASIN>_1.png ... _4.png
Tarjetas: 1 titulo, 2 compatibilidad, 3 lo que dicen los compradores, 4 donde conseguirlo.
"""
import json
import random
import sys
import textwrap
import time
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
SALIDA = AQUI / "tarjetas"
W, H = 1080, 1350
FONDO, ROJO, BLANCO, GRIS = (16, 17, 20), (227, 25, 55), (255, 255, 255), (170, 172, 180)
NEGRITA = ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
NORMAL = ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]


def fuente(lista, tam):
    for f in lista:
        try:
            return ImageFont.truetype(f, tam)
        except OSError:
            continue
    return ImageFont.load_default()


def sin_emoji(t):
    return "".join(c for c in t if ord(c) < 0x2000 or ord(c) in (0x2026, 0x20AC)).strip()


EMOJI = ["C:/Windows/Fonts/seguiemj.ttf", "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"]
ROJO2, OSCURO = (255, 70, 60), (24, 6, 10)


def degradado(c1, c2):
    img = Image.new("RGB", (W, H), c1)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    return img


def base(num, total=4, c1=(200, 16, 46), c2=OSCURO):
    img = degradado(c1, c2)
    d = ImageDraw.Draw(img)
    d.text((72, 64), "ACCESORIOS TESLA ESPAÑA", font=fuente(NEGRITA, 34), fill=BLANCO)
    d.text((W - 72, 64), f"{num}/{total}", font=fuente(NORMAL, 34), fill=(255, 210, 210), anchor="ra")
    d.rectangle([72, H - 120, W - 72, H - 118], fill=(255, 140, 140))
    d.text((72, H - 95), "t.me/teslaaccesorios", font=fuente(NORMAL, 32), fill=(255, 225, 225))
    return img, d


def pastilla(d, x, y, texto, tam=38, fondo=BLANCO, color=(190, 12, 40)):
    f = fuente(NEGRITA, tam)
    w = int(d.textlength(texto, font=f))
    d.rounded_rectangle([x, y, x + w + 56, y + tam + 36], radius=(tam + 36) // 2, fill=fondo)
    d.text((x + 28, y + 16), texto, font=f, fill=color)
    return y + tam + 36


def emoji_grande(img, simbolo, y, tam=109):
    for ruta in EMOJI:
        try:
            f = ImageFont.truetype(ruta, tam)
            capa = Image.new("RGBA", (tam * 3, tam * 3), (0, 0, 0, 0))
            ImageDraw.Draw(capa).text((tam // 2, tam // 2), simbolo, font=f, embedded_color=True)
            capa = capa.crop(capa.getbbox()).resize((300, 300), Image.LANCZOS)
            img.paste(capa, (72, y), capa)
            return
        except Exception:
            continue


def bloque(d, texto, y, tam, color, ancho_car, negrita=True, interlinea=1.25, x=72):
    f = fuente(NEGRITA if negrita else NORMAL, tam)
    for linea in textwrap.wrap(texto, ancho_car) or [""]:
        d.text((x, y), linea, font=f, fill=color)
        y += int(tam * interlinea)
    return y


def generar(p, opinion):
    SALIDA.mkdir(exist_ok=True)
    titulo, modelos, desc = sin_emoji(p["titulo"]), sin_emoji(p["modelos"]), sin_emoji(p["descripcion"])
    imagenes = []

    img, d = base(1)
    pastilla(d, 72, 150, "MUY BIEN VALORADO EN AMAZON")
    emoji_grande(img, p.get("emoji", "🚗"), 300)
    y = bloque(d, titulo, 740, 78, BLANCO, 19, interlinea=1.12)
    pastilla(d, 72, y + 30, "Para: " + modelos[:34], tam=32, fondo=(255, 225, 225))
    imagenes.append(img)

    img, d = base(2, c1=(25, 30, 60))
    d.text((72, 330), "COMPATIBLE CON", font=fuente(NEGRITA, 48), fill=(255, 120, 110))
    y = bloque(d, modelos, 430, 84, BLANCO, 18, interlinea=1.2)
    bloque(d, desc, y + 50, 40, (210, 215, 235), 38, negrita=False)
    imagenes.append(img)

    img, d = base(3, c1=(220, 40, 40))
    d.text((72, 330), "LO QUE DICEN LOS COMPRADORES", font=fuente(NEGRITA, 44), fill=BLANCO)
    d.rounded_rectangle([72, 410, 232, 440], radius=15, fill=(255, 215, 90))
    if opinion:
        bloque(d, opinion.replace("Los compradores", "Compradores"), 500, 46, BLANCO, 34, negrita=False, interlinea=1.4)
        d.text((72, H - 190), "Resumen de las opiniones de Amazon.es", font=fuente(NORMAL, 30), fill=(255, 215, 215))
    else:
        bloque(d, desc, 540, 50, BLANCO, 30, negrita=False, interlinea=1.4)
    imagenes.append(img)

    img, d = base(4, c1=(14, 14, 18), c2=(200, 16, 46))
    d.text((72, 330), "DÓNDE CONSEGUIRLO", font=fuente(NEGRITA, 48), fill=(255, 120, 110))
    y = bloque(d, "Enlace directo a Amazon.es en el canal de Telegram", 430, 70, BLANCO, 22, interlinea=1.2)
    pastilla(d, 72, y + 50, "t.me/teslaaccesorios", tam=54)
    bloque(d, "Enlace de afiliado de Amazon: a ti no te cuesta nada más.", y + 220, 34, (255, 225, 225), 52, negrita=False)
    imagenes.append(img)

    salida = []
    for i, im in enumerate(imagenes, 1):
        r = SALIDA / f"{p['asin']}_{i}.jpg"
        im.convert("RGB").save(r, quality=92)  # Instagram solo acepta JPEG
        salida.append(r)
    return salida


def main():
    productos = [p for p in json.loads((AQUI / "productos.json").read_text(encoding="utf-8")) if not p.get("pausado")]
    try:
        ops = json.loads((AQUI / "opiniones.json").read_text(encoding="utf-8"))
    except Exception:
        ops = {}
    asins = sys.argv[1:]
    if asins == ["--todas"]:
        asins = [p["asin"] for p in productos]
    elif not asins:
        orden = sorted(p["asin"] for p in productos)
        random.Random(2026).shuffle(orden)
        asins = [orden[int(time.time() // 1800) % len(orden)]]
    for a in asins:
        p = next(x for x in productos if x["asin"] == a)
        for r in generar(p, ops.get(a, "")):
            print(r)


if __name__ == "__main__":
    main()
