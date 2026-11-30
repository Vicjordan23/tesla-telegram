"""Vídeos verticales de productos de Amazon con fotos y clips PROPIOS, música propia y pie fijo (web + Telegram).

Uso: py video_amazon.py            -> todas las carpetas de videos/amazon_fotos que tengan material
     py video_amazon.py 02_maletero
Admite .jpg .jpeg .png .webp .mp4 .mov. Sale videos/<carpeta>_musica.mp4 y videos/<carpeta>.txt (textos por red).
"""
import json
import subprocess
import sys
from datetime import date
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageOps

import hacer_video as h
import musica_propia
import video_estilo2 as v2

W, H, FPS = h.W, h.H, 30
AQUI = Path(__file__).parent
ORIGEN = AQUI / "videos" / "amazon_fotos"
FOTOS = {".jpg", ".jpeg", ".png", ".webp"}
CLIPS = {".mp4", ".mov"}
SEG_FOTO, SEG_CLIP = 2.4, 4.0
HUECO = (30, 430, W - 30, 1205)  # zona de la foto, entre el título y el precio
PRODUCTOS = {
    "01_alfombrillas": "B0FG6QY4NP", "02_maletero": "B0F2SDBMYK", "03_parasol_techo": "B0GL33V2XB",
    "04_pantalla": "B0GY6GB73J", "05_organizador_consola": "B0D5M2GVDK", "06_soporte_movil": "B0FLRDQYV3",
    "07_bajo_pantalla": "B0D7N5CB6X", "08_guardabarros": "B0DZX8CFQQ", "09_cargador": "B0CQP99M9F",
    "10_hub_usb": "B0CR5WQY5D", "11_fundas_asiento": "B0CB38TFHH", "12_inflador": "B0C1YKQYQ9",
}
TAGS = {"YouTube": "teslaweb-21", "TikTok": "teslaaccesorios-21", "Instagram": "teslainstagram-21",
        "Facebook": "teslafacebook-21", "Pinterest": "teslapinterest-21"}
AVISO = "En calidad de Afiliado de Amazon, obtengo ingresos por las compras adscritas que cumplen los requisitos."
CANAL, WEB = "t.me/teslaaccesorios", "chollesla.es"


def rotulo(titulo, precio, dia):
    """Capa fija: título arriba, precio y, siempre, web y canal abajo (dentro de la zona segura 9:16)."""
    c = h.capa()
    d = ImageDraw.Draw(c)
    d.rectangle((0, 170, W, 420), fill=(0, 0, 0, 140))
    v2.texto_centrado(d, 215, titulo, h.fuente(66, "Bold"))
    if precio:
        txt, letra = f"{h.eur(precio)} en Amazon · {dia}", h.fuente(44, "Bold")
        ancho = int(d.textlength(txt, font=letra)) + 80
        x = (W - ancho) // 2
        d.rounded_rectangle((x, 1230, x + ancho, 1314), 40, fill=h.ROJO)
        d.text((x + 40, 1247), txt, font=letra, fill=h.BLANCO)
    d.rectangle((0, 1360, W, 1540), fill=(0, 0, 0, 175))
    v2.texto_centrado(d, 1378, WEB, h.fuente(62, "Bold"))
    v2.texto_centrado(d, 1462, f"Telegram: {CANAL}", h.fuente(46, "SemiBold"), (42, 171, 238))
    return c


