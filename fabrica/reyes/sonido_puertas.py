from sonido import *
DUR, LI = datos('puertas'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); bp = 180; x = T(DUR)
pon(fx, filtro(ruido(DUR), 100, 500) / 3 * np.interp(x, (0, 10.8, 11, 20.6, 20.8, DUR), (.05, .05, .22, .22, .05, .05)), 0, 1); al = seq(JINGLE)
for p, o, g in ((58, -24, .22), (45, 0, .30)): pon(mus, seg(midi([(a, d * .4, n + o) for a, d, n in al], p, bp, 92), 7.4), 0, g)
pon(fx, bip(1318, .08), .9, .16); pon(fx, bip(1760, .1), 1.0, .16)
for t in (7.75, 8.15): pon(fx, bip(880, .09), t, .16)
pon(fx, bip(660, .12), 8.6, .16); pon(fx, bip(440, .25), 8.75, .18); pon(fx, apagon(.6), 8.75, .2)
pon(fx, grillo(.3), 9.45, .05)
for t in (10.9, 12.35, 13.8): pon(fx, clic(1200), t, .5); pon(fx, campana(880, .8), t, .10)
pon(mus, seg(midi([(i * .5, .3, n) for i, n in enumerate((52, 55, 59, 55) * 5)], 45, 126, 85), 4.2), 10.95, .24)
for i in range(26): pon(fx, clic(2700 + 150 * (i % 2)), 11.1 + i * .155, .045)   # castañetean los dientes
pon(fx, fru(.4), 15.0, .15); pon(fx, plas(), 15.35, .12)
pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.8, 51)], 61, 130, 110), 1.6), 18.45, .18); pon(fx, grillo(.3), 19.9, .06)
remate(mus, fx, 20.7, 6.0, JINGLE2, 205); cierra('puertas', mus, fx, DUR, LI, pan=dict(noeli=-.15, elfoh=.2))
