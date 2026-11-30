#!/usr/bin/env python3
"""Genera una web estatica (GitHub Pages) con una ficha por accesorio y un indice, desde productos.json y opiniones.json.

Salida: sitio/index.html, sitio/<ASIN>.html, sitio/sitemap.xml, sitio/robots.txt
Sin precios ni puntuaciones. Enlaces de afiliado con el tag y aviso de afiliado en cada pagina.
Las imagenes (tarjetas) estan en el mismo repo publico: <ASIN>_1.jpg
"""
import html
import json
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SALIDA = AQUI / "sitio"
BASE = "https://vicjordan23.github.io/tesla-tarjetas"
TAG = "teslaaccesorios-21"
TG = "https://t.me/teslaaccesorios"
FB = "https://www.facebook.com/profile.php?id=61596316649956"
IG = "https://www.instagram.com/tesla.accesorios/"
PIN = "https://es.pinterest.com/accesoriosteslaes/"
HOY = date.today().isoformat()

CSS = """
:root{--bg:#fff;--fg:#14161a;--mut:#5b6068;--rojo:#c8102e;--card:#f5f5f7;--bd:#e3e3e8}
@media(prefers-color-scheme:dark){:root{--bg:#101114;--fg:#f2f2f4;--mut:#a4a8b0;--card:#1a1c21;--bd:#2c2f36}}
*{box-sizing:border-box}body{margin:0;font:17px/1.6 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--fg)}
.w{max-width:860px;margin:0 auto;padding:0 16px}header{border-bottom:1px solid var(--bd);padding:14px 0}
header a{color:var(--rojo);font-weight:800;text-decoration:none;letter-spacing:.3px}
h1{font-size:2rem;line-height:1.2;margin:28px 0 10px}h2{font-size:1.25rem;margin:26px 0 8px}
p{margin:8px 0}.mut{color:var(--mut)}.pill{display:inline-block;background:var(--card);border:1px solid var(--bd);border-radius:999px;padding:3px 12px;font-size:.85rem;margin:2px 6px 2px 0}
.btn{display:inline-block;background:var(--rojo);color:#fff;font-weight:700;text-decoration:none;padding:12px 22px;border-radius:999px;margin:12px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px;margin:18px 0}
.card{background:var(--card);border:1px solid var(--bd);border-radius:14px;overflow:hidden}.card a{color:inherit;text-decoration:none;display:block}
.card img{width:100%;display:block;aspect-ratio:4/5;object-fit:cover}.card div{padding:10px 14px 14px}.card b{display:block}
.note{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:12px 16px;font-size:.9rem;color:var(--mut);margin:24px 0}
.hero{width:100%;max-width:420px;border-radius:14px;display:block;margin:14px 0}
footer{border-top:1px solid var(--bd);padding:20px 0 40px;margin-top:40px;font-size:.9rem;color:var(--mut)}
footer a{color:var(--rojo)}nav a{margin-right:14px;color:var(--rojo)}
"""


def e(t):
    return html.escape(t, quote=True)


def url(asin):
    return f"https://www.amazon.es/dp/{asin}?tag={TAG}"


def pagina(titulo, desc, canon, cuerpo, img=None):
    og = f'<meta property="og:image" content="{BASE}/{img}">' if img else ""
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{canon}">{og}
<style>{CSS}</style></head><body>
<header><div class="w"><a href="{BASE}/">ACCESORIOS TESLA ESPAÑA</a></div></header>
<main class="w">{cuerpo}</main>
<footer><div class="w"><p>En calidad de Afiliado de Amazon, obtengo ingresos por las compras adscritas que cumplen los requisitos. El precio para ti no cambia. Esta web no pertenece a Tesla ni a Amazon; Tesla, Model 3 y Model Y son marcas de sus propietarios.</p>
<p>Sigue los accesorios nuevos: <a href="{TG}">Telegram</a> · <a href="{FB}">Facebook</a> · <a href="{IG}">Instagram</a> · <a href="{PIN}">Pinterest</a></p></div></footer></body></html>"""


def ficha(p, op):
    asin = p["asin"]
    t = f"{p['titulo']} para {p['modelos']}"
    d = f"{p['descripcion']} Compatible con {p['modelos']}. Opiniones de compradores en Amazon.es."
    opin = f'<h2>Qué dicen los compradores</h2><p>{e(op)}</p><p class="mut">Resumen de las opiniones publicadas en Amazon.es.</p>' if op else ""
    cuerpo = f"""<nav><a href="{BASE}/">← Todos los accesorios</a></nav>
