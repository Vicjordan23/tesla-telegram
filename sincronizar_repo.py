"""Mantiene iguales la carpeta `proyecto/` y el repo https://github.com/Vicjordan23/tesla-telegram.

Uso:
    py sincronizar_repo.py                       # al empezar un hilo: baja lo nuevo del repo e informa
    py sincronizar_repo.py --subir "mensaje"     # al terminar: además sube los cambios de la carpeta

Reglas:
- Un archivo de la carpeta que coincide con una versión antigua del repo está desfasado: se actualiza
  (guardando copia en el clon, carpeta `.copias/`).
- Un archivo con cambios que el repo no ha visto nunca NO se pisa: se lista como pendiente de subir.
- Solo se suben código y textos (ver SUBIBLES). Nunca .env, vídeos, fotos, CSV ni nada con pinta de clave.
- El clon vive fuera de Drive, en %USERPROFILE%/proyectos/tesla-telegram.
"""
import datetime
import fnmatch
import hashlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO = "https://github.com/Vicjordan23/tesla-telegram.git"
CARPETA = Path(__file__).resolve().parent
CLON = Path.home() / "proyectos" / "tesla-telegram"
SUBIBLES = ("*.py", "*.js", "*.html", "*.json", "*.txt", "*.tsv", "*.md", "*.yml", "*.svg")
CARPETAS_SUBIBLES = ("", "tests", "reels", ".github/workflows", "videos", "videos/amazon_fotos", "video3d")
# Restos antiguos que están en la carpeta y no deben volver al repo.
EXCLUIDOS = {"productos_evdance.json", "lote3.py", ".github/workflows/publicar_x.yml", "actualizar_precios.yml", "estado.json"}
SECRETO = re.compile(
    # Los prefijos van partidos para que este archivo no se detecte a sí mismo.
    rb"ghp_[A-Za-z0-9]{20}|github" rb"_pat_[A-Za-z0-9_]{20}|[0-9]{8,10}:[A-Za-z0-9_-]{35}|EAA[A-Za-z0-9]{40}"
    rb"|IG[QA][A-Za-z0-9_-]{60}|AIza[A-Za-z0-9_-]{30}|GOC" rb"SPX-[A-Za-z0-9_-]{10}|ya29\.[A-Za-z0-9_-]{20}"
    rb"|sb_" rb"secret_[A-Za-z0-9_-]{10}|eyJ[A-Za-z0-9_-]{40,}\.eyJ"
)


def git(*args):
    r = subprocess.run(["git", "-C", str(CLON), *args], capture_output=True)
    if r.returncode:
        sys.exit(f"git {' '.join(args)} falló: {r.stderr.decode('utf-8', 'replace')[-400:]}")
    return r.stdout.decode("utf-8", "replace")


def normal(datos):
    return datos.replace(b"\r\n", b"\n")


def blob(datos):
    return hashlib.sha1(b"blob %d\0" % len(datos) + datos).hexdigest()


def es_version_antigua(nombre, datos):
    historial = set(re.findall(r"[0-9a-f]{40}", git("log", "--raw", "--no-abbrev", "--format=", "--", nombre)))
    lf = normal(datos)
    return any(blob(v) in historial for v in (datos, lf, lf.replace(b"\n", b"\r\n")))


def subible(nombre):
    p = Path(nombre)
    carpeta = p.parent.as_posix()
    carpeta = "" if carpeta == "." else carpeta
    return (
        nombre not in EXCLUIDOS
        and carpeta in CARPETAS_SUBIBLES
        and not p.name.startswith(".env")
        and any(fnmatch.fnmatch(p.name, s) for s in SUBIBLES)
    )


def main():
    mensaje = None
    if "--subir" in sys.argv:
        resto = sys.argv[sys.argv.index("--subir") + 1:]
        mensaje = resto[0] if resto else "Cambios desde la carpeta del proyecto"

    if not (CLON / ".git").exists():
        CLON.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "clone", "-q", REPO, str(CLON)], check=True)
    git("pull", "-q", "--ff-only")

    sello = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    en_repo = [f for f in git("ls-files").splitlines() if "__pycache__" not in f]
    bajados, pendientes = [], []
    for nombre in en_repo:
        origen, destino = CLON / nombre, CARPETA / nombre
        if destino.exists():
            local = destino.read_bytes()
            if normal(local).rstrip() == normal(origen.read_bytes()).rstrip():
                continue
            if not es_version_antigua(nombre, local):
                pendientes.append(nombre)
                continue
            copia = CLON / ".copias" / sello / nombre
            copia.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(destino, copia)
        destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(origen, destino)
        bajados.append(nombre)

    nuevos = []
    for carpeta in CARPETAS_SUBIBLES:
        base = CARPETA / carpeta
        if not base.is_dir():
            continue
        for p in base.iterdir():
            nombre = p.relative_to(CARPETA).as_posix()
            if p.is_file() and nombre not in en_repo and subible(nombre):
                nuevos.append(nombre)

    print(f"Repo → carpeta: {len(bajados)} actualizados" + (": " + ", ".join(bajados) if bajados else ""))
    por_subir = pendientes + sorted(nuevos)
    if not por_subir:
        print("Carpeta → repo: nada pendiente. Todo igual.")
        return
    print(f"Solo en la carpeta o distintos al repo: {len(por_subir)}: " + ", ".join(por_subir))
    if mensaje is None:
        print('Para subirlos: py sincronizar_repo.py --subir "mensaje"')
        return

    for nombre in por_subir:
        if SECRETO.search((CARPETA / nombre).read_bytes()):
            sys.exit(f"No se sube nada: {nombre} parece contener una clave.")
    for nombre in por_subir:
        destino = CLON / nombre
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(normal((CARPETA / nombre).read_bytes()))
        git("add", "--", nombre)
    if not git("diff", "--cached", "--name-only").strip():
        print("Nada que confirmar.")
        return
    # En un ordenador recién montado git no tiene autor configurado: se usa el anónimo de GitHub.
    for variable, valor in (("NAME", "Vicjordan23"), ("EMAIL", "Vicjordan23@users.noreply.github.com")):
        for rol in ("AUTHOR", "COMMITTER"):
            clave = "user." + variable.lower()
            if not subprocess.run(["git", "-C", str(CLON), "config", clave], capture_output=True).stdout.strip():
                os.environ.setdefault(f"GIT_{rol}_{variable}", valor)
    git("commit", "-q", "-m", mensaje)
    git("pull", "-q", "--rebase")
    git("push", "-q")
    print("Subido: " + git("log", "-1", "--format=%h %s").strip())


if __name__ == "__main__":
    main()
