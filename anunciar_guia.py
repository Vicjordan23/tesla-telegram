"""Publica en el canal principal el anuncio de una guía de la web. Uso: python anunciar_guia.py [--prueba]."""
import json
import os
import sys
import urllib.request

URL = ("https://chollesla.es/guias/regalos-para-quien-tiene-un-tesla"
       "?utm_source=telegram&utm_medium=social&utm_campaign=regalos")
TEXTO = ("\U0001F381 <b>Regalos para quien tiene un Tesla</b>\n\n"
         "Ideas de Amazon para estas Navidades, desde detalles por menos de 20 € hasta un cargador portátil, "
         "y qué comprobar para acertar con el modelo.\n\n"
         "La guía contiene enlaces de afiliado.")

cuerpo = {
    "chat_id": os.environ.get("TELEGRAM_CHAT_ID", ""),
    "text": TEXTO,
    "parse_mode": "HTML",
    "link_preview_options": {"url": URL, "prefer_large_media": True},
    "reply_markup": {"inline_keyboard": [[{"text": "\U0001F381 Ver la guía de regalos", "url": URL}]]},
}

if "--prueba" in sys.argv:
    print(TEXTO, URL, sep="\n")
    sys.exit(0)

req = urllib.request.Request(f"https://api.telegram.org/bot{os.environ['TELEGRAM_BOT_TOKEN']}/sendMessage",
                             data=json.dumps(cuerpo).encode(), headers={"Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=60) as r:
    print("OK", json.loads(r.read())["result"]["message_id"])
