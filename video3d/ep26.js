// Episodio 26 «La paloma de Ramón» (fondos dibujados + FOTO REAL del producto): funda exterior RASHION B0BVFMB71Z (65,99 €).
// Uso: node render.js <build>/ep26 --escena ep26.js [--fotos planos | --salida video.mp4]   (foto en <build>/fondos/producto.jpg)
import { L, cx, pj, texto, cartel, rayas, foco, tinte, palabra, salta, ease, fondo, arranca } from './motor_dib.js';
import { en, mano, brillos, sudor, trapo, paloma, fotoProd, flecha } from './dib_props.js';

const p = (id, w, d = 0.1) => palabra(id, w) - d;
const golpes = [[L.grito.t0, 18], [p('fallo', 'volando', 0), 14], [L.producto.t0, 8]];
const sube = (t, id, w) => salta((t - p(id, w, 0)) / 0.3);

arranca({
  golpes,
  ficha: {
    nombre: ['Funda exterior impermeable', 'con abertura para cargar y bolsa'],
    precio: '65,99 €',
    fecha: '04/12',
    modelos: ['Tela Oxford · cremallera · correas antiviento', 'Compatibilidad: según la ficha del vendedor'],
    dibujo: () => { fotoProd(540, 690, 330, -0.03, 1); },
  },
  planos: [
    // 1. gancho: la paloma suelta su «firma»
    [0, (t, k) => {
      fondo('calle', k, { z: 1.25, x: 0.55, y: 0.62 });
      paloma(760, 560 + 14 * Math.sin(t * 5), 1.1, -0.1, t, ease((t - p('gancho', 'firma', 0)) / 0.8));
      pj('ramon', t, 280, 1900, 330, { cara: 'sorpresa', mira: 0.6, izq: [-0.9, -0.6, 'abierta'], der: [0.9, -0.5, 'abierta'] });
    }],
    // 2. grito
    ['grito', (t, k) => {
      fondo('calle', k, { z: 1.6, x: 0.5, y: 0.7 });
      rayas(t, 540, 1000, 0.8);
      paloma(850, 420, 0.8, 0.1, t);
      pj('ramon', t, 480, 2080, 430, { cara: 'enfado', izq: [-0.95, -1.05, 'abierta'], der: [0.95, -1.05, 'abierta'], bote: 0.08 });
    }],
    // 3. contexto: pájaros, hojas, polvo, escarcha
    ['contexto', (t, k) => {
      fondo('calle', k, { z: 1.3, x: 0.55, y: 0.65 });
      tinte('#0a0a14', 0.2);
      paloma(300, 700, 0.7, -0.15, t);
      cartel(t, p('contexto', 'Pájaros', 0.05), 'PÁJAROS', 300, 560, 66, '#fff7d6', '#14141a', -0.05);
      cartel(t, p('contexto', 'hojas', 0.05), 'HOJAS', 780, 640, 66, '#e8ffe9', '#0f3a17', 0.05);
      cartel(t, p('contexto', 'polvo', 0.05), 'POLVO', 320, 900, 66, '#ffe9b8', '#4a2a10', -0.04);
      cartel(t, p('contexto', 'escarcha', 0.05), 'ESCARCHA', 740, 1000, 66, '#e8f4ff', '#14243a', 0.04);
    }],
    // 4. plan: la sábana
    ['plan', (t, k) => {
      fondo('garaje', k, { z: 1.3, x: 0.45, y: 0.62 });
      pj('ramon', t, 520, 1880, 340, { cara: 'chulo', mira: 0.4, der: [0.9, -1.0, 'puno'] });
      const [mx, my] = mano(520, 1880, 340, [0.9, -1.0]);
      trapo(mx + 30, my - 40, 0.7, 0.2 * Math.sin(t * 3));
      cartel(t, L.plan.t0 + 0.1, '«LA SÁBANA»', 540, 540, 80, '#fff7d6', '#14141a', 0.03);
    }],
    // 5. fallo: la sábana vuela, la paloma mira
    ['fallo', (t, k) => {
      fondo('calle', k, { z: 1.3, x: 0.55, y: 0.62 });
      const r = ease((t - p('fallo', 'volando', 0.1)) / 1.2);
      trapo(300 + r * 700, 900 - r * 380, 1.1, r * 3);
      paloma(300, 800, 1.0, -0.1, t * 0.3);
      cartel(t, p('fallo', 'volando', 0.1), '¡FUERA!', 540, 520, 90, '#ffe2e2', '#5a0f0f', -0.03);
    }],
    // 6. producto: Paco con la funda (foto real)
    ['producto', (t, k) => {
      fondo('garaje', k, { z: 1.6, x: 0.55, y: 0.6 });
      brillos(t, 700, 900, 250, 7);
      pj('paco', t, 400, 1840, 310, { cara: 'chulo', mira: 0.7, der: [0.95, -1.1, 'puno'] });
    }],
    // 7. revelado: la foto real a pantalla grande
    [p('producto', 'funda', 0.15), (t, k) => {
      fondo('garaje', k, { z: 1.3, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.45);
      foco(540, 960, 520);
      fotoProd(540, 960, 860, -0.03, salta((t - p('producto', 'funda', 0.15)) / 0.4));
      cartel(t, p('producto', 'funda', 0.1), 'FUNDA EXTERIOR IMPERMEABLE', 540, 430, 54, '#e8f4ff', '#14243a', -0.02);
    }],
    // 8. abertura para cargar
    [p('producto', 'abertura', 0.2), (t, k) => {
      fondo('garaje', k, { z: 1.3, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.45);
      fotoProd(540, 960, 860, -0.03, 1);
      flecha(900, 520, 870, 760, '#ffe14d', t);
      cartel(t, p('producto', 'abertura', 0.1), 'ABERTURA PARA CARGAR', 540, 380, 54, '#e8ffe9', '#0f3a17', 0.03);
      cartel(t, p('producto', 'abertura', 0.1) + 0.6, 'SIN QUITAR LA FUNDA', 540, 1560, 54, '#fff7d6', '#14141a', -0.03);
    }],
    // 9. cremallera y correas
    [p('producto', 'cremallera', 0.2), (t, k) => {
      fondo('garaje', k, { z: 1.3, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.45);
      fotoProd(540, 960, 860, -0.03, 1);
      flecha(830, 520, 800, 880, '#ff8a3d', t);
      cartel(t, p('producto', 'cremallera', 0.1), 'CREMALLERA EN LA PUERTA', 540, 380, 50, '#ffe9b8', '#4a2a10', -0.03);
      const c = p('producto', 'correas', 0.1);
      if (t > c) { flecha(150, 1500, 190, 1230, '#7dff9b', t); cartel(t, c, 'CORREAS ANTIVIENTO', 540, 1560, 54, '#e8ffe9', '#0f3a17', 0.03); }
    }],
    // 10. bolsa
    [p('producto', 'bolsa', 0.3), (t, k) => {
      fondo('garaje', k, { z: 1.5, x: 0.5, y: 0.6 });
      pj('paco', t, 540, 1900, 330, { cara: 'feliz', mira: 0.2, izq: [-0.9, -1.0, 'puno'], der: [0.9, -1.0, 'puno'] });
      cartel(t, p('producto', 'bolsa', 0.2), 'INCLUYE BOLSA', 540, 560, 74, '#fff7d6', '#14141a', -0.03);
    }],
    // 11. remate
    ['remate', (t, k) => {
      fondo('calle', k, { z: 1.3, x: 0.55, y: 0.65 });
      brillos(t, 740, 1200, 230, 6);
      pj('paco', t, 760, 1850, 230, { cara: 'chulo', mira: -0.3, der: [0.9, -1.0, 'puno'] });
      pj('ramon', t, 300, 1850, 230, { cara: 'duda', mira: 0.6 });
      paloma(290, 1400, 0.45, -0.1, t, ease((t - p('remate', 'nueva', 0)) / 0.7));
      cartel(t, L.remate.t0 + 0.1, '✔ LIMPIO', 760, 600, 58, '#e8ffe9', '#0f3a17', 0.04);
    }],
    // 12. enlace
    ['enlace', (t, k) => {
      fondo('garaje', k, { z: 1.8, x: 0.35, y: 0.6 });
      pj('ramon', t, 540, 2010, 410, { cara: t > L.enlace.t1 ? 'feliz' : 'duda', ladea: -0.06, izq: [-0.2, -0.4, 'puno'], der: [0.2, -0.4, 'puno'] });
    }],
  ],
});
