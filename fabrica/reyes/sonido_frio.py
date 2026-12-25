from sonido import *
DUR, LI = datos('frio'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(DECK); rr = np.random.default_rng(23)
pon(fx, filtro(ruido(DUR), 200, 1400) * (.7 + .3 * np.sin(2 * np.pi * .3 * T(DUR))), 0, .07)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
pon(fx, filtro(ruido(20.0), 300, 1100) * (.55 + .45 * np.sin(2 * np.pi * .23 * T(20.0)) * np.sin(2 * np.pi * .11 * T(20.0) + 1)), 0, .13); tema(0, 2.9, 165, .75)
dien = lambda t0, n, g=.16: [pon(fx, clic(2300 + 200 * rr.random()), t0 + .062 * i + .008 * rr.random(), g) for i in range(n)]; dien(.05, 6); dien(2.0, 14); pasos(3.1, 6, g=.2); dien(5.0, 8, .12); pon(fx, bip(660, .12), 5.65, .18); dien(6.0, 16, .12); pasos(7.4, 7, g=.2); dien(9.6, 9, .16); trompa(12.75, .13)
cru = lambda t, d=.5, g=.4: (pon(fx, filtro(ruido(d), 2500, 12000) * (rr.random(int(d * SR)) > .985) * 9, t, g), pon(fx, subida(1800, 3600, d), t, .05)); cru(10.25); cru(13.25, .4, .5); pon(mus, seg(midi([(0, 6, n) for n in (79, 83, 86, 90)], 9, 80, 85), 1.4), 13.6, .16); pon(fx, metal(3100, .8), 13.6, .16)
pon(fx, grillo(.35), 14.6, .07); pon(fx, grillo(.35), 15.7, .07); [pon(fx, subida(900 if i % 2 else 700, 1100 if i % 2 else 900, .06), 13.6 + .75 * i, .10) for i in range(5)]; pon(mus, seg(midi([(i * .5, .6, n) for i, n in enumerate((79, 74, 71, 74, 72, 71, 69, 71) * 2)], 9, 140, 80), 3.4), 16.8, .18); trompa(19.0, .13)
remate(mus, fx, 20.2, 6.0, DECK, 203); cierra('frio', mus, fx, DUR, LI, pan=dict(noelu=.0, noelq=.0, elfol=-.25))
