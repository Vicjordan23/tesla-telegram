from sonido import *
DUR, LI = datos('mueble'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); bp = 184
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .025)
tu = midi(seq(DECK, -24, .4), 58, bp, 95); pz = midi(seq(DECK, 0, .3), 45, bp, 95); mc = midi(marcha(8, SOLM), 45, bp, 75)
for t0, d, g in ((0, 3.1, 1), (4.8, 3.5, .7)):
    for a, k in ((tu, .22), (pz, .32), (mc, .2)): pon(mus, seg(a, d), t0, k * g)
pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 80), 1.4), 3.25, .18)
for i in range(22): pon(fx, golpe(170 + 30 * (i % 3), .12, .8), 4.9 + i * .16, .22)
for t in (6.0, 7.2): pon(fx, clic(1300), t, .5); pon(fx, campana(880, .8), t, .10)
for t in (5.3, 6.4): pon(fx, taladrada(.35), t, .16)
pon(fx, golpe(110, .25, .7), 8.6, .4); pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.3), 9.6, .2)
pon(fx, fru(.4), 11.0, .4)
pon(mus, seg(midi([(i * .5, .3, n) for i, n in enumerate((67, 71, 74, 79, 74, 71, 67, 74))], 61, 190, 105), 1.7), 13.25, .24); pon(fx, campana(1568, 1.0), 13.25, .14)
for i in range(5): pon(fx, metal(300 + 40 * i, .3), 16.45 + i * .12, .08)   # cruje
pon(fx, subida(500, 120, .6), 16.6, .18); pon(fx, golpe(60, .9, 1.2), 17.2, 1.0)
for i in range(7): pon(fx, golpe(140 + 25 * (i % 4), .2, 1.), 17.25 + .09 * i ** 1.2, .45 * .8 ** i)
pon(fx, grillo(.35), 18.9, .05); pon(fx, metal(2600, .5), 19.35, .08)
remate(mus, fx, 20.0, 5.8, DECK, 200)
cierra('mueble', mus, fx, DUR, LI, pan=dict(noele=-.18, noeld=-.18, elfoe=.2))
