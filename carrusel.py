#!/usr/bin/env python3
"""Carruseles virales Chollesla (4:5) a partir de ofertas_dia.json + productos.json. Requiere Pillow.

Uso:  py carrusel.py plan.json SALIDA/
plan.json: {"textos": {asin: [nombre, frase, compatibilidad]},            (opcional)
            "carruseles": [{"hora": "11:20", "slug": "top", "grande": "-30%", "gancho": "...",
                            "sub": "...", "titulo": "...", "asins": [...]}]}
Crea SALIDA/<slug>/1.jpg..N.jpg (portada, un producto por pagina y cierre con web + canal) y
SALIDA/textos.json con los textos de Instagram/TikTok y Facebook. Solo usa descuentos de ofertas_dia.json.
"""
import io
import json
import sys
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
W, H = 1080, 1350
NEGRO, BLANCO, ROJO, GRIS, AMARILLO = (14, 14, 16), (255, 255, 255), (227, 6, 19), (150, 150, 156), (255, 214, 10)
FUENTES = Path("C:/Windows/Fonts")
AVISO = "En calidad de Afiliado de Amazon, obtengo ingresos por las compras adscritas que cumplen los requisitos."
TAG_FB = "teslafacebook-21"


def leer(nombre):
    return json.loads((AQUI / nombre).read_text(encoding="utf-8"))


def letra(tam, tipo="negra"):
    return ImageFont.truetype(str(FUENTES / {"titular": "impact.ttf", "negra": "seguibl.ttf",
                                             "normal": "segoeui.ttf", "bold": "segoeuib.ttf"}[tipo]), tam)


def euros(c):
    return f"{c / 100:.2f}".replace(".", ",") + " €"


def partir(d, texto, fuente, ancho):
    lineas, actual = [], ""
    for p in texto.split():
        prueba = f"{actual} {p}".strip()
        if d.textlength(prueba, font=fuente) <= ancho or not actual:
            actual = prueba
        else:
            lineas.append(actual)
            actual = p
    return lineas + [actual]


def bloque(d, texto, y, tam, color=BLANCO, tipo="negra", maximo=3, ancho=940):
    """Texto centrado; reduce la letra hasta que cabe. Devuelve la y siguiente."""
    while True:
        f = letra(tam, tipo)
        lineas = partir(d, texto, f, ancho)
        if (len(lineas) <= maximo and all(d.textlength(x, font=f) <= ancho for x in lineas)) or tam <= 26:
            break
        tam -= 4
    for linea in lineas[:maximo]:
        d.text((W / 2, y), linea, font=f, fill=color, anchor="ma")
        y += int(tam * 1.18)
    return y


def pastilla(d, centro_y, texto, tam, fondo, color=BLANCO, x=W / 2):
    f = letra(tam)
    a = d.textlength(texto, font=f) + tam * 1.4
    d.rounded_rectangle((x - a / 2, centro_y - tam, x + a / 2, centro_y + tam), radius=tam, fill=fondo)
    d.text((x, centro_y), texto, font=f, fill=color, anchor="mm")


