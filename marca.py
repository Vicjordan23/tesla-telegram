"""Marca Chollesla para las publicaciones: enlaces y logo sobre la foto del producto.

WEB es la direccion que aparece en TODAS las publicaciones. Cuando chollesla.es este activo basta con
cambiar WEB (o definir la variable de entorno WEB_URL) y todos los canales la usan.
"""
import io
import os
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
WEB = os.environ.get("WEB_URL") or "https://chollesla.es"
CANAL = "https://t.me/chollesla"
WEB_CORTA = WEB.replace("https://", "").replace("http://", "").rstrip("/")
CANAL_CORTO = "t.me/chollesla"
# Linea que cierra TODOS los textos (Telegram, Facebook, Instagram y X)
PIE_TEXTO = f"🌐 Más chollos: {WEB}\n✈️ Canal de Telegram: {CANAL}"
PIE_TELEGRAM = f"🌐 Más chollos: {WEB}"  # en Telegram no se enlaza el canal: ya estan dentro
PIE_X = f"🌐 {WEB}\n✈️ {CANAL}"


def web_utm(canal, campana="post", detalle=""):
    """Enlace a la web con UTM para medir de que canal viene cada visita (GA4 lo agrupa solo)."""
    return f"{WEB.rstrip('/')}/?utm_source={canal}&utm_medium=social&utm_campaign={campana}" + (f"&utm_content={detalle}" if detalle else "")


# Facebook: el enlace de la web es clicable, asi que lleva UTM. Instagram no (el texto no es clicable)
PIE_FACEBOOK = f"🌐 Más chollos: {web_utm('facebook')}\n✈️ Canal de Telegram: {CANAL}"


