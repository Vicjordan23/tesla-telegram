from sonido import *
DUR, LI = datos('gasoil'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); bp = 176
x = T(DUR); pon(fx, filtro(ruido(DUR), 120, 600) / 2.6 * (.65 + .35 * np.sin(2 * np.pi * .21 * x)) * .05, 0, 1)
tu = midi(seq(JINGLE, -24, .4), 58, bp, 95); pz = midi(seq(JINGLE, 0, .3), 45, bp, 95); mc = midi(marcha(8, SOLM), 45, bp, 75)
for t0, d, g in ((0, 3.1, 1),):
    for a, k in ((tu, .22), (pz, .32), (mc, .2)): pon(mus, seg(a, d), t0, k * g)
pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 80), 2.0), 3.2, .18)
pon(fx, tripas(.4), 5.4, .20); pon(fx, metal(420, .5), 5.7, .10)
ch = filtro(ruido(8.4), 250, 1500) * (.7 + .3 * np.sin(2 * np.pi * 9 * T(8.4))); pon(fx, ch * np.interp(T(8.4), (0, .2, .9, 1.0, 2.5, 2.6, 8.2, 8.4), (0, .20, .20, .07, .07, .11, .04, 0)), 7.9, 1)
pon(mus, seg(midi([(0, 1.6, 48), (0, 1.6, 54), (0, 1.6, 60), (0, 1.6, 66)], 48, 100, 115), 1.5), 8.8, .28); pon(fx, golpe(55, .7, .6), 8.8, .7)
for t in (11.0, 11.35, 11.7): pon(fx, plas(), t, .16)
pon(fx, grillo(.3), 12.1, .05)
pon(mus, seg(midi([(i * .5, .3, n) for i, n in enumerate((67, 71, 74, 79, 74, 71, 67, 74))], 61, 190, 105), 1.7), 14.9, .24); pon(fx, campana(1568, 1.0), 14.9, .14)
pon(fx, fru(.4), 16.45, .25); pon(mus, seg(midi([(0, .4, 72), (.5, .4, 67), (1, .9, 60)], 58, 150, 100), 1.4), 17.0, .22); pon(fx, grillo(.35), 18.8, .05)
remate(mus, fx, 19.6, 5.8, JINGLE2, 205)
cierra('gasoil', mus, fx, DUR, LI, pan=dict(noele=-.2, elfoe=0, renog=.2))