def lienzo(n, total, pie="Desliza →"):
    im = Image.new("RGB", (W, H), NEGRO)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 12), fill=ROJO)
    d.rounded_rectangle((40, 42, 380, 142), radius=26, fill=(253, 253, 254))
    lg = Image.open(AQUI / "marca" / "logo-letras.png").convert("RGB")
    lg = lg.resize((300, int(lg.height * 300 / lg.width)))
    im.paste(lg, (60, 92 - lg.height // 2))
    d.text((W - 44, 62), f"{n}/{total}", font=letra(34, "bold"), fill=BLANCO, anchor="ra")
    d.text((W - 44, 108), "#publi", font=letra(26, "normal"), fill=GRIS, anchor="ra")
    d.text((44, H - 46), "chollesla.es", font=letra(36), fill=BLANCO, anchor="ls")
    if pie:
        d.text((W - 44, H - 46), pie, font=letra(36), fill=AMARILLO, anchor="rs")
    return im, d


_fotos = {}


def foto(url, lado):
    if url not in _fotos:
        pet = urllib.request.Request(url.replace("_SL500_", "_SL1200_"), headers={"User-Agent": "Mozilla/5.0"})
        _fotos[url] = Image.open(io.BytesIO(urllib.request.urlopen(pet, timeout=60).read())).convert("RGB")
    im = _fotos[url]
    f = min(lado / im.width, lado / im.height)
    return im.resize((int(im.width * f), int(im.height * f)), Image.LANCZOS)


def tarjeta(im, d, caja, url):
    x0, y0, x1, y1 = caja
    d.rounded_rectangle(caja, radius=36, fill=BLANCO)
    ft = foto(url, min(x1 - x0, y1 - y0) - 40)
    im.paste(ft, ((x0 + x1 - ft.width) // 2, (y0 + y1 - ft.height) // 2))


def portada(c, items, total, fecha):
    im, d = lienzo(1, total)
    y = bloque(d, c["grande"], 190, 250, ROJO, "titular", 1)
    y = bloque(d, c["gancho"].upper(), y + 10, 104, BLANCO, "titular", 3)
    y = bloque(d, c["sub"], y + 16, 40, GRIS, "bold", 2)
    n = min(3, len(items))
    lado = min((1000 - 20 * (n - 1)) // n, 1140 - y)
    x = (W - (lado * n + 20 * (n - 1))) // 2
    for it in items[:n]:
        tarjeta(im, d, (x, y + 30, x + lado, y + 30 + lado), it["img"])
        pastilla(d, y + 30 + lado, f"-{it['pct']}%", 34, ROJO, x=x + lado / 2)
        x += lado + 20
    pastilla(d, 1232, f"PRECIOS DE HOY {fecha} · PUEDEN CAMBIAR", 26, AMARILLO, NEGRO)
    return im


def pagina(it, n, total, fecha, puesto):
    im, d = lienzo(n, total)
    tarjeta(im, d, (140, 170, 940, 810), it["img"])
    d.ellipse((790, 190, 1050, 450), fill=ROJO)
    d.text((920, 320), f"-{it['pct']}%", font=letra(92, "titular"), fill=BLANCO, anchor="mm")
    pastilla(d, 190, f"CHOLLO {puesto}", 30, AMARILLO, NEGRO, x=270)
    y = bloque(d, it["nombre"], 832, 58, BLANCO, "negra", 2, 980)
    bloque(d, it["frase"], y + 2, 34, GRIS, "normal", 2, 960)
    precio, antes = euros(it["ahora"]), ("PVPR " if it["ref"] == "pvpr" else "Antes ") + euros(it["antes"])
    fp, fa = letra(122, "titular"), letra(44, "bold")
    x = (W - d.textlength(precio, font=fp) - 36 - d.textlength(antes, font=fa)) / 2
    d.text((x, 1185), precio, font=fp, fill=AMARILLO, anchor="ls")
    x += d.textlength(precio, font=fp) + 36
    d.text((x, 1185), antes, font=fa, fill=GRIS, anchor="ls")
    d.line((x, 1169, x + d.textlength(antes, font=fa), 1169), fill=ROJO, width=6)
    bloque(d, f"{it['compat']} · Precio del {fecha} en Amazon.es, puede cambiar", 1212, 27, GRIS, "normal", 1, 1000)
    return im


def cierre(total, fecha):
    im, d = lienzo(total, total, "")
    y = bloque(d, "¿NO QUIERES PERDERTE EL PRÓXIMO?", 220, 108, BLANCO, "titular", 2)
    y = bloque(d, "Los chollos de Tesla cambian cada día", y + 20, 42, GRIS, "bold", 2)
    for cabecera, enlace, color in (("1 · Todas las ofertas", "chollesla.es", ROJO),
                                    ("2 · Aviso al móvil (gratis)", "t.me/teslaaccesorios", (34, 139, 214))):
        y += 35
        d.rounded_rectangle((70, y, 1010, y + 220), radius=40, fill=color)
        bloque(d, cabecera, y + 28, 40, BLANCO, "bold", 1, 880)
        bloque(d, enlace, y + 88, 82, BLANCO, "negra", 1, 880)
        y += 220
    bloque(d, "Guarda este post y envíaselo a tu amigo con Tesla", y + 30, 40, AMARILLO, "negra", 2)
    bloque(d, AVISO, 1210, 24, GRIS, "normal", 3, 900)
    return im


def textos(c, items, fecha):
    lista = "\n".join(f"-{i['pct']}% {i['nombre']}: {euros(i['ahora'])}" for i in items)
    ig = (f"{c['titulo']} 👇\n\n{lista}\n\nPrecios de hoy {fecha} en Amazon.es, pueden cambiar.\n"
          f"🔖 Guárdalo y pásalo a otro teslero.\n🌐 chollesla.es · 📢 t.me/teslaaccesorios (enlaces en la bio)\n"
          f"#publi {AVISO}\n#Tesla #AccesoriosTesla #ModelY #Model3 #Chollos")
    enlaces = "\n".join(f"-{i['pct']}% {i['nombre']}: {euros(i['ahora'])}\n"
                        f"https://www.amazon.es/dp/{i['asin']}?tag={TAG_FB}" for i in items)
    fb = (f"{c['titulo']} 👇\n\n{enlaces}\n\n🌐 Más chollos: https://chollesla.es/?utm_source=facebook&utm_medium=social"
          f"&utm_campaign=carrusel&utm_content={c['slug']}\n📢 Telegram: https://t.me/teslaaccesorios\n"
          f"Precios de hoy {fecha}, pueden cambiar. #publi {AVISO}")
    return {"hora": c["hora"], "slug": c["slug"], "titulo": c["titulo"], "ig": ig, "fb": fb, "paginas": len(items) + 2}


def historia(carpeta):
    """Story 1080x1920 a partir de la portada. La Story automatica no admite enlace pulsable: la web va escrita."""
    im = Image.new("RGB", (W, 1920), NEGRO)
    portada_ = Image.open(Path(carpeta) / "1.jpg").convert("RGB")
    im.paste(portada_.crop((0, 160, W, 1262)), (0, 320))  # sin contador ni «Desliza»
    d = ImageDraw.Draw(im)
    bloque(d, "NUEVAS OFERTAS TESLA", 80, 74, AMARILLO, "titular", 1)
    pastilla(d, 1660, "CHOLLESLA.ES", 82, ROJO)
    bloque(d, "Enlace en nuestro perfil", 1760, 42, BLANCO, "negra", 1)
    im.save(Path(carpeta) / "story.jpg", quality=90)


def main(plan, salida):
    plan = json.loads(Path(plan).read_text(encoding="utf-8"))
    salida = Path(salida)
    ofertas = leer("ofertas_dia.json")
    fecha = "/".join(reversed(ofertas["f"].split("-")[1:]))
    por_asin = {o["asin"]: o for o in ofertas["items"]}
    productos = {p["asin"]: p for p in leer("productos.json")}
    imagenes = leer("imagenes_ig.json")
    resumen = []
    for c in plan["carruseles"]:
        items = []
        for asin in c["asins"]:
            p = productos[asin]
            nombre, frase, compat = plan.get("textos", {}).get(asin) or (p["titulo"], p["descripcion"], p["modelos"])
            items.append(dict(por_asin[asin], nombre=nombre, frase=frase, compat=compat, img=imagenes[asin]))
        total = len(items) + 2
        carpeta = salida / c["slug"]
        carpeta.mkdir(parents=True, exist_ok=True)
        paginas = [portada(c, items, total, fecha)]
        paginas += [pagina(it, i + 2, total, fecha, f"{i + 1}/{len(items)}") for i, it in enumerate(items)]
        paginas.append(cierre(total, fecha))
        for i, im in enumerate(paginas, 1):
            im.save(carpeta / f"{i}.jpg", "JPEG", quality=88)
        resumen.append(textos(c, items, fecha))
        print(c["slug"], total, "paginas")
    (salida / "textos.json").write_text(json.dumps(resumen, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main(*sys.argv[1:3])
