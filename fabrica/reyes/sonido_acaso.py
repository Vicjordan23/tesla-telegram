from sonido import *
DUR, LI = datos('acaso'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); tema, banda, pasos, trompa, susto = temas(mus); pon(fx, filtro(ruido(DUR), 150, 700) * (.6 + .4 * np.sin(2 * np.pi * .23 * T(DUR))) / 3, 0, .10)
clac = lambda t: (pon(fx, golpe(140, .14, .9), t, .5), pon(fx, clic(1300), t + .03, .4), pon(fx, bip(1175, .08), t + .18, .2), pon(fx, bip(1568, .12), t + .28, .2))
viaje = lambda t: (pon(fx, subida(180, 420, .5), t - .12, .16), pon(fx, fru(.4), t - .05, .3))
tema(0, 3.1, 160, .8); clac(.15); pasos(3.3, 6, g=.18); trompa(5.3, .08); viaje(6.2); pasos(6.4, 4, g=.2); clac(7.35); pasos(8.5, 3, g=.16)
banda(10.6, 3.3, 260, .8); [(viaje(a), clac(a + .35)) for a in (10.65, 11.73, 12.87)]; pasos(14.1, 6, g=.18); [pon(fx, campana(f, 1.), 14.9 + .09 * i, .10) for i, f in enumerate((784, 988, 1175))]
pasos(17.1, 4, g=.16); pon(fx, grillo(.4), 18.3, .10); clac(19.25); trompa(19.4, .11)
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('acaso', mus, fx, DUR, LI, pan=dict(noely=-.2, elfon=.2, noelq=-.1))
