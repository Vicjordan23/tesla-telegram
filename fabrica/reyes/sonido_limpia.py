from sonido import *
DUR, LI = datos('limpia'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); tema, banda, pasos, trompa, susto = temas(mus)
# una pasada chirriante por cada media vuelta del limpia (misma cuenta que en limpia.py)
t = .0; k = 0
while t < 8.2: w = 7.5 if t < 5 else 11; g = .10 if t < 5 else .12; pon(fx, chirrido(1450 if k % 2 else 1180, min(.30, np.pi / w * .8)), t, g); t += np.pi / w; k += 1
pon(fx, chirrido(800, .7), 8.35, .10); pon(fx, subida(600, 120, .6), 9.0, .14); tema(0, 4.9, 160, .55); banda(5.0, 3.0, 240, .6)
v = T(9.4); pon(fx, filtro(ruido(9.4), 180, 1000) * np.interp(v, (0, 1.2, 8.6, 9.4), (0, 1, 1, 0)) * (.65 + .35 * np.sin(2 * np.pi * .6 * v)), 8.0, .30); trompa(9.7, .13); pasos(11.8, 4, g=.18)
[pon(fx, chirrido(2100 + 200 * (i % 2), .16), 14.1 + .32 * i, .06) for i in range(4)]; pon(fx, campana(1568, .9), 17.45, .14); pasos(17.5, 2, g=.2); pon(fx, chirrido(1200, .30), 18.3, .16); pon(fx, plas(.22), 18.52, .9); pon(fx, golpe(80, .3, 1), 18.52, .5); trompa(18.95, .14); pon(fx, grillo(.3), 19.8, .08)
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('limpia', mus, fx, DUR, LI, pan=dict(noely=.1, elfon=-.2, noelq=.05))
