from sonido import *
DUR, LI = datos('enredo'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(DECK); rr = np.random.default_rng(25)
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
tema(0, 3.5, 150, .8); [pon(fx, campana(f, .5), .2 + .11 * i, .07) for i, f in enumerate((1568, 1760, 2093, 2349))]; pon(fx, fru(.4), 3.65, .2); pon(fx, golpe(110, .2, .7), 4.1, .5); [pon(fx, plas(), 4.35 + .0 * i, .4) for i in range(1)]
[pon(fx, clic(1000), 5.4 + .5 * i, .35) for i in range(5)]; susto(5.5, 2.0, .12); [pon(fx, golpe(170 + 40 * (i % 3), .12, .8), 6.42 + .055 * i, .30) for i in range(4)]; [pon(fx, golpe(170 + 40 * (i % 3), .12, .8), 6.96 + .055 * i, .38) for i in range(8)]
pon(fx, subida(200, 900, .3), 8.05, .16); pon(fx, golpe(70, .4, .7), 8.32, .7); pon(mus, seg(midi([(0, 4, n) for n in (54, 60, 63, 66, 69, 72)], 48, 80, 112), 1.4), 8.32, .30); [pon(fx, metal(2600 + 250 * i, .3), 8.35 + .05 * i, .05) for i in range(8)]; pasos(10.0, 6, g=.2)
roe = lambda a, d: [pon(fx, rasca(.10), a + .13 * i, .10 + .04 * rr.random()) for i in range(int(d / .13))]; roe(12.6, .3); roe(13.8, 1.7); susto(13.8, 1.8, .18); banda(15.6, 4.4, 270, .9)
for i in range(int(4.5 / .1)): t = 15.65 + .1 * i; ((t - 15.6) % 1.3) < .8 and pon(fx, golpe(150 + 50 * rr.random(), .10, .9), t, .28)
remate(mus, fx, 20.2, 6.0, DECK, 203); cierra('enredo', mus, fx, DUR, LI, pan=dict(noelv=-.15, noelo=-.1, elfol=.2))
