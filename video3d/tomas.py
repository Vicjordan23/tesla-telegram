"""Imprime el texto exacto que hay que pegar en AI Studio, una toma por personaje. Uso: py tomas.py"""
import sys

from voz import GUION

VOCES = {"narra": "Daro", "ramon": "Arlo", "paco": "Elio"}

sys.stdout.reconfigure(encoding="utf-8") if hasattr(sys.stdout, "reconfigure") else None
for quien, voz in VOCES.items():
    print("\n=== %s.wav · voz %s (Style: ver SERIE.md) ===" % (quien, voz))
    print(" <long pause>\n".join(g[2] for g in GUION if g[1] == quien))
