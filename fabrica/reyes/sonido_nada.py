from sonido import *
DUR, LI = datos('nada'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); tema, banda, pasos, trompa, susto = temas(mus); pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03)
tema(0, 2.7, 160, .8); pasos(2.9, 6, g=.18); pasos(5.9, 7, g=.24); mastica(fx, 6.9, 3, .30); mastica(fx, 8.0, 2, .28); pon(fx, tripas(.9), 6.2, .20)
pasos(8.7, 2, g=.2); pon(fx, plas(), 9.95, .5); mastica(fx, 10.05, 3, .4, .16); banda(11.0, 2.9, 270, .85)
for i in range(9): pon(fx, plas(.1), 11.30 + .30 * i, .5); pon(fx, filtro(ruido(.07), 1200, 7000) * env(T(.07), .003, .02), 11.40 + .30 * i, .35)
pon(fx, campana(1568, .9), 14.0, .12); trompa(14.25, .08); pon(fx, grillo(.3), 16.8, .08); pasos(17.3, 4, g=.16); mastica(fx, 19.3, 4, .4, .17)
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('nada', mus, fx, DUR, LI, pan=dict(noely=.1, pavoo=-.2, pavoj=-.2))
