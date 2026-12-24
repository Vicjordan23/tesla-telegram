from sonido import *
DUR, LI = datos('bascula'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); bp = 170
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .025); pz = midi(seq(DECK, 0, .3), 45, bp, 90); fg = midi(seq(DECK, -24, .4), 70, bp, 85); mc = midi(marcha(8, SOLM), 45, bp, 70)
for a, k in ((pz, .34), (fg, .2), (mc, .2)): pon(mus, seg(a, .95), 0, k)
for t in (.14, .42): pon(fx, golpe(90, .2, .4), t, .3)
pon(fx, golpe(55, .6, .5), .82, .6); pon(fx, metal(700, .7), .84, .14)
for i, f in enumerate((880, 660)): pon(fx, bip(f, .10), 1.05 + i * .12, .15)
nana = midi(marcha(6, SOLM), 11, 120, 60)   # hilo musical de la báscula
for t0, d in ((3.25, 3.4), (6.7, 2.6)): pon(mus, seg(nana, d), t0, .12)
pon(fx, bip(740, .08), 5.02, .13); pon(mus, seg(midi([(0, .4, 60), (.5, .4, 59), (1.0, 1.4, 58)], 57, 130, 95), 1.0), 8.55, .15)
for i in range(13): pon(fx, bip(900 + 130 * (i * 5 % 7), .045), 9.3 + i * .065, .10)
pon(fx, bip(330, .5), 10.45, .12); pon(fx, fru(.3), 12.05, .4); pon(fx, golpe(170, .2, .6), 12.28, .3)
for a, k in ((pz, .30), (fg, .2), (mc, .18)): pon(mus, seg(a, 3.3), 14.0, k)
pon(fx, campana(1568, .9), 14.25, .16); pon(fx, campana(1568, .7), 17.0, .06)
pon(mus, seg(midi([(0, 4, 40), (0, 4, 46), (1, 3, 52)], 44, 60, 75), 1.5), 17.3, .13); pon(fx, grillo(.35), 18.95, .05); pon(mus, seg(midi([(0, .3, 50), (.35, 1.4, 49)], 70, 120, 105), .7), 20.35, .22)
remate(mus, fx, 20.7, 6.3, DECK, 200)
for t in (24.45, 24.72): pon(fx, golpe(90, .2, .4), t, .25)
pon(fx, bip(660, .1), 24.72, .12); pon(fx, bip(880, .12), 24.8, .12)
cierra('bascula', mus, fx, DUR, LI, pan=dict(noelb=.15, pavob=-.2, bascula=-.08), lejos=())
