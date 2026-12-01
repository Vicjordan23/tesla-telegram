// Episodio 8 «El abeto en el maletero»: funda del respaldo de la 2.ª fila LANTU para Model Y Juniper (B0DXTZRWZY).
import { W, L, cx, fondo, pj, rotulo, texto, rayas, foco, palabra, arranca, ease, salta, mix } from './motor2d.js';
import { abeto, maletero, manchas, sabana, trazo } from './objetos2d.js';

const BARRO = [[330, 900, 62], [690, 1000, 80], [520, 820, 45], [760, 830, 36], [380, 1090, 50]];

arranca({
  golpes: [[0.15, 20], [palabra('grito', 'empujar'), 26], [L.fallo.t0 + 0.55, 36]],
  ficha: {
    nombre: ['Funda LANTU para el respaldo', 'del asiento trasero (TPE)'], precio: '59,99 €', fecha: '01/12',
    modelos: ['Solo Model Y Juniper 2025-2026'],
    dibujo: () => maletero(cx, 540, 690, 0.4, 1),
  },
  planos: [
    [0, (t, k, u) => {
      fondo('nieve', t, k);
      maletero(cx, 540, 1000, 0.95);
      const entra = ease(u / 1.6);
      abeto(cx, mix(1250, 640, entra), mix(1500, 1240, entra), 0.95, mix(-1.5, -1.15, entra) + Math.sin(t * 12) * 0.03);
      pj('ramon', t, 920, 1760, 210, { cara: 'enfado', mira: -0.8, ladea: -0.2, izq: [-0.95, -1.0, 'abierta'], der: [-0.1, -0.7, 'abierta'] });
      rotulo(t, 0.03, '🎄 UN ABETO', 380, 112, '#7dff9b');
      rotulo(t, palabra('gancho', 'model') - 0.4, '¿EN UN MODEL Y?', 500, 90, '#fff');
    }],
    ['grito', (t, k) => {
      fondo('nieve', t, k);
      rayas(t, W / 2, 1100, 0.45);
      const e = Math.abs(Math.sin(t * 8));
      abeto(cx, 800 - 50 * e, 1500, 1.0, -0.9);
      pj('ramon', t, 360 + 60 * e, 1800, 300, { cara: 'enfado', ladea: 0.18, izq: [0.3, -0.9, 'abierta'], der: [1.1, -0.75, 'abierta'] });
      rotulo(t, L.grito.t0, '¡CABE DE SOBRA!', 400, 98, '#ffc08a');
    }],
    ['suelta', (t, k) => {
      fondo('nieve', t, k);
      maletero(cx, 540, 960, 1.02);
      BARRO.forEach(([x, y, r], i) => manchas(cx, [[x, y, r * salta((t - L.suelta.t0 - i * 0.22) / 0.25)]]));
      pj('paco', t, 150, 1790, 200, { cara: 'sorpresa', mira: 0.8, der: [0.95, -1.3, 'indice'] });
      rotulo(t, palabra('suelta', 'barro') - 0.4, '¡BARRO!', 400, 130, '#ff5252');
    }],
    ['plan', (t, k) => {
      fondo('nieve', t, k);
      maletero(cx, 540, 960, 1.02);
      manchas(cx, BARRO);
      sabana(cx, 540, 960, salta((t - palabra('plan', 'sábana') + 0.2) / 0.35));
      pj('ramon', t, 890, 1800, 220, { cara: 'chulo', mira: -0.7, izq: [-0.95, -1.0, 'abierta'] });
      rotulo(t, palabra('plan', 'sábana') - 0.15, 'PLAN: SÁBANA VIEJA', 400, 80, '#ffc08a');
    }],
    ['fallo', (t, k, u) => {
      fondo('nieve', t, k);
      const cae = ease((u - 0.5) / 0.7);
      maletero(cx, 540, 960 - 70 * Math.sin(Math.PI * Math.min(1, Math.max(0, (u - 0.45) / 0.35))), 1.02);
      manchas(cx, BARRO);
      sabana(cx, 540, 960, 1, cae);
      pj('ramon', t, 890, 1800, 220, { cara: 'sorpresa', mira: -0.7, izq: [-0.9, -1.4, 'abierta'], der: [0.9, -1.4, 'abierta'] });
      rotulo(t, palabra('fallo', 'bache') - 0.2, '💥 PRIMER BACHE', 400, 94, '#ff5252');
    }],
    ['producto', (t, k) => {
      fondo('nieve', t, k);
      const pone = ease((t - palabra('producto', 'funda') + 0.25) / 0.7);
      foco(540, 940, 490);
      maletero(cx, 540, 940, 0.95, pone);
      pj('paco', t, 170, 1790, 200, { cara: 'chulo', mira: 0.8, der: [0.95, -1.3, 'indice'] });
      rotulo(t, palabra('producto', 'funda') - 0.1, 'FUNDA A MEDIDA', 350, 92, '#ffe14d');
      rotulo(t, palabra('producto', 'repele') - 0.1, '💧 REPELE AGUA Y BARRO', 460, 68, '#9ff3ff');
    }],
    ['modelo', (t, k) => {
      fondo('nieve', t, k);
      foco(540, 940, 490);
      maletero(cx, 540, 940, 0.95, 1);
      const pasa = ease((t - palabra('modelo', 'trapo') + 0.3) / 1.0);
      manchas(cx, [[300 + 0, 960, 55], [520, 880, 45], [720, 1020, 60]].map(([x, y, r]) => [x, y, x / 1000 > pasa ? r : 0]));
      const tx = mix(160, 860, pasa), ty = 940 + Math.sin(t * 15) * 60;
      pj('paco', t, 170, 1790, 200, { cara: 'feliz', mira: 0.6, der: [0.95, -1.0, 'puno'] });
      cx.save(); cx.translate(tx, ty); cx.rotate(Math.sin(t * 9) * 0.4);
      trazo(cx, [[-60, 0], [60, 0]], 116); trazo(cx, [[-60, 0], [60, 0]], 90, '#ffd23f'); cx.restore();
      rotulo(t, L.modelo.t0, 'MODEL Y JUNIPER', 360, 92, '#ffe14d');
      rotulo(t, palabra('modelo', 'trapo') - 0.1, 'TRAPO Y LISTO ✨', 470, 76, '#7dff9b');
    }],
    ['remate', (t, k) => {
      fondo('nieve', t, k);
      pj('paco', t, 290, 1660, 240, { cara: 'risa', mira: 0.7, der: [0.7, -1.5, 'abierta'] });
      pj('ramon', t, 800, 1660, 240, { cara: 'triste', mira: -0.5, izq: [-0.9, -0.2, 'puno'] });
      abeto(cx, 810, 1000 + Math.sin(t * 3) * 6, 0.55, 0.28);
      rotulo(t, palabra('remate', 'pino') - 0.2, 'OLOR A PINO 🌲', 360, 92, '#7dff9b');
    }],
    ['enlace', (t, k) => {
      fondo('nieve', t, k);
      pj('ramon', t, 540, 1980, 400, { cara: t > L.enlace.t1 ? 'feliz' : 'triste', ladea: -0.06, izq: [-0.18, -0.35, 'puno'], der: [0.18, -0.35, 'puno'] });
      rotulo(t, L.enlace.t0 + 0.4, '🤫', 420, 150, '#fff');
    }],
  ],
});
