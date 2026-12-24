from sonido import *
DUR, LI = datos('perro'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); bp = 176; x = T(DUR)
vi = filtro(ruido(DUR), 150, 800) / 2.6 * (.65 + .35 * np.sin(2 * np.pi * .21 * x) * np.sin(2 * np.pi * .08 * x + 1)); pon(fx, vi * np.interp(x, (0, 2.9, 3.15, 5.4, 5.5, 7.8, 8.0, 13.5, 13.65, 17.5, 17.65, 19.3, 19.45, DUR), (.11, .11, .02, .02, .06, .06, .015, .015, .11, .11, .015, .015, .05, .05)), 0, 1)
al = seq(JINGLE)
for p, o, g in ((58, -24, .22), (45, 0, .30)): pon(mus, seg(midi([(a, d * .4, n + o) for a, d, n in al], p, bp, 92), 2.9), 0, g)
pon(fx, bip(1100, .09), 2.86, .2); pon(fx, disco(.45), 2.95, .22); pon(fx, plas(), 3.35, .35)
pon(mus, seg(midi([(0, 4, 40), (0, 4, 46), (1, 3, 52)], 44, 60, 75), 1.5), 3.75, .13)
sp = midi([(i * 2 + a, 2.2, n) for i, c in enumerate(((55, 62, 67, 71), (52, 59, 64, 67), (48, 55, 60, 64), (50, 57, 62, 66))) for a, n in zip((0, .5, 1, 1.5), c)], 11, 100, 62)   # música de spa dentro de la cúpula
for t0, d, g in ((7.9, 5.6, .20), (17.6, 1.8, .16)): pon(mus, seg(sp, d), t0, g)
pon(fx, subida(300, 900, .22), 5.5, .16); pon(fx, plas(), 9.62, .4); pon(fx, subida(300, 700, .2), 9.7, .15)
for t in (11.4, 12.5): pon(fx, tripas(.5), t, .06)
for i in range(6): pon(fx, plas(), 13.65 + i * .18, .2)   # pasos en la nieve
for i in range(28): pon(fx, clic(2700 + 120 * (i % 2)), 14.6 + i * .055 + .28 * (i // 7), .045)   # tiritona
pon(fx, bip(330, .35), 17.7, .13); pon(fx, plas(), 18.85, .3)
remate(mus, fx, 19.4, 6.0, JINGLE2, 205)
cierra('perro', mus, fx, DUR, LI, pan=dict(noeld=-.12, noele=-.12, elfod=-.12, renoe=0, pavod=.2))
