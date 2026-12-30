"""Resumen de las rebajas del día para Telegram, de lunes a sábado a las 21:00 (30/12/2026). El domingo ya sale el Top de la semana.
Ocupa el turno de un producto (lo llama publicar_siguiente.py). Con menos de 3 rebajas no sale y va el producto de siempre.
Uso: python ofertas_noche.py   enseña el mensaje, sin enviar nada."""
import html
import json

import publicar_siguiente as ps
from titulares import corto

MAXIMO, MINIMO = 5, 3


def toca(ahora=None):
    t = ahora or ps.hora_madrid()
    return t.weekday() != 6 and t.hour == 21 and t.minute < 30


def elegir():
    """[(producto, antes, ahora, pct, es_pvpr)]: ofertas del día y, si faltan, rebajas menores. Solo con foto y con el precio de hoy."""
    productos = json.loads((ps.AQUI / "productos.json").read_text(encoding="utf-8"))
    por_id = {p["asin"]: p for p in ps.con_precio([p for p in productos if not p.get("pausado") and not p.get("soloWeb")])}
    ofertas = {a: o for a, o in ps.ofertas_de_hoy().items() if a in por_id}
    salida = []
    for a in [*ofertas, *ps.rebajas_menores(list(por_id.values()), ofertas)]:
        o = ofertas.get(a) or ps.bajada_real(por_id[a], ps.datos_precio(por_id[a]))
        if ps.imagen_de(a):
            salida.append((por_id[a], o["antes"], o["ahora"], o["pct"], o.get("ref") == "pvpr"))
    return salida[:MAXIMO]


def construir(lista):
    """Titular con la mayor rebaja frente a un precio anterior; el PVPR se dice aparte, porque no es una bajada."""
    mayor = max((pct for *_, pct, pvpr in lista if not pvpr), default=0)
    filas = []
    for n, (p, antes, ahora, pct, pvpr) in enumerate(lista, 1):
        nombre = html.escape(corto(html.unescape(ps.a_espanol(p["titulo"]))), quote=False)
        filas.append(f'{n}. <a href="{html.escape(ps.url_producto(p["asin"]), quote=True)}">{nombre}</a>\n'
                     f'<b>{ps.eur(ahora)}</b> ({"PVPR" if pvpr else "antes"} <s>{ps.eur(antes)}</s>), {pct} % {"bajo el PVPR" if pvpr else "menos"}')
    titulo = f"{len(lista)} rebajas de hoy para tu Tesla" + (f", hasta un {mayor} % menos" if mayor else "")
    return "\n\n".join([f"🏷 <b>{titulo}</b>", *filas, ps.hora_precio(ps.datos_precio(lista[0][0]))])


def publicar(token, chat):
    """True si ha salido (o si ha podido salir): entonces no se manda además un producto."""
    lista = elegir()
    if len(lista) < MINIMO:
        return False
    primero = lista[0][0]
    res = ps.enviar(token, chat, construir(lista), ps.url_producto(primero["asin"]), "🛒 Ver la nº 1 en Amazon", ps.imagen_de(primero["asin"]), cesta=False)
    if not res.get("ok"):
        print(f"::warning::El resumen de rebajas no ha salido: {res}")
        return False
    print("Publicadas las rebajas del día")
    return True


if __name__ == "__main__":
    print(construir(elegir()))
