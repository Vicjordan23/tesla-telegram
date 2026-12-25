from sonido import *
DUR, LI = datos('prestar'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE); rr = np.random.default_rng(11)
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
tema(0, 3.6, 160, .8); pasos(3.8, 3); banda(5.2, 4.3, 215)
for i in range(4): t = 5.2 + 1.1 * i; pon(fx, fru(.3), t, .25); [pon(fx, plas(.08), t + .1 + .16 * j, .22) for j in range(6)]; pon(fx, golpe(80, .25, .6), t + .15, .3); pon(fx, subida(400, 900, .3), t + .7, .07)
susto(9.6, 1.0, .12); pon(fx, grillo(.4), 9.9, .09); pon(fx, campana(1568, .5), 11.9, .08); trompa(13.1, .15); pasos(14.1, 5)
pon(fx, grillo(.4), 16.7, .09); pon(fx, grillo(.4), 17.4, .09); pon(fx, subida(420, 700, .25), 17.9, .08); trompa(18.7, .13)
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('prestar', mus, fx, DUR, LI, pan=dict(noelr=-.15, noelo=-.1, pavok=.2))
