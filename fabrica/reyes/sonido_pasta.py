from sonido import *
DUR, LI = datos('pasta'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); tema, banda, pasos, trompa, susto = temas(mus); pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03); rr = np.random.default_rng(5)
def burbujas(a, b, g): [pon(fx, subida(260 + 200 * rr.random(), 520 + 300 * rr.random(), .07), t, g) for t in np.arange(a, b, .07)]
tema(0, 3.1, 160, .8); burbujas(0, 3.2, .05); pasos(3.4, 5, g=.18); trompa(4.9, .07); banda(5.7, 2.8, 230, .55); burbujas(5.6, 8.6, .05)
for k in range(5): [pon(fx, clic(2200 + 900 * rr.random()), 5.80 + .56 * k + .03 * i, .22) for i in range(9)]; pon(fx, plas(.15), 6.12 + .56 * k, .4)
burbujas(8.6, 11.8, .10); pon(fx, subida(120, 480, 3.0), 8.7, .12); [pon(fx, golpe(300 + 20 * i, .08, 1.3), 8.8 + .16 * i, .16) for i in range(18)]; susto(8.7, 3.0, .20); pon(fx, plas(.4), 11.8, .9); pon(fx, golpe(55, .6, .8), 11.8, .8); pon(fx, grillo(.4), 12.7, .10); trompa(13.2, .10)
pasos(14.4, 5, g=.18); pon(fx, chirrido(700, 2.0) * .6 + filtro(ruido(2.0), 900, 5000) * .3, 17.3, .22); pon(fx, plas(.14), 19.4, .5); mastica(fx, 19.55, 3, .35, .18)
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('pasta', mus, fx, DUR, LI, pan=dict(noelz=.1, pavoo=-.2, pavoj=-.15))
