from sonido import *
DUR, LI = datos('celo'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE); rr = np.random.default_rng(15)
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
tema(0, 2.7, 160, .8); [pon(fx, filtro(ruido(.05), 1500, 6000) * env(T(.05), .003, .015), .3 + .21 * i, .12) for i in range(11)]
for k in range(3): pon(mus, seg(midi([(i, .3, n + k) for i, n in enumerate((43, 50, 46, 50, 43, 51))], 45, 150 + 60 * k, 90 + 6 * k), 1.15), 2.8 + 1.2 * k, .22); [pon(fx, filtro(ruido(.05), 1500, 6000) * env(T(.05), .003, .015), 2.85 + 1.2 * k + .2 / (1 + .5 * k) * i, .2) for i in range(5 + 2 * k)]; pon(fx, clic(1000), 2.8 + 1.2 * k, .4)
des = lambda d: filtro(ruido(d), 1800, 9000) * (.5 + .5 * np.sign(np.sin(2 * np.pi * np.cumsum(np.linspace(60, 140, int(d * SR))) / SR))) * np.minimum(1, np.minimum(T(d) / .02, (d - T(d)) / .05))
pon(mus, seg(midi([(0, 4, n) for n in (55, 62, 67, 71, 74, 79)], 52, 80, 105), 1.4), 6.6, .26); pon(fx, des(.5), 6.65, .5); banda(8.4, 3.1, 290); [pon(fx, des(.22 + .2 * rr.random()), 8.45 + .42 * i, .42) for i in range(7)]; [pon(fx, fru(.2), 8.55 + .3 * i, .25) for i in range(10)]
pon(fx, golpe(60, .5, .6), 11.55, .7); [pon(fx, rasca(.12), 11.75 + .3 * i, .14) for i in range(3)]; trompa(14.0, .12); pasos(14.45, 5); pon(fx, subida(400, 900, .3), 16.95, .08); pon(fx, campana(1568, 1.0), 17.5, .22); pon(fx, plas(), 17.5, .4); pon(fx, grillo(.4), 18.6, .09); pon(fx, grillo(.35), 19.4, .08)
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('celo', mus, fx, DUR, LI, pan=dict(noels=-.15, noelo=-.1, elfok=.2))
