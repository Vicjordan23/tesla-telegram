#!/usr/bin/env python3
"""Publica por Buffer (shareNow, sin usar la cola de 10) el carrusel cuya hora toque, en Instagram, Facebook y TikTok.

Lee carruseles/AAAA-MM-DD/textos.json (lo crea carrusel.py) y las imagenes de esa carpeta, ya en el repositorio publico.
Lo lanza publicar.yml cada 30 minutos. carruseles/publicados.json evita repetir y guarda los errores.
"""
import os
import subprocess

from publicar_reels import AQUI, Fallo, ahora_madrid, escribir, leer
from publicar_tiktok import MUTACION, pedir

CANALES = {"instagram": "6b0ed1f18541f09ecb094df9", "facebook": "6b0ed1138541f09ecb09470b",
           "tiktok": "6b0ed0588541f09ecb094131"}
# Stories (sin enlace pulsable: la publicacion automatica no lo admite). Margen mayor para recuperar las atrasadas.
HISTORIAS = {"instagram_story": "instagram", "facebook_story": "facebook"}
ESTADO = AQUI / "carruseles" / "publicados.json"


def guardar(estado):
    escribir(ESTADO, estado)
    if not os.environ.get("GUARDAR_GIT"):
        return
    for orden in (["add", "carruseles/publicados.json"], ["commit", "-m", "Carrusel: estado de publicacion"],
                  ["pull", "--rebase"], ["push"]):
        subprocess.run(["git", *orden], cwd=str(AQUI), check=True, timeout=60)


def entrada(red, c, fecha):
    base = f"https://raw.githubusercontent.com/{os.environ['GITHUB_REPOSITORY']}/main/carruseles/{fecha}/{c['slug']}"
    if red in HISTORIAS:
        canal = HISTORIAS[red]
        meta = {"type": "story", "shouldShareToFeed": False} if canal == "instagram" else {"type": "story"}
        return {"channelId": CANALES[canal], "schedulingType": "automatic", "mode": "shareNow", "needsApproval": False,
                "metadata": {canal: meta}, "assets": [{"image": {"url": f"{base}/story.jpg"}}]}
    meta = {"instagram": {"type": "post", "shouldShareToFeed": True}, "facebook": {"type": "post"},
            "tiktok": {"title": c["titulo"][:90], "isBrandedContent": True}}[red]
    return {"channelId": CANALES[red], "text": c["fb" if red == "facebook" else "ig"], "schedulingType": "automatic",
            "mode": "shareNow", "needsApproval": False, "metadata": {red: meta},
            "assets": [{"image": {"url": f"{base}/{i}.jpg"}} for i in range(1, c["paginas"] + 1)]}


def main():
    if not os.environ.get("BUFFER_API_KEY"):
        raise Fallo("Falta el secreto BUFFER_API_KEY")
    ahora = ahora_madrid()
    fecha, minutos = ahora.strftime("%Y-%m-%d"), ahora.hour * 60 + ahora.minute
    estado = leer(ESTADO, {})
    errores = []
    for c in leer(AQUI / "carruseles" / fecha / "textos.json", []):
        h, m = map(int, c["hora"].split(":"))
        retraso = minutos - (h * 60 + m)
        historia = (AQUI / "carruseles" / fecha / c["slug"] / "story.jpg").exists()
        for red in [*CANALES, *(HISTORIAS if historia else [])]:
            if not 0 <= retraso < (180 if red in HISTORIAS else 55):
                continue
            clave = f"{fecha}/{c['slug']}/{red}"
            if estado.get(clave, {}).get("estado") in ("enviado", "revisar"):
                continue
            estado[clave] = {"estado": "revisar"}
            guardar(estado)
            try:
                r = pedir(MUTACION, {"input": entrada(red, c, fecha)})["createPost"]
                if not r.get("post"):
                    raise Fallo(f"Buffer rechazo: {r.get('message')}")
                estado[clave] = {"estado": "enviado", "id": r["post"]["id"]}
            except Fallo as e:
                estado[clave] = {"estado": "error", "motivo": str(e)[:300]}
                errores.append(f"{clave}: {e}")
            guardar(estado)
    if errores:
        raise Fallo("; ".join(errores))


if __name__ == "__main__":
    try:
        main()
    except Fallo as e:
        raise SystemExit(f"::error::{e}")
