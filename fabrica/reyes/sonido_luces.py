from sonido import *
DUR, LI = datos('luces'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE); B = 60 / 140
pon(fx, filtro(ruido(DUR), 100, 500) / 3, 0, .05)
for p, o, g in ((46, 0, .24), (52, -12, .12)): pon(mus, seg(midi([(a, d * .6, n + o) for a, d, n in al], p, 120, 80), 3.2), 0, g)
pon(fx, subida(120, 900, .9), 2.5, .12)
def fiesta(a, b, k=1., hi=20000):   # el villancico, en versión discoteca y clavado al compás de las luces
    d = b - a; t0 = np.ceil(a / B - 1e-6) * B; m = np.zeros((int((d + 1) * SR), 2)); L = 60 / 140
    for i in range(int(d / B) + 1):
        t = t0 - a + i * B
        if t < d: pon(m, golpe(52, .28, .35), t, .75); pon(m, filtro(ruido(.07), 6000, 14000) * env(T(.07), .002, .02), t + B / 2, .22); (i % 2 == 1) and pon(m, filtro(ruido(.16), 900, 6000) * env(T(.16), .002, .05), t, .32)
    for p, o, g in ((81, 0, .20), (38, -24, .36), (80, 12, .07)): pon(m, midi([(x + q * .5, .22, n + o) for x, dd, n in al for q in range(int(max(1, dd * 2)))], p, 140, 100)[:int(d * SR)], t0 - a, g)
    m = m[:int(d * SR)]; n = int(.012 * SR); m[-n:] *= np.linspace(1, 0, n)[:, None]
    if hi < 20000: m = np.stack([filtro(m[:, c], 30, hi) for c in (0, 1)], 1)
    pon(mus, m, a, k)
fiesta(3.4, 9.1, .62); fiesta(9.1, 12.7, .45, 260)   # dentro de casa del vecino solo llegan los graves
pon(fx, golpe(110, .15, .8), 9.18, .3); pon(fx, clic(700), 12.7, .8); pon(fx, apagon(.8), 12.72, .35)
pon(fx, grillo(.35), 13.7, .07); pon(fx, grillo(.35), 14.4, .07); pon(fx, clic(1000), 16.55, .6)
fiesta(16.6, 20.8, .68); remate(mus, fx, 20.8, 6.1, JINGLE2, 210); cierra('luces', mus, fx, DUR, LI, pan=dict(noelm=0, vecinoi=.05, noeln=0))
