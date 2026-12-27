from sonido import *
DUR, LI = datos('corta'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); tema, banda, pasos, trompa, susto = temas(mus); pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03)
tema(0, 3.2, 160, .8); pon(fx, fru(.5), .15, .3); pon(fx, fru(.3), 1.5, .25); pon(fx, fru(.4), 1.9, .25)
for a, d, bp in ((3.4, 1.25, 240), (11.2, 1.3, 260)): banda(a, 2.4, bp, .7); [pon(fx, sierra(), a + .209 * i, .34 if i % 2 else .26) for i in range(int(d / .209))]; pon(fx, golpe(210, .16, 1.2), a + d + .30, .7); pon(fx, golpe(180, .12, 1), a + d + .42, .35)
pasos(6.1, 5, g=.2); pon(fx, golpe(260, .12, 1), 6.85, .4); trompa(7.95, .12); pasos(9.1, 4, g=.18); pon(fx, grillo(.3), 10.8, .07); pasos(13.9, 6, g=.18); pon(fx, grillo(.4), 16.7, .08)
[pon(fx, campana(f, 1.), 17.25 + .09 * i, .13) for i, f in enumerate((784, 988, 1175, 1568))]; pasos(17.8, 3, g=.18); trompa(18.75, .12); pon(fx, grillo(.4), 19.7, .08)
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('corta', mus, fx, DUR, LI, pan=dict(noely=-.1, elfon=.2, noelo=-.1))
