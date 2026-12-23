"""Destacados de la semana para el mensaje fijado: los mismos que elige resumen_semanal.py."""
import publicar_siguiente as ps
import resumen_semanal


def elegir():
    return [(ps.a_espanol(p["titulo"]), ps.url_producto(p["asin"])) for p, _ in resumen_semanal.elegir()]
