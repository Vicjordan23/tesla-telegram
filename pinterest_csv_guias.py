"""CSV de Pinterest con un pin por guía de chollesla.es y foto real de catálogo (sin Amazon, sin repetir fotos).

Uso: python -X utf8 pinterest_csv_guias.py <clon de tesla-telegram> <salida.csv>
Los 2 primeros pines van sin fecha (se publican al subir); el resto, 2 al día desde INICIO.
"""
import csv
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

from pinterest_csv_nuevo import B_3, B_ALFOM, B_CARGA, B_GEN, B_OFERTAS, B_ORG, B_Y, cargar, clave_imagen, imagen_ok, media

AQUI = Path(__file__).resolve().parent
INICIO = datetime(2026, 11, 27)
HORAS = [(11, 20), (18, 20)]  # huecos que no usan los pines de producto
GUIAS = [  # (slug, título, descripción, filtro de la foto, tablero)
    ("primera-semana-con-tu-tesla-checklist", "Tu primera semana con un Tesla: la lista", "Qué revisar en la entrega, qué configurar y qué accesorios comprar primero.", r"organizador.*consola|consola.*organizador", B_GEN),
    ("black-friday-tesla-2026-hansshow-codigo-victor", "Black Friday Tesla 2026: 20 % en Hansshow", "Código VICTOR en Hansshow, comprobado el 26/11. Confirma el importe en el carrito.", r"luz ambiental|iluminaci[oó]n ambiental|ambient light", B_OFERTAS),
    ("alfombrillas-de-maletero-tesla", "Alfombrillas de maletero para Tesla: cuál elegir", "Maletero, subsuelo y frunk: qué pieza cubre cada zona en Model Y Juniper y Model 3 Highland.", r"(alfombrilla|protector).*maletero", B_ALFOM),
    ("alfombrillas-para-tesla-model-3-y-model-y", "Alfombrillas para Tesla Model 3 y Model Y", "TPE, 3D y juegos completos: cómo elegir según tu versión.", r"alfombrillas?.*(juego|tpe|3d|clima)|(juego|set).*alfombrillas", B_ALFOM),
    ("accesorios-imprescindibles-model-y-juniper", "Imprescindibles para Tesla Model Y Juniper", "Los accesorios básicos para tu Model Y Juniper, con precio final.", r"juniper.*(consola|reposabrazos)|(consola|reposabrazos).*juniper", B_Y),
    ("accesorios-imprescindibles-model-3-highland", "Imprescindibles para Tesla Model 3 Highland", "Los accesorios básicos para tu Model 3 Highland, con precio final.", r"highland.*(consola|reposabrazos)|(consola|reposabrazos).*highland", B_3),
    ("organizadores-y-almacenaje-para-tesla", "Organizadores para Tesla: orden en consola y maletero", "Bandejas, cajas y organizadores para Model 3 y Model Y.", r"organizador", B_ORG),
    ("parasol-para-tesla-model-3-y-model-y", "Parasol para Tesla Model 3 y Model Y", "Techo, parabrisas y ventanillas: qué parasol elegir.", r"parasol", B_GEN),
    ("fundas-de-asiento-para-tesla-model-3-y-model-y", "Fundas de asiento para Tesla: qué mirar", "Materiales, ajuste y compatibilidad con airbags antes de comprar.", r"funda.*asiento", B_GEN),
    ("cargadores-y-cables-para-tesla", "Cargadores y cables para Tesla en España", "Tipo 2, portátiles y accesorios de carga: qué necesitas.", r"tipo 2|type 2|wall connector|(soporte|organizador).*cable de carga", B_CARGA),
    ("dashcam-y-modo-centinela-para-tesla", "Dashcam y modo Centinela en tu Tesla", "Memorias, hubs y accesorios para grabar con las cámaras del coche.", r"hub usb|usb hub|dashcam|centinela", B_GEN),
    ("frunk-electrico-y-cierre-suave-tesla", "Frunk eléctrico y cierre suave para Tesla", "Precios y qué comprobar antes de montarlo.", r"power frunk|frunk el[eé]ctric", B_GEN),
]


def main(carpeta: str, salida: str) -> None:
    d = Path(carpeta)
    imagenes = {}
    for nombre in ("imagenes_ig.json", "imagenes_tesery.json", "imagenes_aliexpress.json"):
        imagenes.update(cargar(d, nombre, {}))
    productos = [p for t in ("hansshow", "jowua", "tesery", "aliexpress") for p in cargar(d, f"productos_{t}.json", [])]
    usadas = set()
    for f in AQUI.glob("pinterest_*.csv"):
        if f.name != Path(salida).name:
            with open(f, encoding="utf-8-sig", newline="") as fh:
                usadas |= {clave_imagen(r.get("Media URL", "")) for r in csv.DictReader(fh)}
    filas = []
    for slug, titulo, texto, filtro, tab in GUIAS:
        foto = None
        for p in productos:
            if p.get("pausado") or p["asin"] not in imagenes or not re.search(filtro, p["titulo"], re.I):
                continue
            if re.search(r"model\s*[sx]\b|cybertruck|volvo|mach-e|mg4", p["titulo"], re.I):
                continue
            url = media(imagenes[p["asin"]])
            if clave_imagen(url) in usadas or not imagen_ok(url):
                continue
            foto = url
            print(f"{slug}: {p['titulo'][:80]}")
            break
        if not foto:
            print(f"SIN FOTO: {slug}")
            continue
        usadas.add(clave_imagen(foto))
        n = len(filas) - 2
        fecha = ""
        if n >= 0:
            hora, minuto = HORAS[n % 2]
            fecha = (INICIO + timedelta(days=n // 2)).replace(hour=hora, minute=minuto).strftime("%Y-%m-%dT%H:%M:%S")
        enlace = f"https://chollesla.es/guias/{slug}?utm_source=pinterest&utm_medium=social&utm_campaign=guia"
        filas.append([titulo, f"{texto} Guía en chollesla.es (con enlaces de afiliado).", enlace, foto, tab, fecha, "", ""])
    with open(salida, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["Title", "Description", "Link", "Media URL", "Pinterest board", "Publish date", "Thumbnail", "Keywords"])
        w.writerows(filas)
    print(f"{len(filas)} pines -> {salida}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
