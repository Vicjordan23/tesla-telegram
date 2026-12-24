from sonido import *
DUR, LI = datos('corto'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); bp = 180
pon(fx, filtro(ruido(DUR), 100, 500) / 3, 0, .05); al = seq(JINGLE)
for p, o, g in ((58, -24, .22), (45, 0, .30)): pon(mus, seg(midi([(a, d * .4, n + o) for a, d, n in al], p, bp, 92), 3.0), 0, g)
for i in range(4): pon(fx, plas(), 1.35 + i * .33, .22)
pon(fx, golpe(170, .15, .7), 2.75, .3); pon(fx, subida(260, 700, .25), 2.62, .12)   # el cable se tensa
for i in range(4): pon(fx, tripas(.18), 4.0 + i * .22, .09)
pon(fx, bip(740, .08), 3.8, .12); pon(mus, seg(midi([(0, .3, 55), (.3, 1.2, 51)], 61, 130, 105), 1.0), 4.4, .15)
for i, n in enumerate((62, 59)): pon(mus, seg(midi([(0, 1.5, n), (0, 1.5, n + 4)], 45, 100, 85), 1.4), 5.6 + 2.2 * i, .20)
pon(fx, fru(.5), 9.25, .4); pon(fx, disco(.45), 9.3, .16); pon(fx, golpe(80, .4, .9), 9.62, .5)   # le da la vuelta
for i in range(4): pon(fx, tripas(.18), 10.0 + i * .2, .09)
pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.2), 12.0, .14)
for i in range(6): pon(fx, tripas(.2), 13.3 + i * .19, .12)
pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 80), 1.9), 14.5, .22)
pon(fx, golpe(55, .8, 1.2), 16.25, .9); pon(fx, filtro(ruido(.7), 200, 2600) * env(T(.7), .01, .2), 16.25, .5)   # lo arranca de cuajo
for i in range(7): pon(fx, golpe(75, .2, .8), 16.55 + i * .157, .25)
pon(fx, golpe(48, .9, 1.2), 17.75, .9)
for i, f in enumerate((523, 659, 784, 1047)): pon(fx, bip(f, .12), 18.0 + i * .09, .12)
remate(mus, fx, 20.1, 6.0, JINGLE2, 205); cierra('corto', mus, fx, DUR, LI, pan=dict(noeli=-.05, elfoh=-.2, renoh=.1))
