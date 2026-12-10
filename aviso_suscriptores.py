"""Aviso diario por privado al creador del canal: cuántos suscriptores hay en cada canal y cuántos nuevos.
No necesita ningún ID personal guardado: el creador se obtiene con getChatAdministrators. El creador tiene que haber
pulsado «Iniciar» en el bot. Envía una vez al día a partir de las 21:00 (Madrid). Uso: aviso_suscriptores.py [--ahora]"""
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ESTADO = Path(__file__).with_name("suscriptores_estado.json")
HORA = 21


def api(metodo, **datos):
    url = f"https://api.telegram.org/bot{os.environ['TELEGRAM_BOT_TOKEN']}/{metodo}"
    try:
        with urllib.request.urlopen(url, urllib.parse.urlencode(datos).encode(), timeout=30) as r:
            return json.load(r)["result"]
    except urllib.error.HTTPError as e:  # nunca imprimir la URL: lleva el token
        raise RuntimeError(f"{metodo}: {e.code} {e.read().decode('utf-8', 'replace')[:200]}") from None


def madrid():
    try:
        from zoneinfo import ZoneInfo
        return datetime.now(ZoneInfo("Europe/Madrid"))
    except Exception:  # equipo sin zonas horarias
        return datetime.now(timezone(timedelta(hours=1)))


def mensaje(nombres, ahora, antes):
    lineas = ["📊 Suscriptores de tus canales"]
    for clave, nombre in nombres:
        n = ahora[clave]
        if clave not in antes:
            lineas.append(f"{nombre}: {n}")
            continue
        d = n - antes[clave]
        cambio = f"{d} nuevos" if d > 0 else (f"{-d} menos" if d < 0 else "sin cambios")
        lineas.append(f"{nombre}: {n} ({cambio})")
    return "\n".join(lineas)


def main():
    hoy = madrid()
    estado = json.loads(ESTADO.read_text(encoding="utf-8")) if ESTADO.exists() else {}
    fecha = hoy.strftime("%Y-%m-%d")
    if "--ahora" not in sys.argv and (hoy.hour < HORA or estado.get("fecha") == fecha):
        return
    principal = os.environ["TELEGRAM_CHAT_ID"]
    canales = [("es", "Tesla Accesorios", principal),
               ("en", "Inglés", os.environ.get("TELEGRAM_CHAT_EN") or "@TeslaAccessoriesDeals")]
    cuentas = {clave: api("getChatMemberCount", chat_id=chat) for clave, _, chat in canales}
    creador = next((a["user"]["id"] for a in api("getChatAdministrators", chat_id=principal) if a["status"] == "creator"), None)
    if creador is None:
        print("No se encuentra el creador del canal.")
        return
    try:
        api("sendMessage", chat_id=creador, text=mensaje([(c, n) for c, n, _ in canales], cuentas, estado.get("cuentas", {})))
    except RuntimeError as e:
        if " 403 " in str(e) or "chat not found" in str(e):
            print("El creador aún no ha pulsado «Iniciar» en el bot; se reintentará.")
            return
        raise
    ESTADO.write_text(json.dumps({"fecha": fecha, "cuentas": cuentas}) + "\n", encoding="utf-8")
    print("Aviso de suscriptores enviado.")


if __name__ == "__main__":
    main()
