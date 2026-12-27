"""Sonido de los reels de Reyes: música tradicional con FluidR3, efectos sintetizados y voces."""
import numpy as np, subprocess, os, wave, mido, json, sys, re
import voces
SR = voces.SR; RAIZ = voces.RAIZ; AQUI = os.path.dirname(os.path.abspath(__file__)); SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'; rng = np.random.default_rng(7)
T = lambda d: np.arange(int(d * SR)) / SR
env = lambda t, a, d: np.minimum(1, t / a) * np.exp(-t / d)
ruido = lambda d: rng.standard_normal(int(d * SR))


def datos(n):
    d = {}; exec('\n'.join(re.findall(r'^(?:DUR = .*|LINEAS = \[(?:.|\n)*?\)\]$)', open(f'{AQUI}/{n}.py').read(), re.M)), d); return d['DUR'], d['LINEAS']


def pon(m, s, t, g=1., pan=0):
    i = int(t * SR); s = np.atleast_2d(s.T).T
    if s.shape[1] == 1: s = np.c_[s * (1 - max(0, pan)), s * (1 + min(0, pan))]
    n = min(len(s), len(m) - i); m[i:i + n] += s[:n] * g


def filtro(x, lo, hi): F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4), len(x))


def midi(notas, prog, bpm, vel=95):
    """[(tiempo, duración, nota)] -> audio"""
    mf = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); mf.tracks.append(tr); tr += [mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(bpm)), mido.Message('program_change', program=prog)]; ev = sorted([(a, 1, n) for a, d, n in notas] + [(a + d, 0, n) for a, d, n in notas], key=lambda e: (e[0], e[1])); u = 0
    for a, on, n in ev: tr.append(mido.Message('note_on' if on else 'note_off', note=n, velocity=vel if on else 0, time=int(round((a - u) * 480)))); u = a
    f = f'/tmp/m{os.getpid()}'; mf.save(f + '.mid'); subprocess.run(['fluidsynth', '-ni', '-q', '-r', str(SR), '-g', '.8', '-F', f + '.wav', SF, f + '.mid'], check=True, capture_output=True); w = wave.open(f + '.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2) / 32768; return x / max(1e-6, np.abs(x).max())


def seq(s, oct_=0, corte=1.):
    """'B4:2 A4 ...' -> notas"""
    N = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11); t = 0; r = []
    for p in s.split():
        n, _, d = p.partition(':'); d = float(d or 1)
        if n != '-': r.append((t, d * corte, 12 * (int(n[-1]) + 1) + N[n[0]] + ('#' in n) - ('b' in n) + oct_))
        t += d
    return r


# «We Three Kings» (Hopkins, 1857) y «Noche de paz» (Gruber, 1818): dominio público
REYES = 'B4:2 A4 G4:2 E4 F#4 G4 F#4 E4:3 B4:2 A4 G4:2 E4 F#4 G4 F#4 E4:3 G4:2 G4 A4:2 A4 B4:2 B4 D5 C5 B4 A4 B4 A4 G4:2 F#4 E4:3'
ESTRELLA = 'G4:2 G4 G4:2 D4 G4:2 E4 G4:3 G4:2 G4 G4:2 D4 G4:2 E4 G4:3'
NOCHE = 'G4:1.5 A4:.5 G4 E4:3 G4:1.5 A4:.5 G4 E4:3 D5:2 D5 B4:3 C5:2 C5 G4:3'


def vals(n, acordes, corte=.35):
    """bajo y acordes de vals: [(bajo, (notas))] por compás"""
    r = []
    for i in range(n): b, c = acordes[i % len(acordes)]; r += [(3 * i, corte, b)] + [(3 * i + k, corte * .8, x) for k in (1, 2) for x in c]
    return r


MENOR = [(40, (55, 59, 64)), (43, (55, 59, 64))]; MAYOR = [(43, (55, 59, 62)), (43, (55, 59, 62)), (48, (55, 60, 64)), (43, (55, 59, 62))]
clic = lambda f=1900: np.sin(2 * np.pi * f * T(.06)) * env(T(.06), .0005, .008) + filtro(ruido(.06), 1500, 8000) * env(T(.06), .0004, .006)
bip = lambda f, d=.09: np.sin(2 * np.pi * f * T(d)) * np.minimum(1, np.minimum(T(d) / .004, (d - T(d)) / .01))
def golpe(f=70, d=.4, r=.25): t = T(d); return np.sin(2 * np.pi * (f * t + 30 * (1 - np.exp(-t * 18)) / 18)) * env(t, .002, d / 4) + filtro(ruido(d), 200, 2500) * env(t, .001, .03) * r
def subida(f0, f1, d): t = T(d); return np.sin(2 * np.pi * np.cumsum(f0 * (f1 / f0) ** (t / d)) / SR) * np.sin(np.pi * t / d) ** .5
def plas(d=.12): t = T(d); return filtro(ruido(d), 300, 3000) * env(t, .002, .03)
def fru(d=.25): t = T(d); return filtro(ruido(d), 1500, 7000) * np.sin(np.pi * t / d) ** 2
def tripas(d=1.0): t = T(d); f = 70 + 28 * np.sin(2 * np.pi * 3.1 * t) + 20 * np.sin(2 * np.pi * 7.3 * t); return np.tanh(3 * np.sin(2 * np.pi * np.cumsum(f) / SR) * (.5 + .5 * np.sin(2 * np.pi * 19 * t))) * np.sin(np.pi * t / d)
def campana(f, d=1.2): t = T(d); return sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * (3 + 2 * m)) for m, a in ((1, 1), (2.76, .5), (5.4, .25))) * np.minimum(1, t / .002)
def eco(x, golpes=((.045, .3), (.09, .2), (.15, .12), (.24, .07))):
    z = np.zeros(len(x) + int(.3 * SR)); z[:len(x)] = x
    for d, k in golpes: i = int(d * SR); z[i:i + len(x)] += x * k
    return z


