from sonido import *
DUR, LI = datos('clavo'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); tema, banda, pasos, trompa, susto = temas(mus); pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03)
tema(0, 2.7, 160, .8); pon(fx, clic(2600), .5, .3); pasos(2.9, 5, g=.18); pasos(5.1, 6, g=.18); susto(7.8, 1.6, .22); pon(fx, subida(180, 520, 1.1), 7.95, .12); pon(fx, fru(.2), 9.18, .4); pon(fx, golpe(70, .5, 1.2), 9.41, .9); pon(fx, plas(), 9.41, .5)
pon(fx, subida(420, 1900, .9), 9.55, .20); [pon(fx, campana(1760 + 220 * (i % 3), .5), 9.9 + .22 * i, .10) for i in range(8)]; tema(9.6, 2.2, 230, .6, seq(JMENOR)); pasos(12.1, 5, g=.2); trompa(13.7, .10)
susto(14.5, 2.2, .20); [pon(fx, golpe(58, .16, .3), 14.6 + .42 * i, .5) for i in range(6)]; pon(fx, clic(1700), 17.0, .5); pon(fx, campana(1568, .9), 17.1, .18); pon(fx, campana(2093, .9), 17.25, .16); pasos(17.4, 3, g=.18); trompa(18.6, .12); pon(fx, grillo(.4), 19.6, .08)
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('clavo', mus, fx, DUR, LI, pan=dict(noelz=-.2, elfoo=.2, noelo=-.1))
