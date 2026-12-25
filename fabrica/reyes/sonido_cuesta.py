from sonido import *
DUR, LI = datos('cuesta'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(DECK); rr = np.random.default_rng(27)
pon(fx, filtro(ruido(DUR), 200, 1400) * (.7 + .3 * np.sin(2 * np.pi * .3 * T(DUR))), 0, .07)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
ski = lambda d, g0=1.: filtro(ruido(d), 500, 5200) * (.75 + .25 * np.sin(2 * np.pi * 7 * T(d))) * np.minimum(1, np.minimum(T(d) / .08, (d - T(d)) / .12)); banda(0, 4.7, 235, .8); pon(fx, ski(4.8), 0, .20); [pon(fx, subida(700, 1500, .35), t, .07) for t in (.15, 2.4)]
pon(fx, subida(300, 900, .8), 3.05, .06); pon(fx, bip(1175, .08), 3.9, .25); pon(fx, bip(1760, .14), 4.0, .25); pasos(4.85, 5, g=.2); pasos(6.85, 5, g=.2); trompa(8.7, .10)
pon(mus, seg(midi([(i, .5, n) for i, n in enumerate((43, 43, 46, 43, 48, 46, 45, 41) * 2)], 58, 130, 100), 3.5), 9.2, .28); [pon(fx, plas(.10), 9.25 + .35 * i, .25) for i in range(10)]; [pon(fx, rasca(.2), 9.6 + .9 * i, .08) for i in range(4)]; pon(fx, subida(500, 900, .5), 11.05, .03)
jad = lambda t, g=.25: pon(fx, filtro(ruido(.32), 700, 3200) * np.sin(np.pi * T(.32) / .32) ** 2, t, g); [jad(12.9 + .45 * i) for i in range(5)]; trompa(16.05, .13)
for k in range(4): t = 17.0 + .95 * k; (pon(mus, seg(midi([(i, .4, n) for i, n in enumerate((43, 44, 45, 46, 47))], 58, 330, 105), .9), t, .26), [pon(fx, plas(.08), t + .13 * i, .25) for i in range(7)]) if k % 2 == 0 else (banda(t, .9, 300, .9), pon(fx, ski(.9), t, .35), pon(fx, subida(700, 1700, .5), t, .10), pon(fx, bip(1760, .12), t + .1, .2))
remate(mus, fx, 20.8, 6.0, DECK, 203); cierra('cuesta', mus, fx, DUR, LI, pan=dict(noelw=-.1, noelq=-.05, elfol=.25))
