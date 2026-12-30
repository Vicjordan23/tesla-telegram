#!/usr/bin/env python3
"""Publica el SIGUIENTE producto de productos.json en el canal de Telegram.

Pensado para ejecutarse cada 30 minutos (Programador de tareas de Windows).
Solo usa la biblioteca estandar. Las claves van en .env (nunca en este archivo).

Uso:
  python publicar_siguiente.py            publica el siguiente (respeta VENTANA)
  python publicar_siguiente.py --prueba   muestra el mensaje sin enviarlo
  python publicar_siguiente.py --forzar   publica aunque este fuera de la ventana
  python publicar_siguiente.py --aviso    envia el aviso de afiliado (para fijarlo)
"""
import html
import json
import os
import random
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from traducir import a_espanol
from titulares import titular
import marca
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TAG = "teslatelegram-21"  # ID de seguimiento de Amazon propio de este canal (24/11/2026): sus clics y ventas salen por separado en el informe de Afiliados
FACEBOOK = "https://www.facebook.com/profile.php?id=61596316649956"
CANAL_PRINCIPAL = "https://t.me/chollesla"
AVISO = (
    "🔥 <b>CHOLLESLA: los chollos para tu Tesla</b> 🔥\n\n"
    "⚡ Un accesorio nuevo cada 30 minutos para Model 3 y Model Y, con su precio en Amazon.es.\n"
    "🛒 Todo en Amazon.es, con los precios revisados cada día.\n\n"
    "👉 <b>Mira TODOS los chollos, busca por modelo, guarda los tuyos y crea alertas gratis:</b>\n"
    f"🌐 {marca.web_utm('telegram', 'aviso')}\n\n"
    "<i>Enlaces de afiliado. En calidad de Afiliado de Amazon, obtengo ingresos por las compras adscritas "
    "que cumplen los requisitos. El precio para ti no sube.</i>"
)


def leer_env():
    datos = {}
    f = AQUI / ".env"
    if f.exists():
        for linea in f.read_text(encoding="utf-8").splitlines():
            linea = linea.strip()
            if linea and not linea.startswith("#") and "=" in linea:
                k, v = linea.split("=", 1)
                datos[k.strip()] = v.strip().strip('"').strip("'")
    return datos


def dentro_de_ventana(texto):
    """VENTANA=08:00-23:30 (vacio = todo el dia)."""
    if not texto:
        return True
    ini, fin = texto.split("-")
    try:
        from zoneinfo import ZoneInfo
        ahora = datetime.now(ZoneInfo("Europe/Madrid")).strftime("%H:%M")
    except Exception:  # sin base de zonas horarias: hora local del equipo
        ahora = datetime.now().strftime("%H:%M")
    return ini.strip() <= ahora <= fin.strip()


def url_producto(asin):
    return f"https://www.amazon.es/dp/{asin}?tag={TAG}"


TIENDAS = ("amazon",)  # 11/12/2026 (Vic): solo Amazon
TURNO = ("amazon",)
BOTONES = {"amazon": "🛒 Ver en Amazon"}


def tienda_de(p):
    return p.get("tienda", "amazon")


DESCUENTOS = {"amazon": 0.0}


def con_precio(productos):
    """Regla de Vic: producto sin precio = no se publica. Si no se puede leer ningun precio, no se filtra (para no parar todo)."""
    ids = set()
    for nombre in ("precios.json",):
        try:
            ids |= set(json.loads((AQUI / nombre).read_text(encoding="utf-8")))
        except Exception:
            pass
    return [p for p in productos if p["asin"] in ids] if ids else productos


ESTRELLA = ["B0H11V8456", "B0FC21DNGX", "B0FCC6MMTV", "B0GC5TXB1L", "B0F7JXXSZS", "B0HHK2P5SX"]  # mas clics en Afiliados (20/11/2026)


