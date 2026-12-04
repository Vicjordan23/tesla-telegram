"""Publica en el canal principal el anuncio de una guía de la web.

Uso:
  python anunciar_guia.py                      -> guía de regalos (comportamiento de siempre)
  python anunciar_guia.py --guia slug1,slug2   -> las guías de anuncios_guias.json con esos slugs, una a una
  python anunciar_guia.py --lista              -> muestra los slugs disponibles
  --prueba                                     -> solo imprime, no envía nada
"""
import html
import json
import os
import sys
import time
import urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
AVISO = "La guía contiene enlaces de afiliado."


def anuncio_regalos():
    url = ("https://chollesla.es/guias/regalos-para-quien-tiene-un-tesla"
           "?utm_source=telegram&utm_medium=social&utm_campaign=regalos")
    texto = ("\U0001F381 <b>Regalos para quien tiene un Tesla</b>\n\n"
             "Ideas de Amazon para estas Navidades, desde detalles por menos de 20 € hasta un cargador portátil, "
             "y qué comprobar para acertar con el modelo.\n\n" + AVISO)
    return texto, url, "\U0001F381 Ver la guía de regalos"


def anuncio_de(g):
    url = (f"https://chollesla.es/guias/{g['slug']}"
           f"?utm_source=telegram&utm_medium=social&utm_campaign=guia-{g['campana']}")
    texto = f"{g['emoji']} <b>{html.escape(g['titulo'])}</b>\n\n{html.escape(g['texto'])}\n\n{AVISO}"
    return texto, url, f"{g['emoji']} {g['boton']}"


def cargar_guias():
    with open(os.path.join(AQUI, "anuncios_guias.json"), encoding="utf-8") as f:
        return {g["slug"]: g for g in json.load(f)}


def enviar(texto, url, boton):
    cuerpo = {
        "chat_id": os.environ.get("TELEGRAM_CHAT_ID", ""),
        "text": texto,
        "parse_mode": "HTML",
        "link_preview_options": {"url": url, "prefer_large_media": True},
        "reply_markup": {"inline_keyboard": [[{"text": boton, "url": url}]]},
    }
    req = urllib.request.Request(f"https://api.telegram.org/bot{os.environ['TELEGRAM_BOT_TOKEN']}/sendMessage",
                                 data=json.dumps(cuerpo).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        print("OK", json.loads(r.read())["result"]["message_id"])


def main():
    args = sys.argv[1:]
    prueba = "--prueba" in args
    if "--lista" in args:
        print("\n".join(cargar_guias()))
        return
    slugs = []
    if "--guia" in args:
        i = args.index("--guia")
        if i + 1 < len(args):
            slugs = [s.strip() for s in args[i + 1].split(",") if s.strip()]
        if not slugs:
            sys.exit("Falta el valor de --guia (slugs separados por comas).")
    if slugs:
        guias = cargar_guias()
        desconocidas = [s for s in slugs if s not in guias]
        if desconocidas:
            sys.exit(f"Slug sin anuncio en anuncios_guias.json: {', '.join(desconocidas)}")
        anuncios = [anuncio_de(guias[s]) for s in slugs]
    else:
        anuncios = [anuncio_regalos()]
    for n, (texto, url, boton) in enumerate(anuncios):
        if prueba:
            print(texto, url, sep="\n")
            print("---")
            continue
        if n:
            time.sleep(3)
        enviar(texto, url, boton)


if __name__ == "__main__":
    main()
