"""Apunta los suscriptores de los canales de Telegram cada vez que cambian (reels/suscriptores.json).

Sirve para saber después de qué publicación sube cada canal. Lee el número público de t.me: ni claves
ni datos de personas. Una fila por cambio: {"fecha": "2026-12-27 08:30 UTC", "chollesla": 193, ...}.

Uso: python3 suscriptores.py            (guarda si algo ha cambiado)
     python3 suscriptores.py --resumen  (cambios de cada canal, el último al final)
"""
import json
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

CANALES = ["chollesla", "recetasdeairfryer_es", "CholloVoltio", "chollobrico_es"]
SALIDA = Path(__file__).resolve().parent / "reels" / "suscriptores.json"


def numero(html: str):
    m = re.search(r'tgme_page_extra">\s*([\d\s\u00a0]+?)\s*subscribers?', html)
    return int(re.sub(r"\D", "", m[1])) if m else None


def leer(canal: str):
    pet = urllib.request.Request(f"https://t.me/{canal}", headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "en"})
    try:
        with urllib.request.urlopen(pet, timeout=15) as r:
            return numero(r.read().decode("utf-8", "replace"))
    except OSError as e:
        print(f"{canal}: no responde ({e})")
        return None


def main() -> None:
    filas = json.loads(SALIDA.read_text(encoding="utf-8")) if SALIDA.exists() else []
    if "--resumen" in sys.argv:
        for antes, fila in zip([{}] + filas, filas):
            print(fila["fecha"], " ".join(f"{c}={fila[c]}({fila[c] - antes.get(c, fila[c]):+d})" for c in CANALES if c in fila))
        return
    antes = {k: v for k, v in (filas[-1] if filas else {}).items() if k != "fecha"}
    # si un canal no responde se conserva su último número: un fallo de red no es una baja
    ahora = {**antes, **{c: n for c in CANALES if (n := leer(c)) is not None}}
    if ahora == antes:
        print("Sin cambios:", ahora)
        return
    filas.append({"fecha": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), **ahora})
    SALIDA.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in filas) + "\n]\n", encoding="utf-8")
    print("Apuntado:", filas[-1])


if __name__ == "__main__":
    main()
