from sonido import *
DUR, LI = datos('asiento'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); tema, banda, pasos, trompa, susto = temas(mus); pon(fx, filtro(ruido(DUR), 150, 700) * (.6 + .4 * np.sin(2 * np.pi * .23 * T(DUR))) / 3, 0, .16)
siseo = lambda d: filtro(ruido(d), 2500, 11000) * np.minimum(1, T(d) / .02) * np.exp(-T(d) / (d * .45))
tema(0, 2.5, 150, .7); [pon(fx, clic(2700), .15 + .085 * i, .20) for i in range(20)]; pasos(2.7, 5, g=.18); [pon(fx, bip(f, .1), 3.85 + .28 * i, .25) for i, f in enumerate((880, 1047, 1319))]
pon(mus, seg(midi([(x, y * .9, n - 12) for x, y, n in seq(NOCHE)], 73, 76, 85), 4.0), 5.2, .30); susto(8.9, 1.5, .20); pon(fx, siseo(1.6)[::-1], 8.8, .16); banda(10.4, 2.0, 280, .8); [pon(fx, golpe(160, .10, .8), 10.45 + .56 * i, .4) for i in range(4)]; pon(fx, subida(700, 1700, .35), 10.4, .18)
pon(fx, subida(900, 200, .5), 12.4, .22); pon(fx, plas(.3), 12.93, .8); pon(fx, siseo(2.8), 12.95, .60); pon(fx, golpe(60, .4, .8), 12.93, .6); [pon(fx, campana(f, 1.2), 13.6 + .1 * i, .10) for i, f in enumerate((784, 988, 1175))]
pasos(15.9, 4, g=.16); pon(fx, siseo(2.0), 15.8, .10); pon(fx, bip(1047, .1), 18.4, .2); trompa(18.6, .11); pon(fx, grillo(.4), 19.6, .08)
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('asiento', mus, fx, DUR, LI, pan=dict(noelz=0, elfoo=-.2, noelq=-.05))
