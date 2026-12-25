from sonido import *
DUR, LI = datos('quema'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(DECK); rr = np.random.default_rng(12)
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
tema(0, 1.4, 165, .8); [pon(fx, clic(1000), .1 + .5 * i, .22) for i in range(12)]; pasos(2.4, 5, g=.2); susto(4.4, 1.8, .12); pon(fx, campana(2093, 1.2), 6.2, .35); pon(fx, campana(2637, 1.0), 6.38, .25); pon(mus, seg(midi([(0, 4, n) for n in (55, 62, 67, 71, 74, 79)], 52, 80, 100), 1.0), 6.3, .22)
trompa(8.75, .1); pon(fx, subida(300, 1500, .3), 9.72, .16); pon(fx, plas(), 9.97, .5); mastica(fx, 10.2, 3, .35); susto(11.1, 1.0, .18); pon(fx, subida(300, 2600, 1.1), 11.3, .10)
sil = lambda d: np.sin(2 * np.pi * np.cumsum(2300 + 60 * np.sin(2 * np.pi * 7 * T(d))) / SR) * np.minimum(1, np.minimum(T(d) / .15, (d - T(d)) / .2)); pon(fx, sil(2.2), 12.2, .10); pon(fx, filtro(ruido(2.3), 2500, 11000) * np.minimum(1, np.minimum(T(2.3) / .1, (2.3 - T(2.3)) / .3)), 12.2, .30)
for p, o, g in ((58, -24, .20), (45, 0, .26), (73, 12, .12)): pon(mus, seg(midi([(a, d * .4, n + o) for a, d, n in al], p, 290, 108), 2.2), 12.2, g)
pon(fx, sil(.5) * np.linspace(1, 0, int(.5 * SR)), 14.45, .05); pon(fx, grillo(.3), 14.8, .07); pon(fx, grillo(.4), 16.2, .08); pasos(17.0, 6, g=.2); mastica(fx, 19.4, 2, .3); trompa(19.3, .13)
remate(mus, fx, 20.2, 6.0, DECK, 203); cierra('quema', mus, fx, DUR, LI, pan=dict(noelr=.1, pavok=-.25, pavoj=-.2))
