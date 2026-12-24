from sonido import *
DUR, LI = datos('diez'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); bp = 184
pon(fx, filtro(ruido(DUR), 60, 300) / 3, 0, .03); tu = midi(seq(JINGLE, -24, .4), 58, bp, 95); pz = midi(seq(JINGLE, 0, .3), 45, bp, 95); mc = midi(marcha(8, SOLM), 45, bp, 75)
for t0, d, g in ((0, 3.0, 1), (3.0, 3.3, .55)):
    for a, k in ((tu, .22), (pz, .32), (mc, .2)): pon(mus, seg(a, d), t0, k * g)
for t, f in ((3.35, 2100), (4.2, 1900), (5.3, 1700)): pon(fx, metal(f, .5), t, .20)   # cada llave que saca
pon(fx, metal(900, .3), 6.55, .10); pon(fx, fru(.3), 8.15, .3)
pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 80), 1.8), 8.1, .20)
pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.8, 51)], 61, 130, 110), 1.3), 11.0, .20)
for t in (11.95, 12.35): pon(fx, grillo(.3), t, .05)
for i in range(22): pon(fx, metal(1400 + 170 * (i * 7 % 11), .3), 14.35 + i * .135, .10)   # el montón
for i in range(4): pon(fx, bip(1200, .08), 14.4 + i * .72, .12); pon(fx, bip(1600, .08), 14.5 + i * .72, .12)
pon(mus, seg(midi([(0, .3, 50), (.35, 1.8, 49)], 70, 120, 105), 1.2), 17.5, .24); pon(fx, grillo(.35), 18.9, .05)
remate(mus, fx, 19.9, 5.2, JINGLE2, 205)
pon(fx, subida(900, 300, .5), 24.85, .14); pon(fx, metal(1650, 1.1), 25.38, .42); pon(fx, metal(1720, .8), 25.56, .16); pon(fx, metal(1690, .6), 25.68, .08); pon(fx, apagon(.6), 25.42, .22)
cierra('diez', mus, fx, DUR, LI, pan=dict(noeld=.12, elfod=-.18, renoe=.15, robotd=-.1))
