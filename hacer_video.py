#!/usr/bin/env python3
"""Clip vertical 1080x1920 (8 s) con la FOTO REAL del producto. Sin IA. Estilo: ver ../estilo_videos.md
Zoom suave por fotograma, textos con entrada escalonada, precio final grande, codigo de descuento y canal.
Requiere: pip install --user imageio-ffmpeg pillow.   Uso: py hacer_video.py
"""
import io, json, subprocess, sys, urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import imageio_ffmpeg

PROY = Path(__file__).resolve().parent
OUT = PROY / "videos"
OUT.mkdir(exist_ok=True)
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
DTO = {"amazon": 0.0, "jowua": 0.05, "hansshow": 0.20, "tesery": 0.05}
COD = {"jowua": "ACCESORIOSTESLA", "hansshow": "VICTOR", "tesery": "ACCESORIOSTESLA"}
W, H, FPS, DUR = 1080, 1920, 25, 8
ROJO, BLANCO, GRIS = (227, 25, 55), (255, 255, 255), (150, 156, 168)
MARGEN = 70
CARD = (MARGEN, 520, W - MARGEN, 1130)  # x0,y0,x1,y1 de la tarjeta de foto


def fuente(sz, peso="Bold"):
    try:
        f = ImageFont.truetype(r"C:\Windows\Fonts\bahnschrift.ttf", sz)
        f.set_variation_by_name(peso)
        return f
    except Exception:
        return ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf" if peso in ("Bold", "SemiBold") else r"C:\Windows\Fonts\segoeui.ttf", sz)


def eur(c):
    return f"{c // 100:,}".replace(",", ".") + f",{c % 100:02d} €"


def cargar(pid):
    for n in ("productos_jowua.json", "productos_hansshow.json", "productos_tesery.json"):
        for p in json.loads((PROY / n).read_text(encoding="utf-8")):
            if p["asin"] == pid:
                return p
    sys.exit("no existe " + pid)


def leer(archivos):
    d = {}
    for n in archivos:
        try:
            d.update(json.loads((PROY / n).read_text(encoding="utf-8")))
        except Exception:
            pass
    return d


def espaciado(dr, xy, txt, f, color, sp=4):
    x, y = xy
    for ch in txt:
        dr.text((x, y), ch, font=f, fill=color)
        x += dr.textlength(ch, font=f) + sp


def lineas(dr, txt, f, ancho):
    out, act = [], ""
    for w in txt.split():
        prueba = (act + " " + w).strip()
        if dr.textlength(prueba, font=f) <= ancho:
            act = prueba
        else:
            out.append(act); act = w
    return out + [act]


def capa():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def fondo_base():
    img = Image.new("RGB", (W, H))
    px = ImageDraw.Draw(img)
    for y in range(H):
        k = y / H
        px.line([(0, y), (W, y)], fill=(int(16 - 10 * k), int(17 - 11 * k), int(21 - 14 * k)))
    sombra = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sombra).rounded_rectangle((CARD[0], CARD[1] + 24, CARD[2], CARD[3] + 24), 40, fill=170)
    sombra = sombra.filter(ImageFilter.GaussianBlur(36))
    img.paste((0, 0, 0), mask=sombra)
    return img


