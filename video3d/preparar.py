"""Deja un ordenador listo para hacer un episodio de la serie 3D.

Uso (desde cualquier carpeta):
    py preparar.py ep4                      # crea %USERPROFILE%/proyectos/video3d_build_ep4
    py preparar.py ep4 --carpeta C:/otra    # otra carpeta de trabajo

Instala las librerías de Python y de Node, comprueba Chrome y copia las voces de
../videos/voces_nuevas/ep4/ (si ya están en Drive) a <build>/gemini/. Se puede repetir.
"""
import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CHROMES = (
    "C:/Program Files/Google/Chrome/Application/chrome.exe",
    "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe",
    str(Path.home() / "AppData/Local/Google/Chrome/Application/chrome.exe"),
)


def main():
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    episodio = sys.argv[1]
    if "--carpeta" in sys.argv:
        build = Path(sys.argv[sys.argv.index("--carpeta") + 1])
    else:
        build = Path.home() / "proyectos" / ("video3d_build_" + episodio)

    faltan = []
    npm, node = shutil.which("npm"), shutil.which("node")
    if not npm or not node:
        faltan.append("Node.js 22 o posterior (winget install OpenJS.NodeJS.LTS) y abrir otra terminal")
    else:
        version = subprocess.run([node, "--version"], stdout=subprocess.PIPE, check=True).stdout.decode().strip()
        if int(version.lstrip("v").split(".")[0]) < 22:
            faltan.append("Node.js 22 o posterior (ahora: %s)" % version)
    chrome = next((c for c in CHROMES if Path(c).exists()), None)
    if not chrome:
        faltan.append("Google Chrome (winget install Google.Chrome)")
    if faltan:
        sys.exit("Falta instalar:\n- " + "\n- ".join(faltan))

    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--disable-pip-version-check",
                    "-r", str(AQUI / "requisitos.txt")], check=True)

    (build / "gemini").mkdir(parents=True, exist_ok=True)
    shutil.copy2(AQUI / "package.json", build / "package.json")
    subprocess.run([npm, "install", "--no-audit", "--no-fund", "--loglevel", "error"], cwd=str(build), check=True)

    voces = AQUI.parent / "videos" / "voces_nuevas" / episodio
    copiadas = []
    if voces.is_dir():
        for f in voces.iterdir():
            if f.suffix in (".wav", ".json"):
                shutil.copy2(f, build / "gemini" / f.name)
                copiadas.append(f.name)

    print("Listo. Chrome:", chrome)
    print("Carpeta de trabajo:", build)
    print("Voces copiadas de Drive:", ", ".join(sorted(copiadas)) or
          "ninguna (generarlas en AI Studio: ver SERIE.md; py tomas.py da el texto)")


if __name__ == "__main__":
    main()
