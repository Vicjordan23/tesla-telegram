from sonido import *
DUR, LI = datos('freno'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); bp = 176
x = T(DUR); pon(fx, filtro(ruido(DUR), 120, 600) / 2.6 * (.65 + .35 * np.sin(2 * np.pi * .21 * x)) * .05, 0, 1)
tu = midi(seq(JINGLE, -24, .4), 58, bp, 95); pz = midi(seq(JINGLE, 0, .3), 45, bp, 95); mc = midi(marcha(8, SOLM), 45, bp, 75)
for t0, d, g in ((0, 3.3, 1),):
    for a, k in ((tu, .22), (pz, .32), (mc, .2)): pon(mus, seg(a, d), t0, k * g)
for i in range(3): pon(fx, bip(900 + 150 * i, .07), 3.5 + i * .18, .15)
for t in (5.33, 5.66): pon(fx, bip(330, .12), t, .10)
pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 80), 1.7), 5.4, .18)
pon(fx, bip(660, .1), 6.65, .12); pon(fx, bip(880, .14), 6.78, .12)
pon(fx, grillo(.3), 9.1, .05); pon(fx, plas(), 10.65, .3); pon(fx, fru(.3), 11.25, .3)
for i in range(14): pon(fx, fru(.05), 11.4 + i * .10, .12)
pon(mus, seg(midi([(i * .5, .3, n) for i, n in enumerate((67, 71, 74, 79, 74, 71, 67, 74))], 61, 190, 105), 1.7), 13.05, .24); pon(fx, campana(1568, 1.0), 13.05, .14)
pon(fx, subida(300, 800, .25), 13.0, .15)
pon(fx, fru(.4), 15.3, .25); pon(mus, seg(midi([(0, .4, 72), (.5, .4, 67), (1, .9, 60)], 58, 150, 100), 1.4), 15.85, .22); pon(fx, grillo(.35), 18.3, .05)
remate(mus, fx, 19.4, 5.9, JINGLE2, 205)
cierra('freno', mus, fx, DUR, LI, pan=dict(noele=-.15, elfoe=.2, renof=.05))