def cierra(n, mus, fx, dur, lineas, pan={}, lejos=('nino',), gan={}, musica=.95):
    vz = np.zeros_like(mus)
    for q, a, b, t in lineas:
        s = voces.lee(f'{RAIZ}voz/{q}.wav')[int(a * SR):int(b * SR)].copy(); k = int(.02 * SR); s[:k] *= np.linspace(0, 1, k); s[-k:] *= np.linspace(1, 0, k); s = filtro(s, 100, 10000); p = q.rstrip('0123456789')
        r = np.sqrt((s ** 2).mean()); s *= .16 / r
        if p in lejos: s = eco(filtro(s, 300, 3800)) * .75
        pon(vz, s, t, gan.get((q, a), 1), pan.get(p, 0))
    e = np.abs(vz).max(1); w = int(.12 * SR); e = np.convolve(e, np.ones(w) / w, 'same'); mix = vz + mus * (1 / (1 + 9 * e))[:, None] * musica + fx * .9; mix = mix[:int(dur * SR)]; k = int(.08 * SR); mix[-k:] *= np.linspace(1, 0, k)[:, None]; mix = np.tanh(mix * 1.15) * .9
    os.makedirs(RAIZ + 'out', exist_ok=True); c = f'{RAIZ}out/{n}_crudo.wav'
    with wave.open(c, 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', c, '-af', 'loudnorm=I=-14:TP=-1.2:LRA=9', '-ar', '48000', f'{RAIZ}out/{n}.wav'], check=True)


# villancicos de dominio público: «Jingle Bells» (Pierpont, 1857), «Deck the Halls» (tradicional galés)
JINGLE = 'B4 B4 B4:2 B4 B4 B4:2 B4 D5 G4:1.5 A4:.5 B4:4 C5 C5 C5:1.5 C5:.5 C5 B4 B4 B4:.5 B4:.5 B4 A4 A4 B4 A4:2 D5:2'
JINGLE2 = 'B4 B4 B4:2 B4 B4 B4:2 B4 D5 G4:1.5 A4:.5 B4:4 C5 C5 C5:1.5 C5:.5 C5 B4 B4 B4:.5 B4:.5 D5 D5 C5 A4 G4:4'
JMENOR = JINGLE.replace('B4', 'Bb4').replace('A4', 'A4')
DECK = 'D5:1.5 C5:.5 B4 A4 G4 A4 B4 G4 A4:.5 B4:.5 C5:.5 A4:.5 B4:1.5 A4:.5 G4 F#4 G4:2 D5:1.5 C5:.5 B4 A4 G4 A4 B4 G4 A4:.5 B4:.5 C5:.5 A4:.5 B4:1.5 A4:.5 G4 F#4 G4:2'
seg = lambda x, d: x[:int(d * SR)] * np.minimum(1, np.linspace(d / .12, 0, int(d * SR)))[:, None][:len(x)]


def marcha(n, acordes, corte=.35):
    """bajo y acordes a dos partes por compás de 4: [(bajo, (notas))]"""
    r = []
    for i in range(n): b, c = acordes[i % len(acordes)]; r += [(4 * i, corte, b), (4 * i + 2, corte, b - 5)] + [(4 * i + k, corte * .8, x) for k in (1, 3) for x in c]
    return r


SOLM = [(43, (55, 59, 62))] * 4 + [(48, (55, 60, 64)), (43, (55, 59, 62)), (45, (57, 61, 64)), (50, (57, 60, 62))]; MENM = [(43, (55, 58, 62))]
def cascabel(g=1.): t = T(.16); return sum(np.sin(2 * np.pi * f * t + i) for i, f in enumerate((5210, 6130, 7040, 7990, 9120))) / 5 * env(t, .001, .035) * g + filtro(ruido(.16), 6000, 14000) * env(t, .001, .02) * .3
def disco(d=.5): t = T(d); return filtro(ruido(d), 500, 5000) * (np.abs(np.sin(2 * np.pi * (6 * t + 9 * t * t)))) * np.minimum(1, (d - t) / .08) + subida(900, 120, d) * .5
def metal(f=1500, d=1.1): t = T(d); return sum(np.sin(2 * np.pi * f * k * t + k) / (i + 1) for i, k in enumerate((1, 1.51, 2.37, 3.13, 4.41))) * env(t, .001, .22)
def grillo(d=.5): t = T(d); return np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 32 * t) > 0) * np.sin(np.pi * t / d)
def mastica(fx, t0, n, g=.3, paso=.21):
    for i in range(n): pon(fx, filtro(ruido(.09), 900, 6500) * env(T(.09), .004, .025) * (1 + .8 * np.sign(np.sin(T(.09) * 700))), t0 + i * paso, g)


