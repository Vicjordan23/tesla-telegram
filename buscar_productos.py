#!/usr/bin/env python3
"""Busca accesorios Tesla en Amazon.es con la Creators API y amplia el catalogo (11/12/2026: solo Amazon).

Variables de entorno (secretos de GitHub, NUNCA en el codigo ni en archivos):
  CREATORS_API_CREDENTIAL_ID, CREATORS_API_CREDENTIAL_SECRET
Opcionales:
  APLICAR=1        escribe productos.json, precios.json e imagenes_ig.json (sin esto solo informa)
  POR_TIPO=16      cuantos productos se quieren tener como maximo en cada tipo

Reglas: solo ASIN en stock, con precio en euros y foto; el titulo debe decir Tesla + modelo actual
(Highland/Juniper/2024-2026). Amazon filtra minReviewsRating=4; la API no da nota ni n.o de opiniones.
De cada producto se guardan el tipo (el de las comparativas de la web) y los puntos que anuncia el vendedor.
"""
import datetime
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TAG = "teslaaccesorios-21"
MARKET = "www.amazon.es"
TOKEN_URLS = ["https://api.amazon.co.uk/auth/o2/token", "https://api.amazon.com/auth/o2/token"]
API = "https://creatorsapi.amazon/catalog/v1/searchItems"
GET_ITEMS = "https://creatorsapi.amazon/catalog/v1/getItems"
POR_TIPO = int(os.environ.get("POR_TIPO", "30"))
APLICAR = os.environ.get("APLICAR", "").lower() in ("1", "true", "yes")
RECURSOS = ["itemInfo.title", "itemInfo.features", "images.primary.large",
            "offersV2.listings.price", "offersV2.listings.availability"]

