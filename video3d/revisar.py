"""Control de calidad del MP4. Uso: py revisar.py <carpeta_build> [video.mp4]"""
import json
import re
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from PIL import Image

build = Path(sys.argv[1])
video = Path(sys.argv[2]) if len(sys.argv) > 2 else build / "video.mp4"
ff = imageio_ffmpeg.get_ffmpeg_exe()


def correr(*a):
    p = subprocess.run([ff, "-hide_banner", *a], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.stdout, p.stderr.decode("utf-8", "replace")


_, info = correr("-i", str(video))
print("\n".join(l.strip() for l in info.splitlines() if "Duration" in l or "Stream" in l))
print("tamaño MB:", round(video.stat().st_size / 1e6, 1))

crudo, _ = correr("-v", "error", "-i", str(video), "-vf", "scale=90:160", "-pix_fmt", "gray", "-f", "rawvideo", "-")
f = np.frombuffer(crudo, np.uint8).reshape(-1, 160, 90).astype(np.int16)
luz = f.mean(axis=(1, 2))
dif = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
print("fotogramas:", len(f), "· negros (<8):", int((luz < 8).sum()), "· quemados (>225):", int((luz > 225).sum()))
quietos, racha = [], 0
for i, d in enumerate(dif):
    racha = racha + 1 if d < 0.05 else 0
    if racha == 30:
        quietos.append(round((i - 29) / 30, 1))
print("congelados >1 s en:", quietos or "ninguno")
datos = json.loads((build / "web" / "timeline.json").read_text(encoding="utf-8"))
print("segundos oscuros (media<22):", sorted({int(i / 30) for i in np.where(luz < 22)[0]}))

_, vol = correr("-i", str(video), "-af", "ebur128=peak=true", "-f", "null", "-")
for clave in (r"I:\s+(-?[\d.]+) LUFS", r"Peak:\s+(-?[\d.]+) dBFS"):
    m = re.findall(clave, vol)
    print(clave.split(":")[0], m[-1] if m else "?")
_, sil = correr("-i", str(video), "-af", "silencedetect=n=-38dB:d=0.6", "-f", "null", "-")
print("silencios >0,6 s:", re.findall(r"silence_start: ([\d.]+)", sil) or "ninguno")
palabras = sum(len(l["palabras"]) for l in datos["lineas"])
guion = sum(len(l["texto"].split()) for l in datos["lineas"])
print("palabras con tiempo:", palabras, "/ palabras del guion:", guion)
print("palabras/segundo:", round(guion / datos["final"], 2))

for viejo in (build / "fotos").glob("f*.jpg"):
    viejo.unlink()
correr("-v", "error", "-i", str(video), "-vf", "fps=1", "-start_number", "0", str(build / "fotos" / "f%03d.jpg"))
subprocess.run([sys.executable, str(Path(__file__).with_name("hoja.py")), str(build), "9"], check=True)
