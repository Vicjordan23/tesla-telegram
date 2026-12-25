from sonido import *
DUR, LI = datos('nevera'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE); rr = np.random.default_rng(2)
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
abre = lambda t: (pon(fx, filtro(ruido(.25), 300, 2500) * env(T(.25), .02, .07), t, .30), pon(fx, golpe(95, .2, .4), t, .25)); cierra_ = lambda t: (pon(fx, golpe(75, .3, .6), t, .6), pon(fx, metal(1900, .3), t + .02, .03)); zum = lambda a, b: pon(fx, np.sin(2 * np.pi * 100 * T(b - a)) * .6 + np.sin(2 * np.pi * 200 * T(b - a)) * .3, a, .05)
pizz = lambda a, d, ns, g=.26: pon(mus, seg(midi([(i, .3, n) for i, n in enumerate(ns)], 45, 130, 95), d), a, g)
pizz(0, 2.9, (43, 50, 46, 50, 43, 51)); [pon(fx, golpe(140, .08, .3), .15 + .29 * i, .14) for i in range(5)]
abre(1.75); zum(1.8, 5.8); pon(mus, seg(midi([(0, 6, n) for n in (55, 62, 67, 71, 74)], 52, 80, 95), 1.8), 1.85, .22)
pon(fx, grillo(.35), 3.5, .07); pon(fx, grillo(.35), 4.9, .06); cierra_(5.88); pizz(6.0, 1.7, (43, 50, 46, 50)); [pon(fx, golpe(140, .08, .3), 6.05 + .26 * i, .14) for i in range(3)]; pon(fx, subida(400, 900, .14), 7.05, .07)
abre(7.6); zum(7.6, 11.1); pon(mus, seg(midi([(0, 6, n) for n in (55, 62, 67, 71, 74)], 52, 80, 95), 1.2), 7.65, .2); pon(fx, plas(), 8.45, .12); pon(fx, golpe(200, .08, .3), 9.45, .2); pon(fx, tripas(.7), 9.95, .14); trompa(10.35, .09)
cierra_(11.12); pon(fx, clic(900), 11.6, .12); pon(fx, clic(900), 11.9, .12); abre(12.25); zum(12.3, 20.0); susto(12.35, 1.0, .26); pon(fx, metal(2600, .8), 12.4, .10)
pon(fx, grillo(.4), 13.1, .07); pon(fx, subida(700, 300, .25), 15.75, .08); trompa(16.3, .12); pizz(17.7, 1.9, (43, 42, 41, 40), .22)
pon(fx, filtro(np.sin(2 * np.pi * np.cumsum(180 + 60 * np.sin(2 * np.pi * 1.5 * T(1.1))) / SR) * ruido(1.1), 200, 1500) * .6, 18.6, .2); cierra_(19.75)
remate(mus, fx, 20.4, 5.9, JINGLE2, 205); cierra('nevera', mus, fx, DUR, LI, pan=dict(noelo=.0, pavoj=.15))
