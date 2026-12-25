from sonido import *
DUR, LI = datos('silencio'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE); rr = np.random.default_rng(7)
pon(fx, filtro(ruido(DUR), 200, 1400) * (.7 + .3 * np.sin(2 * np.pi * .3 * T(DUR))), 0, .07)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
tema(0, 2.6, 165); [pon(fx, clic(1000), .95 + .45 * i, .4) for i in range(4)]
for i in range(9): pon(fx, filtro(ruido(.09), 300, 1800) * env(T(.09), .01, .03), 2.85 + .15 * i, .3); pon(fx, metal(700, .15), 2.85 + .15 * i, .05)
pon(fx, grillo(.4), 4.6, .09); pon(fx, grillo(.4), 5.35, .09); pon(fx, bip(1175, .08), 8.8, .2); pon(fx, bip(1568, .12), 8.9, .2); trompa(9.2, .15)
def motor_(a, d, g, f=62, s=1):   # el motor que él imita, de fondo, muy exagerado
    t = T(d); r = np.random.default_rng(s); fr = f * (1 + .5 * np.abs(np.sin(2 * np.pi * .42 * t)) ** .7); ph = np.cumsum(fr) / SR; x = np.tanh(2.5 * (np.sin(2 * np.pi * ph) + .6 * np.sin(4 * np.pi * ph + .5) + .4 * np.sin(6 * np.pi * ph))); pon(fx, filtro(x, 60, 900) * np.minimum(1, np.minimum(t / .1, (d - t) / .1)), a, g)
motor_(10.5, 4.9, .16); motor_(17.4, 2.8, .18, 58, 2); motor_(18.4, 1.8, .14, 88, 3)
for p, o, g in ((58, -24, .20), (45, 0, .26), (57, -12, .12)): pon(mus, seg(midi([(a, d * .45, n + o) for a, d, n in al], p, 215, 100), 2.9), 10.4, g); pon(mus, seg(midi([(a, d * .45, n + o) for a, d, n in al], p, 225, 104), 2.8), 17.4, g)
pon(fx, rasca(.3), 15.25, .3); pon(mus, seg(midi([(0, 1, 74), (1, 1, 72), (2, 1, 70), (3, 3, 69)], 40, 110, 95), 2.0), 15.6, .22); pon(mus, seg(midi([(0, 6, 50), (0, 6, 57), (0, 6, 65)], 48, 110, 70), 2.0), 15.6, .14)
remate(mus, fx, 20.2, 6.0, JINGLE2, 205); cierra('silencio', mus, fx, DUR, LI, pan=dict(noelq=.05, renok=-.25))
