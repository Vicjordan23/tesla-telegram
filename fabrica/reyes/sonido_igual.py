from sonido import *
DUR, LI = datos('igual'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); bp = 168
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03); al = seq(JINGLE); mc = midi(marcha(8, SOLM), 45, bp, 75)
for p, o, g in ((58, -24, .20), (45, 0, .30)): pon(mus, seg(midi([(a, d * .4, n + o) for a, d, n in al], p, bp, 92), 3.2), 0, g)
pon(mus, seg(mc, 3.2), 0, .18)
for i, t in enumerate((3.55, 6.25, 8.85)):   # tres platos, tres veces el mismo intento
    pon(fx, metal(1500 + 200 * i, .9), t, .16); pon(mus, seg(midi([(0, .5, 67 + 2 * i), (0, .5, 71 + 2 * i), (.5, 1, 74 + 2 * i)], 45, 120, 100), 1.0), t, .24)
    pon(mus, seg(midi([(0, .3, 55 - i), (.3, 1.2, 51 - i)], 61, 130, 105), .9), t + 1.95, .14)
pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 80), 1.9), 11.85, .20)
pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.2), 15.0, .14)
pon(fx, grillo(.35), 15.95, .06); pon(fx, grillo(.35), 16.6, .06)
pon(fx, metal(2000, 1.0), 17.9, .2); pon(fx, bip(1175, .1), 17.75, .12)
pon(mus, seg(midi([(0, 5, n) for n in (55, 62, 67, 71, 74, 79)], 52, 80, 105), 2.0), 17.95, .34); pon(mus, seg(midi([(i * .12, 1, n) for i, n in enumerate((67, 71, 74, 79, 83, 86, 91))], 46, 80, 95), 1.8), 17.95, .22)
mastica(fx, 20.7, 22, .16, .25); remate(mus, fx, 20.5, 5.7, JINGLE2, 205)
cierra('igual', mus, fx, DUR, LI, pan=dict(pavoh=-.16, noelh=.18))
