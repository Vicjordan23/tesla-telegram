from sonido import *
DUR, LI = datos('robado'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE); rr = np.random.default_rng(14)
pon(fx, filtro(ruido(DUR), 200, 1400) * (.7 + .3 * np.sin(2 * np.pi * .3 * T(DUR))), 0, .07)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
tema(0, 2.9, 158, .8); pon(fx, clic(700), 3.6, .5); pon(fx, subida(180, 420, .6), 3.7, .14); pon(fx, golpe(90, .25, .5), 4.3, .4); pon(mus, seg(midi([(0, 4, n) for n in (55, 62, 67, 71, 74)], 52, 80, 95), .6), 4.25, .2)
susto(4.85, 2.1, .16); pon(fx, grillo(.4), 5.2, .09); pon(fx, grillo(.4), 5.9, .09); pon(fx, subida(400, 1300, .25), 6.3, .10); banda(7.0, 2.3, 260); pon(fx, golpe(55, .6, .6), 7.02, .8)
pasos(9.4, 5, g=.2); pasos(11.65, 7, g=.24); pon(fx, clic(1500), 11.8, .4); trompa(14.2, .15); pon(fx, grillo(.4), 15.0, .09); pon(fx, grillo(.4), 15.8, .09); pon(fx, clic(500), 16.1, .15)
pon(fx, golpe(75, .35, 1.), 17.35, .8); [pon(fx, golpe(260, .1, 1.), 17.9 + .24 * i, .5) for i in range(3)]; pon(mus, seg(midi([(0, 2, 50), (0, 2, 57), (0, 2, 62), (2, 5, 49), (2, 5, 55), (2, 5, 61)], 48, 100, 95), 2.5), 18.2, .24)
remate(mus, fx, 20.8, 6.0, JINGLE2, 203); cierra('robado', mus, fx, DUR, LI, pan=dict(noels=-.15, noelq=-.1, renol=.2))