# tipo: (lo que tiene que decir el titulo, consultas sin modelo). Cada consulta se hace para los dos coches.
# El orden importa: gana el primer tipo cuya expresion encaja (de lo mas concreto a lo mas general).
TIPOS = {
    "protectores-pantalla": (r"protector.{0,20}pantalla|cristal templado|pel[ií]cula.{0,20}pantalla|screen protector",
                             ["protector pantalla", "cristal templado pantalla"]),
    "umbrales": (r"^.{0,70}(umbral|estribo)", ["protector umbral puerta"]),
    "alfombrillas-maletero": (r"(alfombr|protector|esterilla|bandeja).{0,40}(maletero|frunk|delantero)|(maletero|frunk).{0,30}(alfombr|esterilla)",
                              ["alfombrilla maletero", "protector maletero frunk"]),
    "alfombrillas": (r"alfombr", ["alfombrillas", "alfombrillas TPE"]),
    "pantallas-tras-volante": (r"(pantalla|monitor|display).{0,40}(instrumentos|volante|HUD|carplay)|\bHUD\b|heads.?up|cuadro de instrumentos",
                               ["pantalla cuadro instrumentos", "HUD pantalla carplay"]),
    "fundas-volante": (r"(funda|cubierta|protector).{0,20}volante", ["funda volante"]),
    "volantes": (r"volante.{0,30}(yoke|deportivo|carbono)|\byoke\b", ["volante yoke"]),
    "pedales": (r"pedal", ["pedales", "cubrepedales aluminio"]),
    "fundas-asiento": (r"(funda|cubierta|protector).{0,30}asiento|asiento.{0,20}(funda|protector)|respaldo",
                       ["funda asiento", "protector respaldo asiento"]),
    "fundas-llave": (r"llave|llavero|tarjeta llave|key ?(card|fob)|tarjetero", ["funda llave tarjeta", "llavero"]),
    "carga-movil-usb": (r"\bhub\b|\busb\b|cargador.{0,30}(m[oó]vil|inal[aá]mbric)|carga inal[aá]mbrica|dock de carga",
                        ["hub USB consola", "cargador inalambrico movil"]),
    "soportes-movil": (r"soporte.{0,40}(m[oó]vil|tel[eé]fono|magsafe|smartphone)|(m[oó]vil|magsafe).{0,20}soporte",
                       ["soporte movil", "soporte magsafe"]),
    "parasoles": (r"parasol|cortina|persiana|sombrilla|protector solar", ["parasol techo", "cortinillas ventanas parasol"]),
    "iluminacion": (r"\bLED\b|\bluz\b|\bluces\b|ambiental|proyector", ["luces ambiente LED", "luz LED maletero puerta"]),
    "guardabarros": (r"guardabarros|faldill?[oó]n|mud ?flap|antibarro", ["guardabarros faldillas"]),
    "tapacubos": (r"tapacubo|embellecedor.{0,20}(rueda|llanta)|protector.{0,20}llanta", ["tapacubos", "protector llantas"]),
    "alerones": (r"aler[oó]n|spoiler", ["aleron maletero"]),
    "organizadores-maletero": (r"(organizador|caja|bolsa|red|gancho|almacenamiento|compartimento).{0,45}(maletero|frunk|trasero)|(maletero|frunk).{0,30}(organizador|gancho|red|caja|bolsa)",
                               ["organizador maletero", "ganchos red maletero"]),
    "organizadores-consola": (r"(organizador|bandeja|caja|almacenamiento|portavasos|compartimento).{0,45}(consola|reposabrazos|guantera|central)|consola.{0,30}(organizador|bandeja)|portavasos|papelera",
                              ["organizador consola central", "bandeja reposabrazos", "papelera portavasos"]),
    "carga": (r"cable.{0,30}(carga|tipo ?2)|cargador.{0,30}(port[aá]til|coche el[eé]ctrico|tipo ?2)|wallbox|schuko|mennekes|soporte.{0,20}cable|enganche.{0,20}carga",
              ["cable carga tipo 2", "soporte cable cargador pared"]),
    "exterior": (r"embellecedor|logo|emblema|maneta|manilla|retrovisor|matr[ií]cula|parachoques|protector.{0,20}puerta|v[aá]lvula|funda exterior|antirrobo|limpiaparabrisas|cadenas|barras|portaequipajes",
                 ["embellecedor exterior", "tapones valvula", "protector paragolpes"]),
    "rejillas-ventilacion": (r"rejilla|(cubierta|funda).{0,25}ventilaci", ["rejillas ventilacion asiento", "rejilla frontal"]),
    "reposabrazos": (r"reposabrazos", ["funda reposabrazos"]),
    "interior": (r"embellecedor|consola|salpicadero|reposabrazos|almohada|coj[ií]n|reposacabezas|colch[oó]n|ambientador|filtro|limpieza|gancho|puerta|ventilaci[oó]n",
                 ["embellecedor interior", "filtro de aire habitaculo", "almohada cuello reposacabezas", "colchon camping"]),
}
# Temas de las guias de la web que los tipos de arriba no cubren (13/12/2026): (nombre, lo que tiene que decir el
# titulo, consultas, universal). La expresion es la misma que usa la guia. "universal" = vale para cualquier version.
HUECOS_MAXIMO = 8
HUECOS = [
    ("dashcam", r"dashcam|dash cam|sentry|sentinel|ssd|microsd|otg|grabador|memoria usb|pendrive",
     ["ssd dashcam", "memoria usb modo centinela", "dashcam"], True),
    ("frunk-electrico", r"power frunk|frunk el[eé]ctric|maletero delantero el[eé]ctric", ["frunk electrico", "power frunk"], False),
    ("cierre-suave", r"cierre suave|cerradura de succi[oó]n", ["cierre suave puertas", "cerradura de succion"], False),
    ("hud", r"dashboard display|panel de instrumentos|\bHUD\b", ["HUD head up display", "pantalla panel de instrumentos"], False),
    ("palancas", r"^(?!.*(cubierta|funda|base giratoria|embellecedor|pegatina|pantalla)).*(palanca.{0,60}(cambio|intermitente|marchas|giro)|stalk)",
     ["palanca intermitentes", "stalk palanca cambio"], False),
    ("retrovisor", r"(cubierta|carcasa|funda|tapa).{0,40}(retrovisor|espejo)|(cristal|lente).{0,40}(espejo|retrovisor)|(espejo|retrovisor).{0,50}(angular|pantalla|transmi)",
     ["carcasa retrovisor", "cristal retrovisor gran angular"], False),
    ("barras-techo", r"\bbaca\b|portaequipaje|barras? (transversal|de techo)|roof rack", ["barras de techo", "portaequipajes baca"], False),
    ("limpiaparabrisas", r"limpiaparabrisas|escobilla", ["escobillas limpiaparabrisas"], False),
    ("cubierta-maletero", r"cubierta (retr[aá]ctil|de privacidad|de carga)|(cubierta|cortina).{0,40}(maletero|carga).{0,30}(retr|privacidad)|bandeja trasera",
     ["cubierta retractil maletero", "bandeja trasera maletero privacidad"], False),
    ("laminas", r"\bppf\b|pel[ií]cula protectora|pel[ií]cula de protecci[oó]n|l[aá]mina protectora|vinilo|pegatina",
     ["lamina protectora PPF carroceria", "vinilo decorativo"], False),
    ("limpieza", r"kit de limpieza|limpiador|cepillo|aspirador", ["kit de limpieza interior", "aspirador coche"], True),
    ("luces-traseras", r"luz trasera|tail ?light|luces traseras|brake light|luz de freno", ["luz trasera LED", "luz de freno"], False),
    ("papeleras", r"papelera|bolsas? de basura", ["papelera", "cubo de basura coche"], True),
    ("marcos-matricula", r"matr[ií]cula", ["marco de matricula", "soporte matricula"], True),
    ("fibra-carbono", r"fibra de carbono", ["embellecedor fibra de carbono interior"], False),
]
COCHES = ["tesla model y juniper", "tesla model 3 highland", "tesla model y 2025", "tesla model 3 2024", "tesla"]
# En estos tipos la pieza no depende de la carroceria: basta con que el titulo diga Tesla (y no sea de un modelo antiguo).
UNIVERSALES = {"carga", "soportes-movil", "fundas-llave"}
ACTUAL = re.compile(r"juniper|highland|2024|2025|2026", re.I)
VERSION_NUEVA = re.compile(r"juniper|highland", re.I)
ANTIGUO = re.compile(r"\b20(1[7-9]|2[0-3])\b")  # anos anteriores a Highland/Juniper
VERSION = 2  # subir para que se recalculen puntos y compatibilidad de todo el catalogo
EXCLUIR = re.compile(r"juguete|miniatura|escala|1[:/]\d{2}\b|libro|camiseta|taza|peluche|lego|\brc\b|"
                     r"model s\b|model x\b|cybertruck|roadster|model\s*y\s*l\b|\bBYD\b|polestar|\bMG4\b", re.I)