<h1>{e(p['titulo'])}</h1><p><span class="pill">{e(p['modelos'])}</span><span class="pill">Muy bien valorado en Amazon</span></p>
<img class="hero" src="{BASE}/{asin}_1.jpg" alt="{e(p['titulo'])}" loading="lazy">
<p>{e(p['descripcion'])}</p>
<h2>Compatibilidad</h2><p>{e(p['modelos'])}. Comprueba siempre el modelo y el año en la ficha de Amazon antes de comprar.</p>
{opin}
<p><a class="btn" href="{url(asin)}" rel="sponsored nofollow noopener" target="_blank">Ver en Amazon.es</a></p>
<p class="mut">Enlace de afiliado: a ti no te cuesta nada más.</p>
<div class="note">Cada día compartimos un accesorio nuevo con buenas opiniones de compradores en <a href="{TG}">nuestro canal de Telegram</a>.</div>"""
    return pagina(t + " | Accesorios Tesla", d, f"{BASE}/{asin}.html", cuerpo, img=f"{asin}_1.jpg")


def indice(ps):
    tarjetas = "".join(
        f'<div class="card"><a href="{BASE}/{p["asin"]}.html"><img src="{BASE}/{p["asin"]}_1.jpg" alt="{e(p["titulo"])}" loading="lazy">'
        f'<div><b>{e(p["titulo"])}</b><span class="mut">{e(p["modelos"])}</span></div></a></div>'
        for p in ps
    )
    cuerpo = f"""<h1>Accesorios para Tesla Model 3 Highland y Model Y Juniper con muy buenas opiniones</h1>
<p>Una selección de accesorios útiles para tu Tesla, elegidos por lo que dicen sus compradores en Amazon.es. Sin marcas de preferencia: lo que mejor valoran los compradores.</p>
<p><a class="btn" href="{TG}">Recibir un accesorio cada día en Telegram</a></p>
<div class="grid">{tarjetas}</div>
<div class="note">Los enlaces son de afiliado de Amazon. Los resúmenes de opiniones proceden de lo que publican los compradores en Amazon.es; compruébalos siempre en la ficha antes de comprar.</div>"""
    return pagina("Accesorios Tesla Model 3 y Model Y con buenas opiniones", "Selección de accesorios para Tesla Model 3 Highland y Model Y Juniper elegidos por las opiniones de compradores en Amazon.es.", f"{BASE}/", cuerpo)


def main():
    ps = [p for p in json.loads((AQUI / "productos.json").read_text(encoding="utf-8")) if not p.get("pausado")]
    ops = json.loads((AQUI / "opiniones.json").read_text(encoding="utf-8"))
    SALIDA.mkdir(exist_ok=True)
    (SALIDA / "index.html").write_text(indice(ps), encoding="utf-8")
    for p in ps:
        (SALIDA / f"{p['asin']}.html").write_text(ficha(p, ops.get(p["asin"], "")), encoding="utf-8")
    urls = [f"{BASE}/"] + [f"{BASE}/{p['asin']}.html" for p in ps]
    (SALIDA / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(f"<url><loc>{u}</loc><lastmod>{HOY}</lastmod></url>" for u in urls) + "</urlset>", encoding="utf-8")
    (SALIDA / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
    print(len(ps), "fichas generadas en", SALIDA)


if __name__ == "__main__":
    main()
