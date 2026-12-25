from sonido import *
DUR, LI = datos('tornillo'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE); rr = np.random.default_rng(31)
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
puerta = lambda t: (pon(fx, golpe(75, .35, .5), t, .55), pon(fx, clic(1200), t - .05, .4))
tema(0, 3.4, 160, .8); [pon(fx, clic(1700 if i % 2 else 2100), 3.7 + .5 * i, .32) for i in range(4)]; pon(fx, campana(523, 1.6), 3.65, .10); pasos(3.8, 4, g=.18); puerta(5.7)
banda(5.9, 3.6, 220, .8); [pon(fx, golpe(90, .15, .5), 5.9 + .35 * i, .34) for i in range(8)]; [pon(fx, golpe(300 + 40 * i, .10, 1), 6.1 + .55 * i, .14) for i in range(5)]; pon(fx, golpe(60, .5, .9), 9.35, .6)
pon(fx, campana(2093, .7), 9.75, .14); pasos(12.25, 3, g=.2); pon(fx, grillo(.4), 14.7, .10); trompa(15.0, .11); pon(fx, grillo(.4), 16.0, .09)
pasos(16.7, 5, g=.18); [pon(fx, golpe(90, .15, .5), 18.95 + .35 * i, .3) for i in range(3)]; puerta(19.75); pon(fx, grillo(.3), 20.0, .05)
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('tornillo', mus, fx, DUR, LI, pan=dict(noelx=-.15, elfom=.25, noelo=-.1))
