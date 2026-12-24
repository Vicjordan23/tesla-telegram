from sonido import *
DUR, LI = datos('verguenza'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); bp = 150
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03)
pz = midi([(i * .5, .25, n) for i, n in enumerate((55, 59, 62, 59, 54, 57, 62, 57) * 6)], 45, bp, 88); ba = midi([(i * 2, .5, n) for i, n in enumerate((43, 38) * 6)], 32, bp, 95)
for a, g in ((pz, .28), (ba, .26)): pon(mus, seg(a, 9.4), 0, g)
pon(fx, metal(2600, .5), .15, .08)
pon(mus, seg(midi([(0, 9, 38), (0, 9, 45), (0, 9, 39)], 44, 60, 85), 2.4), 9.6, .28)
for i in range(6): pon(fx, golpe(58, .2, .1), 9.75 + i * .38, .5); pon(fx, golpe(52, .2, .1), 9.88 + i * .38, .3)   # corazón
pon(fx, clic(800), 12.0, .7); pon(fx, apagon(.7), 12.02, .3)
for i in range(9): pon(fx, plas(), 12.35 + i * .10 + .03 * (i % 2), .25 + .1 * (i % 3))
pon(fx, metal(2300, .4), 12.55, .12); pon(fx, metal(2500, .3), 12.95, .08); pon(fx, golpe(120, .2, .8), 12.75, .3)
for t in (13.3, 13.55): pon(fx, filtro(ruido(.14), 900, 7500) * env(T(.14), .003, .04), t, .9)   # crujido
pon(fx, clic(1000), 14.3, .7); pon(fx, grillo(.3), 14.55, .05)
mastica(fx, 14.7, 12, .16, .22); pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.2), 16.2, .14)
mastica(fx, 19.1, 4, .3, .22); mastica(fx, 20.2, 14, .12, .23)
remate(mus, fx, 20.1, 6.6, JINGLE2, 205); cierra('verguenza', mus, fx, DUR, LI, pan=dict(pavoh=.22, noelj=-.05, elfoh=.12, renoh=-.22))