def remate(mus, fx, t0, d, tema=JINGLE2, bp=205, g=1.):
    """la despedida, siempre la misma idea: villancico alegre, cascabeles y final"""
    es = seq(tema, 0, .85)
    for p, o, k in ((61, 0, .24), (73, 12, .20), (48, 0, .20), (9, 24, .12)): pon(mus, seg(midi([(a, q, n + o) for a, q, n in es], p, bp, 105), d), t0, k * g)
    pon(mus, seg(midi(marcha(10, SOLM), 45, bp, 95), d), t0, .28 * g)
    for i in range(int(d * bp / 60)): pon(fx, cascabel(), t0 + i * 60 / bp, .10 * (1 if i % 2 else .6))


def pedo(d=.9, f=95, r=.5, cae=.55):
    """trompetilla: pulsos irregulares con boquilla que se abre y se cierra"""
    t = T(d); u = t / d; g = np.random.default_rng(int(d * 100)); w = np.interp(t, np.linspace(0, d, 24), g.uniform(-1, 1, 24)); fr = f * (1 - (1 - cae) * u) * (1 + .22 * w + .10 * np.sin(2 * np.pi * 11 * t)); ph = np.cumsum(fr) / SR; p = np.maximum(0, np.sin(2 * np.pi * ph)) ** 3 * (.75 + r * .5 * np.sin(np.pi * ph)); x = p * (1 + .5 * filtro(ruido(d), 300, 3500) / 3); x = filtro(x - x.mean(), 70, 1900) + .7 * filtro(x, 350, 900); x *= np.minimum(1, np.minimum(t / .015, (d - t) / .06)); return np.tanh(2.2 * x / np.abs(x).max())


def rasca(d=.35): t = T(d); return np.tanh(3 * np.sin(2 * np.pi * np.cumsum(420 - 260 * (t / d) ** .5) / SR)) * np.sin(np.pi * t / d) ** .5 * .4 + filtro(ruido(d), 700, 6000) * np.sin(np.pi * t / d) * .4   # disco que se para
def taladrada(d): t = T(d); f = 95 * np.minimum(1, t / .25) * (1 - .14 * np.sin(np.pi * t / d)); ph = np.cumsum(f) / SR; return np.tanh(1.6 * (np.sin(2 * np.pi * ph) + .7 * np.sin(4 * np.pi * ph) + .6 * np.sin(14 * np.pi * ph) + .35 * np.sin(22 * np.pi * ph))) * .5 * np.minimum(1, np.minimum(t / .03, (d - t) / .05)) + filtro(ruido(d), 900, 7000) * .10 * np.minimum(1, t / .3)
def calambre(d=.4): t = T(d); return (np.sign(np.sin(2 * np.pi * 100 * t)) * .5 + filtro(ruido(d), 1500, 12000) * .5) * (.4 + .6 * (np.sin(2 * np.pi * 23 * t) > -.2)) * np.minimum(1, (d - t) / .03)
def apagon(d=1.2): t = T(d); return np.sin(2 * np.pi * np.cumsum(220 * np.exp(-t * 2.6) + 24) / SR) * np.exp(-t * 1.6) + .4 * np.sin(2 * np.pi * np.cumsum(440 * np.exp(-t * 2.6) + 48) / SR) * np.exp(-t * 2.2)


def temas(mus, al=None):
    """trozos de música que se repiten en los reels: (tema, banda, pasos, trompa, susto)"""
    al = al or seq(JINGLE)
    tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
    banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
    pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
    trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
    susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
    return tema, banda, pasos, trompa, susto
def sierra(d=.21): t = T(d); return filtro(ruido(d), 900, 5200) * np.sin(np.pi * t / d) * (.7 + .3 * np.sin(2 * np.pi * 95 * t))
def chirrido(f=1500, d=.24): t = T(d); return np.sin(2 * np.pi * np.cumsum(f + 420 * np.sin(np.pi * t / d) + 60 * np.sin(2 * np.pi * 37 * t)) / SR) * np.sin(np.pi * t / d) ** .7 + filtro(ruido(d), 800, 3500) * np.sin(np.pi * t / d) * .25
