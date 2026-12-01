// Episodio 7 «Quién ha liado los cables»: cargador con dos cables USB-C retráctiles (B0G5X7W6F6).
import { W, L, cx, fondo, pj, rotulo, texto, rayas, foco, palabra, arranca, ease, salta, mix } from './motor2d.js';
import { cargador, movil, regleta, marana, cable } from './objetos2d.js';

const atado = (t, x, y, s, cara, o = {}) => {
  pj('ramon', t, x, y, s, { cara, izq: [-0.35, -0.5, 'abierta'], der: [0.35, -0.55, 'abierta'], ...o });
  marana(cx, x, y - s * 1.45, s * 0.62, s * 0.55, t);
};

arranca({
  golpes: [[0.15, 20], [L.fallo.t0 + 0.5, 22]],
  ficha: {
    nombre: ['Cargador de consola 45 W', 'con 2 USB-C retráctiles'], precio: '37,99 €', fecha: '01/12',
    modelos: ['Model 3 Highland 2024-2026', 'y Model Y Juniper 2025-2026'],
    dibujo: () => cargador(cx, 540, 610, 0.5, 0.7),
  },
  planos: [
    [0, (t, k) => {
      fondo('calle', t, k);
      rayas(t, W / 2, 1100, 0.6);
      atado(t, 540, 1640, 270, 'panico', { ladea: Math.sin(t * 7) * 0.09 });
      for (let i = 0; i < 6; i++) cable(cx, [[i % 2 ? -50 : 1130, 640 + i * 190], [200 + i * 130, 500 + i * 120], [900 - i * 130, 1500 - i * 60], [i % 2 ? 1130 : -50, 900 + i * 170 + 60 * Math.sin(t * 3 + i)]], ['#2a2f45', '#d6303f', '#e8e8ee'][i % 3], 16);
      rotulo(t, 0.03, 'MÁS CABLES', 380, 112, '#ff5252');
      rotulo(t, palabra('gancho', 'pasajeros') - 0.25, 'QUE PASAJEROS', 500, 92, '#fff');
    }],
    ['grito', (t, k) => {
      fondo('calle', t, k);
      atado(t, 540, 1950, 370, 'panico', { ladea: Math.sin(t * 11) * 0.1 });
      rotulo(t, L.grito.t0, '¡SOCORRO!', 400, 124, '#ff5252');
    }],
    ['suelta', (t, k) => {
      fondo('calle', t, k);
      pj('paco', t, 290, 1630, 260, { cara: 'duda', mira: 0.8, der: [0.9, -0.5, 'abierta'] });
      atado(t, 800, 1630, 230, 'duda', { mira: -0.7 });
      rotulo(t, L.suelta.t0, '¿CUÁNTOS? 🤨', 420, 96, '#8ff5e8');
    }],
    ['plan', (t, k) => {
      fondo('calle', t, k);
      pj('ramon', t, 540, 1700, 290, { cara: 'chulo', ladea: -0.07, izq: [-0.85, -0.95, 'puno'], der: [0.85, -0.95, 'puno'] });
      marana(cx, 540, 1500, 240, 130, t, 7);
      const r = salta((t - palabra('plan', 'ladrón') + 0.15) / 0.35);
      if (r > 0) { regleta(cx, 540, 1230 - 30 * Math.sin(t * 6), r); cable(cx, [[260, 1260], [-80, 1300], [300, 1900], [1150, 1700]], '#f3f1ea', 20); }
      rotulo(t, L.plan.t0, '7 CABLES', 390, 110, '#ffc08a');
      rotulo(t, palabra('plan', 'ladrón') - 0.1, '+ LADRÓN DE 3 m', 510, 86, '#ffe14d');
    }],
    ['fallo', (t, k) => {
      fondo('calle', t, k);
      foco(700, 930, 330);
      movil(cx, 700, 930, 1.25, 0.03, Math.sin(t * 20) * 0.05);
      for (let i = 0; i < 4; i++) cable(cx, [[200 + i * 230, 1900], [100 + i * 280, 1500], [700, 1500], [520 + i * 120, 1290 + 30 * Math.sin(t * 8 + i)]], ['#d6303f', '#2f62c9', '#ffc43d', '#222222'][i], 18);
      pj('ramon', t, 200, 1760, 210, { cara: 'triste', mira: 0.8, der: [0.9, -0.7, 'abierta'] });
      rotulo(t, L.fallo.t0 + 0.15, 'NINGUNO ENCAJA ❌', 420, 82, '#ff5252');
    }],
    ['producto', (t, k) => {
      fondo('calle', t, k);
      const sale = ease((t - palabra('producto', 'cables') + 0.1) / 0.7);
      foco(540, 960, 470);
      cargador(cx, 540, 850, 1.12 * salta((t - L.producto.t0) / 0.4), sale);
      pj('paco', t, 190, 1800, 190, { cara: 'chulo', mira: 0.8, der: [0.9, -1.25, 'indice'] });
      rotulo(t, palabra('producto', 'cables') - 0.1, '2 USB-C RETRÁCTILES', 345, 76, '#ffe14d');
      rotulo(t, palabra('producto', 'vatios') - 0.5, '⚡ 45 W', 450, 100, '#7dff9b');
    }],
    ['modelo', (t, k) => {
      fondo('calle', t, k);
      const guarda = ease((t - palabra('modelo', 'vuelve') + 0.1) / 0.6);
      foco(540, 960, 470);
      cargador(cx, 540, 850, 1.12, 1 - guarda);
      if (guarda < 0.2) movil(cx, 372, 1390, 0.55, 0.3 + 0.7 * ease((t - L.modelo.t0) / 1.4));
      pj('paco', t, 880, 1800, 190, { cara: 'feliz', mira: -0.8, izq: [-0.9, -1.0, 'puno'] });
      rotulo(t, L.modelo.t0, 'TIRAS Y CARGAS', 360, 90, '#8ff5e8');
      rotulo(t, palabra('modelo', 'vuelve') - 0.1, 'Y SE RECOGE', 470, 90, '#ffe14d');
    }],
    ['remate', (t, k) => {
      fondo('calle', t, k);
      const r = t > palabra('remate', 'ramón') - 0.1;
      pj('paco', t, 290, 1650, 240, { cara: 'chulo', mira: 0.5, der: [0.8, -0.6, 'puno'] });
      movil(cx, 480, 1340, 0.62, mix(0.5, 1, ease((t - L.remate.t0) / 1.2)), -0.12);
      atado(t, 820, 1650, 235, r ? 'triste' : 'duda', { mira: -0.5 });
      rotulo(t, L.remate.t0, 'PACO: 100 % ✅', 390, 90, '#7dff9b');
      if (r) texto('RAMÓN: ¿Y LA PUNTA?', W / 2, 505, 74, '#ffc08a', salta((t - palabra('remate', 'ramón')) / 0.3));
    }],
    ['enlace', (t, k) => {
      fondo('calle', t, k);
      atado(t, 540, 1990, 400, t > L.enlace.t1 ? 'feliz' : 'triste', { ladea: -0.06 });
      rotulo(t, L.enlace.t0 + 0.4, '🤫', 420, 150, '#fff');
    }],
  ],
});
