from sonido import *
DUR, LI = datos('atento'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(DECK); rr = np.random.default_rng(8)
pon(fx, filtro(ruido(DUR), 200, 1400) * (.7 + .3 * np.sin(2 * np.pi * .3 * T(DUR))), 0, .07)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
tema(0, 3.0, 160, .8)
def aviso(a, b):
    for i in range(int((b - a) * 3.2) + 1): t = a + i / 3.2; t < b - .1 and [pon(fx, bip(f, .10), t + .11 * j, .12) for j, f in enumerate((988, 784))]
for a, b in ((.1, .4), (1.95, 2.9), (4.62, 4.95), (6.4, 7.0), (9.0, 9.35), (10.4, 10.9), (13.1, 13.7), (15.0, 15.25), (16.1, 16.6)): aviso(a, b)
pon(mus, seg(midi([(i, .3, n) for i, n in enumerate((43, 50, 46, 50, 43, 51))], 45, 150, 92), 1.6), 3.0, .28); trompa(8.2, .12); pon(fx, subida(700, 300, .2), 10.38, .08)
ten = lambda a, d, g: (pon(mus, seg(midi([(0, 20, 62), (0, 20, 63), (0, 20, 74)], 44, 60, 75), d), a, g), [pon(fx, golpe(55, .3, .2), a + .3 + .5 * i, .4) for i in range(int(d / .5))])
ten(11.0, 2.1, .16); pon(fx, plas(), 13.18, .4); pon(fx, subida(900, 300, .15), 13.2, .10); pon(mus, seg(midi([(i, .3, n) for i, n in enumerate((43, 44, 45, 46))], 45, 170, 90), 1.1), 13.9, .26); pon(fx, plas(), 16.08, .4); pon(fx, subida(900, 300, .15), 16.1, .10)
ten(17.0, 3.7, .10); pon(mus, seg(midi([(i * .5, .5, n) for i, n in enumerate((67, 71, 74, 71, 72, 69, 71, 67, 69, 66, 67, 62))], 72, 120, 80), 3.4), 17.2, .16); pon(fx, subida(420, 520, 1.5), 18.0, .02)
remate(mus, fx, 20.8, 6.0, DECK, 200); cierra('atento', mus, fx, DUR, LI, pan=dict(noelq=-.05, cochej=.2))
