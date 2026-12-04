// Episodio 22 «El café de Ramón» (Ricks Clips 3, fondos de imagen nítidos): cubierta de silicona para el cargador
// inalámbrico (Spigen B0FCJC4QW4, 21,99 €). Uso: node render.js <build>/ep22 --escena ep22.js [--fotos planos | --salida video.mp4]
import { L, cx, pj, texto, cartel, rayas, foco, tinte, palabra, salta, ease, fondo, arranca } from './motor_ric.js';
import { en, mano, taza, mancha, pad, cubierta, movil, brillos, sudor, interrog, gotas } from './ric_props.js';
import { forma } from './objetos2d.js';

const p = (id, w, d = 0.1) => palabra(id, w) - d;
const golpes = [[L.grito.t0, 18], [p('gancho', 'café', 0), 14], [p('fallo', 'pegajoso', 0.1), 18], [L.producto.t0, 8]];

arranca({
  golpes,
  ficha: {
    nombre: ['Cubierta de silicona', 'para cargador inalámbrico Spigen'],
    precio: '21,99 €',
    fecha: '04/12',
    modelos: ['Model Y Juniper Premium y Performance', 'No vale para el Standard · según el vendedor'],
    dibujo: () => { cubierta(540, 690, 0.95, -0.06); },
  },
  planos: [
    // 1. gancho: Ramón con la taza sobre el cargador
    [0, (t, k) => {
      fondo('interior', k, { z: 1.35, x: 0.52, y: 0.78 });
      const v = ease(t / 1.2);
      taza(720, 860 - v * 40, 1.15, 0.2 + v * 1.1);
      pj('ramon', t, 330, 1860, 330, { cara: 'sorpresa', mira: 0.5, der: [0.9, -1.1, 'abierta'] });
    }],
    // 2. «café»: se derrama sobre la base
    [p('gancho', 'café'), (t, k) => {
      fondo('consola', k, { z: 1.1, x: 0.5, y: 0.45 });
      tinte('#0a0a14', 0.3);
      const t0 = p('gancho', 'café', -0.0);
      pad(540, 1010, 1.9, 0, 0, t);
      mancha(520, 1030, 40 + 300 * ease((t - t0) / 1.0), '#4a2a10', t);
      taza(780, 600 + 40 * Math.sin(t * 2), 1.2, 2.2 + 0.1 * Math.sin(t * 5));
      cartel(t, t0 + 0.05, '¡CAFÉ!', 540, 480, 90, '#fff7d6', '#4a2a10', -0.04);
    }],
    // 3. «otra vez»
    [p('gancho', 'otra', 0.2), (t, k) => {
      fondo('calle', k, { z: 1.5, x: 0.45, y: 0.68 });
      pj('ramon', t, 540, 2000, 410, { cara: 'triste', mira: 0, izq: [-0.7, -0.3, 'abierta'], der: [0.7, -0.3, 'abierta'] });
      cartel(t, p('gancho', 'otra', 0.1), 'OTRA VEZ…', 540, 560, 80, '#ffe2e2', '#5a0f0f', 0.04);
    }],
    // 4. grito
    ['grito', (t, k) => {
      fondo('interior', k, { z: 1.7, x: 0.5, y: 0.7 });
      rayas(t, 540, 1000, 0.8);
      pj('ramon', t, 540, 2080, 430, { cara: 'enfado', izq: [-0.95, -1.05, 'abierta'], der: [0.95, -1.05, 'abierta'], bote: 0.08 });
    }],
    // 5. contexto: polvo, migas, marcas
    ['contexto', (t, k) => {
      fondo('consola', k, { z: 1.25, x: 0.5, y: 0.5 });
      tinte('#0a0a14', 0.35);
      foco(540, 920, 400);
      pad(540, 920, 1.7, 0, 0.55, t);
      cartel(t, p('contexto', 'polvo', 0.05), 'POLVO', 270, 520, 66, '#fff7d6', '#14141a', -0.06);
      cartel(t, p('contexto', 'migas', 0.05), 'MIGAS', 810, 620, 66, '#ffe9b8', '#4a2a10', 0.06);
      cartel(t, p('contexto', 'marcas', 0.05), 'MARCAS', 540, 1340, 66, '#e8f4ff', '#14243a', -0.03);
    }],
    // 6. «talento»: Ramón chulo con la taza
    [p('contexto', 'talento', 0.2), (t, k) => {
      fondo('cafe', k, { z: 1.4, x: 0.45, y: 0.6 });
      pj('ramon', t, 520, 1900, 360, { cara: 'chulo', mira: 0.5, der: [0.9, -1.0, 'puno'] });
      const [mx, my] = mano(520, 1900, 360, [0.9, -1.0]);
      taza(mx + 20, my - 40, 0.7, 0.2 * Math.sin(t * 3));
      cartel(t, p('contexto', 'talento', 0.1), 'EL TALENTO', 540, 560, 70, '#fff7d6', '#14141a', -0.04);
    }],
    // 7. plan: la manga
    ['plan', (t, k) => {
      fondo('garaje', k, { z: 1.3, x: 0.45, y: 0.62 });
      pj('ramon', t, 560, 1880, 340, { cara: 'chulo', mira: 0.4, izq: [-0.9, -1.0 + 0.15 * Math.sin(t * 18), 'puno'] });
      cartel(t, L.plan.t0 + 0.1, '«FÁCIL»', 540, 560, 80, '#fff7d6', '#14141a', 0.03);
    }],
    // 8. fallo: la manga negra frotando
    ['fallo', (t, k) => {
      fondo('consola', k, { z: 1.2, x: 0.5, y: 0.5 });
      tinte('#0a0a14', 0.35);
      pad(540, 980, 1.8, 0, 1, t);
      const mx = 540 + 230 * Math.sin(t * 9);
      forma(cx, () => cx.roundRect(mx - 130, 760, 260, 130, 50), '#1c1d24', 10);
      cartel(t, p('fallo', 'manga', 0.05), 'MANGA NEGRA', 540, 520, 70, '#fff7d6', '#14141a', -0.03);
    }],
    // 9. «pegajoso»
    [p('fallo', 'pegajoso', 0.3), (t, k) => {
      fondo('interior', k, { z: 1.7, x: 0.5, y: 0.82 });
      tinte('#140a04', 0.25);
      pad(540, 1050, 2.0, 0, 1.25, t);
      for (let i = 0; i < 5; i++) { cx.strokeStyle = '#4a2a10'; cx.lineWidth = 8; cx.beginPath(); cx.moveTo(380 + i * 80, 950); cx.quadraticCurveTo(380 + i * 80 + 10 * Math.sin(t * 3 + i), 700, 400 + i * 70, 560 + 30 * Math.sin(t * 2 + i)); cx.stroke(); }
      cartel(t, p('fallo', 'pegajoso', 0.2), '¡PEGAJOSO!', 540, 480, 84, '#ffe2e2', '#5a0f0f', -0.04);
    }],
    // 10. producto: Paco con la cubierta
    ['producto', (t, k) => {
      fondo('garaje', k, { z: 1.6, x: 0.55, y: 0.6 });
      brillos(t, 700, 900, 250, 7);
      pj('paco', t, 400, 1840, 310, { cara: 'chulo', mira: 0.7, der: [0.95, -1.1, 'puno'] });
      const [mx, my] = mano(400, 1840, 310, [0.95, -1.1]);
      cubierta(mx + 70, my - 90, 0.55, 0.12 * Math.sin(t * 3));
    }],
    // 11. «protege»
    [p('producto', 'protege'), (t, k) => {
      fondo('consola', k, { z: 1.2, x: 0.5, y: 0.5 });
      tinte('#0a0a14', 0.4);
      foco(540, 960, 400);
      const v = ease((t - p('producto', 'protege', 0)) / 0.7);
      pad(540, 960, 1.7, 0, 0, t);
      cubierta(540, 560 + v * 400, 1.65, 0);
      cartel(t, p('producto', 'protege', 0.05), 'PROTEGE LA BASE', 540, 400, 66, '#e8f4ff', '#14243a', -0.03);
    }],
    // 12. «se limpia en un momento»
    [p('producto', 'limpia', 0.2), (t, k) => {
      fondo('interior', k, { z: 1.7, x: 0.5, y: 0.84 });
      tinte('#0a0a14', 0.3);
      cubierta(540, 1000, 1.8, 0);
      const f = ((t - p('producto', 'limpia', 0)) * 2) % 1;
      if (f >= 0) mancha(540 + (f - 0.5) * 260, 1000, 80 * (1 - f), '#4a2a10', t);
      gotas(t, 540, 800, 7, 120);
      brillos(t, 540, 1000, 280, 6);
      cartel(t, p('producto', 'limpia', 0.1), 'SE LIMPIA FÁCIL', 540, 460, 66, '#e8ffe9', '#0f3a17', 0.03);
    }],
    // 13. «tan fina que el móvil carga igual»
    [p('producto', 'fina', 0.2), (t, k) => {
      fondo('consola', k, { z: 1.2, x: 0.5, y: 0.5 });
      tinte('#0a0a14', 0.4);
      foco(540, 980, 400);
      cubierta(540, 1100, 1.5, 0);
      movil(540, 840, 1.1, -0.08 + 0.02 * Math.sin(t * 3), t > p('producto', 'carga', 0.1) ? 1 : 0, t);
      cartel(t, p('producto', 'fina', 0.1), 'MUY FINA', 300, 360, 62, '#fff7d6', '#14141a', -0.05);
      cartel(t, p('producto', 'carga', 0.1), 'CARGA IGUAL', 740, 520, 62, '#e8ffe9', '#0f3a17', 0.04);
    }],
    // 14. modelo
    ['modelo', (t, k) => {
      fondo('interior', k, { z: 1.3, x: 0.55, y: 0.6 });
      pj('paco', t, 230, 1900, 255, { cara: 'feliz', mira: 0.8, der: [0.8, -1.25, 'indice'] });
      cartel(t, L.modelo.t0 + 0.05, 'MODEL Y JUNIPER', 640, 520, 62, '#ffe14d', '#14141a', -0.02);
      cartel(t, p('modelo', 'premium', 0.1), 'PREMIUM · PERFORMANCE', 640, 660, 48, '#e8ffe9', '#0f3a17', 0.03);
    }],
    // 15. «Para el Standard, no»
    [p('modelo', 'standard', 0.2), (t, k) => {
      fondo('interior', k, { z: 1.6, x: 0.5, y: 0.62 });
      tinte('#140a04', 0.3);
      pj('paco', t, 540, 2000, 400, { cara: 'duda', mira: 0, izq: [-0.8, -0.5, 'abierta'], der: [0.8, -0.5, 'abierta'] });
      cartel(t, p('modelo', 'standard', 0.1), 'STANDARD: NO', 540, 560, 76, '#ffe2e2', '#5a0f0f', -0.03);
    }],
    // 16. remate: cargador de Paco como nuevo
    ['remate', (t, k) => {
      fondo('interior', k, { z: 1.25, x: 0.5, y: 0.66 });
      brillos(t, 740, 900, 230, 6);
      pj('paco', t, 760, 1850, 230, { cara: 'chulo', mira: -0.3, der: [0.9, -1.0, 'puno'] });
      pj('ramon', t, 300, 1850, 230, { cara: 'duda', mira: 0.6 });
      cartel(t, L.remate.t0 + 0.1, '✔ COMO NUEVO', 760, 600, 58, '#e8ffe9', '#0f3a17', 0.04);
    }],
    // 17. «sabe a café»
    [p('remate', 'sabe', 0.3), (t, k) => {
      fondo('consola', k, { z: 1.3, x: 0.5, y: 0.5 });
      tinte('#0a0a14', 0.3);
      pad(540, 1000, 1.7, 0, 1, t);
      sudor(t, 540, 1700, 300);
      cartel(t, p('remate', 'sabe', 0.2), 'SABE A CAFÉ', 540, 520, 72, '#ffe9b8', '#4a2a10', -0.03);
    }],
    // 18. enlace
    ['enlace', (t, k) => {
      fondo('garaje', k, { z: 1.8, x: 0.35, y: 0.6 });
      pj('ramon', t, 540, 2010, 410, { cara: t > L.enlace.t1 ? 'feliz' : 'duda', ladea: -0.06, izq: [-0.2, -0.4, 'puno'], der: [0.2, -0.4, 'puno'] });
    }],
  ],
});
