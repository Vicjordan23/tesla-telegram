from sonido import *
DUR, LI = datos('tapa'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE); rr = np.random.default_rng(32)
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
plast = lambda f: golpe(f, .09, 1.5)
tema(0, 2.9, 160, .7); pon(fx, fru(.3), 3.15, .3)
for i in range(34): pon(fx, plast(380 + 420 * rr.random()), 4.1 + 1.1 * i / 34, .30); pon(fx, plast(300 + 300 * rr.random()), 4.28 + 1.1 * i / 34, .12)
pasos(5.7, 5, g=.2); pon(fx, plast(420), 6.08, .5); [pon(fx, plast(500), 6.2 + .2 * i, .10) for i in range(4)]; trompa(7.05, .10); pasos(7.9, 5, g=.2); pon(fx, plast(700), 8.3, .5); trompa(9.3, .10)
banda(10.0, 2.9, 260, .9)
for k in range(8): t = 10.0 + .375 * k; pon(fx, plast(430 + 50 * (k % 3)), t + .09, .45); pon(fx, fru(.16), t + .22, .35)
pasos(13.05, 4, g=.18); pon(fx, grillo(.3), 15.0, .08)
banda(15.6, 2.1, 240, .7); mastica(fx, 15.95, 6, .5); pon(fx, campana(1568, .9), 17.75, .18); pon(fx, campana(2093, .9), 17.9, .16); pon(fx, tripas(.7), 18.7, .16); pon(fx, grillo(.4), 19.4, .08)
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('tapa', mus, fx, DUR, LI, pan=dict(noelx=.05, pavon=-.2, pavoj=-.2))
