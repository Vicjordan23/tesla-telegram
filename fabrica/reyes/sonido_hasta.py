from sonido import *
DUR, LI = datos('hasta'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); bp = 180
pon(fx, filtro(ruido(DUR), 100, 500) / 3, 0, .05); al = seq(JINGLE)
for p, o, g in ((58, -24, .22), (45, 0, .30)): pon(mus, seg(midi([(a, d * .4, n + o) for a, d, n in al], p, bp, 92), 3.6), 0, g)
pon(fx, clic(900), 2.74, .7); pon(fx, calambre(.10), 2.78, .10); pon(fx, bip(880, .10), 2.95, .15); pon(fx, bip(1175, .12), 3.07, .15)
pon(fx, bip(740, .08), 5.75, .14); pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 80), 1.3), 5.75, .20)
pon(fx, grillo(.3), 8.35, .05)
for i in range(16): pon(fx, clic(1500 if i % 2 else 1150), 8.8 + i * .237, .16)   # pasan los días
pz = midi([(i * .5, .3, n) for i, n in enumerate((55, 59, 62, 59) * 5)], 45, 126, 85); pon(mus, seg(pz, 3.8), 8.8, .28)
for t, f in ((9.85, 1), (10.08, 1.2), (10.3, .9), (10.5, 1.1)): pon(fx, subida(400 * f, 1500 * f, .16), t - .14, .08); pon(fx, golpe(80 * f, .4, 1.), t, .28); pon(fx, filtro(ruido(.4), 2500, 11000) * env(T(.4), .002, .12), t + .03, .12)
pon(fx, fru(.5), 10.7, .2)
for i in range(6): pon(fx, plas(), 12.62 + i * .17, .22)
re = midi([(0, .9, 67), (1, .45, 64), (1.5, .45, 65), (2, 1.6, 67)], 60, 110, 95); pon(mus, seg(re, 1.6), 12.5, .24)   # trompa para el rey
pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.8, 51)], 61, 130, 110), 1.2), 16.1, .18)
for t in (18.75, 19.02): pon(fx, grillo(.24), t, .05)
remate(mus, fx, 19.2, 6.2, JINGLE2, 205)
cierra('hasta', mus, fx, DUR, LI, pan=dict(noeld=-.12, elfod=-.2, melchord=.2))
