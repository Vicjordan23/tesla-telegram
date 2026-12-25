from sonido import *
DUR, LI = datos('gota'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(DECK); rr = np.random.default_rng(21)
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
bor = lambda d: filtro(ruido(d), 200, 2600) * (.7 + .3 * np.sin(2 * np.pi * 5 * T(d))) * np.minimum(1, np.minimum(T(d) / .06, (d - T(d)) / .3)); glu = lambda t, g=.12: [pon(fx, subida(260 + 90 * j, 700 + 90 * j, .09), t + .12 * j, g) for j in range(3)]
got = lambda t, g=.30: pon(fx, subida(900, 1700, .06), t, g); [got(.78 + .8 * i, .34) for i in range(8)]; tema(0, 3.0, 150, .6); pasos(3.3, 5, g=.2); pon(fx, metal(2300, .4), 3.4, .10)
[pon(fx, rasca(.28), 5.8 + .36 * i, .22) for i in range(4)]; pon(fx, golpe(140, .2, .7), 6.95, .8); pon(fx, metal(1500, .7), 6.97, .20); pon(fx, bor(3.6), 7.0, .60); banda(7.4, 3.1, 285)
pon(fx, filtro(ruido(9.6), 100, 700) * (.6 + .4 * np.sin(2 * np.pi * .45 * T(9.6))), 10.6, .10); glu(10.8); glu(12.9); pon(mus, seg(midi([(i, 1.0, n) for i, n in enumerate((67, 71, 74, 71, 69, 72, 76, 72))], 11, 110, 74), 3.0), 10.7, .18); trompa(15.0, .14); glu(15.7)
pon(mus, seg(midi([(i * .5, .6, n) for i, n in enumerate((55, 62, 67, 71, 67, 62) * 3)], 21, 170, 78), 3.7), 16.45, .20); [pon(fx, plas(), 16.6 + .75 * i, .18) for i in range(5)]; glu(18.6); pon(fx, subida(900, 1350, .10), 19.6, .10); pon(fx, subida(900, 1350, .10), 19.75, .10)
remate(mus, fx, 20.2, 6.0, DECK, 203); cierra('gota', mus, fx, DUR, LI, pan=dict(noelu=.0, noelo=-.05, elfol=-.2))