def post_json(url, cuerpo, cabeceras):
    req = urllib.request.Request(url, data=json.dumps(cuerpo).encode("utf-8"),
                                 headers={"Content-Type": "application/json", **cabeceras}, method="POST")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def obtener_token():
    cid = os.environ.get("CREATORS_API_CREDENTIAL_ID", "")
    sec = os.environ.get("CREATORS_API_CREDENTIAL_SECRET", "")
    if not cid or not sec:
        sys.exit("Faltan los secretos CREATORS_API_CREDENTIAL_ID / CREATORS_API_CREDENTIAL_SECRET")
    ultimo = ""
    for url in TOKEN_URLS:
        try:
            r = post_json(url, {"grant_type": "client_credentials", "client_id": cid,
                                "client_secret": sec, "scope": "creatorsapi::default"}, {})
            if r.get("access_token"):
                print(f"Token OK ({url.split('/')[2]})")
                return r["access_token"]
            ultimo = f"{url}: sin access_token"
        except urllib.error.HTTPError as e:
            ultimo = f"{url}: HTTP {e.code} {e.read().decode('utf-8', 'replace')[:300]}"
        except Exception as e:  # red, DNS...
            ultimo = f"{url}: {type(e).__name__} {e}"
        print("Token fallo ->", ultimo)
    sys.exit("No se pudo obtener el token. " + ultimo)


def pedir(token, url, cuerpo):
    """Llamada a la API respetando 1 peticion por segundo; reintenta los 429."""
    for intento in range(4):
        try:
            r = post_json(url, cuerpo, {"Authorization": f"Bearer {token}", "x-marketplace": MARKET})
            time.sleep(1.1)
            return r
        except urllib.error.HTTPError as e:
            texto = e.read().decode("utf-8", "replace")[:300]
            if e.code in (401, 403):
                sys.exit(f"Sin acceso a la API (HTTP {e.code}): {texto}")
            if e.code != 429:
                print(f"  API HTTP {e.code}: {texto}")
                break
            time.sleep(5 * (intento + 1))
        except Exception as e:
            print(f"  red: {type(e).__name__} {e}")
            time.sleep(3)
    return {}


