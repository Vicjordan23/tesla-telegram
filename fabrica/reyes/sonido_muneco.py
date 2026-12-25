from sonido import *
DUR, LI = datos('muneco'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE); rr = np.random.default_rng(17)
pon(fx, filtro(ruido(DUR), 200, 1400) * (.7 + .3 * np.sin(2 * np.pi * .3 * T(DUR))), 0, .07)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
tema(0, 2.7, 172); [pon(fx, plas(.08), .05 + .17 * i, .2) for i in range(6)]; susto(2.85, .8, .14); pon(fx, subida(700, 300, .3), 2.95, .08); pon(fx, filtro(ruido(1.8), 300, 900) * np.sin(np.pi * T(1.8) / 1.8) ** 2, 5.8, .30); pon(fx, grillo(.4), 6.1, .09); pon(fx, grillo(.4), 6.9, .09)
[pon(fx, clic(1000 if i % 2 else 760), 7.7 + .25 * i, .4) for i in range(14)]; pon(mus, seg(midi([(i, 1.0, n) for i, n in enumerate((67, 71, 74, 71, 69, 72, 76, 72))], 10, 130, 74), 3.5), 7.6, .22)
[pon(fx, subida(500, 1100 + 300 * rr.random(), .06), 9.0 + .38 * i + .1 * rr.random(), .12) for i in range(20)]; pasos(11.3, 3, g=.2); trompa(12.75, .12); pasos(13.65, 6, g=.2); trompa(16.15, .13)
pon(fx, fru(.3), 18.2, .15); pon(fx, bip(330, .22), 18.45, .30); pon(fx, bip(233, .5), 18.72, .32); susto(18.5, 1.6, .2)
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('muneco', mus, fx, DUR, LI, pan=dict(noelt=-.15, noelq=-.1, elfok=.05))
