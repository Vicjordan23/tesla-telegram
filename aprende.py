"""Los reels aprenden de lo que funciona (24/12/2026, Vic: «acciones automáticas para subir las vistas»).

metricas_meta.py apunta dos veces al día las vistas de cada reel en reels/rendimiento.json. Aquí se comparan las fórmulas
de gancho (campo «gancho» de reels/cola.json) y las que tienen más vistas suman puntos cuando Gemini propone ganchos para
los vídeos nuevos. Con menos de MINIMO vídeos de una fórmula no se toca nada. No gasta cuota ni cambia el número de vídeos.

Uso: python aprende.py    enseña la tabla
"""
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from statistics import median

RAIZ = Path(__file__).resolve().parent
RENDIMIENTO = RAIZ / "reels" / "rendimiento.json"
COLA = RAIZ / "reels" / "cola.json"
MINIMO = 5  # vídeos por fórmula antes de sacar conclusiones
MADURO = timedelta(hours=48)  # antes de dos días, las vistas aún están subiendo
TOPE = 2.0  # puntos que se suman o restan como mucho (la nota de Gemini va de 0 a 10)


def _leer(ruta, defecto):
    try:
        return json.loads(ruta.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return defecto


def apuntar(filas, ruta=RENDIMIENTO):
    """filas: [(id del reel, red, fecha ISO, vistas)]. Guarda la cifra más alta leída de cada uno."""
    datos = _leer(ruta, {})
    for id_, red, fecha, vistas in filas:
        r = datos.setdefault(id_, {"fecha": fecha})
        r[red] = max(vistas, r.get(red, 0))
    ruta.write_text(json.dumps(dict(sorted(datos.items())), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def puntos(cola, rendimiento, ahora):
    """{fórmula: puntos}. Compara la mediana de vistas de cada fórmula con la de todos los reels con gancho."""
    por = {}
    for e in cola:
        r, g = rendimiento.get(e.get("id")), e.get("gancho")
        if not r or not isinstance(g, dict) or ahora - datetime.fromisoformat(r["fecha"]) < MADURO:
            continue
        por.setdefault(g["formula"], []).append(r.get("facebook", 0) + r.get("instagram", 0))
    todas = [v for vs in por.values() for v in vs]
    base = median(todas) if todas else 0
    if not base:
        return {}
    return {f: round(max(-TOPE, min(TOPE, 2 * (median(vs) / base - 1))), 2) for f, vs in por.items() if len(vs) >= MINIMO}


def premiar(propuestos, tabla=None):
    """Suma a la nota de cada gancho propuesto lo que ha rendido su fórmula. Ante cualquier dato raro, lo deja como está."""
    if tabla is None:
        tabla = puntos(_leer(COLA, []), _leer(RENDIMIENTO, {}), datetime.now(timezone.utc))
    if not tabla or not isinstance(propuestos, list):
        return propuestos
    sale = []
    for g in propuestos:
        try:
            g = dict(g, nota=float(g.get("nota") or 0) + tabla.get(str(g["formula"]).strip(" «»\"'").lower(), 0))
        except (KeyError, TypeError, ValueError, AttributeError):
            pass
        sale.append(g)
    return sale


if __name__ == "__main__":
    print(puntos(_leer(COLA, []), _leer(RENDIMIENTO, {}), datetime.now(timezone.utc)) or f"Aún no hay {MINIMO} vídeos de ninguna fórmula.")