def lista_tienda(productos, tienda):
    """Lista rotativa de una tienda: todos los productos una vez (barajados, semilla 2026) y despues, otra vez,
    los de precio igual o superior a la mediana de la tienda (barajados, semilla 2027): los caros dan mas comision
    y salen el doble. IDENTICA en publicar_siguiente.py, publicar_facebook.py y publicar_instagram.py."""
    precios = {}
    for nombre in ("precios.json",):
        try:
            precios.update(json.loads((AQUI / nombre).read_text(encoding="utf-8")))
        except Exception:
            pass
    base = sorted(p["asin"] for p in productos if tienda_de(p) == tienda)
    random.Random(2026).shuffle(base)
    valores = sorted(precios[a]["p"] for a in base if a in precios)
    if len(valores) < 4:
        return base
    mediana = valores[len(valores) // 2]
    caros = sorted(a for a in base if a in precios and precios[a]["p"] >= mediana)
    random.Random(2027).shuffle(caros)
    lista = base + caros
    # Productos con clics reales (informe de Afiliados 20/11/2026): salen 2 veces mas por vuelta, al principio y a mitad.
    estrella = [a for a in ESTRELLA if a in base and a in precios]
    if estrella:
        mitad = len(lista) // 2
        lista = estrella + lista[:mitad] + estrella + lista[mitad:]
    return lista


def _precios_de(archivos):
    datos = {}
    for nombre in archivos:
        try:
            datos.update(json.loads((AQUI / nombre).read_text(encoding="utf-8")))
        except Exception:
            pass
    return datos


def _json(nombre):
    try:
        return json.loads((AQUI / nombre).read_text(encoding="utf-8"))
    except Exception:
        return {}


def eur(c):
    return f"{c // 100:,}".replace(",", ".") + f",{c % 100:02d} €"


def _esc(t):
    return html.escape(t, quote=False)


def _final(c, tienda):
    return int(c * (1 - DESCUENTOS.get(tienda, 0)) + 0.5)


def datos_precio(p):
    """Precio de un producto: {'tienda','p','final','dto','desde','f'} o None. Fuente: precios*.json (los actualiza el workflow Actualizar precios)."""
    d = _precios_de(("precios.json",)).get(p["asin"])
    if not d:
        return None
    t = tienda_de(p)
    return {"tienda": t, "p": d["p"], "final": _final(d["p"], t), "dto": DESCUENTOS.get(t, 0), "desde": bool(d.get("d")), "f": d["f"]}


def _dias(desde, hasta):
    return (datetime.strptime(hasta, "%Y-%m-%d") - datetime.strptime(desde, "%Y-%m-%d")).days


def bajada_real(p, pr, hoy=None):
    """BAJADA con el precio anterior que da Amazon (stock_amazon.json, campo ref; el PVPR no cuenta). Nunca con un historial
    propio: las politicas de Amazon Afiliados prohiben el seguimiento de precios (Vic, 22/12/2026).
    Solo si el dato es del mismo dia que el precio y de hoy o ayer, el producto no es 'Desde' (minimo de variantes) y la rebaja
    es de al menos 5 % y 1 EUR. Devuelve {'antes','ahora','pct'} (precios FINALES) o None."""
    if not pr or pr["desde"] or pr["tienda"] != "amazon":
        return None
    stock = _json("stock_amazon.json")
    ref = ((stock.get("items") or {}).get(p["asin"]) or {}).get("ref") or {}
    if not ref.get("p") or ref.get("t") == "LIST_PRICE" or stock.get("f") != pr["f"]:
        return None
    hoy = hoy or datetime.utcnow().strftime("%Y-%m-%d")
    antes, ahora = _final(ref["p"], pr["tienda"]), pr["final"]
    if _dias(pr["f"], hoy) > 1 or antes - ahora < 100 or (antes - ahora) * 100 < 5 * antes:
        return None
    return {"antes": antes, "ahora": ahora, "pct": round((antes - ahora) * 100 / antes)}


def es_novedad(p, hoy=None):
    """Novedad = producto que entro en el catalogo hace <= 14 dias (campo alta de historial_precios.json, sin precios)."""
    alta = _json("historial_precios.json").get(p["asin"], {}).get("alta")
    if not alta:
        return False
    hoy = hoy or datetime.utcnow().strftime("%Y-%m-%d")
    try:
        return 0 <= _dias(alta, hoy) <= 14
    except Exception:
        return False


PACK_RE = re.compile(r"\b(pack|set|kit|juego|combo|lote|bundle|conjunto)\b|\b\d+\s*(piezas|pcs|uds|unidades|pzas)\b", re.I)


def tipo_de(p, baja):
    """bajada (dato real) > novedad (dato real) > opinion (resumen en opiniones.json) > pack > chollo."""
    if baja:
        return "bajada"
    if es_novedad(p):
        return "novedad"
    t = tienda_de(p)
    if t == "amazon" and _json("opiniones.json").get(p["asin"]):
        return "opinion"
    if PACK_RE.search(p.get("titulo", "")):
        return "pack"
    return "chollo"


# 23/12/2026 (skill mensajes-telegram): un icono por tipo. La primera línea es la notificación: producto corto y rebaja que
# muestre Amazon. «Chollo» y «oferta» no se usan; el resto dice qué es, sin más.
ICONOS = {"bajada": "🏷", "novedad": "🆕", "opinion": "💬", "pack": "📦", "chollo": "🚗"}
COMPARTIR = "https://t.me/share/url?" + urllib.parse.urlencode({
    "url": CANAL_PRINCIPAL, "text": "Accesorios para Tesla con su precio de Amazon.es. En el mensaje fijado hay un PDF gratis con los imprescindibles.",
}, quote_via=urllib.parse.quote)
DESCRIPCION_MAX = 220  # los textos largos «Según el vendedor» tapaban el precio y los botones en el móvil
AVISO_AMAZON = "En calidad de Afiliado de Amazon, obtengo ingresos por las compras adscritas que cumplen los requisitos."


def hora_precio(pr):
    """«Precio de Amazon.es del 23/12 a las 10:01; puede cambiar.» La hora es la de la consulta (ofertas_dia.json, campo h)."""
    d = _json("ofertas_dia.json")
    hora = f" a las {d['h']}" if d.get("h") and d.get("f") == pr["f"] else ""
    return f"<i>Precio de Amazon.es del {pr['f'][8:]}/{pr['f'][5:7]}{hora}; puede cambiar.</i>"


def bloque_precio(pr, antes=0, pvpr=False):
    """«15,99 € (antes 19,99 €)». `antes`: precio de referencia que da Amazon; `pvpr`: es el recomendado, no uno anterior."""
    ref = f" ({'PVPR' if pvpr else 'antes'} <s>{eur(antes)}</s>)" if antes else ""
    return f"<b>{'Desde ' if pr['desde'] else ''}{eur(pr['final'])}</b>{ref}"


def construir(p, max_len=None):
    """Mensaje en HTML de Telegram: producto y rebaja en la primera línea, para qué modelo, precio y fecha.
    Todo viene de los JSON: nada inventado.
    max_len = limite del pie de foto (1024 menos el pie): se acorta la descripcion y, si hace falta, la opinion y el titulo."""
    tienda = tienda_de(p)
    url = url_producto(p["asin"]) if tienda == "amazon" else p["url"]
    pr = datos_precio(p)
    baja = bajada_real(p, pr)
    oferta = ofertas_de_hoy().get(p["asin"])
    if oferta and (not pr or oferta["ahora"] != pr["p"]):
        oferta = None
    # oferta del día o bajada: % y referencia de Amazon; frente al PVPR se dice, porque no es una bajada
    pct, antes, pvpr = ((oferta["pct"], oferta["antes"], oferta["ref"] == "pvpr") if oferta
                        else (baja["pct"], baja["antes"], False) if baja else (0, 0, False))
    icono = ICONOS["bajada" if pct else tipo_de(p, baja)]
    titulo_es = html.unescape(a_espanol(p["titulo"]))  # algunos titulos de tienda traen &amp; ya escapado
    desc = re.sub(r",? bien valorado en Amazon\.es \(\d+ estrellas o más\)", "", html.unescape(a_espanol(p["descripcion"]))).strip()  # sin notas ni estrellas (regla de Vic)
    # sin información: frase genérica o los trozos cortados de «Según el vendedor» (23/12: tapaban precio y botones)
    if desc in ("Accesorio para tu Tesla.", "Accesorio para tu Tesla") or desc.startswith("Según el vendedor"):
        desc = ""
    desc = recortar(desc, DESCRIPCION_MAX)
    modelos = _esc(p["modelos"])
    opinion = _json("opiniones.json").get(p["asin"], "") if tienda == "amazon" else ""
    notas = []
# aviso de afiliado: va en la descripcion del canal (Vic, 23/11/2026), no en cada post

    def armar(titulo, desc_txt, op_txt):
        partes = [f"{icono} <b>{_esc(titular(titulo, pct, pvpr))}</b>\nPara {modelos[:1].lower() + modelos[1:] if modelos.startswith(('Coches', 'Cualquier')) else modelos}"]
        if desc_txt:
            partes.append(_esc(desc_txt))
        if pr:
            partes.append(bloque_precio(pr, antes, pvpr) + "\n" + hora_precio(pr))
        if op_txt:
            partes.append(f"💬 Lo que dicen los compradores en Amazon: {_esc(op_txt)}")
        return "\n\n".join(partes + notas)

    texto = armar(titulo_es, desc, opinion)
    if max_len and len(texto) > max_len:
        quitar = len(texto) - max_len
        desc = recortar(desc, len(desc) - quitar - 2) if len(desc) - quitar - 2 > 20 else ""
        texto = armar(titulo_es, desc, opinion)
    if max_len and len(texto) > max_len:
        quitar = len(texto) - max_len
        opinion = recortar(opinion, len(opinion) - quitar - 2) if len(opinion) - quitar - 2 > 20 else ""
        texto = armar(titulo_es, desc, opinion)
    if max_len and len(texto) > max_len:
        quitar = len(texto) - max_len
        titulo_es = recortar(titulo_es, max(20, len(titulo_es) - quitar - 2))
        texto = armar(titulo_es, desc, opinion)
    return texto, url


def _telegram(token, metodo, cuerpo, cabecera="application/json", datos=None):
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/{metodo}",
        data=datos if datos is not None else json.dumps(cuerpo).encode("utf-8"),
        headers={"Content-Type": cabecera},
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        try:
            return json.loads(e.read().decode("utf-8"))
        except Exception:
            return {"ok": False, "description": str(e)}


def _subir_foto(token, chat, imagen, caption, teclado, silencio=False):
    """Descarga la foto, le pone el logo de Chollesla y la sube a Telegram."""
    foto = marca.con_logo_telegram(marca.descargar(imagen))
    borde = uuid.uuid4().hex
    campos = {"chat_id": chat, "caption": caption, "parse_mode": "HTML", "reply_markup": json.dumps(teclado)}
    if silencio:  # canales de marca: sin sonido para no saturar a quien sigue toda la comunidad
        campos["disable_notification"] = "true"
    crlf = b"\r\n"
    cuerpo = b""
    for k, v in campos.items():
        cuerpo += f"--{borde}".encode() + crlf + f'Content-Disposition: form-data; name="{k}"'.encode() + crlf + crlf + str(v).encode("utf-8") + crlf
    cuerpo += f"--{borde}".encode() + crlf + b'Content-Disposition: form-data; name="photo"; filename="foto.jpg"' + crlf + b"Content-Type: image/jpeg" + crlf + crlf + foto + crlf + f"--{borde}--".encode() + crlf
    return _telegram(token, "sendPhoto", None, f"multipart/form-data; boundary={borde}", cuerpo)


def recortar(texto, n=1024):
    """Telegram limita el pie de foto a 1024 caracteres: se recorta la descripcion, no el precio ni el aviso."""
    return texto if len(texto) <= n else texto[: n - 1].rsplit(" ", 1)[0] + "…"


# El pie es un enlace con UTM (anclado a «chollesla.es»): para el limite de 1024 cuenta solo el texto visible
PIE_VISIBLE = f"🌐 Más accesorios: {marca.WEB_CORTA}"
PIE = f'🌐 Más accesorios: <a href="{html.escape(marca.web_utm("telegram", "pie"), quote=True)}">{html.escape(marca.WEB_CORTA, quote=False)}</a>'
LIMITE_TEXTO = 1024 - len(PIE_VISIBLE) - 2  # pie de foto de Telegram: 1024 caracteres con el pie


def nombre_canal(chat):
    """Canal al que se publica, para el panel de visitas de la web."""
    return "principal"


def fila_cesta(url):
    """Botón «Añadir a la cesta» (formulario de afiliado de Amazon) para un enlace amazon.es/dp con tag; si no, nada."""
    m = re.search(r"amazon\.es/(?:[^?]*/)?dp/([A-Z0-9]{10})[^#]*?[?&]tag=([\w-]+)", url)
    if not m:
        return []
    return [[{"text": "➕ Añadir a la cesta", "url": "https://www.amazon.es/gp/aws/cart/add.html?"
              f"AssociateTag={m[2]}&ASIN.1={m[1]}&Quantity.1=1"}]]


def enviar(token, chat, texto, url, boton="🛒 Ver en Amazon", imagen=None, extra=None, silencio=False, cesta=True):
    """Publica SIEMPRE con foto (sendPhoto). Si no hay foto o no se puede enviar, no publica nada (regla de Vic, 20/11/2026).
    La foto lleva el logo de Chollesla. Botones: Comprar (enlace de afiliado de SU tienda), Mas chollos (chollesla.es) y Enviar a otro dueño (23/12/2026; antes, Facebook).
    El pie con la web va en el texto de TODAS las publicaciones. 'texto' ya viene acortado por construir(max_len=LIMITE_TEXTO)."""
    teclado = {"inline_keyboard": [
        [{"text": boton, "url": url}],
        *(fila_cesta(url) if cesta else []),
        [{"text": "🌐 Más en chollesla.es", "url": marca.web_utm("telegram", nombre_canal(chat), "boton")}],
        [extra or {"text": "📤 Enviar a otro dueño de Tesla", "url": COMPARTIR}],
    ]}
    if not imagen:  # solo el aviso fijo (--aviso) va sin foto
        return _telegram(token, "sendMessage", {"chat_id": chat, "text": texto, "parse_mode": "HTML", "reply_markup": teclado})
    pie = PIE.replace("utm_campaign=pie", f"utm_campaign={nombre_canal(chat)}&amp;utm_content=pie")
    caption = texto + "\n\n" + pie  # construir() ya dejo el texto dentro de LIMITE_TEXTO (no recortar aqui: partiria las etiquetas HTML)
    if len(texto) + 2 + len(PIE_VISIBLE) > 1024:  # Telegram cuenta el texto visible, no el HTML del enlace del pie
        raise ValueError(f"Pie de foto de {len(texto) + 2 + len(PIE_VISIBLE)} caracteres (> 1024)")
    return _subir_foto(token, chat, imagen, caption, teclado, silencio)


def imagen_de(asin):
    for nombre in ("imagenes_ig.json",):
        try:
            u = json.loads((AQUI / nombre).read_text(encoding="utf-8")).get(asin)
        except Exception:
            u = None
        if u:
            return u
    return None


def hora_madrid():
    try:
        from zoneinfo import ZoneInfo
        return datetime.now(ZoneInfo("Europe/Madrid"))
    except Exception:  # Windows sin tzdata: la hora del equipo
        return datetime.now()


def ofertas_de_hoy():
    """{asin: oferta} de ofertas_dia.json solo si es de hoy (si el precio no se ha actualizado, no se anuncia ningun chollo)."""
    d = _json("ofertas_dia.json")
    if d.get("f") != datetime.utcnow().strftime("%Y-%m-%d"):
        return {}
    return {o["asin"]: o for o in d.get("items", [])}


def rebajas_menores(productos, ofertas):
    """Rebajas de hoy que no llegan a ofertas_dia.json (desde el 5 % y 1 €), la mayor primero. Mismos datos de Amazon: bajada_real."""
    hoy = datetime.utcnow().strftime("%Y-%m-%d")
    stock, precios = _json("stock_amazon.json"), _json("precios.json")
    if stock.get("f") != hoy:
        return []
    lista = []
    for p in productos:
        a = p["asin"]
        if a in ofertas or not (stock.get("items", {}).get(a) or {}).get("ref") or precios.get(a, {}).get("f") != hoy:
            continue
        b = bajada_real(p, datos_precio(p))
        if b:
            lista.append((-b["pct"], a))
    return [a for _, a in sorted(lista)]


def _franja(t):
    return (t.hour * 60 + t.minute - 9 * 60 - 30) // 30


def es_estreno(asin, ahora=None):
    """La primera salida del día de una oferta es la única que suena; las repeticiones van en silencio."""
    lista = list(ofertas_de_hoy())
    return asin in lista and _franja(ahora or hora_madrid()) <= lista.index(asin)


def chollo_de_la_franja(productos, ahora=None):
    """Prioridad a lo rebajado: desde las 9:30 salen las ofertas del día una detrás de otra (la mayor primero) y después, hasta
    la noche, una franja de cada dos es una rebaja: primero las menores, que aún no han salido, y luego las ofertas otra vez.
    Cada producto sale como mucho dos veces al día por esta vía (30/12/2026). None = toca la rotación normal."""
    n = _franja(ahora or hora_madrid())
    if n < 0:
        return None
    ids = {p["asin"] for p in productos}
    ofertas = [a for a in ofertas_de_hoy() if a in ids]
    if n < len(ofertas):
        return ofertas[n]
    vuelta, resto = divmod(n - len(ofertas), 2)
    segunda = [*rebajas_menores(productos, ofertas), *ofertas] if resto else []
    return segunda[vuelta] if vuelta < len(segunda) else None


def siguiente_sin_estado(productos):
    """Para GitHub Actions (no guarda archivos): el producto depende de la hora.
    Cada franja de 30 min toca el siguiente de una lista barajada con semilla fija,
    asi no se repite hasta completar la vuelta."""
    # Cada franja de 30 min toca un producto de Amazon de la lista rotativa (los caros salen el doble).
    chollo = chollo_de_la_franja(productos)
    if chollo:
        return chollo
    franja = int(time.time() // 1800)
    turno = [t for t in TURNO if any(tienda_de(p) == t for p in productos)]
    pos = franja % len(turno)
    tienda = turno[pos]
    lista = lista_tienda(productos, tienda)  # los caros (>= mediana de la tienda) salen el doble
    k = (franja // len(turno)) * turno.count(tienda) + turno[:pos].count(tienda)
    return lista[k % len(lista)]


def siguiente(productos):
    f = AQUI / "estado.json"
    estado = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    asins = [p["asin"] for p in productos]
    cola = [a for a in estado.get("cola", []) if a in asins]
    if not cola:  # nueva vuelta: orden aleatorio, sin repetir el ultimo
        cola = asins[:]
        random.shuffle(cola)
        if cola and cola[0] == estado.get("ultimo") and len(cola) > 1:
            cola[0], cola[-1] = cola[-1], cola[0]
    asin = cola.pop(0)
    return asin, {"cola": cola, "ultimo": asin}, f


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # emojis en la consola de Windows
    except Exception:
        pass
    args = set(sys.argv[1:])
    env = leer_env()
    for k in ("TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID", "VENTANA"):  # las variables de entorno mandan
        if os.environ.get(k):
            env[k] = os.environ[k]
    productos = json.loads((AQUI / "productos.json").read_text(encoding="utf-8"))
    productos = con_precio([p for p in productos if not p.get("pausado") and not p.get("soloWeb")])
    token, chat = env.get("TELEGRAM_BOT_TOKEN", ""), env.get("TELEGRAM_CHAT_ID", "")

    if "--aviso" in args:
        if "--prueba" in args:
            print(AVISO)
            return
        print(enviar(token, chat, AVISO, marca.web_utm("telegram", "aviso"), "🌐 Ver todos los chollos")["ok"])
        return

    if "--forzar" not in args and not dentro_de_ventana(env.get("VENTANA", "")):
        print("Fuera de la ventana horaria; no se publica.")
        return

    sin_estado = bool(os.environ.get("GITHUB_ACTIONS"))
    if sin_estado and not os.environ.get("PRODUCTO_FORZADO"):
        import ofertas_noche  # aquí: ese archivo usa las funciones de este
        if ofertas_noche.toca() and ofertas_noche.publicar(token, chat):
            return  # ocupa el turno de un producto: el ritmo sigue siendo un mensaje cada 30 minutos
    if sin_estado:
        asin, nuevo_estado, f_estado = siguiente_sin_estado(productos), None, None
    else:
        asin, nuevo_estado, f_estado = siguiente(productos)
    asin = os.environ.get("PRODUCTO_FORZADO") or asin  # prueba manual de un producto concreto
    p = next(x for x in productos if x["asin"] == asin)
    texto, url = construir(p, LIMITE_TEXTO)
    imagen = imagen_de(asin)

    if "--prueba" in args:
        print(texto)
        print("\nBOTON ->", url, "\nIMAGEN ->", imagen)
        return

    if not imagen:  # regla de Vic: nada se publica sin foto (la rotacion sigue igual que en Facebook e Instagram)
        print(f"Sin imagen del producto para {asin}; no se publica en esta franja.")
        return

    if not token or not chat:
        sys.exit("Falta TELEGRAM_BOT_TOKEN o TELEGRAM_CHAT_ID en .env")
    res = enviar(token, chat, texto, url, BOTONES[tienda_de(p)], imagen, silencio=not es_estreno(asin))  # solo suenan las ofertas del día, la primera vez
    if res.get("ok"):
        if not sin_estado:
            f_estado.write_text(json.dumps(nuevo_estado), encoding="utf-8")
            with (AQUI / "registro.log").open("a", encoding="utf-8") as log:
                log.write(f"{datetime.now():%Y-%m-%d %H:%M} OK {asin}\n")
        print("Publicado", asin)
    else:
        sys.exit(f"Telegram devolvio error: {res}")


if __name__ == "__main__":
    main()
