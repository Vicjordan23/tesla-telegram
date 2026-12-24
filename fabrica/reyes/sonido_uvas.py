from sonido import *
DUR, LI = datos('uvas'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); bp = 168; al = seq(JINGLE); D = [3.55 + .42 * i for i in range(8)]; C = [12.75 + .335 * i for i in range(12)]
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03)
for p, o, g in ((58, -24, .20), (45, 0, .28)): pon(mus, seg(midi([(a, d * .4, n + o) for a, d, n in al], p, bp, 92), 3.1), 0, g)
for i, t in enumerate(D):   # los cuartos: campanillas agudas, y él comiendo a dos carrillos
    pon(fx, campana((1568, 1245)[i % 2], .9), t, .22); pon(fx, plas(), t + .16, .16)
mastica(fx, 3.8, 15, .24, .21)
pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 80), 1.9), 7.0, .20); pon(fx, grillo(.3), 7.6, .05)
pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.2), 10.6, .16)
for i in range(6): pon(fx, golpe(58, .2, .1), 11.1 + i * .25, .45)
for i, t in enumerate(C): pon(fx, campana(523, 1.6), t, .30); pon(fx, golpe(70, .2, .3), t, .20)
pon(mus, seg(midi([(i * .335 / .25, .8, 62 + i % 2 + i // 3) for i in range(12)], 48, 240, 92), 4.0), 12.75, .18)
pon(fx, tripas(.4), 17.9, .10); pon(fx, fru(.3), 18.72, .3)
for i in range(9): pon(fx, golpe(300 + 60 * (i % 4), .08, .8), 18.95 + i * .085, .30 * .9 ** i)
mastica(fx, 20.3, 1, .1, .2); remate(mus, fx, 20.2, 6.6, JINGLE2, 205); cierra('uvas', mus, fx, DUR, LI, pan=dict(pavoi=.2, noell=-.1))
