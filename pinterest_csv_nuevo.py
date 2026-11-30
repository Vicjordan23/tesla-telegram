"""Genera un CSV para «Crear Pines en lote» de Pinterest con precios VIGENTES y tableros tematicos.

Uso: python -X utf8 pinterest_csv_nuevo.py <carpeta_con_catalogo> [--n 56] [--inicio 2026-11-28] [--salida archivo.csv]
  <carpeta_con_catalogo> = clon de Vicjordan23/tesla-telegram (productos_*.json, precios*.json, imagenes_*.json).

Reglas aprendidas (HANDOFF 17-20/11/2026): tope de 100 pines programados; fechas en multiplos de 20 min; Keywords y
Thumbnail vacios; imagen .jpg/.png (el resto pasa por wsrv.nl); enlace corto de AliExpress; sin imagenes ya usadas
(Pinterest rechaza «Imagen de Pin duplicada»). Solo tiendas con foto propia (no Amazon: fotos de terceros).
"""
import argparse
import csv
import json
import random
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
HORAS = ["09:00", "10:40", "12:20", "14:00", "15:40", "17:20", "19:00", "20:40"]  # 8 al dia, multiplos de 20 min
DESCUENTOS = {"jowua": 0.05, "hansshow": 0.20, "tesery": 0.05, "evdance": 0.20, "aliexpress": 0.0}
CODIGOS = {"jowua": "ACCESORIOSTESLA", "hansshow": "VICTOR", "tesery": "ACCESORIOSTESLA", "evdance": "EVEU20"}
CUOTAS = {"aliexpress": 0.40, "hansshow": 0.25, "jowua": 0.25, "tesery": 0.10}  # reparto por tienda (comision y variedad)
B_Y, B_3, B_GEN = "Accesorios Tesla Model Y Juniper", "Accesorios Tesla Model 3 Highland", "Accesorios Tesla Model 3 y Model Y"
B_CARGA, B_ALFOM, B_ORG, B_OFERTAS = "Cargadores y cables para Tesla", "Alfombrillas y protección Tesla", "Organizadores y almacenaje interior Tesla", "Ofertas y chollos Tesla"
EXCLUIR = re.compile(r"model\s*[sx]\b|cybertruck|\bmodel s\b|\bmodel x\b", re.I)


def eur(c):
    return f"{c // 100:,}".replace(",", ".") + f",{c % 100:02d} €"


def cargar(d, nombre, defecto):
    try:
        return json.loads((d / nombre).read_text(encoding="utf-8"))
    except Exception:
        return defecto


def tablero(p, forzar_oferta=False):
    t = (p["titulo"] + " " + p.get("modelos", "")).lower()
    if re.search(r"cargador|charger|cable|wallbox|j1772|nacs|adaptador|conector|enchufe", t):
        return B_CARGA
    if re.search(r"alfombrilla|\bmat\b|pedal|protector de (suelo|umbral)|cubresuelo|maletero|trunk mat|frunk", t):
        return B_ALFOM
    if re.search(r"organiz|almacen|storage|caja|caj[oó]n|gancho|bandeja|tray|bolsa|nevera|papelera", t):
        return B_ORG
    if forzar_oferta:
        return B_OFERTAS
    if "juniper" in t:
        return B_Y
    if "highland" in t:
        return B_3
    return B_GEN


def media(url):
    """JPG/PNG directos; el resto (webp, gif...) por wsrv.nl, que devuelve image/jpeg."""
    base = url.split("?")[0].lower()
    if base.endswith((".jpg", ".jpeg", ".png")) and "wsrv.nl" not in url:
        return url.split("?")[0]  # sin ?v=... : Pinterest rechaza las URL que no acaban en .jpg/.png
    if "wsrv.nl" in url:  # ya viene envuelta: se deja tal cual, solo se asegura que acabe en .jpg
        return url if url.endswith(".jpg") else url + ("&" if "?" in url else "?") + "n=imagen.jpg"
    return "https://wsrv.nl/imagen.jpg?url=" + urllib.parse.quote(url, safe="") + "&output=jpg&w=1080&q=90&n=imagen.jpg"


def clave_imagen(url):
    while "wsrv.nl" in url:  # desenvuelve wsrv.nl (una o varias capas) hasta la URL original
        m = re.search(r"[?&]url=([^&]+)", url)
        if not m:
            break
        url = urllib.parse.unquote(m.group(1))
    return url.split("?")[0].lower()