def precio_de(item):
    ofertas = item.get("offersV2") or {}
    for o in (ofertas.get("listings", []) if isinstance(ofertas, dict) else ofertas):
        if not isinstance(o, dict) or (o.get("availability") or {}).get("type") != "IN_STOCK":
            continue
        money = (o.get("price") or {}).get("money") or {}
        if isinstance(money.get("amount"), (int, float)) and money["amount"] > 0 and money.get("currency", "EUR") == "EUR":
            return round(float(money["amount"]) * 100)
    return None


def titulo_de(item):
    return ((item.get("itemInfo") or {}).get("title") or {}).get("displayValue", "")


def foto_de(item):
    return (((item.get("images") or {}).get("primary") or {}).get("large") or {}).get("url", "")


def puntos_de(item, maximo=4):
    """Las ventajas que anuncia el vendedor, acortadas. Un encabezado suelto ("Material") no dice nada:
    si es corto se le pega la primera frase de la explicacion."""
    salida = []
    for texto in (((item.get("itemInfo") or {}).get("features") or {}).get("displayValues") or []):
        texto = re.sub(r"\s+", " ", str(texto)).strip(" -•·✅✔★🚗🔥⭐")
        m = re.match(r"^[【\[]([^】\]]{3,90})[】\]]\s*|^([^:：.]{3,60})[:：]\s*", texto)
        cabeza = (m.group(1) or m.group(2)).strip() if m else ""
        frase = re.split(r"\. |[。;；]", texto[m.end():] if m else texto)[0].strip(" :：-–.")
        if cabeza and len(cabeza) < 28 and frase:
            corto = f"{cabeza}: {frase[0].lower() + frase[1:]}"
        else:
            corto = cabeza or frase
        corto = re.sub(r"[【】\[\]✅✔★🔥⭐]", "", corto).strip(" .,;:-–")
        if len(corto) > 100:
            corto = corto[:100].rsplit(" ", 1)[0].rstrip(" ,;:-") + "…"
        if len(corto) >= 8 and corto.lower() not in (s.lower() for s in salida):
            salida.append(corto[0].upper() + corto[1:])
        if len(salida) == maximo:
            break
    return salida


def titulo_corto(t):
    t = re.sub(r"[【】\[\]]", " ", t.split("|")[0])
    t = re.sub(r"\s+", " ", t).strip()
    if len(t) <= 95:
        return t
    return t[:95].rsplit(" ", 1)[0].rstrip(" ,;:-|(") + "…"


def modelos_de(t):
    base = _modelos_base(t)
    if re.search(r"(no|not)\s+(es\s+)?(para|for)\s+(el\s+)?(modelo\s+)?(est[aá]ndar|standard)", t, re.I):
        base += " (no para la versión Standard)"
    return base


def _modelos_base(t):
    j, h = re.search(r"juniper", t, re.I), re.search(r"highland", t, re.I)
    if j and h:
        return "Model Y Juniper y Model 3 Highland"
    if j:
        return "Model Y Juniper"
    if h:
        return "Model 3 Highland"
    if re.search(r"model\s*y", t, re.I) and re.search(r"model\s*3", t, re.I):
        return "Model 3 y Model Y (2025-2026)"
    if re.search(r"model\s*y", t, re.I):
        return "Model Y 2025-2026"
    if re.search(r"model\s*3", t, re.I):
        return "Model 3 2024-2026"
    return "Model 3 y Model Y"


def tipo_de(titulo):
    return next((tipo for tipo, (patron, _) in TIPOS.items() if re.search(patron, titulo, re.I)), "otros")


def vale(titulo, tipo=""):
    """Tesla, modelo actual y nada de piezas anteriores a Highland/Juniper (salvo lo que sirve para cualquiera)."""
    if not re.search(r"tesla", titulo, re.I) or EXCLUIR.search(titulo):
        return False
    if tipo in UNIVERSALES:
        return True
    if VERSION_NUEVA.search(titulo):
        return True
    if ANTIGUO.search(titulo) or not ACTUAL.search(titulo):
        return False
    solo_y = re.search(r"model\s*y", titulo, re.I) and not re.search(r"model\s*3", titulo, re.I)
    return not solo_y or bool(re.search(r"2025|2026", titulo))  # un Model Y "2024" es el anterior a Juniper


