from sonido import *
DUR, LI = datos('huella'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(DECK); rr = np.random.default_rng(18)
pon(fx, filtro(ruido(DUR), 200, 1400) * (.7 + .3 * np.sin(2 * np.pi * .3 * T(DUR))), 0, .07)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
tema(0, 2.6, 165, .8); chi = lambda t, g=.12: pon(fx, subida(1500, 2500, .14), t, g); [chi(.15 + .24 * i) for i in range(6)]; [pon(fx, campana(f, .8), 2.3 + .08 * i, .12) for i, f in enumerate((2093, 2637, 3136))]
pasos(2.8, 4, g=.2); boc = lambda t, d=.45: pon(fx, filtro(np.sign(np.sin(2 * np.pi * 392 * T(d))) + np.sign(np.sin(2 * np.pi * 494 * T(d))), 250, 2600) * np.minimum(1, np.minimum(T(d) / .02, (d - T(d)) / .05)), t, .20)
pon(fx, plas(), 4.7, .6); boc(4.78); susto(4.8, .6, .2); banda(5.4, 1.9, 260, .8); [chi(7.45 + .13 * i, .16) for i in range(8)]; [pon(fx, campana(f, .8), 8.5 + .08 * i, .12) for i, f in enumerate((2093, 2637, 3136))]; pasos(9.0, 3, g=.2); [pon(fx, plas(), 10.5 + .02 * i, .5) for i in range(3)]
[pon(mus, seg(midi([(i * .5, .3, 36 if i % 2 == 0 else 42) for i in range(8)] , 118, 140, 100), .7), 10.6, .35)]; banda(11.2, 1.7, 290, .9); des = lambda d: filtro(ruido(d), 1800, 9000) * (.6 + .4 * np.sin(2 * np.pi * 40 * T(d))) * np.minimum(1, (d - T(d)) / .05); [pon(fx, des(.3), 13.05 + .2 * i, .28) for i in range(3)]; pasos(13.7, 5, g=.2)
pon(fx, grillo(.35), 16.1, .08); pon(mus, seg(midi([(i, .3, n) for i, n in enumerate((43, 44, 45, 46, 47))], 45, 170, 90), 1.7), 16.5, .24); pon(fx, plas(), 18.3, .7); pon(fx, subida(900, 300, .15), 18.32, .14); [pon(fx, bip(1000, .22), 18.7 + .42 * i, .14) for i in range(3)]; trompa(19.1, .15)
remate(mus, fx, 20.2, 6.0, DECK, 203); cierra('huella', mus, fx, DUR, LI, pan=dict(noelt=-.15, noelq=-.1, renol=.2))
