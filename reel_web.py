"""Reel semanal que presenta chollesla.es (23/12/2026, Vic: repetir cada semana el vídeo que funcionó).

El 6/12 un TikTok que presentaba la web tuvo 4.496 vistas (el siguiente, 451) y ese día la gente buscó «chollesla» en
Google. Sale los domingos a la primera hora, en lugar de un reel de producto. No lleva precios. Cada semana cambian el
gancho, los productos que se ven y la voz; la estructura es la del vídeo original.

    python3 reel_web.py --prueba DIR [AAAA-MM-DD]    monta el de esa fecha en DIR sin publicar nada
"""
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
FABRICA = AQUI / "fabrica"
DOMINGO = 6

# (hablado, en pantalla, título)
GANCHOS = [
    ("¿Tienes un Tesla? Guárdate esta web.", "¿TIENES\nUN TESLA?", "¿Tienes un Tesla? Guárdate esta web"),
    ("Si acabas de estrenar un Tesla, mira esto antes de comprar nada.", "¿TESLA RECIÉN\nESTRENADO?", "¿Tesla recién estrenado? Empieza por aquí"),
    ("Si tienes un Model 3 o un Model Y, esto es para ti.", "¿MODEL 3\nO MODEL Y?", "¿Model 3 o Model Y? Esta web es para ti"),
    ("¿Buscas accesorios para tu Tesla y no sabes cuál le vale?", "¿LE VALE\nA TU TESLA?", "¿Qué accesorio le vale a tu Tesla?"),
]
# palabra que se dice: patrón en el título del producto
TIPOS = [
    ("alfombrillas", r"^(?!.*(?:carga|inal[aá]mbric|consola|volante)).*(?:alfombrillas|alfombrilla.*maletero)"), ("parasoles", r"^parasol|parasol (?:de |para )?techo"), ("organizadores", r"organizador"),
    ("cargadores", r"^(?!.*(?:soporte|funda|bolsa)).*(?:wallbox|cargador port[aá]til)"), ("protectores", r"protector.*pantalla"), ("alerones", r"^(?!.*difusor).*aler[oó]n"),
    ("soportes", r"soporte de m[oó]vil"),
]


def toca(hoy):
    return date.fromisoformat(hoy).weekday() == DOMINGO


def semana(hoy):
    return date.fromisoformat(hoy).toordinal() // 7


def elegir(hoy, productos, fotos, stock):
    """Tres tipos de accesorio distintos, con dos productos en stock de cada uno; rotan cada semana."""
    n, salida = semana(hoy), []
    for k in range(len(TIPOS)):
        palabra, patron = TIPOS[(n * 3 + k) % len(TIPOS)]
        lista = [p for p in productos if re.search(patron, p["titulo"], re.I) and p["asin"] in fotos and not p.get("pausado") and not p.get("soloWeb")
                 and stock.get(p["asin"], {}).get("t", "IN_STOCK") == "IN_STOCK"]
        if len(lista) >= 2:
            salida.append((palabra, [lista[(n * 2 + j) % len(lista)] for j in range(2)]))
        if len(salida) == 3:
            return salida
    raise RuntimeError("no hay productos para el reel de la web")


