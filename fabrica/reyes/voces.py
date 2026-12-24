"""Trozos de voz: corta por silencios y saca la apertura de boca de cada personaje."""
import numpy as np, subprocess, os
SR = 48000
RAIZ = os.environ.get('REYES_W', '/home/user/w/r/')


def lee(f):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout; x = np.frombuffer(r, np.float32).astype(float); return x / np.abs(x).max()


def trozos(x, hueco=.42, um=.02):
    """[(inicio, fin)] de lo que suena entre silencios de al menos `hueco` segundos"""
    n = SR // 100; e = np.sqrt(np.convolve(x * x, np.ones(n * 3) / n / 3, 'same'))[::n]; on = np.where(e > um)[0]; sal = []
    for i in on:
        if sal and i - sal[-1][1] < hueco * 100: sal[-1][1] = i
        else: sal.append([i, i])
    return [(max(0, a / 100 - .04), b / 100 + .10) for a, b in sal if b - a > 8]


def apertura(lineas, dur, dirv=None):
    """lineas: [(personaje, a, b, momento)] -> {personaje: lista a 100 Hz de 0 a 1}"""
    sal = {}
    for q, a, b, t in lineas:
        x = lee(f'{dirv or RAIZ + "voz/"}{q}.wav')[int(a * SR):int(b * SR)]; n = SR // 100; e = np.array([np.sqrt((x[i:i + n * 3] ** 2).mean()) for i in range(0, len(x) - n * 3, n)]); e = np.clip(e / (np.percentile(e, 92) + 1e-6), 0, 1.1) ** .8; e = np.convolve(e, np.ones(4) / 4, 'same'); e[e < .12] = 0
        v = sal.setdefault(q.rstrip('0123456789'), np.zeros(int(dur * 100) + 5)); i = int(t * 100); m = min(len(e), len(v) - i); v[i:i + m] = np.maximum(v[i:i + m], e[:m])
    return {k: [round(float(x), 2) for x in v] for k, v in sal.items()}


if __name__ == '__main__':
    import glob
    for f in sorted(glob.glob(RAIZ + 'voz/*.wav')): print(os.path.basename(f), [(round(a, 2), round(b, 2)) for a, b in trozos(lee(f))])