def con_logo(foto_bytes):
    """Devuelve la foto (JPEG) con una franja inferior blanca con el logo de Chollesla (Facebook e Instagram).
    Si algo falla devuelve la foto original: una publicacion nunca se pierde por el logo."""
    try:
        from PIL import Image
        foto = Image.open(io.BytesIO(foto_bytes)).convert("RGB")
        ancho = max(foto.width, 600)
        if foto.width != ancho:
            foto = foto.resize((ancho, int(foto.height * ancho / foto.width)))
        # Telegram rechaza (PHOTO_INVALID_DIMENSIONS) fotos enormes o muy alargadas: reducir y, si hace falta, rellenar
        foto.thumbnail((2560, 2560))
        ancho = max(foto.width, 600, foto.height // 4)
        alto = max(foto.height, ancho // 4)
        if (ancho, alto) != foto.size:
            fondo = Image.new("RGB", (ancho, alto), (255, 255, 255))
            fondo.paste(foto, ((ancho - foto.width) // 2, (alto - foto.height) // 2))
            foto = fondo
        logo = Image.open(AQUI / "marca" / "logo-letras.png").convert("RGB")
        alto_barra = max(int(ancho * 0.13), 70)
        alto_logo = int(alto_barra * 0.78)
        logo = logo.resize((int(logo.width * alto_logo / logo.height), alto_logo))
        lienzo = Image.new("RGB", (foto.width, foto.height + alto_barra), (255, 255, 255))
        lienzo.paste(foto, (0, 0))
        lienzo.paste(logo, ((foto.width - logo.width) // 2, foto.height + (alto_barra - alto_logo) // 2))
        salida = io.BytesIO()
        lienzo.save(salida, "JPEG", quality=90)
        return salida.getvalue()
    except Exception as e:  # sin Pillow, foto corrupta, etc.
        print("Logo no aplicado:", e)
        return foto_bytes


def _sin_margen_blanco(foto):
    """Quita el blanco sobrante de los bordes de la foto, dejando un poco de aire, para que el producto salga mas grande."""
    from PIL import Image, ImageChops
    blanco = Image.new("RGB", foto.size, (255, 255, 255))
    caja = ImageChops.difference(foto, blanco).convert("L").point(lambda v: 255 if v > 12 else 0).getbbox()
    if not caja:
        return foto
    aire = max(foto.size) // 50
    return foto.crop((max(caja[0] - aire, 0), max(caja[1] - aire, 0), min(caja[2] + aire, foto.width), min(caja[3] + aire, foto.height)))


# Telegram en el movil recorta por arriba y por abajo las fotos cuadradas o altas; en horizontal 5:4 salen enteras (25/12/2026)
TELEGRAM_ANCHO, TELEGRAM_ALTO = 1280, 1024


def con_logo_telegram(foto_bytes):
    """Foto (JPEG) horizontal para Telegram: el producto entero y, debajo, el logo separado del borde.
    Si algo falla devuelve la foto original: una publicacion nunca se pierde por el logo."""
    try:
        from PIL import Image
        foto = _sin_margen_blanco(Image.open(io.BytesIO(foto_bytes)).convert("RGB"))
        margen, alto_logo = 24, 150
        hueco_ancho, hueco_alto = TELEGRAM_ANCHO - 2 * margen, TELEGRAM_ALTO - alto_logo - 3 * margen
        escala = min(hueco_ancho / foto.width, hueco_alto / foto.height)
        foto = foto.resize((max(round(foto.width * escala), 1), max(round(foto.height * escala), 1)), Image.LANCZOS)
        logo = Image.open(AQUI / "marca" / "logo-letras.png").convert("RGB")
        logo = logo.resize((round(logo.width * alto_logo / logo.height), alto_logo), Image.LANCZOS)
        lienzo = Image.new("RGB", (TELEGRAM_ANCHO, TELEGRAM_ALTO), (255, 255, 255))
        lienzo.paste(foto, ((TELEGRAM_ANCHO - foto.width) // 2, margen + (hueco_alto - foto.height) // 2))
        lienzo.paste(logo, ((TELEGRAM_ANCHO - logo.width) // 2, TELEGRAM_ALTO - margen - alto_logo))
        salida = io.BytesIO()
        lienzo.save(salida, "JPEG", quality=90)
        return salida.getvalue()
    except Exception as e:  # sin Pillow, foto corrupta, etc.
        print("Logo no aplicado:", e)
        return foto_bytes


def descargar(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def subir_foto_facebook(foto, campos, token, pagina="me"):
    """Sube una foto (bytes) a la pagina de Facebook con multipart. Devuelve el JSON de respuesta (con 'id')."""
    import json
    import uuid
    borde = uuid.uuid4().hex
    crlf = b"\r\n"
    cuerpo = b""
    for k, v in {**campos, "access_token": token}.items():
        cuerpo += f"--{borde}".encode() + crlf + f'Content-Disposition: form-data; name="{k}"'.encode() + crlf + crlf + str(v).encode("utf-8") + crlf
    cuerpo += (f"--{borde}".encode() + crlf + b'Content-Disposition: form-data; name="source"; filename="foto.jpg"' + crlf
               + b"Content-Type: image/jpeg" + crlf + crlf + foto + crlf + f"--{borde}--".encode() + crlf)
    req = urllib.request.Request(f"https://graph.facebook.com/v21.0/{pagina}/photos", data=cuerpo,
                                 headers={"Content-Type": f"multipart/form-data; boundary={borde}"})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.loads(r.read().decode())


def url_publica_con_logo(imagen_url, token):
    """Para Instagram (exige una URL publica): descarga la foto, le pone el logo, la sube a Facebook sin publicarla
    y devuelve su URL publica. Si algo falla devuelve la URL original: la publicacion no se pierde por el logo."""
    import json
    import urllib.parse
    try:
        foto = con_logo(descargar(imagen_url))
        sube = subir_foto_facebook(foto, {"published": "false"}, token)
        q = urllib.parse.urlencode({"fields": "images", "access_token": token})
        with urllib.request.urlopen(f"https://graph.facebook.com/v21.0/{sube['id']}?{q}", timeout=30) as r:
            imagenes = json.loads(r.read().decode()).get("images") or []
        if imagenes:
            return imagenes[0]["source"]
    except Exception as e:
        print("Foto con logo no subida, se usa la original:", e)
    return imagen_url
