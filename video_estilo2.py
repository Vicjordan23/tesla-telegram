"""Vídeo vertical 1080x1920 con VARIAS fotos reales: gancho, cortes con movimiento y precio animado. Sin IA.
Uso: py video_estilo2.py videos/<nombre>.json      (estilo: ../estilo_videos.md, versión 2)
JSON: {nombre, precio(céntimos), descuento(0.2), codigo, fecha, escenas:[{foto,dur,titulo,sub,gancho,zoom,mueve}],
       final:{foto,dur,titulo,modelo,cta}}
"""
import io
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

import hacer_video as h

W, H, FPS = h.W, h.H, 30
FOTO_W, FOTO_H, FOTO_Y = 1080, 1350, 330
FUNDIDO = 0.18


def bajar(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=60).read())).convert("RGB")


def cubrir(img, w, ht):
    s = max(w / img.width, ht / img.height)
    g = img.resize((int(img.width * s) + 1, int(img.height * s) + 1), Image.LANCZOS)
    x, y = (g.width - w) // 2, (g.height - ht) // 2
    return g.crop((x, y, x + w, y + ht))


def bordes():
    """Máscara de la foto con bordes superior e inferior difuminados."""
    m = Image.new("L", (FOTO_W, FOTO_H), 255)
    d = ImageDraw.Draw(m)
    for i in range(110):
        v = int(255 * i / 110)
        d.line((0, i, FOTO_W, i), fill=v)
        d.line((0, FOTO_H - 1 - i, FOTO_W, FOTO_H - 1 - i), fill=v)
    return m


def preparar(url):
    foto = bajar(url)
    fondo = cubrir(foto, W, H).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.35))
    return fondo.convert("RGBA"), cubrir(foto, FOTO_W * 2, FOTO_H * 2)


def texto_centrado(d, y, txt, f, color=h.BLANCO, alto=1.12):
    for linea in h.lineas(d, txt, f, W - 2 * h.MARGEN):
        x = (W - d.textlength(linea, font=f)) / 2
        d.text((x, y), linea, font=f, fill=color, stroke_width=3, stroke_fill=(0, 0, 0))
        y += int(f.size * alto)
    return y


def pildora(d, y, txt, f, fondo=h.ROJO):
    ancho = d.textlength(txt, font=f) + 80
    x = (W - ancho) / 2
    alto = int(f.size * 1.9)
    d.rounded_rectangle((x, y, x + ancho, y + alto), alto // 2, fill=fondo)
    d.text((x + 40, y + int(f.size * 0.38)), txt, font=f, fill=h.BLANCO)
    return y + alto


def rotulo(e):
    c = h.capa()
    d = ImageDraw.Draw(c)
    if e.get("gancho"):
        texto_centrado(d, 250, e["titulo"], h.fuente(104, "Bold"))
    else:
        texto_centrado(d, 270, e["titulo"], h.fuente(76, "Bold"))
    if e.get("sub"):
        pildora(d, 1370, e["sub"], h.fuente(46, "Bold"))
    return c


def con_alfa(capa, a):
    if a >= 1:
        return capa
    c = capa.copy()
    c.putalpha(capa.getchannel("A").point(lambda v: int(v * a)))
    return c


def cuadro_escena(e, fondo, foto, mascara, capa, t):
    k = t / e["dur"]
    # Golpe de zoom al entrar (0,25 s) y deriva continua.
    z = 1 + e.get("zoom", 0.14) * k + 0.10 * (1 - h.facil(t / 0.25))
    bw, bh = foto.width / z, foto.height / z
    mx, my = e.get("mueve", [0, 0])
    cx = foto.width / 2 + mx * (k - 0.5) * (foto.width - bw)
    cy = foto.height / 2 + my * (k - 0.5) * (foto.height - bh)
    cx = min(max(cx, bw / 2), foto.width - bw / 2)
    cy = min(max(cy, bh / 2), foto.height - bh / 2)
    vista = foto.resize((FOTO_W, FOTO_H), Image.BICUBIC, box=(cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2))
    cuadro = fondo.copy()
    cuadro.paste(vista, (0, FOTO_Y), mascara)
    # El gancho se ve desde el primer fotograma.
    a = 1 if e.get("gancho") else h.facil(t / 0.25)
    if a > 0:
        cuadro.alpha_composite(con_alfa(capa, a), (0, int(30 * (1 - a))))
    return cuadro


def cuadro_final(cfg, fondo, t):
    f = cfg["final"]
    final = int(cfg["precio"] * (1 - cfg["descuento"]) + 0.5)
    avance = h.facil((t - 0.35) / 0.9)
    actual = int(cfg["precio"] - (cfg["precio"] - final) * avance)
    c = fondo.copy()
    d = ImageDraw.Draw(c)
    y = texto_centrado(d, 330, f["titulo"], h.fuente(76, "Bold"))
    y = texto_centrado(d, y + 20, f["modelo"], h.fuente(38, "SemiBold"), h.GRIS)
    antes = h.eur(cfg["precio"])
    fa = h.fuente(64, "SemiBold")
    wa = d.textlength(antes, font=fa)
    xa = (W - wa) / 2
    d.text((xa, 700), antes, font=fa, fill=h.GRIS)
    raya = h.facil((t - 0.25) / 0.35)
    if raya > 0:
        d.line((xa - 8, 740, xa - 8 + (wa + 16) * raya, 740), fill=h.ROJO, width=8)
    texto_centrado(d, 800, h.eur(actual), h.fuente(220, "Bold"))
    if t > 1.15:
        pildora(d, 1080, f"-{round(cfg['descuento'] * 100)} % con el código {cfg['codigo']}", h.fuente(46, "Bold"))
    if t > 1.5:
        pildora(d, 1260, f["cta"], h.fuente(46, "Bold"), (40, 44, 54))
    dia = cfg["fecha"][8:10] + "/" + cfg["fecha"][5:7]
    texto_centrado(d, 1420, f"Precio del {dia}", h.fuente(30, "Regular"), h.GRIS)
    return c


def hacer(ruta):
    cfg = json.loads(Path(ruta).read_text(encoding="utf-8"))
    mascara = bordes()
    salida = h.OUT / f"{cfg['nombre']}.mp4"
    cmd = [h.FFMPEG, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "19",
           "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(salida)]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    previo = None

    def escribir(cuadro, t):
        if previo is not None and t < FUNDIDO:
            cuadro = Image.blend(previo, cuadro, t / FUNDIDO)
        pr.stdin.write(cuadro.convert("RGB").tobytes())
        return cuadro

    for e in cfg["escenas"]:
        fondo, foto = preparar(e["foto"])
        capa = rotulo(e)
        for i in range(round(FPS * e["dur"])):
            t = i / FPS
            ultimo = escribir(cuadro_escena(e, fondo, foto, mascara, capa, t), t)
        previo = ultimo
    # Fondo del precio más oscuro para que el precio tachado se lea con fotos claras.
    fondo = preparar(cfg["final"]["foto"])[0]
    fondo = Image.alpha_composite(fondo, Image.new("RGBA", (W, H), (0, 0, 0, 150)))
    for i in range(round(FPS * cfg["final"]["dur"])):
        t = i / FPS
        escribir(cuadro_final(cfg, fondo, t), t)
    pr.stdin.close()
    if pr.wait() != 0:
        sys.exit("ffmpeg falló")
    print("OK", salida, salida.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    hacer(sys.argv[1])
