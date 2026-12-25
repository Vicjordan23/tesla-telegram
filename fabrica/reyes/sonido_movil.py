from sonido import *
DUR, LI = datos('movil'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE); rr = np.random.default_rng(24)
pon(fx, filtro(ruido(DUR), 200, 1400) * (.7 + .3 * np.sin(2 * np.pi * .3 * T(DUR))), 0, .07)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
tema(0, 3.1, 160, .8); pon(fx, bip(1175, .08), 3.3, .18); pon(fx, bip(1568, .10), 3.4, .18); [pon(fx, golpe(55, .3, .3), 3.6 + .5 * i, .4) for i in range(2)]; [pon(fx, bip(f, .13), 4.6 + .14 * i, .20) for i, f in enumerate((880, 660, 440, 220))]
susto(4.75, .8, .18); pon(fx, grillo(.4), 5.8, .09); pon(fx, subida(700, 500, .10), 6.15, .07); pon(fx, subida(500, 700, .10), 6.65, .07); pasos(7.45, 4, g=.2); pasos(9.45, 3, g=.2); pon(fx, bip(330, .16), 11.0, .22); pon(fx, bip(330, .16), 11.25, .22); trompa(11.0, .10)
pon(fx, filtro(ruido(4.2), 250, 1000) * np.sin(np.pi * T(4.2) / 4.2), 11.9, .30); [pon(fx, clic(1500), 12.15 + .449 * i, .35) for i in range(5)]; pon(mus, seg(midi([(i, 1.0, n) for i, n in enumerate((67, 71, 74, 71, 69, 72, 76, 72))], 10, 125, 74), 3.8), 12.1, .20); pon(fx, grillo(.3), 15.5, .06); trompa(18.0, .15); pon(fx, plas(.2), 19.3, .25)
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('movil', mus, fx, DUR, LI, pan=dict(noelv=-.15, noelq=-.1, renom=.2))
