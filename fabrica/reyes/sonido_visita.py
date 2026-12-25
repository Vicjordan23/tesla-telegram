from sonido import *
DUR, LI = datos('visita'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(DECK); rr = np.random.default_rng(13)
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
tema(0, 3.2, 172); pon(fx, cascabel(), .1, .3); pon(fx, cascabel(), .4, .3); pasos(3.4, 4); pon(fx, grillo(.3), 4.95, .07); banda(5.4, 2.55, 200)
[pon(fx, plas(.08), 5.55 + .22 * i, .2) for i in range(9)]; pon(fx, filtro(ruido(2.0), 300, 1500) * .5, 5.5, .18); pon(fx, clic(900), 7.95, .9); pon(fx, golpe(120, .2, .6), 7.96, .5); pon(fx, calambre(.45), 8.05, .35); pon(fx, apagon(1.4), 8.3, .55); pon(fx, golpe(50, .5, .5), 8.3, .7)
pon(fx, grillo(.4), 9.3, .10); pon(fx, grillo(.4), 10.0, .10); pon(fx, grillo(.35), 11.05, .07); pon(fx, bip(1175, .08), 13.05, .16); pon(fx, bip(1568, .12), 13.15, .16); trompa(14.65, .15)
pon(mus, seg(midi([(i, 1.0, n) for i, n in enumerate((67, 71, 74, 71, 67, 71, 74, 71))], 10, 105, 72), 4.2), 15.9, .20)
ron = lambda d: filtro(ruido(d), 60, 520) * (.55 + .45 * np.sign(np.sin(2 * np.pi * 24 * T(d)))) * np.sin(np.pi * T(d) / d) ** 1.5; [pon(fx, ron(1.1), 16.1 + 1.85 * i, .55) for i in range(2)]; [pon(fx, subida(700, 380, .8), 17.2 + 1.85 * i, .035) for i in range(2)]
pon(fx, bip(1568, .08), 20.0, .2)
remate(mus, fx, 20.2, 6.0, DECK, 203); cierra('visita', mus, fx, DUR, LI, pan=dict(noels=-.15, noelq=-.1, elfok=.2))
