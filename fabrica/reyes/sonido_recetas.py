from sonido import *
DUR, LI = datos('recetas'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus)
bp = 210; seg = lambda x, d: x[:int(d * SR)] * np.minimum(1, np.linspace(d / .15, 0, int(d * SR)))[:, None][:len(x)]
pz = midi(seq(REYES, 0, .35), 45, bp); ac = midi(vals(16, MENOR), 45, bp, 70); fg = midi(seq(REYES, -12, .5), 70, bp, 80)
for t0, d in ((.0, 5.6), (11.8, 5.5)): pon(mus, seg(pz, d), t0, .34); pon(mus, seg(ac, d), t0, .24); pon(mus, seg(fg, d), t0, .13)
vi = midi([(0, 4, 52), (0, 4, 55), (0, 4, 59)], 48, 60, 60); pon(mus, seg(vi, 3.4), 5.7, .16); pon(mus, midi([(0, 3, 76), (.7, 2.6, 71), (1.5, 2.4, 67)], 40, 60, 80)[:int(3.3 * SR)], 5.9, .16)   # violín de pena
co = midi([(0, 5, n) for n in (55, 62, 67, 71, 74, 79)], 52, 80, 105); pon(mus, seg(co, 2.5), 9.45, .42); pon(mus, midi([(i * .16, 1, n) for i, n in enumerate((67, 71, 74, 79, 83, 86, 91))], 46, 80, 95), 9.4, .30)  # se hace la luz
pad = midi([(0, 6, 40), (0, 6, 47), (0, 6, 52)], 89, 60, 80); pon(mus, seg(pad, 3.05), 17.2, .26)
pon(mus, midi(seq(NOCHE, 12), 10, 100, 100)[:int(1.95 * SR)] * np.linspace(1, .4, int(1.95 * SR))[:, None], 25.45, .36)
es = seq(ESTRELLA, 0, .9)
for p, o, g in ((61, 0, .30), (73, 12, .20), (48, 0, .22), (9, 24, .12)): pon(mus, midi([(a, d, n + o) for a, d, n in es], p, 235, 105), 27.25, g)
pon(mus, midi(vals(8, MAYOR), 45, 235, 95), 27.25, .30)
# efectos
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .035)
for t in (.05, .42, .76): pon(fx, subida(260, 620, .16), t, .14); pon(fx, golpe(140, .12, .5), t + .15, .22)
for t in (.02, .2): pon(fx, bip(1480), t, .07)
pon(fx, clic(2600), 3.5, .35); pon(fx, campana(2100, .5), 3.52, .10); pon(fx, plas(), 9.5, .7); pon(fx, golpe(200, .12, .8), 9.52, .35)
pon(fx, golpe(55, .8, .2), 12.72, .55)
pon(fx, filtro(ruido(.3), 300, 3500) * np.sin(np.pi * T(.3) / .3), 14.15, .30); pon(fx, golpe(110, .2, 1.2), 14.42, .55)
for t in (14.6, 15.35): pon(fx, bip(1760, .07), t, .28)
fan = filtro(ruido(5.3), 180, 1500); fan *= np.minimum(1, T(5.3) / .8) * .30; pon(fx, fan[:int(4.92 * SR)], 15.38, .42)
for i in range(13): pon(fx, clic(2300 if i % 2 else 1700), 17.25 + i * .235, .20)
pon(fx, tripas(1.1), 18.0, .16); pon(fx, tripas(.7), 19.4, .11)
for i in range(4): t = T(.13); s = (np.sign(np.sin(2 * np.pi * 2050 * t)) * .5 + np.sin(2 * np.pi * 2050 * t)) * np.minimum(1, np.minimum(t / .003, (.13 - t) / .01)); pon(fx, s, 20.3 + i * .245, .30)
pon(fx, subida(420, 1300, .22), 20.34, .26); pon(fx, golpe(90, .5, .7), 20.62, .5)
for i in range(7): pon(fx, campana(rng.uniform(1500, 3200), .35), 20.38 + i * .055, .06, rng.uniform(-.6, .6))   # coronas
pon(fx, clic(900), 22.35, .5)
for t in (24.95, 25.1, 25.22): pon(fx, fru(.2), t, .22)
pon(fx, clic(1200), 25.42, .8); pon(fx, golpe(150, .15, .9), 25.42, .4)
def mastica(t0, n, g=.3, paso=.21):
    for i in range(n): pon(fx, filtro(ruido(.09), 900, 6500) * env(T(.09), .004, .025) * (1 + .8 * np.sign(np.sin(T(.09) * 700))), t0 + i * paso, g)
mastica(26.32, 4, .28); mastica(28.0, 9, .22, .20)
cierra('recetas', mus, fx, DUR, LI, pan=dict(melchor=-.18, baltasar=.18, nino=-.5))
