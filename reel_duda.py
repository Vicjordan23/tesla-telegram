"""Reel que contesta una duda de dueños de Tesla enseñando la página de la web que la resuelve (24/12/2026).

Los vídeos que cuentan algo o presentan la web se ven mucho más que los de producto (YouTube, 24/12: 137-764 vistas
frente a 3-14), y el único que trajo visitas presentaba la web (6/12). Sale los días de DIAS a la primera hora, en lugar
de un reel de producto, y no lleva precios. Las dudas están en fabrica/dudas/dudas.json y las fotos de las páginas en
fabrica/dudas/capturas (las hace fabrica/dudas/capturar.js).

    python3 reel_duda.py --prueba DIR [SLUG]    monta uno en DIR sin publicar nada
"""
import json
import os
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
FABRICA = AQUI / "fabrica"
DUDAS = FABRICA / "dudas"
DESDE = "2026-12-26"
DIAS = (0, 2, 4, 5)  # lunes, miércoles, viernes y sábado; el domingo sale reel_web.py


def toca(hoy):
    return hoy >= DESDE and date.fromisoformat(hoy).weekday() in DIAS


def turno(hoy):
    """0, 1, 2… un número seguido por cada día de reel de duda, desde el primero."""
    numero = lambda d: (d.toordinal() - 1) // 7 * len(DIAS) + sum(x < d.weekday() for x in DIAS)
    return numero(date.fromisoformat(hoy)) - numero(date.fromisoformat(DESDE))


def dudas():
    return json.loads((DUDAS / "dudas.json").read_text(encoding="utf-8"))


def elegir(hoy):
    lista = dudas()
    return lista[turno(hoy) % len(lista)]


def guion(hoy, duda, carpeta):
    from reels_dia import SITIOS, plano
    cfg, n = SITIOS["tesla"], turno(hoy)
    nombre = carpeta.name
    p = lambda k, mov, **extra: plano(carpeta, k, mov, **extra)
    (una, rotulo_una), (otra, rotulo_otra) = duda["lineas"]
    lineas = [
        {"id": "gancho", "voz": "narra", "pausa": 0.1, "texto": duda["voz"],
         "planos": [p(1, "acerca", rotulo={"txt": duda["pantalla"], "estilo": "gancho", "chip": "CHOLLESLA.ES", "fijo": True, "y": 0.235})]},
        {"id": "l0", "voz": "narra", "texto": una,
         "planos": [p(1, "sube", efecto="destello", sonido="golpe", rotulo={"txt": rotulo_una, "estilo": "beneficio"})]},
        {"id": "l1", "voz": "narra", "texto": otra, "planos": [p(2, "der", rotulo={"txt": rotulo_otra, "estilo": "beneficio"})]},
        {"id": "l2", "voz": "narra", "texto": "Lo tienes paso a paso, y gratis, en {chollesla.es|chollesla punto es}.", "planos": [p(3, "izq")]},
        # En TikTok e Instagram no hay enlace en el texto: la gente llega buscando el nombre en Google
        {"id": "cierre", "voz": "narra", "texto": "Busca {Chollesla|chollesla} en Google, y mándaselo a quien tenga un Tesla.",
         "planos": [p(4, "acerca", modo="cierre")]},
    ]
    return {
        "titulo": duda["titulo"], "estilo": "viral", "marca": "tesla", "fecha": hoy, "sin_telegram": True,
        "producto": {"promo": True, "campana": "real-" + nombre},
        "resumen": f"{duda['titulo']} {una} {otra} Guárdalo para cuando te haga falta.",
        "imagenes": "Imágenes: capturas de chollesla.es, con datos del manual de Tesla",
        "fotos_origen": f"Capturas de https://chollesla.es/tu-tesla/{duda['slug']}", "datos": [],
        "voces": {"narra": {"gemini": cfg["voces"][n % len(cfg["voces"])], "ritmo": 1.0, "rate": "+8%", "edge": cfg["edge"][0],
                            "estilo": cfg["locutor"] + ": como quien le da un buen truco a un amigo; vocaliza bien el nombre de la web. Nada de teletienda."}},
        "musica": [{"estilo": ["alegre", "electronica", "aventura"][n % 3]}], "cola": 0.8, "lineas": lineas}


def montar(hoy, destino, solo=None):
    """Monta el vídeo en `destino` y devuelve (textos por red, título de YouTube)."""
    from PIL import Image, ImageOps
    from publicar_reels import seccion
    duda = next(d for d in dudas() if d["slug"] == solo) if solo else elegir(hoy)
    nombre = "duda-" + duda["slug"]
    carpeta = FABRICA / "reales" / nombre
    shutil.rmtree(carpeta, ignore_errors=True)
    (carpeta / "fotos").mkdir(parents=True)
    for k in range(1, 5):
        foto = Image.open(DUDAS / "capturas" / f"{duda['slug']}-{k}.jpg").convert("RGB")
        if k < 4:  # margen blanco: el montador mueve la foto y cortaba el texto por los lados
            foto = ImageOps.expand(foto, (100, 80), "white")
        foto.save(carpeta / "fotos" / f"a{k:02d}.jpg", quality=90)
    g = guion(hoy, duda, carpeta)
    (carpeta / "guion.json").write_text(json.dumps(g, ensure_ascii=False, indent=1), encoding="utf-8")
    base = FABRICA / "PUBLICAR" / f"real-{nombre}"
    for ext in (".mp4", ".txt"):
        base.with_suffix(ext).unlink(missing_ok=True)
    for voz in ("auto", "edge"):  # si el montador rechaza la voz de Gemini, se repite con la de Edge
        subprocess.run([sys.executable, str(FABRICA / "reales" / "montar.py"), "video", nombre], env=dict(os.environ, VOZ_PROVEEDOR=voz))
        if base.with_suffix(".mp4").exists():
            break
    else:
        raise RuntimeError("el montador no ha dado un vídeo publicable")
    shutil.move(str(base.with_suffix(".mp4")), str(destino))
    # El enlace va a la página de la duda, no a la portada
    texto = base.with_suffix(".txt").read_text(encoding="utf-8").replace("https://chollesla.es/?", f"https://chollesla.es/tu-tesla/{duda['slug']}?")
    return {red: seccion(texto, red) for red in ("facebook", "instagram", "tiktok")}, (g["titulo"] + " #Shorts")[:99]


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] != "--prueba":
        sys.exit(__doc__)
    from reels_dia import ahora_madrid, preparar_gemini
    preparar_gemini()
    carpeta_, solo_ = Path(sys.argv[2]), sys.argv[3] if len(sys.argv) > 3 else None
    carpeta_.mkdir(parents=True, exist_ok=True)
    textos, titulo_ = montar(max(ahora_madrid().strftime("%Y-%m-%d"), DESDE), carpeta_ / "duda.mp4", solo_)
    (carpeta_ / "duda.json").write_text(json.dumps(dict(textos, titulo=titulo_), ensure_ascii=False, indent=1), encoding="utf-8")
    print(titulo_, textos["facebook"], sep="\n")