def descripcion_de(puntos):
    trozos = [p[0].lower() + p[1:] if p[1:2].islower() else p for p in puntos[:3]]  # sin tocar siglas ni MAYUSCULAS
    return f"Según el vendedor: {'; '.join(trozos)}." if puntos else "Accesorio para tu Tesla."


def sirve_universal(titulo):
    """Piezas que no dependen de la carroceria: titulo con Tesla y sin ser solo de modelos antiguos."""
    if not re.search(r"tesla", titulo, re.I) or EXCLUIR.search(titulo):
        return False
    return not ANTIGUO.search(titulo) or bool(re.search(r"juniper|highland|202[56]", titulo, re.I))


def rellenar_huecos(token, productos, precios, imagenes, conocidos, hoy):
    """Hasta HUECOS_MAXIMO productos a la venta por cada tema de guia."""
    nuevos = []
    for nombre, patron, consultas, universal in HUECOS:
        encaja = re.compile(patron, re.I)
        cuantos = sum(1 for p in productos if not p.get("pausado") and p["asin"] in precios and encaja.search(p["titulo"]))
        # Primero solo los de 4 estrellas o mas; si no hay bastantes, sin ese filtro (los nichos tienen pocas opiniones).
        busquedas = [(f"{coche} {q}", estrellas) for estrellas in (4, 0) for q in consultas for coche in COCHES]
        vistos = 0
        for consulta, estrellas in busquedas:
            for pagina in (1, 2):
                if cuantos >= HUECOS_MAXIMO:
                    break
                r = pedir(token, API, {"partnerTag": TAG, "marketplace": MARKET, "keywords": consulta, "searchIndex": "All",
                                       "itemCount": 10, "itemPage": pagina, "sortBy": "Relevance",
                                       **({"minReviewsRating": estrellas} if estrellas else {}),
                                       "languagesOfPreference": ["es_ES"], "resources": RECURSOS})
                items = (r.get("searchResult") or {}).get("items") or []
                vistos += len(items)
                for it in items:
                    asin, t = it.get("asin", ""), titulo_de(it)
                    corto, precio, foto = titulo_corto(t), precio_de(it), foto_de(it)
                    sirve = sirve_universal(t) if universal else vale(t)
                    # La guia mira el titulo corto: tiene que encajar ahi.
                    if (cuantos >= HUECOS_MAXIMO or not re.fullmatch(r"[A-Z0-9]{10}", asin) or asin in conocidos
                            or not sirve or not encaja.search(corto) or not precio or not foto):
                        continue
                    conocidos.add(asin)
                    cuantos += 1
                    puntos = puntos_de(it)
                    nuevos.append({"asin": asin, "emoji": "🚗", "titulo": corto, "descripcion": descripcion_de(puntos),
                                   "modelos": modelos_de(t), "pausado": False, "auto": True, "tipo": tipo_de(t), "puntos": puntos, "v": VERSION})
                    precios[asin] = {"p": precio, "d": 0, "f": hoy}
                    imagenes[asin] = foto
                if len(items) < 10:
                    break
        print(f"guia {nombre}: {cuantos} (revisados {vistos})")
    return nuevos


