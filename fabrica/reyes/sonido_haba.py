from sonido import *
DUR, LI = datos('haba'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(DECK); rr = np.random.default_rng(16)
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
tema(0, 3.4, 160, .8); pasos(3.6, 6, g=.24); mastica(fx, 3.8, 9, .22); mastica(fx, 6.25, 3, .3); pon(fx, golpe(900, .12, 1.4), 7.1, .8); pon(fx, clic(1300), 7.1, 1.0); susto(7.15, 1.6, .24); pon(fx, grillo(.4), 7.7, .08)
ten = lambda a, d, g: pon(mus, seg(midi([(0, 20, 62), (0, 20, 63), (0, 20, 74)], 44, 60, 75), d), a, g); ten(8.8, .9, .14); pon(fx, subida(500, 120, .28), 9.55, .45); pon(fx, golpe(75, .3, .3), 9.72, .7); pon(fx, grillo(.35), 10.2, .08); pasos(10.8, 5, g=.2)
silba = lambda n: [pon(fx, np.sin(2 * np.pi * np.cumsum(f + 14 * np.sin(2 * np.pi * 6 * T(.17))) / SR) * np.sin(np.pi * T(.17) / .17) ** .6, 14.05 + .2 * i, .06) for i, f in enumerate(n)]; silba((1568, 1760, 1568))
hip = lambda t, g: (pon(fx, subida(320, 1050, .11), t, g), pon(fx, plas(.05), t + .10, g)); hip(15.4, .30); hip(16.2, .36); hip(17.0, .55); ten(15.4, 1.5, .10); pon(fx, subida(700, 1900, .28), 17.02, .10); pon(fx, golpe(420, .16, 1.), 17.28, .8); pon(fx, metal(1700, .5), 17.28, .10); pon(fx, grillo(.35), 17.6, .08); trompa(19.85, .15)
remate(mus, fx, 20.8, 6.0, DECK, 203); cierra('haba', mus, fx, DUR, LI, pan=dict(noels=.05, elfok=-.25, pavok=.2))
