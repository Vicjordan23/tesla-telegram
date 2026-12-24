from sonido import *
DUR, LI = datos('ojo'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); bp = 176
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .025); tu = midi(seq(DECK, -24, .4), 58, bp, 95); pz = midi(seq(DECK, 0, .3), 45, bp, 95); mc = midi(marcha(8, SOLM), 45, bp, 75)
for a, k in ((tu, .22), (pz, .30), (mc, .2)): pon(mus, seg(a, 3.7), 0, k)
for t in (.05, .36, .68, 1.0): pon(fx, golpe(260, .12, 1.), t, .35)
pon(mus, seg(midi([(0, .3, 55), (.3, 1.2, 51)], 61, 130, 105), 1.0), 6.6, .14)
pon(fx, golpe(200, .12, .8), 7.95, .3); pon(fx, subida(700, 1500, .45), 8.0, .08); pon(fx, bip(392, .14), 8.7, .16); pon(fx, bip(311, .3), 8.9, .16)
for t in (10.05, 10.3, 10.5): pon(fx, clic(1500), t, .3)
pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 80), 2.2), 12.0, .22); pon(fx, filtro(ruido(1.7), 300, 1800) * np.linspace(.1, 1, int(1.7 * SR)), 12.5, .07); pon(fx, subida(900, 300, .8), 14.2, .10)
for t, g in ((14.75, .5), (14.86, .6), (15.0, 1.)): pon(fx, golpe(90, .3, 1.), t, .5 * g)
for i in range(9): pon(fx, metal(1900 + 260 * (i % 5), .4), 14.98 + .05 * i, .11 * .86 ** i)
pon(fx, grillo(.3), 16.0, .05); pon(fx, subida(160, 320, 1.6), 18.0, .14); pon(mus, seg(midi([(0, 1, 60), (1, 1, 62), (2, 2, 63)], 48, 110, 80), 1.7), 18.0, .14)
remate(mus, fx, 20.3, 5.9, DECK, 200); cierra('ojo', mus, fx, DUR, LI, pan=dict(noelj=-.15, elfoh=.2))