def completar(token, productos, imagenes):
    """A los productos que ya habia les pone tipo, puntos, descripcion y foto (getItems de 10 en 10)."""
    faltan = [p for p in productos if not p.get("pausado") and p.get("v") != VERSION]
    print(f"Completando {len(faltan)} productos que ya estaban...")
    for i in range(0, len(faltan), 10):
        lote = {p["asin"]: p for p in faltan[i:i + 10]}
        r = pedir(token, GET_ITEMS, {"itemIds": list(lote), "partnerTag": TAG, "marketplace": MARKET,
                                     "languagesOfPreference": ["es_ES"], "resources": RECURSOS})
        for it in (r.get("itemsResult") or {}).get("items") or []:
            p = lote.get(it.get("asin"))
            if not p:
                continue
            p["puntos"] = puntos_de(it)
            completo = titulo_de(it) or p["titulo"]
            p["tipo"] = tipo_de(completo)
            p["v"] = VERSION
            if p.get("auto") and not vale(completo, p["tipo"]):
                p["pausado"] = True
                print(f"  fuera (modelo antiguo): {p['asin']} {p['titulo']}")
            if p["puntos"] and (p.get("auto") or "bien valorado" in p["descripcion"]):
                p["descripcion"] = descripcion_de(p["puntos"])
            if foto_de(it):
                imagenes[p["asin"]] = foto_de(it)


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    leer = lambda f: json.loads((AQUI / f).read_text(encoding="utf-8"))
    productos, precios, imagenes = leer("productos.json"), leer("precios.json"), leer("imagenes_ig.json")
    token = obtener_token()
    aviso = AQUI / "buscar.txt"
    # "solo-huecos" en buscar.txt: al lanzarse por ese cambio, va directo a las guias vacias (mucho mas rapido).
    solo_huecos = os.environ.get("GITHUB_EVENT_NAME") == "push" and aviso.exists() and "solo-huecos" in aviso.read_text(encoding="utf-8")
    if not solo_huecos:
        completar(token, productos, imagenes)
    for p in productos:
        p.setdefault("tipo", tipo_de(p["titulo"]))
    conocidos = {p["asin"] for p in productos}
    hoy = datetime.date.today().isoformat()
    cuenta = {t: sum(1 for p in productos if p["tipo"] == t and not p.get("pausado") and p["asin"] in precios) for t in TIPOS}
    nuevos = []
    for tipo, (_, consultas) in ({} if solo_huecos else TIPOS).items():
        for consulta in [f"{coche} {q}" for q in consultas for coche in COCHES]:
            for pagina in (1, 2, 3):
                if cuenta[tipo] >= POR_TIPO:
                    break
                r = pedir(token, API, {"partnerTag": TAG, "marketplace": MARKET, "keywords": consulta, "searchIndex": "All",
                                       "itemCount": 10, "itemPage": pagina, "minReviewsRating": 4, "sortBy": "Relevance",
                                       "languagesOfPreference": ["es_ES"], "resources": RECURSOS})
                items = (r.get("searchResult") or {}).get("items") or []
                for it in items:
                    asin, t = it.get("asin", ""), titulo_de(it)
                    precio, foto = precio_de(it), foto_de(it)
                    if (not re.fullmatch(r"[A-Z0-9]{10}", asin) or asin in conocidos or not vale(t, tipo_de(t))
                            or not precio or not foto):
                        continue
                    real = tipo_de(t)  # el producto cuenta en su tipo, no en el de la consulta que lo encontro
                    if real == "otros" or cuenta.get(real, 0) >= POR_TIPO:
                        continue
                    conocidos.add(asin)
                    cuenta[real] += 1
                    puntos = puntos_de(it)
                    nuevos.append({"asin": asin, "emoji": "🚗", "titulo": titulo_corto(t), "descripcion": descripcion_de(puntos),
                                   "modelos": modelos_de(t), "pausado": False, "auto": True, "tipo": real, "puntos": puntos, "v": VERSION})
                    precios[asin] = {"p": precio, "d": 0, "f": hoy}
                    imagenes[asin] = foto
                if len(items) < 10:
                    break
        print(f"{tipo}: {cuenta[tipo]}")
    nuevos.extend(rellenar_huecos(token, productos + nuevos, precios, imagenes, conocidos, hoy))
    print(f"\nProductos nuevos: {len(nuevos)} | catalogo: {len(productos) + len(nuevos)}")
    for n in nuevos[:60]:
        print(f"  {n['asin']} {n['tipo']:24} {n['titulo']}")
    if not APLICAR:
        print("\nModo prueba (APLICAR no activo): no se escribe nada.")
        return
    productos.extend(nuevos)
    (AQUI / "productos.json").write_text(json.dumps(productos, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    (AQUI / "precios.json").write_text(json.dumps(precios, ensure_ascii=False), encoding="utf-8", newline="\n")
    (AQUI / "imagenes_ig.json").write_text(json.dumps(imagenes, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print("Catalogo guardado.")


if __name__ == "__main__":
    main()