def imagen_ok(url, intentos=3):
    """True si la URL devuelve una imagen (con reintentos: wsrv.nl y las tiendas cortan alguna conexion suelta)."""
    for i in range(intentos):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as f:
                return f.headers.get("Content-Type", "").startswith("image/") and len(f.read(200000)) > 2000
        except urllib.error.HTTPError as e:
            if e.code in (404, 403, 410):
                return False
        except Exception:
            pass
        time.sleep(1.5)
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta")
    ap.add_argument("--n", type=int, default=56)
    ap.add_argument("--inicio", default="2026-11-28")
    ap.add_argument("--salida", default=str(AQUI / f"pinterest_pines_nuevos_{datetime.now():%Y-%m-%d}.csv"))
    a = ap.parse_args()
    d = Path(a.carpeta)

    precios = {}
    for nombre in ("precios.json", "precios_tesery.json", "precios_aliexpress.json"):
        precios.update(cargar(d, nombre, {}))
    imagenes = {}
    for nombre in ("imagenes_ig.json", "imagenes_tesery.json", "imagenes_aliexpress.json"):
        imagenes.update(cargar(d, nombre, {}))

    # imagenes y titulos ya usados en CSV anteriores (subidos o reservados): no se repiten
    usadas, titulos = set(), set()
    for f in AQUI.glob("pinterest_*.csv"):
        if f.name == Path(a.salida).name:
            continue
        with open(f, encoding="utf-8-sig", newline="") as fh:
            for fila in csv.DictReader(fh):
                usadas.add(clave_imagen(fila.get("Media URL", "")))
                titulos.add(fila.get("Title", "")[:38].lower())

    candidatos = {t: [] for t in CUOTAS}
    vistas_cand = set()  # una sola vez cada imagen y cada titulo entre los candidatos (variantes con la misma foto)
    for tienda in CUOTAS:
        for p in cargar(d, f"productos_{tienda}.json", []):
            if p.get("pausado") or p["asin"] not in precios or p["asin"] not in imagenes:
                continue
            texto = p["titulo"] + " " + p.get("modelos", "")
            if EXCLUIR.search(texto) or not re.search(r"model\s*[3y]|juniper|highland", texto, re.I):
                continue
            if clave_imagen(imagenes[p["asin"]]) in usadas or p["titulo"][:38].lower() in titulos:
                continue
            if clave_imagen(imagenes[p["asin"]]) in vistas_cand or ("t", p["titulo"][:38].lower()) in vistas_cand:
                continue
            final = int(precios[p["asin"]]["p"] * (1 - DESCUENTOS[tienda]) + 0.5)
            lo, hi = (500, 8000) if tienda == "aliexpress" else (1500, 15000)
            if not lo <= final <= hi:
                continue
            vistas_cand.add(clave_imagen(imagenes[p["asin"]]))
            vistas_cand.add(("t", p["titulo"][:38].lower()))
            candidatos[tienda].append((p, final))

    rng = random.Random(2026)
    elegidos = []
    for tienda, cuota in CUOTAS.items():
        lista = candidatos[tienda]
        if tienda == "aliexpress":
            lista.sort(key=lambda x: -(x[0].get("ventas30") or 0))
            lista = lista[:80]  # los mas vendidos, luego mezclados
        rng.shuffle(lista)
        # solo imagenes que Pinterest podra descargar (se prueban en orden y se salta la que falla)
        validas = []
        for p, final in lista:
            if len(validas) >= round(a.n * cuota):
                break
            if imagen_ok(media(imagenes[p["asin"]])):
                validas.append((p, final))
        elegidos += validas
    rng.shuffle(elegidos)
    elegidos = elegidos[: a.n]

    inicio = datetime.strptime(a.inicio, "%Y-%m-%d")
    filas, vistos = [], set()
    for i, (p, final) in enumerate(elegidos):
        tienda = p["tienda"]
        ref = precios[p["asin"]]
        dia = ref["f"][8:10] + "/" + ref["f"][5:7]
        desde = "Desde " if ref.get("d") else ""
        if DESCUENTOS[tienda]:
            precio = f"{desde}{eur(final)} con el código {CODIGOS[tienda]} (precio en tienda: {eur(ref['p'])})"
        else:
            precio = f"{desde}{eur(final)}"
        titulo = re.sub(r"\s+", " ", p["titulo"]).strip()
        titulo = titulo if len(titulo) <= 95 else titulo[:94].rsplit(" ", 1)[0] + "…"
        modelos = p.get("modelos", "").strip()
        desc = f"{titulo}. {modelos}. {precio}. Enlace de afiliado. Más chollos: chollesla.es · Telegram: t.me/teslaaccesorios"
        desc = re.sub(r"\.\.", ".", desc.replace("….", "…"))
        if len(desc) > 500:
            desc = desc[:499] + "…"
        url_media = media(imagenes[p["asin"]])
        if clave_imagen(url_media) in vistos:
            continue
        vistos.add(clave_imagen(url_media))
        n = len(filas)
        fecha = inicio + timedelta(days=n // 8)
        hh, mm = HORAS[n % 8].split(":")
        fecha = fecha.replace(hour=int(hh), minute=int(mm))
        oferta = DESCUENTOS[tienda] >= 0.20 and sum(1 for f in filas if f[4] == B_OFERTAS) < 8
        filas.append([titulo, desc, p["url"], url_media, tablero(p, oferta), fecha.strftime("%Y-%m-%dT%H:%M:%S"), "", ""])

    with open(a.salida, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["Title", "Description", "Link", "Media URL", "Pinterest board", "Publish date", "Thumbnail", "Keywords"])
        w.writerows(filas)
    por_tablero = {}
    for f in filas:
        por_tablero[f[4]] = por_tablero.get(f[4], 0) + 1
    print(f"{len(filas)} pines -> {a.salida}")
    print("Por tablero:", por_tablero)
    print("Por tienda:", {t: sum(1 for p, _ in elegidos if p['tienda'] == t) for t in CUOTAS})
    print("Fechas:", filas[0][5], "->", filas[-1][5])


if __name__ == "__main__":
    sys.exit(main())
