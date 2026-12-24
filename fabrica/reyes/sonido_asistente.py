from sonido import *
DUR, LI = datos('asistente'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE); x = T(DUR); vi = filtro(ruido(DUR), 200, 1400) * (.7 + .3 * np.sin(2 * np.pi * .3 * x)); B = 60 / 168
pon(fx, vi, 0, .10)
pon(mus, seg(midi([(a, d * .9, n + 12) for a, d, n in al], 10, 150, 85), 2.4), 0, .28); pon(mus, seg(midi([(i, .8, n) for i, n in enumerate((43, 50, 55, 50) * 3)], 46, 150, 75), 2.4), 0, .14)
for t in (2.3, 9.4, 16.2): pon(fx, bip(1175, .07), t, .2); pon(fx, bip(1568, .10), t + .09, .2)
def metalero(a, b, k):   # el villancico, a guitarrazos: quintas distorsionadas, doble bombo y platos
    d = b - a; m = np.zeros((int((d + 1) * SR), 2)); t0 = np.ceil(a / B - 1e-6) * B - a
    for i in range(int(d / B) + 1):
        for q in range(4): t = t0 + (i + q / 4) * B; t < d and pon(m, golpe(58, .12, .5), t, .42)
        t = t0 + i * B
        if t < d: (i % 2 == 1) and pon(m, filtro(ruido(.2), 700, 7000) * env(T(.2), .001, .06), t, .5); pon(m, filtro(ruido(.3), 5000, 15000) * env(T(.3), .001, .10), t, .14)
    for p, o, g in ((30, -24, .30), (30, -17, .24), (29, -12, .20), (34, -24, .30)): pon(m, midi([(y + q * .25, .2, n + o) for y, dd, n in al for q in range(int(max(1, dd * 4)))], p, 168, 112)[:int(d * SR)], max(0, t0), g)
    pon(m, midi([(y, dd * .95, n) for y, dd, n in al], 30, 168, 110)[:int(d * SR)], max(0, t0), .26); m = np.tanh(1.5 * m[:int(d * SR)]) / 1.5; n = int(.015 * SR); m[-n:] *= np.linspace(1, 0, n)[:, None]; pon(mus, m, a, k)
metalero(5.1, 9.42, .62); metalero(9.42, 11.4, .16)
pon(fx, rasca(.2), 11.35, .25); pon(fx, filtro(ruido(.5), 60, 500) * env(T(.5), .01, .2), 9.75, .3); pon(fx, fru(.4), 9.8, .25); pon(fx, golpe(90, .3, .8), 10.15, .4)
for i in range(26): pon(fx, subida(1300 - 20 * i, 380, .5), 11.55 + .085 * i, .030); pon(fx, fru(.3), 11.55 + .085 * i, .09); (i % 3 == 0) and pon(fx, cascabel(), 11.6 + .085 * i, .10)
for i in range(6): pon(fx, golpe(70, .25, .5), 12.5 + .25 * i, .10)
pon(mus, seg(midi([(0, .4, 55), (.5, .4, 54), (1, .4, 53), (1.5, 2.2, 52)], 57, 150, 100), 1.7), 12.5, .14)
for t in (17.55, 18.45, 19.75): r = T(.75); pon(fx, (np.sin(2 * np.pi * 425 * r) * np.minimum(1, (.75 - r) * 40) * np.minimum(1, r * 60)), t, .10 if t < 18 else .05)
for t in (18.3, 18.75, 19.6, 20.05): r = T(.38); pon(fx, golpe(150, .3, .1) * 0 + 0, t, 0); pon(fx, filtro(np.sign(np.sin(2 * np.pi * 118 * r)), 80, 1500) * env(r, .01, .5), t, .16)
pon(fx, grillo(.3), 19.2, .06); remate(mus, fx, 20.8, 6.1, JINGLE2, 205); cierra('asistente', mus, fx, DUR, LI, pan=dict(noeln=-.05, cochei=.2), musica=1.0)
