from sonido import *
DUR, LI = datos('pamplona'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE); rr = np.random.default_rng(26)
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
tema(0, 3.1, 165, .8); pasos(3.2, 4, g=.2); mastica(fx, 4.6, 6, .30); [pon(mus, seg(midi([(i, .3, n) for i, n in enumerate((43, 44, 45, 46))], 45, 300, 95), .8), t, .24) for t in (6.0, 13.45)]
puf = lambda t: (pon(fx, filtro(ruido(1.7), 200, 5200) * env(T(1.7), .02, .40), t, .85), pon(fx, golpe(60, .5, .6), t, .9), pon(fx, subida(500, 120, .4), t, .12)); puf(6.78); puf(14.23); susto(6.9, 1.2, .12)
tos = lambda t, f=1: pon(fx, filtro(ruido(.16), 500 * f, 2600 * f) * env(T(.16), .005, .05), t, .40); [tos(t, 1.3) for t in (7.75, 7.98)]; pon(fx, grillo(.35), 8.35, .07); trompa(10.0, .13); pasos(10.8, 4, g=.2); mastica(fx, 12.5, 4, .30); [tos(t, 1.8) for t in (15.3, 15.5)]
pon(fx, grillo(.4), 16.4, .09); pon(fx, grillo(.4), 17.3, .09); pon(fx, plas(.2), 18.2, .3); tos(18.7, 1.3); trompa(19.1, .15)
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('pamplona', mus, fx, DUR, LI, pan=dict(noelv=.0, elfol=-.25, pavol=.2, pavoj=.2))
