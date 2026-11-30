#!/usr/bin/env python3
"""Convierte hansshow_productos.tsv (slug<TAB>titulo, sacado de Product Links del panel
BixGrow de Hansshow) en productos_hansshow.json, que leen publicar_siguiente.py y publicar_facebook.py.

Solo entran productos que nombran a Tesla o a un modelo Tesla (desde 16/11/2026 SIN los exclusivos de Cybertruck, Model S y Model X). Se descartan los de
otras marcas (Ford, Rivian, Toyota, VW, RV...), la ropa y los servicios de instalacion. Enlace de afiliado = URL del producto + ?bg_ref=<codigo>.

Uso (desde proyecto/):  python hansshow_importar.py
"""
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
REF = "nBeGMuizu9"  # codigo de referido de Victor en Hansshow (el mismo que hansshow.com/victor)
BASE = "https://www.hansshow.com/products/"

TESLA = re.compile(r"tesla|model\s?[3sxy]\b|model y|model 3|juniper|highland|cybertruck|3/y|y/3|yoke|frunk", re.I)
OTRAS = re.compile(
    r"bronco|f-?150|\bford\b|rivian|\br[12]\b|r1t|r1s|hummer|lucid|jeep|toyota|gmc|silverado|ioniq|\bkia\b|"
    r"hyundai|chevy|chevrolet|\bbmw\b|\baudi\b|mercedes|rav4|4runner|tacoma|tundra|wrangler|\bram\b|mach-e|"
    r"mustang|polestar|\bvw\b|tiguan|\brv\b|camper|non-tesla|\btee\b|安装|free cyberopener",
    re.I,
)
# (palabras del titulo) -> (emoji, descripcion en espanol). Se usa la primera que coincide.
CATEGORIAS = [
    (r"sunshade|sun shade|sunroof|roof shade", "☀️", "Parasol"),
    (r"ambient|puddle|welcome light|led|light", "💡", "Iluminación"),
    (r"floor mat|floor liner|carpet", "🧽", "Alfombrillas"),
    (r"screen protector|tempered glass", "📱", "Protector de pantalla"),
    (r"steering wheel|yoke", "🎛️", "Volante"),
    (r"charg|nacs|cable|adapter|usb", "🔌", "Carga"),
    (r"armrest|console|organizer|storage|tray|box|drawer", "🗄️", "Almacenamiento y organización"),
    (r"pedal", "🦶", "Pedales"),
    (r"mud flap|splash|fender", "🛞", "Protección exterior"),
    (r"door|handle|sill|latch", "🚪", "Puertas"),
    (r"frunk|trunk|tailgate|liftgate", "🧳", "Maletero"),
    (r"seat", "💺", "Asientos"),
    (r"wheel|tire|rim|hub", "🛞", "Ruedas"),
    (r"camera|mirror", "📷", "Cámaras y espejos"),
    (r"speaker|audio|sound", "🔊", "Audio"),
    (r"spoiler|wing|splitter|lip|diffuser|carbon", "🏁", "Estética y aerodinámica"),
]


def limpiar(t):
    return re.sub(r"\s*[|\-–]\s*Hansshow\s*$", "", t.strip(), flags=re.I).strip(" |")


def modelos(t):
    s = t.lower()
    juniper, highland = "juniper" in s, "highland" in s
    if re.search(r"3\s*/\s*y\b|y\s*/\s*3\b|3\s*&\s*y\b", s) and not (juniper or highland):
        return "Model 3 y Model Y"
    if juniper and highland:
        return "Model Y Juniper y Model 3 Highland"
    if juniper:
        return "Model Y Juniper"
    if highland:
        return "Model 3 Highland"
    if "model y" in s:
        return "Model Y"
    if "model 3" in s:
        return "Model 3"
    if "cybertruck" in s:
        return "Cybertruck"
    if re.search(r"model\s?[sx]\b", s):
        return "Model S/X"
    return "Tesla (consulta la compatibilidad en la ficha)"


def categoria(t):
    for patron, emoji, nombre in CATEGORIAS:
        if re.search(patron, t, re.I):
            return emoji, nombre
    return "🔧", "Accesorio"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    filas = [l.rstrip("\n").split("\t", 1) for l in (AQUI / "hansshow_productos.tsv").read_text(encoding="utf-8").splitlines() if "\t" in l]
    salida, vistos = [], set()
    for slug, titulo in filas:
        if slug in vistos or "%" in slug or OTRAS.search(titulo) or not TESLA.search(titulo):
            continue
        if modelos(titulo) in ("Cybertruck", "Model S/X"):  # 16/11/2026: ya no se venden en Espana
            continue
        vistos.add(slug)
        emoji, cat = categoria(titulo)
        salida.append({
            "asin": f"HANSSHOW-{slug}",
            "tienda": "hansshow",
            "url": f"{BASE}{slug}?bg_ref={REF}",
            "emoji": emoji,
            "titulo": limpiar(titulo),
            "descripcion": f"{cat} de Hansshow para tu Tesla.",
            "modelos": modelos(titulo),
            "pausado": bool(re.search(r"halloween", titulo, re.I)),  # fuera de temporada
        })
    (AQUI / "productos_hansshow.json").write_text(json.dumps(salida, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(salida)} productos de {len(filas)} (descartados {len(filas) - len(salida)})")


if __name__ == "__main__":
    main()
