from sonido import *
DUR, LI = datos('guisante'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); bp = 168
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .025)
tu = midi(seq(DECK, -24, .4), 58, bp, 95); pz = midi(seq(DECK, 0, .3), 45, bp, 95); mc = midi(marcha(8, SOLM), 45, bp, 75)
for t0, d, g in ((0, 1.7, 1),):
    for a, k in ((tu, .22), (pz, .32), (mc, .2)): pon(mus, seg(a, d), t0, k * g)
pon(fx, metal(1900, .9), 1.75, .16); pon(mus, seg(midi([(0, .3, 55), (.3, .3, 54), (.6, 1.2, 53)], 58, 170, 105), .95), 1.95, .24)
pon(fx, campana(2093, 1.2), 3.05, .12); pon(fx, grillo(.3), 3.5, .05)
pon(fx, bip(1400, .05), 6.98, .16); pon(fx, plas(), 7.02, .25); pon(fx, campana(2349, .9), 7.03, .08)
pon(mus, seg(midi([(i * 1., .8, n) for i, n in enumerate((55, 58, 62, 58, 55))], 45, 100, 70), 3.2), 8.5, .22); pon(fx, metal(3200, .3), 8.95, .10)
mastica(fx, 10.25, 4, .3); pon(fx, plas(), 11.0, .3)
for i in range(16): pon(fx, clic(600 + 40 * (i % 3)), 12.2 + i * .13, .04 + .004 * i)
pon(mus, seg(midi([(i * .5, .3, n) for i, n in enumerate((67, 71, 74, 79, 74, 71, 67, 74))], 61, 190, 105), 1.7), 14.45, .24); pon(fx, campana(1568, 1.0), 14.45, .14)
pon(fx, subida(300, 900, .3), 14.5, .16); pon(fx, plas(), 14.9, .4)
pon(fx, fru(.4), 17.3, .25); pon(mus, seg(midi([(0, .4, 72), (.5, .4, 67), (1, .9, 60)], 58, 150, 100), 1.4), 17.9, .22)
remate(mus, fx, 19.4, 5.9, DECK, 200)
cierra('guisante', mus, fx, DUR, LI, pan=dict(noele=.15, pavoe=-.15))
