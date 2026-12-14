#!/usr/bin/env python3
"""Reels «a mano» (guion escrito con la fórmula viral) que se montan en GitHub con la voz de Gemini.

14/12/2026 (Vic): 3 vídeos extra al día además de los 6 automáticos de reels_dia.py, con el mismo formato
(fotos de Amazon, logo de Chollesla arriba, subtítulos de 2 palabras, precio y cierre).

El guion y las fotos van en fabrica/reales/<nombre>/ y la petición en reels/extra.json:
    [{"nombre": "...", "desde": "AAAA-MM-DD HH:MM"}, ...]       (hora de Madrid)
Para cada uno sin "hecho": pone el precio de hoy (precios.json), monta con fabrica/reales/montar.py (Gemini y, si
falla, Edge), copia el vídeo a reels/real-<nombre>.mp4, lo añade a reels/cola.json con los textos de Facebook,
Instagram, TikTok y Telegram (los publica publicar.yml a su hora) y lo programa en YouTube si hay token.
"""
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
FABRICA = AQUI / "fabrica"
sys.path.insert(0, str(AQUI))
from publicar_reels import seccion  # noqa: E402
from reels_dia import ahora_madrid, precio_dicho, precio_texto  # noqa: E402


def leer(ruta, defecto):
    return json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else defecto


def escribir(ruta, datos):
    ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def poner_precio(carpeta, hoy):
    """Cambia el precio del guion por el de hoy (precios.json) en todos los sitios donde sale."""
    ruta = carpeta / "guion.json"
    g = json.loads(ruta.read_text(encoding="utf-8"))
    asin, viejo = g["producto"]["asin"], g["producto"]["precio"]
    p = leer(AQUI / "precios.json", {}).get(asin)
    if not p or not p.get("p"):
        print("precio: sin dato nuevo para", asin, "; se queda", viejo)
        return g
    nuevo = precio_texto(p["p"])
    linea = next(l for l in g["lineas"] if l["id"] == "precio")
    m = re.search(r"\{([^|}]+)\|([^}]+)\}", linea["texto"])
    texto = ruta.read_text(encoding="utf-8")
    if m:
        texto = texto.replace(m.group(2), precio_dicho(p["p"]))
    texto = texto.replace(viejo, nuevo)
    g = json.loads(texto)
    g["fecha"] = hoy
    g["producto"]["fecha_precio"] = f"{hoy[8:10]}/{hoy[5:7]}/{hoy[:4]}"
    ruta.write_text(json.dumps(g, ensure_ascii=False, indent=1), encoding="utf-8")
    print("precio:", asin, viejo, "->", nuevo, f"(precios.json del {p.get('f')})")
    return g


def montar(nombre):
    final = FABRICA / "PUBLICAR" / f"real-{nombre}.mp4"
    for voz in ("auto", "edge"):  # si el montador rechaza la voz de Gemini, se repite con la de Edge
        r = subprocess.run([sys.executable, str(FABRICA / "reales" / "montar.py"), "video", nombre],
                           env=dict(os.environ, VOZ_PROVEEDOR=voz), capture_output=True, text=True)
        print(r.stdout[-3000:], r.stderr[-2000:])
        if final.exists():
            m = re.search(r"^voz (\w+)", r.stdout, re.M)
            return final, (m.group(1) if m else voz), r.stdout
    raise RuntimeError("el montador no ha dado un vídeo publicable")


