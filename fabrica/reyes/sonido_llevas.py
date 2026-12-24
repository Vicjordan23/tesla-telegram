from sonido import *
DUR, LI = datos('llevas'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE); SU = [4.75, 6.05, 7.35, 8.65, 9.95]
pon(fx, filtro(ruido(DUR), 100, 500) / 3, 0, .05)
for p, o, g in ((58, -24, .20), (45, 0, .28)): pon(mus, seg(midi([(a, d * .4, n + o) for a, d, n in al], p, 170, 92), 4.5), 0, g)
for i in range(7): t = .3 + i * 1.5; pon(fx, golpe(60, .5, .6), t, .16); pon(fx, filtro(ruido(.7), 2500, 9000) * env(T(.7), .01, .25), t + .06, .10)   # cohetes lejanos
for i, t in enumerate(SU):   # cada pasajero cae, el trineo cruje y la tonada sube medio tono
    pon(fx, subida(900, 350, .25), t, .08); pon(fx, golpe(80 - 7 * i, .35, .9), t + .28, .5 + .08 * i); pon(fx, rasca(.22), t + .34, .10); pon(fx, golpe(130, .2, .5), t + .48, .2)
    pon(fx, fru(.2), t + .5, .12); [pon(mus, seg(midi([(a, d * .4, n + o + i) for a, d, n in al], p, 190 + 14 * i, 95), .85), t + .42, g) for p, o, g in ((58, -24, .18), (45, 0, .26))]
pon(fx, tripas(.3), 10.2, .10); pon(fx, bip(440, .12), 11.25, .14); pon(fx, bip(330, .2), 11.4, .14)
pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 80), 1.6), 13.0, .22)
pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.0), 16.3, .12)
for p, o, g in ((82, 0, .22), (39, -24, .24)): pon(mus, seg(midi([(a, d * .5, n + o) for a, d, n in al], p, 210, 100), 2.7), 17.2, g)   # el robot baila
for i in range(10): pon(fx, golpe(95, .12, .5), 17.25 + i * .2857, .35); pon(fx, metal(2400, .08), 17.39 + i * .2857, .06)
pon(fx, rasca(.3), 19.7, .2); remate(mus, fx, 20.0, 6.2, JINGLE2, 205); cierra('llevas', mus, fx, DUR, LI, pan=dict(noell=-.05, elfoi=.2))
