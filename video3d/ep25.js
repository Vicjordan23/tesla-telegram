// Episodio 25 «El árbol de Navidad» (fondos DIBUJADOS en código): alfombrilla de maletero TPE CYBERBEANS B0FLQ76FVW (59,99 €).
// Uso: node render.js <build>/ep25 --escena ep25.js [--fotos planos | --salida video.mp4]
import { L, cx, pj, texto, cartel, rayas, foco, tinte, palabra, salta, ease, fondo, arranca } from './motor_dib.js';
import { en, mano, brillos, sudor, gotas, alfombrilla, periodico, agujas, abeto } from './dib_props.js';

const p = (id, w, d = 0.1) => palabra(id, w) - d;
const golpes = [[L.grito.t0, 18], [p('fallo', 'bosque', 0), 14], [L.producto.t0, 8]];
const sube = (t, id, w) => salta((t - p(id, w, 0)) / 0.3);
const arbol = (x, y, s, g = 0) => abeto(cx, x, y, s, g);

arranca({
  golpes,
  ficha: {
    nombre: ['Alfombrilla de maletero TPE', 'CYBERBEANS para Model Y'],
    precio: '59,99 €',
    fecha: '04/12',
    modelos: ['Model Y 2020-2026, incluido el Juniper', 'Standard, Premium y Performance · según el vendedor'],
    dibujo: () => { alfombrilla(540, 690, 0.8, -0.04, 0); },
  },
  planos: [
    // 1. gancho: Ramón con el árbol
    [0, (t, k) => {
      fondo('maletero', k, { z: 1.2, x: 0.5, y: 0.75 });
      arbol(700, 1500, 1.7, 0.12 * Math.sin(t * 4));
      pj('ramon', t, 280, 1900, 330, { cara: 'sorpresa', mira: 0.6, izq: [-0.9, -0.6, 'abierta'], der: [0.9, -0.5, 'abierta'] });
    }],
    // 2. barro y todo
    [p('gancho', 'barro', 0.5), (t, k) => {
      fondo('maletero', k, { z: 1.8, x: 0.5, y: 0.86 });
      cx.save(); cx.fillStyle = '#5b3416'; cx.strokeStyle = '#0b0b10'; cx.lineWidth = 8;
      for (const [x, y, r] of [[330, 1200, 90], [620, 1320, 120], [820, 1180, 80]]) { cx.beginPath(); cx.ellipse(x, y, r * 1.3, r * 0.8, 0.2, 0, 7); cx.fill(); cx.stroke(); }
      cx.restore();
      cartel(t, p('gancho', 'barro', 0.4), '¡CON BARRO Y TODO!', 540, 540, 72, '#ffe9b8', '#4a2a10', -0.03);
    }],
    // 3. grito
    ['grito', (t, k) => {
      fondo('maletero', k, { z: 1.7, x: 0.5, y: 0.8 });
      rayas(t, 540, 1000, 0.8);
      agujas(t, 540, 400, 12, 400);
      pj('ramon', t, 540, 2080, 430, { cara: 'enfado', izq: [-0.95, -1.05, 'abierta'], der: [0.95, -1.05, 'abierta'], bote: 0.08 });
    }],
    // 4. contexto: agujas, tierra, agua
    ['contexto', (t, k) => {
      fondo('maletero', k, { z: 1.6, x: 0.5, y: 0.84 });
      tinte('#0a0a14', 0.25);
      agujas(t, 540, 560, 16, 380);
      alfombrilla(540, 1250, 1.3, 0, 1);
      cartel(t, p('contexto', 'agujas', 0.05), 'AGUJAS', 300, 520, 66, '#e8ffe9', '#0f3a17', -0.05);
      cartel(t, p('contexto', 'tierra', 0.05), 'TIERRA', 780, 640, 66, '#ffe9b8', '#4a2a10', 0.05);
      cartel(t, p('contexto', 'agua', 0.05), 'AGUA', 540, 760, 66, '#e8f4ff', '#14243a', -0.03);
    }],
    // 5. manchas
    [p('contexto', 'manchas', 0.2), (t, k) => {
      fondo('maletero', k, { z: 2.0, x: 0.5, y: 0.88 });
      alfombrilla(540, 1250, 1.7, 0, ease((t - p('contexto', 'manchas', 0)) / 0.6) * 1.4);
      cartel(t, p('contexto', 'manchas', 0.1), 'NO SE VAN', 540, 540, 84, '#ffe2e2', '#5a0f0f', -0.04);
    }],
    // 6. plan: los periódicos
    ['plan', (t, k) => {
      fondo('garaje', k, { z: 1.3, x: 0.45, y: 0.62 });
      pj('ramon', t, 520, 1880, 340, { cara: 'chulo', mira: 0.4, der: [0.9, -1.0, 'puno'] });
      const [mx, my] = mano(520, 1880, 340, [0.9, -1.0]);
      periodico(mx + 40, my - 50, 0.4, 0.2 * Math.sin(t * 3));
      cartel(t, L.plan.t0 + 0.1, '«FÁCIL»', 540, 540, 80, '#fff7d6', '#14141a', 0.03);
    }],
    // 7. fallo: periódico empapado
    ['fallo', (t, k) => {
      fondo('maletero', k, { z: 1.7, x: 0.5, y: 0.86 });
      periodico(540, 1250, 1.8, 0, ease((t - p('fallo', 'empapó', 0.2)) / 0.8));
      gotas(t, 540, 700, 8, 260);
      cartel(t, p('fallo', 'empapó', 0.1), 'EMPAPADO', 540, 520, 84, '#e8f4ff', '#14243a', -0.03);
    }],
    // 8. «hecho un bosque»
    [p('fallo', 'bosque', 0.3), (t, k) => {
      fondo('maletero', k, { z: 1.4, x: 0.5, y: 0.8 });
      agujas(t, 540, 300, 18, 440);
      arbol(300, 1500, 1.1, -0.2); arbol(800, 1560, 1.3, 0.15);
      sudor(t, 540, 1800, 300);
      cartel(t, p('fallo', 'bosque', 0.2), 'UN BOSQUE', 540, 520, 84, '#e8ffe9', '#0f3a17', 0.03);
    }],
    // 9. producto: Paco con la alfombrilla
    ['producto', (t, k) => {
      fondo('garaje', k, { z: 1.6, x: 0.55, y: 0.6 });
      brillos(t, 700, 900, 250, 7);
      pj('paco', t, 400, 1840, 310, { cara: 'chulo', mira: 0.7, der: [0.95, -1.1, 'puno'] });
      const [mx, my] = mano(400, 1840, 310, [0.95, -1.1]);
      alfombrilla(mx + 150, my - 80, 0.38, 0.1 * Math.sin(t * 3), 0);
    }],
    // 10. TPE impermeable
    [p('producto', 'impermeable', 0.3), (t, k) => {
      fondo('maletero', k, { z: 1.7, x: 0.5, y: 0.86 });
      alfombrilla(540, 1250, 1.7, 0, 0);
      gotas(t, 540, 620, 9, 280);
      brillos(t, 540, 1250, 330, 6);
      cartel(t, p('producto', 'impermeable', 0.2), 'IMPERMEABLE', 540, 460, 76, '#e8f4ff', '#14243a', -0.03);
    }],
    // 11. antideslizante
    [p('producto', 'antideslizante', 0.3), (t, k) => {
      fondo('maletero', k, { z: 1.7, x: 0.5, y: 0.86 });
      alfombrilla(540 + Math.sin(t * 10) * 6, 1250, 1.7, 0, 0);
      cartel(t, p('producto', 'antideslizante', 0.2), 'ANTIDESLIZANTE', 540, 460, 66, '#fff7d6', '#14141a', 0.03);
    }],
    // 12. manguera
    [p('producto', 'manguera', 0.4), (t, k) => {
      fondo('garaje', k, { z: 1.4, x: 0.5, y: 0.62 });
      alfombrilla(540, 1150, 1.5, 0, 0.8 * (1 - ease((t - p('producto', 'manguera', 0)) / 1.0)));
      gotas(t, 540, 400, 12, 300);
      cartel(t, p('producto', 'manguera', 0.3), 'SE LIMPIA CON AGUA', 540, 440, 62, '#e8f4ff', '#14243a', -0.03);
    }],
    // 13. modelo
    ['modelo', (t, k) => {
      fondo('calle', k, { z: 1.3, x: 0.55, y: 0.6 });
      pj('paco', t, 230, 1900, 255, { cara: 'feliz', mira: 0.8, der: [0.8, -1.25, 'indice'] });
      cartel(t, L.modelo.t0 + 0.05, 'MODEL Y', 640, 520, 72, '#ffe14d', '#14141a', -0.02);
      cartel(t, p('modelo', 'juniper', 0.1), 'INCLUIDO EL JUNIPER', 640, 660, 52, '#e8ffe9', '#0f3a17', 0.03);
    }],
    // 14. remate
    ['remate', (t, k) => {
      fondo('maletero', k, { z: 1.4, x: 0.5, y: 0.8 });
      brillos(t, 740, 1200, 230, 6);
      pj('paco', t, 760, 1850, 230, { cara: 'chulo', mira: -0.3, der: [0.9, -1.0, 'puno'] });
      pj('ramon', t, 300, 1850, 230, { cara: 'duda', mira: 0.6 });
      cartel(t, L.remate.t0 + 0.1, '✔ LIMPIO', 760, 600, 58, '#e8ffe9', '#0f3a17', 0.04);
    }],
    // 15. «huele a pino»
    [p('remate', 'pino', 0.4), (t, k) => {
      fondo('maletero', k, { z: 1.6, x: 0.5, y: 0.82 });
      agujas(t, 540, 300, 14, 400);
      arbol(540, 1650, 1.2, 0.1 * Math.sin(t * 3));
      cartel(t, p('remate', 'pino', 0.3), 'HUELE A PINO', 540, 520, 72, '#e8ffe9', '#0f3a17', -0.03);
    }],
    // 16. enlace
    ['enlace', (t, k) => {
      fondo('garaje', k, { z: 1.8, x: 0.35, y: 0.6 });
      pj('ramon', t, 540, 2010, 410, { cara: t > L.enlace.t1 ? 'feliz' : 'duda', ladea: -0.06, izq: [-0.2, -0.4, 'puno'], der: [0.2, -0.4, 'puno'] });
    }],
  ],
});