def youtube(video, g, texto, desde):
    if not (Path.home() / ".chollesla" / "youtube_token.json").exists():
        print("youtube: sin token, no se sube")
        return None
    from zoneinfo import ZoneInfo
    cuando = datetime.strptime(desde, "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo("Europe/Madrid")).isoformat()
    desc = video.with_name(video.stem + "-youtube.txt")
    desc.write_text(seccion(texto, "youtube"), encoding="utf-8")
    titulo = (g["titulo"] + " #Shorts")[:99]
    r = subprocess.run([sys.executable, str(AQUI / "youtube_api.py"), "subir", str(video), "--titulo", titulo,
                        "--descripcion", str(desc), "--privacidad", "private", "--publicar-en", cuando,
                        "--promocion", "--ia"], capture_output=True, text=True)
    print(r.stdout, r.stderr[-1500:])
    m = re.search(r"shorts/([\w-]+)", r.stdout)
    return m.group(1) if m else None


def pendiente_yt(pedido, ahora):
    """Ya en la cola pero sin YouTube (p. ej. faltaba el token): lo sube ahora si su hora aún no ha pasado."""
    nombre, desde = pedido["nombre"], pedido["desde"]
    video = AQUI / "reels" / f"real-{nombre}.mp4"
    if pedido.get("youtube") or not video.exists() or datetime.strptime(desde, "%Y-%m-%d %H:%M") <= ahora:
        return
    sys.path.insert(0, str(FABRICA / "reales"))
    import montar
    g = json.loads((FABRICA / "reales" / nombre / "guion.json").read_text(encoding="utf-8"))
    yt = youtube(video, g, montar.textos(g, f"real-{nombre}"), desde)
    if yt:
        pedido["youtube"] = yt
        print(f"::notice::{nombre}: YouTube {yt}, a las {desde}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    hoy = ahora_madrid().strftime("%Y-%m-%d")
    clave = os.environ.get("GEMINI_API_KEY", "").strip()
    if clave:  # el motor de voz lee la clave de este archivo
        ruta = Path.home() / ".fabrica" / "gemini.txt"
        ruta.parent.mkdir(exist_ok=True)
        ruta.write_text(clave, encoding="utf-8")
    ruta_extra = AQUI / "reels" / "extra.json"
    pedidos = leer(ruta_extra, [])
    ruta_cola = AQUI / "reels" / "cola.json"
    fallos = 0
    for pedido in pedidos:
        if pedido.get("hecho"):
            pendiente_yt(pedido, ahora_madrid())
            continue
        nombre, desde = pedido["nombre"], pedido["desde"]
        id_ = f"real-{nombre}"
        cola = leer(ruta_cola, [])
        if any(e["id"] == id_ for e in cola):
            pedido["hecho"] = "ya estaba en la cola"
            continue
        try:
            g = poner_precio(FABRICA / "reales" / nombre, hoy)
            video, voz, salida = montar(nombre)
        except Exception as e:
            print(f"::error::{nombre}: {type(e).__name__}: {e}")
            fallos += 1
            continue
        texto = (FABRICA / "PUBLICAR" / f"real-{nombre}.txt").read_text(encoding="utf-8")
        p = g["producto"]
        entrada = {"id": id_, "desde": desde, "video": f"reels/{id_}.mp4"}
        entrada.update({red: seccion(texto, red) for red in ("facebook", "instagram", "tiktok")})
        web = f"{p['ficha_web']}?utm_source=telegram&utm_medium=social&utm_campaign={p['campana']}"
        entrada["telegram"] = {
            "texto": f"🔥 {g['resumen']}\n💶 {p['precio']} en Amazon (precio del {p['fecha_precio'][:5]}).\n"
                     "En calidad de Afiliado de Amazon, obtengo ingresos por las compras adscritas que cumplen los requisitos.",
            "botones": [["🛒 Ver en Amazon", f"https://www.amazon.es/dp/{p['asin']}?tag=teslaaccesorios-21"],
                        ["🔥 Ficha y más chollos", web]]}
        shutil.copyfile(video, AQUI / entrada["video"])
        escribir(ruta_cola, cola + [entrada])
        yt = youtube(video, g, texto, desde)
        pedido.update({"hecho": hoy, "voz": voz, "precio": p["precio"], **({"youtube": yt} if yt else {})})
        print(f"::notice::{nombre}: voz {voz}, {p['precio']}, a las {desde}" + (f", YouTube {yt}" if yt else ""))
    escribir(ruta_extra, pedidos)
    if fallos:
        sys.exit(1)


if __name__ == "__main__":
    main()