def preparar_foto(foto):
    """Contenido de la tarjeta a doble resolucion: fondo desenfocado + producto entero (sin recortar)."""
    cw, ch = (CARD[2] - CARD[0]) * 2, (CARD[3] - CARD[1]) * 2
    s = max(cw / foto.width, ch / foto.height)
    fb = foto.resize((int(foto.width * s) + 1, int(foto.height * s) + 1), Image.LANCZOS)
    fb = fb.crop(((fb.width - cw) // 2, (fb.height - ch) // 2, (fb.width + cw) // 2, (fb.height + ch) // 2))
    fb = fb.filter(ImageFilter.GaussianBlur(50)).point(lambda v: int(v * 0.55))
    s = min(cw * 0.94 / foto.width, ch * 0.94 / foto.height)
    f = foto.resize((int(foto.width * s), int(foto.height * s)), Image.LANCZOS)
    fb.paste(f, ((cw - f.width) // 2, (ch - f.height) // 2))
    return fb


def textos(p, precio, etiqueta, titulo):
    """Devuelve [(instante_de_entrada, capa_RGBA)]"""
    t = p.get("tienda", "amazon")
    res = []
    c = capa(); d = ImageDraw.Draw(c)
    d.rectangle((MARGEN, 274, MARGEN + 8, 304), fill=ROJO)
    espaciado(d, (MARGEN + 26, 272), etiqueta, fuente(30, "SemiBold"), GRIS, 4)
    res.append((0.2, c))
    c = capa(); d = ImageDraw.Draw(c)
    ft = fuente(70, "SemiBold")
    y = 322
    for l in lineas(d, titulo, ft, W - 2 * MARGEN)[:2]:
        d.text((MARGEN, y), l, font=ft, fill=BLANCO); y += 82
    res.append((0.4, c))
    final = int(precio["p"] * (1 - DTO[t]) + 0.5)
    c = capa(); d = ImageDraw.Draw(c)
    fs, fg, fb_ = fuente(36, "SemiBold"), fuente(150, "Bold"), fuente(36, "Bold")
    yp = 1170
    if DTO[t]:
        x = MARGEN
        if precio.get("d"):
            d.text((x, yp), "Desde ", font=fs, fill=GRIS); x += d.textlength("Desde ", font=fs)
        tienda = eur(precio["p"])
        d.text((x, yp), tienda, font=fs, fill=GRIS)
        wt = d.textlength(tienda, font=fs)
        d.line((x - 4, yp + 25, x + wt + 4, yp + 25), fill=GRIS, width=3)
        d.text((x + wt + 16, yp), "precio en tienda", font=fs, fill=GRIS)
    elif precio.get("d"):
        d.text((MARGEN, yp), "Desde", font=fs, fill=GRIS)
    d.text((MARGEN, yp + 40), eur(final), font=fg, fill=BLANCO)
    wp = d.textlength(eur(final), font=fg)
    if DTO[t]:
        txt = f"-{int(DTO[t] * 100)} % con {COD[t]}"
        wpill = d.textlength(txt, font=fb_) + 56
        x0 = MARGEN + wp + 30
        if x0 + wpill > W - MARGEN:
            x0, y0 = MARGEN, yp + 215
        else:
            y0 = yp + 105
        d.rounded_rectangle((x0, y0, x0 + wpill, y0 + 66), 33, fill=ROJO)
        d.text((x0 + 28, y0 + 10), txt, font=fb_, fill=BLANCO)
    res.append((1.1, c))
    c = capa(); d = ImageDraw.Draw(c)
    fc = fuente(38, "SemiBold")
    txt = "chollesla.es · t.me/teslaaccesorios"
    wc = d.textlength(txt, font=fc) + 70
    yc = 1500
    d.rounded_rectangle((MARGEN, yc, MARGEN + wc, yc + 84), 42, outline=BLANCO, width=3)
    d.text((MARGEN + 35, yc + 18), txt, font=fc, fill=BLANCO)
    dia = precio["f"][8:10] + "/" + precio["f"][5:7]
    d.text((MARGEN, yc + 108), f"Precio del {dia} · puede variar", font=fuente(28, "Regular"), fill=GRIS)
    res.append((1.8, c))
    return res


def facil(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def hacer(pid, nombre, titulo, etiqueta):
    p = cargar(pid)
    precio = leer(("precios.json", "precios_tesery.json"))[pid]
    url = leer(("imagenes_ig.json", "imagenes_tesery.json"))[pid]
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    original = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=60).read())).convert("RGBA")
    # Fotos con transparencia (PNG de paleta): sobre blanco, si no salen con un color de relleno.
    foto = Image.alpha_composite(Image.new("RGBA", original.size, (255, 255, 255, 255)), original).convert("RGB")
    contenido = preparar_foto(foto)
    fondo = fondo_base().convert("RGBA")
    cw, ch = CARD[2] - CARD[0], CARD[3] - CARD[1]
    mascara = Image.new("L", (cw, ch), 0)
    ImageDraw.Draw(mascara).rounded_rectangle((0, 0, cw - 1, ch - 1), 40, fill=255)
    capas = textos(p, precio, etiqueta, titulo)
    salida = OUT / f"{nombre}.mp4"
    cmd = [FFMPEG, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(salida)]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(FPS * DUR):
        t = i / FPS
        z = 1 + 0.08 * (t / DUR)
        bw, bh = contenido.width / z, contenido.height / z
        box = ((contenido.width - bw) / 2, (contenido.height - bh) / 2, (contenido.width + bw) / 2, (contenido.height + bh) / 2)
        foto_t = contenido.resize((cw, ch), Image.LANCZOS, box=box).convert("RGBA")
        frame = fondo.copy()
        frame.paste(foto_t, (CARD[0], CARD[1]), mascara)
        for t0, cp in capas:
            a = facil((t - t0) / 0.55)
            if a <= 0:
                continue
            c2 = cp
            if a < 1:
                c2 = cp.copy()
                c2.putalpha(cp.getchannel("A").point(lambda v, a=a: int(v * a)))
            dy = int(24 * (1 - a))
            if dy:
                c2 = c2.crop((0, 0, W, H - dy))
            frame.alpha_composite(c2, (0, dy))
        pr.stdin.write(frame.convert("RGB").tobytes())
    pr.stdin.close(); pr.wait()
    print("OK", salida, salida.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    hacer("HANSSHOW-model-y-juniper-3-highland-usb-hub-adapter-with-apple-watch-wireless-charger-dual-retractable-cables",
          "hansshow_hub_usb", "Hub USB con cargador para Apple Watch", "MODEL Y JUNIPER · MODEL 3 HIGHLAND")
    hacer("JOWUA-3-IN-1-CAR-CHARGER", "jowua_cargador_3en1", "Cargador de coche 3 en 1 Tipo-C", "TESLA MODEL 3")
    hacer("TESERY-performance-style-spoiler-for-tesla-model-3-y", "tesery_aleron", "Alerón estilo performance", "MODEL 3 HIGHLAND · MODEL Y JUNIPER")
