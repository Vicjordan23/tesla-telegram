from sonido import *
DUR, LI = datos('tortuga'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); tema, banda, pasos, trompa, susto = temas(mus); pon(fx, filtro(ruido(DUR), 150, 700) * (.6 + .4 * np.sin(2 * np.pi * .23 * T(DUR))) / 3, 0, .10)
tema(0, 3.3, 82, .9); pon(fx, chirrido(520, 1.2), .3, .04); pon(fx, chirrido(480, 1.2), 1.9, .04); pon(fx, bip(1175, .1), 3.5, .2); tema(3.6, 1.5, 82, .6); pasos(5.3, 4, g=.16); trompa(6.9, .08)
banda(7.4, 3.7, 170, .6); [pon(fx, golpe(420 + 60 * (i % 2), .06, 1.4), 7.45 + .285 * i, .30) for i in range(13)]; pasos(11.3, 3, g=.18); pon(fx, grillo(.4), 13.4, .09); pasos(14.2, 3, g=.16); trompa(15.0, .11)
pon(fx, fru(.3), 16.2, .4); pon(fx, subida(220, 900, .5), 16.4, .16); banda(16.6, 3.5, 270, 1.); [pon(fx, golpe(420 + 60 * (i % 2), .05, 1.4), 16.5 + .105 * i, .24) for i in range(34)]; pon(fx, filtro(ruido(3.5), 500, 3000) * np.minimum(1, T(3.5) * 2), 16.6, .10); [pon(fx, cascabel(), 16.6 + .22 * i, .14) for i in range(16)]
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('tortuga', mus, fx, DUR, LI, pan=dict(noelz=0, elfoo=-.2, pavoo=.15, noelq=-.05))