def guion(hoy, tipos):
    """Guion para fabrica/reales/montar.py. Las fotos son a01..a06, dos por tipo."""
    from reels_dia import SITIOS, plano
    cfg, n = SITIOS["tesla"], semana(hoy)
    nombre = f"presenta-web-{hoy[8:10]}{hoy[5:7]}"
    hablado, pantalla, titulo = GANCHOS[(n + 1) % len(GANCHOS)]  # el 27/12/2026 empieza por el que funcionó
    carpeta = FABRICA / "reales" / nombre
    p = lambda k, mov, **extra: plano(carpeta, k, mov, **extra)
    uno, dos, tres = (t[0] for t in tipos)
    lineas = [
        {"id": "gancho", "voz": "narra", "pausa": 0.1, "texto": hablado,
         "planos": [p(1, "acerca", rotulo={"txt": pantalla, "estilo": "gancho", "chip": "CHOLLESLA.ES", "fijo": True, "y": 0.235})]},
        {"id": "l0", "voz": "narra", "texto": "En {chollesla.es|chollesla punto es} juntamos accesorios para tu Tesla, con el precio del día.",
         "planos": [p(3, "izq", efecto="destello", sonido="golpe", rotulo={"txt": "Con el precio del día", "estilo": "beneficio"}),
                    p(5, "der", desde="accesorios#1")]},
        {"id": "l1", "voz": "narra", "texto": f"{uno.capitalize()}, {dos}, {tres} y mucho más.",
         "planos": [p(4, "sube"), p(6, "izq", desde=f"{tres}#1")]},
        {"id": "l2", "voz": "narra", "texto": "Eliges tu modelo, y miras solo lo que le vale.",
         "planos": [p(1, "der", rotulo={"txt": "Elige tu modelo", "estilo": "beneficio"}), p(3, "sube", desde="miras#1")]},
        # En TikTok e Instagram no hay enlace en el texto: el 6/12 la gente llegó buscando el nombre en Google
        {"id": "cierre", "voz": "narra", "texto": "Busca {Chollesla|chollesla} en Google, y mándaselo a quien tenga un Tesla.",
         "planos": [p(5, "acerca", modo="cierre"), p(2, "aleja", modo="cierre", desde="mándaselo#1")]},
    ]
    return nombre, {
        "titulo": titulo + " | chollesla.es", "estilo": "viral", "marca": "tesla", "fecha": hoy, "sin_telegram": True,
        "producto": {"promo": True, "campana": "real-" + nombre},
        "resumen": f"{hablado} En Chollesla juntamos accesorios para tu Tesla, con el precio del día.",
        "imagenes": "Fotos reales de producto (fichas de Amazon de los vendedores)",
        "fotos_origen": "Fichas de Amazon.es: " + ", ".join(x["asin"] for _, dos_ in tipos for x in dos_), "datos": [],
        "voces": {"narra": {"gemini": cfg["voces"][n % len(cfg["voces"])], "ritmo": 1.0, "rate": "+8%", "edge": cfg["edge"][0],
                            "estilo": cfg["locutor"] + ": con energía y curiosidad; vocaliza bien el nombre de la web. Nada de teletienda."}},
        "musica": [{"estilo": ["electronica", "alegre", "aventura"][n % 3]}], "cola": 0.8, "lineas": lineas}


def montar(hoy, destino):
    """Monta el vídeo en `destino` y devuelve (textos por red, título de YouTube)."""
    from publicar_reels import seccion
    from reels_dia import bajar, datos
    tipos = elegir(hoy, datos("productos.json"), (fotos := datos("imagenes_ig.json")), datos("stock_amazon.json").get("items", {}))
    carpeta = FABRICA / "reales" / f"presenta-web-{hoy[8:10]}{hoy[5:7]}"
    shutil.rmtree(carpeta, ignore_errors=True)
    (carpeta / "fotos").mkdir(parents=True)
    for k, prod in enumerate((x for _, dos in tipos for x in dos), 1):
        (carpeta / "fotos" / f"a{k:02d}.jpg").write_bytes(bajar(re.sub(r"\._[^./]*_\.", "._SL1500_.", fotos[prod["asin"]])))
    nombre, g = guion(hoy, tipos)
    (carpeta / "guion.json").write_text(json.dumps(g, ensure_ascii=False, indent=1), encoding="utf-8")
    base = FABRICA / "PUBLICAR" / f"real-{nombre}"
    for ext in (".mp4", ".txt"):
        base.with_suffix(ext).unlink(missing_ok=True)
    for voz in ("auto", "edge"):  # si el montador rechaza la voz de Gemini, se repite con la de Edge
        subprocess.run([sys.executable, str(FABRICA / "reales" / "montar.py"), "video", nombre], env=dict(os.environ, VOZ_PROVEEDOR=voz))
        if base.with_suffix(".mp4").exists():
            break
    else:
        raise RuntimeError("el montador no ha dado un vídeo publicable")
    shutil.move(str(base.with_suffix(".mp4")), str(destino))
    texto = base.with_suffix(".txt").read_text(encoding="utf-8")
    # A Telegram no va: quien está en el canal ya conoce la web
    return {red: seccion(texto, red) for red in ("facebook", "instagram", "tiktok")}, (g["titulo"] + " #Shorts")[:99]


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] != "--prueba":
        sys.exit(__doc__)
    from reels_dia import ahora_madrid, preparar_gemini
    preparar_gemini()
    dia = sys.argv[3] if len(sys.argv) > 3 else ahora_madrid().strftime("%Y-%m-%d")
    carpeta_ = Path(sys.argv[2])
    carpeta_.mkdir(parents=True, exist_ok=True)
    textos, titulo_ = montar(dia, carpeta_ / f"web-{dia}.mp4")
    (carpeta_ / f"web-{dia}.json").write_text(json.dumps(dict(textos, titulo=titulo_), ensure_ascii=False, indent=1), encoding="utf-8")
    print(titulo_, textos["tiktok"], sep="\n")
