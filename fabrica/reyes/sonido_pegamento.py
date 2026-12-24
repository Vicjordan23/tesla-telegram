from sonido import *
DUR, LI = datos('pegamento'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); bp = 176
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .025); tu = midi(seq(DECK, -24, .4), 58, bp, 95); pz = midi(seq(DECK, 0, .3), 45, bp, 95); mc = midi(marcha(8, SOLM), 45, bp, 75)
for a, k in ((tu, .22), (pz, .32), (mc, .2)): pon(mus, seg(a, 8.2), 0, k)
for t in (.05, .13, .2): pon(fx, metal(2300 + 900 * t, .3), t, .10)   # el jarrón roto
pon(fx, plas(), 3.4, .2); pon(fx, metal(2600, .5), 5.55, .06)
pon(fx, tripas(.35), 5.95, .10); pon(fx, metal(1900, .7), 6.35, .12); pon(fx, campana(1568, .9), 7.6, .10)
pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 80), 1.7), 8.5, .20)
for i in range(5): pon(fx, tripas(.22), 10.5 + i * .27, .13)   # tira y no se suelta
pon(fx, subida(300, 900, .4), 11.3, .06); pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), 11.8, .16)
for i in range(6): pon(fx, tripas(.2), 13.05 + i * .27, .13); pon(fx, golpe(120, .15, .5), 13.1 + i * .27, .14)
for i in range(6): pon(fx, plas(), 14.85 + i * .15, .2)
pon(fx, tripas(.3), 16.65, .15); pon(fx, golpe(95, .3, .7), 16.6, .3)
for i in range(3): pon(fx, tripas(.18), 17.3 + i * .16, .13); pon(fx, golpe(110, .2, .7), 17.3 + i * .16, .25)
pon(fx, grillo(.3), 19.6, .05); remate(mus, fx, 20.1, 6.0, DECK, 200)
cierra('pegamento', mus, fx, DUR, LI, pan=dict(noelh=-.2, elfoh=.15, renoh=.25))