def cuadros(archivo):
    """Fotogramas 1080x1920 de una foto (zoom lento) o de un clip (recortado para llenar)."""
    if archivo.suffix.lower() in FOTOS:
        foto = ImageOps.exif_transpose(Image.open(archivo)).convert("RGB")
        fondo = v2.cubrir(foto, W, H).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.35))
        ancho, alto = HUECO[2] - HUECO[0], HUECO[3] - HUECO[1]
        # La foto entera, sin recortar el producto, con un zoom lento.
        escala = min(ancho / foto.width, alto / foto.height)
        total = round(FPS * SEG_FOTO)
        for i in range(total):
            z = escala * (0.94 + 0.06 * i / total)
            g = foto.resize((int(foto.width * z), int(foto.height * z)), Image.BICUBIC)
            c = fondo.copy()
            c.paste(g, ((W - g.width) // 2, HUECO[1] + (alto - g.height) // 2))
            yield c
        return
    cmd = [h.FFMPEG, "-loglevel", "error", "-t", str(SEG_CLIP), "-i", str(archivo), "-an",
           "-vf", f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    pr = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    for b in iter(lambda: pr.stdout.read(W * H * 3), b""):
        if len(b) == W * H * 3:
            yield Image.frombytes("RGB", (W, H), b)
    if pr.wait() != 0:
        sys.exit(f"ffmpeg no pudo leer {archivo}")


def textos(p, precio, dia):
    asin, titulo, modelos = p["asin"], p["titulo"], p.get("modelos", "")
    base = f"{titulo} para Tesla ({modelos})."
    euros = f"{h.eur(precio)} en Amazon (precio del {dia}, puede cambiar)." if precio else ""
    etiquetas = "#Tesla #AccesoriosTesla #ModelY #Model3 #publi"
    salida = []
    for red, tag in TAGS.items():
        compra = f"https://www.amazon.es/dp/{asin}?tag={tag}"
        if red in ("YouTube", "Pinterest"):
            cuerpo = f"{base}\n{euros}\nComprar: {compra}\nMás ofertas: https://{WEB} y https://{CANAL}"
        else:  # En estas redes los enlaces del texto no se pueden pulsar (o gastan cupo en Facebook).
            cuerpo = f"{base}\n{euros}\nMás ofertas en {WEB} y {CANAL} (enlaces en la bio)."
        salida.append(f"## {red}\nTITULO: {titulo[:90]}\n{cuerpo}\n{AVISO}\n{etiquetas}\nENLACE: {compra}\n")
    return "\n".join(salida)


def hacer(nombre, productos, precios, dia):
    material = sorted(a for a in (ORIGEN / nombre).iterdir() if a.suffix.lower() in FOTOS | CLIPS)
    if not material:
        return False
    p = dict(productos[PRODUCTOS[nombre]])
    extra = ORIGEN / "titulos_video.json"
    if extra.exists():
        p.update(json.loads(extra.read_text(encoding="utf-8")).get(nombre, {}))
    precio = precios.get(p["asin"], {}).get("p")
    capa = rotulo(p["titulo"], precio, dia)
    salida = h.OUT / f"{nombre}.mp4"
    cmd = [h.FFMPEG, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(salida)]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = 0
    # Mínimo unos 8 s: con poco material se repite.
    while n < FPS * 8:
        for archivo in material:
            for cuadro in cuadros(archivo):
                c = cuadro.convert("RGBA")
                c.alpha_composite(capa)
                pr.stdin.write(c.convert("RGB").tobytes())
                n += 1
        if not n:
            sys.exit(f"Sin fotogramas en {nombre}")
    pr.stdin.close()
    if pr.wait() != 0:
        sys.exit("ffmpeg falló")
    musica_propia.main(salida)
    (h.OUT / f"{nombre}.txt").write_text(textos(p, precio, dia), encoding="utf-8")
    return True


def main(nombres):
    lee = lambda f: json.loads((AQUI / f).read_text(encoding="utf-8"))
    productos = {p["asin"]: p for p in lee("productos.json")}
    precios = lee("precios.json")
    dia = date.today().strftime("%d/%m")
    # Precios leídos en la ficha de Amazon al preparar los vídeos (mandan sobre los del catálogo).
    hoy = ORIGEN / "precios_video.json"
    if hoy.exists():
        datos = json.loads(hoy.read_text(encoding="utf-8"))
        precios.update({a: {"p": p} for a, p in datos["precios"].items()})
        dia = datos["fecha"][8:10] + "/" + datos["fecha"][5:7]
    for nombre in nombres or sorted(PRODUCTOS):
        print(nombre, "OK" if hacer(nombre, productos, precios, dia) else "sin material")


if __name__ == "__main__":
    main(sys.argv[1:])
