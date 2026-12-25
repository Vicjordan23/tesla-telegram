from sonido import *
DUR, LI = datos('hoja'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE); rr = np.random.default_rng(22)
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
susto(0, 1.6, .12); pon(fx, metal(1900, .9), 1.75, .20); pon(mus, seg(midi([(0, 4, n) for n in (55, 62, 67, 71, 74, 79)], 52, 80, 105), 1.1), 1.8, .24); pon(fx, grillo(.4), 3.4, .09); pon(fx, grillo(.4), 4.2, .09); pon(fx, campana(2637, .5), 3.05, .10)
pasos(5.0, 4, g=.2); trompa(8.7, .13); pasos(9.4, 3, g=.2); mastica(fx, 10.75, 2, .5); pon(fx, grillo(.4), 11.5, .09); pon(fx, tripas(.9), 11.95, .20); pasos(12.7, 6, g=.2); pon(fx, grillo(.3), 15.4, .08)
pon(mus, seg(midi([(i * .5, .4, n) for i, n in enumerate((43, 44, 45, 46, 47, 48))], 45, 200, 95), .95), 16.05, .26); pon(fx, metal(2900, .5), 17.0, .35); pon(fx, golpe(900, .10, 1.6), 17.0, .9); pon(fx, filtro(ruido(.35), 2500, 11000) * env(T(.35), .001, .07), 17.0, .7); [pon(fx, metal(3400 + 300 * i, .2), 17.35 + .09 * i, .05) for i in range(5)]
[pon(fx, filtro(ruido(.09), 1800, 9000) * env(T(.09), .002, .022), 17.7 + .29 * i, .45) for i in range(6)]; susto(17.05, 1.4, .16); trompa(19.0, .15)
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('hoja', mus, fx, DUR, LI, pan=dict(noelu=.05, pavol=-.2, pavoj=-.2))
