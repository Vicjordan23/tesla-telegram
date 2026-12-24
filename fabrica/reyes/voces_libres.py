"""Voces gratis y sin cupo diario con Qwen3-TTS VoiceDesign (Apache 2.0), en el procesador. Uso: voces_libres.py <carpeta> <semilla...>

voces_libres.json: {"nombre": ["descripción de la voz", ["frase", ...]]}. Las frases de un personaje van en una sola petición para que la voz no cambie."""
import sys, os, json, time, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
AQUI = os.path.dirname(os.path.abspath(__file__)); SAL = sys.argv[1]; os.makedirs(SAL, exist_ok=True)
torch.set_num_threads(os.cpu_count()); m = Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign', device_map='cpu', dtype=torch.float32)
for semilla in sys.argv[2:]:
    for n, (estilo, frases) in json.load(open(AQUI + '/voces_libres.json', encoding='utf-8')).items():
        try:
            torch.manual_seed(int(semilla)); t = time.time(); w, sr = m.generate_voice_design(text='\n\n'.join(frases), language='Spanish', instruct=estilo, max_new_tokens=900); sf.write(f'{SAL}/{n}_{semilla}.wav', w[0], sr); print(n, semilla, round(len(w[0]) / sr, 1), 's de voz en', round(time.time() - t), 's', flush=True)
        except Exception as e: print('::warning::', n, semilla, e, flush=True)
