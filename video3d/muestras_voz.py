"""Muestras de voz para elegir la de un personaje. Uso: py muestras_voz.py <carpeta_salida>"""
import asyncio
import sys
from pathlib import Path

import edge_tts

FRASE = "¿Una tirita de luz? ¡Esto sí que alumbra! Oye, ¿me pasas el enlace?"
# letra: (voz, velocidad, tono, nota)
CANDIDATAS = {
    "A": ("fr-FR-RemyMultilingualNeural", "+10%", "-8Hz", "Remy"),
    "B": ("de-DE-FlorianMultilingualNeural", "+10%", "-8Hz", "Florian"),
    "C": ("en-US-AndrewMultilingualNeural", "+10%", "-6Hz", "Andrew"),
    "D": ("en-US-BrianMultilingualNeural", "+10%", "-6Hz", "Brian"),
    "E": ("es-MX-JorgeNeural", "+12%", "-12Hz", "Jorge, acento mexicano"),
}


async def main(destino):
    destino.mkdir(parents=True, exist_ok=True)
    for letra, (voz, rate, pitch, _) in CANDIDATAS.items():
        archivo = destino / f"voz_ramon_{letra}.mp3"
        try:
            await edge_tts.Communicate(FRASE, voz, rate=rate, pitch=pitch).save(str(archivo))
            print(letra, voz, archivo.stat().st_size)
        except Exception as error:  # una voz retirada no debe parar las demás
            print(letra, voz, "FALLÓ:", error)


asyncio.get_event_loop().run_until_complete(main(Path(sys.argv[1])))
